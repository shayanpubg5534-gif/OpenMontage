#!/usr/bin/env python3
"""Lock-in: the Chapter 3 pilot of December 22, 2026 (film 493.70 to 505.10 s, frames 14811 to 15152).

"Trade a 3% loan for a 6% one, and the same balance costs far more each month, so some owners stay put. Economists call
it lock-in."

Chapter 1's paper theater. Two houses at dusk, one property line. On his side the light is warm and the board on his
gable says 3%, MY LOAN; on the other side it is cold and the board says 6%, NEW LOAN, over a FOR SALE sign. An owner
carries one moving box. The box is the loan balance and never changes size; what sits on top of it is the monthly
payment, drawn to scale. While he stands on his side it is ten sheets high. Over the line, sheets keep landing until it
is 14.2 high, and we watch what that does to a man's arms, knees and face.

    493.70  cut in: he walks from his house with the box, easily; his key swings from his hand, tagged 3%
    494.66  "3%": his board lights. 496.04 "6%": the other board lights; he looks at the house he would like
    496.75  he steps up to the line and the box goes over it
    497.72  "same balance": the label on the box
    498.46  "costs far more each month": the extra sheets land, one a word; he sinks, leans back, his face goes
    500.55  "so some owners": he backs over the line; the extra sheets drop off on the far side, and he is light again
    501.72  "put": the box is on the ground
    501.95  he turns and sits down on it
    502.95  the other house goes dark, window by window; he watches
    503.84  "lock-in": a bolt; the board drops between the two houses; his fist closes on the key

Scale: on the same balance, a new 30-year loan at 6% has a payment 1.422 times the payment at 3% (standard amortization:
0.0059955 against 0.0042160 a month for each dollar). No figure for it is printed; the sheets are drawn to that ratio.

    lockin.py still T[,T...] OUT.jpg [W H COLS]      contact sheet, with tag and caption
    lockin.py chunk I N OUT.mp4 [W H]                part I of N, picture with tag and caption
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for _p in (PROD, os.path.join(PROD, 'ch1'), os.path.join(PROD, 'opening')):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import people as P                                                                                      # noqa: E402
from people import Theater, poly, grad, radial, ss, ramp, eout, ein, lerp, clamp, bump, bounds, blink_at, polyp, brad   # noqa: E402
import couple as C                                                                                      # noqa: E402
from single_pay import _mix                                                                             # noqa: E402
from dio import Tree, Rng, tree_on                                                                      # noqa: E402

FPS = 30
F0, F1 = 14811, 15152
T0, T1 = F0 / FPS, (F1 + 1) / FPS
T_3, T_6, T_SAME, T_BAL = 494.66, 496.04, 497.72, 497.98
T_SO, T_STAY, T_PUT, T_ECON, T_LOCK = 500.60, 501.36, 501.70, 502.70, 503.84
RATIO = (0.06 / 12 / (1 - (1 + 0.06 / 12) ** -360)) / (0.03 / 12 / (1 - (1 + 0.03 / 12) ** -360))        # 1.4221

GOLD = np.array((1.00, 0.62, 0.17), np.float32)
CORAL = np.array((1.00, 0.165, 0.075), np.float32)
WARM, COOL = np.array((1.12, 0.86, 0.60), np.float32), np.array((0.50, 0.66, 0.80), np.float32)

# someone the film has not shown yet: he has owned his house for a while
P.KINDS['owner'] = dict(h=1.78, build='m', coat=(206, 146, 52), coat2=(160, 106, 34), legs=(58, 66, 84), shoe=(60, 40, 30), skin=(206, 156, 120),
                        hair=(186, 182, 174), shirt=(232, 226, 212), tie=None, style='jacket', hairdo='short2',
                        mouth=(140, 88, 74), mouth_in=(62, 32, 28), lip_lo=(188, 128, 106))

# ---- the set (metres) ------------------------------------------------------------------------------------------------
ZH = 10.0
XH = 5.3
CAM_W = ((0.0, 0.72, -4.30), 0.900, 0.555, 0.0)
CAM_M = ((0.26, 0.98, -3.30), 0.900, 0.535, 0.0)
CAM_E = ((-0.06, 0.74, -4.24), 0.900, 0.548, 0.0)
CAM_E2 = ((-0.08, 0.74, -4.12), 0.900, 0.545, 0.0)
XSIGN, ZSIGN = 2.30, 1.7


def camera(t):
    def mix(a, b, u):
        return tuple(lerp(p, q, u) for p, q in zip(a[0], b[0])), lerp(a[1], b[1], u), lerp(a[2], b[2], u), lerp(a[3], b[3], u)
    k = [(T0, CAM_W, None), (496.6, ((0.02, 0.73, -4.18), 0.900, 0.553, 0.0), 'lin'), (498.9, CAM_M, 'io'), (500.30, ((0.25, 0.99, -3.22), 0.900, 0.535, 0.0), 'lin'),
         (501.80, CAM_E, 'io'), (T1, CAM_E2, 'lin')]
    for a, b in zip(k, k[1:]):
        if t <= b[0]:
            u = clamp((t - a[0]) / (b[0] - a[0]))
            return mix(a[1], b[1], ss(u) if b[2] == 'io' else u)
    return k[-1][1]


# ---- the payment on the box -----------------------------------------------------------------------------------------
BW, BH = 0.72, 0.33                      # the box: the balance
SW, SH = 0.60, 0.25                      # ten sheets: a month's payment at 3%
EXTRA = [(498.46, 1.0), (498.90, 1.0), (499.30, 1.0), (499.54, 1.0), (499.84, (RATIO - 1) * 10 - 4.0)]      # sheets, as they land
T_DROP = 500.72                          # the box comes back over the line; the extra sheets stay on the other side


def load(t):
    """How heavy the box is just now: 0 on his side, 1 with all the extra sheets; each landing overshoots a little."""
    tot = sum(n for _, n in EXTRA)
    v = 0.0
    for ti, n in EXTRA:
        d = t - ti
        if d > 0:
            v += n / tot * (1 - math.exp(-9 * d) * math.cos(16 * d))
    if t > T_DROP:
        v *= math.exp(-7 * (t - T_DROP)) * math.cos(9 * (t - T_DROP))
    return v


# ---- the owner -------------------------------------------------------------------------------------------------------
X_A, X_B, X_C = -0.98, -0.24, -1.20     # where he stands on his side, with the box over the line, and where he goes back to
X_BOX = -0.77                            # where the box is set down
T_DOWN0, T_DOWN1 = 501.24, 501.72
T_SIT0, T_SIT1 = 501.92, 502.86


class Owner:
    def __init__(self):
        self.p = P.Puppet('owner')
        self.w1 = P.Walk(self.p, -2.35, X_A, 493.20, step=0.40, tstep=0.44, first='far')
        self.w2 = P.Walk(self.p, X_A, X_B, 496.72, step=0.36, tstep=0.44, first='far')
        self.w3 = P.Walk(self.p, X_B, X_C, 500.50, step=0.44, tstep=0.38, first='near')
        self._swing()

    # where the box is (centre x, bottom y) while it is carried
    def carry(self, po, w):
        px, py = po['pelvis']
        k = self.p.k
        return px + lerp(0.475, 0.415, w) * k, py + lerp(0.035, -0.075, w) * k

    def base(self, t):
        pp = self.p
        st = lambda x, y: pp.stand(x, y, weight=0.25 * math.sin(t * 0.9), breath=0.5 + 0.5 * math.sin(t * 2.1))
        yaw = 0.60
        for wk, xa, xb in ((self.w1, None, X_A), (self.w2, X_A, X_B), (self.w3, X_B, X_C)):
            if t < wk.t_end + 0.40 and (xa is None or t >= wk.t0):
                back = wk is self.w3
                if t < wk.t_end:
                    po = wk.pose(t, 0.74, lean=-0.06 if back else 0.05)
                    if t < wk.t0 + 0.22 and xa is not None:
                        po = _mix(st(xa, yaw), po, ss((t - wk.t0) / 0.22))
                    po['yaw'] = 0.74 if xa is None else lerp(yaw, 0.74, ss((t - wk.t0) / 0.3))
                    if t > wk.t_end - 0.25:
                        po['yaw'] = lerp(po['yaw'], 0.70, ramp(t, wk.t_end - 0.25, wk.t_end))
                    return po
                u = ss((t - wk.t_end) / 0.40)
                po = _mix(wk.pose(wk.t_end, 0.74), st(xb, yaw), u)
                po['yaw'] = lerp(0.70, yaw, u)
                return po
        return st(X_A if t < self.w2.t0 else X_C if t > self.w3.t_end else X_B, yaw)

    def box_at(self, t):
        """(x, y of its bottom, tilt) of the box."""
        if t >= T_DOWN1:
            return X_BOX, 0.0, 0.0
        po = self.base(min(t, T_DOWN0 + 0.25))
        x, y = self.carry(po, load(t))
        y -= 0.05 * load(t)                                                  # the sink of his knees (pose() sinks him)
        if t > T_DOWN0:
            u = clamp((t - T_DOWN0) / (T_DOWN1 - T_DOWN0))
            return lerp(x, X_BOX, ss(u)), lerp(y, 0.0, ein(u, 1.7) * 0.6 + 0.4 * u), 0.0
        return x, y, 0.035 * load(t) + 0.006 * math.sin(t * 31) * load(t)

    def pose(self, t):
        pp, k = self.p, self.p.k
        w = load(t)
        if t < T_SIT0:
            po = self.base(t)
            px, py = po['pelvis']
            shake = 0.004 * math.sin(t * 34) * clamp(w) * ramp(t, 499.6, 500.0)
            po['pelvis'] = (px - 0.05 * w * k + shake, py - 0.085 * w * k)
            po['lean'] = po.get('lean', 0.0) - 0.13 * w
            po['shrug'] = 0.75 * clamp(w) + 0.25 * bump(t, 501.80, 502.3)
            if t > T_DOWN0:                                                   # he bends his knees and puts it down
                u = clamp((t - T_DOWN0) / (T_DOWN1 - T_DOWN0))
                d = math.sin(math.pi * 0.5 * u) if t < T_DOWN1 else 1 - ss((t - T_DOWN1) / 0.34)
                po['pelvis'] = (px + 0.02 * d * k, py - 0.30 * d * k)
                po['lean'] = 0.02 + 0.52 * d
            bx, by, _ = self.box_at(t)
            rel = ss((t - T_DOWN1) / 0.25)
            hang = pp.joints(po)
            for side, dx in (('near', -0.315), ('far', 0.12)):
                tgt = (bx + dx * k, by + 0.035)
                if rel > 0:
                    h = hang['wrist_' + side]
                    tgt = (lerp(tgt[0], h[0], rel), lerp(tgt[1], h[1], rel))
                po['arms'][side]['target'] = tgt
                po['arms'][side]['bend'] = (-0.75, -0.85)
        else:
            po = self.sit(t)
        self.face(po, t, w)
        return po

    def seated(self, t):
        pp, k = self.p, self.p.k
        po = pp.seat(X_BOX + 0.13, 0.52, seat_h=BH + SH - 0.02, breath=0.5 + 0.5 * math.sin(t * 2.1))
        for side, dx in (('near', -0.15), ('far', -0.06)):
            a = po['legs'][side]['ankle']
            po['legs'][side]['ankle'] = (a[0] + dx * k, a[1])
        po['lean'] = 0.10
        po['slump'] = 0.30 * ss((t - 502.7) / 0.6)
        return po

    def sit(self, t):
        """Up from the box, one step round it with each foot, and down onto it."""
        pp, k = self.p, self.p.k
        u = clamp((t - T_SIT0) / (T_SIT1 - T_SIT0))
        a = pp.stand(X_C, 0.60, breath=0.5)
        b = self.seated(t)
        ub = ss(clamp((u - 0.10) / 0.80))
        po = _mix(a, b, ub)
        ax, ay = a['pelvis']
        bx, by = b['pelvis']
        fall = ss(clamp((u - 0.42) / 0.50))
        bounce = -0.018 * math.exp(-9 * (t - T_SIT1 + 0.08)) * math.sin(20 * (t - T_SIT1 + 0.08)) if t > T_SIT1 - 0.08 else 0.0
        po['pelvis'] = (lerp(ax, bx, ss(clamp((u - 0.02) / 0.76))), lerp(ay, by, fall) + bounce * k)
        for side, (u0, u1) in (('far', (0.02, 0.44)), ('near', (0.34, 0.78))):
            uf = ss(clamp((u - u0) / (u1 - u0)))
            fa, fb = a['legs'][side]['ankle'], b['legs'][side]['ankle']
            po['legs'][side] = dict(ankle=(lerp(fa[0], fb[0], uf), fa[1] + 0.11 * k * math.sin(math.pi * uf)), foot=-0.22 * math.sin(math.pi * uf), planted=0.0 if 0 < uf < 1 else 1.0)
        po['lean'] = 0.02 + 0.30 * math.sin(math.pi * clamp((u - 0.35) / 0.65)) + 0.08 * ub
        # one hand on his knee; the other brings the key up into the light, and closes on it
        up = ss((t - 502.55) / 0.75)
        J = pp.joints(po)
        px, py = po['pelvis']
        close = ss((t - (T_LOCK + 0.02)) / 0.20)
        free = J['wrist_near']
        tn = (px + lerp(0.37, 0.33, close) * k, py + lerp(0.40, 0.38, close) * k)
        ua = ss(clamp((u - 0.05) / 0.4))
        po['arms']['near']['target'] = (lerp(free[0], tn[0], up), lerp(free[1], tn[1], up))
        po['arms']['near']['bend'] = (-0.5, -1.0)
        ff = J['wrist_far']
        tf = (px + 0.36 * k, py + 0.13 * k)
        po['arms']['far']['target'] = (lerp(ff[0], tf[0], ua * fall), lerp(ff[1], tf[1], ua * fall))
        po['arms']['far']['bend'] = (-0.3, -1.0)
        return po

    def face(self, po, t, w):
        """Where he looks and what he feels: hope, strain, relief, a last look over, and the key in his hand."""
        hd = po['head']
        far = max(ss((t - 495.55) / 0.35) * (1 - ss((t - 498.25) / 0.2)), ss((t - 499.66) / 0.22) * (1 - ss((t - 500.26) / 0.2)), ss((t - 502.62) / 0.30) * (1 - ss((t - 503.52) / 0.28)))       # the other house
        stack = ss((t - 498.30) / 0.2) * (1 - ss((t - 499.62) / 0.22))                         # the sheets coming down on the box
        home = ss((t - 500.28) / 0.22) * (1 - ss((t - 501.10) / 0.25))                         # back at his own door
        key = ss((t - 503.55) / 0.28)                                                          # the key
        yb = po['yaw']
        hd['yaw'] = yb + (0.88 - yb) * far + (0.72 - yb) * stack + (-0.35 - yb) * home + (0.62 - yb) * key
        hd['pitch'] = 0.16 * far - 0.16 * stack + 0.10 * home - 0.34 * key - 0.30 * bump(t, T_DOWN0, T_DOWN1 + 0.35)
        hd['gaze'] = (0.45 * far + 0.30 * stack - 0.5 * home + 0.35 * key, 0.32 * far - 0.12 * stack + 0.2 * home - 0.62 * key)
        w = clamp(w)
        hd['smile'] = 0.35 * ramp(t, 495.5, 496.2) * (1 - ramp(t, 498.2, 498.6)) + 0.18 * (1 - ramp(t, 495.5, 496.2)) - 0.75 * w \
            + 0.30 * bump(t, 501.6, 502.6) - 0.42 * ss((t - 502.8) / 0.5) + 0.40 * ss((t - (T_LOCK + 0.10)) / 0.35)
        hd['brow'] = 0.55 * far * (1 - ramp(t, 502.5, 502.7)) + 0.90 * bump(t, 498.40, 499.3) + 0.35 * bump(t, 502.6, 503.6)
        hd['worry'] = 0.95 * w + 0.60 * ss((t - 502.8) / 0.4) * (1 - 0.55 * key)
        hd['open'] = 0.55 * bump(t, 498.42, 499.0) + 0.50 * w * ramp(t, 499.2, 499.6) + 0.30 * bump(t, 501.76, 502.3)
        hd['lid'] = 0.04 + 0.22 * key - 0.06 * w
        hd['tilt'] = -0.07 * w + 0.06 * far
        hd['blink'] = blink_at(t, 5.2, 3.1, extra=(495.5, 500.9, 501.95, 503.5))

    # ---- the key on its cord: a pendulum hung from his hand, integrated once ---------------------------------------------
    L = 0.27

    def _swing(self):
        self.ang = None
        sub, n0 = 8, F0 - 20
        dt = 1.0 / (FPS * sub)
        N = (F1 - n0 + 2) * sub
        hx = np.array([self.hand(n0 / FPS + i * dt * sub)[0] for i in range(F1 - n0 + 3)])
        hx = np.convolve(np.pad(hx, 2, mode='edge'), [0.1, 0.2, 0.4, 0.2, 0.1], 'valid')
        acc = np.gradient(np.gradient(hx, 1 / FPS), 1 / FPS)
        th = om = 0.0
        out = []
        for i in range(N):
            if i % sub == 0:
                out.append(th)
            a = np.interp(i / sub, np.arange(len(acc)), acc)
            om += dt * (-(9.8 / self.L) * math.sin(th) - 3.2 * om - clamp(a, -14, 14) / self.L * math.cos(th) * 0.55)
            th += dt * om
        self.ang, self.n0 = out, n0

    def hand(self, t):
        J = self.p.joints(self.pose(t))
        wr, el = J['wrist_near'], J['elbow_near']
        l_ = math.hypot(wr[0] - el[0], wr[1] - el[1]) or 1e-6
        return wr[0] + (wr[0] - el[0]) / l_ * 0.05, wr[1] + (wr[1] - el[1]) / l_ * 0.05

    def swing(self, t):
        i = clamp(t * FPS - self.n0, 0, len(self.ang) - 1.001)
        a, b = self.ang[int(i)], self.ang[int(i) + 1]
        return lerp(a, b, i - int(i))


# ---- the scene -------------------------------------------------------------------------------------------------------
SKY = [(0.004, 0.012, 0.040), (0.012, 0.044, 0.110), (0.050, 0.150, 0.235), (0.42, 0.34, 0.26)]


def gblur(a, sig):
    if sig < 0.35:
        return a
    r = max(1, int(math.ceil(2.4 * sig)))
    w = np.exp(-0.5 * (np.arange(-r, r + 1) / sig) ** 2).astype(np.float32)
    w /= w.sum()
    for ax in (0, 1):
        p = np.pad(a, [(r, r) if i == ax else (0, 0) for i in range(3)], mode='edge')
        n = a.shape[ax]
        out = np.zeros_like(a)
        for j, wj in enumerate(w):
            out += wj * (p[j:j + n] if ax == 0 else p[:, j:j + n])
        a = out
    return a


class Scene:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.th = Theater(W, H)
        self.o = Owner()
        self.hl, self.hr = C.House(-XH, ZH), C.House(XH, ZH)
        self.trees = [(Tree(-10.6, 8.6, 11, spread=1.05, leaf=0.26, density=2.2), ZH + 1.6),
                      (Tree(11.0, 9.0, 4, spread=1.05, leaf=0.30, density=2.2), ZH + 2.6)]

    # times
    def lit3(self, t):
        return 0.45 + 0.55 * ramp(t, T_3 - 0.05, T_3 + 0.10) + 0.55 * math.exp(-((t - T_3 - 0.14) / 0.22) ** 2)

    def lit6(self, t):
        on = ramp(t, T_6 - 0.05, T_6 + 0.06) * (0.55 if 0.10 < t - T_6 < 0.16 else 1.0)
        return 0.10 + 0.95 * on + 0.55 * math.exp(-((t - T_6 - 0.2) / 0.22) ** 2) - 0.50 * ss((t - 503.0) / 0.5)

    def win_r(self, t):
        return 0.85 * (1 - ramp(t, 502.92, 503.02)), 0.85 * (1 - ramp(t, 503.22, 503.32))

    # ---- the world behind him
    def back(self, th, t):
        W, H, k = th.W, th.H, th.k
        hy = th.hy
        xl = th.proj(0, 0, 4.0)[0]

        def sky(c):
            p = skia.Paint()
            p.setShader(grad([(0, hy - 0.95 * H), (0, hy + 60 * k)], list(zip((0.0, 0.42, 0.78, 1.0), SKY))))
            c.drawRect(skia.Rect.MakeWH(W, hy + 90 * k), p)
        th.glow(sky)

        def dawn(c):
            p = skia.Paint()
            p.setShader(radial(W * 0.30, hy + 20 * k, 1150 * k, [(0.0, (0.80, 0.42, 0.18)), (0.35, (0.30, 0.15, 0.09)), (1.0, (0, 0, 0))]))
            c.drawRect(skia.Rect.MakeWH(W, hy + 90 * k), p)
        th.glow(dawn, gain=0.8)
        rng = Rng(7)

        def stars(c):
            p = skia.Paint(AntiAlias=True)
            for _ in range(130):
                x, y, v = rng.u(0, W), rng.u(0, hy * 0.55), rng.u(0.15, 0.8)
                p.setColor4f(skia.Color4f(v, v, v * 0.95, 1))
                c.drawCircle(x, y, rng.u(0.7, 1.7) * k, p)
        th.glow(stars, blur=0.6 * k, gain=0.5)

        def hills(c):
            pts = [th.proj(x, 1.6 + 1.1 * math.sin(x * 0.21 + 1.0) + 0.5 * math.sin(x * 0.57), 34.0) for x in np.linspace(-40, 40, 60)]
            c.drawPath(poly(pts + [(W + 50, hy + 80 * k), (-50, hy + 80 * k)]), th.paper((24, 44, 58), tile_px=400))
        th.sheet(hills, blur=1.6 * k, light=0.75)

        def trees(c):
            for T, z in self.trees:
                tr, lv = tree_on(th, T, z, t, 0.4)
                c.drawPath(tr, th.paper((10, 16, 20)))
                c.drawPath(lv, th.paper((16, 42, 44), tile_px=260))
        th.sheet(trees, blur=1.2 * k, light=0.8)
        th.veil((0.30, 0.22, 0.16), 0.10, hy - 260 * k, hy)

        yy, xx = th.yy, th.xx
        depth = np.clip((yy - hy) / max(1.0, H - hy), 0, 1)
        side = 1.0 / (1.0 + np.exp((xx - xl) / (70.0 * k)))                       # his side of the line, 1 to 0
        self.side = side

        def lawn(c):
            c.drawRect(skia.Rect.MakeLTRB(0, hy - 2 * k, W, H), th.paper((46, 92, 62), tile_px=380))
        warm = side[..., None] * WARM * 0.62 + (1 - side[..., None]) * COOL * 0.36
        th.sheet(lawn, light=warm * (0.62 + 0.55 * (1 - depth) ** 1.4)[..., None])

        def paving(c):
            for x in (-XH, XH):
                c.drawPath(th.quad([(x - 0.8, 0, ZH - 1.0), (x + 0.8, 0, ZH - 1.0), (x + 0.8, 0, 1.2), (x - 0.8, 0, 1.2)]), th.paper((176, 182, 172), tile_px=300))
            c.drawPath(th.quad([(-14, 0, 1.25), (14, 0, 1.25), (14, 0, -2.4), (-14, 0, -2.4)]), th.paper((168, 172, 166), tile_px=300))
            jl = th.flat((0, 0, 0), 0.30, stroke=1.5 * k)
            for xj in np.arange(-12, 12.1, 1.5):
                if abs(xj) > 0.1:
                    c.drawLine(*th.proj(xj, 0, 1.25), *th.proj(xj, 0, -2.4), jl)
            c.drawLine(*th.proj(-14, 0, 1.25), *th.proj(14, 0, 1.25), th.flat((0, 0, 0), 0.4, stroke=2.0 * k))
        th.sheet(paving, light=side[..., None] * WARM * 0.50 + (1 - side[..., None]) * COOL * 0.34)

        # the two houses: his in warm cream, the other in cool gray-blue
        keep = C.WALL, C.GABLE, C.ROOF, C.DOOR, C.EDGE
        for h, warmth, wl, wr, pal in ((self.hl, 1.0, 1.0, 1.0, ((206, 178, 132), (216, 190, 146), (62, 40, 32), (146, 50, 36), (255, 214, 150))),
                                       (self.hr, 0.0, *self.win_r(t), ((132, 152, 166), (146, 164, 176), (34, 42, 54), (52, 70, 92), (170, 214, 240)))):
            C.WALL, C.GABLE, C.ROOF, C.DOOR, C.EDGE = pal
            hx, hyc = th.proj(h.X, 2.2, ZH)
            s = th.scale(ZH)
            on = warmth if warmth else 0.42 * max(wl, 0.12)
            pool = np.exp(-(((xx - hx) / (3.0 * s)) ** 2 + ((yy - hyc) / (2.2 * s)) ** 2))[..., None]
            h.back(th, pool * np.array((1.05, 0.84, 0.58), np.float32) * on + (np.array((0.30, 0.26, 0.24), np.float32) if warmth else np.array((0.24, 0.32, 0.40), np.float32)))
            h.windows(th, wl, wr, t)
            h.lamp(th, 1.0 if warmth else 0.25 * max(wl, 0.05))
        C.WALL, C.GABLE, C.ROOF, C.DOOR, C.EDGE = keep

    def fence(self, th):
        """The property line: a low picket fence running from the houses to the sidewalk, seen almost end on."""
        k = th.k

        def draw(c):
            zs = np.arange(9.0, 1.5, -0.42)
            for z in zs:
                q = [th.proj(0, 0, z), th.proj(0, 0, z + 0.24), th.proj(0, 0.72, z + 0.24), th.proj(0, 0.84, z + 0.12), th.proj(0, 0.72, z)]
                c.drawPath(poly(q), th.paper((206, 204, 192), tile_px=240))
            for y in (0.22, 0.54):
                c.drawPath(poly([th.proj(0, y, 9.2), th.proj(0, y, 1.5), th.proj(0, y + 0.08, 1.5), th.proj(0, y + 0.08, 9.2)]), th.paper((190, 188, 176), tile_px=240))
            po = poly([th.proj(x, y, 1.42) for x, y in ((-0.085, 0), (0.085, 0), (0.085, 0.76), (0, 0.88), (-0.085, 0.76))])
            c.drawPath(po, th.paper((224, 220, 206), tile_px=240))
            th.edge(c, po, a=0.6)
        a, b = th.proj(-0.3, 1.2, 1.42), th.proj(0.3, -0.05, 1.42)
        th.sheet(draw, shadow=(0, 5 * k, 6 * k, 0.45), light=0.62, box=bounds([a, b, th.proj(0, 0, 9.2)], 20 * k))
        # the line itself, across the sidewalk
        q = th.quad([(-0.035, 0.0, 1.25), (0.035, 0.0, 1.25), (0.035, 0.0, -2.2), (-0.035, 0.0, -2.2)])
        th.sheet(lambda c: c.drawPath(q, th.paper((236, 232, 218), tile_px=240)), light=0.85)

    def board(self, th, h, num, lab, g, col, era_light):
        """The rate on each gable: a big lit number and whose loan it is."""
        k, z = th.k, ZH - 0.95
        s = th.scale(z)
        cx, cy = th.proj(h.X, 3.36, z)
        w, hh = 2.75 * s, 1.52 * s
        r = skia.Rect.MakeXYWH(cx - w / 2, cy - hh / 2, w, hh)
        p = skia.Path()
        p.addRoundRect(r, 7 * k, 7 * k)

        def card(c):
            c.drawPath(p, th.paper((24, 26, 32), tile_px=260))
            th.edge(c, p, rgb255=(236, 220, 186), width=2.0, a=0.7)
        th.sheet(card, shadow=(0, 6 * k, 8 * k, 0.55), light=era_light, box=r)
        n, _ = th.text(num, cx, cy + 0.17 * s, 0.70 * s, font='Fraunces-600.ttf', wght=None)
        th.lamp(lambda c: c.drawPath(n, th.flat((1, 1, 1))), r, col, gain=1.0 * g, soft=12.0, softgain=0.30)
        a, _ = th.text(lab, cx, cy + 0.60 * s, 0.265 * s, font='Inter-SemiBold.otf', wght=None, track=0.07)
        th.lamp(lambda c: c.drawPath(a, th.flat((1, 1, 1))), r, np.array((0.95, 0.93, 0.88), np.float32), gain=1.05 * min(1.0, 0.35 + 0.65 * g), soft=8.0, softgain=0.12)

    def sale(self, th, t):
        """The yard sign at the other house."""
        k, z = th.k, ZSIGN
        s = th.scale(z)
        Q = lambda x, y: th.proj(XSIGN + x, y, z)
        sw = 0.9 * math.sin(t * 1.9)
        r = skia.Rect.MakeLTRB(*Q(-0.66, 1.31), *Q(0.66, 0.77))
        p = skia.Path()
        p.addRoundRect(r, 5 * k, 5 * k)
        m = skia.Matrix()
        m.setRotate(sw, *Q(0, 1.47))
        p.transform(m)
        tx, _ = th.text('FOR SALE', r.centerX(), r.centerY() + 0.080 * s, 0.158 * s, font='Inter-SemiBold.otf', wght=None, track=0.05)
        tx.transform(m)

        def draw(c):
            post = poly([Q(-0.86, 0), Q(-0.77, 0), Q(-0.77, 1.64), Q(-0.86, 1.64)])
            arm = poly([Q(-0.98, 1.46), Q(0.70, 1.46), Q(0.70, 1.54), Q(-0.98, 1.54)])
            for q in (post, arm):
                c.drawPath(q, th.paper((214, 214, 206), tile_px=220))
                th.edge(c, q, a=0.6)
            for x in (-0.5, 0.5):
                c.drawLine(*Q(x, 1.46), *Q(x, 1.30), th.flat((0.3, 0.3, 0.3), 1, stroke=2.2 * k))
            c.drawPath(p, th.paper((172, 44, 36), tile_px=260))
            th.edge(c, p, rgb255=(255, 236, 214), width=2.4, a=0.8)
            c.drawPath(tx, th.flat((1.0, 0.97, 0.90)))
        th.sheet(draw, shadow=(3 * k, 9 * k, 9 * k, 0.5), light=0.95 - 0.30 * ss((t - 503.0) / 0.5), box=bounds([Q(-1.1, 2.1), Q(0.9, -0.05)], 6 * k))

    # ---- the box, the sheets on it, the key ---------------------------------------------------------------------------------
    def box(self, th, t, light):
        k = th.k
        s = th.scale(0.0)
        x, y, tilt = self.o.box_at(t)
        S = lambda u, v: th.proj(u, v, 0.0)
        m = skia.Matrix()
        m.setRotate(math.degrees(tilt), *S(x, y))
        Q = lambda u, v: S(x + u, y + v)
        down = t >= T_DOWN1

        def label(c, txt, cy, cap, rgb, cx_=0.0):
            p, _ = th.text(txt, Q(cx_, 0)[0], Q(0, cy)[1], cap * s, font='Inter-SemiBold.otf', wght=None, track=0.05)
            c.drawPath(p, th.flat(rgb))
        glow = bump(t, T_SAME - 0.10, T_BAL + 0.85)

        def draw(c):
            c.save()
            c.concat(m)
            b = poly([Q(-BW / 2, 0), Q(BW / 2, 0), Q(BW / 2, BH), Q(-BW / 2, BH)])
            sidep = poly([Q(BW / 2, 0), Q(BW / 2 + 0.07, 0.028), Q(BW / 2 + 0.07, BH + 0.028), Q(BW / 2, BH)])
            c.drawPath(sidep, th.paper((124, 88, 52), tile_px=200))
            c.drawPath(b, th.paper((186, 138, 86), tile_px=260))
            th.edge(c, b, rgb255=(255, 232, 196), width=1.8, a=0.7)
            c.drawPath(poly([Q(-0.05, BH), Q(0.05, BH), Q(0.05, BH - 0.05), Q(-0.05, BH - 0.05)]), th.paper((222, 196, 146), tile_px=200))
            st = skia.Path()
            a_, b_ = Q(-0.235, BH - 0.040), Q(0.330, 0.035)
            st.addRoundRect(skia.Rect.MakeLTRB(a_[0], a_[1], b_[0], b_[1]), 4 * k, 4 * k)
            c.drawPath(st, th.paper((248, 242, 226), tile_px=260))
            c.restore()
            c.save()
            c.concat(m)
            label(c, 'SAME', 0.180, 0.071, (0.035, 0.030, 0.028), 0.048)
            label(c, 'BALANCE', 0.072, 0.071, (0.035, 0.030, 0.028), 0.048)
            c.restore()
        bx = bounds([Q(-0.55, -0.06), Q(0.55, 1.15)], 12 * k)
        th.sheet(draw, shadow=(2 * k, 6 * k, 7 * k, 0.55), light=light * (1.0 + 0.55 * glow), box=bx)

        # ten sheets: the payment at 3%
        n = 10
        hs = SH / n

        def base(c):
            c.save()
            c.concat(m)
            rr = Rng(5)
            for i in range(n):
                o = rr.u(-0.006, 0.006)
                q = poly([Q(-SW / 2 + o, BH + i * hs), Q(SW / 2 + o, BH + i * hs), Q(SW / 2 + o, BH + (i + 1) * hs - 0.0025), Q(-SW / 2 + o, BH + (i + 1) * hs - 0.0025)])
                c.drawPath(q, th.paper((244, 206, 116), tile_px=220, seed=i + 1))
                th.edge(c, q, rgb255=(255, 246, 214), width=0.9, a=0.55)
            lab = skia.Path()
            a_, b_ = Q(-0.285, BH + SH - 0.022), Q(0.285, BH + 0.022)
            lab.addRoundRect(skia.Rect.MakeLTRB(a_[0], a_[1], b_[0], b_[1]), 4 * k, 4 * k)
            c.drawPath(lab, th.paper((250, 226, 160), tile_px=240))
            label(c, 'MONTHLY', BH + 0.138, 0.070, (0.035, 0.030, 0.028))
            label(c, 'PAYMENT', BH + 0.042, 0.070, (0.035, 0.030, 0.028))
            c.restore()
        th.sheet(base, shadow=(1 * k, 4 * k, 4 * k, 0.5), light=light, box=bx)

        # the extra sheets, to scale: they land on their words, and fall away when he takes the box back
        lvl = 0.0
        for i, (ti, u) in enumerate(EXTRA):
            tf = 0.20
            if t < ti - tf:
                break
            hh = hs * u
            if t < T_DROP + 0.03 * (len(EXTRA) - i):
                fall = 0.62 * (1 - ein(clamp((t - (ti - tf)) / tf), 2.0)) if t < ti else 0.012 * math.exp(-22 * (t - ti))
                ex, ey, rot, a = 0.0, BH + SH + lvl + fall, 0.0, 1.0
                X, Y = Q(ex, ey)
                mm = m
                blur = (0.0, 6.0 * k) if t < ti - 0.02 else 0.0
            else:
                d = t - (T_DROP + 0.03 * (len(EXTRA) - i))
                x0, y0, _ = self.o.box_at(T_DROP)
                y0 = y0 + BH + SH + lvl
                yg = 0.012 + 0.026 * i
                yy_ = max(yg, y0 - 0.2 * d - 4.9 * d * d)
                land = yy_ <= yg + 1e-6
                xx_ = x0 + 0.045 * i + 1.55 * min(d, 0.46)
                X, Y = S(xx_, yy_)
                mm = skia.Matrix()
                mm.setRotate(0.0 if land else 7.0 * math.sin(6 * d) + 1.5 * i * math.sin(9 * d), X, Y)
                blur = 0.0 if land else (1.5 * k, 2.0 * k)
            q = poly([(X - SW / 2 * s, Y), (X + SW / 2 * s, Y), (X + SW / 2 * s, Y - (hh - 0.0025) * s), (X - SW / 2 * s, Y - (hh - 0.0025) * s)])
            q.transform(mm)

            def one(c, q=q):
                c.drawPath(q, th.paper((224, 62, 42), tile_px=220))
                th.edge(c, q, rgb255=(255, 206, 186), width=1.1, a=0.75)
            hot = 1.0 + 0.7 * math.exp(-((t - ti) / 0.12) ** 2)
            dim = 1.0 if t < T_DROP else lerp(1.0, 0.62, ss((t - T_DROP) / 0.6))
            r = q.getBounds()
            th.sheet(one, blur=blur, shadow=(1 * k, 4 * k, 4 * k, 0.45), light=np.minimum(1.6, light * 1.15) * hot * dim, box=(r.left() - 6, r.top() - 30 * k, r.right() + 6, r.bottom() + 30 * k))
            lvl += hh

        # what the two heights are
        a = ramp(t, 499.36, 499.60) * (1 - ramp(t, 500.50, 500.68))
        if a > 0.01:
            fw = [m.mapXY(*Q(SW / 2 + 0.02, BH + v)) for v in (0.0, SH, SH * RATIO)]
            grow = clamp(sum(u for ti, u in EXTRA if t >= ti) / sum(u for _, u in EXTRA))
            xb = fw[0].x() + 0.045 * s
            y0, y3 = fw[0].y(), fw[1].y()
            y6 = lerp(y3, fw[2].y(), grow)

            for yy_, xx_, col, lab, ty in ((y3, xb, GOLD, 'AT 3%', 0.062), (y6, xb + 0.085 * s, CORAL, 'AT 6%', 0.0)):
                def ln(c, yy_=yy_, xx_=xx_):
                    pp = th.flat((1, 1, 1), 1.0, stroke=5.0 * k)
                    c.drawLine(fw[0].x() + 0.01 * s, yy_, xx_, yy_, pp)
                    c.drawLine(xx_, yy_, xx_, y0, pp)
                bb = (fw[0].x() - 8, y6 - 90 * k, fw[0].x() + 0.75 * s, y0 + 20 * k)
                th.lamp(ln, bb, col, gain=1.15 * a, soft=5.0, softgain=0.15)
            for lab, col, yb in (('AT 6%', CORAL, y6 + 0.060 * s), ('AT 3%', GOLD, y0 - 0.030 * s)):
                p, w = th.text(lab, xb + 0.125 * s, yb, 0.080 * s, align='l', font='Inter-SemiBold.otf', wght=None, track=0.03)
                pad = skia.Path()
                pad.addRoundRect(skia.Rect.MakeXYWH(xb + 0.100 * s, yb - 0.116 * s, w + 0.05 * s, 0.152 * s), 6 * k, 6 * k)
                th.sheet(lambda c, pad=pad: c.drawPath(pad, th.flat((0.004, 0.007, 0.014), 0.975 * a)), light=1.0, box=pad.getBounds())
                th.lamp(lambda c, p=p: c.drawPath(p, th.flat((1, 1, 1))), pad.getBounds(), col, gain=1.10 * a, soft=6.0, softgain=0.15)
        return down

    def key(self, th, t, light):
        """His house key and its tag, 3%, on a cord from his near hand."""
        k = th.k
        s = th.scale(0.0)
        hx, hy = self.o.hand(t)
        ang = self.o.swing(t)
        X, Y = th.proj(hx, hy, 0.0)
        m = skia.Matrix()
        m.setRotate(math.degrees(-ang), X, Y)
        Q = lambda u, v: (X + u * s, Y - v * s)
        glint = math.exp(-((t - T_3 - 0.12) / 0.20) ** 2) + math.exp(-((t - T_LOCK - 0.12) / 0.22) ** 2)

        def draw(c):
            c.save()
            c.concat(m)
            cord = th.flat((0.60, 0.44, 0.22), 1.0, stroke=0.012 * s)
            c.drawLine(*Q(0, 0), *Q(0, -0.075), cord)
            # the key: a ring bow, a shank and two teeth, hanging beside the tag
            kp = skia.Path()
            kx = -0.078
            kp.addCircle(*Q(kx, -0.130), 0.050 * s)
            hole = skia.Path()
            hole.addCircle(*Q(kx, -0.130), 0.024 * s)
            kp = skia.Op(kp, hole, skia.PathOp.kDifference_PathOp)
            for u0, v0, u1, v1 in ((kx - 0.013, -0.172, kx + 0.013, -0.345), (kx + 0.008, -0.290, kx + 0.052, -0.312), (kx + 0.008, -0.325, kx + 0.046, -0.345)):
                a, b = Q(u0, v0), Q(u1, v1)
                rp = skia.Path()
                rp.addRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]))
                kp = skia.Op(kp, rp, skia.PathOp.kUnion_PathOp)
            c.drawLine(*Q(0, -0.07), *Q(kx + 0.02, -0.095), cord)
            c.drawPath(kp, th.paper((232, 178, 74), tile_px=160))
            th.edge(c, kp, rgb255=(255, 244, 206), width=1.6, a=0.85)
            tag = poly([Q(0.0, -0.062), Q(0.205, -0.062), Q(0.250, -0.105), Q(0.250, -0.262), Q(-0.012, -0.262), Q(-0.012, -0.105)])
            c.drawPath(tag, th.paper((252, 244, 222), tile_px=200))
            th.edge(c, tag, rgb255=(255, 255, 246), width=1.6, a=0.9)
            c.drawCircle(*Q(0.012, -0.088), 0.010 * s, th.flat((0.05, 0.04, 0.03)))
            p, _ = th.text('3%', *Q(0.120, -0.222), 0.118 * s, font='Fraunces-600.ttf', wght=None)
            c.drawPath(p, th.flat((0.22, 0.035, 0.02)))
            c.restore()
        th.sheet(draw, shadow=(3 * k, 5 * k, 4 * k, 0.5), light=np.minimum(1.9, light * 1.15 + 0.1) * (1 + 0.22 * glint), box=bounds([(X, Y)], 0.46 * s))

    BOARD = (0.146, 1.0)                                       # the title board's height in the frame, and its size (the pilot's)

    def lock_board(self, th, t):
        """LOCK-IN: it drops on two threads on the word, and stops with the bolt."""
        t0 = T_LOCK - 0.10
        if t < t0:
            return
        k, W = th.k, th.W
        d = t - t0
        drop = (1 - ein(d / 0.17, 1.8)) if d < 0.17 else -0.028 * math.exp(-10 * (d - 0.17)) * math.sin(30 * (d - 0.17))
        w, h = 960 * k * 4 / 3 * self.BOARD[1], 186 * k * 4 / 3 * self.BOARD[1]
        cx, cy = 0.5 * W, self.BOARD[0] * th.H - drop * 0.40 * th.H
        r = skia.Rect.MakeXYWH(cx - w / 2, cy - h / 2, w, h)
        p = skia.Path()
        p.addRoundRect(r, 10 * k, 10 * k)

        def card(c):
            tp = th.flat((0.60, 0.54, 0.40), 0.95, stroke=2.6 * k)
            for sx in (-0.42, 0.42):
                c.drawLine(cx + sx * w, r.top(), cx + sx * w, -10, tp)
            c.drawPath(p, th.paper((22, 24, 30), tile_px=300))
            th.edge(c, p, rgb255=(255, 224, 160), width=2.6, a=0.8)
        bl = (0.0, 9.0 * k) if d < 0.15 else 0.0
        th.sheet(card, blur=bl, shadow=(6 * k, 12 * k, 12 * k, 0.55), light=0.95, box=(r.left() - 20, -14, r.right() + 20, r.bottom() + 20))
        n, _ = th.text('LOCK-IN', cx, cy + 0.285 * h, 0.57 * h, font='Fraunces-600.ttf', wght=None, track=0.05)
        g = 1.10 + 0.9 * math.exp(-((d - 0.2) / 0.16) ** 2)
        th.lamp(lambda c: c.drawPath(n, th.flat((1, 1, 1))), (r.left(), r.top() - 10, r.right(), r.bottom() + 10), GOLD, gain=g * clamp(d / 0.10), soft=14.0, softgain=0.30)

    # ---- one frame
    def frame(self, f):
        t = f / FPS
        th = self.th
        cam = camera(t)
        th.set_cam(*cam)
        th.set_shutter(None)
        th.start(None)
        k = th.k
        self.back(th, t)
        push = clamp((cam[0][2] + 4.30) / 1.0)                                  # the eye comes in: the street goes soft
        th.L[:] = gblur(th.L, 2.9 * k * ss(push))
        cold = 1 - 0.55 * ss((t - 502.95) / 0.5)
        self.board(th, self.hl, '3%', 'MY LOAN', self.lit3(t), GOLD, 0.95)
        self.board(th, self.hr, '6%', 'NEW LOAN', self.lit6(t), CORAL, 0.80 * cold)
        self.fence(th)
        self.sale(th, t)
        # light on him: warm from his own windows, cold over the line
        po = self.o.pose(t)
        bx = self.o.box_at(t)[0]
        lw = 1 - ss((po['pelvis'][0] + 0.55) / 0.75)
        lb = 1 - ss((bx + 0.12) / 0.45)
        LM = (WARM * 0.80 * lw + COOL * 1.02 * (1 - lw)) + 0.10
        LB = (WARM * 0.86 * lb + COOL * 1.10 * (1 - lb)) + 0.10
        rim = (1.9 * k, -0.4 * k, (255, 206, 140), 0.80 * lw + 0.30)
        pp = self.o.p
        light = tuple(float(v) for v in LM)
        if t >= T_SIT0:                                                         # the box is behind him now
            self.box(th, t, LB)
            pp.draw(th, po, 0.0, light=light, rim=rim, contact=0.6)
        else:
            if t >= T_DOWN1 - 0.02:
                self.shadow(th, X_BOX)
            pp.draw(th, po, 0.0, light=light, rim=rim, contact=0.6, layers=('back', 'body', 'hair'))
            self.box(th, t, LB)
            pp.draw(th, po, 0.0, light=light, rim=rim, contact=0.0, layers=('front',))
        self.key(th, t, LM)
        self.lock_board(th, t)
        th.veil((0.10, 0.09, 0.08), 0.05, 0, th.H * 0.25)
        return th.develop(bloom=0.62, thresh=0.86, grain=0.012, exposure=1.52, frame=f)

    def shadow(self, th, x):
        X, Y = th.proj(x, 0, 0)
        s = th.scale(0)

        def d(c):
            p = skia.Paint(AntiAlias=True)
            p.setColor4f(skia.Color4f(0, 0, 0, 0.6))
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.02 * s))
            c.drawOval(skia.Rect.MakeLTRB(X - 0.42 * s, Y - 0.03 * s, X + 0.44 * s, Y + 0.035 * s), p)
        th.sheet(d, light=0.0, box=(X - 0.6 * s, Y - 0.15 * s, X + 0.6 * s, Y + 0.15 * s))


TAG = [(T0 + 0.10, T_LOCK - 0.06, 'ILLUSTRATION', 'Same balance, 30-year loans  \u00b7  drawn to scale')]


def overlays():
    """The readable tag and caption styles, with the whole film's caption pages."""
    import captions
    import tags
    captions.LAST, captions._P, captions.READABLE = 1e9, None, True
    tags.READABLE, tags.TAGS = True, list(TAG)
    return captions, tags


if __name__ == '__main__':
    from PIL import Image
    import time
    cap, tg = overlays()

    def finish(a, f):
        a = tg.draw(a, f / FPS)
        return cap.draw(a, f / FPS, 52) if f / FPS > 494.05 else a          # the previous sentence stays with its own shot
    if sys.argv[1] == 'still':
        ts = [float(v) for v in sys.argv[2].split(',')]
        W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (960, 540)
        cols = int(sys.argv[6]) if len(sys.argv) > 6 else 3
        sc = Scene(W, H)
        rows = -(-len(ts) // cols)
        S = Image.new('RGB', (W * cols, H * rows))
        for i, t in enumerate(ts):
            t0 = time.time()
            f = int(round(t * FPS))
            im = finish(sc.frame(f), f)
            S.paste(Image.fromarray(im), ((i % cols) * W, (i // cols) * H))
            print('%.2f %.1f s' % (t, time.time() - t0), flush=True)
        S.save(sys.argv[3], quality=90)
    elif sys.argv[1] == 'chunk':
        import common
        i, n = int(sys.argv[2]), int(sys.argv[3])
        W, H = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (2560, 1440)
        N = F1 - F0 + 1
        a, b = F0 + N * i // n, F0 + N * (i + 1) // n
        sc = Scene(W, H)
        enc = common.Encoder(sys.argv[4], W, H, FPS, crf=12, preset='medium')
        for f in range(a, b):
            enc.write(np.ascontiguousarray(finish(sc.frame(f), f)))
        print('chunk', i, a, b - 1, 'rc', enc.close())
