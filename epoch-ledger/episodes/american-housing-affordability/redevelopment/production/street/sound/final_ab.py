#!/usr/bin/env python3
"""Chapters 1 and 2, the last pass (December 23): the approved mix with only its brightest edges held.

    final_ab.py MIX_AB.flac FX_AB_NOW.flac EVENTS_AB.json OUT_DIR

The director approved these chapters' sound; nothing here was flagged. sound/audit_fx.py still found scissors, pins, paper
rolls and coupon lights with edges as bright as the ones flagged in Chapters 3 to 6, so the effects are held to -36 dBFS
over 2.5 kHz and -28 dBFS overall (sound/soft.py), 2 dB looser than there. Voice, music and air keep their samples: the new
mix is the old one plus the difference of the effects stem.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(HERE)), 'sound'), HERE]
import soft                        # noqa: E402
from ride import ceiling           # noqa: E402


def main():
    mixp, fxp, evp, out = sys.argv[1:5]
    os.makedirs(out, exist_ok=True)
    mix, sr = sf.read(mixp, dtype='float32', always_2d=True)
    n = len(mix)
    new, C = np.zeros_like(mix), 60 * sr
    fx = sf.SoundFile(fxp)
    story = [(q[0] - 0.1, q[0] + 0.7, 3.0) for q in json.load(open(evp)) if 'INTEREST' in q[1] or q[2]['sound'] == 'stamp']
    for a in range(0, n, C):                                                     # a minute at a time, half a second over each side
        p, q = max(0, a - sr // 2), min(n, a + C + sr // 2)
        fx.seek(p)
        x = fx.read(q - p, dtype='float64', always_2d=True)
        y, r = soft.soften(x, sr, loud=-28.0, edge=-36.0, story=story, t0=p / sr)
        b = min(n, a + C)
        new[a:b] = y[a - p:b - p]
        mix[a:b] += (y - x)[a - p:b - p].astype(np.float32)
        print('%4d s' % (a // sr), {k: round(v, 3) for k, v in r.items()}, flush=True)
    mix = ceiling(mix)
    print('peak %.2f dBFS' % (20 * np.log10(np.abs(mix).max())))
    sf.write(os.path.join(out, 'mix.flac'), mix, sr, subtype='PCM_24')
    sf.write(os.path.join(out, 'effects.flac'), new, sr, subtype='PCM_24')


if __name__ == '__main__':
    main()
