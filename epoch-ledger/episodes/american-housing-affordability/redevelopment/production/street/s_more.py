#!/usr/bin/env python3
"""Three more passages on the street (chapters 3 and 4). Each part is its own range of film frames:

peak     456.27 to 471.50 (13688-14144)  the numbered walk reaches 11.5 stones in 2022, and comes back only to 9.5
loose    517.27 to 527.40 (15518-15821)  one house in five has a rate of 6% or more; its owner can move without losing much
three    527.40 to 550.66 (15822-16520)  three separate what-ifs, one wall each: each falls to its 2020 mark alone, and stands up again
region   620.27 to 647.95 (18608-19445)  the four Census regions on their map, each with its years of income

    s_more.py PART still T[,T...] OUT.jpg [W H COLS]  |  s_more.py PART chunk I N OUT.mp4 [W H]
"""
from world import *                                                                                      # noqa: F401,F403
import s_end as SE
import s_walls as SW

L1, L2, A1, A2, A3 = 'c3_05.1', 'c3_05.2', 'c3_09.1', 'c3_09.2', 'c3_09.3'
S1, S2 = 'c3_08.1', 'c3_08.2'
R1, R2, R3 = 'c4_05.1', 'c4_05.2', 'c4_05.3'
T22, T115, TPAY, T25, TREL = w(L1, '2022'), w(L1, '11'), w(L1, 'payment'), w(L2, '2025'), w(L2, 'relief')


class Peak(SE.Side):
    def __init__(self, W, H):
        World.__init__(self, W, H)
        self.a, self.b = Actor('man', -0.75, 2.0, yaw=0.62), Actor('woman', -1.45, 4.4, yaw=0.62)
        for q, k in ((self.a, 0.0), (self.b, 0.2)):
            q.look(455, yaw=0.74, smile=0.05, gx=0.3, worry=0.3)
            q.look(T115 - 0.8 + k, brow=0.95, open=0.30, smile=-0.2, worry=0.5, gx=0.5)
            q.look(TPAY + k, open=0.0, worry=0.85, smile=-0.5)
            q.look(T25 + 0.5 + k, worry=0.3, smile=0.0, brow=0.4)
            q.look(w(L2, 'no') + k, worry=0.8, smile=-0.5, slump=0.45, pitch=-0.10, gy=-0.3, brow=0.1)

    def door(self, t):
        up = ss((t - T22 + 0.1) / (T115 + 0.6 - T22 + 0.1))
        return lerp(lerp(9.7, 11.55, up), 9.5, ss((t - T25 + 0.1) / 1.4))

    def frame(self, f):
        t = f / FPS
        n = self.door(t)
        self.start(self.path([(456.2, (5.4, 2.20, -13.4), 0.92, 0.480), (T22, (5.4, 2.20, -13.2), 0.92, 0.480, 'lin'), (T115 + 0.4, (6.55, 2.35, -15.6), 0.92, 0.495), (471.6, (6.55, 2.35, -15.2), 0.92, 0.494, 'lin')], t))
        E = self.era('2020', '2025', ss((t - 458) / 6))
        self.sky(E, sun=0.35, t=t)
        self.hills(E)
        xd = n * SE.P1
        self.field(E, [(xd, 1.1, 3.4, 2.8, (0.80, 0.54, 0.28)), (xd, 0.3, 1.2, 1.6, (0.55, 0.37, 0.18)), (-1.0, 1.2, 0.8, 1.7, (0.30, 0.22, 0.13))])
        for k_, x, z, h, sd in (('a', -5.5, 8.0, 5.6, 5), ('b', 2.2, 9.5, 5.2, 9), ('c', 9.0, 9.0, 5.8, 14), ('d', 17.5, 8.5, 5.6, 7), ('e', 25.0, 9.0, 5.8, 3)):
            self.tree(k_, x, z, h, sd, t, E)
        self.ground(E, walk=None)
        self.fence(6.0, -30, 40, h=0.75, gain=0.75)
        a = ss((t - T25 - 0.3) / 0.5)
        if a > 0:
            self.ghost(11.55 * SE.P1, 4.65, 0.30, a=0.85 * a, col=CORAL)
        q = self.th.quad([(xd - 0.24, 0.02, 4.3), (xd + 0.24, 0.02, 4.3), (xd + 0.24, 0.02, self.Z + 0.5), (xd - 0.24, 0.02, self.Z + 0.5)])
        self.th.sheet(lambda c: c.drawPath(q, self.th.paper((190, 186, 170), tile_px=260)), light=self.F)
        self.house('main', xd, 4.6, 'cream', s=0.34, t=t, ppm=200)
        self.stones(n, t, -4, 20, lit=99)
        L = (0.92, 0.84, 0.74)
        self.b.draw(self, t, 0.95, light=L, rim=0.7)
        self.a.draw(self, t, 0.85, light=L, rim=0.7)
        if t < T25 - 0.25:
            self.board(0.805, 0.215, 0.34, 0.255, [('PAST 11.5 YEARS', 0.080, STEN, CORAL, 1.2, 0.38), ('DOWN-PAYMENT CLOCK, 2022 PEAK', 0.0275, INTER, CREAM, 0.95, 0.80)], d=t - T115 + 0.45, on=t - T115 + 0.05)
            self.print(0.250, 0.235, 0.38, 0.150, [('PAYMENT SHARE', 0.050, STEN, INK, 0.33), ('PEAKED IN 2023', 0.036, INTER, RED, 0.76)], d=t - TPAY + 0.05, up=0.4, threads=True)
        else:
            self.board(0.805, 0.215, 0.34, 0.255, [('9.5 YEARS', 0.094, STEN, TEAL, 1.15, 0.38), ('DOWN-PAYMENT CLOCK, 2025', 0.0290, INTER, CREAM, 0.95, 0.80)], on=t - T25 + 0.15)
        return self.done(f, dark=ss((t - 456.22) / 0.25) if t < 456.6 else 1.0)


HX = [-5.6, -2.8, 0.0, 2.8, 5.6]
T6, TMORE, TTRI = w(S2, '6%'), w(S2, 'more', 1), w(S2, 'tripled')


class Loose(World):
    """Five mortgages, five houses; one has a rate of 6% or more."""

    def __init__(self, W, H):
        super().__init__(W, H)
        sys.path.insert(0, os.path.join(PROD, 'improve'))
        import lockin                                                                              # noqa: F401  (adds 'owner')
        o = self.o = Actor('owner', 1.35, 1.7, yaw=0.3)
        o.look(510, yaw=0.45, smile=0.0, worry=0.3)
        o.look(w(S1, 'loosening'), yaw=0.55, pitch=0.05, brow=0.5, smile=0.25, worry=0.0)
        o.look(T6 + 0.3, yaw=-0.35, gx=-0.3, smile=0.45)
        o.look(TMORE, yaw=0.35, smile=0.6)
        self.n = [Actor('p2', -4.35, 0.6, yaw=0.4), Actor('p5', 6.95, 2.4, yaw=-0.5)]
        for q, d in zip(self.n, (1, -1)):
            q.look(510, yaw=0.55 * d, worry=0.35, smile=-0.15)

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(517.2, (0.10, 1.75, -11.6), 0.92, 0.540), (527.4, (0.10, 1.75, -10.9), 0.92, 0.530, 'lin')], t))
        E = self.era('2025')
        self.sky(E, sun=0.62, t=t)
        self.hills(E)
        on = ss((t - T6 + 0.1) / 0.3)
        self.field(E, [(HX[i], 1.0, 4.0, 1.9, tuple((0.75 + 0.4 * on if i == 2 else 0.30) * v for v in (0.62, 0.42, 0.22))) for i in range(5)] + [(1.2, 1.2, 0.4, 1.8, (0.34, 0.24, 0.13))])
        for i, x in enumerate((-8.6, -4.2, 0.0, 4.3, 8.8)):
            self.tree('s%d' % i, x, 8.6, 3.7 + 0.3 * (i % 3), 3 + 2 * i, t, E)
        self.ground(E, walk=(1.2, -5.2), paths=[((x, 4.6), (x, 1.2), 0.30) for x in HX])
        for i, x in enumerate(HX):
            self.house('v%d' % i, x, 5.0, ('sage', 'rose', 'cream', 'blue', 'white')[i], s=0.27, t=t, win=(1, 1) if i == 2 else (0.35, 0.35), lit=1.0 if i == 2 else 0.35, ppm=170)
        for i, x in enumerate(HX):                                                                  # each loan's rate, on its lawn
            xx, h = x - (0.0 if i != 2 else 0.0), 0.70 if i != 2 else 0.80
            g = on if i == 2 else ss((t - w(S2, 'mortgages')) / 0.3)
            self.rect(2.30, xx - 0.03, xx + 0.03, 0, h - 0.6, (150, 146, 134), tile=120)
            self.rect(2.28, xx - 0.92, xx + 0.92, h - 0.62, h + 0.06, (22, 28, 38), r=0.05, light=0.95)
            if g > 0:
                self.lamps('6% OR MORE' if i == 2 else 'UNDER 6%', xx, h - 0.40, 2.26, 0.27 if i == 2 else 0.25, CORAL if i == 2 else CREAM, g=(1.3 if i == 2 else 0.55) * g)
        for q in self.n:
            q.draw(self, t, 0.45, light=(0.60, 0.62, 0.62), rim=0.35)
        self.o.draw(self, t, 0.30, light=(1.0, 0.88, 0.72), rim=0.8)
        self.board(0.745, 0.180, 0.44, 0.235, [('MORE THAN 1 IN 5', 0.080, STEN, CORAL, 1.15, 0.37), ('NEARLY TRIPLE THE SHARE IN 2021', 0.030, INTER, CREAM, 0.95, 0.79)], d=t - TTRI + 0.4, on=t - TTRI)
        return self.done(f)


TR, TP, TW = w(A1, 'rates'), w(A1, 'prices'), w(A1, 'pay', 1)
T20, TNONE, TFOR, TMEAS, TNOW = w(A1, '2020'), w(A2), w(A2, 'forecast'), w(A3), w(A3, 'now')
HW25, HW20 = 2.25, 2.25 / 1.46                                                                      # a full-time worker's payment share, 2025 and 2020, to scale
WX = [-4.15, 0.25, 4.65]


class Three(SW.Scene):
    """Three walls of the same height, each with one thing changed."""

    def __init__(self, W, H):
        World.__init__(self, W, H)
        self.ps = [Actor('single_m', WX[0] - 1.35, 3.1, yaw=0.62), Actor('p4', WX[1] - 1.35, 1.2, yaw=0.62), Actor('single_w', WX[2] - 1.35, 5.2, yaw=0.62)]
        for i, q in enumerate(self.ps):
            a, b = self.span(i)
            q.look(520, yaw=0.72, pitch=0.18, gy=0.35, worry=0.4, smile=-0.15)
            q.look(a + 0.15, pitch=0.02, gy=0.05, brow=0.85, open=0.25, smile=0.5, worry=0.0)
            q.look(b + 0.10, pitch=0.24, gy=0.5, brow=0.4, open=0.1, smile=-0.35, worry=0.75)
            q.look(b + 1.2, open=0.0)
            q.look(TMEAS + 0.1 * i, pitch=0.30, gy=0.55, smile=-0.2)

    @staticmethod
    def span(i):
        """When a wall drops, and when it stands up again: before the next one is named."""
        return ((TR + 0.25, TP - 0.30), (TP + 0.55, TW - 0.35), (TW + 0.25, TNONE + 0.15))[i]

    def h(self, i, t):
        a, b = self.span(i)
        u = ss((t - a) / 0.55) * (1 - ss((t - b) / 0.45))
        return lerp(HW25, HW20, u), u

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(527.3, (0.42, 1.90, -12.6), 0.92, 0.545), (550.7, (0.42, 1.90, -12.2), 0.92, 0.540, 'lin')], t))
        E = self.era('2025')
        self.sky(E, sun=0.5, t=t)
        self.hills(E)
        H_ = [self.h(i, t) for i in range(3)]
        self.field(E, [(WX[i] + 1.1, 1.3, 4.8, 2.4, (0.70, 0.47, 0.24)) for i in range(3)] + [(WX[i] - 1.3, 1.2, 0.0, 1.4, tuple(H_[i][1] * v + 0.05 for v in (0.55, 0.38, 0.19))) for i in range(3)])
        for i, x in enumerate((-9.4, -2.2, 2.6, 9.8)):
            self.tree('s%d' % i, x, 9.0, 4.6 + 0.4 * (i % 2), 5 + 3 * i, t, E)
        self.ground(E, walk=(1.4, -6.5))
        for i in range(3):
            self.house('h%d' % i, WX[i] + 1.15, 5.2, ('cream', 'rose', 'sage')[i], s=0.40, t=t, ppm=190)
        self.fence(3.6, -16, 16, col=(196, 200, 190), h=0.8)
        order = sorted(range(3), key=lambda i: -abs(WX[i] - self.th.ex))
        for i in order:
            h, u = H_[i]
            z0 = SW.Z0
            self.wall(WX[i] - 0.72, WX[i] + 0.72, h, 'x%d' % i, (('IF ONLY', 'IF ONLY', 'IF ONLY')[i], ('RATES FELL', 'PRICES FELL', 'PAY ROSE')[i]), (186, 104, 78), 0.3 + u)
        a20 = ss((t - T20 + 0.2) / 0.4)
        ms = ss((t - TMEAS) / 0.5)
        for i in range(3):
            h, u = H_[i]
            x = WX[i]
            if a20 > 0:                                                                            # where the wall stood in 2020
                self.rail(SW.Z0 - 0.03, [(x - 0.86, HW20 + 0.03), (x - 0.86 + 1.72 * a20, HW20 + 0.03)], 0.055, col=(120, 236, 230), gain=1.15)
                self.rect(SW.Z0 - 0.04, x + 0.62, x + 1.24, HW20 - 0.13, HW20 + 0.19, (20, 60, 66), r=0.03, light=0.95)
                self.lamps('2020', x + 0.93, HW20 - 0.05, SW.Z0 - 0.05, 0.19, TEAL, g=1.1 * a20)
            if ms > 0:                                                                             # and how far that is now
                y0, y1 = HW20 + 0.10, lerp(HW20 + 0.12, HW25 - 0.02, ms)
                self.rail(SW.Z0 - 0.05, [(x - 0.45, y0), (x - 0.45, y1)], 0.10, col=(255, 120, 78), gain=1.35)
                self.card(SW.Z0 - 0.05, lambda c, X, s, x=x, y1=y1: c.drawPath(poly([X(x - 0.62, y1 - 0.10), X(x - 0.28, y1 - 0.10), X(x - 0.45, y1 + 0.10)]), self.th.paper((255, 120, 78), tile_px=100)), (x - 0.7, x - 0.2, y1 - 0.2, y1 + 0.2), light=1.3)
            a, b = self.span(i)
            tw = (w(A1, 'near'), w(A1, '31'), w(A1, '46'))[i]
            on = ss((t - tw + 0.15) / 0.25)
            if t > a - 0.3:
                g = lerp(0.62, 1.2, ss(u + 0.0)) * on
                top = HW25 + 0.20
                d = settle(t - a + 0.3, 0.4)
                y = top + 1.4 * (1 - d)
                self.rect(SW.Z0 - 0.02, x - 1.12, x + 1.12, y, y + 0.86, (20, 24, 32), r=0.05, light=0.95)
                self.lamps(('NEAR 3%', '31% LOWER', '46% HIGHER')[i], x, y + 0.38, SW.Z0 - 0.03, 0.33, GOLD, g=g)
                self.lamps(('RATES', 'PRICES', 'PAY')[i], x, y + 0.12, SW.Z0 - 0.03, 0.16, CREAM, font=INTER, g=0.95 * on)
            if i and t > a - 0.1:
                self.lamps('OR', (WX[i - 1] + WX[i]) / 2, HW25 + 0.48, SW.Z0 - 0.03, 0.30, CREAM, g=1.0 * ss((t - a + 0.1) / 0.3))
        for i, q in enumerate(self.ps):
            u = H_[i][1]
            q.draw(self, t, 0.0, light=(lerp(0.56, 1.02, u), lerp(0.60, 0.90, u), lerp(0.62, 0.72, u)), rim=0.3 + 0.6 * u)
        if t < TR - 0.2:
            self.print(0.5, 0.235, 0.60, 0.150, [('BACK TO A 2020 PAYMENT', 0.052, STEN, INK, 0.33), ('ANY ONE OF THREE THINGS, ON ITS OWN', 0.031, INTER, RED, 0.77)], d=t - w(A1, 'back') + 0.1, up=0.4, threads=True, a=1 - ss((t - TR + 0.55) / 0.3))
        if t > TFOR - 0.2:
            self.print(0.770, 0.075, 0.30, 0.085, [('NOT A FORECAST', 0.044, STEN, RED, 0.5)], d=t - TFOR + 0.2, up=0.25, threads=False)
        return self.done(f, dark=1 - ss((t - 550.25) / 0.38))


REG = json.load(open(os.path.join(HERE, 'data', 'us_regions.json')))['regions']
RG = {'WEST': (5.56, -4.35, 5.2, (196, 128, 84), 'ABOUT 5.5', w(R3, 'five'), 'p1'), 'MIDWEST': (4.51, -0.35, 6.1, (122, 152, 110), 'ABOUT 4.5', w(R3, 'four'), 'p6'),
      'SOUTH': (4.62, 2.35, 2.7, (190, 152, 84), 'ABOUT 4.5', w(R3, 'four') + 0.9, 'p2'), 'NORTHEAST': (7.89, 5.62, 6.6, (106, 134, 168), 'NEARLY 8', w(R3, 'nearly'), 'p4')}
Y75 = {'WEST': 3.33, 'MIDWEST': 3.15, 'SOUTH': 3.54, 'NORTHEAST': 3.57}                                    # between 3.15 and 3.57 in every region
BH = 0.40
T75, T3, TBY, TFEW, TLESS = w(R2, '1975'), w(R2, 'three'), w(R3), w(R3, 'few'), w(R3, 'less')


class Region(World):
    S = 0.0150

    def __init__(self, W, H):
        super().__init__(W, H)
        self.ps = {}
        for i, (n, r) in enumerate(RG.items()):
            q = self.ps[n] = Actor(r[6], r[1] - 1.15, 1.3 * i + 0.4, yaw=0.62)
            q.look(610, yaw=0.72, smile=0.3, pitch=0.1, gy=0.2)
            q.look(r[5] - 0.2, pitch=0.38, gy=0.75, brow=0.8, open=0.2, smile=-0.1, worry=0.4)
            q.look(r[5] + 1.4, open=0.0, worry=0.6, smile=-0.35)
        self.map = None

    def mapimg(self):
        W, H, k = 975 * 2, 610 * 2, 2.0
        sf = skia.Surface(W, H)
        c = sf.getCanvas()
        c.clear(0)
        for n, r in RG.items():
            p = skia.Path()
            for ring in REG[n]:
                p.addPoly([skia.Point(x * k, y * k) for x, y in ring], True)
            c.drawPath(p, self.th.paper(r[3], tile_px=420, seed=len(n)))
            c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2, Color=skia.Color(30, 26, 22, 90)))
        u = {}
        for n in RG:                                                                               # a heavier line where two regions meet, from the union of each
            p = skia.Path()
            for ring in REG[n]:
                q = skia.Path()
                q.addPoly([skia.Point(x * k, y * k) for x, y in ring], True)
                p = skia.Op(p, q, skia.PathOp.kUnion_PathOp)
            c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, Color=skia.Color(250, 240, 214, 235)))
        return sf.makeImageSnapshot()

    def gx(self, x, y):
        return (x - 487.5) * self.S, (600 - y) * self.S

    def frame(self, f):
        t = f / FPS
        th, k = self.th, self.k
        self.start(self.path([(620.2, (0.15, 6.3, -13.2), 0.92, 0.075), (TBY, (0.15, 6.3, -12.7), 0.92, 0.070, 'lin'), (TBY + 1.2, (0.35, 6.3, -13.0), 0.92, 0.085), (648.2, (0.35, 6.3, -12.5), 0.92, 0.080, 'lin')], t))
        u = ss((t - TBY) / 1.2)
        E = self.era('1970', '2025', u)
        self.sky(E, sun=0.5, t=t)
        E = dict(E, amb=tuple(v * 0.95 for v in E['amb']))
        rise = {n: ss((t - TBY - 0.4) / 0.6) * lerp(0.0, 1.0, 0) + ss((t - r[5] + 0.65) / 0.9) for n, r in RG.items()}
        self.field(E, [(r[1], 1.6, r[2], 2.4, tuple(0.62 * v for v in GOLD)) for n, r in RG.items()] + [(0, 0, 4, 8.0, (0.16, 0.13, 0.09))])
        self.ground(E, walk=None, lawn=(30, 66, 82) if u > 0.5 else (52, 78, 72))
        if self.map is None:
            self.map = self.mapimg()
        im = self.map
        q = [th.proj(*((lambda g: (g[0], 0.0, g[1]))(self.gx(*p)))) for p in ((0, 0), (975, 0), (975, 610), (0, 610))]
        m = skia.Matrix()
        m.setPolyToPoly([skia.Point(0, 0), skia.Point(im.width(), 0), skia.Point(im.width(), im.height()), skia.Point(0, im.height())], [skia.Point(*p) for p in q])
        smp = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

        def mp(c):
            c.concat(m)
            c.drawImage(im, 0, 0, smp)
        th.sheet(mp, light=self.F, gain=1.05, shadow=(0, 7 * k, 7 * k, 0.55))
        for n, r in sorted(RG.items(), key=lambda v: -v[1][2]):
            a0 = settle(t - (w(R1, 'you') + 0.16 * list(RG).index(n)), 0.45)
            if a0 <= 0:
                continue
            yrs = lerp(Y75[n], r[0], rise[n])
            self.col(n, r[1], r[2], yrs * a0 if a0 < 1 else yrs, r[3], t)
        L = tuple(lerp(a, b, u) for a, b in zip((1.0, 0.86, 0.66), (0.90, 0.88, 0.84)))
        for n, r in sorted(RG.items(), key=lambda v: -v[1][2]):
            self.ps[n].draw(self, t, r[2] - 0.25, light=L, rim=0.6)
        a = 1 - ss((t - TBY + 0.1) / 0.3)
        if a > 0:
            self.board(0.735, 0.180, 0.42, 0.225, [('ABOUT 3 TO 3.5 YEARS', 0.066, STEN, GOLD, 1.1, 0.37), ('EVERY REGION, 1975', 0.033, INTER, CREAM, 0.95, 0.79)], d=t - T3 + 0.3, on=t - T3, a=a)
        if t > TBY:
            self.board(0.092, 0.195, 0.145, 0.100, [('2025', 0.062, STEN, TEAL, 1.1, 0.5)], d=t - TBY, on=t - TBY - 0.3)
        for n, r in RG.items():                                                                     # the name of each region at the foot; its figure over its roof
            X, Y = th.proj(r[1], 0, r[2] - 0.6)
            an = ss((t - w(R1, 'you') - 0.5) / 0.4)
            if an > 0:
                self.print(X / self.W, Y / self.H + 0.022, 0.135 if n != 'NORTHEAST' else 0.150, 0.048, [(n, 0.031, INTER, INK, 0.5)], a=an)
            if t > r[5] - 0.35:
                X, Y = th.proj(r[1], r[0] * BH + 1.42, r[2])
                self.board(X / self.W, Y / self.H - 0.062, 0.158, 0.098, [(r[4], 0.049, STEN, CORAL if n == 'NORTHEAST' else GOLD, 1.2, 0.5)], d=t - r[5] + 0.35, on=t - r[5], up=0.10, threads=False)
        if t > TFEW - 0.2:
            X, Y = th.proj(RG['NORTHEAST'][1], 1.2, RG['NORTHEAST'][2])
            self.print(0.880, 0.480, 0.205, 0.125, [('FEW NEW HOMES SELL', 0.024, INTER, INK, 0.32), ('LESS PRECISE', 0.036, STEN, RED, 0.72)] if t > TLESS - 0.1 else [('FEW NEW HOMES SELL', 0.024, INTER, INK, 0.32)], d=t - TFEW + 0.2, slide=0.3)
        return self.done(f, dark=(1 - ss((t - 647.55) / 0.35)))

    def col(self, n, x, z, yrs, col, t):
        th, wd = self.th, 1.45
        self.shade(x, z, wd / 2 + 0.25, 0.6, ry=0.16)

        def d(c, X, s):
            y, i = 0.0, 0
            while y < yrs - 1e-3:
                h = min(1.0, yrs - y)
                a, b = X(x - wd / 2, (y + h) * BH), X(x + wd / 2, y * BH)
                c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), th.paper(tuple(int(v * (1 + 0.05 * ((i * 7) % 3 - 1))) for v in (216, 198, 162)), tile_px=260))
                c.drawLine(a[0], a[1] + self.k, b[0], a[1] + self.k, th.flat((1, 0.96, 0.85), 0.55, stroke=2.2 * self.k))
                c.drawLine(a[0], b[1] - self.k, b[0], b[1] - self.k, th.flat((0, 0, 0), 0.5, stroke=2.2 * self.k))
                y += h
                i += 1
        self.card(z, d, (x - wd / 2 - 0.05, x + wd / 2 + 0.05, -0.02, yrs * BH + 0.05))
        self.house('r' + n, x, z + 0.04, {'WEST': 'rose', 'MIDWEST': 'sage', 'SOUTH': 'cream', 'NORTHEAST': 'blue'}[n], s=0.27, y=yrs * BH, t=t, shrubs=False, ppm=170)


PARTS = {
    'peak': (Peak, 13688, 14144, [(456.7, 471.3, 'MODEL', 'Down-payment clock, 2022 and 2025  \u00b7  Census')]),
    'loose': (Loose, 15518, 15821, [(517.6, 527.2, 'MEASURED', 'Outstanding mortgages by rate  \u00b7  FHFA')]),
    'three': (Three, 15822, 16520, [(527.7, 550.2, 'MODEL', 'Payment share, median full-time worker  \u00b7  Census, FHFA')]),
    'region': (Region, 18608, 19445, [(620.6, 647.4, 'MEASURED', 'Years of local income for a new home  \u00b7  Census')])}

if __name__ == '__main__':
    K, F0, F1, TAG = PARTS[sys.argv.pop(1)]
    main(K, F0, F1, TAG)
