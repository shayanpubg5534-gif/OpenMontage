#!/usr/bin/env python3
"""Chapters 3 to 6 and the sign-off, mixed: 387.2667 s (film frame 11618) to 989.6 s.

    mix.py EVENTS.json MUSIC.flac OLD_MIX.flac CODA.wav OUT_DIR

  narration  the locked wav, untouched, to 966.5 s; then the series' sign-off, the same narrator's own recordings from
             Episode 005, brought to the narration's level
  music      the film's score stem as it stands, to 966.5 s; then coda.py at the same gain, lifted when nobody speaks
  effects    events.json through the film's own instruments (sound/fx_a.py)
Levels follow the film's rules (sound/mix_a.py, mix_b.py): effects duck under speech, nothing over -4.5 dBFS.
"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

PROD = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [os.path.join(PROD, 'sound'), PROD]
import common                      # noqa: E402
import fx_a as FA                  # noqa: E402
import mix_a as MA                 # noqa: E402
import synth                       # noqa: E402

NARR = os.environ.get('NARRATION', common.NARRATION)
VOX = os.environ.get('SIGNOFF', '/home/user/OpenMontage/projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/assets/audio')
SR, SEC_B, PRE = 48000, 220.87, 1.5
T0, T1, END = 11618 / 30, 29688 / 30, 966.5
V1, V2 = 970.00, 972.64
FX_GAIN_DB, MUS_GAIN_DB = 11.0, 27.6
KEPT = []                                                       # spans that keep the old mix's effects


def cut(path, a, b, base=0.0):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.6f' % (a - base), '-t', '%.6f' % (b - a), '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         check=True, capture_output=True).stdout
    n = int(round((b - a) * SR))
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    return np.pad(x[:n], ((0, max(0, n - len(x))), (0, 0)))


def env_at(t, keys):
    return np.interp(t, [k[0] for k in keys], [k[1] for k in keys])


def lufs(x):
    import pyloudnorm
    return pyloudnorm.Meter(SR).integrated_loudness(x)


def main():
    evp, music, oldmix, coda, out = sys.argv[1:6]
    os.makedirs(out, exist_ok=True)
    a, b = T0 - PRE, T1 + 0.5
    n = int(round((b - a) * SR))
    t = a + np.arange(n) / SR
    win = SR // 10
    at = lambda q: int(round((q - a) * SR))

    def pad(x, i):
        y = np.zeros((n, 2))
        x = x[:max(0, n - i)]
        y[i:i + len(x)] = x
        return y
    narr = pad(cut(NARR, a, END), 0)
    ref = lufs(narr[:at(END)])
    for f, q in (('vt_7012c7538f00.wav', V1), ('vt_e924d0e06a89.wav', V2)):
        v = cut(os.path.join(VOX, f), 0.0, sf.info(os.path.join(VOX, f)).duration)
        g = 10 ** ((ref - lufs(v)) / 20)
        v = synth.soft_limit(v * g, -4.6)
        print('sign-off', f, 'gain %.1f dB' % (20 * np.log10(g)), 'peak %.1f' % (20 * np.log10(np.abs(v).max())))
        narr += pad(v, at(q))
    mus = pad(cut(music, a, END, SEC_B), 0)
    c, _ = sf.read(coda, dtype='float64', always_2d=True)
    cd = pad(c, at(965.0)) * 10 ** (MUS_GAIN_DB / 20)
    # the coda: clear of the voice while it speaks, up when it has the room to itself
    lift = 10 ** (env_at(t, [(965, 4.0), (V1 - 0.3, 5.0), (V1 + 0.1, 0.5), (V1 + 2.1, 0.5), (V2, 0.0), (V2 + 2.95, 0.5), (V2 + 3.6, 6.0), (977.6, 6.5), (989.6, 6.5)]) / 20)
    mus += cd * lift[:, None]
    ev = [(e[0], e[1], e[2]) for e in json.load(open(evp)) if T0 - 0.5 <= e[0] < T1 - 0.2]
    fx, log = FA.render(ev, (), dur=b - a, seed=1222, t0=a)
    fx = np.pad(fx[:n], ((0, max(0, n - len(fx))), (0, 0)))
    v = MA.windows(narr.mean(axis=1), win)
    sp = v > 10 ** (-45 / 20)
    fx, _ = synth.duck(fx, narr)
    fx = synth.soft_limit(fx * 10 ** (FX_GAIN_DB / 20), synth.EFFECTS_CEILING_DB)
    fx *= MA.hold_under(fx, v, sp, MA.FX_UNDER_DB, n, win, reach=1, smooth_s=0.06)[:, None]
    fx, info = MA.band_hold(fx, narr, sp, n, win)
    for p, q in KEPT:
        i, j = at(p), at(q)
        old = cut(oldmix, p, q, SEC_B)[:j - i] - (narr[i:j] + mus[i:j])
        k = int(0.08 * SR)
        e = np.ones(j - i)
        e[:k], e[-k:] = np.linspace(0, 1, k), np.linspace(1, 0, k)
        print('kept %.1f to %.1f: effects peak %.1f dBFS' % (p, q, 20 * np.log10(np.abs(old).max() + 1e-9)))
        fx[i:j] += old * e[:, None]
    bed, held = synth.fit_under(fx + mus, narr, -4.5)
    i0, i1 = at(T0), at(T1)
    res = {}
    for name, x in (('narration', narr), ('effects', fx), ('music', mus), ('mix', narr + bed)):
        y = x[i0:i1]
        sf.write(os.path.join(out, name + '.flac'), np.clip(y, -1, 1), SR, subtype='PCM_24')
        res[name] = dict(peak=round(20 * np.log10(np.abs(y).max() + 1e-9), 1), lufs=round(lufs(y), 1))
        print(name, res[name], flush=True)
    for nm, p, q in (('sign-off', V1, V2 + 2.95), ('end screen', 978, 989), ('last silence', 965.9, 967.4)):
        y = (narr + bed)[at(p):at(q)]
        print(nm, 'mix rms %.1f' % (20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)), 'music rms %.1f' % (20 * np.log10(np.sqrt((mus[at(p):at(q)] ** 2).mean()) + 1e-9)))
    json.dump(dict(levels=res, events=len(ev), held=float(np.mean(held)), samples=i1 - i0), open(os.path.join(out, 'report.json'), 'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
