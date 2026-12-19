"""The paper theater, for animation.

frames/dio.py draws one still: paper lit from the front, with an edge that catches light and a soft shadow on what
stands behind. This is the same compositor arranged for motion:

- the camera can be moved between frames (eye, lens, horizon and lens shift);
- a run of sheets that does not change is drawn once and kept as a pair (T, C): what it lets through of the light
  behind it, and the light it adds. Laying the run down again is one multiply and one add;
- the same run can be kept for several "eras" (the light of 2025, 1970, 1981) and blended with a weight that may
  differ across the frame, which is how the light of another year sweeps over the street;
- sheets that do move are drawn every frame, and only the part of the frame they cover is composited.

Light is linear floating point until the lens (lightbox.Stage.bloom and develop).
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
RD = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, RD)
sys.path.insert(0, os.path.join(RD, 'frames'))
import lightbox as lb                      # noqa: E402
import rd                                  # noqa: E402

lb.FONTS = rd.FONTS
_DEC = lb._DEC


def lin(rgb255):
    return tuple(float(_DEC[int(v)]) for v in rgb255)


def enc_rgb(r, g, b, a=1.0):
    return skia.Color4f(lb.enc(r), lb.enc(g), lb.enc(b), a)


def poly(pts, close=True):
    p = skia.Path()
    for i, (x, y) in enumerate(pts):
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    if close:
        p.close()
    return p


class Theater:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.st = lb.Stage(W, H)
        self.k = W / 2560.0                       # one pixel of the 2560-wide styleframes
        self.L = np.zeros((H, W, 3), np.float32)
        self.Tc = None                            # while a run is being recorded: what it lets through
        self.cache = {}
        self._small = {}
        self.shut = None
        self.view = None
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        self.xx, self.yy = xx, yy
        self.set_cam((0.0, 2.6, -10.0), 1.25, 0.30, 0.0)

    # ---- camera -------------------------------------------------------------------------------------------------
    def set_cam(self, eye, f, horizon, shift=0.0):
        self.ex, self.ey, self.ez = eye
        self.f = f * self.W
        self.hy = horizon * self.H
        self.sx = shift * self.k

    def proj(self, x, y, z):
        d = z - self.ez
        return self.W / 2 + self.sx + self.f * (x - self.ex) / d, self.hy - self.f * (y - self.ey) / d

    def scale(self, z):
        return self.f / (z - self.ez)

    def quad(self, pts):
        return poly([self.proj(*q) for q in pts])

    def start(self, view=None):
        """Begin a frame. view names the camera setup; when it changes, kept runs are dropped."""
        if view != self.view:
            self.cache.clear()
            self.view = view
        self.L.fill(0.0)

    # ---- motion blur: how far a sheet at depth z slides while the shutter is open ---------------------------------------
    def set_shutter(self, cams=None):
        """cams: the camera at shutter-open and shutter-close, each (eye, f, horizon, shift); None for a still camera."""
        self.shut = None
        if cams:
            self.shut = [(c[0][0], c[0][1], c[0][2], c[1] * self.W, c[2] * self.H, c[3] * self.k) for c in cams]

    def mb(self, z, base=0.0):
        """Blur for a sheet at depth z: its own softness (base) and the streak of the camera move, as (x, y) spreads."""
        if not getattr(self, 'shut', None):
            return base
        tx = ty = 0.0
        d = z - self.ez
        pts = ((0.5, 0.5), (0.15, 0.2), (0.85, 0.2), (0.15, 0.8), (0.85, 0.8))
        for u, v in pts:
            X = self.ex + (u * self.W - self.W / 2 - self.sx) * d / self.f
            Y = self.ey - (v * self.H - self.hy) * d / self.f
            q = []
            for (ex, ey, ez, f, hy, sx) in self.shut:
                dd = max(0.05, z - ez)
                q.append((self.W / 2 + sx + f * (X - ex) / dd, hy - f * (Y - ey) / dd))
            tx += abs(q[1][0] - q[0][0])
            ty += abs(q[1][1] - q[0][1])
        tx, ty = 0.30 * tx / len(pts), 0.30 * ty / len(pts)
        if isinstance(base, tuple):
            return math.hypot(base[0], tx), math.hypot(base[1], ty)
        return math.hypot(base, tx), math.hypot(base, ty)

    # ---- drawing one sheet --------------------------------------------------------------------------------------
    def box(self, rect, pad=0.0):
        """A rectangle of the frame as whole pixels (x0, y0, x1, y1), or None when it lies outside."""
        if rect is None:
            return None
        if isinstance(rect, skia.Rect):
            rect = (rect.left(), rect.top(), rect.right(), rect.bottom())
        x0, y0 = max(0, int(math.floor(rect[0] - pad))), max(0, int(math.floor(rect[1] - pad)))
        x1, y1 = min(self.W, int(math.ceil(rect[2] + pad))), min(self.H, int(math.ceil(rect[3] + pad)))
        if x1 - x0 < 1 or y1 - y0 < 1:
            return None
        return x0, y0, x1, y1

    def _surf(self, w, h):
        key = (-(-w // 128) * 128, -(-h // 128) * 128)
        if key not in self._small:
            info = skia.ImageInfo.MakeN32Premul(*key)
            self._small[key] = (skia.Surface.MakeRaster(info), skia.Surface.MakeRaster(info))
        return self._small[key]

    def _raster(self, draw, blur=0.0, clear=0x00000000, box=None):
        if box is None:
            sa, sb, ox, oy, w, h = self.st.sa, self.st.sb, 0, 0, self.W, self.H
        else:
            ox, oy, w, h = box[0], box[1], box[2] - box[0], box[3] - box[1]
            sa, sb = self._surf(w, h)
        c = sa.getCanvas()
        c.resetMatrix()
        c.clear(clear)
        c.translate(-ox, -oy)
        draw(c)
        bx, by = (blur if isinstance(blur, tuple) else (blur, blur))
        if max(bx, by) < 0.35:
            out = sa
        else:
            img = sa.makeImageSnapshot()
            c2 = sb.getCanvas()
            c2.resetMatrix()
            c2.clear(clear)
            p = skia.Paint()
            p.setImageFilter(skia.ImageFilters.Blur(max(bx, 0.01), max(by, 0.01), skia.TileMode.kDecal))
            p.setBlendMode(skia.BlendMode.kSrc)
            c2.drawImage(img, 0, 0, skia.SamplingOptions(), p)
            out = sb
        a = out.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
        return a if box is None else a[:h, :w]

    @staticmethod
    def _spread(blur, shadow=None):
        b = max(blur) if isinstance(blur, tuple) else blur
        pad = 3.0 * b + 3
        if shadow:
            pad += abs(shadow[0]) + abs(shadow[1]) + 3.0 * shadow[2]
        return pad

    def _cut(self, light, b):
        if np.isscalar(light):
            return light
        light = np.asarray(light, np.float32)
        if light.ndim == 1:
            return light
        if b is None:
            return light[..., None] if light.ndim == 2 else light
        v = light[b[1]:b[3], b[0]:b[2]]
        return v[..., None] if v.ndim == 2 else v

    def sheet(self, draw, blur=0.0, shadow=None, light=1.0, box=None):
        """Stand a sheet in front of everything so far. draw(canvas) paints it in gamma-encoded colour.

        shadow: (dx, dy, spread, strength) in pixels. light: a number, an (r, g, b), or an array over the frame.
        box: where the sheet is (a skia.Rect or x0, y0, x1, y1); only that part of the frame is drawn and composited."""
        b = None
        if box is not None:
            b = self.box(box, self._spread(blur, shadow))
            if b is None:
                return
        L = self.L if b is None else self.L[b[1]:b[3], b[0]:b[2]]
        Tc = None if self.Tc is None else (self.Tc if b is None else self.Tc[b[1]:b[3], b[0]:b[2]])
        if shadow:
            dx, dy, spread, strength = shadow
            sb = blur if isinstance(blur, tuple) else (blur, blur)
            sh = self._raster(lambda c: (c.translate(dx, dy), draw(c)), (max(sb[0], spread), max(sb[1], spread)), box=b)[..., 3:4]
            m = 1.0 - strength * (sh.astype(np.float32) / 255.0)
            L *= m
            if Tc is not None:
                Tc *= m
        a = self._raster(draw, blur, box=b)
        al = a[..., 3:4].astype(np.float32) / 255.0
        straight = np.clip(a[..., :3].astype(np.float32) / np.maximum(al, 1e-4), 0, 255).astype(np.uint8)
        C = _DEC[straight] * al
        C *= self._cut(light, b)
        keep = 1.0 - al
        L *= keep
        L += C
        if Tc is not None:
            Tc *= keep

    def glow(self, draw, blur=0.0, gain=1.0, box=None):
        """Lamps: drawn in colour on black and added to the light."""
        b = None
        if box is not None:
            b = self.box(box, self._spread(blur))
            if b is None:
                return
        a = self._raster(draw, blur, clear=0xFF000000, box=b)
        if b is None:
            self.L += _DEC[a[..., :3]] * np.float32(gain)
        else:
            self.L[b[1]:b[3], b[0]:b[2]] += _DEC[a[..., :3]] * np.float32(gain)

    def lamp(self, draw, box, color, gain=1.0, sharp=0.45, soft=8.0, softgain=0.32, key=None):
        """Lit lettering: drawn in white, added in the lamp's colour with a halo. sharp and soft are blurs in
        styleframe pixels. With a key, the drawing is kept for as long as the camera stands still."""
        k = self.k
        hit = self.cache.get(('lamp', key)) if key is not None else None
        if hit is None:
            b = self.box(box, 3.0 * soft * k + 4)
            if b is None:
                return
            m = _DEC[self._raster(draw, sharp * k, clear=0xFF000000, box=b)[..., 0]]
            if softgain > 0:
                m = m + softgain * _DEC[self._raster(draw, soft * k, clear=0xFF000000, box=b)[..., 0]]
            hit = (b, m[..., None])
            if key is not None:
                self.cache[('lamp', key)] = hit
        b, m = hit
        self.L[b[1]:b[3], b[0]:b[2]] += m * (np.asarray(color, np.float32) * np.float32(gain))

    def veil(self, rgb, amount, y0=None, y1=None, mod=None):
        """Air between sheets: a thin even light, optionally only below a soft edge, optionally uneven (mod)."""
        v = np.asarray(rgb, np.float32) * amount
        if y0 is None:
            self.L += v
            return
        yy = np.arange(self.H, dtype=np.float32)
        m = np.clip((yy - y0) / max(1.0, (y1 - y0)), 0, 1)
        m = (m * m * (3 - 2 * m))[:, None, None]
        if mod is not None:
            m = m * mod[..., None]
        self.L += v * m

    def add(self, arr):
        self.L += arr

    # ---- runs that are kept ---------------------------------------------------------------------------------------
    def group(self, name, eras, fn, keep=True):
        """Lay down a run of sheets. fn(theater, era) draws it for one era.

        eras: [(era, weight)], weights summing to one; a weight is a number or an (H, W, 1) array.
        keep=False while the camera is moving: the run is drawn and thrown away."""
        accT = accC = None
        for era, w in eras:
            key = (name, era)
            if keep and key in self.cache:
                T, C = self.cache[key]
            else:
                save, self.L, self.Tc = self.L, np.zeros_like(self.L), np.ones((self.H, self.W, 1), np.float32)
                fn(self, era)
                T, C, self.L, self.Tc = self.Tc, self.L, save, None
                if keep:
                    self.cache[key] = (T, C)
            if len(eras) == 1:
                self.L *= T
                self.L += C
                return
            accT = T * w if accT is None else accT + T * w
            accC = C * w if accC is None else accC + C * w
        self.L *= accT
        self.L += accC

    # ---- paints ---------------------------------------------------------------------------------------------------
    def paper(self, rgb255, tile_px=420, seed=1, rough=0.0):
        r, g, b = lin(rgb255)
        key = ('th', rgb255, tile_px, seed, rough)
        sh = self.st._shaders
        if key not in sh:
            m = skia.Matrix()
            m.setScale(tile_px * self.k / 512.0, tile_px * self.k / 512.0)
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
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.0, width * 2 * self.k))
        p.setColor4f(skia.Color4f(rgb255[0] / 255, rgb255[1] / 255, rgb255[2] / 255, a))
        c.drawPath(path, p)
        c.restore()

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

    def develop(self, bloom=0.70, thresh=0.78, grain=0.014, exposure=1.55, frame=0):
        L = self.L
        self.st.bloom(L, bloom, thresh)
        return self.st.develop(L, frame=frame, grain=grain, exposure=exposure)


def on_plane(path, w, h, dst):
    """Map a path drawn in a w x h box onto the screen quad dst (tl, tr, br, bl)."""
    m = skia.Matrix()
    m.setPolyToPoly([skia.Point(0, 0), skia.Point(w, 0), skia.Point(w, h), skia.Point(0, h)], [skia.Point(*q) for q in dst])
    out = skia.Path()
    path.transform(m, out)
    return out


def grad(pts, stops):
    cols = [skia.Color4f(*[max(0.0, min(1.0, v)) ** (1 / 2.2) for v in c], 1.0).toColor() for _, c in stops]
    return skia.GradientShader.MakeLinear(points=pts, colors=cols, positions=[p for p, _ in stops])


def radial(cx, cy, r, stops):
    cols = [skia.Color4f(*[max(0.0, min(1.0, v)) ** (1 / 2.2) for v in c], 1.0).toColor() for _, c in stops]
    return skia.GradientShader.MakeRadial(center=(cx, cy), radius=r, colors=cols, positions=[p for p, _ in stops])
