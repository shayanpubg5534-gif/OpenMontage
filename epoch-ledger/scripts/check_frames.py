#!/usr/bin/env python3
"""check_frames.py FILE [FIRST_FILM_FRAME] [--limit X]: single frames that do not belong, freezes, and the cuts.

A stray frame differs from the frame before it and the frame after it while those two agree: hair that goes gray for one
frame, an in-between camera at a cut, a plate drawn a frame early. Each frame is read as 160 x 90 and compared in 10 x 10
blocks; a block pops when it is far from both neighbors (in the mean of its pixels' differences) and the neighbors are
close to each other. Prints every pop, freezes (30 or more identical frames) and cuts (compare them with the edit list).
A counter that changes digits also pops: look at each flagged frame. Run it on every rendered piece and on the export."""
import subprocess
import sys

import numpy as np

W, H, B, FPS = 160, 90, 10, 30


def frames(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:v:0', '-vf', 'scale=%d:%d:flags=area' % (W, H), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.int16)
    p.wait()


def blocks(a, b):
    return np.abs(a - b).mean(2).reshape(H // B, B, W // B, B).mean((1, 3))


def scan(path, f0=0, limit=3.0):
    """[(film frame, blocks that pop, how much)], [(first, last) of frozen stretches], [cuts]."""
    pops, still, cuts, run = [], [], [], 0
    a = b = ab = None
    i = -1
    for i, c in enumerate(frames(path)):
        if b is not None:
            bc = blocks(b, c)
            if bc.mean() > 14:
                cuts.append(f0 + i)
            if bc.max() < 0.02:
                run += 1
            else:
                if run >= FPS:
                    still.append((f0 + i - 1 - run, f0 + i - 1))
                run = 0
            if a is not None:
                ac = blocks(a, c)
                m = np.minimum(ab, bc)                                           # how far the middle frame is from both
                hit = (m > limit) & (ac < 0.35 * m)
                if hit.any():
                    pops.append((f0 + i - 1, int(hit.sum()), round(float(m[hit].max()), 1)))
            ab = bc
        a, b = b, c
    if run >= FPS:
        still.append((f0 + i - run, f0 + i))
    return pops, still, cuts, i + 1


if __name__ == '__main__':
    a = sys.argv[1:]
    lim = float(a[a.index('--limit') + 1]) if '--limit' in a else 3.0
    f0 = int(a[1]) if len(a) > 1 and a[1].isdigit() else 0
    pops, still, cuts, n = scan(a[0], f0, lim)
    print('%s: %d frames, %d stray, %d frozen stretches, %d cuts' % (a[0].split('/')[-1], n, len(pops), len(still), len(cuts)))
    for f, k, v in pops:
        print('   stray frame %d (%.2f s): %d blocks, %.1f' % (f, f / FPS, k, v))
    for x, y in still:
        print('   frozen %d to %d (%.2f to %.2f s)' % (x, y, x / FPS, y / FPS))
    if cuts:
        print('   cuts at', ', '.join('%.2f' % (f / FPS) for f in cuts))
