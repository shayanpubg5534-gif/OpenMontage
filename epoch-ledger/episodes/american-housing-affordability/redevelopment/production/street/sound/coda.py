#!/usr/bin/env python3
"""The film's last 23 seconds of music, after the locked narration (965.52 s): written in the score's own language and
played by its instruments (sound/score_a.py).

Every chapter card and the last door rest on the door chord, B-flat with its eleventh, left open; the clock motif
(C F A G) has never come home either. Here the couple set off, the chord moves to F, and the motif lands on F.

    coda.py OUT_DIR       -> OUT_DIR/coda.wav, 48 kHz stereo, from 965.0 s to 990.0 s
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

PROD = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [os.path.join(PROD, 'sound')]
import score_a as SA               # noqa: E402
import score_b as SB               # noqa: E402
import synth                       # noqa: E402

T0, T1 = 965.0, 990.0
add, swell = SA.add, SA.swell
HANDS, STEP, TITLE, TAG, DECODE, END0, END1 = 967.98, 969.00, 970.00, 972.64, 974.38, 977.60, 989.60


def compose():
    for d in (SA.NOTES, SA.EXPR):
        for k in d:
            d[k].clear()
    swell('pizz', [(T0, 74)])
    # they take hands: two notes; the first step: the third; the crane: the harp opens upward
    add('piano', HANDS, 1.6, 'C4 F4', 24)
    add('piano', STEP, 1.6, 'A4', 28)
    add("harp", STEP + 0.34, 2.4, 'F2 C3 F3 A3 C4 F4 A4', 34, roll=0.12)
    # the title: F, home
    SB.pad(STEP + 0.15, END0, [(STEP + 0.15, 'F3 C4 A4', 'F2'), (TAG - 0.15, 'F3 Bb3 D4', 'Bb1'), (DECODE - 0.1, 'G3 C4 E4', 'C2'), (DECODE + 1.35, 'F3 C4 A4', 'F2')], v=38, sw=40, csw=38)
    swell('strings', [(STEP + 0.05, 6), (TITLE, 50), (TAG - 0.3, 42), (DECODE, 42), (DECODE + 1.5, 52), (END0 - 0.2, 44)])
    swell('cello', [(STEP + 0.05, 6), (TITLE, 44), (TAG, 38), (DECODE + 1.5, 46), (END0 - 0.2, 40)])
    # the clock motif, and this time it lands
    for k, s in enumerate(('C5', 'F5', 'A5', 'G5')):
        add('piano', DECODE + 0.95 + 0.34 * k, 0.8, s, 28 + k)
    add('piano', DECODE + 0.95 + 0.34 * 4 + 0.10, 2.8, 'F4 A4 F5', 34)
    add('celesta', DECODE + 0.95 + 0.34 * 4 + 0.10, 2.0, 'F6', 20)
    # the end screen: the same four chords at walking pace, light
    b = 2.34
    t = END0
    ch = [(t, 'F3 C4 A4', 'F2'), (t + b, 'F3 A3 D4', 'D2'), (t + 2 * b, 'F3 Bb3 D4', 'Bb1'), (t + 3 * b, 'G3 C4 E4', 'C2'), (t + 4 * b, 'F3 C4 A4', 'F2')]
    SB.pad(t, END1 + 0.2, ch, v=36, sw=38, csw=36)
    SB.pulse(t, t + 4 * b, [(t, 'F2', 'C3 F3 A3'), (t + b, 'D2', 'A2 D3 F3'), (t + 2 * b, 'Bb1', 'F2 Bb2 D3'), (t + 3 * b, 'C2', 'G2 C3 E3')], beat=b / 4, v=30)
    for k, (dt, s, v) in enumerate(((0.0, 'A4', 28), (1.17, 'C5', 26), (b, 'F5', 30), (b + 1.17, 'E5', 26), (2 * b, 'D5', 28), (2 * b + 1.17, 'F5', 26), (3 * b, 'E5', 28), (3 * b + 1.17, 'G5', 28))):
        add('piano', t + dt, 1.1, s, v)
    add('piano', t + 4 * b, 2.6, 'F4 C5 F5', 32)
    add('harp', t + 4 * b, 2.6, 'F2 C3 F3 A3 C4 F4 A4', 30, roll=0.08)
    swell('strings', [(t + 4 * b, 40), (END1 - 0.6, 26), (END1 + 0.2, 4)])
    swell('cello', [(t + 4 * b, 38), (END1 - 0.6, 24), (END1 + 0.2, 4)])
    for stem in SA.NOTES:
        SA.NOTES[stem] = [(q - T0, d, n_, v) for (q, d, n_, v) in SA.NOTES[stem]]
        SA.EXPR[stem] = sorted((max(0.0, q - T0), v) for (q, v) in SA.EXPR[stem])


def main(out):
    os.makedirs(out, exist_ok=True)
    compose()
    SA.DUR, SA.TRIM = T1 - T0, {}
    g = dict(SA.GAIN)
    if os.path.exists(SA.GAIN_FILE):
        g.update(json.load(open(SA.GAIN_FILE)))
    nn = int(round(SA.DUR * SA.SR))
    mix = np.zeros((nn, 2))
    tt = np.arange(nn) / SA.SR + T0
    tail = (1 - synth.smooth((tt - (END1 - 1.9)) / 1.85))[:, None]
    from scipy.signal import oaconvolve
    for i, stem in enumerate(SA.STEMS):
        if not SA.NOTES[stem]:
            continue
        mp = os.path.join(out, 'coda_%s.mid' % stem)
        SA.write_midi(stem, mp)
        raw = SA.fluid(mp, os.path.join(out, '_coda_%s.wav' % stem))
        dry = SA.lowpass(raw, SA.TONE[stem])
        rev = np.stack([oaconvolve(dry[:, c], SA.hall_ir(40 + 2 * i + c))[:len(dry)] for c in (0, 1)], axis=1)
        rev *= np.sqrt(np.mean(dry ** 2) / (np.mean(rev ** 2) + 1e-12))
        s = (dry * (1 - SA.WET[stem]) + rev * SA.WET[stem]) * g[stem]
        s = np.pad(s[:nn], ((0, max(0, nn - len(s))), (0, 0)))
        mix += s * tail
        print(stem, len(SA.NOTES[stem]), 'notes, peak %.1f' % (20 * np.log10(np.abs(s).max() + 1e-12)), flush=True)
    sf.write(os.path.join(out, 'coda.wav'), mix.astype(np.float32), SA.SR, subtype='FLOAT')


if __name__ == '__main__':
    main(sys.argv[1])
