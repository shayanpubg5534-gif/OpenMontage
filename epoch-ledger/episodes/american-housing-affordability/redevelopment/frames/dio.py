"""A paper diorama lit from the front and from within, for the redevelopment styleframes.

The showcase renderer (lightbox.py) only knows paper standing against a light. This adds what its write-up said was
missing: paper that is lit from the front, has an edge that catches light, and drops a soft shadow on what stands
behind it. Light is still kept linear until the lens, and the lens is the showcase's (bloom, vignette, film curve,
grain).

Drawing is in screen pixels. `Dio.proj` turns a point in metres (x right, y up, z away from the camera) into pixels,
so a scene can be laid out in the world and drawn sheet by sheet from the back.
"""
import math
import os
import sys

import numpy as np
import skia

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lightbox as lb                      # noqa: E402
import rd                                  # noqa: E402

lb.FONTS = rd.FONTS
_DEC = lb._DEC


def lin(rgb255):
    return tuple(float(_DEC[int(v)]) for v in rgb255)


def enc_rgb(r, g, b, a=1.0):
    """Linear light (0..1) -> the colour drawn on a sheet."""
    return skia.Color4f(lb.enc(r), lb.enc(g), lb.enc(b), a)


class Dio:
    def __init__(self, W=2560, H=1440, f=1.25, eye=(0.0, 2.6, -10.0), horizon=0.30, shift=0.0):
        self.W, self.H = W, H
        self.st = lb.Stage(W, H)
        self.f = f * W
        self.ex, self.ey, self.ez = eye
        self.hy = horizon * H                       # the lens is shifted so the horizon sits here
        self.L = np.zeros((H, W, 3), np.float32)
        self.k = W / 2560.0
        self.sx = shift * self.k                    # the lens is shifted sideways too: the eye stands off the axis

    # ---- camera -------------------------------------------------------------------------------------------------
    def proj(self, x, y, z):
        d = z - self.ez
        return self.W / 2 + self.sx + self.f * (x - self.ex) / d, self.hy - self.f * (y - self.ey) / d

    def scale(self, z):
        return self.f / (z - self.ez)

    def blur_at(self, z, focus, ap=0.05):
        d, df = z - self.ez, focus - self.ez
        return 0.5 * ap * self.f * abs(1.0 / df - 1.0 / d)

    def quad(self, pts):
        """Path through world points [(x, y, z), ...]."""
        p = skia.Path()
        for i, q in enumerate(pts):
            s = self.proj(*q)
            p.moveTo(*s) if i == 0 else p.lineTo(*s)
        p.close()
        return p

    # ---- sheets -------------------------------------------------------------------------------------------------
    def _raster(self, draw, blur=0.0, clear=0x00000000):
        st = self.st
        c = st.sa.getCanvas()
        c.resetMatrix()
        c.clear(clear)
        draw(c)
        if blur < 0.35:
            return st.sa.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
        img = st.sa.makeImageSnapshot()
        c2 = st.sb.getCanvas()
        c2.resetMatrix()
        c2.clear(clear)
        p = skia.Paint()
        p.setImageFilter(skia.ImageFilters.Blur(blur, blur, skia.TileMode.kDecal))
        p.setBlendMode(skia.BlendMode.kSrc)
        c2.drawImage(img, 0, 0, skia.SamplingOptions(), p)
        return st.sb.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)

    def sheet(self, draw, blur=0.0, shadow=None, light=1.0):
        """Stand a sheet in front of everything drawn so far. draw(canvas) paints it in gamma-encoded colour.

        shadow: (dx, dy, spread, strength) in pixels: the sheet's own shape, shifted and softened, darkens what is
        behind it first. light: how much light falls on this sheet (a number, or an H x W array)."""
        a = self._raster(draw, blur)
        al = a[..., 3:4].astype(np.float32) / 255.0
        if shadow:
            dx, dy, spread, strength = shadow
            sh = self._raster(lambda c: (c.translate(dx, dy), draw(c)), max(blur, spread))[..., 3:4].astype(np.float32) / 255.0
            self.L *= 1.0 - strength * sh
        # un-premultiply in gamma space, decode, re-premultiply in linear
        rgb = a[..., :3].astype(np.float32)
        safe = np.maximum(al, 1e-4)
        straight = np.clip(rgb / safe, 0, 255).astype(np.uint8)
        C = _DEC[straight] * al
        if not np.isscalar(light):
            light = light[..., None] if light.ndim == 2 else light
        self.L *= 1.0 - al
        self.L += C * light
        return al

    def glow(self, draw, blur=0.0, gain=1.0):
        """Lamps: drawn in colour on black and added to the light."""
        a = self._raster(draw, blur, clear=0xFF000000)
        self.L += _DEC[a[..., :3]] * np.float32(gain)

    def veil(self, rgb, amount, y0=None, y1=None):
        """Air between sheets: a thin even light, optionally only between two rows (soft-edged)."""
        v = np.asarray(rgb, np.float32) * amount
        if y0 is None:
            self.L += v
            return
        yy = np.arange(self.H, dtype=np.float32)
        m = np.clip((yy - y0) / max(1.0, (y1 - y0)), 0, 1)
        m = (m * m * (3 - 2 * m))[:, None, None]
        self.L += v * m

    # ---- paints -------------------------------------------------------------------------------------------------
    def paper(self, rgb255, grain=1.0, tile_px=420, seed=1, rough=0.0):
        """Paint for a piece of paper of this colour, with the fibre texture at tile_px pixels per repeat."""
        r, g, b = lin(rgb255)
        key = ('dio', rgb255, grain, tile_px, seed, rough)
        sh = self.st._shaders
        if key not in sh:
            m = skia.Matrix()
            m.setScale(tile_px / 512.0, tile_px / 512.0)
            tex = self.st.paper_img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), m)
            p = skia.Paint(AntiAlias=True)
            p.setShader(skia.Shaders.Blend(skia.BlendMode.kModulate, skia.Shaders.Color(enc_rgb(min(1, r * 1.16), min(1, g * 1.16), min(1, b * 1.16))), tex))
            if rough > 0:
                p.setPathEffect(skia.PathEffect.MakeCompose(skia.CornerPathEffect.Make(rough * 2.5), skia.DiscretePathEffect.Make(rough * 9, rough, seed)))
            sh[key] = p
        return sh[key]

    @staticmethod
    def flat(rgb_lin, a=1.0, stroke=None, cap=skia.Paint.kRound_Cap):
        p = skia.Paint(AntiAlias=True)
        p.setColor4f(enc_rgb(*rgb_lin, a))
        if stroke:
            p.setStyle(skia.Paint.kStroke_Style)
            p.setStrokeWidth(stroke)
            p.setStrokeCap(cap)
            p.setStrokeJoin(skia.Paint.kRound_Join)
        return p

    def edge(self, c, path, rgb255=(255, 250, 238), width=1.6, a=0.55):
        """The cut edge of a card catching light: a thin light line just inside the outline."""
        c.save()
        c.clipPath(path, True)
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=width * 2 * self.k)
        p.setColor4f(skia.Color4f(rgb255[0] / 255, rgb255[1] / 255, rgb255[2] / 255, a))
        c.drawPath(path, p)
        c.restore()

    # ---- lettering ----------------------------------------------------------------------------------------------
    def text(self, s, x, y, cap, font='BigShouldersStencil-VF.ttf', wght=800, align='c', track=0.0):
        """Outline of a line of text in screen pixels: cap is the height of a capital, baseline at (x, y)."""
        f, capr = self.st.face(font, wght)
        k = cap / (capr * 100.0)
        glyphs = f.textToGlyphs(s)
        widths = [w * k for w in f.getWidths(glyphs)]
        total = sum(widths) + track * cap * (len(glyphs) - 1)
        ox = x - (total / 2 if align == 'c' else total if align == 'r' else 0)
        out = skia.Path()
        for g, w in zip(glyphs, widths):
            gp = f.getPath(g)
            if gp is not None:
                m = skia.Matrix()
                m.setAll(k, 0, ox, 0, k, y, 0, 0, 1)
                out.addPath(gp, m)
            ox += w + track * cap
        return out, total

    # ---- lens ---------------------------------------------------------------------------------------------------
    def develop(self, bloom=0.5, thresh=0.9, grain=0.016, exposure=1.0, frame=0):
        self.st.bloom(self.L, bloom, thresh)
        return self.st.develop(self.L, frame=frame, grain=grain, exposure=exposure)


def poly(pts, close=True):
    p = skia.Path()
    for i, (x, y) in enumerate(pts):
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    if close:
        p.close()
    return p


class Rng:
    def __init__(self, seed):
        self.r = np.random.default_rng(seed)

    def u(self, a=0.0, b=1.0):
        return float(self.r.uniform(a, b))

    def n(self, s=1.0):
        return float(self.r.normal(0, s))


def ss(u):
    u = 0.0 if u < 0 else 1.0 if u > 1 else u
    return u * u * (3 - 2 * u)


class Tree:
    """A cut-paper tree: a branching trunk and loose clouds of leaves. Built once, bent by the wind each frame."""

    def __init__(self, x, h, seed, spread=1.0, leaf=0.085, lean=0.0, density=1.0):
        self.x, self.h = x, h
        rng = Rng(seed)
        self.seg = []      # (parent, length, angle offset, width0, width1, depth)
        self.leaves = []   # (segment, along, offset angle, distance, size, phase)

        def grow(parent, length, ang, w, depth):
            i = len(self.seg)
            self.seg.append((parent, length, ang, w, w * 0.68, depth))
            if depth >= 5 or length < 0.16 * h / 5:
                n = int((9 + rng.u(0, 5)) * density)
                for _ in range(n):
                    self.leaves.append((i, rng.u(0.2, 1.15), rng.u(0, 2 * math.pi), abs(rng.n(0.20)) * h / 5, leaf * rng.u(0.7, 1.4), rng.u(0, 6.28)))
                return
            if depth >= 3:
                for _ in range(int(3 * density)):
                    self.leaves.append((i, rng.u(0.3, 1.0), rng.u(0, 2 * math.pi), abs(rng.n(0.16)) * h / 5, leaf * rng.u(0.7, 1.3), rng.u(0, 6.28)))
            kids = 2 if rng.u() < 0.72 else 3
            for k in range(kids):
                a = (rng.u(0.28, 0.62) * spread) * (1 if k % 2 == 0 else -1) + rng.n(0.10)
                if kids == 3 and k == 2:
                    a = rng.n(0.12)
                grow(i, length * rng.u(0.66, 0.80), a, w * 0.68, depth + 1)

        grow(-1, h * 0.30, lean, h * 0.050, 0)

    def paths(self, t, wind=1.0):
        trunk, leaves = skia.Path(), skia.Path()
        base, ang = {}, {}
        for i, (par, ln, a, w0, w1, d) in enumerate(self.seg):
            sway = wind * (0.012 + 0.010 * d) * math.sin(t * (1.1 + 0.23 * d) + i * 0.7 + self.x) + wind * 0.02 * d * math.sin(t * 0.47 + self.x)
            if par < 0:
                bx, by, ba = self.x, 0.0, math.pi / 2 + a + sway * 0.3
            else:
                px, py, pa, pl = base[par]
                bx, by, ba = px + math.cos(pa) * pl, py + math.sin(pa) * pl, ang[par] + a + sway
            base[i] = (bx, by, ba, ln)
            ang[i] = ba
            ex, ey = bx + math.cos(ba) * ln, by + math.sin(ba) * ln
            nx, ny = -math.sin(ba), math.cos(ba)
            trunk.addPath(poly([(bx + nx * w0, by + ny * w0), (ex + nx * w1, ey + ny * w1), (ex - nx * w1, ey - ny * w1), (bx - nx * w0, by - ny * w0)]))
            trunk.addCircle(ex, ey, w1)
        for (i, al, oa, dist, size, ph) in self.leaves:
            bx, by, ba, ln = base[i]
            fl = wind * 0.05 * math.sin(t * 2.6 + ph)
            cx = bx + math.cos(ba) * ln * al + math.cos(oa) * dist + fl * 0.4
            cy = by + math.sin(ba) * ln * al + math.sin(oa) * dist + fl * 0.25
            la = oa + ph + wind * 0.5 * math.sin(t * 3.1 + ph)
            m = skia.Matrix()
            m.setRotate(math.degrees(la))
            m.postTranslate(cx, cy)
            lp = skia.Path()
            lp.moveTo(-size * 1.25, 0)
            lp.quadTo(0, size * 0.85, size * 1.25, 0)
            lp.quadTo(0, -size * 0.85, -size * 1.25, 0)
            leaves.addPath(lp, m)
        return trunk, leaves


def tree_on(d, tree, z, t=0.0, wind=0.0):
    """A showcase tree standing at depth z: (trunk, leaves) in screen pixels."""
    tr, lv = tree.paths(t, wind)
    sc = d.scale(z)
    bx, by = d.proj(0, 0, z)
    m = skia.Matrix()
    m.setAll(sc, 0, bx, 0, -sc, by, 0, 0, 1)
    a, b = skia.Path(), skia.Path()
    tr.transform(m, a)
    lv.transform(m, b)
    return a, b
