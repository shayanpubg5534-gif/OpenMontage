#!/usr/bin/env python3
"""Hash every frame of Section A as drawn by one code tree, to find which chunks two code versions draw differently.

    framehash.py PROD_DIR W H OUT.json [--jobs J] [--only a,b,...]

PROD_DIR is a production/ folder (section_a.py inside). Writes {chunk: [md5 of each frame's RGB bytes]}.
Nothing is encoded or written besides OUT.json.
"""
import hashlib
import json
import os
import sys
import time

args = sys.argv[1:]
jobs, only = 1, None
if '--jobs' in args:
    i = args.index('--jobs'); jobs = int(args[i + 1]); del args[i:i + 2]
if '--only' in args:
    i = args.index('--only'); only = [int(x) for x in args[i + 1].split(',')]; del args[i:i + 2]
PROD, W, H, OUTJ = os.path.abspath(args[0]), int(args[1]), int(args[2]), os.path.abspath(args[3])
sys.path.insert(0, PROD)
os.chdir(PROD)
import section_a  # noqa: E402

_F = None


def work(c):
    global _F
    if _F is None:
        _F = section_a.Film(W, H)
    a, b = c * section_a.CHUNK, min(section_a.N, (c + 1) * section_a.CHUNK) - 1
    t0 = time.time()
    hs = [hashlib.md5(_F.frame(f).tobytes()).hexdigest() for f in range(a, b + 1)]
    print('chunk %02d  %.0f s' % (c, time.time() - t0), flush=True)
    return c, hs


if __name__ == '__main__':
    todo = only if only is not None else list(range((section_a.N + section_a.CHUNK - 1) // section_a.CHUNK))
    res = {}
    if os.path.exists(OUTJ):
        res = {int(k): v for k, v in json.load(open(OUTJ)).items()}
    todo = [c for c in todo if c not in res]
    import multiprocessing as mp
    with mp.get_context('fork').Pool(jobs) as pool:
        for c, hs in pool.imap_unordered(work, todo):
            res[c] = hs
            json.dump({str(k): res[k] for k in sorted(res)}, open(OUTJ + '.tmp', 'w'))
            os.replace(OUTJ + '.tmp', OUTJ)
    print('done', len(res), 'chunks')
