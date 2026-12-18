"""The lens and the film for the path-traced table frames: bloom, vignette, film curve, grain, then the footer line.

    python3 tfin_a.py FRAME.npy OUT.png --tags ILLUSTRATION --note "..." [--exposure 1.0] [--review REVIEW.jpg]

FRAME.npy is the linear frame written by tlib_a.render. The curve is the one the lightbox renderer uses
(lightbox.Stage.develop), so path-traced and drawn frames share a film.
"""
import argparse
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import rd


def box(a, r):
    if r < 1:
        return a
    for ax in (0, 1):
        pad = [(0, 0)] * a.ndim
        pad[ax] = (r + 1, r)
        c = np.cumsum(np.pad(a, pad, mode='edge'), axis=ax, dtype=np.float32)
        n = a.shape[ax]
        a = (c.take(range(2 * r + 1, 2 * r + 1 + n), ax) - c.take(range(0, n), ax)) / (2 * r + 1)
    return a


def up(a, size):
    return np.dstack([np.asarray(Image.fromarray(np.ascontiguousarray(a[..., i]), 'F').resize(size, Image.BILINEAR)) for i in range(3)])


def develop(L, exposure=1.0, bloom=0.5, thresh=1.0, grain=0.014, vig=0.50, seed=5, warm=(1.0, 1.0, 1.0), tone=1.0):
    h, w = L.shape[:2]
    L = L * np.asarray(warm, np.float32) * exposure
    k = 4
    hh, ww = h // k, w // k
    small = L[:hh * k, :ww * k].reshape(hh, k, ww, k, 3).mean((1, 3))
    peak = small.max(axis=2, keepdims=True)
    hot = small * (np.maximum(peak - thresh, 0) / (peak + 1e-6))
    r = max(1, int(round(3 * w / 1920)))
    tight = box(box(hot, r), r)
    wide = box(box(box(hot, r * 5), r * 5), r * 4)
    veil = box(box(small, r * 14), r * 12)
    L = L + up(tight * 0.55 + wide * 0.65, (w, h)) * bloom + up(veil, (w, h)) * (0.04 * bloom)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r2 = ((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (w / 2)) ** 2
    L = L * (1.0 / (1.0 + vig * r2) ** 2)[..., None]
    x = np.maximum(L, 0)
    y = (x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14)
    y = np.clip(y, 0, 1) ** (1 / 2.2)
    if tone:
        # the print: warm lights, cool shadows, and a little more colour (a split tone on luminance)
        lum = (y @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]
        y = lum + (y - lum) * (1.0 + 0.16 * tone)
        k = lum * lum * (3 - 2 * lum)
        y = y * (1 + tone * (k * (np.array([0.035, 0.0, -0.075], np.float32)) + (1 - k) * np.array([-0.05, 0.0, 0.055], np.float32)))
    g = np.random.default_rng(seed).standard_normal((h, w)).astype(np.float32)
    y += (g * grain * (0.35 + 0.65 * (1 - y.mean(axis=2))))[..., None]
    return (np.clip(y, 0, 1) * 255 + 0.5).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('npy')
    ap.add_argument('out')
    ap.add_argument('--tags', default='')
    ap.add_argument('--note', default='')
    ap.add_argument('--exposure', type=float, default=1.0)
    ap.add_argument('--bloom', type=float, default=0.5)
    ap.add_argument('--thresh', type=float, default=1.0)
    ap.add_argument('--vig', type=float, default=0.5)
    ap.add_argument('--grain', type=float, default=0.014)
    ap.add_argument('--tone', type=float, default=1.0, help='strength of the warm-light, cool-shadow grade')
    ap.add_argument('--review', help='also write a 1600 px wide JPEG for looking at')
    ap.add_argument('--phone', help='also write the frame at 412 px wide')
    a = ap.parse_args()
    L = np.load(a.npy)
    im = Image.fromarray(develop(L, a.exposure, a.bloom, a.thresh, a.grain, a.vig, tone=a.tone))
    if a.tags:
        im = rd.footer(im, a.tags, a.note)
    im.save(a.out)
    if a.review:
        r = im.resize((1600, round(im.size[1] * 1600 / im.size[0])), Image.LANCZOS)
        r.save(a.review, quality=88)
    if a.phone:
        rd.phone(im).save(a.phone)
    print('wrote', a.out, im.size, 'mean', float(np.asarray(im).mean()))


if __name__ == '__main__':
    main()
