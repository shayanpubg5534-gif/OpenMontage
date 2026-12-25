#!/usr/bin/env python3
"""Chapter 5, the causes and the bust (film 648.2 to 683.8 s, frames 19446 to 20513).

648  Four lanterns, one for each answer, over the couple. Two burn steadily; two are dim, because the evidence is thinner.
658  A building site: every frame that goes up is 100,000 single-family homes started that year. 17 in 2005, 4.3 in 2011
     (the crews leave, the crane stops), 9.4 in 2025, with the missing ones left as outlines.
"""
from world import *                                                                                      # noqa: F401,F403
import duo                                                                                                # noqa: E402

F0, F1 = 19446, 20513
Q1, Q2 = 'c5_01.1', 'c5_01.2'
S1, S2, S3, S4 = ['c5_02.%d' % i for i in (1, 2, 3, 4)]
T_NO, T_POP, T_THIN = w(Q2, 'no'), w(Q2, 'popular'), w(Q2, 'thinner')
CUT = w(S1) - 0.30
T_17, T_11, T_CRASH, T_DOWN, T_430, T_25, T_940, T_45 = w(S2, '1.7'), w(S3, '2011'), w(S3, 'crash'), w(S3, 'down'), w(S3, '430'), w(S4, '2025'), w(S4, '940'), w(S4, '45')


class Causes(World):
    def __init__(self, W, H):
        super().__init__(W, H)
        self.man, self.woman = Actor('man', 0.42, 2.0, yaw=0.35), Actor('woman', -0.42, 4.4, yaw=-0.35)
        for a, sg, k in ((self.man, 1, 0.0), (self.woman, -1, 0.2)):
            a.look(648, yaw=-0.55 * sg, gx=-0.5 * sg, brow=0.5, smile=-0.05, worry=0.25)
            a.look(T_NO + 0.3 + k, yaw=0.45 * sg, pitch=0.30, gy=0.6, gx=0.35 * sg, brow=0.6, open=0.15)
            a.look(T_THIN + k, yaw=0.62, pitch=0.30, gx=0.5, worry=0.5, open=0.0, brow=0.2)

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(648.1, (0.0, 1.55, -7.2), 0.92, 0.492), (CUT, (0.0, 1.55, -6.8), 0.92, 0.472, 'lin')], t))
        E = self.era('2025')
        E = dict(E, amb=tuple(0.62 * v for v in E['amb']), sky=[tuple(0.55 * v for v in s) for s in E['sky']])
        self.sky(E, sun=0.5, t=t)
        self.hills(E, 0.7)
        names = [('THE', 'BUST'), ('BUILDING', 'COSTS'), ('LAND AND', 'ZONING'), ('LARGE', 'INVESTORS')]
        lum = []
        for i in range(4):
            t0 = T_NO + 0.15 + 0.42 * i
            on = clamp((t - t0 - 0.42) / 0.12)
            thin = ss((t - T_THIN + 0.4) / 0.5) if i > 1 else 0.0
            g = 1.0 - thin * (0.84 + 0.07 * math.sin(11 * t + i) * math.sin(3.1 * t + 2 * i))
            lum.append((t0, on, g))
        xs = (0.135, 0.378, 0.622, 0.865)
        self.field(E, [((xs[i] - 0.5) * 6.3, 2.0, 0.5, 1.5, tuple(0.62 * lum[i][1] * lum[i][2] * v for v in GOLD)) for i in range(4)] + [(0, 1.2, 0, 1.7, (0.26, 0.20, 0.13))])
        self.tree('a', -6.4, 6.0, 5.4, 5, t, E)
        self.tree('b', 6.6, 6.6, 5.8, 9, t, E)
        self.ground(E, walk=(1.1, -4.0))
        self.house('one', 0.0, 9.5, 'cream', s=0.62, t=t, gain=0.8, ppm=130)
        self.fence(5.0, -14, 14, gaps=[(-0.6, 0.6)], h=0.8, gain=0.8)
        for a, z in ((self.woman, 0.05), (self.man, 0.0)):
            a.draw(self, t, z, light=(0.92, 0.80, 0.62), rim=0.8, side=1 if a is self.man else -1)
        for i, (a, b) in enumerate(names):
            t0, on, g = lum[i]
            self.board(xs[i], 0.265, 0.225, 0.185, [(a, 0.043, STEN, CREAM, 0.9 * g, 0.29), (b, 0.066, STEN, GOLD, 1.15 * g, 0.68)], d=t - t0, on=t - t0 - 0.42, lit=max(0.0, on))
        return self.done(f)


WOOD = (226, 184, 118)
ROWS = [(3.0, 5, 2.92, 0.0), (7.0, 6, 3.20, 0.0), (12.0, 6, 3.92, 0.0)]
SLOTS = [(z, (i - (n - 1) / 2) * dx) for z, n, dx, _ in ROWS for i in range(n)]
UP = [656.0, 658.5, 660.7, 661.2, 661.6] + [662.0 + 0.19 * i for i in range(12)]


class Site(World):
    """The building site. SLOTS: 17 frames; the first 4.3 stand through 2011; 9.4 stand in 2025."""

    def __init__(self, W, H):
        super().__init__(W, H)
        A = lambda kind, x, s, y: Actor(kind, x, s, yaw=y)
        self.crew = [(A('crew1', -5.28, 1.1, 0.8), 1.75, True), (A('crew2', -2.78, 2.7, -0.8), 1.70, True), (A('builder', 1.30, 3.9, -0.5), 1.35, False), (A('crew1', 3.86, 5.2, 0.8), 1.65, True), (A('crew2', 6.12, 0.7, -0.8), 1.5, True)]
        for i, (a, z, ham) in enumerate(self.crew):
            a.look(640, pitch=0.12, gy=0.2, smile=0.2, lean=0.04)
            tq = T_CRASH - 0.2 + 0.28 * i
            a.look(tq, yaw=0.5, pitch=0.25, gy=0.5, brow=0.8, open=0.3, smile=-0.2, worry=0.4)
            a.look(tq + 1.0, slump=0.7, pitch=-0.25, gy=-0.4, open=0.0, worry=0.8, smile=-0.5)
            a.quit, a.beat = tq, i
            a.walk(a.x + (9.5 if i > 1 else -9.5), tq + 0.95, step=0.54, tstep=0.44)
        self.new = [(A('crew2', -7.4, 1.6, 0.8), 1.65), (A('crew1', -9.0, 4.2, 0.8), 1.70)]
        self.new[0][0].walk(-0.4, T_25 - 0.2, step=0.44, tstep=0.40)
        self.new[1][0].walk(-3.2, T_25 + 0.2, step=0.44, tstep=0.40)

    @staticmethod
    def swing(t, i):
        """0 on the nail, 1 at the top of the swing. It lands at 0.73 of each beat, where its sound is."""
        ph = (t * 1.9 + 0.31 * i) % 1.0
        return ss(ph / 0.55) if ph < 0.55 else 1 - ein((ph - 0.55) / 0.18, 2.0) if ph < 0.73 else 0.0

    @staticmethod
    def strike(a, po, sw, u, y=0.40):
        """The near arm with a hammer: elbow in front of the ribs, the fist up by the ear and down onto the nail."""
        po = dict(po, arms=dict(po['arms']))
        px, py = po['pelvis'][:2]
        d = 1 if po['h'] >= 0 else -1
        a.reach(po, 'near', px + d * lerp(0.44, 0.36, sw), py + lerp(y, y + 0.25, sw), u, (-0.55 * d, -0.85),
                dict(z=-0.20, bz=-0.30, hand=(d * lerp(0.98, 0.42, sw), lerp(-0.12, 0.90, sw), 0.0), palm=(0.0, 0.0, 1.0), curl=0.95, spread=0.0))
        po['lean'] = po.get('lean', 0.0) + u * (0.05 - 0.05 * sw)
        return po

    def worker(self, a, t, z, L, rim, ham):
        """One of the crew; those with a hammer drive nails until the crash, then let it hang and carry it off the site."""
        po, held = a.pose(t), None
        if ham:
            u = 1 - ss((t - a.quit) / 0.45)
            if u > 0:
                po = self.strike(a, po, self.swing(min(t, a.quit), a.beat), u)
            else:                                                                                   # it hangs from the fist
                po = dict(po, arms=dict(po['arms']))
                s = a.side(po)
                po['arms'][s] = dict(po['arms'][s], curl=0.95, spread=0.0)
            held = {'near': lambda wd, F, S, p, s: duo.hammer(wd, F, S, p, s, tip=0.95 * (1 - u), L=L)}
        a.draw(self, t, z, light=L, rim=rim, po=po, held=held)

    def timber(self):
        """A framed house: plates, studs, a doorway, rafters. 4 m wide, 3.2 high."""
        th = self.th

        def bar(S, a, b, wd, col):
            A, B = S.proj(*a), S.proj(*b)
            L = math.hypot(B[0] - A[0], B[1] - A[1])
            nx, ny = -(B[1] - A[1]) / L * wd * S.ppm / 2, (B[0] - A[0]) / L * wd * S.ppm / 2
            p = poly([(A[0] + nx, A[1] + ny), (B[0] + nx, B[1] + ny), (B[0] - nx, B[1] - ny), (A[0] - nx, A[1] - ny)])
            S.c.drawPath(p, th.paper(col, tile_px=150))
            S.edge(S.c, p, a=0.65)
        dk = tuple(int(0.62 * v) for v in WOOD)

        def fr(S):
            for x in np.linspace(-1.75, 1.75, 6):                                   # the far wall, darker
                bar(S, (x + 0.18, 0.15), (x + 0.18, 2.05), 0.09, dk)
            bar(S, (-1.8, 2.08), (2.15, 2.08), 0.10, dk)
            for x in (-1.95, -1.35, -0.65, 0.65, 1.35, 1.95):
                bar(S, (x, 0.05), (x, 1.92), 0.115, WOOD)
            bar(S, (-0.65, 1.45), (0.65, 1.45), 0.13, WOOD)
            bar(S, (-1.95, 0.35), (-1.35, 1.75), 0.09, WOOD)
            bar(S, (1.95, 0.35), (1.35, 1.75), 0.09, WOOD)
            for x in (-1.3, 0.0, 1.3):
                bar(S, (x, 1.95), (x, 1.95 + (2.15 - abs(x)) * 0.55), 0.08, dk)
            bar(S, (-2.15, 1.90), (0.0, 3.10), 0.13, WOOD)
            bar(S, (2.15, 1.90), (0.0, 3.10), 0.13, WOOD)
            bar(S, (-2.05, 1.95), (2.05, 1.95), 0.14, WOOD)
            bar(S, (-2.05, 0.06), (2.05, 0.06), 0.14, WOOD)

        def third(S):                                                               # what 0.3 or 0.4 of a frame is: one wall, begun
            bar(S, (-2.05, 0.06), (2.05, 0.06), 0.14, WOOD)
            for x in (-1.95, -1.35, -0.65):
                bar(S, (x, 0.05), (x, 1.92), 0.115, WOOD)
            bar(S, (-2.05, 1.95), (-0.55, 1.95), 0.14, WOOD)
            bar(S, (-1.95, 0.35), (-1.35, 1.75), 0.09, WOOD)
        pp = 190 * self.k
        return self.pic('fr', (-2.4, 2.5, -0.1, 3.3), fr, pp, sh=0.05), self.pic('fr3', (-2.4, 2.5, -0.1, 3.3), third, pp, sh=0.05)

    def slab(self, x, z, s, a=1.0):
        q = self.th.quad([(x - 2.3 * s, 0, z + 0.9 * s), (x + 2.3 * s, 0, z + 0.9 * s), (x + 2.35 * s, 0, z - 0.5 * s), (x - 2.35 * s, 0, z - 0.5 * s)])
        self.th.sheet(lambda c: c.drawPath(q, self.th.paper((150, 146, 136), tile_px=260)), light=self.F, gain=0.95, box=bounds([(q.getBounds().left(), q.getBounds().top()), (q.getBounds().right(), q.getBounds().bottom())], 3))

    def crane(self, x, z, t, run):
        """A tower crane over the site; run: 1 working, 0 stopped."""
        h, th = 9.6, self.th
        ph = run
        arm = 6.6 * math.cos(0.35 * ph + 0.10)
        col = (232, 170, 44)

        def d(c, X, s):
            p = th.paper(col, tile_px=160)
            p.setStyle(skia.Paint.kStroke_Style)
            p.setStrokeWidth(0.10 * s)
            q = th.paper(col, tile_px=160)
            q.setStyle(skia.Paint.kStroke_Style)
            q.setStrokeWidth(0.045 * s)
            for sx in (-0.22, 0.22):
                c.drawLine(*X(x + sx, 0), *X(x + sx, h), p)
            n = 16
            for i in range(n):
                sg = 1 if i % 2 else -1
                c.drawLine(*X(x - 0.22 * sg, h * i / n), *X(x + 0.22 * sg, h * (i + 1) / n), q)
            for yy in (h, h + 0.42):
                c.drawLine(*X(x - 2.0, yy), *X(x + (arm if yy == h else arm * 0.86), yy), p)
            m = 14
            for i in range(m):
                a, b = x - 2.0 + (arm * 0.86 + 2.0) * i / m, x - 2.0 + (arm * 0.86 + 2.0) * (i + 1) / m
                c.drawLine(*X(a, h if i % 2 else h + 0.42), *X(b, h + 0.42 if i % 2 else h), q)
            c.drawLine(*X(x, h + 1.5), *X(x + arm * 0.8, h + 0.42), q)
            c.drawLine(*X(x, h + 1.5), *X(x - 1.9, h + 0.42), q)
            c.drawLine(*X(x, h), *X(x, h + 1.5), p)
            c.drawRect(skia.Rect.MakeLTRB(*X(x - 2.2, h + 0.1), *X(x - 1.4, h - 0.75)), th.paper((120, 116, 108), tile_px=160))
            hx = x + arm * 0.72
            hy = 5.6 + 1.2 * math.sin(0.9 * ph + 1.0)
            c.drawLine(*X(hx, h), *X(hx, hy + 0.5), q)
            c.drawLine(*X(hx, hy + 0.5), *X(hx - 0.7, hy), q)
            c.drawLine(*X(hx, hy + 0.5), *X(hx + 0.7, hy), q)
            for i in range(3):
                c.drawRect(skia.Rect.MakeLTRB(*X(hx - 1.0, hy - 0.10 * i), *X(hx + 1.0, hy - 0.10 * i - 0.08)), th.paper(WOOD, tile_px=140))
        self.card(z, d, (x - 2.6, x + 7.2, -0.1, h + 1.7), gain=0.9)

    def up(self, i, t):
        """How far frame i stands (0 lying, 1 up), and whether it is there at all."""
        v = back_out((t - UP[i]) / 0.42, 1.5) if t > UP[i] else 0.0
        if i >= 4 and t > T_CRASH:                                                    # the crash: from the back of the site to the front
            tf = T_CRASH + 0.10 + 0.20 * (16 - i)
            v *= 1 - ein(clamp((t - tf) / 0.40), 2.2)
        if 4 <= i < 9 and t > T_25:
            v = max(v, back_out((t - T_25 - 0.75 - 0.36 * (i - 4)) / 0.42, 1.5) if t > T_25 + 0.75 + 0.36 * (i - 4) else 0.0)
        return v

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(CUT, (-3.9, 1.95, -4.9), 0.92, 0.385), (659.9, (-3.7, 2.0, -5.1), 0.92, 0.385, 'lin'), (663.2, (0.0, 5.4, -12.0), 0.92, 0.185), (T_11, (0.0, 5.4, -11.8), 0.92, 0.182, 'lin'),
                              (T_430 + 0.8, (0.0, 5.2, -11.2), 0.92, 0.180), (T_25, (0.0, 5.2, -11.1), 0.92, 0.180, 'lin'), (683.8, (0.0, 5.4, -11.9), 0.92, 0.185)], t))
        u = ss((t - T_CRASH + 0.4) / 2.0)
        E = self.era('2005', '2011', u) if t < T_25 - 0.6 else self.era('2011', '2025', ss((t - T_25 + 0.6) / 1.4))
        self.sky(E, sun=0.72, t=t)
        self.hills(E)
        self.field(E, [(0, 0.5, 5.0, 8.0, tuple(0.20 * (1 - u) * v for v in GOLD))], g=1.05)
        dirt = tuple(int(lerp(a, b, u if t < T_25 else 1 - 0.5 * ss((t - T_25) / 1.4))) for a, b in zip((170, 138, 98), (112, 108, 98)))
        self.ground(E, walk=None, lawn=dirt)
        for z in (5.2, 9.8):                                                           # the site's roads
            q = self.th.quad([(-30, 0, z + 0.7), (30, 0, z + 0.7), (30, 0, z - 0.6), (-30, 0, z - 0.6)])
            self.th.sheet(lambda c: c.drawPath(q, self.th.paper(tuple(int(v * 0.82) for v in dirt), tile_px=300)), light=self.F)
        for x, z, h, sd in ((-15.5, 15, 5.0, 3), (-9.0, 16.5, 4.2, 8), (9.5, 16.5, 4.6, 5), (16.0, 15.0, 5.2, 12)):
            self.tree('s%d' % sd, x, z, h, sd, t, E, g=0.8)
        run = min(t, T_CRASH + 0.6) - 656 if t < T_25 else T_CRASH + 0.6 - 656 + (t - T_25)
        self.crane(-7.9, 14.0, t, run * 0.8)
        full, third = self.timber()
        ghost = ss((t - T_45 + 0.2) / 0.8)
        order = sorted(range(17), key=lambda i: -SLOTS[i][0])
        drew = set()
        for i in order:
            z, x = SLOTS[i]
            for a, za in ([(a, za) for a, za, *_ in self.crew] + self.new):
                if za > z and id(a) not in drew:
                    drew.add(id(a))
            self.slab(x, z, 0.5)
            v = self.up(i, t)
            part = (i == 4 and T_CRASH + 2.0 < t < T_25 + 0.7) or (i == 9 and t > T_25 + 2.6)
            if part:
                e = 1.0 if i == 4 else back_out((t - T_25 - 2.6) / 0.42, 1.5)
                self.lay(third, z, x=x, s=0.5, sy=max(0.03, e), light=self.F, gain=1.15, drop=(0.05, -0.02))
            elif v > 0.02:
                if i == 1 and t < UP[1] + 0.42:
                    self.lay(third, z, x=x, s=0.5, sy=1.0, light=self.F, gain=1.15, drop=(0.05, -0.02))
                self.lay(full, z, x=x, s=0.5, sy=max(0.03, v), light=self.F, gain=1.15, drop=(0.05, -0.02))
            elif i == 1:                                                               # its first wall is being nailed as we arrive
                self.lay(third, z, x=x, s=0.5, sy=1.0, light=self.F, gain=1.15, drop=(0.05, -0.02))
            elif t > UP[i]:                                                            # what is left lying on the slab
                self.lay(full, z, x=x, s=0.5, sy=0.07, light=self.F, gain=0.75, drop=(0.03, -0.01))
            if ghost > 0 and i >= 9 and not part:
                g = ghost * ss((t - T_45 - 0.06 * (i - 9)) / 0.3)
                self.outline(x, z, 0.5, g)
        L = tuple(lerp(a, b, u) for a, b in zip((1.0, 0.90, 0.76), (0.66, 0.70, 0.76)))
        for a, z, ham in sorted(self.crew, key=lambda r: -r[1]):
            if t < T_CRASH + 7:
                self.worker(a, t, z, L, 0.6 * (1 - u) + 0.1, ham)
        if t > T_25 - 0.3:
            for a, z in self.new:
                a.draw(self, t, z, light=(0.90, 0.88, 0.80), rim=0.6)
        # the count
        if t < T_CRASH - 0.3:
            self.board(0.760, 0.175, 0.40, 0.245, [('1.7 MILLION', 0.100, STEN, AMBER, 1.1, 0.40), ('SINGLE-FAMILY STARTS  \u00b7  2005', 0.030, INTER, CREAM, 0.9, 0.80)], d=t - T_17 + 0.30, on=t - T_17, out=t - T_CRASH + 0.66)
        elif t < T_25 - 0.1:
            self.board(0.760, 0.175, 0.40, 0.245, [('430,000', 0.100, STEN, CORAL, 1.15, 0.40), ('SINGLE-FAMILY STARTS  \u00b7  2011', 0.030, INTER, CREAM, 0.9, 0.80)], d=t - T_430 + 0.35, on=t - T_430, out=t - T_25 + 0.46)
            self.print(0.235, 0.225, 0.34, 0.110, [('DOWN THREE-QUARTERS', 0.047, STEN, RED, 0.5)], d=t - T_DOWN + 0.1, up=0.4, threads=True, out=t - T_25 + 0.46)
        else:
            self.board(0.760, 0.175, 0.40, 0.245, [('940,000', 0.100, STEN, TEAL, 1.1, 0.40), ('SINGLE-FAMILY STARTS  \u00b7  2025', 0.030, INTER, CREAM, 0.9, 0.80)], d=t - T_940 + 0.35, on=t - T_940)
            self.print(0.235, 0.225, 0.34, 0.110, [('45% BELOW THE PEAK', 0.047, STEN, RED, 0.5)], d=t - T_45 + 0.1, up=0.4, threads=True)
        if 660.6 < t < T_CRASH:
            self.print(0.190, 0.200, 0.30, 0.100, [('1 FRAME = 100,000 HOMES', 0.034, INTER, INK, 0.5)], d=t - 660.6, slide=-0.4, out=t - T_CRASH + 0.36)
        return self.done(f)

    def outline(self, x, z, s, a):
        th = self.th
        Q = lambda u, v: th.proj(x + u * s, v * s, z)
        p = poly([Q(-2.0, 0.05), Q(-2.0, 1.9), Q(-2.2, 1.9), Q(0, 3.1), Q(2.2, 1.9), Q(2.0, 1.9), Q(2.0, 0.05)])

        def d(c):
            q = th.flat((1, 1, 1), 1.0, stroke=3.6 * self.k)
            q.setPathEffect(skia.DashPathEffect.Make([13 * self.k, 9 * self.k], 0))
            c.drawPath(p, q)
        th.lamp(d, bounds([Q(-2.3, 3.2), Q(2.3, 0)], 6), CORAL, gain=0.95 * a, soft=5.0, softgain=0.15)


class Scene:
    def __init__(self, W=1920, H=1080):
        self.WH, self.a, self.b = (W, H), None, None

    def frame(self, f):
        if f / FPS < CUT:
            self.a = self.a or Causes(*self.WH)
            return self.a.frame(f)
        self.b = self.b or Site(*self.WH)
        return self.b.frame(f)


TAG = [(648.4, CUT - 0.1, 'ILLUSTRATION', 'How much evidence stands behind each answer'),
       (CUT + 0.3, 683.7, 'MEASURED', 'Single-family housing starts  \u00b7  Census')]

if __name__ == '__main__':
    main(Scene, F0, F1, TAG)
