#!/usr/bin/env python3
"""Review images of a finished file: a contact sheet of key moments at 640 px and a phone-width strip at 412 px.

    strips.py FILE OUTDIR
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

KEY = [(1.0, 'the lamp finds the street'), (5.9, 'snip: the down payment'), (7.7, 'stamped MODEL'), (10.9, '"median": windows to the middle'),
       (14.6, 'a tenth a year, one stone a year'), (17.2, '9.5 years, 2025'), (22.7, '1970: 5.4'), (30.6, '1981: the payment wall'),
       (37.8, 'Heritage, 1982: more than 14%'), (44.8, 'over the wall: 7.2'), (46.3, 'more than 2 years sooner'), (52.9, 'the barrier shifts: 9.5'),
       (58.9, 'the couple next door'), (62.9, 'title and chapter question'), (64.6, 'the down-payment clock'), (68.6, 'not what this clock measures'),
       (72.5, 'stamped MODEL'), (78.4, 'household income combined'), (80.0, 'interest offered, taken away'), (82.7, 'pinned: prices and pay hold still'),
       (85.6, 'the first tick')]
PHONE = [5.9, 10.9, 17.2, 30.6, 37.8, 44.8, 58.9, 62.9, 68.6, 78.4, 82.7]


def grab(path, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % t, '-i', path, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    return Image.fromarray(np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3))


def main(path, out):
    os.makedirs(out, exist_ok=True)
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 17)
    cols, w, h = 3, 640, 360
    rows = -(-len(KEY) // cols)
    S = Image.new('RGB', (cols * w, rows * (h + 30)), (14, 13, 12))
    d = ImageDraw.Draw(S)
    for i, (t, what) in enumerate(KEY):
        x, y = (i % cols) * w, (i // cols) * (h + 30)
        S.paste(grab(path, t).resize((w, h), Image.LANCZOS), (x, y))
        d.text((x + 8, y + h + 5), '%d:%04.1f  %s' % (t // 60, t % 60, what), font=f, fill=(236, 226, 204))
    S.save(os.path.join(out, 'EP006_opening_r1_contact_sheet.jpg'), quality=88)
    pw, ph = 412, 232
    P = Image.new('RGB', (pw, len(PHONE) * (ph + 8)), (255, 255, 255))
    for i, t in enumerate(PHONE):
        P.paste(grab(path, t).resize((pw, ph), Image.LANCZOS), (0, i * (ph + 8)))
    P.save(os.path.join(out, 'EP006_opening_r1_phone_strip.png'))
    print('wrote', out)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
