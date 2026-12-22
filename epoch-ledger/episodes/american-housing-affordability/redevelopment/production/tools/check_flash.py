#!/usr/bin/env python3
"""check_flash.py FILE [FIRST_FILM_FRAME]: passages that flash too fast.

After the usual broadcast rule for photosensitive viewers (WCAG 2.3.1): a flash is a pair of opposing changes in relative
luminance of 0.10 or more, where the darker side is below 0.80. More than three flashes in any one second over a quarter
of the picture is a fault. The picture is read as 32 x 18 blocks. This is a screening test, not a certified analyzer.
Needs numpy (PYTHONPATH=/dev/shm/pylib)."""
import subprocess
import sys

import numpy as np

W, H, FPS = 32, 18, 30


def main():
    path, f0 = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 0
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'scale=%d:%d:flags=area' % (W, H), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, H * W, 3) / 255.0
    lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    L = lin @ np.array([0.2126, 0.7152, 0.0722])
    n, m = L.shape
    turn = np.zeros((n, m), np.int8)                      # +1 or -1 where a block completes a change of 0.10 the other way
    for b in range(m):
        ext, way, lo, hi = L[0, b], 0, L[0, b], L[0, b]
        for i in range(1, n):
            v = L[i, b]
            lo, hi = min(lo, v), max(hi, v)
            if way >= 0 and hi - v >= 0.10 and v < 0.80:
                turn[i, b], way, lo, hi = -1, -1, v, v
            elif way <= 0 and v - lo >= 0.10 and lo < 0.80:
                turn[i, b], way, lo, hi = 1, 1, v, v
    c = np.cumsum(np.vstack([np.zeros((1, m), int), np.abs(turn)]), axis=0)
    worst, bad, last = (0, 0), [], -99
    for i in range(0, max(1, n - FPS)):
        k = c[min(n, i + FPS)] - c[i]                     # opposing changes in this second, block by block
        fl = np.sort(k)[::-1][m // 4] / 2.0               # flashes that at least a quarter of the picture shares
        if fl > worst[0]:
            worst = (fl, i)
        if fl > 3 and i - last > FPS:
            bad.append((f0 + i, fl))
        if fl > 3:
            last = i
    print('%s: %d frames, worst second %.1f flashes from %.2f s; %d faults' % (path.split('/')[-1], n, worst[0], (f0 + worst[1]) / FPS, len(bad)))
    for f, fl in bad:
        print('   FAULT %.2f s: %.1f flashes in a second' % (f / FPS, fl))


main()
