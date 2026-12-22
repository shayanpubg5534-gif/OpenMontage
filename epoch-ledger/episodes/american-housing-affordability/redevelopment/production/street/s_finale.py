#!/usr/bin/env python3
"""The last scene with the new people (street/folk.py): the experiment of December 22, 2026. s_end.py is unchanged.

Three shots where there was one:
  A  the path grows from 5.4 to 9.5 stones, as before; the couple watch it from its foot, seen from behind
  B  from the house's side: she turns to him, he meets her eyes, their hands join, they look up again
  C  from behind: the first step, together, onto the first stone, and on towards the house; the sign-off; the end screen
Every movement is placed from the end of the last word (965.52) and the voice of the sign-off.
"""
from world import *                                                                                      # noqa: F401,F403
import world as WD
import s_end as E
import folk as K
from folk import V

E.V1, E.V2, E.END0, E.END1 = 968.15, 970.79, 975.70, 987.70
V1, V2, END0, END1 = E.V1, E.V2, E.END0, E.END1
E.CIRCLE = (560, 748)                                                                    # clear of the couple
F0, F1 = int(round(E.KH * 30)), int(round(END1 * 30)) - 1
TB, TC = 966.55, 968.65                                                                      # the two cuts
D2 = math.pi / 180


def mj(u):
    u = clamp(u)
    return u * u * u * (10 + u * (-15 + 6 * u))


def tr(t, *keys):
    """A channel through (time, value) keys: each move starts and ends at rest."""
    if t <= keys[0][0]:
        return keys[0][1]
    for a, b in zip(keys, keys[1:]):
        if t < b[0]:
            return a[1] + (b[1] - a[1]) * mj((t - a[0]) / (b[0] - a[0]))
    return keys[-1][1]


def blinks(t, *at):
    v = 0.0
    for a in at:
        d = t - a
        v = max(v, mj(d / 0.06) if d < 0.06 else 1.0 if d < 0.10 else 1 - mj((d - 0.10) / 0.13))
    return v


class Stride:
    """A walk along a heading, from standing: the weight goes over one foot, the body falls forward, the feet catch it.
    A foot on the ground stays where it is: heel, sole, ball, toes; the hips are carried over it."""

    def __init__(self, folk, x, z, h, t0, step=0.48, T=0.60, first='R', acc=0.95, stop=1e9, dec=1.5):
        self.f, self.o, self.h, self.t0, self.L, self.T, self.acc = folk, V(x, 0, z), h, t0, step, T, acc
        self.v = step / T
        self.stop, self.dec = stop, dec
        self.first = first
        other = 'L' if first == 'R' else 'R'
        self.ev = {'R': [], 'L': []}
        pos = {'R': 0.0, 'L': 0.0}
        self.land = []
        for k in range(60):
            if t0 + T * (1.0 + k) > stop + dec + 0.7 * T:
                break
            s = first if k % 2 == 0 else other
            tl = t0 + T * (1.0 + k)
            to = self.s(tl) + 0.5 * step * min(1.0, self.sv(tl) / self.v * 0.8 + 0.2)
            self.ev[s].append((tl - (0.66 if k == 0 else 0.78) * T, tl, pos[s], to))
            pos[s] = to
            self.land.append((tl, s))

    def s(self, t):
        q, a = t - self.t0, self.acc
        if q <= 0:
            return 0.0
        u = q / a
        if u < 1:
            return self.v * a * (u ** 3 - u ** 4 / 2)
        z = clamp((t - self.stop) / self.dec)                                            # and it comes to rest as it began
        return self.v * (min(t, self.stop) - self.t0 - a / 2) + self.v * self.dec * (z - z ** 3 + z ** 4 / 2)

    def sv(self, t):
        return self.v * ss((t - self.t0) / self.acc) * (1 - ss((t - self.stop) / self.dec))

    def foot(self, s, t):
        """(along, height of the ankle, pitch, toe)"""
        ah, ball, heel = 0.082, (0.115, -0.066), (-0.060, -0.080)

        def pivot(p, along, a):                                                # the ankle when the foot turns by a about p
            c_, s_ = math.cos(a), math.sin(a)
            fx, fy = p[0] * c_ - p[1] * s_, p[0] * s_ + p[1] * c_
            return along + p[0] - fx, ah + p[1] - fy
        up = -0.62
        at = 0.0
        for lift, tl, a, b in self.ev[s]:
            if t < lift:
                q = (t - (lift - 0.40 * self.T)) / (0.40 * self.T)
                if q > 0:
                    g = up * ss(q) * (0.7 if a == 0.0 else 1.0)
                    x, y = pivot(ball, a, g)
                    return x, y, g, g
                g = 0.30 * (1 - ss((t - last) / 0.13)) if at > 0 else 0.0
                if g > 0.002:
                    x, y = pivot(heel, at, g)
                    return x, y, g, 0.0
                return at, ah, 0.0, 0.0
            if t < tl:
                u = (t - lift) / (tl - lift)
                g0 = up * (0.7 if a == 0.0 else 1.0)
                x0, y0 = pivot(ball, a, g0)
                x1, y1 = pivot(heel, b, 0.30)
                e = 0.25 * u + 0.75 * ss(u)
                y = lerp(y0, y1, u ** 0.8) + 0.040 * math.sin(math.pi * u) ** 1.3
                g = lerp(g0, 0.30, ss(u * 1.05))
                return lerp(x0, x1, e), y, g, g0 * max(0.0, 1 - u * 3)
            at, last = b, tl
        return at, ah, 0.0, 0.0

    def pose(self, t):
        f, h, T = self.f, self.h, self.T
        B = K.heading(h)
        po = f.rest(self.o[0], self.o[2], h)
        go = 1 - ss((t - self.stop - 0.2) / (self.dec + 0.3))                                 # 1 walking, 0 standing again
        env = ss((t - self.t0 - 0.10) / 0.80) * go
        # where in the step: 0 as a foot lands, 1 as the next one does; before the first landing, the start
        k = (t - self.t0) / T - 1.0
        i = max(-1, int(math.floor(k)))
        ph = k - i if k > -1 else 0.0
        st = 'R' if ((i % 2 == 0) == (self.first == 'R')) else 'L'              # the foot that carries
        sg = 1 if st == 'R' else -1
        early = ss((t - self.t0 + 0.34) / 0.34)
        if k <= -1:
            sway = sg * 0.036 * early
            bob, roll_, yw = -0.006 * early, -sg * 0.035 * early, 0.0
        else:
            sway = sg * lerp(0.026, 0.036, 1 if i == -1 else 0) * (math.sin(math.pi * ph) if i > -1 else math.cos(math.pi * ph / 2) ** 1.0)
            low, high = -0.034, -0.009
            bob = lerp(low, high, 0.5 - 0.5 * math.cos(2 * math.pi * ph)) if i > -1 else lerp(-0.006, low, ss(ph))
            roll_ = -sg * 0.045 * (math.sin(math.pi * ph) if i > -1 else math.cos(math.pi * ph / 2))
            yw = -sg * 0.10 * math.cos(math.pi * ph) * env if i > -1 else -sg * 0.10 * -ss(ph) * env
        sway, roll_, bob = sway * go, roll_ * go, bob * go
        s = self.s(t) + 0.012 * math.sin(2 * math.pi * ph) * env * (i > -1)
        q = self.o + B[:, 2] * s + B[:, 0] * sway
        po['pelvis'] = V(q[0], f.hip_y + bob * f.k, q[2])
        po['proll'], po['side'], po['pyaw'], po['twist'] = roll_, -0.35 * roll_, yw, -1.7 * yw
        po['lean'] = 0.03 + 0.035 * env
        a = f.c['hip'] * 0.80
        for sd in 'RL':
            x, y, g, toe = self.foot(sd, t)
            p = self.o + B[:, 0] * (a if sd == 'R' else -a) + B[:, 2] * x
            po['feet'][sd] = dict(at=V(p[0], y, p[2]), h=h - (0.09 if sd == 'R' else -0.09) * (1 - 0.4 * env), pitch=g, toe=toe)
        lag = 0.07 / T
        cs = math.cos(math.pi * (ph - lag)) if i > -1 else -ss(ph - lag)
        for sd in 'RL':
            m = -1 if sd == st else 1
            sw = 0.30 * m * cs * env
            po['arms'][sd].update(swing=0.03 + sw, bend=0.24 + 0.30 * max(0.0, sw), out=0.09, curl=0.45)
        po['swing'] = (-0.10 * sway * env, (-0.016 - 0.016 * math.cos(2 * math.pi * (ph - 0.18))) * env)
        po['head'].update(pitch=-0.02 - 0.5 * po['lean'] + 0.4 * 0.03, roll=-0.4 * roll_)
        po['breath'] = 0.5 + 0.5 * math.sin(t * 1.9 + f.seed)
        return po


def hold(M, F, pm, pf, sm, sf, u, tq=0.0, fwd=None, drop=0.0):
    """Join his left hand and her right: both hands to one place between them, his fingers round hers.
    u: 0 apart, 1 joined; tq: how firmly."""
    a, b = sm['shL'], sf['shR']
    mid = 0.5 * (a + b)
    y = min(a[1], b[1]) - 0.480 + drop
    c = V(mid[0], y, mid[2]) + (fwd if fwd is not None else V(0, 0, 0))
    Bm, Bf = sm['Bh'], sf['Bh']
    f = K.unit(Bm[:, 2] + Bf[:, 2])
    side = K.unit(Bm[:, 0] + Bf[:, 0])                                               # their right
    for (P_, po, S, s, sg) in ((M, pm, sm, 'L', 1), (F, pf, sf, 'R', -1)):
        A = po['arms'][s]
        A['held'] = u > 0
        if u <= 0:
            continue
        # palm to palm: his turned back, hers forward; each hand points down and across, the wrists on either side
        him = P_ is M
        d = K.unit(V(0, -1, 0) - side * sg * 0.62 + f * 0.06)
        tgt = c + V(0, 0.030, 0) - d * 0.052 + f * (0.014 if him else -0.014)
        A['target'] = S['wr' + s] * (1 - u) + tgt * u
        e0 = K.unit(S['el' + s] - 0.5 * (S['sh' + s] + S['wr' + s]))                                  # the elbow leaves from where it hangs
        A['pole'] = e0 * (1 - u) + K.unit(-f * 0.55 + side * sg * 0.55 + V(0, -0.6, 0)) * u
        A['hand'] = (d, u)
        A['palm'] = ((-f if him else f), u)
        A['curl'] = lerp(A['curl'], lerp(0.22, 0.74 if him else 0.80, tq), u)
        A['spread'] = 0.6 * u * (1 - tq)


class Reverse(World):
    """Shot B: the street behind them, dim and soft; the light of the house on their faces."""

    def __init__(self, W, H):
        super().__init__(W, H)
        self.m, self.f = K.Folk('man', 2.0), K.Folk('woman', 4.4)

    def soften(self, q=6, n=3):
        """The far street, out of focus: the frame so far, pooled, blurred and spread out again."""
        L = self.th.L
        H, W = L.shape[:2]
        h, w_ = H // q, W // q
        s = L[:h * q, :w_ * q].reshape(h, q, w_, q, 3).mean((1, 3))
        for _ in range(n):
            p = np.pad(s, ((1, 1), (1, 1), (0, 0)), mode='edge')
            s = 0.25 * p[1:-1, 1:-1] + 0.125 * (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) + 0.0625 * (p[:-2, :-2] + p[:-2, 2:] + p[2:, :-2] + p[2:, 2:])
        y, x = (np.arange(H) + 0.5) / q - 0.5, (np.arange(W) + 0.5) / q - 0.5
        y0, x0 = np.clip(np.floor(y).astype(int), 0, h - 2), np.clip(np.floor(x).astype(int), 0, w_ - 2)
        fy, fx = np.clip(y - y0, 0, 1)[:, None, None].astype(np.float32), np.clip(x - x0, 0, 1)[None, :, None].astype(np.float32)
        r = s[y0] * (1 - fy) + s[y0 + 1] * fy
        L[:] = r[:, x0] * (1 - fx) + r[:, x0 + 1] * fx

    def poses(self, t):
        T = TB
        br = 0.5 + 0.5 * math.sin((t - T) * 1.9 + 0.3) * 0.5 + tr(t, (T + 1.45, 0.0), (T + 1.95, 0.9))
        pm, pf = self.m.rest(-0.315, 0.02, -8 * D2), self.f.rest(0.305, -0.02, -14 * D2)
        # she looks at him: the eyes, then the head, then a little of the shoulders
        a = tr(t, (T - 0.30, 0.0), (T + 0.32, 0.86), (T + 1.46, 0.86), (T + 1.86, 0.06))
        eg = tr(t, (T - 0.40, 0.1), (T - 0.22, 0.9), (T + 0.10, 0.9), (T + 0.42, 0.42), (T + 1.36, 0.42), (T + 1.50, -0.5), (T + 1.86, 0.12))
        pf['head'].update(yaw=a, pitch=tr(t, (T - 0.2, 0.02), (T + 0.35, -0.17), (T + 1.5, -0.17), (T + 1.95, -0.06)), roll=tr(t, (T + 0.2, 0.0), (T + 0.8, -0.07), (T + 1.5, -0.07), (T + 1.9, 0.0)))
        pf['twist'] = 0.16 * tr(t, (T - 0.1, 0.0), (T + 0.55, 1.0), (T + 1.5, 1.0), (T + 2.0, 0.3))
        pf['face'].update(gaze=(eg, tr(t, (T - 0.2, 0.05), (T + 0.2, 0.30), (T + 1.4, 0.30), (T + 1.8, 0.15))), blink=blinks(t, T - 0.20, T + 1.42),
                          smile=tr(t, (T + 0.55, -0.10), (T + 1.05, 0.62), (T + 2.1, 0.48)), smile_r=tr(t, (T + 0.50, -0.10), (T + 0.95, 0.70), (T + 2.1, 0.52)),
                          bin=tr(t, (T + 0.25, 0.75), (T + 0.95, 0.20)), bout=tr(t, (T + 0.3, -0.15), (T + 0.9, 0.25)), press=tr(t, (T + 0.1, 0.45), (T + 0.7, 0.0)))
        # he feels it, and turns
        b = tr(t, (T + 0.34, 0.03), (T + 0.84, -0.80), (T + 1.56, -0.80), (T + 2.0, -0.02))
        eg = tr(t, (T + 0.20, 0.12), (T + 0.33, -0.85), (T + 0.62, -0.85), (T + 0.92, -0.40), (T + 1.48, -0.40), (T + 1.62, 0.5), (T + 1.98, 0.12))
        pm['head'].update(yaw=b, pitch=tr(t, (T + 0.34, 0.03), (T + 0.86, 0.15), (T + 1.58, 0.15), (T + 2.05, -0.03)), roll=tr(t, (T + 0.4, 0.0), (T + 0.9, -0.05), (T + 1.6, -0.05), (T + 2.0, 0.0)))
        pm['twist'] = -0.15 * tr(t, (T + 0.40, 0.0), (T + 0.95, 1.0), (T + 1.6, 1.0), (T + 2.1, 0.3))
        pm['face'].update(gaze=(eg, tr(t, (T + 0.3, 0.08), (T + 0.7, -0.25), (T + 1.5, -0.25), (T + 1.9, 0.12))), blink=blinks(t, T + 0.40, T + 1.56),
                          smile=tr(t, (T + 0.80, -0.16), (T + 1.30, 0.40), (T + 2.1, 0.34)), smile_r=tr(t, (T + 0.75, -0.16), (T + 1.20, 0.30), (T + 2.1, 0.26)),
                          bin=tr(t, (T + 0.5, 0.80), (T + 1.15, 0.22)), bout=tr(t, (T + 0.5, -0.20), (T + 1.1, 0.12)), press=tr(t, (T + 0.5, 0.55), (T + 1.1, 0.05)))
        # the shoulders come down out of their worry, then the breath before the step
        for q, d in ((pm, 0.10), (pf, 0.0)):
            q['breath'] = br
            up = tr(t, (T + 0.5 + d, 0.55), (T + 1.2 + d, 0.0), (T + 1.5, 0.0), (T + 1.95, 0.45))
            q['shrug'] = (up, up)
            q['lean'] = tr(t, (T + 0.6, 0.055), (T + 1.3, 0.02), (T + 1.75, 0.02), (T + 2.3, 0.06))
        shift = tr(t, (T + 0.5, 0.0), (T + 1.1, 1.0))                                                    # they lean in, a little
        pm['pelvis'][0] += 0.018 * shift
        pf['pelvis'][0] -= 0.022 * shift
        pm['side'], pf['side'] = -0.022 * shift, 0.030 * shift
        v = (tr(t - 0.07 + 0.02, (T - 0.30, 0.0), (T + 0.32, 0.86), (T + 1.46, 0.86), (T + 1.86, 0.06)) - tr(t - 0.07 - 0.02, (T - 0.30, 0.0), (T + 0.32, 0.86), (T + 1.46, 0.86), (T + 1.86, 0.06))) / 0.04
        pf['hairsw'] = clamp(-0.030 * v, -0.10, 0.10)
        # hands
        for q in (pm, pf):
            for s in 'RL':
                q['arms'][s].update(curl=0.42, bend=0.26, out=0.07)
        sm, sf = self.m.solve(pm), self.f.solve(pf)
        u = tr(t, (T + 0.62, 0.0), (T + 1.16, 1.0))
        g = tr(t, (T + 1.10, 0.0), (T + 1.38, 1.0), (T + 1.60, 0.88))
        hold(self.m, self.f, pm, pf, sm, sf, u, g, drop=0.012 * tr(t, (T + 1.1, 0.0), (T + 1.3, 1.0), (T + 1.6, 0.0)))
        return pm, pf

    def frame(self, f, people=None):
        t = f / FPS
        u = (t - TB) / (TC - TB)
        self.start(((0.0, 1.40, lerp(-2.36, -2.24, u)), 1.05, 0.445, 0.0))
        E_ = self.era('2025', 'dawn', 0.22)
        self.sky(E_, sun=0.15, t=t)
        self.hills(E_)
        self.field(E_, [(-0.4, 1.2, 1.0, 2.6, (0.42, 0.28, 0.14))])
        for k_, x, z, h, sd in (('a', -7.0, 13.0, 6.4, 5), ('b', 5.6, 15.0, 6.2, 9), ('c', 1.0, 24.0, 6.4, 14)):
            self.tree(k_, x, z, h, sd, t, E_)
        self.ground(E_, walk=(7.2, 4.6), joints=False)
        for i, (x, pal) in enumerate(((-4.6, 'sage'), (3.4, 'blue'))):
            self.house('r%d' % i, x, 17.0, pal, lit=0.55, win=(0.7, 0.3), s=0.80, t=t, ppm=90)
        self.soften()
        self.couple(t)
        return self.done(f)

    def couple(self, t):
        pm, pf = self.poses(t)
        L = (1.10, 0.93, 0.74)
        kw = dict(key=(-0.55, -0.70), rim=0.9)
        # her far arm and body, his, and last the two hands
        draw_pair(self, self.m, self.f, pm, pf, L, kw)


def draw_pair(wd, M, F, pm, pf, L, kw):
    """Two people whose hands may be joined: the farther first, then the nearer; the joined hands and sleeves on top."""
    a = pm['pelvis'][2] <= pf['pelvis'][2]
    order = ((F, pf, 'R'), (M, pm, 'L')) if a else ((M, pm, 'L'), (F, pf, 'R'))
    late, SS = [], {}
    for P_, po, s in order:
        S = SS[P_] = P_.solve(po)
        joined = po['arms'][s].get('held')
        for name, z, items, box in P_.parts(wd, po, S, kw['key'], kw['rim'], (255, 226, 176), 0.6):
            if name == 'arm' + s and joined:
                late.append((float(S['wr' + s][2]), items, box, P_._sc))
            else:
                K.lay(wd, items, box, L if name != 'shadow' else 0.0, name != 'shadow', P_._sc)
    if late:
        if SS[M]['wrL'][2] <= SS[F]['wrR'][2]:
            K.clasp(wd, M, F, pm, pf, 'L', 'R', SS[M], SS[F], L)
        else:
            K.clasp(wd, F, M, pf, pm, 'R', 'L', SS[F], SS[M], L)
    for z, items, box, sc in sorted(late, key=lambda q: -q[0]):
        K.lay(wd, items, box, L, True, sc)


class Path(E.Last):
    """Shots A and C: the stones, the house, the sky of the approved ending, with the new couple."""

    def __init__(self, W, H):
        super().__init__(W, H)
        self.th_ = TC + 0.10
        self.M, self.F_ = K.Folk('man', 2.0), K.Folk('woman', 4.4)
        d = math.atan2(0.20, 1.0)
        self.hd = math.pi - d
        r = K.heading(self.hd)[:, 0]
        z0 = -1.02
        c = V(self.px(z0 - self.ZP), 0, z0)
        t0 = TC + 0.10
        self.wm = Stride(self.M, *(c + r * 0.325)[[0, 2]], self.hd, t0, step=0.485, T=0.62, first='R', stop=976.9)
        self.wf = Stride(self.F_, *(c - r * 0.300)[[0, 2]], self.hd, t0 + 0.05, step=0.485, T=0.62, first='L', stop=976.9)

    def watching(self, t):
        """Shot A: at the foot of the path, seen from behind; the house goes, and their heads go after it."""
        T = self.T
        n = self.years(t)
        pm, pf = self.M.rest(-1.98, -0.30, 150 * D2), self.F_.rest(-2.68, -0.12, 146 * D2)
        zz = n * self.PZ
        for q, po, k in ((self.M, pm, 0.0), (self.F_, pf, 0.10)):
            x, z = po['pelvis'][0], po['pelvis'][2]
            to = math.atan2(self.px(zz) - x, self.ZP + zz - z)                               # where the door is
            po['head']['yaw'] = po['h'] - (math.pi - to) + 0.04 * math.sin(t * 0.7 + k * 9)
            po['head']['pitch'] = tr(t, (T['into'] + k, 0.05), (T['end'] + k, -0.07), (T['end'] + 0.3 + k, -0.05), (T['end'] + 0.85, 0.10))
            po['breath'] = 0.5 + 0.5 * math.sin(t * 1.8 + q.seed)
            sg = tr(t, (T['end'] - 0.1 + k, 0.35), (T['end'] + 0.7 + k, -0.55))                    # the shoulders drop
            po['shrug'] = (sg, sg)
            po['lean'] = tr(t, (T['into'] + k, 0.03), (T['into'] + 0.7 + k, -0.02), (T['end'] + 0.1, 0.0), (T['end'] + 0.8, 0.06))
            w_ = 0.026 * math.sin(t * 0.55 + q.seed)
            r = K.heading(po['h'])[:, 0]
            po['pelvis'] = po['pelvis'] + r * w_ + V(0, -0.006 * abs(w_) / 0.026, 0)
            po['proll'], po['side'] = -1.2 * w_, 0.5 * w_
            for s in 'RL':
                po['arms'][s].update(curl=0.45, bend=0.24, out=0.08, swing=0.03 + 0.02 * math.sin(t * 0.9 + q.seed + (s == 'R')))
        a = tr(t, (T['end'] + 0.66, 0.0), (TB + 0.34, 0.80))                                      # she begins to turn to him; the cut finishes it
        pf['head']['yaw'] = lerp(pf['head']['yaw'], pf['h'] - 80 * D2, a)
        return pm, pf

    def walking(self, t):
        pm, pf = self.wm.pose(t), self.wf.pose(t)
        g = tr(t, (V2 + 0.15, 0.0), (V2 + 0.75, 1.0), (V2 + 1.75, 1.0), (V2 + 2.4, 0.0))                  # once more she looks at him; he answers
        k = tr(t, (V2 + 0.60, 0.0), (V2 + 1.15, 1.0), (V2 + 1.85, 1.0), (V2 + 2.5, 0.0))
        pf['head'].update(yaw=0.95 * g, pitch=pf['head']['pitch'] - 0.13 * g)
        pm['head'].update(yaw=-0.85 * k, pitch=pm['head']['pitch'] + 0.12 * k)
        rest = mj((t - 979.2) / 1.8)                                                            # they stand and look; her head comes towards his shoulder
        pf['head']['roll'] += 0.13 * rest
        pf['side'] += 0.035 * rest
        pm['head']['roll'] -= 0.06 * mj((t - 980.0) / 1.8)
        for q in (pm, pf):
            q['face']['smile'] = 0.5
        sm, sf = self.M.solve(pm), self.F_.solve(pf)
        ph = (t - self.wm.t0) / self.wm.T
        f = K.heading(self.hd)[:, 2]
        hold(self.M, self.F_, pm, pf, sm, sf, 1.0, 1.0, fwd=f * 0.045 * math.sin(math.pi * ph) * ss((t - TC - 0.4) / 0.8), drop=0.008 * math.cos(2 * math.pi * ph))
        return pm, pf

    def frame(self, f):
        t = f / FPS
        T, th, k = self.T, self.th, self.k
        A = t < TB
        n = self.years(t)
        t1 = self.th_
        if A:
            cam = self.path([(E.KH, (0.15, 3.05, -9.2), 0.92, 0.280), (T['into'], (0.15, 3.05, -9.0), 0.92, 0.278, 'lin'), (T['end'] + 0.2, (0.15, 3.25, -9.7), 0.92, 0.275), (TB + 1, (0.15, 3.25, -9.55), 0.92, 0.273, 'lin')], t)
        else:
            cam = self.path([(TC, (-0.42, 1.92, -8.55), 0.92, 0.525), (TC + 0.45, (-0.42, 1.92, -8.52), 0.92, 0.527, 'lin'), (TC + 4.6, (0.10, 2.05, -9.1), 0.92, 0.640), (END0 + 0.4, (0.16, 2.05, -8.9), 0.92, 0.640, 'lin'), (END1 + 0.1, (0.30, 2.05, -7.6), 0.92, 0.640, 'lin')], t)
        self.start(cam)
        dw = 0.0 if A else ss((t - t1 + 1.2) / 8.5)
        E_ = self.era('2025', 'dawn', 0.92 * dw)
        E_ = dict(E_, amb=tuple(v * (1 - 0.28 * ss((n - 5.4) / 4.1) * (1 if A else 1 - ss((t - t1 + 0.6) / 2.5))) for v in E_['amb']))
        self.sky(E_, sun=lerp(0.62, 0.60, dw), t=t)
        self.hills(E_)
        away = ss((n - 5.4) / 4.1)
        zz = n * self.PZ
        xd, zd = self.px(zz), self.ZP + zz
        back = 0.0 if A else 0.20 + 0.25 * ss((t - t1) / 1.5)
        lit = lerp(1.0, 0.42, away) + back
        s = 0.0 if A else self.wm.s(t)                                                         # how far they have come
        xw, zw = self.px(s - 0.5), -1.02 + s
        near = (-2.2, 1.2, 0.0) if A else (xw, 0.9, zw)
        self.field(E_, [(xd, 1.6, zd, 5.2, (0.95, 0.63, 0.33)), (xd - 0.3, 0.2, zd - 3.0, 3.4, (0.52, 0.35, 0.18)), near + (2.0, tuple(lit * v for v in (0.42, 0.29, 0.16)))])
        for k_, x, z, h, sd in (('a', -9.5, 9.0, 6.4, 5), ('b', -5.4, 16.5, 6.6, 9), ('c', 9.8, 12.0, 6.6, 14), ('d', 6.8, 21.0, 6.8, 7)):
            self.tree(k_, x, z, h, sd, t, E_)
        self.ground(E_, walk=(-0.75, -9.0), joints=True)
        i = int(math.ceil(n)) - 1
        while i >= 0:
            u = min(1.0, n - i)
            a, b = (i + 0.07) * self.PZ, (i + u - 0.05) * self.PZ
            if b > a + 0.05:
                q = self.quad3(a, b, self.HW)
                new = ss((i + 1 - 5.4) / 0.6)
                on = 0.55 * bump(t, T['nine'], T['nine'] + 2.2) * new
                step = 0.0 if A else ss((zw + 0.22 - (self.ZP + a)) / 0.45)                       # each one lights as they come onto it
                fade = 1 - 0.55 * ss((zw - (self.ZP + b)) / 1.4) if not A else 1.0
                p = poly(q)
                th.sheet(lambda c: (c.drawPath(p, th.paper((216, 208, 184), tile_px=260, seed=i + 1)), th.edge(c, p, a=0.7)), light=self.F,
                         gain=1.0 + on + 0.5 * step * fade, shadow=(0, 3 * k, 5 * k, 0.45), box=bounds(q, 12)) if False else self.stone(p, q, i, 1.0 + on + 0.5 * step * fade)
                if u > 0.42:
                    s_ = str(i + 1) if u > 0.9 else '\u00bd'
                    m = skia.Matrix()
                    m.setPolyToPoly([skia.Point(0, 170), skia.Point(164, 170), skia.Point(164, 0), skia.Point(0, 0)], [skia.Point(*v) for v in q])
                    n_, _ = th.text(s_, 82, 142, 112, font=STEN, wght=800)

                    def num(c):
                        c.concat(m)
                        c.drawPath(n_, skia.Paint(AntiAlias=True, Color=skia.Color(*(INK if new < 0.5 else RED))))
                    th.sheet(num, light=self.F, gain=1.0, box=bounds(q, 4))
                    if step > 0:
                        th.lamp(E.num2(n_, m, th), bounds(q, 20), GOLD, gain=0.8 * step * fade, soft=8.0, softgain=0.4)
            i -= 1
        self.house('last', xd, zd, 'cream', s=0.62, t=t, ppm=200)
        L = tuple(lerp(p, q, clamp(0.40 + 0.60 * lit)) for p, q in zip((0.50, 0.60, 0.66), (1.04, 0.92, 0.76)))
        pm, pf = self.watching(t) if A else self.walking(t)
        draw_pair(self, self.M, self.F_, pm, pf, L, dict(key=(0.55, -0.75), rim=0.35 + 0.5 * lit))
        if A:
            self.board(0.848, 0.235, 0.272, 0.330, [('%.1f' % n, 0.165, STEN, TEAL if n > 6 else GOLD, 1.25, 0.385), ('YEARS OF SAVING', 0.034, INTER, CREAM, 0.95, 0.84)],
                       d=t - T['n54'] + 0.75, on=t - T['n54'] + 0.35, a=1.0, up=0.45)
        im = self.done(f, dark=1.0)
        return im if A else self.type(im, t)

    def stone(self, p, q, i, gain):
        th, k = self.th, self.k
        th.sheet(lambda c: (c.drawPath(p, th.paper((216, 208, 184), tile_px=260, seed=i + 1)), th.edge(c, p, a=0.7)), light=self.F, gain=gain, shadow=(0, 3 * k, 5 * k, 0.45), box=bounds(q, 12))


class Scene:
    def __init__(self, W=1920, H=1080):
        self.WH, self.s = (W, H), {}

    def frame(self, f):
        K_ = Reverse if TB <= f / FPS < TC else Path
        if K_ not in self.s:
            self.s = {**self.s, K_: K_(*self.WH)}
        return self.s[K_].frame(f)


TAG = [(E.KH + 0.1, TB - 0.02, 'MODEL', 'The down-payment clock, 1970 and 2025  \u00b7  Census')]

if __name__ == '__main__':
    main(Scene, F0, F1, TAG)
