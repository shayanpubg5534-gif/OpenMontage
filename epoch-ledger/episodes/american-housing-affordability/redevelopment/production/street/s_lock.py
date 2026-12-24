#!/usr/bin/env python3
"""Lock-in, refined (film 493.70 to 505.10 s, frames 14811 to 15152), and the street that follows it (to 517.3 s).

Built on the approved pilot (improve/lockin.py). What changed on December 22, 2026: his hands hold the box, one under it
and one round its far corner, with the fingers over the card; the box follows his steps a little late and pulls his arms
down when a foot lands; his feet stay above the captions; the 6% board can be read from the first frame and still lights
on its word; and he sits down behind the box's face, so both labels stay readable. The sheets keep their exact ratio.

The street: his house is one of five with a sign in the yard. The signs go down; one is left, and buyers gather at it.
"""
import os
import sys

from world import *                                                                                      # noqa: F401,F403
import fast
sys.path.insert(0, os.path.join(PROD, 'improve'))
import lockin as LK                                                                                      # noqa: E402
import duo                                                                                               # noqa: E402
from duo import mixp                                                                                     # noqa: E402
from folk import V                                                                                       # noqa: E402

F0, F1 = 14811, 15517
CUT = 505.10
LK.CAM_W = ((0.0, 0.72, -4.30), 0.900, 0.550, 0.0)
LK.CAM_M = ((0.10, 0.75, -3.98), 0.900, 0.530, 0.0)
LK.CAM_E = ((-0.06, 0.73, -4.22), 0.900, 0.545, 0.0)
LK.CAM_E2 = ((-0.10, 0.72, -4.08), 0.900, 0.540, 0.0)
BW, BH, SH = LK.BW, LK.BH, LK.SH
SKIN = (206, 156, 120)


def camera(t):
    def mix(a, b, u):
        return tuple(lerp(p, q, u) for p, q in zip(a[0], b[0])), lerp(a[1], b[1], u), lerp(a[2], b[2], u), 0.0
    k = [(LK.T0, LK.CAM_W, None), (496.6, ((0.02, 0.73, -4.22), 0.900, 0.548, 0.0), 'lin'), (498.9, LK.CAM_M, 'io'), (500.30, ((0.10, 0.75, -3.92), 0.900, 0.528, 0.0), 'lin'),
         (501.80, LK.CAM_E, 'io'), (LK.T1, LK.CAM_E2, 'lin')]
    for a, b in zip(k, k[1:]):
        if t <= b[0]:
            u = clamp((t - a[0]) / (b[0] - a[0]))
            return mix(a[1], b[1], ss(u) if b[2] == 'io' else u)
    return k[-1][1]


LK.camera = camera


ZB = 0.24                                                                     # he stands this far behind the face of the box


class Owner(duo.Person):
    """The homeowner on the couple's skeleton (street/cast.py, 'owner'): December 24, 2026.

    The scene, its clock and the box are those of the approved shot. New: hands that go under the box and carry it, a body
    that answers its weight from the feet up, and a face that says what each beat means. LK.Scene asks him for box_at,
    hand and swing."""
    L = LK.Owner.L

    def __init__(self):
        super().__init__('owner', -2.02, 3.1, yaw=0.60)
        self.raw = False
        self.walk(LK.X_A, 493.05, step=0.35, tstep=0.46)
        self.walk(LK.X_B, 496.62, step=0.37, tstep=0.52)
        self.walk(LK.X_C, 500.50, step=0.44, tstep=0.40, yaw=0.60)
        self.steps = sorted(t for wk in self.walks for t, _ in wk.land)
        LK.Owner._swing(self)

    swing = LK.Owner.swing

    # -- the body, before the head and the hands
    def base(self, t):
        self.raw = True
        po = super().pose(t)
        self.raw = False
        return po

    def act(self, po, S, S1, t):
        return po if self.raw else super().act(po, S, S1, t)

    def _state(self, t):
        """Where he looks and what he feels: hope, strain, relief, a last look over, and the key in his hand."""
        w_ = LK.load(t)
        q = dict(yaw=0.60, head={})
        LK.Owner.face(self, q, t, w_)
        hd = q['head']
        dn = bump(t, 495.88, 496.45)                                                   # before the line: across, down at the box, and across again
        worry = max(hd['worry'], 0.45 * ss((t - 495.9) / 0.3) * (1 - ss((t - 500.9) / 0.4)))
        sit = ss((t - 502.8) / 0.6)
        return dict(yaw=hd['yaw'], pitch=hd['pitch'] - 0.20 * dn - 0.10 * clamp(w_), gx=hd['gaze'][0], gy=hd['gaze'][1] - 0.55 * dn, smile=clamp(hd['smile'], -1, 1), worry=clamp(worry), brow=hd['brow'],
                    open=hd['open'], tilt=hd['tilt'], body=0.60, slump=0.30 * sit, lean=0.0, lid=max(0.0, hd['lid']))

    def jolt(self, t):
        """The box lags his body: each landing foot sends it down a little, and it comes back."""
        return sum(math.exp(-7.5 * (t - c)) * math.sin(17 * (t - c)) for c in self.steps if 0 < t - c < 0.6)

    def heft(self, po, t):
        """A real load: hips forward, back straight, soft knees; every extra sheet drives him further down."""
        w_ = LK.load(t)
        L_, w0 = max(0.0, w_), 1 - ss((t - LK.T_DOWN0) / 0.4)
        shake = 0.004 * math.sin(t * 34) * clamp(w_) * ramp(t, 499.6, 500.0)
        dx = -0.062 * w_ + shake
        dy = -0.085 * w_ - 0.022 * w0 - 0.040 * bump(t, 495.86, 496.24) + 0.012 * bump(t, 496.20, 496.48) - 0.055 * L_ * w0
        po['pelvis'] = po['pelvis'] + V(dx, dy, 0)
        po['lean'] += -0.13 * w_ - 0.075 * w0
        return po

    # -- the box: centre x, bottom y, tilt
    def box_at(self, t):
        if t >= LK.T_DOWN1:
            return LK.X_BOX, 0.0, 0.0
        q = min(t, LK.T_DOWN0 + 0.25)
        w_ = LK.load(t)
        px, py = self.heft(self.base(q), q)['pelvis'][:2]
        x, y = px + lerp(0.505, 0.475, w_), py + lerp(0.030, -0.030, w_)
        if t > LK.T_DOWN0:
            u = clamp((t - LK.T_DOWN0) / (LK.T_DOWN1 - LK.T_DOWN0))
            return lerp(x, LK.X_BOX, ss(u)), lerp(y, 0.0, ein(u, 1.7) * 0.6 + 0.4 * u), 0.0
        j = self.jolt(t)
        return x, y - 0.026 * j * (1 + 1.1 * w_) - 0.055 * bump(t, 496.08, 496.46), 0.035 * w_ + 0.006 * math.sin(t * 31) * w_ + 0.024 * j - 0.05 * bump(t, 496.06, 496.40)

    def pose(self, t):
        if t >= LK.T_SIT0:
            return self.sit(t)
        po = self.heft(self.base(t), t)
        if t > LK.T_DOWN0:                                                              # he bends his knees and puts it down
            u = clamp((t - LK.T_DOWN0) / (LK.T_DOWN1 - LK.T_DOWN0))
            d = math.sin(math.pi * 0.5 * u) if t < LK.T_DOWN1 else 1 - ss((t - LK.T_DOWN1) / 0.36)
            po['pelvis'] = po['pelvis'] + V(-0.12 * d, -0.36 * d, 0)
            po['lean'] += 0.66 * d
            po['ppitch'] += 0.16 * d
        S, S1 = self._state(t), self._state(t + 0.10)
        po = super().act(po, S, S1, t)
        w_ = LK.load(t)
        po['shrug'] = tuple(v - 0.55 * clamp(w_) + 0.6 * bump(t, 501.80, 502.3) for v in po['shrug'])            # the weight pulls the shoulders down; letting go lifts them
        return self.arms(po, t)

    def arms(self, po, t):
        """Both hands under the box, on their edges, until it stands on the ground."""
        bx, by, tilt = self.box_at(t)
        g, rel = ss((t - LK.T_DOWN0 - 0.10) / 0.32), ss((t - LK.T_DOWN1) / 0.28)
        k_ = 1 - rel
        #   near: under the corner on our side; far: round the other side. As the box goes down they slide up its sides
        nx, ny = bx + lerp(-0.275, -0.40, g), by + lerp(-0.030, 0.27, g) - tilt * 0.275
        fx, fy = bx + lerp(0.300, 0.36, g), by + lerp(-0.052, 0.27, g) + tilt * 0.300
        po = dict(po, arms=dict(po['arms']))
        n = self.reach(po, 'near', nx, ny, k_, (-0.75, -0.75), dict(z=lerp(-0.13, -0.10, g), bz=-0.30, hand=(lerp(0.92, 0.30, g), lerp(0.10, -0.95, g), -0.12), palm=(lerp(-0.1, 0.9, g), lerp(1.0, 0.3, g), 0.05), curl=0.22, spread=0.3))
        f = self.reach(po, 'far', fx, fy, k_, (0.1, -1.0), dict(z=0.02, bz=0.35, hand=(lerp(0.80, -0.1, g), lerp(0.30, -0.95, g), -0.55), palm=(-0.25, 1.0, 0.25), curl=0.30, spread=0.35))
        n['layer'], f['layer'] = False, True
        return po

    def sit(self, t):
        """Up from the box, a step round it with each foot, and down onto it. Then the key, up into the light."""
        f = self.f
        u = clamp((t - LK.T_SIT0) / (LK.T_SIT1 - LK.T_SIT0))
        a = self.stand(LK.X_C, 0.60 * duo.Q90, t)
        b = duo.seat(f, LK.X_BOX + 0.17, 0.70 * duo.Q90, BH + SH - 0.02, 0.0, t, lean=0.07, seed=self.seed)
        for s, dx in (('R', -0.03), ('L', 0.05)):
            b['feet'][s]['at'] = b['feet'][s]['at'] + V(dx, 0, 0)
        fall = ss(clamp((u - 0.40) / 0.52))
        po = dict(mixp(a, b, ss(clamp((u - 0.10) / 0.80))))
        po['sit'] = u > 0.62
        po['ground'] = 0.0
        bounce = -0.018 * math.exp(-9 * (t - LK.T_SIT1 + 0.08)) * math.sin(20 * (t - LK.T_SIT1 + 0.08)) if t > LK.T_SIT1 - 0.08 else 0.0
        pa, pb = a['pelvis'], b['pelvis']
        gx = ss(clamp((u - 0.02) / 0.76))
        po['pelvis'] = V(lerp(pa[0], pb[0], gx), lerp(pa[1], pb[1], fall) + bounce, lerp(pa[2], pb[2], gx))
        po['feet'] = {}
        for s, (u0, u1) in (('L', (0.00, 0.44)), ('R', (0.34, 0.80))):
            uf = clamp((u - u0) / (u1 - u0))
            A, B, e = a['feet'][s], b['feet'][s], ss(uf)
            po['feet'][s] = dict(at=A['at'] + (B['at'] - A['at']) * e + V(0, 0.10 * math.sin(math.pi * e), 0), h=lerp(A['h'], B['h'], e), pitch=-0.35 * math.sin(math.pi * uf) * (1 - uf) * 2, toe=-0.2 * math.sin(math.pi * uf) * (1 - uf))
        po['lean'] += 0.34 * math.sin(math.pi * clamp((u - 0.30) / 0.70))
        po = super().act(po, self._state(t), self._state(t + 0.10), t)
        up, close = ss((t - 502.12) / 0.85), ss((t - (LK.T_LOCK + 0.02)) / 0.20)
        px, py = po['pelvis'][:2]
        po = dict(po, arms=dict(po['arms']))
        # the far hand finds the knee; the other brings the key up, and closes on it
        S = f.solve(po)
        kn = S['knL']
        q = self.reach(po, 'far', kn[0] - 0.085, kn[1] + 0.062, ss(clamp((u - 0.45) / 0.5)), (-0.2, -1.0), dict(z=float(kn[2]) - 0.01, bz=0.4, hand=(0.90, -0.30, -0.25), palm=(-0.2, -1.0, 0.0), curl=0.35, spread=0.3))
        q['layer'] = False if u > 0.8 else True
        q = self.reach(po, 'near', px + lerp(0.36, 0.33, close), py + lerp(0.36, 0.345, close) + 0.004 * math.sin(t * 2.0), up, (-0.55, -1.0), dict(z=-0.20, bz=-0.35, hand=(0.72, 0.62, -0.10), palm=(-0.35, 0.40, -0.85), curl=lerp(0.62, 1.0, close), spread=0.0))
        q['layer'] = False
        return po

    # -- the hand the key hangs from, on the plane of the box
    def grasp(self, t):
        po = self.place(self.pose(t), ZB)
        S = self.f.solve(po)
        return po, S

    def hand(self, t):
        po, S = self.grasp(t)
        wr, d, n, _ = self.f.hand_frame(S, po, 'R')
        p = wr + d * 0.070 + n * lerp(0.004, 0.022, ss((t - 502.5) / 0.5))
        ex, ey, ez = LK.camera(t)[0]
        q = -ez / (p[2] - ez)
        return ex + (p[0] - ex) * q, ey + (p[1] - ey) * q


class Lock(LK.Scene):
    BOARD = (0.120, 0.90)                                      # clear of his hair

    def __init__(self, W, H):
        super().__init__(W, H)
        self.th = fast.Fast(W, H)
        self.o = Owner()
        self.st = duo.Stage(self.th)

    def lit6(self, t):
        on = ramp(t, LK.T_6 - 0.05, LK.T_6 + 0.06) * (0.70 if 0.10 < t - LK.T_6 < 0.16 else 1.0)
        return 0.46 + 0.62 * on + 0.75 * math.exp(-((t - LK.T_6 - 0.2) / 0.22) ** 2) - 0.36 * ss((t - 503.0) / 0.5)

    def frame(self, f):
        t = f / FPS
        th = self.th
        cam = LK.camera(t)
        th.set_cam(*cam)
        th.set_shutter(None)
        th.start(None)
        k = th.k
        self.back(th, t)
        cold = 1 - 0.45 * ss((t - 502.95) / 0.5)
        self.board(th, self.hl, '3%', 'MY LOAN', self.lit3(t), LK.GOLD, 0.95)
        self.board(th, self.hr, '6%', 'NEW LOAN', self.lit6(t), LK.CORAL, 0.90 * cold)
        self.fence(th)
        self.sale(th, t)
        po = self.o.pose(t)
        bx = self.o.box_at(t)[0]
        lw = 1 - ss((po['pelvis'][0] + 0.55) / 0.75)
        lb = 1 - ss((bx + 0.12) / 0.45)
        LM = (LK.WARM * 0.80 * lw + LK.COOL * 1.02 * (1 - lw)) + 0.10
        LB = (LK.WARM * 0.86 * lb + LK.COOL * 1.10 * (1 - lb)) + 0.10
        kw = dict(key=(-0.65 if lw > 0.5 else -0.45, -0.75), rim=0.55 + 0.35 * lw)
        light = tuple(float(v) for v in LM)
        wd, F = self.st, self.o.f
        wd.k = k
        q = self.o.place(po, ZB)
        if t >= LK.T_DOWN1 - 0.02:                                               # from here the box is in front: he stands and sits behind its face
            duo.draw_one(wd, F, q, light, kw, 0.6)
            self.shadow(th, LK.X_BOX)
            self.box(th, t, LB)
        else:                                                                    # him, the box, and the arm on our side, its hand under the edge
            S = duo.draw_one(wd, F, q, light, kw, 0.6, only='body')
            self.box(th, t, LB)
            duo.draw_one(wd, F, q, light, kw, 0.0, only='arms', S=S)
        self.key(th, t, LM)
        self.lock_board(th, t)
        th.veil((0.10, 0.09, 0.08), 0.05, 0, th.H * 0.25)
        return th.develop(bloom=0.62, thresh=0.86, grain=0.012, exposure=1.52, frame=f)


# ---- the street -----------------------------------------------------------------------------------------------------------
S1, S2 = 'c3_07.3', 'c3_07.4'
T_FEW, T_BUY, T_LIST, T_GAP, T_HOW, T_INF = w(S1, 'fewer'), w(S1, 'buyers'), w(S1, 'fewer', 1), w(S2, 'gap'), w(S2, 'how'), w(S2, 'inferred')
HX = [-7.4, -3.7, 0.0, 3.7, 7.4]
KEEP = 3
FALL = {0: T_FEW - 0.05, 4: T_FEW + 0.55, 1: T_FEW + 1.10, 2: T_FEW + 1.65}


class Street(World):
    def __init__(self, W, H):
        super().__init__(W, H)
        self.crowd = []
        # who, from, to, when, depth
        rows = [('single_w', -3.6, 0.95, 505.6, 0.55, 1.2), ('man', -4.9, 0.12, 505.9, 0.0, 2.0), ('woman', -5.6, -0.62, 506.0, 0.12, 4.4),
                ('single_m', 6.4, 3.35, 506.6, 0.35, 3.1), ('owner2', 7.2, 4.15, 507.0, -0.1, 5.7), ('single_w2', -6.5, -1.45, 506.4, 0.35, 6.6)]
        P.KINDS.setdefault('owner2', dict(P.KINDS['owner'], coat=(92, 124, 92), coat2=(66, 92, 68), hair=(60, 42, 34), skin=(150, 104, 78)))
        P.KINDS.setdefault('single_w2', dict(P.KINDS['single_w'], coat=(54, 112, 132), coat2=(38, 82, 98)))
        for kind, a, b, t0, z, seed in rows:
            q = Actor(kind, a, seed, yaw=0.7 if a < b else -0.7)
            d = 1 if a < b else -1
            te = q.walk(b, t0, step=0.44 if abs(b - a) > 4 else 0.38, tstep=0.40)
            q.look(500, yaw=0.8 * d, body=0.7 * d, gx=0.3 * d, smile=0.2)
            q.look(te - 0.2, pitch=0.10, gy=0.2, smile=0.0, brow=0.3)
            q.look(max(te, T_LIST) + 0.1, worry=0.55, smile=-0.35)
            q.look(T_HOW + 0.1 * seed, yaw=-0.35 * d, gx=-0.5 * d, pitch=0.0, T=0.5)
            self.crowd.append((z, q))
        self.crowd.sort(key=lambda r: -r[0])

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(505.1, (0.0, 1.75, -9.6), 0.92, 0.460), (T_BUY, (0.35, 1.75, -9.2), 0.92, 0.455, 'lin'), (T_LIST + 0.6, (1.10, 1.70, -7.6), 0.92, 0.432), (517.4, (1.16, 1.70, -7.3), 0.92, 0.425, 'lin')], t))
        E = self.era('2025')
        self.sky(E, sun=0.62, t=t)
        self.hills(E)
        gone = {i: ss((t - FALL[i] - 0.2) / 0.5) for i in FALL}
        pools = [(HX[i], 1.0, 6.0, 1.9, (0.62 * g, 0.42 * g, 0.22 * g)) for i in range(5) for g in [1.0 if i == KEEP else 1 - 0.55 * gone[i]]]
        pools += [(HX[KEEP] - 1.4, 1.0, 1.2, 2.6, (0.36, 0.25, 0.13))]
        self.field(E, pools)
        for i, (x, h) in enumerate(((-9.6, 3.9), (-5.5, 3.2), (-1.8, 3.7), (1.9, 3.1), (5.6, 3.8), (9.8, 3.4))):
            self.tree('s%d' % i, x, 8.6, h, 3 + 2 * i, t, E)
        self.ground(E, walk=(1.5, -5.2), paths=[((x, 6.0), (x, 1.5), 0.30) for x in HX])
        for i, x in enumerate(HX):
            g = 1.0 if i == KEEP else 1 - 0.35 * gone[i]
            self.house('v%d' % i, x, 6.4, ('cream', 'sage', 'rose', 'blue', 'white')[i], s=0.33, t=t, win=(g, g), lit=1.0 if i == KEEP else g, ppm=150)
        self.fence(4.4, -14, 14, gaps=[(x - 0.4, x + 0.4) for x in HX], h=0.5)
        for i, x in enumerate(HX):
            zz = 1.9 if i == KEEP else 4.0
            X = x - (0.95 if i == KEEP else 0.80)
            self.sale(X, zz, t, down=FALL.get(i), s=0.92 if i != KEEP else 1.05, lit=0.5 * ss((t - T_LIST) / 0.5) if i == KEEP else 0.0)
        for z, q in self.crowd:
            q.draw(self, t, z, light=(0.92, 0.84, 0.74), rim=0.75, side=1 if q.x < HX[KEEP] - 0.95 else -1)
        a = ss((t - T_GAP + 0.25) / 0.2)
        if a > 0:
            self.print(0.245, 0.235, 0.36, 0.165, [('RATE GAP', 0.056, STEN, INK, 0.34), ('MEASURED', 0.037, INTER, GREEN, 0.75, 0.10)], d=t - T_GAP + 0.25, up=0.4, threads=True)
        if t > T_HOW:
            self.dashed(0.735, 0.235, 0.40, 0.165, t - T_HOW, t - T_INF)
        return self.done(f)

    def dashed(self, cx, cy, w_, h_, d, d2):
        """What is only inferred: a card drawn as an outline, with the street showing through."""
        th, W, H, k = self.th, self.W, self.H, self.k
        e = settle(d, 0.42)
        X, Y, bw, bh = cx * W, (cy - 0.4 * (1 - e)) * H, w_ * W, h_ * H
        r = skia.Rect.MakeXYWH(X - bw / 2, Y - bh / 2, bw, bh)
        p = skia.Path()
        p.addRoundRect(r, 7 * k, 7 * k)
        th.sheet(lambda c: c.drawPath(p, th.flat((0.004, 0.016, 0.022), 0.80)), light=1.0, box=(r.left(), r.top(), r.right(), r.bottom()))

        def ln(c):
            q = th.flat((1, 1, 1), 1.0, stroke=3.4 * k)
            q.setPathEffect(skia.DashPathEffect.Make([17 * k, 11 * k], 0))
            c.drawPath(p, q)
        bx = (r.left() - 8, r.top() - 8, r.right() + 8, r.bottom() + 8)
        th.lamp(ln, bx, CREAM, gain=0.75, soft=4.0, softgain=0.1)
        for s, cap, font, row, col, g in (('HOMES IT HOLDS BACK', 0.050, STEN, 0.34, CREAM, 0.9), ('INFERRED, NOT MEASURED', 0.034, INTER, 0.75, AMBER, 1.25 * ss(d2 / 0.2 + 0.6))):
            cp = self.fit(s, cap * H, font, bw * 0.90, 0.03)
            n, _ = th.text(s, X, r.top() + row * bh + cp / 2, cp, font=font, wght=800 if 'VF' in font else None, track=0.03)
            th.lamp(lambda c: c.drawPath(n, th.flat((1, 1, 1))), bx, col, gain=g, soft=5.0, softgain=0.12)


class Scene:
    def __init__(self, W=1920, H=1080):
        self.WH, self.a, self.b = (W, H), None, None

    def frame(self, f):
        if f / FPS < CUT:
            self.a = self.a or Lock(*self.WH)
            return self.a.frame(f)
        self.b = self.b or Street(*self.WH)
        return self.b.frame(f)


TAG = [(493.8, LK.T_LOCK - 0.06, 'ILLUSTRATION', 'Same balance, 30-year loans  \u00b7  drawn to scale'),
       (505.3, 517.2, 'ILLUSTRATION', 'How lock-in thins out listings')]

if __name__ == '__main__':
    main(Scene, F0, F1, TAG)
