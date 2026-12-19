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
FADE = 0.12          # seconds; used only next to a silence of more than GAP
GAP = 0.25
_P = None


LAST = 84.50          # the revised opening cuts the narration here: no page that starts later is shown


def pages():
    global _P
    if _P is None:
        _P = [p for p in json.load(open(CAPS)) if p['s'] < LAST]
    return _P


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
    d.rounded_rectangle((x0, y0, x0 + bw, y1), radius=r, fill=PLATE + (int(255 * PLATE_A * a),),
                        outline=HAIR + (int(46 * a),), width=max(1, int(1.5 * k)))
    for li, L in enumerate(lines):
        x, y = (W - lwid[li]) / 2, y0 + pady + li * lh
        for j in L:
            w, s, u = st[j]
            col, al = (GOLD, 1.0) if s == 'current' else (TEXT, 1.0 if s == 'spoken' else DIM)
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
