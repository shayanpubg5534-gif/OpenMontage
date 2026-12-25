#!/usr/bin/env python3
"""The paper street of the revised opening (film 8.83 to 60.40 s, except the Heritage table shot 35.20 to 38.60).

Copied from pilot/opening/street.py and re-staged for production (December 2026). What changed from the pilot:
- the street opens at 8.83 s, after the table has defined the down payment, so its first events moved later;
- the median household is a house, never a couple: no figures stand on its walk; its window light and a shadow
  behind the curtain are its life. On "median" the street's windows come on from both ends towards the middle;
- the two-paycheck couple appears only at their own door next door (55 to 60 s), facing us, side by side;
- no footer: tags and sources are drawn at the top left by tags.py, and the caption band (below y = 880) is kept
  free of anything that matters.

One front yard, cut from paper and lit from the front. The walk to the door has one stone for each year of the
model's saving, so the distance to the door is the down-payment clock. A wall of payment coupons stands in the gate:
its height is the monthly payment as a share of income (41 courses for 1981, 28 for 2025). The light of each year
(teal 2025, olive gold 1970, amber 1981) sweeps over the street when the narration changes year.

Production, December 19: frame(st, f) is the entry for film frames 265 to 1637 (8.83 to 54.57 s). Frames 265 to 471 are
the median demonstration (median.py, built lazily by Street.median()); 472 to 486 composite both sets along a leafy
branch crossing the lens (the cut, frame 479); from 487 on, the front yard. The couple's shot next door (from 54.6) is
figures.py's. EVENTS lists the sound events from the cut on; median.EVENTS those before it.

    street.py still T OUT.jpg [W H]      one frame at film second T
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import common                                                    # noqa: E402
from theater import Theater, poly, on_plane, grad, radial, rd   # noqa: E402
from dio import Tree, Rng, tree_on                               # noqa: E402  (frames/, read only)
import closed_trees                                              # noqa: E402,F401  (no holes at the forks)
from figures import figure_front                                 # noqa: E402

FPS = common.FPS
F0 = 265                                   # first frame of the street
T_IN = F0 / FPS
T_YARD = 479 / FPS                         # 15.97: the front yard; before it, median.py (the median demonstration)
T_B = 743 / FPS                            # cut to the view behind the buyers
T_OUT = 1812 / FPS                         # the title card takes over

TEAL = np.array(rd.LAMP_2025_LIN, np.float32)
GOLD = np.array(rd.LAMP_1970_LIN, np.float32)
AMBER = np.array(rd.LAMP_1981_LIN, np.float32)
WHITE87 = np.array((1.0, 0.93, 0.80), np.float32)
CREAM = np.array((1.0, 0.86, 0.62), np.float32)

P = 1.7                                    # metres of walk per year of saving
Z0 = 2.3
ZD = Z0 + 9.5 * P                          # the door of 2025
Z70 = Z0 + 5.4 * P
Z81 = Z0 + 7.2 * P
X2 = 19.0                                  # the house next door
ZD2 = Z0 + 5.9 * P
Z87 = Z0 + 5.7 * P
ZF = 1.5                                   # the fence and the gate
ZFIG = 0.85
ZS = 1.0                                   # the yard sign
ZCARD = 6.0
COURSES_81, COURSES_25 = 41, 28
WALL_H = 2.2
COURSE = WALL_H / COURSES_81

STONES = [(i, Z0 + i * P + 0.14, Z0 + (i + 1) * P - 0.14, str(i + 1)) for i in range(9)] + [(9, Z0 + 9 * P + 0.14, ZD - 0.20, '½')]
# production: the slips are laid up the walk as the front yard comes in, one a year, gate first; the last (the half) lands
# just before the clock reads 9.5 on "2025"
SLIP_FALL = 0.30
SLIP_LAND = [16.10 + 0.050 * i for i in range(10)]
STONES2 = [(i, Z0 + i * P + 0.14, Z0 + (i + 1) * P - 0.14, str(i + 1)) for i in range(5)] + [(5, Z0 + 5 * P + 0.14, ZD2 - 0.20, '')]
HW = 0.80

# camera setups: eye, focal length (frame widths), horizon (frame heights), sideways shift (styleframe pixels)
# production framing: every setup is raised so that what matters stays above the caption band (y < 880 at 1080p)
CAM_A0 = ((-5.4, 4.1, -15.8), 0.80, 0.31, -380.0)
CAM_A = ((-4.5, 5.6, -12.0), 0.80, 0.24, -380.0)
CAM_B = ((-0.2, 1.45, -5.0), 0.85, 0.66, 373.0)
CAM_C = ((-6.0, 12.5, -15.5), 0.80, -0.28, -500.0)
CAM_D = ((16.0, 6.5, -4.0), 1.00, 0.02, -300.0)       # low at the porch next door, then a slow push in on the couple
CAM_D2 = ((17.0, 5.0, -2.0), 1.05, 0.12, -200.0)
T_A = 11.60                                # the opening move settles (r1; the drift of setup A is still measured from T_IN)
T_AY = 16.85                               # production: the settle into the front yard after the cut from median.py
CAM_Y0 = ((-4.95, 4.55, -14.4), 0.80, 0.285, -380.0)
T_CR0, T_CR1 = 38.60, 42.40                # crane up over the wall
T_P81 = common.word('c0_05.1', 15) - 0.06  # the 1981 placard (1981 · 7.2 YEARS) comes down with the clock's 7.2 · 1981, on "their"
T_DOOR0 = 51.25                            # the door of 1981 slides back to the door of 2025 ...
T_DOOR1 = common.word('c0_06.1', 13)       # ... and lands on "itself:" (52.09), with the clock's 9.5 · 2025
T_TAG2 = common.word('c0_06.1', 14) - 0.12 # the price tag comes back on "the money it takes to get in"
T_TR0, T_TR1 = 54.60, 57.00                # truck to the house next door

SWEEPS = [(18.85, 20.35, '2025', '1970'), (24.95, 26.35, '1970', '1981'), (47.75, 49.45, '1981', '2025')]


class E:
    def __init__(self, **k):
        self.__dict__.update(k)


def _e(**k):
    for n in ('tint', 'far', 'edge', 'lamp', 'veil', 'veil2', 'mist', 'ink', 'lawn'):
        k[n] = np.array(k[n], np.float32)
    return E(**k)


ERA = {
    '2025': _e(sky=[(0.003, 0.012, 0.034), (0.008, 0.042, 0.085), (0.030, 0.165, 0.205), (0.11, 0.42, 0.40)], dawn=[(0.34, 0.74, 0.60), (0.08, 0.24, 0.22)],
               cloud=(60, 112, 120), veil=(0.05, 0.20, 0.19), veil2=(0.04, 0.17, 0.16), mist=(0.045, 0.16, 0.15), tint=(1.0, 1.0, 1.0), far=(1.0, 1.0, 1.0),
               edge=(170, 236, 226), lamp=TEAL, ink=rd.INK_2025, lawn=(1.0, 1.0, 1.0)),
    '1970': _e(sky=[(0.016, 0.014, 0.008), (0.060, 0.048, 0.016), (0.26, 0.20, 0.060), (0.66, 0.50, 0.16)], dawn=[(0.95, 0.74, 0.30), (0.30, 0.21, 0.06)],
               cloud=(150, 124, 64), veil=(0.22, 0.17, 0.06), veil2=(0.17, 0.13, 0.05), mist=(0.17, 0.13, 0.05), tint=(1.55, 1.10, 0.52), far=(2.2, 1.3, 0.45),
               edge=(255, 236, 170), lamp=GOLD, ink=rd.INK_1970, lawn=(3.0, 1.15, 0.42)),
    '1981': _e(sky=[(0.020, 0.008, 0.004), (0.080, 0.030, 0.008), (0.32, 0.13, 0.030), (0.74, 0.34, 0.08)], dawn=[(1.0, 0.52, 0.16), (0.34, 0.13, 0.03)],
               cloud=(160, 100, 54), veil=(0.25, 0.12, 0.04), veil2=(0.19, 0.09, 0.03), mist=(0.19, 0.09, 0.03), tint=(1.85, 0.90, 0.42), far=(2.6, 1.0, 0.32),
               edge=(255, 214, 150), lamp=AMBER, ink=rd.INK_1981, lawn=(4.0, 0.98, 0.32)),
}


def mix_e(a, b, u):
    if u <= 0.001:
        return a
    if u >= 0.999:
        return b
    o = E(**a.__dict__)
    for n in ('tint', 'far', 'edge', 'lamp', 'veil', 'veil2', 'mist', 'ink', 'lawn'):
        setattr(o, n, getattr(a, n) * (1 - u) + getattr(b, n) * u)
    return o


def c255(v):
    return tuple(int(max(0, min(255, round(float(x))))) for x in v)


def clamp(u):
    return 0.0 if u < 0 else 1.0 if u > 1 else u


def ss(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def ramp(t, a, b):
    return ss((t - a) / (b - a))


def eout(u, p=3.0):
    return 1 - (1 - clamp(u)) ** p


def ein(u, p=3.0):
    return clamp(u) ** p


def spring(u, freq=2.4, damp=5.5):
    return 0.0 if u <= 0 else 1 - math.exp(-damp * u) * math.cos(2 * math.pi * freq * u)


def lerp(a, b, u):
    return a + (b - a) * u


def lerp_cam(a, b, u):
    return (tuple(lerp(p, q, u) for p, q in zip(a[0], b[0])), lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u))


def bounds(pts, pad=0.0):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return skia.Rect.MakeLTRB(min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def join(*rects):
    r = skia.Rect.MakeLTRB(rects[0].left(), rects[0].top(), rects[0].right(), rects[0].bottom())
    for q in rects[1:]:
        r.join(q)
    return r


# A held camera never quite stops. Each setup travels slowly to the right while it is on screen, and its lens shifts the
# other way by just enough to keep one plane of the set standing still in the frame (the card, the wall, the middle of
# the path). So the composition and every label hold their place while the sheets in front of that plane slide one way
# and the sheets behind it the other: the eye reads depth and no frame of the street is a still. The first try moved
# the eye alone and only a little, one to two pixels a second, which is too slow to see.
#   setup: (how far the eye travels, from, to, distance from the lens of the plane that stays put or None, centred)
# A, B and C are centred: the designed frame is the middle of the travel. D carries on from the truck that brings it.
DRIFT = {'A': (2.4, T_IN, T_B, 16.0, True), 'B': (0.8, T_B, T_CR0, 6.52, True), 'C': (2.4, T_CR0, T_TR0, 18.5, True),
         'D': (0.30, T_TR0, T_OUT, None, False)}
HELD = {'A': CAM_A, 'B': CAM_B, 'C': CAM_C, 'D': CAM_D}


def held(name, t):
    """The camera of a setup at film second t, with its travel."""
    cam = HELD[name]
    dx, t0, t1, d_ref, centred = DRIFT[name]
    off = dx * ((t - t0) / (t1 - t0) - (0.5 if centred else 0.0))
    e = cam[0]
    if name == 'B':                    # with nobody at the gate, the lens itself leans in towards the wall as it rises
        e = (e[0], e[1] - 0.10 * ss((t - T_B) / (T_CR0 - T_B)), e[2] + 1.25 * ss((t - T_B) / (T_CR0 - T_B)))
    # screen x = W/2 + shift * W/2560 + f * W * (x - eye x) / distance, so this shift cancels the travel at d_ref
    comp = cam[1] * 2560.0 * off / d_ref if d_ref else 0.0
    return ((e[0] + off, e[1], e[2]), cam[1], cam[2], cam[3] + comp)


LIM_Y = 872.0 / 1080.0                     # lettering stays above this (the caption band starts at 880 px at 1080p)


def _soft_pos(v, eps=10.0 / 1080.0):
    return 0.5 * (v + math.sqrt(v * v + eps * eps))


def _guard(cam, t):
    """Keep the lowest lettering of the payment wall (and of the clock, while it is in the frame) above the caption band.

    The lens is shifted down (a tilt) by exactly as much as it takes, smoothly: a no-op wherever the lettering is
    already high enough, so it only acts in the buyers' view of the wall and in the rise over it. Works in frame
    heights, so it is the same at every resolution."""
    if t < T_B or t >= T_TR0:                  # the wall stands from the buyers' view on; the couple's shot is not this module's
        return cam
    (ex, ey, ez), f, hz, sh = cam
    a = 16.0 / 9.0
    zw = ZF + 0.02
    xw = 0.5 + sh / 2560.0 + f * (0.43 - ex) / (zw - ez)
    need = ss((1.15 - xw) / 0.1) * ss((xw + 0.15) / 0.1) * _soft_pos(hz - f * a * (0.765 - ey) / (zw - ez) - LIM_Y)   # "AS A SHARE OF HOUSEHOLD INCOME"
    U = 1.52
    d = ZS - ez
    xl = 0.5 + sh / 2560.0 + f * ((3.80 - 0.95 * U) - ex) / d              # the clock's left edge, in frame widths
    on = ss((1.02 - xl) / 0.08)
    if on > 0.0:
        y_lab = hz - f * a * ((3.80 - 1.26 * U) - ey) / d - 0.085 * U * f * a / d
        n2 = on * _soft_pos(y_lab - LIM_Y)
        need = 0.5 * (need + n2 + math.sqrt((need - n2) ** 2 + (6.0 / 1080.0) ** 2))
    return ((ex, ey, ez), f, hz - need, sh)


def camera(t):
    """(camera, view). view would name a camera that stands still; with the creep there is none, so it is always None
    and every frame is drawn afresh."""
    c, v = _camera(t)
    return _guard(c, t), v


def _camera(t):
    if t < T_AY:                               # the front yard, after the branch: a short settle into the approved setup
        return lerp_cam(CAM_Y0, held('A', t), eout((t - T_YARD) / (T_AY - T_YARD), 2.2)), None
    if t < T_B:
        return held('A', t), None
    if t < T_CR0:
        return held('B', t), None
    if t < T_CR1:
        u = (t - T_CR0) / (T_CR1 - T_CR0)
        u = u * u * u * (u * (u * 6 - 15) + 10)
        a, b = held('B', t), held('C', t)
        # the lens rises first and swings left late, so the wall drops out of the way before the yard opens
        ux = ss((u - 0.15) / 0.85)
        eye = (lerp(a[0][0], b[0][0], ux), lerp(a[0][1], b[0][1], u), lerp(a[0][2], b[0][2], u))
        return (eye, lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], ux)), None
    if t < T_TR0:
        return held('C', t), None
    if t < T_TR1:
        u = (t - T_TR0) / (T_TR1 - T_TR0)
        u = u * u * u * (u * (u * 6 - 15) + 10)
        return lerp_cam(held('C', t), CAM_D, u), None
    return lerp_cam(CAM_D, CAM_D2, ss((t - T_TR1) / (T_OUT - T_TR1))), None


# Production: the street is first seen at the cut from the median demonstration (T_YARD), its neighbours' windows
# already lit (households). The blue house is the median new home: it lights up on "in" (16.15 s), as the walk to it
# is laid, the home the household is saving towards.
T_HOME_ON = common.word('c0_02.1', 23)
WINDOW_ON = {57.0: 0.0, -42.0: 0.0, 45.0: 0.0, -29.5: 0.0, 33.0: 0.0, -17.0: 0.0, X2: 0.0, 0.0: T_HOME_ON}


def window_on(x0, t):
    t0 = WINDOW_ON.get(x0, 10.5)
    if t < t0:
        return 0.06
    u = (t - t0) / 0.09
    flick = 0.55 if 0.9 < u < 1.6 else 1.0                  # a lamp that catches, dips, and holds
    return min(1.0, 0.06 + u) * flick


def era_now(t):
    """(era, None) or (from, to) with the sweep's progress."""
    name = '2025'
    for t0, t1, a, b in SWEEPS:
        if t0 <= t < t1:
            return a, b, (t - t0) / (t1 - t0)
        if t >= t1:
            name = b
    return name, None, 0.0


class Street:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.th = Theater(W, H)
        self.FAR = [Tree(-31, 12, 1, spread=1.05, leaf=0.30, density=2.2), Tree(-21.5, 10.5, 2, leaf=0.28, density=2.2), Tree(-12.5, 13, 3, spread=1.1, leaf=0.30, density=2.4),
                    Tree(13.0, 12.5, 4, spread=1.05, leaf=0.30, density=2.4), Tree(22, 14, 5, leaf=0.30, density=2.2), Tree(31, 11, 6, leaf=0.28, density=2.2),
                    Tree(-41, 13, 8, leaf=0.30, density=2.0), Tree(40, 12, 9, leaf=0.30, density=2.0), Tree(50, 13, 10, leaf=0.30, density=2.0), Tree(61, 12, 11, leaf=0.30, density=2.0)]
        self.YARD = [(Tree(-8.6, 9.2, 11, spread=1.05, leaf=0.24, density=2.6), ZD + 3.0), (Tree(9.6, 8.4, 12, spread=1.0, leaf=0.24, density=2.6), ZD + 2.2),
                     (Tree(28.4, 9.0, 13, spread=1.0, leaf=0.24, density=2.4), ZD2 + 4.5)]
        self.t = 0.0
        self.sw = None
        self._median = None

    def median(self):
        if self._median is None:
            import median
            self._median = median.Median(self)
        return self._median

    # ---- the light of the year -----------------------------------------------------------------------------------
    def _sweep(self, t):
        th = self.th
        a, b, u = era_now(t)
        if b is None:
            self.sw = None
            return [(a, 1.0)], ERA[a]
        cx, cy = th.W / 2 + th.sx + 0.148 * th.W, th.hy
        r = np.hypot((th.xx - cx) / 1.5, th.yy - cy)
        R = float(r.max())
        front = u * 1.25 * R
        w = np.clip((front - r) / (0.25 * R), 0, 1)
        w = (w * w * (3 - 2 * w))[..., None]
        self.sw = (a, b, cx, cy, R, front)
        return [(a, 1.0 - w), (b, w)], None

    def ep(self, x=None, y=None):
        """The light at a point of the frame."""
        if self.sw is None:
            return self.era
        a, b, cx, cy, R, front = self.sw
        if x is None:
            x, y = self.W / 2, self.H / 2
        r = math.hypot((x - cx) / 1.5, y - cy)
        return mix_e(ERA[a], ERA[b], ss((front - r) / (0.25 * R)))

    # ---- everything behind the walk ------------------------------------------------------------------------------
    def g_back(self, th, name):
        e = ERA[name]
        W, H, k, hy = th.W, th.H, th.k, th.hy
        xx, yy = th.xx, th.yy
        rng = Rng(7)
        mb = th.mb
        sunx = W / 2 + th.sx + 0.148 * W
        edge = c255(e.edge)
        if hy > -60 * k:
            def sky(c):
                p = skia.Paint()
                p.setShader(grad([(0, min(hy - 0.30 * H, 0.0)), (0, hy + 30 * k)], list(zip((0.0, 0.40, 0.78, 1.0), e.sky))))
                c.drawRect(skia.Rect.MakeWH(W, hy + 40 * k), p)
            th.glow(sky)

            def dawn(c):
                p = skia.Paint()
                p.setShader(radial(sunx, hy + 10 * k, 1000 * k, [(0.0, e.dawn[0]), (0.30, e.dawn[1]), (1.0, (0, 0, 0))]))
                c.drawRect(skia.Rect.MakeWH(W, hy + 40 * k), p)
            th.glow(dawn)

            def stars(c):
                p = skia.Paint(AntiAlias=True)
                for _ in range(260):
                    x, up = rng.u(0, W), rng.u(0.2, 1.0)
                    v = rng.u(0.15, 0.9) * up ** 0.8
                    p.setColor4f(skia.Color4f(v, v, v * 0.95, 1))
                    c.drawCircle(x, hy - up * 0.30 * H, rng.u(0.7, 1.8) * k, p)
            th.glow(stars, blur=0.6 * k, gain=0.6 if name == '2025' else 0.25)

            def clouds(c):
                p = th.paper(e.cloud, tile_px=520, rough=1.8 * k, seed=3)
                for (cx, cy, w, h) in [(0.20, 0.150, 0.42, 0.010), (0.72, 0.105, 0.50, 0.012), (0.46, 0.215, 0.36, 0.008), (0.93, 0.225, 0.30, 0.008), (0.05, 0.245, 0.26, 0.007)]:
                    c.drawOval(skia.Rect.MakeXYWH((cx - w / 2) * W, hy - (0.30 - cy) * H, w * W, h * H * 2.2), p)
            th.sheet(clouds, blur=4 * k, light=0.50)

            def hills(c):
                pts = [(0, hy + 20 * k)]
                for i in range(0, 65):
                    pts.append((i / 64 * W, hy - (30 + 22 * math.sin(i * 0.37) + 12 * math.sin(i * 0.93 + 1)) * k))
                pts.append((W, hy + 20 * k))
                c.drawPath(poly(pts), th.paper((20, 50, 58), tile_px=600))
            th.sheet(hills, blur=2.0 * k, light=0.85 * e.far)

            def town(c):
                p = skia.Paint(AntiAlias=True)
                for _ in range(90):
                    x, y = rng.u(0, W), hy - rng.u(-2, 26) * k
                    v = rng.u(0.3, 1.0)
                    p.setColor4f(skia.Color4f(v, v * 0.82, v * 0.5, 1))
                    c.drawRect(skia.Rect.MakeXYWH(x, y, 3.0 * k, 2.2 * k), p)
            th.glow(town, blur=0.9 * k, gain=0.8)
            th.veil(e.veil, 0.20, hy - 150 * k, hy + 6 * k)

        def far_trees(c):
            for T in self.FAR:
                tr, lv = tree_on(th, T, ZD + 14)
                c.drawPath(tr, th.paper((8, 20, 24)))
                c.drawPath(lv, th.paper((10, 30, 34), tile_px=300))
        th.sheet(far_trees, blur=mb(ZD + 14, 1.3 * k), light=0.8 * e.far)
        th.veil(e.veil2, 0.12, hy - 60 * k, hy + 30 * k)

        # the lawn: one sheet from the horizon to the lens
        dxp, dyp = th.proj(0, 0, ZD - 1.2)
        sd = th.scale(ZD) / (50.4 * W / 1920)
        pool = np.exp(-(((xx - dxp) / (300 * k * sd)) ** 2 + ((yy - dyp) / (64 * k * sd)) ** 2))
        top = max(hy, 0.0)
        depth = np.clip((yy - top) / (H - top), 0, 1)
        lawn_light = (0.20 + 0.62 * (1 - depth) ** 1.7)[..., None] * e.lawn
        zn = max(-11.0, th.ez + 0.9)

        def lawn(c):
            c.drawRect(skia.Rect.MakeLTRB(0, hy - 2 * k, W, H), th.paper((34, 82, 66), tile_px=380))
            p = th.flat((0.0, 0.0, 0.0), 0.085, stroke=5.0 * k)
            for xs in np.arange(-60, 96.1, 2.2):
                a, b = th.proj(xs, 0, zn), th.proj(xs, 0, ZD + 30)
                c.drawLine(*a, *b, p)
        th.sheet(lawn, light=lawn_light, blur=mb(ZD * 0.5))

        def long_shadows(c):
            p = th.flat((0, 0, 0), 0.34)
            zf = ZD + 12
            zc = max(-8.0, th.ez + 0.9)
            u = (zf - zc) / (zf + 8.0)
            for (x, wd) in [(-12.5, 3.4), (13.0, 3.2), (-21.5, 2.6), (22.0, 3.0), (31.0, 2.6)]:
                xc, hwd = lerp(x, x * 1.7 if abs(x) < 25 else x * 1.35, u), lerp(wd / 2, wd * 1.6, u)
                c.drawPath(th.quad([(x - wd / 2, 0, zf), (x + wd / 2, 0, zf), (xc + hwd, 0, zc), (xc - hwd, 0, zc)]), p)
        th.sheet(long_shadows, blur=20 * k)
        th.add(pool[..., None] * np.asarray((0.20, 0.125, 0.05), np.float32))
        if hy < 0.12 * H:
            air = np.clip(1 - yy / (0.74 * H), 0, 1) ** 1.6 * min(1.0, (0.12 * H - hy) / (0.2 * H))
            th.add(air[..., None] * (e.veil * 0.46))

        # neighbours along the street, dim
        def neighbour(c, x0, w, seed):
            z = ZD + 0.8
            P_ = lambda x, y: th.proj(x0 + x, y, z)
            c.drawPath(poly([P_(-w * 0.18, 3.6), P_(-w * 0.10, 3.6), P_(-w * 0.10, 5.2), P_(-w * 0.18, 5.2)]), th.paper((40, 34, 34)))
            c.drawPath(poly([P_(-w / 2, 0), P_(w / 2, 0), P_(w / 2, 2.9), P_(-w / 2, 2.9)]), th.paper((96, 124, 126), tile_px=340))
            for i in range(1, 15):
                c.drawLine(*P_(-w / 2, 2.9 * i / 15), *P_(w / 2, 2.9 * i / 15), th.flat((0, 0, 0), 0.16, stroke=0.9 * k))
            rf = poly([P_(-w / 2 - 0.4, 2.82), P_(w / 2 + 0.4, 2.82), P_(w / 2 - 0.5, 4.6), P_(-w / 2 + 0.5, 4.6)])
            c.drawPath(rf, th.paper((16, 24, 32), tile_px=300))
            th.edge(c, rf, rgb255=edge, a=0.45)
            gx = w * (0.18 if seed % 2 else -0.2)
            c.drawPath(poly([P_(gx - 1.7, 2.8), P_(gx + 1.7, 2.8), P_(gx, 4.1)]), th.paper((16, 24, 32), tile_px=300))
            c.drawPath(poly([P_(gx - 1.45, 2.8), P_(gx + 1.45, 2.8), P_(gx, 3.9)]), th.paper((104, 132, 132), tile_px=340))
            c.drawPath(poly([P_(gx - 0.45, 0.1), P_(gx + 0.45, 0.1), P_(gx + 0.45, 2.2), P_(gx - 0.45, 2.2)]), th.paper((30, 44, 50)))
        NB = [(-17.0, 8.6, 1), (-29.5, 9.4, 2), (33.0, 8.4, 4), (45.0, 9.2, 5), (57.0, 8.8, 6), (-42.0, 8.8, 7)]
        zn_ = ZD + 0.8
        th.sheet(lambda c: [neighbour(c, x0, w, sd_) for x0, w, sd_ in NB], blur=mb(zn_, 0.9 * k), shadow=(0, 8 * k, 12 * k, 0.4), light=0.20 * e.tint)

        def neighbour_lamps(c):
            p = skia.Paint(AntiAlias=True)
            for (x0, wx, lit) in [(-17.0, 2.6, 1), (-29.5, -2.4, 1), (33.0, 2.3, 1), (45.0, -2.5, 1), (57.0, 2.4, 1), (-42.0, 2.2, 1)]:
                g = window_on(x0, self.t)
                if not lit or g <= 0.004:
                    continue
                p.setColor4f(skia.Color4f(g, 0.84 * g, 0.58 * g, 1))
                for i in range(2):
                    for j in range(2):
                        a_, b_ = th.proj(x0 + wx - 0.60 + i * 0.62, 1.02 + j * 0.62 + 0.58, zn_), th.proj(x0 + wx - 0.60 + i * 0.62 + 0.58, 1.02 + j * 0.62, zn_)
                        c.drawRect(skia.Rect.MakeLTRB(a_[0], a_[1], b_[0], b_[1]), p)
        th.glow(neighbour_lamps, blur=mb(zn_, 0.8 * k), gain=0.85)
        th.glow(neighbour_lamps, blur=14 * k, gain=0.25)

        def yard_trees(c):
            for T, z in self.YARD:
                tr, lv = tree_on(th, T, z)
                c.drawPath(tr, th.paper((9, 13, 15)))
                c.drawPath(lv, th.paper((9, 34, 32), tile_px=260))
        th.sheet(yard_trees, blur=mb(ZD + 3, 0.8 * k), shadow=(6 * k, 8 * k, 10 * k, 0.3), light=0.75 * e.far)

        self._house(th, e, 0.0, ZD, 0)
        self._house(th, e, X2, ZD2, 1)

        # the walk next door: five stones and most of a sixth
        for n, za, zb, lab in reversed(STONES2):
            q = [th.proj(X2 - HW, 0, zb), th.proj(X2 + HW, 0, zb), th.proj(X2 + HW, 0, za), th.proj(X2 - HW, 0, za)]
            path = poly(q)
            far = (zb - Z0) / (ZD - Z0)
            th.sheet(lambda c: (c.drawPath(path, th.paper((176, 192, 182), tile_px=300, seed=int(n * 2 + 1))), th.edge(c, path, rgb255=edge, a=0.6)),
                     shadow=(4 * k, 6 * k, 5 * k, 0.55), light=(0.22 + 0.20 * far) * e.tint, box=bounds(q), blur=mb((za + zb) / 2))
            if lab:
                num = self._numeral(th, lab, q, za, zb)
                th.lamp(lambda c: c.drawPath(num, th.flat((1, 1, 1))), bounds(q), e.lamp, gain=1.5)
        th.veil(e.mist, 0.085, th.proj(0, 0, ZD + 6)[1], th.proj(0, 0, 9)[1])

    def _numeral(self, th, lab, q, za, zb):
        cap = (zb - za) * 0.52 * 100
        if lab == '½':
            cap = (zb - za) * 0.74 * 100
        tp, _ = th.text(lab, HW * 100, 0, cap, font='Fraunces-600.ttf', wght=None)
        m = skia.Matrix()
        m.setTranslate(0, (zb - za) * 100 * 0.5 + cap * 0.5)
        tp.transform(m)
        return on_plane(tp, 2 * HW * 100, (zb - za) * 100, q)

    def _house(self, th, e, x0, zd, kind):
        """kind 0: the blue house of 2025. kind 1: the house next door, nearer the street, two front windows."""
        W, H, k = th.W, th.H, th.k
        xx, yy = th.xx, th.yy
        edge = c255(e.edge)
        Hs = lambda x, y: th.proj(x0 + x, y, zd)
        s = th.scale(zd)
        if Hs(-6, 0)[0] > W + 40 or Hs(6, 0)[0] < -40:
            return
        blur = th.mb(zd)
        if kind == 0:
            hw_, wallc, gablec, roofc, doorc = 4.6, (150, 176, 172), (158, 184, 178), (20, 30, 40), (150, 44, 30)
        else:
            hw_, wallc, gablec, roofc, doorc = 4.3, (186, 170, 140), (196, 180, 150), (44, 30, 26), (36, 70, 84)
        wall = poly([Hs(-hw_, 0), Hs(hw_, 0), Hs(hw_, 2.9), Hs(-hw_, 2.9)])
        roof = poly([Hs(-hw_ - 0.4, 2.82), Hs(hw_ + 0.4, 2.82), Hs(hw_ - 0.35, 4.75), Hs(-hw_ + 0.35, 4.75)])
        gable = poly([Hs(-2.05, 2.78), Hs(2.05, 2.78), Hs(0, 4.28)])
        gable_face = poly([Hs(-1.78, 2.78), Hs(1.78, 2.78), Hs(0, 4.06)])
        cxm = 2.7 if kind == 0 else -3.2
        chimney = poly([Hs(cxm, 4.3), Hs(cxm + 0.65, 4.3), Hs(cxm + 0.65, 5.45), Hs(cxm, 5.45)])
        porch = poly([Hs(-1.95, 0), Hs(1.95, 0), Hs(1.95, 0.26), Hs(-1.95, 0.26)])
        step = poly([Hs(-0.95, 0), Hs(0.95, 0), Hs(0.95, 0.13), Hs(-0.95, 0.13)])
        hx, hyc = Hs(0, 1.6)
        porch_light = (0.30 + 1.25 * np.exp(-(((xx - hx) / (2.1 * s)) ** 2 + ((yy - hyc) / (1.9 * s)) ** 2)))[..., None] * e.tint

        def house(c):
            c.drawPath(chimney, th.paper((70, 52, 46)))
            c.drawPath(roof, th.paper(roofc, tile_px=300))
            pl = th.flat((0, 0, 0), 0.25, stroke=1.0 * k)
            for i in range(1, 9):
                y = 2.82 + (4.75 - 2.82) * i / 9
                xl = hw_ + 0.4 - 0.75 * i / 9
                c.drawLine(*Hs(-xl, y), *Hs(xl, y), pl)
            th.edge(c, roof, rgb255=edge, a=0.55)
            c.drawPath(wall, th.paper(wallc, tile_px=340))
            for i in range(1, 15):
                y = 2.9 * i / 15
                c.drawLine(*Hs(-hw_, y), *Hs(hw_, y), th.flat((0, 0, 0), 0.16, stroke=0.9 * k))
            for sx in (-1, 1):
                for xs in (2.12, 3.72):
                    x = sx * xs
                    c.drawPath(poly([Hs(x - 0.17, 0.98), Hs(x + 0.17, 0.98), Hs(x + 0.17, 2.27), Hs(x - 0.17, 2.27)]), th.paper((22, 44, 52) if kind == 0 else (60, 40, 30)))
                if kind == 1:                                          # the dark glass, until a lamp comes on behind it
                    c.drawPath(poly([Hs(sx * 2.92 - 0.62, 1.00), Hs(sx * 2.92 + 0.62, 1.00), Hs(sx * 2.92 + 0.62, 2.24), Hs(sx * 2.92 - 0.62, 2.24)]), th.paper((16, 22, 26)))
            c.drawPath(gable, th.paper(roofc, tile_px=300))
            c.drawPath(gable_face, th.paper(gablec, tile_px=340))
            th.edge(c, gable, rgb255=edge, a=0.5)
            for sx in (-1, 1):
                c.drawPath(poly([Hs(sx * 1.62 - 0.07, 0.26), Hs(sx * 1.62 + 0.07, 0.26), Hs(sx * 1.62 + 0.07, 2.78), Hs(sx * 1.62 - 0.07, 2.78)]), th.paper((196, 214, 206)))
            c.drawPath(porch, th.paper((120, 140, 136)))
            c.drawPath(step, th.paper((150, 168, 160)))
            c.drawPath(poly([Hs(-0.92, 0.26), Hs(0.92, 0.26), Hs(0.92, 2.62), Hs(-0.92, 2.62)]), th.paper((214, 226, 216)))
            c.drawPath(poly([Hs(-0.47, 0.26), Hs(0.47, 0.26), Hs(0.47, 2.30), Hs(-0.47, 2.30)]), th.paper(doorc))
            pp = th.flat((0, 0, 0), 0.32, stroke=1.0 * k)
            for (xa, ya, xb, yb) in [(-0.36, 1.45, -0.06, 2.16), (0.06, 1.45, 0.36, 2.16), (-0.36, 0.42, -0.06, 1.30), (0.06, 0.42, 0.36, 1.30)]:
                a, b = Hs(xa, yb), Hs(xb, ya)
                c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), pp)
        bx = join(bounds([Hs(-hw_ - 0.6, 0), Hs(hw_ + 0.6, 5.6)]))
        th.sheet(house, shadow=(0, 10 * k, 14 * k, 0.5), light=porch_light, box=bx, blur=blur)

        g_on = window_on(x0, self.t)

        def house_lamps(c):
            p = skia.Paint(AntiAlias=True)
            p.setColor4f(skia.Color4f(g_on, 0.84 * g_on, 0.56 * g_on, 1))
            for sx in ((-1, 1) if kind == 0 else (-1,)):                 # next door, the second window comes on later
                for i in range(2):
                    for j in range(2):
                        xa = sx * 2.92 - 0.60 + i * 0.62
                        ya = 1.02 + j * 0.62
                        a, b = Hs(xa, ya + 0.58), Hs(xa + 0.58, ya)
                        c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), p)
            for xs in (-0.80, 0.56):
                for j in range(3):
                    a, b = Hs(xs, 0.50 + j * 0.60 + 0.52), Hs(xs + 0.24, 0.50 + j * 0.60)
                    c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), p)
            fan = skia.Path()
            cx, cy = Hs(0, 2.34)
            fan.moveTo(cx - 0.47 * s, cy)
            fan.arcTo(skia.Rect.MakeLTRB(cx - 0.47 * s, cy - 0.24 * s, cx + 0.47 * s, cy + 0.24 * s), 180, 180, False)
            fan.close()
            c.drawPath(fan, p)
            if False:                                      # (r1: a shadow on the curtain; the blue house is now the median new home)
                u = ((self.t - 12.0) % 9.0) / 9.0
                if 0.0 < u < 0.55:
                    v = u / 0.55
                    sx_ = lerp(-3.9, -1.9, v) if (int((self.t - 12.0) // 9.0) % 2 == 0) else lerp(-1.9, -3.9, v)
                    bob = 0.03 * math.sin(v * 20)
                    sh = skia.Path()
                    hx_, hy_ = Hs(sx_, 1.92 + bob)
                    sh.addOval(skia.Rect.MakeXYWH(hx_ - 0.17 * s, hy_ - 0.21 * s, 0.34 * s, 0.42 * s))
                    sh.addPath(poly([Hs(sx_ - 0.36, 1.0), Hs(sx_ + 0.36, 1.0), Hs(sx_ + 0.30, 1.62 + bob), Hs(sx_ - 0.30, 1.62 + bob)]))
                    c.save()
                    c.clipPath(poly([Hs(-3.52, 1.02), Hs(-2.32, 1.02), Hs(-2.32, 2.22), Hs(-3.52, 2.22)]))
                    sp = skia.Paint(AntiAlias=True)
                    sp.setColor4f(skia.Color4f(0.30 * g_on, 0.22 * g_on, 0.13 * g_on, 1))
                    sp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.06 * s))
                    c.drawPath(sh, sp)
                    c.restore()
        th.glow(house_lamps, blur=th.mb(zd, 0.7 * k), gain=2.3, box=bx)
        th.glow(house_lamps, blur=16 * k, gain=0.55, box=bx)
        lp = Hs(0, 2.86)
        th.glow(lambda c: c.drawCircle(*lp, 0.07 * s, th.flat((1.0, 0.9, 0.7))), blur=1.5 * k, gain=5.0, box=bounds([lp], 0.3 * s))
        th.glow(lambda c: c.drawCircle(*lp, 0.16 * s, th.flat((1.0, 0.86, 0.62))), blur=30 * k, gain=3.0, box=bounds([lp], 0.4 * s))

        def window_spill(c):
            p = skia.Paint(AntiAlias=True)
            p.setColor4f(skia.Color4f(1, 0.80, 0.50, 1))
            for sx in ((-1, 1) if kind == 0 else (-1,)):
                zb_ = max(zd - 5.0, th.ez + 0.9)
                c.drawPath(th.quad([(x0 + sx * 2.92 - 0.62, 0, zd - 0.15), (x0 + sx * 2.92 + 0.62, 0, zd - 0.15), (x0 + sx * 3.5 + 1.2, 0, zb_), (x0 + sx * 3.5 - 1.2, 0, zb_)]), p)
        th.glow(window_spill, blur=10 * k, gain=0.16 * g_on)

        def shrubs(c):
            r2 = Rng(31 + kind)
            p = th.paper((12, 44, 38), tile_px=220, rough=1.0 * k, seed=4)
            for sx in (-1, 1):
                for xb in np.arange(1.5, hw_, 0.40):
                    cx, cy = th.proj(x0 + sx * xb, 0.30 + 0.22 * r2.u(), zd - 0.35)
                    c.drawCircle(cx, cy, (0.34 + 0.16 * r2.u()) * s, p)
        th.sheet(shrubs, shadow=(0, 5 * k, 7 * k, 0.45), light=0.55 * e.tint, box=bounds([Hs(-hw_ - 0.6, -0.3), Hs(hw_ + 0.6, 1.2)]), blur=blur)

    # ---- the walk: one stone a year -------------------------------------------------------------------------------
    def cover(self, i, t):
        """How much of stone i lies under a slip (0 to 1, from the gate side)."""
        if t < T_B + 5.2:                                       # the first street and the start of the second
            land = SLIP_LAND[i]
            if t < land:
                return 0.0
            if i >= 6 and t >= self.lift(i):
                return 0.0
            if i == 5:
                return lerp(1.0, 0.4, ramp(t, 21.9, 22.3))
            return 1.0
        if t < 51.3:                                            # 1981: seven stones and a fifth
            return 1.0 if i <= 6 else 0.2 if i == 7 else 0.0
        if i <= 6:
            return 1.0
        # the door of 1981 slides back to the door of 2025 and the walk is laid behind it as it goes
        n, za, zb, lab = STONES[i]
        zdoor = self.door81_z(t)
        c = clamp((zdoor - za) / (zb - za))
        return max(0.2, c) if i == 7 else c

    @staticmethod
    def door81_z(t):
        return lerp(Z81, ZD - 0.06, ss((t - T_DOOR0) / (T_DOOR1 - T_DOOR0)))

    @staticmethod
    def lift(i):
        return 20.40 + 0.13 * (9 - i)

    def lamp_gain(self, i, t):
        on = 9.05 + 0.13 * i
        if t < on:
            return 0.10
        return 1.0 + 1.7 * math.exp(-(t - on) / 0.13)

    def slip_quad(self, th, i, c):
        n, za, zb, lab = STONES[i]
        m = 0.10 if i < 9 else 0.05
        z1 = za + m + (zb - za - 2 * m) * c
        return [th.proj(-0.62, 0.02, z1), th.proj(0.62, 0.02, z1), th.proj(0.62, 0.02, za + m), th.proj(-0.62, 0.02, za + m)]

    def stones(self, t):
        th = self.th
        k = th.k
        for n, za, zb, lab in reversed(STONES):
            q = [th.proj(-HW, 0, zb), th.proj(HW, 0, zb), th.proj(HW, 0, za), th.proj(-HW, 0, za)]
            bx = bounds(q)
            if bx.top() > th.H or bx.bottom() < 0 or bx.left() > th.W or bx.right() < 0:
                continue
            e = self.ep(bx.centerX(), bx.centerY())
            path = poly(q)
            warm = math.exp(-((ZD - zb) / 3.0) ** 2)
            far = (zb - Z0) / (ZD - Z0)
            blur = th.mb((za + zb) / 2)
            edge = c255(e.edge)
            th.sheet(lambda c: (c.drawPath(path, th.paper((176, 192, 182), tile_px=300, seed=int((n + 1) * 2))), th.edge(c, path, rgb255=edge, a=0.6)),
                     shadow=(4 * k, 6 * k, 5 * k, 0.55), light=(0.20 + 0.18 * far + 0.16 * warm) * e.tint, box=bx, blur=blur)
            cv = self.cover(n, t)
            num = self._numeral(th, lab, q, za, zb)
            if cv < 0.99:
                g = self.lamp_gain(n, t)
                still = self.view is not None
                th.lamp(lambda c: c.drawPath(num, th.flat((1, 1, 1))), bx, e.lamp, gain=(1.25 + 1.3 * warm) * g, softgain=0.32, key=('num', n) if still else None)
            if cv > 0.01:
                sq = self.slip_quad(th, n, cv)
                sp = poly(sq)
                ink = tuple(float(v) for v in (np.asarray(e.ink, np.float32) / 255.0) ** 2.2)

                def slip(c):
                    c.drawPath(sp, th.paper((238, 228, 204), tile_px=240, seed=3))
                    th.edge(c, sp, rgb255=(255, 252, 240), a=0.7)
                    if cv > 0.99:
                        c.drawPath(num, th.flat(ink, 0.92))
                th.sheet(slip, shadow=(2 * k, 3 * k, 3 * k, 0.5), light=(0.50 + 0.14 * far + 0.10 * warm) * e.tint, box=bounds(sq), blur=blur)

    # ---- things that stand or hang in the yard ----------------------------------------------------------------------
    def threads(self, c, th, pts, col=(0.50, 0.46, 0.34)):
        p = th.flat(col, 0.9, stroke=max(1.0, 1.6 * th.k))
        for (x, y) in pts:
            c.drawLine(x, y, x + (x - th.W / 2) * 0.01, -12, p)

    def placard(self, cx, cy, z, w, h, lines, lamp, e, y_off=0.0, lead=None, paper=(40, 36, 24), gain=1.3):
        """A dark card on two threads with lit lettering. lines: (text, font, cap in metres, baseline below centre, tracking)."""
        th = self.th
        k = th.k
        s = th.scale(z)
        px, py = th.proj(cx, cy + y_off, z)
        pw, ph = w * s, h * s
        if py - ph > th.H or py + ph < -40:
            return
        plac = skia.Path()
        plac.addRoundRect(skia.Rect.MakeXYWH(px - pw / 2, py - ph / 2, pw, ph), 5 * k, 5 * k)
        edge = c255(e.edge)
        hang = [(px - 0.42 * pw, py - ph / 2), (px + 0.42 * pw, py - ph / 2)]

        def card(c):
            self.threads(c, th, hang)
            if lead is not None:
                x_from, y_from = (px + (-pw / 2 if lead[0] < px else pw / 2), py) if abs(lead[0] - px) > pw / 2 else (px, py + ph / 2)
                c.drawLine(x_from, y_from, lead[0], lead[1], th.flat((0.50, 0.46, 0.34), 0.9, stroke=max(1.0, 1.6 * k)))
            c.drawPath(plac, th.paper(paper))
            th.edge(c, plac, rgb255=edge, a=0.6)
        bx = skia.Rect.MakeLTRB(px - pw / 2 - 4, -14, px + pw / 2 + 4, py + ph / 2 + 2)
        if lead is not None:
            bx.join(bounds([lead], 3))
        blur = th.mb(z)
        th.sheet(card, shadow=(5 * k, 8 * k, 7 * k, 0.5), light=0.95, box=bx, blur=blur)

        def letters(c):
            for (txt, font, cap, dy, track) in lines:
                tp, _ = th.text(txt, px, py + dy * s, cap * s, font=font, wght=800 if font.startswith('Big') else None, track=track)
                c.drawPath(tp, th.flat((1, 1, 1)))
        th.lamp(letters, skia.Rect.MakeXYWH(px - pw / 2, py - ph / 2, pw, ph), lamp, gain=gain, soft=12.0, softgain=0.34)

    def median_tag(self, t, pos, up, named):
        """The median new home's price tag, as median.py hung it over the home, with the fifth of its price strip that
        was cut free hanging under it and its card under that: one column, nothing overlapping (r2, Dec 20; r1 hung
        20% DOWN beside the fifth and MEDIAN NEW HOME beside the house, a chain that crossed the clock's arm). named is
        kept for the callers; the yard no longer repeats MEDIAN NEW HOME (the floor named it a second earlier)."""
        th = self.th
        md = self.median()
        cx, cy, z = pos
        md.e = self.ep(*th.proj(cx, cy, z))
        w, h = 3.8, 1.75
        sw = 0.03 * math.sin(2.3 * t + 0.4)
        if up < 9.5:
            sl_w, sl_h = 1.60, 0.66                             # the cut fifth, in the tag's proportions as median.py drew them
            sy = cy - h / 2 - 0.25 - sl_h / 2
            md.draw_slice(cx, sy + up, z + 0.02, sl_w, sl_h, top=cy + up - h / 2 + 0.10, rot=0.5 * sw)
            md.draw_tag(cx, cy + up, z, w, h, light=0.62, rot=sw, ruled=False, pcap=0.40)
            ch = 1.62
            ln = [('20% OF THE PRICE', 'Inter-SemiBold.otf', 0.46, 0.66, 0.05, 1.0), ('the down payment', 'CrimsonPro-Italic.ttf', 0.50, 1.36, 0.01, 0.92)]
            md.card(cx, sy - sl_h / 2 - 0.14 - ch / 2, z - 0.05, None, ch, ln, y_off=up, style='dark', lamp=TEAL, gain=1.7, light=0.9, rot=0.4 * sw)

    def doorframe(self, x, z, lamp, paper, e, y_off=0.0, alpha=1.0, foot=True):
        """A card door frame standing on the walk: where the door of another year stood."""
        th = self.th
        k = th.k
        G = lambda u, v: th.proj(x + u, v + y_off, z)
        fr_o = poly([G(-0.70, 0), G(0.70, 0), G(0.70, 2.50), G(-0.70, 2.50)])
        fr_i = poly([G(-0.52, 0), G(0.52, 0), G(0.52, 2.32), G(-0.52, 2.32)])
        frame = skia.Op(fr_o, fr_i, skia.PathOp.kDifference_PathOp)
        ft = poly([G(-1.0, 0), G(1.0, 0), G(1.0, 0.08), G(-1.0, 0.08)])
        bx = bounds([G(-1.05, -0.05), G(1.05, 2.6)])
        hi = c255(np.minimum(255, np.asarray(paper, np.float32) * 1.5 + 30))

        def card(c):
            if alpha < 0.995:
                c.saveLayerAlpha(None, int(255 * alpha))
            if y_off > 0.02:
                self.threads(c, th, [G(-0.6, 2.5), G(0.6, 2.5)])
            if foot:
                c.drawPath(ft, th.paper(tuple(int(v * 0.55) for v in paper)))
            c.drawPath(frame, th.paper(paper, tile_px=260))
            th.edge(c, frame, rgb255=hi, a=0.9)
            if alpha < 0.995:
                c.restore()
        if y_off > 0.02:
            bx = join(bx, skia.Rect.MakeLTRB(bx.left(), -14, bx.right(), bx.top()))
        th.sheet(card, shadow=(5 * k, 8 * k, 7 * k, 0.5 * alpha), light=0.95, box=bx, blur=th.mb(z))
        th.lamp(lambda c: c.drawPath(fr_i, th.flat((1, 1, 1), 1, stroke=2.6 * k)), bx, lamp, gain=1.3 * alpha, soft=12.0, softgain=0.38)

    def income_card(self, t):
        """r1: one year of income, in ten parts, lowered on threads. Production: replaced by the household's pay strip in
        median.py, so never drawn."""
        if True:
            return
        th = self.th
        k = th.k
        z = ZCARD
        s = th.scale(z)
        cw, chh, cellw, cellh = 6.2, 1.16, 1.24, 1.22
        drop = 6.5 * (1 - eout((t - 9.50) / 0.95)) + 9.0 * ein((t - 17.95) / 0.85, 2.2)
        swing = 0.22 * math.sin(2.4 * (t - 9.5)) * math.exp(-(t - 9.5) * 0.9)
        cx, cy = -8.10 + swing, 4.95 + drop           # production: lower than the pilot, clear of the tag at the top left
        top = cy + (chh + 2 * cellh) / 2
        X = lambda u: th.proj(cx - cw / 2 + u, 0, z)[0]
        Y = lambda v: th.proj(0, top - v, z)[1]
        e = self.ep(X(cw / 2), Y(1.5))
        body = skia.Path()
        gone = t >= 10.75                                           # the torn part has left the card
        if not gone:
            body.addRect(skia.Rect.MakeLTRB(X(0), Y(0), X(cw), Y(chh + 2 * cellh)))
        else:
            body.addPath(poly([(X(0), Y(0)), (X(cw), Y(0)), (X(cw), Y(chh + cellh)), (X(cw - cellw), Y(chh + cellh)), (X(cw - cellw), Y(chh + 2 * cellh)), (X(0), Y(chh + 2 * cellh))]))
        ink = th.flat((0.07, 0.05, 0.03), 0.9)
        hl = ramp(t, 9.92, 10.20) * (1 - ramp(t, 10.75, 10.95))     # "a tenth": one part lights

        def card(c):
            self.threads(c, th, [(X(0.5), Y(0)), (X(cw - 0.5), Y(0))])
            c.drawPath(body, th.paper((206, 178, 122), tile_px=300, seed=5))
            th.edge(c, body, rgb255=(255, 246, 220), a=0.7)
            c.drawRect(skia.Rect.MakeLTRB(X(0), Y(0), X(cw), Y(chh)), th.flat((0.08, 0.06, 0.03), 0.16))
            for (txt, base) in (('ONE YEAR OF', 0.47), ('MEDIAN HOUSEHOLD INCOME', 0.93)):
                t1, _ = th.text(txt, X(cw / 2), Y(base), 0.25 * s, font='Inter-SemiBold.otf', wght=None, track=0.10)
                c.drawPath(t1, th.flat((0.03, 0.022, 0.012), 1.0))
            dash = th.flat((0.05, 0.04, 0.02), 0.55, stroke=max(1.0, 1.5 * k), cap=skia.Paint.kButt_Cap)
            dash.setPathEffect(skia.DashPathEffect.Make([5 * k, 5 * k], 0))
            for i in range(1, 5):
                c.drawLine(X(i * cellw), Y(chh), X(i * cellw), Y(chh + 2 * cellh), dash)
            c.drawLine(X(0), Y(chh + cellh), X(cw), Y(chh + cellh), dash)
            c.drawLine(X(0), Y(chh), X(cw), Y(chh), dash)
            for r in range(2):
                for q in range(5):
                    if gone and r == 1 and q == 4:
                        continue
                    tp, _ = th.text('1/10', X((q + 0.5) * cellw), Y(chh + (r + 0.5) * cellh) + 0.13 * s, 0.26 * s, font='Fraunces-600.ttf', wght=None)
                    c.drawPath(tp, th.flat((0.05, 0.035, 0.02), 0.78))
        bx = skia.Rect.MakeLTRB(X(0) - 4, -14, X(cw) + 4, Y(chh + 2 * cellh) + 4)
        th.sheet(card, shadow=(7 * k, 12 * k, 12 * k, 0.45), light=0.66 * e.tint, box=bx)
        if hl > 0.01 and not gone:
            r_ = skia.Rect.MakeLTRB(X(4 * cellw), Y(chh + cellh), X(cw), Y(chh + 2 * cellh))
            th.lamp(lambda c: c.drawRect(r_, th.flat((1, 1, 1), 1, stroke=3.0 * k)), r_, e.lamp, gain=1.6 * hl, soft=10.0, softgain=0.5)
        self._card_cell = ((cx + cw / 2 - cellw / 2, top - chh - 1.5 * cellh, z), cellw, cellh)

    def flying(self, t):
        """Slips in the air: the torn tenth on its way to the first stone, the others coming down, some lifting off."""
        th = self.th
        k = th.k
        jobs = []                                                 # (centre, half width, half length, pitch, roll, shadow drop)
        if False:                                                 # r1: the torn tenth from the income card (now in median.py)
            (px, py, pz), cw_, ch_ = self._card_cell
            n, za, zb, lab = STONES[0]
            u = ss((t - 11.20) / 0.92)
            tear = ramp(t, 10.75, 11.20)
            p0 = (px + 0.10 * tear, py - 0.16 * tear, pz - 0.05)
            p1 = (0.0, 0.03, (za + zb) / 2)
            c_ = tuple(lerp(a, b, u) for a, b in zip(p0, p1))
            c_ = (c_[0], c_[1] + 1.3 * math.sin(math.pi * u) * (1 - u) * 0.6, c_[2])
            pitch = (math.pi / 2) * ss(u * 1.05) + 0.35 * math.sin(7 * u) * (1 - u) * u * 4
            jobs.append((c_, 0.62, lerp(ch_ / 2, 0.61, u), pitch, 0.10 * tear * (1 - u) + 0.5 * math.sin(5 * u) * u * (1 - u), 1 - u, 0))
        for i in range(0, 10):
            land = SLIP_LAND[i]
            n, za, zb, lab = STONES[i]
            hl = (zb - za) / 2 - (0.10 if i < 9 else 0.05)
            if land - SLIP_FALL <= t < land:                     # one slip a year drops onto its stone, gate first
                u = (t - (land - SLIP_FALL)) / SLIP_FALL
                v = u * u
                c_ = (0.5 * math.sin(4.2 * u + i) * (1 - v), 0.03 + 4.2 * (1 - v), (za + zb) / 2)
                pitch = math.pi / 2 - 1.1 * math.cos(5.0 * u + i * 1.7) * (1 - v)
                jobs.append((c_, 0.62, hl, pitch, 0.45 * math.sin(5.2 * u + i) * (1 - v), 1 - v, i))
            if i >= 6 and self.lift(i) <= t < self.lift(i) + 0.9 and t < T_B:
                u = (t - self.lift(i)) / 0.9
                v = u * u
                c_ = (1.6 * v + 0.5 * math.sin(5 * u + i) * u, 0.03 + 12.5 * v, (za + zb) / 2 + 0.6 * u)
                pitch = math.pi / 2 - 1.3 * math.sin(7 * u + i) * min(1.0, 3 * u)
                jobs.append((c_, 0.62, hl, pitch, 0.6 * math.sin(6 * u + i) * u, v, i))
        for (cx, cy, cz), hw_, hl, pitch, roll, up, i in sorted(jobs, key=lambda j: -j[0][2]):
            pts = []
            for (a, b) in ((-1, 1), (1, 1), (1, -1), (-1, -1)):
                lx, lv = a * hw_, b * hl
                # the slip's own axes: across (x, with a little roll) and along (pitched up from flat)
                wx = cx + lx * math.cos(roll)
                wy = cy + lv * math.cos(pitch) + lx * math.sin(roll)
                wz = cz + lv * math.sin(pitch)
                pts.append(th.proj(wx, wy, max(wz, th.ez + 0.5)))
            sp = poly(pts)
            e = self.ep(pts[0][0], pts[0][1])
            face = 0.55 + 0.30 * abs(math.cos(pitch))
            th.sheet(lambda c: (c.drawPath(sp, th.paper((238, 228, 204), tile_px=240, seed=3)), th.edge(c, sp, rgb255=(255, 252, 240), a=0.7)),
                     shadow=(3 * k, (4 + 26 * up) * k, (3 + 7 * up) * k, 0.40 * (1 - 0.7 * up)), light=face * e.tint, box=bounds(pts))

    def mid(self, t):
        """Frames, tags and placards, far ones first."""
        th = self.th
        k = th.k
        view = self.vname
        # the median new home's price tag, its last fifth cut and marked 20% DOWN (the same tag as in median.py), hung over
        # the house as the yard comes in; it goes up before 1970. It comes back beside the door on "the money it takes to get in".
        if WIPE0 <= t < 19.0:
            up = 9.0 * ein((t - 18.10) / 0.75, 2.2)
            self.median_tag(t, (0.0, 8.40, ZD - 1.0), up, named=True)
        elif t >= T_TAG2:
            up = 7.5 * (1 - eout((t - T_TAG2) / 0.85)) + 10.0 * ein((t - 54.75) / 0.8, 2.2)
            self.median_tag(t, (8.3, 2.55, ZD - 1.0), up, named=False)
        # the door of 1970
        if 20.60 <= t < 26.0:
            z = lerp(ZD - 0.06, Z70, ss((t - 20.60) / 1.80))
            hoist = 10.0 * ein((t - 25.00) / 0.90, 2.0)
            e = self.ep(*th.proj(0, 1.2, z))
            self.doorframe(0.0, z, GOLD, (168, 146, 62), e, y_off=hoist)
            if 22.35 <= t < T_B:                                               # the placard goes up before the cut to the buyers' backs
                # hung clear above the clock's arm: at 3.55 the arm crossed the end of 5.4 YEARS (found Dec 24 in the finished film)
                drop = 7.0 * (1 - eout((t - 22.35) / 0.60)) + 9.0 * ein((t - 24.20) / 0.55, 2.0)
                self.placard(5.9, 4.32, Z70, 4.7, 1.95, [('1970', 'Fraunces-600.ttf', 0.56, -0.10, 0.0), ('5.4 YEARS', 'Inter-SemiBold.otf', 0.40, 0.66, 0.10)],
                             GOLD, e, y_off=drop, lead=th.proj(0.70, 2.20, Z70) if drop < 0.3 else None)
        # the door of 1981
        if t >= T_B + 5.2 and t < T_DOOR1 + 0.4:
            g = ss((t - T_DOOR0) / (T_DOOR1 - T_DOOR0))
            z = self.door81_z(t)
            e = self.ep(*th.proj(0, 1.2, z))
            fade = 1 - ramp(t, T_DOOR1 - 0.05, T_DOOR1 + 0.35)
            # the ribbon between that door and this one
            if t >= 45.45 and g < 0.98:
                r1 = lerp(z, ZD - 0.25, ramp(t, 45.45, 46.30))
                rq = [th.proj(0.92, 0.015, r1), th.proj(1.26, 0.015, r1), th.proj(1.26, 0.015, z), th.proj(0.92, 0.015, z)]
                rp = poly(rq)
                th.sheet(lambda c: (c.drawPath(rp, th.paper((222, 150, 60), tile_px=200, seed=2)), th.edge(c, rp, rgb255=(255, 226, 170), a=0.8)),
                         shadow=(2 * k, 3 * k, 3 * k, 0.5), light=0.85, box=bounds(rq))
                up = 7.0 * (1 - eout((t - 45.55) / 0.55)) + 9.0 * ein((t - 51.15) / 0.7, 2.0)
                if t >= 45.55 and up < 8.9:
                    self.placard(6.85, 0.74, lerp(Z81, ZD, 0.5), 10.7, 1.56, [('MORE THAN 2 YEARS SOONER', 'BigShouldersStencil-VF.ttf', 0.72, 0.37, 0.03)], AMBER, e, y_off=up,
                                 lead=th.proj(1.26, 0.05, lerp(Z81, ZD, 0.5)) if up < 0.3 else None)
            self.doorframe(0.0, z, AMBER, (176, 104, 44), e, alpha=fade)
            if t >= T_P81 and t < 53.3:
                drop = 7.0 * (1 - eout((t - T_P81) / 0.60)) + 9.0 * ein((t - 51.20) / 0.8, 2.0)
                self.placard(6.9, 3.75, Z81, 5.0, 2.05, [('1981', 'Fraunces-600.ttf', 0.60, -0.10, 0.0), ('7.2 YEARS', 'Inter-SemiBold.otf', 0.42, 0.70, 0.10)],
                             AMBER, e, y_off=drop, lead=th.proj(0.70, 2.20, Z81) if drop < 0.3 else None)
        self.income_card(t)
        self.flying(t)
        # next door: the door of 1987 stands a hand's breadth from the door of 2025
        if t >= 57.15:
            g = ss((t - 57.15) / 1.35)
            z = lerp(ZD2 - 0.04, Z87, g)
            e = self.era
            if t >= 58.2:                                           # the door of 2025, outlined in its own colour
                D_ = lambda u, v: th.proj(X2 + u, v, ZD2)
                dp = poly([D_(-0.47, 0.26), D_(0.47, 0.26), D_(0.47, 2.30), D_(-0.47, 2.30)])
                th.lamp(lambda c: c.drawPath(dp, th.flat((1, 1, 1), 1, stroke=2.6 * k)), bounds([D_(-0.6, 0.2), D_(0.6, 2.4)]), TEAL,
                        gain=1.5 * ramp(t, 58.2, 58.5), soft=12.0, softgain=0.4)
            if g > 0.3:
                rq = [th.proj(X2 + 0.92, 0.015, ZD2 - 0.02), th.proj(X2 + 1.26, 0.015, ZD2 - 0.02), th.proj(X2 + 1.26, 0.015, z), th.proj(X2 + 0.92, 0.015, z)]
                rp = poly(rq)
                th.sheet(lambda c: c.drawPath(rp, th.paper((236, 226, 200), tile_px=200, seed=2)), light=0.9, box=bounds(rq))
            self.doorframe(X2, z, WHITE87, (206, 196, 170), e, foot=False)
            for (txt, x_, z_, col, t0, tgt) in (('1987', X2 - 1.55, Z87, WHITE87, 57.6, (X2 - 0.70, 2.45, Z87)), ('2025', X2 + 1.55, ZD2 - 0.05, TEAL, 58.3, (X2 + 0.47, 2.25, ZD2))):
                if t >= t0:
                    up = 6.0 * (1 - eout((t - t0) / 0.5))
                    self.placard(x_, 3.62, z_, 1.9, 0.86, [(txt, 'Fraunces-600.ttf', 0.46, 0.23, 0.0)], col, e, y_off=up, gain=1.5,
                                 lead=th.proj(*tgt) if up < 0.2 else None)

    def next_door_window(self, t):
        """The second window next door comes on: two lamps in one house."""
        if t < 56.0:
            return
        th = self.th
        k = th.k
        g = ramp(t, 56.0, 56.12) * (1.0 - 0.45 * math.exp(-(t - 56.12) / 0.10) * (math.sin((t - 56.0) * 60) > 0))
        Hs = lambda x, y: th.proj(X2 + x, y, ZD2)

        def panes(c):
            p = skia.Paint(AntiAlias=True)
            p.setColor4f(skia.Color4f(1.0, 0.84, 0.56, 1))
            for i in range(2):
                for j in range(2):
                    xa, ya = 2.92 - 0.60 + i * 0.62, 1.02 + j * 0.62
                    a, b = Hs(xa, ya + 0.58), Hs(xa + 0.58, ya)
                    c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), p)
        bx = bounds([Hs(2.2, 0.9), Hs(3.7, 2.4)])
        th.glow(panes, blur=th.mb(ZD2, 0.7 * k), gain=2.3 * g, box=bx)
        th.glow(panes, blur=16 * k, gain=0.55 * g, box=bx)
        zb_ = max(ZD2 - 5.0, th.ez + 0.9)                                  # and its light falls on the lawn, like the first
        spill = th.quad([(X2 + 2.92 - 0.62, 0, ZD2 - 0.45), (X2 + 2.92 + 0.62, 0, ZD2 - 0.45), (X2 + 3.5 + 1.2, 0, zb_), (X2 + 3.5 - 1.2, 0, zb_)])
        th.glow(lambda c: c.drawPath(spill, th.flat((1, 0.80, 0.50))), blur=10 * k, gain=0.16 * ramp(t, 56.0, 56.5))

    # ---- the gate ------------------------------------------------------------------------------------------------
    def g_fence(self, th, name):
        e = ERA[name]
        k = th.k
        edge = c255(np.minimum(255, e.edge + 14))
        F = lambda x, y: th.proj(x, y, ZF)
        s = th.scale(ZF)
        xl, xr = th.ex - (th.W / 2 + th.sx) / s - 1.0, th.ex + (th.W / 2 - th.sx) / s + 1.0          # what the lens sees of the fence line
        gates = [0.0, X2]

        def fence(c):
            p = th.paper((150, 172, 166), tile_px=300)
            runs, a = [], xl
            for g in gates:
                if g - 1.75 > a:
                    runs.append((a, g - 1.75))
                a = max(a, g + 1.75)
            if xr > a:
                runs.append((a, xr))
            for (a, b) in runs:
                for y0 in (0.28, 0.66):
                    c.drawPath(poly([F(a, y0), F(b, y0), F(b, y0 + 0.09), F(a, y0 + 0.09)]), p)
            i0, i1 = int(math.floor((xl - 1.96) / 0.25)), int(math.ceil((xr - 1.96) / 0.25))
            for i in range(i0, i1 + 1):
                x = 1.96 + i * 0.25
                if any(abs(x - g) < 1.90 for g in gates):
                    continue
                pk = poly([F(x - 0.075, 0), F(x + 0.075, 0), F(x + 0.075, 0.86), F(x, 0.96), F(x - 0.075, 0.86)])
                c.drawPath(pk, p)
                th.edge(c, pk, rgb255=edge, width=1.0, a=0.55)
            for g in gates:
                for sx in (-1, 1):
                    px = g + sx * 1.70
                    post = poly([F(px - 0.11, 0), F(px + 0.11, 0), F(px + 0.11, 1.20), F(px, 1.32), F(px - 0.11, 1.20)])
                    c.drawPath(post, p)
                    th.edge(c, post, rgb255=edge, a=0.7)
        lit = 0.115 if th.ey > 3 else 0.20
        th.sheet(fence, shadow=(0, 12 * k, 10 * k, 0.55), light=lit * e.tint, blur=th.mb(ZF))

        def mailbox(c):
            M = lambda x, y: th.proj(2.62 + x, y, 1.1)
            sm = th.scale(1.1)
            c.drawPath(poly([M(-0.05, 0), M(0.05, 0), M(0.05, 1.05), M(-0.05, 1.05)]), th.paper((60, 50, 44)))
            box = skia.Path()
            x0, y0 = M(-0.30, 1.36)
            box.addRoundRect(skia.Rect.MakeXYWH(x0, y0, 0.60 * sm, 0.32 * sm), [0.15 * sm, 0.15 * sm, 0.15 * sm, 0.15 * sm, 0, 0, 0, 0])
            c.drawPath(box, th.paper((70, 86, 90), tile_px=240))
            th.edge(c, box, rgb255=edge, a=0.7)
            c.drawPath(poly([M(0.16, 1.20), M(0.19, 1.20), M(0.19, 1.50), M(0.16, 1.50)]), th.paper((170, 50, 36)))
            c.drawPath(poly([M(0.19, 1.40), M(0.31, 1.40), M(0.31, 1.50), M(0.19, 1.50)]), th.paper((170, 50, 36)))
        mq = [th.proj(2.2, 0, 1.1), th.proj(3.1, 1.8, 1.1)]
        th.sheet(mailbox, shadow=(0, 10 * k, 9 * k, 0.5), light=0.30 * e.tint, box=bounds(mq), blur=th.mb(1.1))

    def wall_n(self, t):
        if t < 26.90:
            return 0.0
        if t < 29.60:
            u = (t - 26.90) / 2.70
            return COURSES_81 * (1 - (1 - u) ** 1.6)
        if t < 50.30:
            return float(COURSES_81)
        return lerp(COURSES_81, COURSES_25, ss((t - 50.30) / 1.10))

    def wall(self, t):
        """The payment wall in the gate: one course of coupons for each point of income the payment takes."""
        nf = self.wall_n(t)
        if nf <= 0.02:
            return
        th = self.th
        k = th.k
        z = ZF + 0.02
        s = th.scale(z)
        Pw = lambda x, y: th.proj(x, y, z)
        x0, x1 = -1.75, 1.75
        if Pw(x0, 0)[0] > th.W or Pw(x1, 0)[0] < 0:
            return
        full = int(nf + 1e-6)
        frac = nf - full
        rising = t < 30.0
        h = full * COURSE
        e = self.ep(*Pw(0, 1.0))
        edge = c255(e.edge)
        body = poly([Pw(x0, 0), Pw(x1, 0), Pw(x1, h), Pw(x0, h)])
        line = th.flat((0, 0, 0), 0.22, stroke=max(0.8, 1.0 * k), cap=skia.Paint.kButt_Cap)
        tick = th.flat((0, 0, 0), 0.16, stroke=max(0.8, 1.0 * k), cap=skia.Paint.kButt_Cap)

        def draw(c):
            if full > 0:
                c.drawPath(body, th.paper((228, 214, 182), tile_px=300, seed=6))
                for i in range(1, full):
                    c.drawLine(*Pw(x0, i * COURSE), *Pw(x1, i * COURSE), line)
                    if s * COURSE > 7:                                         # perforations between coupons, staggered
                        for j in range(0, 10):
                            xj = x0 + 0.35 * j + (0.175 if i % 2 else 0.0)
                            if x0 < xj < x1:
                                c.drawLine(*Pw(xj, (i - 1) * COURSE), *Pw(xj, i * COURSE), tick)
                th.edge(c, body, rgb255=edge, a=0.75)
            if frac > 0.02:                                                    # the next course, sliding in or out
                off = (1 - ss(frac)) * 3.6 * (1 if rising else 1)
                cp = poly([Pw(x0 + off, h), Pw(x1 + off, h), Pw(x1 + off, h + COURSE), Pw(x0 + off, h + COURSE)])
                c.drawPath(cp, th.paper((236, 222, 190), tile_px=300, seed=6))
        bx = bounds([Pw(x0 - 0.05, -0.02), Pw(x1 + 3.7, h + COURSE + 0.02)])
        lit = 0.50 if th.ey < 3 else 0.42
        th.sheet(draw, shadow=(0, 10 * k, 10 * k, 0.5), light=lit * e.tint, box=bx, blur=th.mb(z))
        top = Pw(0, h)[1]

        # r2 (Dec 20): the lettering is printed in dark ink on the coupons, with the year's light glowing behind it. r1 lit the
        # letters themselves, light on cream, which read faintly up close and not at all in the wide views; the subline
        # is larger now too. Its baseline stays at 0.765, the line _guard keeps above the caption band.
        xm, cap1, base1, base2, cap2 = 0.30, 0.255, 0.96, 0.765, 0.098
        small = cap2 * s >= 12.5 * th.W / 1920.0              # the same at every resolution
        sub_a = ramp(t, 31.45, 31.95) if (t >= 31.45 and small) else 0.0

        def letters(c, ink=None):
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(0, top, th.W, th.H))
            t1, _ = th.text('MONTHLY PAYMENT', Pw(xm, 0)[0], Pw(0, base1)[1], cap1 * s, track=0.04)
            c.drawPath(t1, ink if ink is not None else th.flat((1, 1, 1)))
            if sub_a > 0:
                t2, _ = th.text('AS A SHARE OF HOUSEHOLD INCOME', Pw(xm, 0)[0], Pw(0, base2)[1], cap2 * s, font='Inter-SemiBold.otf', wght=None, track=0.02)
                c.drawPath(t2, th.flat((0.05, 0.035, 0.02), sub_a) if ink is not None else th.flat((1, 1, 1), sub_a))
            c.restore()
        lbox = bounds([Pw(-1.75, 0.6), Pw(1.75, 1.4)])
        th.lamp(letters, lbox, e.lamp, gain=0.55, sharp=2.5, soft=9.0, softgain=0.9)   # the glow, under the ink
        th.sheet(lambda c: letters(c, th.flat((0.05, 0.035, 0.02), 1.0)), light=1.0, box=lbox)
        # the height of 2025, marked with a thread
        if t >= 29.65:
            y25 = COURSES_25 * COURSE
            g = ramp(t, 29.65, 30.30)
            a, b = Pw(x0 - 0.22, y25), Pw(lerp(x0 - 0.22, x1 + 0.30, g), y25)
            th.lamp(lambda c: c.drawLine(*a, *b, th.flat((1, 1, 1), 1, stroke=max(1.6, 2.4 * k))), bounds([a, b], 4), TEAL, gain=1.5, soft=9.0, softgain=0.5)
            for (txt, yy_, col, t0, t1_) in (('2025', y25, TEAL, 30.15, 1e9), ('1981', COURSES_81 * COURSE - 0.14, AMBER, 29.70, 50.30)):
                if t0 <= t < t1_ + 0.6:
                    pop = spring((t - t0) * 1.4)
                    away = ein((t - t1_) / 0.6, 2.0) if t >= t1_ else 0.0
                    wd, hg = 0.80, 0.34
                    cx_, cy_ = x1 - 0.14 - wd / 2 + 3.2 * away, yy_ + 0.02
                    tab = skia.Path()
                    q0, q1 = Pw(cx_ - wd / 2 * pop, cy_ + hg / 2 * pop), Pw(cx_ + wd / 2 * pop, cy_ - hg / 2 * pop)
                    tab.addRoundRect(skia.Rect.MakeLTRB(q0[0], q0[1], q1[0], q1[1]), 3 * k, 3 * k)
                    th.sheet(lambda c: (c.drawPath(tab, th.paper((34, 32, 26))), th.edge(c, tab, rgb255=edge, a=0.5)), shadow=(3 * k, 5 * k, 5 * k, 0.45), light=0.9,
                             box=bounds([q0, q1]))
                    if pop > 0.6:
                        th.lamp(lambda c: c.drawPath(th.text(txt, Pw(cx_, 0)[0], Pw(0, cy_ - 0.085)[1], 0.17 * s, font='Fraunces-600.ttf', wght=None)[0], th.flat((1, 1, 1))),
                                bounds([q0, q1]), col, gain=1.5, soft=8.0, softgain=0.3)

    def figures(self, t):
        """The two-paycheck couple, on their own porch next door, facing us. Nobody stands on the median walk."""
        if t < T_TR0:
            return
        th = self.th
        k = th.k
        zf = ZD2 - 0.55
        # acting: she turns to him as her window comes on; he answers; both look at the door frames; then to us
        look_w = lerp(0.15, -1.0, ramp(t, 56.20, 56.55)) * (1 - ramp(t, 57.35, 57.65)) + lerp(0, 0.65, ramp(t, 57.35, 57.65)) * (1 - ramp(t, 59.05, 59.45)) + 0.1 * ramp(t, 59.05, 59.45)
        look_m = lerp(-0.1, 0.9, ramp(t, 56.75, 57.05)) * (1 - ramp(t, 57.45, 57.75)) + lerp(0, -0.55, ramp(t, 57.45, 57.75)) * (1 - ramp(t, 59.25, 59.6)) - 0.05 * ramp(t, 59.25, 59.6)
        breathe = math.sin(t * 1.35)
        lean_w = -0.016 * ramp(t, 56.2, 56.6) * (1 - ramp(t, 57.4, 57.8)) + 0.004 * breathe
        lean_m = 0.012 * ramp(t, 56.75, 57.1) * (1 - ramp(t, 57.5, 57.9)) - 0.003 * breathe
        who = [(X2 + 1.32, 1.68, 'woman', lean_w, look_w, 0.5 + 0.5 * math.sin(t * 1.35 + 1.0)), (X2 - 1.32, 1.83, 'man', lean_m, look_m, 0.5 + 0.5 * math.sin(t * 1.35))]
        for (x, h, kind, lean, look, lift) in who:
            parts, brads = figure_front(th, x, zf, h, kind, lean, look, 0.6 * lift, y0=0.26)
            bx = join(*[p.getBounds() for p, _ in parts])
            if bx.left() > th.W or bx.right() < 0 or bx.top() > th.H:
                continue
            e = self.ep(bx.centerX(), bx.centerY())
            edge = c255(e.edge)
            s_ = th.scale(zf)
            hx, hyc = th.proj(X2, 1.6, ZD2)
            # the porch light falls on them: brighter near the door
            lit = (0.28 + 0.55 * np.exp(-(((th.xx - hx) / (2.4 * s_)) ** 2 + ((th.yy - hyc) / (2.0 * s_)) ** 2)))[..., None] * e.tint

            def fig(c, parts=parts, brads=brads):
                for path, colr in parts:
                    c.drawPath(path, th.paper(colr, tile_px=200))
                    th.edge(c, path, rgb255=edge, width=1.0, a=0.45)
                for bx_, by_ in brads:
                    c.drawCircle(bx_, by_, max(2.0 * k, 0.012 * s_), th.flat((0.30, 0.24, 0.10)))
            th.sheet(fig, shadow=(6 * k, 4 * k, 8 * k, 0.5), light=lit, box=bx, blur=th.mb(zf))

    # ---- the clock: a yard sign at the gate -----------------------------------------------------------------------------
    # Rule 4 (production): a reading is a value and its year, and they change together. At each change all four flaps (the
    # three digits and the year tab) turn together, twice, over FLIP frames: first to blank, then to the new reading, so
    # the new value and its year appear together and land on the same frame, the frame of the word. No in-between value is
    # ever shown beside a year. (landing frame, value, year, the word)
    FLIP = 6
    SIGN = [(-10 ** 9, '   ', '    ', ''),
            (int(round(common.word('c0_02.1', 24) * FPS)), '9.5', '2025', '"2025." (c0_02.1)'),
            (int(round(common.word('c0_03.1', 6) * FPS)), '5.4', '1970', '"5.4" (c0_03.1)'),
            (750, '   ', '    ', 'cleared off screen, after the cut to the buyers\' view'),
            (int(round(common.word('c0_05.1', 15) * FPS)), '7.2', '1981', '"their" (c0_05.1, "in the model, their down payment")'),
            (int(round(common.word('c0_06.1', 13) * FPS)), '9.5', '2025', '"itself:" (c0_06.1, "toward the door itself")')]

    def sign_state(self, t):
        """(value now, value before, year now, year before, flap progress 0..1, landing time of the current entry).
        Progress counts whole frames: over the first half every flap (the three digits and the year tab) turns to blank,
        over the second half every flap turns to the new value, so value and year land together."""
        f = int(round(t * FPS))
        S_ = self.SIGN
        i = max(j for j in range(len(S_)) if f >= S_[j][0] - self.FLIP)
        land, val, yr, _ = S_[i]
        pval, pyr = (S_[i - 1][1], S_[i - 1][2]) if i > 0 else ('   ', '    ')
        u = min(1.0, max(0.0, (f - (land - self.FLIP)) / float(self.FLIP)))
        return val, pval, yr, pyr, u, land / FPS

    def sign(self, t):
        th = self.th
        k = th.k
        U = 1.52
        cx0, top = 3.80, 3.80
        Cs = lambda x, y: th.proj(x, y, ZS)
        sc = th.scale(ZS) * U
        bx0, by0 = Cs(cx0 - 0.95 * U, top)
        bx1, by1 = Cs(cx0 + 0.95 * U, top - 1.26 * U)
        if bx0 > th.W + 20 or bx1 < -80:
            return
        e = self.ep((bx0 + bx1) / 2, (by0 + by1) / 2)
        edge = c255(np.minimum(255, e.edge + 14))
        board = skia.Path()
        board.addRoundRect(skia.Rect.MakeLTRB(bx0, by0, bx1, by1), 7 * k, 7 * k)
        rects = []
        for i in range(3):
            fw = (0.50 if i != 1 else 0.20) * sc
            fx = (bx0 + bx1) / 2 + [-0.66, -0.10, 0.16][i] * sc
            rects.append(skia.Rect.MakeXYWH(fx, by0 + 0.25 * sc, fw, 0.64 * sc))
        # the label row: YEARS, a dot, and the year on its own small flap
        cap = 0.135 * sc
        yb = by1 - 0.085 * sc
        f_lab = dict(font='Inter-SemiBold.otf', wght=None, track=0.12)
        full_w = th.text('YEARS  ·  2025', 0, 0, cap, **f_lab)[1]
        left_w = th.text('YEARS  ·  ', 0, 0, cap, **f_lab)[1]
        lx0 = (bx0 + bx1) / 2 - full_w / 2
        yr_x = lx0 + left_w + cap * 0.12
        yr_w = full_w - left_w - cap * 0.12
        ytab = skia.Rect.MakeLTRB(yr_x - 0.20 * cap, yb - 1.28 * cap, yr_x + yr_w + 0.20 * cap, yb + 0.30 * cap)

        def clock(c):
            pst = th.paper((150, 172, 166), tile_px=300)
            post = poly([Cs(cx0 + 0.95 * U + 0.12, 0), Cs(cx0 + 0.95 * U + 0.28, 0), Cs(cx0 + 0.95 * U + 0.28, top + 0.46), Cs(cx0 + 0.95 * U + 0.12, top + 0.46)])
            arm = poly([Cs(cx0 - 0.95 * U - 0.1, top + 0.24), Cs(cx0 + 0.95 * U + 0.28, top + 0.24), Cs(cx0 + 0.95 * U + 0.28, top + 0.37), Cs(cx0 - 0.95 * U - 0.1, top + 0.37)])
            c.drawPath(post, pst)
            c.drawPath(arm, pst)
            th.edge(c, post, rgb255=edge, a=0.6)
            th.edge(c, arm, rgb255=edge, a=0.6)
            ch_ = th.flat((0.35, 0.40, 0.38), 1, stroke=2.2 * k)
            for sx in (-0.80, 0.80):
                c.drawLine(*Cs(cx0 + sx * U, top + 0.24), *Cs(cx0 + sx * U, top), ch_)
            c.drawPath(board, th.paper((44, 54, 56), tile_px=260))
            th.edge(c, board, rgb255=edge, a=0.55)
            for r in rects + [ytab]:
                fp = skia.Path()
                fp.addRoundRect(r, 4 * k, 4 * k)
                c.drawPath(fp, th.paper((10, 12, 13)))
                th.edge(c, fp, rgb255=(120, 130, 128), width=0.8, a=0.35)        # the flap's cut edge catches the lamp
        box = bounds([Cs(cx0 - 0.95 * U - 0.2, -0.05), Cs(cx0 + 0.95 * U + 0.35, top + 0.5)])
        th.sheet(clock, shadow=(0, 14 * k, 12 * k, 0.5), light=0.34 * e.tint, box=box, blur=th.mb(ZS))

        now, prev, year, pyear, u, t_land = self.sign_state(t)
        # two turns of every flap: to blank, then to the new value (the year tab turns with the digits)
        if u < 0.5:
            uu, a_dig, b_dig, a_yr, b_yr = 2 * u, prev, '   ', pyear, '    '
        else:
            uu, a_dig, b_dig, a_yr, b_yr = 2 * u - 1, '   ', now, '    ', year

        def glyph(ch, r):
            if ch == ' ':
                return None
            return th.text(ch, r.centerX(), r.centerY() + 0.215 * sc, 0.43 * sc)[0]

        def year_glyph(s_):
            if not s_.strip():
                return None
            return th.text(s_, yr_x, yb, cap, align='l', **f_lab)[0]

        def flap(c, r, old, new, mid_y, line=True):
            """One split flap at turn progress uu: the top half of the new face drops over the old one."""
            wp = th.flat((1, 1, 1))
            black = th.flat((0.0, 0.0, 0.0))
            up_r = skia.Rect.MakeLTRB(r.left() - 2, r.top() - 2, r.right() + 2, mid_y)
            lo_r = skia.Rect.MakeLTRB(r.left() - 2, mid_y, r.right() + 2, r.bottom() + 2)
            fall = (old, up_r, math.cos(uu * math.pi)) if uu < 0.5 else (new, lo_r, -math.cos(uu * math.pi))
            for n_, (g, clip, sy) in enumerate(((new if uu > 0 else old, up_r, 1.0), (old if uu < 1 else new, lo_r, 1.0), fall)):
                if sy <= 0.02 or (n_ == 2 and (uu <= 0.0 or uu >= 1.0)):
                    continue
                c.save()
                c.translate(0, mid_y)
                c.scale(1, sy)
                c.translate(0, -mid_y)
                c.clipRect(clip)
                if n_ == 2:
                    c.drawRect(clip, black)                        # the falling flap hides what is behind it
                if g is not None:
                    c.drawPath(g, wp)
                c.restore()
            if line:
                c.drawLine(r.left(), mid_y, r.right(), mid_y, th.flat((0.0, 0.0, 0.0), 1, stroke=(2.2 if line is True else 1.4) * k))

        def lamps(c):
            for j, r in enumerate(rects):                         # all three flaps turn together
                flap(c, r, glyph(a_dig[j], r), glyph(b_dig[j], r), r.centerY())
        shown = (year if u >= 0.5 else pyear).strip()                # the reading glows in the light of its own year
        col = ERA[shown].lamp if shown in ERA else e.lamp
        land_pulse = 1.0 + 0.8 * math.exp(-((t - t_land) / 0.22) ** 2) if t >= t_land else 1.0
        th.lamp(lamps, box, col, gain=1.25 * land_pulse, soft=12.0, softgain=0.30)

        def labels(c):
            t1, _ = th.text('DOWN-PAYMENT CLOCK', (bx0 + bx1) / 2, by0 + 0.165 * sc, 0.080 * sc, font='Inter-SemiBold.otf', wght=None, track=0.14)
            c.drawPath(t1, th.flat((0.55, 0.55, 0.55)))
            t2, _ = th.text('YEARS  ·', lx0, yb, cap, align='l', **f_lab)
            c.drawPath(t2, th.flat((1, 1, 1)))
            flap(c, ytab, year_glyph(a_yr), year_glyph(b_yr), yb - 0.5 * cap, line='thin')
        th.lamp(labels, box, col, gain=1.25 * land_pulse, soft=12.0, softgain=0.30)

    def g_branch(self, th, name):
        k = th.k

        def branch(c):
            r3 = Rng(5)
            p = th.paper((4, 10, 10))
            c.drawPath(poly([(0, 30 * k), (820 * k, 120 * k), (830 * k, 134 * k), (0, 84 * k)]), p)
            for _ in range(70):
                u = r3.u()
                x, y = u * 860 * k, 46 * k + u * 84 * k + r3.n(64 * k)
                c.save()
                c.translate(x, y)
                c.rotate(r3.u(-60, 60))
                c.drawOval(skia.Rect.MakeXYWH(-44 * k, -16 * k, 88 * k, 32 * k), p)
                c.restore()
        off = getattr(self, '_branch_off', (0.0, 0.0))
        th.sheet(lambda c: (c.translate(*off), branch(c)), blur=12 * k, light=1.0)

    # ---- one frame ---------------------------------------------------------------------------------------------------------
    def exposure(self, t):
        return 0.34 + 0.66 * ss((t - T_IN - 0.05) / 1.85)

    def render(self, t, frame=0):
        """The street at film second t, developed: an (H, W, 3) uint8 picture without the footer."""
        th = self.th
        cam, view = camera(t)
        th.set_cam(*cam)
        self.view, self.vname = view, view or ('A' if t < T_B else 'B' if t < T_CR1 else 'C' if t < T_TR1 else 'D')
        if view is None:
            dt = 0.25 / FPS
            a, b = t - dt, t + dt
            if a < T_B <= t:                       # the shutter may not straddle the cut to the buyers' backs
                a = t
            if a < T_YARD <= t:                    # nor the cut from the median demonstration
                a = t
            if t < T_B <= b:
                b = t
            th.set_shutter((camera(a)[0], camera(b)[0]))
        else:
            th.set_shutter(None)
        th.start(view)
        self.t = t
        eras, self.era = self._sweep(t)
        if self.era is None:
            self.era = ERA[eras[1][0]]
        keep = view is not None
        th.group('back', eras, self.g_back, keep)
        self.next_door_window(t)
        self.stones(t)
        self.mid(t)
        th.group('fence', eras, self.g_fence, keep)
        self.wall(t)
        self.figures(t)
        self.sign(t)
        if t < T_B:
            if view is None:
                u = eout((t - T_YARD) / (T_AY - T_YARD), 2.2)       # production: the branch settles with the yard's camera
                self._branch_off = (-(1 - u) * 300 * th.k, -(1 - u) * 190 * th.k)
            else:
                self._branch_off = (0.0, 0.0)
            th.group('branch', [('x', 1.0)], self.g_branch, keep)
        wipe(th, t)
        return th.develop(bloom=0.70, thresh=0.78, grain=0.014, exposure=1.55 * self.exposure(t), frame=frame)


WIPE0, WIPE1 = T_YARD - 0.25, T_YARD + 0.25           # the branch crosses the lens; both sets are rendered meanwhile


def _wipe_geom(t, W, H):
    """Where the branch is at film second t: (lead, width, D) along the diagonal from the lower right corner towards
    the upper left, in pixels, or None outside the crossing."""
    u = (t - WIPE0) / (WIPE1 - WIPE0)
    if u <= 0.0 or u >= 1.0:
        return None
    D = math.hypot(W, H)
    width = 0.50 * D
    lead = lerp(-0.14 * D, D + width + 0.16 * D, u * 0.72 + ss(u) * 0.28)
    return lead, width, D


def wipe(th, t):
    """A leafy branch passes right in front of the lens, from the lower right to the upper left, at the cut from the
    median demonstration into the front yard (T_YARD). The cut travels with it: ahead of the branch the median new home,
    behind it the yard (frame() composites the two sets along the middle of the branch). Drawn on both sets, last,
    before the lens, so the seam lies under the same leaves in both."""
    g = _wipe_geom(t, th.W, th.H)
    if g is None:
        return
    lead, width, D = g
    W, H, k = th.W, th.H, th.k
    ux, uy = -W / D, -H / D                                    # the direction it travels (towards the upper left)
    vx, vy = -uy, ux
    ox, oy = W, H                                              # it starts at the lower right corner

    def to(a, b):
        return ox + ux * a + vx * b, oy + uy * a + vy * b

    def leaves(c, p, rng, n, spread, r_lo, r_hi):
        for edge_a, sgn in ((lead, 1), (lead - width, -1)):
            for i in range(n):
                b = -1.25 * D + 2.5 * D * i / (n - 1) + rng.n(0.02 * D)
                a = edge_a - sgn * rng.u(0.0, spread) * D
                r1 = rng.u(r_lo, r_hi) * D
                r2 = r1 * rng.u(0.36, 0.48)
                c.save()
                c.translate(*to(a, b))
                c.rotate(rng.u(-70, 70) + 45)
                c.drawPath(poly([(-r1, 0), (-0.2 * r1, -r2), (r1, 0), (-0.2 * r1, r2)]), p)
                c.restore()

    def branch(c):
        p = th.paper((30, 52, 43), tile_px=420, seed=5)
        c.drawPath(poly([to(lead - 0.12 * D, -1.3 * D), to(lead - 0.12 * D, 1.3 * D), to(lead - width + 0.12 * D, 1.3 * D),
                         to(lead - width + 0.12 * D, -1.3 * D)]), p)
        leaves(c, p, Rng(77), 46, 0.15, 0.05, 0.10)
    th.sheet(branch, blur=(14 * k, 14 * k), light=0.30 * TEAL + 0.08)

    def lit(c):                                                # a few leaves near the middle catch the porch light
        p = th.paper((70, 104, 80), tile_px=420, seed=6)
        rng = Rng(91)
        for i in range(16):
            a = lead - rng.u(0.16, width / D - 0.16) * D
            b = rng.u(-0.55, 0.55) * D
            r1 = rng.u(0.04, 0.07) * D
            c.save()
            c.translate(*to(a, b))
            c.rotate(rng.u(0, 360))
            c.drawPath(poly([(-r1, 0), (-0.2 * r1, -0.42 * r1), (r1, 0), (-0.2 * r1, 0.42 * r1)]), p)
            c.restore()
    th.sheet(lit, blur=(18 * k, 18 * k), light=0.26 * TEAL + 0.06)


def wipe_mask(t, W, H):
    """(H, W, 1) float32 weight of the front yard while the branch crosses (0 ahead of it, 1 behind it)."""
    g = _wipe_geom(t, W, H)
    if g is None:
        return None
    lead, width, D = g
    edge = lead - 0.5 * width                                  # under the branch's solid middle
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    a = ((W - x) * W + (H - y) * H) / D
    u = np.clip((edge - a) / (0.10 * D) + 0.5, 0.0, 1.0)
    return (u * u * (3 - 2 * u))[..., None]


def frame(st, f):
    """Frame f of the opening's street, caption-free and tag-free (tags.py and the caption pass add those). Frames
    before the cut into the front yard (8.83 to T_YARD) are the median demonstration (median.py)."""
    t = f / FPS
    if WIPE0 < t < WIPE1:                                      # the branch crosses the lens: the cut travels with it
        a = st.median().render(t, frame=f)
        b = st.render(t, frame=f)
        m = wipe_mask(t, b.shape[1], b.shape[0])
        return (a * (1.0 - m) + b * m + 0.5).astype(np.uint8)
    if t < T_YARD:
        return st.median().render(t, frame=f)
    return st.render(t, frame=f)


def _events():
    """(film seconds, what happens) for the sound designer, from the cut into the front yard to the end of this shot
    (54.6; the couple next door is figures.py's). Before the cut: median.EVENTS."""
    ev = [(WIPE0, 'a leafy branch brushes past the lens; the cut into the front yard travels with it'),
          (T_YARD, 'the front yard (2025, teal); the camera settles until %.2f' % T_AY)]
    ev += [(t_ - SLIP_FALL, 'slip %d drops onto stone %d of the walk (paper tap on landing at %.2f)' % (i + 1, i + 1, t_)) for i, t_ in enumerate(SLIP_LAND)]
    ev.append((T_HOME_ON, 'the windows of the median new home come on'))
    for land, val, yr, word in Street.SIGN[1:]:
        what = ('reads %s YEARS, %s' % (val, yr)) if val.strip() else 'goes blank'
        ev.append(((land - Street.FLIP) / FPS, 'the down-payment clock flaps clatter twice (to blank, then to the new reading) and it %s at frame %d, on %s' % (what, land, word)))
    ev += [(18.10, 'the price tag with 20% DOWN and the MEDIAN NEW HOME card fly up out of frame'),
           (SWEEPS[0][0], 'the light sweeps over the street from 2025 (teal) to 1970 (olive gold), until %.2f' % SWEEPS[0][1])]
    ev += [(Street.lift(i), 'slip on stone %d lifts off and flies away (the walk shortens to five and a half stones)' % (i + 1)) for i in (9, 8, 7, 6)]
    ev += [(20.60, 'the door of 1970 slides down the walk to stone 5.4 (lands 22.40)'),
           (22.35, 'placard 1970 / 5.4 YEARS comes down on threads; goes up at 24.20'),
           (T_B, 'cut to the view behind the buyers'),
           (SWEEPS[1][0], 'the light sweeps from 1970 to 1981 (amber), until %.2f' % SWEEPS[1][1]),
           (26.90, 'the wall of payment coupons rises in the gate, course by course (41 courses, until 29.60)'),
           (29.65, 'a teal thread marks the 2025 height; tabs 1981 (29.70) and 2025 (30.15) pop on'),
           (31.45, 'AS A SHARE OF HOUSEHOLD INCOME lights on the wall'),
           (T_CR0, 'the camera cranes up over the wall into the yard, until %.2f' % T_CR1),
           (T_P81, 'placard 1981 / 7.2 YEARS comes down on threads (with the clock reading 7.2, 1981)'),
           (45.45, 'an amber ribbon unrolls from the 1981 door to the 2025 door'),
           (45.55, 'placard MORE THAN 2 YEARS SOONER comes down; goes up at 51.15'),
           (SWEEPS[2][0], 'the light sweeps from 1981 to 2025 (teal), until %.2f' % SWEEPS[2][1]),
           (50.30, 'the wall sinks from 41 to 28 courses, until 51.40'),
           (51.20, 'placard 1981 / 7.2 YEARS goes up'),
           (T_DOOR0, 'the door of 1981 slides back up the walk to the door of 2025, landing on "itself:" at %.2f' % T_DOOR1),
           (T_TAG2, 'the price tag with its cut 20% DOWN comes back down beside the door ("the money it takes to get in")'),
           (54.60, 'end of this shot (the truck to the house next door is the couple\'s shot)')]
    return sorted(ev)


EVENTS = _events()


if __name__ == '__main__':
    from PIL import Image
    import time
    if sys.argv[1] == 'still':
        ts = [float(v) for v in sys.argv[2].split(',')]
        W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1920, 1080)
        st = Street(W, H)
        for t in ts:
            t0 = time.time()
            img = frame(st, int(round(t * FPS)))
            out = sys.argv[3] if len(ts) == 1 else sys.argv[3].replace('%', '%05.2f' % t)
            Image.fromarray(img).save(out, quality=90)
            print('t=%.2f  %.1f s  %s' % (t, time.time() - t0, out), flush=True)
