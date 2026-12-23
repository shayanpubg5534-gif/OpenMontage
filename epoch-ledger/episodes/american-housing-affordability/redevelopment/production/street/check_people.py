#!/usr/bin/env python3
"""Do the couple move without faults? For a scene's Persons, every frame from T0 to T1: no joint jumps, no planted foot
slides, no knee or elbow snaps. Prints the worst of each and when it happens.

    check_people.py MODULE CLASS T0 T1        e.g. s_walls Scene 387.3 456.2
"""
import importlib
import sys

import numpy as np

from world import *                                                                                      # noqa: F401,F403
import duo

FPS_ = 30
NAMES = ('p0', 'shR', 'shL', 'elR', 'elL', 'wrR', 'wrL', 'knR', 'knL', 'anR', 'anL', 'chin')


def people(o):
    return [(k, v) for k, v in vars(o).items() if isinstance(v, duo.Person)]


def check(name, q, t0, t1):
    ts = np.arange(int(round(t0 * FPS_)), int(round(t1 * FPS_)) + 1) / FPS_
    J, A, F = [], [], []
    for t in ts:
        po = q.pose(float(t))
        S = q.f.solve(po)
        J.append([S[n] for n in NAMES])
        A.append(np.concatenate([S['Bhd'][:, 2], S['Bc'][:, 2]]))
        F.append([[*po['feet'][s]['at'], po['feet'][s]['h'], po['feet'][s]['pitch']] for s in 'RL'])
    J, A, F = np.array(J), np.array(A), np.array(F)
    ac = np.linalg.norm(J[2:] - 2 * J[1:-1] + J[:-2], axis=-1) * 1000                                     # mm a frame a frame
    print('%-8s' % name, end='')
    for j in np.argsort(-ac.max(0))[:4]:
        i = int(ac[:, j].argmax())
        print('  %s %.0f at %.2f' % (NAMES[j], ac[i, j], ts[i + 1]), end='')
    aa = np.linalg.norm(A[2:] - 2 * A[1:-1] + A[:-2], axis=-1)
    print('  | head/chest turn %.3f at %.2f' % (aa.max(), ts[int(aa.argmax()) + 1]), end='')
    # a foot flat on the ground must not move
    sl = 0.0, 0.0
    for s in (0, 1):
        flat = (np.abs(F[:, s, 4]) < 0.004) & (F[:, s, 1] < 0.0835)
        d = np.hypot(np.diff(F[:, s, 0]), np.diff(F[:, s, 2])) * 1000 * (flat[1:] & flat[:-1])
        i = int(d.argmax())
        sl = max(sl, (float(d[i]), float(ts[i])))
    print('  | slide %.1f mm at %.2f' % sl)


if __name__ == '__main__':
    m = importlib.import_module(sys.argv[1])
    o = getattr(m, sys.argv[2])(640, 360)
    for n, q in people(o):
        check(n, q, float(sys.argv[3]), float(sys.argv[4]))
