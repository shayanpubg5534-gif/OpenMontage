#!/usr/bin/env python3
"""check_color.py VIDEO FRAME_NUMBER DRAWN.png : are the colors in the file the colors that were drawn?

Prints the signed difference per channel. A right conversion averages out near 0 (compression noise has no direction); a
wrong matrix leaves a lean in at least one channel. Exit code 1 over 0.5 levels. Choose a frame with saturated reds or
golds. Needs numpy and Pillow; kit/encode.py has the arguments that keep this at 0.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kit.encode import from709  # noqa: E402


def lean(video, n, png, fps=30):
    t = np.asarray(Image.open(png).convert('RGB')).astype(int)
    h, w = t.shape[:2]
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.5f' % max(0, (n - 0.5) / fps), '-i', video, *from709(), '-frames:v', '1', '-'], capture_output=True, check=True).stdout
    d = np.frombuffer(r, np.uint8).reshape(h, w, 3).astype(int) - t
    return d.mean((0, 1)), np.abs(d).mean((0, 1))


if __name__ == '__main__':
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    s, a = lean(sys.argv[1], int(sys.argv[2]), sys.argv[3])
    bad = float(np.abs(s).max()) > 0.5
    print('signed %s  absolute %s  %s' % (s.round(2).tolist(), a.round(2).tolist(), 'WRONG: the colors lean' if bad else 'ok'))
    sys.exit(bad)
