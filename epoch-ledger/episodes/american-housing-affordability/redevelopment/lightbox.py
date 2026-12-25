"""A paper lightbox filmed by a multiplane camera.

The picture is built the way a backlit paper theatre makes one. A panel of light stands at the back. Sheets of
paper stand in front of it at different depths. Every sheet multiplies the light behind it by what the paper lets
through, a thin front light adds the paper's own colour, and small lamps (windows, lit lettering) add light of their
own. A camera with a real position, focal length and aperture looks through the stack, so sheets shift against each
other as it moves and go soft when they leave the plane of focus. Light is kept in linear floating point until the
lens: bloom, vignette, a film curve and grain.

Drawing is vector (Skia), in metres, redrawn for every frame at the frame's own scale, so nothing is ever enlarged.
"""
import math
import os

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
GAMMA = 2.2
_DEC = (np.arange(256, dtype=np.float32) / 255.0) ** GAMMA          # paper values are drawn gamma-encoded


def enc(v):
    """Linear transmission 0..1 -> the 8-bit value drawn on a sheet."""
    return float(max(0.0, min(1.0, v))) ** (1.0 / GAMMA)


def col(r, g, b, a=1.0):
    return skia.Color4f(enc(r), enc(g), enc(b), a)


def lerp(a, b, u):
    return a + (b - a) * u


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ss(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def ramp(t, a, b):
    """0 before a, 1 after b, smooth between."""
    return ss((t - a) / (b - a)) if b > a else float(t >= b)


def eout(u, p=3.0):
    u = clamp(u)
    return 1 - (1 - u) ** p


def ein(u, p=3.0):
    return clamp(u) ** p


def spring(u, freq=3.2, damp=5.0):
    """0 -> 1 with a damped overshoot; u in seconds since release."""
    if u <= 0:
        return 0.0
    return 1 - math.exp(-damp * u) * math.cos(2 * math.pi * freq * u)


class Cam:
    """Camera on a stand in front of the stage. D is its distance from the action plane (z = 0).

    (cx, eye) is where the lens is. The frame is centred on height cy of the action plane: when cy differs from eye
    the lens is shifted, as on a view camera, so a low eye can still frame tall things without tilting."""

    def __init__(self, cx=0.0, cy=2.0, D=12.0, width=11.0, focus=0.0, ap=0.10, sx=0.0, sy=0.0, eye=None):
        self.cx, self.cy, self.D, self.width, self.focus, self.ap, self.sx, self.sy = cx, cy, D, width, focus, ap, sx, sy
        self.eye = cy if eye is None else eye
        self.f = None

    def setup(self, W, D_ref=12.0):
        # focal length in pixels: `width` metres of the action plane fill the frame when D == D_ref
        self.f = W / self.width * D_ref
        self.rise = self.f / self.D * (self.cy - self.eye)
        return self

    def scale(self, z):
        return self.f / (self.D + z)

    def sigma(self, z):
        """Gaussian blur (pixels) of a sheet at depth z for this focus and aperture."""
        d, df = self.D + z, self.D + self.focus
        return 0.5 * self.ap * self.f * abs(1.0 / df - 1.0 / d)

    def matrix(self, z, W, H):
        s = self.scale(z)
        m = skia.Matrix()
        m.setAll(s, 0, W / 2 - s * self.cx + self.sx, 0, -s, H / 2 + s * self.eye + self.sy + self.rise, 0, 0, 1)
        return m

    def to_screen(self, x, y, z, W, H):
        s = self.scale(z)
        return W / 2 + s * (x - self.cx) + self.sx, H / 2 - s * (y - self.eye) + self.sy + self.rise

    def span(self, z, W, H):
        """World rectangle seen at depth z: (x0, y0, x1, y1)."""
        s = self.scale(z)
        ymid = self.eye + (self.sy + self.rise) / s
        return self.cx - (W / 2 + self.sx) / s, ymid - H / 2 / s, self.cx + (W / 2 - self.sx) / s, ymid + H / 2 / s


def make_paper(seed=3, n=512):
    """A tileable sheet of paper as light sees it: cloudy density plus fibres. Values around 1."""
    rng = np.random.default_rng(seed)

    def cloud(k):
        a = rng.standard_normal((n // k, n // k)).astype(np.float32)
        a = np.kron(a, np.ones((k, k), np.float32))
        for _ in range(3):
            a = (a + np.roll(a, k // 2 or 1, 0) + np.roll(a, -(k // 2 or 1), 0) + np.roll(a, k // 2 or 1, 1) + np.roll(a, -(k // 2 or 1), 1)) / 5
        return a / (a.std() + 1e-6)

    tex = 0.5 * cloud(64) + 0.35 * cloud(16) + 0.25 * cloud(4) + 0.18 * cloud(1)
    surf = skia.Surface(n, n)
    c = surf.getCanvas()
    c.clear(skia.ColorBLACK)
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style)
    for i in range(1400):                                   # fibres, drawn wrapped so the tile repeats
        x, y = rng.uniform(0, n, 2)
        L = rng.uniform(6, 34)
        a = rng.uniform(0, math.pi)
        bend = rng.uniform(-0.5, 0.5)
        v = int(rng.uniform(40, 150))
        p.setColor(skia.Color(v, v, v))
        p.setStrokeWidth(rng.uniform(0.5, 1.3))
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                path = skia.Path()
                path.moveTo(x + ox, y + oy)
                path.quadTo(x + ox + math.cos(a + bend) * L / 2, y + oy + math.sin(a + bend) * L / 2, x + ox + math.cos(a) * L, y + oy + math.sin(a) * L)
                c.drawPath(path, p)
    fib = surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0].astype(np.float32) / 255.0
    tex = tex / (np.abs(tex).max() + 1e-6)
    t = 0.86 + 0.10 * tex - 0.22 * fib                      # fibres are denser: a little darker against the light
    t = np.clip(t, 0.45, 1.0)
    u8 = (t * 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([u8, u8, u8, np.full_like(u8, 255)])))


class Stage:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.info = skia.ImageInfo.MakeN32Premul(W, H)
        self.sa = skia.Surface.MakeRaster(self.info)
        self.sb = skia.Surface.MakeRaster(self.info)
        self.paper_img = make_paper()
        self._shaders = {}
        self._fonts = {}
        rng = np.random.default_rng(11)
        g = rng.standard_normal((4, H, W)).astype(np.float32)
        self.grain = g
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r2 = ((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (W / 2)) ** 2
        self.vig = (1.0 / (1.0 + 0.55 * r2) ** 2).astype(np.float32)[..., None]
        self.px = W / 1920.0

    # ---- paper paints -------------------------------------------------------------------------------------------
    def paper(self, r, g, b, grain=1.0, tile=0.9, rough=0.0, seed=1):
        """Paint for a sheet that lets (r, g, b) of the light through. tile: metres per repeat of the paper texture."""
        key = (round(r, 4), round(g, 4), round(b, 4), round(grain, 3), tile, rough, seed)
        if key not in self._shaders:
            m = skia.Matrix()
            m.setScale(tile / 512.0, tile / 512.0)
            tex = self.paper_img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), m)
            if grain < 1.0:
                tex = skia.Shaders.Blend(skia.Blender.Arithmetic(0, grain, 1 - grain, 0, False), tex, skia.Shaders.Color(skia.ColorWHITE)) if hasattr(skia, 'Blender') else tex
            sh = skia.Shaders.Blend(skia.BlendMode.kModulate, skia.Shaders.Color(col(r, g, b)), tex)
            p = skia.Paint(AntiAlias=True)
            p.setShader(sh)
            if rough > 0:
                p.setPathEffect(skia.PathEffect.MakeCompose(skia.CornerPathEffect.Make(rough * 2.5), skia.DiscretePathEffect.Make(rough * 9, rough, seed)))
            self._shaders[key] = p
        return self._shaders[key]

    def face(self, name, wght=None):
        """A typeface from the fonts folder; wght picks a weight of a variable font."""
        key = (name, wght)
        if key not in self._fonts:
            tf = skia.Typeface.MakeFromFile(os.path.join(FONTS, name))
            if wght is not None:
                P = skia.FontArguments.VariationPosition
                coords = P.Coordinates([P.Coordinate(int.from_bytes(b'wght', 'big'), float(wght)), P.Coordinate(int.from_bytes(b'opsz', 'big'), 72.0)])
                pos = P(coords)
                args = skia.FontArguments()
                args.setVariationDesignPosition(pos)
                tf = tf.makeClone(args)
                self._fonts[('keep',) + key] = (coords, pos, args)     # the clone refers to these
            f = skia.Font(tf, 100.0)
            f.setSubpixel(True)
            f.setLinearMetrics(True)
            f.setHinting(skia.FontHinting.kNone)
            self._fonts[key] = (f, f.getMetrics().fCapHeight / 100.0)
            self._fonts[('tf',) + key] = tf
        return self._fonts[key]

    def sized(self, name, px, wght=None):
        """A font at a size in pixels, for lettering drawn straight onto the screen."""
        self.face(name, wght)
        f = skia.Font(self._fonts[('tf', name, wght)], px)
        f.setSubpixel(True)
        f.setLinearMetrics(True)
        f.setHinting(skia.FontHinting.kNone)
        return f

    def text(self, s, x, y, cap, name='BigShouldersStencil-VF.ttf', wght=800, align='c', track=0.0):
        """Outline of a line of text in the y-up world. cap: height of a capital letter in metres; baseline at (x, y).
        Returns (path, width). track is extra space between letters, in cap heights."""
        f, capr = self.face(name, wght)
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
                m.setAll(k, 0, ox, 0, -k, y, 0, 0, 1)
                out.addPath(gp, m)
            ox += w + track * cap
        return out, total

    # ---- one sheet --------------------------------------------------------------------------------------------
    @staticmethod
    def travel(cam, z, W, H):
        """How far (pixels, x and y) a sheet at depth z slides across the frame while the shutter is open.

        The camera carries its own positions at shutter-open and shutter-close, and the spread to give a streak of
        that length (cam.shutter). Every sheet slides by a different amount, which is parallax, so each gets its own
        blur: the near branch streaks, the hills hardly move. Returned as a gaussian spread in pixels."""
        ends = getattr(cam, 'shutter', None)
        if not ends:
            return 0.0, 0.0
        s = cam.scale(z)
        x, y = cam.cx - cam.sx / s, cam.eye + (cam.sy + cam.rise) / s            # the point at the middle of the frame
        tx = ty = 0.0
        pts = ((0, 0), (-0.4, -0.4), (0.4, -0.4), (-0.4, 0.4), (0.4, 0.4))        # the middle and towards the corners:
        for u, v in pts:                                                         # a change of scale moves the edges only
            px, py = x + u * W / s, y + v * H / s
            (xa, ya), (xb, yb) = ends[0].to_screen(px, py, z, W, H), ends[1].to_screen(px, py, z, W, H)
            tx += abs(xb - xa)
            ty += abs(yb - ya)
        return tx / len(pts) * ends[2], ty / len(pts) * ends[2]

    def _blurred(self, draw, m, sigma, clear, travel=(0.0, 0.0)):
        c = self.sa.getCanvas()
        c.resetMatrix()
        c.clear(clear)
        c.save()
        c.setMatrix(m)
        draw(c)
        c.restore()
        # the streak is drawn as a gaussian of that spread; spreads add in quadrature
        sx = math.sqrt(sigma * sigma + travel[0] * travel[0])
        sy = math.sqrt(sigma * sigma + travel[1] * travel[1])
        if max(sx, sy) < 0.35:
            return self.sa.toarray(colorType=skia.kRGBA_8888_ColorType)
        img = self.sa.makeImageSnapshot()
        c2 = self.sb.getCanvas()
        c2.resetMatrix()
        c2.clear(clear)
        p = skia.Paint()
        p.setImageFilter(skia.ImageFilters.Blur(sx, sy, skia.TileMode.kClamp))
        p.setBlendMode(skia.BlendMode.kSrc)
        c2.drawImage(img, 0, 0, skia.SamplingOptions(), p)
        return self.sb.toarray(colorType=skia.kRGBA_8888_ColorType)

    def transmit(self, L, cam, z, draw, extra=0.0, front=None, fill=0.0):
        """Stand a sheet at depth z: light behind it is multiplied by what the paper lets through."""
        a = self._blurred(draw, cam.matrix(z, self.W, self.H), cam.sigma(z) + extra, skia.ColorWHITE, self.travel(cam, z, self.W, self.H))
        T = _DEC[a[..., :3]]
        np.multiply(L, T, out=L)
        if front is not None and fill > 0:
            dark = 1.0 - T.mean(axis=2, keepdims=True)          # how much paper stands here
            L += dark * (np.asarray(front, np.float32) * fill)
        return T

    def emit(self, L, cam, z, draw, gain=1.0, extra=0.0, screen_space=False, rows=None):
        """Lamps on a sheet at depth z: drawn in colour on black, added to the light.

        rows: an optional gain for each row of the frame, to hold lamps down in part of it."""
        m = skia.Matrix() if screen_space else cam.matrix(z, self.W, self.H)
        a = self._blurred(draw, m, (0.0 if screen_space else cam.sigma(z)) + extra, skia.ColorBLACK,
                          (0.0, 0.0) if screen_space else self.travel(cam, z, self.W, self.H))
        E = _DEC[a[..., :3]] * np.float32(gain)
        if rows is not None:
            E *= rows[:, None, None]
        L += E

    # ---- lens -------------------------------------------------------------------------------------------------
    @staticmethod
    def _box(a, r):
        if r < 1:
            return a
        for ax in (0, 1):
            c = np.cumsum(np.concatenate([np.repeat(a.take([0], ax), r + 1, ax), a, np.repeat(a.take([-1], ax), r, ax)], ax), ax, dtype=np.float32)
            n = a.shape[ax]
            a = (c.take(range(2 * r + 1, 2 * r + 1 + n), ax) - c.take(range(0, n), ax)) / (2 * r + 1)
        return a

    def _up(self, a):
        from PIL import Image
        return np.dstack([np.asarray(Image.fromarray(np.ascontiguousarray(a[..., i]), 'F').resize((self.W, self.H), Image.BILINEAR)) for i in range(3)])

    def shafts(self, L, sx, sy, amount=0.5, thresh=1.1, steps=14, reach=0.42):
        """Light in the air of the box: what is brighter than thresh is smeared away from the lamp at (sx, sy)."""
        if amount <= 0.01:
            return
        from PIL import Image
        k = 4
        h, w = self.H // k, self.W // k
        small = L[:h * k, :w * k].reshape(h, k, w, k, 3).mean((1, 3))
        peak = small.max(axis=2, keepdims=True)
        hot = np.minimum(small * (np.maximum(peak - thresh, 0) / (peak + 1e-6)), 6.0)      # keeps the hue of what it spreads
        cx, cy = sx / k, sy / k
        acc = np.zeros_like(hot)
        chans = [Image.fromarray(np.ascontiguousarray(hot[..., i]), 'F') for i in range(3)]
        for j in range(1, steps + 1):
            s = 1.0 - reach * j / steps              # sample nearer the lamp: light streams outward
            wgt = (1 - j / (steps + 1)) ** 1.5
            for i in range(3):
                acc[..., i] += np.asarray(chans[i].transform((w, h), Image.AFFINE, (s, 0, cx * (1 - s), 0, s, cy * (1 - s)), Image.BILINEAR)) * wgt
        acc *= amount * 2.2 / steps
        L += self._up(self._box(acc, 1))

    def bloom(self, L, amount=0.5, thresh=0.9):
        k = 4
        h, w = self.H // k, self.W // k
        small = L[:h * k, :w * k].reshape(h, k, w, k, 3).mean((1, 3))
        peak = small.max(axis=2, keepdims=True)
        hot = small * (np.maximum(peak - thresh, 0) / (peak + 1e-6))                        # keeps the hue of what it spreads
        r = max(1, int(round(3 * self.px)))
        tight = self._box(self._box(hot, r), r)
        wide = self._box(self._box(self._box(hot, r * 5), r * 5), r * 4)
        vwide = self._box(self._box(small, r * 14), r * 12)        # veil: the whole box glows a little
        L += self._up(tight * 0.55 + wide * 0.65) * amount
        L += self._up(vwide) * (0.045 * amount)

    def develop(self, L, frame=0, grain=0.018, exposure=1.0, weave=0.0):
        L = L * (self.vig * exposure)
        # film curve (Narkowicz fit of ACES), then display gamma
        x = np.maximum(L, 0)
        y = (x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14)
        y = np.clip(y, 0, 1) ** (1 / 2.2)
        g = self.grain[frame % 4]
        g = np.roll(g, ((frame * 131) % self.H, (frame * 197) % self.W), (0, 1))
        y += (g * grain * (0.35 + 0.65 * (1 - y.mean(axis=2))))[..., None]
        return (np.clip(y, 0, 1) * 255 + 0.5).astype(np.uint8)
