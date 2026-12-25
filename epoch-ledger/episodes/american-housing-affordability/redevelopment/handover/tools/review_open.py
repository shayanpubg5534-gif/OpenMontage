"""Review stills from a finished pilot file: 2x2 sheets of half-size frames at given times, and one phone-width strip.

    review_open.py FILE.mp4 OUT_DIR PREFIX t1,t2,...
"""
import subprocess
import sys

from PIL import Image, ImageDraw

path, out, prefix = sys.argv[1:4]
times = [float(x) for x in sys.argv[4].split(',')]
tiles = []
for t in times:
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % t, '-i', path, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    im = Image.frombytes('RGB', (1920, 1080), raw)
    im.save('%s/%s_%06.2f.jpg' % (out, prefix, t), quality=92)
    tiles.append((t, im))
for s in range(0, len(tiles), 4):
    sheet = Image.new('RGB', (1920, 1080))
    d = ImageDraw.Draw(sheet)
    for k, (t, im) in enumerate(tiles[s:s + 4]):
        x, y = (k % 2) * 960, (k // 2) * 540
        sheet.paste(im.resize((960, 540), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x + 78, y + 18), fill=(0, 0, 0))
        d.text((x + 5, y + 3), '%.2f s' % t, fill=(255, 255, 0))
    sheet.save('%s/%s_sheet%d.jpg' % (out, prefix, s // 4), quality=90)
    print('%s/%s_sheet%d.jpg' % (out, prefix, s // 4))
strip = Image.new('RGB', (412 * min(4, len(tiles)), 232 * ((len(tiles) + 3) // 4)))
for k, (t, im) in enumerate(tiles):
    strip.paste(im.resize((412, 232), Image.LANCZOS), ((k % 4) * 412, (k // 4) * 232))
strip.save('%s/%s_phone.png' % (out, prefix))
print('%s/%s_phone.png' % (out, prefix))
