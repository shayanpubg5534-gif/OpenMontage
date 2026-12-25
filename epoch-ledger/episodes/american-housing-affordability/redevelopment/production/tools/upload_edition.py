#!/usr/bin/env python3
"""The upload edition of EP006: one continuous MP4 of the whole film (2560 x 1440, 30 fps, H.264 High, up to 16 Mbit/s,
YouTube's figure for 1440p30, the film mix as AAC 320k), built from the captioned master's segments one at a time (each
restored from the vault, its SHA-256 compared with the one written when it was encoded, encoded, removed), joined by
stream copy, with the film mix encoded once over the whole length. The restore is also the byte-for-byte check of the
whole master: RESTORE_CHECK.json lists every segment. Then it
is checked (frames, size, duration, loudness) and backed up in the vault; with --parts it is also cut into byte parts under
90 MB, which join with one command (ANDROID_ACCESS.md). The master stays the full-quality original.

    FILM_OUT=/dev/shm/w/filmC FILM_MIX=/dev/shm/w/snd3/EP006_film_mix.flac python3 tools/upload_edition.py [--pieces]

With --pieces it stops after encoding: look at the pieces first (the joined file copies them unchanged), correct what needs
correcting one segment at a time, then run it again without the flag.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time

PROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get('FILM_OUT', '/dev/shm/w/filmC')
W = os.path.join(OUT, 'upload')
MIX = os.environ.get('FILM_MIX', '/dev/shm/w/snd3/EP006_film_mix.flac')
VAULT = os.path.join(PROD, 'tools', 'vault.py')
NAME = 'EP006_film_1440p_upload.mp4'
REMOTE = 'ep006-housing/redevelopment/%s/upload_1440p%s/' % (os.environ.get('FILM_PASS', 'finalD'), os.environ.get('UPLOAD_TAKE', '')) + NAME      # a corrected edition gets its own folder
PART = 88_000_000
N = 29631
# film frames kept at full size while each restored master segment is at hand (review, and the reference set of the standards)
STILLS = [555, 700, 1740, 2940, 3900, 5580, 7767, 9087, 13599, 14439, 17661, 19221, 20826, 23500, 25280, 28724, 29004, 29204, 29415]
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


def stills(src, name):
    """Native frames of a restored segment as JPEG (quality 95, full color), decoded with the film's own BT.709 matrix."""
    from PIL import Image
    a, b = (int(x) for x in re.search(r'_f(\d+)-(\d+)', name).groups())
    d = os.path.join(OUT, 'stills')
    os.makedirs(d, exist_ok=True)
    for f in (x for x in STILLS if a <= x <= b):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.4f' % max(0, (f - a - 0.5) / 30), '-i', src, '-frames:v', '1', '-vf',
                            'scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24', '-f', 'rawvideo', '-'],
                           capture_output=True, check=True)
        Image.frombytes('RGB', (2560, 1440), r.stdout).save(
            os.path.join(d, 'EP006_native_f%05d_%02dm%02ds.jpg' % (f, f // 1800, f // 30 % 60)), quality=95, subsampling=0)


def main():
    os.makedirs(W, exist_ok=True)
    segs = json.load(open(os.path.join(OUT, 'MASTER_SEGMENTS.json')))['segments']
    pieces, back = [], {}
    bp = os.path.join(OUT, 'RESTORE_CHECK.json')
    if os.path.exists(bp):
        back = json.load(open(bp))
    for s in segs:
        piece = os.path.join(W, s['name'].replace('.mkv', '.mp4'))
        pieces.append(piece)
        if os.path.exists(piece):
            continue
        src = os.path.join(W, s['name'])
        run(['python3', VAULT, 'restore', s['vault'], src])
        got = sha(src)
        if got != s['sha256'] or os.path.getsize(src) != s['bytes']:
            raise SystemExit('restored %s differs from the encoded one' % s['name'])
        back[s['name']] = {'vault': s['vault'], 'bytes': s['bytes'], 'sha256_encoded': s['sha256'], 'sha256_restored': got, 'identical': True,
                           'checked': time.strftime('%F %T')}
        json.dump(back, open(bp, 'w'), indent=1)
        stills(src, s['name'])
        t0 = time.time()
        run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:v', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
             '-maxrate', '16M', '-bufsize', '32M', '-profile:v', 'high', '-level', '5.1', '-pix_fmt', 'yuv420p', '-color_range', 'tv',
             '-g', '60', '-keyint_min', '60', '-sc_threshold', '0'] + COLOR + [piece + '.part.mp4'])
        os.replace(piece + '.part.mp4', piece)
        os.remove(src)
        say('%s: %.1f MB in %.0f s' % (os.path.basename(piece), os.path.getsize(piece) / 1e6, time.time() - t0))
    if '--pieces' in sys.argv:                                # keep the encoded pieces for viewing; a later run without the flag joins them
        say('%d pieces encoded' % len(pieces))
        return 0
    lst = os.path.join(W, 'pieces.txt')
    open(lst, 'w').write(''.join("file '%s'\n" % p for p in pieces))
    final = os.path.join(OUT, NAME)
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', MIX, '-map', '0:v', '-map', '1:a',
         '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-shortest', '-movflags', '+faststart',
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
           'video': 'H.264 High, CRF 19 capped at 16 Mbit/s, closed 2 s GOPs', 'audio': 'AAC 320k 48 kHz, the film mix',
           'loudness': {'integrated_lufs': lufs, 'true_peak_dbtp': tp}, 'checks_ok': ok, 'vault': REMOTE}
    if not ok:
        raise SystemExit('upload edition failed its checks: %s' % rec)
    say('upload edition: %.1f MB, %d frames, %.1f LUFS, %.1f dBTP' % (rec['bytes'] / 1e6, rec['frames'], lufs, tp))
    for x in pieces + [lst]:                                  # the joined file has passed its checks
        os.remove(x)
    r = subprocess.run(['python3', VAULT, 'put-big', final, REMOTE, '-m', 'EP006 upload edition (one continuous 1440p MP4)'],
                       capture_output=True, text=True)
    rec['vault_put_rc'] = r.returncode
    say('vault put rc %d' % r.returncode)
    parts, k = [], 0
    with open(final, 'rb') as f:
        while '--parts' in sys.argv:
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
    say('%d parts written' % len(parts))
    return 0 if r.returncode == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
