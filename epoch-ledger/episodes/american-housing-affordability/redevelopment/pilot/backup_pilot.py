#!/usr/bin/env python3
"""Backs up the two pilots to the private renders repository, in the way the creative showcase backup does
(creative_showcase/backup_showcase.py): copies, never moves.

  ep006-housing/redevelopment/pilot/
    EP006_pilot_A_opening_60s.mp4             the opening with sound, viewing copy (split if over 95 MB)
    EP006_pilot_B_sheet_of_one_hundred.mp4    the sheet of one hundred with sound, viewing copy
    pilot_A_effects.flac, pilot_B_effects.flac   the synthesized effects alone, without the narration (48 kHz, lossless)
    pilot_A_cues.json, pilot_B_cues.json      every sound cue with its time
    pilot_B_events.json                       the picture events the sheet's sound is cut to
    *_qc.json, *_sheet.jpg, *.jpg             the checks and review sheets
    PILOT_ASSESSMENT.md, ASSETS.md            as committed in the code repository
    REASSEMBLED.sha256                        the SHA-256 of each whole media file
    SHA256SUMS                                every file in the folder

Media files go straight into the object store and index with skip-worktree set, because the sparse checkout excludes
them; each is read back from the object store and checked against its source. A file over 95 MB is split as
split -b 95M -d -a 2 names the parts. Other files are copied into the working tree and staged by name. Files that do
not exist yet are skipped and listed, so the script can run before everything is finished.

    python3 backup_pilot.py     then, in the renders repo: git commit, git push, and python3 backup_pilot.py --verify
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PJ = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/redevelopment/pilot')
SND = pathlib.Path('/dev/shm/pl_snd')
RR = pathlib.Path('/home/user/openmontage-renders')
REL = 'ep006-housing/redevelopment/pilot'
DST = RR / REL
SPLIT = 95 * 1024 * 1024

# (source, name in the backup)
MEDIA = [(PJ / 'EP006_pilot_A_opening_60s.mp4', None), (PJ / 'EP006_pilot_B_sheet_of_one_hundred.mp4', None),
         (SND / 'opening' / 'pilot_A_effects.flac', None), (SND / 'sheet' / 'pilot_B_effects.flac', None)]
FILES = [(SND / 'opening' / 'cues.json', 'pilot_A_cues.json'), (SND / 'sheet' / 'cues.json', 'pilot_B_cues.json'),
         (HERE / 'sheet' / 'events.json', 'pilot_B_events.json'), (HERE / 'PILOT_ASSESSMENT.md', None), (HERE / 'ASSETS.md', None)]


def qc_files():
    d = PJ / 'qc'
    return [(p, None) for p in sorted(d.iterdir()) if p.suffix in ('.json', '.jpg', '.png')] if d.is_dir() else []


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
    flac(SND / 'opening' / 'effects.wav', SND / 'opening' / 'pilot_A_effects.flac')
    flac(SND / 'sheet' / 'effects.wav', SND / 'sheet' / 'pilot_B_effects.flac')
    DST.mkdir(parents=True, exist_ok=True)
    files = FILES + qc_files()
    skipped = [p.name for p, _ in MEDIA + files if not p.is_file()]
    re = [put_direct(p, n) for p, n in MEDIA if p.is_file()]
    (DST / 'REASSEMBLED.sha256').write_text(''.join(f'{h}  {n}\n' for n, h, _ in re))
    for p, n in files:
        if p.is_file():
            shutil.copy2(p, DST / (n or p.name))
    small = sorted(p for p in DST.iterdir() if p.is_file() and p.name != 'SHA256SUMS')
    for p in small:
        assert p.stat().st_size < SPLIT, p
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
