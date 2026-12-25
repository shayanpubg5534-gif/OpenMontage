#!/usr/bin/env python3
"""evidence.py BEFORE.mp4 AFTER.mp4 OUTDIR: before-and-after sheets taken from two finished films, for the user's review.

Each row is one correction: the same film time in the film before the pass and in the film after it, read from the
exported files (never from test stills), with the time and what changed. The list below is the December 25, 2026 pass."""
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'fonts')
W, H, PAD, TOP, HEAD = 940, 529, 20, 64, 84
SW, SH = 420, 236
# a change is shown as six moments of it: the upper row before the pass, the lower row after it
STRIPS = {
    'evidence_1_transitions': ('Corrected transitions', [
        ('4.8 leaves with 1987; the sign is blank; then 2025, then 5.8', [598.30, 598.57, 598.77, 599.00, 599.30, 599.60]),
        ('9.5 changes once, to 11.5, as the ONE EARNER block lands and the household label changes', [919.00, 919.40, 919.73, 919.87, 920.00, 920.33]),
        ('About 19% appears under 1970 as it is spoken; 41% stays under 1981', [308.00, 312.00, 316.50, 318.50, 320.00, 322.50]),
        ('1970 leaves with its 2.7; no years or values run past until 2008 arrives', [846.90, 847.10, 848.00, 849.00, 850.00, 851.50]),
        ("2020's 20.5% leaves before 2021 is spoken", [401.00, 402.33, 402.70, 403.33, 405.00, 407.40]),
    ]),
    'evidence_5_one_frame_steps': ('Things that jumped or vanished in one frame', [
        ('10:32, the 1975 sign lifts away before 2025 comes down', [631.70, 631.83, 631.97, 632.07, 632.33, 632.60]),
        ('5:26, the stamp prints three years without dropping back between them', [324.73, 325.07, 325.13, 325.60, 325.90, 326.30]),
        ('4:48, the 41% sign and its coupons leave with the light of 1981', [288.50, 288.57, 288.63, 288.70, 288.77, 288.87]),
        ('12:43, the two people dissolve as the years run back to 2011', [763.00, 763.13, 763.20, 763.27, 763.33, 763.50]),
    ]),
}
STRIPS['evidence_6_movement'] = ('Movement', [
    ('0:08, the first shot fades out in one even fall in brightness', [8.55, 8.65, 8.72, 8.78, 8.84, 8.92]),
    ('0:54, the walk past the mailbox: longer on the path, an even stride, less bobbing', [54.70, 55.00, 55.30, 55.60, 55.90, 56.20]),
    ('11:41, six different buyers and renters walk in with offers and leases, and raise them', [701.50, 702.30, 703.20, 704.00, 704.80, 706.00]),
    ('8:20, the homeowner sets the box down and sits on it', [500.60, 501.30, 501.90, 502.60, 503.40, 504.70]),
])
INK, DIM, PAPER = (28, 30, 36), (96, 100, 110), (246, 244, 239)
# sheet: (title, [(film time in seconds, what changed)])
SHEETS = {
    'evidence_2_comparisons': ('Figures beside their own year', [
        (318.90, 'Price and rate stand under the 1970 sign, clear of 1981'),
        (320.20, 'About 19% is on the 1970 sign as it is spoken; 41% stays on 1981'),
        (575.00, 'The 1987 and 2025 clocks stand together, one under the other'),
        (127.80, 'The garage label is clear of the dashed 1981 outline'),
    ]),
    'evidence_3_people_a': ('Supporting characters', [
        (498.20, 'The homeowner carries the box from below; the key hangs from his hand'),
        (504.70, 'He sits on the box, feet planted'),
        (513.00, 'Six buyers at one FOR SALE sign, all drawn like the couple'),
        (176.20, 'One paycheck: hands, envelope and jacket'),
    ]),
    'evidence_4_people_b': ('Supporting characters', [
        (593.40, 'The one-income woman, met up close'),
        (604.50, 'The view opens out as the tower grows'),
        (490.20, 'The passer-by on the night street'),
        (757.60, 'The people on the street at 12:37'),
    ]),
    'evidence_7_people_c': ('Supporting characters', [
        (612.00, 'Ten people standing for 100 young households; about four in ten have a key'),
        (664.00, 'The building crew'),
        (775.00, 'The buyer at the foreclosed homes, with the keys'),
        (838.00, 'The resident and the repair worker'),
    ]),
}


def grab(film, t):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.4f' % (t - 1 / 120), '-i', film, '-frames:v', '1', '-vf', 'scale=%d:%d:flags=lanczos' % (W, H),
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return Image.frombytes('RGB', (W, H), r)


def strips(before, after, out, big, mid, small):
    for name, (title, rows) in STRIPS.items():
        g = Image.new('RGB', (6 * SW + 9 * PAD, HEAD + len(rows) * (2 * SH + TOP + 2 * PAD)), PAPER)
        d = ImageDraw.Draw(g)
        d.text((PAD, 20), title, font=big, fill=INK)
        d.text((3 * SW + 6 * PAD, 30), 'Upper row: before. Lower row: after. Same film times.', font=small, fill=DIM)
        y = HEAD
        for what, ts in rows:
            d.text((PAD, y + 14), what, font=mid, fill=INK)
            for r, film in enumerate((before, after)):
                for c, t in enumerate(ts):
                    x, yy = PAD + c * (SW + PAD + 8), y + TOP - 8 + r * (SH + 8)
                    g.paste(grab(film, t).resize((SW, SH), Image.LANCZOS), (x, yy))
                    if r == 0:
                        d.rectangle((x, yy, x + 118, yy + 30), fill=PAPER)
                        d.text((x + 6, yy), '%d:%05.2f' % (int(t) // 60, t % 60), font=small, fill=INK)
            y += 2 * SH + TOP + 2 * PAD
        g.save(os.path.join(out, name + '.jpg'), quality=88)
        print(name, g.size)


def main(before, after, out):
    os.makedirs(out, exist_ok=True)
    f = lambda n, s: ImageFont.truetype(os.path.join(FONTS, n), s)
    big, mid, small = f('Inter-SemiBold.otf', 40), f('Inter-SemiBold.otf', 27), f('Inter-Medium.otf', 26)
    strips(before, after, out, big, mid, small)
    for name, (title, rows) in SHEETS.items():
        g = Image.new('RGB', (2 * W + 3 * PAD, HEAD + len(rows) * (H + TOP + PAD)), PAPER)
        d = ImageDraw.Draw(g)
        d.text((PAD, 20), title, font=big, fill=INK)
        d.text((W + 2 * PAD, 30), 'Left: before. Right: after.', font=small, fill=DIM)
        y = HEAD
        for t, what in rows:
            lab = '%d:%05.2f' % (int(t) // 60, t % 60)
            d.text((PAD, y + 14), lab, font=mid, fill=INK)
            d.text((PAD + 140, y + 15), what, font=small, fill=INK)
            g.paste(grab(before, t), (PAD, y + TOP - 8))
            g.paste(grab(after, t), (W + 2 * PAD, y + TOP - 8))
            y += H + TOP + PAD
        g.save(os.path.join(out, name + '.jpg'), quality=88)
        print(name, g.size)


if __name__ == '__main__':
    main(*sys.argv[1:4])
