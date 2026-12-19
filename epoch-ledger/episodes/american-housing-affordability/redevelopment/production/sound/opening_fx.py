#!/usr/bin/env python3
"""Sound effects for the revised opening (0 to 88 s), cued from the picture's own timelines.

Synthesized from noise and sine waves (synth.py, carried over from the pilots); no recording is used. Unlike the
pilot, nothing here holds a chord or climbs a scale: the score now carries all harmony, so the effects stay
unpitched or nearly so (taps, ticks, paper, the lamp's hum, the air of the street) and never argue with it.

    opening_fx.py  -> imported by mix.py: build() returns (stereo effects, cues)
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, PROD)
sys.path.insert(0, os.path.join(PROD, 'opening'))
import street as S                 # noqa: E402
import table_shots as TS           # noqa: E402
import clock as CK                 # noqa: E402
from synth import *                # noqa: E402,F401,F403
import synth                       # noqa: E402

DUR = 88.0


def pan_of(x, z, t):
    cam, _ = S.camera(t)
    (ex, ey, ez), f, hz, sh = cam
    sx = 0.5 + sh * (1.0 / 2560.0) + f * (x - ex) / max(0.5, z - ez)
    return float(np.clip((sx - 0.5) * 1.5, -0.75, 0.75))


def snip(rng):
    """Two blades meeting: a bright metallic tick with a short ring, and the paper parting."""
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    ring = (np.sin(2 * np.pi * 3150 * t) + 0.6 * np.sin(2 * np.pi * 4870 * t) + 0.4 * np.sin(2 * np.pi * 6930 * t)) * np.exp(-t / 0.035)
    return layer(tick(rng, 5200.0, 900.0), ring * 0.35, slap(rng, 0.05, 2500, 9000, 0.008) * 0.8)


def stamp(rng):
    """A rubber stamp pressed on paper over glass: a dull knock, the rubber's short squash."""
    return layer(thump(150, 70, 0.20, 0.045), slap(rng, 0.07, 300, 2600, 0.020) * 0.7, tick(rng, 1100.0, 240.0) * 0.4)


def pin(rng):
    """A drawing pin pushed through paper into the felt under it."""
    return layer(tick(rng, 3600.0, 700.0) * 0.8, slap(rng, 0.03, 1500, 7000, 0.006), thump(220, 120, 0.08, 0.02) * 0.4)


def clock_tick(rng):
    """The clock's first tick: a small, dry escapement click with a woody body."""
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 1650 * t) * np.exp(-t / 0.018) + 0.5 * np.sin(2 * np.pi * 820 * t) * np.exp(-t / 0.03)
    return layer(tick(rng, 2900.0, 520.0), body * 0.6)


def chalk(rng, dur, dashes):
    """A chalk line drawn in dashes: short scrapes with gaps."""
    n = int(dur * SR)
    out = np.zeros(n)
    for k in range(dashes):
        a = int((k + 0.08) / dashes * n)
        b = int((k + 0.62) / dashes * n)
        if b - a < 50:
            continue
        s = band(rng.standard_normal(b - a), 1800, 9000) * bell(b - a, 0.3, 0.8)
        out[a:b] += s * (0.7 + 0.3 * rng.uniform())
    return out / (np.abs(out).max() + 1e-9)


def build():
    rng = np.random.default_rng(1970)
    D = Desk(DUR)
    tt = np.arange(D.n) / SR

    # ---- the light table: lamp, tag, scissors, stamp (0 to 8.83) ---------------------------------------------------------
    D.add(0.020, layer(tick(rng, 1500.0, 300.0), thump(180, 90, 0.05, 0.012) * 0.5), 0.30, -0.1, 0.3, 'switch')
    for t, g in ((0.100, 0.10), (0.233, 0.16), (0.533, 0.10)):
        D.add(t, layer(slap(rng, 0.05, 1800, 7000, 0.010), swell(120.0, 0.09, 0.008, 0.03) * 0.6), g, 0.0, 0.3)
    D.add(0.400, layer(swell(110.0, 1.2, 0.08, 0.5) * 0.6, slap(rng, 0.08, 1200, 6000, 0.02) * 0.5), 0.18, 0.0, 0.5, 'lamp catches')
    lamp_out = 8.70
    table = np.zeros(D.n)
    for (a, b) in ((0.40, lamp_out), (35.20, 38.60), (60.40, 63.50)):
        table += smooth((tt - a) / 0.25) * smooth((b - tt) / 0.06)
    clock_room = smooth((tt - 63.50) / 0.20) * smooth((88.0 - tt) / 1.4) * (1 - 0.5 * smooth((tt - CK.DARK[0]) / 1.2))
    D.bed(hum(DUR) * (table + 0.8 * clock_room), 0.045, wet=0.15)
    D.add(1.75, paper_slide(rng, 1.15, 700, 4200), 0.20, -0.25, 0.3, '9.5 card drawn off the photograph')
    D.add(2.80, tap(rng, 0.6), 0.08, -0.6, 0.3)
    a, b = TS.TAG_IN
    D.add(a, paper_slide(rng, b - a + 0.08, 900, 5000), 0.19, 0.55, 0.3, 'price tag slides onto the photograph')
    D.add(b, tap(rng, 0.7), 0.09, 0.35, 0.3)
    D.add(5.30, tick(rng, 4200.0, 800.0), 0.06, 0.45, 0.25, 'scissors open')
    D.add(TS.SNIP, snip(rng), 0.26, 0.40, 0.30, 'snip: the down payment is cut from the price')
    a, b = TS.SLICE_OFF
    D.add(a, paper_slide(rng, b - a + 0.05, 1100, 6000), 0.12, 0.45, 0.3, 'the slice is drawn away')
    D.add(TS.STAMP[0], whoosh(rng, 0.30, 400, 1200, 0.8), 0.03, 0.1, 0.3)
    D.add(TS.STAMP[1], stamp(rng), 0.30, 0.1, 0.35, 'stamp: MODEL')
    D.add(TS.STAMP[2], tick(rng, 900.0, 200.0), 0.05, 0.1, 0.3)
    for t, g in ((8.600, 0.10), (8.633, 0.08), (8.667, 0.12), (8.700, 0.18)):
        D.add(t, layer(slap(rng, 0.04, 1800, 7000, 0.008), thump(140, 70, 0.05, 0.014) * (0.8 if g > 0.15 else 0.3)), g, 0.0, 0.3)
    D.cues.append((8.70, 'lamp goes out; the street comes up'))

    # ---- the street ------------------------------------------------------------------------------------------------------
    street_on = smooth((tt - S.T_IN) / 0.6) * smooth((S.T_OUT - tt) / 0.08)
    street_on = np.where((tt >= 35.20) & (tt < 38.60), 0.0, street_on)
    air = band(rng.standard_normal(D.n), 120, 900) * (1 + 0.3 * np.sin(2 * np.pi * 0.11 * tt))
    D.bed(air / np.abs(air).max() * street_on, 0.012, wet=0.4)
    cr = np.zeros(D.n)
    for f, rate, off, lev in ((4250.0, 2.3, 0.0, 1.0), (4720.0, 1.8, 0.21, 0.7), (3890.0, 2.9, 0.37, 0.5)):
        chirp = (tt * rate + off) % 1.0
        pulses = (chirp < 0.20) * (0.5 - 0.5 * np.cos(2 * np.pi * chirp / 0.20 * 3)) ** 2
        cr += lev * np.sin(2 * np.pi * f * tt + 3 * np.sin(2 * np.pi * 51 * tt)) * pulses
    era_1981 = smooth((tt - 25.0) / 1.5) * (1 - smooth((tt - 48.0) / 1.5))
    D.bed(cr * street_on * (0.35 + 0.65 * (1 - smooth((tt - 10.0) / 5.0))) * (1 - 0.6 * era_1981), 0.010, wet=0.3)
    for i in range(10):                                             # the stones' lamps catch, one small click each
        t = 9.05 + 0.13 * i
        D.add(t, tick(rng, 2600.0 + 90 * i, 500.0), 0.035, pan_of(0, (S.STONES[i][1] + S.STONES[i][2]) / 2, t), 0.4, 'stones light' if i == 0 else None)
    D.add(9.50, zip_(rng, 0.95, 2600, 900), 0.085, -0.55, 0.4, 'income card comes down')
    D.add(10.42, tap(rng, 0.5), 0.05, -0.55, 0.4)
    D.add(9.92, tick(rng, 3000.0, 600.0), 0.05, -0.5, 0.4, 'a tenth lights')
    for x0, t0 in S.WINDOW_ON.items():                              # "median": the windows come on, ends to middle
        D.add(t0, layer(tick(rng, 1500.0 + 4 * abs(x0), 320.0) * 0.6, slap(rng, 0.03, 900, 4000, 0.008) * 0.4), 0.05 if x0 else 0.08,
              pan_of(x0, S.ZD + 0.8, t0), 0.5, 'windows come on, ends to middle' if t0 == min(S.WINDOW_ON.values()) else None)
    D.add(10.75, tear(rng, 0.45, pops=9), 0.11, -0.45, 0.35, 'the tenth tears off')
    D.add(11.20, paper_slide(rng, 0.9, 1400, 6000, 0.8) * 0.6, 0.06, -0.2, 0.4)
    for i in range(10):
        land = 12.12 if i == 0 else 12.75 + 0.20 * (i - 1)
        z = (S.STONES[i][1] + S.STONES[i][2]) / 2
        D.add(land, tap(rng, 0.7), 0.085, pan_of(0, z, land), 0.5, 'slips land on the stones' if i == 0 else None)
    D.add(13.20, zip_(rng, 0.85, 2400, 1000), 0.075, 0.0, 0.4, '20% tag comes down')
    D.add(14.05, tap(rng, 0.6), 0.06, 0.0, 0.5)
    for j in range(3):
        D.add(16.70 + 0.07 * j + 0.20, flap(rng, 1.0 - 0.06 * j), 0.15, 0.55, 0.35, 'clock shows 9.5' if j == 0 else None)
    D.add(17.95, zip_(rng, 0.8, 900, 2600, 40, 95), 0.060, -0.55, 0.4)
    D.add(18.10, zip_(rng, 0.7, 1000, 2400, 40, 95), 0.050, 0.0, 0.4)
    for (t0, t1, a, b) in S.SWEEPS:
        D.add(t0, whoosh(rng, t1 - t0 + 0.4, 500, 2600, 0.6), 0.040, 0.0, 0.6, 'the light of %s arrives' % b)
    for (ts, digits, label) in S.Street.SIGN[2:]:
        for j in range(3):
            D.add(ts + 0.07 * j + 0.20, flap(rng, 1.0 - 0.06 * j), 0.15 if digits.strip() else 0.06, 0.55, 0.35)
    for i in range(6, 10):
        D.add(S.Street.lift(i), rustle(rng, 0.5, 1500, 7000, 7), 0.060, pan_of(0, S.STONES[i][1], 20.5), 0.4)
    D.add(20.60, paper_slide(rng, 1.85, 500, 2400, 0.4), 0.085, pan_of(0, S.Z70, 21.5), 0.4, 'the door of 1970 slides out')
    D.add(22.38, tap(rng, 1.0), 0.12, pan_of(0, S.Z70, 22.4), 0.6, 'and stops at 5.4')
    D.add(22.35, zip_(rng, 0.6, 2400, 1100), 0.060, 0.3, 0.4)
    D.add(22.95, tap(rng, 0.6), 0.06, 0.3, 0.4)
    D.add(24.20, zip_(rng, 0.55, 1000, 2600, 40, 95), 0.050, 0.3, 0.4)
    D.add(25.00, zip_(rng, 0.9, 900, 2800, 40, 100), 0.070, 0.2, 0.4)
    k_t = [26.90 + 2.70 * (1 - (1 - k / 41.0) ** (1 / 1.6)) for k in range(1, 42)]
    for k, t in enumerate(k_t):
        D.add(t, layer(tick(rng, 1500.0 + 22 * k, 300.0 + 6 * k) * 0.6, slap(rng, 0.04, 500, 3000, 0.010) * 0.6), 0.055 + 0.0012 * k, 0.3, 0.4,
              'payment wall stacks up, 41 courses' if k == 0 else None)
    D.add(29.62, thump(92, 58, 0.25, 0.08), 0.16, 0.3, 0.5, 'wall complete')
    D.add(29.65, zip_(rng, 0.65, 1800, 3200, 60, 120), 0.050, 0.25, 0.4)
    D.add(29.72, flap(rng, 1.2), 0.05, 0.5, 0.3)
    D.add(30.17, flap(rng, 1.3), 0.05, 0.5, 0.3)
    # Heritage
    D.add(35.20, slap(rng, 0.06, 1200, 6000, 0.015), 0.10, 0.0, 0.5, 'Heritage photograph')
    a, b = TS.HE_SLIDE
    D.add(a, paper_slide(rng, b - a + 0.08, 1000, 5200), 0.18, 0.3, 0.3, 'rate slip slides in')
    D.add(b, tap(rng, 0.8), 0.12, 0.2, 0.4)
    # over the wall
    D.add(38.70, whoosh(rng, 3.6, 180, 900, 0.45), 0.060, 0.0, 0.5, 'crane up over the wall')
    D.add(44.05, zip_(rng, 0.6, 2400, 1100), 0.060, 0.3, 0.4)
    D.add(44.65, tap(rng, 0.6), 0.06, 0.3, 0.4)
    D.add(45.45, layer(paper_slide(rng, 0.85, 900, 4200, 0.9), rustle(rng, 0.85, 1200, 6000, 8) * 0.6), 0.075, 0.0, 0.4, 'ribbon unrolls: more than 2 years sooner')
    D.add(45.55, zip_(rng, 0.55, 2400, 1200), 0.050, 0.2, 0.4)
    D.add(46.12, tap(rng, 0.6), 0.075, 0.2, 0.5)
    k_s = [50.30 + 1.10 * u for u in np.linspace(0.12, 0.92, 13)]
    for k, t in enumerate(k_s):
        D.add(t, layer(tick(rng, 2300.0 - 40 * k, 500.0 - 10 * k) * 0.6, rustle(rng, 0.10, 1500, 6000, 3) * 0.6), 0.065, pan_of(0, S.ZF, 50.8), 0.4,
              'payment wall comes down' if k == 0 else None)
    D.add(51.30, paper_slide(rng, 1.55, 500, 2400, 0.4), 0.085, pan_of(0, S.Z81, 51.5), 0.4, 'the door slides back to 9.5')
    for i, land in ((7, 51.85), (8, 52.35), (9, 52.80)):
        D.add(land, tap(rng, 0.7), 0.095, pan_of(0, S.STONES[i][1], land), 0.5)
    D.add(52.82, thump(88, 54, 0.30, 0.09), 0.14, pan_of(0, S.ZD, 52.8), 0.4, 'the door is home at 9.5')
    D.add(53.05, zip_(rng, 0.85, 2400, 1000), 0.070, 0.2, 0.4)
    D.add(53.90, tap(rng, 0.6), 0.06, 0.2, 0.5)
    # next door
    D.add(54.62, whoosh(rng, 2.5, 220, 1500, 0.5), 0.075, 0.0, 0.5, 'to the house next door')
    D.add(56.00, layer(tick(rng, 1300.0, 320.0) * 0.6, slap(rng, 0.03, 900, 4000, 0.008) * 0.5), 0.085, 0.35, 0.5, 'second window comes on')
    D.add(57.15, paper_slide(rng, 1.30, 600, 2600, 0.4), 0.050, 0.0, 0.4)
    D.add(58.48, tap(rng, 0.6), 0.07, 0.0, 0.5)
    D.add(57.60, zip_(rng, 0.45, 2400, 1300), 0.040, -0.15, 0.4)
    D.add(58.30, zip_(rng, 0.45, 2400, 1300), 0.040, 0.15, 0.4)
    # the title and the chapter card
    D.add(60.40, paper_slide(rng, 0.95, 700, 4200), 0.20, -0.2, 0.3, 'title card slides on')
    D.add(61.30, layer(tap(rng, 1.0), thump(96, 60, 0.16, 0.05) * 0.5), 0.16, 0.0, 0.4)
    a, b = TS.Q_IN
    D.add(a, paper_slide(rng, b - a + 0.08, 1000, 5200), 0.15, 0.4, 0.3, 'question card laid down')
    D.add(b, tap(rng, 0.7), 0.09, 0.3, 0.3)

    # ---- the clock ---------------------------------------------------------------------------------------------------------
    a, b = CK.DIAL_IN
    D.add(a, paper_slide(rng, b - a + 0.05, 600, 3600, 0.5), 0.17, -0.3, 0.3, 'the dial is set down')
    D.add(b, layer(tap(rng, 1.0), thump(110, 70, 0.12, 0.04) * 0.5), 0.12, 0.0, 0.35)
    a, b = CK.FRAME_DRAW
    D.add(a, chalk(rng, b - a, 13), 0.060, -0.45, 0.3, 'chalk: the frame nobody measured')
    a, b = CK.FRAME_SLIP
    D.add(a, paper_slide(rng, b - a + 0.05, 1000, 5200), 0.13, -0.2, 0.3)
    D.add(b, tap(rng, 0.6), 0.07, -0.2, 0.3)
    D.add(CK.STAMP[0], whoosh(rng, 0.34, 300, 1000, 0.8), 0.03, 0.0, 0.3)
    D.add(CK.STAMP[1], stamp(rng), 0.30, 0.0, 0.35, 'stamp: MODEL on the clock')
    D.add(CK.STAMP[2], tick(rng, 900.0, 200.0), 0.05, 0.0, 0.3)
    for i, (a, b) in enumerate(CK.SLIPS):
        D.add(a, paper_slide(rng, b - a + 0.05, 900 + 150 * i, 5000), 0.13, [0.6, 0.2, 0.5][i], 0.3, 'pay slip %d' % (i + 1))
        D.add(b, tap(rng, 0.5), 0.06, [0.6, 0.2, 0.5][i], 0.3)
    a, b = CK.JOIN
    D.add(a, paper_slide(rng, b - a, 800, 4400, 0.6), 0.12, 0.3, 0.3, 'they slide together: combined')
    D.add(b, layer(tick(rng, 1800.0, 400.0), tap(rng, 0.5) * 0.6), 0.10, 0.3, 0.3)
    a, b = CK.BAND
    D.add(a, paper_slide(rng, b - a + 0.05, 1000, 5200), 0.10, 0.3, 0.3)
    a, w_, g_, e_ = CK.INTEREST
    D.add(a, paper_slide(rng, w_ - a, 1200, 6000), 0.10, 0.55, 0.3, 'interest offered')
    D.add(g_, paper_slide(rng, e_ - g_, 1200, 6000), 0.11, 0.7, 0.3, 'and taken away')
    D.add(CK.PIN_TAG, pin(rng), 0.24, -0.45, 0.3, 'pin: prices hold still')
    D.add(CK.PIN_PAY, pin(rng), 0.22, 0.45, 0.3, 'pin: pay holds still')
    D.add(CK.TICK, clock_tick(rng), 0.22, 0.0, 0.45, 'the clock\'s first tick')
    return D.render(fade_out=0.6), sorted(D.cues)
