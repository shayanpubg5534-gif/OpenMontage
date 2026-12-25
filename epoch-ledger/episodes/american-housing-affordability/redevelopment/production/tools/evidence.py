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
INK, DIM, PAPER = (28, 30, 36), (96, 100, 110), (246, 244, 239)
# sheet: (title, [(film time in seconds, what changed)])
SHEETS = {
    'evidence_1_transitions': ('Corrected transitions', [
        (599.10, 'The sign goes blank while the year changes; 4.8 never stands beside 2025'),
        (846.60, 'The three-year stack leaves with its own label before the next one arrives'),
        (919.00, 'ONE EARNER arrives first: the clock is still 9.5 and has not begun to count'),
        (920.10, 'The clock changes once, from 9.5 to 11.5, when the last block lands'),
    ]),
    'evidence_2_comparisons': ('Figures beside their own year', [
        (318.90, 'Price and rate stand under the 1970 sign, clear of 1981'),
        (320.20, 'About 19% is on the 1970 sign as it is spoken; 41% stays on 1981'),
        (58.60, 'The 1987 and 2025 doors are both on screen for the comparison'),
        (127.80, 'The garage label is clear of the dashed 1981 outline'),
    ]),
    'evidence_3_people_a': ('Supporting characters', [
        (498.20, 'The homeowner carries the box with both hands; the key hangs from one'),
        (504.70, 'He sits on the box, feet planted'),
        (511.60, 'Buyers and renters: six different people on the leads\' construction'),
        (176.20, 'One paycheck: hands, envelope and jacket'),
    ]),
    'evidence_4_people_b': ('Supporting characters', [
        (593.40, 'The one-income woman, met up close'),
        (604.50, 'The view opens out as the tower grows'),
        (490.20, 'The passer-by on the night street'),
        (757.60, 'The people on the street at 12:37'),
    ]),
}


def grab(film, t):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.4f' % (t - 1 / 120), '-i', film, '-frames:v', '1', '-vf', 'scale=%d:%d:flags=lanczos' % (W, H),
                        '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return Image.frombytes('RGB', (W, H), r)


def main(before, after, out):
    os.makedirs(out, exist_ok=True)
    f = lambda n, s: ImageFont.truetype(os.path.join(FONTS, n), s)
    big, mid, small = f('Inter-SemiBold.otf', 40), f('Inter-SemiBold.otf', 27), f('Inter-Medium.otf', 26)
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
