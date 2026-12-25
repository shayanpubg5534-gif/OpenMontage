#!/usr/bin/env python3
"""Every year the narration speaks, as the exported film shows it: the frame 0.1 s into the word and the frame 0.9 s later.

    look_years.py FILM.mp4 OUTDIR [--width 426] [--cols 6] [--rows 8]

Read each pair with one question: does the figure on screen belong to the year being spoken, or carry its own year beside it?
On Dec 25 this found 2020's 20.5% standing beside "In 2021", and a source line that changed its wording between two pieces.
"""
import os
import re
import subprocess
import sys

from PIL import Image, ImageDraw

PROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROD)
import captions                                              # noqa: E402

captions.LAST = 1e9


def opt(k, d):
    return int(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d


def still(film, t, w, h):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.4f' % max(0, t - 1 / 120), '-i', film, '-frames:v', '1', '-vf',
                        'scale=%d:%d' % (w, h), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True)
    return Image.frombytes('RGB', (w, h), r.stdout)


def main():
    film, out = sys.argv[1:3]
    w, cols, rows = opt('--width', 426), opt('--cols', 6), opt('--rows', 8)
    h = w * 9 // 16
    os.makedirs(out, exist_ok=True)
    said = [(a / 1000, x) for p in captions.pages() for a, _, x in p['w'] if re.search(r'(19|20)\d\d', x)]
    at = [round((t + d) * 30) for t, _ in said for d in (0.1, 1.0)]
    for i in range(0, len(at), cols * rows):
        part = at[i:i + cols * rows]
        sheet = Image.new('RGB', (w * cols, h * -(-len(part) // cols)))
        for k, f in enumerate(part):
            im = still(film, f / 30, w, h)
            ImageDraw.Draw(im).text((4, h - 12), '%d:%05.2f' % (f // 1800, f / 30 % 60), fill=(255, 255, 0))
            sheet.paste(im, (k % cols * w, k // cols * h))
        p = os.path.join(out, 'years_%d.jpg' % (i // (cols * rows) + 1))
        sheet.save(p, quality=84)
        print(p, sheet.size)
    print(len(said), 'years spoken,', len(at), 'frames')


if __name__ == '__main__':
    main()
