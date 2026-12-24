#!/usr/bin/env python3
"""One complete 1440p MP4 small enough to send in a chat as a single file (410 MB): no joining on the phone.

The chat accepts at most 400 MiB (419 MB) for one file: a 490 MB film was refused on December 24, 2026.

The whole film from the upload edition, two-pass H.264 High (preset slow) at the bitrate that gives the wanted size, the
film mix encoded again from its FLAC as AAC 192k. Checked (frames, size, rate, loudness, sync against the mix), backed up.
The upload edition keeps more of the paper texture and stays the better file for YouTube.

    FILM_OUT=/dev/shm/w/filmC FILM_MIX=/dev/shm/w/snd3/EP006_film_mix.flac python3 tools/single_edition.py [MEGABYTES] [--stats]

--stats: use the first pass already on disk (it serves any size), which saves about a third of the time.
"""
import json
import os
import subprocess
import sys

import upload_edition as U
import numpy as np

MB = float(next((a for a in sys.argv[1:] if a[0] != '-'), 410))
NAME = 'EP006_film_1440p_single_%dMB.mp4' % MB
REMOTE = os.path.dirname(U.REMOTE) + '/' + NAME
AUDIO = 192


def pcm(p, at, dur):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % at, '-t', '%.3f' % dur, '-i', p, '-f', 'f32le', '-ac', '1', '-ar', '48000', '-'],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32)


def lag(p, at):
    """Samples by which the file's sound trails the film mix around `at` seconds (0 is exact)."""
    x, y = pcm(p, at, 15), pcm(U.MIX, at - 0.5, 16)
    n = 1 << int(np.ceil(np.log2(len(x) + len(y))))
    c = np.fft.irfft(np.fft.rfft(y, n) * np.conj(np.fft.rfft(x, n)), n)
    return int(np.argmax(c[:len(y)])) - 24000


def main():
    src, out = os.path.join(U.OUT, U.NAME), os.path.join(U.OUT, NAME)
    dur = U.N / 30.0
    kbit = int((MB * 8e6 / dur - AUDIO * 1000) / 1000 * 0.995)
    log = os.path.join(U.W, 'twopass')
    os.makedirs(U.W, exist_ok=True)
    v = ['-c:v', 'libx264', '-preset', 'slow', '-b:v', '%dk' % kbit, '-maxrate', '14M', '-bufsize', '28M', '-profile:v', 'high', '-level', '5.1',
         '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-g', '120', '-aq-mode', '3'] + U.COLOR
    if not os.path.exists(out):
        if '--stats' not in sys.argv or not os.path.exists(log + '-0.log'):
            U.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:v'] + v + ['-pass', '1', '-passlogfile', log, '-f', 'null', '-'])
        U.say('second pass at %d kbit/s' % kbit)
        U.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-i', U.MIX, '-map', '0:v', '-map', '1:a'] + v +
              ['-pass', '2', '-passlogfile', log, '-c:a', 'aac', '-b:a', '%dk' % AUDIO, '-ar', '48000', '-shortest', '-movflags', '+faststart',
               '-metadata', 'title=The Epoch Ledger, Episode 006: Why buying a house in America got so hard (1440p)', out + '.part.mp4'])
        os.replace(out + '.part.mp4', out)
    p = U.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
               'stream=nb_read_packets,width,height,r_frame_rate:format=duration', '-of', 'json', out])
    info = json.loads(p.stdout)
    st = info['streams'][0]
    lo = U.run(['ffmpeg', '-hide_banner', '-nostats', '-i', out, '-map', '0:a', '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
    t = lo[lo.rfind('Summary:'):]
    rec = {'file': NAME, 'bytes': os.path.getsize(out), 'sha256': U.sha(out), 'frames': int(st['nb_read_packets']), 'width': st['width'],
           'height': st['height'], 'fps': 30, 'duration_s': float(info['format']['duration']), 'video': 'H.264 High, two passes, %d kbit/s' % kbit,
           'audio': 'AAC %dk 48 kHz, the film mix' % AUDIO, 'vault': REMOTE,
           'loudness': {'integrated_lufs': float(t.split('I:')[1].split('LUFS')[0]), 'true_peak_dbtp': float(t.split('Peak:')[1].split('dBFS')[0])},
           'sync_lag_samples': {str(a): lag(out, a) for a in (60, 500, 900)}}
    rec['checks_ok'] = rec['frames'] == U.N and (rec['width'], rec['height']) == (2560, 1440) and st['r_frame_rate'] == '30/1'
    r = subprocess.run(['python3', U.VAULT, 'put-big', out, REMOTE, '-m', 'EP006 single-file edition (1440p, one MP4)'], capture_output=True, text=True)
    rec['vault_put_rc'] = r.returncode
    json.dump(rec, open(os.path.join(U.OUT, 'SINGLE_EDITION.json'), 'w'), indent=1)
    U.say('single edition: %.1f MB, %s' % (rec['bytes'] / 1e6, json.dumps(rec)))
    return 0 if rec['checks_ok'] and r.returncode == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
