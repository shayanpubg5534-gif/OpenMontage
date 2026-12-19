#!/usr/bin/env python3
"""Sound for the sheet of one hundred (274.30 to 294.30 s). Every cue is read from sheet/events.json, which the
picture writes, so the two cannot drift apart.

    sheet_sound.py OUT_DIR      -> effects.wav, narration.wav, mix.wav, cues.json

What is heard: the hum of the amber lamp, the sheet drawn over the glass, a corner pinched, the perforation giving
way one bridge at a time (close in the macro shot, lighter in the wide ones), each strip set down with a note that
climbs as the block grows, the card turned and laid face up, then the teal lamp catching and the same again, shorter.
"""
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PILOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, PILOT)
import common                      # noqa: E402
from synth import *                # noqa: E402,F401,F403
import synth                       # noqa: E402

T0, T1 = common.SHEET
DUR = T1 - T0
EFFECTS_TARGET_LUFS = -30.0
MIX_CEILING_DB = -4.5                # narration plus effects stays under this; the narration's own peak is about -4.5
N_ = synth.NOTE
# the block grows: one note for every ten parts set down, and the last strip closes the phrase
STEPS = {'1981': [N_['G3'], N_['AS3'], N_['D4'], N_['F4'], N_['G4']], '2025': [N_['A3'], N_['CS4'], N_['E4']]}
CHORD = {'1981': [(N_['G2'], 1.0), (N_['D3'], 0.7), (N_['AS3'], 0.42), (N_['F4'], 0.2)],
         '2025': [(N_['A2'], 1.0), (N_['E3'], 0.7), (N_['B3'], 0.45), (N_['CS4'], 0.30)]}
PAN = {'1981': -0.35, '2025': 0.35}


def build():
    rng = np.random.default_rng(1981)
    D = Desk(DUR)
    ev = [(e['t'] - T0, e['what']) for e in json.load(open(os.path.join(PILOT, 'sheet', 'events.json')))['events']]
    tt = np.arange(D.n) / synth.SR

    def first(pat, after=-1.0):
        return next((t for t, w in ev if t > after and re.search(pat, w)), None)

    cuts = [(t, w) for t, w in ev if w.startswith('cut:')]
    macro = [(t, next((t2 for t2, _ in cuts if t2 > t), DUR)) for t, w in cuts if 'macro' in w]

    def close(t):                                                    # how near the lens is to the paper at clip time t
        return any(a <= t < b for a, b in macro)

    # the lamps
    t_teal = first(r'teal lamp steady')
    D.bed(hum(DUR) * smooth(tt / 0.08) * smooth((DUR - tt) / 0.10), 0.040, wet=0.15)
    if t_teal is not None:
        D.bed(hum(DUR, f=60.0, seed=9) * smooth((tt - t_teal) / 0.4) * smooth((DUR - tt) / 0.10), 0.022, wet=0.15)
    D.add(0.02, layer(swell(N_['G2'], 1.4, 0.06, 0.5), slap(rng, 0.06, 1200, 6000, 0.015) * 0.4), 0.11, PAN['1981'], 0.5, 'amber lamp, on the cut')
    t_split = t_teal if t_teal is not None else DUR
    D.add(0.2, pad(CHORD['1981'], t_split + 0.9 - 0.2, attack=1.2, release=1.4, seed=3), 0.020, 0.0, 0.6)
    if t_teal is not None:
        D.add(t_teal - 0.2, pad(CHORD['2025'], DUR - t_teal + 0.2, attack=1.0, release=0.6, seed=4), 0.022, 0.0, 0.6)
    for t, w in ev:
        m = re.search(r'teal lamp flickers(?: up)? \(level ([\d.]+)\)', w)
        if m:
            lv = min(1.0, float(m.group(1)))
            D.add(t, layer(slap(rng, 0.05, 1800, 7000, 0.010), swell(N_['A2'], 0.10, 0.008, 0.035) * 0.6), 0.07 + 0.09 * lv, PAN['2025'], 0.3, 'teal lamp flickers')
        elif 'teal lamp steady' in w:
            D.add(t, layer(swell(N_['A2'], 1.5, 0.10, 0.55), swell(N_['E4'], 1.2, 0.05, 0.35) * 0.25), 0.14, PAN['2025'], 0.6, 'teal lamp steady')

    # the sheets, the strips and the cards
    for year in ('1981', '2025'):
        pan = PAN[year]
        a, b, c = first(year + r' sheet starts sliding'), first(year + r' sheet nearly stopped'), first(year + r' sheet at rest')
        if a is not None:
            end = (b if b is not None else a + 0.6) + 0.30
            D.add(a, paper_slide(rng, end - a, 800, 4800), 0.15, pan, 0.3, '%s sheet slides in' % year)
            if c is not None:
                D.add(c - 0.04, tap(rng, 0.5), 0.045, pan, 0.3, '%s sheet at rest' % year)
        strips = []
        for t, w in ev:
            m = re.match(year + r' (\S+) \((\d+) coupons?\): (.*)', w)
            if m:
                strips.append((t, m.group(1), int(m.group(2)), m.group(3)))
        names = []
        for _, name, _, _ in strips:
            if name not in names:
                names.append(name)
        for k, name in enumerate(names):
            mine = {what.split(',')[0].split(' (')[0]: t for t, nm, n, what in strips if nm == name}
            n = next(n for _, nm, n, _ in strips if nm == name)
            t_p, t_a, t_b, t_d = mine.get('corner pinched and lifted'), mine.get('tear starts'), mine.get('last bridge parts'), mine.get('set down in the block')
            near = close(t_a if t_a is not None else 0.0)
            if t_p is not None:
                D.add(t_p, layer(tick(rng, 2600.0, 600.0) * 0.4, rustle(rng, 0.16, 1800, 7500, 3)), 0.085 if near else 0.045, pan, 0.25, '%s %s: corner lifted' % (year, name))
            if t_a is not None and t_b is not None:
                dur = max(0.12, t_b - t_a)
                bridges = n * (5 if near else 2)                         # five bridges a coupon are heard close to; from the wide view they blur
                D.add(t_a, tear(rng, dur + 0.05, pops=max(3, bridges)), 0.19 if near else 0.085, pan, 0.22 if near else 0.3, '%s %s: perforation tears (%d)' % (year, name, n))
                D.add(t_b, layer(tick(rng, 2100.0, 500.0) * 0.6, slap(rng, 0.05, 900, 5000, 0.010)), 0.11 if near else 0.055, pan, 0.25)
            if t_d is not None:
                f = STEPS[year][min(k, len(STEPS[year]) - 1)]
                last = k == len(names) - 1
                D.add(t_d, layer(tap(rng, 0.8), mallet(f, 0.9 if last else 0.6, 0.30 if last else 0.18, 0.6) * 0.8), 0.105 if last else 0.085, pan, 0.5,
                      '%s %s set down' % (year, name))
        t_turn, t_land = first(year + r' card starts to turn'), first(year + r' card lands')
        if t_turn is not None and t_land is not None:
            D.add(t_turn, layer(rustle(rng, max(0.15, t_land - t_turn), 900, 5200, 5), whoosh(rng, max(0.15, t_land - t_turn), 500, 1800, 0.6) * 0.5), 0.085, pan * 0.6, 0.3, '%s card turns' % year)
            D.add(t_land, layer(slap(rng, 0.10, 300, 2600, 0.020), thump(110, 70, 0.14, 0.04) * 0.6), 0.17, pan * 0.6, 0.35, '%s card lands face up' % year)
            for f, g in CHORD[year][1:]:
                D.add(t_land + 0.02, swell(f * 2, 1.8, 0.03, 0.75), 0.050 * g, pan * 0.4, 0.7)
            D.add(t_land + 0.02, mallet(STEPS[year][0] * 2, 1.2, 0.45, 0.5), 0.050, pan * 0.4, 0.7)
    return D.render(), sorted(D.cues)


if __name__ == '__main__':
    out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    narr = read_narration(common.NARRATION, T0, DUR)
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
    json.dump({'levels': report, 'cues': [{'t': round(t + T0, 3), 'what': w} for t, w in cues]}, open(os.path.join(out_dir, 'cues.json'), 'w'), indent=1)
    print('cues', len(cues))
