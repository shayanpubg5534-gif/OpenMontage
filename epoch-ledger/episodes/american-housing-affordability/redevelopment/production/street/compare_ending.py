#!/usr/bin/env python3
"""The character comparison of December 22, 2026.

    compare_ending.py scene OUT.mp4     the final couple sequence: the delivered version, then the enhanced one (17.6 s)
    compare_ending.py figures OUT.mp4   one shot, one camera: the film's puppets left, the jointed figures right (twice)
"""
import glob
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'fonts')
SR, FPS, T0 = 48000, 30, 11618 / 30
W = '/dev/shm/w/'
A, B = 964.4, 973.2
X264 = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-r', '30', '-threads', '3']


def pill(path, items):
    im = Image.new('RGBA', (1920, 1080), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(os.path.join(FONTS, 'Inter-SemiBold.otf'), 40)
    for s, x, y, col in items:
        b = d.textbbox((0, 0), s, font=f)
        d.rounded_rectangle((x, y, x + b[2] + 48, y + 72), 12, fill=(12, 17, 34, 225), outline=col + (150,), width=2)
        d.text((x + 24, y + 12), s, font=f, fill=col + (255,))
    im.save(path)


def sound(p, a, b, fade=0.15):
    x = sf.read(p, start=int(round((a - T0) * SR)), frames=int(round((b - a) * SR)), dtype='float32', always_2d=True)[0]
    k = int(fade * SR)
    u = np.linspace(0, 1, k, dtype=np.float32)[:, None]
    x[:k] *= u
    x[-k:] *= u[::-1]
    return x


def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + [str(v) for v in a], check=True)


def main():
    what, out = sys.argv[1:3]
    tmp = out + '.d'
    os.makedirs(tmp, exist_ok=True)
    q = lambda n: os.path.join(tmp, n)
    AMB, MINT = (238, 178, 104), (128, 224, 196)
    if what == 'scene':
        with open(q('f.txt'), 'w') as f:
            f.writelines("file '%s'\n" % p for p in sorted(glob.glob(W + 'r2/pic/finale_0?_04.mp4')))
        n = int(round((B - A) * FPS))
        pill(q('0.png'), [('EXISTING', 48, 960, AMB)])
        pill(q('1.png'), [('ENHANCED', 48, 960, MINT)])
        ff('-ss', '%.4f' % (A - 25789 / FPS + 0.002), '-i', W + 'coord/out/p3.mp4', '-i', q('0.png'), '-filter_complex', '[0:v][1:v]overlay[v]', '-map', '[v]', '-frames:v', n, *X264, q('0.mp4'))
        k = int(round(A * FPS)) - 28789
        ff('-f', 'concat', '-safe', 0, '-i', q('f.txt'), '-i', q('1.png'), '-filter_complex', "[0:v]select='between(n,%d,%d)',setpts=N/30/TB[a];[a][1:v]overlay[v]" % (k, k + n - 1), '-map', '[v]', '-frames:v', n, *X264, q('1.mp4'))
        snd = np.concatenate([sound(W + 'coord/snd/mix.flac', A, B), sound(W + 'snd2/fB/mix.flac', A, B)])
        parts = ['0.mp4', '1.mp4']
    else:
        pill(q('s.png'), [('EXISTING FIGURES', 40, 968, AMB), ('ENHANCED FIGURES', 1000, 968, MINT)])
        ff('-i', W + 'r2/old.mp4', '-i', W + 'r2/new.mp4', '-i', q('s.png'), '-filter_complex',
           '[0:v]crop=956:1080:474:0[a];[1:v]crop=956:1080:474:0[b];[a]pad=964:1080:0:0:color=0x10141f[c];[c][b]hstack[d];[d][2:v]overlay[v]', '-map', '[v]', *X264, q('0.mp4'))
        n = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', q('0.mp4')], capture_output=True, text=True).stdout.strip().strip(','))
        snd = sound(W + 'snd2/fB/music.flac', 975.75, 975.75 + 2 * n / FPS)
        parts = ['0.mp4', '0.mp4']
    sf.write(q('s.wav'), snd, SR, subtype='PCM_24')
    with open(q('l.txt'), 'w') as f:
        f.writelines("file '%s'\n" % q(p) for p in parts)
    ff('-f', 'concat', '-safe', 0, '-i', q('l.txt'), '-i', q('s.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out)


if __name__ == '__main__':
    main()
