#!/usr/bin/env python3
"""Checks of an exported film, read from the exported file itself (never from phone copies or test stills).

    qc_export.py check FILE [REFERENCE] [--out REPORT.json]
        the container (codecs, profile, size, rate, color, index at the front), every frame's time stamp, a complete decode
        with its error count, black and frozen stretches, loudness and true peak, the lag of the sound against the film mix
        at twelve places, and with REFERENCE (another export of the same film) that every frame is the same frame: a missing,
        repeated or swapped frame would match its neighbor better than its own number (rule and its limits: same_frames)
    qc_export.py sheets FILE OUTDIR [--step 8]   contact sheets, one frame every 8 s, 24 to a sheet

FILM_MIX names the film mix (FLAC). Needs numpy and Pillow (PYTHONPATH=/dev/shm/pylib)."""
import json
import os
import subprocess
import sys

import numpy as np

MIX = os.environ.get('FILM_MIX', '/dev/shm/w/snd3/EP006_film_mix.flac')
N, FPS, SR = 29631, 30, 48000
TW, TH = 96, 54


def out(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def container(p):
    d = json.loads(out(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p]))
    v = next(s for s in d['streams'] if s['codec_type'] == 'video')
    a = next(s for s in d['streams'] if s['codec_type'] == 'audio')
    boxes, at, size = [], 0, os.path.getsize(p)
    with open(p, 'rb') as f:
        while at < size:
            f.seek(at)
            h = f.read(16)
            n = int.from_bytes(h[:4], 'big')
            n = int.from_bytes(h[8:16], 'big') if n == 1 else n or size - at
            boxes.append(h[4:8].decode('latin1'))
            at += n
    k = ('codec_name', 'profile', 'level', 'width', 'height', 'pix_fmt', 'r_frame_rate', 'avg_frame_rate', 'color_range', 'color_space', 'color_primaries', 'color_transfer')
    return {'bytes': size, 'duration_s': float(d['format']['duration']), 'video': {x: v.get(x) for x in k},
            'audio': {x: a.get(x) for x in ('codec_name', 'profile', 'sample_rate', 'channels', 'bit_rate', 'duration')},
            'index_at_the_front': 'moov' in boxes and boxes.index('moov') < boxes.index('mdat')}


def stamps(p):
    t = sorted(float(x.split(',')[0]) for x in out(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=pts_time', '-of', 'csv=p=0', p]).split() if x)
    d = np.diff(t)
    return {'frames': len(t), 'first': t[0], 'last': t[-1], 'gaps_other_than_one_frame': int((np.abs(d - 1 / FPS) > 0.0006).sum())}


def decode(p):
    """One complete decode: errors, black and frozen stretches, and a thumbnail of every frame."""
    r = subprocess.Popen(['ffmpeg', '-hide_banner', '-nostats', '-v', 'info', '-i', p, '-an', '-vf',
                          'scale=640:360:flags=area,blackdetect=d=0.3:pix_th=0.06,freezedetect=n=0.0008:d=2,scale=%d:%d:flags=area,format=gray16le' % (TW, TH),
                          '-f', 'rawvideo', '-'], stdout=subprocess.PIPE, stderr=open(p + '.qc.log', 'w'))
    v = np.frombuffer(r.stdout.read(), np.uint16).reshape(-1, TH, TW).astype(np.float32) / 257
    r.wait()
    log = open(p + '.qc.log').read()
    os.remove(p + '.qc.log')
    L = log.splitlines()
    sec = lambda l, k: float(l.split(k)[1].split()[0])
    return v, {'exit_code': r.returncode, 'frames_decoded': len(v),
               'decoder_errors': sum(1 for l in L if any(w in l.lower() for w in ('error', 'corrupt', 'invalid', 'missing picture', 'concealing'))),
               'black': [[round(sec(l, 'black_start:'), 2), round(sec(l, 'black_duration:'), 2)] for l in L if 'black_start:' in l],
               'still_2s_or_more': [[round(sec(l, 'freeze_start:'), 2)] for l in L if 'freeze_start:' in l]}


def sound(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    t = r[r.rfind('Summary:'):]
    pcm = lambda q, at, dur: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % at, '-t', '%.3f' % dur, '-i', q, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                                                          capture_output=True, check=True).stdout, np.float32)
    lags, cor = {}, {}
    for at in (5, 90, 175, 260, 345, 430, 515, 600, 685, 770, 855, 940):
        x, y = pcm(p, at, 15), pcm(MIX, at - 0.5, 16)
        n = 1 << int(np.ceil(np.log2(len(x) + len(y))))
        c = np.fft.irfft(np.fft.rfft(y, n) * np.conj(np.fft.rfft(x, n)), n)
        k = int(np.argmax(c[:len(y)]))
        lags[at], cor[at] = k - SR // 2, round(float(c[k] / np.sqrt((x ** 2).sum() * (y[k:k + len(x)] ** 2).sum())), 5)
    return {'integrated_lufs': float(t.split('I:')[1].split('LUFS')[0]), 'true_peak_dbtp': float(t.split('Peak:')[1].split('dBFS')[0]),
            'lag_against_the_mix_samples': lags, 'likeness_to_the_mix': cor}


def same_frames(v, w):
    """Is every frame of v the frame of the same number in w? A frame that was dropped, repeated or swapped is as far from its own number as
    the picture moved, so a neighbor must win by more than half of that movement. Where the picture hardly moves (under STILL levels) the grain
    of a small file outweighs the movement and a neighbor can win by a hair: those frames are counted apart, and a shift that begins there shows
    in the next moving frame."""
    STILL = 0.5
    v, w = v.astype(np.float32), w.astype(np.float32)
    n = min(len(v), len(w))
    d0 = np.abs(v[1:n - 1] - w[1:n - 1]).mean((1, 2))
    dm, dp = np.abs(v[1:n - 1] - w[:n - 2]).mean((1, 2)), np.abs(v[1:n - 1] - w[2:n]).mean((1, 2))
    move, own = np.abs(w[1:n - 1] - w[:n - 2]).mean((1, 2)), np.abs(v[1:n - 1] - v[:n - 2]).mean((1, 2))
    lead = d0 - np.minimum(dm, dp)
    bad = np.where((move > STILL) & (lead > 0.5 * move))[0] + 1
    rep = np.where((move > STILL) & (own < 0.1 * move))[0] + 1
    return {'frames_compared': int(n), 'lengths': [len(v), len(w)], 'frames_that_fit_a_neighbour_better': [int(x) for x in bad[:20]], 'repeated_frames': [int(x) for x in rep[:20]],
            'mean_difference_levels': round(float(d0.mean()), 3), 'largest_difference_levels': [round(float(d0.max()), 2), int(d0.argmax()) + 1],
            'frames_with_enough_motion_to_tell': int((move > STILL).sum()), 'longest_stretch_without': int(max(np.diff(np.concatenate([[0], np.where(move > STILL)[0], [n]])))),
            'nearly_still_frames_where_grain_favors_a_neighbour': [int(((move <= STILL) & (lead > 0.05)).sum()), round(float(lead[move <= STILL].max()), 2)]}


def check(p, ref=None, rep=None):
    r = {'file': os.path.basename(p), 'container': container(p), 'time_stamps': stamps(p)}
    v, r['decode'] = decode(p)
    r['sound'] = sound(p)
    if ref:
        w, d = decode(ref)
        r['against'] = dict(same_frames(v, w), reference=os.path.basename(ref), reference_decode=d)
    c = r['container']
    r['ok'] = (c['video']['width'], c['video']['height'], c['video']['r_frame_rate']) == (2560, 1440, '30/1') and r['time_stamps']['frames'] == N \
        and r['time_stamps']['gaps_other_than_one_frame'] == 0 and r['decode']['frames_decoded'] == N and r['decode']['decoder_errors'] == 0 and r['decode']['exit_code'] == 0 \
        and max(abs(x) for x in r['sound']['lag_against_the_mix_samples'].values()) <= 48 and not (ref and (r['against']['frames_that_fit_a_neighbour_better'] or r['against']['repeated_frames']))
    print(json.dumps(r, indent=1))
    if rep:
        json.dump(r, open(rep, 'w'), indent=1)
    return 0 if r['ok'] else 1


def sheets(p, outdir, step=8.0, per=24, cols=6):
    from PIL import Image, ImageDraw
    os.makedirs(outdir, exist_ok=True)
    ts = [step / 2 + i * step for i in range(int(N / FPS / step) + 1) if step / 2 + i * step < N / FPS]
    for k in range(0, len(ts), per):
        g = Image.new('RGB', (cols * 426, -(-min(per, len(ts) - k) // cols) * 258), (20, 20, 20))
        for j, t in enumerate(ts[k:k + per]):
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % t, '-i', p, '-frames:v', '1', '-vf', 'scale=426:240:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                                 capture_output=True, check=True).stdout
            x, y = j % cols * 426, j // cols * 258
            g.paste(Image.frombytes('RGB', (426, 240), raw), (x, y))
            ImageDraw.Draw(g).text((x + 4, y + 243), '%d:%04.1f' % (t // 60, t % 60), fill=(230, 230, 230))
        g.save(os.path.join(outdir, 'film_sheet_%d.jpg' % (k // per + 1)), quality=84)


if __name__ == '__main__':
    a = sys.argv[1:]
    opt = {}
    for k in ('--out', '--step'):
        if k in a:
            i = a.index(k)
            opt[k] = a[i + 1]
            del a[i:i + 2]
    if a[0] == 'check':
        sys.exit(check(a[1], a[2] if len(a) > 2 else None, opt.get('--out')))
    sheets(a[1], a[2], float(opt.get('--step', 8)))
