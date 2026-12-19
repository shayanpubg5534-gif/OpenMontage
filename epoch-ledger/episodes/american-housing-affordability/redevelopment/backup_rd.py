#!/usr/bin/env python3
"""Backs up the redevelopment proposal to the private renders repository: copies, never moves.

  ep006-housing/redevelopment/
    The_Light_Table_Proposal.pdf      the five documents and the asset register in one file, styleframes embedded
    S1 ... T4 _2560x1440.png          the styleframes
    contact_sheet.jpg                 all of them on one sheet
    *.md                              the documents as committed in the code repository
    SHA256SUMS                        every file in the folder

PNG, JPEG, PDF and Markdown files are not excluded by the sparse checkout, so they are copied into the working tree and
staged by name. Files that do not exist yet are skipped and listed.

    python3 backup_rd.py     then, in the renders repo: git commit, git push, and python3 backup_rd.py --verify
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
PJ = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/redevelopment')
RR = pathlib.Path('/home/user/openmontage-renders')
REL = 'ep006-housing/redevelopment'
DST = RR / REL

FRAMES = ['S1_the_walk_2560x1440.png', 'S2_night_town_2560x1440.png', 'S3_blueprint_2560x1440.png',
          'S4_who_they_were_2560x1440.png',
          'T1_sheet_of_one_hundred_2560x1440.png', 'T2_pop_up_bust_2560x1440.png', 'T3_record_under_glass_2560x1440.png',
          'T4_eighteen_against_ten_2560x1440.png', 'contact_sheet.jpg']
DOCS = ['README.md', '01_CREATIVE_VISION.md', '02_SEQUENCE_PLAN.md', '03_STYLEFRAMES.md', '04_PRODUCTION_WORKFLOW.md',
        '05_HONEST_ASSESSMENT.md', 'DESIGN_SYSTEM.md', 'ASSETS.md']
FILES = [PJ / 'The_Light_Table_Proposal.pdf'] + [PJ / 'styleframes' / f for f in FRAMES] + [HERE / d for d in DOCS]


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def git(*a):
    return subprocess.run(['git', '-C', str(RR), *a], check=True, capture_output=True).stdout


def verify(rev='HEAD'):
    """Read every file back from the commit's object store and check it against SHA256SUMS."""
    sums = dict(l.split('  ')[::-1] for l in git('show', f'{rev}:{REL}/SHA256SUMS').decode().splitlines())
    tree = {l.split('\t')[1][len(REL) + 1:]: l.split()[2] for l in git('ls-tree', '-r', rev, REL + '/').decode().splitlines()}
    missing = [n for n in sums if n not in tree]
    assert not missing, missing
    for n, h in sums.items():
        assert hashlib.sha256(git('cat-file', 'blob', tree[n])).hexdigest() == h, n
    print(f'verified {len(sums)} checksummed files in {rev}')


def main():
    if '--verify' in sys.argv:
        verify(sys.argv[-1] if sys.argv[-1] != '--verify' else 'HEAD')
        return
    DST.mkdir(parents=True, exist_ok=True)
    skipped = [p.name for p in FILES if not p.is_file()]
    for p in FILES:
        if p.is_file():
            shutil.copy2(p, DST / p.name)
    small = sorted(p for p in DST.iterdir() if p.is_file() and p.name != 'SHA256SUMS')
    for p in small:
        assert p.stat().st_size < 95 * 1024 * 1024, p
    (DST / 'SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.name}\n' for p in small))
    git('add', '--', *[str(p) for p in small + [DST / 'SHA256SUMS']])
    print('staged', len(small) + 1, 'files in', DST)
    if skipped:
        print('not there yet, skipped:', ', '.join(skipped))


if __name__ == '__main__':
    main()
