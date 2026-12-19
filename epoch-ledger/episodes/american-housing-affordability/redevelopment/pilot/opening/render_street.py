#!/usr/bin/env python3
"""Render a run of street frames straight into one H.264 file (no frame files are written).

    render_street.py FIRST LAST OUT.mp4 [W H [crf preset]]      frames FIRST..LAST inclusive
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import common                      # noqa: E402
import street                      # noqa: E402

if __name__ == '__main__':
    a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1920, 1080)
    crf = int(sys.argv[6]) if len(sys.argv) > 6 else 14
    preset = sys.argv[7] if len(sys.argv) > 7 else 'slow'
    st = street.Street(W, H)
    enc = common.Encoder(out + '.part.mp4', W, H, common.FPS, crf=crf, preset=preset)
    t0 = time.time()
    for f in range(a, b + 1):
        enc.write(street.frame(st, f))
        if (f - a) % 30 == 29:
            el = time.time() - t0
            print('frame %d  %.2f s/frame  %.0f s left' % (f, el / (f - a + 1), el / (f - a + 1) * (b - f)), flush=True)
    rc = enc.close()
    if rc == 0:
        os.replace(out + '.part.mp4', out)
    print('done', a, b, out, 'rc', rc, '%.0f s' % (time.time() - t0), flush=True)
