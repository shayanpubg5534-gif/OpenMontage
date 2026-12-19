#!/usr/bin/env python3
"""Phase 8 motion and mobile QC for an act: the Phase 7 audit (../../phase7/anim/qc.py, imported read-only) run against
the Phase 8 shot plan (../plan/pacing_map.json) inside the act's span, with the module joins added as cuts. Word times
come from the locked Revision 5.1 timing.

    python3 qc8.py ACT1 MP4 [--strips DIR] [--mobile DIR]
"""
import argparse, importlib.util, json
from pathlib import Path
HERE = Path(__file__).resolve().parent; P7 = HERE.parent.parent / 'phase7' / 'anim'
def load(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
Q = load('qc7', P7 / 'qc.py'); S8 = load('sfx8', HERE / 'sfx8.py')


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('act'); ap.add_argument('mp4'); ap.add_argument('--strips', type=Path); ap.add_argument('--mobile', type=Path)
    A = ap.parse_args(); segs = S8.ACTS[A.act]; t0, t1 = segs[0][1] / 30, segs[-1][2] / 30
    M = json.loads((HERE.parent / 'plan' / 'pacing_map.json').read_text())
    TM = json.loads((P7 / 'data' / 'timing.json').read_text())
    words = [{'word': x[2], 'start': round(x[0] - t0, 3), 'end': round(x[1] - t0, 3)} for k in sorted(TM) for x in TM[k]['w'] if t0 <= x[0] < t1]
    shots = [{**x, 't1': min(x['t1'], t1)} for x in M['shots'] if x['t0'] < t1]
    for m, f0, f1 in segs[1:]:   # the module joins are cuts too
        c = f0 / 30
        for i, s in enumerate(shots):
            if s['t0'] < c < s['t1'] - .05: shots[i:i + 1] = [{**s, 't1': c}, {**s, 'id': s['id'] + '+', 't0': c}]; break
    r = Q.audit(A.mp4, shots, words); r['act'] = A.act
    print(json.dumps(r, indent=1))
    if A.strips: Q.strips(A.mp4, shots, A.strips)
    if A.mobile:
        ts = [x['t0'] + min(1.2, (x['t1'] - x['t0']) / 2) for x in M['text'] if x.get('role') == 'key' and x['t0'] < t1 - .5]
        Q.mobile(A.mp4, ts, A.mobile, A.act)


if __name__ == '__main__':
    main()
