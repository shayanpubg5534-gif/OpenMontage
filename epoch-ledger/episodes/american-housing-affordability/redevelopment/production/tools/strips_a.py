#!/usr/bin/env python3
"""Review images of Section A: a contact sheet of key moments at 640 px (with what each shows), and phone-width
strips at 412 px (a phone held upright shows a 16:9 video 412 px wide), taken from the review copy itself so they
show exactly what the phone shows, compression included.

    strips_a.py FILE OUTDIR
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

KEY = [(3.0, 'the lamp, 9.5 years'), (6.0, 'snip: the down payment'), (8.0, 'stamped MODEL'),
       (10.5, 'households in order of pay'), (12.6, 'the household in the middle'), (15.0, 'the median new home, 20% down'),
       (17.6, '9.5 years, 2025'), (22.7, '1970: 5.4'), (30.6, '1981: the payment wall'), (37.8, 'Heritage, 1982: more than 14%'),
       (40.0, 'the crane over the wall'), (44.8, 'over the wall: 7.2'), (52.9, 'the barrier shifts: 9.5'),
       (57.0, 'two earners come home'), (59.6, 'DOOR IN 1987, DOOR IN 2025'), (62.5, 'chapter one: how do you measure "harder"?'),
       (70.0, 'the down-payment clock'), (82.0, 'pinned: prices and pay hold still'), (90.0, '1970: the median new home'),
       (98.6, '5.4 years, 1970'), (105.0, '2025: about $417,000'), (114.0, '9.5 years, 2025'), (118.0, 'the 1981 plan'),
       (124.5, 'about 1,560 sq ft, 1981'), (129.0, 'over 2,500 sq ft, 2014'), (140.5, 'price per square foot: nearly +38%'),
       (146.0, 'cost to build, land'), (153.0, 'buyers push the price up'), (156.5, 'questions the film keeps'),
       (163.5, '2.7 years of pay, 1970'), (169.0, '4.8 years of pay, 2025'), (176.0, 'one paycheck: 5.2, 1970'),
       (180.5, 'one paycheck: 11.5, 2025'), (186.0, 'one paycheck: 8.8, 1970'), (191.5, 'nearly 14, 2025'),
       (197.0, 'one roof'), (202.2, 'it has two'), (210.0, 'on price alone'), (216.5, '3.6 years, 1981'), (219.8, 'chapter two')]
PHONE = [6.0, 12.6, 15.0, 17.6, 40.0, 52.9, 59.6, 98.6, 105.0, 124.5, 129.0, 140.5, 156.5, 169.0, 180.5, 191.5, 202.2, 216.5]


def grab(path, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % t, '-i', path, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True, check=True).stdout
    return Image.fromarray(np.frombuffer(raw, np.uint8).reshape(1080, 1920, 3))


def main(path, out):
    os.makedirs(out, exist_ok=True)
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 17)
    cols, w, h, lab = 4, 640, 360, 30
    rows = (len(KEY) + cols - 1) // cols
    S = Image.new('RGB', (cols * w, rows * (h + lab)), (24, 22, 20))
    d = ImageDraw.Draw(S)
    for i, (t, what) in enumerate(KEY):
        x, y = (i % cols) * w, (i // cols) * (h + lab)
        S.paste(grab(path, t).resize((w, h), Image.LANCZOS), (x, y))
        d.text((x + 8, y + h + 5), '%d:%04.1f  %s' % (int(t // 60), t % 60, what), font=f, fill=(240, 232, 214))
    S.save(os.path.join(out, 'EP006_sectionA_contact_sheet.jpg'), quality=86)
    pw, ph = 412, 232
    for k in range(0, len(PHONE), 6):
        part = PHONE[k:k + 6]
        P = Image.new('RGB', (pw, len(part) * (ph + 8)), (255, 255, 255))
        for i, t in enumerate(part):
            P.paste(grab(path, t).resize((pw, ph), Image.LANCZOS), (0, i * (ph + 8)))
        P.save(os.path.join(out, 'EP006_sectionA_phone_%d.png' % (k // 6 + 1)))
    print('wrote', out)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
