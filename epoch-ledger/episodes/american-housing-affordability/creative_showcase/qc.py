"""Checks on the finished file. Prints a report and writes it as JSON, with contact sheets for the eye.

  python3 qc.py FILM.mp4 OUT_DIR

Measured: container facts (size, rate, frame count, duration, audio stream); that no frame after the switch-on
is black or frozen; any frame that changes far more than its neighbours (a pop or a flash); loudness and true
peak of the audio track; and the picture at phone width (412 px) at the moments the figures are on screen.
Strips of consecutive frames are written for the three fastest passages, since motion cannot be judged from
single stills.
"""
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image

KEY_TIMES = [0.9, 1.6, 3.6, 5.6, 7.9, 10.9, 12.9, 14.9, 16.45, 17.05, 17.6, 19.6]     # the moments worth pausing on
PHONE_TIMES = [5.6, 10.9, 12.9, 14.9, 19.6]                                             # where figures must read small
STRIPS = {'walk_in': (0.30, 2.10, 3), 'whip_pan': (13.30, 14.70, 2), 'years': (16.00, 18.90, 3)}   # (from, to, every n-th frame)


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries',
                        'stream=codec_name,codec_type,width,height,r_frame_rate,nb_read_frames,pix_fmt,sample_rate,channels,color_space:format=duration,size',
                        '-of', 'json', path], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def frames(path, w=320):
    """Every frame, small and grey, as one array."""
    info = probe(path)
    v = [s for s in info['streams'] if s['codec_type'] == 'video'][0]
    h = int(round(w * v['height'] / v['width'] / 2)) * 2
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'scale=%d:%d' % (w, h), '-pix_fmt', 'gray', '-f', 'rawvideo', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w)


def still(path, t, w):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % t, '-i', path, '-frames:v', '1', '-vf', 'scale=%d:-2:flags=lanczos' % w,
                          '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True, check=True).stdout
    import io
    return Image.open(io.BytesIO(raw)).convert('RGB')


def sheet(ims, cols, path):
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    out = Image.new('RGB', (cols * w, rows * h))
    for i, im in enumerate(ims):
        out.paste(im, ((i % cols) * w, (i // cols) * h))
    out.save(path, quality=90)


def loudness(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-map', '0:a:0', '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    return {'integrated_lufs': float(tail.split('I:')[1].split('LUFS')[0]), 'loudness_range_lu': float(tail.split('LRA:')[1].split('LU')[0]),
            'true_peak_dbfs': float(tail.split('Peak:')[1].split('dBFS')[0])}


def spikes(d, fps):
    """Frames where the picture changes far more than just before and just after: a pop, a cut or a flash."""
    out = []
    for i in range(3, len(d) - 3):
        around = float(np.median(np.r_[d[i - 3:i], d[i + 1:i + 4]]))
        if d[i] > 3.0 * around + 0.6:
            out.append({'frame': i + 1, 'time_s': round((i + 1) / fps, 3), 'change': round(float(d[i]), 2), 'around': round(around, 2)})
    return out


if __name__ == '__main__':
    path, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    info = probe(path)
    v = [s for s in info['streams'] if s['codec_type'] == 'video'][0]
    a = [s for s in info['streams'] if s['codec_type'] == 'audio']
    rep = {'file': os.path.basename(path), 'bytes': int(info['format']['size']), 'duration_s': round(float(info['format']['duration']), 3),
           'video': {k: v.get(k) for k in ('codec_name', 'width', 'height', 'r_frame_rate', 'nb_read_frames', 'pix_fmt', 'color_space')},
           'audio': {k: a[0].get(k) for k in ('codec_name', 'sample_rate', 'channels')} if a else None}
    f = frames(path).astype(np.float32)
    mean = f.mean(axis=(1, 2))
    fps = 30.0
    lit = np.arange(len(f)) / fps >= 0.40
    rep['darkest_frame_after_switch_on'] = {'frame': int(np.argmin(np.where(lit, mean, 255))), 'mean_level_0_255': round(float(mean[lit].min()), 1)}
    rep['black_frames_after_switch_on'] = int((mean[lit] < 6).sum())
    # frozen: compare frames after a small blur, so film grain alone does not count as movement
    small = f.reshape(len(f), f.shape[1] // 4, 4, f.shape[2] // 4, 4).mean((2, 4))
    d = np.abs(np.diff(small, axis=0)).mean(axis=(1, 2))
    rep['least_change_between_frames'] = {'frame': int(np.argmin(d)), 'mean_abs_difference': round(float(d.min()), 4)}
    rep['frozen_frame_pairs'] = int((d < 0.02).sum())
    rep['largest_change_between_frames'] = {'frame': int(np.argmax(d[12:]) + 12), 'mean_abs_difference': round(float(d[12:].max()), 2)}
    rep['sudden_changes'] = spikes(d, fps)
    if a:
        rep['loudness'] = loudness(path)
    for name, (t0, t1, step) in STRIPS.items():
        n0, n1 = int(round(t0 * fps)), int(round(t1 * fps))
        sheet([still(path, n / fps, 384) for n in range(n0, n1 + 1, step)], 6, os.path.join(out, 'strip_%s.jpg' % name))
    sheet([still(path, t, 640) for t in KEY_TIMES], 4, os.path.join(out, 'key_frames.jpg'))
    sheet([still(path, t, 412) for t in PHONE_TIMES], 5, os.path.join(out, 'phone_412px.png'))
    sheet([still(path, 0.5 + i, 384) for i in range(20)], 5, os.path.join(out, 'every_second.jpg'))
    json.dump(rep, open(os.path.join(out, 'qc.json'), 'w'), indent=1)
    print(json.dumps(rep, indent=1))
