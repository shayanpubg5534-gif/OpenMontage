#!/usr/bin/env python3
"""One paycheck (film 170.61 to 193.34 s, frames 5118 to 5799).

"On a single paycheck, the clock looks harsher. For a man earning the median full-time pay, it more than doubled,
from 5.2 years to 11 and a half. For a woman on her own full-time pay, it was already 8.8 years in 1970, and nearly
14 by 2025."

The paper street at the gate of a walk, one stone a year (1.7 m a stone, as on the street). The yard rises behind
its picket fence, so the walk climbs the frame to the blue house with the red door; a gate sign on two posts carries
the number: a big split flap for the value and a small one for the year, turned by one mechanism.

    170.6  cut in. Gold 1970 light; the walk is 5.2 stones; the sign is blank. A man walks in along the sidewalk
           with one pay envelope and stops at the gate, looking up the walk at the door.
    174.5  "for a man earning ...": he lifts his envelope to his chest.
    177.0  "it more than doubled": the stones' numerals light one by one, 1 to 5 and the fifth of a stone.
    178.56 "5.2": the sign flips to 5.2 . 1970. He glances at it.
    179.56 "years": the light turns teal; the house slides away up the walk, new stones under it.
    180.30 "11": the sign flips to 11.5 . 2025; the door settles at eleven and a half on "half".
    181.1  he lowers the envelope, his shoulders drop; 181.62 a sigh; 181.92 he turns, head first, stepping round;
           182.42 he walks off left, tired and unhurried (r2).
    182.2  reset: the light goes back to gold, the sign turns to blank flaps, the house slides back to 8.8.
    183.15 a woman walks in with one envelope, once he is out of frame (r2); lifts it as she stops.
    184.4  "already": the numerals light 1 to 8 and most of a ninth. 185.33 "8.8": 8.8 . 1970.
    189.25 "and": teal; the house slides up the walk and out of the top of the frame.
    189.61 "nearly": the sign flips to NEARLY 14 . 2025. 190.65 she steps back. Hold to the cut at 193.34.

The sign never shows a value beside the wrong year: value and year flaps turn together, through blank, landing on
the first frame of the spoken number. The stones stay countable; the sign carries the number.
The sign is headed DOWN-PAYMENT CLOCK / ONE PAYCHECK (r2), so these years are never read as the home price in
years of income shown on the table just before.

    single_pay.py still T[,T...] OUT_%.jpg [W H]
    single_pay.py events
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for _p in (HERE, PROD, os.path.join(PROD, 'opening'), os.path.join(PROD, 'street')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import common                                                                    # noqa: E402
import people as P                                                               # noqa: E402
from people import Theater, poly, grad, radial, on_plane, ss, ramp, eout, ein, lerp, clamp, bump, bounds, blink_at, smooth, ellipse   # noqa: E402
from dio import Rng                                                              # noqa: E402  (frames/, read only)
import rd                                                                        # noqa: E402
import duo as D2                                                                 # noqa: E402  (the people of the film: street/duo.py)

FPS = common.FPS
F0, F1 = 5118, 5799
T0, T1 = F0 / FPS, (F1 + 1) / FPS
_TM = common.timing()


def W_(line, n):
    return common.word(line, n, _TM)


T_MAN = W_('c1_08.2', 2)             # 174.46 "man"
T_DOUBLED = W_('c1_08.2', 9)         # 177.16 "more"
T_52 = W_('c1_08.2', 13)             # 178.56 "5.2"
T_YEARS1 = W_('c1_08.2', 14)         # 179.56 "years"
T_11 = W_('c1_08.2', 16)             # 180.30 "11"
T_HALF = W_('c1_08.2', 19)           # 181.02 "half"
T_WOMAN = W_('c1_08.3', 0)           # 182.05 "For"
T_ALREADY = W_('c1_08.3', 10)        # 184.99 "already"
T_88 = W_('c1_08.3', 11)             # 185.33 "8.8"
T_AND = W_('c1_08.3', 15)            # 189.26 "and"
T_NEARLY = W_('c1_08.3', 16)         # 189.61 "nearly"
T_2025 = W_('c1_08.3', 19)           # 190.87 "2025"

GOLD = np.array(rd.LAMP_1970_LIN, np.float32)
TEAL = np.array(rd.LAMP_2025_LIN, np.float32)
SIGN_HEADER = 'ONE PAYCHECK'         # a label from the animatic board; set to '' to leave the header off
SIGN_KIND = 'DOWN-PAYMENT CLOCK'      # r2 (Dec 20): above it, which measure this is, so 11.5 is never read as years of income

# ---- the set (metres) ------------------------------------------------------------------------------------------------
CAM = ((0.0, 0.90, -3.6), 0.90, 0.526, 0.0)
ZP = 0.0                             # the sidewalk the two stand on
ZG = 5.4                             # the fence and the gate
XG = -0.3125                         # the walk's centre at the gate
SLX = 0.3034                         # the walk bears right as it climbs
HA, HB = 0.07993, 0.018065           # the yard rises behind the fence: height = HA z + HB z^2 (z metres past the gate)
P_YR = 1.7                           # metres of walk per year of saving (as on the street)
HW = 0.55                            # half the width of the walk
GAPS = 0.09                          # the gap between stones
XM, XWO = -1.21, -1.15               # where he stands, where she stands
XS, ZS = 2.50, 2.9                   # the gate sign
PERP = (0.957, -0.290)               # across the walk, in the ground plane (x, z)


def hill(zz):
    return 0.0 if zz <= 0 else HA * zz + HB * zz * zz


def walk_x(zz):
    return XG + SLX * zz


# ---- what happens when -----------------------------------------------------------------------------------------------
def era25(t):
    """0 = the gold of 1970, 1 = the teal of 2025."""
    return (ss((t - T_YEARS1) / 0.50) * (1 - ss((t - 182.20) / 0.60))
            + ss((t - T_AND) / 0.50))


D_52, D_115, D_88, D_14 = 5.2, 11.5, 8.8, 13.9
M_SIGH, M_TURN, M_GO = 181.62, 181.92, 182.42      # r2: he sighs, turns, and walks off


def door_years(t):
    """Where the door stands on the walk, in years of walking."""
    if t < 179.75:
        return D_52
    if t < 182.30:
        u = (t - 179.75) / (T_HALF + 0.08 - 179.75)
        return lerp(D_52, D_115, ss(u) * 0.9 + 0.1 * eout(u, 2.0) if u < 1 else 1.0)
    if t < 189.40:
        return lerp(D_115, D_88, ss((t - 182.30) / 1.10))
    u = clamp((t - 189.40) / 1.20)
    return lerp(D_88, D_14, u * u * (3 - 2 * u) * 0.7 + 0.3 * ein(u, 2.0))


def stone_lit(i, t, appear):
    """How lit stone i's numeral is (0..1). appear: when the stone was completed by the sliding door (or None)."""
    if t < 182.20:
        if i <= 4:
            t_on = T_DOUBLED - 0.12 + 0.27 * i
        elif i == 5 and appear is None:
            t_on = T_52 - 0.16
        else:
            t_on = appear if appear is not None else 1e9
        return ramp(t, t_on, t_on + 0.12)
    if t < 184.0:
        return 1 - ramp(t, 182.20, 182.50)
    if i <= 7:
        t_on = T_ALREADY - 0.60 + 0.10 * i
    elif i == 8 and t < 189.40:
        t_on = T_88 - 0.12
    else:
        t_on = appear if appear is not None else 1e9
    return ramp(t, t_on, t_on + 0.10)


# ---- the sign: (landing frame, value, year); value and year turn together, through blank ------------------------------
def _fr(t):
    return int(round(t * FPS))


SIGN = [(_fr(T_52), '5.2', '1970'), (_fr(T_11), '11.5', '2025'), (_fr(182.30), '', ''),
        (_fr(T_88), '8.8', '1970'), (_fr(T_NEARLY), 'NEARLY 14', '2025')]
FLIP = 8                             # frames: four to blank, four to the new reading, which lands on the word


def sign_state(f):
    """(value now, value before, year now, year before, flap progress 0..1, landing frame)."""
    idx = [j for j in range(len(SIGN)) if f >= SIGN[j][0] - FLIP]
    if not idx:
        return '', '', '', '', 1.0, -999
    i = idx[-1]
    land, val, yr = SIGN[i]
    pval, pyr = (SIGN[i - 1][1], SIGN[i - 1][2]) if i > 0 else ('', '')
    u = min(1.0, max(0.0, (f - (land - FLIP)) / float(FLIP)))
    return val, pval, yr, pyr, u, land


# ---- the people ------------------------------------------------------------------------------------------------------
# December 25: the same two people as everywhere else in the film (street/cast.py), on the couple's skeleton (street/duo.py).
# Their steps keep the times they had, so the sound under them does not move.
T_BACK = 190.36                      # she steps back: the near foot lands on 190.62, the far one on 190.92


class People:
    def __init__(self):
        m = self.m = D2.Person('single_m', -2.55, 3.0, yaw=0.42)
        w = self.w = D2.Person('single_w', -2.60, 1.0, yaw=0.40)
        self.te_m = m.walk(XM, 170.95, step=0.60, tstep=0.46, first='far')
        m.walk(-3.30, M_GO - 0.02, step=0.66, tstep=0.46, first='near')
        self.te_w = w.walk(XWO, 183.24, step=0.56, tstep=0.42, first='far')                    # once he is out of the frame
        a, b = D2.stance(w.f, XWO, 0.40 * D2.Q90), D2.stance(w.f, XWO - 0.30, 0.40 * D2.Q90)
        bk = D2.Back(w.f, XWO, XWO - 0.30, T_BACK, T_BACK + 0.90, a, b)
        bk.body = 0.40 * D2.Q90
        w.walks.append(bk)
        w.x = XWO - 0.30
        self.back = bk

        te = self.te_m
        m.look(160, yaw=0.80, smile=0.10)
        m.look(te - 0.25, yaw=0.60, pitch=0.24, gx=0.30, gy=0.30, smile=0.22, brow=0.2)       # up the walk, at the door
        m.look(T_MAN + 0.10, pitch=0.02, gx=0.35, gy=-0.55, smile=0.12)                       # a look at what is in his hand
        m.look(T_MAN + 1.15, pitch=0.24, gx=0.30, gy=0.30, brow=0.35)
        m.look(T_52 - 0.10, yaw=0.80, pitch=0.12, gx=0.55, gy=0.12, smile=0.05, brow=0.45)    # the sign
        m.look(179.62, yaw=0.62, pitch=0.30, gx=0.30, gy=0.45, smile=-0.05, brow=0.55)        # the door goes, and his eyes with it
        m.look(180.25, pitch=0.34, gy=0.65, open=0.35, worry=0.45, brow=0.8)
        m.look(181.00, pitch=-0.12, gy=-0.45, open=0.0, smile=-0.45, worry=0.75, brow=0.1, slump=0.45, lid=0.14, T=0.60)
        m.look(M_TURN - 0.06, yaw=-0.86, gx=0.10, pitch=-0.16, gy=-0.35, smile=-0.40, worry=0.6, T=0.50)

        te = self.te_w
        w.look(160, yaw=0.80, smile=0.12)
        w.look(te - 0.25, yaw=0.58, pitch=0.24, gx=0.30, gy=0.30, smile=0.22, brow=0.2)
        w.look(T_88 - 0.10, yaw=0.80, pitch=0.12, gx=0.55, gy=0.12, smile=0.02, brow=0.45)
        w.look(T_88 + 1.25, yaw=0.58, pitch=0.24, gx=0.30, gy=0.30, brow=0.25, worry=0.25)
        w.look(187.55, pitch=0.02, gx=0.35, gy=-0.55, worry=0.35)                             # down at one paycheck, and up again
        w.look(188.65, pitch=0.24, gy=0.30, worry=0.30)
        w.look(189.36, pitch=0.34, gx=0.30, gy=0.70, smile=0.0, brow=0.75, open=0.35, worry=0.45)
        w.look(T_BACK - 0.05, pitch=0.36, brow=0.9, worry=0.7, smile=-0.25)
        w.look(191.45, open=0.0, brow=0.5)
        w.look(192.15, pitch=-0.08, gy=-0.50, smile=-0.45, worry=0.8, slump=0.35, lid=0.12, T=0.60)

        m.hands['R'] = self.paper(m, lambda t: D2.tr(t, (T_MAN - 0.05, 0.0), (T_MAN + 0.65, 1.0), (181.08, 1.0), (181.90, 0.0)))
        w.hands['R'] = self.paper(w, lambda t: D2.tr(t, (self.te_w - 0.05, 0.0), (self.te_w + 0.65, 1.0)), lambda t: ss((t - T_BACK) / 0.8))

    @staticmethod
    def paper(P_, lift, close=lambda t: 0.0):
        """The pay envelope, brought up in front of the chest; close: held nearer."""
        def fn(t, po):
            u = lift(t)
            if u <= 0:
                return None
            k, c = P_.p.k, close(t)
            px, py = po['pelvis']
            return (px + lerp(0.300, 0.255, c) * k, py + lerp(0.250, 0.285, c) * k, u, (-0.45, -1.0),
                    dict(z=-0.14, hand=(0.86, 0.50, 0.05), palm=(0.05, 0.10, 1.0), curl=0.30, spread=0.10))
        return fn

    def shown(self, t):
        """Who is on the sidewalk at t."""
        return [q for q, a, b in ((self.m, 0.0, 184.6), (self.w, 183.0, 999.0)) if a < t < b]


def _mix(a, b, u):
    if isinstance(a, dict):
        return {k_: (_mix(a[k_], b[k_], u) if k_ in b else a[k_]) for k_ in a}
    if isinstance(a, tuple) and a and isinstance(a[0], (int, float)) and len(a) == len(b):
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return lerp(a, b, u)
    return b if u >= 0.5 else a


# ---- the scene -------------------------------------------------------------------------------------------------------
ERA_C = {
    # lawn paper, lawn light (rgb multiplier), sky glow at the top, paving, fence paper, edge colour, tint for paper
    '1970': dict(lawn=(46, 84, 50), lawn_l=(1.20, 0.92, 0.48), pave=(196, 186, 160), fence=(206, 196, 168), edge=(255, 232, 170),
                 tint=(1.30, 1.00, 0.58), lamp=GOLD, veil=(0.20, 0.15, 0.06)),
    '2025': dict(lawn=(30, 82, 72), lawn_l=(0.62, 0.92, 0.92), pave=(170, 186, 180), fence=(150, 172, 166), edge=(170, 236, 226),
                 tint=(0.82, 1.00, 1.02), lamp=TEAL, veil=(0.04, 0.17, 0.16)),
}


def era_mix(w):
    a, b = ERA_C['1970'], ERA_C['2025']
    return {n: (np.asarray(a[n], np.float32) * (1 - w) + np.asarray(b[n], np.float32) * w) for n in ('tint', 'lamp', 'edge', 'lawn_l', 'veil')}


class Scene:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.th = Theater(W, H)
        self.pp = People()
        r = Rng(11)
        # trees on the rise, left and right of the house (x, z past the gate, height, seed)
        self.trees = [(-6.2, 5.5, 5.2, 3), (-10.5, 12.0, 6.0, 5), (-4.6, 17.0, 5.6, 7), (8.6, 4.0, 5.4, 9), (12.5, 13.0, 6.2, 13),
                      (9.0, 21.0, 5.8, 17), (-9.0, 26.0, 6.4, 19)]
        self.r = r

    # --- geometry
    def G(self, x, zz):
        return self.th.proj(x, hill(zz), ZG + zz)

    def stone_quad(self, s0, s1):
        q = []
        for (s, u) in ((s1, -1), (s1, 1), (s0, 1), (s0, -1)):
            x = walk_x(s) + u * PERP[0] * HW
            zz = s + u * PERP[1] * HW
            q.append(self.G(x, zz))
        return q

    # --- the static stage, one run per era
    def g_back(self, th, era):
        W, H, k = th.W, th.H, th.k
        E = ERA_C[era]
        tint = np.asarray(E['tint'], np.float32)
        edge = E['edge']
        G = self.G
        # the rise: lawn from the fence to beyond the top of the frame, lit warmer near the house and darker at the sides
        pts = [G(x, 0.0) for x in np.linspace(-40, 40, 9)] + [G(x, 60.0) for x in np.linspace(40, -40, 9)]
        lawn = poly(pts)
        hx, hy_ = G(walk_x(12.0), 12.0)
        yy, xx = th.yy, th.xx
        pool = np.exp(-(((xx - hx) / (900 * k)) ** 2 + ((yy - hy_) / (700 * k)) ** 2))
        lit = (0.20 + 0.30 * pool + 0.10 * np.clip(1 - yy / H, 0, 1))[..., None] * np.asarray(E['lawn_l'], np.float32)

        def lawn_d(c):
            c.drawPath(lawn, th.paper(E['lawn'], tile_px=420, seed=4))
            # the rise drawn in a few faint contour cuts, so the slope reads
            cp = th.flat((0, 0, 0), 0.10, stroke=1.2 * k)
            for zz in np.arange(2.0, 40.0, 2.4):
                path = skia.Path()
                for i, x in enumerate(np.linspace(-30, 30, 25)):
                    p = G(x, zz)
                    path.moveTo(*p) if i == 0 else path.lineTo(*p)
                c.drawPath(path, cp)
        th.sheet(lawn_d, light=lit)

        # trees on the rise, cut from dark paper
        def trees(c):
            for (x, zz, h, seed) in sorted(self.trees, key=lambda q: -q[1]):
                rr = Rng(seed)
                s = th.scale(ZG + zz)
                bx, by = G(x, zz)
                trunk = poly([(bx - 0.13 * s, by), (bx + 0.13 * s, by), (bx + 0.07 * s, by - 0.55 * h * s), (bx - 0.07 * s, by - 0.55 * h * s)])
                c.drawPath(trunk, th.paper((30, 24, 18)))
                crown = skia.Path()
                for _ in range(9):
                    ox, oy = rr.u(-0.32, 0.32) * h, rr.u(0.50, 0.92) * h
                    rx_ = rr.u(0.18, 0.30) * h
                    crown.addOval(skia.Rect.MakeXYWH(bx + ox * s - rx_ * s, by - oy * s - rx_ * 0.85 * s, 2 * rx_ * s, 1.7 * rx_ * s))
                crown = skia.Op(crown, skia.Path(), skia.PathOp.kUnion_PathOp)
                c.drawPath(crown, th.paper((16, 34, 28) if era == '2025' else (40, 40, 18), tile_px=260, seed=seed))
                th.edge(c, crown, rgb255=edge, a=0.35)
        th.sheet(trees, shadow=(0, 10 * k, 14 * k, 0.45), light=0.55 * tint, blur=0.6 * k)

        # the verge in front of the fence, the sidewalk, the curb
        def ground(c):
            c.drawPath(th.quad([(-30, 0, 1.45), (30, 0, 1.45), (30, 0, ZG), (-30, 0, ZG)]), th.paper(E['lawn'], tile_px=360, seed=6))
            c.drawPath(th.quad([(-30, 0, -2.0), (30, 0, -2.0), (30, 0, 1.45), (-30, 0, 1.45)]), th.paper(E['pave'], tile_px=320, seed=2))
            jl = th.flat((0, 0, 0), 0.28, stroke=1.4 * k)
            for xj in np.arange(-12, 12.1, 1.5):
                c.drawLine(*th.proj(xj, 0, -2.0), *th.proj(xj, 0, 1.45), jl)
            c.drawLine(*th.proj(-30, 0, 1.45), *th.proj(30, 0, 1.45), th.flat((0, 0, 0), 0.35, stroke=1.6 * k))
            # the path from the sidewalk to the gate
            c.drawPath(th.quad([(XG - HW, 0, 1.45), (XG + HW, 0, 1.45), (XG + HW, 0, ZG), (XG - HW, 0, ZG)]), th.paper(E['pave'], tile_px=300, seed=8))
            for zj in np.arange(1.45, ZG, 0.9):
                c.drawLine(*th.proj(XG - HW, 0, zj), *th.proj(XG + HW, 0, zj), jl)
        lit_g = (0.26 + 0.16 * np.clip((yy - 0.66 * H) / (0.34 * H), 0, 1))[..., None] * tint
        th.sheet(ground, light=lit_g)

        # the picket fence, the gate posts, the open gate
        F = lambda x, y: th.proj(x, y, ZG)

        def fence(c):
            p = th.paper(E['fence'], tile_px=300)
            for (a, b) in ((-30, XG - 0.95), (XG + 0.95, 30)):
                for y0 in (0.28, 0.66):
                    c.drawPath(poly([F(a, y0), F(b, y0), F(b, y0 + 0.09), F(a, y0 + 0.09)]), p)
            for i in range(-80, 80):
                x = XG + 0.95 + 0.25 * i if i >= 0 else XG - 0.95 + 0.25 * i
                if abs(x - XG) < 1.0:
                    continue
                pk = poly([F(x - 0.075, 0), F(x + 0.075, 0), F(x + 0.075, 0.86), F(x, 0.96), F(x - 0.075, 0.86)])
                c.drawPath(pk, p)
                th.edge(c, pk, rgb255=edge, width=1.0, a=0.5)
            for sx in (-1, 1):
                px = XG + sx * 0.88
                post = poly([F(px - 0.11, 0), F(px + 0.11, 0), F(px + 0.11, 1.20), F(px, 1.32), F(px - 0.11, 1.20)])
                c.drawPath(post, p)
                th.edge(c, post, rgb255=edge, a=0.7)
            # the gate, swung open into the yard on the left post
            gq = [th.proj(XG - 0.80, 0.10, ZG), th.proj(XG - 0.62, 0.10, ZG + 0.85), th.proj(XG - 0.62, 0.92, ZG + 0.85), th.proj(XG - 0.80, 0.92, ZG)]
            c.drawPath(poly(gq), th.paper(tuple(int(v * 0.85) for v in E['fence'])))
            th.edge(c, poly(gq), rgb255=edge, a=0.5)
        th.sheet(fence, shadow=(0, 10 * k, 9 * k, 0.5), light=0.30 * tint)

    # --- the house at the end of the walk
    def house(self, th, zz, e, t):
        k = th.k
        xc, yb, zc = walk_x(zz), hill(zz), ZG + zz
        H_ = lambda x, y: th.proj(xc + x, yb + y, zc)
        s = th.scale(zc)
        if H_(0, 0)[1] < -10:
            return None
        hw_ = 3.0
        wall = poly([H_(-hw_, -0.4), H_(hw_, -0.4), H_(hw_, 2.35), H_(-hw_, 2.35)])
        roof = poly([H_(-hw_ - 0.35, 2.28), H_(hw_ + 0.35, 2.28), H_(hw_ - 0.30, 3.95), H_(-hw_ + 0.30, 3.95)])
        chim = poly([H_(1.9, 3.6), H_(2.4, 3.6), H_(2.4, 4.5), H_(1.9, 4.5)])
        door = poly([H_(-0.40, 0.08), H_(0.40, 0.08), H_(0.40, 1.62), H_(-0.40, 1.62)])
        trim = poly([H_(-0.56, 0.0), H_(0.56, 0.0), H_(0.56, 1.76), H_(-0.56, 1.76)])
        step = poly([H_(-0.75, -0.06), H_(0.75, -0.06), H_(0.75, 0.08), H_(-0.75, 0.08)])
        wins = [poly([H_(sx * 1.85 - 0.50, 0.80), H_(sx * 1.85 + 0.50, 0.80), H_(sx * 1.85 + 0.50, 1.82), H_(sx * 1.85 - 0.50, 1.82)]) for sx in (-1, 1)]
        edge = tuple(int(v) for v in e['edge'])
        bx = bounds([H_(-hw_ - 0.5, -0.5), H_(hw_ + 0.5, 4.6)])
        tint = e['tint']

        def draw(c):
            c.drawPath(chim, th.paper((70, 52, 46)))
            c.drawPath(roof, th.paper((20, 30, 40), tile_px=300))
            pl = th.flat((0, 0, 0), 0.25, stroke=1.0 * k)
            for i in range(1, 7):
                y = 2.28 + (3.95 - 2.28) * i / 7
                xl = hw_ + 0.35 - 0.65 * i / 7
                c.drawLine(*H_(-xl, y), *H_(xl, y), pl)
            th.edge(c, roof, rgb255=edge, a=0.5)
            c.drawPath(wall, th.paper((150, 176, 172), tile_px=340))
            for i in range(1, 12):
                y = 2.35 * i / 12
                c.drawLine(*H_(-hw_, y), *H_(hw_, y), th.flat((0, 0, 0), 0.14, stroke=0.9 * k))
            th.edge(c, wall, rgb255=edge, a=0.45)
            for wp in wins:
                c.drawPath(wp, th.paper((214, 226, 216)))
            c.drawPath(trim, th.paper((214, 226, 216)))
            c.drawPath(door, th.paper((150, 44, 30)))
            pp_ = th.flat((0, 0, 0), 0.30, stroke=1.0 * k)
            for (xa, ya, xb, yb_) in [(-0.30, 0.95, -0.05, 1.50), (0.05, 0.95, 0.30, 1.50), (-0.30, 0.22, -0.05, 0.80), (0.05, 0.22, 0.30, 0.80)]:
                a, b = H_(xa, yb_), H_(xb, ya)
                c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), pp_)
            c.drawCircle(*H_(0.28, 0.85), 0.035 * s, th.flat((0.75, 0.55, 0.22)))
            c.drawPath(step, th.paper((170, 180, 172)))
        hx, hyc = H_(0, 1.2)
        light = (0.30 + 0.62 * np.exp(-(((th.xx - hx) / (3.2 * s)) ** 2 + ((th.yy - hyc) / (2.4 * s)) ** 2)))[..., None] * tint
        th.sheet(draw, shadow=(0, 8 * k, 12 * k, 0.5), light=light, box=bx)

        # lit windows, and the door outlined in the lamp of its year
        def glass(c):
            p = skia.Paint(AntiAlias=True)
            p.setColor4f(skia.Color4f(1.0, 0.80, 0.50, 1))
            for sx in (-1, 1):
                c.drawPath(poly([H_(sx * 1.85 - 0.44, 0.86), H_(sx * 1.85 + 0.44, 0.86), H_(sx * 1.85 + 0.44, 1.76), H_(sx * 1.85 - 0.44, 1.76)]), p)
        th.glow(glass, gain=0.75, box=bx)

        def bars(c):
            bp = th.flat((0.02, 0.02, 0.02), 1.0, stroke=max(1.0, 0.05 * s))
            for sx in (-1, 1):
                c.drawLine(*H_(sx * 1.85, 0.86), *H_(sx * 1.85, 1.76), bp)
                c.drawLine(*H_(sx * 1.85 - 0.44, 1.31), *H_(sx * 1.85 + 0.44, 1.31), bp)
        th.sheet(bars, light=0.5, box=bx)
        dp = poly([H_(-0.44, 0.06), H_(-0.44, 1.66), H_(0.44, 1.66), H_(0.44, 0.06)], close=False)
        th.lamp(lambda c: c.drawPath(dp, th.flat((1, 1, 1), 1, stroke=max(2.0, 0.045 * s))), bx, e['lamp'], gain=1.5, soft=10.0, softgain=0.45)
        return H_

    # --- the stones
    def stones(self, th, zz_door, t, e):
        k = th.k
        out = []
        n_full = int(zz_door // P_YR + 1)
        for i in range(n_full + 1):
            s0 = i * P_YR + GAPS
            s1_full = (i + 1) * P_YR - GAPS
            s1 = min(s1_full, zz_door - 0.05)
            if s1 - s0 < 0.06:
                continue
            full = s1 >= s1_full - 1e-6
            out.append((i, s0, s1, full))
        edge = tuple(int(v) for v in e['edge'])
        tint = e['tint']
        for (i, s0, s1, full) in reversed(out):
            q = self.stone_quad(s0, s1)
            path = poly(q)
            bx = bounds(q, 4)
            th.sheet(lambda c, path=path, i=i: (c.drawPath(path, th.paper((196, 202, 190), tile_px=300, seed=i + 2)), th.edge(c, path, rgb255=edge, a=0.6)),
                     shadow=(3 * k, 5 * k, 5 * k, 0.55), light=0.40 * tint, box=bx)
            if not full:
                continue
            # when this stone was completed by the sliding door (for numerals that light as they are laid)
            appear = self.appear_time(i, t)
            g = stone_lit(i, t, appear)
            num = self.numeral(th, str(i + 1), q, s1 - s0)
            th.sheet(lambda c, num=num: c.drawPath(num, th.flat((0.02, 0.02, 0.02), 0.55)), light=1.0, box=bx)
            if g > 0.01:
                th.lamp(lambda c, num=num: c.drawPath(num, th.flat((1, 1, 1))), bx, e['lamp'], gain=1.5 * g, soft=8.0, softgain=0.35)

    def appear_time(self, i, t):
        """The time the door's slide completed stone i, if it did in the current slide; else None."""
        need = (i + 1) * P_YR - GAPS + 0.05                # door position (m) at which the stone is whole
        if need <= D_52 * P_YR + 1e-6:
            return None
        if t < 182.30:
            lo, hi = 179.75, 182.30
        elif t >= 189.40:
            lo, hi = 189.40, 193.40
        else:
            return None
        if need <= (D_88 * P_YR if lo > 185 else D_52 * P_YR):
            return None
        a, b = lo, hi
        if door_years(b) * P_YR < need:
            return None
        for _ in range(30):
            m = (a + b) / 2
            if door_years(m) * P_YR >= need:
                b = m
            else:
                a = m
        return b

    def numeral(self, th, lab, q, length):
        cap = min(0.62, length * 0.45) * 100
        tp, _ = th.text(lab, HW * 100, 0, cap, font='Fraunces-600.ttf', wght=None)
        m = skia.Matrix()
        m.setTranslate(0, length * 100 * 0.5 + cap * 0.5)
        tp.transform(m)
        return on_plane(tp, 2 * HW * 100, length * 100, q)

    # --- the gate sign
    def sign(self, th, f, t, e):
        k = th.k
        Cs = lambda x, y: th.proj(XS + x, y, ZS)
        s = th.scale(ZS)
        hd2 = 0.13 if SIGN_KIND else 0.0                   # r2: the board grows upwards for the second header line
        bw, bh, top = 1.40, 1.02 + hd2, 1.80 + hd2
        bx0, by0 = Cs(-bw / 2, top)
        bx1, by1 = Cs(bw / 2, top - bh)
        board = skia.Path()
        board.addRoundRect(skia.Rect.MakeLTRB(bx0, by0, bx1, by1), 7 * k, 7 * k)
        cxm = (bx0 + bx1) / 2
        vr = skia.Rect.MakeLTRB(bx0 + 0.06 * s, by0 + ((0.17 if SIGN_HEADER else 0.10) + hd2) * s, bx1 - 0.06 * s, by0 + ((0.69 if SIGN_HEADER else 0.62) + hd2) * s)
        cap_y = 0.095 * s
        yb = by1 - 0.10 * s
        f_lab = dict(font='Inter-SemiBold.otf', wght=None, track=0.12)
        full_w = th.text('YEARS · 2025', 0, 0, cap_y, **f_lab)[1]
        left_w = th.text('YEARS · ', 0, 0, cap_y, **f_lab)[1]
        lx0 = cxm - full_w / 2
        yr_x = lx0 + left_w + cap_y * 0.12
        yr_w = full_w - left_w - cap_y * 0.12
        ytab = skia.Rect.MakeLTRB(yr_x - 0.22 * cap_y, yb - 1.30 * cap_y, yr_x + yr_w + 0.22 * cap_y, yb + 0.32 * cap_y)
        edge = tuple(int(min(255, v + 14)) for v in e['edge'])
        box = bounds([Cs(-bw / 2 - 0.2, -0.05), Cs(bw / 2 + 0.2, top + 0.1)])

        def body(c):
            pst = th.paper((150, 140, 120), tile_px=300)
            for sx in (-0.44, 0.44):
                post = poly([Cs(sx - 0.05, 0), Cs(sx + 0.05, 0), Cs(sx + 0.05, top - 0.05), Cs(sx - 0.05, top - 0.05)])
                c.drawPath(post, pst)
                th.edge(c, post, rgb255=edge, a=0.5)
            c.drawPath(board, th.paper((44, 52, 54), tile_px=260))
            th.edge(c, board, rgb255=edge, a=0.55)
            for r in (vr, ytab):
                fp = skia.Path()
                fp.addRoundRect(r, 4 * k, 4 * k)
                c.drawPath(fp, th.paper((10, 12, 13)))
                th.edge(c, fp, rgb255=(120, 130, 128), width=0.8, a=0.35)
        th.sheet(body, shadow=(0, 14 * k, 12 * k, 0.5), light=0.40 * e['tint'], box=box)

        now, prev, year, pyear, u, land = sign_state(f)
        if u < 0.5:
            uu, a_v, b_v, a_y, b_y = 2 * u, prev, '', pyear, ''
        else:
            uu, a_v, b_v, a_y, b_y = 2 * u - 1, '', now, '', year

        def value_glyph(v):
            if not v:
                return None
            cy = vr.centerY()
            if v.startswith('NEARLY'):
                big = th.text(v.split()[1], 0, 0, 0.28 * s, font='Fraunces-600.ttf', wght=None)
                sm = th.text('NEARLY', 0, 0, 0.10 * s, font='Inter-SemiBold.otf', wght=None, track=0.10)
                gap = 0.05 * s
                tot = sm[1] + gap + big[1]
                x0 = vr.centerX() - tot / 2
                p1, _ = th.text('NEARLY', x0, cy + 0.14 * s, 0.10 * s, align='l', font='Inter-SemiBold.otf', wght=None, track=0.10)
                p2, _ = th.text(v.split()[1], x0 + sm[1] + gap, cy + 0.14 * s, 0.28 * s, align='l', font='Fraunces-600.ttf', wght=None)
                p1.addPath(p2)
                return p1
            return th.text(v, vr.centerX(), cy + 0.15 * s, 0.30 * s, font='Fraunces-600.ttf', wght=None)[0]

        def year_glyph(v):
            if not v:
                return None
            return th.text(v, yr_x, yb, cap_y, align='l', **f_lab)[0]

        def flap(c, r, old, new, mid_y, line=True):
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
                    c.drawRect(clip, black)
                if g is not None:
                    c.drawPath(g, wp)
                c.restore()
            c.drawLine(r.left(), mid_y, r.right(), mid_y, th.flat((0.0, 0.0, 0.0), 1, stroke=(2.2 if line is True else 1.4) * k))

        shown = (year if u >= 0.5 else pyear)
        col = GOLD if shown == '1970' else TEAL if shown == '2025' else e['lamp']
        land_pulse = 1.0 + 0.8 * math.exp(-((t - land / FPS) / 0.22) ** 2) if f >= land else 1.0

        def lamps(c):
            flap(c, vr, value_glyph(a_v), value_glyph(b_v), vr.centerY())
            flap(c, ytab, year_glyph(a_y), year_glyph(b_y), yb - 0.5 * cap_y, line='thin')
        th.lamp(lamps, box, col, gain=1.3 * land_pulse, soft=12.0, softgain=0.30)

        def labels(c):
            if SIGN_KIND:
                t0_, _ = th.text(SIGN_KIND, cxm, by0 + 0.115 * s, 0.056 * s, font='Inter-SemiBold.otf', wght=None, track=0.16)
                c.drawPath(t0_, th.flat((0.58, 0.58, 0.56)))
            if SIGN_HEADER:
                t1, _ = th.text(SIGN_HEADER, cxm, by0 + (0.125 + hd2) * s, 0.075 * s, font='Inter-SemiBold.otf', wght=None, track=0.16)
                c.drawPath(t1, th.flat((0.80, 0.80, 0.78)))
            t2, _ = th.text('YEARS ·', lx0, yb, cap_y, align='l', **f_lab)
            c.drawPath(t2, th.flat((0.85, 0.85, 0.85)))
        th.lamp(labels, box, col, gain=1.0, soft=10.0, softgain=0.25)

    # --- one frame
    def frame(self, f):
        t = f / FPS
        th = self.th
        th.set_cam(*CAM)
        th.set_shutter(None)
        th.start('single')
        k = th.k
        w = era25(t)
        e = era_mix(w)
        eras = [('1970', 1.0)] if w < 0.002 else [('2025', 1.0)] if w > 0.998 else [('1970', 1 - w), ('2025', w)]
        th.group('back', eras, self.g_back, keep=True)
        zz_d = door_years(t) * P_YR
        self.house(th, zz_d, e, t)
        # the house's light on the rise around it
        hx, hyc = self.G(walk_x(zz_d), zz_d)
        s = th.scale(ZG + zz_d)

        def pool(c):
            p = skia.Paint()
            p.setShader(radial(hx, hyc, 3.4 * s, [(0.0, (0.30, 0.24, 0.14)), (1.0, (0, 0, 0))]))
            c.drawRect(skia.Rect.MakeWH(th.W, th.H), p)
        th.glow(pool, gain=0.55)
        self.stones(th, zz_d, t, e)
        self.sign(th, f, t, e)
        # the people, on the sidewalk in front of the fence
        L = np.asarray(e['tint'], np.float32) * np.array((0.70, 0.74, 0.76), np.float32)
        warm = np.array((1.02, 0.86, 0.74), np.float32)                              # under the teal sky the house's light keeps their skin alive
        L = tuple(float(v) for v in 1.18 * L * (1 - w) + warm * w)
        env = {'R': lambda wd, F, S, q, s_: D2.envelope(wd, F, S, q, s_, L=tuple(1.05 * v for v in L))}
        for pp in self.pp.shown(t):
            pp.draw(D2.Stage(th), t, ZP, light=L, rim=0.6, contact=0.6, held=env)
        th.veil(e['veil'], 0.06, 0, th.H * 0.25)
        return th.develop(bloom=0.70, thresh=0.80, grain=0.014, exposure=1.50, frame=f)


# ---- events for sound ------------------------------------------------------------------------------------------------
def _events():
    pp = People()
    ev = []
    for who, wk in (('his', pp.m.walks[0]), ('his', pp.m.walks[1]), ('her', pp.w.walks[0])):
        for (tt, foot) in wk.land:
            if T0 <= tt < T1:
                ev.append((round(tt, 3), 'footstep, %s (sidewalk)' % who))
    ev += [(round(T_MAN + 0.05, 3), 'he lifts his pay envelope (paper)'),
           (round(T_DOUBLED - 0.12, 3), 'stone numerals light one by one, 1 to 5 (soft ticks, every 0.27 s)'),
           (round(T_52 - FLIP / FPS, 3), 'sign flaps turn (two turns), landing 5.2 . 1970 at %.3f' % (SIGN[0][0] / FPS)),
           (round(T_YEARS1, 3), 'light turns from gold to teal'),
           (179.75, 'the house slides away up the walk (paper on paper, 1.35 s); stones laid under it'),
           (round(T_11 - FLIP / FPS, 3), 'sign flaps turn, landing 11.5 . 2025 at %.3f' % (SIGN[1][0] / FPS)),
           (round(T_HALF + 0.08, 3), 'the house settles at eleven and a half (soft thud)'),
           (181.12, 'he lowers the envelope (paper)'),
           (M_SIGH, 'he sighs, his shoulders rise and fall (cloth)'),
           (M_TURN, 'he turns and walks off'),
           (round(M_TURN + 0.62 * (M_GO - M_TURN), 3), 'turn step, his (the near foot comes round)'),
           (round(M_TURN + 0.95 * (M_GO - M_TURN), 3), 'turn step, his (the far foot comes round)'),
           (182.20, 'light back to gold'),
           (round(182.30 - FLIP / FPS, 3), 'sign flaps turn to blank'),
           (182.30, 'the house slides back down the walk to 8.8 (1.1 s)'),
           (round(pp.te_w + 0.05, 3), 'she lifts her pay envelope (paper)'),
           (round(T_ALREADY - 0.60, 3), 'stone numerals light 1 to 8 (soft ticks, every 0.10 s)'),
           (round(T_88 - FLIP / FPS, 3), 'sign flaps turn, landing 8.8 . 1970 at %.3f' % (SIGN[3][0] / FPS)),
           (round(T_AND, 3), 'light turns from gold to teal'),
           (189.40, 'the house slides up the walk and out of the top of the frame (1.2 s)'),
           (round(T_NEARLY - FLIP / FPS, 3), 'sign flaps turn, landing NEARLY 14 . 2025 at %.3f' % (SIGN[4][0] / FPS)),
           (190.62, 'she steps back (one footstep, scuff)'),
           (190.95, 'footstep, hers (the step back lands)')]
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
