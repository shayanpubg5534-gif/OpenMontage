#!/usr/bin/env python3
"""Full-resolution 2560 x 1440 review frames of section A, straight from the verified chunks.

Each frame is decoded from its chunk (OUT/work/2560x1440/chunk_NNNN.mp4) and gets its tags and captions drawn exactly
as assemble_a.py draws them for the master (tags.draw, then captions.draw at 52 px scaled to the frame width). Used
when the captioned master is not on disk; the picture is the master's before its CRF 14 encode.

    native_frames_a.py OUTDIR TAG T [T ...]      -> OUTDIR/EP006_sectionA_TAG_native1440_tT.jpg (JPEG quality 95)
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import assemble_a as A             # noqa: E402  (sets the caption pages as the master has them)
import captions                    # noqa: E402
import common                      # noqa: E402
import section_a                   # noqa: E402
import tags                        # noqa: E402


def frame(n):
    a = n - n % section_a.CHUNK
    k = n - a
    p = os.path.join(A.CH, 'chunk_%04d.mp4' % a)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'select=eq(n\\,%d)' % k, '-frames:v', '1', '-f', 'rawvideo',
                          '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    assert len(raw) == A.W * A.H * 3, (n, len(raw))
    return np.frombuffer(raw, np.uint8).reshape(A.H, A.W, 3)


def main(out, tag, ts):
    os.makedirs(out, exist_ok=True)
    for s in ts:
        n = int(round(float(s) * common.FPS))
        t = n / common.FPS                       # the frame's own time, as the assembly uses it
        a = captions.draw(tags.draw(frame(n).copy(), t), t, A.CAP_PX)
        p = os.path.join(out, 'EP006_sectionA_%s_native1440_t%s.jpg' % (tag, s))
        Image.fromarray(np.ascontiguousarray(a)).save(p, quality=95)
        print('frame %d (%.3f s) -> %s' % (n, t, p))


if __name__ == '__main__':
    if len(sys.argv) < 4:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
