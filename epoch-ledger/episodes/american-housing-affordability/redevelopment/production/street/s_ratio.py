#!/usr/bin/env python3
"""Chapter 5, homes finished for each household added (film 683.8 to 718.6 s, frames 20514 to 21557).

684  Ten households walk up, each with a lot; each stands for ten. In the 2010s 8.4 homes were finished for them.
696  The five decades side by side: a tower of homes for every 100 households added, against a cord strung at 100.
699  What the shortfall can do: several households at one gate, and two tags that rise together.
708  A signpost: the ratio is a pointer. Demolitions and manufactured homes pass outside the count.
"""
from world import *                                                                                      # noqa: F401,F403
from folk import V                                                                                      # noqa: F401

F0, F1 = 20514, 21557
R1, R2, R3, N1, N2 = 'c5_03.1', 'c5_03.2', 'c5_03.3', 'c5_04.1', 'c5_04.2'
T_84, T_HUND, T_LOW, T_SHOWN = w(R2, '84'), w(R2, 'hundred'), w(R2, 'lowest'), w(R2, 'shown')
T_FEW, T_COMP, T_PUSH, T_PTR, T_NOT = w(R3, 'fewer'), w(R3, 'compete'), w(R3, 'push'), w(N1, 'pointer'), w(N1, 'not')
T_DEMO, T_MANU, T_NONE = w(N2, 'demolitions'), w(N2, 'manufactured'), w(N2, 'none')
C1, C2, C3 = w(R2, 'it', 0) - 0.04, w(R3, 'than') - 0.08, w(N1) - 0.15        # the five decades hold through "when fewer homes are finished"
KIND = ['man', 'single_w', 'p1', 'p5', 'single_m', 'p2', 'p4', 'woman', 'p6', 'p3']
DEC = [('1970s', 98, 'cream'), ('1980s', 118, 'rose'), ('1990s', 117, 'sage'), ('2000s', 122, 'white'), ('2010s', 84, 'blue')]


class Lots(World):
    def __init__(self, W, H):
        super().__init__(W, H)
        self.slot, self.ppl = [], []
        for i in range(10):
            r, c = i // 5, i % 5
            z, dx = (2.6, 3.0) if r == 0 else (7.2, 3.75)
            x = (c - 2) * dx
            self.slot.append((x, z))
            sgn = -1 if c < 2 or (c == 2 and r) else 1
            a = Actor(KIND[i], x + (0.95 if r == 0 else 1.15) + sgn * 5.2, 1.0 + 1.37 * i, yaw=-0.55 * sgn)
            a.walk(x + (0.95 if r == 0 else 1.15), 683.4 + 0.13 * i, step=0.46, tstep=0.36)
            a.look(684, yaw=-0.75 * sgn, body=-0.5 * sgn, smile=0.4, gx=-0.3 * sgn)
            a.look(687.0 + 0.1 * i, yaw=-0.55, body=-0.45, gx=-0.4, pitch=0.08, smile=0.35)
            if i >= 8:
                a.look(T_84 + 0.8 + 0.2 * i - 1.6, smile=-0.55, worry=0.9, brow=0.4, pitch=-0.02, gx=-0.5, gy=-0.35)
                a.look(T_HUND + 0.6, yaw=0.35, slump=0.5, gx=0.3, gy=-0.5)
            self.ppl.append((a, z - 0.75))
        self.t0 = [687.9 + 0.36 * i for i in range(9)]

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(683.7, (0.2, 4.3, -11.9), 0.92, 0.272), (C1, (0.2, 4.2, -11.5), 0.92, 0.262, 'lin')], t))
        E = self.era('2011', '2020', 0.45)
        self.sky(E, sun=0.3, t=t)
        self.hills(E)
        lit = [1.0 if i < 8 and t > self.t0[i] + 0.45 else 0.35 if i == 8 and t > self.t0[8] + 0.45 else 0.0 for i in range(10)]
        self.field(E, [(x, 0.9, z - 0.2, 1.7, tuple(0.58 * lit[i] * v for v in GOLD)) for i, (x, z) in enumerate(self.slot)], g=1.12)
        self.ground(E, walk=None)
        for x, z, h, sd in ((-10.6, 10.6, 4.8, 3), (-6.4, 11.2, 4.0, 8), (-2.0, 10.8, 4.4, 14), (2.6, 11.2, 4.1, 21), (7.0, 10.8, 4.6, 5), (11.2, 10.6, 4.4, 12)):
            self.tree('s%d' % sd, x, z, h, sd, t, E, g=0.8)
        for z in (1.55, 6.05):
            q = self.th.quad([(-30, 0, z + 0.45), (30, 0, z + 0.45), (30, 0, z - 0.55), (-30, 0, z - 0.55)])
            self.th.sheet(lambda c: c.drawPath(q, self.th.paper((170, 172, 164), tile_px=300)), light=self.F)
        from s_site import Site
        third = Site.timber(self)[1]
        for r in (1, 0):
            for i in [j for j in range(10) if j // 5 == r]:
                x, z = self.slot[i]
                s = 0.235
                q = self.th.quad([(x - 5.0 * s, 0, z + 0.9 * s), (x + 5.0 * s, 0, z + 0.9 * s), (x + 5.2 * s, 0, z - 1.6 * s), (x - 5.2 * s, 0, z - 1.6 * s)])
                self.th.sheet(lambda c: c.drawPath(q, self.th.paper((158, 148, 124), tile_px=260)), light=self.F, gain=0.9)
                if i < 8:
                    d = t - self.t0[i]
                    if d > 0:
                        y = 3.2 * (1 - ein(clamp(d / 0.42), 2.0)) if d < 0.42 else 0.05 * math.exp(-9 * (d - 0.42)) * abs(math.sin(20 * (d - 0.42)))
                        self.house('L%d' % (i % 5), x, z, ('cream', 'sage', 'rose', 'blue', 'white')[i % 5], s=s, y=y, t=t, lit=clamp(lit[i]), win=(lit[i], lit[i]), ppm=150, shrubs=False)
                elif i == 8 and t > self.t0[8]:
                    self.lay(third, z, x=x, s=0.42, sy=max(0.03, back_out((t - self.t0[8]) / 0.42, 1.4)), light=self.F, gain=1.2)
                if i >= 8 and t > T_84 + 0.6:
                    self.ghost(x, z - 0.01, s, a=0.95 * ss((t - T_84 - 0.6 - 0.3 * (i - 8)) / 0.4), col=CORAL)
            for a, z in [p for j, p in enumerate(self.ppl) if j // 5 == r]:
                a.draw(self, t, z, light=(0.92, 0.88, 0.80), rim=0.7)
        self.board(0.735, 0.165, 0.45, 0.225, [('ABOUT 84 NEW HOMES', 0.073, STEN, CORAL, 1.1, 0.33), ('FOR EVERY 100 NEW HOUSEHOLDS  \u00b7  2010s', 0.029, INTER, CREAM, 0.9, 0.77)], d=t - T_84 + 0.30, on=t - T_84)
        self.print(0.225, 0.212, 0.37, 0.140, [('EACH PERSON = 10 HOUSEHOLDS', 0.034, INTER, INK, 0.29), ('EACH HOUSE = 10 HOMES', 0.034, INTER, INK, 0.72)], d=t - 685.0, slide=-0.4)
        return self.done(f)


class Decades(World):
    """Five towers of homes, 1.75 m for each 100, and the cord at 100."""
    U = 1.95

    def __init__(self, W, H):
        super().__init__(W, H)
        self.a = Actor('p2', -4.85, 1.3, yaw=0.6)
        self.b = Actor('p6', 4.95, 3.3, yaw=-0.7)
        for q, y in ((self.a, 0.8), (self.b, -0.8)):
            q.look(600, yaw=y, pitch=0.12, gx=0.4 * (1 if y > 0 else -1), smile=0.0, brow=0.4)
        self.b.look(T_LOW + 0.2, worry=0.8, smile=-0.45)

    def under(self, x, z, z1):
        """The x at depth z1 that stands in line with x at depth z, seen from the camera."""
        th = self.th
        return th.ex + (x - th.ex) * (z1 - th.ez) / (z - th.ez)

    def tower(self, x, z, h, pal, num, dec, lit):
        th = self.th
        wall, gable, roof, _, _ = PAL[pal]
        wd = 1.30

        def dr(c, X, s):
            a, b = X(x - wd / 2, h - 0.30), X(x + wd / 2, 0)
            r = skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1])
            c.drawRect(r, th.paper(wall, tile_px=260))
            g = poly([X(x - wd / 2 - 0.10, h - 0.32), X(x + wd / 2 + 0.10, h - 0.32), X(x, h)])
            c.drawPath(g, th.paper(roof, tile_px=240))
            th.edge(c, g, a=0.6)
            c.drawPath(poly([X(x - 0.15, 0), X(x + 0.15, 0), X(x + 0.15, 0.42), X(x - 0.15, 0.42)]), th.paper(PAL[pal][3], tile_px=200))
            y, j = h - 1.30, 0
            while y > 0.55:                                                       # rows of lit windows
                for u in (-0.36, 0.0, 0.36):
                    c.drawRect(skia.Rect.MakeLTRB(*X(x + u - 0.10, y + 0.17), *X(x + u + 0.10, y)), th.paper((255, 222, 150) if (j * 3 + int(u * 9)) % 4 else (96, 104, 112), tile_px=160))
                y -= 0.29
                j += 1
        self.shade(x, z, 0.85, 0.55, ry=0.07)
        self.card(z, dr, (x - 0.8, x + 0.8, 0, h + 0.02), gain=0.95 + 0.25 * lit)
        self.rect(z - 0.01, x - 0.55, x + 0.55, h - 1.02, h - 0.42, (20, 24, 32), r=0.03, light=0.9, edge=0.6)
        self.lamps(str(num), x, h - 0.90, z - 0.02, 0.36, CORAL if num < 90 else CREAM, g=1.2 if num < 90 else 0.95)

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(C1, (0.06, 1.45, -7.9), 0.92, 0.500), (C2, (0.10, 1.45, -7.25), 0.92, 0.498, 'lin')], t))
        E = self.era('2020')
        self.sky(E, sun=0.75, t=t)
        self.hills(E)
        hot = ss((t - T_LOW) / 0.4)
        self.field(E, [(3.5, 1.0, 1.5, 1.7, (0.75 * hot, 0.46 * hot, 0.26 * hot))], g=1.05 - 0.32 * hot)
        self.tree('a', -6.6, 6.0, 4.6, 5, t, E)
        self.tree('b', 6.9, 6.6, 5.0, 9, t, E)
        self.ground(E, walk=(0.75, -5.0))
        for i, (dec, v, pal) in enumerate(DEC):
            t0 = C1 - 0.35 + 0.13 * i
            g = back_out((t - t0) / 0.55, 1.1) if t > t0 else 0.02
            x = -3.4 + 1.72 * i
            h = v / 100 * self.U * max(0.45, g)
            self.tower(x, 1.5, h, pal, v, dec, hot if v < 90 else 0.0)
            xl = self.under(x, 1.5, 0.62)                                               # in front of the tower, and centered on it
            self.rect(0.62, xl - 0.56, xl + 0.56, 0.02, 0.34, (236, 226, 202) if v > 90 else (222, 96, 70), r=0.02, light=0.95)
            self.ink(dec, xl, 0.095, 0.61, 0.175, INK if v > 90 else (255, 246, 230), light=1.0)
        zc = 0.95                                                                       # the cord at 100
        a = ss((t - C1 + 0.1) / 0.4)
        yc = self.U + (1 - a) * 1.6
        for xp in (-4.35, 4.42):
            self.rect(zc, xp - 0.045, xp + 0.045, 0, self.U + 0.12, (214, 210, 196), tile=160)
        self.rail(zc, [(-4.35, yc), (4.42, yc)], 0.030, col=(255, 214, 120), light=1.15)
        miss = ss((t - T_LOW - 0.25) / 0.4)                                             # from the 2010s roof up to the cord: homes not finished
        if miss > 0:
            pulse = 1 + 0.9 * ss((t - T_FEW + 0.15) / 0.3)
            zg = 1.46
            x, y0 = -3.4 + 1.72 * 4, DEC[4][1] / 100 * self.U - 0.30
            y1 = self.th.ey + (self.U - self.th.ey) * (zg - self.th.ez) / (zc - self.th.ez) - 0.03     # where the cord crosses, seen from here

            def gap(c, X, s):
                q = self.th.flat((1.0, 0.45, 0.30), 1.0, stroke=0.030 * s)
                q.setPathEffect(skia.DashPathEffect.Make([0.085 * s, 0.055 * s], 0))
                a_, b_ = X(x - 0.66, lerp(y0, y1, miss)), X(x + 0.66, y0)
                c.drawLine(a_[0], b_[1], a_[0], a_[1], q)
                c.drawLine(b_[0], b_[1], b_[0], a_[1], q)
                c.drawLine(a_[0], a_[1], b_[0], a_[1], q)
            self.card(zg, gap, (x - 0.8, x + 0.8, y0 - 0.1, y1 + 0.1), light=1.0, gain=0.9 * pulse)
        self.a.draw(self, t, 0.1, light=(0.95, 0.88, 0.80), rim=0.7)
        self.b.draw(self, t, 0.1, light=(0.95, 0.88, 0.80), rim=0.7, side=-1)
        self.print(0.285, 0.212, 0.47, 0.140, [('THE CORD = 100', 0.040, STEN, INK, 0.29), ('ONE NEW HOME PER NEW HOUSEHOLD', 0.033, INTER, INK, 0.72)], d=t - C1 - 0.1, up=0.4, threads=True)
        self.board(0.835, 0.185, 0.29, 0.165, [('LOWEST OF THE FIVE', 0.044, STEN, CORAL, 1.1, 0.5)], d=t - T_LOW + 0.05, on=t - T_LOW - 0.30)
        return self.done(f)


class Gate(World):
    """One house, one gate, several households; the price tag and the rent tag go up together.

    Refined December 24, 2026: everyone is played with the couple's skeleton (street/cast.py). Buyers come from the PRICE
    side with an offer in the hand, renters from the RENT side with a lease; each has their own way of asking. Papers go up
    in the hand farther from us, so no sleeve covers a face, and stay in the hand to the end. When the tags climb, they turn
    and look up at them."""
    #        kind, from, to, sets off, depth, seed, how: (reach ahead, reach up, goes up after, tiptoe, leans in, waves)
    ROWS = [('man', -5.6, -1.12, 698.6, 0.0, 2.0, (0.34, 0.93, 0.00, 0.0, 0.03, 0.4)), ('woman', -6.3, -1.92, 698.7, 0.12, 4.4, (0.30, 0.90, 0.34, 0.0, 0.05, 0.8)),
            ('p3', -7.4, -2.74, 699.0, 0.28, 1.1, (0.24, 1.02, 0.16, 1.0, 0.04, 1.3)), ('p1', 5.6, 1.22, 698.8, 0.05, 3.7, (0.40, 0.80, 0.10, 0.0, 0.08, 0.5)),
            ('p5', 6.4, 2.02, 699.1, 0.20, 5.3, (0.26, 0.96, 0.42, 0.6, 0.02, 1.0)), ('p6', 7.5, 2.84, 699.4, 0.32, 0.6, (0.32, 0.97, 0.26, 0.0, 0.07, 0.7))]

    def __init__(self, W, H):
        super().__init__(W, H)
        self.q = []
        for i, (k, a, b, t0, z, sd, how) in enumerate(self.ROWS):
            d = 1 if a < b else -1
            c = Actor(k, a, sd, yaw=0.7 * d)
            c.walk(b, t0, step=0.46, tstep=0.36)
            up, dn = T_COMP - 0.35 + how[2], T_PUSH + 0.62 + 0.13 * i
            c.look(690, yaw=0.8 * d, body=0.66 * d, smile=0.2)
            c.look(up - 0.10, yaw=0.62 * d, pitch=0.14, gy=0.35, gx=0.3 * d, smile=0.30, brow=0.5, open=0.22)
            if i in (1, 4):                                                               # a glance at the one beside them
                c.look(up + 0.62, yaw=0.15 * d, gx=-0.5 * d, pitch=0.02, gy=0.0, smile=0.05, brow=0.25, open=0.05, T=0.35)
                c.look(up + 1.22, yaw=0.62 * d, gx=0.3 * d, pitch=0.14, gy=0.35, brow=0.5, open=0.2, T=0.35)
            c.look(T_PUSH + 0.22 + 0.11 * i, yaw=-0.42 * d, body=0.16 * d, pitch=0.30, gx=-0.55 * d, gy=0.70, brow=0.8, open=0.30, worry=0.35, smile=-0.10, T=0.55)
            c.look(T_PUSH + 1.35 + 0.10 * i, open=0.05, worry=0.85, smile=-0.45, brow=0.45, slump=0.35, T=0.6)
            c.hands['far'] = self.paper_hand(i, d, how, up, dn)
            self.q.append((c, z, i, d, how, up, dn))
        self.q.sort(key=lambda r: -r[1])

    @staticmethod
    def paper_hand(i, d, how, up, dn):
        fx, fy, _, _, _, wv = how

        def fn(t, po):
            u, v = ss((t - up) / 0.46), ss((t - dn) / 0.85)                               # up, and later down to the belt; the paper stays in it
            px, py = po['pelvis']
            w_ = u * (1 - v)
            wave = 0.030 * math.sin((5.0 + wv) * t + 2 * i) * w_
            x = px + d * (lerp(fx, 0.25, v) + 0.24 * math.sin(math.pi * clamp(u, 0, 1)) * (1 - v)) + wave                      # out and up, clear of the face
            y = py + lerp(fy + 0.025 * math.sin((4.1 + wv) * t + i), 0.20, v)
            hd = (d * lerp(0.22, 0.78, v) + 1.2 * wave, lerp(0.97, 0.42, v), lerp(-0.05, -0.18, v))
            return x, y, u, (lerp(0.75, -0.45, v) * d, lerp(-0.35, -1.0, v)), dict(z=lerp(0.06, -0.04, v), bz=0.30, hand=hd, palm=(0.10 * d, 0.05, -1.0), curl=0.30, spread=0.15, layer=v < 0.5)
        return fn

    def paper(self, d, i):
        """An offer or a lease, between the fingers and the thumb."""
        word = 'OFFER' if d > 0 else 'LEASE'

        def fn(wd, F, S, po, s):
            wr, dr, n, tb = F.hand_frame(S, po, s)
            o = wr + dr * 0.092 * F.k + n * 0.006
            u2 = F.pr(np.stack([wr, o]))
            sc = F._sc
            ang = math.degrees(math.atan2(u2[1][1] - u2[0][1], u2[1][0] - u2[0][0])) + 90
            lean = clamp(ang if ang < 180 else ang - 360, -24, 24)
            X, Y = float(u2[1][0]), float(u2[1][1])
            w_, h_ = 0.300 * sc, 0.205 * sc
            m = skia.Matrix()
            m.setRotate(lean + (5 if i % 2 else -5), X, Y)
            r = skia.Path()
            r.addRect(skia.Rect.MakeLTRB(X - w_ / 2, Y - h_ + 0.030 * sc, X + w_ / 2, Y + 0.030 * sc))
            p = P.tpath(r, m)
            T, _ = wd.th.text(word, X, Y - 0.088 * sc, 0.066 * sc, font=STEN, wght=800, align='c', track=0.02)
            T = P.tpath(T, m)

            def draw(c):
                c.drawPath(p, wd.th.paper((240, 230, 204), tile_px=160))
                wd.th.edge(c, p, a=0.6)
                q = skia.Paint(AntiAlias=True, Color=skia.Color(*(RED if d > 0 else (28, 92, 104))))
                c.drawPath(T, q)
                l_ = skia.Path()
                for y, x1 in ((-0.052, 0.115), (-0.022, 0.07)):
                    l_.moveTo(X - 0.115 * sc, Y + y * sc)
                    l_.lineTo(X + x1 * sc, Y + y * sc)
                c.drawPath(P.tpath(l_, m), wd.th.flat((0.2, 0.2, 0.2), 0.5, stroke=0.009 * sc))
            b = p.getBounds()
            wd.th.sheet(draw, shadow=(1.2 * wd.k, 2.2 * wd.k, 2.6 * wd.k, 0.40), light=1.0, box=(b.left() - 8, b.top() - 8, b.right() + 8, b.bottom() + 8))
        return fn

    def body(self, c, t, how, up, dn, d):
        """The pose, with the stretch: heels off the ground, and a lean towards the house."""
        po = c.pose(t)
        u = ss((t - up) / 0.5) * (1 - ss((t - dn) / 0.7))
        tip, lean = how[3] * u, how[4] * u
        if tip > 0:
            po['feet'] = {s: dict(F, at=F['at'] + V(0.020 * tip * d, 0.044 * tip, 0), pitch=F['pitch'] - 0.42 * tip, toe=F['toe'] - 0.42 * tip) for s, F in po['feet'].items()}
            po['pelvis'] = po['pelvis'] + V(0.022 * tip * d, 0.046 * tip, 0)
        po['lean'] += lean
        return po

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(C2, (0.0, 1.65, -8.0), 0.92, 0.490), (T_PUSH, (0.0, 1.62, -7.3), 0.92, 0.470, 'lin'), (C3, (0.0, 1.70, -7.2), 0.92, 0.475)], t))
        E = self.era('2020', '2025', 0.5)
        self.sky(E, sun=0.5, t=t)
        self.hills(E)
        self.field(E, [(0, 1.0, 3.6, 2.6, (0.72, 0.48, 0.24)), (0, 1.0, 0.2, 2.6, (0.22, 0.16, 0.09))])
        self.tree('a', -6.0, 6.0, 5.2, 5, t, E)
        self.tree('b', 6.2, 6.6, 5.6, 9, t, E)
        self.ground(E, walk=(1.0, -5.0), paths=[((0, 4.0), (0, 0.9), 0.5)])
        self.house('g', 0.0, 4.4, 'cream', s=0.42, t=t, ppm=230)
        self.fence(2.3, -14, 14, gaps=[(-0.55, 0.55)], h=0.85)
        up = ss((t - T_PUSH + 0.1) / 1.6)
        for sg, nm in ((-1, 'PRICE'), (1, 'RENT')):                                    # the two tags on their poles, over everyone's heads from the start
            x = 3.98 * sg
            h = 2.12 + 0.80 * up
            self.rect(1.8, x - 0.05, x + 0.05, 0, 3.22, (206, 204, 192), tile=160)
            self.rect(1.75, x - 0.60, x + 0.60, h - 0.27, h + 0.27, (186, 52, 38) if up > 0.02 else (150, 60, 46), r=0.03, light=1.0)
            self.ink(nm, x, h - 0.125, 1.74, 0.25, (255, 242, 222), light=1.05)
            if up > 0.02:
                self.ghost_tag(x, 2.12, 1.76, 0.5 * min(1, up * 3))
        for c, z, i, d, how, u0, dn in self.q:
            c.draw(self, t, z, light=(0.96, 0.86, 0.72), rim=0.8, side=-d, held={'far': self.paper(d, i)}, po=self.body(c, t, how, u0, dn, d))
        self.print(0.5, 0.165, 0.42, 0.110, [('FEWER HOMES CAN MEAN HIGHER PRICES', 0.034, INTER, INK, 0.5)], d=t - T_PUSH + 0.5, up=0.4, threads=True)
        return self.done(f)

    def ghost_tag(self, x, h, z, a):
        th = self.th
        A, B = th.proj(x - 0.60, h + 0.27, z), th.proj(x + 0.60, h - 0.27, z)

        def d(c):
            q = th.flat((1, 1, 1), 1.0, stroke=2.6 * self.k)
            q.setPathEffect(skia.DashPathEffect.Make([10 * self.k, 8 * self.k], 0))
            c.drawRect(skia.Rect.MakeLTRB(A[0], A[1], B[0], B[1]), q)
        th.lamp(d, (A[0] - 6, A[1] - 6, B[0] + 6, B[1] + 6), CREAM, gain=0.7 * a, soft=4.0, softgain=0.1)


class Post(World):
    """The signpost: it points down the road. A house coming down and a home on wheels pass outside the count."""

    def __init__(self, W, H):
        super().__init__(W, H)
        self.a = Actor('single_w', -1.70, 1.2, yaw=0.6)
        self.a.look(700, yaw=0.72, pitch=0.22, gy=0.45, gx=0.4, brow=0.4)
        self.a.look(T_DEMO - 0.2, yaw=0.85, pitch=0.0, gy=0.0, gx=0.5)
        self.a.look(T_MANU - 0.1, yaw=0.80, gx=0.55, smile=0.1)
        self.a.look(T_NONE, yaw=0.35, pitch=0.18, gy=0.4, smile=-0.1, worry=0.3)

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(C3, (-0.35, 1.60, -5.7), 0.92, 0.400), (T_DEMO - 0.5, (-0.30, 1.60, -5.9), 0.92, 0.400, 'lin'), (T_DEMO + 0.8, (0.95, 1.75, -7.8), 0.92, 0.470), (718.6, (1.05, 1.75, -7.8), 0.92, 0.470, 'lin')], t))
        E = self.era('2020', '2025', 0.5)
        self.sky(E, sun=0.66, t=t)
        self.hills(E)
        self.field(E, [(0.0, 1.4, 0.4, 1.7, (0.42, 0.28, 0.14)), (3.9, 1.0, 3.0, 2.2, (0.18, 0.13, 0.08))], g=1.05)
        self.tree('a', -6.2, 6.0, 5.4, 5, t, E)
        self.tree('b', 8.2, 8.6, 5.4, 9, t, E)
        self.ground(E, walk=(1.0, -6.0))
        # the house coming down (demolitions): the ball swings, the walls drop in on themselves
        dm = ss((t - T_DEMO - 0.55) / 1.3)
        xh, zh = 3.5, 4.4
        if ('h', 'dm', 'grey') not in self.pics:
            self.house('dm', xh, zh, 'grey', s=0.40, t=t, win=(0, 0), lit=0, ppm=180, shrubs=False, a=0.0)
        if True:                                                                  # it stands there from the first frame, half out of the picture
            sh = 0.03 * math.sin(38 * t) * bump(t, T_DEMO + 0.5, T_DEMO + 1.8)
            self.house('dm', xh + sh, zh, 'grey', s=0.40, y=-1.75 * dm, t=t, win=(0, 0), lit=0, ppm=180, shrubs=False) if dm < 0.02 else self.falling(xh + sh, zh, dm, t)
            ph = clamp((t - T_DEMO + 0.35) / 0.9)
            ang = -0.95 * math.cos(math.pi * ph) * (1 if ph < 1 else math.cos(3 * (t - T_DEMO - 0.55)) * math.exp(-0.7 * (t - T_DEMO - 0.55)))
            px, py = xh - 0.6, 6.4 + 2.6 * (1 - ss((t - T_DEMO + 1.15) / 0.8))    # the ball is let down on its cable
            bx, by = px + 4.7 * math.sin(ang), py - 4.7 * math.cos(ang)
            self.rail(zh - 0.6, [(px, 9.0), (px, py), (bx, by)], 0.03, col=(90, 92, 96))
            self.card(zh - 0.62, lambda c, X, s: c.drawCircle(*X(bx, by), 0.27 * s, self.th.paper((70, 74, 82), tile_px=140)), (bx - 0.3, bx + 0.3, by - 0.3, by + 0.3))
        # the home on wheels (manufactured homes) crosses in front of it
        if t > T_MANU - 0.6:
            x = lerp(8.2, 3.6, eout((t - T_MANU + 0.6) / 1.7))
            self.trailer(x, 2.3, t)
        for xw, wd, t0 in ((3.6, 2.5, T_DEMO + 0.4),):
            if t > t0:
                self.print(0.790, 0.215, 0.36, 0.185, [('NOT IN THE COUNT', 0.050, STEN, RED, 0.27), ('DEMOLITIONS', 0.031, INTER, INK, 0.58), ('MANUFACTURED HOMES' if t > T_MANU else '', 0.031, INTER, INK, 0.83)], d=t - t0, up=0.4, threads=True, a=1 - ss((t - T_NONE + 0.3) / 0.3))
        # the post
        self.shade(0, 0.35, 0.22, 0.5)
        self.rect(0.35, -0.065, 0.065, 0, 2.62, (150, 112, 74), tile=160)
        sw = 0.05 * math.exp(-2.5 * (t - C3)) * math.sin(9 * (t - C3))

        def arrow(c, X, s):
            c.save()
            c.rotate(math.degrees(sw), *X(0, 2.05))
            p = poly([X(-0.92, 2.36), X(0.80, 2.36), X(1.12, 2.08), X(0.80, 1.80), X(-0.92, 1.80)])
            c.drawPath(p, self.th.paper((236, 214, 150), tile_px=240))
            self.th.edge(c, p, a=0.8)
            c.restore()
        self.card(0.30, arrow, (-1.0, 1.2, 1.7, 2.5), gain=1.0, light=0.95)
        self.ink('A POINTER', -0.02, 1.975, 0.29, 0.255, INK, light=1.0)
        a = ss((t - T_NOT + 0.05) / 0.25)
        if a > 0:
            y = 1.52
            with self.fade(a):
                self.rect(0.30, -1.06, 1.12, y - 0.34, y + 0.20, (70, 74, 82), r=0.02, light=0.9)
                self.ink('NOT A SHORTAGE COUNT', 0.03, y - 0.142, 0.29, 0.142, (240, 236, 226), light=1.0)
        self.a.draw(self, t, 0.0, light=(0.94, 0.84, 0.72), rim=0.8)
        self.print(0.745, 0.225, 0.44, 0.175, [('SHORTAGE ESTIMATES', 0.050, STEN, INK, 0.32), ('NONE CLEARED OUR CHECKS', 0.034, INTER, RED, 0.74)], d=t - T_NONE + 0.1, up=0.4, threads=True)
        return self.done(f)

    def falling(self, x, z, u, t):
        """The gray house sinks behind its own rubble."""
        kb, kp = ('h', 'dm', 'grey'), ('p', 'dm', 'grey')
        self.lay(self.pics[kb], z, x=x, y=-2.0 * u, s=0.40, light=self.F, gain=0.9 - 0.3 * u, clip=0.0, rot=0.10 * u, shadow=0.3)
        if u < 0.7:
            self.lay(self.pics[kp], z - 0.3, x=x - 0.1 * u, y=-1.6 * u, s=0.40, light=self.F, gain=0.9, clip=0.0, rot=-0.3 * u, shadow=0.3)
        r = Rng(9)

        def heap(c, X, s):
            for _ in range(26):
                a, b, q = r.u(-2.0, 2.0), r.u(0, 0.62), r.u(-0.9, 0.9)
                b *= u * (1 - (a / 2.2) ** 2)
                p0 = X(x + a, b)
                c.save()
                c.rotate(math.degrees(q), *p0)
                c.drawRect(skia.Rect.MakeXYWH(p0[0] - 0.24 * s, p0[1] - 0.05 * s, r.u(0.2, 0.55) * s, 0.09 * s), self.th.paper([(150, 146, 140), (110, 90, 72), (92, 94, 98)][int(r.u(0, 2.99))], tile_px=140))
                c.restore()
        self.card(z - 0.5, heap, (x - 2.4, x + 2.4, -0.1, 0.8), gain=0.9)

    def trailer(self, x, z, t):
        th = self.th
        self.shade(x, z, 1.9, 0.5, ry=0.06)

        def d(c, X, s):
            b = poly([X(x - 1.75, 0.34), X(x + 1.75, 0.34), X(x + 1.75, 1.50), X(x - 1.75, 1.50)])
            c.drawPath(b, th.paper((198, 206, 196), tile_px=240))
            th.edge(c, b, a=0.7)
            r = poly([X(x - 1.88, 1.50), X(x + 1.88, 1.50), X(x + 1.70, 1.66), X(x - 1.70, 1.66)])
            c.drawPath(r, th.paper((86, 96, 100), tile_px=200))
            c.drawPath(poly([X(x - 1.75, 0.62), X(x + 1.75, 0.62), X(x + 1.75, 0.70), X(x - 1.75, 0.70)]), th.paper((92, 146, 142), tile_px=200))
            for u in (-1.25, -0.45, 1.20):
                c.drawRect(skia.Rect.MakeLTRB(*X(x + u - 0.24, 1.30), *X(x + u + 0.24, 0.90)), th.paper((255, 220, 150), tile_px=160))
            c.drawRect(skia.Rect.MakeLTRB(*X(x + 0.18, 1.36), *X(x + 0.62, 0.40)), th.paper((156, 74, 52), tile_px=160))
            for u in (-0.9, -0.35):
                cx, cy = X(x + u, 0.20)
                c.drawCircle(cx, cy, 0.20 * s, th.paper((44, 44, 48), tile_px=120))
                c.drawCircle(cx, cy, 0.09 * s, th.paper((170, 172, 172), tile_px=120))
                a = -x / 0.20
                c.drawLine(cx, cy, cx + 0.17 * s * math.cos(a), cy + 0.17 * s * math.sin(a), th.flat((0.8, 0.8, 0.8), 0.7, stroke=0.02 * s))
            c.drawLine(*X(x - 1.75, 0.38), *X(x - 2.15, 0.30), th.flat((0.2, 0.2, 0.2), 1, stroke=0.05 * s))
        self.card(z, d, (x - 2.2, x + 2.0, 0, 1.7), gain=1.0)


class Scene:
    def __init__(self, W=1920, H=1080):
        self.WH, self.s = (W, H), {}

    def frame(self, f):
        t = f / FPS
        K = Lots if t < C1 else Decades if t < C2 else Gate if t < C3 else Post
        if K not in self.s:
            self.s = {K: K(*self.WH)}
        return self.s[K].frame(f)


TAG = [(684.0, C1 - 0.1, 'MEASURED', 'Homes completed and households added  \u00b7  Census'),
       (C1 + 0.1, C2 - 0.1, 'MEASURED', 'New homes completed per 100 households added, by decade  \u00b7  Census'),
       (C2 + 0.1, C3 - 0.1, 'ILLUSTRATION', 'What a shortfall can do'),
       (C3 + 0.1, 718.5, 'MEASURED', 'What the ratio leaves out')]

if __name__ == '__main__':
    main(Scene, F0, F1, TAG)
