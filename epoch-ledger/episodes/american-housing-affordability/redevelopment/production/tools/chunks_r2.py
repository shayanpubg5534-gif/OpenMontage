#!/usr/bin/env python3
"""Section A r2: which 1440p chunks the revision changed, and a check that every local chunk is a verified backup.

    chunks_r2.py plan H1.json H2.json       compare per-frame hashes of r1's code and r2's code (tools: framehash.py,
                                            480 x 270, every frame) -> qc/chunks_r2_plan.json: changed chunks and frames
    chunks_r2.py check                      every chunk in OUT/work/2560x1440: changed ones must match their verified
                                            copy in finalA/1440p_r2/chunks, unchanged ones their verified r1 copy in
                                            finalA/1440p/chunks (SHA-256), and hold 120 frames (26 for the last) of
                                            2560 x 1440 at 30 fps -> qc/chunks_r2_check.txt; exit 1 on any failure;
                                            chunks in FIX come from finalA/1440p_r2/chunks_fix instead

A chunk is changed if any of its frames is drawn differently by the r2 code. The r1 chunks were rendered from commits
63296f3 (chunks 0, 1) and 5e2fe2c (2 to 55), whose picture code is the same as f23c201's (only the stills command
differs), so f23c201 stands for r1 here.

FIX: chunks rendered again after the final frame check of the first r2 master (commit 308bfc8: no in-between frame at
the cuts 101.10 and 157.567). Their first r2 renders stay in finalA/1440p_r2/chunks; nothing is overwritten.
FIX2: chunks 38 and 39, rendered again after the frame check of the r2 review copy (the binder clips on "each", 155.70
to 156.57, no longer cross the index tabs' words). Earlier copies stay in chunks/ and chunks_fix/.
"""
import hashlib
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, 'tools'))
import section_a                                  # noqa: E402

PLAN = os.path.join(HERE, 'qc', 'chunks_r2_plan.json')
R1 = 'ep006-housing/redevelopment/finalA/1440p/chunks'
R2 = 'ep006-housing/redevelopment/finalA/1440p_r2/chunks'
R2FIX = 'ep006-housing/redevelopment/finalA/1440p_r2/chunks_fix'
FIX = {25}
R2FIX2 = 'ep006-housing/redevelopment/finalA/1440p_r2/chunks_fix2'
FIX2 = {38, 39}
NCH = (section_a.N + section_a.CHUNK - 1) // section_a.CHUNK
CH = os.path.join(section_a.OUT, 'work', '2560x1440')


def plan(h1, h2):
    a = {int(k): v for k, v in json.load(open(h1)).items()}
    b = {int(k): v for k, v in json.load(open(h2)).items()}
    assert sorted(a) == sorted(b) == list(range(NCH)), 'both hash files must cover all %d chunks' % NCH
    changed, frames = [], {}
    for c in range(NCH):
        assert len(a[c]) == len(b[c])
        diff = [c * section_a.CHUNK + i for i, (x, y) in enumerate(zip(a[c], b[c])) if x != y]
        if diff:
            changed.append(c)
            frames[c] = [diff[0], diff[-1], len(diff)]
    out = {'method': 'per-frame MD5 of the RGB frame at 480 x 270, r1 code (f23c201) against r2 code',
           'changed': changed, 'unchanged': [c for c in range(NCH) if c not in changed],
           'changed_frames': {str(c): {'first': f[0], 'last': f[1], 'count': f[2], 'times_s': [round(f[0] / 30, 2), round(f[1] / 30, 2)]}
                              for c, f in frames.items()}}
    json.dump(out, open(PLAN, 'w'), indent=1)
    print('changed %d chunks: %s' % (len(changed), changed))
    print('unchanged %d chunks: %s' % (len(out['unchanged']), out['unchanged']))


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 22), b''):
            h.update(blk)
    return h.hexdigest()


def frames(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height,r_frame_rate,nb_read_packets', '-of', 'json', p], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)['streams'][0]
    return int(s['nb_read_packets']), s['width'], s['height'], s['r_frame_rate']


def check():
    import vault
    man = vault.manifest()['files']
    changed = set(json.load(open(PLAN))['changed'])
    lines, bad = [], 0
    for c in range(NCH):
        a = c * section_a.CHUNK
        name = 'chunk_%04d.mp4' % a
        tag = 'r2 fix 2' if c in FIX2 else 'r2 fix' if c in FIX else 'r2' if c in changed else 'r1'
        rel = '%s/%s' % (R2FIX2 if c in FIX2 else R2FIX if c in FIX else R2 if c in changed else R1, name)
        p = os.path.join(CH, name)
        ent = man.get(rel, {})
        want = (min(section_a.CHUNK, section_a.N - a), 2560, 1440, '30/1')
        if not os.path.exists(p):
            ok, note = False, 'missing locally'
        elif not ent.get('verified'):
            ok, note = False, 'no verified backup at ' + rel
        else:
            h = sha256(p)
            got = frames(p)
            ok = h == ent['sha256'] and got == want
            note = '%s %s  sha256 %s  %s' % (tag, 'match' if h == ent['sha256'] else 'MISMATCH', h[:16],
                                             '%d frames %dx%d %s' % got)
        bad += not ok
        lines.append('chunk %02d %-15s %s  %s' % (c, name, 'ok ' if ok else 'BAD', note))
    lines.append('%d of %d chunks verified (%d r2, of them %d rendered again after the final checks; %d r1)'
                 % (NCH - bad, NCH, len(changed), len(FIX | FIX2), NCH - len(changed)))
    txt = '\n'.join(lines) + '\n'
    open(os.path.join(HERE, 'qc', 'chunks_r2_check.txt'), 'w').write(txt)
    print(txt)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    if sys.argv[1:2] == ['plan']:
        plan(sys.argv[2], sys.argv[3])
    elif sys.argv[1:2] == ['check']:
        check()
    else:
        raise SystemExit(__doc__)
