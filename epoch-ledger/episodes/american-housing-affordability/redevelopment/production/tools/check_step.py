#!/usr/bin/env python3
"""check_step.py VIDEO [...] [--min 7] [--at F0]: things that appear or vanish between one frame and the next.

check_pop.py finds a frame that differs from both neighbours. This finds the other fault: a sign, label or person that is
whole in one frame and gone in the next (or the reverse) while the picture on either side of the change stands still. The
frame is cut into 12 x 12 px blocks of a 192 x 108 gray decode; a block steps when it changes by --min levels or more in one
frame, and by less than a quarter of that in the frame before and the frame after. The caption band is left out (pages change
there by design), and a frame where most blocks step is a cut. Prints film frame, time, blocks and where they are."""
import subprocess
import sys

import numpy as np

W, H, B = 192, 108, 12
FPS = 30


def scan(p, least=7.0, f0=0):
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-threads', '2', '-i', p, '-vf', 'scale=%d:%d:flags=area,format=gray' % (W, H), '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    last, n, out = [], 0, []
    while True:
        b = pr.stdout.read(W * H)
        if len(b) < W * H:
            break
        last.append(np.frombuffer(b, np.uint8).reshape(H // B, B, W // B, B).mean(axis=(1, 3), dtype=np.float32))
        if len(last) == 4:
            a, x, y, z = last
            d = np.abs(y - x)
            m = (d >= least) & (np.abs(x - a) < d / 4) & (np.abs(z - y) < d / 4)
            m[7:, :] = False                                              # the caption band
            k = int(m.sum())
            if k and (d >= least).mean() < 0.6:
                r, c = np.nonzero(m)
                out.append((f0 + n - 1, k, float(d[m].max()), (int(c.min()) * B * 100 // W, int(r.min()) * B * 100 // H, (int(c.max()) + 1) * B * 100 // W, (int(r.max()) + 1) * B * 100 // H)))
            last.pop(0)
        n += 1
    pr.wait()
    return out, n


if __name__ == '__main__':
    a = sys.argv[1:]
    least = float(a[a.index('--min') + 1]) if '--min' in a else 7.0
    f0 = int(a[a.index('--at') + 1]) if '--at' in a else 0
    for p in [v for i, v in enumerate(a) if not v.startswith('--') and (i == 0 or not a[i - 1].startswith('--'))]:
        got, n = scan(p, least, f0)
        print(p.split('/')[-1], n, 'frames,', len(got), 'steps', flush=True)
        for f, k, d, box in got:
            print('  f%d %d:%05.2f  %d blocks, %.0f levels, x %d-%d%% y %d-%d%%' % (f, f / FPS // 60, f / FPS % 60, k, d, box[0], box[2], box[1], box[3]), flush=True)
