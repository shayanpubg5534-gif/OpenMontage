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
    201.40 the camera starts to draw back (to 202.40) so both front windows come into the frame.
    201.56 "It has two": each leans over the table and lays an envelope in the middle, side by side (set down at
           201.86, on "two"); the hands come back to rest beside them.
    202.02 the left front window glows, 202.12 the right: two lamps under one roof, lit by the two envelopes.
           They smile at each other. Cut at 203.18.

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
for _p in (HERE, PROD, os.path.join(PROD, 'opening')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import common                                                                    # noqa: E402
import people as P                                                               # noqa: E402
from people import Theater, poly, grad, radial, ss, ramp, eout, ein, lerp, clamp, bump, bounds, blink_at, draw_envelope   # noqa: E402
import couple as C                                                               # noqa: E402  (the house of the opening)
from dio import Rng, tree_on                                                     # noqa: E402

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
CAM_M = ((0.0, 1.55, ZH - 5.6), 0.80, 0.455, 0.0)    # the table and both front windows
MOVES = [(195.90, 199.60, CAM_W, CAM_C), (201.40, 202.40, CAM_C, CAM_M)]
LIFT0, LIFT1 = T_UNDER, T_UNDER + 1.05


def _lerp_cam(a, b, u):
    return (tuple(lerp(p, q, u) for p, q in zip(a[0], b[0])), lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u))


def camera(t):
    if t < MOVES[0][0]:
        return CAM_W, 'wide'
    if t < MOVES[0][1]:
        a, b, ca, cb = MOVES[0]
        u = (t - a) / (b - a)
        return _lerp_cam(ca, cb, u * u * (3 - 2 * u)), None
    if t < MOVES[1][0]:
        return CAM_C, 'close'
    if t < MOVES[1][1]:
        a, b, ca, cb = MOVES[1]
        u = (t - a) / (b - a)
        return _lerp_cam(ca, cb, u * u * (3 - 2 * u)), None
    return CAM_M, 'mid'


def lift_m(t):
    """How far the front panel has flown up (metres)."""
    u = clamp((t - LIFT0) / (LIFT1 - LIFT0))
    return 7.5 * (0.15 * u * u + 0.85 * ein(u, 2.6)) - 0.05 * bump(t, LIFT0 - 0.12, LIFT0 + 0.10)


def win_glow(t):
    a = ramp(t, T_TWO + 0.12, T_TWO + 0.20)          # as the pull-back brings them into frame
    b = ramp(t, T_TWO + 0.22, T_TWO + 0.30)
    fa = 0.6 if 0.04 < t - (T_TWO + 0.12) < 0.08 else 1.0
    return a * fa, b


# ---- the two at the table ----------------------------------------------------------------------------------------------
LAY0, LAY1 = T_IT, T_IT + 0.30       # the reach and the set-down
REL = LAY1                           # the envelope leaves the hand


class Couple:
    def __init__(self):
        self.w = P.Puppet('woman')
        self.m = P.Puppet('man')

    def seated(self, pp, t, sgn, seed):
        """sgn -1: her, at the left end facing right; +1: him, at the right end facing left."""
        x = sgn * 0.66
        yaw = -sgn * 0.55
        po = pp.seat(x, yaw, seat_h=0.47 + FLOOR, breath=0.5 + 0.5 * math.sin(t * 1.9 + seed))
        po['ground'] = FLOOR
        for side in ('near', 'far'):
            a = po['legs'][side]['ankle']
            po['legs'][side]['ankle'] = (a[0], a[1] + FLOOR)
        return po

    def hold(self, pp, po, t, sgn, who):
        """The near hand and its envelope: held up over the table end, reached to the middle and set down."""
        k = pp.k
        d = -sgn
        ew = 0.17 * k
        off = 0.0 if sgn < 0 else -0.10 * k - 0.05 * k     # his envelope sits to the left of his hand
        u_reach = ss((t - LAY0) / (LAY1 - LAY0))
        u_back = ss((t - (REL + 0.04)) / 0.40)
        look = ramp(t, T_IT - 0.9, T_IT - 0.5)
        place = (sgn * (ew / 2 + 0.012), TY + 0.049 * k + 0.004)           # the envelope's centre when set down
        held = (sgn * 0.40 - d * 0.02 * math.sin(t * 1.3), TY + 0.13 + 0.015 * math.sin(t * 1.7 + sgn))
        held = (lerp(held[0], sgn * 0.44, look), lerp(held[1], TY + 0.08, look))
        ang_h = 0.30 * d
        if t < REL:
            cen = (lerp(held[0], place[0], u_reach), lerp(held[1], place[1], u_reach) + 0.05 * math.sin(math.pi * u_reach))
            ea = lerp(ang_h, 0.0, u_reach)
            self._grip(pp, po, cen, ea, off)
            return None
        # set down; the hand comes back to rest on the table edge
        rest = (sgn * 0.28, TY + 0.045)
        grip = self._hand_for(place, 0.0, off, k)
        tgt = (lerp(grip[0], rest[0], u_back), lerp(grip[1], rest[1], u_back) + 0.04 * math.sin(math.pi * u_back))
        self._target(pp, po, tgt)
        po['arms']['near']['hold'] = None
        return place

    @staticmethod
    def _hand_for(cen, ea, off, k):
        r = 0.050 * k + off
        return (cen[0] - math.cos(ea) * r, cen[1] - math.sin(ea) * r)

    def _target(self, pp, po, hand):
        """Put the hand centre at `hand` (solving for the wrist through the forearm direction)."""
        k = pp.k
        arm = po['arms']['near']
        tgt = hand
        for _ in range(3):
            arm['target'] = tgt
            arm['bend'] = (0.5 * (1 if po['yaw'] < 0 else -1), -1.0)
            J = pp.joints(po)
            el, wr = J['elbow_near'], J['wrist_near']
            ux, uy = wr[0] - el[0], wr[1] - el[1]
            L = math.hypot(ux, uy) or 1e-6
            hc = (wr[0] + ux / L * 0.042 * k, wr[1] + uy / L * 0.042 * k)
            tgt = (tgt[0] + hand[0] - hc[0], tgt[1] + hand[1] - hc[1])
            sh = J['sh_near']
            dx, dy = tgt[0] - sh[0], tgt[1] - sh[1]
            dl = math.hypot(dx, dy)
            lim = 0.995 * (pp.upper + pp.fore)
            if dl > lim:                    # out of reach: point the arm, do not run away
                tgt = (sh[0] + dx * lim / dl, sh[1] + dy * lim / dl)
        arm['target'] = tgt
        return J

    def _grip(self, pp, po, cen, ea, off):
        k = pp.k
        hand = self._hand_for(cen, ea, off, k)
        J = self._target(pp, po, hand)
        el, wr = J['elbow_near'], J['wrist_near']
        base = math.atan2(wr[1] - el[1], wr[0] - el[0])
        po['arms']['near']['hold'] = ('envelope', ea - base, off)

    def pose(self, who, t):
        sgn = -1 if who == 'w' else 1
        pp = self.w if who == 'w' else self.m
        po = self.seated(pp, t, sgn, 1.0 if who == 'w' else 2.4)
        hd = po['head']
        each = ramp(t, T_CHANGES + 0.3, T_ANSWER + 0.2) * (1 - ramp(t, 200.35, 200.75)) + ramp(t, REL + 0.25, REL + 0.65)
        down = (1 - ramp(t, T_CHANGES + 0.2, T_ANSWER)) + ramp(t, 200.35, 200.75) * (1 - ramp(t, REL + 0.25, REL + 0.65))
        hd['yaw'] = po['yaw'] * (0.95 + 0.15 * each)
        hd['pitch'] = -0.32 * down + 0.04 * each
        hd['gaze'] = (-sgn * 0.35 * each, -0.55 * down)
        hd['lid'] = 0.06 + 0.18 * down
        hd['smile'] = 0.25 + 0.45 * each * ramp(t, T_ANSWER - 0.2, T_ANSWER + 0.6) + 0.35 * ramp(t, REL + 0.3, REL + 0.8)
        hd['brow'] = 0.20 * each + 0.25 * bump(t, T_HOUSEHOLD - 0.2, T_HOUSEHOLD + 0.9)
        hd['blink'] = blink_at(t, 1.3 if who == 'w' else 2.2, 3.2, extra=(T_ANSWER - 0.1,) if who == 'w' else (T_ANSWER + 0.05,))
        if who == 'm':
            hd['pitch'] += -0.10 * bump(t, T_HOUSEHOLD + 0.2, T_HOUSEHOLD + 0.8) - 0.08 * bump(t, REL + 0.45, REL + 0.95)   # nods
        else:
            hd['tilt'] = 0.06 * each * ramp(t, T_HOUSEHOLD - 0.2, T_HOUSEHOLD + 0.4)
            po['lean'] = po.get('lean', 0.06) + 0.05 * bump(t, T_HOUSEHOLD - 0.3, 200.6)
        # the far arm rests on the thigh, the near hand holds the envelope
        po['arms']['far']['a1'], po['arms']['far']['a2'] = 0.35, 1.05
        # lean over the table to reach the middle, and stay a little forward after
        po['lean'] = po.get('lean', 0.06) + 0.22 * ss((t - (LAY0 - 0.12)) / 0.30) * (1 - 0.55 * ss((t - (REL + 0.12)) / 0.45))
        placed = self.hold(pp, po, t, sgn, who)
        po['shrug'] = 0.15 * bump(t, LAY0 - 0.1, LAY1 + 0.2)
        return po, placed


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
            kp = th.proj(-1.20, 1.17, ZB - 0.35)
            sk = th.scale(ZB - 0.35)
            c.drawOval(skia.Rect.MakeXYWH(kp[0] - 0.13 * sk, kp[1] - 0.22 * sk, 0.26 * sk, 0.22 * sk), th.paper((176, 60, 44)))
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
        pw, ew_ = cp.pose('w', t)
        pm, em_ = cp.pose('m', t)
        Lp = tuple(float(v) for v in WARM * 0.92)
        rim_w = (1.5 * k, 1.2 * k, (255, 214, 160), 0.45)
        rim_m = (-1.5 * k, 1.2 * k, (255, 214, 160), 0.45)
        # their bodies, then the table over their laps and knees, then the near arms and hands over the table
        cp.w.draw(th, pw, ZT, light=Lp, rim=rim_w, contact=0.35, layers=('back', 'body', 'hair'))
        cp.m.draw(th, pm, ZT, light=Lp, rim=rim_m, contact=0.35, layers=('back', 'body', 'hair'))
        Q = th.quad

        def table_front(c):
            top = Q([(-0.50, TY, ZT - 0.42), (0.50, TY, ZT - 0.42), (0.50, TY, ZT + 0.42), (-0.50, TY, ZT + 0.42)])
            c.drawPath(top, th.paper((150, 98, 60), tile_px=240, seed=11))
            th.edge(c, top, rgb255=(255, 226, 180), a=0.45)
            for sx in (-1, 1):
                c.drawPath(Q([(sx * 0.44 - 0.035, FLOOR, ZT - 0.38), (sx * 0.44 + 0.035, FLOOR, ZT - 0.38), (sx * 0.44 + 0.035, TY - 0.05, ZT - 0.38), (sx * 0.44 - 0.035, TY - 0.05, ZT - 0.38)]), th.paper((104, 66, 40)))
            ap = Q([(-0.47, TY - 0.13, ZT - 0.40), (0.47, TY - 0.13, ZT - 0.40), (0.47, TY - 0.04, ZT - 0.40), (-0.47, TY - 0.04, ZT - 0.40)])
            c.drawPath(ap, th.paper((120, 78, 46)))
            ed = Q([(-0.50, TY - 0.045, ZT - 0.42), (0.50, TY - 0.045, ZT - 0.42), (0.50, TY, ZT - 0.42), (-0.50, TY, ZT - 0.42)])
            c.drawPath(ed, th.paper((132, 86, 52)))
            th.edge(c, ed, rgb255=(255, 226, 180), a=0.6)
        th.sheet(table_front, shadow=(0, 4 * k, 6 * k, 0.4), light=Lp)
        cp.w.draw(th, pw, ZT, light=Lp, rim=rim_w, contact=0.0, layers=('front',))
        cp.m.draw(th, pm, ZT, light=Lp, rim=rim_m, contact=0.0, layers=('front',))
        for placed in (ew_, em_):
            if placed is not None:
                draw_envelope(th, placed, 0.0, ZT, light=Lp, k=cp.w.k)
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
          (round(REL, 3), 'two envelopes set down side by side on the table (two soft taps, 0.03 s apart)'),
          (round(T_TWO + 0.12, 3), 'the left front window lights'),
          (round(T_TWO + 0.22, 3), 'the right front window lights'),
          (MOVES[0][0], 'camera moves in to the table (to %.2f)' % MOVES[0][1]),
          (MOVES[1][0], 'camera draws back to the windows (to %.2f)' % MOVES[1][1])]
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
