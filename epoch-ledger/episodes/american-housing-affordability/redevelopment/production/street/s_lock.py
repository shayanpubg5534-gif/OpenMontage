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


class Owner(LK.Owner):
    def __init__(self):
        self.p = P.Puppet('owner')
        self.w1 = P.Walk(self.p, -2.02, LK.X_A, 493.05, step=0.35, tstep=0.46, first='far')
        self.w2 = P.Walk(self.p, LK.X_A, LK.X_B, 496.62, step=0.37, tstep=0.52, first='far')
        self.w3 = P.Walk(self.p, LK.X_B, LK.X_C, 500.50, step=0.44, tstep=0.40, first='near')
        self.steps = [c for wk in (self.w1, self.w2, self.w3) for c in self._hits(wk)]
        self._swing()

    @staticmethod
    def _hits(wk):
        return [e[4] for e in wk.ev]

    def jolt(self, t):
        """The box lags his body: each landing foot sends it down a little, and it comes back."""
        v = 0.0
        for c in self.steps:
            d = t - c
            if 0 < d < 0.6:
                v += math.exp(-7.5 * d) * math.sin(17 * d)
        return v

    def base(self, t):
        po = super().base(t)
        w0 = 1 - ss((t - LK.T_DOWN0) / 0.4)                                       # a real load: hips forward, back straight, soft knees
        px, py = po['pelvis']
        # December 22, refinement: he stops at the line, dips and hitches the box up for a better grip before he tries it;
        # each extra sheet then drives him further down into his knees, and he does not come back up until he has let it go
        L_ = max(0.0, LK.load(t))
        po['pelvis'] = (px - 0.012 * L_, py - 0.022 * w0 - 0.040 * bump(t, 495.86, 496.24) + 0.012 * bump(t, 496.20, 496.48) - 0.055 * L_ * w0)
        po['lean'] = po.get('lean', 0.0) - 0.055 * w0
        return po

    def carry(self, po, w):
        px, py = po['pelvis']
        k = self.p.k
        return px + lerp(0.455, 0.405, w) * k, py + lerp(0.055, -0.045, w) * k

    def box_at(self, t):
        x, y, tilt = super().box_at(t)
        if t < LK.T_DOWN0:
            j = self.jolt(t)
            y -= 0.026 * j * (1 + 1.1 * LK.load(t)) - 0.055 * bump(t, 496.08, 496.46)
            tilt += 0.024 * j - 0.05 * bump(t, 496.06, 496.40)
        return x, y, tilt

    def face(self, po, t, w):
        super().face(po, t, w)
        hd = po['head']                                                                # before the line: a look across, down at the box, and across again
        dn = bump(t, 495.88, 496.45)
        hd['pitch'] -= 0.20 * dn
        hd['gaze'] = (hd['gaze'][0], hd['gaze'][1] - 0.55 * dn)
        hd['worry'] = max(hd['worry'], 0.45 * ss((t - 495.9) / 0.3) * (1 - ss((t - 500.9) / 0.4)))
        hd['pitch'] -= 0.10 * clamp(w)

    def pose(self, t):
        po = super().pose(t)
        k = self.p.k
        if t < LK.T_SIT0:
            bx, by, tilt = self.box_at(t)
            rel = ss((t - LK.T_DOWN1) / 0.25)
            hang = self.p.joints(po) if rel > 0 else None
            for side, dx, dy, bend in (('near', -0.262, 0.002, (-0.95, -0.55)), ('far', 0.335, 0.085, (-0.6, -0.9))):
                g = ss((t - LK.T_DOWN0 - 0.10) / 0.35)                             # he slides his fingers out as it touches down
                x, y = bx + lerp(dx, -0.33 if side == 'near' else 0.30, g) * 1.0, by + lerp(dy, 0.16, g) + tilt * dx
                if rel > 0:
                    h = hang['wrist_' + side]
                    x, y = lerp(x, -1.20 + (0.05 if side == 'near' else 0.18), rel), lerp(y, 0.86, rel)
                po['arms'][side]['target'] = (x, y)
                po['arms'][side]['bend'] = bend
        return po


class Lock(LK.Scene):
    BOARD = (0.120, 0.90)                                      # clear of his hair

    def __init__(self, W, H):
        super().__init__(W, H)
        self.th = fast.Fast(W, H)
        self.o = Owner()

    def lit6(self, t):
        on = ramp(t, LK.T_6 - 0.05, LK.T_6 + 0.06) * (0.70 if 0.10 < t - LK.T_6 < 0.16 else 1.0)
        return 0.46 + 0.62 * on + 0.75 * math.exp(-((t - LK.T_6 - 0.2) / 0.22) ** 2) - 0.36 * ss((t - 503.0) / 0.5)

    def fingers(self, t, light):
        """The parts of his hands that come round the box: four fingers up its face, and the far hand's tips on its corner."""
        th = self.th
        s = th.scale(0.0)
        x, y, tilt = self.o.box_at(t)
        a = 1 - ss((t - LK.T_DOWN0 - 0.08) / 0.16)
        if a <= 0.01:
            return
        m = skia.Matrix()
        m.setRotate(math.degrees(tilt), *th.proj(x, y, 0))
        Q = lambda u, v: th.proj(x + u, y + v, 0)
        press = 0.006 * LK.load(t)

        def d(c):
            c.save()
            c.concat(m)
            for i in range(4):
                u = -0.292 + 0.0335 * i
                ln = (0.058, 0.070, 0.067, 0.052)[i] - press
                p = P.capsule(Q(u, -0.030), Q(u + 0.010, ln), 0.033 * s, 0.028 * s) if hasattr(P, 'capsule') else None
                c.drawPath(polyp(p) if not isinstance(p, skia.Path) else p, th.paper(tuple(int(v * (1.0 - 0.03 * i)) for v in SKIN), tile_px=140))
                th.edge(c, polyp(p) if not isinstance(p, skia.Path) else p, rgb255=(255, 226, 196), width=1.1, a=0.6)
            for i in range(4):
                v = 0.055 + 0.0320 * i
                ln = (0.050, 0.060, 0.058, 0.046)[i]
                p = P.capsule(Q(BW / 2 + 0.085, v + 0.018), Q(BW / 2 + 0.030 - ln * 0.6, v), 0.031 * s, 0.026 * s)
                c.drawPath(polyp(p) if not isinstance(p, skia.Path) else p, th.paper(tuple(int(q * 0.92) for q in SKIN), tile_px=140))
                th.edge(c, polyp(p) if not isinstance(p, skia.Path) else p, rgb255=(255, 226, 196), width=1.0, a=0.5)
            c.restore()
        th.sheet(d, shadow=(0, 3 * self.th.k, 3 * self.th.k, 0.4 * a), light=np.asarray(light) * 1.02 if not np.isscalar(light) else light,
                 box=bounds([Q(-0.3, -0.2), Q(0.6, 0.4)], 6))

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
        rim = (1.9 * k, -0.4 * k, (255, 206, 140), 0.80 * lw + 0.30)
        pp = self.o.p
        light = tuple(float(v) for v in LM)
        if t >= LK.T_DOWN1 - 0.02:                                               # from here the box is in front: he stands and sits behind its face
            pp.draw(th, po, 0.0, light=light, rim=rim, contact=0.6)
            self.shadow(th, LK.X_BOX)
            self.box(th, t, LB)
        else:
            pp.draw(th, po, 0.0, light=light, rim=rim, contact=0.6, layers=('back', 'body', 'hair'))
            self.box(th, t, LB)
            pp.draw(th, po, 0.0, light=light, rim=rim, contact=0.0, layers=('front',))
            self.fingers(t, LM)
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
            q.walk(b, t0, step=0.44 if abs(b - a) > 4 else 0.38, tstep=0.40)
            q.look(500, yaw=0.8 * d, body=0.7 * d, gx=0.3 * d, smile=0.2)
            te = q.walks[-1][0].t_end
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
