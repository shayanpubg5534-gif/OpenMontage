"""Phase 7C sound for the revised tests: the Phase 7 synthesiser (../../phase7/anim/sfx.py) and the Phase 7B additions
(../../phase7b/anim/sfx7b.py), both imported read-only, with the effects the 7C instruments need. Every effect is made
from noise and sine partials: no samples, nothing licensed. Events come from each test's window.SFX
(data/sfx/T*.json); the locked Revision 5.1 narration is sliced from the Phase 7 project file. No music.

    python3 sfx7c.py T1 T4   → projects/american-housing-affordability/phase7c/audio/T*_mix.wav (48 kHz stereo)
"""
import importlib.util, json, sys, wave, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
S7 = load('sfx7', HERE.parent.parent / 'phase7' / 'anim' / 'sfx.py')
S7B = load('sfx7b', HERE.parent.parent / 'phase7b' / 'anim' / 'sfx7b.py')
SR, db, shaped, band, env_ad, norm, tone, fade = S7.SR, S7.db, S7.shaped, S7.band, S7.env_ad, S7.norm, S7.tone, S7.fade
NARR = S7B.NARR
OUT = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase7c/audio')
# 7C spans: T1 as in Phase 7; T4 extended through the completions passage (657.5 to 720 s)
SPANS = dict(S7.SPANS); SPANS['T4'] = {'f0': 19725, 'f1': 21600, 't0': 657.5, 't1': 720.0}


def ev(kind, dur):
    n = lambda d: max(1, int(d * SR))
    if kind == 'rule_click':   # a folding rule's joint snapping open: a bright spring click over a small wooden knock
        L = n(.12); x = .9 * shaped(L, band(2500, 9000), seed=21) * env_ad(L, .0003, .004) + .7 * tone(L, 3100, .006) + .6 * tone(L, 420, .02)
        return norm(x), -30
    if kind == 'whoosh':       # a camera move: a soft air swell whose band rises then falls
        L = n(dur); t = np.arange(L) / SR; x = np.zeros(L); seg = n(.2)
        for i in range(0, L, seg // 2):
            c = 250 + 900 * np.sin(np.pi * min(1, i / L)); b = shaped(seg, band(c * .6, c * 1.7, 1), seed=22 + i) * np.hanning(seg)
            x[i:i + seg] += b[:len(x[i:i + seg])]
        return norm(x * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5), -40
    if kind == 'pen':          # a drafting pen on vellum: a fine continuous scratch
        L = n(dur); t = np.arange(L) / SR; x = shaped(L, band(3000, 10000), seed=23) * (.7 + .3 * np.sin(2 * np.pi * 5 * t)) * fade(L, .03, .06)
        return norm(x), -42
    return S7B.ev(kind, dur)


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
            x = S7.room(e['world'], j - i, a) * fade(j - i, .3 if a > t0 else 0.01, .3 if b < t1 else 0.01)
            bed[i:j] += x * db(S7.ROOM_DB) * g; continue
        x, lvl = ev(kind, e.get('dur', .5))
        i = int((e['t'] - t0) * SR)
        if i >= N or i + len(x) <= 0: continue
        a, b = max(0, i), min(N, i + len(x)); fx[a:b] += x[a - i:b - i] * db(lvl) * g
    with wave.open(str(NARR)) as w:
        sr, ch = w.getframerate(), w.getnchannels(); assert sr == SR
        w.setpos(int(round(t0 * SR))); raw = w.readframes(N)
    nar = np.frombuffer(raw, dtype=np.int16).reshape(-1, ch).astype(np.float64) / 32768
    if len(nar) < N: nar = np.vstack([nar, np.zeros((N - len(nar), ch))])
    bed *= db(S7.FX_TRIM); fx *= db(S7.FX_TRIM)
    out = nar.copy(); out[:, 0] += bed * .9 + fx * .55; out[:, 1] += bed * .9 + fx * .45
    rs = np.roll(bed, int(.011 * SR)); out[:, 1] += (rs - bed) * .25
    out = np.clip(out, -1, 1); OUT.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT / f'{T}_mix.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    print(T, f'{N / SR:.3f}s', 'events', len(events))


if __name__ == '__main__':
    for T in sys.argv[1:]: build(T)
