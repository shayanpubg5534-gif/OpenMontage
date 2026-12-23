#!/usr/bin/env python3
"""Which sound effects stand out? Every event measured in the finished effects stem and set against the voice.

    audit_effects.py EVENTS.json EFFECTS.flac NARRATION.flac [T0] [--top N] [--json OUT]

EVENTS: [[second, what happens, {"sound": name, "dur": seconds, "story": true}], ...]; T0 is the film second at which the
stems begin. For each event:
  loud   its loudest 50 ms, K-weighted, dBFS
  edge   its loudest 10 ms above 2.5 kHz, dBFS: what makes paper, hinges and wind sound sharp
  jump   how far the stem rises within 15 ms at its attack, dB, counted only from a floor of -50 dBFS
  voice  loudness of the narration around it (1.2 s), dBFS; dash when nobody speaks
  score  how far it is over the limits of presets/sound.json: over 0 it may be noticed as a sound, not felt as the picture
An event marked "story" may stand higher. The numbers find candidates; a person listens before anything is called good.
Needs numpy, scipy, soundfile, pyloudnorm.
"""
import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt

LIM = json.loads((Path(__file__).resolve().parent.parent / 'presets' / 'sound.json').read_text())['effects_limits_dbfs']
LOUD, EDGE, JUMP, STORY = LIM['loud_50ms'], LIM['edge_over_2500hz_10ms'], LIM['attack_jump_db_15ms'], LIM['story_sound_may_exceed_by_db']


def kweight(x, sr):
    from pyloudnorm.iirfilter import IIRfilter
    for f in (IIRfilter(4.0, 1 / np.sqrt(2), 1500.0, sr, 'high_shelf'), IIRfilter(0.0, 0.5, 38.0, sr, 'high_pass')):
        x = f.apply_filter(x)
    return x


def run(x, w, h):
    c = np.concatenate([[0], np.cumsum(x ** 2)])
    i = np.arange(0, len(x) - w, h)
    return 10 * np.log10((c[i + w] - c[i]) / w + 1e-12)


def measure(ev, fx, nar, t0):
    x, sr = sf.read(fx, dtype='float32', always_2d=True)
    x = x.astype(np.float64).mean(1)
    v = sf.read(nar, dtype='float32', always_2d=True)[0].astype(np.float64).mean(1)
    h = sr // 200                                                                 # 5 ms
    hi = sosfilt(butter(4, 2500 / (sr / 2), 'high', output='sos'), x)
    L, D, S, N = run(kweight(x, sr), sr // 20, h), run(hi, sr // 100, h), run(x, sr // 100, h), run(v, sr // 20, h)
    out = []
    for e in ev:
        i = int((e[0] - t0) * 200)
        n = int(200 * min(2.2, max(0.45, float(e[2].get('dur', 0.3)) + 0.25)))
        if i < 4 or i + 12 > len(L):
            continue
        a, b = max(0, i - 6), min(len(L), i + n)
        s = np.maximum(S[a:b], -50)
        jump = float(np.max(s[3:] - s[:-3])) if b - a > 4 else 0.0
        va = N[max(0, i - 40):i + 200].max()
        up = STORY if e[2].get('story') else 0.0
        lo, ed = float(L[a:b].max()), float(D[a:b].max())
        out.append(dict(t=e[0], what=e[1], sound=e[2]['sound'], loud=round(lo, 1), edge=round(ed, 1), jump=round(jump, 1), voice=round(float(va), 1) if va > -45 else None,
                        score=round(max(lo - LOUD, ed - EDGE, (jump - JUMP) if lo > LOUD - 6 else -9) - up, 1)))
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    ev = json.load(open(a[0]))
    r = measure(ev, a[1], a[2], float(a[3]) if len(a) > 3 and not a[3].startswith('--') else 0.0)
    r.sort(key=lambda q: -q['score'])
    n = int(a[a.index('--top') + 1]) if '--top' in a else 40
    print(len(r), 'effects;', sum(q['score'] > 0 for q in r), 'over the limits')
    for q in r[:n]:
        print('%8.2f  %+5.1f  loud %6.1f  edge %6.1f  jump %5.1f  voice %s  %-12s %s' % (q['t'], q['score'], q['loud'], q['edge'], q['jump'], '%6.1f' % q['voice'] if q['voice'] is not None else '     -', q['sound'], q['what']))
    if '--json' in a:
        json.dump(r, open(a[a.index('--json') + 1], 'w'), indent=0)
