#!/usr/bin/env python3
"""The closing two-shot staged twice with one camera, one light and one timing: the film's puppets, and the jointed figures.

    compare_couple.py old|new OUT.mp4 W H [FRAME,... OUT.jpg]

Only for the comparison of December 22, 2026 (the user decides about the characters after seeing it); not a film scene.
"""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import s_finale as S                 # noqa: E402
from world import Actor, ss          # noqa: E402

F0, F1 = int(round((S.TB - 0.60) * 30)), int(round((S.TB + 2.85) * 30))


class Old(S.Reverse):
    """The approved puppets given the same directions as far as they can take them."""

    def __init__(self, W, H):
        super().__init__(W, H)
        T = S.TB
        self.a, self.b = Actor('man', -0.315, 2.0, yaw=0.10), Actor('woman', 0.305, 4.4, yaw=-0.10)
        for q in (self.a, self.b):
            q.look(900, worry=0.85, smile=-0.35, brow=0.3, gx=0.0)
        self.b.look(T - 0.30, yaw=-0.62, gx=-0.7, pitch=0.10, gy=0.25, T=0.62)
        self.a.look(T + 0.30, yaw=0.62, gx=0.6, pitch=-0.05, T=0.55)
        self.b.look(T + 0.55, smile=0.30, worry=0.1, T=0.5)
        self.a.look(T + 0.80, smile=0.28, worry=0.0, T=0.5)
        self.b.look(T + 1.46, yaw=-0.10, gx=0.0, pitch=0.0, gy=0.0, T=0.4)
        self.a.look(T + 1.56, yaw=0.10, gx=0.0, pitch=0.0, T=0.4)
        meet = lambda t: ss((t - T - 0.62) / 0.54)
        self.a.hands['far'] = lambda t, po: (-0.02, po['pelvis'][1] + 0.02, meet(t), (-0.4, -1.0)) if meet(t) > 0 else None
        self.b.hands['far'] = lambda t, po: (0.02, po['pelvis'][1] + 0.05, meet(t), (0.4, -1.0)) if meet(t) > 0 else None

    def couple(self, t):
        L = (1.10, 0.93, 0.74)
        self.b.draw(self, t, 0.02, light=L, rim=0.9)
        self.a.draw(self, t, -0.02, light=L, rim=0.9)


def main():
    kind, out, W, H = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    sc = (Old if kind == 'old' else S.Reverse)(W, H)
    if len(sys.argv) > 5:
        from PIL import Image
        ims = [np.asarray(sc.frame(int(f)))[..., :3] for f in sys.argv[5].split(',')]
        Image.fromarray(np.concatenate(ims, 1).astype(np.uint8)).save(out, quality=92)
        return
    env = {k: v for k, v in os.environ.items() if k != 'LD_LIBRARY_PATH'}
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE, env=env)
    for f in range(F0, F1 + 1):
        p.stdin.write(np.ascontiguousarray(np.asarray(sc.frame(f))[..., :3]).astype(np.uint8).tobytes())
    p.stdin.close()
    sys.exit(p.wait())


if __name__ == '__main__':
    main()
