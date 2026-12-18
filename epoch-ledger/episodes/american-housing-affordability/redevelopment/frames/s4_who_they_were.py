"""Styleframe S4, "Who they were" (328.8 to 339.9 s).

"Access to homes and mortgage credit has not always been equal for every American, and a model of the median household
can't show that." Two authentic pages of the Statutes at Large lie on the table: 82 Stat. 83 (the Fair Housing Act of
1968, sections 804 and 805) and 88 Stat. 1521 (the Equal Credit Opportunity Act of 1974). The film's paper couple, the
median household of the model, stands on the page and casts a shadow. Beside them lie other shadows with nothing to
cast them: the households a median cannot show. In this film a shadow with no object always means something the
figures leave out.

The pages are the record (U.S. Government Publishing Office scans, public domain, registered in phase9/ASSETS_ACT2.md).
"""
import math
import os
import sys

import numpy as np
import skia
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import rd                                   # noqa: E402
from dio import Dio, poly, Rng, _DEC        # noqa: E402,F401
from s1_the_walk import figure_back         # noqa: E402

PAGES = '/home/user/OpenMontage/projects/american-housing-affordability/phase9/docs/pages'
FW, FH = 4000, 2900


class Stand:
    """Just enough of a camera for figure_back: a figure of any height standing at a point on the screen."""
    def __init__(self, fx, fy, px_per_m):
        self.fx, self.fy, self.s = fx, fy, px_per_m

    def scale(self, z):
        return self.s

    def proj(self, x, y, z):
        return self.fx + x * self.s, self.fy - y * self.s


def build(out):
    d = Dio(rd.W, rd.H)
    k = d.k
    W, H = d.W, d.H

    # ---- the two pages, flat --------------------------------------------------------------------------------------
    flat = skia.Surface.MakeRaster(skia.ImageInfo.Make(FW, FH, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    c = flat.getCanvas()
    c.clear(0xFF000000)
    c.drawRect(skia.Rect.MakeWH(FW, FH), d.paper(rd.BLACK_CARD, tile_px=700, seed=3))
    gap = skia.Surface.MakeRaster(skia.ImageInfo.Make(FW, FH, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
    g = gap.getCanvas()
    g.clear(0xFF000000)
    rects = []
    for i, (name, x0, rot) in enumerate((('stat82_p83.jpg', 130, -0.7), ('stat88_p1521.jpg', 2030, 0.9))):
        im = Image.open(os.path.join(PAGES, name)).convert('L')
        w = 1840
        h = int(round(im.height * w / im.width))
        im = im.resize((w, h), Image.LANCZOS)
        a = np.asarray(im, np.float32) / 255.0
        a = np.clip((a - 0.10) / 0.82, 0, 1) ** 0.92                       # ink stays black, paper comes up
        tint = np.asarray((238, 229, 206), np.float32)                   # an old government printing stock
        rgb = (a[..., None] * tint[None, None, :]).astype(np.uint8)
        rgba = np.dstack([rgb, np.full((h, w), 255, np.uint8)])
        img = skia.Image.fromarray(np.ascontiguousarray(rgba), colorType=skia.kRGBA_8888_ColorType)
        y0 = 70
        for cv in (c, g):
            cv.save()
            cv.translate(x0 + w / 2, y0 + h / 2)
            cv.rotate(rot)
            cv.translate(-w / 2, -h / 2)
        # soft contact shadow under the sheet
        sh = skia.Paint(AntiAlias=True)
        sh.setColor4f(skia.Color4f(0, 0, 0, 0.7))
        sh.setImageFilter(skia.ImageFilters.Blur(14, 14))
        c.drawRect(skia.Rect.MakeXYWH(10, 16, w, h), sh)
        c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        # the lamp leaking round the sheet's edge
        gp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7)
        gp.setColor4f(skia.Color4f(1.0, 0.92, 0.78, 1))
        g.drawRect(skia.Rect.MakeXYWH(-4, -4, w + 8, h + 8), gp)
        c.restore()
        g.restore()
        rects.append((x0, y0, w, h))
    flat_img = flat.makeImageSnapshot()
    gap_img = gap.makeImageSnapshot()

    # ---- lay them on the table, seen from the foot of the pages ----------------------------------------------------
    M = skia.Matrix()
    src = [skia.Point(0, 0), skia.Point(FW, 0), skia.Point(FW, FH), skia.Point(0, FH)]
    dst = [skia.Point(330 * k, -560 * k), skia.Point(2290 * k, -590 * k), skia.Point(3150 * k, 1580 * k), skia.Point(-560 * k, 1640 * k)]
    M.setPolyToPoly(src, dst)
    samp = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

    def laid(img, blur=0.0):
        def draw(cv):
            cv.save()
            cv.concat(M)
            cv.drawImage(img, 0, 0, samp)
            cv.restore()
        return _DEC[d._raster(draw, blur, clear=0xFF000000)[..., :3]]

    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    xx = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
    far = np.clip((0.36 - yy) / 0.36, 0, 1) ** 1.2
    A = laid(flat_img) * (1 - far) + laid(flat_img, 6.0 * k) * far
    # one low lamp, front right: it rakes across the pages and throws every shadow up and to the left
    key = 0.10 + 1.05 * np.exp(-(((xx - 0.80) / 0.62) ** 2 + ((yy - 0.92) / 0.72) ** 2))
    warm = np.asarray((1.0, 0.88, 0.70), np.float32)
    d.L = A * key * warm
    d.L += laid(gap_img, 2.5 * k) * 0.55 + laid(gap_img, 16 * k) * 0.22

    # ---- who stands on the page, and who only leaves a shadow ------------------------------------------------------
    # (foot x, foot y, metres tall, kind, drawn?)   screen pixels at 2560
    cast = [
        (560, 1236, 1.80, 'man', True),
        (716, 1250, 1.66, 'woman', True),
        (1300, 1000, 1.66, 'woman', False),
        (1640, 1200, 1.78, 'man', False),
        (1752, 1208, 1.08, 'woman', False),      # a child at the man's side
        (2030, 930, 1.64, 'woman', False),
        (2150, 942, 1.76, 'woman', False),
        (2440, 1130, 1.70, 'man', False),
    ]
    L_shadow = 1.0

    def figure(fx, fy, h, kind):
        px = (118 + 150 * (fy / 1440.0)) * k            # nearer figures are larger
        st = Stand(fx * k, fy * k, px)
        return figure_back(st, 0.0, 0.0, h, kind)

    def shadows(cv):
        p = skia.Paint(AntiAlias=True)
        p.setColor4f(skia.Color4f(0, 0, 0, 1))
        for (fx, fy, h, kind, _) in cast:
            parts, _b = figure(fx, fy, h, kind)
            m = skia.Matrix()
            # about the feet: width stays on the ground, height is thrown up and to the left
            a, b_, cc, dd = 0.96, 0.86 * L_shadow, 0.05, 0.92 * L_shadow
            ox, oy = fx * k, fy * k
            m.setAll(a, b_, ox - a * ox - b_ * oy, cc, dd, oy - cc * ox - dd * oy, 0, 0, 1)
            cv.save()
            cv.concat(m)
            for (path, _col) in parts:
                cv.drawPath(path, p)
            cv.restore()
    sh = d._raster(shadows, 3.5 * k)[..., 3:4].astype(np.float32) / 255.0
    sh2 = d._raster(shadows, 10.0 * k)[..., 3:4].astype(np.float32) / 255.0
    # a shadow is sharp at the feet and soft far from them
    soft = np.clip((0.78 - yy) / 0.55, 0, 1)
    shade = sh * (1 - soft) + sh2 * soft
    d.L *= 1.0 - 0.66 * shade

    def people(cv):
        for (fx, fy, h, kind, drawn) in cast:
            if not drawn:
                continue
            parts, brads = figure(fx, fy, h, kind)
            for (path, col) in parts:
                cv.drawPath(path, d.paper(col, tile_px=220, seed=2))
                d.edge(cv, path, rgb255=(255, 226, 180), width=1.1, a=0.35)
            bp = skia.Paint(AntiAlias=True)
            bp.setColor4f(skia.Color4f(0.78, 0.62, 0.30, 1))
            for (bx, by) in brads:
                cv.drawCircle(bx, by, 3.2 * k, bp)
    lit = 0.55 + 0.9 * np.clip((xx - 0.1) / 0.8, 0, 1)
    d.sheet(people, light=(lit * warm[None, None, :]))

    # ---- the archive slip -------------------------------------------------------------------------------------------
    def slip(cv):
        cv.save()
        cv.translate(1850 * k, 1262 * k)
        cv.rotate(-3.0)
        r = skia.Rect.MakeXYWH(0, 0, 640 * k, 96 * k)
        cv.drawRect(r, d.paper((240, 232, 212), tile_px=260, seed=5))
        d.edge(cv, skia.Path().addRect(r), rgb255=(255, 250, 238), width=1.2, a=0.5)
        ink = d.flat((0.030, 0.028, 0.026))
        red = d.flat((0.45, 0.07, 0.035))
        t1, _ = d.text('STATUTES AT LARGE', 22 * k, 38 * k, 21 * k, font='Inter-SemiBold.otf', wght=None, align='l', track=0.12)
        cv.drawPath(t1, ink)
        t2, _ = d.text('82 Stat. 83, 1968   ·   88 Stat. 1521, 1974', 22 * k, 74 * k, 19 * k, font='Inter-Medium.otf', wght=None, align='l', track=0.04)
        cv.drawPath(t2, ink)
        t3, _ = d.text('RECORD', 618 * k, 38 * k, 19 * k, font='Inter-SemiBold.otf', wght=None, align='r', track=0.16)
        cv.drawPath(t3, red)
        cv.restore()
    d.sheet(slip, shadow=(-6 * k, -5 * k, 6 * k, 0.5), light=1.25 * warm[None, None, :] * np.ones((H, W, 1), np.float32))

    img = d.develop(bloom=0.45, thresh=0.90, grain=0.015, exposure=1.30)
    im = Image.fromarray(img)
    im = rd.footer(im, 'RECORD  ·  MODEL', 'The pages are the record. The couple is the model\'s median household; a shadow with no figure is what a median leaves out')
    im.save(out)
    im.resize((1600, 900), Image.LANCZOS).save(out.replace('.png', '_preview.jpg'), quality=90)
    print('wrote', out)


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(rd.OUT, 'S4_who_they_were_2560x1440.png'))
