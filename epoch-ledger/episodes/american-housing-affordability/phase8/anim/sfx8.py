"""Phase 8 act-level sound: the Phase 7C synthesiser (../../phase7c/anim/sfx7c.py, imported read-only) over the
Revision 5.2 narration (Revision 5.1 with the one authorized c5_03.2 correction; identical to 5.1 before 687.5 s, see
../narration_r52/CHANGE.md). Each module contributes the events of its own window.SFX (data/sfx/<module>.json) that fall in
its segment of the act; T7 contributes the Phase 7B events (../../phase7b/anim/data/sfx/T7.json) inside its kept span.
Room beds are clipped to their segment so every cut changes the room. No samples, no music.

    python3 sfx8.py ACT1   → projects/american-housing-affordability/phase8/audio/ACT1_mix.wav (48 kHz stereo)
"""
import importlib.util, json, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('sfx7c', HERE.parent.parent / 'phase7c' / 'anim' / 'sfx7c.py')
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
C.NARR = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase7/hyperframes_r52/narration.wav')
F = 30
ACTS = {'ACT1': [('KD', 0, 1488), ('BRO', 1488, 1897), ('WIN', 1897, 3472), ('LAY', 3472, 5113), ('T7', 5113, 5962), ('KD', 5962, 6617)]}
SRC = {'T7': HERE.parent.parent / 'phase7b' / 'anim' / 'data' / 'sfx' / 'T7.json'}


def events(act):
    out = []
    for m, f0, f1 in ACTS[act]:
        a, b = f0 / F, f1 / F
        for e in json.load(open(SRC.get(m, HERE / 'data' / 'sfx' / f'{m}.json'))):
            if e['kind'] == 'room':
                s, u = max(a, e['t']), min(b, e.get('until', b))
                if u > s: out.append({**e, 't': s, 'until': u})
            elif a <= e['t'] < b: out.append(e)
    return out


if __name__ == '__main__':
    for act in sys.argv[1:]:
        segs = ACTS[act]; f0, f1 = segs[0][1], segs[-1][2]
        (HERE / 'data' / 'sfx' / f'{act}.json').write_text(json.dumps(events(act)))
        C.SPANS[act] = {'f0': f0, 'f1': f1, 't0': f0 / F, 't1': f1 / F}
        C.HERE = HERE; C.OUT = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase8/audio')
        C.build(act)
