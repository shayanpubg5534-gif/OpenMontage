#!/usr/bin/env python3
"""The couple of the film (street/folk.py) as actors: the same running order the paper puppets take (world.Actor: walk,
look, hands, pose, draw), played by people with a skeleton in space.

    p = Actor('man', x, seed, yaw=0.62)      world.Actor hands 'man' and 'woman' over to Person, below
    p.walk(x1, t0, step, tstep)              arrives when the puppet would; every foot stays where it lands
    p.look(t, yaw=, pitch=, gx=, gy=, smile=, worry=, brow=, open=, slump=, T=)      as before; the eyes go first
    p.hands['near'] = fn(t, po) -> (x, y, u[, bend[, dict(z=, hand=, palm=, curl=, spread=)]]) or None

A yaw of 0 faces us, 1 looks along the street to the right, -1 to the left. near is the arm on our side.
Also here, for scenes that place the figures themselves: Stride (a walk along any heading), hold and draw_pair (joined
hands), seat (on a chair), grip (a thing held in the hand), tr and blinks (channels of movement).
"""
import math

import numpy as np
import skia

import folk as K
import cast                                                                              # noqa: F401  (the supporting cast's kinds)
import people as P
from folk import V, unit, heading
from people import ss, lerp, clamp, bump, blink_at

D2 = math.pi / 180
Q90 = math.pi / 2


# ---- movement --------------------------------------------------------------------------------------------------------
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


def mixp(a, b, u):
    """Between two poses."""
    if u <= 0:
        return a
    if u >= 1:
        return b
    if isinstance(a, dict):
        return {k: mixp(v, b[k], u) if k in b else v for k, v in a.items()}
    if isinstance(a, np.ndarray) and isinstance(b, np.ndarray):
        return a + (b - a) * u
    if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and all(isinstance(v, (int, float)) for v in a + b):
        return tuple(lerp(p, q, u) for p, q in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return lerp(a, b, u)
    return b if u > 0.5 else a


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


class Go(Stride):
    """Stride between two standing places on the street, given where each foot stands before and after: so no foot slides
    or turns while it carries. A walk that sets off the other way begins with two turning steps on the spot."""

    def __init__(self, folk, x0, x1, t0, t1, st0, st1, T=None):
        d = 1 if x1 >= x0 else -1
        D, Tt = abs(x1 - x0), max(0.8, t1 - t0)
        acc, dec = min(0.85, 0.42 * Tt), min(0.95, 0.46 * Tt)
        v = D / max(0.3, Tt - (acc + dec) / 2)
        step = clamp(0.28 + 0.27 * v, 0.24, 0.72)
        T = T or clamp(step / max(v, 0.05), 0.42, 0.72)                                      # T given: the steps fall on a beat that is already set
        h0 = 0.5 * (st0['R'][2] + st0['L'][2])
        turn = abs(d * Q90 - h0) > 1.45
        first = 'R' if (d * Q90 - h0) < 0 else 'L'                                           # the foot on the side it turns to
        super().__init__(folk, x0, 0.0, d * Q90, t0, step=v * T, T=T, first=first, acc=acc, stop=t0 + Tt - dec, dec=dec)
        self.d, self.x0, self.x1 = d, x0, x1
        a = folk.c['hip'] * 0.80
        side = {s: float(K.heading(d * Q90)[2, 0]) * (a if s == 'R' else -a) for s in 'RL'}
        self.fe = {'R': [], 'L': []}
        p = {s: ((st0[s][0] - x0) * d, st0[s][1], st0[s][2]) for s in 'RL'}
        other = 'L' if first == 'R' else 'R'
        if turn:
            for s, a0, a1, u in ((first, 1.16, 0.66, 0.55), (other, 0.62, 0.10, 0.85)):
                n = (lerp(p[s][0], 0.0, 0.7), lerp(p[s][1], side[s], u), lerp(p[s][2], d * Q90, u))
                self.fe[s].append((t0 - a0 * T, t0 - a1 * T, p[s], n, 0.45))
                p[s] = n
        self.t_go = t0 - (1.3 * T if turn else 0.34)
        for s in 'RL':
            for i, (lift, tl, a_, b) in enumerate(self.ev[s]):
                last = i == len(self.ev[s]) - 1
                n = ((st1[s][0] - x0) * d, st1[s][1], st1[s][2]) if last else (b, side[s], d * Q90 + (-0.07 if s == 'R' else 0.07))
                self.fe[s].append((lift, tl, p[s], n, 0.7 if i == 0 or last else 1.0))
                p[s] = n
        self.te = max(e[-1][1] for e in self.fe.values())
        self.land = sorted((q[1], s) for s in 'RL' for q in self.fe[s])

    def feet(self, t):
        ah, ball, heel = 0.082, (0.115, -0.066), (-0.060, -0.080)

        def pivot(p, a):
            c_, s_ = math.cos(a), math.sin(a)
            return p[0] - (p[0] * c_ - p[1] * s_), p[1] - (p[0] * s_ + p[1] * c_)
        out = {}
        for s in 'RL':
            E = self.fe[s]
            q0, y, g, toe, last, k0 = E[0][2], ah, 0.0, 0.0, None, 0.0
            for lift, tl, a, b, k in E:
                roll = 0.36 * self.T * k
                if t < lift:
                    q = (t - (lift - roll)) / roll
                    if q > 0:                                                               # the heel comes up over the ball
                        g = -0.62 * k * ss(q)
                        dx, dy = pivot(ball, g)
                        q0, y, toe = (a[0] + dx, a[1], a[2]), ah + dy, g
                    elif last is not None:                                                  # the sole comes down after the heel
                        g = 0.30 * k0 * (1 - ss((t - last) / 0.13))
                        dx, dy = pivot(heel, g)
                        q0, y = (a[0] + dx, a[1], a[2]), ah + dy
                    else:
                        q0 = a
                    break
                if t < tl:
                    u = (t - lift) / (tl - lift)
                    g0, g1 = -0.62 * k, 0.30 * k
                    d0, d1 = pivot(ball, g0), pivot(heel, g1)
                    e = 0.25 * u + 0.75 * ss(u)
                    y = ah + lerp(d0[1], d1[1], u ** 0.8) + 0.040 * (0.6 + 0.4 * k) * math.sin(math.pi * u) ** 1.3
                    q0 = (lerp(a[0] + d0[0], b[0] + d1[0], e), lerp(a[1], b[1], ss(u)), lerp(a[2], b[2], ss(u)))
                    g, toe = lerp(g0, g1, ss(u * 1.05)), g0 * max(0.0, 1 - u * 3)
                    break
                q0, y, g, toe, last, k0 = b, ah, 0.0, 0.0, tl, k
            else:
                g = 0.30 * k0 * (1 - ss((t - last) / 0.13))
                dx, dy = pivot(heel, g)
                q0, y = (q0[0] + dx, q0[1], q0[2]), ah + dy
            out[s] = dict(at=V(self.x0 + self.d * q0[0], y, q0[1]), h=q0[2], pitch=g, toe=toe)
        return out


class Back:
    """Two or three careful steps backwards: the toes find the ground first."""

    def __init__(self, folk, x0, x1, t0, t1, st0, st1):
        n = max(2, int(round(abs(x1 - x0) / 0.27)))
        n += n % 2 == 0 and abs(x1 - x0) > 0.6
        self.f, self.x0, self.x1, self.t0 = folk, x0, x1, t0
        T = (t1 - t0) / (n + 1)
        p = {s: st0[s] for s in 'RL'}
        self.fe = {'R': [], 'L': []}
        for i in range(n + 1):
            s = 'LR'[i % 2]
            u = min(1.0, (i + 1.0) / n)
            left = [j for j in range(i + 1, n + 1) if 'LR'[j % 2] == s]
            b = st1[s] if not left else (st0[s][0] + (x1 - x0) * u, st0[s][1], lerp(st0[s][2], st1[s][2], u))
            self.fe[s].append((t0 + i * T + 0.10 * T, t0 + i * T + 0.86 * T, p[s], b))
            p[s] = b
        self.T, self.n = T, n
        self.te = t1
        self.t_go = t0 - 0.25
        self.land = sorted((q[1], s) for s in 'RL' for q in self.fe[s])

    def feet(self, t):
        out = {}
        for s in 'RL':
            q0, y, g, toe = self.fe[s][0][2], 0.082, 0.0, 0.0
            for lift, tl, a, b in self.fe[s]:
                if t < lift:
                    break
                if t < tl:
                    u = (t - lift) / (tl - lift)
                    q0 = tuple(lerp(a[i], b[i], ss(u)) for i in range(3))
                    g = -0.30 * math.sin(math.pi * u ** 0.7) - 0.10 * u * (1 - u)
                    y = 0.082 + 0.030 * math.sin(math.pi * u) + 0.05 * max(0.0, -g)
                    toe = 0.0
                    break
                q0 = b
            out[s] = dict(at=V(q0[0], y, q0[1]), h=q0[2], pitch=g, toe=toe)
        return out


def stance(folk, x, h, open_=0.0):
    """Where the feet stand for a person at x with heading h: {R, L: (x, z, heading)}."""
    B, a = heading(h), folk.c['hip'] * 0.98
    lead = 'L' if h >= 0 else 'R'                                                            # the far foot a little ahead
    o = {}
    for s in 'RL':
        sg = 1 if s == 'R' else -1
        p = V(x, 0, 0) + B[:, 0] * sg * a + B[:, 2] * (0.045 if s == lead else -0.015)
        o[s] = (float(p[0]), float(p[2]), h - sg * (0.10 if s != lead else 0.17))
    return o


# ---- the actor --------------------------------------------------------------------------------------------------------
class _Rig:
    """What scenes ask a puppet for: k, and joints in the plane of the street."""

    def __init__(self, folk):
        self.f, self.k = folk, folk.c['H'] / 1.75

    def joints(self, po):
        S = self.f.solve(po)
        n = 'R' if po['h'] >= 0 else 'L'
        o = {}
        for k_, s in (('near', n), ('far', 'L' if n == 'R' else 'R')):
            for a, b in (('wrist', 'wr'), ('elbow', 'el'), ('sh', 'sh')):
                q = S[b + s]
                o['%s_%s' % (a, k_)] = (float(q[0]), float(q[1]))
        c = S['chin'] + S['Bhd'][:, 1] * self.f.c['hh'] * 0.5
        o['head_c'] = (float(c[0]), float(c[1]))
        return o


class Person:
    def __init__(self, kind, x, seed=1.0, yaw=0.55):
        self.f = K.Folk(kind, seed)
        self.p = _Rig(self.f)
        self.kind, self.x, self.x_, self.seed, self.yaw = kind, x, x, seed, yaw
        self.walks, self.looks, self.hands = [], [], {}
        self._fin = []

    # -- the running order
    def walk(self, x1, t0, step=0.36, tstep=0.48, first='near', yaw=None):
        old = P.Walk(P.Puppet(self.kind), self.x, x1, t0, step=step, tstep=tstep, first=first)       # arrives when the puppet did
        h = self.yaw * Q90
        a, b = stance(self.f, self.x, h), stance(self.f, x1, h)
        back = (yaw if yaw is not None else self.yaw) * (x1 - self.x) < 0 and yaw is not None
        if back:
            w_ = Back(self.f, self.x, x1, t0, old.t_end + 0.1, a, b)
        else:
            w_ = Go(self.f, self.x, x1, t0, old.t_end + 0.05, a, b)
        d = 1 if x1 >= self.x else -1
        w_.body = h if back else d * (0.86 if yaw is None else abs(yaw)) * Q90
        self.walks.append(w_)
        self.x = x1
        return old.t_end

    def look(self, t, **k):
        self.looks.append((t, k))
        return self

    def _state(self, t):
        cur = dict(yaw=self.yaw, pitch=0.0, gx=0.25, gy=0.0, smile=0.1, worry=0.0, brow=0.1, open=0.0, tilt=0.0, body=self.yaw, slump=0.0, lean=0.0, lid=0.06)
        for t0, k in self.looks:
            u = mj((t - t0) / (1.25 * k.get('T', 0.45)))
            if u <= 0:
                continue
            for q, v in k.items():
                if q != 'T':
                    cur[q] = lerp(cur.get(q, 0.0), v, u)
        return cur

    def stand(self, x, h, t):
        """At ease: the weight goes slowly from one leg to the other over feet that stay."""
        f = self.f
        po = f.rest(x, 0.0, h)
        for s, (fx, fz, fh) in stance(f, x, h).items():
            po['feet'][s].update(at=V(fx, 0.082, fz), h=fh)
        w_ = 0.021 * math.tanh(1.7 * math.sin(t * 0.58 + self.seed * 1.7))
        r = heading(h)[:, 0]
        po['pelvis'] = po['pelvis'] + r * w_ + V(0, -0.010 - 0.004 * abs(w_) / 0.021, 0)
        po['proll'], po['side'] = -1.35 * w_, 0.55 * w_
        po['lean'] = 0.02
        for i, s in enumerate('RL'):
            po['arms'][s].update(curl=0.42, bend=0.26 + 0.03 * i, out=0.09, swing=0.03 + 0.016 * math.sin(t * 0.83 + self.seed + i))
        return po

    def pose(self, t):
        f, S, S1 = self.f, self._state(t), self._state(t + 0.10)
        h0 = S['body'] * Q90
        po, x = self.stand(self.x_, h0, t), self.x_
        for i, wk in enumerate(self.walks):
            if t < wk.t_go:
                break
            po = self.stand(wk.x0, h0, t)
            end = self.stand(wk.x1, h0, t)
            back = isinstance(wk, Back)
            if t < wk.te + 0.45:
                q = self._back(wk, t, h0) if back else wk.pose(t)
                a, b = ss((t - wk.t_go) / (wk.t0 + 0.10 - wk.t_go)), ss((t - wk.te + 0.40) / 0.80)
                hb = wk.body
                if not back:                                                                # the body turns into the walk, and out of it
                    q['pelvis'] = q['pelvis'].copy()
                    q['h'] = hb
                hh = lerp(lerp(h0, hb, a), h0, b)
                po = mixp(mixp(po, q, ss((t - wk.t_go) / 0.32)), end, b)
                po['h'] = hh
                po['feet'] = wk.feet(t)
            else:
                po = end
        po = self.ease_knees(po)
        return self.act(po, S, S1, t)

    def ease_knees(self, po):
        """A leg that goes dead straight snaps at the knee: the hips give a little before it does."""
        f, c = self.f, self.f.c
        full = c['thigh'] + c['shin']
        B = heading(po['h']) @ K.yaw(po['pyaw']) @ K.pitch(po['ppitch']) @ K.roll(po['proll'])
        need = []
        for s, sg in (('R', 1), ('L', -1)):
            hip = po['pelvis'] + B[:, 0] * sg * c['hip']
            d = hip - po['feet'][s]['at']
            r = 0.982 * full
            flat = math.hypot(d[0], d[2])
            top = math.sqrt(max(1e-6, r * r - min(flat, 0.95 * r) ** 2))                    # as high as the hip may be over this foot
            need.append(d[1] - top)
        w_, q = 0.012, max(need)
        q = q + w_ * math.log(sum(math.exp((n - q) / w_) for n in need) + math.exp(-q / w_)) if q > -0.2 else 0.0
        return dict(po, pelvis=po['pelvis'] - V(0, max(0.0, q), 0))

    def _back(self, wk, t, h):
        """Hips between the feet, a little behind the heels that carry them."""
        F = wk.feet(t)
        f = self.f
        po = f.rest(0.0, 0.0, h)
        # the hips go evenly from the first place to the last
        u = clamp((t - wk.t0 + 0.05) / (wk.te - wk.t0))
        x = lerp(wk.x0, wk.x1, 0.35 * u + 0.65 * ss(u))
        k = (t - wk.t0) / wk.T
        sw = 0.026 * math.sin(math.pi * k) * (1 if int(math.floor(k)) % 2 == 0 else -1) if 0 < k < wk.n + 1 else 0.0
        po['pelvis'] = V(x, f.hip_y - 0.022, 0) + heading(h)[:, 0] * abs(sw) * (1 if int(math.floor(k)) % 2 == 0 else -1)
        po['proll'], po['side'] = -1.4 * sw, 0.5 * sw
        po['lean'] = 0.015
        for i, s in enumerate('RL'):
            po['arms'][s].update(curl=0.45, bend=0.36, out=0.12, swing=0.04 + 0.05 * math.sin(math.pi * k + i * math.pi))
        po['feet'] = F
        return po

    def act(self, po, S, S1, t):
        """Head, eyes, face, shoulders and hands, on top of a body."""
        sd = self.seed
        life = 0.018 * math.sin(t * 0.71 + sd * 2.1) + 0.010 * math.sin(t * 1.63 + sd)
        H = S['yaw'] * Q90 + life
        dl = clamp(po['h'] + po.get('pyaw', 0.0) * 0 - H, -1.55, 1.55)
        po['twist'] = po['twist'] + 0.24 * dl
        po['head'] = dict(po['head'])
        po['head']['yaw'] = dl - 0.24 * dl - po['pyaw'] - (po['twist'] - 0.24 * dl)
        po['head']['pitch'] = -0.62 * S['pitch'] + 0.012 * math.sin(t * 0.93 + sd * 1.3)
        po['head']['roll'] = -0.7 * S['tilt'] * (1 if po['h'] >= 0 else -1) + po['head'].get('roll', 0.0) * 0.5 + 0.012 * math.sin(t * 0.47 + sd)
        # the eyes go where the head is going, a moment earlier
        ex = -((S1['yaw'] - S['yaw']) * 2.4 + 0.55 * S1['gx'])
        ey = 0.62 * S1['gy'] + 1.1 * (S1['pitch'] - S['pitch'])
        turning = abs(S1['yaw'] - S['yaw']) > 0.03
        po['face'] = face(S, clamp(ex, -1, 1), clamp(ey, -1, 1), max(blink_at(t, sd * 2.3, 3.6), self._turn_blink(t) if turning else 0.0))
        b = 0.5 + 0.5 * math.sin(t * 1.75 + sd)
        po['breath'] = b
        w_, sl = S['worry'], S['slump']
        up = 0.30 * w_ - 1.0 * sl + 0.10 * b + 0.35 * max(0.0, S['brow'] - 0.4) * (S['open'] > 0.05)
        po['shrug'] = (up, up * 0.9)
        po['lean'] = po['lean'] + S['lean'] + 0.10 * sl + self.f.c.get('stoop', 0.0)
        for side, fn in self.hands.items():
            r = fn(t, dict(pelvis=(float(po['pelvis'][0]), float(po['pelvis'][1])), h=po['h'], yaw=po['h'] / Q90))
            if r is not None and r[2] > 0:
                self.reach(po, side, *r)
        return po

    def _turn_blink(self, t):
        for t0, k in self.looks:                                                              # a blink as the head sets off on a wide turn
            if 0 <= t - t0 < 0.30 and 'yaw' in k:
                return blinks(t, t0 + 0.02)
        return 0.0

    def side(self, po, near='near'):
        n = 'R' if po['h'] >= 0 else 'L'
        return n if near == 'near' else ('L' if n == 'R' else 'R')

    def reach(self, po, side, x, y, u, bend=None, o=None):
        o = o or {}
        s = side if side in 'RL' else self.side(po, side)
        A = po['arms'][s] = dict(po['arms'][s])
        J = self.f.solve(dict(po, arms={**po['arms'], s: dict(A, target=None)}))
        z = o.get('z', -0.17 if side == 'near' else 0.17)
        A['target'] = J['wr' + s] * (1 - u) + V(x, y, z) * u
        e0 = unit(J['el' + s] - 0.5 * (J['sh' + s] + J['wr' + s]) + V(0, -1e-3, 0))
        bx, by = bend if bend is not None else (-0.5, -1.0)
        A['pole'] = e0 * (1 - u) + unit(V(bx, by, o.get('bz', -0.35 if side == 'near' else 0.35))) * u
        if 'hand' in o:
            A['hand'] = (unit(V(*o['hand'])), u)
        if 'palm' in o:
            A['palm'] = (unit(V(*o['palm'])), u)
        A['curl'], A['spread'] = lerp(A['curl'], o.get('curl', 0.30), u), lerp(A['spread'], o.get('spread', 0.15), u)
        if 'layer' in o:
            A['layer'] = o['layer']
        return A

    # -- on the stage
    def place(self, po, z):
        """The pose, z metres further from the camera."""
        d = V(0, 0, z)
        po = dict(po, pelvis=po['pelvis'] + d, feet={s: dict(F, at=F['at'] + d) for s, F in po['feet'].items()},
                  arms={s: dict(A, target=None if A['target'] is None else A['target'] + d) for s, A in po['arms'].items()})
        return po

    def draw(self, wd, t, z=0.0, light=(0.80, 0.76, 0.70), rim=0.7, side=1, held=None, layers=None, contact=0.6, po=None):
        po = po or self.pose(t)
        q = self.place(po, z)
        draw_one(wd, self.f, q, light, dict(key=(0.55 * side, -0.75), rim=0.85 * rim), contact, held)
        return po


def seat(folk, x, h, seat_y, floor, t, lean=0.05, seed=0.0, out=0.0):
    """Sitting at a table: hips on the chair, thighs level, feet flat on the floor in front of it."""
    f = folk
    B = heading(h)
    po = f.rest(x, 0.0, h)
    b = 0.5 + 0.5 * math.sin(t * 1.75 + seed)
    po.update(sit=True, ground=floor, lean=lean, breath=b)
    po['pelvis'] = V(x, seat_y + 0.100, 0.0) + B[:, 2] * 0.02
    kn = min(0.96, 0.93 + out)
    for s in 'RL':
        sg = 1 if s == 'R' else -1
        a = po['pelvis'] + B[:, 0] * sg * (f.c['hip'] * 1.25) + B[:, 2] * (f.c['thigh'] * kn + (0.05 if sg > 0 else -0.03))
        po['feet'][s].update(at=V(a[0], floor + 0.082, a[2]), h=h - sg * 0.10, pitch=0.0, toe=0.0)
        po['arms'][s].update(swing=0.42, bend=0.95, out=0.10, curl=0.40)
    return po


def envelope(wd, F, S, po, s, w=0.185, h=0.107, turn=0.0, L=1.0):
    """A manila pay envelope held by its edge, in the plane of the palm, however the hand turns."""
    wr, d, n, tb = F.hand_frame(S, po, s)
    c, q = math.cos(turn), math.sin(turn)
    u, v = d * c + tb * q, tb * c - d * q                                                    # along it, and up it
    o = wr + d * 0.092 * F.k + n * 0.004 + u * (w / 2 - 0.022)
    cor = np.array([o + u * a * w / 2 + v * b * h / 2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    card_items(wd, F.pr(cor), w, h, L, F._sc)


def card_items(wd, dst, w, h, L, sc):
    """The envelope's drawing laid into four corners on the picture (lower left, lower right, upper right, upper left)."""
    th = wd.th
    src = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    M = skia.Matrix()
    if not M.setPolyToPoly([skia.Point(*q) for q in src], [skia.Point(float(x), float(y)) for x, y in dst]):
        return
    items = P.envelope_parts((0.0, 0.0), 0.0, 1.0, 1, w=w, h=h)

    def dr(cv):
        for it in items:
            if it[0] == 'brad':
                q = M.mapXY(it[1][0], it[1][1])
                P.brad(cv, th, (q.x(), q.y()), it[2] * sc)
            elif it[0] == 'ink':
                p = skia.Paint(AntiAlias=True)
                rgb = it[2]
                p.setColor4f(skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, it[3]))
                cv.drawPath(P.tpath(it[1], M), p)
            else:
                q = P.tpath(it[0], M)
                cv.drawPath(q, th.paper(tuple(int(i) for i in it[1])))
                th.edge(cv, q, a=it[2])
    k = th.k
    th.sheet(dr, shadow=(1.5 * k, 3.0 * k, 3.5 * k, 0.40), light=L, box=P.bounds([tuple(q) for q in dst], 14))


def hammer(wd, F, S, po, s, tip=0.0, L=1.0):
    """A claw hammer in the fist: the handle through it, the head on the thumb's side. tip leans the head from there
    towards the fingers (radians), so it hangs from an arm that is down."""
    th = wd.th
    wr, d, n, tb = F.hand_frame(S, po, s)
    c, q = math.cos(tip), math.sin(tip)
    u, v = tb * c + d * q, d * c - tb * q                                                    # up the handle, and out of its face
    o = wr + d * 0.080 * F.k + n * 0.016
    A, B = o - u * 0.095, o + u * 0.270
    pt = lambda x: F.pr(np.array([x]))[0]

    def slab(a, b, w, up):
        g = up * w / 2
        return [tuple(pt(x)) for x in (a - g, b - g, b + g, a + g)]
    hand = slab(A, B, 0.036, v)
    head = slab(B - v * 0.030, B + v * 0.078, 0.052, u)
    claw = [tuple(pt(x)) for x in (B - v * 0.026 - u * 0.020, B - v * 0.026 + u * 0.022, B - v * 0.070 + u * 0.012, B - v * 0.108 - u * 0.022, B - v * 0.064 - u * 0.012)]

    def dr(cv):
        for pts, rgb in ((hand, (188, 134, 78)), (claw, (132, 138, 146)), (head, (150, 156, 164))):
            g = K.ppath(np.array(pts))
            cv.drawPath(g, th.paper(rgb, tile_px=120))
            th.edge(cv, g, a=0.55)
    k = th.k
    th.sheet(dr, shadow=(1.5 * k, 2.6 * k, 3.0 * k, 0.38), light=L, box=P.bounds(hand + head + claw, 10))


def lift(po, y):
    """Stand a pose on something y metres up."""
    d = V(0, y, 0)
    return dict(po, pelvis=po['pelvis'] + d, ground=po.get('ground', 0.0) + y, feet={s: dict(F, at=F['at'] + d) for s, F in po['feet'].items()},
                arms={s: dict(A, target=None if A['target'] is None else A['target'] + d) for s, A in po['arms'].items()})


def face(S, ex, ey, blink):
    """The old faces' few words (smile, worry, brow, open) for a face that has more."""
    sm, w_, b, o = clamp(S['smile'], -1, 1), clamp(S['worry']), clamp(S['brow']), clamp(S['open'])
    f = K.face0()
    s = 0.74 * sm if sm > 0 else 0.40 * sm
    f.update(gaze=(ex, ey), blink=blink, smile=s, smile_r=s * 1.14 if s > 0 else s * 0.9, open=0.46 * o, bin=clamp(0.80 * w_ + 0.30 * b, 0, 1), bout=clamp(0.62 * b - 0.22 * w_, -0.3, 0.7),
             press=0.50 * w_ * clamp(1 - 3 * o) * clamp(0.6 - 2 * sm), lid=max(0.0, S['lid'] - 0.06) + 0.04 * w_ - 0.10 * b * clamp(2 * o + 0.4))
    return f


# ---- drawing -----------------------------------------------------------------------------------------------------------
class Stage:
    """What draw_one needs of a scene, for scenes that are not built on world.World."""

    def __init__(self, th):
        self.th, self.k, self.F = th, th.k, None


def draw_one(wd, F, po, L, kw, contact=0.6, held=None, only=None, S=None):
    """One person. held: {side: fn(wd, F, S, po, s)} draws a thing between the fingers and the thumb of that hand.
    only: 'body' (all but the arms) or 'arms', for scenes with a table between the two."""
    S = S or F.solve(po)
    held = {(k if k in 'RL' else ('R' if (po['h'] >= 0) == (k == 'near') else 'L')): v for k, v in (held or {}).items() if v}
    if held:
        po = dict(po, arms={s: dict(A, held=True) if s in held else A for s, A in po['arms'].items()})
    for name, z, items, box in F.parts(wd, po, S, kw['key'], kw['rim'], (255, 226, 176), contact):
        arm = name[:3] == 'arm'
        if only:                                                                             # the arm on our side lies over the table
            near = arm and (name[3:] == 'R') == (po['h'] >= 0)
            if (only == 'arms') != near:
                continue
        s = name[3:] if arm else None
        if s in held:
            grip(wd, F, po, S, s, held[s], L)
        K.lay(wd, items, box, L if name != 'shadow' else 0.0, name != 'shadow', F._sc)
    return S


def grip(wd, F, po, S, s, fn, L):
    """The fingers behind it, the thing, the thumb in front of it."""
    h = F._hand(S, po, s, 'apart')
    A = [i for q in h['fingers'] for i in q] + h['palm']
    for part in (A, None, h['thumb']):
        if part is None:
            fn(wd, F, S, po, s)
            continue
        b = [i[1].getBounds() for i in part]
        box = skia.Rect.MakeLTRB(min(q.left() for q in b) - 8, min(q.top() for q in b) - 8, max(q.right() for q in b) + 8, max(q.bottom() for q in b) + 8)
        K.lay(wd, part, box, L, True, F._sc, 0.5)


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
