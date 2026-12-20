#!/usr/bin/env python3
"""Section B's effects (film 220.87 to 966.5 s, chapters 2 to 6): the table's own sounds, placed from what the scenes
show (b/cues_dump.py writes obs_<chapter>.json) and made by fx_a.py's sound makers, so chapters 2 to 6 sound like the
opening and chapter 1.

  cards, photographs, slips   a paper slide over the glass from the moment one starts to move to the moment it settles
                              (weight by size); a card that leaves slides off; nothing for what is already there on a cut
  split-flap tabs             stood up as they arrive, the flaps fall on the reading, laid face down when taken off
  stacks of pay, lumber       a bundle (or a stick of lumber) set down for each one that lands
  paper houses                a soft tap as each one is set on the glass
  walls                       a course of card for every 24 mm the wall rises (or loses)
  the clock                   a tick for each year the wedge passes
  coupons                     light ticks as they are lit, a run at a time
  buyers, flags, standing     stood up; a flag pinned
  the lamp                    its hum in the era's colour (the beds), a relay when the gel changes in shot, a dip when it
                              lowers, and the lamp going out at the end
Specific moments the scenes draw without the stage's calls (the INTEREST stamps, the contract stamp, the door) are
added by name from the chapters' word times.

    PYTHONPATH=/dev/shm/pylib python3 fx_b.py OBS_DIR OUT_DIR   -> OUT_DIR/effects_raw.wav (from 220.87 s), fx_cues.json
"""
import json
import math
import os
import sys
from ast import literal_eval

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fx_a                        # noqa: E402

T0B, T1B = 220.87, 966.5
FPS = 30.0
CH = ['c2', 'c3', 'c4', 'c5', 'c6']
HUM = {0: 'gold', 1: 'gold', 2: 'amber', 3: 'amber', 4: 'white', 5: 'teal', 6: 'white'}


def S(t, sound, action, **opt):
    opt['sound'] = sound
    opt.setdefault('pair', False)
    return (round(float(t), 4), action, opt)


def pan_of(x):
    return float(np.clip(x / 700.0, -0.6, 0.6))


def runs(rows, dt):
    """Split a thing's samples into the stretches it is on the table without a break."""
    out, cur = [], [rows[0]]
    for r in rows[1:]:
        if r[0] - cur[-1][0] > 1.6 * dt:
            out.append(cur)
            cur = []
        cur.append(r)
    out.append(cur)
    return out


def near(t, ts, tol=0.06):
    return any(abs(t - c) <= tol for c in ts)


def moves(run, tol=1.0):
    """(start of the arrival, its settle, start of a departure or None, last sample) for rows (t, x, y, lift)."""
    a = np.array(run)
    mid = a[len(a) // 2]
    still = (np.abs(a[:, 1] - mid[1]) < tol) & (np.abs(a[:, 2] - mid[2]) < tol) & (np.abs(a[:, 3] - mid[3]) < 0.5)
    i = int(np.argmax(still))
    j = len(a) - 1 - int(np.argmax(still[::-1]))
    dep = a[j, 0] if j < len(a) - 1 else None
    return a[0, 0], a[i, 0], dep, a[-1, 0]


def regroup(obs):
    """Things that move or grow change their keys as they go: walking figures are one figure (by their index), and a
    card whose size changes (a tape running out) is one card that grows: (rows, [(t, w)] growth)."""
    out = dict(obs)
    by = {}
    for key, rows in obs.get('buyer', {}).items():
        by.setdefault(repr((literal_eval(key)[2],)), []).extend(rows)
    out['buyer'] = {k: sorted(v) for k, v in by.items()}
    seeds = {}
    for key, rows in obs.get('card', {}).items():
        k = literal_eval(key)
        seeds.setdefault(k[0], []).append((k, rows))
    cards, grow = {}, {}
    for seed, lst in seeds.items():
        if len(lst) > 2:
            rows = sorted(r for k, rr in lst for r in rr)
            g = sorted((r[0], k[1]) for k, rr in lst for r in rr)
            cards[repr((seed, lst[-1][0][1], lst[-1][0][2]))] = rows
            grow[seed] = g
        else:
            for k, rows in lst:
                cards[repr(k)] = rows
    out['card'] = cards
    out['grow'] = grow
    return out


def chapter_events(d):
    ev = []
    t0, t1, dt = d['T0'], d['T1'], d['dt']
    cuts = list(d['cuts']) + [t0]
    C = d['consts']
    ch = d['chapter']
    obs = regroup(d['obs'])

    def at_cut(t):
        return near(t, cuts, 0.08) or t <= t0 + 0.05

    # cards, photographs, slips: arrivals and departures
    for kind in ('card', 'photo', 'slip'):
        for key, rows in obs.get(kind, {}).items():
            k = literal_eval(key)
            if kind == 'card' and k[0] in obs['grow']:
                continue
            size = math.sqrt(k[1] * k[2]) if kind == 'card' and len(k) >= 3 else 200.0
            weight = float(np.clip(size / 250.0, 0.45, 1.4)) if kind != 'photo' else 1.2
            for run in runs(rows, dt):
                a, s, dep, z = moves(run)
                x = run[-1][1]
                if s - a > 0.1 and not at_cut(a):
                    ev.append(S(a, 'slide', '%s %s slides in' % (kind, key), dur=float(np.clip(s - a, 0.2, 1.3)), weight=weight, pan=pan_of(x),
                                gain_db=-2.0 if kind == 'photo' else -4.0 + 3.0 * (weight - 1.0)))
                elif not at_cut(a) and z - a > 0.3:
                    ev.append(S(a, 'tap', '%s %s laid down' % (kind, key), weight=0.5 * weight, pan=pan_of(x), gain_db=-6.0))
                if dep is not None and z < t1 - 0.1 and not at_cut(z + dt) and z - dep > 0.1:
                    ev.append(S(dep, 'slide', '%s %s slides away' % (kind, key), dur=float(np.clip(z - dep, 0.2, 1.2)), weight=0.8 * weight,
                                settle=False, pan=pan_of(x), gain_db=-7.0))
    for seed, g in obs['grow'].items():
        g = np.array(g)
        ch_t = g[1:, 0][np.abs(np.diff(g[:, 1])) > 0.5]
        if len(ch_t):
            a_, b_ = ch_t[0] - dt, ch_t[-1]
            ev.append(S(a_, 'receipt', 'tape %d runs out' % seed, dur=float(max(0.3, b_ - a_)), pan=0.0, gain_db=-4))
    # split-flap tabs
    for tb in d['tabs']:
        p = pan_of(tb['x'])
        if not at_cut(tb['appear']):
            ev.append(S(tb['appear'], 'stand', 'tab stands up (%.0f)' % tb['x'], weight=0.6 if tb['paper'] else 0.8, pan=p, gain_db=-2))
        if tb['land'] > tb['appear'] + 0.1:
            ev.append(S(tb['land'], 'flip', 'tab flaps fall (%.0f)' % tb['x'], span=6 / FPS, turns=1, flaps=2, pan=p))
        if tb['gone'] < t1 - 0.1 and not at_cut(tb['gone']) and not at_cut(tb['gone'] + 0.02):
            ev.append(S(tb['gone'], 'fold', 'tab laid face down (%.0f)' % tb['x'], pan=p))
    # bundles and paper houses that drop onto the glass
    for kind, snd, col in (('bundle', 'bundle', 3), ('house_z', 'tap', 3)):
        for key, rows in obs.get(kind, {}).items():
            k = literal_eval(key)
            wood = kind == 'bundle' and k[3]
            for run in runs(rows, dt):
                a = np.array(run)
                rest = a[-1, col]
                hi = np.nonzero(a[:, col] > rest + 5.0)[0]
                if not len(hi):
                    continue
                low = np.nonzero((a[:, col] <= rest + 1.5) & (np.arange(len(a)) > hi[0]))[0]
                if not len(low):
                    continue
                tl = a[low[0], 0]
                if kind == 'bundle':
                    ev.append(S(tl, 'lumber' if wood else 'bundle', '%s lands %s' % ('lumber' if wood else 'bundle', key), pan=pan_of(a[0, 1]),
                                gain_db=-4.0 if wood else -2.0))
                else:
                    ev.append(S(tl, 'tap', 'paper house set down %s' % key, weight=0.7, pan=pan_of(a[0, 1]), gain_db=-5.0))
    # houses that slide in (the stage's house)
    for key, rows in obs.get('house', {}).items():
        for run in runs(rows, dt):
            r2 = [(r[0], r[1], r[2], r[3]) for r in run]
            a, s, dep, z = moves(r2)
            if s - a > 0.1 and not at_cut(a):
                ev.append(S(a, 'slide', 'house slides in %s' % key, dur=float(np.clip(s - a, 0.2, 1.2)), weight=1.2, pan=pan_of(run[0][1]), gain_db=-3))
    # walls: a course per 24 mm
    for key, rows in obs.get('wall', {}).items():
        for run in runs(rows, dt):
            a = np.array(run)
            courses = np.floor(a[:, 3] / 24.0)
            last = -10.0
            for i in range(1, len(a)):
                if courses[i] != courses[i - 1] and not at_cut(a[i, 0]) and a[i, 0] - last > 0.07:
                    up = courses[i] > courses[i - 1]
                    ev.append(S(a[i, 0], 'course', 'wall course %s %s' % ('up' if up else 'off', key), k=int(courses[i]) % 7,
                                pan=pan_of(a[i, 1]), gain_db=0.0 if up else -4.0))
                    last = a[i, 0]
    # the clock: a tick per year
    for key, rows in obs.get('clock', {}).items():
        for run in runs(rows, dt):
            a = np.array(run)
            yrs = np.floor(a[:, 1] + 1e-6)
            prev = -10.0
            for i in range(1, len(a)):
                if yrs[i] != yrs[i - 1] and not at_cut(a[i, 0]):
                    fast = a[i, 0] - prev < 0.15
                    ev.append(S(a[i, 0], 'tick', 'clock hand steps one year (%d)' % yrs[i], pan=0.2, gain_db=-6 if fast else -3))
                    prev = a[i, 0]
    # coupons lit, a run at a time
    for key, rows in obs.get('coupons', {}).items():
        for run in runs(rows, dt):
            a = np.array(run)
            n = np.floor(a[:, 3] + 1e-6)
            i = 1
            while i < len(a):
                if n[i] > n[i - 1] and not at_cut(a[i, 0]):
                    j = i
                    while j + 1 < len(a) and n[j + 1] >= n[j] and a[j + 1, 0] - a[j, 0] < 0.2 and n[j + 1] > n[i - 1]:
                        if n[j + 1] == n[j] and (j + 2 >= len(a) or n[j + 2] == n[j]):
                            break
                        j += 1
                    cnt = int(n[j] - n[i - 1])
                    span = max(a[j, 0] - a[i, 0], 0.05)
                    k = int(min(cnt, 14))
                    ev.append(S(a[i, 0], 'light_ticks', 'coupons lit (%d)' % cnt, count=max(1, k), interval=float(np.clip(span / max(k, 1), 0.035, 0.3)),
                                pan=pan_of(a[i, 1]), gain_db=-2))
                    i = j + 1
                else:
                    i += 1
    # buyers, flags, standing cards
    for kind in ('buyer', 'stand', 'flag'):
        for key, rows in obs.get(kind, {}).items():
            for run in runs(rows, dt):
                if at_cut(run[0][0]):
                    continue
                if kind == 'flag':
                    ev.append(S(run[0][0], 'pin', 'flag pinned %s' % key, pan=pan_of(run[0][1]), gain_db=-2))
                else:
                    ev.append(S(run[0][0], 'stand', '%s stands up %s' % (kind, key), weight=0.45 if kind == 'buyer' else 0.8, pan=pan_of(run[0][1]),
                                gain_db=-4 if kind == 'buyer' else -2))
    # chapter cards
    for key, rows in obs.get('chapter_card', {}).items():
        tc = literal_eval(key)[0]
        ev.append(S(tc, 'slide', 'chapter card slides onto the glass', dur=0.55, weight=1.2))
    # the lamp: era changes in shot, dips, and the last lamp going out
    look = np.array(obs.get('look', {}).get('(0,)', []))
    if len(look):
        dom = np.where(look[:, 3] > 0.5, look[:, 2], look[:, 1])
        for i in range(1, len(look)):
            if HUM[int(dom[i])] != HUM[int(dom[i - 1])] and not at_cut(look[i, 0], ) and not near(look[i, 0], cuts, 0.6):
                ev.append(S(look[i, 0] - 0.3, 'relay', 'lamp changes gel', gain_db=-2))
        dark = look[:, 4]
        for i in range(1, len(look)):
            if dark[i - 1] > 0.97 >= dark[i]:
                ev.append(S(look[i, 0], 'dip', 'lamp dips', gain_db=0))
    # named moments
    if ch == 'c2':
        for i in range(12):                                        # each coupon stamped INTEREST
            ev.append(S(C['MONEY'] - 0.9 + 0.11 * i + 0.45, 'stamp', 'coupon stamped INTEREST (%d)' % (i + 1), lift=False,
                        pan=pan_of(-650 + 118 * i), gain_db=-8 - 2 * (i % 2)))
        t0s, per = C['SIGNED'] - 3.3, 3.5 / 3.0                    # the contract stamp: 1970, 1981, 2025
        for k in range(3):
            ev.append(S(t0s + (k + 0.3) * per, 'stamp', 'the stamp prints the year (%d)' % k, lift=True, pan=0.15, gain_db=-1))
    if ch == 'c6':
        ev.append(S(C['DOOR'] - 0.9, 'door_open', 'paper door opens', dur=1.1, pan=-0.1, gain_db=-2))
        ev.append(S(C['DOOR'] + 0.1, 'slide', 'the door slides out of the way', dur=1.2, weight=1.3, settle=False, pan=-0.4, gain_db=-6))
        ev.append(S(t1 - 2.6, 'lamp_off', 'lamp goes out', pan=0.0, gain_db=-2))
    return ev


def beds_of(datas):
    """The lamp's hum in each era's colour, joined into stretches; short flickers of colour are absorbed."""
    segs = []
    for d in datas:
        look = np.array(d['obs'].get('look', {}).get('(0,)', []))
        if not len(look):
            segs.append((d['T0'], d['T1'], 'white'))
            continue
        dom = np.where(look[:, 3] > 0.5, look[:, 2], look[:, 1])
        cur, a = HUM[int(dom[0])], d['T0']
        for i in range(1, len(look)):
            h = HUM[int(dom[i])]
            if h != cur:
                segs.append((a, look[i, 0], cur))
                cur, a = h, look[i, 0]
        segs.append((a, d['T1'], cur))
    merged = []
    for a, b, h in segs:
        if merged and (merged[-1][2] == h or b - a < 1.5):
            merged[-1] = (merged[-1][0], b, merged[-1][2])
        else:
            merged.append((a, b, h))
    return [(a, b, 'hum', h) for a, b, h in merged]


def thin(ev, window=0.10, keep=3):
    """At most `keep` sounds start in any `window`; the rest of a crowd are 6 dB down (a row of houses, a grid of cards)."""
    ev = sorted(ev, key=lambda e: e[0])
    out = []
    for i, e in enumerate(ev):
        crowd = sum(1 for f in out[-8:] if e[0] - f[0] < window)
        if crowd >= keep:
            e[2]['gain_db'] = e[2].get('gain_db', 0.0) - 6.0
        out.append(e)
    return out


def dedupe(ev, window=0.04):
    """Two of the same sound within 40 ms are one thing seen twice (a clock drawn with its shadow, two walls in step):
    keep the first."""
    out = []
    for e in sorted(ev, key=lambda e: e[0]):
        if any(f[2]['sound'] == e[2]['sound'] and e[0] - f[0] < window for f in out[-6:]):
            continue
        out.append(e)
    return out


def main(obs_dir, out):
    os.makedirs(out, exist_ok=True)
    datas = [json.load(open(os.path.join(obs_dir, 'obs_%s.json' % c))) for c in CH]
    ev = []
    for d in datas:
        ev += chapter_events(d)
    ev = thin(dedupe(ev))
    beds = beds_of(datas)
    fx, log = fx_a.render(ev, beds, dur=T1B - T0B, seed=1981, t0=T0B)
    sf.write(os.path.join(out, 'effects_raw.wav'), fx.astype(np.float32), fx_a.SR, subtype='FLOAT')
    json.dump({'events': log, 'beds': beds}, open(os.path.join(out, 'fx_cues.json'), 'w'), indent=1)
    kinds = {}
    for c in log:
        kinds[c['sound']] = kinds.get(c['sound'], 0) + 1
    print('%d sounds: %s; %d bed stretches' % (len(log), ', '.join('%s %d' % kv for kv in sorted(kinds.items(), key=lambda kv: -kv[1])), len(beds)))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
