"""Phase 8 · Act 1 r2 sound (Task #98). The revised act is Opening A+ R2 (OPN2.js to frame 1508, then BRO.js to 1897),
sequence D as WIN2.js (1897-3472), sequence E as LAY2.js (3472-5113), then T7 and KD exactly as in ACT1 (5113-6617).
sfx8.py, sfx_opn.py and sfx_opn2.py are imported read-only and stay unchanged, so ACT1_mix.wav and the R2 opening mix
can still be rebuilt as they were.

  0 to 63.23 s    sfx_opn2's build: the R2 opening's events (data/sfx/OPN2.json, BRO.json), beds and mix law. In the act
                  its last room bed fades out over the final 0.30 s into the cut to D, the act's law at every internal
                  cut (sfx7c.build); every sample before that fade is the opening build's own.
  63.23-170.43 s  sfx7c.build over the whole act's span (t0 = 0, t1 = 220.57 s, as sfx8.py builds ACT1) with the events
                  of WIN2 and LAY2 in their segments (sfx8's events() law: room beds clipped to their segment), so both
                  ends of D and E get the act's 0.30 s internal-cut fades. Only its samples in 63.23-170.43 s are kept.
  170.43 s to end T7 and the KD return are taken from ACT1_mix.wav itself, sample for sample (read-only). Rebuilding
                  them would not reproduce them: the synthesiser draws its unseeded noise from one generator in call
                  order, so a different event list before them changes every later noise realisation.
  joined at samples 3,035,200 and 8,180,800 (frames 1897 and 5113, 1600 samples a frame). No normalization, no samples,
  no music. Neither join carries an effect across it (none within 3 s of either cut).

    python3 sfx8r2.py [WORKDIR]   -> projects/american-housing-affordability/phase8/audio/ACT1_r2_mix.wav
                                     (D and E's events: data/sfx/ACT1_r2.json; the opening's stems and report: WORKDIR)
"""
import importlib.util, json, pathlib, sys, wave
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent


def load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


S8 = load('sfx8', HERE / 'sfx8.py'); C = S8.C; S7 = C.S7
O2 = load('sfx_opn2', HERE / 'sfx_opn2.py'); O = O2.O          # O.events is sfx_opn2's (set when it is imported)
F, SR = 30, S7.SR
SEGS = [('OPN2', 0, 1508), ('BRO', 1508, 1897), ('WIN2', 1897, 3472), ('LAY2', 3472, 5113), ('T7', 5113, 5962), ('KD', 5962, 6617)]
CUT = 1897 * SR // F                                             # 3,035,200: the opening's last sample + 1
CUT2 = 5113 * SR // F                                            # 8,180,800: LAY2 to T7
END = 6617
AUD = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase8/audio')


def tail_events():
    out = []
    for m, f0, f1 in SEGS[2:4]:
        a, b = f0 / F, f1 / F
        for e in json.load(open(S8.SRC.get(m, HERE / 'data' / 'sfx' / f'{m}.json'))):
            if e['kind'] == 'room':
                s, u = max(a, e['t']), min(b, e.get('until', b))
                if u > s: out.append({**e, 't': s, 'until': u})
            elif a <= e['t'] < b: out.append(e)
    return out


def rd(path):
    with wave.open(str(path)) as w:
        assert w.getframerate() == SR and w.getnchannels() == 2 and w.getsampwidth() == 2
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, 2).astype(np.int32)


def main(work):
    work = pathlib.Path(work); work.mkdir(parents=True, exist_ok=True)
    # the opening, as built for R2 (mix, stems, events, loudness report in work/opening)
    O.build(work / 'opening')
    mix, bed = rd(work / 'opening' / 'OPN_mix.wav'), rd(work / 'opening' / 'stem_bed.wav')
    assert len(mix) == CUT, len(mix)
    n3 = int(.3 * SR); g = np.linspace(1, 0, n3) ** 2                # S7.fade's out-ramp, as sfx7c uses at internal cuts
    op = mix.copy(); op[-n3:] -= np.round(bed[-n3:] * (1 - g)[:, None]).astype(np.int32)
    # D and E, built over the whole act's span as sfx8 builds ACT1
    T = 'ACT1_r2'; (HERE / 'data' / 'sfx' / f'{T}.json').write_text(json.dumps(tail_events()))
    C.SPANS[T] = {'f0': 0, 'f1': END, 't0': 0, 't1': END / F}; C.HERE = HERE; C.OUT = work; C.build(T)
    de = rd(work / f'{T}_mix.wav'); assert len(de) == END * SR // F, len(de)
    # T7 and the KD return: ACT1's own samples
    act1 = rd(AUD / 'ACT1_mix.wav'); assert len(act1) == END * SR // F, len(act1)
    out = np.clip(np.vstack([op, de[CUT:CUT2], act1[CUT2:]]), -32768, 32767).astype(np.int16)
    AUD.mkdir(parents=True, exist_ok=True)
    with wave.open(str(AUD / f'{T}_mix.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes())
    print(AUD / f'{T}_mix.wav', f'{len(out) / SR:.3f} s', len(out), 'samples')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else AUD / 'ACT1_r2_work')
