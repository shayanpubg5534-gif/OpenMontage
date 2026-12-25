#!/usr/bin/env python3
"""The same check as check_people.py for the couple at the kitchen table: `check_seated.py opening|kitchen [T0 T1]`."""
import sys

from check_people import *                                                                               # noqa: F401,F403
import dollhouse as D

if __name__ == '__main__':
    if sys.argv[1] == 'kitchen':
        import s_end
        k = s_end.Kitchen(640, 360)
        fn = lambda w: (lambda t: k.pose(w, t))
        t0, t1 = 874.6, 903.1
    else:
        c = D.Couple()
        fn = lambda w: (lambda t: ({'w': c.w, 'm': c.m}[w], c.pose(w, t)[0]))
        t0, t1 = 195.0, 203.1
    if len(sys.argv) > 3:
        t0, t1 = float(sys.argv[2]), float(sys.argv[3])

    class Q:                                                                                             # what check() asks of a person
        def __init__(self, g):
            self.g, self.f = g, g(t0)[0].f

        def pose(self, t):
            return self.g(t)[1]
    for w_ in 'wm':
        check(w_, Q(fn(w_)), t0, t1)
