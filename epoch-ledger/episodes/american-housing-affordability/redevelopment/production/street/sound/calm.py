#!/usr/bin/env python3
"""Second pass over the effects of Chapters 3 to 6 (December 22, refinement): fewer, softer, and none above the voice.

    calm.py EVENTS.json OUT.json [--steps none|few] [--cap EFFECTS.flac]

What was wrong, measured on the first mix: 290 footsteps in ten minutes (Chapters 1 and 2 have 22), many as loud as the
narrator; every board made three sounds (drop, light, pull up); hammers ran under whole sentences.
  steps   only where the walk is the point: the owner carrying the box in the lock-in scene, and the last strides before
          "They didn't". About 12 dB down, the top rolled off, no two alike.
  boards  the pull-up is silent, the stop is quiet, the light is a small sound.
  ending  nothing after the house has gone but music and voice.
--cap measures each effect in a finished effects stem and turns down whatever still stands out.
"""
import json
import sys

import numpy as np

STEP_DB = -12.0
BOX = (496.0, 501.8)                                              # the owner and the box
GOING = (939.6, 944.45)                                           # to the door that moves away
OVER = 965.0                                                      # after this: music and voice only
STORY = ('the house slides away', 'the bolt', 'the board stops', 'the wall stops', 'the house comes down', 'the ball lands', 'the last one is down', 'the project stops', 'the door goes')
CUT = {'relay': (-5, 5200), 'tap': (-4, 2600), 'slide': (-4, 4200), 'heavy': (-5, 1500), 'bundle': (-4, 2600), 'course': (-4, 3200), 'window_on': (-5, 4200), 'window_off': (-4, 4000),
       'knock': (-6, 2400), 'lumber': (-3, 3400), 'clip': (-4, 4200), 'pin_pull': (-4, 4200), 'whoosh': (-3, 3600), 'cloth': (-2, 5000), 'ratchet': (-3, 3400), 'slide_track': (-4, 2600),
       'door_slide': (-3, 3200), 'light_ticks': (-3, 5000), 'receipt': (-2, 5000), 'envelope': (-3, 4600), 'stamp': (-4, 2400), 'dip': (-3, 5000), 'lamp_off': (-3, 4000), 'door_close': (-3, 2400),
       'tick': (-3, 4600), 'rustle': (-2, 5000), 'chalk': (-1, 5200)}


def moved(ev):
    """What the picture changes of December 22 (evening) do to the sounds: the investor passage and the wall scene."""
    out = []
    for e in ev:
        t, act = e[0], e[1]
        if act in ('a card: LOWEST SINCE 1972', 'THE SIX GAO CHOSE lights', 'of all houses', 'twenty-five in Atlanta', 'four', 'to twenty-two') or 802.5 < t < 802.8:
            continue
        if 816.9 < t < 817.2:                                              # the last board of the passage comes on its number
            e = [t + 0.50] + e[1:]
        out.append(e)
    new = lambda t, act, s, g, pan=0.0: out.append([t, act, dict(sound=s, gain_db=g, pan=pan, pair=False), 'town' if t > 700 else 'lock'])
    new(793.55, 'one house in the four', 'window_on', -2.0, -0.2)
    new(812.70, 'Seattle', 'window_on', -4.0, -0.4)
    new(813.30, 'Jacksonville', 'window_on', -2.0, 0.4)
    new(496.42, 'he hitches the box up', 'bundle', -9.0, -0.2)
    return sorted(out, key=lambda q: q[0])


def calm(ev, steps='few'):
    out, knocks, last, lit = [], {}, {}, -9
    for e in ev:
        t, act, o, part = e[0], e[1], dict(e[2]), e[3]
        s = o['sound']
        if t > OVER:
            continue
        if s == 'footstep':
            if steps == 'none':
                continue
            if part and BOX[0] <= t <= BOX[1] and act.startswith('owner'):
                k = 'box'
            elif GOING[0] <= t <= GOING[1]:
                k = 'going'
            else:
                continue
            if t - last.get(k, -9) < (0.40 if k == 'box' else 0.52):   # one pair of feet, never a patter
                continue
            last[k] = t
            n = int(round(t * 1000))
            o.update(gain_db=STEP_DB + (1.5 if k == 'box' else 0.0) + ((n * 7919) % 100) / 100 * 2.4 - 1.2, soft=1500 + (n * 104729) % 700, weight=1.05 if k == 'box' else 0.85)
            out.append([t, act, o, part])
            continue
        if act == 'a board is pulled up':
            continue
        if s == 'knock' and act == 'a hammer':                         # heard at first, then only seen
            knocks[part] = knocks.get(part, 0) + 1
            if knocks[part] > 9:
                continue
            o['gain_db'] = o.get('gain_db', 0) - 0.7 * knocks[part]
        if part == 'end' and 880 < t < 912 and s in ('tap', 'tick'):   # the bill's lines appear without a tap each
            continue
        if act == 'again' and s == 'lamp_off':
            continue
        if s == 'relay':
            if t - lit < 0.6:
                continue
            lit = t
        g, c = CUT.get(s, (-2, 5000))
        if any(act.startswith(q) for q in STORY):
            g *= 0.5
        o['gain_db'] = o.get('gain_db', 0.0) + g
        o['soft'] = c
        out.append([t, act, o, part])
    return out


def cap(ev, stem, t0=11618 / 30):
    import soundfile as sf
    x, sr = sf.read(stem, dtype='float32', always_2d=True)
    c = np.concatenate([[0], np.cumsum((x.astype(np.float64) ** 2).mean(1))])
    h, w = 480, 2400
    i = np.arange(0, len(x) - w, h)
    e = 10 * np.log10((c[i + w] - c[i]) / w + 1e-12)
    n = 0
    for v in ev:
        k = int((v[0] - t0) * sr / h)
        seg = e[max(0, k - 2):k + 26]
        if not len(seg):
            continue
        top = -25.0 if any(v[1].startswith(q) for q in STORY) else -37.0 if v[2]['sound'] == 'footstep' else -31.0
        d = seg.max() - top
        if d > 0.3:
            v[2]['gain_db'] = round(v[2].get('gain_db', 0.0) - min(12.0, d), 2)
            n += 1
    print('turned down after measuring:', n)
    return ev


if __name__ == '__main__':
    a = sys.argv[1:]
    ev = json.load(open(a[0]))
    if '--cap' in a:
        ev = cap(ev, a[a.index('--cap') + 1])
    else:
        n = len(ev)
        ev = calm(moved(ev), a[a.index('--steps') + 1] if '--steps' in a else 'few')
        print(n, 'effects before,', len(ev), 'now;', sum(1 for q in ev if q[2]['sound'] == 'footstep'), 'footsteps')
    json.dump(ev, open(a[1], 'w'), indent=0)
