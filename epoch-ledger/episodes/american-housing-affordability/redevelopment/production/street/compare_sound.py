#!/usr/bin/env python3
"""The listening comparison of December 22, 2026: each passage three times over one picture (the delivered one).

    compare_sound.py OUT.mp4          1 as delivered, 2 revised, 3 without footsteps
"""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'fonts')
SR, FPS, T3 = 48000, 30, 11618 / 30
W = '/dev/shm/w/'
OLD = [(W + 'film/film_mix.flac', 0.0), (W + 'coord/snd/mix.flac', T3)]
NEW = [(W + 'snd2/film_ab.flac', 0.0), (W + 'snd2/fB/mix.flac', T3)]
NONE = [(W + 'snd2/film_abN.flac', 0.0), (W + 'snd2/fN/mix.flac', T3)]
#      label                                          picture                  its first frame  from    to
PASS = [('Chapter 1, 0:54. The couple walk up',        W + 'film/a.mp4',       0,     53.6, 60.9),
        ('Chapter 3, Part 1 at 0:04. The two walls',   W + 'coord/out/p1.mp4', 11618, 390.9, 397.6),
        ('Chapter 4, Part 1 at 2:00. Buyers in the street', W + 'coord/out/p1.mp4', 11618, 506.6, 513.2),
        ('Chapter 5, Part 2 at 0:36. The five decades', W + 'coord/out/p2.mp4', 19446, 683.6, 689.8),
        ('Chapter 6, Part 3 at 1:18. The walk to the door', W + 'coord/out/p3.mp4', 25789, 937.2, 946.2)]
VERS = [('1  AS DELIVERED', OLD, (238, 170, 92)), ('2  REVISED', NEW, (120, 220, 190)), ('3  NO FOOTSTEPS', NONE, (190, 200, 225))]


def audio(src, a, b):
    p, t0 = src[1] if a >= T3 else src[0]
    x = sf.read(p, start=int(round((a - t0) * SR)), frames=int(round((b - a) * SR)), dtype='float32', always_2d=True)[0]
    k = int(0.12 * SR)
    u = np.linspace(0, 1, k, dtype=np.float32)[:, None]
    x[:k] *= u
    x[-k:] *= u[::-1]
    return x


def snap(a, b):
    """Move both ends to the quietest moment of the delivered sound within 0.45 s, so no word is cut."""
    r = []
    for q in (a, b):
        p, t0 = OLD[1] if a >= T3 else OLD[0]
        x = sf.read(p, start=int((q - 0.45 - t0) * SR), frames=int(0.9 * SR), dtype='float32', always_2d=True)[0].mean(1)
        n = 2400
        e = [float((x[i:i + n] ** 2).mean()) for i in range(0, len(x) - n, 480)]
        r.append(round((q - 0.45 + (int(np.argmin(e)) * 480 + n / 2) / SR) * FPS) / FPS)
    return r


def main():
    out = sys.argv[1]
    tmp = out + '.d'
    os.makedirs(tmp, exist_ok=True)
    big, mid = (ImageFont.truetype(os.path.join(FONTS, f), s) for f, s in (('Inter-SemiBold.otf', 54), ('Inter-Medium.otf', 38)))
    parts, sound = [], []
    for i, (lab, pic, f0, a, b) in enumerate(PASS):
        a, b = snap(a, b)
        nf = int(round((b - a) * FPS))
        for j, (name, src, col) in enumerate(VERS):
            im = Image.new('RGB', (1920, 1080), (13, 17, 27))
            d = ImageDraw.Draw(im)
            d.text((160, 925), name, font=big, fill=col)
            d.text((160, 1000), lab, font=mid, fill=(214, 218, 228))
            for k in range(3):
                d.ellipse((1640 + k * 52, 940, 1666 + k * 52, 966), fill=col if k == j else (52, 60, 80))
            card = os.path.join(tmp, 'c%d%d.png' % (i, j))
            im.save(card)
            v = os.path.join(tmp, 'v%d%d.mp4' % (i, j))
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.4f' % (a - f0 / FPS + 0.002), '-i', pic, '-loop', '1', '-framerate', '30', '-i', card, '-filter_complex',
                            '[0:v]scale=1600:900:flags=lanczos[p];[1:v][p]overlay=160:0:shortest=1,format=yuv420p[v]', '-map', '[v]', '-an', '-frames:v', str(nf), '-r', '30',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-threads', '2', v], check=True)
            parts.append(v)
            x = audio(src, a, b)
            sound.append(np.pad(x[:nf * SR // FPS], ((0, max(0, nf * SR // FPS - len(x))), (0, 0))))
        print(lab, a, b, flush=True)
    sf.write(os.path.join(tmp, 's.wav'), np.concatenate(sound), SR, subtype='PCM_24')
    with open(os.path.join(tmp, 'l.txt'), 'w') as f:
        f.writelines("file '%s'\n" % p for p in parts)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', os.path.join(tmp, 'l.txt'), '-i', os.path.join(tmp, 's.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k',
                    '-movflags', '+faststart', out], check=True)


if __name__ == '__main__':
    main()
