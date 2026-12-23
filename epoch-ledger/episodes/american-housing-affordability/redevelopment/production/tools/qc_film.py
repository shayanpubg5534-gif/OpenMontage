#!/usr/bin/env python3
"""Checks of the finished film (assemble_final.py's output) -> qc/film_qc.json, and review sheets.

    qc_film.py check      segments (frames, size, rate, join tests, verified backups), phone parts (frames, size, under
                          90 MB), loudness and true peak of each phone part, audio sync against the film mix (cross-
                          correlation), black and frozen stretches, restore checks (SHA-256 of what the repository serves)
    qc_film.py sheets     contact sheets from the phone parts, one frame every 8 s, 24 to a sheet -> qc/film_sheet_N.jpg
    qc_film.py transients one- and two-frame pops, top 30 -> qc/film_transients.json
    qc_film.py frames F1,F2,... OUT.jpg   each flagged frame with its neighbours
"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import assemble_final as A          # noqa: E402  (sets the final film's parts, folders and sources)
F = A.F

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
        'verified_backups': sum(1 for s in segs if man.get(prog['segments'].get(s, {}).get('vault', F.VM + '/' + s), {}).get('verified')),
        'bytes': sum(g['bytes'] for g in got if g)}
    for part in F.PARTS:
        name, a, b, label = part
        p = os.path.join(F.OUT, 'EP006_review_1080p_%s.mp4' % name)
        info = dict(prog['parts'].get(name, {}))
        info['frames_expected'] = b - a + 1
        info['loudness'] = ebur(p)
        info['sync_lag_samples'] = sync(part)
        info.update(blackfreeze(p))
        info['backup'] = bool(man.get(info.get('vault', F.VR + '/' + os.path.basename(p)), {}).get('verified'))
        rep['parts'][name] = info
        print(name, json.dumps(info))
    seg_rel = [prog['segments'][s].get('vault', F.VM + '/' + s) for s in (segs[0], segs[len(segs) // 2], segs[-1])]
    rep['restore_checks'] = [restore_check(r) for r in seg_rel] + \
                            [restore_check(prog['parts'].get(p[0], {}).get('vault', F.VR + '/EP006_review_1080p_%s.mp4' % p[0])) for p in F.PARTS]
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


def transients(top=30):
    """One- and two-frame pops: per block of a 10 x 10 grid on a 192 x 108 gray decode, a block that differs from the frame
    before while the frames on either side agree with each other. Fast motion scores too; every flagged frame is looked at."""
    out = []
    for name, a, b, _ in F.PARTS:
        p = os.path.join(F.OUT, 'EP006_review_1080p_%s.mp4' % name)
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'scale=192:108,format=gray', '-f', 'rawvideo', '-'],
                             capture_output=True, check=True).stdout
        v = np.frombuffer(raw, np.uint8).reshape(-1, 108, 192).astype(np.float32)
        blk = v[:, :100, :190].reshape(len(v), 10, 10, 10, 19).mean(axis=(2, 4))
        d1 = np.abs(blk[1:-1] - blk[:-2])                      # n against n-1
        d2 = np.abs(blk[1:-1] - blk[2:])                       # n against n+1
        keep = np.abs(blk[2:] - blk[:-2])                      # n-1 against n+1
        score = (np.minimum(d1, d2) - keep).reshape(len(d1), -1).max(axis=1)
        for i in np.argsort(score)[::-1][:top]:
            out.append((float(score[i]), name, a + int(i) + 1))
    out.sort(reverse=True)
    rows = [{'score': round(sc, 1), 'part': nm, 'frame': f, 'time': '%d:%05.2f' % (f / F.FPS // 60, f / F.FPS % 60)} for sc, nm, f in out[:top]]
    json.dump(rows, open(os.path.join(QC, 'film_transients.json'), 'w'), indent=1)
    for r in rows:
        print(r)


def frames_sheet(spec, out):
    """Neighbours of flagged frames, for a look: spec 'F1,F2,...' (film frames); each row is F-1, F, F+1 at 480 px."""
    from PIL import Image
    fs = [int(x) for x in spec.split(',')]
    grid = Image.new('RGB', (3 * 480, len(fs) * 270))
    for r, f in enumerate(fs):
        name, a = next((n, a) for n, a, b, _ in F.PARTS if a <= f <= b)
        p = os.path.join(F.OUT, 'EP006_review_1080p_%s.mp4' % name)
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % max(0, (f - a - 3) / F.FPS), '-i', p, '-vf', 'scale=480:270',
                              '-frames:v', '7', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
        ims = np.frombuffer(raw, np.uint8).reshape(-1, 270, 480, 3)
        k = min(3, f - a) if f - a < 3 else 3
        for c, j in enumerate((k - 1, k, k + 1)):
            if 0 <= j < len(ims):
                grid.paste(Image.fromarray(ims[j]), (c * 480, r * 270))
    grid.save(out, quality=85)


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'frames':
        frames_sheet(sys.argv[2], sys.argv[3])
    else:
        {'check': check, 'sheets': sheets, 'transients': transients}[cmd]()
