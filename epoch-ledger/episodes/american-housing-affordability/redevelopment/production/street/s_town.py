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
        wk = a.walks[0][0]
        self.pas = [next((q / 30 for q in range(int(wk.t0 * 30), int(wk.t_end * 30) + 2) if wk.pelvis_x(q / 30) > x * 0.62 - 0.6), wk.t_end) for x in HX]

        def key(t, po):
            px, py = po['pelvis']
            return (px + 0.30, py + 0.38 + 0.02 * math.sin(9 * t), 0.9, (-0.4, -1.0))
        a.hands['near'] = key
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
            self.tree('r%d' % k, x, 8.0, h, 3 + 4 * k, t, E, bare=back > 0.5 and k % 2 == 0)
        self.ground(E, walk=(1.0, -5.0), paths=[((x, 4.0), (x, 0.9), 0.3) for x in HX])
        for i, x in enumerate(HX):
            self.house('q%d' % i, x, 4.6, ('sage', 'grey', 'rose', 'white')[i], s=0.27, t=t, win=(0, 0), lit=0.0, ppm=190, gain=lerp(0.8, 1.0, own[i]))
            self.cyan(x, 4.6, 0.27, own[i], t)
            fo = back * (1 - ss((t - self.pas[i]) / 0.2))
            self.sale(x * 0.80 - 0.62, 2.0, t, s=0.72, words=('FORE-', 'CLOSURE') if own[i] < 0.5 else ('FOR', 'RENT'), face=(116, 60, 44) if own[i] < 0.5 else (36, 112, 128), lit=0.35 * own[i])
        if t < T_GAO + 0.8:
            for q in (self.m, self.k_):
                q.draw(self, t, 0.1, light=tuple(v * (1 - ss((t - T_GAO) / 0.7)) for v in (0.72, 0.84, 0.88)), rim=0.4) if t < T_GAO + 0.1 else None
        if T_FORE - 1 < t:
            po = self.a.draw(self, t, 0.25, light=(0.86, 0.84, 0.80), rim=0.7)
            wx, wy = self.a.p.joints(po)['wrist_near']

            def ring(c, X, s):                                                         # a ring of keys, one more for each house
                p = self.th.paper((226, 182, 92), tile_px=100)
                p.setStyle(skia.Paint.kStroke_Style)
                p.setStrokeWidth(0.020 * s)
                o = X(wx + 0.05, wy - 0.10)
                c.drawCircle(*o, 0.085 * s, p)
                n = 2 + 2 * sum(t > q for q in self.pas)
                for i in range(n):
                    an = math.pi * (0.15 + 0.7 * i / max(1, n - 1)) + 0.10 * math.sin(10 * t + i)
                    a0 = (o[0] + 0.085 * s * math.cos(an), o[1] + 0.085 * s * math.sin(an))
                    a1 = (o[0] + 0.225 * s * math.cos(an), o[1] + 0.225 * s * math.sin(an))
                    p.setStrokeWidth(0.024 * s)
                    c.drawLine(*a0, *a1, p)
                    c.drawCircle(*a0, 0.018 * s, p)
            self.card(0.22, ring, (wx - 0.3, wx + 0.4, wy - 0.45, wy + 0.1), light=1.0, shadow=(0.01, 0.015, 0.02, 0.3))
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
            self.board(0.755, 0.185, 0.42, 0.235, [('ABOUT 3%', 0.095, STEN, TEAL, 1.15, 0.38), ('32 OWNERS, NEARLY 450,000 HOMES' if t > T_450 - 0.3 else '32 OWNERS, 1,000+ HOMES EACH', 0.029, INTER, CREAM, 0.9, 0.80)] if t > T_3 - 0.05 else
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

        def ham(t, po):
            u = ss((t - T_HELP + 0.6) / 0.4) * (1 - ss((t - T_STAB - 1.1) / 0.4))
            ph = (t * 2.0) % 1.0
            sw = ss(ph / 0.55) if ph < 0.55 else 1 - ein((ph - 0.55) / 0.18, 2.0) if ph < 0.73 else 0.0
            px, py = po['pelvis']
            return (px + lerp(0.48, 0.30, sw), py + lerp(0.46, 0.88, sw), u, (-0.6, -0.6)) if u > 0 else None
        self.r.hands['near'] = ham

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
            po = self.r.draw(self, t, 0.9, light=(0.9, 0.84, 0.76), rim=0.6)
            self.hat(self.r, po, 0.88, (0.92, 0.88, 0.8))
            if t < T_STAB + 1.2:
                from s_site import Site
                Site.tool(self, self.r, po, 0.87, (0.92, 0.88, 0.8), t)
        nq = 1 - ss((t - T_20s + 0.35) / 0.3)
        if t < T_20s:
            self.print(0.275, 0.205, 0.42, 0.140, [('MAY HAVE ADDED TO PRICES AND RENTS', 0.035, STEN, INK, 0.33), ('MOSTLY WHERE THEY CONCENTRATED', 0.027, INTER, RED, 0.76)], d=t - T_MAY, up=0.45, threads=True, a=nq)
            self.print(0.760, 0.205, 0.40, 0.140, [('HELPED STABILIZE SOME', 0.040, STEN, INK, 0.33), ('STRUGGLING NEIGHBORHOODS', 0.027, INTER, GREEN, 0.76)], d=t - T_HELP - 0.4, up=0.45, threads=True, a=nq)
        self.board(0.5, 0.215, 0.56, 0.245, [('THEIR EFFECT IN THE 2020s', 0.056, STEN, CREAM, 0.95, 0.32), ('NOT MEASURED', 0.060, STEN, CORAL, 1.1, 0.74)], d=t - T_20s + 0.15, on=t - T_20s - 0.2)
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
        yr = int(round(lerp(1970, 2008, ss(u))))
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
        self.measure(xh + 1.55, z, top, '%.1f' % n, ss((t - C3 + 0.4) / 0.4))
        self.board(0.185, 0.235, 0.22, 0.150, [(str(yr), 0.090, STEN, AMBER, 1.05, 0.5)], d=t - C3 + 0.1, on=t - C3 - 0.2)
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
        K = Row if t < C1 else Town if t < C2 else Two if t < C3 else Before
        if K not in self.s:
            self.s = {K: K(*self.WH)}
        return self.s[K].frame(f)


TAG = [(757.7, C1 - 0.1, 'ILLUSTRATION', 'Large investors in rental houses  \u00b7  GAO'),
       (C1 + 0.2, T_CLU, 'MEASURED', 'Owners of more than 1,000 single-family rentals  \u00b7  GAO'),
       (T_ATL, T_SIX - 0.5, 'MEASURED', 'Large institutional investors, Atlanta, 2022  \u00b7  GAO'),
       (T_SIX, C2 - 0.1, 'MEASURED', 'Six metro areas examined, 2024; not nationwide  \u00b7  GAO'),
       (C2 + 0.1, C3 - 0.1, 'ILLUSTRATION', 'Findings of the research GAO reviewed'),
       (C3 + 0.1, 859.0, 'MODEL', 'Median new-home price in years of median household income  \u00b7  Census')]

if __name__ == '__main__':
    main(Scene, F0, F1, TAG)
