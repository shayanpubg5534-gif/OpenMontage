"""Act 2 (Phase 9) sound: the Phase 7C synthesiser (../../phase7c/anim/sfx7c.py, imported read-only) over the locked
Revision 5.2 narration, exactly as phase8/anim/sfx8.py builds Act 1 (sfx8.py stays unchanged). Each module contributes
the events of its own window.SFX (data/sfx/<module>.json, dumped with `SFX=... node snap.mjs MODULE t dir`) that fall in
its segment of the act; an event within half a frame before a segment's first frame belongs to that segment (the modules
time cuts to the narration's seconds, the segments to whole frames). Room beds are clipped to their segment, so every cut
changes the room; sfx7c's mix law (beds 0.30 s fades at internal boundaries, narration + bed + effects, FX_TRIM) is
unchanged. Effects are made from noise and sine partials: no samples, no music.

    python3 sfx9.py ACT2   → projects/american-housing-affordability/phase9/audio/ACT2_mix.wav (48 kHz stereo,
                             9,895 frames × 1600 samples) and data/sfx/ACT2.json (the act's event list)
"""
import importlib.util, json, sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('sfx7c', HERE.parent.parent / 'phase7c' / 'anim' / 'sfx7c.py')
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
C.NARR = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase7/hyperframes_r52/narration.wav')
F = 30
ACTS = {'ACT2': [('REL', 6617, 8239), ('MONTH', 8239, 9863), ('REC', 9863, 10212), ('WALK', 10212, 14148), ('FIELD', 14148, 16512)]}
OUT = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase9/audio')


def events(act):
    out = []
    for m, f0, f1 in ACTS[act]:
        a, b = f0 / F, f1 / F; tol = .5 / F
        for e in json.load(open(HERE / 'data' / 'sfx' / f'{m}.json')):
            if e['kind'] == 'room':
                s, u = max(a, e['t']), min(b, e.get('until', b))
                if u > s: out.append({**e, 't': s, 'until': u})
            elif a - tol <= e['t'] < b - tol: out.append({**e, 't': max(a, e['t'])})
    return out


if __name__ == '__main__':
    for act in sys.argv[1:]:
        segs = ACTS[act]; f0, f1 = segs[0][1], segs[-1][2]
        (HERE / 'data' / 'sfx' / f'{act}.json').write_text(json.dumps(events(act)))
        C.SPANS[act] = {'f0': f0, 'f1': f1, 't0': f0 / F, 't1': f1 / F}
        C.HERE = HERE; C.OUT = OUT
        C.build(act)
