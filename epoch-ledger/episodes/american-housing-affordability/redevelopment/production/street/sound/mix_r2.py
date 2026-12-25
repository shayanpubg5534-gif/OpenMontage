#!/usr/bin/env python3
"""Chapters 3 to 6 and the sign-off, mixed: 387.2667 s (film frame 11618) to 987.7 s, second version.

    mix_r2.py EVENTS.json MUSIC.flac CODA.wav OUT_DIR [--soft]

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
T0, T1, END = 11618 / 30, 29631 / 30, 966.5
V1, V2 = 968.15, 970.79
FX_GAIN_DB, MUS_GAIN_DB = 11.0, 27.6
STORY = [(389.9, 391.6, 3.0), (503.8, 504.3, 3.0), (944.2, 947.0, 5.0), (963.4, 965.6, 4.0)]            # moments that carry the story: dB over the bus's ceilings
LIFT = [(962, -3.0), (965.2, -1.0), (965.9, 1.0), (967.8, 1.0), (968.25, -3.0), (970.2, -3.0), (970.75, -3.0), (973.6, -3.0), (974.3, -0.5), (975.7, -1.0), (987.7, -1.0)]


def cut(path, a, b, base=0.0):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.6f' % (a - base), '-t', '%.6f' % (b - a), '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         check=True, capture_output=True).stdout
    n = int(round((b - a) * SR))
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    return np.pad(x[:n], ((0, max(0, n - len(x))), (0, 0)))


def soften():
    """An event's 'soft' (Hz) takes the edge off its sound: the top is rolled off and the first milliseconds ease in."""
    make = FA.make

    def f(name, rng, opt):
        sig, pre = make(name, rng, opt)
        c = (opt or {}).get('soft')
        if c:
            from scipy.signal import butter, sosfiltfilt
            sig = sosfiltfilt(butter(2, c / (SR / 2), output='sos'), np.asarray(sig, float), axis=0)
            i = max(0, int((pre or 0.0) * SR) - int(0.004 * SR))
            k = min(int(0.012 * SR), len(sig) - i)
            if k > 8:
                e = 0.35 + 0.65 * np.linspace(0, 1, k) ** 0.8
                sig[i:i + k] = (sig[i:i + k].T * e).T
        return sig, pre
    FA.make = f


def env_at(t, keys):
    return np.interp(t, [k[0] for k in keys], [k[1] for k in keys])


def lufs(x):
    import pyloudnorm
    return pyloudnorm.Meter(SR).integrated_loudness(x)


def main():
    evp, music, coda, out = sys.argv[1:5]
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
    # the sign-off keeps the level it was approved at: measured on the 5.2 recording, also when a later revision is mixed
    ref = lufs((narr if NARR == common.NARRATION or not os.path.exists(common.NARRATION) else pad(cut(common.NARRATION, a, END), 0))[:at(END)])
    for f, q in (('vt_7012c7538f00.wav', V1), ('vt_e924d0e06a89.wav', V2)):
        v = cut(os.path.join(VOX, f), 0.0, sf.info(os.path.join(VOX, f)).duration)
        g = 10 ** ((ref - lufs(v)) / 20)
        v = synth.soft_limit(v * g, -4.6)
        print('sign-off', f, 'gain %.1f dB' % (20 * np.log10(g)), 'peak %.1f' % (20 * np.log10(np.abs(v).max())))
        narr += pad(v, at(q))
    mus = pad(cut(music, a, END, SEC_B), 0)
    mus *= (1 - synth.smooth((t - 965.6) / 0.85))[:, None]                               # the score's last chord hands over to the coda
    c, _ = sf.read(coda, dtype='float64', always_2d=True)
    cd = pad(c, at(962.0)) * 10 ** (MUS_GAIN_DB / 20)
    # the coda: clear of the voice while it speaks, up when it has the room to itself
    lift = 10 ** (env_at(t, LIFT) / 20)
    mus += cd * lift[:, None]
    ev = [(e[0], e[1], e[2]) for e in json.load(open(evp)) if T0 - 0.5 <= e[0] < T1 - 0.2]
    soften()
    import soft
    soft.patch(FA)
    fx, log = FA.render(ev, (), dur=b - a, seed=1222, t0=a)
    fx = np.pad(fx[:n], ((0, max(0, n - len(fx))), (0, 0)))
    v = MA.windows(narr.mean(axis=1), win)
    sp = v > 10 ** (-45 / 20)
    fx, _ = synth.duck(fx, narr)
    fx = synth.soft_limit(fx * 10 ** (FX_GAIN_DB / 20), synth.EFFECTS_CEILING_DB)
    fx *= MA.hold_under(fx, v, sp, MA.FX_UNDER_DB, n, win, reach=1, smooth_s=0.06)[:, None]
    fx, info = MA.band_hold(fx, narr, sp, n, win)
    if '--soft' in sys.argv:                                                               # the final pass: sound/soft.py's ceilings
        fx, held_ = soft.soften(fx, SR, loud=-30.0, edge=-38.0, story=STORY, t0=a)
        print('effects bus:', held_)
    bed, held = synth.fit_under(fx + mus, narr, -4.5)
    i0, i1 = at(T0), at(T1)
    res = {}
    for name, x in (('narration', narr), ('effects', fx), ('music', mus), ('mix', narr + bed)):
        y = x[i0:i1]
        sf.write(os.path.join(out, name + '.flac'), np.clip(y, -1, 1), SR, subtype='PCM_24')
        res[name] = dict(peak=round(20 * np.log10(np.abs(y).max() + 1e-9), 1), lufs=round(lufs(y), 1))
        print(name, res[name], flush=True)
    for nm, p, q in (('sign-off', V1, V2 + 2.95), ('end screen', 976, 987), ('after the last word', 965.6, 968.1)):
        y = (narr + bed)[at(p):at(q)]
        print(nm, 'mix rms %.1f' % (20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)), 'music rms %.1f' % (20 * np.log10(np.sqrt((mus[at(p):at(q)] ** 2).mean()) + 1e-9)))
    json.dump(dict(levels=res, events=len(ev), held=float(np.mean(held)), samples=i1 - i0), open(os.path.join(out, 'report.json'), 'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
