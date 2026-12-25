"""fs.py VIDEO OUT COLS WIDTH t,t,... [OFFSET] : contact sheet of frames of a video at film times, timecode burned; seeks in parallel"""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from PIL import Image, ImageDraw
v, out, C, w, ts = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(',')
off = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0


def g(t):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.4f' % max(0, float(t) - off - 1 / 90), '-i', v, '-frames:v', '1', '-vf', 'scale=%d:-2' % w, '-f', 'image2pipe', '-c:v', 'bmp', '-'], capture_output=True)
    return Image.open(BytesIO(r.stdout)).convert('RGB')


with ThreadPoolExecutor(4) as ex:
    ims = list(ex.map(g, ts))
W, H = ims[0].size
o = Image.new('RGB', (W * C, H * -(-len(ims) // C)))
for i, (m, t) in enumerate(zip(ims, ts)):
    ImageDraw.Draw(m).text((8, H - 16), '%d:%05.2f' % (float(t) // 60, float(t) % 60), fill=(255, 255, 0))
    o.paste(m, (i % C * W, i // C * H))
o.save(out, quality=82)
print(o.size)
