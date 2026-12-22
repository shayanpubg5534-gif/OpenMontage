#!/usr/bin/env python3
"""compare_cut.py OLD.mp4 NEW.mp4 OLD.flac NEW.flac OUT.mp4 T0 T1: one cut before and after its correction, twice, normal speed.

OLD.mp4 starts at film second 220.87, NEW.mp4 at T0; both sounds start at film second 0."""
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from compare_ending import X264, ff, pill     # noqa: E402

AMB, MINT = (238, 178, 104), (128, 224, 196)

old, new, sa, sb, out, t0, t1 = sys.argv[1:]
f0, f1 = round(float(t0) * 30), round(float(t1) * 30)
n, d = f1 - f0, out + '.d'
os.makedirs(d, exist_ok=True)
q = lambda s: os.path.join(d, s)
X = []
for i, (src, first, lab, col, snd) in enumerate(((old, f0 - round(220.87 * 30), 'BEFORE', AMB, sa), (new, 0, 'NOW', MINT, sb))):
    pill(q('%d.png' % i), [(lab, 1660, 40, col)])
    ff('-i', src, '-i', q('%d.png' % i), '-filter_complex', "[0:v]select='between(n,%d,%d)',setpts=N/30/TB,scale=1920:1080[a];[a][1:v]overlay[v]" % (first, first + n - 1),
       '-map', '[v]', '-frames:v', n, *X264, q('%d.mp4' % i))
    x = sf.read(snd, start=f0 * 1600, frames=n * 1600, dtype='float32', always_2d=True)[0]
    u = np.linspace(0, 1, 2400, dtype=np.float32)[:, None]
    x[:2400] *= u
    x[-2400:] *= u[::-1]
    X.append(x)
sf.write(q('s.wav'), np.concatenate(X * 2), 48000, subtype='PCM_24')
open(q('l.txt'), 'w').writelines("file '%s'\n" % q('%d.mp4' % i) for i in (0, 1, 0, 1))
ff('-f', 'concat', '-safe', 0, '-i', q('l.txt'), '-i', q('s.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out)
