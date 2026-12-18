"""Sound for the paper lightbox. Nothing here is a recording except the narration, which is the locked file,
cut to the passage and left at its own level. Every other sound is made below from arithmetic, and every cue
takes its time from the picture (film.py, puppet.py), so sound and image cannot drift apart.

  python3 sound.py NARRATION.wav OUT_DIR     -> OUT_DIR/effects.wav, narration_passage.wav, mix.wav, cues.json

What is heard: the lightbox switching on; footsteps on the paper floor; each block landing as a tuned knock
(the entry wall climbs a scale, the payment wall answers lower and heavier); threads zipping as cards come
down; the level lines pulled across and plucked, each pitched by its height, so the two lines that sit level
(9.5 years and 41 percent) sound the same note; a year counter ticking once a year through the time-lapse
while crickets mark the nights; and one chord when the walls meet their 2025 lines.
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

import film
import puppet

SR = 48000
T0, DUR = 350.40, 20.0
N = int(SR * DUR)
EFFECTS_TARGET_LUFS = -31.0          # the narration measures about -16.1 LUFS in this passage
EFFECTS_CEILING_DB = -13.0           # no effect peaks above this, so the narration still sets the peak of the mix

A2, E3, A3, B3, CS4, E4, FS4, A4, B4, CS5, E5 = 110.0, 164.81, 220.0, 246.94, 277.18, 329.63, 369.99, 440.0, 493.88, 554.37, 659.26
ENTRY_NOTES = [A3, B3, CS4, E4, FS4, A4, B4, CS5]            # seven courses and the cap
PAY_NOTES = [A2, E3, A3, CS4, E4]                            # four courses and the cap
HEIGHT_NOTE = {'top': E4, 'e81': B3, 'p25': A3}              # level lines: pitch follows height


def c01(x):
    return np.clip(x, 0.0, 1.0)


def smooth(x):
    x = c01(x)
    return x * x * (3 - 2 * x)


def band(x, lo, hi, soft=0.3):
    """Zero-phase band filter by FFT with raised-cosine skirts."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    g = np.ones_like(f)
    if lo > 0:
        g *= smooth((f - lo * (1 - soft)) / (lo * soft + 1e-9))
    if hi < SR / 2:
        g *= 1 - smooth((f - hi) / (hi * soft + 1e-9))
    return np.fft.irfft(X * g, len(x))


def decay(n, tau, attack=0.002):
    t = np.arange(n) / SR
    e = np.exp(-t / tau)
    a = max(1, int(attack * SR))
    e[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    return e


def bell(n, peak=0.5, sharp=1.0):
    """A rise and fall over n samples, peaking at `peak` of the way through."""
    u = np.arange(n) / max(n - 1, 1)
    return np.where(u < peak, smooth(u / peak), smooth((1 - u) / (1 - peak))) ** sharp


def swept(rng, dur, fc, width=0.5, lo=120.0, hi=9000.0, bands=14):
    """Noise through a band whose centre moves: fc is a function of u (0..1) or an array, in Hz. width in octaves."""
    n = int(dur * SR)
    u = np.arange(n) / max(n - 1, 1)
    f = fc(u) if callable(fc) else np.interp(u, np.linspace(0, 1, len(fc)), fc)
    src = rng.standard_normal(n)
    X = np.fft.rfft(src)
    fr = np.fft.rfftfreq(n, 1.0 / SR)
    cs = np.geomspace(lo, hi, bands)
    step = math.log2(cs[1] / cs[0])
    out = np.zeros(n)
    lf = np.log2(np.maximum(fr, 1.0))
    for c in cs:
        g = np.exp(-0.5 * ((lf - math.log2(c)) / (step * 0.55)) ** 2)
        wgt = np.exp(-0.5 * (np.log2(f / c) / width) ** 2)
        if wgt.max() < 1e-3:
            continue
        out += np.fft.irfft(X * g, n) * wgt
    return out / (np.abs(out).max() + 1e-9)


# ---- instruments ---------------------------------------------------------------------------------------------------
def thump(f0, f1, dur, tau):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.018)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * decay(n, tau, 0.003)


def slap(rng, dur, lo, hi, tau):
    n = int(dur * SR)
    return band(rng.standard_normal(n), lo, hi) * decay(n, tau, 0.001)


def mallet(f, dur=0.6, tau=0.16, bright=1.0):
    """A tuned knock: the note a hollow card block gives when it lands."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) * decay(n, tau)
    s += 0.30 * bright * np.sin(2 * np.pi * f * 2.0 * t + 0.4) * decay(n, tau * 0.45)
    s += 0.20 * bright * np.sin(2 * np.pi * f * 3.93 * t + 1.1) * decay(n, tau * 0.22)
    s += 0.08 * bright * np.sin(2 * np.pi * f * 6.7 * t + 2.0) * decay(n, tau * 0.10)
    return s


def pluck(rng, f, dur=1.6, tau=0.55, pos=0.21, bright=1.0):
    """A taut thread plucked: harmonics that die away faster the higher they are."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    k_max = int(min(22, 7000.0 / f))
    wob = 1 + 0.004 * np.exp(-t / 0.08)                          # the pitch sags a hair as the thread settles
    ph = 2 * np.pi * np.cumsum(f * wob) / SR
    for k in range(1, k_max + 1):
        a = math.sin(math.pi * k * pos) / k ** 1.15 * bright ** (k - 1)
        if abs(a) < 1e-3:
            continue
        s += a * np.sin(k * math.sqrt(1 + 2.2e-4 * k * k) * ph) * np.exp(-t / (tau / (1 + 0.10 * k ** 1.5)))
    m = int(0.004 * SR)
    s[:m] *= np.linspace(0, 1, m)
    pick = band(rng.standard_normal(int(0.02 * SR)), 900, 5000) * decay(int(0.02 * SR), 0.004, 0.0005)
    s[:len(pick)] += 0.35 * pick
    return s


def swell(f, dur, attack, tau, partials=((1, 1.0), (2, 0.22), (3, 0.08))):
    """A soft tone that blooms and fades: a lamp getting brighter."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    e = smooth(t / attack) * np.exp(-np.maximum(t - attack, 0) / tau)
    s = np.zeros(n)
    for k, a in partials:
        s += a * (np.sin(2 * np.pi * f * k * t) + 0.22 * np.sin(2 * np.pi * (f * k + 0.6) * t + 1.3)) / 1.22
    return s * e


def tick(rng, f=2300.0, body=420.0):
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t / 0.0016) + 0.5 * np.sin(2 * np.pi * body * t) * np.exp(-t / 0.006) + 0.3 * slap(rng, 0.03, 1500, 6000, 0.002)


def zip_(rng, dur, f0, f1, rate0=95.0, rate1=38.0):
    """A thread running through an eyelet: a falling hiss with a ratchet in it."""
    n = int(dur * SR)
    u = np.arange(n) / max(n - 1, 1)
    s = swept(rng, dur, lambda v: f0 * (f1 / f0) ** v, width=0.45)
    rate = rate0 + (rate1 - rate0) * u
    saw = (np.cumsum(rate) / SR) % 1.0
    return s * (0.35 + 0.65 * (1 - saw) ** 2) * bell(n, 0.25)


def rustle(rng, dur, lo=1200.0, hi=6500.0, grains=9):
    """Paper moving: a handful of short bright scrapes."""
    n = int(dur * SR)
    s = np.zeros(n)
    for _ in range(grains):
        m = int(rng.uniform(0.012, 0.045) * SR)
        i = int(rng.uniform(0, max(n - m, 1)))
        g = band(rng.standard_normal(m), lo * rng.uniform(0.7, 1.3), hi) * bell(m, 0.3) * rng.uniform(0.4, 1.0)
        s[i:i + m] += g[:len(s[i:i + m])]
    return s * bell(n, 0.35, 0.5)


def layer(*sigs):
    """Sum sounds of different lengths, all starting together."""
    out = np.zeros(max(len(s) for s in sigs))
    for s in sigs:
        out[:len(s)] += s
    return out


def step(rng, weight=1.0, heel=False):
    """A foot set down on a paper floor."""
    parts = [thump(95 * rng.uniform(0.9, 1.1), 62, 0.12, 0.030) * 0.55 * weight, slap(rng, 0.10, 260, 1900, 0.022) * 0.75]
    if heel:
        parts.append(tick(rng, 1750.0, 520.0) * 0.30)
    return layer(*parts) * rng.uniform(0.75, 1.0)


# ---- the mixing desk -------------------------------------------------------------------------------------------------
class Desk:
    def __init__(self):
        self.dry = np.zeros((N, 2))
        self.send = np.zeros((N, 2))
        self.cues = []

    def add(self, t, sig, gain=1.0, pan=0.0, wet=0.25, name=None):
        """Place a mono sound at clip time t. pan -1 (left) to 1 (right). wet: how much goes to the room."""
        if name:
            self.cues.append((round(float(t), 3), name))
        i = int(round(t * SR))
        if i >= N or i + len(sig) <= 0:
            return
        s = sig[max(0, -i):]
        i = max(0, i)
        s = s[:N - i] * gain
        a = (float(np.clip(pan, -1, 1)) + 1) * np.pi / 4
        st = np.stack([s * np.cos(a), s * np.sin(a)], 1)
        self.dry[i:i + len(s)] += st
        self.send[i:i + len(s)] += st * wet


def room_ir(seed, rt60=0.85, pre=0.011):
    rng = np.random.default_rng(seed)
    n = int(1.3 * SR)
    t = np.arange(n) / SR
    tail = band(rng.standard_normal(n), 180, 5200) * np.exp(-t * (6.91 / rt60)) * smooth(t / 0.03)
    ir = np.zeros(n + int(pre * SR))
    ir[int(pre * SR):] += tail
    for d, g in ((0.007, 0.55), (0.013, -0.40), (0.019, 0.32), (0.027, 0.24), (0.034, -0.18)):      # the walls of a small box
        ir[int((d + rng.uniform(0, 0.002)) * SR)] += g
    return ir / np.sqrt((ir ** 2).sum())


def convolve(x, ir):
    m = len(x) + len(ir) - 1
    k = 1 << (m - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(x, k) * np.fft.rfft(ir, k), k)[:len(x)]


def screen_pan(t, x, y=1.0):
    """Where a point of the action plane sits in the frame at time t, as a stereo position."""
    sx, _ = film.camera(t, 1920).to_screen(x, y, 0.0, 1920, 1080)
    return float(np.clip((sx / 1920.0 - 0.5) * 1.5, -0.75, 0.75))


def per_frame(fn):
    """A picture quantity sampled once a frame and stretched to audio rate."""
    ts = np.arange(film.NF + 1) / film.FPS
    v = np.array([fn(film.state(float(t))) for t in ts])
    return np.interp(np.arange(N) / SR, ts, v)


def crossings(fn, levels, t0, t1, dt=0.002):
    """Times in [t0, t1] at which fn(t) passes each level."""
    ts = np.arange(t0, t1, dt)
    v = np.array([fn(float(t)) for t in ts])
    out = []
    for lv in levels:
        s = np.sign(v - lv)
        for i in np.nonzero(s[1:] * s[:-1] < 0)[0]:
            out.append((float(ts[i]), lv))
    return sorted(out)


def footfalls(walker, t_start=0.0):
    """Clip times at which each of a walker's feet comes down."""
    fig = walker.fig
    out, prev = [], None
    for k in range(int((walker.t_b + 0.05) / 0.002)):
        tl = k * 0.002
        ph = (fig.phase0 + walker.dist(tl) / fig.stride) % 1.0
        if prev is not None:
            for off, foot in ((0.0, 'near'), (0.5, 'far')):
                a, b = (prev + off) % 1.0, (ph + off) % 1.0
                if b < a and tl > 0.01:                              # the cycle wrapped: heel strike
                    x = walker.x_end - walker.total + walker.dist(tl)
                    out.append((t_start + tl, x + 0.3 * fig.stride * 0.5, foot))
        prev = ph
    out.append((t_start + walker.t_b + 0.16, walker.x_end, 'close'))   # the closing half-step as the walker settles
    return out


# ---- the score, cue by cue ----------------------------------------------------------------------------------------------
def build():
    rng = np.random.default_rng(1981)
    D = Desk()
    cast = puppet.Cast()
    tt = np.arange(N) / SR

    # 1. the lightbox is switched on: a relay, the tube catching three times, a buzz that settles into the drone
    D.add(0.012, layer(thump(210, 120, 0.09, 0.016), tick(rng, 1500.0, 300.0)), 0.40, -0.1, 0.35, 'switch')
    for t_, g in ((0.02, 0.55), (0.12, 0.8), (0.24, 1.0)):
        D.add(t_, layer(tick(rng, 3100.0, 900.0), 0.6 * mallet(2 * E5, 0.03, 0.012)), 0.25 * g, 0.0, 0.5, 'tube catches')
    pw = per_frame(lambda S: S['power'])
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    buzz = sum(a * np.sin(2 * np.pi * A2 * k * t + k) for k, a in ((1, 1.0), (2, 0.55), (3, 0.40), (4, 0.20), (5, 0.16), (7, 0.08)))
    buzz *= pw[:n] * (0.25 + 0.75 * np.exp(-t / 0.55)) * smooth((2.6 - t) / 1.2)
    D.add(0.0, buzz, 0.13, 0.0, 0.15, 'lamp hum')

    # 2. the drone under everything: an open fifth in 1981, the same root voiced higher and wider by 2025
    era = per_frame(lambda S: S['era'])
    fade = smooth(tt / 1.6) * smooth((DUR - tt) / 0.9) * pw

    def voice(f, det=0.35, h2=0.10):
        # one steady tone with two faint neighbours a fraction of a hertz away: it shimmers but never pulses
        return (np.sin(2 * np.pi * f * tt) + 0.17 * np.sin(2 * np.pi * (f - det * 0.9) * tt + 1.0) + 0.17 * np.sin(2 * np.pi * (f + det * 1.35) * tt + 2.3)
                + h2 * np.sin(2 * np.pi * 2 * f * tt + 0.3)) / 1.2

    breathe = 0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * tt + 0.6)
    pad_l = (voice(A2) * 1.0 + voice(E3) * 0.60 * (1 - 0.3 * era) + voice(CS4, 0.5) * 0.16 * (1 - era)
             + voice(B3, 0.45) * 0.26 * era + voice(E4, 0.6) * 0.22 * era + voice(CS5, 0.8, 0.0) * 0.07 * era)
    pad_r = np.roll(pad_l, int(0.011 * SR))
    pad = np.stack([pad_l, pad_r], 1) * (fade * breathe)[:, None] * 0.085
    D.dry += pad
    D.send += pad * 0.35

    # 3. the buyers walk on
    for walker, weight, heel, g in ((cast.walk_w, 0.8, True, 0.26), (cast.walk_m, 1.1, False, 0.28)):
        for (ts, x, foot) in footfalls(walker):
            if ts < 0.30:
                continue                                              # the lamp is still catching
            D.add(ts, step(rng, weight, heel), g * (0.6 if foot == 'close' else 1.0), screen_pan(ts, x, 0.1), 0.22, 'step' if foot != 'close' else None)
    for (ts, x, foot) in footfalls(cast.walk_m2, cast.T_M2):          # the man crosses to the entry wall, mostly out of frame
        D.add(ts, step(rng, 1.1), 0.20 * (0.6 if foot == 'close' else 1.0), -0.6, 0.3, 'step (second walk)' if foot != 'close' else None)

    # 4. the walls are built: each course a tuned knock, heavier for the payment wall
    for i, tl in enumerate(film.ENTRY_LANDS):
        cap = i == len(film.ENTRY_LANDS) - 1
        pan = screen_pan(tl, film.ENTRY.cx, 1.5)
        D.add(tl, thump(118, 72, 0.16, 0.040), 0.11 if cap else 0.18, pan, 0.2)
        D.add(tl, slap(rng, 0.10, 240, 2600, 0.020), 0.10 if cap else 0.16, pan, 0.3)
        D.add(tl, mallet(ENTRY_NOTES[i], 0.7, 0.20), 0.09 if cap else 0.145, pan, 0.45, 'entry course %d' % (i + 1) if not cap else 'entry cap (7.2)')
        D.add(tl - 0.085, swept(rng, 0.09, lambda v: 500 + 1400 * v, 0.6) * bell(int(0.09 * SR), 0.8), 0.035, pan, 0.2)
    for i, tl in enumerate(film.PAY_LANDS):
        cap = i == len(film.PAY_LANDS) - 1
        pan = screen_pan(tl, film.PAY.cx, 1.5)
        D.add(tl, thump(92, 50, 0.30, 0.075), 0.15 if cap else 0.27, pan, 0.2)
        D.add(tl, slap(rng, 0.14, 160, 1900, 0.030), 0.11 if cap else 0.19, pan, 0.3)
        D.add(tl, mallet(PAY_NOTES[i], 0.9, 0.28, 0.8), 0.09 if cap else 0.175, pan, 0.45, 'payment course %d' % (i + 1) if not cap else 'payment cap (41%)')
        D.add(tl - 0.11, swept(rng, 0.12, lambda v: 380 + 900 * v, 0.6) * bell(int(0.12 * SR), 0.8), 0.045, pan, 0.2)
    D.add(1.30, swept(rng, 1.5, lambda v: 260 + 420 * np.sin(np.pi * v), 0.8) * bell(int(1.5 * SR), 0.4), 0.060, 0.0, 0.4, 'camera pulls back')

    # 5. the two cards come down on their threads and light
    for P, notes, nm in ((film.PLAC_E, (E4, A4), 'placard: the money to get in'), (film.PLAC_P, (CS4, E4), 'placard: the payment to stay in')):
        pan = screen_pan(P.t_in + 0.3, P.cx, 3.5)
        D.add(P.t_in - 0.02, zip_(rng, 0.40, 3400, 900), 0.16, pan, 0.3, nm)
        D.add(P.t_in + 0.33, layer(thump(240, 150, 0.08, 0.018), 0.6 * slap(rng, 0.08, 500, 3000, 0.012)), 0.22, pan, 0.35)
        for f in notes:
            D.add(P.t_in + 0.14, swell(f, 1.5, 0.22, 0.42), 0.075, pan, 0.6)

    # 6. the measuring staffs slide up
    for stf in (film.ST_E, film.ST_P):
        pan = screen_pan(film.T_STAFF + 0.3, film.ENTRY.cx if stf is film.ST_E else film.PAY.cx, 2.0)
        D.add(film.T_STAFF, swept(rng, 0.70, lambda v: 700 * 2.4 ** v, 0.5) * bell(int(0.70 * SR), 0.6), 0.15, pan, 0.3, 'staffs rise' if stf is film.ST_E else None)
        for k in range(9):
            D.add(film.T_STAFF + 0.70 * (k / 9.0) ** 0.75, tick(rng, 2600.0 + 90 * k, 500.0), 0.09, pan, 0.3)
        D.add(film.T_STAFF + 0.70, thump(300, 190, 0.06, 0.014), 0.14, pan, 0.3)

    # 7. the level lines: pulled across, then plucked. Pitch follows height.
    lines = ((film.T_TEAL_E, film.ST_E, 'top', 'line 9.5 years (2025)'), (film.T_TEAL_P, film.ST_P, 'p25', 'line 28% (2025)'),
             (film.T_AMB_E, film.ST_E, 'e81', 'line 7.2 years (1981)'), (film.T_AMB_P, film.ST_P, 'top', 'line 41% (1981)'))
    for t0, stf, key, nm in lines:
        cx = film.ENTRY.cx if stf is film.ST_E else film.PAY.cx
        pan = screen_pan(t0 + 0.5, cx, 3.0)
        f = HEIGHT_NOTE[key]
        D.add(t0, swept(rng, 0.62, lambda v: 1500 * 2.0 ** v, 0.4) * bell(int(0.62 * SR), 0.7), 0.075, pan, 0.3)
        D.add(t0 + 0.62, pluck(rng, f, 1.7, 0.60), 0.19, pan, 0.55, nm)
        D.add(t0 + 0.62, pluck(rng, f * 2, 0.9, 0.25, 0.3, 0.7), 0.035, pan, 0.55)
        D.add(t0 + 0.45, rustle(rng, 0.42), 0.10, pan - 0.12, 0.3)

    # 8. the year sign
    ts = film.SIGN.t_in
    pan = screen_pan(ts + 0.3, film.SIGN.cx, film.SIGN.y)
    D.add(ts - 0.02, zip_(rng, 0.34, 3000, 1000), 0.13, pan, 0.3, 'year sign')
    D.add(ts + 0.30, layer(thump(220, 140, 0.08, 0.018), tick(rng, 1900.0, 380.0)), 0.20, pan, 0.35)

    # 9. the camera travels to each wall; the flag the narrator names glows, and is heard: higher, then lower
    D.add(11.30, swept(rng, 1.5, lambda v: 240 + 520 * np.sin(np.pi * v) ** 1.5, 0.8) * bell(int(1.5 * SR), 0.5), 0.075, 0.15, 0.4, 'camera to the payment wall')
    D.add(13.35, swept(rng, 1.3, lambda v: 300 + 560 * np.sin(np.pi * v) ** 1.5, 0.8) * bell(int(1.3 * SR), 0.5), 0.075, -0.15, 0.4, 'camera to the entry wall')
    D.add(12.22, swell(E4, 1.9, 0.30, 0.55), 0.11, 0.1, 0.6, '"higher": the 41% flag glows (E4)')
    D.add(12.22, swell(E5, 1.4, 0.34, 0.35, ((1, 1.0),)), 0.02, 0.1, 0.6)
    D.add(14.02, swell(B3, 1.9, 0.30, 0.55), 0.12, -0.1, 0.6, '"lower": the 7.2 flag glows (B3)')
    D.add(14.02, swell(B4, 1.4, 0.34, 0.35, ((1, 1.0),)), 0.02, -0.1, 0.6)
    D.add(13.78, rustle(rng, 0.5, 700, 3200, 6), 0.05, -0.2, 0.3, 'he reaches for the top')

    # 10. forty-four years in under three seconds
    TL0, TL1 = film.TL0, film.TL1
    n = int((TL1 - TL0 + 0.5) * SR)
    seg = slice(int((TL0 - 0.2) * SR), int((TL0 - 0.2) * SR) + n)
    night = per_frame(lambda S: S['night'])[seg]
    moving = per_frame(lambda S: S['moving'])[seg]
    rush = swept(rng, n / SR, 420.0 * 2.0 ** (1.9 * (1 - night)), 0.75) * (moving ** 0.5)
    rush_r = swept(rng, n / SR, 470.0 * 2.0 ** (1.9 * (1 - night)), 0.75) * (moving ** 0.5)
    i0 = seg.start
    D.dry[i0:i0 + n, 0] += rush * 0.15
    D.dry[i0:i0 + n, 1] += rush_r * 0.15
    D.send[i0:i0 + n, 0] += rush * 0.03
    D.send[i0:i0 + n, 1] += rush_r * 0.03
    D.cues.append((TL0, 'time-lapse begins'))
    years = crossings(lambda t_: film.state(t_)['year'], [y + 0.5 for y in range(1981, 2025)], TL0, TL1)
    pan = screen_pan(17.5, -3.30, 2.3)
    for k, (ts, _) in enumerate(years):                                   # the counter: one tick a year
        D.add(ts, tick(rng, 2050.0 + 14 * k, 460.0), 0.085, pan, 0.25)
    D.cues.append((round(years[0][0], 3), 'year counter: %d ticks' % len(years)))
    # crickets: the 1981 evening, and each night that passes
    cg = per_frame(lambda S: max(S['night'], 0.55 * (1 - S['era']) * (1 - S['moving'])))
    cr = np.zeros(N)
    for f, rate, off, lev in ((4250.0, 2.3, 0.0, 1.0), (4720.0, 1.8, 0.21, 0.7), (3890.0, 2.9, 0.37, 0.5)):
        chirp = ((tt * rate + off) % 1.0)
        pulses = (chirp < 0.20) * (0.5 - 0.5 * np.cos(2 * np.pi * chirp / 0.20 * 3)) ** 2
        cr += lev * np.sin(2 * np.pi * f * tt + 3 * np.sin(2 * np.pi * 51 * tt)) * pulses
    cr *= cg * smooth((tt - 0.5) / 1.5) * 0.024
    D.dry[:, 0] += cr * 0.8
    D.dry[:, 1] += np.roll(cr, int(0.0006 * SR)) * 1.0
    D.send[:, 0] += cr * 0.3
    D.send[:, 1] += cr * 0.3
    # the walls change places: the entry wall climbs on up its scale while the payment wall steps down its own
    for ts, lv in crossings(lambda t_: film.state(t_)['He'], [8.0, 9.0], TL0, TL1):
        D.add(ts, mallet({8.0: CS5, 9.0: E5}[lv], 0.6, 0.18), 0.16, screen_pan(ts, film.ENTRY.cx, 3.0), 0.5, 'entry wall passes %d years' % lv)
    for ts, lv in crossings(lambda t_: film.state(t_)['Hp'], [4.0, 3.0], TL0, TL1):
        D.add(ts, mallet({4.0: CS4, 3.0: A3}[lv], 0.8, 0.24, 0.8), 0.18, screen_pan(ts, film.PAY.cx, 3.0), 0.5, 'payment wall passes %d%%' % (lv * 10))

    # 11. arrival: the walls meet their 2025 lines, and the two lines sound together
    ta = film.T_ARRIVE
    D.add(ta, thump(84, 52, 0.30, 0.09), 0.24, 0.05, 0.3, 'arrival: the walls meet their 2025 lines')
    D.add(ta, pluck(rng, E4, 1.6, 0.60), 0.22, screen_pan(ta, film.ENTRY.cx, 3.4), 0.6)
    D.add(ta + 0.045, pluck(rng, A3, 1.6, 0.65), 0.22, screen_pan(ta, film.PAY.cx, 2.3), 0.6)
    for f, g in ((A2, 1.0), (E3, 0.7), (B3, 0.55), (CS4, 0.5), (E4, 0.42), (B4, 0.16)):
        D.add(ta - 0.03, swell(f, 1.25, 0.10, 0.40), 0.075 * g, 0.0, 0.7)

    # the room, and the end of the clip
    wet = np.stack([convolve(D.send[:, 0], room_ir(11)), convolve(D.send[:, 1], room_ir(12))], 1)
    out = D.dry + 1.9 * wet
    for c in range(2):
        out[:, c] = band(out[:, c], 38, 15000)
    out *= (smooth(tt / 0.02) * smooth((DUR - tt) / 0.30))[:, None]
    return out, sorted(D.cues)


def duck(fx, narr, depth_db=5.5):
    """Lean the effects back while the narrator is speaking, and let them come up in the pauses."""
    m = np.abs(narr).max(axis=1)
    k = int(0.035 * SR)
    env = np.sqrt(np.convolve(m * m, np.ones(k) / k, 'same'))
    # slow release so the gain does not pump between syllables
    rel = math.exp(-1.0 / (0.22 * SR))
    hold = np.empty_like(env)
    v = 0.0
    for i, e in enumerate(env[::16]):
        v = max(e, v * rel ** 16)
        hold[i * 16:(i + 1) * 16] = v
    g = 1.0 - (1.0 - 10 ** (-depth_db / 20.0)) * c01(hold / 0.035)
    k2 = int(0.05 * SR)
    g = np.convolve(g, np.hanning(k2) / np.hanning(k2).sum(), 'same')
    return fx * g[:, None], g


def soft_limit(x, ceiling_db):
    """Round off the few peaks that would otherwise set the level of the whole mix. Below the knee nothing changes."""
    c = 10 ** (ceiling_db / 20.0)
    knee = 0.6 * c
    a = np.abs(x)
    over = a > knee
    y = x.copy()
    y[over] = np.sign(x[over]) * (knee + (c - knee) * np.tanh((a[over] - knee) / (c - knee)))
    return y


def read_narration(path):
    cmd = ['ffmpeg', '-v', 'error', '-ss', '%.4f' % T0, '-t', '%.4f' % DUR, '-i', path, '-f', 's16le', '-ac', '2', '-ar', str(SR), '-']
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float64).reshape(-1, 2) / 32768.0
    out = np.zeros((N, 2))
    out[:min(N, len(a))] = a[:N]
    t = np.arange(N) / SR
    out *= (smooth(t / 0.02) * smooth((DUR - t) / 0.05))[:, None]      # the same short fades as the earlier demonstrations
    return out


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    return float(tail.split('I:')[1].split('LUFS')[0]), float(tail.split('LRA:')[1].split('LU')[0]), float(tail.split('Peak:')[1].split('dBFS')[0])


def write(path, a):
    sf.write(path, np.clip(a, -1, 1), SR, subtype='PCM_24')


if __name__ == '__main__':
    narr_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    narr = read_narration(narr_path)
    fx, cues = build()
    fx, gain = duck(fx, narr)
    p_fx, p_n, p_mix = (os.path.join(out_dir, n) for n in ('effects.wav', 'narration_passage.wav', 'mix.wav'))
    write(p_fx, fx)
    fx *= 10 ** ((EFFECTS_TARGET_LUFS - lufs(p_fx)[0]) / 20.0)
    fx = soft_limit(fx, EFFECTS_CEILING_DB)
    write(p_fx, fx)
    write(p_n, narr)
    write(p_mix, narr + fx)
    report = {}
    for name, p in (('narration', p_n), ('effects', p_fx), ('mix', p_mix)):
        i, lra, pk = lufs(p)
        report[name] = {'integrated_lufs': i, 'loudness_range_lu': lra, 'true_peak_dbfs': pk}
        print('%-10s I = %6.1f LUFS   LRA = %4.1f LU   true peak = %5.1f dBFS' % (name, i, lra, pk))
    report['effects_sample_peak_dbfs'] = round(float(20 * np.log10(np.abs(fx).max() + 1e-12)), 2)
    print('effects sample peak %.1f dBFS' % report['effects_sample_peak_dbfs'])
    json.dump({'levels': report, 'cues': [{'t': t, 'what': w} for t, w in cues]}, open(os.path.join(out_dir, 'cues.json'), 'w'), indent=1)
    np.save(os.path.join(out_dir, 'duck_gain.npy'), gain[::480].astype(np.float32))
