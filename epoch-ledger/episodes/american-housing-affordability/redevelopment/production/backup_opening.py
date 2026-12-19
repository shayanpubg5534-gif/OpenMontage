#!/usr/bin/env python3
"""Backs up the revised opening, pass by pass, to the private renders repository (copied from pilot/backup_pilot.py):
copies, never moves. Re-run it after every finished pass; files already backed up are staged again unchanged.

  ep006-housing/redevelopment/opening_r1/
    chunks/chunk_NNNN.mp4        the caption-free 1080p master, in the 120-frame chunks the renderer writes
    sound/*.flac                 narration cut, effects, music and mix (48 kHz, lossless); score stems and MIDI
    sound/report.json            levels, masking, every cue with its time
    EP006_opening_r1.mp4         the delivery: captions, tags, sound (split if over 95 MB)
    EP006_opening_r1_clean.mp4   the caption-free, tag-free master joined, with sound
    qc/                          checks, contact sheets, phone strips
    REVIEW_NOTE.md, ASSETS.md    as committed in the code repository
    REASSEMBLED.sha256, SHA256SUMS

    python3 backup_opening.py     then, in the renders repo: git commit, git push, and python3 backup_opening.py --verify
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PJ = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/redevelopment/opening_r1')
SND = PJ / 'sound'
RR = pathlib.Path('/home/user/openmontage-renders')
REL = 'ep006-housing/redevelopment/opening_r1'
DST = RR / REL
SPLIT = 95 * 1024 * 1024



def media():
    """(source, name in the backup) for every media file that exists now."""
    out = [(p, 'chunks/' + p.name) for p in sorted((PJ / 'work' / '1920x1080').glob('chunk_*.mp4'))]
    for n in ('narration', 'effects', 'music', 'mix'):
        out.append((SND / (n + '.flac'), 'sound/%s.flac' % n))
    for p in sorted(SND.glob('score_*_wet.wav')):
        out.append((p.with_suffix('.flac'), 'sound/' + p.with_suffix('.flac').name))
    out += [(PJ / 'EP006_opening_r1.mp4', None), (PJ / 'EP006_opening_r1_clean.mp4', None)]
    return out


def files():
    out = [(p, 'sound/' + p.name) for p in sorted(SND.glob('score_*.mid'))] + [(SND / 'report.json', 'sound/report.json')]
    out += [(HERE / 'REVIEW_NOTE.md', None), (HERE / 'ASSETS.md', None)]
    d = PJ / 'qc'
    if d.is_dir():
        out += [(p, 'qc/' + p.name) for p in sorted(d.iterdir()) if p.suffix in ('.json', '.jpg', '.png', '.txt')]
    return out


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def git(*a, inp=None):
    return subprocess.run(['git', '-C', str(RR), *a], check=True, capture_output=True, input=inp).stdout


def flac(wav, out):
    """The effects stem as a lossless FLAC beside its WAV, made once; the WAV is left as it is."""
    if wav.is_file() and not out.is_file():
        subprocess.run(['ffmpeg', '-v', 'error', '-n', '-i', str(wav), '-c:a', 'flac', '-compression_level', '8', str(out)], check=True)


def put_direct(src, name):
    """Stage src from the object store with no working-tree copy. Returns (name, sha256, [(part, blob id, sha256)])."""
    name = name or src.name
    whole, size = sha(src), src.stat().st_size
    names = [name] if size <= SPLIT else [f'{name}.part{i:02d}' for i in range(-(-size // SPLIT))]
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
    return name, whole, rows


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
    for n in ('narration', 'effects', 'music', 'mix'):
        flac(SND / (n + '.wav'), SND / (n + '.flac'))
    for p in SND.glob('score_*_wet.wav'):
        flac(p, p.with_suffix('.flac'))
    DST.mkdir(parents=True, exist_ok=True)
    MEDIA, FILES = media(), files()
    files_ = FILES
    skipped = [p.name for p, _ in MEDIA + files_ if not p.is_file()]
    re = [put_direct(p, n) for p, n in MEDIA if p.is_file()]
    (DST / 'REASSEMBLED.sha256').write_text(''.join(f'{h}  {n}\n' for n, h, _ in re))
    for p, n in files_:
        if p.is_file():
            q = DST / (n or p.name)
            q.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, q)
    small = sorted(p for p in DST.rglob('*') if p.is_file() and p.name != 'SHA256SUMS')
    for p in small:
        assert p.stat().st_size < SPLIT, p
    rows = [(str(p.relative_to(DST)), sha(p)) for p in small] + [(nm, h) for _, _, parts in re for nm, _, h in parts]
    (DST / 'SHA256SUMS').write_text(''.join(f'{h}  {n}\n' for n, h in sorted(rows)))
    git('add', '--', *[str(p) for p in small + [DST / 'SHA256SUMS']])
    print('staged', len(rows) + 1, 'files in', DST)
    for n, h, parts in re:
        print(f'  {n}: {len(parts)} part(s), sha256 {h}')
    if skipped:
        print('not there yet, skipped:', ', '.join(skipped))


if __name__ == '__main__':
    main()
