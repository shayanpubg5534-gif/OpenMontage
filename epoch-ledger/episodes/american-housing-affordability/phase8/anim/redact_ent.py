"""Privacy softening for the 2022 Springville entrance crop (Opening A+ R2, Task #98).

The house number on the porch column is readable at 1:1. This writes a small RGBA patch that OPN2.js draws over that
spot: the column's own pixels, blurred (Gaussian, edge-clamped to the light column face so the trim does not bleed in),
feathered at every edge. Nothing is painted in or generated; the source crop itself is not changed.
Run: python3 redact_ent.py   (writes work/opn2/p_spr22_entrance_redact.png and prints its SHA-256)
"""
import hashlib, pathlib
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[5]
WORK = ROOT / 'projects/american-housing-affordability/phase8/work/opn2'
SRC, OUT = WORK / 'p_spr22_entrance.jpg', WORK / 'p_spr22_entrance_redact.png'
X0, X1 = 1168, 1195            # light column face, file px (digits sit at about x 1174-1186)
Y0, Y1 = 318, 464              # patch rows (digits at about y 351-430)
SX, SY = 3.0, 9.0              # blur sigma, px: across and along the column


def kern(s):
    r = int(3 * s + .5); x = np.arange(-r, r + 1); k = np.exp(-x * x / (2 * s * s)); return k / k.sum(), r


def blur(a, s, axis):
    k, r = kern(s); pad = [(0, 0)] * a.ndim; pad[axis] = (r, r); p = np.pad(a, pad, mode='edge')
    return np.apply_along_axis(lambda v: np.convolve(v, k, mode='valid'), axis, p)


def ramp(n, lo, hi, f):  # 0 outside [lo, hi], 1 inside [lo + f, hi - f], linear between
    i = np.arange(n, dtype=float); return np.clip(np.minimum(i - lo, hi - i) / f, 0, 1)


im = np.asarray(Image.open(SRC).convert('RGB')).astype(float)
face = im[Y0 - 40:Y1 + 40, X0:X1]
b = blur(blur(face, SY, 0), SX, 1)[40:-40]
h, w = b.shape[:2]
ax = ramp(w, -.5, w - .5, 2.5)
ay = ramp(h, -.5, h - .5, 14)
alpha = np.outer(ay, ax)
rgba = np.dstack([np.clip(b + .5, 0, 255), alpha * 255]).astype(np.uint8)
Image.fromarray(rgba, 'RGBA').save(OUT, optimize=True)
print(OUT, f'at ({X0}, {Y0})', f'{w}x{h}', hashlib.sha256(OUT.read_bytes()).hexdigest())
