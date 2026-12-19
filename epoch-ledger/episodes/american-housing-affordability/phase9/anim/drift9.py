"""Act 2 (Phase 9): how much the picture changes across each held stretch of the motion audit.

The Phase 7 audit (phase7/anim/qc.py, imported read-only by qc9.py) counts a frame as still when fewer than 90 pixels
of a 320x180 gray copy change by more than 6 levels from the frame before. A slow camera move can stay under that
threshold on every frame and still move the picture visibly over a second or two. For each stretch in motion.json this
compares the stretch's second frame with its third-to-last, in the audit's own geometry (320x180 gray, caption band
excluded), and reports the share of pixels that changed by more than 6 levels and the mean absolute change.

    python3 drift9.py VIDEO.mp4 qc/ACT2/motion.json OUT.json
"""
import json, subprocess, sys
import numpy as np

W, H = 320, 180


def frame(video, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', video, '-frames:v', '1',
                          '-vf', f'scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W)[:int(H * .78)].astype(np.int16)


def main(video, motion, out):
    m = json.load(open(motion))
    rows = []
    for d in m['dead_time']:
        diff = np.abs(frame(video, d['from'] + 2 / 30) - frame(video, d['to'] - 3 / 30))
        rows.append({**d, 'changed_px_pct': round(float((diff > 6).mean() * 100), 2), 'mean_abs': round(float(diff.mean()), 2)})
        print(f"{d['shot']:10s} {d['narr_from']:7.2f}-{d['narr_to']:7.2f} {d['seconds']:4.2f}s  "
              f"changed {rows[-1]['changed_px_pct']:5.2f}%  mean {rows[-1]['mean_abs']:.2f}")
    json.dump(rows, open(out, 'w'), indent=1)


if __name__ == '__main__':
    main(*sys.argv[1:4])
