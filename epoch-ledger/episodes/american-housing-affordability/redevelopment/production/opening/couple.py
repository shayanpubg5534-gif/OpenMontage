#!/usr/bin/env python3
"""The two-paycheck couple at their own house (film 54.60 to 60.40 s, frames 1638 to 1811), its own shot after the
street. "And for one kind of household, that door has hardly moved in nearly 40 years."

The house next door from the street (the same cream clapboard, dark roof, blue-green door, two front windows with
shutters), seen close and low, as if from the foot of its walk. Dusk, 2025 teal; the porch lamp is on, both windows
are dark. The mailbox on the lawn at the right carries a name board: TWO EARNERS.

    54.6   cut in. She walks in from the left along the sidewalk (in frame about 54.85), a pay envelope in her hand;
           he walks in from the right a beat behind her, envelope in hand.
    55.70  she stops at the foot of the walk ("one kind"): the left window comes on; she lifts her envelope and
           glances up at it.
    56.47  he stops ("household,"): the right window comes on. Two lamps in one house.
    56.55  they turn to each other: eyes meet, both smile, each lifts the envelope a little. Cut in on the turn to the
           couple and their door (r2; the mailbox stays in the wide shot), then a slow push lands by 58.75.
    57.15  "door": both look up at their door. A slim dark 1987 door frame slides out beside the door, and the
           door gets a teal outline; the frames almost touch. Two paper tabs unfold on threads over the door, one
           above the other: DOOR IN 1987 (cream, 57.30, threaded to the old frame) and DOOR IN 2025 (teal, 57.60,
           threaded to the door itself).
    59.0   "in nearly 40 years": they look back at each other; she leans in, he nods (59.33). Ends at 60.4.

No numbers on screen.

    couple.py still T[,T...] OUT_%.jpg [W H]
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for _p in (os.path.join(PROD, 'street'), HERE, PROD):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import common                                                                    # noqa: E402
import people as P                                                               # noqa: E402
from people import Theater, poly, grad, radial, ss, ramp, eout, ein, lerp, clamp, bump, wob, bounds, blink_at, brad   # noqa: E402
from dio import Tree, Rng, tree_on                                               # noqa: E402  (frames/, read only)
import closed_trees                                                              # noqa: E402,F401  (no holes at the forks)
import rd                                                                        # noqa: E402
import duo as D2                                                                 # noqa: E402  (the couple as people: street/duo.py)

FPS = common.FPS
F0, F1 = 1638, 1811
T0, T1 = F0 / FPS, (F1 + 1) / FPS
_TM = common.timing()


def W_(line, n):
    return common.word(line, n, _TM)


T_ONE = W_('c0_07.1', 2)            # 55.47 "one"
T_HOUSEHOLD_END = 56.48
T_THAT = W_('c0_07.1', 6)           # 56.98
T_DOOR = W_('c0_07.1', 7)           # 57.15
T_HARDLY = W_('c0_07.1', 9)         # 57.69
T_IN = W_('c0_07.1', 11)            # 58.62
T_NEARLY = W_('c0_07.1', 12)        # 59.02

TEAL = np.array(rd.LAMP_2025_LIN, np.float32)
WHITE87 = np.array((1.0, 0.93, 0.80), np.float32)
WARM = np.array((1.0, 0.80, 0.52), np.float32)

# the 2025 grade of the street (street.py ERA['2025'])
SKY = [(0.003, 0.012, 0.034), (0.008, 0.042, 0.085), (0.030, 0.165, 0.205), (0.11, 0.42, 0.40)]
DAWN = [(0.34, 0.74, 0.60), (0.08, 0.24, 0.22)]
VEIL = np.array((0.05, 0.20, 0.19), np.float32)
EDGE = (170, 236, 226)

# ---- the set (metres) ------------------------------------------------------------------------------------------------
ZH = 6.0                     # the front wall of the house
ZP = 2.70                    # the sidewalk the two walk along and stand on
ZPORCH = ZH - 0.85           # porch posts and the gable over the door
Z87 = ZH - 0.22              # the door frame of 1987, a hand's breadth in front of the door
ZMB = ZP + 1.00              # the mailbox on the lawn, just behind the sidewalk, right of the right window
X_MB = 2.775                 # r2: 2.95 put the board's last letter on the frame edge; now it sits whole in CAM0
X_W, X_M = -0.75, 1.15       # where she and he stop
WIN_X = 2.92

CAM0 = ((0.55, 0.28, -1.14), 0.80, 0.692, 0.0)        # wide and low: the house, the sidewalk, the mailbox
CAM1 = ((0.20, 0.65, 0.18), 0.92, 0.843, 0.0)         # the two from the knees up, their door and its two tabs between them
T_PUSH0, T_PUSH1 = 56.55, 58.75                        # leans in as they turn to each other, lands as the tabs settle


# r2 (Dec 20): a cut in on their turn, then the last fifth of the push. r1 pushed all the way from CAM0, and the push carried
# the TWO EARNERS board out across the frame edge (cut in half at 57.0). No place on the house stays clear of the couple,
# the door and its tabs in CAM1, so the board is read whole in the wide shot ("for one kind of household") and the cut
# lands past it: at U_CUT of the old push the whole mailbox is already outside the frame.
U_CUT = 0.88


def camera(t):
    if t < T_PUSH0:
        return CAM0, 'still'
    if t >= T_PUSH1:
        return CAM1, 'still1'
    u = (t - T_PUSH0) / (T_PUSH1 - T_PUSH0)
    u = U_CUT + (1 - U_CUT) * (0.5 * u * u * (3 - 2 * u) + 0.5 * (1 - (1 - u) ** 2))
    a, b = CAM0, CAM1
    return (tuple(lerp(p, q, u) for p, q in zip(a[0], b[0])), lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u)), None


# ---- the house: shared with the dollhouse (ch1/dollhouse.py) -----------------------------------------------------------------
WALL = (186, 170, 140)
GABLE = (198, 182, 152)
ROOF = (44, 32, 28)
DOOR = (40, 78, 92)
TRIM = (222, 214, 196)


class House:
    """The couple's house, drawn as layered paper flats: the wall and roof, the porch (posts and gable in front), the
    windows (glass, curtains, and their light), the door and its trim."""

    def __init__(self, X=0.0, ZH=ZH):
        self.X, self.ZH = X, ZH

    def H(self, th, x, y, z=None):
        return th.proj(self.X + x, y, self.ZH if z is None else z)

    def cut_path(self, th, cut, lift_px=0.0):
        x0, x1, y0, y1 = cut
        a, b = self.H(th, x0, y1), self.H(th, x1, y0)
        p = skia.Path()
        p.addRect(skia.Rect.MakeLTRB(a[0], a[1] - lift_px, b[0], b[1] - lift_px))
        return p

    def back(self, th, light, cut=None, porch=True, panel=False, lift_px=0.0):
        """Roof, chimney, wall, windows (dark), door, trim. cut: (x0, x1, y0, y1) in metres on the front, a panel cut
        out of the wall (the dollhouse). panel=True draws only that panel, raised by lift_px (it flies out)."""
        k = th.k
        Hs = lambda x, y: self.H(th, x, y)
        s = th.scale(self.ZH)
        hw = 4.3
        edge = EDGE
        wall = poly([Hs(-hw, 0), Hs(hw, 0), Hs(hw, 2.9), Hs(-hw, 2.9)])
        roof = poly([Hs(-hw - 0.4, 2.82), Hs(hw + 0.4, 2.82), Hs(hw - 0.35, 4.75), Hs(-hw + 0.35, 4.75)])
        chimney = poly([Hs(-3.2, 4.3), Hs(-2.55, 4.3), Hs(-2.55, 5.45), Hs(-3.2, 5.45)])

        def body(c):
            c.drawPath(chimney, th.paper((72, 54, 48)))
            c.drawPath(roof, th.paper(ROOF, tile_px=300))
            pl = th.flat((0, 0, 0), 0.28, stroke=1.2 * k)
            for i in range(1, 12):
                y = 2.82 + (4.75 - 2.82) * i / 12
                xl = hw + 0.4 - 0.75 * i / 12
                c.drawLine(*Hs(-xl, y), *Hs(xl, y), pl)
            th.edge(c, roof, rgb255=edge, a=0.5)
            c.drawPath(wall, th.paper(WALL, tile_px=340))
            cl = th.flat((0, 0, 0), 0.20, stroke=1.1 * k)
            hl = th.flat((1, 0.97, 0.9), 0.10, stroke=1.0 * k)
            for i in range(1, 16):                                         # clapboards: a shadow line and a lit lip
                y = 2.9 * i / 16
                c.drawLine(*Hs(-hw, y), *Hs(hw, y), cl)
                a_, b_ = Hs(-hw, y - 0.012), Hs(hw, y - 0.012)
                c.drawLine(*a_, *b_, hl)
            th.edge(c, wall, rgb255=edge, a=0.35)
            for sx in (-1, 1):
                wx = sx * WIN_X
                # trim, sill, the dark glass
                c.drawPath(poly([Hs(wx - 0.74, 0.92), Hs(wx + 0.74, 0.92), Hs(wx + 0.74, 2.34), Hs(wx - 0.74, 2.34)]), th.paper(TRIM, tile_px=200))
                c.drawPath(poly([Hs(wx - 0.84, 0.86), Hs(wx + 0.84, 0.86), Hs(wx + 0.80, 0.96), Hs(wx - 0.80, 0.96)]), th.paper((236, 228, 210), tile_px=200))
                c.drawPath(poly([Hs(wx - 0.62, 1.00), Hs(wx + 0.62, 1.00), Hs(wx + 0.62, 2.24), Hs(wx - 0.62, 2.24)]), th.paper((18, 26, 32)))
                for xs_ in (-0.80 - 0.17, 0.80):                              # shutters with louvres
                    sh = poly([Hs(wx + xs_, 0.98), Hs(wx + xs_ + 0.17, 0.98), Hs(wx + xs_ + 0.17, 2.28), Hs(wx + xs_, 2.28)])
                    c.drawPath(sh, th.paper((52, 74, 78)))
                    th.edge(c, sh, rgb255=edge, a=0.45)
                    lv = th.flat((0, 0, 0), 0.30, stroke=1.0 * k)
                    for j in range(1, 12):
                        y = 0.98 + 1.30 * j / 12
                        c.drawLine(*Hs(wx + xs_ + 0.02, y), *Hs(wx + xs_ + 0.15, y), lv)
            # door trim, door with panels, fanlight
            c.drawPath(poly([Hs(-0.92, 0.26), Hs(0.92, 0.26), Hs(0.92, 2.62), Hs(-0.92, 2.62)]), th.paper(TRIM, tile_px=220))
            c.drawPath(poly([Hs(-0.98, 2.58), Hs(0.98, 2.58), Hs(0.98, 2.70), Hs(-0.98, 2.70)]), th.paper((236, 228, 212), tile_px=220))
            dp = poly([Hs(-0.47, 0.26), Hs(0.47, 0.26), Hs(0.47, 2.30), Hs(-0.47, 2.30)])
            c.drawPath(dp, th.paper(DOOR, tile_px=260))
            th.edge(c, dp, rgb255=edge, a=0.5)
            pp = th.flat((0, 0, 0), 0.34, stroke=1.4 * k)
            hp = th.flat((0.8, 0.95, 0.95), 0.18, stroke=1.2 * k)
            for (xa, ya, xb, yb) in [(-0.36, 1.45, -0.06, 2.16), (0.06, 1.45, 0.36, 2.16), (-0.36, 0.42, -0.06, 1.30), (0.06, 0.42, 0.36, 1.30)]:
                a_, b_ = Hs(xa, yb), Hs(xb, ya)
                c.drawRect(skia.Rect.MakeLTRB(a_[0], a_[1], b_[0], b_[1]), pp)
                c.drawLine(a_[0] + 1.2 * k, b_[1] - 1.2 * k, b_[0] - 1.2 * k, b_[1] - 1.2 * k, hp)
            kn = Hs(0.34, 1.12)
            kp = skia.Paint(AntiAlias=True)
            kp.setShader(skia.GradientShader.MakeRadial(center=(kn[0] - 0.01 * s, kn[1] - 0.01 * s), radius=0.05 * s,
                                                        colors=[skia.Color(255, 236, 180), skia.Color(*P.BRASS), skia.Color(110, 76, 26)], positions=[0, 0.5, 1]))
            c.drawCircle(kn[0], kn[1], 0.035 * s, kp)
            fan = skia.Path()
            cx, cy = Hs(0, 2.30)
            fan.moveTo(cx - 0.47 * s, cy)
            fan.arcTo(skia.Rect.MakeLTRB(cx - 0.47 * s, cy - 0.26 * s, cx + 0.47 * s, cy + 0.26 * s), 180, 180, False)
            fan.close()
            c.drawPath(fan, th.paper((24, 30, 34)))
            # step under the door
            c.drawPath(poly([Hs(-1.15, 0.0), Hs(1.15, 0.0), Hs(1.15, 0.26), Hs(-1.15, 0.26)]), th.paper((150, 160, 152)))
        bx = bounds([Hs(-hw - 0.6, -0.1), Hs(hw + 0.6, 5.6)])
        draw = body
        if cut is not None:
            hole = self.cut_path(th, cut)

            def draw(c):
                c.save()
                if panel:
                    c.translate(0, -lift_px)
                    c.clipPath(hole, skia.ClipOp.kIntersect, True)
                else:
                    c.clipPath(hole, skia.ClipOp.kDifference, True)
                body(c)
                c.restore()
            if panel:
                hb = hole.getBounds()
                bx = skia.Rect.MakeLTRB(hb.left() - 30 * k, hb.top() - lift_px - 30 * k, hb.right() + 30 * k, hb.bottom() - lift_px + 40 * k)
        th.sheet(draw, shadow=(0, 10 * k, 14 * k, 0.5), light=light, box=bx)
        if porch:
            self.porch(th, light, lift_px if panel else 0.0)

    def porch(self, th, light, lift_px=0.0):
        """Two posts and the gable over the door, standing in front of the wall (raised by lift_px as it flies out)."""
        k = th.k
        z = ZPORCH if self.ZH == ZH else self.ZH - 0.85
        Hp = lambda x, y: (lambda q: (q[0], q[1] - lift_px))(th.proj(self.X + x, y, z))
        gable = poly([Hp(-2.10, 2.78), Hp(2.10, 2.78), Hp(0, 4.30)])
        face = poly([Hp(-1.80, 2.80), Hp(1.80, 2.80), Hp(0, 4.08)])
        beam = poly([Hp(-1.95, 2.62), Hp(1.95, 2.62), Hp(1.95, 2.84), Hp(-1.95, 2.84)])

        def draw(c):
            for sx in (-1, 1):
                post = poly([Hp(sx * 1.66 - 0.08, 0.0), Hp(sx * 1.66 + 0.08, 0.0), Hp(sx * 1.66 + 0.08, 2.66), Hp(sx * 1.66 - 0.08, 2.66)])
                c.drawPath(post, th.paper((214, 224, 214), tile_px=200))
                th.edge(c, post, rgb255=EDGE, a=0.6)
                cap = poly([Hp(sx * 1.66 - 0.13, 2.50), Hp(sx * 1.66 + 0.13, 2.50), Hp(sx * 1.66 + 0.13, 2.62), Hp(sx * 1.66 - 0.13, 2.62)])
                c.drawPath(cap, th.paper((228, 232, 222), tile_px=200))
            c.drawPath(beam, th.paper((214, 220, 210), tile_px=200))
            th.edge(c, beam, rgb255=EDGE, a=0.6)
            c.drawPath(gable, th.paper(ROOF, tile_px=300))
            th.edge(c, gable, rgb255=EDGE, a=0.55)
            c.drawPath(face, th.paper(GABLE, tile_px=320))
            sl = th.flat((0, 0, 0), 0.16, stroke=1.0 * k)
            for i in range(1, 7):                                        # shingles in the gable
                y = 2.80 + (4.08 - 2.80) * i / 7
                w = 1.80 * (1 - i / 7)
                c.drawLine(*Hp(-w, y), *Hp(w, y), sl)
            vent = skia.Path()
            vx, vy = Hp(0, 3.42)
            vent.addCircle(vx, vy, 0.16 * th.scale(z))
            c.drawPath(vent, th.paper((40, 46, 48)))
        bx = bounds([Hp(-2.3, -0.1), Hp(2.3, 4.4)])
        th.sheet(draw, shadow=(0, 12 * k, 16 * k, 0.55), light=light, box=bx)

    def lamp(self, th, gain=1.0):
        """The porch lamp under the gable."""
        z = ZPORCH if self.ZH == ZH else self.ZH - 0.85
        s = th.scale(z)
        lp = th.proj(self.X, 2.50, z)
        k = th.k

        def fixture(c):
            c.drawLine(lp[0], lp[1] - 0.28 * s, lp[0], lp[1] - 0.10 * s, th.flat((0.05, 0.05, 0.05), 1, stroke=max(1, 0.02 * s)))
            sh = poly([(lp[0] - 0.09 * s, lp[1] - 0.10 * s), (lp[0] + 0.09 * s, lp[1] - 0.10 * s), (lp[0] + 0.12 * s, lp[1] + 0.02 * s), (lp[0] - 0.12 * s, lp[1] + 0.02 * s)])
            c.drawPath(sh, th.paper((40, 36, 30)))
        th.sheet(fixture, light=0.8, box=bounds([lp], 0.35 * s))
        th.glow(lambda c: c.drawCircle(lp[0], lp[1] + 0.05 * s, 0.07 * s, th.flat((1.0, 0.9, 0.7))), blur=1.5 * k, gain=5.0 * gain, box=bounds([lp], 0.3 * s))
        th.glow(lambda c: c.drawCircle(lp[0], lp[1] + 0.05 * s, 0.22 * s, th.flat((1.0, 0.86, 0.62))), blur=30 * k, gain=2.6 * gain, box=bounds([lp], 0.6 * s))

    def windows(self, th, w1, w2, t, figures=True):
        """The windows' light: glass that glows, curtains drawn back, a lamp shade inside, light on the wall around."""
        k = th.k
        Hs = lambda x, y: self.H(th, x, y)
        s = th.scale(self.ZH)
        for sx, g in ((-1, w1), (1, w2)):
            if g <= 0.003:
                continue
            wx = sx * WIN_X

            def glass(c, wx=wx):
                p = skia.Paint(AntiAlias=True)
                a_, b_ = Hs(wx - 0.62, 2.24), Hs(wx + 0.62, 1.00)
                p.setShader(grad([(0, a_[1]), (0, b_[1])], [(0.0, (1.0, 0.86, 0.60)), (0.6, (1.0, 0.80, 0.50)), (1.0, (0.85, 0.58, 0.30))]))
                c.drawRect(skia.Rect.MakeLTRB(a_[0], a_[1], b_[0], b_[1]), p)
            bx = bounds([Hs(wx - 0.75, 0.9), Hs(wx + 0.75, 2.35)])
            th.glow(glass, gain=1.25 * g, box=bx)

            def inside(c, wx=wx):                                      # curtains and a lamp shade, cut from dark paper
                for side in (-1, 1):
                    cu = poly([Hs(wx + side * 0.62, 2.24), Hs(wx + side * 0.30, 2.24), Hs(wx + side * 0.42, 1.55), Hs(wx + side * 0.50, 1.00), Hs(wx + side * 0.62, 1.00)])
                    c.drawPath(cu, th.paper((150, 70, 52) if sx < 0 else (120, 96, 52)))
                shade = poly([Hs(wx - 0.14 + 0.18 * sx, 1.36), Hs(wx + 0.14 + 0.18 * sx, 1.36), Hs(wx + 0.09 + 0.18 * sx, 1.56), Hs(wx - 0.09 + 0.18 * sx, 1.56)])
                c.drawPath(shade, th.paper((70, 46, 30)))
                c.drawPath(poly([Hs(wx + 0.17 * sx - 0.015, 1.0), Hs(wx + 0.17 * sx + 0.015, 1.0), Hs(wx + 0.17 * sx + 0.015, 1.36), Hs(wx + 0.17 * sx - 0.015, 1.36)]), th.paper((50, 34, 24)))
                # mullions and the frame on top of the light
                mp = th.flat((0.84, 0.82, 0.76), 1.0, stroke=max(1.5, 0.05 * s))
                c.drawLine(*Hs(wx, 1.0), *Hs(wx, 2.24), mp)
                c.drawLine(*Hs(wx - 0.62, 1.62), *Hs(wx + 0.62, 1.62), mp)
            th.sheet(inside, light=0.55 * g + 0.15, box=bx)
            # light on the wall and the shrubs around the window, and out onto the lawn

            def spill(c, wx=wx):
                p = skia.Paint(AntiAlias=True)
                cx, cy = Hs(wx, 1.62)
                p.setShader(radial(cx, cy, 2.2 * s, [(0.0, (1.0, 0.78, 0.48)), (0.35, (0.55, 0.38, 0.20)), (1.0, (0.0, 0.0, 0.0))]))
                c.drawRect(skia.Rect.MakeLTRB(cx - 2.3 * s, cy - 2.3 * s, cx + 2.3 * s, cy + 2.3 * s), p)
            th.glow(spill, gain=0.30 * g, box=bounds([Hs(wx - 2.4, -0.7), Hs(wx + 2.4, 3.9)]))
            zb = max(self.ZH - 4.5, th.ez + 0.9)
            lawn = th.quad([(self.X + wx - 0.70, 0, self.ZH - 0.4), (self.X + wx + 0.70, 0, self.ZH - 0.4), (self.X + wx * 1.25 + 1.3, 0, zb), (self.X + wx * 1.25 - 1.3, 0, zb)])
            th.glow(lambda c: c.drawPath(lawn, th.flat((1, 0.80, 0.50))), blur=14 * k, gain=0.13 * g)

    def door_outline(self, th, g):
        """The door of 2025 outlined in its own colour."""
        if g <= 0.003:
            return
        k = th.k
        Hs = lambda x, y: self.H(th, x, y)
        dp = poly([Hs(-0.505, 0.26), Hs(-0.505, 2.335), Hs(0.505, 2.335), Hs(0.505, 0.26)], close=False)
        th.lamp(lambda c: c.drawPath(dp, th.flat((1, 1, 1), 1, stroke=3.4 * k)), bounds([Hs(-0.7, 0.1), Hs(0.7, 2.5)]), TEAL, gain=1.7 * g, soft=12.0, softgain=0.5)

    def shrubs(self, th, light):
        k = th.k
        z = self.ZH - 0.40
        s = th.scale(z)

        def draw(c):
            r2 = Rng(32)
            p = th.paper((14, 48, 40), tile_px=220, rough=1.0 * k, seed=4)
            for sx in (-1, 1):
                for xb in np.arange(1.95, 4.3, 0.36):
                    cx, cy = th.proj(self.X + sx * xb, 0.34 + 0.26 * r2.u(), z)
                    c.drawCircle(cx, cy, (0.36 + 0.16 * r2.u()) * s, p)
        th.sheet(draw, shadow=(0, 6 * k, 9 * k, 0.45), light=light, box=bounds([th.proj(self.X - 4.8, -0.3, z), th.proj(self.X + 4.8, 1.3, z)]))


def doorframe87(th, x, z, slide, k=1.0):
    """The door of 1987: a slim free-standing paper frame the size of the door, slid out a hand's breadth in front of it
    and a hand's breadth to the side, so its lit edge runs beside the teal edge of today's door, almost touching."""
    if slide <= 0.002:
        return
    kk = th.k
    G = lambda u, v: th.proj(x + u, v, z)
    fr_o = poly([G(-0.555, 0.26), G(0.555, 0.26), G(0.555, 2.405), G(-0.555, 2.405)])
    fr_i = poly([G(-0.495, 0.26), G(0.495, 0.26), G(0.495, 2.345), G(-0.495, 2.345)])
    mid = poly([G(-0.525, 0.26), G(-0.525, 2.375), G(0.525, 2.375), G(0.525, 0.26)], close=False)
    frame = skia.Op(fr_o, fr_i, skia.PathOp.kDifference_PathOp)
    bx = bounds([G(-0.7, 0.2), G(0.7, 2.5)])

    def card(c):
        c.saveLayerAlpha(None, int(255 * clamp(slide * 1.5)))
        c.drawPath(frame, th.paper((92, 84, 70), tile_px=260))
        c.restore()
    th.sheet(card, shadow=(5 * kk, 8 * kk, 7 * kk, 0.55 * slide), light=0.95, box=bx)
    th.lamp(lambda c: c.drawPath(mid, th.flat((1, 1, 1), 1, stroke=3.4 * kk)), bx, WHITE87, gain=1.5 * ss(slide), soft=12.0, softgain=0.45)
    return G


def placard(th, cx, cy, z, w, h, text, lamp, drop, lead=None, cap=0.20, gain=1.5, sway=0.0, unf=1.0):
    """A dark tab on two threads with lit lettering; lead: a thread from the tab to what it names (screen point).
    unf: how far the tab has unfolded down from its top edge (a flap falling open; may overshoot a little)."""
    k = th.k
    s = th.scale(z)
    px, py = th.proj(cx, cy + drop, z)
    pw, ph = w * s, h * s
    if py + ph < -40 or unf <= 0.01:
        return
    tab = skia.Path()
    r = skia.Rect.MakeXYWH(px - pw / 2, py - ph / 2, pw, ph)
    tab.addRoundRect(r, 5 * k, 5 * k)
    m = skia.Matrix()
    m.setScale(1.0, unf, px, py - ph / 2)
    m.postRotate(sway, px, py - ph / 2)
    tab.transform(m)
    mp = lambda x, y: (lambda q: (q.x(), q.y()))(m.mapXY(x, y))
    hang = [mp(px - 0.40 * pw, py - ph / 2), mp(px + 0.40 * pw, py - ph / 2)]

    def card(c):
        tp = th.flat((0.50, 0.46, 0.34), 0.9, stroke=max(1.0, 1.5 * k))
        for (x, y) in hang:
            c.drawLine(x, y, x + (x - th.W / 2) * 0.01, -12, tp)
        if lead is not None:
            a = mp(px + (pw / 2 if lead[0] > px + pw / 2 else -pw / 2 if lead[0] < px - pw / 2 else 0), py + (0 if abs(lead[0] - px) > pw / 2 else ph / 2))
            c.drawLine(a[0], a[1], lead[0], lead[1], th.flat((0.75, 0.70, 0.55), 0.95, stroke=max(1.2, 2.0 * k)))
        c.drawPath(tab, th.paper((38, 34, 26)))
        th.edge(c, tab, rgb255=EDGE, a=0.6)
    bx = skia.Rect.MakeLTRB(px - pw / 2 - 8, -14, px + pw / 2 + 8, py - ph / 2 + ph * max(1.0, unf) + 8)
    if lead is not None:
        bx.join(bounds([lead], 3))
    th.sheet(card, shadow=(5 * k, 8 * k, 7 * k, 0.5), light=0.95, box=bx)

    def letters(c):
        c.save()
        c.concat(m)
        tp_, _ = th.text(text, px, py + 0.5 * cap * s, cap * s, font='Inter-SemiBold.otf', wght=None, track=0.10)
        c.drawPath(tp_, th.flat((1, 1, 1)))
        c.restore()
    if unf > 0.25:
        th.lamp(letters, skia.Rect.MakeXYWH(px - pw / 2 - 4, py - ph / 2 - 4, pw + 8, ph * max(1.0, unf) + 8), lamp, gain=gain * clamp((unf - 0.25) / 0.5), soft=10.0, softgain=0.30)


TAB87_Y, TAB25_Y = 2.43, 2.14     # tab centres (m) on their plane; DOOR IN 1987 above, DOOR IN 2025 below


def tab_fall(dt):
    """A tab released on its threads: it falls open from its top edge with a small bounce. -> (unfold, drop m)"""
    u = dt / 0.40
    if u < 1:
        unf = 1.06 * eout(u, 2.0)
    else:
        unf = 1 + 0.06 * math.cos(9 * (dt - 0.40)) * math.exp(-6 * (dt - 0.40))
    return unf, 0.10 * (1 - eout(dt / 0.45, 2.0))


def mailbox(th, x, z, label_a, light):
    """A mailbox on its post, with a name board on the post reading TWO EARNERS (stage size, so it reads)."""
    k = th.k
    M = lambda u, v: th.proj(x + u, v, z)
    s = th.scale(z)
    post = poly([M(-0.05, -0.1), M(0.05, -0.1), M(0.05, 1.02), M(-0.05, 1.02)])
    box = skia.Path()
    x0, y0 = M(-0.27, 1.30)
    box.addRoundRect(skia.Rect.MakeXYWH(x0, y0, 0.54 * s, 0.28 * s), [0.14 * s, 0.14 * s, 0.14 * s, 0.14 * s, 0, 0, 0, 0])
    door = poly([M(-0.27, 1.02), M(-0.23, 1.02), M(-0.23, 1.28), M(-0.27, 1.28)])
    flag = poly([M(0.20, 1.10), M(0.23, 1.10), M(0.23, 1.44), M(0.20, 1.44)])
    flag2 = poly([M(0.23, 1.34), M(0.36, 1.34), M(0.36, 1.44), M(0.23, 1.44)])
    plate = skia.Path()
    cap = 0.078 * s                                   # r2: 0.096; the board is narrower so it fits whole in the wide shot
    tp, tw = th.text('TWO EARNERS', 0, 0, cap, font='Inter-SemiBold.otf', wght=None, track=0.05)
    pw, ph = tw + 0.13 * s, 0.185 * s
    pcx, pcy = M(0.0, 0.53)
    plate.addRoundRect(skia.Rect.MakeXYWH(pcx - pw / 2, pcy - ph / 2, pw, ph), 5 * k, 5 * k)
    pins = [(pcx - 0.36 * pw, pcy - 0.30 * ph), (pcx + 0.36 * pw, pcy - 0.30 * ph)]

    def draw(c):
        c.drawPath(post, th.paper((64, 52, 44)))
        th.edge(c, post, rgb255=EDGE, a=0.5)
        c.drawPath(box, th.paper((72, 92, 98), tile_px=240))
        th.edge(c, box, rgb255=EDGE, a=0.7)
        c.drawPath(door, th.paper((52, 66, 72)))
        c.drawPath(flag, th.paper((176, 52, 38)))
        c.drawPath(flag2, th.paper((176, 52, 38)))
        c.drawPath(plate, th.paper((236, 226, 202), tile_px=200))
        th.edge(c, plate, rgb255=(255, 250, 236), a=0.7)
        if label_a > 0.01:
            tp, _ = th.text('TWO EARNERS', pcx, pcy + 0.5 * cap * 0.98, cap, font='Inter-SemiBold.otf', wght=None, track=0.05)
            c.drawPath(tp, th.flat((0.025, 0.02, 0.015), 0.92 * label_a))
        for (qx, qy) in pins:
            brad(c, th, (qx, qy), 0.012 * s)
    bx = bounds([M(-0.50, -0.15), M(0.50, 1.65)])
    th.sheet(draw, shadow=(0, 8 * k, 10 * k, 0.5), light=light, box=bx)


# ---- acting ------------------------------------------------------------------------------------------------------------------
def mix(a, b, u):
    """Blend two poses (dicts of numbers, tuples and dicts); other values come from the nearer one."""
    if u <= 0:
        return a
    if u >= 1:
        return b
    if isinstance(a, dict):
        return {k_: mix(a[k_], b[k_], u) if k_ in b else a[k_] for k_ in a}
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and all(isinstance(v, (int, float)) for v in a + b):
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return lerp(a, b, u)
    return b if u > 0.5 else a


class Porch(D2.Person):
    """One of the two, played by the enhanced figure (street/folk.py): walks in with a pay envelope, stops, and acts."""

    def __init__(self, kind, x0, x1, t0, step, tstep, yaw, seed, acting):
        super().__init__(kind, x0, seed, yaw=yaw)
        self.clock = P.Walk(P.Puppet(kind), x0, x1, t0, step=step, tstep=tstep, first='far')      # the windows answer to its last step
        # December 24: they came in at 2.4 m/s, a metre to a step, and sank 30 cm into it. Same beat and same last step (the
        # footsteps are already in the sound); they set off three steps sooner, out of the picture, and walk at 1.4 m/s
        d, b, h = (1 if x1 > x0 else -1), 0.42, yaw * D2.Q90
        end = self.clock.t_end + 0.05
        x0, t0 = x1 - d * 1.42 * (end - t0 + 3 * b - 0.90), t0 - 3 * b
        g = D2.Go(self.f, x0, x1, t0, end, D2.stance(self.f, x0, h), D2.stance(self.f, x1, h), T=b)
        g.body = d * 0.86 * D2.Q90
        self.walks, self.x, self.x_ = [g], x1, x0
        self.acting = acting
        if kind == 'man':
            self._nape()

    def _nape(self, up=0.16):
        """His hair ends higher at the back: when he looks up close to the camera, the nape must not show under his jaw."""
        H = self.f.hair
        y, q = H['y'], np.abs(H['ph'])
        lo, hi = y[0], y[-1]
        new = lo + up * np.interp(q, [1.62, 1.85, 2.2, math.pi], [0.0, 0.7, 1.0, 1.0])
        v = hi + (y - hi) * (hi - new) / (hi - lo)
        cut = lambda a: np.stack([np.interp(v[:, j], y[:, j], a[:, j]) for j in range(y.shape[1])], 1)
        self.f.hair = dict(H, x=cut(H['x']), z=cut(H['z']), y=v)

    def _state(self, t):
        return dict(dict(worry=0.0, open=0.0, tilt=0.0, slump=0.0, lean=0.0, lid=0.06, body=self.yaw), **self.acting(t))

    def raised(self, t, lift, d):
        """The near hand brings the envelope up in front, as far as lift says."""
        def fn(t_, po):
            px, py = po['pelvis']
            u = ss(min(1.0, lift * 1.5))
            return (px + d * lerp(0.10, 0.245, lift), py + lerp(0.02, 0.235, lift), u, (-0.55 * d, -1.0),
                    dict(z=-0.155, hand=(0.80 * d, 0.42, -0.12), palm=(0.05 * d, 0.12, 1.0), curl=0.30, spread=0.10))
        self.hands['near'] = fn


class Couple:
    """Her and him, as functions of time: walks, turns, glances, envelopes."""

    def __init__(self):
        self.w = Porch('woman', -3.60, X_W, 53.69, 0.64, 0.40, 0.42, 1.0, self.her)
        self.m = Porch('man', 4.30, X_M, 54.33, 0.66, 0.42, -0.42, 2.0, self.his)
        self.walk_w, self.walk_m = self.w.clock, self.m.clock

    def her(self, t):
        te = self.walk_w.t_end
        # she glances up at her window as it comes on (behind her, to her left), then back
        g_win = bump(t, te - 0.05, te + 0.95)
        # to him when he arrives; to the door on "door"; back to him on "nearly"
        g_him = ramp(t, 56.45, 56.75) * (1 - ramp(t, T_DOOR - 0.05, T_DOOR + 0.25)) + ramp(t, T_NEARLY - 0.25, T_NEARLY + 0.15)
        g_door = ramp(t, T_DOOR - 0.05, T_DOOR + 0.30) * (1 - ramp(t, T_NEARLY - 0.25, T_NEARLY + 0.15))
        yaw = lerp(0.90, 0.46, ramp(t, te - 0.45, te + 0.15))
        yaw = lerp(yaw, -0.30, g_win * 0.9)
        yaw = lerp(yaw, 0.80, g_him)
        yaw = lerp(yaw, 0.50, g_door)
        return dict(yaw=yaw, pitch=0.50 * g_win + 0.42 * g_door - 0.02 * g_him, gx=lerp(lerp(lerp(0.3, -0.6, g_win), 0.35, g_him), 0.75, g_door), gy=0.45 * g_win + 0.75 * g_door,
                    smile=0.30 + 0.25 * g_win + 0.55 * g_him + 0.10 * g_door, brow=0.40 * g_win + 0.35 * g_door + 0.15 * g_him, open=0.18 * bump(t, 56.55, 57.05),
                    tilt=-0.10 * g_him * ramp(t, T_NEARLY - 0.2, T_NEARLY + 0.4) + 0.04 * g_door)

    def his(self, t):
        te = self.walk_m.t_end
        g_win = bump(t, te - 0.05, te + 0.85)
        g_her = ramp(t, te + 0.08, te + 0.38) * (1 - ramp(t, T_DOOR + 0.05, T_DOOR + 0.35)) + ramp(t, T_NEARLY - 0.10, T_NEARLY + 0.30)
        g_door = ramp(t, T_DOOR + 0.05, T_DOOR + 0.40) * (1 - ramp(t, T_NEARLY - 0.10, T_NEARLY + 0.30))
        yaw = lerp(-0.90, -0.46, ramp(t, te - 0.45, te + 0.15))
        yaw = lerp(yaw, 0.26, g_win * 0.8)
        yaw = lerp(yaw, -0.80, g_her)
        yaw = lerp(yaw, -0.50, g_door)
        nod = bump(t, T_NEARLY + 0.3, T_NEARLY + 0.9)                                                  # on "40"
        # he looks up more with his eyes than with his chin: tipped back, his dark hair is lost against the eave
        return dict(yaw=yaw, pitch=0.20 * g_win + 0.17 * g_door - 0.06 * g_her - 0.14 * nod, gx=lerp(lerp(lerp(-0.3, 0.6, g_win), -0.35, g_her), -0.75, g_door), gy=0.45 * g_win + 0.75 * g_door - 0.10 * g_her,
                    smile=0.18 + 0.25 * g_win + 0.60 * g_her + 0.12 * g_door, brow=0.3 * g_win + 0.4 * g_door + 0.1 * g_her)

    def woman(self, t):
        te = self.walk_w.t_end
        lift = bump(t, te + 0.05, te + 0.90) * 0.7 + ramp(t, 56.55, 56.95) * (1 - ramp(t, T_DOOR + 0.05, T_DOOR + 0.6)) + 0.55 * ramp(t, T_NEARLY, T_NEARLY + 0.5)
        self.w.raised(t, min(1.0, lift), 1)
        return self.w.pose(t)

    def man(self, t):
        te = self.walk_m.t_end
        lift = bump(t, te + 0.05, te + 0.85) * 0.7 + ramp(t, 56.75, 57.15) * (1 - ramp(t, T_DOOR + 0.05, T_DOOR + 0.6)) + 0.55 * ramp(t, T_NEARLY + 0.1, T_NEARLY + 0.6)
        self.m.raised(t, min(1.0, lift), -1)
        return self.m.pose(t)


# ---- the scene ---------------------------------------------------------------------------------------------------------------
class Scene:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.th = Theater(W, H)
        self.house = House()
        self.cpl = Couple()
        self.trees = [(Tree(-7.4, 8.6, 11, spread=1.05, leaf=0.24, density=2.6), ZH + 2.6), (Tree(7.6, 8.2, 12, spread=1.0, leaf=0.24, density=2.6), ZH + 2.2),
                      (Tree(-13.0, 9.0, 3, spread=1.1, leaf=0.30, density=2.4), ZH + 9.0), (Tree(13.5, 9.5, 4, spread=1.05, leaf=0.30, density=2.4), ZH + 9.0)]

    # times
    def w1(self, t):
        te = self.cpl.walk_w.t_end
        t0 = te - 0.05
        if t < t0:
            return 0.0
        u = (t - t0) / 0.10
        flick = 0.55 if 0.9 < u < 1.7 else 1.0
        return min(1.0, u) * flick

    def w2(self, t):
        te = self.cpl.walk_m.t_end
        t0 = te - 0.03
        if t < t0:
            return 0.0
        u = (t - t0) / 0.10
        flick = 0.6 if 1.0 < u < 1.6 else 1.0
        return min(1.0, u) * flick

    def g_back(self, th, era):
        W, H, k = th.W, th.H, th.k
        hy = th.hy

        def sky(c):
            p = skia.Paint()
            p.setShader(grad([(0, hy - 1.2 * H), (0, hy + 30 * k)], list(zip((0.0, 0.40, 0.78, 1.0), SKY))))
            c.drawRect(skia.Rect.MakeWH(W, hy + 40 * k), p)
        th.glow(sky)

        def dawn(c):
            p = skia.Paint()
            p.setShader(radial(W * 0.62, hy, 1300 * k, [(0.0, DAWN[0]), (0.30, DAWN[1]), (1.0, (0, 0, 0))]))
            c.drawRect(skia.Rect.MakeWH(W, hy + 40 * k), p)
        th.glow(dawn, gain=0.7)
        rng = Rng(7)

        def stars(c):
            p = skia.Paint(AntiAlias=True)
            for _ in range(140):
                x, y = rng.u(0, W), rng.u(0, hy * 0.55)
                v = rng.u(0.15, 0.8)
                p.setColor4f(skia.Color4f(v, v, v * 0.95, 1))
                c.drawCircle(x, y, rng.u(0.7, 1.6) * k, p)
        th.glow(stars, blur=0.6 * k, gain=0.5)

        def trees(c):
            for T, z in self.trees:
                tr, lv = tree_on(th, T, z)
                c.drawPath(tr, th.paper((8, 16, 18)))
                c.drawPath(lv, th.paper((10, 30, 32), tile_px=260))
        th.sheet(trees, blur=1.2 * k, light=0.7)
        th.veil(VEIL, 0.10, hy - 300 * k, hy)

        # the lawn and the walk
        def lawn(c):
            c.drawRect(skia.Rect.MakeLTRB(0, hy - 2 * k, W, H), th.paper((34, 82, 66), tile_px=380))
        yy = th.yy
        depth = np.clip((yy - hy) / max(1.0, H - hy), 0, 1)
        th.sheet(lawn, light=(0.22 + 0.30 * (1 - depth) ** 1.5)[..., None])
        walk = th.quad([(-0.75, 0, ZH - 1.1), (0.75, 0, ZH - 1.1), (0.75, 0, ZP + 0.6), (-0.75, 0, ZP + 0.6)])
        side = th.quad([(-9, 0, ZP + 0.55), (9, 0, ZP + 0.55), (9, 0, ZP - 0.55), (-9, 0, ZP - 0.55)])

        def paving(c):
            c.drawPath(walk, th.paper((170, 184, 176), tile_px=300))
            c.drawPath(side, th.paper((150, 160, 154), tile_px=300))
            jl = th.flat((0, 0, 0), 0.30, stroke=1.4 * k)
            for xj in np.arange(-9, 9.1, 1.2):
                c.drawLine(*th.proj(xj, 0, ZP + 0.55), *th.proj(xj, 0, ZP - 0.55), jl)
            for zj in np.arange(ZP + 0.6, ZH - 1.1, 0.55):
                c.drawLine(*th.proj(-0.75, 0, zj), *th.proj(0.75, 0, zj), jl)
        th.sheet(paving, light=0.34)
        self.house.back(th, self.house_light(th))
        self.house.shrubs(th, 0.45)

    def house_light(self, th):
        """The porch lamp's pool on the house, over a low ambient."""
        hx, hyc = th.proj(0, 2.3, ZH)
        s = th.scale(ZH)
        pool = np.exp(-(((th.xx - hx) / (2.4 * s)) ** 2 + ((th.yy - hyc) / (2.0 * s)) ** 2))
        return pool[..., None] * np.array((0.95, 0.82, 0.62), np.float32) + np.array((0.16, 0.25, 0.26), np.float32)

    def people_light(self, th, t):
        """On the two: a cool fill from the sky and the street, the porch lamp, and each window once it is lit."""
        L = np.array((0.52, 0.62, 0.66), np.float32)
        return L

    def frame(self, f):
        t = f / FPS
        th = self.th
        cam, view = camera(t)
        th.set_cam(*cam)
        th.set_shutter(None)
        th.start(view)
        k = th.k
        th.group('back', [('2025', 1.0)], self.g_back, keep=view is not None)
        w1, w2 = self.w1(t), self.w2(t)
        self.house.windows(th, w1, w2, t)
        self.house.lamp(th, 1.0)
        # the door of 2025 and the door of 1987, a hand's breadth apart
        slide = ss((t - (T_DOOR + 0.05)) / 0.75)
        self.house.door_outline(th, ramp(t, T_DOOR + 0.55, T_DOOR + 0.85))
        G87 = None
        if slide > 0:
            z87 = lerp(ZH - 0.01, Z87, slide)
            x87 = lerp(0.0, -0.075, slide)
            G87 = doorframe87(th, x87, z87, slide)
        # the two, she on the left, he on the right; each lit warmer once their window is on
        cpl = self.cpl
        base = np.array((0.60, 0.70, 0.74), np.float32)
        warm = np.array((1.0, 0.78, 0.52), np.float32)
        pw = cpl.woman(t)
        pm = cpl.man(t)
        lw = tuple(base + warm * (0.10 + 0.22 * w1 + 0.08 * w2))
        lm = tuple(base + warm * (0.10 + 0.22 * w2 + 0.08 * w1))
        rimw = (-1.6 * k, 1.8 * k, (255, 206, 150), 0.30 + 0.45 * w1)
        rimm = (1.6 * k, 1.8 * k, (255, 206, 150), 0.30 + 0.45 * w2)
        order = [(cpl.w, pw, lw, rimw), (cpl.m, pm, lm, rimm)]
        # in the close shot his hair stands against the black of the eave: the porch lamp catches it, one shade up
        fm = cpl.m.f
        fm.c = dict(fm.c, hair=(62, 44, 35) if t >= T_PUSH0 else P.KINDS['man']['hair'])
        for pp, po, lt, rim in order:
            pp.draw(D2.Stage(th), t, ZP, light=lt, rim=rim[3], side=1 if pp is cpl.w else -1, contact=0.6, po=po,
                    held={'near': lambda wd, F, S, q, s: D2.envelope(wd, F, S, q, s, L=tuple(1.05 * v for v in lt))})
        # the tabs over the door: DOOR IN 1987 above, DOOR IN 2025 below, each threaded to its frame
        for (t0, cy, text, lamp, sgn) in ((T_DOOR + 0.15, TAB87_Y, 'DOOR IN 1987', WHITE87, 1.0), (T_DOOR + 0.45, TAB25_Y, 'DOOR IN 2025', TEAL, -1.0)):
            if t < t0:
                continue
            unf, dr = tab_fall(t - t0)
            sw = sgn * 1.6 * math.sin((t - t0) * 6.0) * math.exp(-(t - t0) * 2.8)
            lead = None
            if unf > 0.97:
                lead = (G87(-0.525, 2.375) if G87 is not None else None) if sgn > 0 else th.proj(0.505, 2.335, ZH)
            placard(th, 0.05, cy, ZPORCH - 0.35, 1.62, 0.26, text, lamp, dr, lead=lead, cap=0.13, sway=sw, unf=unf)
        mailbox(th, X_MB, ZMB, 1.0, 0.62)
        return th.develop(bloom=0.70, thresh=0.78, grain=0.014, exposure=1.55, frame=f)


def _walk_events():
    c = Couple()
    ev = []
    for who, wk in (('her', c.walk_w), ('his', c.walk_m)):
        for (tt, foot) in (c.w if who == 'her' else c.m).walks[0].land:
            if T0 <= tt < T1:
                ev.append((round(tt, 3), 'footstep, %s (on the sidewalk)' % who))
    return ev, c


def _events():
    ev, c = _walk_events()
    te_w, te_m = c.walk_w.t_end, c.walk_m.t_end
    ev += [(round(te_w - 0.05, 3), 'the left window lights (a lamp switched on inside)'),
           (round(te_w + 0.05, 3), 'her envelope lifts (paper)'),
           (round(te_m - 0.03, 3), 'the right window lights (a second lamp)'),
           (round(te_m + 0.05, 3), 'his envelope lifts (paper)'),
           (56.55, 'both turn to each other; envelopes lifted (paper rustle)'),
           (round(T_DOOR + 0.05, 3), 'the 1987 door frame slides out of the door (card on wood)'),
           (round(T_DOOR + 0.15, 3), 'tab DOOR IN 1987 falls open on its threads (card flap)'),
           (round(T_DOOR + 0.45, 3), 'tab DOOR IN 2025 falls open on its threads (card flap)'),
           (round(T_NEARLY + 0.3, 3), 'he nods; envelopes lifted a little (paper)')]
    return sorted(ev)


EVENTS = _events()


if __name__ == '__main__':
    from PIL import Image
    import time
    if sys.argv[1] == 'still':
        ts = [float(v) for v in sys.argv[2].split(',')]
        W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1920, 1080)
        sc = Scene(W, H)
        for t in ts:
            t0 = time.time()
            img = sc.frame(int(round(t * FPS)))
            out = sys.argv[3] if len(ts) == 1 else sys.argv[3].replace('%', '%05.2f' % t)
            Image.fromarray(img).save(out, quality=90)
            print('t=%.2f  %.1f s  %s' % (t, time.time() - t0, out), flush=True)
    elif sys.argv[1] == 'events':
        for e in EVENTS:
            print(e)
