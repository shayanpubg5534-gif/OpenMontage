#!/usr/bin/env python3
"""The street scenes' sounds: every one is the sound of something seen, at the moment it is seen to happen.

    events.py LOG.json[,LOG.json...] OUT.json

Two sources. log_scene.py's record of the scenes' own drawing calls gives the boards that drop and light, the cards, and
every heel that lands. The rest (walls, frames, lumber, windows, the house that slides away) is written here from the
same constants the pictures are drawn from.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(HERE)]
import s_cost as CO                 # noqa: E402
import s_end as EN                  # noqa: E402
import s_lock as LK                 # noqa: E402
import s_more as MO                 # noqa: E402
import s_pay as PY                  # noqa: E402
import s_ratio as RA                # noqa: E402
import s_site as SI                 # noqa: E402
import s_town as TN                 # noqa: E402
import s_walls as WA                # noqa: E402
from world import w                 # noqa: E402

E = []


def ev(t, sound, action, gain=0.0, pan=0.0, **o):
    E.append([round(float(t), 3), action, dict(o, sound=sound, gain_db=gain, pan=round(max(-0.8, min(0.8, pan)), 2), pair=False)])


def courses(a, b, n, action, pan=0.0, gain=0.0, last=True):
    """A stack that grows (or shrinks): n courses, slow at both ends as the picture is, and a set-down."""
    for k in range(n):
        u = (k + 0.5) / n
        x = 0.5 - math.sin(math.asin(1 - 2 * u) / 3)                     # the inverse of the pictures' ease
        ev(a + (b - a) * x, 'course', action, gain, pan, k=k)
    if last:
        ev(b - 0.02, 'bundle', action + ', and it is down', gain - 1, pan, weight=1.1)


def walls():
    ev(WA.T_DROP - 0.25, 'slide', 'the payment wall sinks', 4, 0.2, dur=1.15, bright=0.4, weight=1.6)
    ev(WA.T_DROP + 0.90, 'heavy', 'the wall stops', 1, 0.2)
    ev(WA.T_DROP + 0.70, 'window_on', 'the house shows over it', 0, 0.25)
    ev(WA.T_OTHER + 1.25, 'tap', 'his hand on the other wall', -4, -0.2, weight=0.4)
    courses(WA.T_BACK, WA.T_63 + 0.3, 8, 'the payment wall is back', 0.2, 1, last=False)
    ev(WA.T_63 + 0.30, 'heavy', 'the wall is up', 3, 0.2)
    ev(WA.T_33 - 0.25, 'slide', 'the first payment sheet', 0, -0.25, dur=0.4)
    ev(WA.T_63B - 0.25, 'slide', 'the second payment sheet', 0, 0.25, dur=0.4)
    ev(WA.T_63B + 1.0, 'receipt', 'it grows by 41 percent', 2, 0.25, dur=1.5)
    ev(WA.T_41, 'relay', '+41% lights', 0, 0.25)


def peak():
    ev(MO.T22 - 0.1, 'slide_track', 'the house moves off', 3, 0.4, dur=MO.T115 + 0.7 - MO.T22, stones=3, weight=1.5)
    ev(MO.T25 - 0.1, 'slide_track', 'and comes part of the way back', 1, 0.4, dur=1.4, stones=2, weight=1.4)


def lock():                                                              # from improve/pilot_sound.py, then the street
    for t, s, a, g, p, o in (
            (494.70, 'relay', '3% lights', -3, -.45, {}), (496.06, 'relay', '6% lights', 0, .45, {}),
            (498.46, 'bundle', 'a sheet lands', 1, .1, dict(weight=0.9)), (498.90, 'bundle', 'a sheet lands', 2, .1, dict(weight=1.1)),
            (499.30, 'bundle', 'a sheet lands', 3, .1, dict(weight=1.3)), (499.54, 'bundle', 'a sheet lands', 3, .1, dict(weight=1.4)),
            (499.84, 'bundle', 'the last piece lands', 2, .1, dict(weight=1.2)), (500.72, 'slide', 'the extra sheets slide off', 3, .2, dict(dur=0.42)),
            (501.24, 'tap', 'the sheets land in the street', 1, .4, dict(weight=1.0)), (501.31, 'tap', 'and settle', 0, .42, dict(weight=0.8)),
            (501.72, 'heavy', 'the box is down', 2, -.25, {}), (501.73, 'bundle', 'the box is down', 3, -.25, dict(weight=1.6)),
            (502.05, 'cloth', 'he turns', 0, -.2, {}), (502.80, 'cloth', 'he sits', 2, -.15, dict(dur=0.35)),
            (502.97, 'window_off', 'a window goes dark', 0, .3, {}), (503.27, 'window_off', 'and another', 0, .6, {}),
            (503.91, 'heavy', 'the board stops', 3, 0, {}), (503.90, 'door_close', 'the bolt', 0, 0, {}), (503.93, 'relay', 'it lights', 1, 0, {})):
        ev(t, s, a, g, p, **o)
    for i, t in LK.FALL.items():
        ev(t + 0.02, 'pin_pull', 'a sale sign is pulled up', 3, (LK.HX[i] - 1) / 6)
        ev(t + 0.42, 'window_off', 'its windows go dark', -1, (LK.HX[i] - 1) / 6)
    ev(LK.T_GAP - 0.2, 'slide', 'the card', -1, -0.4, dur=0.35)
    ev(LK.T_HOW + 0.05, 'slide', 'the outlined card', -1, 0.4, dur=0.35)


def loose():
    for i in (0, 1, 3, 4):
        ev(w(MO.S2, 'mortgages') - 0.15 + 0.07 * abs(i - 2) + 0.18, 'tap', 'a rate sign stands up on its lawn', 0, (i - 2) / 2.6, weight=0.9)
    ev(MO.T6 + 0.05, 'heavy', 'his new sign stands up', 0, 0.1)
    ev(MO.T6 + 0.08, 'relay', '6% or more lights', 1, 0.1)


def three():
    for i, p in enumerate((-0.45, 0.0, 0.45)):
        a, b = MO.Three.span(i)
        tw = (w(MO.A1, 'near'), w(MO.A1, '31'), w(MO.A1, '46'))[i]
        ev(a, 'slide', 'one wall sinks', 4, p, dur=0.55, bright=0.4, weight=1.5)
        ev(a + 0.52, 'heavy', 'to its 2020 mark', 0, p)
        ev(tw - 0.12, 'relay', 'its sign lights', 0, p)
        ev(b, 'slide', 'and stands up again', 2, p, dur=0.45, bright=0.35, weight=1.4)
        ev(b + 0.43, 'heavy', 'at today\'s height', 1, p)
        ev(MO.TMEAS + 0.02 * i, 'slide', 'the distance, marked', -2, p, dur=0.5)
    ev(MO.T20 - 0.2, 'chalk', 'the 2020 marks', 3, 0.0, dur=0.45, dashes=4)


def pay():
    ev(PY.T_25 - 0.9, 'leaves', 'the street turns to 2025', 0, -0.3, dur=1.0)
    ev(PY.T_PAY - 0.50, 'rustle', 'he takes out the statement', 3, -0.15, dur=0.4)
    ev(PY.T_14 - 0.15, 'slide', 'the strip of a month\'s income', 1, 0.0, dur=0.4)
    ev(PY.T_17 - 0.25, 'slide', 'the payment\'s share widens', 2, 0.1, dur=0.5)
    ev(PY.T_17 + 0.28, 'tap', 'and stops', 0, 0.1, weight=0.7)
    courses(PY.T_58 - 1.3, PY.T_58, 3, 'her blocks grow', 0.35, 3)


def night():
    for k, i in enumerate(MO.WARM):
        ev(MO.TSTILL - 0.9 + 0.13 * k + 0.12, 'window_on', 'a house with a rate under 4%', -1 if k % 2 == 0 else -4, MO.SPOTS[i][0] / 9)
    for k, i in enumerate(MO.COOL):
        ev(MO.THALF - 0.5 + 0.28 * k + 0.15, 'window_off', 'one of them goes dark', 3, MO.SPOTS[i][0] / 9)
    ev(MO.T61, 'relay', '6.1% lights on the lawn', 1, 0.4)


def young():
    for i in range(4):
        ev(MO.T41 - 0.60 + 0.12 * i + 0.20, 'clip', 'a key goes up', 2, (i - 4.5) / 7)
    ev(MO.TAND - 0.35, 'leaves', '1982 becomes 2025', -1, 0.0, dur=1.0)
    ev(MO.T37 - 0.20, 'receipt', 'part of the fourth key goes', 2, -0.2, dur=0.45)


def region():
    for i, (n, r) in enumerate(MO.RG.items()):
        p = r[1] / 7
        ev(w(MO.R1, 'you') + 0.16 * i + 0.28, 'bundle', 'a region\'s blocks are set down', 0, p, weight=0.9)
        courses(r[5] - 0.62, r[5] + 0.25, 2 if n != 'NORTHEAST' else 5, n.lower() + ' rises', p, 2)
    ev(MO.TBY - 0.1, 'whoosh', '1975 becomes 2025', 0, 0, dur=1.3)


def site():
    for i, t in enumerate(SI.UP):
        x = SI.SLOTS[i][0]
        if i < 5 or i % 2:
            ev(t + 0.26, 'lumber', 'a frame stands up', 1 if i < 5 else -2, x / 9)
    for t0, a, b, p in ((0.31 * 0, 655.4, SI.T_CRASH - 0.4, -0.5), (0.31, 655.4, SI.T_CRASH - 0.2, -0.2), (0.93, 658.0, SI.T_CRASH + 0.4, 0.4)):
        k = math.ceil(a * 1.9 + t0)
        while (k + 0.73 - t0) / 1.9 < b:                                 # the hammer lands at 0.73 of its swing
            t = (k + 0.73 - t0) / 1.9
            if t > SI.CUT + 0.1:
                ev(t, 'knock', 'a hammer', -3 if t < 661 else -7, p, weight=0.8)
            k += 1
    for i in range(16, 3, -1):
        ev(SI.T_CRASH + 0.10 + 0.20 * (16 - i) + 0.36, 'lumber' if i % 2 == 0 else 'tap', 'a frame falls', 2 if i % 2 == 0 else 1, SI.SLOTS[i][0] / 9, **({} if i % 2 == 0 else dict(weight=1.4)))
    ev(SI.T_CRASH + 0.2, 'ratchet', 'the crane runs down', 0, -0.6, dur=1.1, rate=7.0)
    ev(SI.T_CRASH + 2.75, 'heavy', 'the last one is down', 2, 0.3)
    for i in range(4, 9):
        ev(SI.T_25 + 0.75 + 0.36 * (i - 4) + 0.26, 'lumber', 'building again', 0, SI.SLOTS[i][0] / 9)
    ev(SI.T_45 - 0.1, 'chalk', 'the frames that are missing', 2, 0.2, dur=0.8, dashes=8)


def ratio():
    for i in range(9):
        ev(687.9 + 0.36 * i + 0.26, 'bundle', 'a home is set down' if i < 8 else 'part of a ninth', 1 if i < 8 else -3, ((i % 5) - 2) / 4, weight=1.0 if i < 8 else 0.5)
    ev(RA.T_84 + 0.6, 'chalk', 'the lots with no home', 3, 0.4, dur=0.7, dashes=7)
    for i in range(5):
        ev(RA.C1 - 0.35 + 0.13 * i + 0.40, 'bundle', 'a decade stands up', 0, (i - 2) / 3, weight=1.0)
    ev(RA.C1 + 0.1, 'string_tie', 'the cord at 100', -2, 0, dur=0.6)
    ev(RA.T_LOW + 0.25, 'chalk', 'the gap up to the cord', 1, 0.5, dur=0.4, dashes=5)
    for i in range(4):
        ev(RA.T_COMP - 0.35 + 0.16 * i, 'rustle', 'an offer goes up', 2, (-0.5, 0.5, -0.3, 0.3)[i], dur=0.3)
    ev(RA.T_PUSH - 0.1, 'ratchet', 'price and rent are winched up', 2, 0.0, dur=1.6, rate=9.0)
    ev(RA.T_DEMO + 0.55, 'heavy', 'the ball lands', 4, 0.5)
    ev(RA.T_DEMO + 0.75, 'lumber', 'the house comes down', 3, 0.5)
    ev(RA.T_DEMO + 1.25, 'lumber', 'and settles', 0, 0.5)
    ev(RA.T_MANU - 0.6, 'toy_car', 'a home on wheels', 6, 0.5, dur=1.7)


def cost():
    for i in range(10, 15):
        ev(CO.T_42 - 1.35 + 0.30 * (i - 10), 'lumber' if i < 14 else 'tap', 'a dearer board lands', 3 if i < 14 else 0, -0.2)
    ev(w(CO.D2, 'raise'), 'ratchet', 'the break-even mark climbs', 2, 0.35, dur=CO.T_BE + 0.5 - w(CO.D2, 'raise'), rate=8.0)
    ev(CO.T_CANT, 'heavy', 'it is out of reach', 1, 0.35)
    ev(CO.T_STALL - 0.02, 'lamp_off', 'the lamps go out', 2, 0.1)
    ev(CO.T_STALL + 0.12, 'door_close', 'the project stops', 0, 0.1)
    for k in range(3):
        ev(CO.T_HOW + 0.28 * k, 'chalk', 'a home that could stand here', 2, (-0.2, 0.2, 0.55)[k], dur=0.28, dashes=3)
    ev(CO.T_LOT - 0.05, 'stakes', 'the rule goes into the lawn', 3, -0.1)
    for k in range(1, 9):
        ev(CO.T_APP - 0.15 + 0.40 * k, 'leaves' if k % 4 in (1, 2) else 'cloth', 'a season turns', 0 if k % 4 in (1, 2) else 4, 0.3 * (-1) ** k, dur=0.35)


def town():
    wk = TN.Row.__dict__
    for i in range(4):
        ev(TN.T_GAO - 0.1 + 0.16 * i, 'window_off', 'back to 2011: a house goes dark', 1, (i - 1.5) / 2.2)
    for j, t in enumerate(PAS):
        ev(t + 0.02, 'pin_pull', 'the foreclosure sign comes out', 2, (j - 1.5) / 2.2)
        ev(t + 0.25, 'window_on', 'the new owner\'s light', 2, (j - 1.5) / 2.2)
        ev(t + 0.12, 'clip', 'one more key', -1, (j - 1.5) / 2.2)
    for k in range(3):
        ev(TN.T_3 - 0.10 + 0.22 * k, 'window_on', 'one house in the hundred', 4, (-0.4, 0.2, -0.5)[k])
    ev(TN.T_QUA - 0.50, 'light_ticks', 'twenty-five in Atlanta', 5, 0.0, count=8, interval=0.085)
    for j in range(4):
        ev(TN.T_4 - 0.18 + 0.1 * j, 'window_on', 'four', 2, 0.0)
    ev(TN.T_22 - 0.33, 'light_ticks', 'to twenty-two', 4, 0.0, count=6, interval=0.085)
    for j in range(3):
        ev(TN.T_ALL3 - 0.13 + 0.16 * j, 'window_on', 'of all houses', 3, 0.0)
    ev(TN.T_FELL, 'window_off', 'their holdings fell', 3, 0.0)
    ev(TN.T_HIGH - 0.2, 'ratchet', 'prices and rents go up a post', 1, -0.35, dur=1.6, rate=8.0)
    k = math.ceil((TN.T_HELP - 0.4) * 2)
    while (k + 0.73) / 2 < TN.T_STAB + 1.1:
        ev((k + 0.73) / 2, 'knock', 'a repair', -2, 0.4, weight=0.8)
        k += 1
    ev(TN.T_STAB + 0.1, 'window_on', 'the repaired house lights', 2, 0.4)
    a, b = w(TN.H2, 'gap') - 0.3, TN.T_2008 + 0.1
    courses(a, b, 5, 'the blocks grow, 1970 to 2008', 0.25, 3)


def end():
    ev(EN.T72 - 0.75, 'slide_track', 'the house moves off', 3, 0.4, dur=0.95, stones=2, weight=1.5)
    ev(EN.T95 - 0.85, 'slide_track', 'and again', 3, 0.45, dur=1.05, stones=3, weight=1.6)
    K = dict(bill=w(EN.B2, '2025') - 0.1, tot=w(EN.B2, '2,500'), rep=w(EN.B3, 'repairs'), ut=w(EN.B3, 'utilities'), fee=w(EN.B3, 'fees'), bef=w(EN.B3, 'before'), p35=w(EN.B3, '35'))
    ev(K['bill'] + 0.1, 'envelope', 'the bill', 1, 0.4)
    ev(K['tot'], 'stamp', 'about $2,500', -2, 0.4, lift=False)
    for q in ('principal', 'interest', 'property', 'insurance'):
        ev(w(EN.B2, q), 'tap', q, -2, 0.4, weight=0.6)
    for i in range(7):
        if i % 2 == 0:
            ev(K['p35'] + 0.05 * i, 'tick', 'seven of twenty parts', -3, 0.35)
    ev(K['bef'] + 0.05, 'slide', 'a second sheet', 1, 0.4, dur=0.45)
    ev(K['rep'], 'dip', 'the ceiling drips', 5, -0.2)
    ev(K['rep'] + 0.42, 'dip', 'again', 3, -0.2)
    ev(K['ut'] + 0.06, 'lamp_off', 'the lamp dips', -2, -0.1)
    ev(K['ut'] + 0.66, 'lamp_off', 'and again', -4, -0.1)
    ev(K['fee'], 'envelope', 'an envelope', 0, -0.3)
    T = dict(bill=w(EN.C2, 'takes'), y25=w(EN.C2, '2025'), lon=w(EN.C2, 'getting'), sin=w(EN.C2, 'single'))
    ev(T['bill'] - 0.1, 'slide', 'the payment wall sinks', 3, 0.2, dur=min(2.6, T['y25'] + 0.4 - T['bill']), bright=0.35, weight=1.4)
    ev(T['y25'] + 0.28, 'heavy', 'it stops', 0, 0.2)
    courses(T['lon'], T['lon'] + 1.4, 5, 'the wall to get in rises', -0.3, 2)
    courses(T['sin'] - 0.25, T['sin'] + 0.75, 3, 'higher still for one earner', -0.3, 2)
    a = w(EN.E1, 'prices') - 0.1
    D = EN.T_DIDNT - 0.08
    ev(D, 'door_slide', 'the house slides away as they reach for it', 6, 0.15, dur=1.9, stones=6, weight=1.8, land=False, leave=True)
    ev(D + 0.05, 'whoosh', 'the house slides away', 4, 0.2, dur=1.6)
    T = dict(inc=w(EN.G2, 'income'), ten=w(EN.G2, 'tenfold'), pr=w(EN.G3, 'price'), e18=w(EN.G3, '18'), over=w(EN.G3, 'over'))
    courses(T['inc'] + 0.1, T['ten'] + 0.2, 9, 'ten blocks of pay', -0.3, 1)
    courses(T['pr'] + 0.2, T['e18'] + 0.1, 17, 'almost eighteen of price', 0.3, 2)
    T = dict(into=w(EN.G4, 'into'), end=w(EN.G4, end=True))
    a, b = T['into'] - 0.45, T['end'] - 0.15
    ev(a, 'slide_track', 'the door goes, stone by stone', 5, 0.0, dur=b - a, stones=4, weight=1.7, leave=False)
    t1 = T['end'] + 3.0
    ev(t1 - 0.62, 'cloth', 'they take hands', 6, -0.2, dur=0.35)
    ev(t1 + 0.60, 'window_on', 'the first stone lights', 4, -0.05)
    for i in range(2):
        ev(EN.END0 + 0.3 + 0.12 * i, 'slide', 'a place for the next video', -3, (-0.35, 0.35)[i], dur=0.45)
    ev(EN.END0 + 1.0, 'tap', 'the subscribe circle', -3, 0.35, weight=0.6)


FEET = {'owner': 0.9, 'woman': 0.75, 'single_w': 0.75, 'single_w2': 0.75, 'crew1': 1.05, 'crew2': 1.05, 'builder': 1.0}
CROWD = {'lock', 'ratio', 'site', 'young'}


def logged(log):
    for part, r in log.items():
        last = -9
        for s in r['steps']:
            busy = part in CROWD and s['h'] < 0.35
            if busy and s['t'] - last < 0.19:                             # a crowd's feet: a few, not all
                continue
            last = s['t']
            g = -2 + 20 * math.log10(max(0.12, min(1.0, s['h'] / 0.42)))   # nearer is louder
            ev(s['t'], 'footstep', s['who'] + ' walks', max(-11, g) - (3 if busy else 0), (s['x'] - 0.5) * 1.3, weight=FEET.get(s['who'], 0.95))
        for b in r['items']:
            if b['t'] <= 0 or not b['key'] and b['kind'] == 'lit':
                continue
            p = (b.get('x', 0.5) - 0.5) * 1.2
            if b['kind'] == 'lit':
                ev(b['t'], 'relay', b['key'] + ' lights', -2, p)
            elif b['kind'] == 'gone':
                ev(b['t'] + 0.05, 'slide', 'a board is pulled up', -7, p, dur=0.28)
            elif b['kind'] == 'board':
                ev(b['t'] + 0.26, 'tap', 'a board stops on its cords', -3, p, weight=0.9)
            elif b.get('slide'):
                pass
            else:
                ev(b['t'] + 0.10, 'slide', 'a card: ' + b['key'], -4, p, dur=0.32)


if __name__ == '__main__':
    log = {}
    for p in sys.argv[1].split(','):
        log.update(json.load(open(p)))
    PAS = TN.Row(64, 36).pas
    for fn in (walls, peak, night, lock, loose, three, pay, young, region, site, ratio, cost, town, end):
        n = len(E)
        fn()
        for e in E[n:]:
            e.append(fn.__name__)
    n = len(E)
    logged(log)
    for e in E[n:]:
        e.append('log')
    E.sort(key=lambda r: r[0])
    out, seen = [], []
    for e in E:                                                          # no pile-ups: the same sound twice within 40 ms is one
        if any(o[2]['sound'] == e[2]['sound'] and abs(o[0] - e[0]) < 0.04 for o in out[-6:]):
            continue
        if e[2]['sound'] == 'relay' and any(o[2]['sound'] == 'relay' and abs(o[0] - e[0]) < 0.12 for o in out[-8:]):
            continue
        out.append(e)
    json.dump(out, open(sys.argv[2], 'w'), indent=0)
    print(len(E), 'events,', len(out), 'kept;', 'dropped as doubles', len(E) - len(out))
