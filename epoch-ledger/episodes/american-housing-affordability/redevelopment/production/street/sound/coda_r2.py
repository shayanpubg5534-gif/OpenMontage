#!/usr/bin/env python3
"""The film's last 23 seconds of music, after the locked narration (965.52 s): written in the score's own language and
played by its instruments (sound/score_a.py).

Second version (December 22, refinement): the first began 2.5 s after the last word and left a hole of true silence; this
one is under the last words before they end, and every entry is soft. It follows street/s_finale.py.

Every chapter card and the last door rest on the door chord, B-flat with its eleventh, left open; the clock motif
(C F A G) has never come home either. Here the couple set off, the chord moves to F, and the motif lands on F.

    coda.py OUT_DIR       -> OUT_DIR/coda.wav (r2), 48 kHz stereo, from 962.0 s to 988.2 s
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

T0, T1 = 962.0, 988.2
add, swell = SA.add, SA.swell
LAST, CUTB, HANDS, CUTC, STEP = 965.52, 966.55, 967.75, 968.65, 969.37          # the last word ends; the two cuts; the hands; the first footfall
V1, TAG, DECODE, END0, END1 = 968.15, 970.79, 972.53, 975.70, 987.70


def compose():
    for d in (SA.NOTES, SA.EXPR):
        for k in d:
            d[k].clear()
    # the strings are already there under the last words, on the door chord; nobody hears them come in, and nothing stops
    SB.pad(T0 + 0.3, END0, [(T0 + 0.3, 'Bb2 F3 D4', 'Bb1'), (CUTB - 0.10, 'Bb3 D4 F4', 'G2'), (HANDS - 0.05, 'Bb3 C4 F4', 'C2'), (CUTC, 'F3 C4 A4', 'F2'),
                            (TAG - 0.15, 'F3 Bb3 D4', 'Bb1'), (DECODE - 0.1, 'G3 C4 E4', 'C2'), (DECODE + 1.30, 'F3 C4 A4', 'F2')], v=34, sw=40, csw=38)
    swell('strings', [(T0 + 0.35, 4), (LAST - 1.0, 26), (LAST + 0.4, 42), (HANDS, 48), (CUTC + 0.5, 50), (TAG - 0.3, 42), (DECODE, 42), (DECODE + 1.5, 50), (END0 - 0.2, 44)])
    swell('cello', [(T0 + 0.35, 4), (LAST - 1.0, 22), (LAST + 0.4, 36), (HANDS, 40), (CUTC + 0.5, 44), (TAG, 38), (DECODE + 1.5, 44), (END0 - 0.2, 40)])
    # she turns, he turns, the hands: three single notes going up, played low; the harp opens with the picture
    add('piano', LAST + 0.42, 1.4, 'F4', 20)
    add('piano', CUTB + 0.42, 1.4, 'Bb4', 21)
    add('piano', HANDS, 1.6, 'C5', 23)
    add('harp', CUTC + 0.02, 2.6, 'F2 C3 F3 A3 C4', 24, roll=0.16)
    # the clock motif, and this time it lands
    for k, s in enumerate(('C5', 'F5', 'A5', 'G5')):
        add('piano', DECODE + 1.25 + 0.36 * k, 0.8, s, 23 + k)
    add('piano', DECODE + 1.25 + 0.36 * 4 + 0.10, 2.8, 'F4 A4 F5', 28)
    # the end screen: the same four chords at walking pace, light
    b = 2.34
    t = END0
    ch = [(t, 'F3 C4 A4', 'F2'), (t + b, 'F3 A3 D4', 'D2'), (t + 2 * b, 'F3 Bb3 D4', 'Bb1'), (t + 3 * b, 'G3 C4 E4', 'C2'), (t + 4 * b, 'F3 C4 A4', 'F2')]
    SB.pad(t, END1 + 0.2, ch, v=36, sw=38, csw=36)
    SB.pulse(t + b, t + 4 * b, [(t + b, 'D2', 'A2 D3 F3'), (t + 2 * b, 'Bb1', 'F2 Bb2 D3'), (t + 3 * b, 'C2', 'G2 C3 E3')], beat=b / 4, v=24)
    for k, (dt, s, v) in enumerate(((1.17, 'C5', 23), (b, 'F5', 26), (b + 1.17, 'E5', 23), (2 * b, 'D5', 25), (2 * b + 1.17, 'F5', 23), (3 * b, 'E5', 25), (3 * b + 1.17, 'G5', 25))):
        add('piano', t + dt, 1.1, s, v)
    add('piano', t + 4 * b, 2.6, 'F4 C5 F5', 28)
    add('harp', t + 4 * b, 2.6, 'F2 C3 F3 A3 C4 F4 A4', 26, roll=0.10)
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
