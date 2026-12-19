"""Light sound layer for the direction A motion demonstration.

Everything is synthesized here from noise and sine partials. No samples, no
music, no library sounds. The locked narration is only read (through ffmpeg)
and is mixed at its original level; nothing is written back to it.

Usage:
    python3 sound_a.py NARRATION.wav OUT_DIR
writes OUT_DIR/effects.wav (the effects stem) and OUT_DIR/mix.wav (narration
plus effects), both 48 kHz stereo, 20.0 s, starting at narration time 350.40 s.

The cue times are the animation's own event times (blender/anim_a.py, EV).
"""
import subprocess
import sys
import os
import wave

import numpy as np

SR = 48000
T0, DUR = 350.40, 20.0
N = int(SR * DUR)

# courses: entry wall 20 -> 27, payment wall 30 -> 20 (blender/anim_a.py)
E81, E25, P81, P25 = 20, 27, 30, 20
EV = dict(
    entry_build=(351.30, 354.55), entry_cap=(354.55, 355.05),
    pay_build=(353.35, 356.45), pay_cap=(356.45, 356.95),
    line_e=(357.25, 358.25), line_p=(357.75, 358.75),
    ptr_e25=(358.15, 358.95), ptr_p25=(358.65, 359.45),
    ptr_p81=(360.60, 361.40), ptr_e81=(364.30, 365.10),
    caps_off=(366.50, 367.00), swap=(367.00, 369.15), caps_on=(369.15, 369.65),
)
EFFECTS_TARGET_LUFS = -38.0      # about 22 LU under the narration (-16.1 LUFS in this passage)


def c01(x):
    return np.clip(x, 0.0, 1.0)


def smooth(x):
    x = c01(x)
    return x * x * (3 - 2 * x)


def band(x, lo, hi, soft=0.25):
    """Zero-phase band filter by FFT with raised-cosine skirts."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    g = np.ones_like(f)
    if lo > 0:
        g *= smooth((f - lo * (1 - soft)) / (lo * soft + 1e-9))
    if hi < SR / 2:
        g *= 1 - smooth((f - hi) / (hi * soft + 1e-9))
    return np.fft.irfft(X * g, len(x))


class Bus:
    def __init__(self):
        self.L = np.zeros(N, dtype=np.float64)
        self.R = np.zeros(N, dtype=np.float64)

    def add(self, t, sig, gain=1.0, pan=0.0):
        """Place a mono signal at narration time t. pan -1 (left) to 1 (right)."""
        i = int(round((t - T0) * SR))
        if i >= N or i + len(sig) <= 0:
            return
        s = sig[max(0, -i):]
        i = max(0, i)
        s = s[:N - i]
        a = (pan + 1) * np.pi / 4
        self.L[i:i + len(s)] += s * gain * np.cos(a)
        self.R[i:i + len(s)] += s * gain * np.sin(a)


def env_exp(n, tau, attack=0.0015):
    t = np.arange(n) / SR
    e = np.exp(-t / tau)
    a = int(attack * SR)
    if a > 0:
        e[:a] *= np.linspace(0, 1, a) ** 0.5
    return e


def brick_tap(rng, weight=1.0):
    """Clay on clay: a short mid-band knock with a little body."""
    n = int(0.11 * SR)
    f0 = rng.uniform(820, 1500)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * f0 * t) * env_exp(n, 0.012) * 0.55
    body += np.sin(2 * np.pi * f0 * 2.31 * t + 0.7) * env_exp(n, 0.006) * 0.22
    grit = band(rng.standard_normal(n), 500, 3800) * env_exp(n, 0.016) * 0.9
    low = np.sin(2 * np.pi * rng.uniform(150, 210) * t) * env_exp(n, 0.022) * 0.35 * weight
    return (body + grit + low) * rng.uniform(0.55, 1.0)


def cap_thud(rng):
    """A cast cap set down on the top course."""
    n = int(0.34 * SR)
    t = np.arange(n) / SR
    f = 96 * (1 + 0.25 * np.exp(-t / 0.02))
    low = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(n, 0.065, 0.003)
    knock = band(rng.standard_normal(n), 250, 1700) * env_exp(n, 0.02) * 0.5
    return low * 0.9 + knock


def line_twang(rng, f0=186.0):
    """A mason's line pulled taut: a soft, quickly damped pluck."""
    n = int(0.55 * SR)
    t = np.arange(n) / SR
    drop = 1 + 0.012 * np.exp(-t / 0.05)
    out = np.zeros(n)
    for k, a in ((1, 1.0), (2, 0.46), (3, 0.26), (4, 0.12), (5, 0.07)):
        out += a * np.sin(2 * np.pi * np.cumsum(f0 * k * drop) / SR + rng.uniform(0, 6.28)) * env_exp(n, 0.16 / k ** 0.6, 0.004)
    return out * 0.6


def plate_tick(rng):
    """An enamel pointer plate seating on the story pole."""
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for f, a, tau in ((2140, 1.0, 0.035), (3460, 0.6, 0.028), (5230, 0.32, 0.018), (780, 0.5, 0.02)):
        out += a * np.sin(2 * np.pi * f * rng.uniform(0.985, 1.015) * t) * env_exp(n, tau, 0.0008)
    out += band(rng.standard_normal(n), 1500, 6000) * env_exp(n, 0.004) * 0.6
    return out * 0.5


def scrape(rng, dur):
    """Caps lifted off: a short masonry drag."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    e = np.sin(np.pi * c01(t / dur)) ** 1.5
    flutter = 0.65 + 0.35 * np.abs(np.sin(2 * np.pi * 23 * t + rng.uniform(0, 6)))
    return band(rng.standard_normal(n), 320, 2100) * e * flutter


def crossing_times(fn, a, b, levels):
    """Times in [a, b] at which the monotonic curve fn crosses each level."""
    ts = np.linspace(a, b, 4000)
    v = fn(ts)
    out = []
    for lv in levels:
        if v[0] <= v[-1]:
            i = np.searchsorted(v, lv)
        else:
            i = len(v) - np.searchsorted(v[::-1], lv)
        out.append(ts[min(max(i, 0), len(ts) - 1)])
    return out


def build_effects(seed=7):
    rng = np.random.default_rng(seed)
    B = Bus()
    # evening air: a low, slow bed and a trace of high leaf noise
    t = np.arange(N) / SR
    bed = band(rng.standard_normal(N), 60, 420) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * t + 1.0))
    air = band(rng.standard_normal(N), 2200, 7000) * (0.5 + 0.5 * smooth(0.5 + 0.5 * np.sin(2 * np.pi * 0.19 * t)))
    fade = smooth(t / 0.5) * smooth((DUR - t) / 0.6)
    bed2 = band(rng.standard_normal(N), 60, 420) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.09 * t))
    B.L += (bed * 0.050 + air * 0.0050) * fade
    B.R += (bed2 * 0.050 + np.roll(air, 7411) * 0.0050) * fade

    # shot 1: both walls are laid, one knock per course, the first courses quickest
    def laid(a, b, total):
        return lambda ts: total * (1 - (1 - c01((ts - a) / (b - a))) ** 1.35)
    for key, total, pan in (('entry_build', E81, -0.22), ('pay_build', P81, 0.18)):
        a, b = EV[key]
        for i, tt in enumerate(crossing_times(laid(a, b, total), a, b, np.arange(1, total + 1) - 0.4)):
            if rng.random() < 0.12:
                continue
            B.add(tt + rng.uniform(-0.012, 0.012), brick_tap(rng), 0.105 * rng.uniform(0.6, 1.0), pan + rng.uniform(-0.12, 0.12))
    B.add(EV['entry_cap'][1] - 0.06, cap_thud(rng), 0.14, -0.2)
    B.add(EV['pay_cap'][1] - 0.06, cap_thud(rng), 0.15, 0.2)

    # shot 2: lines pulled taut, plates seated
    B.add(EV['line_e'][1] - 0.05, line_twang(rng, 176.0), 0.085, -0.25)
    B.add(EV['line_p'][1] - 0.05, line_twang(rng, 198.0), 0.095, 0.15)
    for key, pan in (('ptr_e25', -0.3), ('ptr_p25', 0.2), ('ptr_p81', 0.2), ('ptr_e81', -0.15)):
        B.add(EV[key][1] - 0.05, plate_tick(rng), 0.070, pan)

    # shot 3: caps off, courses added to one wall and taken from the other, caps back
    a, b = EV['caps_off']
    B.add(a, scrape(rng, b - a), 0.060, 0.0)
    a, b = EV['swap']
    sw = lambda ts: smooth((ts - a) / (b - a))
    for tt in crossing_times(lambda ts: (E25 - E81) * sw(ts), a, b, np.arange(1, E25 - E81 + 1) - 0.4):
        B.add(tt, brick_tap(rng), 0.115 * rng.uniform(0.7, 1.0), -0.25 + rng.uniform(-0.1, 0.1))
    for tt in crossing_times(lambda ts: (P81 - P25) * sw(ts), a, b, np.arange(1, P81 - P25 + 1) - 0.4):
        B.add(tt + 0.03, brick_tap(rng, weight=1.6), 0.085 * rng.uniform(0.6, 1.0), 0.22 + rng.uniform(-0.1, 0.1))
    B.add(EV['caps_on'][1] - 0.06, cap_thud(rng), 0.16, 0.0)
    return np.stack([B.L, B.R], axis=1)


def read_narration(path):
    cmd = ['ffmpeg', '-v', 'error', '-ss', '%.4f' % T0, '-t', '%.4f' % DUR, '-i', path,
           '-f', 's16le', '-ac', '2', '-ar', str(SR), '-']
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float64).reshape(-1, 2) / 32768.0
    out = np.zeros((N, 2))
    out[:min(N, len(a))] = a[:N]
    t = np.arange(N) / SR
    out *= (smooth(t / 0.02) * smooth((DUR - t) / 0.05))[:, None]
    return out


def write_wav(path, a):
    a = np.clip(a, -1, 1)
    rng = np.random.default_rng(1)
    d = (rng.random(a.shape) - rng.random(a.shape)) / 32768.0      # TPDF dither
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.round((a + d) * 32767).astype(np.int16).tobytes())


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    i = float(tail.split('I:')[1].split('LUFS')[0])
    pk = float(tail.split('Peak:')[1].split('dBFS')[0])
    return i, pk


if __name__ == '__main__':
    narr_path, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    fx = build_effects()
    p_fx = os.path.join(out_dir, 'effects.wav')
    write_wav(p_fx, fx)
    i0, _ = lufs(p_fx)
    fx *= 10 ** ((EFFECTS_TARGET_LUFS - i0) / 20.0)
    write_wav(p_fx, fx)
    narr = read_narration(narr_path)
    p_n = os.path.join(out_dir, 'narration_passage.wav')
    write_wav(p_n, narr)
    p_mix = os.path.join(out_dir, 'mix.wav')
    write_wav(p_mix, narr + fx)
    for name, p in (('narration', p_n), ('effects', p_fx), ('mix', p_mix)):
        i, pk = lufs(p)
        print('%-10s I = %6.1f LUFS   true peak = %5.1f dBFS' % (name, i, pk))
    print('effects sample peak %.1f dBFS' % (20 * np.log10(np.abs(fx).max() + 1e-12)))
