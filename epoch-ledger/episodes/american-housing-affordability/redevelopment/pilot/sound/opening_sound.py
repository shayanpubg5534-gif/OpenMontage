#!/usr/bin/env python3
"""Sound for the opening (0 to 63.33 s). Every cue takes its time from the picture: the street's timeline constants
(opening/street.py) and the light-table shots' event list (opening/table_shots.py).

    opening_sound.py OUT_DIR      -> effects.wav, narration.wav, mix.wav, cues.json

What is heard. On the light table: the switch, the lamp catching, its hum, card and paper drawn over glass. On the
street: the air of the hour, one soft note as each stone lights (the walk climbs a scale to the door), the sign's
flaps, threads running as cards come down, the tenth tearing off, a quieter second run up the scale as the slips
land, a held chord that changes when the light of another year arrives, forty-one small knocks as the payment wall
stacks up, a plucked thread at the height of 2025, and the wall unstacking as the door moves away.
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, PILOT)
sys.path.insert(0, os.path.join(PILOT, 'opening'))
import common                      # noqa: E402
import street as S                 # noqa: E402
import table_shots as TS           # noqa: E402
from synth import *                # noqa: E402,F401,F403
import synth                       # noqa: E402

DUR = 1900 / 30.0
EFFECTS_TARGET_LUFS = -30.0
MIX_CEILING_DB = -4.5                # narration plus effects stays under this; the narration's own peak is about -4.5
N_ = synth.NOTE
SCALE = [N_['A3'], N_['B3'], N_['CS4'], N_['E4'], N_['FS4'], N_['A4'], N_['B4'], N_['CS5'], N_['E5'], N_['FS5']]     # one note a stone, the half stone last
CHORD = {'2025': [(N_['A2'], 1.0), (N_['E3'], 0.7), (N_['B3'], 0.45), (N_['CS4'], 0.30)],
         '1970': [(N_['D2'], 1.0), (N_['A2'], 0.7), (N_['FS3'], 0.5), (N_['E4'], 0.22)],
         '1981': [(N_['G2'], 1.0), (N_['D3'], 0.7), (N_['AS3'], 0.42), (N_['F4'], 0.2)]}


def pan_of(x, z, t):
    """Stereo position of a point of the yard as the camera sees it at film second t."""
    cam, _ = S.camera(t)
    (ex, ey, ez), f, hz, sh = cam
    sx = 0.5 + sh * (1.0 / 2560.0) + f * (x - ex) / max(0.5, z - ez)
    return float(np.clip((sx - 0.5) * 1.5, -0.75, 0.75))


def build():
    rng = np.random.default_rng(2025)
    D = Desk(DUR)
    ev = {what: t for t, what in TS.EVENTS}

    def E(prefix):
        return next(t for t, what in TS.EVENTS if what.startswith(prefix))

    # ---- the light table: lamp (0 to 4.43), Heritage (35.2 to 38.6), title (60.4 to 63.33) ----------------------------
    D.add(E('switch click'), layer(tick(rng, 1500.0, 300.0), thump(180, 90, 0.05, 0.012) * 0.5), 0.30, -0.1, 0.3, 'switch')
    for key, g in (('lamp blip 1', 0.10), ('lamp blip 2', 0.16), ('lamp dip', 0.10)):
        D.add(E(key), layer(slap(rng, 0.05, 1800, 7000, 0.010), swell(120.0, 0.09, 0.008, 0.03) * 0.6), g, 0.0, 0.3, key)
    t_on = E('lamp catches')
    D.add(t_on, layer(swell(N_['A2'], 1.6, 0.10, 0.55), swell(N_['E4'], 1.2, 0.05, 0.35) * 0.25, slap(rng, 0.08, 1200, 6000, 0.02) * 0.5), 0.20, 0.0, 0.6, 'lamp on')
    tt = np.arange(D.n) / synth.SR
    table = np.zeros(D.n)
    for (a, b) in ((t_on, E('lamp out')), (35.20, 38.60), (60.40, DUR)):
        table += smooth((tt - a) / 0.25) * smooth((b - tt) / 0.06)
    D.bed(hum(DUR) * table, 0.050, wet=0.15)
    a, b = E('card slide start (card on film'), E('card slide stop (the card has left')
    D.add(a, paper_slide(rng, b - a + 0.1, 700, 4200), 0.20, -0.25, 0.3, 'card slides off the film')
    D.add(b, tap(rng, 0.6), 0.10, -0.6, 0.3)
    for key, g in (('lamp stutter: dim', 0.10), ('lamp stutter: back', 0.08), ('lamp stutter: nearly out', 0.12), ('lamp out', 0.18)):
        D.add(E(key), layer(slap(rng, 0.04, 1800, 7000, 0.008), thump(140, 70, 0.05, 0.014) * (0.8 if 'out' in key else 0.3)), g, 0.0, 0.3, key)
    D.add(35.20, layer(swell(N_['G2'], 1.2, 0.06, 0.45), slap(rng, 0.06, 1200, 6000, 0.015) * 0.4), 0.16, 0.0, 0.5, 'amber lamp')
    a, b = E('rate slip slide start'), E('rate slip slide stop')
    D.add(a, paper_slide(rng, b - a + 0.08, 1000, 5200), 0.18, 0.3, 0.3, 'rate slip slides in')
    D.add(b, layer(tap(rng, 0.8), mallet(N_['G3'], 0.5, 0.14) * 0.5), 0.14, 0.2, 0.4, 'rate slip stops')
    a, b = E('cut in: table lamp'), E('card slide stop (card settles')
    D.add(a, swell(N_['A2'], 1.4, 0.08, 0.5), 0.15, 0.0, 0.5, 'table lamp')
    D.add(a, paper_slide(rng, b - a + 0.1, 700, 4200), 0.20, -0.2, 0.3, 'title card slides on')
    D.add(b, layer(tap(rng, 1.0), thump(96, 60, 0.16, 0.05) * 0.5), 0.16, 0.0, 0.4, 'title card settles')
    for f, g in ((N_['A2'], 1.0), (N_['E3'], 0.7), (N_['B3'], 0.5), (N_['CS4'], 0.4), (N_['E4'], 0.3)):
        D.add(b + 0.05, swell(f, 2.2, 0.20, 0.9), 0.060 * g, 0.0, 0.7)
    D.cues.append((round(b + 0.05, 3), 'title chord'))
    D.add(E('lamp dims over'), layer(slap(rng, 0.04, 1800, 7000, 0.008), thump(140, 70, 0.05, 0.014) * 0.5), 0.10, 0.0, 0.3, 'lamp dims')

    # ---- the street -----------------------------------------------------------------------------------------------------------
    street_on = smooth((tt - S.T_IN) / 0.5) * (1 - smooth((tt - 35.15) / 0.05) * smooth((38.60 - tt) / 0.05) * 1.0) * smooth((S.T_OUT - tt) / 0.08)
    street_on = np.where((tt >= 35.20) & (tt < 38.60), 0.0, street_on)
    air = band(rng.standard_normal(D.n), 120, 900) * (1 + 0.3 * np.sin(2 * np.pi * 0.11 * tt))
    D.bed(air / np.abs(air).max() * street_on, 0.012, wet=0.4)
    # crickets before the light comes up, thinning as it does
    cr = np.zeros(D.n)
    for f, rate, off, lev in ((4250.0, 2.3, 0.0, 1.0), (4720.0, 1.8, 0.21, 0.7), (3890.0, 2.9, 0.37, 0.5)):
        chirp = (tt * rate + off) % 1.0
        pulses = (chirp < 0.20) * (0.5 - 0.5 * np.cos(2 * np.pi * chirp / 0.20 * 3)) ** 2
        cr += lev * np.sin(2 * np.pi * f * tt + 3 * np.sin(2 * np.pi * 51 * tt)) * pulses
    D.bed(cr * street_on * (0.25 + 0.75 * (1 - smooth((tt - 6.0) / 6.0))), 0.010, wet=0.3)
    # the air of each year: a held chord that changes with the light
    spans = [('2025', S.T_IN + 0.2, S.SWEEPS[0][0] + 0.9), ('1970', S.SWEEPS[0][0] + 0.2, S.SWEEPS[1][0] + 0.9), ('1981', S.SWEEPS[1][0] + 0.2, 35.25),
             ('1981', 38.55, S.SWEEPS[2][0] + 0.9), ('2025', S.SWEEPS[2][0] + 0.2, S.T_OUT + 0.3)]
    for i, (era, a, b) in enumerate(spans):
        D.add(a, pad(CHORD[era], b - a, attack=1.3, release=1.3, seed=7 + i), 0.020, 0.0, 0.6)
    for (t0, t1, a, b) in S.SWEEPS:                                    # the light of another year arriving
        D.add(t0, whoosh(rng, t1 - t0 + 0.4, 500, 2600, 0.6), 0.040, 0.0, 0.6, 'light of %s arrives' % b)
        for f, g in CHORD[b][1:]:
            D.add(t0 + 0.25, swell(f * 2, 2.0, 0.7, 0.8), 0.036 * g, 0.0, 0.7)

    # the stones light, one note each
    for i in range(10):
        t = 4.62 + 0.18 * i
        z = (S.STONES[i][1] + S.STONES[i][2]) / 2
        D.add(t, layer(mallet(SCALE[i], 0.9, 0.30, 0.7), swell(SCALE[i] * 2, 0.5, 0.01, 0.16) * 0.25), 0.10 + 0.006 * i, pan_of(0, z, t), 0.6,
              'stone %s lights' % S.STONES[i][3])
    # the sign
    for (ts, digits, label) in S.Street.SIGN[1:]:
        if digits.strip():
            for j in range(3):
                D.add(ts + 0.07 * j + 0.20, flap(rng, 1.0 - 0.06 * j), 0.15, 0.55, 0.35, 'sign shows %s' % digits if j == 0 else None)
        else:
            D.add(ts + 0.2, flap(rng, 0.9), 0.0, 0.55, 0.3)
    # the income card
    D.add(9.50, zip_(rng, 0.95, 2600, 900), 0.085, -0.55, 0.4, 'income card comes down')
    D.add(10.42, tap(rng, 0.5), 0.05, -0.55, 0.4)
    D.add(9.92, layer(mallet(N_['E5'], 0.6, 0.20, 0.5), swell(N_['E5'], 0.5, 0.02, 0.18) * 0.4), 0.060, -0.5, 0.6, 'a tenth lights')
    D.add(10.75, tear(rng, 0.45, pops=9), 0.11, -0.45, 0.35, 'the tenth tears off')
    D.add(11.20, paper_slide(rng, 0.9, 1400, 6000, 0.8) * 0.6, 0.06, -0.2, 0.4)
    for i in range(10):
        land = 12.12 if i == 0 else 12.75 + 0.20 * (i - 1)
        z = (S.STONES[i][1] + S.STONES[i][2]) / 2
        D.add(land, layer(tap(rng, 0.7), mallet(SCALE[i], 0.5, 0.12, 0.4) * 0.55), 0.085, pan_of(0, z, land), 0.5, 'slip lands on stone %s' % S.STONES[i][3])
    D.add(13.20, zip_(rng, 0.85, 2400, 1000), 0.075, 0.0, 0.4, '20% tag comes down')
    D.add(14.05, pluck(rng, N_['E4'], 1.2, 0.45), 0.085, 0.0, 0.6, '20% tag hangs')
    D.add(16.62, layer(swell(N_['A4'], 1.0, 0.12, 0.35), swell(N_['E5'], 0.9, 0.12, 0.3) * 0.5), 0.050, 0.5, 0.7, 'in 2025')
    D.add(17.95, zip_(rng, 0.8, 900, 2600, 40, 95), 0.060, -0.55, 0.4, 'income card goes up')
    D.add(18.10, zip_(rng, 0.7, 1000, 2400, 40, 95), 0.050, 0.0, 0.4)
    # 1970
    for i in range(6, 10):
        D.add(S.Street.lift(i), rustle(rng, 0.5, 1500, 7000, 7), 0.060, pan_of(0, S.STONES[i][1], 20.5), 0.4, 'slip lifts off stone %s' % S.STONES[i][3])
    D.add(20.60, paper_slide(rng, 1.85, 500, 2400, 0.4), 0.085, pan_of(0, S.Z70, 21.5), 0.4, 'the door of 1970 slides out')
    D.add(22.38, layer(mallet(N_['FS4'], 1.0, 0.34), mallet(N_['D4'], 1.0, 0.34) * 0.6, tap(rng, 1.0)), 0.13, pan_of(0, S.Z70, 22.4), 0.6, 'the door of 1970 stops at 5.4 stones')
    D.add(22.35, zip_(rng, 0.6, 2400, 1100), 0.060, 0.3, 0.4, '1970 placard')
    D.add(22.95, tap(rng, 0.6), 0.06, 0.3, 0.4)
    D.add(24.20, zip_(rng, 0.55, 1000, 2600, 40, 95), 0.050, 0.3, 0.4, '1970 placard goes up')
    # behind the buyers: 1981
    D.add(25.00, zip_(rng, 0.9, 900, 2800, 40, 100), 0.070, 0.2, 0.4, 'the door of 1970 is hoisted away')
    k_t = [26.90 + 2.70 * (1 - (1 - k / 41.0) ** (1 / 1.6)) for k in range(1, 42)]
    for k, t in enumerate(k_t):
        f = N_['G2'] * 2 ** (k / 41.0 * 1.585)                           # the stack rises an octave and a fifth
        D.add(t, layer(tick(rng, 1500.0 + 22 * k, 300.0 + 6 * k) * 0.6, mallet(f, 0.3, 0.07, 0.6) * 0.8, slap(rng, 0.04, 500, 3000, 0.010) * 0.5), 0.060 + 0.0012 * k, 0.15, 0.4,
              'payment wall: 41 courses' if k == 0 else None)
    D.add(29.62, layer(thump(92, 58, 0.25, 0.08), mallet(N_['G3'], 0.9, 0.3) * 0.6), 0.16, 0.15, 0.5, 'wall complete')
    D.add(29.65, zip_(rng, 0.65, 1800, 3200, 60, 120), 0.050, 0.1, 0.4)
    D.add(30.30, pluck(rng, N_['A3'], 1.6, 0.6), 0.11, 0.25, 0.6, 'thread at the height of 2025')
    D.add(29.72, flap(rng, 1.2), 0.05, 0.5, 0.3)
    D.add(30.17, flap(rng, 1.3), 0.05, 0.5, 0.3)
    D.add(31.45, swell(N_['D4'], 0.9, 0.2, 0.3), 0.030, 0.2, 0.6)
    # the crane, and the yard of 1981
    D.add(38.70, whoosh(rng, 3.6, 180, 900, 0.45), 0.060, 0.0, 0.5, 'crane up over the wall')
    D.add(41.60, layer(mallet(N_['B4'], 1.0, 0.32, 0.6), mallet(N_['G4'], 1.0, 0.32, 0.6) * 0.5), 0.060, -0.1, 0.7, 'the door of 1981 comes into view')
    D.add(44.05, zip_(rng, 0.6, 2400, 1100), 0.060, 0.3, 0.4, '1981 placard')
    D.add(44.65, tap(rng, 0.6), 0.06, 0.3, 0.4)
    D.add(45.45, layer(paper_slide(rng, 0.85, 900, 4200, 0.9), rustle(rng, 0.85, 1200, 6000, 8) * 0.6), 0.075, 0.0, 0.4, 'ribbon unrolls to the door of 2025')
    D.add(45.55, zip_(rng, 0.55, 2400, 1200), 0.050, 0.2, 0.4)
    D.add(46.12, layer(tap(rng, 0.6), pluck(rng, N_['D4'], 1.0, 0.4) * 0.6), 0.075, 0.2, 0.5, 'more than 2 years sooner')
    # since then
    k_s = [50.30 + 1.10 * u for u in np.linspace(0.12, 0.92, 13)]
    for k, t in enumerate(k_s):
        f = N_['G2'] * 2 ** ((40 - k) / 41.0 * 1.585)
        D.add(t, layer(tick(rng, 2300.0 - 40 * k, 500.0 - 10 * k) * 0.6, mallet(f, 0.3, 0.07, 0.6) * 0.8, rustle(rng, 0.10, 1500, 6000, 3) * 0.6), 0.070, pan_of(0, S.ZF, 50.8), 0.4,
              'payment wall comes down to 28 courses' if k == 0 else None)
    D.add(51.42, pluck(rng, N_['A3'], 1.4, 0.55), 0.10, pan_of(0, S.ZF, 51.4), 0.6, 'wall rests at the thread')
    D.add(51.30, paper_slide(rng, 1.55, 500, 2400, 0.4), 0.085, pan_of(0, S.Z81, 51.5), 0.4, 'the door slides back to 9.5 stones')
    for i, land in ((7, 51.85), (8, 52.35), (9, 52.80)):
        D.add(land, layer(tap(rng, 0.7), mallet(SCALE[i], 0.6, 0.16, 0.5) * 0.7), 0.095, pan_of(0, S.STONES[i][1], land), 0.5, 'slip covers stone %s' % S.STONES[i][3])
    D.add(52.82, thump(88, 54, 0.30, 0.09), 0.16, pan_of(0, S.ZD, 52.8), 0.4, 'the door is home at 9.5')
    for f, g in ((N_['A2'], 1.0), (N_['E3'], 0.7), (N_['B3'], 0.5), (N_['CS4'], 0.45), (N_['E4'], 0.35)):
        D.add(52.80, swell(f, 1.5, 0.10, 0.5), 0.060 * g, 0.0, 0.7)
    D.add(53.05, zip_(rng, 0.85, 2400, 1000), 0.070, 0.2, 0.4, '20% tag comes down')
    D.add(53.90, pluck(rng, N_['E4'], 1.2, 0.45), 0.085, 0.2, 0.6)
    # next door
    D.add(54.62, whoosh(rng, 2.5, 220, 1500, 0.5), 0.075, 0.0, 0.5, 'truck to the house next door')
    D.add(56.00, layer(tick(rng, 1300.0, 320.0) * 0.6, swell(N_['CS5'], 0.9, 0.03, 0.3) * 0.5, swell(N_['A4'], 0.9, 0.03, 0.3) * 0.5), 0.075, pan_of(S.X2 + 2.9, S.ZD2, 56.2), 0.6,
          'second window comes on')
    D.add(57.15, paper_slide(rng, 1.30, 600, 2600, 0.4), 0.050, 0.0, 0.4, 'the door of 1987 slides a hand\'s breadth')
    D.add(58.48, layer(mallet(N_['A4'], 0.8, 0.26, 0.5), tap(rng, 0.6)), 0.085, 0.0, 0.6, 'and stops')
    D.add(57.60, zip_(rng, 0.45, 2400, 1300), 0.040, -0.15, 0.4)
    D.add(58.30, zip_(rng, 0.45, 2400, 1300), 0.040, 0.15, 0.4)
    D.add(58.30, pluck(rng, N_['A3'], 1.4, 0.55), 0.085, 0.1, 0.6, 'the door of 2025, outlined')
    return D.render(), sorted(D.cues)


if __name__ == '__main__':
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    narr = read_narration(common.NARRATION, 0.0, DUR)
    fx, cues = build()
    fx, gain = duck(fx, narr)
    p_fx, p_n, p_mix = (os.path.join(out_dir, n) for n in ('effects.wav', 'narration.wav', 'mix.wav'))
    write(p_fx, fx)
    fx *= 10 ** ((EFFECTS_TARGET_LUFS - lufs(p_fx)[0]) / 20.0)
    fx = soft_limit(fx, synth.EFFECTS_CEILING_DB)
    fx, held = fit_under(fx, narr, MIX_CEILING_DB)
    write(p_fx, fx)
    write(p_n, narr)
    write(p_mix, narr + fx)
    report = {}
    for name, p in (('narration', p_n), ('effects', p_fx), ('mix', p_mix)):
        i, lra, pk = lufs(p)
        report[name] = {'integrated_lufs': i, 'loudness_range_lu': lra, 'true_peak_dbfs': pk}
        print('%-10s I = %6.1f LUFS   LRA = %4.1f LU   true peak = %5.1f dBFS' % (name, i, lra, pk))
    report['share_of_samples_where_effects_were_held_back'] = round(held, 5)
    report['effects_sample_peak_dbfs'] = round(float(20 * np.log10(np.abs(fx).max() + 1e-12)), 2)
    json.dump({'levels': report, 'cues': [{'t': t, 'what': w} for t, w in cues]}, open(os.path.join(out_dir, 'cues.json'), 'w'), indent=1)
    print('cues', len(cues))
