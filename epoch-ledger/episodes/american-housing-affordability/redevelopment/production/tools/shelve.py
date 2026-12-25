#!/usr/bin/env python3
"""shelve.py LOCAL_DIR=REMOTE_DIR [...] [--every S]: back up finished render pieces as they appear.

Every S seconds (60) it takes each finished .mp4 (never a .part.mp4) that the recovery manifest does not hold yet, runs
tools/check_pop.py's scan on it, backs it up (tools/vault.py: verified on GitHub by blob SHA-1 and size, recorded with its
SHA-256) and writes one line to LOCAL_DIR/shelf.jsonl. It never removes anything: the working pieces stay until the
assembly has used them. Stops when LOCAL_DIR/STOP exists in every folder.
"""
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
MANIFEST = '/dev/shm/w/vault_manifest.json'


def entries():
    try:
        m = json.load(open(MANIFEST))
        return m.get('files', m)
    except (OSError, ValueError):
        return {}


def main():
    a, every = [], 60.0
    it = iter(sys.argv[1:])
    for v in it:
        if v == '--every':
            every = float(next(it))
        else:
            a.append(v.split('=', 1))
    import check_pop
    while True:
        last = all(os.path.exists(os.path.join(d, 'STOP')) for d, _ in a)       # read first, so a piece finished during this pass is not missed
        man = entries()
        for d, r in a:
            os.makedirs(d, exist_ok=True)
            new = [n for n in sorted(os.listdir(d)) if n.endswith('.mp4') and not n.endswith('.part.mp4') and not man.get(r + '/' + n, {}).get('verified')]
            for n in new:
                p = os.path.join(d, n)
                pops, still, cuts, k = check_pop.scan(p)
                q = subprocess.run([sys.executable, os.path.join(HERE, 'vault.py'), 'put', p, r + '/' + n, '-m', 'EP006 final 1440p: ' + n, '--meta', json.dumps({'frames': k})], capture_output=True, text=True)
                row = {'t': time.strftime('%H:%M:%S'), 'piece': n, 'frames': k, 'bytes': os.path.getsize(p), 'stray': pops, 'frozen': still, 'cuts': cuts, 'backup': 'verified' if q.returncode == 0 else 'FAILED ' + q.stderr[-300:]}
                with open(os.path.join(d, 'shelf.jsonl'), 'a') as f:
                    f.write(json.dumps(row) + '\n')
        if last:
            return
        time.sleep(every)


if __name__ == '__main__':
    main()
