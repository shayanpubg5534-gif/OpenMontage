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

    python3 backup9.py            then, in the renders repo: git add --sparse ep006-housing/phase9_act2/ACT2 && commit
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


def put_split(src, dst_dir):
    """Copy src as parts if it is over 95 MB; return (name, sha of the whole file, part names)."""
    whole = sha(src)
    if src.stat().st_size <= SPLIT:
        shutil.copy2(src, dst_dir / src.name); assert sha(dst_dir / src.name) == whole; return src.name, whole, [src.name]
    subprocess.run(['split', '-b', '95M', '-d', '-a', '2', str(src), str(dst_dir / (src.name + '.part'))], check=True)
    parts = sorted(p.name for p in dst_dir.glob(src.name + '.part[0-9][0-9]'))
    h = hashlib.sha256()
    for n in parts:
        with open(dst_dir / n, 'rb') as f:
            for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    assert h.hexdigest() == whole, src
    return src.name, whole, parts


def main():
    DST.mkdir(parents=True, exist_ok=True)
    R = P / 'renders' / 'ACT2'
    files = [R / 'ACT2_review.mp4', R / 'ACT2_review_1080p.mp4', P / 'audio' / 'ACT2_mix.wav']
    for f in files: assert f.is_file(), f
    re = [put_split(f, DST) for f in files]
    (DST / 'REASSEMBLED.sha256').write_text(''.join(f'{h}  {n}\n' for n, h, _ in re))
    for n in ('list.txt', 'plan.json'): shutil.copy2(R / n, DST / n)
    q = P / 'qc' / 'ACT2'
    if q.is_dir(): shutil.copytree(q, DST / 'qc', dirs_exist_ok=True)
    for n in ('ACT2_REFINEMENTS.md', 'REVIEW_ACT2.md', 'MOTION_AUDIT_ACT2.md'):
        if (EP / n).is_file(): shutil.copy2(EP / n, DST / n)
    rows = sorted(p for p in DST.rglob('*') if p.is_file() and p.name != 'SHA256SUMS')
    (DST / 'SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.relative_to(DST)}\n' for p in rows))
    print('backed up', len(rows), 'files to', DST)
    for n, h, parts in re: print(f'  {n}: {len(parts)} part(s), sha256 {h}')


if __name__ == '__main__':
    main()
