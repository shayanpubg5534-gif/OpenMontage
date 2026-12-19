#!/usr/bin/env python3
"""Render one light-table shot of the opening straight into an H.264 file (no frame files are written).

    render_table.py lamp|heritage|title OUT.mp4 [W H [crf preset]]
    render_table.py still T OUT.jpg [W H]

The shots are table_shots.py; the lens is the paper theater's (bloom 0.70 over 0.78, exposure 1.55, grain 0.014).
While the cut figure is the whole frame (the first two seconds), the footer says what kind of figure it is.
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import common                      # noqa: E402
import table_shots as ts           # noqa: E402
import lightbox as lb              # noqa: E402

FRAMES = {'lamp': (0, 132), 'heritage': (1056, 1157), 'title': (1812, 1899)}
BLOOM, THRESH, EXPOSURE, GRAIN = 0.70, 0.78, 1.55, 0.014


def foot(t):
    if 0.45 <= t < 2.24:                      # "9.5 years" is a model's result; the narration says so five seconds later
        a = min(1.0, (t - 0.45) / 0.5) * min(1.0, max(0.0, (2.22 - t) / 0.22))
        return 'MODEL', '2025  ·  Census', a
    return ts.foot(t)


def frame(st, f):
    t = f / common.FPS
    L = ts.light(st, t)
    st.bloom(L, BLOOM, THRESH)
    arr = st.develop(L, frame=f, grain=GRAIN, exposure=EXPOSURE)
    tags, note, alpha = foot(t)
    return common.footer(arr, tags, note, alpha)


if __name__ == '__main__':
    if sys.argv[1] == 'still':
        from PIL import Image
        W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1920, 1080)
        Image.fromarray(frame(lb.Stage(W, H), int(round(float(sys.argv[2]) * common.FPS)))).save(sys.argv[3], quality=92)
        sys.exit(0)
    shot, out = sys.argv[1], sys.argv[2]
    W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1920, 1080)
    crf = int(sys.argv[5]) if len(sys.argv) > 5 else 14
    preset = sys.argv[6] if len(sys.argv) > 6 else 'slow'
    a, b = FRAMES[shot]
    st = lb.Stage(W, H)
    enc = common.Encoder(out + '.part.mp4', W, H, common.FPS, crf=crf, preset=preset)
    t0 = time.time()
    for f in range(a, b + 1):
        enc.write(frame(st, f))
        if (f - a) % 30 == 29:
            el = time.time() - t0
            print('frame %d  %.2f s/frame  %.0f s left' % (f, el / (f - a + 1), el / (f - a + 1) * (b - f)), flush=True)
    rc = enc.close()
    if rc == 0:
        os.replace(out + '.part.mp4', out)
    print('done', shot, a, b, out, 'rc', rc, '%.0f s' % (time.time() - t0), flush=True)
