#!/usr/bin/env python3
"""Contact sheet of stills for review, with the caption band (y >= 880 at 1080p) marked in red.

    sheet.py OUT.jpg COLS IMG...   (append :nb to an image to leave its guide off)
"""
import sys
from PIL import Image, ImageDraw

out, cols, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
ims = []
for f in files:
    guide = not f.endswith(':nb')
    im = Image.open(f.replace(':nb', '')).convert('RGB').resize((640, 360), Image.LANCZOS)
    if guide:
        d = ImageDraw.Draw(im)
        d.line((0, 880 / 3, 640, 880 / 3), fill=(255, 40, 40), width=1)
    d = ImageDraw.Draw(im)
    d.text((6, 4), f.split('/')[-1].replace(':nb', ''), fill=(255, 255, 0))
    ims.append(im)
rows = (len(ims) + cols - 1) // cols
S = Image.new('RGB', (640 * cols, 360 * rows))
for i, im in enumerate(ims):
    S.paste(im, ((i % cols) * 640, (i // cols) * 360))
S.save(out, quality=88)
