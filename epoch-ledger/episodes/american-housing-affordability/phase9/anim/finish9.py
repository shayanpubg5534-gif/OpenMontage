#!/usr/bin/env python3
"""Act 2 (Phase 9) assembly, modelled on phase8/anim/finish8r2.py (unchanged). Joins the act's chunks by stream copy and
muxes the act mix in one pass:

  REL 6617-8239 · MONTH 8239-9863 · REC 9863-10212 · WALK 10212-14148 · FIELD 14148-16512   (frames, 30 fps)
  chunks: <renders>/<MODULE>/c_%05d_%05d.mp4, 150 frames from each module's first frame (rec9.mjs through queue9.sh)
  audio:  projects/.../phase9/audio/ACT2_mix.wav (sfx9.py)

  → <renders>/ACT2/ACT2_review.mp4 (2560×1440, video copied, AAC 256k) and ACT2_review_1080p.mp4 (lanczos, crf 21,
    AAC 192k), as the Act 1 review files. With --lowres the 960×540 check render (projects/.../phase9/lowres) is joined
    instead, to ACT2_check_540p.mp4, and no 1080p copy is made.

    python3 finish9.py [--lowres]        (then: python3 qc9.py [--lowres])
"""
import json, pathlib, subprocess, sys

P = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase9')
LOW = '--lowres' in sys.argv
R = P / ('lowres' if LOW else 'renders'); A = 'ACT2'; OUT = R / A
SEGS = [('REL', 6617, 8239), ('MONTH', 8239, 9863), ('REC', 9863, 10212), ('WALK', 10212, 14148), ('FIELD', 14148, 16512)]
NAME = f'{A}_check_540p.mp4' if LOW else f'{A}_review.mp4'


def chunks(d, f0, f1, step=150, fmt='c_{:05d}_{:05d}.mp4'):
    return [(R / d / fmt.format(a, min(a + step, f1)), a, min(a + step, f1)) for a in range(f0, f1, step)]


PLAN = [c for m, f0, f1 in SEGS for c in chunks(m, f0, f1)]


def run(*a): return subprocess.run(a, check=True, capture_output=True, text=True).stdout


def main():
    miss = [str(c) for c, _, _ in PLAN if not c.is_file() or c.stat().st_size == 0]
    if miss: print('missing:', *miss, sep='\n  '); sys.exit(3)
    assert all(PLAN[i][2] == PLAN[i + 1][1] for i in range(len(PLAN) - 1)) and PLAN[0][1] == 6617 and PLAN[-1][2] == 16512
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'list.txt').write_text(''.join(f"file '{c}'\n" for c, _, _ in PLAN))
    (OUT / 'plan.json').write_text(json.dumps([{'chunk': str(c), 'f0': a, 'f1': b} for c, a, b in PLAN], indent=1))
    rev = OUT / NAME
    run('ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(OUT / 'list.txt'), '-i', str(P / 'audio' / f'{A}_mix.wav'),
        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', str(rev))
    nf = run('ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', str(rev)).strip()
    print('frames', nf)
    if not LOW:
        run('ffmpeg', '-y', '-v', 'error', '-i', str(rev), '-vf', 'scale=1920:1080:flags=lanczos', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21',
            '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
            '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(OUT / f'{A}_review_1080p.mp4'))
    print('finished', rev)


if __name__ == '__main__':
    main()
