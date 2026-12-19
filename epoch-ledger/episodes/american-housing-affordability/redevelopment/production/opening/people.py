#!/usr/bin/env python3
"""Paper puppets for the people of Section A (production, December 19, 2026), and the stage they are drawn on.

The user's top visual note on the animatic was the people: readable faces at phone size, heads that turn, weight
shifts, a real walk, hands that hold things. These are jointed cut-paper puppets in the paper-theater style:

- every limb is its own piece of paper (fibre texture, a cut edge that catches the light) joined at the shoulder,
  elbow and knee with a brass paper fastener (a domed head with a specular point);
- the body is seen three-quarters and turns: `yaw` (-1 profile left, 0 front, 1 profile right) narrows the torso,
  slides the coat's front edge and moves the arms and legs to the near and far side;
- the head turns on its own: eyes, brows, nose, mouth, ears and the hairline are placed on a turning head, so a turn
  of the head reads even on a phone. The face is drawn large and bold: cream eye whites on a dark backing, dark
  pupils with a catch light that follow the gaze, eyelids that blink, brows that lift and knit, a mouth that smiles,
  presses or opens;
- a walk with a heel strike, a heel-to-toe roll and a push-off, the body rising over the standing leg and dropping at
  each contact, arms swinging against the legs (feet never slide: legs are solved from planted feet);
- hands hold, lift, lower and lay down a pay envelope (manila, with a brass clasp);
- contact shadows under each foot, darker while it is planted.

The stage is a verbatim copy of opening/theater.py as of December 19 (the multiplane compositor of the approved
opening), kept here so that edits to theater.py elsewhere cannot break these scenes. figures.py (the porch couple the
approved street still draws) is not changed.

    people.py sheet OUT.jpg [W H]       a model sheet: the four people, turns, expressions, a walk strip
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
RD = os.path.dirname(PROD)
for _p in (HERE, PROD, RD, os.path.join(RD, 'frames')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import lightbox as lb                      # noqa: E402
import rd                                  # noqa: E402

# =====================================================================================================================
# the stage: a verbatim copy of opening/theater.py (December 19, 2026), from 'lb.FONTS' on
# =====================================================================================================================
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


# =====================================================================================================================
# small helpers
# =====================================================================================================================
def clamp(u, a=0.0, b=1.0):
    return a if u < a else b if u > b else u


def ss(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def ramp(t, a, b):
    if b <= a:
        return 1.0 if t >= a else 0.0
    return ss((t - a) / (b - a))


def eout(u, p=3.0):
    return 1 - (1 - clamp(u)) ** p


def ein(u, p=3.0):
    return clamp(u) ** p


def lerp(a, b, u):
    return a + (b - a) * u


def lerp2(p, q, u):
    return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u)


def spring(u, freq=2.2, damp=6.0):
    return 0.0 if u <= 0 else 1 - math.exp(-damp * u) * math.cos(2 * math.pi * freq * u)


def bump(t, a, b):
    """0 before a, up to 1 at the middle, back to 0 at b (a smooth hump)."""
    u = clamp((t - a) / (b - a))
    return math.sin(math.pi * u) ** 2


def wob(t, seed, f=0.7):
    """A slow, smooth, deterministic wander in -1..1 (idle life)."""
    return (math.sin(t * f * 1.00 + seed * 1.7) * 0.55 + math.sin(t * f * 1.73 + seed * 4.1) * 0.30 + math.sin(t * f * 2.91 + seed * 2.3) * 0.15)


def bounds(pts, pad=0.0):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return skia.Rect.MakeLTRB(min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def smooth(pts, closed=True, tension=1.0):
    """A path through the points (Catmull-Rom as cubic Beziers): the soft curves of paper cut with scissors."""
    p = skia.Path()
    n = len(pts)
    p.moveTo(*pts[0])
    rng_ = range(n) if closed else range(n - 1)
    for i in rng_:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) * tension / 6, p1[1] + (p2[1] - p0[1]) * tension / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) * tension / 6, p2[1] - (p3[1] - p1[1]) * tension / 6)
        p.cubicTo(c1[0], c1[1], c2[0], c2[1], p2[0], p2[1])
    if closed:
        p.close()
    return p


def polyp(pts, close=True):
    p = skia.Path()
    for i, (x, y) in enumerate(pts):
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    if close:
        p.close()
    return p


def ellipse(cx, cy, rx, ry):
    p = skia.Path()
    p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    return p


def capsule(a, b, wa, wb, cap=0.42):
    """A limb: a rounded strip of paper from a (width wa) to b (width wb)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1e-6
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    pts = [(a[0] - ux * wa * cap, a[1] - uy * wa * cap), (a[0] + nx * wa / 2, a[1] + ny * wa / 2), (b[0] + nx * wb / 2, b[1] + ny * wb / 2),
           (b[0] + ux * wb * cap, b[1] + uy * wb * cap), (b[0] - nx * wb / 2, b[1] - ny * wb / 2), (a[0] - nx * wa / 2, a[1] - ny * wa / 2)]
    return smooth(pts, tension=0.9)


def tpath(path, m):
    out = skia.Path()
    path.transform(m, out)
    return out


def op(a, b, how):
    r = skia.Op(a, b, how)
    return r if r is not None else skia.Path()


def ik2(a, t, l1, l2, bend):
    """Two-bone chain from a towards t: the middle joint, the end. bend (x, y): the side the joint bulges to."""
    dx, dy = t[0] - a[0], t[1] - a[1]
    d = math.hypot(dx, dy)
    d = max(1e-5, min(d, (l1 + l2) * 0.9995, ))
    d = max(d, abs(l1 - l2) + 1e-4)
    ux, uy = dx / max(1e-6, math.hypot(dx, dy)), dy / max(1e-6, math.hypot(dx, dy))
    x = (d * d + l1 * l1 - l2 * l2) / (2 * d)
    h = math.sqrt(max(0.0, l1 * l1 - x * x))
    nx, ny = -uy, ux
    if nx * bend[0] + ny * bend[1] < 0:
        nx, ny = -nx, -ny
    s = math.hypot(*bend)
    h *= min(1.0, s) if s > 0 else 1.0
    j = (a[0] + ux * x + nx * h, a[1] + uy * x + ny * h)
    e = (a[0] + ux * d, a[1] + uy * d)
    return j, e


# =====================================================================================================================
# the people
# =====================================================================================================================
# colours are of the paper in white light (sRGB); the scene's light multiplies them
KINDS = {
    # the two-paycheck couple (the same coats as the approved opening's porch couple, so they are recognised again)
    'man': dict(h=1.80, build='m', coat=(66, 80, 96), coat2=(50, 62, 76), legs=(44, 48, 58), shoe=(34, 26, 24), skin=(196, 146, 112),
                hair=(44, 32, 26), shirt=(226, 226, 216), tie=(132, 44, 38), style='suit', hairdo='short', cut='side',
                mouth=(136, 90, 72), mouth_in=(60, 32, 26), lip_lo=(178, 120, 96)),
    'woman': dict(h=1.68, build='f', coat=(184, 62, 46), coat2=(146, 46, 34), legs=(52, 40, 46), shoe=(62, 32, 28), skin=(150, 102, 76),
                  hair=(36, 25, 22), shirt=(236, 214, 186), tie=None, style='coat', hairdo='bob', lips=(150, 52, 52)),
    # one paycheck (chapter 1): a man in a work jacket, a woman in a plum coat
    'single_m': dict(h=1.78, build='m', coat=(74, 106, 136), coat2=(58, 84, 110), legs=(158, 140, 104), shoe=(82, 54, 36), skin=(238, 204, 178),
                     hair=(112, 78, 50), shirt=(212, 200, 178), tie=None, style='jacket', hairdo='short2',
                     mouth=(132, 84, 74), mouth_in=(66, 34, 30), lip_lo=(206, 150, 134)),
    'single_w': dict(h=1.66, build='f', coat=(118, 78, 134), coat2=(92, 58, 106), legs=(48, 42, 52), shoe=(44, 30, 32), skin=(192, 138, 104),
                     hair=(96, 44, 32), shirt=(226, 214, 200), tie=None, style='coat', hairdo='bun', lips=(160, 70, 70)),
}

BRASS = (226, 182, 92)
ENVELOPE = (220, 192, 134)


def dark(rgb, f):
    return tuple(int(max(0, min(255, v * f))) for v in rgb)


def default_head():
    return dict(yaw=None, pitch=0.0, tilt=0.0, gaze=(0.0, 0.0), smile=0.0, open=0.0, brow=0.0, worry=0.0, blink=0.0, lid=0.12)


def blink_at(t, seed, every=3.3, extra=()):
    """Eyelid closure 0..1 for natural blinks (about every `every` seconds, jittered), plus blinks at given times."""
    v = 0.0
    n = math.floor((t - seed) / every)
    for i in (n - 1, n, n + 1):
        tb = seed + i * every + 0.9 * math.sin(i * 12.9898 + seed * 78.233)
        v = max(v, bump(t, tb, tb + 0.16))
    for tb in extra:
        v = max(v, bump(t, tb, tb + 0.17))
    return v


class Puppet:
    """One jointed paper person. pose() helpers build a pose; draw() lays it on the stage at depth z."""

    def __init__(self, kind):
        self.kind = kind
        self.c = KINDS[kind]
        self.k = self.c['h'] / 1.75
        k = self.k
        f = self.c['build'] == 'f'
        self.thigh, self.shin = 0.40 * k, 0.385 * k
        self.ankle_h = 0.075 * k
        self.hipw = (0.21 if f else 0.20) * k
        self.upper, self.fore = 0.285 * k, 0.255 * k
        self.v_sh = (0.47 if f else 0.50) * k          # shoulders above the pelvis
        self.hw = (0.185 if f else 0.215) * k          # half the shoulders, seen from the front
        self.rx, self.ry = 0.118 * k, (0.140 if f else 0.150) * k     # the head (big, as puppets' heads are, so faces read on a phone)
        self.neck_w = (0.050 if f else 0.062) * k
        self.stand_h = self.ankle_h + 0.995 * (self.thigh + self.shin) + 0.02 * k   # pelvis height standing

    # ---- poses ------------------------------------------------------------------------------------------------------
    def stand(self, x, yaw, weight=0.0, breath=0.0, spread=0.10, y0=0.0):
        """A standing pose at x: feet planted, weight on one leg (weight -1 back leg .. 1 front leg)."""
        k = self.k
        d = 1 if yaw >= 0 else -1
        a = abs(yaw)
        c = math.cos(a * math.pi / 2)
        # feet a little apart along the facing direction in profile, side by side from the front
        near_ax = x - d * (self.hipw / 2 * c) - d * spread * k * 0.5 * (1 - c)
        far_ax = x + d * (self.hipw / 2 * c) + d * spread * k * 0.5 * (1 - c)
        px = x + d * 0.025 * k * weight * (1 - c) + 0.03 * k * weight * c * d
        py = self.stand_h - 0.012 * k * abs(weight) - 0.004 * k * breath + y0
        p = dict(yaw=yaw, pelvis=(px, py), lean=0.02, breath=breath, shrug=0.0, slump=0.0,
                 legs={'near': dict(ankle=(near_ax, self.ankle_h + y0), foot=0.0, planted=1.0),
                       'far': dict(ankle=(far_ax, self.ankle_h + y0), foot=0.0, planted=1.0)},
                 arms={'near': dict(a1=0.06, a2=0.18, target=None, hold=None), 'far': dict(a1=0.04, a2=0.16, target=None, hold=None)},
                 head=default_head(), ground=y0)
        return p

    def seat(self, x, yaw, seat_h=0.47, breath=0.0):
        """Sitting on a chair at x (the pelvis over the seat), feet on the floor in front."""
        k = self.k
        d = 1 if yaw >= 0 else -1
        a = abs(yaw)
        c = math.cos(a * math.pi / 2)
        px, py = x, seat_h + 0.07 * k
        reach = 0.42 * k
        p = dict(yaw=yaw, pelvis=(px, py), lean=0.06, breath=breath, shrug=0.0, slump=0.0,
                 legs={'near': dict(ankle=(x + d * reach - d * self.hipw / 2 * c, self.ankle_h), foot=0.0, planted=1.0),
                       'far': dict(ankle=(x + d * (reach + 0.04 * k) + d * self.hipw / 2 * c, self.ankle_h), foot=0.0, planted=1.0)},
                 arms={'near': dict(a1=0.5, a2=0.9, target=None, hold=None), 'far': dict(a1=0.5, a2=0.9, target=None, hold=None)},
                 head=default_head(), ground=0.0, seated=True)
        return p

    # ---- geometry ---------------------------------------------------------------------------------------------------
    def joints(self, pose):
        """World positions of every joint for a pose (the puppet's plane)."""
        k = self.k
        yaw = pose['yaw']
        d = 1 if yaw >= 0 else -1
        a = min(1.0, abs(yaw))
        c, s = math.cos(a * math.pi / 2), math.sin(a * math.pi / 2)
        px, py = pose['pelvis']
        lean = pose.get('lean', 0.0) + 0.10 * pose.get('slump', 0.0)
        cl, sl = math.cos(lean), math.sin(lean)

        def T(u, v):                       # torso-local (u forward, v up from the pelvis) to world
            return (px + d * (u * cl + v * sl), py + (-u * sl + v * cl))

        def F(w, depth):                   # half-extent of a body section seen at this yaw
            return math.sqrt((w * c) ** 2 + (depth * s) ** 2)

        J = dict(d=d, a=a, c=c, s=s, T=T, F=F)
        br = pose.get('breath', 0.0)
        sh = self.v_sh + 0.006 * k * br + 0.035 * k * pose.get('shrug', 0.0) - 0.02 * k * pose.get('slump', 0.0)
        J['v_sh'] = sh
        J['v_neck'] = sh + 0.035 * k
        so = F(self.hw, 0.06 * k) - 0.05 * k + 0.022 * k * c
        J['sh_near'] = T(-so, sh - 0.035 * k)
        J['sh_far'] = T(so, sh - 0.035 * k)
        # the head sits on the neck; it nods forward with the slump and with pitch
        hd = pose['head']
        nod = -0.05 * hd.get('pitch', 0.0) + 0.06 * pose.get('slump', 0.0)
        nb = T(0.022 * k * s, J['v_neck'] + 0.035 * k)
        J['neck_base'] = T(0.022 * k * s, J['v_neck'] - 0.02 * k)
        J['neck_top'] = nb
        J['head_c'] = (nb[0] + d * (math.sin(nod) * self.ry * 1.1 + 0.01 * k * s), nb[1] + self.ry * 0.98 * math.cos(nod) - 0.004 * k)
        # legs
        hy = py - 0.02 * k
        J['hip_near'] = (px - d * self.hipw / 2 * c, hy)
        J['hip_far'] = (px + d * self.hipw / 2 * c, hy)
        for side in ('near', 'far'):
            L = pose['legs'][side]
            hip = J['hip_' + side]
            knee, ank = ik2(hip, L['ankle'], self.thigh, self.shin, (d * max(0.25, s), 0.0))
            J['knee_' + side], J['ankle_' + side] = knee, ank
        # arms
        for side in ('near', 'far'):
            A = pose['arms'][side]
            shp = J['sh_' + side]
            if A.get('target') is not None:
                el, wr = ik2(shp, A['target'], self.upper, self.fore, A.get('bend', (-d * 0.6, -1.0)))
            else:
                a1, a2 = A['a1'] + lean * 0.5, A['a2']
                sg = -1 if side == 'near' else 1
                ab = 0.11 * c * c                                       # from the front, the arms hang a little away from the body
                el = (shp[0] + d * self.upper * math.sin(a1) * (1 - c * 0.85) + sg * d * self.upper * math.sin(ab), shp[1] - self.upper * math.cos(a1))
                wr = (el[0] + d * self.fore * math.sin(a1 + a2) * (1 - c * 0.85) + sg * d * self.fore * math.sin(ab * 1.3), el[1] - self.fore * math.cos(a1 + a2))
            J['elbow_' + side], J['wrist_' + side] = el, wr
        return J

    def hand_at(self, pose, side='near'):
        J = self.joints(pose)
        return J['wrist_' + side]

    # ---- drawing ----------------------------------------------------------------------------------------------------
    def draw(self, th, pose, z, light=1.0, edge=(255, 238, 214), rim=None, contact=0.55, held=None, before=None, layers=None):
        """Lay the puppet on the stage at depth z.

        light: number, (r, g, b) or an array over the frame, as Theater.sheet takes it.
        rim: (dx, dy, (r, g, b), alpha) a bright sliver on the edges that face a lamp (dx, dy point away from it, px).
        contact: strength of the contact shadows under the feet (0 for none).
        held: {'near': ('envelope', angle, offset), ...} things in the hands (pose['arms'][side]['hold'] also works).
        Returns the screen box the puppet covers."""
        c_ = self.c
        k = self.k
        sc = th.scale(z)
        ox, oy = th.proj(0.0, 0.0, z)
        M = skia.Matrix()
        M.setAll(sc, 0, ox, 0, -sc, oy, 0, 0, 1)
        S = lambda p: (ox + p[0] * sc, oy - p[1] * sc)
        J = self.joints(pose)
        d, a, c, s, T, F = J['d'], J['a'], J['c'], J['s'], J['T'], J['F']
        fem = c_['build'] == 'f'
        layers_ = {'back': [], 'body': [], 'hair': [], 'front': []}

        def add(layer, path, rgb, edge_a=0.5, rimmed=False, flat=None):
            layers_[layer].append((path, rgb, edge_a, rimmed, flat))

        # ---- legs ----
        shoe_len = 0.255 * k
        for side in ('far', 'near'):
            L = pose['legs'][side]
            hip, knee, ank = J['hip_' + side], J['knee_' + side], J['ankle_' + side]
            lay = 'back' if side == 'far' else 'body'
            shade = 0.80 if side == 'far' else 1.0
            fa = L.get('foot', 0.0)
            # the shoe, in the foot's own frame (x forward, y up from the ankle), rotated by the foot's angle
            fx = 0.35 + 0.65 * s
            pts = [(-0.062, -0.074), (-0.070, -0.030), (-0.040, 0.020), (0.030, 0.012), (0.120, -0.030), (0.180, -0.052), (0.188, -0.070), (0.150, -0.080), (0.000, -0.080)]
            ca, sa = math.cos(fa), math.sin(fa)
            sp = []
            for (u, v) in pts:
                u, v = u * k * fx + (0.0 if s > 0.5 else 0.0), v * k
                uu, vv = u * ca - v * sa, u * sa + v * ca
                sp.append((ank[0] + d * uu, ank[1] + vv))
            add(lay, smooth(sp, tension=0.8), dark(c_['shoe'], shade), 0.5)
            if fem:
                add(lay, capsule(knee, ank, 0.088 * k, 0.062 * k), dark(c_['legs'], shade), 0.35)
                add(lay, capsule(hip, knee, 0.135 * k, 0.095 * k), dark(c_['legs'], shade), 0.35)
            else:
                add(lay, capsule(knee, (ank[0], ank[1] + 0.012 * k), 0.118 * k, 0.106 * k), dark(c_['legs'], shade), 0.4)
                add(lay, capsule(hip, knee, 0.150 * k, 0.122 * k), dark(c_['legs'], shade), 0.4)
            if side == 'near':
                layers_[lay].append(('brad', knee, 0.0105 * k))

        # ---- back hair (behind the head and the neck) ----
        hd = pose['head']
        hyaw = hd.get('yaw')
        if hyaw is None:
            hyaw = pose['yaw']
        hc = J['head_c']
        hair_back, hair_front, face_parts = self._head(hc, hyaw, hd, fem)
        for pth in hair_back:
            add('back', pth, c_['hair'], 0.35)

        # ---- the torso ----
        sh, vn = J['v_sh'], J['v_neck']
        if fem:
            waist, hem = 0.13 * k, -0.40 * k
            w_sh, w_w, w_h = self.hw, 0.135 * k, 0.245 * k
        else:
            waist, hem = 0.14 * k, -0.13 * k
            w_sh, w_w, w_h = self.hw, 0.168 * k, 0.182 * k
        fs, bs = F(w_sh, 0.125 * k) + 0.012 * k * s, -F(w_sh, 0.11 * k)
        fc, bc = F(w_sh * 0.98, 0.135 * k) + 0.02 * k * s, -F(w_sh * 0.96, 0.11 * k)
        fw, bw = F(w_w, 0.11 * k), -F(w_w, 0.10 * k)
        fh, bh = F(w_h, 0.12 * k), -F(w_h, 0.11 * k)
        if fem:                                                   # the skirt of the coat swings with the knees
            kn = [(J['knee_near'][0] - pose['pelvis'][0]) * d, (J['knee_far'][0] - pose['pelvis'][0]) * d]
            fh = max(fh, max(kn) + 0.075 * k)
            bh = min(bh, min(kn) - 0.075 * k)
        neck_w = self.neck_w
        nu = 0.022 * k * s
        torso = [T(nu - 0.065 * k * (0.5 + 0.5 * c), vn + 0.004 * k), T(bs * 0.80, sh + 0.012 * k), T(bs, sh - 0.045 * k), T(bc, sh - 0.16 * k), T(bw, waist),
                 T(bh, hem + 0.01 * k), T(bh * 0.5 + fh * 0.5, hem - 0.004 * k), T(fh, hem + 0.01 * k), T(fw, waist), T(fc, sh - 0.15 * k), T(fs, sh - 0.045 * k),
                 T(fs * 0.80, sh + 0.012 * k), T(nu + 0.065 * k * (0.5 + 0.5 * c), vn + 0.004 * k)]
        neck = capsule(J['neck_base'], (J['neck_top'][0], J['neck_top'][1] + 0.03 * k), neck_w * 2, neck_w * 1.8, cap=0.2)
        add('body', neck, dark(c_['skin'], 0.86), 0.25)
        tp = smooth(torso, tension=0.85)
        add('body', tp, c_['coat'], 0.55, rimmed=True)
        # the coat's front edge, collar, buttons, pockets: on the side the body turns to
        ucl = fs * s * 0.50
        if c_['style'] == 'suit' or c_['style'] == 'jacket':
            vw = 0.058 * k * (0.45 + 0.55 * c)
            vee_bot = sh - (0.20 if c_['style'] == 'suit' else 0.13) * k
            vee = [T(ucl - vw, vn + 0.002 * k), T(ucl + vw, vn + 0.002 * k), T(ucl + 0.004 * k, vee_bot)]
            add('body', polyp(vee), c_['shirt'], 0.3)
            if c_['tie']:
                tie = [T(ucl - 0.014 * k, vn - 0.01 * k), T(ucl + 0.016 * k, vn - 0.01 * k), T(ucl + 0.020 * k, vee_bot + 0.01 * k), T(ucl + 0.002 * k, vee_bot - 0.03 * k),
                       T(ucl - 0.016 * k, vee_bot + 0.01 * k)]
                add('body', polyp(tie), c_['tie'], 0.3)
            # lapels: darker strips along the V
            for sgn in (-1, 1):
                lap = [T(ucl + sgn * vw, vn + 0.002 * k), T(ucl + sgn * (vw + 0.035 * k), sh - 0.05 * k), T(ucl + 0.004 * k + sgn * 0.012 * k, vee_bot - 0.005 * k), T(ucl + 0.004 * k, vee_bot)]
                add('body', polyp(lap), c_['coat2'], 0.35)
            # the front edge from the V to the hem
            seam = [T(ucl + 0.002 * k, vee_bot), T(ucl + 0.010 * k, vee_bot), T(ucl + 0.010 * k + 0.02 * k * s, hem + 0.012 * k), T(ucl + 0.002 * k + 0.02 * k * s, hem + 0.012 * k)]
            add('body', polyp(seam), dark(c_['coat2'], 0.8), 0.0)
            for i in range(2 if c_['style'] == 'suit' else 3):
                vb = (0.20 - 0.11 * i) * k if c_['style'] == 'suit' else (0.30 - 0.11 * i) * k
                bx, by = T(ucl + 0.022 * k + 0.012 * k * s * (1 - vb / k), vb)
                layers_['body'].append(('button', (bx, by), 0.0125 * k, dark(c_['coat2'], 0.7)))
            for sgn in (-1, 1):                                                  # pocket flaps
                pu = ucl + sgn * (0.10 * k) * (0.5 + 0.5 * c) + (0.03 * k * s if sgn > 0 else 0)
                if sgn > 0 and pu > fw - 0.03 * k:
                    continue
                pk = [T(pu - 0.045 * k * (0.5 + 0.5 * c), 0.02 * k), T(pu + 0.045 * k * (0.5 + 0.5 * c), 0.02 * k), T(pu + 0.045 * k * (0.5 + 0.5 * c), -0.015 * k),
                      T(pu - 0.045 * k * (0.5 + 0.5 * c), -0.015 * k)]
                add('body', polyp(pk), c_['coat2'], 0.35)
        else:
            # a woman's coat: a round collar, a belt, buttons above it
            col = [T(ucl - 0.075 * k * (0.4 + 0.6 * c), vn + 0.006 * k), T(ucl + 0.075 * k * (0.4 + 0.6 * c), vn + 0.006 * k),
                   T(ucl + 0.06 * k * (0.4 + 0.6 * c), sh - 0.07 * k), T(ucl, sh - 0.10 * k), T(ucl - 0.06 * k * (0.4 + 0.6 * c), sh - 0.07 * k)]
            add('body', smooth(col, tension=0.6), c_['coat2'], 0.4)
            scarf = [T(ucl - 0.036 * k, vn + 0.004 * k), T(ucl + 0.036 * k, vn + 0.004 * k), T(ucl + 0.006 * k, sh - 0.075 * k)]
            add('body', polyp(scarf), c_['shirt'], 0.2)
            belt = [T(bw - 0.005 * k, waist + 0.025 * k), T(fw + 0.005 * k, waist + 0.025 * k), T(fw + 0.008 * k, waist - 0.02 * k), T(bw - 0.008 * k, waist - 0.02 * k)]
            add('body', polyp(belt), c_['coat2'], 0.3)
            bk = [T(ucl - 0.022 * k, waist + 0.032 * k), T(ucl + 0.03 * k, waist + 0.032 * k), T(ucl + 0.03 * k, waist - 0.027 * k), T(ucl - 0.022 * k, waist - 0.027 * k)]
            add('body', polyp(bk), BRASS, 0.6)
            for i in range(3):
                vb = sh - (0.14 + 0.085 * i) * k
                bx, by = T(ucl + 0.012 * k + 0.008 * k * s, vb)
                layers_['body'].append(('button', (bx, by), 0.0115 * k, dark(c_['coat2'], 0.7)))
            seam = [T(ucl + 0.002 * k, waist - 0.02 * k), T(ucl + 0.010 * k, waist - 0.02 * k), T(ucl + 0.016 * k + 0.05 * k * s, hem + 0.012 * k), T(ucl + 0.008 * k + 0.05 * k * s, hem + 0.012 * k)]
            add('body', polyp(seam), dark(c_['coat2'], 0.8), 0.0)

        # ---- the head ----
        for item in face_parts:
            layers_['body'].append(item)
        for pth in hair_front:
            if isinstance(pth, tuple):
                layers_['hair'].append(pth)
            else:
                add('hair', pth, c_['hair'], 0.45, rimmed=True)

        # ---- arms and hands ----
        holds = dict(held or {})
        for side in ('near', 'far'):
            A = pose['arms'][side]
            if side not in holds and A.get('hold'):
                holds[side] = A['hold']
        for side in ('far', 'near'):
            lay = 'back' if (side == 'far' and c < 0.75) else 'front'
            shade = 0.80 if (side == 'far' and c < 0.75) else 1.0
            shp, el, wr = J['sh_' + side], J['elbow_' + side], J['wrist_' + side]
            sleeve = dark(c_['coat'], shade * 0.94)
            # hand first, so the cuff overlaps it
            ux, uy = wr[0] - el[0], wr[1] - el[1]
            L = math.hypot(ux, uy) or 1e-6
            ux, uy = ux / L, uy / L
            hcx, hcy = wr[0] + ux * 0.042 * k, wr[1] + uy * 0.042 * k
            hold = holds.get(side)
            if hold:
                what, ang = hold[0], hold[1]
                off = hold[2] if len(hold) > 2 else 0.0
                base = math.atan2(uy, ux)
                ea = base + ang
                ecx = hcx + math.cos(ea) * (0.050 * k + off) + (-math.sin(ea)) * 0.0
                ecy = hcy + math.sin(ea) * (0.050 * k + off)
                for item in envelope_parts((ecx, ecy), ea, k, d):
                    layers_[lay].append(item)
            palm = self._hand((hcx, hcy), (ux, uy), k, d, gripping=bool(hold))
            for pth in palm:
                add(lay, pth, dark(c_['skin'], shade), 0.35)
            add(lay, capsule(el, (wr[0] + ux * 0.008 * k, wr[1] + uy * 0.008 * k), 0.082 * k, 0.074 * k), sleeve, 0.45, rimmed=(side == 'near'))
            cuff = capsule((wr[0] - ux * 0.012 * k, wr[1] - uy * 0.012 * k), (wr[0] + ux * 0.010 * k, wr[1] + uy * 0.010 * k), 0.080 * k, 0.078 * k, cap=0.1)
            add(lay, cuff, dark(c_['coat2'], shade), 0.3)
            add(lay, capsule(shp, el, 0.098 * k, 0.084 * k), sleeve, 0.45, rimmed=(side == 'near'))
            layers_[lay].append(('brad', el, 0.0105 * k))
            layers_[lay].append(('brad', (shp[0], shp[1] - 0.004 * k), 0.012 * k))

        # ---- contact shadows on the ground ----
        if contact > 0:
            g = pose.get('ground', 0.0)
            spots = []
            for side in ('near', 'far'):
                L = pose['legs'][side]
                ank = J['ankle_' + side]
                lift = max(0.0, ank[1] - self.ankle_h - g)
                st = contact * max(0.0, 1.0 - lift / (0.12 * k)) * (0.75 + 0.25 * L.get('planted', 1.0))
                cxs = ank[0] + d * 0.055 * k * (0.35 + 0.65 * s)
                spots.append((cxs, g, (0.15 + 0.10 * s) * k * (1 + lift * 2), 0.022 * k, st))
            spots.append((pose['pelvis'][0], g, 0.30 * k, 0.045 * k, contact * 0.45))
            sp_scr = []
            for (cx, gy, rxs, rys, st) in spots:
                if st <= 0.01:
                    continue
                X, Y = S((cx, gy))
                sp_scr.append((X, Y, rxs * sc, max(1.5, rys * sc * 2.2), st))
            if sp_scr:
                bx = bounds([(X - r, Y - h) for X, Y, r, h, _ in sp_scr] + [(X + r, Y + h) for X, Y, r, h, _ in sp_scr], 6 + 0.03 * sc)

                def shadows(cv):
                    for X, Y, r, h, st in sp_scr:
                        p = skia.Paint(AntiAlias=True)
                        p.setColor4f(skia.Color4f(0.0, 0.0, 0.0, min(1.0, st)))
                        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(1.0, 0.35 * h + 0.012 * sc)))
                        cv.drawOval(skia.Rect.MakeLTRB(X - r, Y - h, X + r, Y + h), p)
                th.sheet(shadows, light=0.0, box=bx)

        if before is not None:
            before()

        # ---- lay the sheets: far limbs, body, hair, near arm ----
        allpts = [S(J[n]) for n in ('head_c', 'sh_near', 'sh_far', 'elbow_near', 'elbow_far', 'wrist_near', 'wrist_far', 'knee_near', 'knee_far', 'ankle_near', 'ankle_far')]
        allpts.append(S((pose['pelvis'][0], pose['pelvis'][1] - 0.45 * k)))
        box = bounds(allpts, 0.34 * k * sc)
        ew = max(1.0, 0.55 * th.k)
        rimc = None
        if rim is not None:
            rdx, rdy, rcol, ra = rim
            rimc = (rdx, rdy, rcol, ra)

        def painter(items):
            def draw_(cv):
                for it in items:
                    if it[0] == 'clip':
                        cv.save()
                        cv.clipPath(tpath(it[1], M), True)
                        continue
                    if it[0] == 'unclip':
                        cv.restore()
                        continue
                    if it[0] == 'brad':
                        brad(cv, th, S(it[1]), it[2] * sc)
                        continue
                    if it[0] == 'button':
                        X, Y = S(it[1])
                        r = it[2] * sc
                        cv.drawCircle(X, Y, r, th.paper(it[3], tile_px=120))
                        hp = skia.Paint(AntiAlias=True)
                        hp.setColor4f(skia.Color4f(1, 0.95, 0.85, 0.35))
                        cv.drawCircle(X - 0.3 * r, Y - 0.3 * r, 0.35 * r, hp)
                        continue
                    if it[0] == 'soft':                                   # blush and other soft marks
                        _, pth, rgb, alpha, blur = it
                        p = skia.Paint(AntiAlias=True)
                        p.setColor4f(skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha))
                        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.6, blur * sc)))
                        cv.drawPath(tpath(pth, M), p)
                        continue
                    if it[0] == 'ink':                                    # flat ink (pupils, catch lights)
                        _, pth, rgb, alpha = it
                        p = skia.Paint(AntiAlias=True)
                        p.setColor4f(skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, alpha))
                        cv.drawPath(tpath(pth, M), p)
                        continue
                    pth, rgb, ea, rimmed, flat = it
                    sp_ = tpath(pth, M)
                    cv.drawPath(sp_, th.paper(rgb, tile_px=150, seed=3))
                    if ea > 0:
                        th.edge(cv, sp_, rgb255=edge, width=ew, a=ea)
                    if rimmed and rimc is not None:
                        rdx, rdy, rcol, ra = rimc
                        m2 = skia.Matrix()
                        m2.setTranslate(rdx, rdy)
                        sl_ = op(sp_, tpath(sp_, m2), skia.PathOp.kDifference_PathOp)
                        p = skia.Paint(AntiAlias=True)
                        p.setColor4f(skia.Color4f(rcol[0] / 255, rcol[1] / 255, rcol[2] / 255, ra))
                        cv.drawPath(sl_, p)
            return draw_

        sh_px = max(1.0, 0.010 * sc)
        for name in ('back', 'body', 'hair', 'front'):
            items = layers_[name]
            if not items:
                continue
            if layers is not None and name not in layers:
                continue
            lt = light
            if name == 'back':
                lt = light * 0.82 if not isinstance(light, tuple) else tuple(v * 0.82 for v in light)
            th.sheet(painter(items), shadow=(0.5 * sh_px, 0.9 * sh_px, 1.6 * sh_px, 0.45), light=lt, box=box)
        return box

    # ---- the hand -----------------------------------------------------------------------------------------------------
    def _hand(self, cen, u, k, d, gripping=False):
        ux, uy = u
        nx, ny = -uy, ux
        if nx * d < 0:                    # the thumb side faces forward
            nx, ny = -nx, -ny
        L, W = 0.050 * k, 0.034 * k
        pts = [(cen[0] - ux * L * 0.9, cen[1] - uy * L * 0.9), (cen[0] - ux * L * 0.4 + nx * W, cen[1] - uy * L * 0.4 + ny * W),
               (cen[0] + ux * L * 0.6 + nx * W * 0.9, cen[1] + uy * L * 0.6 + ny * W * 0.9), (cen[0] + ux * L * 1.05, cen[1] + uy * L * 1.05),
               (cen[0] + ux * L * 0.6 - nx * W * 0.9, cen[1] + uy * L * 0.6 - ny * W * 0.9), (cen[0] - ux * L * 0.4 - nx * W, cen[1] - uy * L * 0.4 - ny * W)]
        palm = smooth(pts, tension=0.9)
        tl = 0.040 * k if not gripping else 0.030 * k
        tb = (cen[0] - ux * L * 0.15 + nx * W * 0.75, cen[1] - uy * L * 0.15 + ny * W * 0.75)
        ta = 0.6 if not gripping else 1.2
        tdx, tdy = ux * math.cos(ta) + nx * math.sin(ta), uy * math.cos(ta) + ny * math.sin(ta)
        thumb = capsule(tb, (tb[0] + tdx * tl, tb[1] + tdy * tl), 0.024 * k, 0.019 * k)
        return [palm, thumb]

    # ---- hair that reads as hair ------------------------------------------------------------------------------------
    def _tousled(self, pts, hl, top, Fp, sY, hdir, rx, ry, k, cap_scale, cap_up, variant=None):
        """A short crop cut from paper: a tufted outline, a few locks over the forehead and the ear, combed strands
        (darker cuts) and a sheen on the crown. -> [cap path, ('ink', path, rgb, a), ...] in head coordinates.
        variant 'side': a neater cut for dark hair, parted on one side and swept across, with a lift over the forehead,
        an uneven edge, a pale parting line, combed highlights and a sheen along the sweep."""
        if variant == 'side':
            return self._side_cut(pts, hl, top, Fp, sY, hdir, rx, ry, k, cap_scale, cap_up)
        hair = self.c['hair']
        # the outline: the head grown a little, with tufts along the top and the back
        out = []
        n = 30
        amp = (0.040, 0.0, 0.026, 0.0, 0.048, 0.0, 0.018, 0.0, 0.036, 0.0)
        for i in range(n):
            ph = 2 * math.pi * i / n
            x, y = math.cos(ph), math.sin(ph)
            if y < 0:
                x *= 1 - 0.11 * (-y) ** 2.4
            if x * hdir < 0:
                x *= 1 + 0.14 * abs(sY)
            r = cap_scale
            if y > -0.20:                                   # a few soft tufts along the top and the back, not a crust
                r += amp[i % len(amp)] * min(1.0, (y + 0.20) / 0.5)
            out.append((x * rx * r, y * ry * r + cap_up * ry))
        crop = smooth(out, tension=0.95)
        xs = [p[0] for p in hl]
        top2 = polyp(hl + [(max(xs) * 1.4 + 0.02, ry * 1.8), (min(xs) * 1.4 - 0.02, ry * 1.8)])
        cap = op(top2, crop, skia.PathOp.kIntersect_PathOp)
        # a fringe: a few locks that fall over the hairline onto the forehead, the longest towards the turn
        locks = []
        for (th0, v0, drop, lean) in ((-0.42, 0.60, 0.050, -0.3), (-0.05, 0.56, 0.065, 0.2), (0.30, 0.60, 0.080, 0.6), (0.62, 0.50, 0.055, 0.8)):
            (ax, ay), fa = Fp(th0 - 0.13, v0 + 0.06)
            (bx, by), fb = Fp(th0 + 0.13, v0 + 0.06)
            if min(fa, fb) < 0.15:
                continue
            tipx, tipy = (ax + bx) / 2 + lean * 0.020 * k * hdir, (ay + by) / 2 - drop * k
            locks.append(smooth([(ax, ay), ((ax + tipx) / 2 - 0.004 * k, (ay + tipy) / 2), (tipx, tipy), ((bx + tipx) / 2 + 0.006 * k, (by + tipy) / 2 + 0.010 * k),
                                 (bx, by), ((ax + bx) / 2, max(ay, by) + 0.02 * k)], tension=0.75))
        for L_ in locks:
            cap = op(cap, L_, skia.PathOp.kUnion_PathOp)
        items = [cap]

        def ribbon(p0, p1, p2, w0, w1, steps=10):
            left, right = [], []
            for i in range(steps + 1):
                u = i / steps
                bx = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0]
                by = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]
                tx = 2 * (1 - u) * (p1[0] - p0[0]) + 2 * u * (p2[0] - p1[0])
                ty = 2 * (1 - u) * (p1[1] - p0[1]) + 2 * u * (p2[1] - p1[1])
                tl = math.hypot(tx, ty) or 1e-6
                nx, ny = -ty / tl, tx / tl
                w = (w0 + (w1 - w0) * u) * (0.35 + 0.65 * math.sin(math.pi * min(1.0, u * 1.15 + 0.08)))
                left.append((bx + nx * w, by + ny * w))
                right.append((bx - nx * w, by - ny * w))
            return polyp(left + right[::-1])
        # combed strands: from the parting on the crown down to the hairline and the temples
        part = (-hdir * 0.10 * rx - 0.30 * rx * sY, ry * 1.02 + cap_up * ry)
        dark_ = tuple(max(0, int(v * 0.58)) for v in hair)
        light_ = tuple(min(255, int(v + (255 - v) * 0.38)) for v in hair)
        ends = [p for p in hl if abs(p[0]) < 0.97 * rx][::2]
        ends = [(edge * 0.98, -0.05 * ry) for edge in (-rx * 1.05, rx * 1.05)] + ends
        for j, (ex, ey) in enumerate(ends):
            cx = (part[0] + ex) / 2 + (ex - part[0]) * 0.18
            cy = max(part[1], ey) + 0.10 * ry
            st = ribbon((part[0] + 0.02 * rx * (j % 3 - 1), part[1] - 0.02 * ry), (cx, cy), (ex, ey + 0.012 * k), 0.0042 * k, 0.0016 * k)
            items.append(('ink', op(st, cap, skia.PathOp.kIntersect_PathOp), dark_, 0.55))
        # the parting itself and a sheen across the crown
        pt = ribbon((part[0], part[1] + 0.02 * ry), (part[0] + hdir * 0.02 * rx, part[1] - 0.10 * ry), (part[0] + hdir * 0.05 * rx, part[1] - 0.24 * ry), 0.0035 * k, 0.0012 * k)
        items.append(('ink', op(pt, cap, skia.PathOp.kIntersect_PathOp), dark_, 0.65))
        for (a0, a1) in ((-0.55, 0.05), (0.15, 0.55)):
            sh_ = ribbon((part[0] + a0 * rx, part[1] - 0.12 * ry), (part[0] + (a0 + a1) / 2 * rx, part[1] - 0.02 * ry), (part[0] + a1 * rx, part[1] - 0.16 * ry),
                         0.0065 * k, 0.0025 * k)
            items.append(('ink', op(sh_, cap, skia.PathOp.kIntersect_PathOp), light_, 0.30))
        return items

    def _side_cut(self, pts, hl, top, Fp, sY, hdir, rx, ry, k, cap_scale, cap_up):
        hair, skin = self.c['hair'], self.c['skin']
        Y = math.asin(max(-1.0, min(1.0, sY)))
        sw = -1                                             # the sweep runs from the parting towards screen left
        TP = 0.95                                           # the parting, on the sphere (radians from the front)
        # the outline: the head grown a little; an uneven edge, and a lift over the forehead on the sweep side
        out = []
        n = 34
        amp = (0.016, 0.004, 0.030, 0.0, 0.012, 0.024, 0.002, 0.010, 0.034, 0.006, 0.0)
        for i in range(n):
            ph = 2 * math.pi * i / n
            x, y = math.cos(ph), math.sin(ph)
            if y < 0:
                x *= 1 - 0.11 * (-y) ** 2.4
            if x * hdir < 0:
                x *= 1 + 0.14 * abs(sY)
            r = cap_scale
            if y > -0.20:
                r += amp[i % len(amp)] * min(1.0, (y + 0.20) / 0.5)
            r += 0.060 * max(0.0, sw * x + 0.15) * max(0.0, y - 0.25)          # the swept lift
            out.append((x * rx * r, y * ry * r + cap_up * ry))
        crop = smooth(out, tension=0.95)
        cap = op(top, crop, skia.PathOp.kIntersect_PathOp)
        # two short locks where the sweep turns down at the front, and a flick over the temple
        locks = []
        for (th0, v0, drop, lean) in ((-0.12, 0.62, 0.026, 0.9), (-0.42, 0.58, 0.036, 1.1), (-0.80, 0.42, 0.024, 0.7)):
            (ax, ay), fa = Fp(th0 - 0.12, v0 + 0.06)
            (bx, by), fb = Fp(th0 + 0.12, v0 + 0.06)
            if min(fa, fb) < 0.15:
                continue
            tipx, tipy = (ax + bx) / 2 + sw * lean * 0.022 * k, (ay + by) / 2 - drop * k
            locks.append(smooth([(ax, ay), ((ax + tipx) / 2 - 0.004 * k, (ay + tipy) / 2), (tipx, tipy), ((bx + tipx) / 2 + 0.006 * k, (by + tipy) / 2 + 0.010 * k),
                                 (bx, by), ((ax + bx) / 2, max(ay, by) + 0.02 * k)], tension=0.75))
        for L_ in locks:
            cap = op(cap, L_, skia.PathOp.kUnion_PathOp)
        items = [cap]

        def ribbon(p0, p1, p2, w0, w1, steps=10):
            left, right = [], []
            for i in range(steps + 1):
                u = i / steps
                bx = (1 - u) ** 2 * p0[0] + 2 * (1 - u) * u * p1[0] + u * u * p2[0]
                by = (1 - u) ** 2 * p0[1] + 2 * (1 - u) * u * p1[1] + u * u * p2[1]
                tx = 2 * (1 - u) * (p1[0] - p0[0]) + 2 * u * (p2[0] - p1[0])
                ty = 2 * (1 - u) * (p1[1] - p0[1]) + 2 * u * (p2[1] - p1[1])
                tl = math.hypot(tx, ty) or 1e-6
                nx, ny = -ty / tl, tx / tl
                w = (w0 + (w1 - w0) * u) * (0.35 + 0.65 * math.sin(math.pi * min(1.0, u * 1.15 + 0.08)))
                left.append((bx + nx * w, by + ny * w))
                right.append((bx - nx * w, by - ny * w))
            return polyp(left + right[::-1])
        a = TP + Y
        xp = rx * 0.93 * math.sin(max(-1.45, min(1.45, a)))
        top_y = ry * 1.04 + cap_up * ry
        part = (xp, top_y)
        light_ = tuple(min(255, int(v + (255 - v) * 0.42)) for v in hair)
        # combed highlights: from the parting across the top to the hairline on the sweep side, short ones down the other
        ends = [p for p in hl if abs(p[0]) < 0.97 * rx]
        for j, (ex, ey) in enumerate(ends[1::2]):
            cx = (part[0] + ex) / 2 + (ex - part[0]) * 0.10
            cy = max(part[1], ey) + 0.06 * ry
            st = ribbon((part[0] + 0.03 * rx * (j % 3 - 1), part[1] - 0.04 * ry), (cx, cy), (ex, ey + 0.016 * k), 0.0036 * k, 0.0012 * k)
            items.append(('ink', op(st, cap, skia.PathOp.kIntersect_PathOp), light_, 0.16 + 0.05 * (j % 2)))
        # the parting: a pale line of scalp from the crown down towards the hairline
        if math.cos(a) > -0.2:
            (lx, ly), _ = Fp(TP + 0.06, 0.74, clampit=True)
            pt = ribbon((part[0], part[1] + 0.03 * ry), ((part[0] + lx) / 2, (part[1] + ly) / 2 + 0.02 * ry), (lx, ly), 0.0034 * k, 0.0014 * k)
            items.append(('ink', op(pt, cap, skia.PathOp.kIntersect_PathOp), tuple(int(v * 0.86) for v in skin), 0.70))
        # a sheen along the sweep, beside the parting
        for (a0, a1, w_, al) in ((0.10, 0.70, 0.0075, 0.30), (0.30, 0.95, 0.0045, 0.20)):
            p0 = (part[0] + sw * a0 * rx, part[1] - 0.10 * ry)
            p2 = (part[0] + sw * a1 * rx, part[1] - 0.30 * ry)
            p1 = ((p0[0] + p2[0]) / 2, part[1] - 0.06 * ry)
            sh_ = ribbon(p0, p1, p2, w_ * k, 0.0025 * k)
            items.append(('ink', op(sh_, cap, skia.PathOp.kIntersect_PathOp), light_, al))
        return items

    # ---- the head and the face ----------------------------------------------------------------------------------------
    def _head(self, hc, yaw_h, hd, fem):
        """(back hair paths, front hair paths, face items) for a head centred at hc (world)."""
        c_ = self.c
        k = self.k
        rx, ry = self.rx, self.ry
        yh = clamp(yaw_h, -0.96, 0.96)
        Y = yh * math.pi / 2 * 0.74
        sY = math.sin(Y)
        hdir = 1 if yh >= 0 else -1
        pitch = hd.get('pitch', 0.0)
        tilt = hd.get('tilt', 0.0)
        m = skia.Matrix()
        m.setRotate(math.degrees(-tilt) * hdir)
        m.postTranslate(hc[0], hc[1])

        def R(p):
            return tpath(p, m)

        # the silhouette: an egg, a little deeper towards the back of the head as it turns
        pts = []
        for i in range(28):
            ph = 2 * math.pi * i / 28
            x, y = math.cos(ph), math.sin(ph)
            if y < 0:
                x *= 1 - (0.20 if fem else 0.11) * (-y) ** (1.6 if fem else 2.4)
                x += 0.10 * sY * (-y)
            if x * hdir < 0:
                x *= 1 + 0.14 * abs(sY)
            else:
                x *= 1 - 0.03 * abs(sY)
            pts.append((x * rx, y * ry))
        headp = smooth(pts)
        edge_x = {1: max(p[0] for p in pts), -1: min(p[0] for p in pts)}

        def Fp(th_, v, clampit=False):
            a = th_ + Y
            if clampit and abs(a) > math.pi / 2:
                side = 1 if a > 0 else -1
                return (edge_x[side] * 0.995, ry * v), -1.0
            x = rx * 0.93 * math.sin(a)
            y = ry * (v + 0.07 * pitch * math.cos(a))
            return (x, y), math.cos(a)

        skin = c_['skin']
        hair = c_['hair']
        back, front, face = [], [], []
        # back hair
        hd_ = c_['hairdo']
        if hd_ == 'bob':
            bob = []
            for i in range(24):
                ph = 2 * math.pi * i / 24
                x, y = math.cos(ph), math.sin(ph)
                if y < 0:
                    y *= 1.30
                    x *= 1.0 + 0.05 * (-y)
                bob.append((x * rx * 1.13 - hdir * 0.10 * rx * abs(sY), y * ry * 1.06 + 0.02 * ry))
            back.append(R(smooth(bob)))
        elif hd_ == 'bun':
            bx_ = edge_x[-hdir] if abs(sY) > 0.15 else 0.0
            bun = ellipse(bx_ - hdir * 0.03 * k * abs(sY), ry * (0.62 if abs(sY) > 0.15 else 0.86), 0.060 * k, 0.055 * k)
            back.append(R(bun))
        # ears: at the edge they stick out from behind the head; turned in, they lie on it
        ears_in = []
        if hd_ not in ('bob',):
            for sg in (-1, 1):
                (ex, ey), f = Fp(sg * math.pi / 2, -0.06)
                if f > -0.30:
                    ex = clamp(ex, edge_x[-1] * 1.02, edge_x[1] * 1.02)
                    ew_ = 0.030 * k * (0.55 + 0.45 * (1 - max(0.0, f)))
                    ear = [(R(ellipse(ex, ey, ew_, 0.047 * k)), dark(skin, 0.92), 0.35, False, None),
                           ('ink', R(ellipse(ex, ey, ew_ * 0.45, 0.026 * k)), dark(skin, 0.55), 0.55)]
                    if abs(ex) > 0.80 * abs(edge_x[sg]):
                        face.extend(ear)
                    else:
                        ears_in.extend(ear)
        face.append((R(headp), skin, 0.5, True, None))
        face.append(('clip', R(headp)))
        face.extend(ears_in)
        # cheeks
        for sg in (-1, 1):
            (cx, cy), f = Fp(sg * 0.62, -0.30)
            if f > 0.1:
                face.append(('soft', R(ellipse(cx, cy, 0.030 * k * (0.5 + 0.5 * f), 0.020 * k)), (232, 112, 100), 0.30 if fem else 0.18, 0.010 * k))
        # eyes
        gx, gy = hd.get('gaze', (0.0, 0.0))
        lid = clamp(max(hd.get('blink', 0.0), hd.get('lid', 0.12) + 0.25 * max(0.0, hd.get('worry', 0.0)) * 0.3))
        smile = hd.get('smile', 0.0)
        cheek = 0.30 * clamp(smile - 0.2) if lid < 0.9 else 0.0     # a smile lifts the lower lid (happy eyes), never the upper
        for sg in (-1, 1):
            (ex, ey), f = Fp(sg * 0.40, 0.02)
            if f < 0.30:
                continue
            ew_ = (0.030 if fem else 0.027) * k * (0.30 + 0.70 * f) * min(1.0, (f - 0.30) / 0.15 + 0.35)
            eh_ = (0.020 if fem else 0.0175) * k
            # the dark backing, then the white
            back_pts = [(ex - ew_ - 0.006 * k, ey + 0.002 * k), (ex, ey + eh_ + 0.006 * k), (ex + ew_ + 0.006 * k, ey + 0.002 * k), (ex, ey - eh_ - 0.004 * k)]
            backing = smooth(back_pts, tension=1.1)
            face.append(('ink', R(backing), dark(hair, 0.55), 0.95))
            wpts = [(ex - ew_, ey + 0.001 * k), (ex - ew_ * 0.2, ey + eh_), (ex + ew_ * 0.5, ey + eh_ * 0.85), (ex + ew_, ey + 0.002 * k), (ex + ew_ * 0.2, ey - eh_ * 0.95), (ex - ew_ * 0.5, ey - eh_ * 0.8)]
            white = smooth(wpts, tension=1.0)
            face.append(('ink', R(white), (238, 232, 218), 1.0))
            pr = 0.0135 * k
            pcx = ex + gx * ew_ * 0.55 + sY * 0.004 * k
            pcy = ey + gy * eh_ * 0.45 - 0.002 * k
            pupil = op(ellipse(pcx, pcy, pr * (0.55 + 0.45 * f), pr), white, skia.PathOp.kIntersect_PathOp)
            face.append(('ink', R(pupil), (26, 18, 16), 1.0))
            face.append(('ink', R(ellipse(pcx - 0.004 * k, pcy + 0.005 * k, 0.0042 * k, 0.0042 * k)), (255, 250, 240), 0.9))
            # the lid: skin over the top of the eye, a dark lash line at its edge
            ly = ey + eh_ - (2 * eh_ + 0.004 * k) * lid
            lidr = skia.Path()
            lidr.addRect(skia.Rect.MakeLTRB(ex - ew_ - 0.01 * k, ly, ex + ew_ + 0.01 * k, ey + eh_ + 0.02 * k))
            lidp = op(backing, lidr, skia.PathOp.kIntersect_PathOp)
            if lid > 0.02:
                face.append(('ink', R(lidp), dark(skin, 0.9), 1.0))
            if cheek > 0.01:
                lo = skia.Path()
                lo.addRect(skia.Rect.MakeLTRB(ex - ew_ - 0.01 * k, ey - eh_ - 0.01 * k, ex + ew_ + 0.01 * k, ey - eh_ + 2 * eh_ * cheek))
                face.append(('ink', R(op(backing, lo, skia.PathOp.kIntersect_PathOp)), dark(skin, 0.97), 1.0))
            lash = skia.Path()
            lash.addRect(skia.Rect.MakeLTRB(ex - ew_ - 0.004 * k, ly - 0.0045 * k, ex + ew_ + 0.004 * k, ly + 0.0015 * k))
            lashp = op(op(white, lash, skia.PathOp.kIntersect_PathOp) if lid < 0.95 else lash, skia.Path(), skia.PathOp.kUnion_PathOp)
            if lid >= 0.95:
                lashp = skia.Path()
                lashp.addRect(skia.Rect.MakeLTRB(ex - ew_, ey - 0.003 * k, ex + ew_, ey + 0.002 * k))
            face.append(('ink', R(lashp), dark(hair, 0.45), 0.95))
            if fem:                                                         # a flick of lashes at the outer corner
                oc = sg * hdir if abs(sY) > 0.2 else sg
                lx = ex + oc * ew_
                fl = polyp([(lx, ly + 0.0005 * k), (lx + oc * 0.012 * k, ly + 0.008 * k), (lx - oc * 0.004 * k, ly - 0.004 * k)])
                face.append(('ink', R(fl), dark(hair, 0.45), 0.95))
        # brows
        brow, worry = hd.get('brow', 0.0), hd.get('worry', 0.0)
        for sg in (-1, 1):
            vin = 0.30 + 0.09 * brow + 0.09 * worry
            vout = 0.32 + 0.08 * brow - 0.04 * worry
            (ia, ib), fi = Fp(sg * 0.13, vin)
            (oa, ob), fo = Fp(sg * 0.66, vout)
            (ma, mb), fm = Fp(sg * 0.40, (vin + vout) / 2 + 0.035)
            if min(fi, fo) < 0.05:
                continue
            tin, tout = (0.020 if fem else 0.025) * k, (0.012 if fem else 0.016) * k
            bp = smooth([(ia, ib - tin / 2), (ia, ib + tin / 2), (ma, mb + tin * 0.45), (oa, ob + tout / 2), (oa + sg * 0.004 * k, ob - tout / 2), (ma, mb - tin * 0.45)], tension=0.8)
            face.append(('ink', R(bp), dark(hair, 0.62), 1.0))
        face.append(('unclip',))
        # nose
        (nb, nby), f0 = Fp(0.0, 0.0)
        (nt, nty), _ = Fp(0.0, -0.25)
        tipx = nt + hdir * (0.030 * k * abs(sY) + 0.004 * k)
        (nl, nly), _ = Fp(-hdir * 0.10, -0.28)
        nose = smooth([(nb + hdir * 0.004 * k, nby), (tipx, nty + 0.006 * k), (tipx - hdir * 0.004 * k, nty - 0.016 * k), (nl, nly)], tension=0.7)
        face.append((R(nose), dark(skin, 0.84), 0.3, False, None))
        # mouth
        face.append(('clip', R(headp)))
        op_ = hd.get('open', 0.0)
        (mx, my), fm = Fp(0.0, -0.53)
        mw = 0.052 * k * (0.40 + 0.60 * max(0.0, math.cos(Y)))
        (lcx, lcy), _ = Fp(-0.32, -0.53 + 0.14 * smile)
        (rcx, rcy), _ = Fp(0.32, -0.53 + 0.14 * smile)
        if abs(sY) > 0.3:                                        # the far corner tucks in
            if hdir > 0:
                rcx = min(rcx, mx + mw * 0.6)
            else:
                lcx = max(lcx, mx - mw * 0.6)
        top_y = my + 0.010 * k - 0.004 * k * smile
        bot_y = my - 0.010 * k - 0.030 * k * max(0.0, smile) - 0.050 * k * op_ + 0.012 * k * max(0.0, -smile)
        if 'mouth_in' in c_ and smile < 0.30 and (smile > 0.15 or op_ > 0.08):     # a small open mouth, not a pair of lips
            sh_ = 0.38 * (1 - clamp(smile / 0.30))
            lcx, rcx = mx + (lcx - mx) * (1 - sh_), mx + (rcx - mx) * (1 - sh_)
            top_y, bot_y = my + 0.006 * k, my - 0.006 * k - 0.040 * k * op_
        if smile > 0.15 or op_ > 0.08:
            mp = smooth([(lcx, lcy), (mx, top_y), (rcx, rcy), (mx, bot_y)], tension=0.9)
            face.append(('ink', R(mp), c_.get('mouth_in', (78, 28, 26)), 1.0))
            if smile > 0.35 and op_ < 0.6:                       # a line of teeth
                teeth = op(mp, polyp([(lcx - 0.02 * k, top_y + 0.02 * k), (rcx + 0.02 * k, top_y + 0.02 * k), (rcx + 0.02 * k, top_y - 0.009 * k), (lcx - 0.02 * k, top_y - 0.009 * k)]),
                           skia.PathOp.kIntersect_PathOp)
                face.append(('ink', R(teeth), (240, 234, 222), 0.95))
        else:
            mid = my - 0.004 * k + 0.012 * k * (-smile) * 0.0
            t_ = 0.0075 * k
            mp = smooth([(lcx, lcy + t_ * 0.3), (mx, mid + t_ * 0.7 - 0.010 * k * smile), (rcx, rcy + t_ * 0.3), (rcx + 0.002 * k, rcy - t_ * 0.3),
                         (mx, mid - t_ * 0.7 - 0.010 * k * smile), (lcx - 0.002 * k, lcy - t_ * 0.3)], tension=0.8)
            face.append(('ink', R(mp), c_.get('mouth', (88, 34, 30)), 0.92 if 'mouth' in c_ else 1.0))
        if not fem and 'lip_lo' in c_:                           # a soft lower lip, no colour line
            lo = smooth([(lcx + 0.010 * k, lcy - 0.006 * k), (mx, bot_y - 0.012 * k), (rcx - 0.010 * k, rcy - 0.006 * k), (mx, bot_y - 0.004 * k)], tension=0.9)
            face.insert(len(face), ('soft', R(lo), c_['lip_lo'], 0.45, 0.004 * k))
        if fem and 'lips' in c_:
            lip = smooth([(lcx + 0.006 * k, min(lcy, bot_y + 0.004 * k) - 0.002 * k), (mx, bot_y - 0.013 * k), (rcx - 0.006 * k, min(rcy, bot_y + 0.004 * k) - 0.002 * k),
                          (mx, bot_y - 0.002 * k)], tension=0.9)
            face.insert(len(face) - 1, ('ink', R(lip), c_['lips'], 0.85))
        face.append(('unclip',))
        # front hair: the part of a slightly larger head above the hairline
        if hd_ in ('short', 'short2', 'bun'):
            if hd_ == 'short':
                line = [(-2.8, -0.45), (-2.1, -0.40), (-1.72, -0.10), (-1.62, 0.18), (-1.42, 0.16), (-1.32, -0.02), (-1.20, 0.30), (-0.85, 0.56), (-0.45, 0.62),
                        (-0.05, 0.66), (0.30, 0.64), (0.36, 0.74), (0.75, 0.60), (1.10, 0.38), (1.22, 0.30), (1.32, -0.02), (1.42, 0.16), (1.62, 0.18), (1.72, -0.10),
                        (2.1, -0.40), (2.8, -0.45)]
                cap_scale, cap_up = 1.08, 0.045
            elif hd_ == 'short2':
                line = [(-2.8, -0.40), (-2.2, -0.30), (-1.75, -0.10), (-1.48, 0.04), (-1.20, 0.26), (-0.90, 0.47), (-0.40, 0.56), (0.0, 0.50), (0.35, 0.56),
                        (0.75, 0.50), (1.05, 0.38), (1.30, 0.18), (1.48, 0.04), (1.75, -0.10), (2.2, -0.30), (2.8, -0.40)]
                cap_scale, cap_up = 1.10, 0.05
            else:
                line = [(-2.8, -0.30), (-2.2, -0.20), (-1.75, -0.05), (-1.48, 0.08), (-1.15, 0.32), (-0.75, 0.50), (-0.2, 0.58), (0.35, 0.55), (0.80, 0.48),
                        (1.15, 0.30), (1.48, 0.08), (1.75, -0.05), (2.2, -0.20), (2.8, -0.30)]
                cap_scale, cap_up = 1.06, 0.02
            hl = [Fp(t_, v, clampit=True)[0] for (t_, v) in line]
            xs = [p[0] for p in hl]
            top = polyp(hl + [(max(xs) * 1.4 + 0.02, ry * 1.8), (min(xs) * 1.4 - 0.02, ry * 1.8)])
            capo = []
            for (x, y) in pts:
                capo.append((x * cap_scale, y * cap_scale + cap_up * ry))
            if hd_ == 'short2' or c_.get('cut'):
                cap = self._tousled(pts, hl, top, Fp, sY, hdir, rx, ry, k, cap_scale, cap_up, variant=c_.get('cut'))
                front.extend(R(p) if not isinstance(p, tuple) else (p[0], R(p[1])) + tuple(p[2:]) for p in cap)
            else:
                cap = op(top, smooth(capo), skia.PathOp.kIntersect_PathOp)
                front.append(R(cap))
        elif hd_ == 'bob':
            line = [(-2.9, -1.10), (-2.2, -1.05), (-1.62, -0.90), (-1.35, -0.30), (-1.15, 0.18), (-0.80, 0.40), (-0.35, 0.44), (0.10, 0.36), (0.45, 0.50), (0.85, 0.46),
                    (1.15, 0.22), (1.35, -0.30), (1.62, -0.90), (2.2, -1.05), (2.9, -1.10)]
            hl = [Fp(t_, v, clampit=True)[0] for (t_, v) in line]
            xs = [p[0] for p in hl]
            top = polyp(hl + [(max(xs) * 1.5 + 0.03, ry * 1.9), (min(xs) * 1.5 - 0.03, ry * 1.9)])
            bobo = []
            for i in range(24):
                ph = 2 * math.pi * i / 24
                x, y = math.cos(ph), math.sin(ph)
                if y < 0:
                    y *= 1.28
                bobo.append((x * rx * 1.12 - hdir * 0.06 * rx * abs(sY), y * ry * 1.07 + 0.03 * ry))
            cap = op(top, smooth(bobo), skia.PathOp.kIntersect_PathOp)
            front.append(R(cap))
        return back, front, face


def brad(cv, th, p, r):
    """A brass paper fastener: a domed head, a dark rim, a specular point."""
    x, y = p
    r = max(1.2, r)
    sh = skia.Paint(AntiAlias=True)
    sh.setColor4f(skia.Color4f(0, 0, 0, 0.45))
    sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.6, 0.35 * r)))
    cv.drawCircle(x + 0.25 * r, y + 0.35 * r, r, sh)
    base = skia.Paint(AntiAlias=True)
    base.setShader(skia.GradientShader.MakeRadial(center=(x - 0.35 * r, y - 0.35 * r), radius=1.5 * r,
                                                  colors=[skia.Color(255, 240, 190), skia.Color(*BRASS), skia.Color(120, 84, 30)], positions=[0.0, 0.45, 1.0]))
    cv.drawCircle(x, y, r, base)
    rim = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(0.6, 0.16 * r))
    rim.setColor4f(skia.Color4f(0.30, 0.20, 0.06, 0.8))
    cv.drawCircle(x, y, r, rim)
    hp = skia.Paint(AntiAlias=True)
    hp.setColor4f(skia.Color4f(1, 1, 0.94, 0.95))
    cv.drawCircle(x - 0.35 * r, y - 0.38 * r, 0.26 * r, hp)


def envelope_parts(cen, ang, k, d, w=0.17, h=0.098, flap=True, tint=ENVELOPE):
    """A manila pay envelope centred at cen (world), turned by ang (radians), as layer items."""
    W, H = w * k / 2, h * k / 2
    ca, sa = math.cos(ang), math.sin(ang)

    def P(u, v):
        return (cen[0] + u * ca - v * sa, cen[1] + u * sa + v * ca)
    body = polyp([P(-W, -H), P(W, -H), P(W, H), P(-W, H)])
    items = [(body, tint, 0.75, True, None)]
    if flap:
        fl = polyp([P(-W, H), P(W, H), P(W * 0.05, H * 0.05)])
        items.append((fl, dark(tint, 0.90), 0.45, False, None))
        items.append(('ink', polyp([P(-W * 0.94, H * 0.94), P(W * 0.94, H * 0.94), P(W * 0.05, H * 0.10), P(W * 0.05, H * 0.02)]), dark(tint, 0.62), 0.35))
        items.append(('brad', P(W * 0.05, H * 0.12), 0.0085 * k))
    # a printed ruling for the pay (lines only, no figures)
    for i in range(3):
        y = -H * 0.30 - i * H * 0.20
        items.append(('ink', polyp([P(-W * 0.78, y + H * 0.035), P(-W * 0.78 + W * (0.9 if i < 2 else 0.6), y + H * 0.035), P(-W * 0.78 + W * (0.9 if i < 2 else 0.6), y - H * 0.035),
                                     P(-W * 0.78, y - H * 0.035)]), (120, 92, 50), 0.55))
    return items


def draw_envelope(th, cen, ang, z, light=1.0, edge=(255, 238, 214), k=1.0, shadow=True):
    """A loose envelope (on a table, in the air) at depth z."""
    sc = th.scale(z)
    ox, oy = th.proj(0.0, 0.0, z)
    M = skia.Matrix()
    M.setAll(sc, 0, ox, 0, -sc, oy, 0, 0, 1)
    items = envelope_parts(cen, ang, k, 1)
    pts = [(ox + (cen[0] + dx) * sc, oy - (cen[1] + dy) * sc) for dx in (-0.12 * k, 0.12 * k) for dy in (-0.12 * k, 0.12 * k)]
    box = bounds(pts, 8)

    def dr(cv):
        for it in items:
            if it[0] == 'brad':
                X, Y = ox + it[1][0] * sc, oy - it[1][1] * sc
                brad(cv, th, (X, Y), it[2] * sc)
            elif it[0] == 'ink':
                p = skia.Paint(AntiAlias=True)
                rgb, a_ = it[2], it[3]
                p.setColor4f(skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a_))
                cv.drawPath(tpath(it[1], M), p)
            else:
                pth, rgb, ea = it[0], it[1], it[2]
                sp_ = tpath(pth, M)
                cv.drawPath(sp_, th.paper(rgb, tile_px=150, seed=5))
                th.edge(cv, sp_, rgb255=edge, width=max(1.0, 0.55 * th.k), a=ea)
    s_ = max(1.0, 0.012 * sc)
    th.sheet(dr, shadow=(0.6 * s_, 1.2 * s_, 1.5 * s_, 0.5) if shadow else None, light=light, box=box)
    return box


# =====================================================================================================================
# the walk
# =====================================================================================================================
class Walk:
    """Steps from x0 to x1 along the puppet's plane, starting at t0, feet together at both ends.

    The feet are planted where they land and never slide. Each step: the foot rolls off its toe, swings through
    (the knee folds, the foot clears the ground), and lands on its heel with the toe up, then rolls flat. The pelvis
    is carried between the feet, and its height comes from the legs themselves: high over the standing leg, low when
    both feet are down, which is the bob of a real walk."""

    def __init__(self, puppet, x0, x1, t0, step=0.34, tstep=0.50, first='near'):
        self.p = puppet
        k = puppet.k
        self.x0, self.x1, self.t0 = x0, x1, t0
        self.d = 1 if x1 >= x0 else -1
        D = abs(x1 - x0)
        n = max(1, int(round(D / (step * k * 2))))
        Ls = D / n / 2                                  # half of a stride
        self.T = tstep
        self.Ls = Ls
        feet = {'near': x0, 'far': x0}
        mover = first
        other = 'far' if first == 'near' else 'near'
        ev = []                                         # (foot, from, to, lift time, land time)
        t = t0
        steps = []
        # first step: half a stride; then full strides; a closing step brings the feet together
        steps.append((mover, x0 + self.d * Ls))
        pos = {mover: x0 + self.d * Ls, other: x0}
        cur = other
        while True:
            nxt = pos[cur] + self.d * 2 * Ls
            if self.d * (nxt - x1) > 1e-6:
                break
            steps.append((cur, nxt))
            pos[cur] = nxt
            cur = 'far' if cur == 'near' else 'near'
        if abs(pos[cur] - x1) > 1e-4 or abs(pos['far' if cur == 'near' else 'near'] - x1) > 1e-4:
            steps.append((cur, x1))
            pos[cur] = x1
        for i, (foot, to) in enumerate(steps):
            T = tstep * (1.18 if i == 0 else 1.22 if i == len(steps) - 1 else 1.0)
            sw = 0.80 * T
            ev.append((foot, feet[foot], to, t, t + sw))
            feet[foot] = to
            t += T
        self.ev = ev
        self.t_end = ev[-1][4]
        # pelvis keys: before the walk, at each landing between the feet, after the walk
        keys = [(t0 - 0.30, x0), (t0 + 0.05, x0)]
        fp = {'near': x0, 'far': x0}
        for (foot, a, b, tl, td) in ev:
            fp[foot] = b
            keys.append((td + 0.04, (fp['near'] + fp['far']) / 2))
        keys.append((self.t_end + 0.30, x1))
        keys.append((self.t_end + 1.0, x1))
        self.keys = keys

    def foot(self, side, t):
        """(along-path x of the ankle, ankle height, foot angle, planted 0..1) for one foot at time t."""
        p = self.p
        k = p.k
        d = self.d
        ah = p.ankle_h
        heel_b, toe_f = 0.055 * k, 0.175 * k
        mine = [e for e in self.ev if e[0] == side]
        x = self.x0
        state = None
        for (foot, a, b, tl, td) in mine:
            if t < tl:
                state = ('stand', a, tl)
                break
            if t < td:
                state = ('swing', a, b, tl, td)
                break
            x = b
        if state is None:
            state = ('stand', x, None)
        if state[0] == 'stand':
            xs = state[1]
            # just landed? roll from heel to flat
            land = None
            for (foot, a, b, tl, td) in mine:
                if td <= t and abs(b - xs) < 1e-6:
                    land = td
            ang = 0.0
            ax, ay = xs, ah
            if land is not None and t - land < 0.16:
                g = 0.30 * (1 - ss((t - land) / 0.16))
                hx, hy_ = xs - d * heel_b, 0.0
                ax = hx + d * (heel_b * math.cos(g) - ah * math.sin(g))
                ay = hy_ + heel_b * math.sin(g) + ah * math.cos(g)
                ang = g
            # about to lift? the heel comes up, the foot pivots on the toe
            if state[2] is not None and state[2] - t < 0.22 * self.T:
                g = -0.55 * ss(1 - (state[2] - t) / (0.22 * self.T))
                tx, ty = xs + d * toe_f, 0.0
                ax = tx + d * (-toe_f * math.cos(g) - ah * math.sin(g))
                ay = ty + (-toe_f) * math.sin(g) + ah * math.cos(g)
                ang = g
            return ax, ay, ang, 1.0
        _, a, b, tl, td = state
        u = (t - tl) / (td - tl)
        # take-off ankle (toe pivot at -0.55) and landing ankle (heel pivot at +0.30)
        g0, g1 = -0.55, 0.30
        tx = a + d * toe_f
        x0_ = tx + d * (-toe_f * math.cos(g0) - ah * math.sin(g0))
        y0_ = -toe_f * math.sin(g0) + ah * math.cos(g0)
        hx = b - d * heel_b
        x1_ = hx + d * (heel_b * math.cos(g1) - ah * math.sin(g1))
        y1_ = heel_b * math.sin(g1) + ah * math.cos(g1)
        e = ss(u) * 0.85 + u * 0.15
        ax = lerp(x0_, x1_, e)
        ay = lerp(y0_, y1_, u) + 0.085 * k * math.sin(math.pi * min(1.0, u * 1.15)) ** 1.2 * (abs(b - a) / (2 * self.Ls + 1e-6)) ** 0.5
        ang = lerp(g0, g1, ss(u))
        return ax, ay, ang, 0.0

    def pelvis_x(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            return ks[0][1]
        if t >= ks[-1][0]:
            return ks[-1][1]
        # monotone cubic (Fritsch-Carlson) through the keys
        xs = [q[0] for q in ks]
        ys = [q[1] for q in ks]
        n = len(xs)
        dk = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
        m = [dk[0]] + [0.0 if dk[i - 1] * dk[i] <= 0 else (dk[i - 1] + dk[i]) / 2 for i in range(1, n - 1)] + [dk[-1]]
        for i in range(n - 1):
            if dk[i] == 0:
                m[i] = m[i + 1] = 0.0
            else:
                a_, b_ = m[i] / dk[i], m[i + 1] / dk[i]
                h = a_ * a_ + b_ * b_
                if h > 9:
                    tau = 3 / math.sqrt(h)
                    m[i], m[i + 1] = tau * a_ * dk[i], tau * b_ * dk[i]
        i = max(j for j in range(n - 1) if xs[j] <= t)
        h = xs[i + 1] - xs[i]
        u = (t - xs[i]) / h
        h00, h10, h01, h11 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u, -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
        return h00 * ys[i] + h10 * h * m[i] + h01 * ys[i + 1] + h11 * h * m[i + 1]

    def _pel_y(self, t, yaw):
        p = self.p
        k = p.k
        c = math.cos(min(1.0, abs(yaw)) * math.pi / 2)
        px = self.pelvis_x(t)
        L = (p.thigh + p.shin) * 0.992
        y = p.stand_h
        for side, sg in (('near', -1), ('far', 1)):
            ax, ay, ang, pl = self.foot(side, t)
            hx = px + sg * self.d * p.hipw / 2 * c
            if pl > 0.5:
                dx = hx - (ax + sg * self.d * p.hipw / 2 * c)
                reach = math.sqrt(max(0.0, L * L - dx * dx)) + ay + 0.02 * k
                y = min(y, reach)
        return y

    def pose(self, t, yaw, lean=0.05):
        """The walking pose at time t, the body turned to yaw (sign = direction of travel)."""
        p = self.p
        k = p.k
        d = 1 if yaw >= 0 else -1
        c = math.cos(min(1.0, abs(yaw)) * math.pi / 2)
        px = self.pelvis_x(t)
        # pelvis height from the legs, softened over a few hundredths of a second (deterministic in t)
        py = sum(self._pel_y(t + o, yaw) for o in (-0.04, -0.02, 0.0, 0.02, 0.04)) / 5 - 0.008 * k
        legs = {}
        fx = {}
        for side, sg in (('near', -1), ('far', 1)):
            ax, ay, ang, pl = self.foot(side, t)
            legs[side] = dict(ankle=(ax + sg * d * p.hipw / 2 * c, ay), foot=ang, planted=pl)
            fx[side] = ax
        moving = 1.0 - ramp(t, self.t_end - 0.1, self.t_end + 0.35)
        moving *= ramp(t, self.t0 - 0.05, self.t0 + 0.25)
        # arms swing against the legs
        sw = {}
        for side, other in (('near', 'far'), ('far', 'near')):
            off = (fx[other] - px) * self.d / (self.Ls * 2 + 1e-6)
            sw[side] = 0.55 * off * moving
        pose = dict(yaw=yaw, pelvis=(px, py), lean=lean * moving + 0.02, breath=0.0, shrug=0.0, slump=0.0, legs=legs,
                    arms={'near': dict(a1=0.06 + sw['near'], a2=0.20 + 0.25 * max(0.0, sw['near']), target=None, hold=None),
                          'far': dict(a1=0.04 + sw['far'], a2=0.20 + 0.25 * max(0.0, sw['far']), target=None, hold=None)},
                    head=default_head(), ground=0.0)
        pose['head']['pitch'] = -0.05 * moving
        pose['head']['tilt'] = 0.02 * math.sin((px - self.x0) / (self.Ls * 2 + 1e-6) * math.pi * 2) * moving
        return pose

    def contacts(self):
        """(time, foot) of every heel strike: footsteps for the sound designer."""
        return [(e[4], e[0]) for e in self.ev]


# =====================================================================================================================
# a model sheet, for checking the puppets
# =====================================================================================================================
def model_sheet(out, W=1920, H=1080):
    from PIL import Image
    th = Theater(W, H)
    th.set_cam((0.0, 1.0, -4.2), 0.95, 0.52, 0.0)
    th.start('sheet')

    def back(c):
        p = skia.Paint()
        p.setShader(grad([(0, 0), (0, H)], [(0.0, (0.10, 0.12, 0.12)), (1.0, (0.03, 0.04, 0.05))]))
        c.drawRect(skia.Rect.MakeWH(W, H), p)
    th.glow(back)
    th.sheet(lambda c: c.drawRect(skia.Rect.MakeLTRB(0, th.proj(0, 0, 0)[1], W, H), th.paper((60, 70, 66), tile_px=380)), light=0.5)
    looks = [
        ('man', 0.45, dict(smile=0.6, gaze=(0.6, 0.1))),
        ('woman', -0.45, dict(smile=0.7, brow=0.3, gaze=(-0.6, 0.1))),
        ('single_m', 0.0, dict(worry=0.8, smile=-0.4, gaze=(0, -0.2))),
        ('single_w', 0.85, dict(brow=0.6, open=0.4, gaze=(0.5, 0.4))),
    ]
    xs = [-2.4, -0.8, 0.8, 2.4]
    for (kind, yaw, hd), x in zip(looks, xs):
        pp = Puppet(kind)
        po = pp.stand(x, yaw, weight=0.5, breath=0.5)
        po['head'].update(hd)
        po['arms']['near']['hold'] = ('envelope', 0.9) if kind != 'single_w' else None
        if kind == 'single_w':
            po['arms']['near']['target'] = (x + 0.30, 1.05)
            po['arms']['near']['hold'] = ('envelope', 0.5)
        pp.draw(th, po, 0.0, light=1.0, rim=(2.0, 2.0, (255, 236, 200), 0.6))
    img = th.develop(bloom=0.3, thresh=0.9, grain=0.01, exposure=1.6)
    Image.fromarray(img).save(out, quality=92)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'sheet':
        W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1920, 1080)
        model_sheet(sys.argv[2], W, H)
