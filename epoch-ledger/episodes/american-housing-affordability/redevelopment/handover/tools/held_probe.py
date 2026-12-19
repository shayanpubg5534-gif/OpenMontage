"""How much does the picture change over half a second, with grain averaged away? Calibration for the QC's held-picture measure."""
import subprocess
import sys

import numpy as np

W, H = 320, 180
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-vf', 'scale=%d:%d:flags=area,format=gray' % (W, H), '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
S = []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H:
        break
    S.append(np.frombuffer(b, np.uint8).astype(np.float32).reshape(45, 4, 80, 4).mean(axis=(1, 3)))
S = np.asarray(S)
e = np.abs(S[15:] - S[:-15]).mean(axis=(1, 2))
np.save(sys.argv[2], e)
print(len(S), 'frames; half-second change: p5 %.3f p25 %.3f median %.3f p75 %.3f' % tuple(np.percentile(e, [5, 25, 50, 75])))
for s in range(0, len(e), 15):
    print('%5.1f s  %.3f' % (s / 30.0, float(e[s:s + 15].mean())), end='   ' if (s // 15) % 4 != 3 else '\n')
print()
