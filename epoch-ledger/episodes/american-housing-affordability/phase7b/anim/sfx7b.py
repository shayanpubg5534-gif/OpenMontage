"""Phase 7B sound for the hybrid tests: the Phase 7 synthesiser (../../phase7/anim/sfx.py, imported read-only: every
effect made from noise and sine partials, no samples, nothing licensed) with two added effects for the archival
material: a rubber stamp on a time card and a highlighter on paper. Events come from each test's window.SFX
(data/sfx/T*.json); the locked Revision 5.1 narration is sliced from the Phase 7 project file. No music.

    python3 sfx7b.py T1 T4 T7   → projects/american-housing-affordability/phase7b/audio/T*_mix.wav (48 kHz stereo)
"""
import importlib.util, json, sys, wave, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
P7 = HERE.parent.parent / 'phase7' / 'anim'
spec = importlib.util.spec_from_file_location('sfx7', P7 / 'sfx.py'); S7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(S7)
SR, db, shaped, band, env_ad, norm, tone, fade = S7.SR, S7.db, S7.shaped, S7.band, S7.env_ad, S7.norm, S7.tone, S7.fade
NARR = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase7/hyperframes/narration.wav')
OUT = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase7b/audio')


def ev(kind, dur):
    n = lambda d: max(1, int(d * SR))
    if kind == 'stamp':      # a rubber stamp on card stock: a dull knock with a short papery body
        L = n(.35); x = tone(L, 140, .05) + .6 * tone(L, 210, .03) + .8 * shaped(L, band(200, 2500), seed=11) * env_ad(L, .001, .025)
        return norm(x), -27
    if kind == 'marker':     # a felt highlighter drawn across a printed line
        L = n(dur); t = np.arange(L) / SR; x = shaped(L, band(1500, 7000), seed=12) * (.6 + .4 * np.sin(2 * np.pi * 6 * t)) * fade(L, .04, .08)
        return norm(x), -38
    return S7.ev(kind, dur)


def build(T):
    sp = S7.SPANS[T]; t0, t1 = sp['t0'], sp['t1']; N = int(round((t1 - t0) * SR))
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
