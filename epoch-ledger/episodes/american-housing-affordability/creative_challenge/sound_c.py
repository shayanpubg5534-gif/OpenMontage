"""Light sound layer for the plate motion test (motion_c.py).

Synthesized from noise and sine partials, like sound_a.py: no samples, no music.
The locked narration is only read and is mixed at its original level.

Usage:
    python3 sound_c.py NARRATION.wav OUT_DIR
writes OUT_DIR/effects_c.wav and OUT_DIR/mix_c.wav (48 kHz stereo, 20.0 s from
narration time 350.40 s).

Cue times are read from motion_c.GROUPS and motion_c.WALLS, so the sound follows
the drawing: a graver on copper while lines are cut, one short stroke for each
brick course, a soft kiss of the press for each figure, the second plate struck
at "By 2025", and a pen for the closing note.
"""
import os
import sys

import numpy as np

from sound_a import SR, T0, DUR, N, Bus, band, c01, env_exp, smooth, read_narration, write_wav, lufs

EFFECTS_TARGET_LUFS = -38.0


def cues():
    """Group windows and wall timings, without importing the drawing module's heavy parts twice."""
    import motion_c as m
    walls = {}
    for w, d in m.WALLS.items():
        n = int(round((d['h'] - m.CAP) / m.COURSE))
        walls[w] = (n, d['t'])
    return m.GROUPS, walls


def graver(rng, a, b, rate=9.0, lo=1900, hi=6800, pan=0.0, depth=1.0):
    """Short cutting strokes between a and b: bright, dry, slightly irregular."""
    n = int((b - a) * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    tt = 0.0
    while tt < (b - a) - 0.03:
        ln = rng.uniform(0.045, 0.11)
        k = int(ln * SR)
        i = int(tt * SR)
        k = min(k, n - i)
        if k > 32:
            e = np.sin(np.pi * np.arange(k) / k) ** 0.7 * np.linspace(1.0, 0.55, k)
            out[i:i + k] += e * rng.uniform(0.45, 1.0)
        tt += ln + rng.exponential(1.0 / rate)
    edge = smooth(t / 0.12) * smooth(((b - a) - t) / 0.18)
    body = band(rng.standard_normal(n), lo, hi)
    ring = band(rng.standard_normal(n), 620, 1100) * 0.25
    return (body + ring) * out * edge * depth, pan


def kiss(rng):
    """Type meeting paper: a soft, low, quickly damped press."""
    n = int(0.26 * SR)
    t = np.arange(n) / SR
    low = np.sin(2 * np.pi * np.cumsum(118 * (1 + 0.3 * np.exp(-t / 0.015))) / SR) * env_exp(n, 0.045, 0.004)
    paper = band(rng.standard_normal(n), 900, 4200) * env_exp(n, 0.02, 0.003) * 0.35
    return low * 0.8 + paper


def strike(rng):
    """The second plate comes down: a breath of paper, then the bed of the press."""
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    hit = 0.22
    swell = band(rng.standard_normal(n), 700, 5200) * (smooth(t / hit) ** 2) * (1 - smooth((t - hit) / 0.05)) * 0.5
    tb = np.maximum(t - hit, 0)
    on = (t >= hit).astype(float)
    low = np.sin(2 * np.pi * np.cumsum(72 * (1 + 0.35 * np.exp(-tb / 0.03))) / SR) * np.exp(-tb / 0.13) * on
    wood = band(rng.standard_normal(n), 180, 900) * np.exp(-tb / 0.035) * on * 0.6
    return swell + low + wood, hit


def build_effects(seed=11):
    rng = np.random.default_rng(seed)
    G, walls = cues()
    B = Bus()
    t = np.arange(N) / SR
    fade = smooth(t / 0.5) * smooth((DUR - t) / 0.6)
    # a quiet room
    B.L += band(rng.standard_normal(N), 70, 380) * 0.030 * fade
    B.R += band(rng.standard_normal(N), 70, 380) * 0.030 * fade

    pans = dict(ground=-0.15, house=0.3, sale=-0.5, buyers=-0.3, dim_e81=-0.35, dim_p81=-0.1,
                key25=-0.5, dim_e25=0.15, dim_p25=0.4, out_p=0.2, out_e=-0.05)
    for name, (ink, kind, a, b, direction, win, reserve) in G.items():
        if kind != 'draw':
            continue
        if name.startswith('dim_'):
            # the rule is cut, then the figure is pressed
            s, p = graver(rng, a, a + 0.45 * (b - a), rate=11, pan=pans[name], depth=0.7)
            B.add(a, s, 0.06, p)
            B.add(a + 0.62 * (b - a), kiss(rng), 0.11, pans[name])
        elif name in ('out_p', 'out_e'):
            # one long cut along the wall
            n = int((b - a) * SR)
            tt = np.arange(n) / SR
            e = np.sin(np.pi * c01(tt / (b - a))) ** 0.8
            s = band(rng.standard_normal(n), 2400, 7200) * e * (0.7 + 0.3 * np.abs(np.sin(2 * np.pi * 31 * tt)))
            B.add(a, s, 0.05, pans[name])
        else:
            depth = 0.55 if name == 'ground' else 0.8
            s, p = graver(rng, a, b, rate=8 if name == 'house' else 10, pan=pans[name], depth=depth)
            B.add(a, s, 0.055, p)

    # each brick course is one stroke; the cap is pressed
    for w, pan in (('w1', -0.2), ('w2', 0.22)):
        n, (a, b, cap) = walls[w]
        ts = np.linspace(a, b, 4000)
        laid = n * (1 - (1 - c01((ts - a) / (b - a))) ** 1.35)
        for k in range(1, n + 1):
            tk = ts[min(np.searchsorted(laid, k - 1e-6), len(ts) - 1)]
            m = int(rng.uniform(0.05, 0.08) * SR)
            e = np.sin(np.pi * np.arange(m) / m) ** 0.6 * np.linspace(1.0, 0.4, m)
            s = band(rng.standard_normal(m), 1500, 5200, 0.3) * e
            B.add(tk, s, 0.075 * rng.uniform(0.7, 1.0), pan + rng.uniform(-0.1, 0.1))
        B.add(cap - 0.03, kiss(rng), 0.10, pan)

    a, b = G['over'][2], G['over'][3]
    s, hit = strike(rng)
    B.add(a + 0.12 - hit, s, 0.10, 0.0)

    a, b = G['note'][2], G['note'][3]
    s, p = graver(rng, a, b, rate=14, lo=2600, hi=8200, pan=0.45, depth=0.8)
    B.add(a, s, 0.05, p)
    return np.stack([B.L, B.R], axis=1)


if __name__ == '__main__':
    narr_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    fx = build_effects()
    p_fx = os.path.join(out_dir, 'effects_c.wav')
    write_wav(p_fx, fx)
    i0, _ = lufs(p_fx)
    fx *= 10 ** ((EFFECTS_TARGET_LUFS - i0) / 20.0)
    write_wav(p_fx, fx)
    narr = read_narration(narr_path)
    p_mix = os.path.join(out_dir, 'mix_c.wav')
    write_wav(p_mix, narr + fx)
    for name, p in (('effects', p_fx), ('mix', p_mix)):
        i, pk = lufs(p)
        print('%-10s I = %6.1f LUFS   true peak = %5.1f dBFS' % (name, i, pk))
    print('effects sample peak %.1f dBFS' % (20 * np.log10(np.abs(fx).max() + 1e-12)))
