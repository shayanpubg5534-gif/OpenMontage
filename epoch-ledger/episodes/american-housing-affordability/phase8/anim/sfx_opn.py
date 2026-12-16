"""Phase 8 · sound for the Treatment A+ opening (0 to 63.2 s): OPN.js (0 to 49.6 s) then BRO.js as built (49.6 to 63.2 s),
over the locked Revision 5.2 narration. The Phase 7/7B/7C synthesisers and sfx8.py are imported read-only; the kinds and
beds this opening needs are added here, every one made from noise and sine partials (no samples, no music):

  latch     the brochure's door closing: a two-part mechanical click (bolt, then the latch dropping home) over a short
            low body. At 6.05 (payment), 22.57 (5.4), 45.03 (came) and on the title (60.97), replacing the title whoosh.
  flap      one split-flap module landing: a light plastic snap, every one slightly different (seeded by its time).
  flapfirm  the last character of a value landing: the same snap with a firmer body.
  aerial73  1973 bed: open air above the trees and a far-off light aircraft.
  road82    1982 bed: a roadside in daylight, one car passing at a distance.
  board     the board's bed: still air and the faint hum of its mechanism.

The mix law is sfx7c.build's (beds at ROOM_DB x gain, effects at their level, both lifted by FX_TRIM; effects panned
.55/.45), so this opening sits with the rest of the act. Besides the mix it writes the narration, bed and effects stems
and a loudness report that keeps narration and programme apart and reports sample peak and true peak separately.

    python3 sfx_opn.py OUTDIR        (events: data/sfx/OPN.json from OPN.js's window.SFX, and data/sfx/BRO.json)
"""
import importlib.util, json, pathlib, subprocess, sys, wave
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('sfx8', HERE / 'sfx8.py'); S8 = importlib.util.module_from_spec(spec); spec.loader.exec_module(S8)
C = S8.C; S7 = C.S7
SR, db, shaped, band, pink, env_ad, norm, tone, fade = S7.SR, S7.db, S7.shaped, S7.band, S7.pink, S7.env_ad, S7.norm, S7.tone, S7.fade
F = 30; HB = 1488 / F; T1 = 1897 / F          # OPN to BRO at frame 1488 (49.6 s); the opening ends at frame 1897 (63.23 s)
TITLE_LATCH = 1829 / F                          # the title is fully on (BRO fades it in from 60.5 s)
n = lambda d: max(1, int(d * SR))


def latch(seed=31):
    L = n(.45); x = np.zeros(L)
    a = n(.03); c1 = shaped(a, band(2200, 9000), seed=seed) * env_ad(a, .0002, .0016) + .45 * tone(a, 2650, .0022)
    x[:a] += .55 * c1                                            # the bolt leaves its keeper
    o = n(.068); L2 = L - o
    c2 = shaped(L2, band(900, 5200), seed=seed + 1) * env_ad(L2, .0003, .0042) + .5 * tone(L2, 1250, .004)
    body = tone(L2, 108, .065) + .6 * tone(L2, 176, .036) + .35 * shaped(L2, band(70, 600), seed=seed + 2) * env_ad(L2, .001, .022)
    x[o:] += c2 + .95 * body                                     # the latch drops home
    return norm(x), -20


def flap(seed, firm=False):
    r = np.random.default_rng(seed); L = n(.11 if firm else .06)
    x = shaped(L, band(1800, 8500), seed=seed) * env_ad(L, .0002, r.uniform(.0011, .0019)) + .35 * tone(L, r.uniform(2300, 3300), .0028) \
        + .22 * tone(L, r.uniform(700, 980), .007)
    if firm: x = x + .7 * tone(L, r.uniform(400, 440), .02) + .45 * shaped(L, band(250, 2200), seed=seed + 1) * env_ad(L, .0004, .012)
    return norm(x), (-20 if firm else -26)


def room(world, N, t0, seed):
    t = np.arange(N) / SR + t0
    if world == 'aerial73':
        wind = shaped(N, lambda f: pink(f) * band(120, 2600, 1)(f), seed=seed) * (.78 + .22 * np.sin(2 * np.pi * .11 * t + .5))
        drone = (np.sin(2 * np.pi * 92 * t) + .5 * np.sin(2 * np.pi * 184 * t + 1) + .25 * np.sin(2 * np.pi * 276 * t + 2)) * (.55 + .45 * np.sin(2 * np.pi * .23 * t))
        base = wind + .16 * drone
    elif world == 'road82':
        base = shaped(N, lambda f: pink(f) * band(40, 2500, 1)(f), seed=seed)
        tt = np.arange(N) / SR; car = shaped(N, band(140, 1700, 1), seed=seed + 1) * np.exp(-((tt - min(1.5, tt[-1] / 2)) / .75) ** 2)
        base = base + 1.1 * car
    elif world == 'board':
        base = shaped(N, lambda f: pink(f) * band(40, 700, 1)(f), seed=seed) * .8 + .1 * np.sin(2 * np.pi * 50 * t) + .04 * np.sin(2 * np.pi * 100 * t)
    else:
        base = S7.room(world, N, t0)
    return base / (np.sqrt(np.mean(base ** 2)) + 1e-12)


def events():
    opn = json.load(open(HERE / 'data' / 'sfx' / 'OPN.json'))
    bro = json.load(open(HERE / 'data' / 'sfx' / 'BRO.json'))
    out = [e for e in opn if e['t'] < HB or e['kind'] == 'room']
    for e in bro:
        if e['kind'] == 'whoosh' and e['t'] > 60: continue        # the title whoosh: replaced by the latch
        if e['kind'] == 'room': out.append({**e, 't': max(HB, e['t']), 'until': min(T1, e.get('until', T1))}); continue
        if HB <= e['t'] < T1: out.append(e)
    out.append({'t': TITLE_LATCH, 'kind': 'latch', 'gain': 1})
    return out


def build(outdir):
    outdir = pathlib.Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    N = int(round(T1 * SR)); bed = np.zeros(N); fx = np.zeros(N); ev = events(); XF = .12
    for k, e in enumerate(ev):
        kind = e['kind']; g = e.get('gain', 1.0)
        if kind == 'room':
            a, b = max(0, e['t'] - XF / 2), min(T1, e.get('until', T1) + XF / 2)
            i, j = int(a * SR), int(b * SR)
            x = room(e['world'], j - i, a, 900 + k) * fade(j - i, XF if a > 0 else .01, XF if b < T1 else .01)
            bed[i:j] += x * db(S7.ROOM_DB) * g; continue
        if kind == 'latch': x, lvl = latch()
        elif kind in ('flap', 'flapfirm'): x, lvl = flap(int(e['t'] * 1000) + 17, kind == 'flapfirm')
        else: x, lvl = C.ev(kind, e.get('dur', .5))
        i = int(e['t'] * SR)
        if i >= N or i + len(x) <= 0: continue
        a, b = max(0, i), min(N, i + len(x)); fx[a:b] += x[a - i:b - i] * db(lvl) * g
    with wave.open(str(C.NARR)) as w:
        assert w.getframerate() == SR; ch = w.getnchannels(); raw = w.readframes(N)
    nar = np.frombuffer(raw, dtype=np.int16).reshape(-1, ch).astype(np.float64) / 32768
    if len(nar) < N: nar = np.vstack([nar, np.zeros((N - len(nar), ch))])
    bed *= db(S7.FX_TRIM); fx *= db(S7.FX_TRIM)
    stems = {'narration': nar.copy(), 'bed': np.zeros((N, 2)), 'fx': np.zeros((N, 2))}
    stems['bed'][:, 0] = bed * .9; stems['bed'][:, 1] = bed * .9 + (np.roll(bed, int(.011 * SR)) - bed) * .25
    stems['fx'][:, 0] = fx * .55; stems['fx'][:, 1] = fx * .45
    mix = np.clip(stems['narration'] + stems['bed'] + stems['fx'], -1, 1)
    def wr(name, x):
        with wave.open(str(outdir / f'{name}.wav'), 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    wr('OPN_mix', mix)
    for k, x in stems.items(): wr(f'stem_{k}', x)
    json.dump(ev, open(outdir / 'events.json', 'w'))
    rep = report(outdir, stems, mix, ev); (outdir / 'loudness.json').write_text(json.dumps(rep, indent=1)); print(json.dumps(rep, indent=1))


def ebur(path):
    import re
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-af', 'ebur128=peak=true+sample', '-f', 'null', '-'], capture_output=True, text=True).stderr
    t = r[r.rfind('Summary:'):]; g = lambda pat: float(re.search(pat, t, re.S).group(1))
    return {'integrated_LUFS': g(r'I:\s+(-?[\d.]+) LUFS'), 'LRA_LU': g(r'LRA:\s+(-?[\d.]+) LU'),
            'sample_peak_dBFS (ffmpeg)': g(r'Sample peak:\s+Peak:\s+(-?[\d.]+|-inf)'), 'true_peak_dBTP': g(r'True peak:\s+Peak:\s+(-?[\d.]+|-inf)')}


def report(outdir, stems, mix, ev):
    d = lambda x: round(20 * np.log10(max(x, 1e-12)), 2)
    out = {'programme (mix)': {**ebur(outdir / 'OPN_mix.wav'), 'sample_peak_dBFS': d(np.max(np.abs(mix)))},
           'narration stem': {**ebur(outdir / 'stem_narration.wav'), 'sample_peak_dBFS': d(np.max(np.abs(stems['narration'])))}}
    bed = stems['bed'][:, 0]; segs = {}
    for e in ev:
        if e['kind'] == 'room':
            a, b = int((e['t'] + .2) * SR), int((min(T1, e['until']) - .2) * SR)
            segs[f"{e['world']} {e['t']:.2f}-{e['until']:.2f}"] = d(np.sqrt(np.mean(bed[a:b] ** 2)))
    out['bed RMS dBFS (left channel, per segment)'] = segs
    fx = stems['fx'][:, 0]; pk = {}
    for e in ev:
        if e['kind'] in ('latch', 'flapfirm', 'stamp', 'paper', 'cut_soft'):
            a = int(e['t'] * SR); pk.setdefault(e['kind'], []).append(d(np.max(np.abs(fx[a:a + int(.5 * SR)]))))
    out['effect peaks dBFS (left channel, sample)'] = {k: [min(v), max(v)] for k, v in pk.items()}
    win = lambda a, b: d(np.max(np.abs(fx[int(a * SR):int(b * SR)])))
    out['flap cascades, peak dBFS'] = {'in 27.6-28.4': win(27.6, 28.4), 'page flip 39.2-40.95': win(39.2, 40.95), 'out 42.6-43.2': win(42.6, 43.2)}
    rms = lambda x, a, b: d(np.sqrt(np.mean(x[int(a * SR):int(b * SR)] ** 2)))
    out['cascade RMS dBFS'] = {'in': rms(fx, 27.6, 28.4), 'page flip': rms(fx, 39.2, 40.95), 'out': rms(fx, 42.6, 43.2)}
    return out


if __name__ == '__main__':
    build(sys.argv[1])
