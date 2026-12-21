#!/usr/bin/env python3
"""The upload edition of EP006: one continuous MP4 of the whole film for a phone (2560 x 1440, 30 fps, H.264 High,
about 12 Mbit/s, the film mix as AAC 256k), built from the captioned master's segments one at a time (each restored
from the vault, encoded, removed), joined by stream copy, with the film mix encoded once over the whole length. Then it
is checked (frames, size, duration, loudness), backed up in the vault and split into byte parts under 90 MB for
delivery; the parts join with one command (ANDROID_ACCESS.md). The master stays the full-quality original.

    FILM_OUT=/dev/shm/w/film_r3 python3 tools/upload_edition.py
"""
import hashlib
import json
import os
import subprocess
import sys
import time

PROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get('FILM_OUT', '/dev/shm/w/film_r3')
W = os.path.join(OUT, 'upload')
MIX = os.environ.get('FILM_MIX', '/dev/shm/w/sound_b/mix/film_mix.flac')
VAULT = os.path.join(PROD, 'tools', 'vault.py')
NAME = 'EP006_film_1440p_upload.mp4'
REMOTE = 'ep006-housing/redevelopment/finalB/upload_1440p/' + NAME
PART = 88_000_000
N = 28995
COLOR = ['-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709']


def say(m):
    print(time.strftime('%H:%M:%S'), m, flush=True)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit('failed: %s\n%s' % (' '.join(cmd[:6]), r.stderr[-800:]))
    return r


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def main():
    os.makedirs(W, exist_ok=True)
    segs = json.load(open(os.path.join(OUT, 'MASTER_SEGMENTS.json')))['segments']
    pieces = []
    for s in segs:
        piece = os.path.join(W, s['name'].replace('.mkv', '.mp4'))
        pieces.append(piece)
        if os.path.exists(piece):
            continue
        src = os.path.join(W, s['name'])
        run(['python3', VAULT, 'restore', s['vault'], src])
        t0 = time.time()
        run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:v', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
             '-maxrate', '12M', '-bufsize', '24M', '-profile:v', 'high', '-level', '5.1', '-pix_fmt', 'yuv420p',
             '-g', '60', '-keyint_min', '60', '-sc_threshold', '0'] + COLOR + [piece + '.part.mp4'])
        os.replace(piece + '.part.mp4', piece)
        os.remove(src)
        say('%s: %.1f MB in %.0f s' % (os.path.basename(piece), os.path.getsize(piece) / 1e6, time.time() - t0))
    lst = os.path.join(W, 'pieces.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % p for p in pieces))
    final = os.path.join(OUT, NAME)
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', MIX, '-map', '0:v', '-map', '1:a',
         '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart',
         '-metadata', 'title=The Epoch Ledger, Episode 006: Why buying a house in America got so hard (upload edition, 1440p)',
         final + '.part.mp4'])
    os.replace(final + '.part.mp4', final)
    p = run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
             'stream=nb_read_packets,width,height,r_frame_rate:format=duration', '-of', 'json', final])
    info = json.loads(p.stdout)
    st = info['streams'][0]
    lo = run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
    tail = lo.stderr[lo.stderr.rfind('Summary:'):]
    lufs = float(tail.split('I:')[1].split('LUFS')[0])
    tp = float(tail.split('Peak:')[1].split('dBFS')[0])
    ok = int(st['nb_read_packets']) == N and (st['width'], st['height']) == (2560, 1440) and st['r_frame_rate'] == '30/1'
    rec = {'file': NAME, 'bytes': os.path.getsize(final), 'sha256': sha(final), 'frames': int(st['nb_read_packets']),
           'width': st['width'], 'height': st['height'], 'fps': 30, 'duration_s': float(info['format']['duration']),
           'video': 'H.264 High, CRF 19 capped at 12 Mbit/s, closed 2 s GOPs', 'audio': 'AAC 256k 48 kHz, the film mix',
           'loudness': {'integrated_lufs': lufs, 'true_peak_dbtp': tp}, 'checks_ok': ok, 'vault': REMOTE}
    if not ok:
        raise SystemExit('upload edition failed its checks: %s' % rec)
    say('upload edition: %.1f MB, %d frames, %.1f LUFS, %.1f dBTP' % (rec['bytes'] / 1e6, rec['frames'], lufs, tp))
    r = subprocess.run(['python3', VAULT, 'put-big', final, REMOTE, '-m', 'EP006 upload edition (one continuous 1440p MP4)'],
                       capture_output=True, text=True)
    rec['vault_put_rc'] = r.returncode
    say('vault put rc %d' % r.returncode)
    parts, k = [], 0
    with open(final, 'rb') as f:
        while True:
            b = f.read(PART)
            if not b:
                break
            k += 1
            pp = os.path.join(OUT, 'parts', '%s.part%02d' % (NAME, k))
            os.makedirs(os.path.dirname(pp), exist_ok=True)
            open(pp, 'wb').write(b)
            parts.append({'name': os.path.basename(pp), 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()})
    rec['parts'] = parts
    json.dump(rec, open(os.path.join(OUT, 'UPLOAD_EDITION.json'), 'w'), indent=1)
    for pc in pieces:
        os.remove(pc)
    os.remove(lst)
    say('%d parts written; pieces removed' % len(parts))
    return 0 if r.returncode == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
