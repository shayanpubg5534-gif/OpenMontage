#!/usr/bin/env python3
"""Checks of the finished film (assemble_film.py's output) -> qc/film_qc.json, and review sheets.

    qc_film.py check      segments (frames, size, rate, join tests, verified backups), phone parts (frames, size, under
                          90 MB), loudness and true peak of each phone part, audio sync against the film mix (cross-
                          correlation), black and frozen stretches, restore checks (SHA-256 of what the repository serves)
    qc_film.py sheets     contact sheets from the phone parts, one frame every 8 s, 24 to a sheet -> qc/film_sheet_N.jpg
"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import assemble_film as F          # noqa: E402

QC = os.path.join(PROD, 'qc')
SR = 48000


def ebur(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    t = r[r.rfind('Summary:'):]
    return {'integrated_lufs': float(t.split('I:')[1].split('LUFS')[0]), 'true_peak_dbtp': float(t.split('Peak:')[1].split('dBFS')[0])}


def pcm(args):
    raw = subprocess.run(['ffmpeg', '-v', 'error', *args, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def sync(part):
    """Lag of the phone part's sound against the film mix, from a 20 s stretch in the middle (samples; 0 is exact)."""
    name, a, b, _ = part
    p = os.path.join(F.OUT, 'EP006_review_1080p_%s.mp4' % name)
    mid = (b - a + 1) / F.FPS / 2
    x = pcm(['-ss', '%.3f' % (mid - 10), '-t', '20', '-i', p])
    y = pcm(['-ss', '%.3f' % (a / F.FPS + mid - 10.5), '-t', '21', '-i', F.MIX])
    n = 1 << int(np.ceil(np.log2(len(x) + len(y))))
    c = np.fft.irfft(np.fft.rfft(y, n) * np.conj(np.fft.rfft(x, n)), n)
    lag = int(np.argmax(c[:len(y)])) - int(0.5 * SR)
    return lag


def blackfreeze(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-vf', 'blackdetect=d=0.4:pix_th=0.06,freezedetect=n=0.002:d=6',
                        '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    black = [l.split('black_start:')[1].split()[0] + '+' + l.split('black_duration:')[1].split()[0] for l in r.splitlines() if 'black_start' in l]
    freeze = [l.split('freeze_start:')[1].strip() for l in r.splitlines() if 'freeze_start' in l]
    return {'black': black, 'frozen_6s_or_more_starts': freeze}


def restore_check(rel):
    r = subprocess.run([sys.executable, os.path.join(HERE, 'restore_check.py'), rel], capture_output=True, text=True)
    return {'rel': rel, 'ok': r.returncode == 0, 'out': (r.stdout + r.stderr).strip().splitlines()[-1:]}


def check():
    prog = F.Prog().d
    rep = {'segments': {}, 'parts': {}}
    segs = [F.seg_name(s) for p in F.PARTS for s in F.segments_of(p)]
    got = [prog['segments'].get(s) for s in segs]
    man = F.manifest()['files']
    rep['segments'] = {
        'count': len(segs), 'all_present': all(got), 'frames': sum(g['frames'] for g in got if g),
        'frames_expected': F.N, 'all_2560x1440_30fps': all(g and (g['width'], g['height'], g['fps']) == (2560, 1440, 30) for g in got),
        'join_tests_ok': sum(1 for g in got if g and g.get('join_test_with_previous') == 'ok'),
        'verified_backups': sum(1 for s in segs if man.get(F.VM + '/' + s, {}).get('verified')),
        'bytes': sum(g['bytes'] for g in got if g)}
    for part in F.PARTS:
        name, a, b, label = part
        p = os.path.join(F.OUT, 'EP006_review_1080p_%s.mp4' % name)
        info = dict(prog['parts'].get(name, {}))
        info['frames_expected'] = b - a + 1
        info['loudness'] = ebur(p)
        info['sync_lag_samples'] = sync(part)
        info.update(blackfreeze(p))
        info['backup'] = bool(man.get(F.VR + '/' + os.path.basename(p), {}).get('verified'))
        rep['parts'][name] = info
        print(name, json.dumps(info))
    rep['restore_checks'] = [restore_check(F.VM + '/' + segs[0]), restore_check(F.VM + '/' + segs[len(segs) // 2])] + \
                            [restore_check(F.VR + '/EP006_review_1080p_%s.mp4' % p[0]) for p in F.PARTS]
    print(json.dumps(rep['segments']))
    print([r['ok'] for r in rep['restore_checks']])
    json.dump(rep, open(os.path.join(QC, 'film_qc.json'), 'w'), indent=1)


def sheets(step=8.0, per=24, cols=6):
    from PIL import Image, ImageDraw
    shots = []
    for name, a, b, _ in F.PARTS:
        p = os.path.join(F.OUT, 'EP006_review_1080p_%s.mp4' % name)
        t = a / F.FPS + step / 2
        while t < (b + 1) / F.FPS:
            shots.append((t, p, t - a / F.FPS))
            t += step
    k = 0
    for i in range(0, len(shots), per):
        grid = Image.new('RGB', (cols * 320, -(-min(per, len(shots) - i) // cols) * 196), (20, 20, 20))
        for j, (t, p, lt) in enumerate(shots[i:i + per]):
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % lt, '-i', p, '-frames:v', '1', '-vf', 'scale=320:180', '-f', 'rawvideo',
                                  '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
            im = Image.frombytes('RGB', (320, 180), raw)
            x, y = (j % cols) * 320, (j // cols) * 196
            grid.paste(im, (x, y))
            ImageDraw.Draw(grid).text((x + 4, y + 182), '%d:%04.1f' % (t // 60, t % 60), fill=(230, 230, 230))
        k += 1
        grid.save(os.path.join(QC, 'film_sheet_%d.jpg' % k), quality=82)
    print(k, 'sheets')


if __name__ == '__main__':
    {'check': check, 'sheets': sheets}[sys.argv[1]]()
