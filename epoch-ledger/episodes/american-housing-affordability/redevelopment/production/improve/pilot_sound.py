#!/usr/bin/env python3
"""Sound for the lock-in pilot: the locked narration, the film's own score stem, and new effects for the new picture,
levelled by the film's rules (sound/mix_a.py, sound/mix_b.py) and the film's own effects gain.

    pilot_sound.py MUSIC.flac OUT_DIR       writes narration, music, effects and mix.wav (48 kHz, 24-bit), and prints levels
"""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
sys.path[:0] = [os.path.join(PROD, 'sound'), PROD]
import common                      # noqa: E402
import fx_a as FA                  # noqa: E402
import mix_a as MA                 # noqa: E402
import synth                       # noqa: E402

NARR = os.environ.get('NARRATION', common.NARRATION)      # the locked wav (kept outside this clone)
SR, SEC_B = 48000, 220.87
T0, T1 = 14811 / 30, 15153 / 30
PRE = 1.5                          # context before the clip, cut off at the end
FX_GAIN_DB = 11.0                  # sound/mix_b.py's measured effects gain for the film


def ev(t, sound, action, **o):
    o['sound'] = sound
    o.setdefault('pair', False)
    return (t, action, o)


EVENTS = [ev(t, 'footstep', 'he walks with the box', weight=0.9, gain_db=-2, pan=p) for t, p in ((493.615, -.35), (494.071, -.30), (494.511, -.25), (494.951, -.2), (495.469, -.15))]
EVENTS += [
    ev(494.70, 'relay', '3% lights', pan=-0.45, gain_db=-3),
    ev(496.06, 'relay', '6% lights', pan=0.45, gain_db=0),
    ev(497.135, 'footstep', 'he steps up to the line', weight=1.0, pan=-0.1), ev(497.591, 'footstep', 'step', weight=1.0, pan=-0.05), ev(498.109, 'footstep', 'step', weight=1.0, pan=0.0),
    ev(498.46, 'bundle', 'a sheet lands', weight=0.9, pan=0.1, gain_db=1), ev(498.90, 'bundle', 'a sheet lands', weight=1.1, pan=0.1, gain_db=2),
    ev(499.30, 'bundle', 'a sheet lands', weight=1.3, pan=0.1, gain_db=3), ev(499.54, 'bundle', 'a sheet lands', weight=1.4, pan=0.1, gain_db=3),
    ev(499.84, 'bundle', 'the last piece lands', weight=1.2, pan=0.1, gain_db=2),
    ev(500.72, 'slide', 'the extra sheets slide off', dur=0.42, pan=0.2, gain_db=3),
    ev(500.859, 'footstep', 'he backs over the line', weight=0.9, pan=-0.1), ev(501.252, 'footstep', 'step', weight=0.9, pan=-0.2), ev(501.699, 'footstep', 'step', weight=0.8, pan=-0.3),
    ev(501.24, 'tap', 'the sheets land in the street', weight=1.0, pan=0.4, gain_db=1), ev(501.31, 'tap', 'and settle', weight=0.8, pan=0.42),
    ev(501.72, 'heavy', 'the box is down', pan=-0.25, gain_db=2), ev(501.73, 'bundle', 'the box is down', weight=1.6, pan=-0.25, gain_db=3),
    ev(502.05, 'cloth', 'he turns', pan=-0.2), ev(502.33, 'footstep', 'he steps round it', weight=0.7, pan=-0.1), ev(502.64, 'footstep', 'step', weight=0.7, pan=-0.05),
    ev(502.80, 'cloth', 'he sits', dur=0.35, pan=-0.15, gain_db=2),
    ev(502.97, 'window_off', 'a window goes dark', pan=0.3), ev(503.27, 'window_off', 'and another', pan=0.6),
    ev(503.91, 'heavy', 'the board stops', pan=0.0, gain_db=3), ev(503.90, 'door_close', 'the bolt', pan=0.0, gain_db=0), ev(503.93, 'relay', 'it lights', pan=0.0, gain_db=1),
]


def cut(path, a, b, base=0.0):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.6f' % (a - base), '-t', '%.6f' % (b - a), '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         check=True, capture_output=True).stdout
    n = int(round((b - a) * SR))
    x = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)
    return np.pad(x[:n], ((0, max(0, n - len(x))), (0, 0)))


if __name__ == '__main__':
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    a, b = T0 - PRE, T1 + 0.5
    n = int(round((b - a) * SR))
    win = SR // 10
    narr, mus = cut(NARR, a, b), cut(sys.argv[1], a, b, SEC_B)
    fx, log = FA.render(EVENTS, (), dur=b - a, seed=1222, t0=a)
    fx = np.pad(fx[:n], ((0, max(0, n - len(fx))), (0, 0)))
    v = MA.windows(narr.mean(axis=1), win)
    sp = v > 10 ** (-45 / 20)
    fx, _ = synth.duck(fx, narr)
    fx = synth.soft_limit(fx * 10 ** (FX_GAIN_DB / 20), synth.EFFECTS_CEILING_DB)
    fx *= MA.hold_under(fx, v, sp, MA.FX_UNDER_DB, n, win, reach=1, smooth_s=0.06)[:, None]
    fx, info = MA.band_hold(fx, narr, sp, n, win)
    bed, held = synth.fit_under(fx + mus, narr, -4.5)
    p0, p1 = int(round(PRE * SR)), int(round((PRE + T1 - T0) * SR))
    k = int(0.02 * SR)
    env = np.ones(p1 - p0)
    env[:k] = np.linspace(0, 1, k)
    env[-int(0.12 * SR):] = np.linspace(1, 0, int(0.12 * SR))
    for name, x in (('narration', narr), ('effects', fx), ('music', mus), ('mix', narr + bed)):
        y = x[p0:p1] * env[:, None]
        sf.write(os.path.join(out, name + '.wav'), np.clip(y, -1, 1), SR, subtype='PCM_24')
        print('%-10s peak %.1f dBFS  rms %.1f dB' % (name, 20 * np.log10(np.abs(y).max() + 1e-9), 20 * np.log10(np.sqrt((y ** 2).mean()) + 1e-9)))
    print('samples', p1 - p0, 'held', round(float(held), 4), info)
