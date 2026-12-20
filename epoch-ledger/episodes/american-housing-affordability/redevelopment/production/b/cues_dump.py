#!/usr/bin/env python3
"""What happens on the table in chapters 2 to 6, read from the scenes themselves, for the sound (sound/fx_b.py) and the
score (sound/score_b.py): every card, photograph, slip, tab, stack bundle, house, wall course, clock step, coupon run,
buyer, flag and lamp change, with the time it arrives and the time it settles.

The scenes are sampled every 1/15 s without being drawn (their items are built and their glass is drawn onto a 16 px
canvas), with the stage's drawing calls wrapped to note what they were asked to show.

    LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib \
        python3 cues_dump.py OUT_DIR [c2,c3,...]      -> OUT_DIR/obs_<chapter>.json
"""
import importlib
import json
import os
import sys
import time

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stage                       # noqa: E402

DT = 1.0 / 15.0
CHAPTERS = ['c2', 'c3', 'c4', 'c5', 'c6']


def R(v):
    return round(float(v), 1)


class Rec:
    def __init__(self):
        self.d = {}

    def note(self, kind, key, t, *vals):
        self.d.setdefault(kind, {}).setdefault(repr(key), []).append((round(t, 4),) + tuple(float(v) for v in vals))


def wrap_method(sc, name, fn):
    orig = getattr(sc, name)

    def w(*a, **k):
        fn(*a, **k)
        return orig(*a, **k)
    setattr(sc, name, w)


def dump(mod_name, out):
    m = importlib.import_module(mod_name)
    sc = m.Scene(320, 180)
    rec = Rec()
    T = {'t': 0.0}

    def g(a, k, i, name, default=0.0):
        return k[name] if name in k else (a[i] if len(a) > i else default)

    # the glass: cards, photographs, slips, coupons, chapter cards
    wrap_method(sc, 'card_flat', lambda *a, **k: rec.note('card', (k.get('seed', 11), R(a[5]), R(a[6])), T['t'], a[2], a[3], k.get('lift', 0.0)))
    wrap_method(sc, 'photo', lambda *a, **k: rec.note('photo', (k.get('seed', 21),), T['t'], a[3], a[4], g(a, k, 7, 'lift')))
    wrap_method(sc, 'slip', lambda *a, **k: rec.note('slip', (k.get('seed', 31), R(a[2]), R(a[3])), T['t'], a[2], a[3], 0.0))
    wrap_method(sc, 'coupons', lambda *a, **k: rec.note('coupons', (R(a[2]), R(a[3])), T['t'], a[2], a[3], a[7]))
    wrap_method(sc, 'chapter_card', lambda *a, **k: rec.note('chapter_card', (R(a[3]),), T['t'], a[3]))
    # standing things
    wrap_method(sc, 'stand', lambda *a, **k: rec.note('stand', (R(a[1]), R(a[2])), T['t'], a[1], a[2], k.get('up', 1.0)))
    wrap_method(sc, 'buyer', lambda *a, **k: rec.note('buyer', (R(a[1]), R(a[2]), g(a, k, 6, 'k', 0)), T['t'], a[1], a[2], g(a, k, 5, 'rise')))
    wrap_method(sc, 'flag', lambda *a, **k: rec.note('flag', (R(a[1]), R(a[2])), T['t'], a[1], a[2], a[3]))
    wrap_method(sc, 'bundle', lambda *a, **k: rec.note('bundle', (R(a[1]), R(a[2]), g(a, k, 6, 'seed', 0), bool(k.get('wood', False))), T['t'], a[1], a[2], a[3]))
    wrap_method(sc, 'house', lambda *a, **k: rec.note('house', (R(a[1]), R(a[2])), T['t'], a[1], a[2], g(a, k, 4, 'slide')))
    wrap_method(sc, 'look_era', lambda *a, **k: rec.note('look', (0,), T['t'], {'1970': 0, '1975': 1, '1981': 2, '1987': 3, '2020': 4, '2025': 5,
                                                                                'neutral': 6}[a[0]], {'1970': 0, '1975': 1, '1981': 2, '1987': 3, '2020': 4, '2025': 5, 'neutral': 6}[a[1]],
                                                                                a[2], k.get('dark', 1.0)))
    # module-level helpers the chapter imported by name
    if hasattr(m, 'house_z'):
        hz = m.house_z

        def house_z(cam, x, y, w, kit, z0=0.0, **k):
            rec.note('house_z', (R(x), R(y)), T['t'], x, y, z0)
            return hz(cam, x, y, w, kit, z0=z0, **k)
        m.house_z = house_z
    if hasattr(m, 'wall_item'):
        wi = m.wall_item

        def wall_item(st, cam, x, y, w, h, era):
            rec.note('wall', (R(x),), T['t'], x, y, h)
            return wi(st, cam, x, y, w, h, era)
        m.wall_item = wall_item
    if hasattr(m, 'clock_flat'):
        cf = m.clock_flat

        def clock_flat(st, c, t, through, years, era, ghosts=()):
            rec.note('clock', (0,), T['t'], years)
            return cf(st, c, t, through, years, era, ghosts)
        m.clock_flat = clock_flat

    surf = skia.Surface(16, 16)
    can = surf.getCanvas()
    t0, t1 = m.T0, m.T1
    n = int((t1 - t0) / DT) + 1
    tic = time.time()
    for i in range(n):
        t = t0 + i * DT
        T['t'] = t
        eye, target, lens = stage.keys(t, sc.KEYS)
        cam = stage.craft.Cam.look(320, 180, eye, target[:2], lens, target[2] if len(target) > 2 else 0.0)
        sc.items(cam, t)
        can.save()
        sc.flat(can, t, False)
        can.restore()
        sc.look(t)
    tabs = [{'appear': tb.appear, 'land': tb.land, 'gone': tb.gone, 'x': tb.at[0], 'y': tb.at[1], 'paper': bool(getattr(tb, 'paper', False))}
            for tb in sc.tabs]
    ks = sc.KEYS
    cuts = [ks[i + 1][0] for i in range(len(ks) - 1) if ks[i + 1][0] - ks[i][0] < 1.0 / 30.0 + 1e-6]
    consts = {k: float(v) for k, v in vars(m).items() if k.isupper() and isinstance(v, (int, float)) and not isinstance(v, bool)}
    json.dump({'chapter': mod_name, 'T0': t0, 'T1': t1, 'dt': DT, 'consts': consts, 'tabs': tabs, 'cuts': cuts, 'obs': rec.d},
              open(os.path.join(out, 'obs_%s.json' % mod_name), 'w'))
    print('%s: %d samples in %.0f s; %s' % (mod_name, n, time.time() - tic, ', '.join('%s %d' % (k, len(v)) for k, v in rec.d.items())))


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for c in (sys.argv[2].split(',') if len(sys.argv) > 2 else CHAPTERS):
        dump(c, out)
