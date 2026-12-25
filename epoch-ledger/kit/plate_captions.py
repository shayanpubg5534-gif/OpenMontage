#!/usr/bin/env python3
"""Captions and source labels drawn onto finished frames, in the approved look (presets/captions.json, source_tags.json).

For renderers that write frames themselves. HyperFrames scenes use kit/captions.py, which reads the same preset.

    import plate_captions as PC
    pages = PC.chain(PC.phrase(pages))                    # pages: [{'s': start, 'd': seconds, 'w': [[ms0, ms1, word], ...]}]
    frame = PC.draw(frame, t, pages)                      # frame: uint8 (H, W, 3); t: film second
    frame = PC.draw_tag(frame, t, tags)                   # tags: [(from, to, 'MODEL', 'Down-payment clock  ·  Census'[, 'one line'])]

    python3 kit/plate_captions.py sample OUT.jpg [W]      # the reference frame: compare it when a font or tool changes

phrase() moves page breaks only; every word keeps its locked time.
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PRESETS = os.path.join(os.path.dirname(HERE), 'presets')
CAP = json.load(open(os.path.join(PRESETS, 'captions.json')))
TAG = json.load(open(os.path.join(PRESETS, 'source_tags.json')))
FONT_DIRS = [os.environ.get('EL_FONTS', ''), '/usr/share/fonts/opentype/inter', os.path.join(HERE, 'assets', 'fonts'), '/usr/share/fonts/truetype/inter']
_F = {}


def font(name, px):
    if (name, px) not in _F:
        path = next((os.path.join(d, name) for d in FONT_DIRS if d and os.path.exists(os.path.join(d, name))), None)
        if not path:
            raise SystemExit('the approved font %s is missing: install fonts-inter or set EL_FONTS (never let another font stand in)' % name)
        _F[(name, px)] = ImageFont.truetype(path, px)
    return _F[(name, px)]


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


# ---- pages ---------------------------------------------------------------------------------------------------------------
LINK = set('the a an in of to and from at by for on with than that as or into is was their your its his her our but about over under nearly almost'.split())
LEAD = set('about nearly almost over under than roughly around to from in at since by of just only or least'.split())
NUMW = set('one two three four five six seven eight nine ten eleven twelve thirteen fifteen twenty thirty forty fifty hundred thousand million billion trillion'.split())
UNIT = set('years year percent million billion trillion thousand hundred dollars times months half and point points percentage foot feet square new more fewer homes households'.split())


def _bare(w):
    return w[-1] not in '.,;:?!'


def _num(w):
    q = w.lower().strip('.,;:?!$%')
    return any(c.isdigit() for c in q) or q in NUMW


def _together(a, b):
    """Must two neighboring words stay on one page?"""
    if not _bare(a):
        return False
    lb = b.lower().strip('.,;:?!')
    if _num(a):
        return lb in UNIT or _num(b)
    return a.lower() in LEAD and _num(b)


def phrase(pages, max_chars=None):
    """Page breaks that leave no page ending on a linking word and never part a number from its unit or its hedge."""
    lim = max_chars or CAP['page']['max_chars']
    P = [{'s': p['s'], 'd': p['d'], 'w': [list(w) for w in p['w']]} for p in pages]
    ws = [w for p in P for w in p['w']]                      # a transcript's comma in "17, and a half" would part the number
    for a, *r in zip(ws, ws[1:], ws[2:], ws[3:]):
        if a[2].endswith(',') and _num(a[2]) and [x[2].lower().strip('.,;:?!') for x in r] == ['and', 'a', 'half']:
            a[2] = a[2][:-1]
    for i in range(len(P) - 1):
        a, b = P[i]['w'], P[i + 1]['w']
        while len(a) > 1 and b and b[0][0] - a[-1][1] < 700 and (_together(a[-1][2], b[0][2]) or (_bare(a[-1][2]) and a[-1][2].lower() in LINK)):
            b.insert(0, a.pop())
    out = []
    for p in P:
        todo = [p['w']]
        while todo:
            g = todo.pop(0)
            text = ' '.join(w[2] for w in g)
            if len(text) > lim:
                cuts = [j for j in range(1, len(g)) if not _together(g[j - 1][2], g[j][2]) and not (_bare(g[j - 1][2]) and g[j - 1][2].lower() in LINK)]
                if cuts:
                    size = lambda q: len(' '.join(w[2] for w in q))
                    j = min(cuts, key=lambda j: max(size(g[:j]), size(g[j:])) - (0 if _bare(g[j - 1][2]) else 6))
                    todo[:0] = [g[:j], g[j:]]
                    continue
            out.append({'s': min(p['s'], g[0][0] / 1000.0) if g[0] is p['w'][0] else g[0][0] / 1000.0, 'w': g, 'end': p['s'] + p['d']})
    for a, b in zip(out, out[1:] + [None]):
        last = a['w'][-1][1] / 1000.0
        a['d'] = max(last, min(a.pop('end'), b['s'] if b else 1e9)) - a['s']
    return out


def chain(pages):
    """A page followed soon by the next holds until it starts, so the plate never blinks at a page change."""
    P = [dict(p) for p in pages]
    for a, b in zip(P, P[1:]):
        if 0 < b['s'] - (a['s'] + a['d']) < CAP['time']['close_gaps_under']:
            a['d'] = b['s'] - a['s']
    return P


# ---- drawing -------------------------------------------------------------------------------------------------------------
def _alpha(i, P, t):
    T, p, a = CAP['time'], P[i], 1.0
    end = p['s'] + p['d']
    if i == 0 or p['s'] - (P[i - 1]['s'] + P[i - 1]['d']) > T['fade_only_beside_silence_over']:
        a = min(a, (t - p['s']) / T['fade'])
    if i + 1 == len(P) or P[i + 1]['s'] - end > T['fade_only_beside_silence_over']:
        a = min(a, (end - t) / T['fade'])
    return max(0.0, min(1.0, a))


def draw(arr, t, pages):
    """The frame with the caption of film second t."""
    i = next((i for i, p in enumerate(pages) if p['s'] <= t < p['s'] + p['d']), None)
    a = 0.0 if i is None else _alpha(i, pages, t)
    if a <= 0.004:
        return arr
    F, C, L, U, S, B = CAP['font'], CAP['color'], CAP['plate'], CAP['underline'], CAP['shadow'], CAP['place']
    H, W = arr.shape[:2]
    k = W / 1920.0
    f = font(F['file'], int(round(F['size'] * k)))
    sp, ms, st = f.getlength(' '), t * 1000.0, []
    for m0, m1, w in pages[i]['w']:
        st.append((w, 'spoken' if ms >= m1 else 'current' if ms >= m0 else 'next', (ms - m0) / max(1.0, m1 - m0)))
    wid = [f.getlength(w) for w, _, _ in st]
    lines, lw = [[]], 0.0
    for j, wd in enumerate(wid):
        if lines[-1] and lw + sp + wd > B['max_width'] * k:
            lines.append([j])
            lw = wd
        else:
            lw += wd + (sp if lines[-1] else 0)
            lines[-1].append(j)
    asc, desc = f.getmetrics()
    lh, px, py = int((asc + desc) * F['line_height']), int(L['pad_x'] * k), int(L['pad_y'] * k)
    lwid = [sum(wid[j] for j in q) + sp * (len(q) - 1) for q in lines]
    bw, bh = max(lwid) + 2 * px, lh * len(lines) + 2 * py + int(L['extra_bottom'] * k)
    x0, y1 = (W - bw) / 2, H - int(B['bottom'] * k)
    y0, r, m = y1 - bh, int(L['radius'] * k), int((S['blur'] * 4 + S['dy']) * k)
    ox, oy = max(0, int(x0) - m), max(0, int(y0) - m)                                # only the caption's own part of the frame
    ex, ey = min(W, int(x0 + bw) + m), H
    im = Image.fromarray(arr[oy:ey, ox:ex]).convert('RGBA')
    X, Y = x0 - ox, y0 - oy
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((X, Y + S['dy'] * k, X + bw, Y + bh + S['dy'] * k), radius=r, fill=(0, 0, 0, int(round(S['opacity'] * 255) * a)))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(S['blur'] * k)))
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.rounded_rectangle((X, Y, X + bw, Y + bh), radius=r, fill=rgb(L['fill']) + (int(255 * L['opacity'] * a),), outline=rgb(L['hairline']) + (int(round(L['hairline_opacity'] * 255) * a),),
                        width=max(1, int(L['hairline_width'] * k)))
    for li, q in enumerate(lines):
        x, y = (W - lwid[li]) / 2 - ox, Y + py + li * lh
        for j in q:
            w, s, u = st[j]
            d.text((x, y), w, font=f, fill=rgb(C[s]) + (int(255 * a),))
            if s == 'current':
                e = 1 - (1 - min(1.0, u / U['grows_in'])) ** 3
                uy = y + asc + int(U['offset'] * k)
                d.rounded_rectangle((x, uy, x + wid[j] * e, uy + max(2, int(U['height'] * k))), radius=int(U['height'] * k / 2), fill=rgb(C['current']) + (int(round(U['opacity'] * 255) * a),))
            x += wid[j] + sp
    out = arr.copy()
    out[oy:ey, ox:ex] = np.asarray(Image.alpha_composite(im, ov).convert('RGB'))
    return out


def draw_tag(arr, t, tags):
    """The frame with the source label of film second t: two lines, or one where the picture has lettering just below."""
    F, C, L, B = TAG['font'], TAG['color'], TAG['plate'], TAG['place']
    H, W = arr.shape[:2]
    k = W / 1920.0
    for q in tags:
        if not q[0] <= t < q[1]:
            continue
        al = min(1.0, (t - q[0]) / TAG['time']['fade'], (q[1] - t) / TAG['time']['fade'])
        if al <= 0.004:
            continue
        kind, note, one = q[2], q[3], len(q) > 4 and bool(q[4])
        ft, fn, tr = font(F['file'], int(round(F['kind_size'] * k))), font(F['file'], int(round(F['source_size'] * k))), F['kind_tracking'] * k
        tw = sum(ft.getlength(c) + tr for c in kind) - tr
        px, x0, y0 = L['pad_x'] * k, B['left'] * k, (B['one_line_top'] if one else B['top']) * k
        w = 2 * px + 38 * k + tw + 24 * k + fn.getlength(note) if one else max(tw + 38 * k, fn.getlength(note)) + 2 * px
        h = (B['one_line_height'] if one else B['height']) * k
        ey, ex = min(H, int(y0 + h) + 4), min(W, int(x0 + w) + 4)
        im = Image.fromarray(arr[:ey, :ex]).convert('RGBA')
        ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        g = rgb(C.get(kind, C['RECORD'])) + (int(255 * al),)
        d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=int(L['radius'] * k), fill=rgb(L['fill']) + (int(round(L['opacity'] * 255) * al),),
                            outline=rgb(L['hairline']) + (int(round(L['hairline_opacity'] * 255) * al),), width=max(1, int(L['hairline_width'] * k)))
        bar = y0 + 27 * k if one else y0 + (L['pad_y'] + 15) * k
        d.rounded_rectangle((x0 + px, bar, x0 + px + 25 * k, bar + 5 * k), radius=int(2 * k), fill=g)
        x = x0 + px + 38 * k
        at = dict(anchor='ls') if one else {}
        base = y0 + 42 * k if one else y0 + (L['pad_y'] - 2) * k
        for c in kind:
            d.text((x, base), c, font=ft, fill=g, **at)
            x += ft.getlength(c) + tr
        d.text((x - tr + 24 * k, base) if one else (x0 + px, y0 + (L['pad_y'] + 36) * k), note, font=fn, fill=rgb(C['source']) + (int(255 * al),), **at)
        arr = arr.copy()
        arr[:ey, :ex] = np.asarray(Image.alpha_composite(im, ov).convert('RGB'))
    return arr


def sample(out, W=2560):
    H = W * 9 // 16
    half = [np.full((H, W // 2, 3), c, np.uint8) for c in ((232, 226, 214), (22, 27, 36))]
    words = 'The median new home cost about 4.8 years of income.'.split()
    page = [{'s': 0.0, 'd': 4.0, 'w': [[300 * i, 300 * i + 300, w] for i, w in enumerate(words)]}]
    fr = draw_tag(np.hstack(half), 1.9, [(0, 4, 'MEASURED', 'Median new-home price in years of median household income  \u00b7  Census')])
    Image.fromarray(draw(fr, 1.9, page)).save(out, quality=92)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'sample':
        sample(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 2560)
    else:
        print(__doc__)
