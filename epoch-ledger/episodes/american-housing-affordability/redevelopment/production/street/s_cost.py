#!/usr/bin/env python3
"""Chapter 5, building costs, land and zoning (film 718.6 to 757.4 s, frames 21558 to 22722).

718  A builder beside a stack of lumber: ten boards in 2020, 14.2 in 2025 (+42%), to scale. The mark the house has to
     sell for climbs past the mark buyers can pay. Where it does, the lights go out and the site stops.
739  One lot and a rule on a post. The homes that could stand here are only outlines. Seasons go by on an application.
752  Two boards that stay blank: no national measure, so no number.
"""
from world import *                                                                                      # noqa: F401,F403
from s_site import Site, WOOD

F0, F1 = 21558, 22722
D1, D2, D3, D4 = ['c5_05.%d' % i for i in (1, 2, 3, 4)]
T_MAT, T_42, T_2025, T_BE, T_CANT, T_STALL = w(D1, 'materials'), w(D1, '42'), w(D1, '2025'), w(D2, 'break'), w(D2, "can't"), w(D2, 'stall')
T_LAND, T_ZON, T_HOW, T_LOT, T_APP, T_YRS, T_FEW, T_WANT, T_LIVE = w(D3, 'land'), w(D3, 'zoning'), w(D3, 'how'), w(D3, 'lot'), w(D3, 'approvals'), w(D3, 'years'), w(D3, 'fewer'), w(D3, 'want'), w(D3, 'live')
T_NEI, T_SIZE = w(D4, 'national'), w(D4, 'size')
CUT = w(D3) - 0.15


class Cost(World):
    def __init__(self, W, H):
        super().__init__(W, H)
        b = self.b = Actor('builder', -3.15, 3.9, yaw=0.55)
        b.look(718, yaw=0.60, smile=0.15, gx=0.35, pitch=-0.05, gy=-0.1)
        b.look(T_MAT, yaw=0.72, pitch=0.06, gy=0.1, brow=0.3)
        b.look(T_42, brow=0.85, open=0.25, pitch=0.12, gy=0.3, worry=0.35, smile=-0.1)
        b.look(w(D2, 'raise') - 0.3, yaw=0.85, open=0.0, pitch=0.18, gy=0.4, gx=0.5, brow=0.4, worry=0.5)
        b.look(T_CANT, worry=0.85, smile=-0.4)
        b.look(T_STALL, pitch=-0.22, gy=-0.5, slump=0.6)

        def clip(t, po):
            px, py = po['pelvis']
            return (px + 0.33, py + 0.34, 1.0 - 0.75 * ss((t - T_STALL) / 0.6), (-0.4, -1.0))
        b.hands['near'] = clip

        def cfar(t, po):
            px, py = po['pelvis']
            return (px + 0.38, py + 0.24, 1.0 - 0.9 * ss((t - T_STALL) / 0.6), (0.4, -1.0))
        b.hands['far'] = cfar
        self.man, self.woman = Actor('man', 6.9, 2.0, yaw=-0.6), Actor('woman', 7.7, 4.4, yaw=-0.6)
        self.man.walk(4.62, 730.2, step=0.42, tstep=0.44)
        self.woman.walk(5.34, 730.3, step=0.40, tstep=0.44)
        for a, k in ((self.man, 0), (self.woman, 0.2)):
            a.look(725, yaw=-0.75, gx=-0.3, smile=0.3)
            a.look(T_BE + k, pitch=0.22, gy=0.45, gx=-0.4, brow=0.5, smile=0.0)
            a.look(T_CANT + 0.1 + k, worry=0.85, smile=-0.5, brow=0.3)

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(718.5, (-1.95, 1.50, -5.4), 0.92, 0.420), (T_MAT, (-1.75, 1.50, -5.6), 0.92, 0.420, 'lin'), (T_2025, (-1.70, 1.50, -5.4), 0.92, 0.420, 'lin'),
                              (w(D2, 'raise'), (0.95, 1.65, -8.5), 0.92, 0.478), (CUT, (0.95, 1.65, -8.2), 0.92, 0.478, 'lin')], t))
        off = ss((t - T_STALL + 0.05) / 0.35)
        E = self.era('2020', '2025', ss((t - 721) / 4))
        E = dict(E, amb=tuple(v * (1 - 0.30 * off) for v in E['amb']))
        self.sky(E, sun=0.6, t=t)
        self.hills(E)
        self.field(E, [(1.6, 1.4, 2.4, 2.6, tuple(0.70 * (1 - off) * v for v in GOLD)), (-2.0, 1.2, 0.2, 2.0, tuple(0.30 * (1 - 0.5 * off) * v for v in GOLD))])
        self.tree('a', -8.2, 7.5, 5.8, 5, t, E)
        self.tree('b', 8.2, 8.6, 5.4, 9, t, E)
        self.ground(E, walk=None, lawn=(142, 124, 96))
        Site.crane(self, 5.2, 13.0, t, min(t, T_STALL) * 0.7 - 500)
        full, third = Site.timber(self)
        # the house being built
        x, z = 1.55, 2.6
        q = self.th.quad([(x - 2.4, 0, z + 0.8), (x + 2.4, 0, z + 0.8), (x + 2.5, 0, z - 0.6), (x - 2.5, 0, z - 0.6)])
        self.th.sheet(lambda c: c.drawPath(q, self.th.paper((168, 164, 154), tile_px=260)), light=self.F, gain=0.95)
        self.lay(full, z, x=x, s=0.84, light=self.F, gain=1.15, drop=(0.06, -0.03))
        for i in range(4):                                                             # work lamps on the frame
            X, Y = self.th.proj(x - 1.5 + i, 1.62, z - 0.1)
            s = self.th.scale(z)
            g = (1 - off) * (0.9 + 0.1 * math.sin(3 * t + i)) if not 0.08 < t - T_STALL + 0.05 < 0.14 else 0.8
            self.th.glow(lambda c: c.drawCircle(X, Y, 0.045 * s, self.th.flat((1.0, 0.88, 0.62))), blur=0.5, gain=3.4 * g + 0.05, box=(X - 9, Y - 9, X + 9, Y + 9))
            self.th.glow(lambda c: c.drawCircle(X, Y, 0.20 * s, self.th.flat((1.0, 0.80, 0.50))), blur=0.13 * s, gain=1.1 * g, box=(X - 0.7 * s, Y - 0.7 * s, X + 0.7 * s, Y + 0.7 * s))
        self.stack(t)
        # the two marks
        a = ss((t - w(D2, 'raise') + 0.5) / 0.5)
        if a > 0:
            xp, zp = 4.02 - 0.75, 1.3
            self.rect(zp, xp - 0.06, xp + 0.06, 0, 3.75 * a, (214, 210, 196), tile=160)
            for i in range(1, 7):
                if 0.5 * i < 3.5 * a:
                    self.rect(zp - 0.01, xp - 0.06, xp + 0.02, 0.5 * i - 0.012, 0.5 * i + 0.012, (40, 40, 44), edge=0, shadow=None)
            hp = 2.22
            hb = lerp(1.62, 3.05, ss((t - w(D2, 'raise')) / (T_BE + 0.5 - w(D2, 'raise'))))
            hot = ss((t - T_CANT) / 0.3)
            self.mark(xp, zp - 0.03, hp, ('BUYERS', 'CAN PAY'), (54, 128, 132), 1, ss((t - T_BE - 0.5) / 0.35))
            self.mark(xp, zp - 0.03, hb, ('BREAK-EVEN', 'PRICE'), (198, 66, 42), -1, a)
            if hot > 0 and hb > hp:
                self.rail(zp - 0.05, [(xp, hp), (xp, hb)], 0.10 * hot, col=(236, 88, 52), gain=1.3)
        po = self.b.draw(self, t, 0.25, light=(1.0 - 0.25 * off, 0.90 - 0.2 * off, 0.76 - 0.1 * off), rim=0.75 * (1 - off) + 0.1)
        self.hat(self.b, po, 0.24, (1.0 - 0.25 * off, 0.92 - 0.2 * off, 0.8 - 0.1 * off))
        J = self.b.p.joints(po)
        wx, wy = J['wrist_near']

        def board(c, X, s):
            c.save()
            p0 = X(wx + 0.08, wy + 0.10)
            c.rotate(-18, *p0)
            r = skia.Rect.MakeXYWH(p0[0] - 0.13 * s, p0[1] - 0.17 * s, 0.26 * s, 0.34 * s)
            c.drawRect(r, self.th.paper((120, 82, 50), tile_px=160))
            r2 = skia.Rect.MakeXYWH(p0[0] - 0.11 * s, p0[1] - 0.14 * s, 0.22 * s, 0.29 * s)
            c.drawRect(r2, self.th.paper((240, 234, 216), tile_px=160))
            for i in range(5):
                c.drawLine(r2.left() + 0.02 * s, r2.top() + (0.05 + 0.045 * i) * s, r2.right() - (0.02 + 0.04 * (i % 2)) * s, r2.top() + (0.05 + 0.045 * i) * s, self.th.flat((0.2, 0.2, 0.2), 0.6, stroke=0.010 * s))
            c.restore()
        self.card(0.22, board, (wx - 0.3, wx + 0.5, wy - 0.3, wy + 0.5), light=1.0 - 0.2 * off)
        if t > 729:
            L = (0.94, 0.88, 0.78)
            self.woman.draw(self, t, 0.35, light=L, rim=0.6, side=-1)
            self.man.draw(self, t, 0.25, light=L, rim=0.6, side=-1)
        if off > 0:                                                                     # the site stops
            sw = 0.10 * math.exp(-2.2 * (t - T_STALL)) * math.sin(10 * (t - T_STALL))
            y = 1.05 + 2.8 * (1 - ein(clamp((t - T_STALL + 0.12) / 0.26), 2.0))

            def stop(c, X, s):
                c.save()
                c.rotate(math.degrees(sw), *X(x, y + 0.9))
                for u in (-0.5, 0.5):
                    c.drawLine(*X(x + u, y + 0.24), *X(x + u, y + 0.62), self.th.flat((0.3, 0.3, 0.3), 1, stroke=0.02 * s))
                p = skia.Path()
                p.addRoundRect(skia.Rect.MakeLTRB(*X(x - 0.80, y + 0.27), *X(x + 0.80, y - 0.27)), 0.03 * s, 0.03 * s)
                c.drawPath(p, self.th.paper((226, 172, 48), tile_px=220))
                self.th.edge(c, p, a=0.8)
                n, _ = self.th.text('ON HOLD', *X(x, y - 0.125), 0.26 * s, font=STEN, wght=800, track=0.04)
                c.drawPath(n, skia.Paint(AntiAlias=True, Color=skia.Color(*INK)))
                c.restore()
            self.card(z - 0.5, stop, (x - 1.2, x + 1.2, y - 0.5, y + 0.8), light=1.0)
        if t < w(D2, 'raise') - 0.4:
            self.board(0.775, 0.190, 0.40, 0.240, [('ABOUT +42%', 0.098, STEN, CORAL, 1.1, 0.40), ('RESIDENTIAL CONSTRUCTION MATERIALS', 0.028, INTER, CREAM, 0.9, 0.80)], d=t - T_42 + 0.30, on=t - T_42, out=t - w(D2, 'raise') + 0.76)
        return self.done(f)

    def mark(self, x, z, h, words, col, side, a):
        """A pointer on the pole, its label on one side."""
        if a <= 0.01:
            return
        wd, hh = 2.18, 0.37

        def d(c, X, s):
            u = side
            p = poly([X(x + 0.02 * u, h), X(x + 0.24 * u, h + hh), X(x + wd * u, h + hh), X(x + wd * u, h - hh), X(x + 0.24 * u, h - hh)])
            c.drawPath(p, self.th.paper(col, tile_px=220))
            self.th.edge(c, p, a=0.8)
        self.card(z, d, (x - wd - 0.05, x + wd + 0.05, h - hh - 0.04, h + hh + 0.04), light=0.98)
        cx = x + side * (0.24 + wd) / 2
        self.ink(words[0], cx, h + 0.050, z - 0.01, 0.232, (255, 246, 230), light=1.0)
        self.ink(words[1], cx, h - 0.280, z - 0.01, 0.232, (255, 246, 230), light=1.0)

    def stack(self, t):
        """Lumber: ten boards are the price in 2020; 14.2 are the price in 2025."""
        x, z, bh, wd = -1.45, 0.75, 0.088, 1.65
        self.shade(x, z, 0.95, 0.55, ry=0.06)
        n = 14.2
        for i in range(15):
            hh = bh if i < 14 else bh * 0.2
            t0 = 0 if i < 10 else T_42 - 1.35 + 0.30 * (i - 10)
            if t < t0 - 0.25:
                break
            y = i * bh + (1.4 * (1 - ein(clamp((t - t0 + 0.25) / 0.25), 1.8)) if i >= 10 else 0.0)
            o = 0.02 * math.sin(5.1 * i)
            extra = i >= 10

            def d(c, X, s, y=y, o=o, hh=hh, extra=extra):
                p = poly([X(x - wd / 2 + o, y), X(x + wd / 2 + o, y), X(x + wd / 2 + o, y + hh - 0.006), X(x - wd / 2 + o, y + hh - 0.006)])
                c.drawPath(p, self.th.paper((232, 128, 82) if extra else WOOD, tile_px=180, seed=i + 1))
                self.th.edge(c, p, a=0.7)
                if hh > 0.05:
                    for u in (-0.6, -0.1, 0.45):
                        c.drawLine(*X(x + u, y + 0.045), *X(x + u + 0.28, y + 0.05), self.th.flat((0.3, 0.18, 0.08), 0.35, stroke=0.007 * s))
            self.card(z - 0.002 * i, d, (x - wd / 2 - 0.05, x + wd / 2 + 0.05, y - 0.01, y + bh + 0.01), shadow=(0.01, 0.015, 0.02, 0.3), blur=(0.0, 5 * self.k) if extra and t < t0 - 0.03 else 0.0)
        a = ss((t - T_MAT + 0.8) / 0.4)
        for nn, lab, col, t1 in ((10, '2020', (236, 226, 202), T_MAT - 0.8), (14.2, '2025', (226, 104, 74), T_42 + 0.05)):
            aa = ss((t - t1) / 0.35)
            if aa > 0.02:
                yy = nn * bh
                self.rail(z - 0.05, [(x + wd / 2 + 0.05, yy), (x + wd / 2 + 0.28, yy)], 0.018, col=col, gain=1.1)
                self.rect(z - 0.06, x + wd / 2 + 0.28, x + wd / 2 + 0.92, yy - 0.12, yy + 0.12, col, r=0.02, light=0.97)
                self.ink(lab, x + wd / 2 + 0.60, yy - 0.065, z - 0.07, 0.13, INK if nn == 10 else (255, 246, 230), light=1.0, a=aa)


SEAS = [dict(tree=(56, 96, 58), lawn=(84, 116, 66), snow=0.0), dict(tree=(178, 108, 44), lawn=(116, 112, 62), snow=0.0), dict(tree=None, lawn=(188, 196, 200), snow=1.0), dict(tree=(120, 148, 84), lawn=(98, 128, 78), snow=0.0)]


class Zone(World):
    def __init__(self, W, H):
        super().__init__(W, H)
        a = self.a = Actor('single_w', 5.2, 1.2, yaw=-0.6)
        a.walk(3.20, 739.4, step=0.40, tstep=0.44)
        b = self.b = Actor('single_m', 6.2, 3.1, yaw=-0.6)
        b.walk(3.92, 739.6, step=0.42, tstep=0.44)
        for q, k in ((a, 0.0), (b, 0.2)):
            q.look(735, yaw=-0.75, gx=-0.3, smile=0.35)
            q.look(T_HOW + 0.4 + k, pitch=0.10, gy=0.25, brow=0.5, open=0.1)
            q.look(T_APP + k, open=0.0, smile=-0.05, pitch=0.0, worry=0.3)
            q.look(T_YRS + 0.4 + k, slump=0.5, worry=0.6, smile=-0.35, pitch=-0.08, gy=-0.2)
            q.look(T_NEI - 0.5 + k, pitch=0.22, gy=0.45, slump=0.1, smile=0.0, worry=0.2, yaw=-0.45)

    def season(self, t):
        """Four seasons a year; they turn faster while the approval waits."""
        v = max(0.0, (t - T_APP + 0.15) / 0.40)
        v = min(v, 8.0)
        i = int(v)
        return i % 4, (i + 1) % 4, ss((v - i - 0.35) / 0.65), min(3, 1 + i // 4 + (1 if v >= 8 else 0))

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(CUT, (0.35, 1.60, -7.6), 0.92, 0.470), (T_APP, (0.45, 1.60, -7.2), 0.92, 0.465, 'lin'), (757.5, (0.50, 1.62, -7.3), 0.92, 0.470, 'lin')], t))
        E = dict(self.era('2020'))
        i, j, u, yr = self.season(t)
        A, B = SEAS[i], SEAS[j]
        E['lawn'] = tuple(int(lerp(p, q, u)) for p, q in zip(A['lawn'], B['lawn']))
        sn = lerp(A['snow'], B['snow'], u)
        E['amb'] = tuple(v * (1 + 0.10 * sn) for v in E['amb'])
        nt = ss((t - T_NEI + 1.2) / 1.2)
        E['amb'] = tuple(v * (1 - 0.35 * nt) for v in E['amb'])
        self.sky(E, sun=0.35, t=t)
        self.hills(E)
        gh = ss((t - T_HOW) / 0.4) * (1 - 0.55 * ss((t - T_LOT - 0.3) / 0.5))
        self.field(E, [(-4.3, 1.0, 3.6, 2.2, (0.55 * (1 - 0.5 * nt), 0.38 * (1 - 0.5 * nt), 0.20)), (3.6, 1.2, 0.2, 1.7, (0.24, 0.17, 0.10))])
        self.skyline(t)
        for k_, x, z, h, sd in (('a', -6.7, 6.2, 5.2, 5), ('b', 7.6, 7.6, 5.4, 9)):
            for S, al in ((A, 1 - u), (B, u)):
                if S['tree'] and al > 0.5:
                    self.tree(k_, x, z, h, sd, t, E, col=S['tree'])
                elif S['tree'] is None and al > 0.5:
                    self.tree(k_, x, z, h, sd, t, E, bare=True)
        self.ground(E, walk=(1.0, -5.0))
        self.house('z', -4.3, 4.6, 'white', s=0.30, t=t, ppm=190)
        self.fence(2.6, -14, 14, gaps=[(-4.6, -3.7), (-0.9, 14)], h=0.62)
        # the homes that could stand on the same land
        for k_, x in enumerate((0.55, 2.95, 5.35)):
            a = ss((t - T_HOW - 0.28 * k_) / 0.35)
            pulse = 0.75 + 0.25 * math.sin(3 * t + k_)
            self.ghost(x, 4.6, 0.205, w=5.0, a=a * (0.95 * pulse if t < T_LOT + 0.5 else 0.42), col=CREAM if t < T_LOT + 0.5 else CORAL)
        # the rule
        d = t - T_ZON + 0.2
        if d > 0:
            y = 0.0 if d > 0.4 else -1.9 * (1 - back_out(d / 0.4))
            self.shade(-1.75, 1.35, 0.2, 0.4)
            for xp in (-2.55, -0.95):
                self.rect(1.36, xp - 0.05, xp + 0.05, max(0, 0.0), max(0.02, 2.05 + y), (150, 112, 74), tile=160)
            if y > -0.9:
                self.rect(1.33, -2.80, -0.70, 1.10 + y, 2.12 + y, (236, 226, 202), r=0.03, light=0.96)
                self.ink('ZONING', -1.75, 1.83 + y, 1.32, 0.17, RED, light=1.0)
                self.ink('1 HOUSE', -1.75, 1.50 + y, 1.32, 0.235, INK, light=1.0)
                self.ink('PER LOT', -1.75, 1.20 + y, 1.32, 0.205, INK, light=1.0)
        # the application on the fence
        a = ss((t - T_APP + 0.3) / 0.35)
        if a > 0 and t < T_NEI - 0.1:
            self.print(0.765, 0.205, 0.38, 0.215, [('APPROVAL', 0.046, STEN, INK, 0.24), ('STILL PENDING', 0.034, INTER, RED, 0.52), ('YEAR %d' % yr, 0.050, STEN, INK, 0.82)], d=t - T_APP + 0.3, up=0.45, threads=True, a=1 - ss((t - T_NEI + 0.5) / 0.35))
        L = tuple(v * (1 - 0.18 * nt) for v in (0.94, 0.88, 0.80))
        self.b.draw(self, t, 0.12, light=L, rim=0.6, side=-1)
        self.a.draw(self, t, 0.0, light=L, rim=0.6, side=-1)
        if sn > 0.05:
            self.snow(t, sn)
        if t > T_NEI - 0.25:
            for x, a_, t0 in ((0.300, 'LAND', T_NEI), (0.720, 'ZONING', T_NEI + 0.35)):
                self.board(x, 0.243, 0.36, 0.215, [(a_, 0.046, STEN, CREAM, 0.95, 0.20), ('- - - - -', 0.040, STEN, CORAL, 0.55, 0.52, 0.10), ('NO NATIONAL MEASURE', 0.029, INTER, CREAM, 0.9, 0.84)], d=t - t0 + 0.2, on=t - t0 - 0.1)
        return self.done(f)

    def skyline(self, t):
        """The town where people want to live, behind the lot."""
        def d(S):
            r = Rng(12)
            x = -13.0
            while x < 13:
                wd, h = r.u(0.9, 1.9), r.u(1.6, 5.4) * (1 - 0.35 * abs(x - 2) / 13)
                S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(x, h), *S.proj(x + wd, -1)), self.th.paper((86, 100, 122), tile_px=260))
                yy = h - 0.35
                while yy > 0.4:
                    for i in range(int(wd / 0.34)):
                        if r.u(0, 1) < 0.42:
                            S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(x + 0.12 + 0.34 * i, yy), *S.proj(x + 0.28 + 0.34 * i, yy - 0.18)), self.th.flat((1.0, 0.82, 0.50), 0.95))
                    yy -= 0.38
                x += wd + r.u(0.0, 0.3)
        self.lay(self.pic('sky', (-13.5, 15.5, -1, 6), d, 60 * self.k), 15.0, light=self.F, gain=1.0, shadow=0)

    def snow(self, t, a):
        r = Rng(33)
        W, H, k = self.W, self.H, self.k

        def d(c):
            p = skia.Paint(AntiAlias=True)
            for _ in range(150):
                x, v, s, ph = r.u(0, W), r.u(120, 260), r.u(1.6, 4.2), r.u(0, H)
                y = (ph + v * k * 1.4 * t) % H
                p.setColor4f(skia.Color4f(0.8, 0.84, 0.88, 1))
                c.drawCircle(x + 12 * k * math.sin(t * 1.3 + ph), y, s * k, p)
        self.th.glow(d, gain=0.8 * a)


class Scene:
    def __init__(self, W=1920, H=1080):
        self.WH, self.s = (W, H), {}

    def frame(self, f):
        K = Cost if f / FPS < CUT else Zone
        if K not in self.s:
            self.s = {K: K(*self.WH)}
        return self.s[K].frame(f)


TAG = [(718.9, w(D2, 'raise') - 0.5, 'MEASURED', 'Residential construction inputs  \u00b7  PPI  \u00b7  BLS'),
       (w(D2, 'raise') - 0.2, CUT - 0.1, 'ILLUSTRATION', 'How higher costs can stop a project'),
       (CUT + 0.1, T_NEI - 0.4, 'ILLUSTRATION', 'How rules can limit building'),
       (T_NEI - 0.2, 757.3, 'MEASURED', 'What could not be measured')]

if __name__ == '__main__':
    main(Scene, F0, F1, TAG)
