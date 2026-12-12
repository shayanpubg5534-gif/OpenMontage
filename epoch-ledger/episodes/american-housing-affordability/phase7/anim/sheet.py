#!/usr/bin/env python3
"""Contact sheet of review stills: python3 sheet.py DIR [cols] → DIR/sheet.jpg (labels = narration time)."""
import sys, glob
from PIL import Image, ImageDraw, ImageFont
d = sys.argv[1]; cols = int(sys.argv[2]) if len(sys.argv) > 2 else 2
fs = sorted(glob.glob(f"{d}/T*_*.png")); im = [Image.open(f).convert('RGB') for f in fs]
w, h = im[0].size; rows = (len(im) + cols - 1) // cols
S = Image.new('RGB', (w * cols, h * rows), 'white'); D = ImageDraw.Draw(S)
try: F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
except Exception: F = None
for i, (f, x) in enumerate(zip(fs, im)):
    X, Y = (i % cols) * w, (i // cols) * h; S.paste(x, (X, Y)); t = f.split('_')[-1][:-4]
    D.rectangle([X + w - 110, Y + h - 34, X + w, Y + h], fill='black'); D.text((X + w - 104, Y + h - 31), t + 's', fill='yellow', font=F)
S.save(f"{d}/sheet.jpg", quality=84); print(S.size, len(im))
