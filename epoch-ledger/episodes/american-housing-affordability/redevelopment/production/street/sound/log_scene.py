#!/usr/bin/env python3
"""What moves in a street scene, and when: read from the scene's own drawing calls, so the sound follows the picture.

    log_scene.py OUT.json PART [PART...]        (PART as in street/render.py: walls, peak, lock, ...)

Plays the scenes small, a few frames a second. Boards, cards and signs carry their own clocks (seconds since they began to
drop, since they lit), so their times are exact; steps come from the walks themselves (the moment each heel lands), with
the walker's place in the frame.
"""
import importlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
STREET = os.path.dirname(HERE)
sys.path[:0] = [STREET]
import render                       # noqa: E402
import world as WD                  # noqa: E402

FPS, STEP = 30, 6
now, LOG, ACT = [0.0], {}, []


def note(kind, key, t0, **o):
    k = (kind, key, round(t0, 1))
    if k not in LOG:
        LOG[k] = dict(o, kind=kind, key=key, t=round(t0, 3), first=now[0])
    LOG[k]['last'] = now[0]


def wrap(name, fn):
    old = getattr(WD.World, name)

    def new(self, *a, **k):
        fn(self, *a, **k)
        return old(self, *a, **k)
    setattr(WD.World, name, new)


def board(self, cx, cy, w_, h_, lines, d=9.0, lit=1.0, threads=True, face=0, rim=0, up=0.45, on=9.0, a=1.0, out=None):
    t, s = now[0], lines[0][0] if lines else ''
    if d > 0 and a > 0.05:
        note('board', s, t - d if d < 8.9 else -1, x=cx, w=w_, threads=threads)
        if 0 < on < 8.9:
            note('lit', s, t - on, x=cx, w=w_)
    if out and 0 < out < WD.LEAVE:
        note('gone', s, t - out, x=cx, w=w_)


def card(self, cx, cy, w_, h_, lines, d=9.0, paper=0, rot=0.0, a=1.0, up=0.0, slide=0.0, threads=False, light=1.0, out=None):
    if d > 0 and a > 0.05:
        note('card', lines[0][0] if lines else '', now[0] - d if d < 8.9 else -1, x=cx, w=w_, threads=threads, up=up, slide=slide)


wrap('board', board)
wrap('print', card)


def quiet():
    """Only the clocks are wanted: nothing is painted."""
    F = WD.fast.Fast
    for n in ('sheet', 'glow', 'lamp'):
        setattr(F, n, lambda self, *a, **k: None)
    F.develop = lambda self, *a, **k: np.zeros((self.H, self.W, 3), np.uint8)
    WD.World.tree = lambda self, *a, **k: None


def main():
    out, names = sys.argv[1], sys.argv[2:]
    res = {}
    quiet()
    ai, ad = WD.Actor.__init__, WD.Actor.draw

    def init(self, *a, **k):
        ai(self, *a, **k)
        ACT.append((self, a[0], []))

    def draw(self, wd, t, z=0.0, *a, **k):
        po = ad(self, wd, t, z, *a, **k)
        X, _ = wd.th.proj(self_x(self, t), 0, z)
        for q, _, tr in ACT:
            if q is self:
                tr.append((round(t, 2), round(X / wd.W, 3), round(1.8 * wd.th.scale(z) / wd.H, 3)))
        return po

    def self_x(q, t):
        for wk, x0, x1, _ in reversed(q.walks):
            if t >= wk.t0:
                u = min(1.0, max(0.0, (t - wk.t0) / max(0.01, wk.t_end - wk.t0)))
                return x0 + (x1 - x0) * u
        return q.walks[0][1] if q.walks else q.x
    WD.Actor.__init__, WD.Actor.draw = init, draw
    for name in names:
        _, cmd, f0, f1 = [p for p in render.PARTS if p[0] == name][0]
        LOG.clear()
        ACT.clear()
        m = importlib.import_module(cmd[0][:-3])
        K = m.PARTS[cmd[1]][0] if len(cmd) > 1 else m.Scene
        sc = K(192, 108)
        for f in range(f0, f1 + 1, STEP):
            now[0] = f / FPS
            sc.frame(f)
        steps = []
        for q, kind, tr in ACT:
            for wk, *_ in q.walks:
                for foot, a, b, tl, td in wk.ev:
                    near = [r for r in tr if abs(r[0] - td) < 0.25]
                    if near and f0 / FPS <= td <= f1 / FPS:
                        r = min(near, key=lambda r: abs(r[0] - td))
                        steps.append(dict(who=kind, t=round(td, 3), x=r[1], h=r[2]))
        res[name] = dict(items=sorted(LOG.values(), key=lambda r: r['t']), steps=sorted(steps, key=lambda r: r['t']))
        print(name, len(LOG), 'items', len(steps), 'steps', flush=True)
        json.dump(res, open(out, 'w'), indent=0)


if __name__ == '__main__':
    main()
