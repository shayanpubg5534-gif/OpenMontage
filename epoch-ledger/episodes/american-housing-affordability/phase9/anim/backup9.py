#!/usr/bin/env python3
"""Act 2 (Phase 9) backup to the private renders repository, following the Act 1 R2 layout
(ep006-housing/phase8/ACT1_r2/). Copies, never moves: the project files stay where they are.

  ep006-housing/phase9_act2/ACT2/
    ACT2_review.mp4.partNN, ACT2_review_1080p.mp4.partNN   split at 95 MB (split -b 95M -d -a 2)
    ACT2_mix.wav (split if over 95 MB), list.txt, plan.json
    REASSEMBLED.sha256   the SHA-256 of each whole file, checked by joining its parts again after the split
    SHA256SUMS           every file in the folder (parts included), relative paths
    qc/                  the QC outputs (checks.json, motion.json, cuts.json, shots.json, sheets, loudness.txt)
    *.md                 the act's reports, as committed in the code repository

The media (review files and mix) go straight into the renders repository's object store and index, part by part, with
skip-worktree set: the sparse checkout excludes media, and writing them to the working tree first would hold a second
2.4 GB copy on a disk with about 9 GB free. Each file is then read back from the object store and its SHA-256 checked
against the source. The small files (lists, QC, reports, checksums) are written to the working tree and staged by name.

    python3 backup9.py            then, in the renders repo: git commit, git push, and python3 backup9.py --verify
"""
import hashlib, pathlib, shutil, subprocess, sys

P = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase9')
EP = pathlib.Path(__file__).resolve().parent.parent
DST = pathlib.Path('/home/user/openmontage-renders/ep006-housing/phase9_act2/ACT2')
SPLIT = 95 * 1024 * 1024


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()


RR = pathlib.Path('/home/user/openmontage-renders'); REL = 'ep006-housing/phase9_act2/ACT2'


def git(*a, inp=None):
    return subprocess.run(['git', '-C', str(RR), *a], check=True, capture_output=True, input=inp).stdout


def put_direct(src):
    """Stage src (split at 95 MB, as split -b 95M -d -a 2 names the parts) from the object store; no working-tree copy.
    Returns (name, sha256 of the whole file, [(part name, blob id, part sha256)])."""
    whole, size = sha(src), src.stat().st_size
    names = [src.name] if size <= SPLIT else [f'{src.name}.part{i:02d}' for i in range(-(-size // SPLIT))]
    rows = []
    with open(src, 'rb') as f:
        for nm in names:
            data = f.read(SPLIT)
            oid = git('hash-object', '-w', '--stdin', inp=data).decode().strip()
            rows.append((nm, oid, hashlib.sha256(data).hexdigest()))
        assert f.read(1) == b''
    for nm, oid, _ in rows:
        git('update-index', '--add', '--cacheinfo', f'100644,{oid},{REL}/{nm}')
        git('update-index', '--skip-worktree', f'{REL}/{nm}')
    h = hashlib.sha256()
    for _, oid, _ in rows: h.update(git('cat-file', 'blob', oid))
    assert h.hexdigest() == whole, src
    return src.name, whole, rows


def verify(rev='HEAD'):
    """Rejoin every split file from the commit's blobs and check it against REASSEMBLED.sha256 and SHA256SUMS."""
    want = dict(l.split('  ')[::-1] for l in git('show', f'{rev}:{REL}/REASSEMBLED.sha256').decode().splitlines())
    sums = dict(l.split('  ')[::-1] for l in git('show', f'{rev}:{REL}/SHA256SUMS').decode().splitlines())
    tree = {l.split('\t')[1][len(REL) + 1:]: l.split()[2] for l in git('ls-tree', '-r', rev, REL + '/').decode().splitlines()}
    for name, h in want.items():
        parts = sorted(n for n in tree if n == name or (n.startswith(name + '.part') and n[len(name) + 5:].isdigit()))
        w = hashlib.sha256()
        for n in parts:
            b = git('cat-file', 'blob', tree[n]); w.update(b); assert hashlib.sha256(b).hexdigest() == sums[n], n
        assert w.hexdigest() == h, name; print(f'  {name}: {len(parts)} part(s) rejoined from {rev}, sha256 ok')
    missing = [n for n in sums if n not in tree]; assert not missing, missing
    for n in sums:
        if n not in want and not any(n.startswith(k + '.part') for k in want):
            assert hashlib.sha256(git('cat-file', 'blob', tree[n])).hexdigest() == sums[n], n
    print(f'verified {len(sums)} checksummed files in {rev}')


def main():
    if '--verify' in sys.argv: verify(sys.argv[-1] if sys.argv[-1] != '--verify' else 'HEAD'); return
    DST.mkdir(parents=True, exist_ok=True)
    R = P / 'renders' / 'ACT2'
    files = [R / 'ACT2_review.mp4', R / 'ACT2_review_1080p.mp4', P / 'audio' / 'ACT2_mix.wav']
    for f in files: assert f.is_file(), f
    re = [put_direct(f) for f in files]
    (DST / 'REASSEMBLED.sha256').write_text(''.join(f'{h}  {n}\n' for n, h, _ in re))
    for n in ('list.txt', 'plan.json'): shutil.copy2(R / n, DST / n)
    q = P / 'qc' / 'ACT2'
    if q.is_dir(): shutil.copytree(q, DST / 'qc', dirs_exist_ok=True)
    for n in ('ACT2_REFINEMENTS.md', 'REVIEW_ACT2.md', 'MOTION_AUDIT_ACT2.md'):
        if (EP / n).is_file(): shutil.copy2(EP / n, DST / n)
    small = sorted(p for p in DST.rglob('*') if p.is_file() and p.name != 'SHA256SUMS')
    rows = [(str(p.relative_to(DST)), sha(p)) for p in small] + [(nm, h) for _, _, parts in re for nm, _, h in parts]
    (DST / 'SHA256SUMS').write_text(''.join(f'{h}  {n}\n' for n, h in sorted(rows)))
    git('add', '--', *[str(p) for p in small + [DST / 'SHA256SUMS']])
    print('staged', len(rows) + 1, 'files in', DST)
    for n, h, parts in re: print(f'  {n}: {len(parts)} part(s), sha256 {h}')


if __name__ == '__main__':
    main()
