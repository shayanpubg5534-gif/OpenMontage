"""Sound for the pilots, made from arithmetic. Nothing here is a recording except the narration, which is the locked
file, cut to the passage and left at its own level.

The synthesis primitives are the ones written for the creative showcase (creative_showcase/sound.py), copied here
so the pilot stands on its own; the desk takes a clip of any length.
"""
import math
import subprocess

import numpy as np
import soundfile as sf

SR = 48000
EFFECTS_CEILING_DB = -13.0           # no effect peaks above this, so the narration still sets the peak of the mix

NOTE = {n + str(o): 440.0 * 2 ** ((i - 9) / 12.0 + (o - 4)) for o in range(1, 7) for i, n in enumerate(['C', 'CS', 'D', 'DS', 'E', 'F', 'FS', 'G', 'GS', 'A', 'AS', 'B'])}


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
    def __init__(self, dur):
        self.dur = dur
        self.n = int(round(dur * SR))
        self.dry = np.zeros((self.n, 2))
        self.send = np.zeros((self.n, 2))
        self.cues = []

    def add(self, t, sig, gain=1.0, pan=0.0, wet=0.25, name=None):
        """Place a mono sound at clip time t. pan -1 (left) to 1 (right). wet: how much goes to the room."""
        if name:
            self.cues.append((round(float(t), 3), name))
        N = self.n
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

    def bed(self, sig, gain=1.0, width=0.0006, wet=0.2):
        """A sound that runs the length of the clip, a little wider than mono."""
        s = np.zeros(self.n)
        s[:min(self.n, len(sig))] = sig[:self.n]
        self.dry[:, 0] += s * gain
        self.dry[:, 1] += np.roll(s, int(width * SR)) * gain
        self.send[:, 0] += s * gain * wet
        self.send[:, 1] += s * gain * wet

    def render(self, room=1.9, seeds=(11, 12), rt60=0.85, fade_in=0.02, fade_out=0.30):
        wet = np.stack([convolve(self.send[:, 0], room_ir(seeds[0], rt60)), convolve(self.send[:, 1], room_ir(seeds[1], rt60))], 1)
        out = self.dry + room * wet
        for c in range(2):
            out[:, c] = band(out[:, c], 38, 15000)
        tt = np.arange(self.n) / SR
        out *= (smooth(tt / fade_in) * smooth((self.dur - tt) / fade_out))[:, None]
        return out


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


def conv_same(x, k):
    """np.convolve(x, k, 'same'), done by FFT (the direct form takes minutes on a whole film's samples)."""
    m = len(x) + len(k) - 1
    nf = 1 << (m - 1).bit_length()
    full = np.fft.irfft(np.fft.rfft(x, nf) * np.fft.rfft(k, nf), nf)[:m]
    a = (len(k) - 1) // 2
    return full[a:a + len(x)]


def duck(fx, narr, depth_db=5.5):
    """Lean the effects back while the narrator is speaking, and let them come up in the pauses."""
    m = np.abs(narr).max(axis=1)
    k = int(0.035 * SR)
    env = np.sqrt(np.maximum(conv_same(m * m, np.ones(k) / k), 0.0))
    # slow release so the gain does not pump between syllables
    rel = math.exp(-1.0 / (0.22 * SR))
    hold = np.empty_like(env)
    v = 0.0
    for i, e in enumerate(env[::16]):
        v = max(e, v * rel ** 16)
        hold[i * 16:(i + 1) * 16] = v
    g = 1.0 - (1.0 - 10 ** (-depth_db / 20.0)) * c01(hold / 0.035)
    k2 = int(0.05 * SR)
    g = conv_same(g, np.hanning(k2) / np.hanning(k2).sum())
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


def fit_under(fx, narr, ceiling_db=-4.5, block=0.002):
    """Hold the effects back only at the instants where narration plus effects would pass the ceiling.

    The narration is not touched: the gain is applied to the effects alone, a few milliseconds around each such
    instant, so the peak of the mix stays where the narration's own peaks put it."""
    c = 10 ** (ceiling_db / 20.0)
    b = max(1, int(block * SR))
    n = len(fx)
    m = -(-n // b)

    def loudest(x):                                   # per 2 ms block, the loudest of five neighbouring blocks
        a = np.zeros(m * b)
        a[:n] = np.abs(x).max(axis=1)
        p = np.pad(a.reshape(m, b).max(axis=1), 2, mode='edge')
        return np.maximum.reduce([p[i:i + m] for i in range(5)])
    room = np.maximum(c - loudest(narr), 0.0)
    g = np.minimum(1.0, room / np.maximum(loudest(fx), 1e-9))
    p = np.pad(g, 2, mode='edge')
    g = np.minimum.reduce([p[i:i + m] for i in range(5)])
    gs = np.interp(np.arange(n), (np.arange(m) + 0.5) * b, g)
    return fx * gs[:, None], float((gs < 0.999).mean())


def read_narration(path, t0, dur):
    n = int(round(dur * SR))
    cmd = ['ffmpeg', '-v', 'error', '-ss', '%.4f' % t0, '-t', '%.4f' % dur, '-i', path, '-f', 's16le', '-ac', '2', '-ar', str(SR), '-']
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float64).reshape(-1, 2) / 32768.0
    out = np.zeros((n, 2))
    out[:min(n, len(a))] = a[:n]
    t = np.arange(n) / SR
    out *= (smooth(t / 0.02) * smooth((dur - t) / 0.05))[:, None]
    return out


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    return float(tail.split('I:')[1].split('LUFS')[0]), float(tail.split('LRA:')[1].split('LU')[0]), float(tail.split('Peak:')[1].split('dBFS')[0])


def write(path, a):
    sf.write(path, np.clip(a, -1, 1), SR, subtype='PCM_24')


# ---- sounds made for the pilots ------------------------------------------------------------------------------------
def hum(dur, f=60.0, level=1.0, seed=3):
    """A lamp transformer: mains hum with a little buzz that breathes."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    s = np.sin(2 * np.pi * f * t) + 0.55 * np.sin(2 * np.pi * 2 * f * t + 0.6) + 0.22 * np.sin(2 * np.pi * 3 * f * t + 1.1) + 0.10 * np.sin(2 * np.pi * 5 * f * t + 0.3)
    buzz = band(rng.standard_normal(n), 1800, 5200) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 2 * f * t))) * 0.05
    slow = 1 + 0.08 * np.sin(2 * np.pi * 0.23 * t) + 0.05 * np.sin(2 * np.pi * 0.61 * t + 1.0)
    return (s * 0.30 + buzz) * slow * level


def paper_slide(rng, dur, lo=900.0, hi=5200.0, grain=0.5):
    """Paper drawn across glass or card: a soft hiss that starts, runs and settles."""
    n = int(dur * SR)
    u = np.arange(n) / max(n - 1, 1)
    s = swept(rng, dur, lambda v: lo * 2.2 * (0.75 + 0.5 * np.sin(np.pi * v)), width=0.9, lo=lo * 0.6, hi=hi)
    g = band(rng.standard_normal(n), 14, 60)
    g = 1 + grain * g / (np.abs(g).max() + 1e-9)
    return s * g * np.sin(np.pi * np.clip(u, 0, 1)) ** 0.6


def tear(rng, dur, pops=10, lo=1500.0, hi=9000.0):
    """A perforation giving way: a run of small bright pops over a tearing hiss."""
    n = int(dur * SR)
    s = 0.35 * swept(rng, dur, lambda v: 2600 + 1800 * v, width=0.8, lo=lo, hi=hi) * bell(n, 0.5, 0.6)
    for k in range(pops):
        i = int((k + rng.uniform(0.1, 0.9)) / pops * (n - int(0.03 * SR)))
        m = int(rng.uniform(0.006, 0.016) * SR)
        p = band(rng.standard_normal(m), lo * rng.uniform(0.8, 1.6), hi) * decay(m, 0.003, 0.0003) * rng.uniform(0.5, 1.0)
        s[i:i + m] += p
    return s


def flap(rng, pitch=1.0):
    """One leaf of a split-flap sign dropping onto its stop."""
    return layer(tick(rng, 1650.0 * pitch, 380.0 * pitch) * 0.8, slap(rng, 0.06, 500, 3600, 0.012) * 0.7, thump(150 * pitch, 95 * pitch, 0.06, 0.016) * 0.35)


def tap(rng, weight=1.0):
    """A piece of paper or card set down."""
    return layer(slap(rng, 0.07, 380, 3000, 0.014) * 0.8, thump(120, 78, 0.07, 0.018) * 0.30 * weight)


def whoosh(rng, dur, f0=300.0, f1=1400.0, peak=0.55):
    n = int(dur * SR)
    return swept(rng, dur, lambda v: f0 * (f1 / f0) ** np.sin(np.pi * v * 0.5 / max(peak, 0.01)).clip(0, 1), width=1.0, lo=90, hi=6000) * bell(n, peak, 1.2)


def pad(freqs, dur, attack=1.2, release=1.5, seed=1):
    """A held chord of soft tones: the air of a year."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    s = np.zeros(n)
    for f, a in freqs:
        d = rng.uniform(0.15, 0.5)
        ph = rng.uniform(0, 6.28)
        s += a * (np.sin(2 * np.pi * f * t + ph) + 0.6 * np.sin(2 * np.pi * (f + d) * t + ph * 1.7) + 0.18 * np.sin(2 * np.pi * 2 * f * t + ph * 0.5)) * (1 + 0.12 * np.sin(2 * np.pi * rng.uniform(0.07, 0.19) * t + ph))
    return s * smooth(t / attack) * smooth((dur - t) / release)
