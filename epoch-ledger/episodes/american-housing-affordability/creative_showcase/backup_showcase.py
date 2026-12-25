#!/usr/bin/env python3
"""Backs up the creative showcase deliverables to the private renders repository, in the way the creative challenge
backup does (creative_challenge/backup_cc.py): copies, never moves.

  ep006-housing/creative_showcase/
    two_walls_showcase_1080p.mp4          the film with sound, viewing copy
    two_walls_showcase_1080p_master.mp4   the same film at the render's own quality (split, being over 95 MB)
    mix.wav, effects.wav                  the soundtrack as mixed, and the synthesized effects alone (24-bit, 48 kHz)
    key_frames.jpg, every_second.jpg, phone_412px.png, strip_*.jpg, qc.json, cues.json
    README.md, SHOWCASE.md, ASSETS.md     as committed in the code repository
    redundant_scratch_deleted.tsv         the approved deletion of 200 redundant scratch files: path, bytes, SHA-256,
                                          Git blob id and the backup path each was checked against
    work_intermediates_deleted.tsv        the approved deletion of the seven superseded render intermediates
                                          (first pass, the two halves of the final assembly, the soundtrack as it
                                          was before the twilight fix): bytes, SHA-256, path
    REASSEMBLED.sha256                    the SHA-256 of each whole media file
    SHA256SUMS                            every file in the folder

Media files go straight into the object store and index with skip-worktree set, because the sparse checkout excludes
them; each is read back from the object store and checked against its source. A file over 95 MB is split as
split -b 95M -d -a 2 names the parts. Other files are copied into the working tree and staged by name. Files that do
not exist yet are skipped and listed, so the script can run before everything is finished.

    python3 backup_showcase.py     then, in the renders repo: git commit, git push, and python3 backup_showcase.py --verify
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PJ = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/creative_showcase')
RR = pathlib.Path('/home/user/openmontage-renders')
REL = 'ep006-housing/creative_showcase'
DST = RR / REL
SPLIT = 95 * 1024 * 1024

MEDIA = [PJ / 'two_walls_showcase_1080p.mp4', PJ / 'two_walls_showcase_1080p_master.mp4', PJ / 'sound' / 'mix.wav', PJ / 'sound' / 'effects.wav']
FILES = [PJ / 'qc' / 'key_frames.jpg', PJ / 'qc' / 'every_second.jpg', PJ / 'qc' / 'phone_412px.png', PJ / 'qc' / 'qc.json',
         PJ / 'qc' / 'strip_walk_in.jpg', PJ / 'qc' / 'strip_whip_pan.jpg', PJ / 'qc' / 'strip_years.jpg',
         PJ / 'sound' / 'cues.json', PJ / 'redundant_scratch_deleted.tsv', PJ / 'work_intermediates_deleted.tsv',
         HERE / 'README.md', HERE / 'SHOWCASE.md', HERE / 'ASSETS.md']


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def git(*a, inp=None):
    return subprocess.run(['git', '-C', str(RR), *a], check=True, capture_output=True, input=inp).stdout


def put_direct(src):
    """Stage src from the object store with no working-tree copy. Returns (name, sha256, [(part, blob id, sha256)])."""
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
    for _, oid, _ in rows:
        h.update(git('cat-file', 'blob', oid))
    assert h.hexdigest() == whole, src
    return src.name, whole, rows


def verify(rev='HEAD'):
    """Read every file back from the commit and check it against SHA256SUMS and REASSEMBLED.sha256."""
    want = dict(l.split('  ')[::-1] for l in git('show', f'{rev}:{REL}/REASSEMBLED.sha256').decode().splitlines())
    sums = dict(l.split('  ')[::-1] for l in git('show', f'{rev}:{REL}/SHA256SUMS').decode().splitlines())
    tree = {l.split('\t')[1][len(REL) + 1:]: l.split()[2] for l in git('ls-tree', '-r', rev, REL + '/').decode().splitlines()}
    missing = [n for n in sums if n not in tree]
    assert not missing, missing
    for n, h in sums.items():
        assert hashlib.sha256(git('cat-file', 'blob', tree[n])).hexdigest() == h, n
    for name, h in want.items():
        parts = sorted(n for n in tree if n == name or (n.startswith(name + '.part') and n[len(name) + 5:].isdigit()))
        w = hashlib.sha256()
        for n in parts:
            w.update(git('cat-file', 'blob', tree[n]))
        assert w.hexdigest() == h, name
        print(f'  {name}: {len(parts)} part(s) read back from {rev}, sha256 ok')
    print(f'verified {len(sums)} checksummed files in {rev}')


def main():
    if '--verify' in sys.argv:
        verify(sys.argv[-1] if sys.argv[-1] != '--verify' else 'HEAD')
        return
    DST.mkdir(parents=True, exist_ok=True)
    skipped = [p.name for p in MEDIA + FILES if not p.is_file()]
    re = [put_direct(p) for p in MEDIA if p.is_file()]
    (DST / 'REASSEMBLED.sha256').write_text(''.join(f'{h}  {n}\n' for n, h, _ in re))
    for p in FILES:
        if p.is_file():
            shutil.copy2(p, DST / p.name)
    small = sorted(p for p in DST.iterdir() if p.is_file() and p.name != 'SHA256SUMS')
    rows = [(p.name, sha(p)) for p in small] + [(nm, h) for _, _, parts in re for nm, _, h in parts]
    (DST / 'SHA256SUMS').write_text(''.join(f'{h}  {n}\n' for n, h in sorted(rows)))
    git('add', '--', *[str(p) for p in small + [DST / 'SHA256SUMS']])
    print('staged', len(rows) + 1, 'files in', DST)
    for n, h, parts in re:
        print(f'  {n}: {len(parts)} part(s), sha256 {h}')
    if skipped:
        print('not there yet, skipped:', ', '.join(skipped))


if __name__ == '__main__':
    main()
