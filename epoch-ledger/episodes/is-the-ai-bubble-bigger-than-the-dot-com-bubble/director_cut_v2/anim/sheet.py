import sys
from PIL import Image, ImageDraw
out, *ims = sys.argv[1:]
n = len(ims); cols = 3 if n > 4 else 2; rows = (n + cols - 1) // cols; W, H = 640, 360
S = Image.new('RGB', (cols * W, rows * H))
for i, p in enumerate(ims):
    im = Image.open(p).convert('RGB').resize((W, H)); ImageDraw.Draw(im).text((8, 340), p.rsplit('_', 1)[-1][:-4], fill=(255, 80, 80)); S.paste(im, ((i % cols) * W, (i // cols) * H))
S.save(out, quality=82)
