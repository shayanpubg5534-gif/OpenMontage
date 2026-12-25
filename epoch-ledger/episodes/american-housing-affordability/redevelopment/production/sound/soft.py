#!/usr/bin/env python3
"""Soft instruments and a soft effects bus (Episode 006, final). For anything large that moves while somebody speaks.

Instruments (each returns mono, peak 1; no click, no grain, slow in and out):
  glide(dur)    a heavy thing moving over the ground: a low breath of air and its weight; away=True lets it recede
  settle()      it comes to rest: felt more than heard, 25 ms to rise, nothing over 500 Hz
  sheet(dur)    a sheet of paper drawn: the breath of paper without its crackle or its landing

Bus: soften(fx, sr, loud, edge, story) holds a finished effects stem under two ceilings, looking 12 ms ahead:
  edge   the band over 2.5 kHz (10 ms windows): what makes paper, wood and wind sound sharp
  loud   the whole sound (50 ms windows)
Quiet passages are untouched. audit_fx.py measures the result.
"""
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, sosfiltfilt

SR = 48000


def _band(x, lo, hi, order=2):
    return sosfiltfilt(butter(order, [lo / (SR / 2), hi / (SR / 2)], 'band', output='sos'), x)


def _n(x):
    return x / (np.abs(x).max() + 1e-12)


def _bell(n, up, down):
    """0..1..0 with raised-cosine sides that take up and down of the length."""
    a, b = max(2, int(n * up)), max(2, int(n * down))
    e = np.ones(n)
    e[:a] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, a))
    e[-b:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, b))
    return e


def glide(rng, dur=1.4, weight=1.0, away=False, up=0.42):
    n = int((dur + 0.25) * SR)
    e = _bell(n, up, 0.55 if away else 0.40)
    air = _n(_band(rng.standard_normal(n), 170, 900)) * (0.8 + 0.2 * _n(_band(rng.standard_normal(n), 1.0, 5.0)))
    low = _n(_band(rng.standard_normal(n), 48, 150))
    y = 0.62 * air + 0.50 * weight * low
    if away:                                                                     # it recedes: duller as it goes
        u = np.linspace(0, 1, n) ** 1.3
        y = y * (1 - u) + _n(_band(y, 60, 380)) * 0.8 * u
    return _n(y * e)


def settle(rng, weight=1.0):
    n = int(0.42 * SR)
    t = np.arange(n) / SR
    f = 74 * (1 + 0.22 * np.exp(-t / 0.05))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.10)
    skin = _n(_band(rng.standard_normal(n), 120, 480)) * np.exp(-t / 0.055)
    y = body * weight + 0.28 * skin
    k = int(0.025 * SR)
    y[:k] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
    return _n(y)


def sheet(rng, dur=0.5):
    n = int((dur + 0.12) * SR)
    hiss = _n(_band(rng.standard_normal(n), 650, 2600, 1)) * (0.75 + 0.25 * _n(_band(rng.standard_normal(n), 3, 14)))
    body = _n(_band(rng.standard_normal(n), 140, 600))
    return _n((0.7 * hiss + 0.35 * body) * _bell(n, 0.35, 0.5))


def patch(FA):
    """Teach fx_a.make the three names."""
    make = FA.make

    def f(name, rng, opt):
        o = opt or {}
        if name == 'glide':
            return glide(rng, o.get('dur') or 1.4, o.get('weight', 1.0), o.get('away', False), o.get('up', 0.42)), 0.0
        if name == 'settle':
            return settle(rng, o.get('weight', 1.0)), 0.012
        if name == 'sheet':
            return sheet(rng, o.get('dur') or 0.5), 0.0
        return make(name, rng, opt)
    FA.make = f


def _hold(level_db, top_db, look, rel, n, h):
    """Gain per sample that keeps a level (one value every h samples) under top_db (a value or one per window)."""
    need = np.maximum(0.0, level_db - top_db)
    need = maximum_filter1d(need, look)                                          # down before it comes, up after it has gone
    need = uniform_filter1d(need, rel)
    return 10 ** (-np.interp(np.arange(n), (np.arange(len(need)) + 0.5) * h, need) / 20)


def soften(fx, sr=SR, loud=-30.0, edge=-38.0, story=(), t0=0.0):
    """fx: samples x channels. story: [(t from, t to, dB above loud and edge)]. Returns (softened, report)."""
    n, h = len(fx), sr // 200
    top = np.zeros(n // h + 1)
    for a, b, d in story:
        top[max(0, int((a - t0) * 200)):max(0, int((b - t0) * 200))] = d
    lowp = sosfiltfilt(butter(4, 2500 / (sr / 2), output='sos'), fx, axis=0)
    hi = fx - lowp

    def level(x, w):
        p = (x.astype(np.float64) ** 2).mean(1)
        c = np.concatenate([[0], np.cumsum(np.pad(p, (w // 2, w)))])
        i = np.arange(n // h + 1) * h
        return 10 * np.log10((c[i + w] - c[i]) / w + 1e-13)
    e = level(hi, sr // 100)
    g1 = _hold(e, edge + top, 7, 5, n, h)
    y = lowp + hi * g1[:, None]
    m = level(y, sr // 20)
    g2 = _hold(m, loud + top, 9, 7, n, h)
    y = y * g2[:, None]
    return y, dict(edge_held=float((e > edge + top).mean()), loud_held=float((m > loud + top).mean()), most_edge=float(-20 * np.log10(g1.min())), most_loud=float(-20 * np.log10(g2.min())))
