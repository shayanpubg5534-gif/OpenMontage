#!/usr/bin/env python3
"""Before and after for the Chapter 2 cut (film 235.0 to 250.5 s), native 1440p, with the film's mix.

    compare_c2.py BEFORE.mkv BEFORE_FIRST_FRAME AFTER_CONCAT.txt MIX.flac OUT.mp4

Before in full, after in full, then the cut itself side by side at an eighth of its speed (no sound).
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, '..', '..', 'fonts', 'Inter-SemiBold.otf')
if not os.path.exists(FONT):
    FONT = os.path.join(HERE, '..', 'fonts', 'Inter-SemiBold.otf')
W, H, FPS = 2560, 1440, 30
F0, F1 = 7050, 7515                # film frames
CUT, S0, S1, HOLD = 7223, 7212, 7230, 8
before, b0, after, mix, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]


def read(cmd_in, skip):
    p = subprocess.Popen(['ffmpeg', '-v', 'error'] + cmd_in + ['-vf', "select='gte(n,%d)'" % skip, '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE, bufsize=W * H * 3)
    for _ in range(F1 - F0):
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            raise SystemExit('short read')
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
    p.kill()
    p.wait()


def plate(txt, px, col):
    f = ImageFont.truetype(FONT, px)
    w = int(f.getlength(txt)) + int(px * 1.3)
    im = Image.new('RGBA', (w, int(px * 1.75)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, im.size[1] - 1), radius=int(px * 0.3), fill=(9, 14, 28, 235), outline=col + (255,), width=3)
    d.text((w / 2, im.size[1] / 2), txt, font=f, fill=col + (255,), anchor='mm')
    return im


RED, GREEN, WHITE = (255, 138, 116), (140, 230, 180), (250, 247, 240)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-maxrate', '17M', '-bufsize', '34M',
                        '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out + '.v.mp4'], stdin=subprocess.PIPE)
keep = {'b': {}, 'a': {}}
for k, src, skip, lab, col in (('b', ['-i', before], F0 - b0, 'BEFORE', RED), ('a', ['-f', 'concat', '-safe', '0', '-i', after], 0, 'AFTER', GREEN)):
    pl = plate(lab, 74, col)
    for i, fr in enumerate(read(src, skip)):
        f = F0 + i
        if S0 <= f < S1:
            keep[k][f] = Image.fromarray(fr).resize((1240, 698), Image.LANCZOS)
        im = Image.fromarray(fr)
        im.paste(pl, (W - pl.size[0] - 54, 46), pl)
        enc.stdin.write(np.asarray(im).tobytes())
n = 2 * (F1 - F0)
pb, pa = plate('BEFORE', 74, RED), plate('AFTER', 74, GREEN)
for f in range(S0, S1):
    im = Image.new('RGB', (W, H), (12, 14, 20))
    for x, k, p in ((27, 'b', pb), (1293, 'a', pa)):
        im.paste(keep[k][f], (x, 371))
        im.paste(p, (x, 215), p)
    t = plate('THE CUT, 8 TIMES SLOWER   \u00b7   FRAME %+d' % (f - CUT) if f != CUT else 'THE CUT, 8 TIMES SLOWER   \u00b7   \u201cINFLATION\u201d', 60, WHITE)
    im.paste(t, ((W - t.size[0]) // 2, 1130), t)
    b = np.asarray(im).tobytes()
    for _ in range(HOLD):
        enc.stdin.write(b)
        n += 1
enc.stdin.close()
assert enc.wait() == 0
a, d = F0 / FPS - 220.87, (F1 - F0) / FPS
fl = ("[0:a]atrim=%.6f:%.6f,asetpts=N/SR/TB,afade=t=in:d=0.03,afade=t=out:st=%.4f:d=0.12,asplit=2[x][y];[x][y]concat=n=2:v=0:a=1,apad=whole_dur=%.4f[z]" % (a, a + d, d - 0.12, n / FPS))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mix, '-i', out + '.v.mp4', '-filter_complex', fl, '-map', '1:v', '-map', '[z]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                '-movflags', '+faststart', out], check=True)
os.remove(out + '.v.mp4')
print('frames', n, 'seconds', round(n / FPS, 2))
