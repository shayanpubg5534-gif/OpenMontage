#!/usr/bin/env python3
"""Boards and cards that vanish (or appear in place) from one frame to the next while the shot goes on.

    check_exits.py PART [PART...]

Plays the scenes without painting and compares what each frame draws with the frame before. A cut (another scene, or a
camera that jumps) may change everything; inside a shot a board has to leave: lift off, or fade.
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, 'sound')]
import log_scene as LS              # noqa: E402
import render                       # noqa: E402
import world as WD                  # noqa: E402

FPS, STEP = 30, 2
SEEN = {}


def spy(name):
    old = getattr(WD.World, name)

    def new(self, cx, cy, w_, h_, lines, *a, **k):
        d, al = k.get('d', 9.0), k.get('a', 1.0) * (1 - WD.lift_away(k.get('out')))
        if d > 0 and al > 0.02 and lines:
            SEEN[(name, lines[0][0], round(cx, 2))] = (al, d, id(self), self.th.proj(1, 0, 3)[0] / self.W, self.th.scale(3) / self.W)
        return old(self, cx, cy, w_, h_, lines, *a, **k)
    setattr(WD.World, name, new)


def main():
    LS.quiet()
    spy('board')
    spy('print')
    for name in sys.argv[1:]:
        _, cmd, f0, f1 = [p for p in render.PARTS if p[0] == name][0]
        m = importlib.import_module(cmd[0][:-3])
        sc = (m.PARTS[cmd[1]][0] if len(cmd) > 1 else m.Scene)(192, 108)
        last, cam, bad = {}, None, []
        for f in range(f0, f1 + 1, STEP):
            SEEN.clear()
            sc.frame(f)
            W = [v for v in (sc if isinstance(sc, WD.World) else None, *vars(sc).values()) if isinstance(v, WD.World)]
            now = None
            for q in W:                                                          # the world that drew this frame
                if getattr(q, '_drawn', None) != q.th.proj(1, 0, 3):
                    now = (id(q), q.th.proj(1, 0, 3)[0] / 192, q.th.scale(3) / 192)
                    q._drawn = q.th.proj(1, 0, 3)
            cut = bool(cam and now and (cam[0] != now[0] or abs(cam[1] - now[1]) > 0.03 or abs(cam[2] / now[2] - 1) > 0.05))
            if not cut:
                for k, v in last.items():
                    if k not in SEEN and v[0] > 0.35 and not any(q[0] == k[0] and q[2] == k[2] for q in SEEN):
                        bad.append('%.2f gone: %s' % (f / FPS, k[1]))
                for k, v in SEEN.items():
                    if last and k not in last and v[0] > 0.35 and v[1] > 0.30 and not any(q[0] == k[0] and q[2] == k[2] for q in last):
                        bad.append('%.2f there at once: %s' % (f / FPS, k[1]))
            last, cam = dict(SEEN), now or cam
        print(name, 'ok' if not bad else bad, flush=True)


if __name__ == '__main__':
    main()
