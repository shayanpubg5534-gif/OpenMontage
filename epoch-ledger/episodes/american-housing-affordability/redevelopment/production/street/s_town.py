#!/usr/bin/env python3
"""Chapter 5, the large investors (film 757.4 to 859.6 s, frames 22723 to 25788).

757  A street of rental houses with one owner's light in the windows; then the same street in late 2011, dark, with
     foreclosure signs, and a buyer who takes the houses one after another.
777  A town of 100 houses. The sign over it says which houses they are, and it changes with every figure: single-family
     rentals in the whole country (3 lit), in Atlanta in 2022 (a quarter, together), in six metro areas in 2024 (4 to 22),
     and then all single-family homes (no more than 3).
823  Two sides of what GAO found: prices and rents where they concentrated; a boarded house brought back.
842  The gap before them: a house on 2.7 years of income in 1970 and 4.6 in 2008.
"""
from world import *                                                                                      # noqa: F401,F403

F0, F1 = 22723, 25788
V1, V2, V3, V4 = ['c5_06.%d' % i for i in (1, 2, 3, 4)]
M1, M2, M3 = ['c5_07.%d' % i for i in (1, 2, 3)]
G1, G2, H1, H2 = 'c5_08.1', 'c5_08.2', 'c5_09.1', 'c5_09.2'
T_GAO, T_NONE, T_THOU, T_FORE, T_BULK, T_JUNE = w(V2), w(V2, 'none'), w(V2, 'thousand'), w(V3, 'foreclosure'), w(V3, 'buying'), w(V4)
T_32, T_450, T_3 = w(V4, '32'), w(V4, '450'), w(V4, '3%')
T_CLU, T_ATL, T_QUA, T_OVER, T_SIX, T_4, T_22, T_ALL, T_ALL3, T_FELL = w(M1, 'cluster'), w(M2, 'atlanta'), w(M2, 'quarter'), w(M2, 'overstated'), w(M3, 'six'), w(M3, 'four'), w(M3, '22'), w(M3, 'no'), w(M3, '3%'), w(M3, 'holdings')
T_MAY, T_HIGH, T_MOST, T_HELP, T_STAB, T_20s = w(G1, 'may'), w(G1, 'higher'), w(G1, 'mostly'), w(G1, 'helping'), w(G1, 'stabilize'), w(G2, "doesn't")
T_NAT, T_2008, T_46 = w(H2), w(H2, '2008'), w(H2, '4.6')
TA, TB = T_ATL - 0.30, T_ALL - 0.35
C1, C2, C3 = T_JUNE - 0.20, w(G1) - 0.20, w(H1) - 0.20
CY = (0.16, 0.80, 0.92)
HX = [-4.95, -1.65, 1.65, 4.95]


class Row(World):
    """Four houses on one street, today and in late 2011."""

    def __init__(self, W, H):
        super().__init__(W, H)
        a = self.a = Actor('p4', -6.6, 1.7, yaw=0.7)
        a.walk(6.5, T_FORE - 1.3, step=0.66, tstep=0.33)
        a.look(700, yaw=0.85, body=0.8, gx=0.4, smile=0.1)
        self.pas = [772.8667, 773.9, 774.9333, 775.9667]                                            # each house changes hands as he passes it, on its sound
        self.m, self.k_ = Actor('p3', -0.35, 0.8, yaw=0.5), Actor('p1', 0.50, 2.6, yaw=-0.5)
        for q, y in ((self.m, 0.35), (self.k_, -0.35)):
            q.look(700, yaw=y, pitch=0.05, smile=0.1)

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(757.3, (0.0, 1.60, -7.4), 0.92, 0.450), (T_GAO, (0.0, 1.60, -7.0), 0.92, 0.445, 'lin'), (C1, (0.35, 1.60, -7.2), 0.92, 0.450, 'lin')], t))
        back = ss((t - T_GAO + 0.2) / 1.1)
        E = self.era('2025', '2011', back)
        E = dict(E, amb=tuple(v * lerp(0.62, 0.86, back) for v in E['amb']), sky=[tuple(v * lerp(0.6, 1.0, back) for v in s) for s in E['sky']])
        self.sky(E, sun=0.5, t=t)
        self.hills(E, 0.85)
        own = [max(1 - ss((t - T_GAO + 0.1 - 0.16 * i) / 0.25), ss((t - self.pas[i] - 0.25) / 0.2)) for i in range(4)]
        self.field(E, [(x, 1.0, 3.6, 2.2, tuple(0.60 * own[i] * v for v in CY)) for i, x in enumerate(HX)] + [(0, 1.2, 0, 3.5, (0.22, 0.20, 0.17))])
        for k, (x, h) in enumerate(((-8.8, 4.6), (-4.2, 3.9), (0.0, 4.3), (4.3, 4.0), (8.8, 4.6))):
            leaf = ss((back - 0.30) / 0.40) if k % 2 == 0 else 0.0              # two of them lose their leaves as the light turns to 2011
            if leaf > 0:                                                       # the branches first, behind the leaves, then the leaves dissolve off them
                with self.fade(leaf / 0.35):
                    self.tree('r%d' % k, x, 8.0, h, 3 + 4 * k, t, E, bare=True)
            if leaf < 1:
                with self.fade(1 - leaf):
                    self.tree('r%d' % k, x, 8.0, h, 3 + 4 * k, t, E)
        self.ground(E, walk=(1.0, -5.0), paths=[((x, 4.0), (x, 0.9), 0.3) for x in HX])
        for i, x in enumerate(HX):
            self.house('q%d' % i, x, 4.6, ('sage', 'grey', 'rose', 'white')[i], s=0.27, t=t, win=(0, 0), lit=0.0, ppm=190, gain=lerp(0.8, 1.0, own[i]))
            self.cyan(x, 4.6, 0.27, own[i], t)
            fo = back * (1 - ss((t - self.pas[i]) / 0.2))
            self.sale(x * 0.80 - 0.62, 2.0, t, s=0.72, words=('FORE-', 'CLOSURE') if own[i] < 0.5 else ('FOR', 'RENT'), face=(116, 60, 44) if own[i] < 0.5 else (36, 112, 128), lit=0.35 * own[i])
        if t < T_GAO + 0.35:                                                   # the years run back, and the two of them are not there yet
            with self.fade(1 - ss((t - T_GAO + 0.10) / 0.42)):
                for q in (self.m, self.k_):
                    q.draw(self, t, 0.1, light=(0.72, 0.84, 0.88), rim=0.4)
        if T_FORE - 1 < t:
            a = self.a
            po = a.pose(t)
            po = dict(po, arms=dict(po['arms']))
            sway = math.sin(math.pi * (t - a.walks[0].t0) / a.walks[0].T)
            a.reach(po, 'near', po['pelvis'][0] + 0.31, po['pelvis'][1] + 0.24 + 0.012 * sway, 1.0, (-0.55, -0.9), dict(z=-0.19, bz=-0.30, hand=(0.92, 0.16, -0.10), palm=(0.10, -0.75, 0.65), curl=0.80, spread=0.05))

            def ring(c, X, s, wx, wy):                                                 # a ring of keys, one more for each house
                p = self.th.paper((226, 182, 92), tile_px=100)
                p.setStyle(skia.Paint.kStroke_Style)
                p.setStrokeWidth(0.020 * s)
                o = X(wx + 0.010 * sway, wy - 0.080)
                c.drawCircle(*o, 0.085 * s, p)
                n = 2 + 2 * sum(t > q for q in self.pas)
                for i in range(n):
                    an = math.pi * (0.15 + 0.7 * i / max(1, n - 1)) + 0.13 * math.sin(math.pi * (t - a.walks[0].t0) / a.walks[0].T - 0.8 + 0.25 * i)
                    a0 = (o[0] + 0.085 * s * math.cos(an), o[1] + 0.085 * s * math.sin(an))
                    a1 = (o[0] + 0.225 * s * math.cos(an), o[1] + 0.225 * s * math.sin(an))
                    p.setStrokeWidth(0.024 * s)
                    c.drawLine(*a0, *a1, p)
                    c.drawCircle(*a0, 0.018 * s, p)

            def keys(wd, F, S, p_, s_):                                                # over his fingers, under his thumb
                wr, d, n, _ = F.hand_frame(S, p_, s_)
                g = wr + d * 0.085 * F.k + n * 0.020
                self.card(g[2], lambda c, X, s: ring(c, X, s, g[0], g[1]), (g[0] - 0.4, g[0] + 0.4, g[1] - 0.45, g[1] + 0.1), light=1.0, shadow=(0.01, 0.015, 0.02, 0.3))
            a.draw(self, t, 0.25, light=(0.86, 0.84, 0.80), rim=0.7, po=po, held={'near': keys})
        if t < T_GAO - 0.1:
            self.board(0.700, 0.170, 0.46, 0.215, [('LARGE INVESTORS', 0.076, STEN, TEAL, 1.1, 0.37), ('OWNERS OF THOUSANDS OF RENTAL HOUSES', 0.028, INTER, CREAM, 0.9, 0.79)], d=t - w(V1, 'large') + 0.2, on=t - w(V1, 'large') - 0.1, out=t - T_GAO + 0.46)
        elif t < T_FORE - 0.1:
            self.board(0.700, 0.170, 0.46, 0.235, [('NONE', 0.090, STEN, CORAL, 1.1, 0.37), ('OWNED MORE THAN 1,000 HOMES  \u00b7  LATE 2011', 0.027, INTER, CREAM, 0.9, 0.80)], d=t - T_NONE + 0.3, on=t - T_NONE, out=t - T_FORE + 0.46)
        else:
            self.print(0.735, 0.170, 0.42, 0.115, [('FORECLOSED HOMES, BOUGHT IN BULK', 0.038, STEN, INK, 0.5)], d=t - T_BULK + 0.1, up=0.4, threads=True)
        return self.done(f)

    def cyan(self, x, z, s, a, t):
        """One owner's light, in a rental house's windows."""
        if a <= 0.02:
            return
        th = self.th
        sc = th.scale(z) * s
        for sg in (-1, 1):
            A, B = th.proj(x + (sg * C.WIN_X - 0.62) * s, 2.24 * s, z), th.proj(x + (sg * C.WIN_X + 0.62) * s, 1.0 * s, z)
            r = skia.Rect.MakeLTRB(A[0], A[1], B[0], B[1])
            th.glow(lambda c: c.drawRect(r, th.flat((0.20, 0.92, 1.0))), gain=1.15 * a, box=(A[0], A[1], B[0], B[1]))
            th.glow(lambda c: c.drawRect(r.makeOutset(0.25 * sc, 0.25 * sc), th.flat((0.10, 0.55, 0.62))), blur=0.35 * sc, gain=0.55 * a, box=(A[0] - 1.6 * sc, A[1] - 1.6 * sc, B[0] + 1.6 * sc, B[1] + 1.6 * sc))


NAT = [(1, 6), (2, 13), (4, 3)]                                                          # the three in the country
ATL = [(r, c) for r in range(5) for c in range(7, 12)]                                   # twenty-five, together


class Town(World):
    ROWS = [15.0, 18.0, 21.6, 26.0, 31.4]

    def mini(self, i):
        th = self.th
        wall = [(150, 146, 136), (132, 140, 142), (146, 136, 124), (128, 134, 124)][i]

        def d(S):
            S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(-0.31, 0.36), *S.proj(0.31, 0)), th.paper(wall, tile_px=140))
            g = poly([S.proj(-0.37, 0.34), S.proj(0.37, 0.34), S.proj(0.20, 0.62), S.proj(-0.20, 0.62)])
            S.c.drawPath(g, th.paper([(62, 52, 52), (50, 56, 66), (70, 54, 46), (52, 60, 56)][i], tile_px=140))
            S.edge(S.c, g, a=0.6)
            S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(-0.055, 0.25), *S.proj(0.055, 0)), th.paper((60, 52, 50), tile_px=100))
            for u in (-0.19, 0.19):
                S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(u - 0.065, 0.26), *S.proj(u + 0.065, 0.12)), th.paper((52, 58, 66), tile_px=100))
        return self.pic('m%d' % i, (-0.42, 0.42, -0.04, 0.66), d, 190 * self.k, sh=0.04)

    def scope(self, t):
        """Which 100 houses these are: (key, first line, second line, when it was hung)."""
        S = [('nat', 'RENTAL HOUSES, WHOLE COUNTRY', 'JUNE 2022', T_JUNE - 0.1), ('atl', 'RENTAL HOUSES, ATLANTA', '2022', T_ATL - 0.35), ('six', 'RENTAL HOUSES, SIX METRO AREAS', '2024', T_SIX - 0.35),
             ('all', 'ALL HOUSES, SAME SIX METROS', '2024', T_ALL - 0.35)]
        cur = [s for s in S if t >= s[3]] or S[:1]
        self.was = cur[-2][0] if len(cur) > 1 else None                                # the hundred before this one: its lights go down as its sign leaves
        return cur[-1]

    def lit(self, r, c, t, key):
        """How brightly house (r, c) burns with the large owners' light."""
        i = r * 20 + c
        if key == 'nat':
            return ss((t - T_3 + 0.15 - 0.22 * NAT.index((r, c))) / 0.2) if (r, c) in NAT else 0.0
        if key == 'atl':
            if (r, c) not in ATL:
                return 0.0
            d = math.hypot(r - 2, c - 9)
            return ss((t - T_QUA + 0.55 - 0.16 * d) / 0.25)
        if key == 'six':
            o = [(2, 9), (2, 10), (1, 9), (1, 10), (3, 9), (3, 10), (2, 8), (2, 11), (1, 8), (1, 11), (3, 8), (3, 11), (0, 9), (0, 10), (4, 9), (4, 10), (0, 8), (0, 11), (4, 8), (4, 11), (2, 7), (2, 12)]
            if (r, c) not in o:
                return 0.0
            j = o.index((r, c))
            return ss((t - T_4 + 0.2 - 0.1 * j) / 0.2) if j < 4 else ss((t - T_22 + 0.35 - 0.03 * (j - 4)) / 0.2) * 0.72
        o = [(2, 9), (2, 10), (1, 9)]
        if (r, c) not in o:
            return 0.0
        return ss((t - T_ALL3 + 0.15 - 0.16 * o.index((r, c))) / 0.2) * (1.0 if o.index((r, c)) < 2 else 1 - 0.7 * ss((t - T_FELL) / 0.6))

    def frame(self, f):
        t = f / FPS
        key, l1, l2, t0 = self.scope(t)
        self.start(self.path([(C1, (0.0, 6.6, -13.6), 0.92, 0.050), (T_CLU, (0.0, 7.0, -14.0), 0.92, 0.045), (T_QUA + 1.0, (0.1, 6.6, -12.9), 0.92, 0.020), (T_SIX, (0.1, 6.6, -12.9), 0.92, 0.020, 'lin'),
                              (T_SIX + 1.2, (0.0, 7.0, -14.0), 0.92, 0.045), (C2, (0.0, 6.9, -13.7), 0.92, 0.040, 'lin')], t))
        E = self.era('2025')
        E = dict(E, amb=(0.30, 0.38, 0.44), lawn=(38, 66, 60))
        self.sky(E, sun=0.5, t=t)
        dim = 1 - 0.55 * math.exp(-((t - t0 - 0.12) / 0.20) ** 2)                      # the whole town blinks when the sign changes: other houses now
        old = 1 - ss((t - t0) / 0.32) if self.was else 0.0
        cells = [(r, c, max(self.lit(r, c, t, key), old * self.lit(r, c, t, self.was) if old > 0 else 0.0)) for r in range(5) for c in range(20)]
        X = lambda c: (c - 9.5) * 0.775
        ez = -14.0
        pools = []
        for r, c, g in cells:
            if g > 0.02 and (key != 'atl' or (r % 2 == 0 and c % 2 == 1)):
                pools.append((X(c), 0.3, ez + self.ROWS[r], 1.0 if key != 'atl' else 1.9, tuple(0.55 * g * v for v in CY)))
        self.field(E, pools, g=dim)
        self.ground(E, walk=None, lawn=E['lawn'])
        for r in range(5):
            z = ez + self.ROWS[r] - 0.75
            q = self.th.quad([(-8.6, 0, z + 0.32), (8.6, 0, z + 0.32), (8.6, 0, z - 0.32), (-8.6, 0, z - 0.32)])
            self.th.sheet(lambda c: c.drawPath(q, self.th.paper((92, 100, 108), tile_px=260)), light=self.F, gain=0.9, box=bounds([(q.getBounds().left(), q.getBounds().top()), (q.getBounds().right(), q.getBounds().bottom())], 3))
        off = {'nat': 0, 'atl': 1, 'six': 2, 'all': 3}[key]
        for r in range(4, -1, -1):
            z = ez + self.ROWS[r]
            for c in range(20):
                self.lay(self.mini((r * 7 + c * 3 + off) % 4), z, x=X(c), s=1.0, light=self.F, gain=1.0, shadow=0.4)
        th = self.th
        wins, hal = [], []
        for r, c, g in cells:
            z = ez + self.ROWS[r]
            s = th.scale(z)
            for u in (-0.19, 0.19):
                A, B = th.proj(X(c) + u - 0.065, 0.26, z), th.proj(X(c) + u + 0.065, 0.12, z)
                if g > 0.02:
                    wins.append((A, B, tuple(1.2 * g * v for v in (0.22, 0.95, 1.0))))
                elif (r * 5 + c * 7 + off) % 5 < 2:
                    wins.append((A, B, (0.36 * dim, 0.27 * dim, 0.15 * dim)))
            if g > 0.02:
                hal.append((th.proj(X(c), 0.25, z), 0.55 * s, g))

        def dw(cv):
            for A, B, col in wins:
                cv.drawRect(skia.Rect.MakeLTRB(A[0], A[1], B[0], B[1]), th.flat(col))
        th.glow(dw)

        def dh(cv):
            for (x, y), rr, g in hal:
                cv.drawCircle(x, y, rr, th.flat((0.05 * g, 0.42 * g, 0.48 * g)))
        if hal:
            th.glow(dh, blur=14 * self.k, gain=0.75)
            col = (0.35, 1.0, 1.0)                                                        # each lit roof gets a bright rule, so it can be found on a phone

            def roofs(cv):
                for r, c, g in cells:
                    if g > 0.02:
                        z = ez + self.ROWS[r]
                        p = poly([th.proj(X(c) + u, v, z) for u, v in ((-0.37, 0.34), (0.37, 0.34), (0.20, 0.62), (-0.20, 0.62))])
                        cv.drawPath(p, th.flat(tuple(0.62 * g * v for v in col)))
            th.glow(roofs, gain=1.0)
        # which houses these are; this sign is the denominator. A new one slides over the old, whose count lifts away
        if t0 > C1 + 1 and t - t0 < 0.45:
            self.sign(t, *self.scope(t0 - 0.02), gone=t - t0)
        self.sign(t, key, l1, l2, t0)
        return self.done(f)

    def sign(self, t, key, l1, l2, t0, gone=None):
        self.print(0.250, 0.205, 0.44, 0.150, [(l1, 0.041, STEN, INK, 0.34), ('EACH HOUSE = 1 IN 100  \u00b7  ' + l2, 0.028, INTER, RED if key == 'all' else INK, 0.76)], d=t - t0 if gone is None else 9.0, slide=-0.6, paper=(232, 222, 198) if key != 'all' else (246, 214, 150))
        if key == 'nat':
            self.board(0.755, 0.185, 0.42, 0.235, [('ABOUT 3%', 0.095, STEN, TEAL, 1.15, 0.38), ('32 OWNERS, NEARLY 450,000 HOMES' if t > T_450 - 0.3 else '32 OWNERS, MORE THAN 1,000 HOMES EACH', 0.0265, INTER, CREAM, 0.9, 0.80)] if t > T_3 - 0.05 else
                       [('32 OWNERS', 0.080, STEN, TEAL, 1.05, 0.38), ('NEARLY 450,000 HOMES' if t > T_450 - 0.3 else 'MORE THAN 1,000 HOMES EACH', 0.031, INTER, CREAM, 0.9, 0.80)], d=t - T_32 + 0.3, on=t - T_32, out=gone)
        elif key == 'atl':
            self.board(0.755, 0.185, 0.42, 0.235, [('ABOUT A QUARTER', 0.080, STEN, TEAL, 1.15, 0.38), ('MAY BE OVERSTATED, SAYS GAO' if t > T_OVER - 1.3 else 'OF ATLANTA\u2019S SINGLE-FAMILY RENTALS', 0.029, INTER, AMBER if t > T_OVER - 1.3 else CREAM, 1.1, 0.80)], d=t - T_QUA + 0.3, on=t - T_QUA, out=gone)
        elif key == 'six':
            # which six, then which owners, then the range and the two cities at its ends (evidence notes G13, G15)
            t5 = w(M3, '5,000') - 0.35
            self.board(0.757, 0.190, 0.43, 0.240, [('THE SIX GAO CHOSE', 0.054, STEN, CREAM, 1.0, 0.24), ('CINCINNATI  \u00b7  DALLAS  \u00b7  JACKSONVILLE', 0.031, INTER, CREAM, 0.95, 0.56), ('NASHVILLE  \u00b7  PHOENIX  \u00b7  SEATTLE', 0.031, INTER, CREAM, 0.95, 0.82)],
                       d=t - w(M3, 'metro') - 0.1, on=t - w(M3, 'metro') - 0.35, out=t - t5 + 0.40)
            self.board(0.755, 0.185, 0.42, 0.235, [('5,000+ HOMES EACH', 0.066, STEN, TEAL, 1.05, 0.38), ('OWNERS IN AT LEAST FIVE METRO AREAS', 0.029, INTER, CREAM, 0.9, 0.80)], d=t - t5, on=t - t5 - 0.3, out=t - T_4 + 0.66)
            self.board(0.755, 0.185, 0.42, 0.235, [('4%' if t < T_22 - 0.1 else '4% TO 22%', 0.095, STEN, TEAL, 1.15, 0.38), ('SEATTLE' if t < T_22 - 0.1 else 'FROM SEATTLE TO JACKSONVILLE', 0.031, INTER, CREAM, 0.9, 0.80)], d=t - T_4 + 0.3, on=t - T_4, out=gone)
        else:
            self.board(0.755, 0.185, 0.42, 0.235, [('NO MORE THAN 3%', 0.080, STEN, AMBER, 1.15, 0.38), ('AND THEIR HOLDINGS FELL THAT YEAR' if t > T_FELL - 0.1 else 'OF ALL SINGLE-FAMILY HOMES THERE', 0.029, INTER, CREAM, 0.9, 0.80)], d=t - T_ALL3 + 0.8, on=t - T_ALL3 + 0.5, out=gone)


# ---- where and out of what (refinement of December 22): every figure gets its own place and its own hundred ------------------
# The country and its rental houses; one city, one rental in four; six named metro areas with the two ends of the range where
# those cities are; then, for the last figure, the same lit houses while every other house, owned or rented, rises around them.
ALB = (math.radians(29.5), math.radians(45.5))
_n = (math.sin(ALB[0]) + math.sin(ALB[1])) / 2
_c = math.cos(ALB[0]) ** 2 + 2 * _n * math.sin(ALB[0])


def albers(lon, lat):
    """Longitude and latitude to the map's own pixels (Albers USA as in us-atlas: scale 1300, 975 x 610)."""
    def raw(l, p):
        r = math.sqrt(_c - 2 * _n * math.sin(p)) / _n
        return r * math.sin(_n * l), math.sqrt(_c) / _n - r * math.cos(_n * l)
    x, y = raw(math.radians(lon + 96), math.radians(lat))
    x0, y0 = raw(math.radians(-0.6), math.radians(38.7))
    return 487.5 + 1300 * (x - x0), 305 - 1300 * (y - y0)


CITY = {'SEATTLE': (-122.33, 47.61), 'PHOENIX': (-112.07, 33.45), 'DALLAS': (-96.80, 32.78), 'NASHVILLE': (-86.78, 36.16), 'CINCINNATI': (-84.51, 39.10), 'JACKSONVILLE': (-81.66, 30.33),
        'ATLANTA': (-84.39, 33.75)}
_US = json.load(open(os.path.join(HERE, 'data', 'us_regions.json')))['regions']
LOWER = [r for v in _US.values() for r in v if not (sum(q[1] for q in r) / len(r) > 440 and max(q[0] for q in r) < 345)]       # without Alaska and Hawaii, which have no pin here


def mini(wd, i, kind):
    """A small house from the front: 'rent', a slate house with a yellow yard sign; 'home', a house people live in, owned or rented."""
    th = wd.th
    if kind == 'rent':
        wall, roof, door = [(150, 146, 136), (132, 140, 142), (146, 136, 124), (128, 134, 124)][i], [(62, 52, 52), (50, 56, 66), (70, 54, 46), (52, 60, 56)][i], (60, 52, 50)
    else:
        wall, roof, door = [(226, 206, 160), (206, 182, 150), (214, 214, 196), (190, 200, 172)][i], [(116, 58, 42), (92, 60, 48), (74, 74, 82), (84, 74, 54)][i], [(176, 52, 38), (44, 84, 92), (170, 118, 44), (92, 56, 44)][i]

    def d(S):
        S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(-0.31, 0.36), *S.proj(0.31, 0)), th.paper(wall, tile_px=140))
        g = poly([S.proj(-0.37, 0.34), S.proj(0.37, 0.34), S.proj(0.20, 0.62), S.proj(-0.20, 0.62)])
        S.c.drawPath(g, th.paper(roof, tile_px=140))
        S.edge(S.c, g, a=0.6)
        S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(-0.055, 0.25), *S.proj(0.055, 0)), th.paper(door, tile_px=100))
        for u in (-0.19, 0.19):
            S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(u - 0.065, 0.26), *S.proj(u + 0.065, 0.12)), th.paper((52, 58, 66), tile_px=100))
        if kind == 'rent':
            S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(0.300, 0.20), *S.proj(0.325, -0.03)), th.paper((222, 222, 212), tile_px=80))
            r = skia.Rect.MakeLTRB(*S.proj(0.21, 0.245), *S.proj(0.415, 0.115))
            S.c.drawRect(r, th.paper((240, 178, 40), tile_px=80))
    return wd.pic('m%s%d' % (kind, i), (-0.42, 0.46, -0.05, 0.66), d, 190 * wd.k, sh=0.04)


def lightup(wd, items, dim=1.0):
    """The large owners' light in small houses: (x, z, brightness, scale)."""
    th = wd.th
    for x, z, g, s in items:
        if g <= 0.02:
            continue
        q = th.scale(z) * s
        X, Y = th.proj(x, 0.25 * s, z)

        def win(c):
            for u in (-0.19, 0.19):
                A, B = th.proj(x + (u - 0.065) * s, 0.26 * s, z), th.proj(x + (u + 0.065) * s, 0.12 * s, z)
                c.drawRect(skia.Rect.MakeLTRB(A[0], A[1], B[0], B[1]), th.flat((0.26 * g, 1.1 * g, 1.2 * g)))

        def roof(c):
            c.drawPath(poly([th.proj(x + u * s, v * s, z) for u, v in ((-0.37, 0.34), (0.37, 0.34), (0.20, 0.62), (-0.20, 0.62))]), th.flat((0.22 * g, 0.62 * g, 0.62 * g)))
        b = (X - q, Y - q, X + q, Y + q)
        th.glow(win, box=b)
        th.glow(lambda c: c.drawCircle(X, Y, 0.55 * q, th.flat((0.05 * g, 0.42 * g, 0.48 * g))), blur=14 * wd.k, gain=0.75, box=(X - 2 * q, Y - 2 * q, X + 2 * q, Y + 2 * q))
        th.glow(roof, box=b)


class USMap(World):
    """The country on the ground, seen from the south."""
    S = 0.0150

    def __init__(self, W, H):
        super().__init__(W, H)
        self.map = None

    def gx(self, x, y):
        return (x - 487.5) * self.S, (600 - y) * self.S

    def at(self, name):
        return self.gx(*albers(*CITY[name]))

    def country(self, E, gain=1.0, col=(98, 128, 122)):
        th, k = self.th, self.k
        if self.map is None:
            q = 2.0
            sf = skia.Surface(1950, 1220)
            c = sf.getCanvas()
            c.clear(0)
            for ring in LOWER:
                p = skia.Path()
                p.addPoly([skia.Point(x * q, y * q) for x, y in ring], True)
                c.drawPath(p, th.paper(col, tile_px=420))
                c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.6, Color=skia.Color(236, 232, 208, 120)))
            self.map = sf.makeImageSnapshot()
        im = self.map
        Q = [th.proj(g[0], 0.0, g[1]) for g in (self.gx(*p) for p in ((0, 0), (975, 0), (975, 610), (0, 610)))]
        m = skia.Matrix()
        m.setPolyToPoly([skia.Point(0, 0), skia.Point(1950, 0), skia.Point(1950, 1220), skia.Point(0, 1220)], [skia.Point(*p) for p in Q])

        def mp(c):
            c.concat(m)
            c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        th.sheet(mp, light=self.F, gain=gain, shadow=(0, 7 * k, 7 * k, 0.55))


class Nation(USMap):
    """One hundred rental houses for all of the country's; three of them with the large owners' light. Then the push to Atlanta."""

    def __init__(self, W, H):
        super().__init__(W, H)
        P = skia.Path()
        for r in LOWER:
            P.addPoly([skia.Point(*q) for q in r], True)

        def grid(d):
            out, j, y = [], 0, 40.0
            while y < 600:
                x = 20.0 + (d / 2 if j % 2 else 0)
                while x < 960:
                    if all(P.contains(x + a, y + b) for a, b in ((-15, 0), (15, 0), (0, -5), (0, 7))):
                        out.append((x, y))
                    x += d
                y += d * 0.90
                j += 1
            return out
        lo, hi = 45.0, 75.0
        for _ in range(40):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if len(grid(m)) >= 100 else (lo, m)
        g = grid(lo)
        ax, ay = albers(*CITY['ATLANTA'])
        while len(g) > 100:                                                             # one or two too many: the ones closest to a neighbor go
            g.remove(min(g, key=lambda q: (min(math.hypot(q[0] - r[0], q[1] - r[1]) for r in g if r is not q), q)))
        assert len(g) == 100, len(g)
        self.g = sorted(g, key=lambda q: q[1])
        near = lambda c: min(self.g, key=lambda q: math.hypot(q[0] - albers(*c)[0], q[1] - albers(*c)[1]))
        self.on = [near((-112.0, 34.0)), near((-84.4, 34.4)), near((-97.0, 31.5))]

    def frame(self, f):
        t = f / FPS
        ax, az = self.at('ATLANTA')
        self.start(self.path([(C1, (0.0, 6.35, -10.5), 0.92, -0.135), (T_CLU - 0.25, (0.0, 6.25, -10.15), 0.92, -0.140, 'lin'), (TA, (lerp(0, ax, 0.9), 4.0, az - 6.6), 0.92, -0.10)], t))
        E = self.era('2025')
        E = dict(E, amb=(0.42, 0.50, 0.55), lawn=(24, 46, 60))
        self.sky(E, sun=0.5, t=t)
        lit = [ss((t - T_3 + 0.15 - 0.22 * i) / 0.2) for i in range(3)]
        W = [self.gx(*q) for q in self.on]
        self.field(E, [(x, 0.3, z, 1.2, tuple(0.55 * a * v for v in CY)) for (x, z), a in zip(W, lit)] + [(0, 0, 3.0, 8.0, (0.10, 0.11, 0.10))])
        self.ground(E, walk=None, lawn=E['lawn'])
        self.country(E)
        for i, q in enumerate(self.g):
            x, z = self.gx(*q)
            u = settle(t - C1 - 0.05 - 0.0030 * (q[0]) * 0.25, 0.4)                         # they stand up from west to east as the shot opens
            if u > 0.02:
                self.lay(mini(self, i * 7 % 4, 'rent'), z, x=x, s=0.88, light=self.F, shadow=0.4, sy=min(1.04, u))
        lightup(self, [(x, z, a, 0.88) for (x, z), a in zip(W, lit)])
        out = t - T_CLU + 0.1
        self.print(0.250, 0.205, 0.44, 0.150, [('RENTAL HOUSES, WHOLE COUNTRY', 0.041, STEN, INK, 0.34), ('EACH HOUSE = 1 IN 100  \u00b7  JUNE 2022', 0.030, INTER, INK, 0.76)], d=t - C1 + 0.1, slide=-0.6, out=out)
        row = ((T_3 - 0.1, 'ABOUT 3%', 0.095, 'OF THE NATION\u2019S SINGLE-FAMILY RENTALS', 0.029), (T_450 - 0.3, 'NEARLY 450,000', 0.070, 'HOMES COMBINED, ALL 32 OWNERS', 0.034),
               (T_32, '32 OWNERS', 0.080, 'MORE THAN 1,000 HOMES EACH', 0.034))                    # each, then together, then as a share
        t0, big, sb, small, ss_ = next((r for r in row if t >= r[0]), row[-1])
        self.board(0.755, 0.185, 0.42, 0.235, [(big, sb, STEN, TEAL, 1.15 if t0 > T_450 else 1.05, 0.38), (small, ss_, INTER, CREAM, 0.95, 0.80)], d=t - T_32 + 0.3, on=t - t0, out=out)
        flag(self, ax, az, 'ATLANTA', 0.95, t - T_CLU - 0.25, cap=0.24)
        return self.done(f)


def wide(wd, name, cap):
    """How wide a sign has to be for the name, in metres."""
    q = 100.0
    return (wd.th.text(name, 0, 0, q, font=INTER, wght=None, track=0.05)[1] / q + 1.15) * cap


def flag(wd, x, z, name, h, d, cap=0.17, side=0, col=(24, 104, 74)):
    """A highway sign on two posts: a city's name where the city is. side: -1 or 1 hangs it to the left or right of its post."""
    if d <= 0:
        return
    u = settle(d, 0.45)
    w_ = wide(wd, name, cap)
    bh = cap * 1.95
    y = h * u
    cx = x + side * (w_ / 2 - 0.10)
    wd.shade(x, z, 0.12, 0.5, ry=0.03)
    for px in ((cx - w_ * 0.36, cx + w_ * 0.36) if side == 0 else (x,)):
        wd.rect(z, px - 0.020, px + 0.020, 0, y + 0.02, (196, 198, 190), tile=120)
    wd.rect(z - 0.01, cx - w_ / 2, cx + w_ / 2, y, y + bh, (236, 238, 226), r=0.05, light=0.95)
    wd.rect(z - 0.015, cx - w_ / 2 + 0.025, cx + w_ / 2 - 0.025, y + 0.025, y + bh - 0.025, col, r=0.04, light=0.95, shadow=None)
    wd.ink(name, cx, y + bh / 2 - cap / 2, z - 0.02, cap, (244, 246, 236), font=INTER, light=1.05, track=0.05)


class Metro(World):
    """Atlanta alone: four rental houses in front of the city, and one of the four with the large owners' light."""
    HX = [-3.42, -1.08, 1.26, 3.60]

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(TA, (0.0, 1.85, -7.9), 0.92, 0.440), (T_SIX, (0.0, 1.80, -7.5), 0.92, 0.436, 'lin')], t))
        E = self.era('2025')
        E = dict(E, amb=tuple(v * 0.80 for v in E['amb']))
        self.sky(E, sun=0.45, t=t)
        q = ss((t - T_QUA + 0.25) / 0.3)
        doubt = ss((t - T_OVER + 1.4) / 0.6)                                             # GAO's caution: the light is no longer steady
        q *= 1 - doubt * (0.30 + 0.16 * math.sin(5.2 * t))
        self.field(E, [(self.HX[1], 1.0, 2.4, 2.3, tuple(0.65 * q * v for v in CY)), (0, 1.0, 0, 5.0, (0.10, 0.09, 0.08))])
        # the city behind: cut-paper towers with a few lit windows, and trees between it and the houses
        for i, (x, w_, h, c) in enumerate(((-6.6, 1.3, 3.0, 0), (-5.2, 1.1, 4.3, 1), (-3.9, 1.4, 3.5, 2), (-2.5, 1.0, 5.6, 0), (-1.25, 1.3, 6.9, 1), (0.05, 1.0, 5.0, 2), (1.2, 1.2, 7.6, 0), (2.5, 1.1, 5.9, 1), (3.8, 1.4, 4.4, 2), (5.2, 1.0, 5.2, 0), (6.5, 1.3, 3.4, 1))):
            self.tower(i, x * 1.45, 15.0, w_ * 1.5, h * 0.82, c, t)
        for k, (x, h) in enumerate(((-9.6, 3.0), (-7.0, 2.4), (-2.9, 2.2), (0.0, 2.5), (2.9, 2.2), (7.0, 2.5), (9.7, 3.1))):
            self.tree('m%d' % k, x, 8.5, h, 3 + 4 * k, t, E)
        self.ground(E, walk=(0.1, -5.4), paths=[((x, 2.2), (x, 0.0), 0.28) for x in self.HX])
        for i, x in enumerate(self.HX):
            self.house('a%d' % i, x, 2.6, ('grey', 'sage', 'white', 'grey')[i], s=0.33, t=t, win=(0, 0), lit=0.0, ppm=230, gain=0.92, shrubs=False)
            if i == 1:
                Row.cyan(self, x, 2.6, 0.33, q, t)
                X, Y = self.th.proj(x, 0.9, 2.6)
                r_ = 1.7 * self.th.scale(2.6)
                self.th.glow(lambda c: c.drawCircle(X, Y, 0.62 * r_, self.th.flat((0.03, 0.26, 0.30))), blur=0.22 * r_, gain=0.9 * q, box=(X - 1.4 * r_, Y - 1.4 * r_, X + 1.4 * r_, Y + 1.4 * r_))
            self.sale(x - 0.86, 1.3, t, s=0.50, words=('FOR', 'RENT'), face=(222, 158, 30), lit=0.3)
        out = t - T_SIX + 0.45
        self.print(0.250, 0.205, 0.44, 0.150, [('RENTAL HOUSES, ATLANTA ONLY', 0.041, STEN, INK, 0.34), ('EACH HOUSE = 1 IN 4  \u00b7  2022', 0.030, INTER, INK, 0.76)], d=t - TA - 0.10, slide=-0.6)
        self.board(0.755, 0.185, 0.42, 0.235, [('ABOUT A QUARTER', 0.080, STEN, TEAL, 1.15, 0.38), ('MAY BE OVERSTATED, GAO CAUTIONS' if t > T_OVER - 1.3 else 'OF ATLANTA\u2019S SINGLE-FAMILY RENTALS', 0.030, INTER, AMBER if t > T_OVER - 1.3 else CREAM, 0.95, 0.80)],
                   d=t - T_QUA + 0.3, on=t - T_QUA)
        return self.done(f)

    def tower(self, i, x, z, w_, h, c, t):
        th = self.th
        col = [(58, 74, 92), (70, 86, 100), (50, 64, 84)][c]

        def d(S):
            r = skia.Rect.MakeLTRB(*S.proj(-w_ / 2, h), *S.proj(w_ / 2, 0))
            S.c.drawRect(r, th.paper(col, tile_px=200))
            p = skia.Path()
            p.addRect(r)
            S.edge(S.c, p, a=0.45)
            if i in (4, 6):
                S.c.drawPath(poly([S.proj(-w_ * 0.30, h), S.proj(w_ * 0.30, h), S.proj(0.05, h + 0.75), S.proj(-0.05, h + 0.75)]), th.paper(col, tile_px=200))
            nx, ny = max(3, int(w_ / 0.36)), int(h / 0.42)
            for a in range(nx):
                for b in range(ny):
                    v = (a * 7 + b * 5 + i * 3 + a * b) % 5
                    u, y = -w_ / 2 + w_ * (a + 0.5) / nx, 0.25 + b * 0.42
                    S.c.drawRect(skia.Rect.MakeLTRB(*S.proj(u - 0.07, y + 0.20), *S.proj(u + 0.07, y)), th.paper((214, 182, 118) if v == 0 else tuple(int(q * 0.72) for q in col), tile_px=100))
        self.lay(self.pic(('tw', i), (-w_ / 2 - 0.05, w_ / 2 + 0.05, -0.02, h + 0.8), d, 70 * self.k, sh=0.05), z, x=x, light=self.F, gain=0.86, shadow=0.35)


class Six(USMap):
    """The six metro areas where they are; the owners in question; then the two ends of the range, to one scale."""
    ORDER = ['SEATTLE', 'PHOENIX', 'DALLAS', 'NASHVILLE', 'CINCINNATI', 'JACKSONVILLE']
    PIN = {'SEATTLE': (0.45, 1, 0.32), 'PHOENIX': (0.40, 1, 0.24), 'DALLAS': (0.40, -1, 0.24), 'NASHVILLE': (0.35, -1, 0.25), 'CINCINNATI': (0.92, -1, 0.27), 'JACKSONVILLE': (0.35, -1, 0.23)}

    def frame(self, f):
        t = f / FPS
        t5 = w(M3, '5,000') - 0.35
        self.start(self.path([(T_SIX - 0.35, (0.0, 6.35, -10.6), 0.92, -0.130), (T_ALL, (0.0, 6.2, -10.1), 0.92, -0.135, 'lin')], t))
        E = self.era('2025')
        E = dict(E, amb=(0.46, 0.54, 0.58), lawn=(24, 46, 60))
        self.sky(E, sun=0.5, t=t)
        q4, q22 = ss((t - T_4 + 0.25) / 0.45), ss((t - T_22 + 0.25) / 0.7)
        xs, zs = self.at('SEATTLE')
        xj, zj = self.at('JACKSONVILLE')
        self.field(E, [(xs, 0.4, zs, 1.1, tuple(0.6 * q4 * v for v in CY)), (xj, 1.0, zj, 1.9, tuple(0.7 * q22 * v for v in CY)), (0, 0, 3.0, 8.0, (0.12, 0.13, 0.11))])
        self.ground(E, walk=None, lawn=E['lawn'])
        self.country(E)
        for i, n in sorted(enumerate(self.ORDER), key=lambda v: -self.at(v[1])[1]):
            x, z = self.at(n)
            h, side, cap = self.PIN[n]
            d = t - T_SIX + 0.05 - 0.26 * i
            if d <= 0:
                continue
            u, end = (0.0, 0.0)
            if n == 'SEATTLE':
                u, end = q4, 4
            elif n == 'JACKSONVILLE':
                u, end = q22, 22
            back = ss((t - T_4 + 0.3) / 0.5)
            hh = h
            if end:                                                                        # a column for the share: 7 cm for each percent
                v = end * 0.07 * u
                if v > 0.01:
                    self.shade(x, z, 0.40, 0.6, ry=0.10)
                    self.rect(z - 0.03, x - 0.44, x + 0.44, 0, v, (40, 190, 200), r=0.015, light=1.35)
                    X, Y = self.th.proj(x, v / 2, z)
                    s = self.th.scale(z)
                    self.th.glow(lambda c: c.drawRect(skia.Rect.MakeLTRB(X - 0.44 * s, Y - v / 2 * s, X + 0.44 * s, Y + v / 2 * s), self.th.flat((0.04, 0.34, 0.38))), blur=16 * self.k, gain=0.9 * u,
                                 box=(X - 1.0 * s, Y - v * s - 0.8 * s, X + 1.0 * s, Y + v * s + 0.8 * s))
            self.pin(x, z, n, hh, cap, d, side, back if not end else 0.0, base=end * 0.07 * u, num='%d%%' % end if u > 0.5 else None, on=t - (T_4 if end == 4 else T_22))
        self.print(0.250, 0.205, 0.44, 0.150, [('RENTAL HOUSES, SIX METRO AREAS', 0.041, STEN, INK, 0.34), ('THE SIX GAO EXAMINED  \u00b7  2024', 0.030, INTER, INK, 0.76)], d=t - T_SIX + 0.25, slide=-0.6)
        self.board(0.755, 0.185, 0.42, 0.235, [('5,000+ HOMES EACH', 0.066, STEN, TEAL, 1.05, 0.38), ('OWNERS IN AT LEAST FIVE METRO AREAS', 0.030, INTER, CREAM, 0.9, 0.80)], d=t - t5, on=t - t5 - 0.3, out=t - T_4 + 0.40)
        self.board(0.755, 0.185, 0.42, 0.235, [('4%' if t < T_22 - 0.1 else '4% TO 22%', 0.095, STEN, TEAL, 1.15, 0.38), ('OF RENTALS, SEATTLE' if t < T_22 - 0.1 else 'OF SINGLE-FAMILY RENTALS THERE', 0.031, INTER, CREAM, 0.9, 0.80)],
                   d=t - T_4 + 0.20, on=t - (T_4 if t < T_22 - 0.1 else T_22 - 0.1))
        return self.done(f)

    def pin(self, x, z, n, h, cap, d, side, dimmed, base=0.0, num=None, on=9.0):
        """The city's sign on its post; on a column it rides on top, with the figure over it."""
        if num is None:
            flag(self, x, z, n, h, d, cap=cap, side=side, col=tuple(int(lerp(a, b, dimmed)) for a, b in zip((24, 104, 74), (62, 78, 84))))
            return
        w_, bh = wide(self, n, cap), cap * 1.95
        cx = x + min(0.0, 6.05 - x - w_ / 2) if x > 0 else x                               # kept inside the picture
        y = base + 0.05
        self.rect(z - 0.04, cx - w_ / 2, cx + w_ / 2, y, y + bh, (236, 238, 226), r=0.05, light=0.95)
        self.rect(z - 0.045, cx - w_ / 2 + 0.025, cx + w_ / 2 - 0.025, y + 0.025, y + bh - 0.025, (24, 104, 74), r=0.04, light=0.95, shadow=None)
        self.ink(n, cx, y + bh / 2 - cap / 2, z - 0.05, cap, (244, 246, 236), font=INTER, light=1.05, track=0.05)
        if base > 1.0:                                                                     # the figure is painted on a tall column and hangs beside a short one
            self.ink(num, x, base - 0.52, z - 0.05, 0.36, (10, 40, 48), light=1.2)
        else:
            c2 = cap * 1.55
            nw = c2 * 2.0
            self.rect(z - 0.04, cx + w_ / 2 + 0.06, cx + w_ / 2 + 0.06 + nw, y - 0.02, y + c2 * 1.42, (20, 24, 32), r=0.04, light=0.9)
            self.lamps(num, cx + w_ / 2 + 0.06 + nw / 2, y - 0.02 + c2 * 0.21, z - 0.05, c2, TEAL, g=1.2 * clamp(on / 0.12 + 0.3))


class AllHomes(World):
    """The same large owners' houses, now among all the single-family homes of those six metro areas, owned and rented."""
    ROWS = [14.6, 17.4, 20.8, 25.0, 30.2]
    LIT = [(1, 9), (1, 10), (2, 10)]

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(TB, (0.38, 2.6, -4.2), 0.92, 0.200), (T_ALL + 0.35, (0.38, 2.7, -4.4), 0.92, 0.195, 'lin'), (T_ALL3 + 0.75, (0.0, 6.9, -14.3), 0.92, 0.045), (C2, (0.0, 6.8, -14.0), 0.92, 0.042, 'lin')], t))
        E = self.era('2025')
        E = dict(E, amb=(0.52, 0.53, 0.52), lawn=(58, 92, 66))
        self.sky(E, sun=0.5, t=t)
        ez = -14.0
        X = lambda c: (c - 9.5) * 0.775
        fell = ss((t - T_FELL) / 0.7)
        g = [1.0, 1.0, 1 - 0.72 * fell]
        self.field(E, [(X(c), 0.3, ez + self.ROWS[r], 1.0, tuple(0.55 * a * v for v in CY)) for (r, c), a in zip(self.LIT, g)] + [(0, 0, 6, 9.0, (0.16, 0.12, 0.06))])
        self.ground(E, walk=None, lawn=E['lawn'])
        for r in range(5):
            z = ez + self.ROWS[r] - 0.70
            q = self.th.quad([(-9.2, 0, z + 0.30), (9.2, 0, z + 0.30), (9.2, 0, z - 0.30), (-9.2, 0, z - 0.30)])
            b = q.getBounds()
            self.th.sheet(lambda c: c.drawPath(q, self.th.paper((128, 134, 132), tile_px=260)), light=self.F, gain=0.9, box=(b.left() - 2, b.top() - 2, b.right() + 2, b.bottom() + 2))
        warm = []
        for r in range(4, -1, -1):
            z = ez + self.ROWS[r]
            for c in range(20):
                if (r, c) in self.LIT:
                    self.lay(mini(self, (r * 7 + c * 3) % 4, 'rent'), z, x=X(c), light=self.F, shadow=0.4)
                    continue
                far = math.hypot((r - 1.3) * 2.2, c - 9.6)
                u = settle(t - T_ALL - 0.05 - 0.115 * far, 0.42)
                if u <= 0.02:
                    continue
                self.lay(mini(self, (r * 7 + c * 3) % 4, 'home'), z, x=X(c), light=self.F, shadow=0.4, sy=min(1.05, u))
                if u > 0.9 and (r * 5 + c * 7) % 5 < 3:
                    warm.append((X(c), z))

        def dw(cv):
            for x, z in warm:
                for v in (-0.19, 0.19):
                    A, B = self.th.proj(x + v - 0.065, 0.26, z), self.th.proj(x + v + 0.065, 0.12, z)
                    cv.drawRect(skia.Rect.MakeLTRB(A[0], A[1], B[0], B[1]), self.th.flat((0.62, 0.42, 0.18)))
        if warm:
            self.th.glow(dw)
        lightup(self, [(X(c), ez + self.ROWS[r], a, 1.0) for (r, c), a in zip(self.LIT, g)])
        self.print(0.250, 0.205, 0.44, 0.150, [('ALL HOUSES, OWNED AND RENTED', 0.041, STEN, RED, 0.34), ('SAME SIX METROS  \u00b7  EACH HOUSE = 1 IN 100', 0.030, INTER, INK, 0.76)], d=t - T_ALL + 0.05, slide=-0.6, paper=(246, 226, 158))
        self.board(0.755, 0.185, 0.42, 0.235, [('ABOUT 3% AT MOST', 0.080, STEN, AMBER, 1.15, 0.38), ('AND THEIR HOLDINGS FELL THAT YEAR' if t > T_FELL - 0.1 else 'OF ALL SINGLE-FAMILY HOMES THERE', 0.030, INTER, CREAM, 0.95, 0.80)],
                   d=t - T_ALL3 + 0.2, on=t - T_ALL3)
        return self.done(f)


class Two(World):
    """What the research found, on two sides of one fence."""

    def __init__(self, W, H):
        super().__init__(W, H)
        self.l = Actor('p2', -2.05, 1.3, yaw=-0.5)
        self.r = Actor('crew2', 1.30, 2.7, yaw=0.75)
        self.l.look(800, yaw=-0.7, gx=-0.4, pitch=0.12, gy=0.3)
        self.l.look(T_HIGH, worry=0.7, smile=-0.4, pitch=0.28, gy=0.5, brow=0.6)
        self.l.look(T_HELP + 0.5, yaw=0.7, gx=0.5, pitch=0.0, gy=0.0, worry=0.2, smile=0.1)
        self.r.look(800, yaw=0.8, pitch=0.1, gy=0.2)
        self.r.look(T_STAB + 1.4, yaw=-0.4, smile=0.7, gx=-0.3)

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(C2, (-1.6, 1.60, -7.0), 0.92, 0.450), (T_MOST + 1.5, (-1.5, 1.60, -6.8), 0.92, 0.450, 'lin'), (T_HELP + 0.8, (0.35, 1.60, -8.2), 0.92, 0.460), (C3, (0.35, 1.60, -8.0), 0.92, 0.460, 'lin')], t))
        nt = ss((t - T_20s + 0.6) / 0.8)
        E = self.era('2011', '2020', 0.55)
        E = dict(E, amb=tuple(v * (1 - 0.30 * nt) for v in E['amb']))
        self.sky(E, sun=0.6, t=t)
        self.hills(E)
        fix = ss((t - T_STAB) / 0.5)
        self.field(E, [(-4.2, 1.0, 3.6, 2.6, tuple(0.50 * v for v in CY)), (3.9, 1.0, 3.6, 2.4, tuple(0.75 * fix * v for v in GOLD))])
        self.tree('a', -8.0, 7.5, 5.0, 5, t, E)
        self.tree('b', 0.2, 9.0, 4.6, 14, t, E)
        self.tree('c', 8.2, 7.8, 5.0, 9, t, E)
        self.ground(E, walk=(1.0, -5.4), paths=[((x, 4.0), (x, 0.9), 0.3) for x in (-5.6, -2.8, 3.9)])
        for i, x in enumerate((-5.8, -2.9)):
            self.house('w%d' % i, x, 4.6, ('sage', 'white')[i], s=0.25, t=t, win=(0, 0), lit=0, ppm=180)
            Row.cyan(self, x, 4.6, 0.25, 1.0, t)
        self.house('fix', 3.9, 4.6, 'rose' if fix > 0.5 else 'grey', s=0.36, t=t, win=(fix, fix), lit=fix, ppm=230)
        if fix < 0.98:                                                                    # boards over its windows come off one by one
            for j, (sg, dy, rot) in enumerate(((-1, 1.75, 0.12), (-1, 1.35, -0.10), (1, 1.80, -0.08), (1, 1.38, 0.14))):
                q = clamp((t - T_HELP + 0.4 - 0.42 * j) / 0.45)
                if q >= 1:
                    continue
                xx, yy = 3.9 + sg * C.WIN_X * 0.36, dy * 0.36 - 1.0 * ein(q, 2.0)

                def pl(c, X, s, xx=xx, yy=yy, rot=rot, q=q):
                    c.save()
                    p0 = X(xx, yy)
                    c.rotate(math.degrees(rot + 1.2 * q), *p0)
                    c.drawRect(skia.Rect.MakeXYWH(p0[0] - 0.32 * s, p0[1] - 0.05 * s, 0.64 * s, 0.10 * s), self.th.paper((158, 122, 84), tile_px=140))
                    c.restore()
                self.card(4.4, pl, (xx - 0.5, xx + 0.5, yy - 0.4, yy + 0.4))
        for z in np.arange(4.0, 1.0, -0.36):                                              # the fence between them, seen end on
            q = [self.th.proj(0.35, 0, z), self.th.proj(0.35, 0, z + 0.2), self.th.proj(0.35, 0.8, z + 0.2), self.th.proj(0.35, 0.8, z)]
            self.th.sheet(lambda c: c.drawPath(poly(q), self.th.paper((206, 206, 196), tile_px=200)), light=self.F, box=bounds(q, 3))
        up = ss((t - T_HIGH + 0.2) / 1.6)
        for x, nm in ((-4.15, 'PRICES'), (-1.05, 'RENTS')):
            h = 1.35 + 0.62 * up
            self.rect(1.7, x - 0.045, x + 0.045, 0, 2.35, (206, 204, 192), tile=160)
            self.rect(1.65, x - 0.62, x + 0.62, h - 0.24, h + 0.24, (186, 52, 38), r=0.03, light=1.0)
            self.ink(nm, x, h - 0.115, 1.64, 0.23, (255, 242, 222), light=1.05)
        self.l.draw(self, t, 0.1, light=(0.84, 0.88, 0.88), rim=0.6, side=-1)
        if t > T_MOST:
            import duo
            from s_site import Site
            u = ss((t - T_HELP + 0.6) / 0.4) * (1 - ss((t - T_STAB - 1.1) / 0.45))                  # the nails, on their sounds; then the hammer hangs
            ph = (t * 2.0) % 1.0
            sw = ss(ph / 0.55) if ph < 0.55 else 1 - ein((ph - 0.55) / 0.18, 2.0) if ph < 0.73 else 0.0
            po, s_ = self.r.pose(t), self.r.side
            po = dict(po, arms=dict(po['arms']))
            po['arms'][s_(po)] = dict(po['arms'][s_(po)], curl=0.95, spread=0.0)
            if u > 0:
                po = Site.strike(self.r, po, sw, u, 0.44)
            self.r.draw(self, t, 0.9, light=(0.9, 0.84, 0.76), rim=0.6, po=po, held={'near': lambda wd, F, S, p, s: duo.hammer(wd, F, S, p, s, tip=0.95 * (1 - u), L=(0.92, 0.88, 0.8))})
        nq = 1 - ss((t - T_20s + 0.35) / 0.3)
        if t < T_20s:
            self.print(0.275, 0.205, 0.42, 0.140, [('MAY HAVE ADDED TO PRICES AND RENTS', 0.035, STEN, INK, 0.33), ('MOSTLY WHERE THEY CONCENTRATED', 0.027, INTER, RED, 0.76)], d=t - T_MAY, up=0.45, threads=True, a=nq)
            self.print(0.760, 0.205, 0.40, 0.140, [('HELPED STABILIZE SOME', 0.040, STEN, INK, 0.33), ('STRUGGLING NEIGHBORHOODS', 0.027, INTER, GREEN, 0.76)], d=t - T_HELP - 0.4, up=0.45, threads=True, a=nq)
        self.board(0.690, 0.215, 0.56, 0.245, [('THEIR EFFECT IN THE 2020s', 0.056, STEN, CREAM, 0.95, 0.32), ('NOT MEASURED', 0.060, STEN, CORAL, 1.1, 0.74)], d=t - T_20s + 0.15, on=t - T_20s - 0.2)
        return self.done(f)


class Before(World):
    """The gap was there before them: years of income under the median new home, 1970 and 2008."""

    def __init__(self, W, H):
        super().__init__(W, H)
        self.man, self.woman = Actor('man', -1.75, 2.0, yaw=0.62), Actor('woman', -2.45, 4.4, yaw=0.62)
        for a, k in ((self.man, 0.0), (self.woman, 0.2)):
            a.look(800, yaw=0.74, smile=0.2, pitch=0.05)
            a.look(T_NAT + 1.6 + k, pitch=0.30, gy=0.55, brow=0.6, smile=-0.05)
            a.look(T_2008 + k, pitch=0.42, gy=0.8, open=0.2, worry=0.5)
            a.look(T_46 + 1.0 + k, open=0.0, smile=-0.3, worry=0.7)

    def frame(self, f):
        t = f / FPS
        t0, t1 = w(H2, 'gap') - 0.3, T_2008 + 0.1
        u = clamp((t - t0) / (t1 - t0))
        n = lerp(2.7, 4.6, ss(u))
        self.start(self.path([(C3, (0.35, 1.60, -8.9), 0.92, 0.530), (t0, (0.35, 1.62, -9.2), 0.92, 0.535, 'lin'), (t1, (0.35, 1.75, -10.0), 0.92, 0.555), (859.7, (0.35, 1.75, -9.8), 0.92, 0.555, 'lin')], t))
        E = self.era('1970', '1987', clamp(2 * u)) if u < 0.5 else self.era('1987', '2005', clamp(2 * u - 1))
        self.sky(E, sun=0.25, t=t)
        self.hills(E)
        top = n * BL
        xh, z = 1.05, 1.7
        self.field(E, [(xh, top + 0.3, 1.6, 3.2, (0.62, 0.42, 0.21)), (-1.9, 1.2, 0.0, 1.5, (0.20, 0.15, 0.09))])
        self.tree('a', -6.8, 6.0, 5.6, 5, t, E)
        self.tree('b', 7.0, 7.0, 6.0, 9, t, E)
        self.ground(E, walk=(0.9, -8.0))
        self.fence(4.6, -14, 14, h=0.75, gain=0.8)
        self.blocks(n, xh, z, lab='OF INCOME')
        self.house('b4', xh, z + 0.05, 'cream', s=0.40, y=top, t=t, shrubs=False, ppm=230)
        # December 25: 1970 leaves with its 2.7; the years between have no figure in the narration, so none is shown; 2008
        # comes in when the blocks are down, and the measure when its figure is spoken
        a0 = ss((t - C3 + 0.4) / 0.4) * (1 - ss((t - t0 + 0.05) / 0.25))
        a1 = ss((t - T_46 + 0.18) / 0.3)
        if max(a0, a1) > 0.01:
            self.measure(xh + 1.55, z, top, '2.7' if u < 0.5 else '4.6', max(a0, a1))
        if t < t0 + 0.4:
            self.board(0.185, 0.235, 0.22, 0.150, [('1970', 0.090, STEN, AMBER, 1.05, 0.5)], d=t - C3 + 0.1, on=t - C3 - 0.2, out=t - t0 + 0.05)
        else:
            self.board(0.185, 0.235, 0.22, 0.150, [('2008', 0.090, STEN, AMBER, 1.05, 0.5)], d=t - t1 + 0.42, on=t - t1 + 0.05)
        L = (0.96, 0.86, 0.72)
        self.woman.draw(self, t, 0.10, light=L, rim=0.7)
        self.man.draw(self, t, 0.0, light=L, rim=0.7)
        if t > T_46 + 0.9:                                                                # they had not come yet
            self.print(0.835, 0.780, 0.29, 0.125, [('LARGE INVESTORS', 0.034, STEN, INK, 0.33), ('CAME AFTER 2011', 0.027, INTER, RED, 0.74)], d=t - T_46 - 0.9, slide=0.35)
        return self.done(f, dark=1 - ss((t - 859.0) / 0.55))


class Scene:
    def __init__(self, W=1920, H=1080):
        self.WH, self.s = (W, H), {}

    def frame(self, f):
        t = f / FPS
        K = Row if t < C1 else Nation if t < TA else Metro if t < T_SIX - 0.35 else Six if t < TB else AllHomes if t < C2 else Two if t < C3 else Before
        if K not in self.s:
            self.s = {K: K(*self.WH)}
        return self.s[K].frame(f)


TAG = [(757.7, C1 - 0.1, 'ILLUSTRATION', 'Large investors in rental houses  \u00b7  GAO'),
       (C1 + 0.2, T_CLU, 'MEASURED', 'Owners of over 1,000 homes  \u00b7  Urban Institute, via GAO'),
       (T_ATL, T_SIX - 0.5, 'MEASURED', 'Large investors, Atlanta, 2022  \u00b7  Urban Institute, via GAO'),
       (T_SIX, C2 - 0.1, 'MEASURED', 'Six metro areas examined, 2024; not nationwide  \u00b7  GAO'),
       (C2 + 0.1, C3 - 0.1, 'ILLUSTRATION', 'Findings of the research GAO reviewed'),
       (C3 + 0.1, 859.0, 'MODEL', 'Median new-home price in years of median household income  \u00b7  Census')]

if __name__ == '__main__':
    main(Scene, F0, F1, TAG)
