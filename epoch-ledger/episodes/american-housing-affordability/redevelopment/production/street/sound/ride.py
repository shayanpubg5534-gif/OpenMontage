#!/usr/bin/env python3
"""Chapters 1 and 2: the approved mix with its sharpest effects ridden down; voice and music untouched.

    ride.py FILM_MIX.flac FX_A.wav CUES_A.json FX_B.flac CUES_B.json OUT.flac [REPORT.json] [--no-steps]

The finished mix is the sum of its stems, so taking an effect down by d dB is the mix minus (1 - 10^(-d/20)) of the
effects stem while that effect sounds. Nothing is added and nothing else changes. (December 22, 2026, refinement.)
  steps     to -41 dBFS (50 ms), and every second one nearly out: one pair of feet, heard as a trace
  the rest  to -30 dBFS; pieces of the story (stamps of INTEREST, the lift, the relay of 1981) to -27
"""
import json
import sys

import numpy as np
import soundfile as sf
from scipy.ndimage import uniform_filter1d

SR, B0, CUT = 48000, 220.87, 11618 / 30


def level(x):
    """50 ms level in dBFS every 10 ms."""
    c = np.concatenate([[0], np.cumsum((x.astype(np.float64) ** 2).mean(1))])
    i = np.arange(0, len(x) - 2400, 480)
    return 10 * np.log10((c[i + 2400] - c[i]) / 2400 + 1e-12)


def ceiling(y, db=-4.5):
    """The approved ceiling: the few milliseconds that pass it after an effect has moved are eased down to it."""
    from scipy.ndimage import maximum_filter1d
    c = 10 ** (db / 20)
    need = np.maximum(1.0, maximum_filter1d(np.abs(y).max(1), 97) / c)
    if need.max() > 1:
        y /= uniform_filter1d(maximum_filter1d(need, 241), 241)[:, None].astype(np.float32)
    return y


def main():
    quiet = '--no-steps' in sys.argv
    if quiet:
        sys.argv.remove('--no-steps')
    mixp, fa, ca, fb, cb, out = sys.argv[1:7]
    N = int(round(CUT * SR))
    mix = sf.read(mixp, frames=N, dtype='float32', always_2d=True)[0]
    fx = np.zeros_like(mix)
    a = sf.read(fa, dtype='float32', always_2d=True)[0]
    b0 = int(round(B0 * SR))
    fx[:b0] = a[:b0] if len(a) >= b0 else np.pad(a, ((0, b0 - len(a)), (0, 0)))
    b = sf.read(fb, frames=N - b0, dtype='float32', always_2d=True)[0]
    fx[b0:b0 + len(b)] = b
    cues = [q for q in json.load(open(ca)) if q['t'] < B0] + [q for q in json.load(open(cb))['events'] if B0 <= q['t'] < CUT]
    L = level(fx)
    red = np.zeros(len(L))                                                       # dB to take off, every 10 ms
    rep, nstep = [], 0
    for q in sorted(cues, key=lambda q: q['t']):
        k = int(q['t'] * 100)
        step = q['sound'] == 'footstep' or 'step' in q.get('action', '').lower().split()
        n = 14 if step else int(min(0.9, max(0.18, q.get('dur', 0.3))) * 100)
        seg = L[max(0, k - 2):k + n]
        if not len(seg):
            continue
        if step:
            nstep += 1
            top = -90.0 if quiet else -41.0 if nstep % 2 else -50.0
        else:
            top = -27.0 if ('INTEREST' in q.get('action', '') or q['sound'] in ('relay', 'lift')) else -30.0
        d = float(min(60.0 if step and quiet else 14.0, seg.max() - top))
        if d > 0.4:
            red[max(0, k - 3):k + n + 3] = np.maximum(red[max(0, k - 3):k + n + 3], d)
            rep.append(dict(t=round(q['t'], 2), sound=q['sound'], action=q.get('action', '')[:60], was=round(float(seg.max()), 1), down=round(d, 1)))
    red = uniform_filter1d(red, 5)
    g = 1 - 10 ** (-np.interp(np.arange(N) / 480.0 - 2.5, np.arange(len(red)), red) / 20)
    y = ceiling(mix - fx * g[:, None].astype(np.float32))
    sf.write(out, y, SR, subtype='PCM_24')
    print(len(rep), 'effects taken down;', nstep, 'steps; peak', round(20 * np.log10(np.abs(y).max()), 2), 'dBFS; largest', sorted(((r['down'], r['t'], r['sound']) for r in rep), reverse=True)[:14])
    if len(sys.argv) > 7:
        json.dump(rep, open(sys.argv[7], 'w'), indent=0)


if __name__ == '__main__':
    main()
