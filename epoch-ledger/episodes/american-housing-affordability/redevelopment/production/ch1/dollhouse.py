#!/usr/bin/env python3
"""One roof, two paychecks (film 193.34 to 203.18 s, frames 5800 to 6094).

"So the number of paychecks under one roof changes the answer, and that is where the household from the opening
comes in. It has two."

The couple's house from 0:55 (opening/couple.py House: cream clapboard, dark roof, two shuttered front windows),
2025 dusk. Its middle front, door and porch together, is a panel that flies out like a dollhouse front, and inside,
under the one roof, is the kitchen: the two of them at the table under a pendant lamp, a pay envelope each.

    193.34 the house front, windows dark.
    194.60 "under one roof": the middle of the front flies up and out; the kitchen is lit inside. The roof line
           glows for a moment on "roof".
    195.90 the camera moves in to the table (to 199.6). "changes the answer": they look up from their envelopes at
           each other; she smiles, he nods ("the household from the opening").
    200.80 they look down at their envelopes; the camera rises and closes in over the table (to 201.40): a high
           close, their faces above, the table top below, so what is laid on it reads as lying flat.
    201.50 "It has two": each leans over the table and lays an envelope flat in the middle, side by side (down at
           201.84, just before "two"); the hands come back to rest beside them. The close holds to 202.00.
    202.00 the camera draws back (settled at 202.50) to the table and both front windows; the left window glows at
           202.10, the right at 202.20: two lamps under one roof. They smile at each other. Held to the cut at 203.18.

    dollhouse.py still T[,T...] OUT_%.jpg [W H]
    dollhouse.py events
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for _p in (os.path.join(PROD, 'street'), HERE, PROD, os.path.join(PROD, 'opening')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import common                                                                    # noqa: E402
import people as P                                                               # noqa: E402
from people import Theater, poly, grad, radial, ss, ramp, eout, ein, lerp, clamp, bump, bounds, blink_at, smooth   # noqa: E402
import couple as C                                                               # noqa: E402  (the house of the opening)
import duo as D2                                                                 # noqa: E402  (the couple as people: street/duo.py)
from dio import Rng, tree_on                                                     # noqa: E402
import closed_trees                                                              # noqa: E402,F401  (no holes at the forks)

FPS = common.FPS
F0, F1 = 5800, 6094
T0, T1 = F0 / FPS, (F1 + 1) / FPS
_TM = common.timing()


def W_(line, n):
    return common.word(line, n, _TM)


T_UNDER = W_('c1_09.1', 5)           # 194.60
T_ROOF = W_('c1_09.1', 7)            # 195.44
T_CHANGES = W_('c1_09.1', 8)         # 195.88
T_ANSWER = W_('c1_09.1', 10)         # 196.74
T_HOUSEHOLD = W_('c1_09.1', 16)      # 198.74
T_IT = W_('c1_09.2', 0)              # 201.56
T_TWO = W_('c1_09.2', 2)             # 201.90

ZH = C.ZH
CUT = (-1.92, 1.92, 0.27, 2.76)      # the panel of the front that flies out (metres on the front wall)
ZB = ZH + 2.5                        # the kitchen's back wall
ZT = ZH + 1.15                       # the table, the chairs and the two
TY = 1.00                            # the table top
FLOOR = 0.27

CAM_W = ((0.0, 1.70, ZH - 9.6), 0.80, 0.572, 0.0)    # the house front
CAM_C = ((0.0, 1.44, ZT - 1.95), 0.80, 0.318, 0.0)   # at the table: the two faces either side, the envelopes between
CAM_T = ((0.0, 2.05, ZT - 1.40), 0.80, -0.285, 0.0)  # high and close over the table: faces above, the envelopes laid flat between
CAM_M = ((0.0, 1.55, ZH - 5.6), 0.80, 0.455, 0.0)    # the table and both front windows
MOVES = [(195.90, 199.60, CAM_W, CAM_C), (200.80, 201.40, CAM_C, CAM_T), (202.00, 202.50, CAM_T, CAM_M)]
HELD = ['wide', 'close', 'table', 'mid']
LIFT0, LIFT1 = T_UNDER, T_UNDER + 1.05


def _lerp_cam(a, b, u):
    return (tuple(lerp(p, q, u) for p, q in zip(a[0], b[0])), lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u))


def camera(t):
    for i, (a, b, ca, cb) in enumerate(MOVES):
        if t < a:
            return ca, HELD[i]
        if t < b:
            u = (t - a) / (b - a)
            return _lerp_cam(ca, cb, u * u * (3 - 2 * u)), None
    return MOVES[-1][3], HELD[-1]


def lift_m(t):
    """How far the front panel has flown up (metres)."""
    u = clamp((t - LIFT0) / (LIFT1 - LIFT0))
    return 7.5 * (0.15 * u * u + 0.85 * ein(u, 2.6)) - 0.05 * bump(t, LIFT0 - 0.12, LIFT0 + 0.10)


WIN_A, WIN_B = 202.10, 202.20         # the left window, then the right, as the pull-back brings them into the frame


def win_glow(t):
    a = ramp(t, WIN_A, WIN_A + 0.08)
    b = ramp(t, WIN_B, WIN_B + 0.08)
    fa = 0.6 if 0.04 < t - WIN_A < 0.08 else 1.0
    return a * fa, b


# ---- the two at the table ----------------------------------------------------------------------------------------------
LAY0, LAY1 = T_IT - 0.06, T_IT + 0.28   # the reach and the set-down (201.50 to 201.84, down just before "two")
REL = LAY1                           # the envelope leaves the hand


class Sitter(D2.Person):
    """One of the two at the table, played by the enhanced figure. sgn -1: her, at the left end; +1: him, at the right."""

    def __init__(self, kind, sgn, seed):
        self.sgn, self.h_ = sgn, -sgn * 0.62
        super().__init__(kind, sgn * 0.68, seed, yaw=self.h_)
        self.acting, self.over = None, 0.0

    def _state(self, t):
        return dict(dict(yaw=self.h_, pitch=0.0, gx=0.0, gy=0.0, smile=0.1, worry=0.0, brow=0.1, open=0.0, tilt=0.0, body=self.h_, slump=0.0, lean=0.0, lid=0.06), **self.acting(t))

    def seated(self, t, lean, reaching, twist=0.0):
        """lean: over the table. twist: the near shoulder brought forward. reaching: {side: (x, y, u, bend, options)} in the plane of the table."""
        po = D2.seat(self.f, self.x_, self.h_ * D2.Q90, 0.47 + FLOOR, FLOOR, t, lean=lean, seed=self.seed)
        po['twist'] = po.get('twist', 0.0) + self.sgn * twist
        self.hands = {k: (lambda t_, po_, v=v: v) for k, v in reaching.items()}
        return self.act(po, self._state(t), self._state(t + 0.10), t)

    def lay(self, wd, po, L, side, layer, contact=0.35, held=None):
        q = self.place(po, ZT)
        D2.draw_one(wd, self.f, q, L, dict(key=(0.45 * -self.sgn, -0.85), rim=0.45), contact, held, only=layer)


FLAT = 0.5 * math.pi


class Couple:
    def __init__(self):
        self.w, self.m = Sitter('woman', -1, 1.0), Sitter('man', 1, 2.4)

    @staticmethod
    def rest(sgn, x=0.33):
        """The near hand at ease on the table, palm down."""
        return (sgn * x, TY + 0.030, 1.0, (0.55 * sgn, -0.8), dict(z=-0.13, hand=(-0.93 * sgn, -0.10, 0.10), palm=(0.0, -1.0, 0.0), curl=0.34, spread=0.35))

    @staticmethod
    def far(sgn, x=0.37):
        """The far forearm on the table."""
        return (sgn * x, TY + 0.030, 1.0, (0.75 * sgn, -0.8), dict(z=0.17, bz=0.25, hand=(-0.90 * sgn, -0.08, -0.30), palm=(0.0, -1.0, 0.0), curl=0.38, spread=0.25))

    def hold(self, t, sgn):
        """The near hand and its envelope: held up over the table end, reached to the middle and laid down flat.
        -> the hand's order, and the envelope as a card (cx, bottom y, in-plane angle, tilt back from upright, half width, half height)."""
        d = -sgn
        W_, H_ = 0.22 / 2, 0.125 / 2                                           # pay envelopes, a size up so they read
        u = ss((t - LAY0) / (LAY1 - LAY0))
        back = ss((t - (REL + 0.05)) / 0.50)
        look = ramp(t, T_IT - 0.9, T_IT - 0.5)
        place_x, place_y = sgn * (W_ + 0.010), TY + 0.004                      # laid flat, the two side by side
        held = (sgn * 0.37 - d * 0.02 * math.sin(t * 1.3), TY + 0.125 + 0.012 * math.sin(t * 1.7 + sgn))
        held = (lerp(held[0], sgn * 0.38, look), lerp(held[1], TY + 0.095, look))
        cx = lerp(held[0], place_x, u)
        by = lerp(held[1] - H_, place_y, u) + 0.05 * math.sin(math.pi * u)
        tilt = FLAT * ss((u - 0.10) / 0.80)                                    # it tips back to lie flat as it comes down
        ea = lerp(0.24 * d, 0.0, u)
        # the hand: at its outer edge, the fingers behind the paper and the thumb before it
        ct, st = math.cos(tilt), math.sin(tilt)
        dx, dy = d * math.cos(ea), d * math.sin(ea)                            # along the paper, inwards
        gx, gy, gz = cx - (W_ + 0.056) * dx, by + H_ * ct - (W_ + 0.056) * dy + 0.012, H_ * st * 0.9
        order = [gx, gy, 1.0, (0.55 * sgn, -1.0), dict(z=gz, hand=(dx, dy * ct - 0.12 * st, 0.05), palm=(0.0, -st, ct + 0.05), curl=0.22, spread=0.12)]
        if back > 0:
            r = self.rest(sgn)
            o = order[4]
            mix = lambda p, q: tuple(lerp(i, j, back) for i, j in zip(p, q))
            order = [lerp(gx, r[0], back), lerp(gy, r[1], back) + 0.035 * math.sin(math.pi * back), 1.0, mix(order[3], r[3]),
                     dict(z=lerp(gz, r[4]['z'], back), hand=mix(o['hand'], r[4]['hand']), palm=mix(o['palm'], r[4]['palm']), curl=lerp(0.22, 0.34, back), spread=lerp(0.12, 0.35, back))]
        return tuple(order), (cx, by, ea, tilt, W_, H_), back < 0.35

    def pose(self, who, t):
        """-> the pose, the envelope, and whether the hand still has it."""
        sgn = -1 if who == 'w' else 1
        q = self.w if who == 'w' else self.m

        def acting(t):
            each = ramp(t, T_CHANGES + 0.3, T_ANSWER + 0.2) * (1 - ramp(t, 200.35, 200.75)) + ramp(t, REL + 0.25, REL + 0.65)
            down = 1 - each
            S = dict(yaw=q.h_ * lerp(0.92, 1.16, each), pitch=-0.52 * down + 0.02 * each, gx=0.0, gy=-0.50 * down, lid=0.06 + 0.10 * down,
                     smile=0.22 + 0.24 * down + 0.45 * each * ramp(t, T_ANSWER - 0.2, T_ANSWER + 0.6) + 0.30 * ramp(t, REL + 0.3, REL + 0.8),
                     brow=0.20 * each + 0.25 * bump(t, T_HOUSEHOLD - 0.2, T_HOUSEHOLD + 0.9))
            if who == 'm':
                S['pitch'] += -0.16 * bump(t, T_HOUSEHOLD + 0.2, T_HOUSEHOLD + 0.8) - 0.12 * bump(t, REL + 0.45, REL + 0.95)       # nods
            else:
                S['tilt'] = 0.07 * each * ramp(t, T_HOUSEHOLD - 0.2, T_HOUSEHOLD + 0.4)
            return S
        q.acting = acting
        # over the table to reach the middle, and a little forward after
        lean = 0.09 + 0.17 * ss((t - (LAY0 - 0.15)) / 0.36) * (1 - 0.6 * ss((t - (REL + 0.12)) / 0.55))
        if who == 'w':
            lean += 0.05 * bump(t, T_HOUSEHOLD - 0.3, 200.6)
        order, card, has = self.hold(t, sgn)
        return q.seated(t, lean, {'near': order, 'far': self.far(sgn)}), card, has


# ---- an envelope as a card in perspective --------------------------------------------------------------------------
def draw_card(th, card, z, light, edge=(255, 238, 214)):
    """card: (cx, bottom y, in-plane angle, tilt, half width, half height). Upright (tilt 0) it faces the lens in the
    plane z; tilted by pi/2 it lies flat on the table, its bottom edge on the line z, its flap edge away from the lens."""
    cx, by, ea, tilt, W_, H_ = card
    ct, st_ = math.cos(tilt), math.sin(tilt)

    def X(u, v):                                   # local (u across, v up from the centre) -> world -> screen
        vv = v + H_
        return th.proj(cx + u, by + vv * ct, z + vv * st_)
    src = [(-W_, -H_), (W_, -H_), (W_, H_), (-W_, H_)]
    dst = [X(u, v) for (u, v) in src]
    M = skia.Matrix()
    M.setPolyToPoly([skia.Point(u, v) for (u, v) in src], [skia.Point(*q) for q in dst])
    items = P.envelope_parts((0.0, 0.0), ea, 1.0, 1, w=2 * W_, h=2 * H_)
    sc = th.scale(z) * (0.55 + 0.45 * ct)
    box = bounds(dst, 12)

    def dr(cv):
        for it in items:
            if it[0] == 'brad':
                q = M.mapXY(it[1][0], it[1][1])
                P.brad(cv, th, (q.x(), q.y()), it[2] * sc)
            elif it[0] == 'ink':
                p = skia.Paint(AntiAlias=True)
                rgb, a_ = it[2], it[3]
                p.setColor4f(skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a_))
                cv.drawPath(P.tpath(it[1], M), p)
            else:
                pth, rgb, ea_ = it[0], it[1], it[2]
                sp_ = P.tpath(pth, M)
                cv.drawPath(sp_, th.paper(rgb, tile_px=150, seed=5))
                th.edge(cv, sp_, rgb255=edge, width=max(1.0, 0.55 * th.k), a=ea_)
    s_ = max(1.0, 0.012 * th.scale(z))
    lift = max(0.0, by - TY) / 0.10
    sh = (0.4 * s_, (0.6 + 2.0 * min(1.0, lift)) * s_, (1.0 + 2.5 * min(1.0, lift)) * s_, 0.55)
    th.sheet(dr, shadow=sh, light=light, box=box)
    return box


def kettle(c, th, x, y, z):
    """A red enamel kettle on the counter: body, lid and knob, spout, handle."""
    kp = th.proj(x, y, z)
    sk = th.scale(z)
    K = lambda u, v: (kp[0] + u * sk, kp[1] - v * sk)
    body = smooth([K(-0.125, 0.004), K(0.0, 0.0), K(0.125, 0.004), K(0.118, 0.065), K(0.085, 0.140), K(0.0, 0.152), K(-0.085, 0.140), K(-0.118, 0.065)], tension=0.55)
    spout = poly([K(0.100, 0.035), K(0.112, 0.085), K(0.205, 0.170), K(0.228, 0.168), K(0.232, 0.155), K(0.150, 0.052)])
    handle = smooth([K(-0.088, 0.128), K(-0.080, 0.205), K(0.0, 0.252), K(0.080, 0.205), K(0.088, 0.128), K(0.062, 0.135), K(0.056, 0.190), K(0.0, 0.225),
                     K(-0.056, 0.190), K(-0.062, 0.135)], tension=0.45)
    lid = poly([K(-0.062, 0.146), K(0.062, 0.146), K(0.045, 0.166), K(-0.045, 0.166)])
    red, dark_ = (176, 60, 44), (44, 36, 32)
    c.drawPath(handle, th.paper(dark_))
    c.drawPath(spout, th.paper((150, 48, 36)))
    c.drawPath(body, th.paper(red, tile_px=160))
    th.edge(c, body, rgb255=(255, 214, 180), a=0.6)
    c.drawPath(lid, th.paper((150, 48, 36)))
    c.drawCircle(*K(0.0, 0.178), 0.016 * sk, th.paper(dark_))
    hl = skia.Paint(AntiAlias=True)
    hl.setColor4f(skia.Color4f(1.0, 0.92, 0.85, 0.30))
    c.drawPath(smooth([K(-0.085, 0.045), K(-0.070, 0.115), K(-0.045, 0.125), K(-0.062, 0.050)], tension=0.6), hl)


# ---- the scene ---------------------------------------------------------------------------------------------------------
WARM = np.array((1.0, 0.80, 0.56), np.float32)


class Scene:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.th = Theater(W, H)
        self.house = C.House()
        self.cpl = Couple()
        from dio import Tree
        self.trees = [(Tree(-7.4, 8.6, 11, spread=1.05, leaf=0.24, density=2.6), ZH + 2.6), (Tree(7.6, 8.2, 12, spread=1.0, leaf=0.24, density=2.6), ZH + 2.2),
                      (Tree(-13.0, 9.0, 3, spread=1.1, leaf=0.30, density=2.4), ZH + 9.0), (Tree(13.5, 9.5, 4, spread=1.05, leaf=0.30, density=2.4), ZH + 9.0)]

    # --- static runs
    def g_back(self, th, era):
        """Sky, trees, lawn, and the kitchen behind the front: walls, floor, ceiling, counter, window, chairs, table top."""
        W, H, k = th.W, th.H, th.k
        hy = th.hy

        def sky(c):
            p = skia.Paint()
            p.setShader(grad([(0, hy - 1.2 * H), (0, hy + 30 * k)], list(zip((0.0, 0.40, 0.78, 1.0), C.SKY))))
            c.drawRect(skia.Rect.MakeWH(W, max(1.0, hy + 40 * k)), p)
        th.glow(sky)
        rng = Rng(7)

        def stars(c):
            p = skia.Paint(AntiAlias=True)
            for _ in range(120):
                x, y = rng.u(0, W), rng.u(0, max(1.0, hy * 0.55))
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

        def lawn(c):
            c.drawRect(skia.Rect.MakeLTRB(0, hy - 2 * k, W, H), th.paper((34, 82, 66), tile_px=380))
        depth = np.clip((th.yy - hy) / max(1.0, H - hy), 0, 1)
        th.sheet(lawn, light=(0.22 + 0.30 * (1 - depth) ** 1.5)[..., None])
        walk = th.quad([(-0.75, 0, ZH - 1.1), (0.75, 0, ZH - 1.1), (0.75, 0, ZH - 8.0), (-0.75, 0, ZH - 8.0)])
        th.sheet(lambda c: c.drawPath(walk, th.paper((170, 184, 176), tile_px=300)), light=0.30)
        self.kitchen(th)

    def kitchen(self, th):
        k = th.k
        x0, x1, y0, y1 = CUT
        Q = th.quad
        lamp_p = th.proj(0.0, 1.86, ZT)
        s_t = th.scale(ZT)
        pool = np.exp(-(((th.xx - lamp_p[0]) / (2.4 * s_t)) ** 2 + ((th.yy - lamp_p[1]) / (1.9 * s_t)) ** 2))
        light = (0.26 + 0.95 * pool)[..., None] * WARM
        back = Q([(x0, y0, ZB), (x1, y0, ZB), (x1, y1, ZB), (x0, y1, ZB)])
        left = Q([(x0, y0, ZH), (x0, y0, ZB), (x0, y1, ZB), (x0, y1, ZH)])
        right = Q([(x1, y0, ZH), (x1, y0, ZB), (x1, y1, ZB), (x1, y1, ZH)])
        floor = Q([(x0, y0, ZH), (x1, y0, ZH), (x1, y0, ZB), (x0, y0, ZB)])
        ceil = Q([(x0, y1, ZH), (x1, y1, ZH), (x1, y1, ZB), (x0, y1, ZB)])

        def room(c):
            c.drawPath(back, th.paper((214, 196, 158), tile_px=300, seed=3))
            sp = th.flat((0.55, 0.36, 0.22), 0.16, stroke=2.0 * k)               # wallpaper stripes
            for xs in np.arange(x0 + 0.14, x1, 0.28):
                c.drawLine(*th.proj(xs, y0, ZB), *th.proj(xs, y1, ZB), sp)
            c.drawPath(left, th.paper((188, 168, 132), tile_px=300, seed=5))
            c.drawPath(right, th.paper((188, 168, 132), tile_px=300, seed=6))
            c.drawPath(ceil, th.paper((150, 132, 104), tile_px=300))
            c.drawPath(floor, th.paper((118, 78, 50), tile_px=300, seed=9))
            fl = th.flat((0, 0, 0), 0.25, stroke=1.2 * k)
            for xs in np.arange(x0, x1 + 0.01, 0.24):
                c.drawLine(*th.proj(xs, y0, ZH), *th.proj(xs, y0, ZB), fl)
            # the counter along the back wall, upper cabinets, a window on the night in the middle
            c.drawPath(Q([(x0, y0, ZB - 0.6), (x1, y0, ZB - 0.6), (x1, 1.12, ZB - 0.6), (x0, 1.12, ZB - 0.6)]), th.paper((92, 120, 110), tile_px=260))
            c.drawPath(Q([(x0, 1.12, ZB - 0.62), (x1, 1.12, ZB - 0.62), (x1, 1.17, ZB - 0.62), (x0, 1.17, ZB - 0.62)]), th.paper((226, 220, 204)))
            c.drawPath(Q([(x0, 1.12, ZB - 0.62), (x1, 1.12, ZB - 0.62), (x1, 1.17, ZB), (x0, 1.17, ZB)]), th.paper((206, 200, 184)))
            dl = th.flat((0, 0, 0), 0.35, stroke=1.2 * k)
            for xs in np.arange(x0 + 0.48, x1, 0.48):
                c.drawLine(*th.proj(xs, y0 + 0.08, ZB - 0.6), *th.proj(xs, 1.07, ZB - 0.6), dl)
            for xs in np.arange(x0 + 0.24, x1, 0.48):
                c.drawCircle(*th.proj(xs + 0.17, 0.97, ZB - 0.6), 0.018 * th.scale(ZB - 0.6), th.flat((0.75, 0.6, 0.3)))
            for (a, b) in ((x0 + 0.05, -0.75), (0.75, x1 - 0.05)):
                cab = Q([(a, 1.62, ZB - 0.02), (b, 1.62, ZB - 0.02), (b, 2.40, ZB - 0.02), (a, 2.40, ZB - 0.02)])
                c.drawPath(cab, th.paper((92, 120, 110), tile_px=260))
                th.edge(c, cab, rgb255=(255, 230, 190), a=0.35)
                c.drawLine(*th.proj((a + b) / 2, 1.66, ZB - 0.02), *th.proj((a + b) / 2, 2.36, ZB - 0.02), dl)
            win = Q([(-0.55, 1.25, ZB - 0.01), (0.55, 1.25, ZB - 0.01), (0.55, 2.10, ZB - 0.01), (-0.55, 2.10, ZB - 0.01)])
            c.drawPath(win, th.paper((226, 220, 204)))
            glass = Q([(-0.48, 1.31, ZB - 0.01), (0.48, 1.31, ZB - 0.01), (0.48, 2.04, ZB - 0.01), (-0.48, 2.04, ZB - 0.01)])
            c.drawPath(glass, th.paper((14, 30, 44)))
            for sx in (-1, 1):
                cu = Q([(sx * 0.48, 2.04, ZB - 0.02), (sx * 0.24, 2.04, ZB - 0.02), (sx * 0.36, 1.31, ZB - 0.02), (sx * 0.48, 1.31, ZB - 0.02)])
                c.drawPath(cu, th.paper((168, 70, 52)))
            c.drawLine(*th.proj(0, 1.31, ZB - 0.01), *th.proj(0, 2.04, ZB - 0.01), th.flat((0.85, 0.83, 0.78), 1, stroke=2.0 * k))
            # a kettle and a plant on the counter
            kettle(c, th, -1.50, 1.17, ZB - 0.35)               # clear of the tag corner in the close
            sk = th.scale(ZB - 0.35)
            pp_ = th.proj(1.15, 1.17, ZB - 0.35)
            c.drawPath(poly([(pp_[0] - 0.08 * sk, pp_[1]), (pp_[0] + 0.08 * sk, pp_[1]), (pp_[0] + 0.10 * sk, pp_[1] - 0.14 * sk), (pp_[0] - 0.10 * sk, pp_[1] - 0.14 * sk)]), th.paper((160, 92, 60)))
            for j in range(5):
                a_ = -1.0 + j * 0.5
                c.drawOval(skia.Rect.MakeXYWH(pp_[0] + math.sin(a_) * 0.10 * sk - 0.05 * sk, pp_[1] - 0.30 * sk + abs(a_) * 0.06 * sk, 0.10 * sk, 0.18 * sk), th.paper((52, 110, 70)))
            # the pendant lamp's cord
            c.drawLine(*th.proj(0, y1, ZT), *th.proj(0, 2.02, ZT), th.flat((0.04, 0.04, 0.04), 1, stroke=max(1.2, 0.012 * s_t)))
        th.sheet(room, light=light)

        # the chairs and the table top (the two sit between them)
        def chairs(c):
            for sx in (-1, 1):
                cx = sx * 0.84
                C_ = lambda x, y: th.proj(cx + sx * x, y, ZT + 0.02)
                wood = th.paper((112, 70, 42), tile_px=200)
                for (xa, xb, ya, yb) in ((0.0, 0.06, FLOOR, 1.38), (-0.42, -0.36, FLOOR, 0.74)):
                    c.drawPath(poly([C_(xa, ya), C_(xb, ya), C_(xb, yb), C_(xa, yb)]), wood)
                c.drawPath(poly([C_(-0.44, 0.70), C_(0.06, 0.70), C_(0.06, 0.76), C_(-0.44, 0.76)]), wood)
                for yy in (1.02, 1.18, 1.32):
                    c.drawPath(poly([C_(-0.02, yy), C_(0.10, yy), C_(0.10, yy + 0.05), C_(-0.02, yy + 0.05)]), wood)
            # the table's far legs
            for sx in (-1, 1):
                c.drawPath(th.quad([(sx * 0.44 - 0.03, FLOOR, ZT + 0.38), (sx * 0.44 + 0.03, FLOOR, ZT + 0.38), (sx * 0.44 + 0.03, TY, ZT + 0.38), (sx * 0.44 - 0.03, TY, ZT + 0.38)]), th.paper((96, 60, 36)))
        th.sheet(chairs, shadow=(0, 6 * k, 10 * k, 0.45), light=light)

    def g_front(self, th, era):
        """The front wall with its middle cut out, the roof, the shrubs."""
        L = self.house_light(th)
        self.house.back(th, L, cut=CUT, porch=False)
        self.house.shrubs(th, 0.45)

    def house_light(self, th):
        hx, hyc = th.proj(0, 2.0, ZH)
        s = th.scale(ZH)
        pool = np.exp(-(((th.xx - hx) / (3.0 * s)) ** 2 + ((th.yy - hyc) / (2.2 * s)) ** 2))
        return pool[..., None] * np.array((0.55, 0.46, 0.34), np.float32) + np.array((0.16, 0.25, 0.26), np.float32)

    # --- one frame
    def frame(self, f):
        t = f / FPS
        th = self.th
        cam, view = camera(t)
        th.set_cam(*cam)
        th.set_shutter(None)
        th.start(view)
        k = th.k
        th.group('back', [('2025', 1.0)], self.g_back, keep=view is not None)
        # the pendant lamp
        lp = th.proj(0.0, 1.86, ZT)
        s_t = th.scale(ZT)

        def shade(c):
            sh = poly([(lp[0] - 0.12 * s_t, lp[1] - 0.16 * s_t), (lp[0] + 0.12 * s_t, lp[1] - 0.16 * s_t), (lp[0] + 0.24 * s_t, lp[1]), (lp[0] - 0.24 * s_t, lp[1])])
            c.drawPath(sh, th.paper((40, 70, 64)))
        th.sheet(shade, light=0.9, box=bounds([lp], 0.4 * s_t))
        th.glow(lambda c: c.drawOval(skia.Rect.MakeXYWH(lp[0] - 0.16 * s_t, lp[1] - 0.03 * s_t, 0.32 * s_t, 0.07 * s_t), th.flat((1.0, 0.9, 0.7))), blur=2 * k, gain=3.0, box=bounds([lp], 0.4 * s_t))
        th.glow(lambda c: c.drawCircle(lp[0], lp[1] + 0.25 * s_t, 0.55 * s_t, th.flat((1.0, 0.82, 0.55))), blur=0.45 * s_t, gain=0.22, box=bounds([lp], 1.4 * s_t))
        # the two at the table
        cp = self.cpl
        pw, ew_, hw = cp.pose('w', t)
        pm, em_, hm = cp.pose('m', t)
        Lp = tuple(float(v) for v in WARM * 0.92)
        wd = D2.Stage(th)
        # the far half of the table top, their bodies, the near half over their laps and knees, the envelopes,
        # then the near arms and hands over the table
        Q = th.quad
        top = Q([(-0.50, TY, ZT - 0.42), (0.50, TY, ZT - 0.42), (0.50, TY, ZT + 0.42), (-0.50, TY, ZT + 0.42)])
        far_half = Q([(-0.6, TY, ZT), (0.6, TY, ZT), (0.6, TY, ZT + 0.5), (-0.6, TY, ZT + 0.5)])
        near_half = Q([(-0.6, TY, ZT - 0.5), (0.6, TY, ZT - 0.5), (0.6, TY, ZT), (-0.6, TY, ZT)])

        def table_top(c, half):
            c.save()
            c.clipPath(half, doAntiAlias=True)
            c.drawPath(top, th.paper((150, 98, 60), tile_px=240, seed=11))
            th.edge(c, top, rgb255=(255, 226, 180), a=0.45)
            c.restore()
        th.sheet(lambda c: table_top(c, far_half), shadow=(0, 3 * k, 5 * k, 0.35), light=Lp, box=bounds([th.proj(-0.6, TY, ZT + 0.45), th.proj(0.6, TY, ZT - 0.05)], 8))
        cp.w.lay(wd, pw, Lp, 1, 'body')
        cp.m.lay(wd, pm, Lp, -1, 'body')

        def table_front(c):
            table_top(c, near_half)
            for sx in (-1, 1):
                c.drawPath(Q([(sx * 0.44 - 0.035, FLOOR, ZT - 0.38), (sx * 0.44 + 0.035, FLOOR, ZT - 0.38), (sx * 0.44 + 0.035, TY - 0.05, ZT - 0.38), (sx * 0.44 - 0.035, TY - 0.05, ZT - 0.38)]), th.paper((104, 66, 40)))
            ap = Q([(-0.47, TY - 0.13, ZT - 0.40), (0.47, TY - 0.13, ZT - 0.40), (0.47, TY - 0.04, ZT - 0.40), (-0.47, TY - 0.04, ZT - 0.40)])
            c.drawPath(ap, th.paper((120, 78, 46)))
            ed = Q([(-0.50, TY - 0.045, ZT - 0.42), (0.50, TY - 0.045, ZT - 0.42), (0.50, TY, ZT - 0.42), (-0.50, TY, ZT - 0.42)])
            c.drawPath(ed, th.paper((132, 86, 52)))
            th.edge(c, ed, rgb255=(255, 226, 180), a=0.6)
        th.sheet(table_front, shadow=(0, 4 * k, 6 * k, 0.4), light=Lp)
        for card, has in ((ew_, hw), (em_, hm)):
            if not has:
                draw_card(th, card, ZT, Lp)
        for q, po, card, has in ((cp.w, pw, ew_, hw), (cp.m, pm, em_, hm)):
            q.lay(wd, po, Lp, 1, 'arms', 0.0, {'near': lambda *_: draw_card(th, card, ZT, Lp)} if has else None)
        th.group('front', [('2025', 1.0)], self.g_front, keep=view is not None)
        w1, w2 = win_glow(t)
        self.house.windows(th, w1, w2, t)
        # the middle of the front: whole, then flying out
        lm = lift_m(t)
        if lm < 7.4:
            lpx = max(0.0, lm) * th.scale(ZH)
            L = self.house_light(th)
            self.house.back(th, L, cut=CUT, porch=True, panel=True, lift_px=lpx)
            if lm <= 0.001:
                self.house.lamp(th, 1.0)
        # "one roof": the roof line glows for a moment
        g = bump(t, T_ROOF - 0.25, T_ROOF + 1.05)
        if g > 0.01:
            Hs = lambda x, y: th.proj(x, y, ZH)
            rl = poly([Hs(-4.7, 2.82), Hs(-3.95, 4.75), Hs(3.95, 4.75), Hs(4.7, 2.82)], close=False)
            th.lamp(lambda c: c.drawPath(rl, th.flat((1, 1, 1), 1, stroke=3.0 * k)), bounds([Hs(-5, 2.6), Hs(5, 5.0)]), WARM, gain=1.3 * g, soft=12.0, softgain=0.4)
        return th.develop(bloom=0.70, thresh=0.80, grain=0.014, exposure=1.50, frame=f)


def _events():
    ev = [(round(LIFT0, 3), 'the middle of the house front lifts and flies up and out (card, a soft whoosh)'),
          (round(LIFT0 + 0.15, 3), 'kitchen revealed: a pendant lamp hum, a room tone'),
          (round(T_ROOF - 0.25, 3), 'the roof line glows ("roof")'),
          (round(T_ANSWER - 0.4, 3), 'they look up at each other'),
          (round(LAY0, 3), 'both reach to the middle of the table, envelopes in hand (paper)'),
          (round(REL, 3), 'two envelopes laid flat side by side on the table (two soft taps, 0.03 s apart)'),
          (WIN_A, 'the left front window lights'),
          (WIN_B, 'the right front window lights'),
          (MOVES[0][0], 'camera moves in to the table (to %.2f)' % MOVES[0][1]),
          (MOVES[1][0], 'camera rises and closes in over the table (to %.2f)' % MOVES[1][1]),
          (MOVES[2][0], 'camera draws back to the table and both windows (to %.2f)' % MOVES[2][1])]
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
            out = sys.argv[3] if len(ts) == 1 else sys.argv[3].replace('%', '%06.2f' % t)
            Image.fromarray(img).save(out, quality=90)
            print('t=%.2f  %.1f s  %s' % (t, time.time() - t0, out), flush=True)
    elif sys.argv[1] == 'events':
        for e_ in EVENTS:
            print(e_)
