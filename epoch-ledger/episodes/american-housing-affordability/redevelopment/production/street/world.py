"""The paper street: the shared world of the coordinated revision (December 22, 2026), chapters 3 to 6 and the outro.

Chapter 1's paper theater (opening/theater.py, people.py, couple.py) with the sheets that do not change kept as pictures
and laid down again wherever the camera is, so a whole street costs little. Metres; x right, y up, z away; the people
stand near z = 0. Every scene module gives a class with frame(f) -> (H, W, 3) uint8; f is a film frame.
"""
import contextlib
import json
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for _p in (HERE, PROD, os.path.join(PROD, 'ch1'), os.path.join(PROD, 'opening')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import fast                                                                                              # noqa: E402
import people as P                                                                                       # noqa: E402
from people import poly, grad, radial, ss, ramp, eout, ein, lerp, clamp, bump, bounds, blink_at          # noqa: E402
import couple as C                                                                                       # noqa: E402
from single_pay import _mix as mix_pose                                                                  # noqa: E402
from dio import Tree, Rng                                                                                # noqa: E402
import closed_trees                                                                                      # noqa: E402,F401  (no holes at the forks)

FPS = 30
EP = os.path.dirname(os.path.dirname(PROD))
_T = json.load(open(os.path.join(PROD, 'narration_r53', 'data', 'timing.json')))          # Revision 5.2 with one line changed, at 12:56
STEN, FRAU, INTER = 'BigShouldersStencil-VF.ttf', 'Fraunces-600.ttf', 'Inter-SemiBold.otf'
GOLD, TEAL, CORAL, CREAM, AMBER = (1.0, 0.62, 0.17), (0.10, 0.86, 0.90), (1.0, 0.24, 0.12), (1.0, 0.90, 0.72), (1.0, 0.46, 0.10)
INK, RED, GREEN = (38, 34, 32), (156, 44, 32), (70, 104, 76)


def w(line, word=None, n=0, end=False):
    """When a word is spoken (its start, or its end). word: a piece of it, lower case; n: which of several."""
    e = _T[line]
    if word is None:
        return e['e' if end else 's']
    hit = [x for x in e['w'] if word in x[2].lower().replace('\u2019', "'")]
    return hit[n][1 if end else 0]


BL = 0.60                                  # a block: one year of a household's income


def back_out(u, s=1.7):
    u = clamp(u) - 1
    return u * u * ((s + 1) * u + s) + 1


def settle(d, T=0.45, over=0.10):
    """0 to 1 with one small overshoot: how a card lands. d: seconds since it left."""
    if d <= 0:
        return 0.0
    u = d / T
    return 1 - math.exp(-6.2 * u) * math.cos(u * 5.2) * (1 - 0.0 * over) if u < 3 else 1.0


# ---- skies: four stops from the zenith to the horizon, the glow on the horizon, hills, lawn, ambient light --------------
ERAS = {
    '1970': dict(sky=[(0.012, 0.030, 0.026), (0.060, 0.090, 0.050), (0.220, 0.200, 0.070), (0.62, 0.44, 0.14)], glow=(0.95, 0.62, 0.20), hill=(64, 78, 48), lawn=(92, 104, 52),
                 amb=(0.62, 0.56, 0.40), tree=(48, 66, 34), stars=0.5),
    '1981': dict(sky=[(0.030, 0.012, 0.014), (0.110, 0.040, 0.026), (0.360, 0.130, 0.040), (0.92, 0.42, 0.12)], glow=(1.10, 0.46, 0.14), hill=(88, 58, 44), lawn=(96, 84, 50),
                 amb=(0.66, 0.50, 0.38), tree=(58, 52, 34), stars=0.4),
    '1987': dict(sky=[(0.030, 0.016, 0.034), (0.100, 0.050, 0.070), (0.320, 0.150, 0.110), (0.88, 0.48, 0.22)], glow=(1.05, 0.52, 0.22), hill=(84, 66, 66), lawn=(92, 92, 60),
                 amb=(0.66, 0.54, 0.46), tree=(54, 60, 44), stars=0.4),
    '2005': dict(sky=[(0.030, 0.080, 0.150), (0.090, 0.180, 0.260), (0.330, 0.330, 0.280), (0.98, 0.68, 0.34)], glow=(1.10, 0.66, 0.28), hill=(84, 96, 88), lawn=(110, 112, 66),
                 amb=(0.80, 0.72, 0.58), tree=(56, 80, 52), stars=0.0),
    '2011': dict(sky=[(0.014, 0.022, 0.034), (0.036, 0.052, 0.072), (0.090, 0.110, 0.130), (0.22, 0.22, 0.22)], glow=(0.24, 0.24, 0.26), hill=(52, 62, 70), lawn=(74, 80, 66),
                 amb=(0.40, 0.44, 0.50), tree=(34, 44, 44), stars=0.3),
    '2020': dict(sky=[(0.020, 0.048, 0.110), (0.070, 0.130, 0.220), (0.250, 0.260, 0.310), (0.86, 0.62, 0.48)], glow=(0.90, 0.52, 0.34), hill=(74, 88, 104), lawn=(84, 104, 80),
                 amb=(0.54, 0.55, 0.60), tree=(44, 68, 62), stars=0.3),
    '2025': dict(sky=[(0.003, 0.026, 0.040), (0.008, 0.090, 0.110), (0.030, 0.220, 0.230), (0.30, 0.46, 0.38)], glow=(0.28, 0.52, 0.42), hill=(36, 78, 84), lawn=(46, 98, 74),
                 amb=(0.40, 0.55, 0.57), tree=(24, 62, 58), stars=0.8),
    'dawn': dict(sky=[(0.030, 0.090, 0.170), (0.100, 0.200, 0.290), (0.380, 0.320, 0.300), (1.10, 0.66, 0.36)], glow=(1.25, 0.72, 0.36), hill=(70, 92, 104), lawn=(78, 108, 76),
                 amb=(0.70, 0.66, 0.62), tree=(38, 66, 58), stars=0.25),
}
PAL = {   # wall, gable, roof, door, edge
    'cream': ((214, 196, 156), (224, 206, 168), (62, 44, 38), (150, 48, 34), (255, 226, 170)),
    'blue': ((132, 152, 166), (146, 164, 176), (34, 42, 54), (52, 70, 92), (190, 220, 240)),
    'sage': ((150, 166, 140), (164, 178, 152), (46, 48, 44), (176, 118, 44), (226, 232, 200)),
    'rose': ((186, 142, 130), (198, 156, 142), (56, 40, 44), (52, 84, 88), (250, 214, 200)),
    'white': ((206, 214, 208), (216, 222, 216), (46, 54, 60), (30, 96, 110), (236, 246, 246)),
    'grey': ((120, 124, 126), (130, 134, 136), (40, 42, 46), (74, 70, 68), (196, 200, 204)),
}


class Sheet:
    """A stand-in for the theater while a kept sheet is drawn: a plane x0..x1, y0..y1 at ppm pixels per metre."""

    def __init__(self, th, x0, x1, y0, y1, ppm):
        self.th, self.x0, self.x1, self.y0, self.y1, self.ppm = th, x0, x1, y0, y1, ppm
        self.W, self.H = int(math.ceil((x1 - x0) * ppm)), int(math.ceil((y1 - y0) * ppm))
        self.k = th.k
        self.ez = -1e6
        self.st = th.st
        self.sf = skia.Surface.MakeRaster(skia.ImageInfo.Make(self.W, self.H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
        self.c = self.sf.getCanvas()
        self.paper, self.flat, self.edge, self.text = th.paper, th.flat, th.edge, th.text

    def proj(self, x, y, z=0):
        return (x - self.x0) * self.ppm, (self.y1 - y) * self.ppm

    def scale(self, z=0):
        return self.ppm

    def quad(self, pts):
        return poly([self.proj(*q) for q in pts])

    def sheet(self, draw, blur=0.0, shadow=None, light=1.0, box=None):
        if shadow:
            dx, dy, sp, a = shadow
            p = skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(dx, dy, sp, sp, skia.Color4f(0, 0, 0, a).toColor()))
            self.c.saveLayer(None, p)
            draw(self.c)
            self.c.restore()
        else:
            draw(self.c)

    def glow(self, *a, **k):
        pass

    lamp = glow


LEAVE = 0.34                                                                   # seconds a board or card takes to go


def lift_away(out):
    return 0.0 if out is None or out <= 0 else min(1.0, out / LEAVE) ** 2


class World:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.th = fast.Fast(W, H)
        self.k = self.th.k
        self.pics = {}
        self.houses = {}
        self.F = None

    # ---- camera ----------------------------------------------------------------------------------------------------
    @staticmethod
    def path(keys, t):
        """keys: [(t, (x, y, z), f, horizon, ease)], ease of the move that arrives there: 'io', 'lin', 'out', 'cut'."""
        if t <= keys[0][0]:
            a = keys[0]
            return a[1], a[2], a[3], 0.0
        for a, b in zip(keys, keys[1:]):
            if t < b[0]:
                u = (t - a[0]) / (b[0] - a[0])
                e = b[4] if len(b) > 4 else 'io'
                u = 0.0 if e == 'cut' else ss(u) if e == 'io' else eout(u) if e == 'out' else u
                return tuple(lerp(p, q, u) for p, q in zip(a[1], b[1])), lerp(a[2], b[2], u), lerp(a[3], b[3], u), 0.0
        a = keys[-1]
        return a[1], a[2], a[3], 0.0

    def start(self, cam):
        self.th.set_cam(*cam)
        self.th.set_shutter(None)
        self.th.start(None)
        self.lights = []

    # ---- kept sheets -----------------------------------------------------------------------------------------------
    def pic(self, key, region, fn, ppm, blur=0.0, sh=None):
        """The picture of a sheet, and of its shadow (sh = spread in metres), drawn once."""
        hit = self.pics.get(key)
        if hit is None:
            S = Sheet(self.th, *region, ppm)
            fn(S)
            img = S.sf.makeImageSnapshot()
            if blur > 0:
                S2 = Sheet(self.th, *region, ppm)
                S2.c.drawImage(img, 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur * ppm, blur * ppm, skia.TileMode.kDecal)))
                img = S2.sf.makeImageSnapshot()
            shp = None
            if sh:
                q = 0.25                                             # soft, so a quarter of the size is enough
                S3 = Sheet(self.th, region[0] - 3 * sh, region[1] + 3 * sh, region[2] - 3 * sh, region[3] + 3 * sh, ppm * q)
                S3.c.save()
                S3.c.scale(q, q)
                S3.c.drawImage(img, 3 * sh * ppm, 3 * sh * ppm, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear),
                               skia.Paint(ImageFilter=skia.ImageFilters.Blur(sh * ppm, sh * ppm, skia.TileMode.kDecal)))
                S3.c.restore()
                shp = (S3.sf.makeImageSnapshot(), region[0] - 3 * sh, region[3] + 3 * sh, ppm * q)
            img = img.withDefaultMipmaps() if hasattr(img, 'withDefaultMipmaps') else img
            hit = self.pics[key] = (img, region, ppm, shp)
        return hit

    def lay(self, hit, z, x=0.0, y=0.0, s=1.0, light=1.0, gain=1.0, sway=0.0, rot=0.0, a=1.0, shadow=0.5, drop=(0.0, -0.05), clip=None, pivot=None, blur=0.0, sy=1.0):
        """Lay a kept picture at depth z, moved by (x, y) metres and scaled by s about its own origin.
        sway: a lean in x per metre of height. clip: a world y below which nothing shows (the ground)."""
        th = self.th
        img, (x0, x1, y0, y1), ppm, shp = hit
        if a <= 0.003:
            return
        sc = th.scale(z)
        ox, oy = th.proj(x, y, z)

        def mat(ax, ay, pp, dx=0.0, dy=0.0):
            m = skia.Matrix()
            q = s * sc / pp
            u0, v0 = ax * s * sc, ay * s * sc * sy
            m.setAll(q, -sway * q, ox + u0 + sway * v0 + dx * sc, 0, q * sy, oy - v0 - dy * sc, 0, 0, 1)
            if rot:
                r = skia.Matrix()
                px, py = pivot or (0.0, 0.0)
                r.setRotate(-math.degrees(rot), ox + px * sc, oy - py * sc)
                r.preConcat(m)
                return r
            return m
        smp = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
        yc = None if clip is None else th.proj(0, clip, z)[1]

        def put(im, m):
            def d(c):
                if yc is not None:
                    c.clipRect(skia.Rect.MakeLTRB(0, 0, th.W, yc), True)
                c.concat(m)
                c.drawImage(im, 0, 0, smp, skia.Paint(Alphaf=a) if a < 1 else skia.Paint())
            return d
        m = mat(x0, y1, ppm)
        r = m.mapRect(skia.Rect.MakeWH(img.width(), img.height()))
        pre = None
        if shp and shadow > 0:
            ms = mat(shp[1], shp[2], shp[3], *drop)
            pre = (put(shp[0], ms), shadow)
            r.join(ms.mapRect(skia.Rect.MakeWH(shp[0].width(), shp[0].height())))
        th.sheet(put(img, m), blur=blur, light=light, gain=gain, box=r, pre=pre)

    # ---- the sky and the ground --------------------------------------------------------------------------------------
    @staticmethod
    def era(a, b=None, u=0.0):
        A = ERAS[a]
        if b is None or u <= 0:
            return A
        B = ERAS[b]
        mix = lambda p, q: tuple(lerp(i, j, u) for i, j in zip(p, q))
        o = {k: mix(A[k], B[k]) for k in ('glow', 'amb')}
        for k in ('hill', 'lawn', 'tree'):
            o[k] = tuple(int(round(v)) for v in mix(A[k], B[k]))
        o['sky'] = [mix(p, q) for p, q in zip(A['sky'], B['sky'])]
        o['stars'] = lerp(A['stars'], B['stars'], u)
        return o

    def sky(self, E, sun=0.5, t=0.0, clouds=0.6):
        th, W, k = self.th, self.W, self.k
        hy = th.hy
        base = min(th.H, hy + 60 * k)

        def s_(c):
            p = skia.Paint()
            p.setShader(grad([(0, hy - 1.05 * th.H), (0, hy + 30 * k)], list(zip((0.0, 0.45, 0.80, 1.0), E['sky']))))
            c.drawRect(skia.Rect.MakeWH(W, base), p)
        th.glow(s_, box=(0, 0, W, base))

        def g_(c):
            p = skia.Paint()
            g = E['glow']
            p.setShader(radial(W * sun, hy + 20 * k, 1300 * k, [(0.0, tuple(0.62 * v for v in g)), (0.4, tuple(0.20 * v for v in g)), (1.0, (0, 0, 0))]))
            c.drawRect(skia.Rect.MakeWH(W, base), p)
        th.glow(g_, box=(0, 0, W, base))
        if E['stars'] > 0.02:
            rng = Rng(7)

            def st(c):
                p = skia.Paint(AntiAlias=True)
                for _ in range(120):
                    x, y, v = rng.u(0, W), hy - rng.u(0.35, 1.3) * th.H * 0.8, rng.u(0.2, 0.9)
                    v *= 0.75 + 0.25 * math.sin(t * rng.u(1, 3) + 9 * v)
                    p.setColor4f(skia.Color4f(v, v, v * 0.95, 1))
                    c.drawCircle(x, y, rng.u(0.8, 1.9) * k, p)
            th.glow(st, gain=0.6 * E['stars'], box=(0, 0, W, max(1, hy)))
        if clouds > 0:
            def cl(S):
                r = Rng(21)
                for _ in range(9):
                    cx, cy, ln = r.u(-44, 44), r.u(9, 24), r.u(5, 12)
                    pth = skia.Path()
                    x_, top = cx - ln, []
                    pth.moveTo(*S.proj(cx - ln, cy))
                    n = 7
                    for i in range(n):
                        xa, xb = cx - ln + 2 * ln * i / n, cx - ln + 2 * ln * (i + 1) / n
                        pth.quadTo(*S.proj((xa + xb) / 2, cy + 1.6 * math.sin(math.pi * (i + 0.5) / n) + r.u(0.2, 0.8)), *S.proj(xb, cy + 0.5 * math.sin(math.pi * (i + 1) / n)))
                    pth.quadTo(*S.proj(cx, cy - 0.5), *S.proj(cx - ln, cy))
                    S.c.drawPath(pth, th.paper((236, 236, 232), tile_px=420))
            self.lay(self.pic('clouds', (-60, 60, 6, 28), cl, 26 * k * 2, blur=0.05), 60.0, x=0.10 * t, light=tuple(1.0 * a + 0.25 * b for a, b in zip(E['sky'][2], E['glow'])), a=clouds, shadow=0)

    def hills(self, E, gain=1.0, clear=None):
        """clear: x from, x to on the ridge with no round trees, so that none sits behind a head like a halo."""
        th = self.th

        def far(S):
            pts = [S.proj(x, 2.6 + 1.7 * math.sin(x * 0.13 + 1.0) + 0.8 * math.sin(x * 0.37)) for x in np.linspace(-70, 70, 150)]
            S.c.drawPath(poly(pts + [S.proj(70, -3), S.proj(-70, -3)]), th.paper((255, 255, 255), tile_px=520))
            S.edge(S.c, poly(pts + [S.proj(70, -3), S.proj(-70, -3)]), a=0.4)

        def near(S):
            pts = [S.proj(x, 1.3 + 0.9 * math.sin(x * 0.21 + 4.0) + 0.4 * math.sin(x * 0.6)) for x in np.linspace(-60, 60, 160)]
            r = Rng(5)
            for _ in range(70):                                     # a line of far trees on the ridge
                x = r.u(-58, 58)
                y = 1.3 + 0.9 * math.sin(x * 0.21 + 4.0) + 0.4 * math.sin(x * 0.6)
                q = r.u(0.35, 0.95)
                if not clear or not clear[0] < x < clear[1]:
                    S.c.drawCircle(*S.proj(x, y + 0.2), q * S.ppm, th.paper((170, 190, 170), tile_px=240))
            S.c.drawPath(poly(pts + [S.proj(60, -3), S.proj(-60, -3)]), th.paper((225, 230, 225), tile_px=460))
        lin = lambda c, g: tuple(float(v) * g for v in fast.TH.lin(c))
        self.lay(self.pic('far', (-70, 70, -3, 6), far, 30 * self.k * 2, blur=0.02), 46.0, light=lin(E['hill'], 1.5 * gain), shadow=0)
        th.veil(E['glow'], 0.07, th.hy - 200 * self.k, th.hy)
        self.lay(self.pic('near', (-60, 60, -3, 5), near, 38 * self.k * 2), 34.0, light=lin(E['hill'], 0.95 * gain), shadow=0)

    def tree(self, key, x, z, h=6.0, seed=3, t=0.0, E=None, g=1.0, bare=False, col=None, snow=0.0, y=0.0):
        """A kept tree that leans a little in the wind."""
        th = self.th
        T = Tree(0.0, h, seed, spread=1.0, leaf=0.27, density=2.0)

        def leaves(S):
            tr, lv = T.paths(0.0, 0.0)
            m = skia.Matrix()
            ox, oy = S.proj(0, 0)
            m.setAll(S.ppm, 0, ox, 0, -S.ppm, oy, 0, 0, 1)
            a, b = skia.Path(), skia.Path()
            tr.transform(m, a)
            lv.transform(m, b)
            if S.part == 0:
                S.c.drawPath(a, th.paper((92, 70, 54), tile_px=160))
            else:
                S.c.drawPath(b, th.paper((255, 255, 255), tile_px=200))
                S.edge(S.c, b, a=0.35)
        ppm = min(170.0, 1.25 * th.scale(z) / self.k) * self.k
        for part, nm in ((0, 'tr'), (1, 'lv')):
            kk = (key, h, seed, nm)
            if kk not in self.pics:
                Sheet.part = part
                self.pic(kk, (-0.75 * h, 0.75 * h, -0.1, 1.25 * h), leaves, ppm, sh=0.06)
        sway = 0.006 * math.sin(0.9 * t + seed) + 0.003 * math.sin(2.3 * t + 2 * seed)
        L = self.F if self.F is not None else 1.0
        self.lay(self.pics[(key, h, seed, 'tr')], z, x=x, y=y, sway=sway, light=L, gain=0.9 * g, shadow=0.35)
        if not bare:
            c = fast.TH.lin(col or (E or ERAS['2025'])['tree'])
            LL = L * np.asarray(c, np.float32) * 1.9 if not np.isscalar(L) else tuple(1.9 * v for v in c)
            self.lay(self.pics[(key, h, seed, 'lv')], z, x=x, y=y, sway=sway, light=LL, gain=g, shadow=0.35)

    def field(self, E, pools=(), g=1.0):
        """The light on everything that stands: the era's ambient, plus lamps given in the world (x, y, z, radius, colour)."""
        th = self.th
        ps = []
        for (x, y, z, r, c) in pools:
            X, Y = th.proj(x, y, z)
            s = th.scale(z)
            ps.append((X, Y, r * s, r * s, c))
        self.F = th.field(tuple(g * v for v in E['amb']), ps)
        return self.F

    def ground(self, E, walk=(1.25, -4.4), paths=(), road=None, lawn=None, joints=True):
        """The lawn to the horizon, a sidewalk along the front, and paving strips ((x0, z0), (x1, z1), half width)."""
        th, k = self.th, self.k
        W, H, hy = self.W, self.H, th.hy
        zn = th.ez + 0.35
        th.sheet(lambda c: c.drawRect(skia.Rect.MakeLTRB(0, hy - 2 * k, W, H), th.paper(lawn or E['lawn'], tile_px=380)), light=self.F, gain=0.95, box=(0, hy - 3 * k, W, H))
        yy = th.yy
        if walk:
            a, b = walk
            b = max(b, zn)

            def pave(c):
                for (xa, za), (xb, zb), hw in paths:
                    c.drawPath(th.quad([(xa - hw, 0, max(za, zn)), (xa + hw, 0, max(za, zn)), (xb + hw, 0, max(zb, zn)), (xb - hw, 0, max(zb, zn))]), th.paper((178, 180, 170), tile_px=300))
                c.drawPath(th.quad([(-40, 0, a), (40, 0, a), (40, 0, b), (-40, 0, b)]), th.paper((172, 174, 168), tile_px=300))
                if joints:
                    jl = th.flat((0, 0, 0), 0.26, stroke=1.6 * k)
                    for xj in np.arange(-24, 24.1, 1.5):
                        c.drawLine(*th.proj(xj, 0, a), *th.proj(xj, 0, b), jl)
                c.drawLine(*th.proj(-40, 0, a), *th.proj(40, 0, a), th.flat((0, 0, 0), 0.45, stroke=2.2 * k))
                q = th.proj(0, 0, a)[1]
                c.drawLine(0, q - 1.6 * k, W, q - 1.6 * k, th.flat((1, 0.95, 0.85), 0.20, stroke=1.6 * k))
            th.sheet(pave, light=self.F, gain=1.05, box=(0, hy, W, H))

    # ---- a house, kept: its walls and its porch; the windows and the lamp are lit each frame -------------------------------
    def house(self, key, x, z, pal='cream', lit=1.0, win=(1.0, 1.0), t=0.0, y=0.0, s=1.0, light=None, gain=1.0, porch=True, lamp=True, a=1.0, shrubs=True, ppm=None):
        """s < 1 makes a small house (a model of one); y lifts it off the ground."""
        th = self.th
        pp = ppm or min(260.0, 1.15 * s * th.scale(z) / self.k) * self.k
        kb, kp = ('h', key, pal), ('p', key, pal)
        if kb not in self.pics:
            h = C.House(0.0, C.ZH)
            keep = C.WALL, C.GABLE, C.ROOF, C.DOOR, C.EDGE
            C.WALL, C.GABLE, C.ROOF, C.DOOR, C.EDGE = PAL[pal]

            def bk(S):
                S.k = S.ppm / 150.0
                h.back(S, 1.0, porch=False)
                if shrubs:
                    h.shrubs(S, 1.0)
            self.pic(kb, (-5.6, 5.6, -0.2, 5.8), bk, pp, sh=0.10)

            def pr(S):
                S.k = S.ppm / 150.0
                h.porch(S, 1.0)
            if porch:
                self.pic(kp, (-2.4, 2.4, -0.1, 4.5), pr, pp, sh=0.08)
            C.WALL, C.GABLE, C.ROOF, C.DOOR, C.EDGE = keep
        L = self.F if light is None else light
        self.lay(self.pics[kb], z, x=x, y=y, s=s, light=L, gain=gain, a=a, shadow=0.45)
        if a > 0.5:
            self._windows(x, y, z, s, win, t, a)
        if porch:
            self.lay(self.pics[kp], z - 0.85 * s, x=x, y=y, s=s, light=L, gain=gain, a=a, shadow=0.5)
            if lamp and lit > 0.01:
                sc = th.scale(z - 0.85 * s) * s
                X, Y = th.proj(x, y + 2.45 * s, z - 0.85 * s)
                th.glow(lambda c: c.drawCircle(X, Y, 0.075 * sc, th.flat((1.0, 0.9, 0.7))), blur=max(0.4, 0.012 * sc), gain=4.5 * lit * a, box=(X - 0.3 * sc, Y - 0.3 * sc, X + 0.3 * sc, Y + 0.3 * sc))
                th.glow(lambda c: c.drawCircle(X, Y, 0.24 * sc, th.flat((1.0, 0.84, 0.58))), blur=0.16 * sc, gain=1.9 * lit * a, box=(X - sc, Y - sc, X + sc, Y + sc))

    def _windows(self, x, y, z, s, win, t, a=1.0):
        th = self.th
        sc = th.scale(z) * s
        R = lambda u, v: th.proj(x + u * s, y + v * s, z)
        for sx, g in ((-1, win[0]), (1, win[1])):
            if g <= 0.01:
                continue
            wx = sx * C.WIN_X
            a_, b_ = R(wx - 0.62, 2.24), R(wx + 0.62, 1.00)
            fl = 1.0 + 0.02 * math.sin(3.1 * t + 7 * x + sx)

            def glass(c):
                p = skia.Paint(AntiAlias=True)
                p.setShader(grad([(0, a_[1]), (0, b_[1])], [(0.0, (1.0, 0.84, 0.56)), (0.6, (1.0, 0.76, 0.44)), (1.0, (0.85, 0.54, 0.26))]))
                c.drawRect(skia.Rect.MakeLTRB(a_[0], a_[1], b_[0], b_[1]), p)
                q = th.flat((0.10, 0.05, 0.03), 0.86)
                for side in (-1, 1):
                    c.drawPath(poly([R(wx + side * 0.62, 2.24), R(wx + side * 0.32, 2.24), R(wx + side * 0.44, 1.5), R(wx + side * 0.50, 1.0), R(wx + side * 0.62, 1.0)]), q)
                m = th.flat((0.12, 0.10, 0.08), 1.0, stroke=max(1.0, 0.05 * sc))
                c.drawLine(*R(wx, 1.0), *R(wx, 2.24), m)
                c.drawLine(*R(wx - 0.62, 1.62), *R(wx + 0.62, 1.62), m)
            th.glow(glass, gain=1.35 * g * fl * a, box=(a_[0], a_[1], b_[0], b_[1]))
            cx, cy = R(wx, 1.62)

            def spill(c):
                p = skia.Paint(AntiAlias=True)
                p.setShader(radial(cx, cy, 2.0 * sc, [(0.0, (0.9, 0.66, 0.38)), (0.35, (0.42, 0.27, 0.14)), (1.0, (0, 0, 0))]))
                c.drawRect(skia.Rect.MakeLTRB(cx - 2 * sc, cy - 2 * sc, cx + 2 * sc, cy + 2 * sc), p)
            th.glow(spill, gain=0.26 * g * a, box=(cx - 2 * sc, cy - 2 * sc, cx + 2 * sc, cy + 2 * sc))

    def fence(self, z, x0=-14, x1=14, gaps=(), h=0.92, col=(206, 208, 196), gain=1.0):
        th = self.th
        key = ('fence', x0, x1, tuple(gaps), h, col)

        def f(S):
            for xp in np.arange(x0, x1, 0.21):
                if any(a < xp + 0.07 < b for a, b in gaps):
                    continue
                p = poly([S.proj(xp, 0), S.proj(xp + 0.13, 0), S.proj(xp + 0.13, h - 0.08), S.proj(xp + 0.065, h), S.proj(xp, h - 0.08)])
                S.c.drawPath(p, th.paper(col, tile_px=180))
                S.edge(S.c, p, a=0.35)
            segs, cur = [], x0
            for a, b in sorted(gaps):
                segs.append((cur, a))
                cur = b
            segs.append((cur, x1))
            for a, b in segs:
                for yy in (0.26, 0.64):
                    S.c.drawPath(poly([S.proj(a, yy), S.proj(b, yy), S.proj(b, yy + 0.07), S.proj(a, yy + 0.07)]), th.paper(tuple(int(v * 0.86) for v in col), tile_px=200))
        self.lay(self.pic(key, (x0 - 0.2, x1 + 0.2, -0.05, h + 0.1), f, 1.1 * th.scale(z) if key not in self.pics else 1, sh=0.05), z, light=self.F, gain=gain, shadow=0.4)

    # ---- lettering ----------------------------------------------------------------------------------------------------
    def fit(self, s, cap, font, width, track=0.0, wght=800):
        """The cap height at which the line fits the width."""
        _, tw = self.th.text(s, 0, 0, cap, font=font, wght=wght if 'VF' in font else None, track=track)
        return cap if tw <= width else cap * width / tw

    def board(self, cx, cy, w_, h_, lines, d=9.0, lit=1.0, threads=True, face=(20, 24, 32), rim=(255, 220, 160), up=0.45, on=9.0, a=1.0, out=None):
        """A hung board with lamps for letters, in frame units: cx, cy, w_, h_ as shares of the frame height and width.
        lines: [(text, cap share of height, font, colour, gain, row 0..1)]. d: seconds since it began to drop; on: since it lit; out: since it began to lift away."""
        if d <= 0 or a <= 0 or (out or 0) >= LEAVE:
            return
        th, W, H, k = self.th, self.W, self.H, self.k
        T = 0.30
        u = clamp(d / T)
        drop = (1 - ein(u, 1.9)) if d < T else -0.030 * math.exp(-8 * (d - T)) * math.sin(24 * (d - T))
        X, Y, bw, bh = cx * W, cy * H - drop * up * H - lift_away(out) * (cy + h_) * H, w_ * W, h_ * H
        r = skia.Rect.MakeXYWH(X - bw / 2, Y - bh / 2, bw, bh)
        p = skia.Path()
        p.addRoundRect(r, 12 * k, 12 * k)

        def card(c):
            if threads:
                tp = th.flat((0.55, 0.50, 0.40), 0.9, stroke=2.4 * k)
                for sx in (-0.42, 0.42):
                    c.drawLine(X + sx * bw, r.top() + 2, X + sx * bw, -10, tp)
            c.drawPath(p, th.paper(face, tile_px=300))
            th.edge(c, p, rgb255=rim, width=2.4, a=0.75)

        def faded(c):                                                      # a board that dissolves takes its threads, shadow and lamps with it
            c.saveLayer(None, skia.Paint(Alphaf=a))
            card(c)
            c.restore()
        th.sheet(card if a >= 1 else faded, blur=(0.0, 10.0 * k) if 0 < d < T * 0.8 else 0.0, shadow=(6 * k, 13 * k, 13 * k, 0.5 * min(a, 1.0)), light=0.95, box=(r.left() - 20, -14 if threads else r.top() - 20, r.right() + 20, r.bottom() + 20))
        for (s, cap, font, col, g, row, *o) in lines:
            tr = o[0] if o else 0.03
            cp = self.fit(s, cap * H, font, bw * 0.90, tr)
            n, _ = self.letters(s, X, r.top() + row * bh + cp / 2, cp, font=font, track=tr, maxw=0.90 * bw)
            gg = g * lit * clamp(on / 0.12) * (1 + 0.8 * math.exp(-((on - 0.16) / 0.14) ** 2)) if on < 1.5 else g * lit
            gg = gg if a >= 1 else gg * a
            th.lamp(lambda c: c.drawPath(n, th.flat((1, 1, 1))), (r.left() - 10, r.top() - 10, r.right() + 10, r.bottom() + 10), col, gain=gg, soft=11.0, softgain=0.22)

    def print(self, cx, cy, w_, h_, lines, d=9.0, paper=(232, 222, 198), rot=0.0, a=1.0, up=0.0, slide=0.0, threads=False, light=1.0, out=None):
        """A printed paper card in frame units; lines as for board, the colour in 0..255. It leaves the way it came."""
        if d <= 0 or a <= 0 or (out or 0) >= LEAVE:
            return
        th, W, H, k = self.th, self.W, self.H, self.k
        e = settle(d, 0.42)
        o_ = lift_away(out)
        X, Y, bw, bh = (cx + slide * (1 - e + 1.2 * o_)) * W, (cy - up * (1 - e) - (0 if slide else o_ * (cy + h_))) * H, w_ * W, h_ * H
        r = skia.Rect.MakeXYWH(X - bw / 2, Y - bh / 2, bw, bh)
        p = skia.Path()
        p.addRoundRect(r, 7 * k, 7 * k)
        L = []
        for (s, cap, font, col, row, *o) in lines:
            tr = o[0] if o else 0.02
            cp = self.fit(s, cap * H, font, bw * 0.90, tr)
            L.append((self.letters(s, X, r.top() + row * bh + cp / 2, cp, font=font, track=tr, maxw=0.90 * bw)[0], col))

        def card(c):
            if rot:
                c.rotate(math.degrees(rot), X, Y)
            if threads:
                tp = th.flat((0.55, 0.50, 0.40), 0.9, stroke=2.2 * k)
                for sx in (-0.42, 0.42):
                    c.drawLine(X + sx * bw, r.top() + 2, X + sx * bw, -10, tp)
            if a < 1:
                c.saveLayer(None, skia.Paint(Alphaf=a))
            c.drawPath(p, th.paper(paper, tile_px=260))
            th.edge(c, p, width=2.0, a=0.7)
            for n, col in L:
                c.drawPath(n, skia.Paint(AntiAlias=True, Color=skia.Color(*col)))
            if a < 1:
                c.restore()
        ex = bh * 0.3 + abs(rot) * bw
        th.sheet(card, shadow=(4 * k, 9 * k, 10 * k, 0.45 * a), light=light, box=(r.left() - 20 - ex, (-14 if threads else r.top() - ex - 20), r.right() + 20 + ex, r.bottom() + ex + 20))

    def letters(self, s, X, Y, cap, font=STEN, align='c', track=0.02, maxw=None):
        """A line of lettering. The stencil is a narrow face: on signs it is set in its heaviest cut, a tenth wider and a
        little more open, as far as maxw (pixels) allows."""
        if font != STEN:
            return self.th.text(s, X, Y, cap, font=font, wght=800 if 'VF' in font else None, align=align, track=track)
        n, tw = self.th.text(s, X, Y, cap, font=font, wght=900, align=align, track=track + 0.012)
        sx = 1.10 if maxw is None else clamp(maxw / max(tw, 1), 0.90, 1.10)
        m = skia.Matrix()
        m.setScale(sx, 1.0, X, Y)
        n.transform(m)
        return n, tw * sx

    def ink(self, s, x, y, z, cap, col=INK, font=STEN, align='c', a=1.0, light=None, track=0.02, gain=1.0, maxw=None):
        """Lettering painted on something that stands at depth z; cap and position in metres."""
        th = self.th
        X, Y = th.proj(x, y, z)
        cp = cap * th.scale(z)
        n, tw = self.letters(s, X, Y, cp, font=font, align=align, track=track, maxw=None if maxw is None else maxw * th.scale(z))
        p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(col[0] / 255, col[1] / 255, col[2] / 255, a))
        b = n.getBounds()
        th.sheet(lambda c: c.drawPath(n, p), light=self.F if light is None else light, gain=gain, box=(b.left() - 3, b.top() - 3, b.right() + 3, b.bottom() + 3))

    def lamps(self, s, x, y, z, cap, col=GOLD, font=STEN, g=1.0, align='c', track=0.02):
        th = self.th
        X, Y = th.proj(x, y, z)
        cp = cap * th.scale(z)
        n, _ = self.letters(s, X, Y, cp, font=font, align=align, track=track)
        b = n.getBounds()
        th.lamp(lambda c: c.drawPath(n, th.flat((1, 1, 1))), (b.left() - 4, b.top() - 4, b.right() + 4, b.bottom() + 4), col, gain=g, soft=9.0, softgain=0.25)

    # ---- one-off sheets in the world --------------------------------------------------------------------------------------
    def card(self, z, draw, box, shadow=(0.02, 0.04, 0.05, 0.45), light=None, gain=1.0, blur=0.0):
        """draw(c, X, s): X(x, y) gives pixels at depth z, s pixels per metre. box: x0, x1, y0, y1 in metres."""
        th = self.th
        s = th.scale(z)
        X = lambda x, y: th.proj(x, y, z)
        a, b = X(box[0], box[3]), X(box[1], box[2])
        sh = None if not shadow else (shadow[0] * s, shadow[1] * s, max(0.6, shadow[2] * s), shadow[3])
        th.sheet(lambda c: draw(c, X, s), shadow=sh, light=self.F if light is None else light, gain=gain, blur=blur, box=(a[0] - 4, a[1] - 4, b[0] + 4, b[1] + 4))

    @contextlib.contextmanager
    def fade(self, a):
        """Everything drawn inside comes or goes together: a = 0 nothing of it, 1 all of it. For a plate, its lamps and its
        shadow, or a person, that would otherwise be there from one frame to the next."""
        if a >= 1:
            yield
            return
        keep = self.th.L.copy()
        yield
        L = self.th.L
        L *= max(0.0, float(a))
        keep *= 1.0 - max(0.0, float(a))
        L += keep

    def rect(self, z, x0, x1, y0, y1, col, tile=220, r=0.0, edge=0.5, **kw):
        th = self.th

        def d(c, X, s):
            a, b = X(x0, y1), X(x1, y0)
            p = skia.Path()
            p.addRoundRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), r * s, r * s)
            c.drawPath(p, th.paper(col, tile_px=tile))
            if edge:
                th.edge(c, p, a=edge)
        self.card(z, d, (x0, x1, y0, y1), **kw)

    def shade(self, x, z, rx, a=0.5, y=0.0, ry=None):
        """The soft shadow of something standing on the ground."""
        th = self.th
        X, Y = th.proj(x, y, z)
        s = th.scale(z)
        h = (ry or 0.05) * s

        def d(c):
            p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.8, 0.035 * s)))
            c.drawOval(skia.Rect.MakeLTRB(X - rx * s, Y - h, X + rx * s, Y + h), p)
        th.sheet(d, light=0.0, box=(X - rx * s - 0.15 * s, Y - h - 0.15 * s, X + rx * s + 0.15 * s, Y + h + 0.15 * s))

    def blocks(self, n, x, z, wd=2.5, tag=True, face=(206, 186, 150), grow=1.0, lab=None):
        """n blocks (a fraction is cut from the last one), the lowest on the ground; returns the top."""
        th = self.th

        def one(S):
            a, b = S.proj(0, BL), S.proj(wd, 0)
            S.c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), th.paper(face, tile_px=300))
            r = Rng(4)
            for _ in range(26):
                p = S.proj(r.u(0.05, wd - 0.05), r.u(0.05, BL - 0.05))
                S.c.drawCircle(*p, r.u(0.004, 0.011) * S.ppm, th.flat((0.1, 0.07, 0.04), 0.35))
            S.c.drawLine(a[0], a[1] + 2 * self.k, b[0], a[1] + 2 * self.k, th.flat((1, 0.96, 0.85), 0.5, stroke=3 * self.k))
            S.c.drawLine(a[0], b[1] - 2 * self.k, b[0], b[1] - 2 * self.k, th.flat((0, 0, 0), 0.5, stroke=3.4 * self.k))
        hit = self.pic(('block', wd, face), (0, wd, 0, BL), one, 260 * self.k)
        self.shade(x, z, wd / 2 + 0.2, 0.55, ry=0.09)
        y = 0.0
        i = 0
        while y < n * BL - 1e-4:
            hh = min(BL, n * BL - y)
            # the last block may be a part of one: it is clipped at its top
            sc = th.scale(z)
            X0, Yb = th.proj(x - wd / 2, y, z)
            Yt = Yb - hh * sc
            img, (_, _, _, _), ppm, _ = hit
            sh = 1.0 + 0.02 * ((i * 7) % 3 - 1)

            def d(c, X0=X0, Yb=Yb, Yt=Yt):
                c.clipRect(skia.Rect.MakeLTRB(X0 - 2, Yt, X0 + wd * sc + 2, Yb), True)
                c.translate(X0, Yb - BL * sc)
                c.scale(sc / ppm, sc / ppm)
                c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
            th.sheet(d, light=self.F, gain=sh, box=(X0 - 3, Yt - 2, X0 + wd * sc + 3, Yb + 2))
            if hh < BL - 1e-3:
                self.card(z, lambda c, X, s, y=y, hh=hh: c.drawLine(*X(x - wd / 2, y + hh), *X(x + wd / 2, y + hh), th.flat((1, 0.96, 0.85), 0.6, stroke=3 * self.k)), (x - wd / 2, x + wd / 2, y + hh - 0.02, y + hh + 0.02), shadow=None)
            if lab and hh > 0.8 * BL:
                self.ink('1 YEAR' if i == 0 else str(i + 1), x - wd / 2 + (0.14 if i == 0 else 0.24), y + 0.19, z - 0.01, 0.20, a=0.80, light=1.0 * 0.85, align='l' if i == 0 else 'c', maxw=0.70 if i == 0 else None)
                if i == 0:
                    self.ink(lab, x + wd / 2 - 0.10, y + 0.215, z - 0.01, 0.118, font=INTER, a=0.80, light=0.85, align='r')
            y += hh
            i += 1
        return n * BL

    def measure(self, x, z, h, num, a):
        """A bright rule beside the blocks, with the number in years."""
        th, k = self.th, self.k
        p0, p1 = th.proj(x, 0, z), th.proj(x, h * a, z)
        s = th.scale(z)

        def d(c):
            q = th.flat((1, 1, 1), 1.0, stroke=5 * k)
            c.drawLine(*p0, *p1, q)
            for p in (p0, p1):
                c.drawLine(p[0] - 0.12 * s, p[1], p[0] + 0.12 * s, p[1], q)
        th.lamp(d, (p0[0] - 0.2 * s, p1[1] - 10, p0[0] + 0.2 * s, p0[1] + 10), GOLD, gain=1.1 * a, soft=6.0, softgain=0.2)
        self.rect(z - 0.02, x + 0.22, x + 1.42, h / 2 - 0.34, h / 2 + 0.40, (20, 24, 32), r=0.04, light=0.9)
        self.lamps(num, x + 0.82, h / 2 - 0.02, z - 0.03, 0.34, GOLD, g=1.15 * a)
        self.lamps('YEARS', x + 0.82, h / 2 - 0.24, z - 0.03, 0.125, CREAM, font=INTER, g=0.95 * a, track=0.06)

    def ghost(self, x, z, s=0.4, a=1.0, col=CREAM, y=0.0, dash=True, w=4.0):
        """The outline of a house that is not there."""
        th, k = self.th, self.k
        if a <= 0.01:
            return
        Q = lambda u, v: th.proj(x + u * s, y + v * s, z)
        body = poly([Q(-4.6, 0), Q(4.6, 0), Q(4.6, 2.75), Q(-4.6, 2.75)])
        roof = poly([Q(-5.2, 2.75), Q(5.2, 2.75), Q(4.2, 4.6), Q(-4.2, 4.6)])
        door = poly([Q(-0.55, 0.2), Q(0.55, 0.2), Q(0.55, 2.2), Q(-0.55, 2.2)])

        def d(c):
            q = th.flat((1, 1, 1), 1.0, stroke=w * k)
            if dash:
                q.setPathEffect(skia.DashPathEffect.Make([16 * k, 10 * k], 0))
            for p in (body, roof, door):
                c.drawPath(p, q)
        th.lamp(d, bounds([Q(-5.3, 4.8), Q(5.3, -0.1)], 6), col, gain=a, soft=5.0, softgain=0.15)

    def sale(self, x, z, t, down=None, s=1.0, lit=0.0, words=('FOR', 'SALE'), face=(186, 48, 38), up0=0.0):
        """A yard sign; from the time `down` it is pulled out of the lawn and goes. up0: metres it still has to rise."""
        def d(S):
            q = [poly([S.proj(*p) for p in r]) for r in (((-0.62, 0), (-0.54, 0), (-0.54, 1.62), (-0.62, 1.62)), ((-0.72, 1.46), (0.66, 1.46), (0.66, 1.54), (-0.72, 1.54)))]
            for p in q:
                S.c.drawPath(p, self.th.paper((226, 226, 218), tile_px=200))
                S.edge(S.c, p, a=0.6)
            a, b = S.proj(-0.50, 1.40), S.proj(0.62, 0.78)
            r = skia.Path()
            r.addRoundRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), 0.02 * S.ppm, 0.02 * S.ppm)
            S.c.drawPath(r, self.th.paper(face, tile_px=240))
            S.edge(S.c, r, rgb255=(255, 236, 214), a=0.8)
            rows = [(1.13, 0.19), (0.86, 0.19)] if len(words) == 2 else [(0.99, 0.22)]
            for wd, (yy, cp) in zip(words, rows):
                cp = self.fit(wd, cp, INTER, 1.0, 0.05)
                n, _ = self.th.text(wd, *S.proj(0.06, yy), cp * S.ppm, font=INTER, wght=None, track=0.05)
                S.c.drawPath(n, self.th.flat((1.0, 0.97, 0.90)))
        hit = self.pic(('sale', words, face), (-0.8, 0.8, -0.05, 1.7), d, 190 * self.k, sh=0.04)
        dn = 0.0 if down is None else clamp((t - down) / 0.42)
        if dn >= 1:
            return
        up = 0.10 * math.sin(math.pi * min(1, dn * 2.2)) if dn < 0.45 else 0
        self.shade(x - 0.58 * s, z, 0.14 * s, 0.5 * (1 - dn), ry=0.03)
        self.lay(hit, z, x=x, y=up - up0 - 1.75 * s * ein(clamp((dn - 0.25) / 0.75), 1.8), s=s, light=self.F, gain=1.10 + 0.9 * lit, clip=0.0, rot=0.02 * math.sin(1.7 * t + x))

    def hat(self, act, po, z, light, col=(236, 176, 44)):
        """A hard hat on a puppet's head."""
        hx, hy = act.p.joints(po)['head_c']
        d_ = 1 if po['head']['yaw'] is None or po['head']['yaw'] >= 0 else -1
        k_ = act.p.k

        def d(c, X, s):
            m = skia.Path()
            a, b = X(hx - 0.135 * k_, hy + 0.27 * k_), X(hx + 0.135 * k_, hy + 0.02 * k_)
            m.addArc(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), 180, 180)
            m.close()
            br = poly([X(hx - 0.14 * k_, hy + 0.150 * k_), X(hx + (0.14 + 0.06 * max(d_, 0)) * k_, hy + 0.150 * k_), X(hx + (0.14 + 0.07 * max(d_, 0)) * k_, hy + 0.122 * k_), X(hx - (0.14 + 0.07 * max(-d_, 0)) * k_, hy + 0.122 * k_)])
            for p in (m, br):
                c.drawPath(p, self.th.paper(col, tile_px=120))
                self.th.edge(c, p, a=0.7)
        self.card(z, d, (hx - 0.3, hx + 0.3, hy - 0.05, hy + 0.4), light=light, shadow=(0.0, 0.01, 0.015, 0.4))

    def rail(self, z, pts, wd, col=(236, 220, 180), gain=1.0, light=None):
        """A cord or a rule through points at depth z; wd in metres."""
        def d(c, X, s):
            p = skia.Path()
            p.moveTo(*X(*pts[0]))
            for q in pts[1:]:
                p.lineTo(*X(*q))
            pt = self.th.paper(col, tile_px=160)
            pt.setStyle(skia.Paint.kStroke_Style)
            pt.setStrokeWidth(max(1.2 * self.k, wd * s))
            c.drawPath(p, pt)
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.card(z, d, (min(xs) - wd, max(xs) + wd, min(ys) - wd, max(ys) + wd), shadow=(0.01, 0.02, 0.02, 0.35), gain=gain, light=light)

    def done(self, f, bloom=0.60, exposure=1.50, dark=1.0):
        if dark < 1:
            self.th.L *= np.float32(max(0.0, dark))
        return self.th.develop(bloom=bloom, thresh=0.86, grain=0.012, exposure=exposure, frame=f)


_K = P.KINDS
for _n, _b, _c in (('crew1', 'single_m', dict(coat=(226, 112, 38), coat2=(178, 82, 28), legs=(70, 82, 104))),
                   ('crew2', 'single_m', dict(coat=(222, 164, 46), coat2=(170, 120, 32), legs=(84, 78, 70), skin=(150, 104, 78), hair=(40, 28, 24), mouth=(110, 66, 56), lip_lo=(140, 92, 80))),
                   ('builder', 'single_m', dict(coat=(150, 88, 56), coat2=(116, 66, 42), legs=(62, 72, 92), skin=(214, 166, 130), hair=(90, 84, 80))),
                   ('p1', 'single_m', dict(coat=(92, 124, 92), coat2=(66, 92, 68), hair=(60, 42, 34), skin=(150, 104, 78), legs=(60, 60, 72))),
                   ('p2', 'single_w', dict(coat=(54, 112, 132), coat2=(38, 82, 98))),
                   ('p3', 'single_w', dict(coat=(206, 148, 60), coat2=(160, 112, 44), hair=(38, 28, 26), skin=(150, 104, 78))),
                   ('p4', 'man', dict(coat=(120, 96, 78), coat2=(92, 72, 58), tie=(54, 92, 110), hair=(150, 146, 140))),
                   ('p5', 'woman', dict(coat=(86, 116, 78), coat2=(64, 88, 58), skin=(224, 184, 154), hair=(120, 74, 40))),
                   ('p6', 'single_m', dict(coat=(140, 60, 66), coat2=(108, 44, 50), hair=(40, 30, 28), legs=(70, 66, 62)))):
    _K[_n] = dict(_K[_b], **_c)


# ---- people ------------------------------------------------------------------------------------------------------------
RIM = lambda k, a=0.7, side=1: (side * 2.0 * k, -0.5 * k, (255, 206, 140), a)


class Actor:
    """A puppet with a running order: where it walks, where it looks, what it feels. The couple are played by duo.Person,
    who takes the same order."""

    def __new__(cls, kind, *a, **k):
        if cls is Actor:
            import duo
            if kind in duo.K.KINDS:
                return duo.Person(kind, *a, **k)
        return object.__new__(cls)

    def __init__(self, kind, x, seed=1.0, yaw=0.55):
        self.p = P.Puppet(kind)
        self.x, self.seed, self.yaw = x, seed, yaw
        self.walks, self.looks, self.hands = [], [], {}

    def walk(self, x1, t0, step=0.36, tstep=0.48, first='near', yaw=None):
        wk = P.Walk(self.p, self.x, x1, t0, step=step, tstep=tstep, first=first)
        self.walks.append((wk, self.x, x1, yaw))
        self.x = x1
        return wk.t_end

    def look(self, t, **k):
        """From time t: yaw, pitch, gaze, smile, worry, brow, open, tilt (each eases there over T seconds)."""
        self.looks.append((t, k))
        return self

    def _state(self, t):
        cur = dict(yaw=self.yaw, pitch=0.0, gx=0.25, gy=0.0, smile=0.1, worry=0.0, brow=0.1, open=0.0, tilt=0.0, body=self.yaw, slump=0.0, lean=0.0, lid=0.06)
        for t0, k in self.looks:
            u = ss((t - t0) / k.get('T', 0.45))
            if u <= 0:
                continue
            for q, v in k.items():
                if q != 'T':
                    cur[q] = lerp(cur[q], v, u)
        return cur

    def pose(self, t):
        p, S = self.p, self._state(t)
        st = lambda x, y: p.stand(x, y, weight=0.32 * math.sin(t * 0.8 + self.seed), breath=0.5 + 0.5 * math.sin(t * 1.9 + self.seed))
        x0 = self.walks[0][1] if self.walks else self.x
        po = st(x0, S['body'])
        for wk, xa, xb, yw in self.walks:
            d = 1 if xb >= xa else -1
            yw = 0.86 * d if yw is None else yw
            if t < wk.t0 - 0.12:
                break
            if t < wk.t_end:
                q = wk.pose(t, yw)
                u = ss((t - wk.t0 + 0.12) / 0.32)
                po = mix_pose(po, q, u) if u < 1 else q
                po['yaw'] = lerp(S['body'], yw, u)
            else:
                u = ss((t - wk.t_end) / 0.40)
                po = mix_pose(wk.pose(wk.t_end, yw), st(xb, S['body']), u) if u < 1 else st(xb, S['body'])
                po['yaw'] = lerp(yw, S['body'], u)
        hd = po['head']
        hd.update(yaw=S['yaw'], pitch=S['pitch'], gaze=(S['gx'], S['gy']), smile=S['smile'], worry=S['worry'], brow=S['brow'], open=S['open'], tilt=S['tilt'], lid=S['lid'],
                  blink=blink_at(t, self.seed * 2.3, 3.3))
        po['slump'] = S['slump']
        po['lean'] = po.get('lean', 0.0) + S['lean']
        for side, fn in self.hands.items():
            r = fn(t, po)
            if r is not None:
                tx, ty, u = r[:3]
                J = p.joints(po)
                h = J['wrist_' + side]
                po['arms'][side]['target'] = (lerp(h[0], tx, u), lerp(h[1], ty, u))
                po['arms'][side]['bend'] = r[3] if len(r) > 3 else (-0.5 * (1 if po['yaw'] >= 0 else -1), -1.0)
        return po

    def draw(self, wd, t, z=0.0, light=(0.80, 0.76, 0.70), rim=0.7, side=1, held=None, layers=None, contact=0.6, po=None):
        po = po or self.pose(t)
        self.p.draw(wd.th, po, z, light=light, rim=RIM(wd.k, rim, side), contact=contact, held=held, layers=layers)
        return po


# ---- overlays: the approved captions and source tags --------------------------------------------------------------------
def overlays(tag):
    import captions
    import tags
    captions.LAST, captions._P, captions.READABLE = 1e9, None, True
    tags.READABLE, tags.TAGS = True, list(tag)

    def fin(a, f):
        return captions.draw(tags.draw(a, f / FPS), f / FPS, 52)
    return fin


def main(Scene, F0, F1, tag, crf=12):
    """still T[,T...] OUT.jpg [W H COLS]  |  chunk I N OUT.mp4 [W H]"""
    fin = overlays(tag)
    a = sys.argv
    if a[1] == 'still':
        from PIL import Image
        import time
        ts = [float(v) for v in a[2].split(',')]
        W, H = (int(a[4]), int(a[5])) if len(a) > 5 else (960, 540)
        cols = int(a[6]) if len(a) > 6 else 3
        sc = Scene(W, H)
        S = Image.new('RGB', (W * cols, H * -(-len(ts) // cols)))
        for i, t in enumerate(ts):
            q = time.time()
            f = int(round(t * FPS))
            S.paste(Image.fromarray(fin(sc.frame(f), f)), ((i % cols) * W, (i // cols) * H))
            print('%.2f %.2fs' % (t, time.time() - q), end='  ', flush=True)
        S.save(a[3], quality=88)
    else:
        import common
        i, n = int(a[2]), int(a[3])
        W, H = (int(a[5]), int(a[6])) if len(a) > 6 else (2560, 1440)
        N = F1 - F0 + 1
        x, y = F0 + N * i // n, F0 + N * (i + 1) // n
        sc = Scene(W, H)
        st = 2 if H <= 360 else 1                                          # a motion check: every other frame
        enc = common.Encoder(a[4], W, H, FPS // st, crf=crf, preset='medium' if H > 1080 else 'veryfast')
        for f in range(x, y, st):
            enc.write(np.ascontiguousarray(fin(sc.frame(f), f)))
        print('chunk', i, x, y - 1, 'rc', enc.close())
