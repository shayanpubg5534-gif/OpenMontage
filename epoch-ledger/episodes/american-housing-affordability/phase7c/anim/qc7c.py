#!/usr/bin/env python3
"""Phase 7C motion and mobile QC: the Phase 7 audit (../../phase7/anim/qc.py, imported read-only: dead time, pop-ins,
contact strips, phone-size key frames) run against the 7C shot maps in data/pacing/T*_map.json. Word times are taken
from the locked Revision 5.1 timing (../../phase7/anim/data/timing.json) for each test's span.

    python3 qc7c.py T1 MP4 [--strips DIR] [--mobile DIR]
"""
import argparse, importlib.util, json
from pathlib import Path

HERE = Path(__file__).resolve().parent; P7 = HERE.parent.parent / 'phase7' / 'anim'
spec = importlib.util.spec_from_file_location('qc7', P7 / 'qc.py'); Q = importlib.util.module_from_spec(spec); spec.loader.exec_module(Q)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('test'); ap.add_argument('mp4')
    ap.add_argument('--strips', type=Path); ap.add_argument('--mobile', type=Path); ap.add_argument('--times', default='')
    A = ap.parse_args()
    M = json.loads((HERE / 'data' / 'pacing' / f'{A.test}_map.json').read_text())
    TM = json.loads((P7 / 'data' / 'timing.json').read_text()); t0, t1 = M['t0'], M['t1']
    words = [{'word': x[2], 'start': round(x[0] - t0, 3), 'end': round(x[1] - t0, 3)} for k in sorted(TM) for x in TM[k]['w'] if t0 <= x[0] < t1]
    # the maps hold narration time; the clip starts at 0, so shift shots and texts to clip time (T1 starts at 0 already)
    M['shots'] = [{**x, 't0': round(x['t0'] - t0, 3), 't1': round(x['t1'] - t0, 3)} for x in M['shots']]
    M['text'] = [{**x, 't0': round(x['t0'] - t0, 3), 't1': round(x['t1'] - t0, 3)} for x in M['text']]
    r = Q.audit(A.mp4, M['shots'], words); r['test'] = A.test; r['map'] = '7C'
    print(json.dumps(r, indent=1))
    if A.strips: Q.strips(A.mp4, M['shots'], A.strips)
    if A.mobile:
        ts = [float(x) for x in A.times.split(',')] if A.times else [x['t0'] + min(1.2, (x['t1'] - x['t0']) / 2) for x in M['text'] if x['role'] == 'key']
        Q.mobile(A.mp4, ts, A.mobile, A.test)


if __name__ == '__main__':
    main()
