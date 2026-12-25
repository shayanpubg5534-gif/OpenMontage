#!/usr/bin/env python3
"""Jumps in the rendered pieces: frames whose change from the one before is far above their neighbours'.

    check_motion.py FIRST_FRAME PIECE.mp4 [FIRST PIECE ...]    prints film times; a cut is one spike, a flash is two in a row
"""
import subprocess
import sys

import numpy as np

W, H = 240, 135
CUTS = []


def read(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'scale=%d:%d:flags=area,format=gray' % (W, H), '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W).astype(np.float32)


a = sys.argv[1:]
for f0, p in zip(a[::2], a[1::2]):
    x = read(p)[:, :int(H * 0.84)]                                   # above the captions
    d = np.abs(np.diff(x, axis=0))
    m = d.mean(axis=(1, 2))
    big = np.sort(d.reshape(len(d), -1), axis=1)[:, -int(0.01 * d[0].size):].mean(axis=1)   # the most changed hundredth
    out = []
    for i in range(len(m)):
        lo, hi = max(0, i - 6), min(len(m), i + 7)
        nb = np.median(np.r_[m[lo:i], m[i + 1:hi]])
        nq = np.median(np.r_[big[lo:i], big[i + 1:hi]])
        if m[i] > 4 * nb + 0.6 or big[i] > 3.0 * nq + 22:
            out.append('%.2f(%.1f/%.1f %.0f/%.0f)' % ((int(f0) + i + 1) / 30, m[i], nb, big[i], nq))
    print(p.split('/')[-1], len(x), 'frames', 'spikes:', ' '.join(out) or 'none', flush=True)
