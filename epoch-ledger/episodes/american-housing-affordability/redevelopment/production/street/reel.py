#!/usr/bin/env python3
"""Changed passages in one phone file: a short title card, then the passage with the revised mix.

    reel.py PIECES_DIR MIX.flac OUT.mp4 KBPS FIRST-LAST:"TITLE|WHERE" [...]        film frames, inclusive
"""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'fonts')
sys.path[:0] = [HERE]
import preview                      # noqa: E402

SR, FPS, MIX0, CARD = 48000, 30, 11618, 45


def ff(a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + [str(v) for v in a], check=True)


def main():
    d, mix, out, kbps = sys.argv[1:5]
    enc = ['-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-b:v', kbps + 'k', '-maxrate', '%dk' % (int(kbps) * 2), '-bufsize', '%dk' % (int(kbps) * 2), '-g', '60',
           '-r', '30', '-video_track_timescale', '15360', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-threads', '3', '-an']
    tmp = out + '.d'
    os.makedirs(tmp, exist_ok=True)
    big, mid = (ImageFont.truetype(os.path.join(FONTS, f), s) for f, s in (('Inter-SemiBold.otf', 66), ('Inter-Medium.otf', 42)))
    vids, snd = [], []
    P = preview.pieces(d)
    for i, s in enumerate(sys.argv[5:]):
        r, lab = s.split(':', 1)
        a, b = (int(v) for v in r.split('-'))
        t1, t2 = lab.split('|')
        im = Image.new('RGB', (1920, 1080), (13, 17, 27))
        q = ImageDraw.Draw(im)
        q.text((960, 500), t1, font=big, fill=(255, 246, 226), anchor='mm')
        q.text((960, 590), t2, font=mid, fill=(150, 205, 200), anchor='mm')
        im.save(os.path.join(tmp, 'c%d.png' % i))
        v = os.path.join(tmp, '%02da.mp4' % i)
        ff(['-loop', 1, '-framerate', 30, '-i', os.path.join(tmp, 'c%d.png' % i), '-frames:v', CARD, *enc, v])
        vids.append(v)
        snd.append(np.zeros((CARD * SR // FPS, 2), np.float32))
        at, args, flt = a, [], []
        for x, y, p in P:
            if y < a or x > b:
                continue
            if x > at:
                raise SystemExit('gap: %d to %d' % (at, x - 1))
            m = len(args) // 2
            args += ['-i', p]
            flt.append('[%d:v]trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS[v%d]' % (m, max(x, a) - x, min(y, b) - x + 1, m))
            at = min(y, b) + 1
        if at != b + 1:
            raise SystemExit('gap at the end: %d' % at)
        n = b - a + 1
        v = os.path.join(tmp, '%02db.mp4' % i)
        ff(args + ['-filter_complex', ';'.join(flt) + ';' + ''.join('[v%d]' % k for k in range(len(flt))) + 'concat=n=%d:v=1[v]' % len(flt), '-map', '[v]', '-frames:v', n, *enc, v])
        got = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout.strip().strip(','))
        assert got == n, (got, n)
        vids.append(v)
        x = sf.read(mix, start=(a - MIX0) * SR // FPS, frames=n * SR // FPS, dtype='float32', always_2d=True)[0]
        k = int(0.10 * SR)
        u = np.linspace(0, 1, k, dtype=np.float32)[:, None]
        x[:k] *= u
        x[-k:] *= u[::-1]
        snd.append(x)
        print(t1, a, b, '%.1f s' % (n / FPS), flush=True)
    sf.write(os.path.join(tmp, 's.wav'), np.concatenate(snd), SR, subtype='PCM_24')
    with open(os.path.join(tmp, 'l.txt'), 'w') as f:
        f.writelines("file '%s'\n" % p for p in vids)
    ff(['-f', 'concat', '-safe', 0, '-i', os.path.join(tmp, 'l.txt'), '-i', os.path.join(tmp, 's.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '224k', '-movflags', '+faststart', out])


if __name__ == '__main__':
    main()
