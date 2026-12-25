#!/usr/bin/env python3
"""The last frame before every cut and the first after it, measured against their own shot.

    cut_edges.py FILE FIRST_FRAME

A frame that changes color or loses an object one frame early is a small step beside a large one, which a plain jump
scan reads as part of the cut. Here each side is compared with the usual frame-to-frame change of the shot it belongs to.
"""
import subprocess
import sys

import numpy as np

W, H = 320, 180
p, first = sys.argv[1], int(sys.argv[2])
r = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'crop=iw:ih*0.80:0:ih*0.0,scale=%d:%d' % (W, H), '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
prev, d = None, []
while True:
    b = r.stdout.read(W * H * 3)
    if len(b) < W * H * 3:
        break
    a = np.frombuffer(b, np.uint8).astype(np.int16)
    d.append(0.0 if prev is None else float(np.abs(a - prev).mean()))
    prev = a
d = np.array(d)
cuts = [i for i in range(8, len(d) - 8) if d[i] > 12 and d[i] == d[i - 3:i + 4].max()]
bad = 0
for i in cuts:
    before, after = np.median(d[i - 8:i - 2]), np.median(d[i + 3:i + 8])
    out = [('the frame before', d[i - 1], before)] if d[i - 1] > 3 * before + 1.2 else []
    out += [('the frame after', d[i + 1], after)] if d[i + 1] > 3 * after + 1.2 else []
    for name, v, m in out:
        bad += 1
        t = (first + i) / 30.0
        print('cut %d:%05.2f (frame %d, step %.0f): %s changes by %.1f, usual %.2f' % (t // 60, t % 60, first + i, d[i], name, v, m))
print('%d cuts, %d to look at' % (len(cuts), bad))
