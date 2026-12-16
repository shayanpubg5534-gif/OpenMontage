#!/usr/bin/env python3
"""Phase 8 · assemble the revised Act 1 (Task #98) under new filenames. finish8.sh, qc8.py and every existing chunk stay
unchanged; the Act 1 master (renders/ACT1/ACT1_review.mp4) is not touched.

Segments (frames, 30 fps), all 2560 x 1440 chunks from rec.mjs (libx264 crf 16, BT.709, tv range):
  OPN2  0-1508      renders/OPN2/c_*        new (Opening A+ R2 with the Task #98 board and privacy fixes)
  BRO   1508-1638   renders/BRO_r2/c_01508_01638.mp4   new (BRO.js unchanged; the act's BRO now starts at 1508)
  BRO   1638-1897   renders/BRO/c_01638_01788, c_01788_01897   existing, reused as rendered
  WIN2R 1897-2647   renders/WIN2R/c_*       new (sequence D, R3, through WIN2R.js: WIN2.js without its blank credit pill)
  WIN2  2647-3472   renders/WIN2/c_*        new (sequence D, R3; WIN2.js as approved, no empty credit after 84.79 s)
  LAY2  3472-5113   renders/LAY2/c_*        new (sequence E, R3)
  T7    5113-5962   renders/T7/T7_05113_05962.mp4      existing, reused
  KD    5962-6617   renders/KD/c_05962_*    existing, reused (the protected kitchen and loan desk returns)
Joined by stream copy and muxed with audio/ACT1_r2_mix.wav (sfx8r2.py) in one pass:
  renders/ACT1_r2/ACT1_r2_review.mp4 (1440p) and ACT1_r2_review_1080p.mp4 (review copy as ACT1's: crf 21, AAC 192k).

    python3 finish8r2.py            (then: python3 qc8r2.py)
"""
import json, pathlib, subprocess, sys

P = pathlib.Path('/home/user/OpenMontage/projects/american-housing-affordability/phase8')
R, A = P / 'renders', 'ACT1_r2'
OUT = R / A


def chunks(d, f0, f1, step=150, fmt='c_{:05d}_{:05d}.mp4'):
    return [(R / d / fmt.format(a, min(a + step, f1)), a, min(a + step, f1)) for a in range(f0, f1, step)]


PLAN = (chunks('OPN2', 0, 1508) + [(R / 'BRO_r2' / 'c_01508_01638.mp4', 1508, 1638)] + chunks('BRO', 1638, 1897)
        + chunks('WIN2R', 1897, 2647) + chunks('WIN2', 2647, 3472) + chunks('LAY2', 3472, 5113) + [(R / 'T7' / 'T7_05113_05962.mp4', 5113, 5962)]
        + chunks('KD', 5962, 6617))


def run(*a): return subprocess.run(a, check=True, capture_output=True, text=True).stdout


def main():
    miss = [str(c) for c, _, _ in PLAN if not c.is_file() or c.stat().st_size == 0]
    if miss: print('missing:', *miss, sep='\n  '); sys.exit(3)
    assert all(PLAN[i][2] == PLAN[i + 1][1] for i in range(len(PLAN) - 1)) and PLAN[0][1] == 0 and PLAN[-1][2] == 6617
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'list.txt').write_text(''.join(f"file '{c}'\n" for c, _, _ in PLAN))
    (OUT / 'plan.json').write_text(json.dumps([{'chunk': str(c), 'f0': a, 'f1': b} for c, a, b in PLAN], indent=1))
    rev = OUT / f'{A}_review.mp4'
    run('ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(OUT / 'list.txt'), '-i', str(P / 'audio' / f'{A}_mix.wav'),
        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', str(rev))
    nf = run('ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', str(rev)).strip()
    print('frames', nf)
    run('ffmpeg', '-y', '-v', 'error', '-i', str(rev), '-vf', 'scale=1920:1080:flags=lanczos', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21',
        '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(OUT / f'{A}_review_1080p.mp4'))
    print('finished', A)


if __name__ == '__main__':
    main()
