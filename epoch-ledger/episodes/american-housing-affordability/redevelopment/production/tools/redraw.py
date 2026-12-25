#!/usr/bin/env python3
"""Redraw only what a change touches: from the shot comparison to the finished native pieces.

    redraw.py list OLD.json NEW.json [--also F0-F1,...] [--key dec25] [--write]
        the pieces that hold a frame which differs (tools/changed.py) or a frame named in --also (caption pages that
        changed: only street pieces carry their captions, so Section A and Chapter 2 pieces are not redrawn for these);
        --write records them in tools/redrawn.json under KEY, where tools/assemble_final.py reads them
    redraw.py run OUTDIR [--key dec25] [--jobs 4] [--first NAME,...]
        draws them at 2560 x 1440, JOBS at a time; finished pieces are kept, so it can be stopped and started again,
        and a second runner can join it.
        Folders: OUTDIR/section_a, OUTDIR/section_b (each /work/2560x1440), OUTDIR/street
"""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

PROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PROD, 'street'))
import render as R                                                                                          # noqa: E402

BOOK = os.path.join(PROD, 'tools', 'redrawn.json')
A_N, A_C, B0, B_N, B_C, PIECE = 6626, 120, 6626, 11618, 120, 210


def pieces():
    """(kind, name, first frame, last frame) of the whole film."""
    out = [('a', c, c * A_C, min(A_N, (c + 1) * A_C) - 1) for c in range(-(-A_N // A_C))]
    out += [('b', c, B0 + c * B_C, min(B_N, B0 + (c + 1) * B_C) - 1) for c in range(-(-(B_N - B0) // B_C))]
    for name, _, f0, f1 in R.PARTS:
        n = f1 - f0 + 1
        k = max(1, round(n / PIECE))
        for i in range(k):
            x, y = R.split(n, i, k)
            out.append(('s', '%s_%02d_%02d.mp4' % (name, i, k), f0 + x, f0 + y - 1))
    return out


def opt(a, k, d=None):
    return a[a.index(k) + 1] if k in a else d


def claim(dst):
    """One runner per piece, so more runners can join while others work. A claim whose process is gone does not count."""
    c = dst + '.claim'
    os.makedirs(os.path.dirname(c), exist_ok=True)
    try:
        who = open(c).read().strip()
        if not os.path.exists('/proc/' + who) or who == os.environ.get('CLAIM_OWNER'):       # CLAIM_OWNER: a queue holding pieces for its own runner
            os.remove(c)
    except OSError:
        pass
    try:
        with os.fdopen(os.open(c, os.O_CREAT | os.O_EXCL | os.O_WRONLY), 'w') as f:
            f.write(str(os.getpid()))
        return True
    except FileExistsError:
        return False


def cmd_list(a):
    old, new = ({int(k): v for k, v in json.load(open(p)).items()} for p in a[:2])
    ks = sorted(set(old) & set(new))
    bad = [old[k] != new[k] for k in ks]
    # between two compared frames that are the same nothing is assumed to have changed; beside one that differs, everything is
    span = [(ks[i - 1] + 1 if i else 0, ks[i + 1] - 1 if i + 1 < len(ks) else 10 ** 9) for i, b in enumerate(bad) if b]
    also = [tuple(int(v) for v in s.split('-')) for s in opt(a, '--also', '').split(',') if s]
    got = {'a': [], 'b': [], 's': []}
    total = 0
    for kind, name, x, y in pieces():
        if any(p <= y and q >= x for p, q in span) or (kind == 's' and any(p <= y and q >= x for p, q in also)):
            got[kind].append(name)
            total += y - x + 1
    print(sum(bad), 'of', len(ks), 'compared frames differ;', total, 'frames to draw')
    print(json.dumps(got))
    if '--write' in a:
        d = json.load(open(BOOK))
        d[opt(a, '--key', 'dec25')] = got
        json.dump(d, open(BOOK, 'w'), indent=1)


def cmd_run(a):
    out = os.path.abspath(a[0])
    want = json.load(open(BOOK))[opt(a, '--key', 'dec25')]
    first = opt(a, '--first', '').split(',')
    todo = [(k, n, y - x + 1) for k, n, x, y in pieces() if n in want[k]]
    todo.sort(key=lambda j: next((i for i, f in enumerate(first) if f and (str(j[1]).startswith(f) or f == j[0])), len(first)))
    env = dict(os.environ, SECTION_A_OUT=os.path.join(out, 'section_a'), SECTION_B_OUT=os.path.join(out, 'section_b'))
    os.makedirs(os.path.join(out, 'street'), exist_ok=True)

    def one(j):
        kind, name, n = j
        base = 0 if kind == 'a' else B0
        folder = os.path.join(out, 'street') if kind == 's' else os.path.join(out, 'section_' + kind, 'work', '2560x1440')
        dst = os.path.join(folder, name if kind == 's' else '')
        if kind == 's':
            part = name.split('_')
            cmd = {p[0]: p[1] for p in R.PARTS}[part[0]]
            tmp = dst[:-4] + '.part.mp4'
            go = [sys.executable, os.path.join(PROD, 'street', cmd[0])] + cmd[1:] + ['chunk', str(int(part[1])), str(int(part[2][:2])), tmp, '2560', '1440']
        else:
            dst += 'chunk_%04d.mp4' % (name * (A_C if kind == 'a' else B_C))
            go = [sys.executable, os.path.join(PROD, 'section_%s.py' % kind), 'chunks', '2560', '1440', '--only', str(name)] + (['--jobs', '1'] if kind == 'a' else [])
        label = '%s %s' % (kind, name)
        if os.path.exists(dst) or os.path.exists(dst + '.vaulted'):
            print('kept', label, flush=True)
            return True
        if not claim(dst):
            print('another runner has', label, flush=True)
            return True
        t = time.time()
        r = subprocess.run(go, capture_output=True, text=True, env=env, cwd=PROD)
        if kind == 's' and r.returncode == 0 and R.frames(tmp) == n:
            os.replace(tmp, dst)
        k = R.frames(dst) if os.path.exists(dst) else 0
        good = r.returncode == 0 and k == n
        os.remove(dst + '.claim')
        print(time.strftime('%H:%M:%S'), label, '%d frames' % k, '%.0f s' % (time.time() - t), '' if good else 'FAILED ' + (r.stderr + r.stdout)[-500:], flush=True)
        return good

    with ThreadPoolExecutor(int(opt(a, '--jobs', '4'))) as ex:
        res = list(ex.map(one, todo))
    print('DONE', sum(res), 'of', len(todo), flush=True)
    return 0 if all(res) else 1


if __name__ == '__main__':
    sys.exit({'list': cmd_list, 'run': cmd_run}[sys.argv[1]](sys.argv[2:]))
