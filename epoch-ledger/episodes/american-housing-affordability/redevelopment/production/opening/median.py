#!/usr/bin/env python3
"""What "median" means, in the street's paper theater (film 8.83 s to the cut into the front yard, about 15.97 s).

Section A production, December 2026: the animatic's median boards (RD/animatic/ch0.py, median_households and
median_homes) built in the street's world. Narration c0_02.1: "...a tenth of median household income a year, put
toward 20% down on the median new home, in 2025."

- Nine households hang on threads from the flies, high over the stage: paper houses with lit windows, each with its
  year's pay hanging under it as a paper strip ruled in tenths. They slide along the rail into order of pay (LOWEST PAY
  and HIGHEST PAY hang at the two ends). Their windows go dark in pairs from both ends; the middle one is left lit on
  "median", and a card comes down over it: THE HOUSEHOLD IN THE MIDDLE, "half earn less, half earn more".
- On "income" the bottom tenth of its strip lights gold and a dark card comes down under it: 10% OF INCOME / saved
  each year. On "a year" that tenth tears off along the perforation and drops into a clip on the card's top edge, and
  the card rides down with the camera ("put toward") to the stage floor, where it settles at the left. There five new
  homes for sale stand up where they happen to be: unlit, each under the same PRICE tag with its price hanging under
  the tag as a paper strip ruled in fifths (longer strip, higher price), the households' language. They slide into
  order of price; the middle one's bottom fifth lights teal, and on "down" that fifth is cut free and a card comes down
  under it: 20% OF THE PRICE / the down payment. The two cards stay apart: a year's tenth of income is not the
  fifth of the price (r2, Dec 20; r1 laid the tenth on the fifth, which read as if one year paid the down payment).
  On "median new home" the other homes go dark and a card names it.
- On "home" the camera pushes in to it; a branch passes the lens and the street (street.py) takes over in that
  house's front yard, where the clock reads 9.5 on "2025".

Households (lit windows, pay strips under them, hung in the air) and new homes for sale (dark glass, standing on the
ground, price tags and price strips hung above them) are built so they cannot be confused. The median household is a house, never a couple.

    median.py still T[,T...] OUT_%.jpg [W H]
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import common                                                    # noqa: E402
from theater import Theater, poly, grad, radial                  # noqa: E402
from dio import Tree, Rng, tree_on                               # noqa: E402  (frames/, read only)
import closed_trees                                              # noqa: E402,F401  (no holes at the forks)

FPS = common.FPS
TM = common.timing()


def W_(line, n):
    return common.word(line, n, TM)


# ---- the words this passage is cut to (c0_02.1) ---------------------------------------------------------------------
L = 'c0_02.1'
T_IN = 265 / FPS                     # 8.833: the cut from the lamp
T_TENTH = W_(L, 7)                   # 9.95 "tenth"
T_MEDIAN = W_(L, 9)                  # 10.39 "median"
T_HOUSEHOLD = W_(L, 10)              # 10.59 "household"
T_INCOME = W_(L, 11)                 # 11.33 "income"
T_YEAR = W_(L, 13)                   # 12.09 "year,"
T_PUT = W_(L, 14)                    # 12.45 "put"
T_TOWARD = W_(L, 15)                 # 13.01 "toward"
T_20 = W_(L, 16)                     # 13.31 "20%"
T_DOWN = W_(L, 17)                   # 14.15 "down"
T_MEDIAN2 = W_(L, 20)                # 15.09 "median"
T_NEW = W_(L, 21)                    # 15.41 "new"
T_HOME = W_(L, 22)                   # 15.73 "home,"
T_IN2 = W_(L, 23)                    # 16.15 "in"
T_2025 = W_(L, 24)                   # 16.71 "2025."
F_CUT = 479                          # first frame of the front yard (street.py)
T_CUT = F_CUT / FPS                  # 15.967

T_SORT0, T_SORT1 = T_IN + 0.02, 9.72  # the households slide into order of pay
T_ENDS = 9.46                        # LOWEST PAY and HIGHEST PAY come down
OFF = [9.80, 10.00, 10.20, T_MEDIAN]  # windows go dark in pairs from both ends; the last pair on "median"
T_CARD = T_MEDIAN + 0.02             # THE HOUSEHOLD IN THE MIDDLE comes down
T_TEAR0, T_TEAR1 = T_YEAR - 0.06, T_YEAR + 0.13      # the tenth peels and comes free
T_CR0, T_CR1 = 12.36, 13.42          # the crane down to the stage floor
T_HS0, T_HS1 = 13.32, 13.92          # the new homes slide into order of price
T_ENDS_H = 13.74                     # r1: LOWER PRICE and HIGHER PRICE came down (r2: not drawn; the order reads)
T_LAND = 13.98                       # r1: the tenth landed on the bottom fifth (r2: it stays on its own card)
T_PUSH0, T_PUSH1 = 15.40, T_CUT + 0.10                  # push in to the median new home
# r2 (Dec 20): the two shares are named where they are cut, and kept apart
T_GLOW10 = T_INCOME                  # "income": the middle household's bottom tenth lights gold
T_CARD10 = T_INCOME + 0.10           # and its card comes down under it: 10% OF INCOME / saved each year
T_CLIP = T_TEAR1 + 0.17              # the torn tenth drops into the clip on top of that card
T_LOW0, T_LOW1 = T_CLIP + 0.05, 13.80                   # the card is lowered on its threads with the crane, to the floor
T_GLOW20 = 13.95                     # the bottom fifth of the median home's price strip lights teal

# ---- the set ------------------------------------------------------------------------------------------------------
ZF = 10.0                            # the rail the households hang from
YB = 9.0                             # the households' sills
PITCH = 1.72
HWH = 0.70                           # half width of a household's house
PAY = [0.40, 0.55, 0.69, 0.84, 1.00, 1.17, 1.36, 1.58, 1.85]   # illustrative, relative to the middle one; no figure is shown
STRIP_M = 2.10                       # metres of strip for the middle household's year of pay
STRIP_W = 0.56
START = [5, 8, 1, 6, 0, 3, 7, 2, 4]  # where each household (by rank of pay) hangs before the sort
ZR = 13.0                            # the floor line of the new homes
CARD10_FLOOR = (-5.72, 2.62, ZR + 1.30)
CARD10_H = 1.30
CARD20_LINES = [('20% OF THE PRICE', 'Inter-SemiBold.otf', 0.29, 0.43, 0.05, 1.0), ('the down payment', 'CrimsonPro-Italic.ttf', 0.32, 0.86, 0.01, 0.92)]
CARD20_H = 1.04                  # where the 10% card hangs on the floor, left of the median home
GOLD10 = np.array((1.0, 0.70, 0.34), np.float32)       # the income share's lamp; the price share's is the year's teal
HPITCH = 3.0
PRICE = [0.55, 0.76, 1.00, 1.32, 1.80]                         # illustrative, relative to the middle one; no figure is shown
HS = 0.85                            # the new homes' size (smaller than the yard's house, so their prices have room above)
HSTART = [2, 4, 0, 3, 1]             # where each new home (by rank of price) stands before the sort
T_POP = [12.95 + 0.08 * HSTART[j] for j in range(5)]           # they stand up where they are, left to right
TAG_W, TAG_H = 1.50, 0.70            # every price tag is the same: the price is the strip hanging under it
TAG_Y = 4.646                        # the tags' centres (y = 245 px at 1080p)
PSTRIP_M = 1.27                      # metres of strip for the middle home's price (the longest ends 25 px above the roofs)
PSTRIP_W = 0.62
LAB_Y = 5.28                         # LOWER PRICE, HIGHER PRICE and MEDIAN NEW HOME hang here (y = 155 px)

# households: wall, roof, door, roof style (0 side gable, 1 front gable), windows (1 or 2), chimney side
HOUSE = [((164, 120, 92), (52, 34, 30), (60, 40, 34), 1, 1, 0), ((128, 140, 118), (30, 38, 32), (88, 50, 36), 0, 2, 1),
         ((176, 160, 128), (58, 44, 36), (44, 62, 70), 1, 1, -1), ((120, 128, 146), (32, 32, 44), (120, 60, 40), 0, 2, 0),
         ((198, 168, 104), (62, 40, 28), (96, 40, 30), 1, 2, 1), ((150, 112, 112), (44, 30, 32), (50, 60, 52), 0, 1, -1),
         ((140, 154, 150), (28, 36, 40), (110, 70, 40), 1, 2, 0), ((172, 140, 102), (50, 36, 28), (40, 48, 60), 0, 2, 1),
         ((132, 122, 140), (34, 30, 40), (100, 52, 38), 1, 1, -1)]
# new homes: wall, roof, door; the middle one is the blue house with the red door that the street opens on
HOME = [((182, 170, 146), (40, 34, 32), (70, 60, 52)), ((150, 160, 150), (34, 40, 40), (60, 66, 70)), ((150, 176, 172), (20, 30, 40), (150, 44, 30)),
        ((176, 160, 150), (44, 36, 36), (66, 58, 60)), ((160, 168, 178), (30, 34, 44), (58, 62, 74))]

# cameras: eye, focal length (frame widths), horizon (frame heights), shift (styleframe pixels)
CAM_H = ((0.0, 8.15, ZF - 14.5), 0.80, 0.500, 0.0)            # the nine households: sills at y = 450 px, strips end above 870
CAM_R = ((0.0, 2.35, ZR - 12.3), 0.80, 0.500, 0.0)            # the new homes: floor at y = 834 px, tags and strips above
CAM_P = ((0.0, 1.45, ZR - 4.6), 0.84, 0.50, 0.0)              # pushing in to the middle one

INK = (0.035, 0.026, 0.016)
CREAM = (232, 220, 194)
TEAL = None                          # set from street's era at import


def clamp(u):
    return 0.0 if u < 0 else 1.0 if u > 1 else u


def ss(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def s5(u):
    u = clamp(u)
    return u * u * u * (u * (u * 6 - 15) + 10)


def ramp(t, a, b):
    return ss((t - a) / (b - a))


def eout(u, p=3.0):
    return 1 - (1 - clamp(u)) ** p


def ein(u, p=3.0):
    return clamp(u) ** p


def lerp(a, b, u):
    return a + (b - a) * u


def lerp_cam(a, b, u):
    return (tuple(lerp(p, q, u) for p, q in zip(a[0], b[0])), lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u))


def c255(v):
    return tuple(int(max(0, min(255, round(float(x))))) for x in v)


def bounds(pts, pad=0.0):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return skia.Rect.MakeLTRB(min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)


def drop_in(t, t0, dur=0.32, h=4.0):
    """How far above its place a hung card still is: comes down fast, overshoots on its threads, settles."""
    if t < t0:
        return h
    u = (t - t0) / dur
    if u < 1:
        return h * (1 - eout(u, 2.4))
    v = t - t0 - dur
    return -0.05 * h * math.exp(-v * 7.0) * math.sin(v * 15.0)


def swing_sim(t, t0, t1, x0, x1, k=60.0, c=5.5, gain=0.022):
    """The strip under a household that slides along the rail: a damped pendulum driven by the slide's acceleration.
    Integrated from the start of the slide every time (seek-safe). Returns the strip's angle in radians."""
    if t <= t0:
        return 0.0
    dt = 1.0 / 240.0
    T = t1 - t0
    D = x1 - x0
    th, om, s = 0.0, 0.0, t0
    while s < t - 1e-9:
        h = min(dt, t - s)
        u = (s - t0) / T
        a = D * (60 * u - 180 * u * u + 120 * u ** 3) / (T * T) if 0 <= u <= 1 else 0.0    # second derivative of s5
        acc = -k * th - c * om - gain * a
        om += acc * h
        th += om * h
        s += h
    return th


# ---- paper helpers ----------------------------------------------------------------------------------------------------
def card_path(x0, y0, x1, y1, curl=0.0, r=4.0):
    """A cut card: slightly bowed edges (it curls a little), rounded corners."""
    p = skia.Path()
    b = curl
    p.moveTo(x0 + r, y0)
    p.quadTo((x0 + x1) / 2, y0 + b * 0.6, x1 - r, y0)
    p.quadTo(x1, y0, x1, y0 + r)
    p.lineTo(x1 + b * 0.3, y1 - r)
    p.quadTo(x1, y1, x1 - r, y1)
    p.quadTo((x0 + x1) / 2, y1 - b, x0 + r, y1)
    p.quadTo(x0, y1, x0, y1 - r)
    p.lineTo(x0 - b * 0.3, y0 + r)
    p.quadTo(x0, y0, x0 + r, y0)
    p.close()
    return p


def curl_shade(c, th, path, rect, amount=0.16, side=1):
    """Light falling across a card that curls: a little brighter where it bows towards the lamp, darker at the lip."""
    c.save()
    c.clipPath(path, True)
    p = skia.Paint(AntiAlias=True)
    x0, y0, x1, y1 = rect
    cols = [skia.Color4f(1, 1, 1, amount * 0.55), skia.Color4f(1, 1, 1, 0.0), skia.Color4f(0, 0, 0, amount)]
    p.setShader(skia.GradientShader.MakeLinear(points=[(x0, y0), (x0 + (x1 - x0) * 0.25 * side, y1)], colors=[q.toColor() for q in cols], positions=[0.0, 0.45, 1.0]))
    c.drawRect(skia.Rect.MakeLTRB(x0 - 4, y0 - 4, x1 + 4, y1 + 4), p)
    c.restore()


class Median:
    """The median demonstration, drawn on the street's Theater (so it shares its paper and lens)."""

    def __init__(self, street):
        global TEAL
        import street as S
        self.S = S
        self.st = street
        self.th = street.th
        TEAL = S.TEAL
        self.FAR = [Tree(-30, 12, 1, spread=1.05, leaf=0.30, density=2.2), Tree(-19, 10.5, 2, leaf=0.28, density=2.2), Tree(-9.5, 13, 3, spread=1.1, leaf=0.30, density=2.4),
                    Tree(11.0, 12.5, 4, spread=1.05, leaf=0.30, density=2.4), Tree(21, 14, 5, leaf=0.30, density=2.2), Tree(32, 11, 6, leaf=0.28, density=2.2)]
        self.BACK_TREES = [(Tree(-11.2, 7.6, 21, spread=1.05, leaf=0.20, density=2.4), ZR + 6.5), (Tree(11.4, 7.0, 22, spread=1.0, leaf=0.20, density=2.4), ZR + 5.6)]

    # ---- camera -----------------------------------------------------------------------------------------------------
    def camera(self, t):
        if t < T_CR0:                   # held: everything that matters here moves by itself
            return CAM_H
        a = CAM_H
        if t < T_CR1:
            u = s5((t - T_CR0) / (T_CR1 - T_CR0))
            uy = ss(((t - T_CR0) / (T_CR1 - T_CR0) - 0.04) / 0.96)
            c = lerp_cam(a, CAM_R, u)
            return ((c[0][0], lerp(a[0][1], CAM_R[0][1], uy), c[0][2]), c[1], c[2], c[3])
        if t < T_PUSH0:
            return CAM_R
        u = (t - T_PUSH0) / (T_PUSH1 - T_PUSH0)
        return lerp_cam(CAM_R, CAM_P, ein(u, 2.2))

    # ---- the backdrop: sky, hills, far trees, the stage floor -------------------------------------------------------------
    def g_back(self, th, e, t):
        W, H, k, hy = th.W, th.H, th.k, th.hy
        rng = Rng(7)
        sunx = W / 2 + 0.10 * W
        edge = c255(e.edge)
        fill = self.fill(t)

        def sky(c):
            p = skia.Paint()
            p.setShader(grad([(0, min(hy - 0.62 * H, 0.0)), (0, hy + 30 * k)], list(zip((0.0, 0.40, 0.78, 1.0), e.sky))))
            c.drawRect(skia.Rect.MakeWH(W, hy + 40 * k), p)
        th.glow(sky, gain=0.55 + 0.45 * fill)

        def dawn(c):
            p = skia.Paint()
            p.setShader(radial(sunx, hy + 10 * k, 1100 * k, [(0.0, e.dawn[0]), (0.30, e.dawn[1]), (1.0, (0, 0, 0))]))
            c.drawRect(skia.Rect.MakeWH(W, hy + 40 * k), p)
        th.glow(dawn, gain=0.5 + 0.5 * fill)

        def stars(c):
            p = skia.Paint(AntiAlias=True)
            for _ in range(240):
                x, up = rng.u(0, W), rng.u(0.15, 1.0)
                v = rng.u(0.15, 0.9) * up ** 0.8
                p.setColor4f(skia.Color4f(v, v, v * 0.95, 1))
                c.drawCircle(x, hy - up * 0.62 * H, rng.u(0.7, 1.8) * k, p)
        th.glow(stars, blur=0.6 * k, gain=0.55)

        def clouds(c):
            p = th.paper(e.cloud, tile_px=520, rough=1.8 * k, seed=3)
            for (cx, cy, w, h) in [(0.18, 0.10, 0.42, 0.010), (0.74, 0.06, 0.50, 0.012), (0.46, 0.20, 0.36, 0.008), (0.93, 0.25, 0.30, 0.008), (0.05, 0.30, 0.26, 0.007)]:
                c.drawOval(skia.Rect.MakeXYWH((cx - w / 2) * W, hy - (0.55 - cy) * H, w * W, h * H * 2.2), p)
        th.sheet(clouds, blur=4 * k, light=0.50 * fill)

        def hills(c):
            pts = [(0, hy + 20 * k)]
            for i in range(0, 65):
                pts.append((i / 64 * W, hy - (30 + 22 * math.sin(i * 0.37 + 0.8) + 12 * math.sin(i * 0.93 + 1)) * k))
            pts.append((W, hy + 20 * k))
            c.drawPath(poly(pts), th.paper((20, 50, 58), tile_px=600))
        th.sheet(hills, blur=th.mb(200, 2.0 * k), light=0.85 * e.far * fill)

        def town(c):
            p = skia.Paint(AntiAlias=True)
            for _ in range(80):
                x, y = rng.u(0, W), hy - rng.u(-2, 24) * k
                v = rng.u(0.3, 1.0)
                p.setColor4f(skia.Color4f(v, v * 0.82, v * 0.5, 1))
                c.drawRect(skia.Rect.MakeXYWH(x, y, 3.0 * k, 2.2 * k), p)
        th.glow(town, blur=0.9 * k, gain=0.7)
        th.veil(e.veil, 0.20 * fill, hy - 150 * k, hy + 6 * k)

        zt = ZR + 22

        def far_trees(c):
            for T in self.FAR:
                tr, lv = tree_on(th, T, zt)
                c.drawPath(tr, th.paper((8, 20, 24)))
                c.drawPath(lv, th.paper((10, 30, 34), tile_px=300))
        th.sheet(far_trees, blur=th.mb(zt, 1.3 * k), light=0.8 * e.far * fill)
        th.veil(e.veil2, 0.12 * fill, hy - 60 * k, hy + 30 * k)

        # the stage floor: one lawn from the horizon to the lens, lit from the front, a pool of light where the homes stand
        top = max(hy, 0.0)
        if top < H:
            yy = th.yy
            depth = np.clip((yy - top) / max(1.0, H - top), 0, 1)
            px, py = th.proj(0, 0, ZR - 0.5)
            sd = th.scale(ZR)
            pool = np.exp(-(((th.xx - px) / (430 * sd / 110)) ** 2 + ((yy - py) / (90 * sd / 110)) ** 2))
            lawn_light = ((0.20 + 0.58 * (1 - depth) ** 1.7) * fill)[..., None] * e.lawn
            zn = max(-11.0, th.ez + 0.9)

            def lawn(c):
                c.drawRect(skia.Rect.MakeLTRB(0, hy - 2 * k, W, H), th.paper((34, 82, 66), tile_px=380))
                p = th.flat((0.0, 0.0, 0.0), 0.085, stroke=5.0 * k)
                for xs in np.arange(-60, 60.1, 2.2):
                    a, b = th.proj(xs, 0, zn), th.proj(xs, 0, ZR + 40)
                    c.drawLine(*a, *b, p)
            th.sheet(lawn, light=lawn_light, blur=th.mb(ZR))
            th.add(pool[..., None] * np.asarray((0.10, 0.11, 0.10), np.float32) * fill)

            def trees(c):
                for T, z in self.BACK_TREES:
                    tr, lv = tree_on(th, T, z)
                    c.drawPath(tr, th.paper((9, 13, 15)))
                    c.drawPath(lv, th.paper((9, 34, 32), tile_px=260))
            th.sheet(trees, blur=th.mb(ZR + 5, 0.8 * k), shadow=(6 * k, 8 * k, 10 * k, 0.3), light=0.7 * e.far * fill)
            th.veil(e.mist, 0.06 * fill, th.proj(0, 0, ZR + 8)[1], th.proj(0, 0, ZR - 2)[1])

    def fill(self, t):
        """The stage lights come up after the cut (the windows are already burning)."""
        return 0.30 + 0.70 * eout((t - T_IN) / 0.55, 2.0)

    # ---- the households ---------------------------------------------------------------------------------------------------
    def hh_state(self, r, t):
        """Household of rank r (0 = lowest pay): (x, z, tilt, strip angle, window light, fill light)."""
        x0, x1 = (START[r] - 4) * PITCH, (r - 4) * PITCH
        u = s5((t - T_SORT0) / (T_SORT1 - T_SORT0))
        x = lerp(x0, x1, u)
        side = 0 if x1 == x0 else (1 if x1 > x0 else -1)
        z = ZF + 0.55 * side * math.sin(math.pi * u)               # two tracks: right-movers behind, left-movers in front
        ang = swing_sim(t, T_SORT0, T_SORT1, x0, x1)
        tilt = 0.35 * ang
        k = min(r, 8 - r)
        if r == 4:
            g = 1.0 + 0.35 * ramp(t, T_MEDIAN, T_MEDIAN + 0.25)
            lit = 0.62 + 0.38 * ramp(t, T_MEDIAN, T_MEDIAN + 0.30)
        else:
            t0 = OFF[k]
            if t < t0:
                g = 1.0
            else:
                v = (t - t0) / 0.10
                g = 0.0 if v > 1.6 else (0.25 if v < 0.5 else 0.85 if v < 0.9 else 0.12)   # the lamp clicks, catches once, goes
            lit = 0.62 - 0.44 * ramp(t, t0, t0 + 0.25)
        return x, z, tilt, ang, g, lit

    def household(self, r, t):
        th = self.th
        k = th.k
        x, z, tilt, ang, g, lit = self.hh_state(r, t)
        wall, roofc, doorc, style, nwin, chim = HOUSE[r]
        s = th.scale(z)
        P = lambda u, v: th.proj(x + u, YB + v, z)
        hx, hy_ = P(0, 1.70)                                        # the point it swings about (where the threads meet)
        wh, rh = 0.92, 0.62
        walls = poly([P(-HWH, 0), P(HWH, 0), P(HWH, wh), P(-HWH, wh)])
        if style == 0:
            roof = poly([P(-HWH - 0.10, wh - 0.02), P(HWH + 0.10, wh - 0.02), P(HWH - 0.22, wh + rh), P(-HWH + 0.22, wh + rh)])
        else:
            roof = poly([P(-HWH - 0.12, wh - 0.02), P(HWH + 0.12, wh - 0.02), P(0, wh + rh + 0.06)])
        door = poly([P(-0.15 + 0.32 * (nwin == 1) * 0, 0.0), P(0.15, 0.0), P(0.15, 0.56), P(-0.15, 0.56)])
        if nwin == 1:
            door = poly([P(0.18, 0.0), P(0.46, 0.0), P(0.46, 0.56), P(0.18, 0.56)])
            wins = [(-0.36, 0.30, 0.40, 0.34)]
        else:
            wins = [(-0.50, 0.30, 0.30, 0.30), (0.20, 0.30, 0.30, 0.30)]
        if chim:
            cx_ = 0.38 * chim
            chimney = poly([P(cx_ - 0.07, wh + 0.2), P(cx_ + 0.07, wh + 0.2), P(cx_ + 0.07, wh + rh + 0.12), P(cx_ - 0.07, wh + rh + 0.12)])
        wpaths = [poly([P(a, b), P(a + w, b), P(a + w, b + h), P(a, b + h)]) for (a, b, w, h) in wins]
        deg = math.degrees(tilt)
        bx = bounds([P(-HWH - 0.3, -0.1), P(HWH + 0.3, wh + rh + 0.2)], 4)
        bx_t = skia.Rect.MakeLTRB(bx.left(), -14, bx.right(), bx.bottom())
        e = self.e
        edge = c255(e.edge)
        tops = [P(-0.42, wh + rh * 0.62), P(0.42, wh + rh * 0.62)] if style == 1 else [P(-0.42, wh + rh), P(0.42, wh + rh)]

        def house(c):
            c.save()
            c.rotate(deg, hx, hy_)
            tp = th.flat((0.50, 0.46, 0.34), 0.9, stroke=max(1.0, 1.5 * k))
            for (qx, qy) in tops:
                c.drawLine(qx, qy, qx + (qx - th.W / 2) * 0.004, -40, tp)
            if chim:
                c.drawPath(chimney, th.paper((70, 52, 46)))
            c.drawPath(walls, th.paper(wall, tile_px=300, seed=r + 3))
            sh = th.flat((0, 0, 0), 0.14, stroke=max(0.8, 0.8 * k))
            for i in range(1, 7):                                   # clapboard
                c.drawLine(*P(-HWH, wh * i / 7), *P(HWH, wh * i / 7), sh)
            c.drawPath(roof, th.paper(roofc, tile_px=260, seed=r))
            th.edge(c, roof, rgb255=edge, a=0.55)
            th.edge(c, walls, rgb255=edge, a=0.35)
            for wp in wpaths:
                c.drawPath(wp, th.paper((22, 26, 30)))
            c.drawPath(door, th.paper(doorc))
            c.restore()
        th.sheet(house, shadow=(5 * k, 9 * k, 9 * k, 0.45), light=lit * e.tint, box=bx_t, blur=th.mb(z))
        if g > 0.01:
            def panes(c):
                c.save()
                c.rotate(deg, hx, hy_)
                p = skia.Paint(AntiAlias=True)
                p.setColor4f(skia.Color4f(1.0, 0.84, 0.56, 1))
                for (a, b, w, h) in wins:
                    for i in range(2):
                        for j in range(2):
                            q0, q1 = P(a + 0.02 + i * w / 2, b + 0.02 + (j + 1) * h / 2 - 0.02), P(a + (i + 1) * w / 2 - 0.02, b + 0.02 + j * h / 2)
                            c.drawRect(skia.Rect.MakeLTRB(q0[0], q0[1], q1[0], q1[1]), p)
                c.restore()
            th.glow(panes, blur=th.mb(z, 0.6 * k), gain=2.2 * g, box=bx)
            th.glow(panes, blur=14 * k, gain=0.50 * g, box=bx)
        return x, z, ang, lit, (hx, hy_, deg)

    def strip_geom(self, r, x, z, ang):
        """The strip's four corners in the frame, from the clip down; and its length in metres."""
        th = self.th
        Ls = STRIP_M * PAY[r]
        px, py = th.proj(x, YB - 0.03, z)
        s = th.scale(z)
        ca, sa = math.cos(ang), math.sin(ang)

        def at(u, v):                                               # u across (-1..1), v down (0..1) the strip
            lx, ly = u * STRIP_W / 2 * s, v * Ls * s
            return px + lx * ca - ly * sa, py + lx * sa + ly * ca
        return at, Ls, s

    def strip(self, r, t, x, z, ang, lit, torn=0.0):
        """The year's pay, a paper strip ruled in tenths, hung from a clip. torn: the bottom tenth is gone (1)."""
        th = self.th
        k = th.k
        at, Ls, s = self.strip_geom(r, x, z, ang)
        vb = 0.9 if torn >= 1 else 1.0
        body = poly([at(-1, 0), at(1, 0), at(1, vb), at(-1, vb)])
        if torn >= 1:                                               # the torn edge is ragged
            body = poly([at(-1, 0), at(1, 0)] + [at(1 - 2 * i / 10, 0.9 + (0.006 if i % 2 else -0.004)) for i in range(11)])
        e = self.e
        mid = r == 4
        pick = ramp(t, T_MEDIAN, T_MEDIAN + 0.3) if mid else 0.0

        def draw(c):
            c.drawPath(body, th.paper((238, 228, 204) if not mid else (242, 226, 186), tile_px=240, seed=3 + r))
            th.edge(c, body, rgb255=(255, 250, 236), a=0.7)
            dash = th.flat((0.10, 0.08, 0.05), 0.55, stroke=max(1.0, 1.3 * k), cap=skia.Paint.kButt_Cap)
            dash.setPathEffect(skia.DashPathEffect.Make([3.2 * k, 3.2 * k], 0))
            for i in range(1, 10):
                if torn >= 1 and i >= 9:
                    continue
                c.drawLine(*at(-1, i / 10), *at(1, i / 10), dash)
            # the clip at the top: a little brass bulldog clip
            q = [at(-0.55, -0.02), at(0.55, -0.02), at(0.55, 0.035), at(-0.55, 0.035)]
            c.drawPath(poly(q), th.paper((150, 118, 60), tile_px=120))
        bx = bounds([at(-1.2, -0.05), at(1.2, -0.05), at(1.2, 1.02), at(-1.2, 1.02)], 3)
        th.sheet(draw, shadow=(4 * k, 7 * k, 7 * k, 0.45), light=(lit * 1.02 + 0.10 * pick) * e.tint, box=bx, blur=th.mb(z))
        q = [at(-0.55, -0.02), at(0.55, -0.02), at(0.55, 0.035), at(-0.55, 0.035)]
        th.glow(lambda c: c.drawLine(*q[0], *q[1], th.flat((1.0, 0.86, 0.55), 1, stroke=1.2 * k)), blur=0.6 * k, gain=0.6 * lit, box=bounds(q, 4))
        if mid and torn < 1 and t >= T_GLOW10:                     # r2: "income": this tenth lights gold
            g10 = ramp(t, T_GLOW10, T_GLOW10 + 0.22)
            tp = poly([at(-1, 0.9), at(1, 0.9), at(1, 1.0), at(-1, 1.0)])
            th.lamp(lambda c: c.drawPath(tp, th.flat((1, 1, 1), 1, stroke=2.4 * k)), bounds([at(-1.2, 0.88), at(1.2, 1.02)], 6), GOLD10,
                    gain=2.6 * g10, soft=12.0, softgain=0.8)
        return at, Ls

    # ---- the tenth that tears off --------------------------------------------------------------------------------------
    def card10_place(self, t):
        """The 10% card: (x, y, z, sway). It comes down under the middle household's strip on "income", takes the torn tenth
        in the clip on its top, and is lowered on its threads (the fly rail travels back and to the left) with the crane,
        to hang left of the median new home on the floor."""
        x4 = self.hh_state(4, t)[0]
        Ls = STRIP_M * PAY[4]
        top = YB - 0.03 - Ls - 0.10
        p0 = (x4, top - CARD10_H / 2, ZF - 0.35)
        if t < T_LOW0:
            sw = 0.025 * math.sin(2.6 * (t - T_CARD10)) * math.exp(-max(0.0, t - T_CARD10) * 1.2)
            if t >= T_CLIP:                                         # the tenth's weight dips it a little
                sw += 0.0
            return p0[0], p0[1] + drop_in(t, T_CARD10, 0.32, 3.4) - 0.03 * math.sin(math.pi * clamp((t - T_CLIP) / 0.25)), p0[2], sw
        u = clamp((t - T_LOW0) / (T_LOW1 - T_LOW0))
        v = s5(u)
        x = lerp(p0[0], CARD10_FLOOR[0], ss(clamp((u - 0.10) / 0.90)))
        y = lerp(p0[1], CARD10_FLOOR[1], v)
        z = lerp(p0[2], CARD10_FLOOR[2], ss(min(1.0, 1.5 * u)))     # it goes back early, so it never looms over the floor
        # it swings a little as the rail starts and stops, and settles on its threads
        sw = 0.035 * math.sin(math.pi * u) * math.sin(5.0 * u) - (0.03 * math.exp(-(t - T_LOW1) * 4.0) * math.sin((t - T_LOW1) * 11.0) if t > T_LOW1 else 0.0)
        bob = (-0.05 * math.exp(-(t - T_LOW1) * 6.0) * math.sin((t - T_LOW1) * 14.0)) if t > T_LOW1 else 0.0
        return x, y + bob, z, sw

    def clip_point(self, t):
        """The world point of the clip on top of the 10% card, where the tenth sits."""
        x, y, z, sw = self.card10_place(t)
        return x, y + CARD10_H / 2 + 0.08, z - 0.02, sw

    def tenth_world(self, t):
        """Where the torn tenth is while it drops from the strip into the card's clip: (x, y, z), spin, roll, u."""
        x, z, tilt, ang, g, lit = self.hh_state(4, t)
        Ls = STRIP_M * PAY[4]
        p0 = (x, YB - 0.03 - 0.95 * Ls, z)
        p1 = self.clip_point(t)[:3]
        u = clamp((t - T_TEAR1) / (T_CLIP - T_TEAR1))
        v = u * u
        xx = lerp(p0[0], p1[0], v) + 0.04 * math.sin(9.0 * u) * (1 - u)
        yy = lerp(p0[1], p1[1], v)
        zz = lerp(p0[2], p1[2], u)
        return (xx, yy, zz), 0.0, 0.35 * math.sin(6.0 * u + 0.4) * (1 - u), u

    def tenth_quad(self, cx, cy, cz, roll, lift=1.0):
        th = self.th
        s = th.scale(cz)
        px, py = th.proj(cx, cy, cz)
        hw_, hh_ = STRIP_W / 2 * s, STRIP_M * PAY[4] / 20 * s
        pts = []
        for (a_, b_) in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            lx, ly = a_ * hw_, b_ * hh_
            pts.append((px + lx * math.cos(roll) - ly * math.sin(roll), py + lx * math.sin(roll) + ly * math.cos(roll)))
        return pts

    def draw_tenth(self, pts, glow):
        th = self.th
        k = th.k
        e = self.e
        sp = poly(pts)

        def draw(c):
            c.drawPath(sp, th.paper((246, 230, 190), tile_px=200, seed=9))
            th.edge(c, sp, rgb255=(255, 246, 220), a=0.85)
        th.sheet(draw, shadow=(3 * k, 6 * k, 6 * k, 0.45), light=0.95 * e.tint, box=bounds(pts, 3))
        if glow > 0.01:
            th.lamp(lambda c: c.drawPath(sp, th.flat((1, 1, 1), 1, stroke=2.6 * k)), bounds(pts, 6), GOLD10, gain=2.4 * glow, soft=12.0, softgain=0.8)

    def tenth(self, t):
        """The bottom tenth of the middle household's pay: it peels along the perforation on "a year" and drops into the
        clip on the 10% card (after that the card draws it)."""
        th = self.th
        k = th.k
        if t < T_TEAR0 or t >= T_CLIP:
            return
        if t < T_TEAR1:                                             # still hanging by one corner, peeling
            x, z, tilt, ang, g, lit = self.hh_state(4, t)
            at, _, s = self.strip_geom(4, x, z, ang)
            u = ss((t - T_TEAR0) / (T_TEAR1 - T_TEAR0))
            pv = at(-1, 0.9)
            a = -0.55 * u
            pts = []
            for (cu, cv) in ((-1, 0.9), (1, 0.9), (1, 1.0), (-1, 1.0)):
                q = at(cu, cv)
                dx, dy = q[0] - pv[0], q[1] - pv[1]
                pts.append((pv[0] + dx * math.cos(a) - dy * math.sin(a), pv[1] + dx * math.sin(a) + dy * math.cos(a) + 3 * k * u))
        else:
            (cx, cy, cz), spin, roll, u = self.tenth_world(t)
            pts = self.tenth_quad(cx, cy, cz, roll)
        self.draw_tenth(pts, 1.0)

    def card10(self, t):
        """10% OF INCOME / saved each year, with the torn tenth standing in the clip on its top."""
        if t < T_CARD10:
            return
        th = self.th
        k = th.k
        x, y, z, sw = self.card10_place(t)
        ln = [('10% OF INCOME', 'Inter-SemiBold.otf', 0.37, 0.54, 0.05, 1.0), ('saved each year', 'CrimsonPro-Italic.ttf', 0.40, 1.08, 0.01, 0.92)]
        self.card(x, y, z, None, CARD10_H, ln, style='dark', lamp=GOLD10, gain=1.7, light=0.95, rot=sw)
        if t >= T_CLIP:                                             # the tenth, standing in a brass clip on the card's top edge
            cx, cy, cz, _ = self.clip_point(t)
            pts = self.tenth_quad(cx, cy, cz, sw)
            self.draw_tenth(pts, 1.0 - 0.25 * ramp(t, T_LOW1, T_LOW1 + 0.8))
            s = th.scale(cz)
            px, py = th.proj(x, y + CARD10_H / 2, z - 0.03)
            q = poly([(px - 0.13 * s, py - 0.05 * s), (px + 0.13 * s, py - 0.05 * s), (px + 0.13 * s, py + 0.06 * s), (px - 0.13 * s, py + 0.06 * s)])
            th.sheet(lambda c: c.drawPath(q, th.paper((150, 118, 60), tile_px=120)), shadow=(2 * k, 3 * k, 3 * k, 0.4), light=0.9 * self.e.tint, box=bounds([(px - 0.2 * s, py - 0.1 * s), (px + 0.2 * s, py + 0.1 * s)], 4))

    # ---- hung cards ------------------------------------------------------------------------------------------------------
    def card(self, cx, cy, z, w, h, lines, y_off=0.0, style='cream', lamp=None, light=1.0, rot=0.0, gain=1.3, threads=True, alpha=1.0):
        """A card hung on two threads. lines: (text, font, cap in metres, baseline in metres below the card's top, tracking,
        ink alpha). style 'cream': ink on paper; 'dark': lettering lit from behind in the lamp's colour."""
        th = self.th
        k = th.k
        s = th.scale(z)
        px, py = th.proj(cx, cy + y_off, z)
        if w is None:                                               # as wide as its longest line, with a margin
            wid = max(th.text(txt, 0, 0, cap * s, font=font, wght=800 if font.startswith('Big') else None, track=track)[1] for (txt, font, cap, base, track, ia) in lines)
            w = wid / s + 2.4 * max(cap for (_, _, cap, _, _, _) in lines)
        pw, ph = w * s, h * s
        if py - ph > th.H or py + ph < -60:
            return
        x0, y0, x1, y1 = px - pw / 2, py - ph / 2, px + pw / 2, py + ph / 2
        path = card_path(x0, y0, x1, y1, curl=0.012 * ph, r=4 * k)
        e = self.e
        edge = c255(e.edge)
        hang = [(px - 0.40 * pw, y0 + 2 * k), (px + 0.40 * pw, y0 + 2 * k)]
        deg = math.degrees(rot)
        paper = CREAM if style == 'cream' else (40, 36, 26)

        def text_paths():
            out = []
            for (txt, font, cap, base, track, ia) in lines:
                tp, _ = th.text(txt, px, y0 + base * s, cap * s, font=font, wght=800 if font.startswith('Big') else None, track=track)
                out.append((tp, ia))
            return out

        def draw(c):
            if alpha < 0.995:
                c.saveLayerAlpha(None, int(255 * alpha))
            if threads:
                tp = th.flat((0.50, 0.46, 0.34), 0.9, stroke=max(1.0, 1.6 * k))
                for (qx, qy) in hang:
                    c.drawLine(qx, qy, qx + (qx - th.W / 2) * 0.004, -40, tp)
            c.save()
            c.rotate(deg, px, y0)
            c.drawPath(path, th.paper(paper, tile_px=280, seed=11))
            curl_shade(c, th, path, (x0, y0, x1, y1), 0.14 if style == 'cream' else 0.10)
            th.edge(c, path, rgb255=(255, 250, 236) if style == 'cream' else edge, a=0.75 if style == 'cream' else 0.6)
            for (hx_, hy__) in hang:                                # the eyelets the threads go through
                c.drawCircle(hx_, hy__ + 5 * k, 2.6 * k, th.flat((0.22, 0.17, 0.08)))
            if style == 'cream':
                for tp, ia in text_paths():
                    c.drawPath(tp, th.flat(INK, 0.92 * ia))
            c.restore()
            if alpha < 0.995:
                c.restore()
        bx = skia.Rect.MakeLTRB(x0 - 0.15 * pw, -40, x1 + 0.15 * pw, y1 + 0.2 * ph)
        th.sheet(draw, shadow=(6 * k, 11 * k, 10 * k, 0.45 * alpha), light=light * e.tint, box=bx, blur=th.mb(z))
        if style == 'dark':
            def letters(c):
                c.save()
                c.rotate(deg, px, y0)
                for tp, ia in text_paths():
                    c.drawPath(tp, th.flat((ia, ia, ia)))
                c.restore()
            th.lamp(letters, skia.Rect.MakeLTRB(x0, y0, x1, y1), lamp if lamp is not None else e.lamp, gain=gain * alpha, soft=12.0, softgain=0.34)
        return (x0, y0, x1, y1)

    # ---- the new homes ---------------------------------------------------------------------------------------------------
    def home_x(self, j):
        return (j - 2) * HPITCH

    def hm_state(self, j, t):
        """New home of rank j (0 = lowest price): (x, depth offset, swing of its tag and strip). They slide along the
        floor into order of price on two tracks (right-movers behind, left-movers in front), like the households."""
        x0, x1 = (HSTART[j] - 2) * HPITCH, (j - 2) * HPITCH
        u = s5((t - T_HS0) / (T_HS1 - T_HS0))
        side = 0 if x1 == x0 else (1 if x1 > x0 else -1)
        dz = 0.9 * side * math.sin(math.pi * u)
        ang = swing_sim(t, T_HS0, T_HS1, x0, x1, gain=0.030) if (x1 != x0 and t < T_HS1 + 2.5) else 0.0
        return lerp(x0, x1, u), dz, ang

    def tag_place(self, j, t):
        """Where home j's price tag hangs: centre (x, y) on its own plane z."""
        x, dz, _ = self.hm_state(j, t)
        return x, TAG_Y, ZR - 0.35 + dz

    def home(self, j, t):
        th = self.th
        k = th.k
        up = eout((t - T_POP[j]) / 0.34, 2.2)
        if up <= 0.0:
            return
        over = 0.07 * math.sin(math.pi * clamp((t - T_POP[j] - 0.34) / 0.25)) * (t > T_POP[j] + 0.34)
        ang = (1 - up) * math.pi / 2 - over                         # lies flat, hinges up, overshoots a little
        x0, dz, _ = self.hm_state(j, t)
        zr = ZR + dz
        wallc, roofc, doorc = HOME[j]
        hw = 1.15 if j != 2 else 1.22
        wh, rh = 1.30, 0.86
        ca, sa = math.cos(ang), math.sin(ang)
        P = lambda u, v: th.proj(x0 + HS * u, HS * v * ca, zr + HS * v * sa)
        e = self.e
        edge = c255(e.edge)
        dimv = 1.0 - 0.55 * ramp(t, T_MEDIAN2, T_MEDIAN2 + 0.35) if j != 2 else 1.0
        spot = 0.18 * ramp(t, T_MEDIAN2, T_MEDIAN2 + 0.35) if j == 2 else 0.0
        walls = poly([P(-hw, 0), P(hw, 0), P(hw, wh), P(-hw, wh)])
        roof = poly([P(-hw - 0.14, wh - 0.03), P(hw + 0.14, wh - 0.03), P(hw - 0.30, wh + rh), P(-hw + 0.30, wh + rh)])
        gable = poly([P(-0.62, wh - 0.04), P(0.62, wh - 0.04), P(0, wh + rh * 0.78)])
        gface = poly([P(-0.52, wh - 0.04), P(0.52, wh - 0.04), P(0, wh + rh * 0.66)])
        surround = poly([P(-0.25, 0.08), P(0.25, 0.08), P(0.25, 0.86), P(-0.25, 0.86)])
        door = poly([P(-0.15, 0.08), P(0.15, 0.08), P(0.15, 0.76), P(-0.15, 0.76)])
        porch = poly([P(-0.55, 0), P(0.55, 0), P(0.55, 0.08), P(-0.55, 0.08)])
        wins = [(-0.90, 0.42, 0.40, 0.48), (0.50, 0.42, 0.40, 0.48)]
        bx = bounds([P(-hw - 0.4, -0.05), P(hw + 0.4, wh + rh + 0.1)], 6)

        def house(c):
            c.drawPath(walls, th.paper(wallc, tile_px=300, seed=j + 20))
            ln = th.flat((0, 0, 0), 0.15, stroke=max(0.8, 0.8 * k))
            for i in range(1, 10):
                c.drawLine(*P(-hw, wh * i / 10), *P(hw, wh * i / 10), ln)
            c.drawPath(roof, th.paper(roofc, tile_px=260, seed=j))
            pl = th.flat((0, 0, 0), 0.25, stroke=max(0.8, 0.9 * k))
            for i in range(1, 6):
                yv = wh - 0.03 + (rh + 0.03) * i / 6
                xl = hw + 0.14 - 0.44 * i / 6
                c.drawLine(*P(-xl, yv), *P(xl, yv), pl)
            th.edge(c, roof, rgb255=edge, a=0.55)
            c.drawPath(gable, th.paper(roofc, tile_px=260))
            c.drawPath(gface, th.paper(c255(np.asarray(wallc) * 1.06), tile_px=300))
            th.edge(c, gable, rgb255=edge, a=0.5)
            for (a, b, w, h) in wins:                               # dark glass: nobody lives here yet
                wp = poly([P(a, b), P(a + w, b), P(a + w, b + h), P(a, b + h)])
                c.drawPath(wp, th.paper((14, 20, 26)))
                fr = th.flat((0.75, 0.78, 0.74), 0.55, stroke=max(1.0, 1.1 * k))
                c.drawLine(*P(a + w / 2, b), *P(a + w / 2, b + h), fr)
                c.drawLine(*P(a, b + h / 2), *P(a + w, b + h / 2), fr)
                c.drawPath(wp, fr)
                sh_ = th.flat((0.55, 0.70, 0.72), 0.10)               # a cold sheen of the night on the glass
                c.drawPath(poly([P(a + 0.04, b + h - 0.02), P(a + 0.16, b + h - 0.02), P(a + 0.06, b + 0.04), P(a + 0.02, b + 0.04)]), sh_)
            c.drawPath(porch, th.paper((120, 140, 136)))
            c.drawPath(surround, th.paper((214, 226, 216)))
            c.drawPath(door, th.paper(doorc))
            th.edge(c, walls, rgb255=edge, a=0.35)
        th.sheet(house, shadow=(4 * k, 8 * k, 9 * k, 0.5), light=(0.50 * dimv + spot) * e.tint, box=bx, blur=th.mb(zr))

        # a contact shadow on the lawn where it stands, darker as it stands up
        def contact(c):
            p = skia.Paint(AntiAlias=True)
            p.setColor4f(skia.Color4f(0, 0, 0, 0.65 * up))
            a, b = th.proj(x0 - HS * hw - 0.2, 0, zr - 0.2), th.proj(x0 + HS * hw + 0.2, 0, zr + 0.3)
            c.drawOval(skia.Rect.MakeLTRB(a[0], min(a[1], b[1]) - 2 * k, b[0], max(a[1], b[1]) + 4 * k), p)
        th.sheet(contact, blur=6 * k, light=0.0, box=bounds([th.proj(x0 - HS * hw - 0.4, 0, zr - 0.4), th.proj(x0 + HS * hw + 0.4, 0, zr + 0.5)], 14))
        if j == 2 and t >= T_MEDIAN2:                                   # the lamp over its door comes on: this is the one
            lp = P(0, 0.95)
            gl = ramp(t, T_MEDIAN2, T_MEDIAN2 + 0.2)
            th.glow(lambda c: c.drawCircle(*lp, 0.05 * HS * th.scale(zr), th.flat((1.0, 0.9, 0.7))), blur=1.5 * k, gain=4.0 * gl, box=bounds([lp], 30 * k))
            th.glow(lambda c: c.drawCircle(*lp, 0.14 * th.scale(zr), th.flat((1.0, 0.86, 0.62))), blur=24 * k, gain=1.6 * gl, box=bounds([lp], 90 * k))

    def price_tag(self, j, t):
        """Home j's price: a luggage tag (the same for every home) with the price hanging under it as a paper strip,
        longer for a higher price and ruled in fifths, as each household's pay hangs under its house. The middle one's
        bottom fifth takes the torn tenth, and on "down" it is cut free and marked 20% DOWN."""
        th = self.th
        if t < T_POP[j] - 0.05:
            return
        cx, cy, z = self.tag_place(j, t)
        _, _, ang = self.hm_state(j, t)
        y_off = drop_in(t, T_POP[j] - 0.05, 0.40, 3.6)
        dimv = 1.0 - 0.6 * ramp(t, T_MEDIAN2, T_MEDIAN2 + 0.35) if j != 2 else 1.0
        cut = ramp(t, T_DOWN - 0.04, T_DOWN + 0.20) if j == 2 else 0.0
        got = False                                                 # r2: the tenth stays on its own card
        pop_sw = 0.04 * math.sin(3.1 * (t - T_POP[j]) + j) * math.exp(-(t - T_POP[j]) * 0.9)
        top = cy + y_off - TAG_H / 2 + 0.03
        sl = self.pstrip(j, t, cx, top, z + 0.01, ang + pop_sw, 0.62 * dimv, cut, got)
        self.draw_tag(cx, cy + y_off, z, TAG_W, TAG_H, light=0.62 * dimv, rot=0.35 * ang + pop_sw, ruled=False, pcap=0.40)
        if j == 2 and t >= T_DOWN - 0.02:
            # r2: the slice's label, hung under it: what this share is
            yo = drop_in(t, T_DOWN, 0.30, 1.8)
            self.card(cx, sl[1] - 0.2 * PSTRIP_M * PRICE[2] / 2 - 0.08 - CARD20_H / 2, z - 0.05, None, CARD20_H, CARD20_LINES,
                      y_off=yo, style='dark', lamp=TEAL, gain=1.7, light=0.9)

    def pstrip(self, j, t, x, ytop, z, ang, lit, cut=0.0, got=False):
        """Home j's price, a paper strip ruled in fifths hung from a clip under its tag, swinging by ang. For the middle
        home, the bottom fifth: the tenth laid on it (got), and cut free (cut 0..1) to hang a little lower on two threads.
        Returns the centre of that fifth in the world (x, y)."""
        th = self.th
        k = th.k
        Ls = PSTRIP_M * PRICE[j]
        px, py = th.proj(x, ytop, z)
        s = th.scale(z)
        ca, sa = math.cos(ang), math.sin(ang)

        def at(u, v):                                               # u across (-1..1), v down (0..1) the strip
            lx, ly = u * PSTRIP_W / 2 * s, v * Ls * s
            return px + lx * ca - ly * sa, py + lx * sa + ly * ca
        mid = j == 2
        cutting = mid and cut > 0.0
        vb = 0.8 if cutting else 1.0
        body = poly([at(-1, 0), at(1, 0), at(1, vb), at(-1, vb)])
        dv = 0.13 / Ls * cut                                        # how far the cut fifth has dropped
        sl = poly([at(-1, 0.8 + 0.012 + dv), at(1, 0.8 + 0.012 + dv), at(1, 1.0 + dv), at(-1, 1.0 + dv)])
        e = self.e
        edge_c = (255, 250, 236)

        def draw(c):
            c.drawPath(body, th.paper((236, 226, 200), tile_px=240, seed=30 + j))
            th.edge(c, body, rgb255=edge_c, a=0.7)
            dash = th.flat((0.10, 0.08, 0.05), 0.55, stroke=max(1.0, 1.3 * k), cap=skia.Paint.kButt_Cap)
            dash.setPathEffect(skia.DashPathEffect.Make([3.2 * k, 3.2 * k], 0))
            for i in range(1, 5):
                if cutting and i == 4:
                    continue
                c.drawLine(*at(-1, i / 5), *at(1, i / 5), dash)
            q = [at(-0.55, -0.02), at(0.55, -0.02), at(0.55, 0.035), at(-0.55, 0.035)]     # a brass clip
            c.drawPath(poly(q), th.paper((150, 118, 60), tile_px=120))
            if cutting:                                             # the fifth, cut free, on two short threads
                tp = th.flat((0.50, 0.46, 0.34), 0.9, stroke=max(1.0, 1.4 * k))
                for u_ in (-0.8, 0.8):
                    c.drawLine(*at(u_, 0.8 - 0.01), *at(u_, 0.8 + 0.012 + dv), tp)
                c.drawPath(sl, th.paper((244, 222, 170), tile_px=200, seed=6))
                curl_shade(c, th, sl, bounds([at(-1, 0.8 + dv), at(1, 1.0 + dv)]), 0.12)
                th.edge(c, sl, rgb255=edge_c, a=0.85)
            if got:                                                 # the torn tenth, laid on the fifth
                g0, g1 = 0.81 + (dv if cutting else 0.0), 0.99 + (dv if cutting else 0.0)
                gp = poly([at(-0.88, g0 + 0.02), at(0.86, g0), at(0.90, g1 - 0.02), at(-0.86, g1)])
                c.drawPath(gp, th.paper((246, 230, 190), tile_px=200, seed=9))
                th.edge(c, gp, rgb255=(255, 246, 220), a=0.85)
        bx = bounds([at(-1.3, -0.05), at(1.3, -0.05), at(1.3, 1.05 + dv), at(-1.3, 1.05 + dv)], 3)
        th.sheet(draw, shadow=(4 * k, 7 * k, 7 * k, 0.45), light=lit * e.tint, box=bx, blur=th.mb(z))
        q = [at(-0.55, -0.02), at(0.55, -0.02)]
        th.glow(lambda c: c.drawLine(*q[0], *q[1], th.flat((1.0, 0.86, 0.55), 1, stroke=1.2 * k)), blur=0.6 * k, gain=0.6 * lit, box=bounds(q, 4))
        if cutting and cut > 0.01:                                  # the cut fifth is lit from behind in the year's lamp
            th.lamp(lambda c: c.drawPath(sl, th.flat((1, 1, 1), 1, stroke=2.6 * k)), bounds([at(-1, 0.8 + dv), at(1, 1.0 + dv)], 4), TEAL,
                    gain=2.4 * cut, soft=12.0, softgain=0.8)
        elif mid and t >= T_GLOW20:                                 # r2: "20% down": the fifth lights before it is cut
            fp = poly([at(-1, 0.8), at(1, 0.8), at(1, 1.0), at(-1, 1.0)])
            th.lamp(lambda c: c.drawPath(fp, th.flat((1, 1, 1), 1, stroke=2.4 * k)), bounds([at(-1.2, 0.78), at(1.2, 1.02)], 4), TEAL,
                    gain=2.4 * ramp(t, T_GLOW20, T_GLOW20 + 0.15), soft=12.0, softgain=0.8)
        if got:
            g = 1 - ramp(t, T_LAND, T_LAND + 0.6)
            if g > 0.01:
                r_ = bounds([at(-1, 0.8), at(1, 1.0)], 2)
                th.glow(lambda c: c.drawRect(r_, th.flat((1.0, 0.82, 0.48), 1, stroke=2.0 * k)), blur=8 * k, gain=0.5 * g, box=r_)
        return x, ytop - (0.9 + dv) * Ls

    def draw_slice(self, cx, cy, z, w, h, top=None, light=0.62, rot=0.0, tenth=False):
        """The cut fifth of the median new home's price strip on its own, the torn tenth laid on it, lit at its edge in
        the year's lamp (street.py hangs it under the tag in the front yard). top: the world y its two threads go up to."""
        th = self.th
        k = th.k
        s = th.scale(z)
        px, py = th.proj(cx, cy, z)
        pw, ph = w * s, h * s
        x0, y0, x1, y1 = px - pw / 2, py - ph / 2, px + pw / 2, py + ph / 2
        sl = card_path(x0, y0, x1, y1, curl=0.0, r=3 * k)
        gp = poly([(x0 + 0.06 * pw, y0 + 0.14 * ph), (x1 - 0.07 * pw, y0 + 0.08 * ph), (x1 - 0.05 * pw, y1 - 0.12 * ph), (x0 + 0.07 * pw, y1 - 0.06 * ph)])
        ty = th.proj(cx, top, z)[1] if top is not None else y0
        deg = math.degrees(rot)

        def draw(c):
            c.save()
            c.rotate(deg, px, ty)
            tp = th.flat((0.50, 0.46, 0.34), 0.9, stroke=max(1.0, 1.4 * k))
            for u_ in (-0.4, 0.4):
                c.drawLine(px + u_ * pw, ty, px + u_ * pw, y0 + 2 * k, tp)
            c.drawPath(sl, th.paper((244, 222, 170), tile_px=200, seed=6))
            curl_shade(c, th, sl, (x0, y0, x1, y1), 0.12)
            th.edge(c, sl, rgb255=(255, 250, 236), a=0.85)
            if tenth:                                               # r1 laid the torn tenth on it; r2 keeps it apart
                c.drawPath(gp, th.paper((246, 230, 190), tile_px=200, seed=9))
                th.edge(c, gp, rgb255=(255, 246, 220), a=0.85)
            c.restore()
        tint = self.e.tint if hasattr(self, 'e') else np.ones(3, np.float32)
        th.sheet(draw, shadow=(4 * k, 7 * k, 7 * k, 0.45), light=light * tint, box=bounds([(x0, ty), (x1, y1)], 14 * k), blur=th.mb(z))

        def rim(c):
            c.save()
            c.rotate(deg, px, ty)
            c.drawPath(sl, th.flat((1, 1, 1), 1, stroke=2.4 * k))
            c.restore()
        th.lamp(rim, bounds([(x0, y0), (x1, y1)], 6), TEAL, gain=1.5, soft=10.0, softgain=0.5)
        return (x0, y0, x1, y1)

    def draw_tag(self, cx, cy, z, w, h, cut=0.0, got=False, light=0.62, rot=0.0, slip_glow=0.0, threads=True, ruled=True, pcap=0.30):
        """The price tag (also used by street.py over the house in the front yard). ruled: its last fifth is marked
        (and may be cut free, cut 0..1); the new homes' tags are not ruled (their price is the strip under them)."""
        th = self.th
        k = th.k
        s = th.scale(z)
        px, py = th.proj(cx, cy, z)
        pw, ph = w * s, h * s
        x0, y0, x1, y1 = px - pw / 2, py - ph / 2, px + pw / 2, py + ph / 2
        xs = x1 - pw / 5                                            # the last fifth
        xt = xs if ruled else x1 - 0.05 * pw                        # where the printing ends
        gap = 0.07 * s * cut
        drop = 0.10 * s * cut
        e = self.e if hasattr(self, 'e') else None
        body = skia.Path()
        nb = 0.16 * ph
        body.moveTo(x0 + nb, y0)
        body.lineTo(xs, y0)
        body.lineTo(xs, y1)
        body.lineTo(x0 + nb, y1)
        body.lineTo(x0, y1 - nb)
        body.lineTo(x0, y0 + nb)
        body.close()
        sl = card_path(xs + gap, y0 + drop, x1 + gap, y1 + drop, curl=0.0, r=3 * k)
        if cut <= 0.0:
            whole = skia.Op(body, card_path(xs - 1, y0, x1, y1, r=3 * k), skia.PathOp.kUnion_PathOp)
        hole = (x0 + 0.16 * pw * 0.55, py)
        deg = math.degrees(rot)
        edge_c = (255, 250, 236)

        def draw(c):
            if threads:
                tp = th.flat((0.50, 0.46, 0.34), 0.9, stroke=max(1.0, 1.6 * k))
                # the string loop through the eyelet, and the thread up to the flies
                c.drawLine(hole[0], hole[1], hole[0] + 0.25 * pw, y0 - 0.55 * ph, tp)
                c.drawLine(hole[0] + 0.25 * pw, y0 - 0.55 * ph, (x0 + x1) / 2 - 0.1 * pw, y0 - 0.55 * ph, tp)
                c.drawLine((x0 + x1) / 2 - 0.1 * pw, y0 - 0.55 * ph, (x0 + x1) / 2 - 0.1 * pw, -40, tp)
                if cut > 0:
                    c.drawLine((xs + x1) / 2 + gap, y0 + drop, (xs + x1) / 2 + gap * 3, -40, tp)
            c.save()
            c.rotate(deg, (x0 + x1) / 2, y0)
            pp = th.paper((236, 226, 200), tile_px=240, seed=4)
            if cut <= 0.0:
                c.drawPath(whole, pp)
                curl_shade(c, th, whole, (x0, y0, x1, y1), 0.14)
                th.edge(c, whole, rgb255=edge_c, a=0.75)
            else:
                c.drawPath(body, pp)
                curl_shade(c, th, body, (x0, y0, xs, y1), 0.14)
                th.edge(c, body, rgb255=edge_c, a=0.75)
                c.drawPath(sl, th.paper((244, 222, 170), tile_px=200, seed=6))
                curl_shade(c, th, sl, (xs, y0, x1, y1), 0.12)
                th.edge(c, sl, rgb255=edge_c, a=0.85)
            # eyelet
            c.drawCircle(hole[0], hole[1], 0.10 * ph, th.flat((0.36, 0.28, 0.12)))
            c.drawCircle(hole[0], hole[1], 0.055 * ph, th.flat((0.02, 0.02, 0.02)))
            # a house and PRICE, printed
            ink = th.flat(INK, 0.85)
            hxm = x0 + 0.30 * pw
            if pw > 60 * k:
                hp = poly([(hxm - 0.07 * pw, py + 0.16 * ph), (hxm + 0.07 * pw, py + 0.16 * ph), (hxm + 0.07 * pw, py - 0.05 * ph), (hxm, py - 0.20 * ph),
                           (hxm - 0.07 * pw, py - 0.05 * ph)])
                c.drawPath(hp, ink)
                tp_, _ = th.text('PRICE', (hxm + 0.08 * pw + xt) / 2, py + pcap / 2 * ph, pcap * ph, font='BigShouldersStencil-VF.ttf', wght=800, track=0.04)
                c.drawPath(tp_, ink)
            dash = th.flat((0.10, 0.08, 0.05), 0.50, stroke=max(1.0, 1.2 * k), cap=skia.Paint.kButt_Cap)
            dash.setPathEffect(skia.DashPathEffect.Make([3.0 * k, 3.0 * k], 0))
            if cut <= 0.0 and ruled:
                c.drawLine(xs, y0 + 2, xs, y1 - 2, dash)
            if got:                                                 # the torn tenth, laid on the slice
                gx, gy = (xs + x1) / 2 + gap, (y0 + y1) / 2 + drop
                gw, gh = 0.62 * (x1 - xs) / 2, 0.20 * ph
                gp = poly([(gx - gw, gy - gh), (gx + gw, gy - gh + 1), (gx + gw, gy + gh), (gx - gw, gy + gh - 1)])
                c.drawPath(gp, th.paper((246, 230, 190), tile_px=200, seed=9))
                th.edge(c, gp, rgb255=(255, 246, 220), a=0.85)
            c.restore()
        bx = skia.Rect.MakeLTRB(x0 - 0.2 * pw, -40, x1 + 0.3 * pw + gap, y1 + drop + 0.3 * ph)
        tint = self.e.tint if e is not None else np.ones(3, np.float32)
        th.sheet(draw, shadow=(5 * k, 9 * k, 9 * k, 0.45), light=light * tint, box=bx, blur=th.mb(z))
        if cut > 0.01:                                              # the cut fifth is lit from behind in the year's lamp
            th.lamp(lambda c: c.drawPath(sl, th.flat((1, 1, 1), 1, stroke=2.4 * k)), bounds([(xs, y0), (x1 + gap, y1 + drop)], 4), TEAL, gain=1.5 * cut, soft=10.0, softgain=0.5)
        if slip_glow > 0.01:
            r_ = bounds([(xs, y0), (x1, y1)], 2)
            th.glow(lambda c: c.drawRect(r_, th.flat((1.0, 0.82, 0.48), 1, stroke=2.0 * k)), blur=8 * k, gain=0.5 * slip_glow, box=r_)
        return (x0, y0, x1, y1)

    # ---- the branch that passes the lens at the cut into the front yard -------------------------------------------------
    def frame_parts(self, t):
        pass

    # ---- one frame -------------------------------------------------------------------------------------------------------
    def render(self, t, frame=0):
        th = self.th
        S = self.S
        cam = self.camera(t)
        th.set_cam(*cam)
        dt = 0.25 / FPS
        th.set_shutter((self.camera(max(T_IN, t - dt)), self.camera(t + dt)))
        th.start(None)
        self.e = S.ERA['2025']
        e = self.e
        self.g_back(th, e, t)
        # the new homes, on the stage floor (they are built standing flat until the crane comes down)
        if t >= min(T_POP) - 0.05:
            order = sorted(range(5), key=lambda j: -self.hm_state(j, t)[1])      # the ones further back first
            for j in order:
                self.home(j, t)
            for j in order:
                self.price_tag(j, t)
            # r2: LOWER PRICE and HIGHER PRICE removed (the households taught the order; they crowded the tag)
        # the households, hung from the flies; the ones further back first
        hh = sorted(range(9), key=lambda r: -self.hh_state(r, t)[1])
        torn = 1.0 if t >= T_TEAR1 else 0.0
        if t < T_CR1 + 0.1:
            sp = ramp(t, T_MEDIAN, T_MEDIAN + 0.35)
            if sp > 0.01:                                                     # a warm follow-spot finds the household in the middle
                x4 = self.hh_state(4, t)[0]
                cx_, cy_ = th.proj(x4, YB + 0.2, ZF + 0.5)
                rr = 1.9 * th.scale(ZF + 0.5)

                def spot(c):
                    p = skia.Paint()
                    p.setShader(radial(cx_, cy_, rr, [(0.0, (1.0, 0.80, 0.50)), (0.55, (0.35, 0.24, 0.12)), (1.0, (0, 0, 0))]))
                    c.drawRect(skia.Rect.MakeXYWH(cx_ - rr, cy_ - rr, 2 * rr, 2 * rr), p)
                th.glow(spot, gain=0.22 * sp, box=skia.Rect.MakeXYWH(cx_ - rr, cy_ - rr, 2 * rr, 2 * rr))
            for r in hh:
                x, z, ang, lit, piv = self.household(r, t)
                self.strip(r, t, x, z, ang, lit, torn=torn if r == 4 else 0.0)
            # LOWEST PAY and HIGHEST PAY at the two ends
            for (r, txt) in ((0, 'LOWEST PAY'), (8, 'HIGHEST PAY')):
                if t >= T_ENDS:
                    x = (r - 4) * PITCH + (0.25 if r == 0 else -0.25)
                    yo = drop_in(t, T_ENDS + (0.06 if r == 8 else 0.0), 0.32, 3.0)
                    dim = 1.0 - 0.40 * ramp(t, T_CARD, T_CARD + 0.4)
                    self.card(x, YB + 2.39, ZF - 0.2, None, 0.56, [(txt, 'Inter-SemiBold.otf', 0.33, 0.445, 0.07, 1.0)], y_off=yo, style='dark',
                              gain=1.35 * dim, light=0.9)
            # the card over the household in the middle
            if t >= T_CARD:
                yo = drop_in(t, T_CARD, 0.26, 3.4)
                x4 = self.hh_state(4, t)[0]
                self.card(x4, YB + 2.35, ZF - 0.35, None, 1.16, [('THE HOUSEHOLD IN THE MIDDLE', 'Inter-SemiBold.otf', 0.36, 0.52, 0.06, 1.0),
                                                                 ('half earn less, half earn more', 'CrimsonPro-Italic.ttf', 0.37, 0.97, 0.01, 0.88)],
                          y_off=yo, style='cream', light=1.05)
        self.card10(t)
        self.tenth(t)
        if t >= T_MEDIAN2:                                                    # the median new home is named
            yo = drop_in(t, T_MEDIAN2 + 0.02, 0.28, 3.0)
            self.card(0.0, LAB_Y, ZR - 0.6, None, 0.60, [('MEDIAN NEW HOME', 'Inter-SemiBold.otf', 0.30, 0.45, 0.07, 1.0)], y_off=yo, style='cream', light=1.05)
        self.S.wipe(th, t)
        return th.develop(bloom=0.70, thresh=0.78, grain=0.014, exposure=1.55, frame=frame)


class Scene:
    """The module contract: Scene(W, H).frame(f) for the frames this passage owns (265 to F_CUT - 1)."""

    def __init__(self, W=1920, H=1080):
        import street as S
        self.st = S.Street(W, H)

    def frame(self, f):
        import street as S
        return S.frame(self.st, f)


EVENTS = []                                                       # filled in below from the timings above


def _events():
    ev = [(T_IN, 'cut in: nine lit houses hanging on threads; stage lights come up'),
          (T_SORT0, 'the households slide along the rail into order of pay (paper on threads, a soft rattle of the rail)'),
          (T_SORT1, 'they settle; the pay strips swing and still'),
          (T_ENDS, 'LOWEST PAY and HIGHEST PAY cards come down on threads')]
    for i, t0 in enumerate(OFF):
        ev.append((t0, 'two windows click off, one at each end (pair %d of 4)' % (i + 1)))
    ev += [(T_MEDIAN + 0.02, 'the middle window brightens: the household in the middle'),
           (T_CARD, 'card THE HOUSEHOLD IN THE MIDDLE comes down and bounces on its threads'),
           (T_GLOW10, 'the bottom tenth of its pay strip lights gold'),
           (T_CARD10, 'card 10% OF INCOME / saved each year comes down under it and bounces on its threads'),
           (T_TEAR0, 'the bottom tenth of its pay strip tears along the perforation (paper tear)'),
           (T_TEAR1, 'the torn tenth comes free and drops'),
           (T_CLIP, 'the tenth drops into the brass clip on top of the 10% card (small paper tap)'),
           (T_LOW0, 'the 10% card is lowered on its threads with the crane (pulley, threads running)'),
           (T_LOW1, 'the 10% card settles left of the median new home'),
           (T_CR0, 'the camera cranes down with it'),
           (min(T_POP), 'five new homes stand up from the stage floor, left to right (paper flats hinging up, light knocks); '
                        'their PRICE tags drop in on threads, each with its price strip hanging under it'),
           (T_HS0, 'the new homes slide along the floor into order of price, crossing (paper sliding; tags and strips swing)'),
           (T_HS1, 'they settle in order, shortest price strip at the left, longest at the right'),
           (T_GLOW20, 'the bottom fifth of the median home price strip lights teal'),
           (T_DOWN - 0.04, 'that fifth is cut free (snip) and drops a little on two threads'),
           (T_DOWN, 'card 20% OF THE PRICE / the down payment comes down under it'),
           (T_MEDIAN2, 'the other homes go dark; the porch lamp of the middle one comes on'),
           (T_MEDIAN2 + 0.02, 'card MEDIAN NEW HOME comes down'),
           (T_PUSH0, 'the camera pushes in to the median new home'),
           (T_CUT - 0.25, 'a branch passes the lens (leaves brushing, 0.5 s); the front yard of the street comes in behind it')]
    return ev


EVENTS = _events()


if __name__ == '__main__':
    from PIL import Image
    import time
    import street as S
    if sys.argv[1] == 'still':
        ts = [float(v) for v in sys.argv[2].split(',')]
        W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1920, 1080)
        st = S.Street(W, H)
        for t in ts:
            t0 = time.time()
            img = S.frame(st, int(round(t * FPS)))
            out = sys.argv[3] if len(ts) == 1 else sys.argv[3].replace('%', '%05.2f' % t)
            Image.fromarray(img).save(out, quality=90)
            print('t=%.2f  %.1f s  %s' % (t, time.time() - t0, out), flush=True)
