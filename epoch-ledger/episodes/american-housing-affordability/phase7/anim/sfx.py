"""Phase 7 sound for the animated tests: every effect is synthesised here from noise and sine partials (original, no
samples, nothing licensed), placed from the test's own SFX list (window.SFX, dumped to data/sfx/T*.json) and mixed
well under the locked narration. No music.

    python3 sfx.py T5            → projects/american-housing-affordability/phase7/audio/T5_mix.wav (48 kHz stereo)
"""
import json, sys, wave, pathlib
import numpy as np

SR = 48000
HERE = pathlib.Path(__file__).resolve().parent
PROJ = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase7')
SPANS = json.load(open(HERE.parent / 'TEST_SPANS.json'))
rng = np.random.default_rng(7)


def db(x): return 10 ** (x / 20)


def shaped(n, shape, seed=None):
    """noise of n samples whose spectrum follows shape(freqs) (amplitude), normalised to unit RMS"""
    r = np.random.default_rng(seed) if seed is not None else rng
    X = np.fft.rfft(r.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR)
    y = np.fft.irfft(X * shape(np.maximum(f, 1.0)), n)
    return y / (np.sqrt(np.mean(y ** 2)) + 1e-12)


def band(lo, hi, slope=2.0):
    return lambda f: 1 / (1 + (lo / f) ** (2 * slope)) / (1 + (f / hi) ** (2 * slope))


def pink(f): return 1 / np.sqrt(f)


def env_ad(n, a, d):
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / max(d, 1e-4)); return e


def fade(n, fi=.25, fo=.25):
    e = np.ones(n); a = min(n // 2, int(fi * SR)); b = min(n // 2, int(fo * SR))
    if a: e[:a] = np.linspace(0, 1, a) ** 2
    if b: e[-b:] = np.linspace(1, 0, b) ** 2
    return e


def norm(x): return x / (np.max(np.abs(x)) + 1e-12)


def tone(n, f, decay, phase=0):
    t = np.arange(n) / SR; return np.sin(2 * np.pi * f * t + phase) * np.exp(-t / decay)


# ── rooms (continuous beds, RMS level) ──────────────────────────────────────────────────────────────────────────────
def room(world, n, t0):
    t = np.arange(n) / SR + t0
    base = shaped(n, lambda f: pink(f) * band(40, 1800, 1)(f)) * .6
    if world in ('kitchen25', 'kitchen_evening', 'kitchen70'):        # a quiet kitchen: fridge hum, soft air
        base += .25 * np.sin(2 * np.pi * 59.7 * t) * (1 + .1 * np.sin(2 * np.pi * .13 * t)) + .08 * np.sin(2 * np.pi * 119.4 * t)
        if world == 'kitchen70': base = base * .9 + .3 * shaped(n, band(300, 3000, 1))   # a softer, warmer room with a little more air
    elif world in ('desk81', 'payhall'):                               # an office: ventilation and a faint fluorescent buzz
        base += .5 * shaped(n, band(120, 900, 1)) + .05 * np.sin(2 * np.pi * 120 * t)
    elif world in ('dusk_porch', 'dusk_street'):                       # dusk outdoors: light wind and distant crickets
        wind = shaped(n, lambda f: pink(f) * band(60, 900, 1)(f)) * (.7 + .3 * np.sin(2 * np.pi * .09 * t + 1))
        ch = np.zeros(n)
        for k, (f, rate) in enumerate([(4300, 2.7), (4700, 3.1), (5100, 2.2)]):
            gate = (np.sin(2 * np.pi * rate * t + k) > .6) * (np.sin(2 * np.pi * 23 * t) > 0)
            ch += np.sin(2 * np.pi * f * t) * gate * .05
        base = wind + ch * (1.4 if world == 'dusk_porch' else .7)
    elif world in ('street_day', 'site_day', 'site_morning'):           # daytime outdoors: air, distant traffic, a few birds
        base = shaped(n, lambda f: pink(f) * band(40, 2500, 1)(f))
        nb = 6 if world != 'site_morning' else 10
        for i in range(nb):
            at = int(rng.uniform(0, max(1, n - SR))); L = int(.18 * SR); tt = np.arange(L) / SR
            f = rng.uniform(2600, 4200) + 900 * np.sin(2 * np.pi * rng.uniform(8, 14) * tt)
            ph = 2 * np.pi * np.cumsum(f) / SR
            base[at:at + L] += .12 * np.sin(ph) * env_ad(L, .01, .06)[:len(base[at:at + L])]
    elif world == 'wind_overcast':                                     # 2011: gusty wind over an empty lot
        base = shaped(n, lambda f: pink(f) * band(50, 1200, 1)(f)) * (.6 + .4 * np.abs(np.sin(2 * np.pi * .21 * t)))
    elif world == 'hall':                                              # an interior hallway: still air
        base = shaped(n, lambda f: pink(f) * band(40, 600, 1)(f)) * .8
    return base / (np.sqrt(np.mean(base ** 2)) + 1e-12)


# ── events (each returns a buffer normalised to peak 1 and a default level in dBFS) ─────────────────────────────────
def ev(kind, dur):
    n = lambda s: max(1, int(s * SR))
    if kind == 'clack':                      # a typewriter key: a sharp click and a short body
        L = n(.06); x = shaped(L, band(1500, 6000)) * env_ad(L, .0005, .006) + .6 * tone(L, 900, .012) + .4 * tone(L, 2300, .006); return norm(x), -30
    if kind == 'pencil':                     # graphite on paper: scratchy strokes
        L = n(dur); t = np.arange(L) / SR; x = shaped(L, band(2500, 9000)) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 3.2 * t))) * fade(L, .04, .08); return norm(x), -36
    if kind in ('slip', 'paper'):            # paper sliding / fluttering
        L = n(dur); t = np.arange(L) / SR; am = (.6 + .4 * np.sin(2 * np.pi * (10 if kind == 'paper' else 2) * t))
        x = shaped(L, band(800, 6000, 1)) * am * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5; return norm(x), -34
    if kind == 'paperland':
        L = n(.25); x = shaped(L, band(300, 4000)) * env_ad(L, .002, .04); return norm(x), -32
    if kind in ('thud', 'thud_far'):         # a weight set down; far: softer and duller
        L = n(.6); x = tone(L, 62, .12) + .5 * tone(L, 95, .07) + .4 * shaped(L, band(60, 700 if kind == 'thud' else 300)) * env_ad(L, .002, .03)
        return norm(x), (-24 if kind == 'thud' else -32)
    if kind == 'sand':                       # a thin hiss with grain crackle
        L = n(dur); x = shaped(L, band(3000, 12000, 1)) * .5; crack = (rng.random(L) > .9985) * rng.standard_normal(L)
        x = x + crack * 3; return norm(x * fade(L, .5, .5)), -52
    if kind == 'drawer':                     # a brass deal tray sliding out, then a soft stop
        L = n(dur); t = np.arange(L) / SR; x = shaped(L, band(400, 3000, 1)) * (.4 + .6 * np.sin(np.pi * np.clip(t / (dur * .85), 0, 1)))
        stop = int(dur * .85 * SR); k = n(.15); x[stop:stop + k] += 2.5 * (tone(k, 1450, .03) + tone(k, 2900, .015))[:len(x[stop:stop + k])]; return norm(x), -30
    if kind == 'brick':                      # a brick set into mortar
        L = n(.18); x = shaped(L, band(200, 2500)) * env_ad(L, .001, .02) + .5 * tone(L, 180, .04); return norm(x), -34
    if kind == 'chalk':                      # chalk on a board: dry, squeaky strokes
        L = n(dur); t = np.arange(L) / SR; strokes = np.abs(np.sin(2 * np.pi * 4.5 * t)) ** .5
        x = shaped(L, band(1800, 7000, 1)) * strokes + .15 * np.sin(2 * np.pi * 2600 * t) * strokes; return norm(x * fade(L, .02, .05)), -38
    if kind == 'timelapse':                  # a long, soft whoosh with a sweeping band
        L = n(dur); t = np.arange(L) / SR; x = np.zeros(L); seg = n(.25)
        for i in range(0, L, seg // 2):      # overlap-add short bands so the centre frequency can sweep
            c = 300 + 2200 * np.sin(np.pi * min(1, i / L)) ; b = shaped(seg, band(c * .6, c * 1.6, 1)) * np.hanning(seg)
            x[i:i + seg] += b[:len(x[i:i + seg])]
        return norm(x * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.2), -34
    if kind == 'deadbolt':                   # a cylinder turn and the bolt throwing home
        L = n(.45); x = np.zeros(L); a = n(.12)
        x[:n(.1)] += .5 * shaped(n(.1), band(1500, 6000)) * env_ad(n(.1), .001, .02)
        k = L - a; x[a:] += tone(k, 1250, .05) + .6 * tone(k, 2700, .03) + .5 * shaped(k, band(500, 5000)) * env_ad(k, .0005, .01); return norm(x), -24
    if kind == 'erase':                      # a felt eraser across the board
        L = n(dur); t = np.arange(L) / SR; x = shaped(L, band(200, 2500, 1)) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 3.5 * t))); return norm(x * fade(L, .05, .1)), -38
    if kind == 'creak':                      # a stud wall rising: low wooden creaks
        L = n(dur); t = np.arange(L) / SR; f = 140 + 40 * np.sin(2 * np.pi * .9 * t); ph = 2 * np.pi * np.cumsum(f) / SR
        saw = (ph / (2 * np.pi)) % 1 * 2 - 1; x = saw * (np.sin(2 * np.pi * 1.7 * t) > .2) * .6 + .2 * shaped(L, band(100, 800)); return norm(x * fade(L, .1, .2)), -34
    if kind == 'cut_soft':                   # a short air swell under the match cut
        L = n(.5); t = np.arange(L) / SR; x = shaped(L, band(150, 1500, 1)) * np.sin(np.pi * t / .5) ** 2; return norm(x), -38
    if kind == 'slide_far':                  # the wall and door sliding away: a distant, low rumble
        L = n(dur); t = np.arange(L) / SR; x = shaped(L, band(30, 260, 1)) + .3 * np.sin(2 * np.pi * 48 * t); return norm(x * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** .8), -32
    if kind == 'tag_swing':                  # the paper tag ticking against the door
        L = n(dur); x = np.zeros(L)
        for i, at in enumerate([0, .3, .62, .95]):
            k = n(.05); s = int(at * SR); x[s:s + k] += (.8 ** i) * shaped(k, band(1500, 7000)) * env_ad(k, .0005, .008)
        return norm(x), -38
    if kind == 'unroll':                     # a ribbon unrolling across a wooden floor
        L = n(dur); t = np.arange(L) / SR; x = shaped(L, band(150, 2000, 1)) * (.7 + .3 * np.sin(2 * np.pi * 14 * t)); return norm(x * fade(L, .05, .2)), -36
    if kind == 'glow':                       # the floor lighting: a very soft high air, no pitch
        L = n(dur); t = np.arange(L) / SR; x = shaped(L, band(4000, 10000, 1)) * np.sin(np.pi * t / dur) ** 2; return norm(x), -44
    raise KeyError(kind)


ROOM_DB = -46
FX_TRIM = 4.0   # dB: lifts every effect a little for phone speakers; still more than 20 LU under the narration


def build(T):
    sp = SPANS[T]; t0, t1 = sp['t0'], sp['t1']; N = int(round((t1 - t0) * SR))
    events = json.load(open(HERE / 'data' / 'sfx' / f'{T}.json'))
    bed = np.zeros(N); fx = np.zeros(N)
    for e in events:
        kind = e['kind']; g = e.get('gain', 1.0)
        if kind == 'room':
            a, b = max(t0, e['t']), min(t1, e.get('until', t1))
            if b <= a: continue
            i, j = int((a - t0) * SR), int((b - t0) * SR)
            x = room(e['world'], j - i, a) * fade(j - i, .3 if a > t0 else 0.01, .3 if b < t1 else 0.01)
            bed[i:j] += x * db(ROOM_DB) * g; continue
        x, lvl = ev(kind, e.get('dur', .5))
        i = int((e['t'] - t0) * SR)
        if i >= N or i + len(x) <= 0: continue
        a, b = max(0, i), min(N, i + len(x)); fx[a:b] += x[a - i:b - i] * db(lvl) * g
    # narration, sliced from the locked Revision 5.1 file
    with wave.open(str(PROJ / 'hyperframes' / 'narration.wav')) as w:
        sr, ch = w.getframerate(), w.getnchannels(); assert sr == SR
        w.setpos(int(round(t0 * SR))); raw = w.readframes(N)
    nar = np.frombuffer(raw, dtype=np.int16).reshape(-1, ch).astype(np.float64) / 32768
    if len(nar) < N: nar = np.vstack([nar, np.zeros((N - len(nar), ch))])
    # effects sit a little wide, the bed wider; narration stays centred as recorded
    bed *= db(FX_TRIM); fx *= db(FX_TRIM)
    out = nar.copy()
    out[:, 0] += bed * .9 + fx * .55; out[:, 1] += bed * .9 + fx * .45
    rs = np.roll(bed, int(.011 * SR)); out[:, 1] += (rs - bed) * .25
    out = np.clip(out, -1, 1)
    dst = PROJ / 'audio'; dst.mkdir(parents=True, exist_ok=True)
    with wave.open(str(dst / f'{T}_mix.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    with wave.open(str(dst / f'{T}_fx_only.wav'), 'wb') as w:
        fxs = np.stack([bed * .9 + fx * .55, bed * .9 + fx * .45], 1); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(fxs, -1, 1) * 32767).astype(np.int16).tobytes())
    print(T, f'{N / SR:.3f}s', 'events', len(events))


if __name__ == '__main__':
    for T in sys.argv[1:]: build(T)
