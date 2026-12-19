#!/usr/bin/env python3
"""Can production continue from here? Checks every file, tool and backup the next session needs, and restores the
large inputs that are not in the code repository from the private renders repository if they are missing.

    python3 check_continuation.py            report only (nothing is written)
    python3 check_continuation.py --restore  also restore missing narration and photographs from the renders repo
    python3 check_continuation.py --quick    skip the two large backup verifications (use in a fresh session with a
                                             partial clone of the renders repo, where they would download gigabytes)

Nothing is ever deleted or overwritten: a file that exists is only checked.
"""
import hashlib
import os
import shutil
import subprocess
import sys

ROOT = '/home/user/OpenMontage'
EP = ROOT + '/epoch-ledger/episodes/american-housing-affordability'
RD = EP + '/redevelopment'
PJ = ROOT + '/projects/american-housing-affordability'
RR = '/home/user/openmontage-renders'
LAB = '/home/user/el_lab'

# (path, sha256 or None, where to restore it from in the renders repo: list of blob paths joined in order)
LARGE = [
    (PJ + '/phase7/hyperframes_r52/narration.wav', '4422df67042c9a4f3398db3befe828bc36b778ea998b4a36872499ccd706028e',
     ['ep006-housing/phase8/narration/r52/narration.wav.part00', 'ep006-housing/phase8/narration/r52/narration.wav.part01']),
    (PJ + '/phase7b/work/use/p_springville_2022.jpg', 'c2f03fb582e7ed8fb10ec814868c3ea0aec64d2abfd778f255c4f6b5eded7c8d',
     ['ep006-housing/phase7b/assets/derived/p_springville_2022.jpg']),
    (PJ + '/phase7b/work/use/p_heritage_1982.jpg', '4f61d8095dfa10115ce5e5a6f41d1ba210ac75fed86f6f3aa6fb8c2bf749132e',
     ['ep006-housing/phase7b/assets/derived/p_heritage_1982.jpg']),
    (PJ + '/redevelopment/pilot/EP006_pilot_A_opening_60s.mp4', 'bbbc375f90bad7b45a016cbe7f0842f3978f5108928b20a46ba84e3753b79133',
     ['ep006-housing/redevelopment/pilot/EP006_pilot_A_opening_60s.mp4.part00', 'ep006-housing/redevelopment/pilot/EP006_pilot_A_opening_60s.mp4.part01']),
    (PJ + '/redevelopment/pilot/EP006_pilot_B_sheet_of_one_hundred.mp4', '956fc828605744d783d7af31c7b1a4db528e8f2fbd5a06e0ccb44d59f23949df',
     ['ep006-housing/redevelopment/pilot/EP006_pilot_B_sheet_of_one_hundred.mp4']),
]
TRACKED = [
    EP + '/phase8/narration_r52/script.json', EP + '/phase8/narration_r52/data/timing.json', EP + '/phase8/narration_r52/data/caps.json',
    EP + '/research/02_COMPARISON_TABLE.md', RD + '/02_SEQUENCE_PLAN.md', RD + '/DESIGN_SYSTEM.md', RD + '/fonts',
    RD + '/pilot/common.py', RD + '/pilot/opening/street.py', RD + '/pilot/opening/theater.py', RD + '/pilot/opening/table_shots.py',
    RD + '/pilot/sheet/scene.py', RD + '/pilot/sheet/anim.py', RD + '/pilot/sound/synth.py', RD + '/pilot/qc.py', RD + '/pilot/assemble.py',
    RD + '/pilot/backup_pilot.py', RD + '/pilot/PILOT_ASSESSMENT.md', RD + '/handover/HANDOVER.md', RD + '/handover/captions.py',
    RD + '/handover/env/egl_stub.c', RD + '/handover/env/setup_fresh_session.sh', RD + '/handover/OPENING_BRIEF.md', RD + '/handover/tools/review_open.py', EP + '/phase8/ACT1_R2_LOCK.sha256',
]
TOOLS = [
    ('ffmpeg', ['ffmpeg', '-version']),
    ('Blender bpy 4.2 (path tracing)', [LAB + '/venv/bin/python', '-c', 'import bpy; print(bpy.app.version_string)']),
    ('skia-python (paper theater)', ['python3', '-c', 'import skia; print(skia.__version__)']),
    ('numpy, Pillow, soundfile', ['python3', '-c', 'import numpy, PIL, soundfile; print(numpy.__version__, PIL.__version__)']),
]
SKIA_ENV = {'LD_LIBRARY_PATH': LAB + '/showcase_lib/eglshim', 'PYTHONPATH': LAB + '/showcase_lib'}
FONT = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def blob(path):
    return subprocess.run(['git', '-C', RR, 'show', 'HEAD:' + path], capture_output=True, check=True).stdout


def main():
    restore, bad = '--restore' in sys.argv, 0
    print('Large inputs (not in the code repository)')
    for p, want, src in LARGE:
        if os.path.isfile(p):
            ok = sha(p) == want
            print('  %-7s %s' % ('ok' if ok else 'CHANGED', p))
            bad += not ok
        elif restore and os.path.isdir(RR):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            data = b''.join(blob(s) for s in src)
            assert hashlib.sha256(data).hexdigest() == want, p
            with open(p + '.part', 'wb') as f:
                f.write(data)
            os.replace(p + '.part', p)
            print('  restored', p)
        else:
            print('  MISSING %s  (restore: --restore, from the renders repo: %s)' % (p, ', '.join(src)))
            bad += 1
    print('Tracked sources')
    miss = [p for p in TRACKED if not os.path.exists(p)]
    print('  ok, %d of %d present' % (len(TRACKED) - len(miss), len(TRACKED)) if not miss else '  MISSING: ' + ', '.join(miss))
    bad += len(miss)
    print('Tools')
    for name, cmd in TOOLS:
        env = dict(os.environ, **SKIA_ENV) if 'skia' in name else None
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=120)
            out = (r.stdout or r.stderr).strip().splitlines()
            optional = 'Blender' in name and r.returncode != 0
            print('  %-7s %s: %s' % ('ok' if r.returncode == 0 else 'absent' if optional else 'MISSING', name,
                                     'needed only for path-traced paper (setup_fresh_session.sh --blender)' if optional
                                     else out[0][:60] if out else ''))
            bad += r.returncode != 0 and not optional
        except (OSError, subprocess.TimeoutExpired) as e:
            if 'Blender' in name:
                print('  absent  %s: needed only for path-traced paper (setup_fresh_session.sh --blender)' % name)
                continue
            print('  MISSING %s: %s' % (name, e))
            bad += 1
    print('  %-7s caption font %s' % ('ok' if os.path.isfile(FONT) else 'MISSING', FONT))
    bad += not os.path.isfile(FONT)
    print('Backups in the renders repository')
    if os.path.isdir(RR):
        scripts = [RD + '/pilot/backup_pilot.py'] + ([] if '--quick' in sys.argv else [RD + '/backup_rd.py', EP + '/phase9/anim/backup9.py'])
        for script in scripts:
            r = subprocess.run(['python3', script, '--verify'], capture_output=True, text=True)
            last = (r.stdout.strip().splitlines() or ['no output'])[-1]
            print('  %-7s %s: %s' % ('ok' if r.returncode == 0 else 'FAILED', os.path.relpath(script, EP), last))
            bad += r.returncode != 0
    else:
        print('  MISSING renders repository at %s (attach shayanpubg5534-gif/openmontage-renders)' % RR)
        bad += 1
    free = shutil.disk_usage('/home/user').free / 1e6
    print('Disk: %.0f MB free%s' % (free, '  (under 2 GB: render in a fresh session)' if free < 2000 else ''))
    print('RESULT: %s' % ('ready to continue' if bad == 0 else '%d problem(s) above' % bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
