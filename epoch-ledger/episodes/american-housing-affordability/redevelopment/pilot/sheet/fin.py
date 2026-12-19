"""Pilot B helpers that need PIL (Blender's Python has none): the footer line, and review sheets.

    LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib python3 fin.py footer
    ... python3 fin.py sheets MOVIE.mp4 OUT_PREFIX [--every 6] [--cols 5]
    ... python3 fin.py phone STILL.jpg OUT.png

footer: pilot/common.footer() darkens the foot of the frame and sets one line of type on it. Both are a multiply and
an add per pixel, so the line is measured once on a black and on a white frame and stored as (m, c) for the band;
scene.py then applies  band * m + c  to every frame. Same pixels as calling common.footer(), without PIL.
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import common

SCRATCH = '/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/pl/sheet'
TAGS = 'ILLUSTRATION'
NOTE = '20% down, 30-year loan, median household income  \u00b7  Census, FHFA'


def footer():
    for w, h in ((1920, 1080), (1600, 900), (1280, 720), (960, 540), (480, 270)):
        lo = common.footer(np.zeros((h, w, 3), np.uint8), TAGS, NOTE).astype(np.float32)
        hi = common.footer(np.full((h, w, 3), 255, np.uint8), TAGS, NOTE).astype(np.float32)
        n = int(132 * w / 1920.0) + 2
        m, c = (hi - lo)[h - n:] / 255.0, lo[h - n:]
        assert np.abs(lo[:h - n]).max() == 0 and np.abs(hi[:h - n] - 255).max() == 0
        np.savez_compressed(os.path.join(SCRATCH, 'footer_%d.npz' % w), m=m.astype(np.float16), c=c.astype(np.float16))
        print('footer', w, h, 'band', n)


def sheets(movie, prefix, every=6, cols=5, tile_w=384):
    """Contact sheets of every `every`-th picture (the movie is 30 fps on twos), numbered with picture and film time."""
    probe = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,nb_frames', '-of', 'csv=p=0', movie], capture_output=True, text=True).stdout.strip().split(',')
    w, h, n = int(probe[0]), int(probe[1]), int(probe[2])
    th = int(round(tile_w * h / w))
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', movie, '-vf', "select='not(mod(n,%d))',scale=%d:%d" % (2 * every, tile_w, th), '-vsync', '0', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, th, tile_w, 3)
    per = cols * 5
    out = []
    for s in range(0, len(fr), per):
        part = fr[s:s + per]
        rows = (len(part) + cols - 1) // cols
        im = Image.new('RGB', (cols * tile_w, rows * th), (0, 0, 0))
        d = ImageDraw.Draw(im)
        for k, a in enumerate(part):
            x, y = (k % cols) * tile_w, (k // cols) * th
            im.paste(Image.fromarray(a), (x, y))
            p = (s + k) * every
            d.text((x + 5, y + 4), 'p%d  %.2f' % (p, 274.30 + p / 15.0), fill=(255, 255, 255))
        path = '%s_%d.jpg' % (prefix, s // per)
        im.save(path, quality=86)
        out.append(path)
        print('sheet', path, im.size)
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'footer':
        footer()
    elif sys.argv[1] == 'sheets':
        every = int(sys.argv[sys.argv.index('--every') + 1]) if '--every' in sys.argv else 6
        cols = int(sys.argv[sys.argv.index('--cols') + 1]) if '--cols' in sys.argv else 5
        sheets(sys.argv[2], sys.argv[3], every, cols)
    elif sys.argv[1] == 'phone':
        im = Image.open(sys.argv[2])
        im.resize((412, round(412 * im.size[1] / im.size[0])), Image.LANCZOS).save(sys.argv[3])
        print('phone', sys.argv[3])
