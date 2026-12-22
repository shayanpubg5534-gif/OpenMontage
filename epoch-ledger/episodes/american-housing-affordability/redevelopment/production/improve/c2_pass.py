#!/usr/bin/env python3
"""The corrected Chapter 2 passage at native 1440p, with the readable tag and caption styles.

    c2_pass.py I N OUT.mp4 T0 T1 [W H]      part I of N of film seconds T0 to T1
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for p in (os.path.dirname(PROD), os.path.join(PROD, 'ch1'), os.path.join(PROD, 'opening'), os.path.join(PROD, 'b'), PROD):
    sys.path.insert(0, p)
import numpy as np                 # noqa: E402
import captions                    # noqa: E402
import common                      # noqa: E402
import section_b                   # noqa: E402
import tags                        # noqa: E402

captions.LAST, captions._P, captions.READABLE = 1e9, None, True
tags.READABLE = True
tags.TAGS = list(section_b.TAGS)
tags.GRADE.update(section_b.GRADE)

i, n, out, t0, t1 = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
W, H = (int(sys.argv[6]), int(sys.argv[7])) if len(sys.argv) > 7 else (2560, 1440)
f0, f1 = int(round(t0 * 30)), int(round(t1 * 30))
a, b = f0 + (f1 - f0) * i // n, f0 + (f1 - f0) * (i + 1) // n
from b import c2                   # noqa: E402
sc = c2.Scene(W, H)
enc = common.Encoder(out, W, H, 30, crf=12, preset='medium')
for f in range(a, b):
    im = tags.draw(sc.frame(f), f / 30.0)
    enc.write(np.ascontiguousarray(captions.draw(im, f / 30.0, 52)))
print('frames', a, b - 1, 'rc', enc.close())
