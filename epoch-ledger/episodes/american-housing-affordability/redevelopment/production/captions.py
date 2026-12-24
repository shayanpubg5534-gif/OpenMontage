#!/usr/bin/env python3
"""Narration captions with spoken-word highlighting, drawn onto finished frames (production copy of handover/captions.py,
used at the approved 52 px; pages that start after the opening's last narration are left out).

The look is the channel's approved caption (epoch-ledger/STANDARD.md, Captions; epoch-ledger/config/production.json):
Inter Bold, a navy plate rgba(20,33,61,0.82), text #F8FAFC, the word being spoken in gold #f2c66d, pages of at most
six or seven words. The pages and word times are the locked ones in phase8/narration_r52/data/caps.json (421 pages,
word times in milliseconds of film time), so nothing here re-times the narration.

Refinements proposed for the light-table film, all optional:
  - words not yet spoken at 55 % so the eye knows where the voice is going;
  - a short gold underline that grows under the word being spoken, so the highlight does not rely on colour alone;
  - a warm hairline on the plate and a soft shadow, so the plate sits on the picture like a paper label;
  - the plate fades only after a silence; consecutive pages cut, so fast speech never flickers.

    captions.py page FILM_T                           print the page and the state of each word at film second FILM_T
    captions.py still VIDEO CLIP_T FILM_T OUT [SIZE]  draw the caption for FILM_T on the frame at CLIP_T of VIDEO
    captions.py demo OUTDIR                           the review frames used in the handover (pilot frames, 46 and 52 px)
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.abspath(os.path.join(HERE, '..', '..'))                  # production/ sits beside handover/, so EP is the same
CAPS = os.path.join(EP, 'phase8', 'narration_r52', 'data', 'caps.json')
FONT = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'          # Debian/Ubuntu package fonts-inter (SIL OFL 1.1)
PLATE, PLATE_A = (20, 33, 61), 0.82
TEXT, GOLD, HAIR = (248, 250, 252), (242, 198, 109), (246, 238, 222)
DIM = 0.55
# Dec 22, for the user's phone-reading note: same 52 px type, gold word and timing; upcoming words brighter, plate deeper.
# Off until approved for the whole film; improve/ turns it on.
READABLE = False
PLATE_R, PLATE_RA, NEXT_R = (11, 19, 40), 0.94, (205, 213, 226)
FADE = 0.12          # seconds; used only next to a silence of more than GAP
GAP = 0.25
_P = None


LAST = 84.50          # the revised opening cuts the narration here: no page that starts later is shown

# Section A r2 (user notes of 2026-12-20): the locked pages are regrouped so a number stays with its unit or year and a
# page does not end on "the" or "in", and the two incomes get their dollar signs like every other amount in the film.
# Only the grouping and those two spellings change; every word keeps its locked start and end time.
# (first page, last page, the new pages that replace them, word for word)
REBREAK = [
    (6, 9, ['a year,', 'put toward 20% down', 'on the median new home,', 'in 2025.']),
    (12, 14, ['Yet the math for 1981 gives', 'a heavier monthly payment', 'than in 2025,']),
    (17, 18, ['But the house itself cost', 'those buyers less of their income,']),
    (20, 21, ['their down payment came', 'more than two years sooner.']),
    (24, 25, ['from the monthly payment', 'toward the door itself:']),
    (28, 29, ['that door has hardly moved', 'in nearly 40 years.']),
    (31, 32, ["It doesn't measure how long", 'people actually saved.']),
    (35, 36, ['Household income here means', 'everyone in the household combined.']),
    (43, 44, ['and the median household earned', 'under $9,000 a year.']),
    (45, 46, ['Save a tenth of that each year,']),
    (51, 51, ['against a household income of about $87,000.']),
    (52, 53, ['The clock reads nine and a half years.']),
    (56, 58, ['New homes grew from about', 'fifteen hundred and sixty square feet', 'in 1981 to over 2,500 by 2014.']),
    (60, 62, ['yet from 2020 to 2025', 'the median price per square foot', 'still rose nearly 38%.']),
    (64, 65, ["a new home's price reflects", 'what it costs to build,']),
    (69, 70, ['Any of those can push the price up,']),
    (74, 75, ['2.7 years of household income', 'in 1970,']),
    (79, 80, ['For a man earning', 'the median full-time pay,']),
    (81, 83, ['it more than doubled, from 5.2 years', 'to 11 and a half.']),
    (86, 87, ['it was already 8.8 years', 'in 1970,']),
    (89, 90, ['So the number of paychecks', 'under one roof changes the answer,']),
    (91, 92, ['and that is where', 'the household from the opening comes in.']),
    (95, 96, ['the early eighties look like', 'an easier time to buy than 2025.']),
]
RESPELL = {'9,000': '$9,000', '87,000.': '$87,000.'}


def rebreak(P):
    """The locked pages with REBREAK applied. A new page starts at its first word (never before the page it follows) and
    holds until 30 ms before the next one; the last page of a group keeps the group's original end."""
    out, done = [], 0
    for i0, i1, texts in REBREAK:
        out += P[done:i0]
        words = [list(w) for p in P[i0:i1 + 1] for w in p['w']]
        end = P[i1]['s'] + P[i1]['d']
        toks = [t for x in texts for t in x.split(' ')]
        assert len(toks) == len(words), (i0, texts)
        for w, t in zip(words, toks):
            assert t == w[2] or RESPELL.get(w[2]) == t, (i0, w[2], t)
            w[2] = t
        new, k = [], 0
        for x in texts:
            n = len(x.split(' '))
            s = P[i0]['s'] if not new else max(words[k][0] / 1000.0, new[-1]['s'] + 0.05)
            new.append({'s': round(s, 3), 'w': words[k:k + n]})
            k += n
        for a, b in zip(new, new[1:]):
            a['d'] = round(b['s'] - 0.03 - a['s'], 3)
        new[-1]['d'] = round(end - new[-1]['s'], 3)
        out += new
        done = i1 + 1
    return out + P[done:]


# Chapters 2 to 6 (from 220.87 s) get the same two rules as Section A's r2 pages, applied by rule instead of by hand: a
# page does not end on a small linking word (the, in, of, a, and ...) unless punctuation closes it, and a number stays with
# its unit. Every word keeps its locked start and end time; only where the pages break changes.
B_FROM = 220.8
LINK = {'the', 'a', 'an', 'in', 'of', 'to', 'and', 'from', 'at', 'by', 'for', 'on', 'with', 'than', 'that', 'as', 'or', 'into',
        'is', 'was', 'their', 'your', 'its', 'his', 'her', 'our', 'but', 'about', 'over', 'under', 'nearly', 'almost'}
UNIT = {'years', 'year', 'percent', 'million', 'thousand', 'dollars', 'times', 'months', 'homes', 'households', 'square'}
MAXC = 46


def _bare(w):
    return w[-1] not in '.,;:?!'


def _ends_badly(ws, nxt):
    last = ws[-1][2]
    if _bare(last) and last.lower() in LINK:
        return True
    return bool(nxt) and _bare(last) and any(c.isdigit() for c in last) and nxt[0][2].lower().strip('.,;:') in UNIT


def _text(ws):
    return ' '.join(w[2] for w in ws)


def _split(ws):
    """Two pages from one that grew too long: the break that leaves neither half ending badly, shortest longer half."""
    best = None
    for j in range(1, len(ws)):
        if _ends_badly(ws[:j], ws[j:]):
            continue
        score = max(len(_text(ws[:j])), len(_text(ws[j:]))) - (6 if not _bare(ws[j - 1][2]) else 0)
        if best is None or score < best[0]:
            best = (score, j)
    return [ws] if best is None else [ws[:best[1]], ws[best[1]:]]


def repage(P):
    head = [p for p in P if p['s'] < B_FROM]
    tail = [p for p in P if p['s'] >= B_FROM]
    ends = {(p['w'][-1][0], p['w'][-1][1]): p['s'] + p['d'] for p in tail}      # each original page's own end
    starts = {(p['w'][0][0], p['w'][0][1]): p['s'] for p in tail}
    groups = [[list(w) for w in p['w']] for p in tail]
    for i in range(len(groups) - 1):
        while len(groups[i]) > 1 and _ends_badly(groups[i], groups[i + 1]):
            groups[i + 1].insert(0, groups[i].pop())
    out = []
    for g in groups:
        out += _split(g) if len(_text(g)) > MAXC else [g]
    new = []
    for g in out:
        k0 = (g[0][0], g[0][1])
        new.append({'s': round(starts.get(k0, g[0][0] / 1000.0), 3), 'w': g})
    for a, b in zip(new, new[1:]):
        end = ends.get((a['w'][-1][0], a['w'][-1][1]), b['s'] - 0.03)
        a['d'] = round(max(a['w'][-1][1] / 1000.0, min(end, b['s'] - 0.03)) - a['s'], 3)
    new[-1]['d'] = round(ends[(new[-1]['w'][-1][0], new[-1]['w'][-1][1])] - new[-1]['s'], 3)
    return head + new


# December 22, refinement: a number is never parted from what it counts, anywhere in the film ("17 and a half percent",
# "20 and a half percent", "more than 11 times"). Only the breaks move; every word keeps its locked times.
# Chapter 1's pages were set by hand (REBREAK) and stay.
NUMW = {'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fifteen', 'twenty', 'thirty', 'forty', 'fifty', 'hundred', 'thousand',
        'million', 'billion'}
COUNT = UNIT | {'half', 'and', 'point', 'percentage', 'points', 'hundred', 'thousand', 'million', 'billion', 'foot', 'feet', 'new', 'more', 'fewer', 'out', 'metro', 'metropolitan', 'decades', 'houses',
                'investors', 'incomes', 'paychecks', 'regions', 'or', 'to', 'companies', 'areas', 'metros', 'earners'}
LEAD = {'about', 'nearly', 'almost', 'over', 'under', 'than', 'roughly', 'around', 'to', 'from', 'in', 'at', 'since', 'by', 'of', 'just', 'only', 'or', 'least'}


def _num(w):
    q = w.lower().strip('.,;:?!$%')
    return any(c.isdigit() for c in q) or q in NUMW


def _bound(ws, j):
    """Must words j and j + 1 stay on one page?"""
    if j < 0 or j + 1 >= len(ws):
        return False
    a, b = ws[j][2], ws[j + 1][2]
    la, lb = a.lower(), b.lower().strip('.,;:?!')
    if not _bare(a):
        return False
    c = ws[j + 2][2].lower().strip('.,;:?!') if j + 2 < len(ws) else ''
    d = ws[j + 3][2].lower().strip('.,;:?!') if j + 3 < len(ws) else ''
    if _num(a):
        if lb == 'and':
            return c == 'a' and d == 'half' or _num(c)
        if lb in ('to', 'or'):
            return False
        return lb in COUNT or _num(b)
    if la == 'and' and lb == 'a' and c == 'half' and j > 0 and _num(ws[j - 1][2]):
        return True
    if la == 'a' and lb == 'half' and j > 1 and _num(ws[j - 2][2]):
        return True
    if la == 'half' and lb in UNIT:
        return True
    if la in LEAD and _num(b):
        return True
    if la == 'a' and lb in ('year', 'month') and j > 0 and '$' in ws[j - 1][2]:
        return True
    return False


def hold_numbers(P):
    """Re-breaks the neighborhood of every page break that parts a number from its unit."""
    P = [dict(p, w=[list(w) for w in p['w']]) for p in P]
    ws = [w for p in P for w in p['w']]                                          # the transcript's stray comma in "17, and a half" would part them
    for a, *r in zip(ws, ws[1:], ws[2:], ws[3:]):
        if a[2].endswith(',') and _num(a[2]) and a[0] >= B_FROM * 1000 and [x[2].lower().strip('.,;:?!') for x in r] == ['and', 'a', 'half']:
            a[2] = a[2][:-1]
    ends = {tuple(p['w'][-1][:2]): p['s'] + p['d'] for p in P}
    starts = {tuple(p['w'][0][:2]): p['s'] for p in P}
    i = 0
    while i + 1 < len(P):
        a, b = P[i]['w'], P[i + 1]['w']
        both = a + b
        gap = b[0][0] - a[-1][1]
        if gap > 700 or P[i]['s'] < B_FROM or not _bound(both, len(a) - 1):
            i += 1
            continue
        best = None
        n = len(both)
        for m in (1, 2, 3):
            cuts = [()] if m == 1 else [(x,) for x in range(1, n)] if m == 2 else [(x, y) for x in range(1, n - 1) for y in range(x + 1, n)]
            for c in cuts:
                e = [0, *c, n]
                seg = [both[p:q] for p, q in zip(e, e[1:])]
                if any(_bound(both, x - 1) for x in c):
                    continue
                L = [len(_text(g)) for g in seg]
                if max(L) > MAXC + 4:
                    continue
                cost = max(L) - 0.4 * min(L) + 9 * (m - 1) + sum(14 for g, h in zip(seg, seg[1:]) if _ends_badly(g, h)) - sum(7 for g in seg[:-1] if not _bare(g[-1][2])) + sum(12 for g in seg if len(_text(g)) < 9)
                if best is None or cost < best[0]:
                    best = (cost, seg)
        if best is None:
            i += 1
            continue
        new = [dict(P[i], w=g) for g in best[1]]
        P[i:i + 2] = new
        i = max(0, i - 1) if len(new) < 2 or new[0]['w'][-1] != a[-1] else i + 1
    for p in P:
        k = tuple(p['w'][0][:2])
        p['s'] = starts.get(k, round(p['w'][0][0] / 1000.0, 3))
    for a, b in zip(P, P[1:]):
        end = ends.get(tuple(a['w'][-1][:2]), b['s'] - 0.03)
        a['d'] = round(max(a['w'][-1][1] / 1000.0, min(end, b['s'] - 0.03)) - a['s'], 3)
    P[-1]['d'] = ends[tuple(P[-1]['w'][-1][:2])] - P[-1]['s']
    return P


# December 24: five pages were on screen for 0.27 to 0.63 s, too short to read. Each joins the page it belongs to in the
# sentence (both pages named by their words); every word keeps its locked times.
JOIN = [('a tenth of median household income', 'a year,'), ('a price under three years', 'of income,'), ('fewer existing homes come up', 'for sale,'),
        ('Now,', 'the household with two paychecks.'), ('That year,', 'for households with two earners,')]


def join_short(P):
    out = []
    for p in P:
        k = (_text(out[-1]['w']), _text(p['w'])) if out else None
        if k in JOIN and p['s'] - (out[-1]['s'] + out[-1]['d']) < 0.7:
            q = out[-1]
            out[-1] = dict(q, w=q['w'] + p['w'], d=round(p['s'] + p['d'] - q['s'], 3))
        else:
            out.append(p)
    return out


def pages():
    global _P
    if _P is None:
        _P = chain([p for p in join_short(hold_numbers(repage(rebreak(json.load(open(CAPS)))))) if p['s'] < LAST])
    return _P


CHAIN = 0.4   # s: a page followed this soon by the next one holds until it starts (no blank frames at page changes)


def chain(P):
    """Closes short gaps between consecutive pages. With the boxed caption style a gap of one to a few frames reads as
    the box blinking off (the film's transient scan of Dec 21 found it at most page changes); words and start times are
    unchanged, only the earlier page's end moves to the next page's start."""
    for a, b in zip(P, P[1:]):
        g = b['s'] - (a['s'] + a['d'])
        if 0 < g < CHAIN:
            a['d'] = b['s'] - a['s']           # exact (unrounded), so no frame time can fall between the two
    return P


def page_at(t):
    P = pages()
    for i, p in enumerate(P):
        if p['s'] <= t < p['s'] + p['d']:
            return i, p
    return None, None


def states(p, t):
    """[(word, 'spoken' | 'current' | 'next', progress through the current word)]"""
    ms, out = t * 1000.0, []
    for a, b, w in p['w']:
        if ms >= b:
            out.append((w, 'spoken', 1.0))
        elif ms >= a:
            out.append((w, 'current', (ms - a) / max(1.0, b - a)))
        else:
            out.append((w, 'next', 0.0))
    return out


def plate_alpha(i, p, t):
    P, a = pages(), 1.0
    prev_end = P[i - 1]['s'] + P[i - 1]['d'] if i > 0 else -1e9
    next_start = P[i + 1]['s'] if i + 1 < len(P) else 1e9
    end = p['s'] + p['d']
    if p['s'] - prev_end > GAP:
        a = min(a, (t - p['s']) / FADE)
    if next_start - end > GAP:
        a = min(a, (end - t) / FADE)
    return max(0.0, min(1.0, a))


def draw(arr, t, size=46):
    """arr: uint8 (H, W, 3) frame; t: film second. Returns the frame with the caption, or arr if nobody speaks."""
    i, p = page_at(t)
    if p is None:
        return arr
    a = plate_alpha(i, p, t)
    if a <= 0.004:
        return arr
    im = Image.fromarray(arr).convert('RGBA')
    W, H = im.size
    k = W / 1920.0
    f = ImageFont.truetype(FONT, int(round(size * k)))
    sp = f.getlength(' ')
    st = states(p, t)
    wid = [f.getlength(w) for w, _, _ in st]
    lines, lw, maxw = [[]], 0.0, 1500 * k
    for j, wd in enumerate(wid):
        add = wd if not lines[-1] else sp + wd
        if lines[-1] and lw + add > maxw:
            lines.append([j])
            lw = wd
        else:
            lines[-1].append(j)
            lw += add
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * 1.10)
    padx, pady = int(28 * k), int(13 * k)
    lwid = [sum(wid[j] for j in L) + sp * (len(L) - 1) for L in lines]
    bw, bh = max(lwid) + 2 * padx, lh * len(lines) + 2 * pady + int(4 * k)
    x0, y1 = (W - bw) / 2, H - int(60 * k)
    y0 = y1 - bh
    r = int(14 * k)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 6 * k, x0 + bw, y1 + 6 * k), radius=r, fill=(0, 0, 0, int(105 * a)))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10 * k)))
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    plate, pa = (PLATE_R, PLATE_RA) if READABLE else (PLATE, PLATE_A)
    d.rounded_rectangle((x0, y0, x0 + bw, y1), radius=r, fill=plate + (int(255 * pa * a),),
                        outline=HAIR + (int((70 if READABLE else 46) * a),), width=max(1, int(1.5 * k)))
    for li, L in enumerate(lines):
        x, y = (W - lwid[li]) / 2, y0 + pady + li * lh
        for j in L:
            w, s, u = st[j]
            col, al = (GOLD, 1.0) if s == 'current' else (TEXT, 1.0 if s == 'spoken' else DIM)
            if READABLE and s == 'next':
                col, al = NEXT_R, 1.0
            d.text((x, y), w, font=f, fill=col + (int(255 * al * a),))
            if s == 'current':
                e = 1 - (1 - min(1.0, u * 3)) ** 3                     # grows in the first third of the word
                uy = y + asc + int(6 * k)
                d.rounded_rectangle((x, uy, x + wid[j] * e, uy + max(2, int(3 * k))), radius=int(1.5 * k), fill=GOLD + (int(225 * a),))
            x += wid[j] + sp
    return np.asarray(Image.alpha_composite(im, ov).convert('RGB'))


def grab(video, clip_t, w=1920, h=1080):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', video, '-ss', '%.3f' % clip_t, '-frames:v', '1', '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 3)


def demo(out):
    """Four pilot frames with the caption at the approved 46 px, a full-size frame, and phone-width strips at 46 and 52 px."""
    pj = '/home/user/OpenMontage/projects/american-housing-affordability/redevelopment/pilot/'
    A, B, B0 = pj + 'EP006_pilot_A_opening_60s.mp4', pj + 'EP006_pilot_B_sheet_of_one_hundred.mp4', 274.30
    shots = [(A, 14.0, 14.0), (A, 45.2, 45.2), (B, 286.6 - B0, 286.6), (B, 293.2 - B0, 293.2)]
    os.makedirs(out, exist_ok=True)
    frames = [(grab(v, c), ft) for v, c, ft in shots]
    full = [Image.fromarray(draw(fr, ft, 46)) for fr, ft in frames]
    full[0].save(os.path.join(out, 'captions_1080_opening_14s.jpg'), quality=90)
    sheet = Image.new('RGB', (1920, 1080))
    for n, im in enumerate(full):
        sheet.paste(im.resize((960, 540), Image.LANCZOS), ((n % 2) * 960, (n // 2) * 540))
    sheet.save(os.path.join(out, 'captions_contact.jpg'), quality=88)
    strip = Image.new('RGB', (412 * 2 + 12, 232 * 2 + 12), (255, 255, 255))
    for row, (fr, ft) in enumerate([frames[0], frames[2]]):
        for col, size in enumerate((46, 52)):
            strip.paste(Image.fromarray(draw(fr, ft, size)).resize((412, 232), Image.LANCZOS), (col * 424, row * 244))
    strip.save(os.path.join(out, 'captions_phone_46_vs_52.png'))
    print('wrote', out)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'page':
        t = float(sys.argv[2])
        i, p = page_at(t)
        print('no caption' if p is None else 'page %d  %s' % (i, '  '.join('%s[%s]' % (w, s[0]) for w, s, _ in states(p, t))))
    elif cmd == 'still':
        v, ct, ft, out = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
        Image.fromarray(draw(grab(v, ct), ft, int(sys.argv[6]) if len(sys.argv) > 6 else 46)).save(out, quality=90)
    elif cmd == 'demo':
        demo(sys.argv[2])
