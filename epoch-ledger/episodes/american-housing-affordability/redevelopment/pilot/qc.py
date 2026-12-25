#!/usr/bin/env python3
"""Checks on a finished pilot file: the motion audit, the cuts, black frames, the sound, and review sheets.

    qc.py FILE.mp4 OUT_DIR [--twos] [--cuts t,t,...] [--sheet-every SECONDS]

Motion audit: the file is decoded small and grey, and every frame is compared with the one before it.
  identical      pairs with no difference at all (a repeated frame; with film grain on every frame there should be none,
                 and on twos every second pair is expected to be identical or nearly so)
  cuts           pairs that differ far more than the pairs around them, to compare with the cuts and lamp flickers
                 that were intended (a fast camera move changes every frame but does not stand out from its neighbors)
  black          frames with almost no light
  still runs     the longest stretches where almost nothing but grain changes, relative to this file's own quietest pairs
  held picture   an absolute measure of the same thing: each frame is averaged down to 80 x 45, which removes the grain,
                 and compared with the frame half a second later. Below 0.30 grey levels of change the picture is being
                 held (a truly still frame with grain and compression measures 0.20 to 0.27; the slowest camera drift
                 measures above 0.4). Reported as seconds, as a share of the file, and as the longest runs.
Sound: integrated loudness and true peak of the file's own sound track, as measured by ffmpeg's ebur128.
"""
import json
import os
import subprocess
import sys

import numpy as np

W, H = 320, 180
HELD = 0.30      # grey levels of change over half a second, at 80 x 45, below which the picture counts as held


def frames(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'scale=%d:%d:flags=area,format=gray' % (W, H), '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H)
        if len(b) < W * H:
            break
        yield np.frombuffer(b, np.uint8).astype(np.float32)
    p.wait()


def main():
    path, out = sys.argv[1], sys.argv[2]
    twos = '--twos' in sys.argv
    want = [float(x) for x in sys.argv[sys.argv.index('--cuts') + 1].split(',')] if '--cuts' in sys.argv else []
    every = float(sys.argv[sys.argv.index('--sheet-every') + 1]) if '--sheet-every' in sys.argv else 2.0
    os.makedirs(out, exist_ok=True)
    name = os.path.splitext(os.path.basename(path))[0]
    pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames,duration,bit_rate,sample_rate,channels',
                                    '-show_entries', 'format=duration,size,bit_rate', '-of', 'json', path], capture_output=True, text=True, check=True).stdout)
    fps = 30.0
    diffs, means, small = [], [], []
    prev = None
    for f in frames(path):
        means.append(float(f.mean()))
        small.append(f.reshape(H // 4, 4, W // 4, 4).mean(axis=(1, 3)))
        if prev is not None:
            diffs.append(float(np.abs(f - prev).mean()))
        prev = f
    d = np.asarray(diffs)
    n = len(means)
    identical = [int(i) + 1 for i in np.nonzero(d == 0.0)[0]]
    near = int((d < 0.02).sum())
    med = float(np.median(d))
    # a cut is a jump that stands out from the frames around it; a fast camera move is a high level without a spike
    cuts = []
    for i in np.nonzero(d > max(12.0, 8 * med))[0]:
        around = np.concatenate([d[max(0, i - 4):i], d[i + 1:i + 5]])
        if len(around) == 0 or d[i] > 3.0 * float(np.median(around)):
            cuts.append(int(i) + 1)
    black = [i for i, m in enumerate(means) if m < 2.0]
    # still runs: where the frame-to-frame change stays close to the grain floor
    floor = float(np.percentile(d, 10))
    quiet = d < floor * 1.25 + 0.02
    runs, start = [], None
    for i, q in enumerate(list(quiet) + [False]):
        if q and start is None:
            start = i
        elif not q and start is not None:
            if i - start >= 15:
                runs.append((start + 1, i, (i - start) / fps))
            start = None
    runs.sort(key=lambda r: -r[2])
    # held picture: change over half a second with the grain averaged away
    small = np.asarray(small)
    half = int(fps / 2)
    e = np.abs(small[half:] - small[:-half]).mean(axis=(1, 2))
    is_held = e < HELD
    held, start = [], None
    for i, q in enumerate(list(is_held) + [False]):
        if q and start is None:
            start = i
        elif not q and start is not None:
            if i - start >= 6:
                held.append((start, i + half, (i - start + half) / fps))
            start = None
    held.sort(key=lambda r: -r[2])
    held_rep = {'threshold': HELD, 'seconds': round(float(is_held.sum()) / fps, 2), 'share': round(float(is_held.mean()), 4),
                'half_second_change': {'p5': round(float(np.percentile(e, 5)), 3), 'median': round(float(np.median(e)), 3)},
                'longest': [{'from_t': round(a / fps, 2), 'to_t': round(b / fps, 2), 'seconds': round(s_, 2)} for a, b, s_ in held[:8]]}
    ls = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = ls[ls.rfind('Summary:'):]
    snd = {'integrated_lufs': float(tail.split('I:')[1].split('LUFS')[0]), 'loudness_range_lu': float(tail.split('LRA:')[1].split('LU')[0]),
           'true_peak_dbfs': float(tail.split('Peak:')[1].split('dBFS')[0])}
    rep = {'file': os.path.basename(path), 'probe': pr, 'frames_decoded': n, 'seconds': n / fps, 'on_twos': twos,
           'frame_difference': {'median': med, 'grain_floor_p10': floor, 'max': float(d.max())},
           'identical_pairs': {'count': len(identical), 'frames': identical[:60]}, 'nearly_identical_pairs': near,
           'cuts_found': [{'frame': c, 't': round(c / fps, 3)} for c in cuts], 'cuts_intended': want,
           'cuts_match': sorted(cuts) == sorted(int(round(w_ * fps)) for w_ in want) if want else None,
           'black_frames': black, 'longest_still_runs': [{'from_frame': a, 'to_frame': b, 'seconds': round(s, 2)} for a, b, s in runs[:8]], 'held_picture': held_rep,
           'sound': snd}
    json.dump(rep, open(os.path.join(out, name + '_qc.json'), 'w'), indent=1)
    # review sheets: one frame every `every` seconds, 5 across
    k = int(np.ceil(n / fps / every))
    rows = int(np.ceil(k / 5))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-vf', 'fps=1/%g,scale=768:432,tile=5x%d:padding=6:margin=6' % (every, rows), '-frames:v', '1', '-q:v', '3',
                    os.path.join(out, name + '_sheet.jpg')], check=True)
    print(json.dumps({k_: rep[k_] for k_ in ('frames_decoded', 'seconds', 'frame_difference', 'identical_pairs', 'nearly_identical_pairs', 'cuts_found', 'cuts_match',
                                             'black_frames', 'longest_still_runs', 'held_picture', 'sound')}, indent=1))


if __name__ == '__main__':
    main()
