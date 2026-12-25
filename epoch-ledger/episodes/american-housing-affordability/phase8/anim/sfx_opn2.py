"""Phase 8 · sound for the Treatment A+ opening, R2 (0 to 63.2 s): OPN2.js (0 to 49.6 s for sound) then BRO.js as built
(49.6 to 63.2 s), over the locked Revision 5.2 narration. sfx_opn.py (R1) is imported read-only and unchanged: the same
kinds, beds and mix law, with OPN2.js's event list (data/sfx/OPN2.json from its window.SFX) in place of OPN.json. R2 adds
three soft cuts (cut_soft, gain .35) on the held Springville compositions at 9.85, 12.39 and 16.09 s.

    python3 sfx_opn2.py OUTDIR
"""
import importlib.util, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('sfx_opn', HERE / 'sfx_opn.py'); O = importlib.util.module_from_spec(spec); spec.loader.exec_module(O)


def events():
    opn = json.load(open(HERE / 'data' / 'sfx' / 'OPN2.json'))
    bro = json.load(open(HERE / 'data' / 'sfx' / 'BRO.json'))
    out = [e for e in opn if e['t'] < O.HB or e['kind'] == 'room']
    for e in bro:
        if e['kind'] == 'whoosh' and e['t'] > 60: continue        # the title whoosh: replaced by the latch
        if e['kind'] == 'room': out.append({**e, 't': max(O.HB, e['t']), 'until': min(O.T1, e.get('until', O.T1))}); continue
        if O.HB <= e['t'] < O.T1: out.append(e)
    out.append({'t': O.TITLE_LATCH, 'kind': 'latch', 'gain': 1})
    return out


O.events = events

if __name__ == '__main__':
    O.build(sys.argv[1])
