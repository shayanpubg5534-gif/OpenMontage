"""Jointed paper puppets in profile, in the manner of a silhouette film. All figures face right (+x); metres, y up.

A figure is a set of card pieces pinned at the joints. Legs are placed by where the feet stand (two-bone IK), so a
planted foot stays planted while the body travels over it. Clothes of coloured tissue are laid over the card and
multiply with it, so the legs show through a skirt as they do in a shadow play."""
import math

import skia

import world as w
from lightbox import clamp, eout, lerp, ramp, ss

R = math.radians


def rot(x, y, a):
    c, s = math.cos(a), math.sin(a)
    return x * c - y * s, x * s + y * c


def limb(p0, p1, prof):
    """A tapered card piece along the bone p0 -> p1. prof: (position along the bone, half-width on the left of the
    direction of travel, half-width on the right)."""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy) or 1e-6
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    left = [(p0[0] + ux * s * L + nx * a, p0[1] + uy * s * L + ny * a) for s, a, b in prof]
    right = [(p0[0] + ux * s * L - nx * b, p0[1] + uy * s * L - ny * b) for s, a, b in prof]
    return w.smooth(left + right[::-1], close=True, k=0.5)


def ik(hip, ankle, l1, l2, fwd=1):
    dx, dy = ankle[0] - hip[0], ankle[1] - hip[1]
    d = clamp(math.hypot(dx, dy), abs(l1 - l2) + 1e-4, l1 + l2 - 1e-4)
    a = math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1))
    b = math.atan2(dy, dx) + a * fwd
    knee = (hip[0] + l1 * math.cos(b), hip[1] + l1 * math.sin(b))
    k = d / math.hypot(dx, dy) if math.hypot(dx, dy) > 1e-6 else 1
    return knee, (hip[0] + dx * k, hip[1] + dy * k)


# the profile of a head, in head heights: x forward from the ear, y up from the chin
FACE = [(-0.30, 0.20), (-0.44, 0.45), (-0.41, 0.74), (-0.17, 0.96), (0.14, 0.965), (0.35, 0.81), (0.415, 0.63), (0.395, 0.565), (0.455, 0.47),
        (0.545, 0.365), (0.445, 0.315), (0.465, 0.255), (0.425, 0.215), (0.452, 0.172), (0.405, 0.115), (0.415, 0.035), (0.30, -0.02), (0.03, 0.06), (-0.06, 0.0)]
PIVOT = (-0.10, 0.14)

HAIR = {
    # 1981: his hair is full over the ears and collar
    'full': [[(-0.33, 0.14), (-0.50, 0.40), (-0.49, 0.78), (-0.22, 1.03), (0.16, 1.035), (0.40, 0.88), (0.42, 0.70), (0.26, 0.76), (0.10, 0.66), (0.02, 0.40), (-0.12, 0.22)]],
    # 1981: hers is set and turned under at the shoulder
    'set': [[(-0.20, -0.20), (-0.50, -0.14), (-0.60, 0.25), (-0.56, 0.72), (-0.26, 1.05), (0.16, 1.05), (0.42, 0.88), (0.44, 0.66), (0.30, 0.78), (0.08, 0.72), (-0.02, 0.36), (-0.06, 0.02)]],
    # 2025: his is cropped close; a short beard squares the jaw
    'crop': [[(-0.31, 0.24), (-0.455, 0.46), (-0.425, 0.76), (-0.18, 0.985), (0.15, 0.99), (0.365, 0.83), (0.38, 0.72), (0.20, 0.74), (0.0, 0.62), (-0.12, 0.34)],
             [(0.02, 0.30), (0.30, 0.20), (0.44, 0.19), (0.46, 0.03), (0.32, -0.07), (0.06, 0.0)]],
    # 2025: hers is tied up in a knot at the crown
    'knot': [[(-0.31, 0.22), (-0.46, 0.45), (-0.43, 0.76), (-0.20, 0.99), (0.15, 0.99), (0.37, 0.83), (0.39, 0.70), (0.22, 0.76), (0.02, 0.64), (-0.10, 0.34)],
             [(-0.50, 0.70), (-0.66, 0.86), (-0.64, 1.08), (-0.44, 1.16), (-0.28, 1.06), (-0.30, 0.86)]],
    'cap': [[(-0.31, 0.24), (-0.455, 0.46), (-0.44, 0.78), (-0.20, 1.02), (0.18, 1.02), (0.40, 0.86), (0.72, 0.80), (0.72, 0.75), (0.38, 0.72), (0.0, 0.66), (-0.12, 0.34)]],
    'bob': [[(-0.22, 0.02), (-0.50, 0.08), (-0.56, 0.45), (-0.50, 0.80), (-0.22, 1.04), (0.16, 1.04), (0.41, 0.87), (0.43, 0.62), (0.28, 0.76), (0.06, 0.70), (-0.02, 0.30)]],
}


class Figure:
    def __init__(self, height=1.75, hair='full', skirt=None, coat=None, bag=None, pack=False, hood=False, heel=0.0, flare=0.0, slim=0.0, build=1.0, stride=1.30, phase=0.0, fem=False):
        s = height / 1.75
        self.fem = fem
        self.s, self.hair, self.skirt, self.coat, self.bag, self.pack, self.hood, self.heel, self.flare, self.slim, self.b = s, hair, skirt, coat, bag, pack, hood, heel, flare, slim, build
        self.l1, self.l2, self.ankle = 0.445 * s, 0.415 * s, 0.078 * s + heel
        self.spine, self.neck, self.head_h = 0.50 * s, 0.085 * s, 0.232 * s
        self.ua, self.fa, self.hand = 0.285 * s, 0.255 * s, 0.085 * s
        self.hip_h = self.ankle + (self.l1 + self.l2) * 0.976
        self.stride, self.phase0 = stride * s, phase

    # ---- poses --------------------------------------------------------------------------------------------------
    def stand(self, x, gap=0.10):
        return {'x': x, 'y': self.ankle + (self.l1 + self.l2) * 0.993, 'lean': R(1.0), 'head': 0.0, 'na': (R(-3), R(9)), 'fa': (R(5), R(11)),
                'nf': (x - 0.035 * self.s, self.ankle, 0.0), 'ff': (x - 0.035 * self.s + gap * self.s, self.ankle, 0.0)}

    def _foot(self, p, x):
        """Ankle of a leg at cycle position p (0 = heel strike), relative to a pelvis at x. Returns (x, y, angle)."""
        S, st, ah = self.stride, 0.60, self.ankle
        ball, heel = (0.125 * self.s, -ah), (-0.055 * self.s, -ah)

        def stance(u):
            fx = x + S * st * (0.5 - u)
            if u < 0.14:
                a = R(17) * (1 - u / 0.14)
                hx, hy = fx + heel[0], ah + heel[1]
                ox, oy = rot(heel[0], heel[1], a)
                return hx - ox, hy - oy, a
            if u > 0.56:
                a = -R(52) * ((u - 0.56) / 0.44) ** 1.4
                bx, by = fx + ball[0], ah + ball[1]
                ox, oy = rot(ball[0], ball[1], a)
                return bx - ox, by - oy, a
            return fx, ah, 0.0

        if p < st:
            return stance(p / st)
        u = (p - st) / (1 - st)
        a0, a1 = stance(1.0), stance(0.0)
        # both ends are measured from the pelvis, which has moved on by the time the foot comes down
        k = ss(u) * 0.75 + u * 0.25
        fx = lerp(a0[0], a1[0], k)
        fy = lerp(a0[1], a1[1], k) + 0.065 * self.s * math.sin(math.pi * u) ** 1.3
        return fx, fy, lerp(a0[2], a1[2], ss(u) ** 0.8) - R(10) * math.sin(math.pi * u)

    def walk(self, x, dist, vigor=1.0):
        """Pose after walking `dist` metres, pelvis now at x."""
        S, st = self.stride, 0.60
        ph = (self.phase0 + dist / S) % 1.0
        pn, pf = ph, (ph + 0.5) % 1.0
        nf, ff = self._foot(pn, x), self._foot(pf, x)
        y = self.hip_h - 0.012 * self.s + 0.020 * self.s * math.cos(4 * math.pi * (ph - st / 2))
        L = (self.l1 + self.l2) * 0.992
        for f, p in ((nf, pn), (ff, pf)):
            if p < st:                                  # never stretch a standing leg past its length
                y = min(y, f[1] + math.sqrt(max(L * L - (f[0] - x) ** 2, 0.01)))
        A = R(21) * vigor
        an, af = -A * math.cos(2 * math.pi * pn), -A * math.cos(2 * math.pi * pf)
        return {'x': x, 'y': y, 'lean': R(4.0) * vigor + R(1.2) * math.sin(4 * math.pi * ph), 'head': R(-1.5) * vigor,
                'na': (an, R(10) + R(30) * max(0.0, an / A if A else 0)), 'fa': (af, R(10) + R(30) * max(0.0, af / A if A else 0)), 'nf': nf, 'ff': ff}

    # ---- drawing ------------------------------------------------------------------------------------------------
    def draw(self, c, st, P, vis=1.0, lag=0.0):
        """Draw the figure in pose P. vis < 1 thins the card (a figure half-seen in a time-lapse)."""
        if vis <= 0.01:
            return
        s, b = self.s, self.b
        ink = st.paper(*[lerp(1.0, v, vis) for v in w.INK])
        edge = w.paperline(st, tuple(lerp(1.0, v, vis) for v in (0.075, 0.048, 0.046)), 0.012 * s)
        hip = (P['x'], P['y'])
        up = rot(0, 1, -P['lean'])                         # the spine; leaning forward turns it clockwise
        fw = (up[1], -up[0])

        def T(u, v):                                       # torso frame: u forward, v up the spine
            return hip[0] + fw[0] * u * s + up[0] * v * s, hip[1] + fw[1] * u * s + up[1] * v * s

        sh = T(0.0, 0.455)
        nb = T(0.012, 0.50)
        ha = P['head'] - P['lean'] * 0.5
        hx, hy = rot(0, self.neck, -P['lean'] * 0.6 + ha * 0.35)
        hp = (nb[0] + hx, nb[1] + hy)                      # head pivot
        hh = self.head_h

        def Hd(pt):
            x, y = rot((pt[0] - PIVOT[0]) * hh, (pt[1] - PIVOT[1]) * hh, ha)
            return hp[0] + x, hp[1] + y

        def arm(pose, style=None):
            a, e = pose[0], pose[1]
            ex, ey = rot(0, -self.ua, a - P['lean'] * 0.4)
            el = (sh[0] + ex, sh[1] + ey)
            hx_, hy_ = rot(0, -self.fa, a + e - P['lean'] * 0.4)
            wr = (el[0] + hx_, el[1] + hy_)
            hd = (wr[0] + hx_ / self.fa * self.hand * 0.55, wr[1] + hy_ / self.fa * self.hand * 0.55)
            p = skia.Path()
            p.addPath(limb(sh, el, [(-0.08, 0.052 * s * b, 0.052 * s * b), (0.5, 0.046 * s * b, 0.050 * s * b), (1.05, 0.040 * s, 0.040 * s)]))
            p.addPath(limb(el, wr, [(-0.06, 0.040 * s, 0.040 * s), (0.4, 0.038 * s, 0.040 * s), (1.0, 0.027 * s, 0.027 * s)]))
            hang = math.degrees(math.atan2(hy_, hx_))
            m = skia.Matrix(); m.setRotate(hang); m.postTranslate(hd[0], hd[1])
            hand = skia.Path(); hand.addOval(w.rect(-self.hand * 0.56, -0.030 * s, self.hand * 0.56, 0.030 * s))
            if len(pose) > 2 and pose[2] == 'point':
                hand.addRect(w.rect(0, -0.012 * s, self.hand * 1.25, 0.010 * s))
            p.addPath(hand, m)
            return p, wr, hd

        def leg(foot):
            knee, an = ik(hip, (foot[0], foot[1]), self.l1, self.l2)
            sl, fl = self.slim, self.flare
            p = skia.Path()
            p.addPath(limb(hip, knee, [(-0.10, 0.092 * s * b, 0.098 * s * b), (0.45, 0.076 * s * b * (1 - 0.15 * sl), 0.082 * s * b * (1 - 0.15 * sl)), (1.04, 0.060 * s * (1 - 0.2 * sl), 0.062 * s * (1 - 0.2 * sl))]))
            p.addPath(limb(knee, an, [(-0.06, 0.060 * s * (1 - 0.2 * sl), 0.062 * s * (1 - 0.2 * sl)), (0.35, 0.056 * s * (1 - 0.25 * sl), 0.064 * s * (1 - 0.25 * sl)),
                                       (1.0, (0.046 + 0.022 * fl) * s * (1 - 0.3 * sl), (0.048 + 0.026 * fl) * s * (1 - 0.3 * sl))]))
            a = foot[2]
            hl = self.heel
            if hl > 0:      # a court shoe: pointed toe, a block of heel under the ankle
                pts = [(-0.062, 0.02), (-0.060, -self.ankle), (-0.030, -self.ankle), (-0.020, -self.ankle + hl * 0.85), (0.06, -self.ankle + hl * 0.3), (0.105, -self.ankle),
                       (0.185, -self.ankle), (0.20, -self.ankle + 0.018), (0.12, -0.035), (0.05, 0.02)]
            else:
                pts = [(-0.066, 0.03), (-0.072, -self.ankle + 0.015), (-0.066, -self.ankle), (0.16, -self.ankle), (0.196, -self.ankle + 0.012), (0.198, -self.ankle + 0.05), (0.13, -0.022), (0.055, 0.035)]
            sp = [(an[0] + rot(px * s, py if hl > 0 else py, a)[0], an[1] + rot(px * s, py, a)[1]) for px, py in pts]
            p.addPath(w.poly(sp))
            return p, knee, an

        far_arm, _, _ = arm(P['fa'])
        far_leg, fk, fa_ = leg(P['ff'])
        near_leg, nk, na_ = leg(P['nf'])
        near_arm, n_wr, n_hd = arm(P['na'])
        c.drawPath(far_arm, ink)
        c.drawPath(far_leg, ink)
        # pack and hood ride on the back
        if self.pack:
            c.drawPath(w.smooth([T(-0.10, 0.44), T(-0.245, 0.40), T(-0.27, 0.16), T(-0.20, 0.035), T(-0.09, 0.05)], k=0.6), ink)
        if self.fem:
            torso = w.smooth([T(-0.112 * b, -0.06), T(-0.108 * b, 0.13), T(-0.098 * b, 0.24), T(-0.118 * b, 0.38), T(-0.082, 0.495), T(0.0, 0.535), T(0.066, 0.49),
                              T(0.128 * b, 0.375), T(0.118 * b, 0.30), T(0.088 * b, 0.21), T(0.106 * b, 0.03), T(0.035, -0.10), T(-0.06, -0.10)], k=0.55)
        else:
            torso = w.smooth([T(-0.105 * b, -0.06), T(-0.116 * b, 0.14), T(-0.132 * b, 0.37), T(-0.088, 0.495), T(0.0, 0.535), T(0.07, 0.49),
                              T(0.126 * b, 0.38), T(0.112 * b, 0.20), T(0.104 * b, 0.02), T(0.035, -0.10), T(-0.06, -0.10)], k=0.55)
        c.drawPath(torso, ink)
        if self.hood:
            c.drawPath(w.smooth([T(-0.07, 0.50), T(-0.165, 0.535), T(-0.175, 0.43), T(-0.11, 0.37)], k=0.7), ink)
        # neck and head
        c.drawPath(limb(nb, hp, [(-0.3, 0.050 * s, 0.050 * s), (1.2, 0.047 * s, 0.050 * s)]), ink)
        c.drawPath(w.smooth([Hd(p) for p in FACE], k=0.5), ink)
        for piece in HAIR[self.hair]:
            c.drawPath(w.smooth([Hd(p) for p in piece], k=0.5), ink)
        c.drawPath(near_leg, edge)
        c.drawPath(near_leg, ink)
        # tissue clothes: they multiply with the card beneath
        if self.skirt:
            hem_y = hip[1] - 0.50 * s
            kf = max(nk[0], fk[0], hip[0] + 0.10 * s) + 0.085 * s
            kb = min(nk[0], fk[0], hip[0] - 0.10 * s) - 0.075 * s - lag * 0.05
            sk = w.smooth([T(-0.108 * b, 0.10), T(0.106 * b, 0.10), (lerp(hip[0] + 0.12 * s, kf, 0.6), hip[1] - 0.22 * s), (kf + 0.02 * s, hem_y),
                           ((kf + kb) / 2, hem_y - 0.018 * s), (kb - 0.02 * s, hem_y + 0.01 * s), (lerp(hip[0] - 0.12 * s, kb, 0.6), hip[1] - 0.22 * s)], k=0.5)
            tp = st.paper(*[lerp(1.0, v, vis) for v in self.skirt], tile=0.5)
            tp2 = skia.Paint(tp); tp2.setBlendMode(skia.BlendMode.kMultiply)
            c.drawPath(sk, tp2)
        if self.coat:
            hem = hip[1] - 0.40 * s
            back = hip[0] - 0.15 * s - lag * 0.10
            ct = w.smooth([T(-0.09, 0.505), T(-0.150 * b, 0.36), T(-0.150 * b, 0.12), (back - 0.02 * s, hip[1] - 0.20 * s), (back - 0.045 * s, hem), (hip[0] + 0.185 * s, hem - 0.01 * s),
                           (hip[0] + 0.175 * s, hip[1] - 0.15 * s), T(0.165 * b, 0.12), T(0.150 * b, 0.36), T(0.085, 0.50), T(0.0, 0.548)], k=0.5)
            tp = st.paper(*[lerp(1.0, v, vis) for v in self.coat], tile=0.5)
            tp2 = skia.Paint(tp); tp2.setBlendMode(skia.BlendMode.kMultiply)
            c.drawPath(ct, tp2)
        if self.bag:        # a bag on a long strap, swinging a little behind the hip
            bx, by = T(-0.02 - lag * 0.05, 0.02)
            c.drawLine(sh[0] - 0.02 * s, sh[1] + 0.03 * s, bx, by + 0.05 * s, w.paperline(st, tuple(lerp(1.0, v, vis) for v in w.INK), 0.016 * s))
            c.drawPath(w.smooth([(bx - 0.115 * s, by + 0.06 * s), (bx + 0.115 * s, by + 0.06 * s), (bx + 0.135 * s, by - 0.13 * s), (bx - 0.135 * s, by - 0.13 * s)], k=0.25), ink)
        c.drawPath(near_arm, edge)
        c.drawPath(near_arm, ink)
        return {'hand': n_hd, 'wrist': n_wr, 'head': hp, 'eye': Hd((0.36, 0.60))}


def blend(p, q, u):
    if u <= 0:
        return p
    if u >= 1:
        return q
    out = {}
    for k in p:
        a, b = p[k], q[k]
        if isinstance(a, tuple):
            out[k] = tuple(lerp(x, y, u) if not isinstance(x, str) else (y if u > 0.5 else x) for x, y in zip(a, b)) + (tuple(b[len(a):]) if len(b) > len(a) and u > 0.5 else tuple(a[len(b):]) if len(a) > len(b) and u <= 0.5 else ())
        else:
            out[k] = lerp(a, b, u)
    return out


# ---- the cast and what they do ---------------------------------------------------------------------------------------
def keyed(keys, t, dur=0.40):
    """Value that moves to each key's value over `dur` seconds starting at the key's time. keys: (time, value)."""
    v = keys[0][1]
    for tk, val in keys:
        if t <= tk:
            break
        u = ss((t - tk) / dur)
        v = tuple(lerp(a, b, u) for a, b in zip(v, val)) if isinstance(val, tuple) else lerp(v, val, u)
    return v


def gaze(fig, x, target, lean=0.0):
    hy = fig.hip_h + 0.66 * fig.s
    a = math.atan2(target[1] - hy, max(target[0] - x, 0.25))
    return clamp(a * 0.80, R(-14), R(44))


class Walker:
    """One figure's walk on: full speed, then slowing to a stop at x_end."""

    def __init__(self, fig, x_end, t_a, t_b, v0=1.25, mid='near'):
        self.fig, self.x_end, self.t_a, self.t_b, self.v0 = fig, x_end, t_a, t_b, v0
        self.total = v0 * t_a + v0 * (t_b - t_a) / 2
        want = 0.30 if mid == 'near' else 0.80                 # stop with one foot flat under the body
        fig.phase0 = (want - self.total / fig.stride) % 1.0

    def dist(self, t):
        if t <= self.t_a:
            return self.v0 * t
        tau, T = min(t, self.t_b) - self.t_a, self.t_b - self.t_a
        return self.v0 * self.t_a + self.v0 * (tau - tau * tau / (2 * T))

    def pose(self, t):
        d = self.dist(t)
        x = self.x_end - self.total + d
        vig = 1.0 if t <= self.t_a else clamp(1 - (t - self.t_a) / (self.t_b - self.t_a))
        P = self.fig.walk(x, d, 0.25 + 0.75 * vig)
        settle = ss((t - self.t_b + 0.10) / 0.42)
        if settle > 0:
            Q = self.fig.stand(self.x_end)
            P = blend(P, Q, settle)
            for k in ('nf', 'ff'):                             # the closing step is lifted, not dragged
                f = P[k]
                P[k] = (f[0], f[1] + 0.018 * math.sin(math.pi * settle), f[2])
        return P, x


SHADE = (R(96), R(120))            # a hand raised to the brow
HIP = (R(-36), R(96))              # a hand on the hip
PHONE = (R(26), R(98))
REST = (R(-3), R(9))


class Cast:
    def __init__(self):
        self.m81 = Figure(1.78, 'full', flare=1.0, build=1.05, stride=1.36)
        self.w81 = Figure(1.64, 'set', skirt=(0.82, 0.10, 0.07), bag=True, heel=0.045, build=0.93, stride=1.20, fem=True)
        self.m25 = Figure(1.80, 'crop', pack=True, hood=True, slim=0.6, stride=1.36)
        self.w25 = Figure(1.66, 'knot', coat=(0.10, 0.52, 0.64), slim=1.0, build=0.93, stride=1.22, fem=True)
        self.walk_w = Walker(self.w81, -2.78, 0.72, 1.80, mid='near')
        self.walk_m = Walker(self.m81, -3.52, 0.84, 1.96, mid='far')
        # the man's second walk, up to the entry wall, while the camera is on the other one
        # (it starts from exactly where he stood, at the moment the frame's edge has passed him)
        self.walk_m2 = Walker(Figure(1.78, 'full', flare=1.0, build=1.05, stride=1.36), -1.52, 0.98, 1.78, v0=1.45, mid='near')
        assert abs((self.walk_m2.x_end - self.walk_m2.total) - self.walk_m.x_end) < 0.01
        self.T_M2 = 11.75
        g = (0.30, 0.25, 0.26)
        self.ghosts = [  # (time, figure, x, near arm, head tilt): four couples, each seen in one of the daylight passes
            (16.82, Figure(1.70, 'bob', skirt=g, heel=0.03, build=0.92, fem=True), -2.95, SHADE, R(24)),
            (16.86, Figure(1.82, 'cap', build=1.04), -3.70, HIP, R(18)),
            (17.02, Figure(1.76, 'full', pack=True), -2.60, REST, R(26)),
            (17.06, Figure(1.62, 'knot', coat=g, fem=True, build=0.9), -3.30, PHONE, R(-8)),
            (17.48, Figure(1.74, 'crop', hood=True, slim=0.5), -3.95, REST, R(22)),
            (17.52, Figure(1.68, 'set', skirt=g, bag=True, heel=0.04, fem=True, build=0.92), -2.70, HIP, R(20)),
            (17.67, Figure(1.80, 'full', flare=0.4, build=1.06), -3.45, SHADE, R(28)),
            (17.71, Figure(1.64, 'bob', coat=g, fem=True, build=0.92), -2.45, REST, R(16))]

    # ---- 1981 ---------------------------------------------------------------------------------------------------
    def _w81(self, t):
        f = self.w81
        P, x = self.walk_w.pose(t)
        tg = keyed([(0.0, (x + 6.0, 1.5)), (0.60, (-0.8, 0.4)), (0.95, (-0.5, 2.7)), (1.95, (3.7, 3.5)), (3.30, (0.0, 4.3)), (4.75, (3.7, 4.3)), (6.15, (-1.0, 3.9)),
                    (6.95, (-1.7, 3.42)), (7.70, (2.2, 2.4)), (9.30, (-2.4, 3.3)), (10.05, (-1.7, 2.6)), (10.65, (2.2, 3.42)), (11.9, (3.7, 3.5)), (13.7, (-0.85, 2.7)), (14.7, (-1.6, 3.45)), (15.5, (0.5, 3.0))], t, 0.45)
        P['head'] = lerp(P['head'], gaze(f, x, tg), ramp(t, 0.5, 0.8))
        arm = keyed([(0.0, REST), (2.05, SHADE), (3.15, REST), (10.7, HIP), (13.3, REST), (14.2, SHADE), (15.7, REST)], t, 0.42)
        if t > 1.9:
            P['na'] = arm
        return P

    def _m81(self, t):
        if t < self.T_M2:
            f = self.m81
            P, x = self.walk_m.pose(t)
        else:
            f = self.walk_m2.fig
            P, x = self.walk_m2.pose(t - self.T_M2)
        tg = keyed([(0.0, (x + 6.0, 1.5)), (0.66, (-0.8, 0.4)), (1.10, (-0.5, 2.7)), (2.15, (3.7, 3.5)), (3.50, (0.0, 4.3)), (4.95, (3.7, 4.3)), (6.30, (-1.0, 3.9)),
                    (7.05, (-1.2, 3.42)), (8.50, (2.2, 2.4)), (9.40, (-2.6, 3.4)), (10.25, (-1.7, 2.6)), (10.9, (2.2, 3.42)), (11.8, (x + 5.0, 1.6)), (13.5, (-0.85, 2.75))], t, 0.45)
        P['head'] = lerp(P['head'], gaze(f, x, tg), ramp(t, 0.55, 0.85))
        if 2.0 < t < self.T_M2:
            P['na'] = keyed([(0.0, REST), (2.4, HIP), (6.2, REST), (7.05, (R(118), R(6))), (8.45, REST), (10.3, HIP), (11.5, REST)], t, 0.40)
            if 7.2 < t < 8.5:
                P['na'] = P['na'] + ('point',)
        # at the wall: up on his toes, an arm stretched for the top
        r = ramp(t, 13.75, 14.35) - ramp(t, 15.35, 15.85)
        if r > 0:
            P['y'] += 0.060 * f.s * r
            P['lean'] = lerp(P['lean'], R(-3.5), r)
            P['na'] = (lerp(P['na'][0], R(163), ss(r)), lerp(P['na'][1], R(5), r))
            P['head'] = lerp(P['head'], R(40), r)
            for k in ('nf', 'ff'):
                fx, fy, fa = P[k]
                a = -R(34) * r
                ball = (0.125 * f.s, -f.ankle)
                ox, oy = rot(ball[0], ball[1], a)
                P[k] = (fx + ball[0] - ox, f.ankle + ball[1] - oy, a)
        return P

    def _idle(self, P, t, ph, fig):
        P['lean'] += R(0.5) * math.sin(t * 1.5 + ph)
        P['x'] += 0.006 * math.sin(t * 0.9 + ph * 2)
        return P

    # ---- sheets -------------------------------------------------------------------------------------------------
    def paper(self, c, st, S):
        t = S['t']
        v81 = 1 - ramp(t, 16.12, 16.58)
        if v81 > 0.01:
            lag = 1.0 if t < 1.9 else 0.0
            self.m81.draw(c, st, self._idle(self._m81(t), t, 0.0, self.m81), v81, lag) if t < self.T_M2 else self.walk_m2.fig.draw(c, st, self._idle(self._m81(t), t, 0.0, self.m81), v81, 0.0)
            self.w81.draw(c, st, self._idle(self._w81(t), t, 1.7, self.w81), v81, lag)
        for (tc, fig, x, arm, head) in self.ghosts:
            vis = 0.88 * clamp(1 - abs(t - tc) / 0.13)
            if vis > 0.01:
                P = fig.stand(x)
                P['na'], P['head'] = arm, head
                fig.draw(c, st, P, ss(vis))
        v25 = ramp(t, 18.12, 18.56)
        self.hand25 = None
        if v25 > 0.01:
            P = self._idle(self.m25.stand(-3.50), t, 0.4, self.m25)
            P['na'] = HIP
            P['head'] = gaze(self.m25, -3.50, (-0.85, 3.5))
            self.m25.draw(c, st, P, v25)
            P = self._idle(self.w25.stand(-2.72), t, 2.2, self.w25)
            look = ramp(t, 18.95, 19.45)
            P['na'] = (lerp(PHONE[0], R(18), look), lerp(PHONE[1], R(80), look))
            P['head'] = lerp(R(-13), gaze(self.w25, -2.72, (-0.85, 3.5)), look)
            info = self.w25.draw(c, st, P, v25)
            self.hand25 = (info['hand'], v25)

    def lamps(self, c, st, S):
        if getattr(self, 'hand25', None):
            (hx, hy), v = self.hand25
            c.drawRRect(skia.RRect.MakeRectXY(w.rect(hx + 0.01, hy - 0.02, hx + 0.035, hy + 0.115), 0.008, 0.008), w.lamp((0.75, 0.92, 1.0), 0.9 * v))
