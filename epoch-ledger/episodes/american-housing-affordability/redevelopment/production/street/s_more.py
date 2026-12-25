#!/usr/bin/env python3
"""More passages on the street (chapters 3 and 4). Each part is its own range of film frames:

peak     456.27 to 471.50 (13688-14144)  the numbered walk reaches 11.5 stones in 2022, and comes back only to 9.5
night    471.50 to 493.70 (14145-14810)  a hillside at night, twenty houses: the warm windows are the rates under 4%
loose    517.27 to 527.40 (15518-15821)  one house in five has a rate of 6% or more; its owner can move without losing much
three    527.40 to 550.66 (15822-16520)  three separate what-ifs, one wall each: each falls to its 2020 mark alone, and stands up again
young    606.20 to 620.27 (18185-18607)  ten households headed by someone under 35, and how many hold a key
region   620.27 to 647.95 (18608-19445)  the four Census regions on their map, each with its years of income

    s_more.py PART still T[,T...] OUT.jpg [W H COLS]  |  s_more.py PART chunk I N OUT.mp4 [W H]
"""
from world import *                                                                                      # noqa: F401,F403
import duo                                                                                                # noqa: E402
from folk import V                                                                                         # noqa: E402
import s_end as SE
import s_walls as SW

L1, L2, A1, A2, A3 = 'c3_05.1', 'c3_05.2', 'c3_09.1', 'c3_09.2', 'c3_09.3'
S1, S2 = 'c3_08.1', 'c3_08.2'
R1, R2, R3 = 'c4_05.1', 'c4_05.2', 'c4_05.3'
T22, T115, TPAY, T25, TREL = w(L1, '2022'), w(L1, '11'), w(L1, 'payment'), w(L2, '2025'), w(L2, 'relief')


class Peak(SE.Side):
    SIGN = 1.6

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
            self.print(0.250, 0.235, 0.38, 0.150, [('PAYMENT SHARE', 0.050, STEN, INK, 0.33), ('PEAKED IN 2023', 0.036, INTER, RED, 0.76)], d=t - TPAY + 0.05, up=0.4, threads=True, out=t - T25 + 0.62)
        else:
            self.board(0.805, 0.215, 0.34, 0.255, [('9.5 YEARS', 0.094, STEN, TEAL, 1.15, 0.38), ('DOWN-PAYMENT CLOCK, 2025', 0.0290, INTER, CREAM, 0.95, 0.80)], on=t - T25 + 0.15)
        return self.done(f, dark=ss((t - 456.22) / 0.25) if t < 456.6 else 1.0)


HX = [-5.6, -2.8, 0.0, 2.8, 5.6]
T6, TMORE, TTRI = w(S2, '6%'), w(S2, 'more', 1), w(S2, 'tripled')


class Mover(duo.Person):
    """The homeowner of the lock-in, walking on with the same box: both hands under it, and it settles at every footfall."""
    WB, HB = 0.62, 0.40                                                                             # the box, its width and height

    def __init__(self, x):
        super().__init__('owner', x, 1.7, yaw=0.5)

    def base(self, t):
        self.raw = True
        po = super().pose(t)
        self.raw = False
        return self.heft(po, t)

    def heft(self, po, t):
        po['pelvis'] = po['pelvis'] + V(-0.030, -0.018, 0)
        po['lean'] = po.get('lean', 0.0) - 0.085
        return po

    def act(self, po, S, S1, t):
        return po if getattr(self, 'raw', False) else super().act(po, S, S1, t)

    def jolt(self, t):
        return sum(math.exp(-8 * (t - c)) * math.sin(16 * (t - c)) for wk in self.walks for c, _ in wk.land if 0 < t - c < 0.6)

    def box_at(self, t, po=None):
        px, py = self.base(t)['pelvis'][:2]
        return px + 0.500, py + 0.045 - 0.020 * self.jolt(t)

    def pose(self, t):
        if getattr(self, 'raw', False):
            return super().pose(t)
        po = self.heft(super().pose(t), t)
        bx, by = self.box_at(t)
        po = dict(po, arms=dict(po['arms']))
        n = self.reach(po, 'near', bx - 0.255, by - 0.030, 1.0, (-0.75, -0.75), dict(z=-0.13, bz=-0.30, hand=(0.92, 0.10, -0.12), palm=(-0.1, 1.0, 0.05), curl=0.30, spread=0.22))
        q = self.reach(po, 'far', bx + 0.285, by - 0.045, 1.0, (0.1, -1.0), dict(z=0.02, bz=0.35, hand=(0.80, 0.30, -0.55), palm=(-0.25, 1.0, 0.25), curl=0.30, spread=0.35))
        n['layer'], q['layer'] = False, True
        return po


class Loose(World):
    """Five mortgages, five houses. The owner who stayed put picks his box up and moves; the new loan is at 6% or more."""
    WB, HB = Mover.WB, Mover.HB

    def __init__(self, W, H):
        super().__init__(W, H)
        o = self.o = Mover(-4.75)
        self.t_there = o.walk(-1.36, 516.70, step=0.38, tstep=0.45)
        o.look(510, yaw=0.80, smile=0.15, worry=0.1)
        o.look(w(S1, 'loosening'), smile=0.35, brow=0.3, worry=0.0)
        o.look(self.t_there + 0.1, yaw=0.62, body=0.60, pitch=0.10, gx=0.35, smile=0.45)
        o.look(TTRI + 0.2, yaw=0.40, pitch=0.16, gy=0.3, brow=0.6)
        self.n = [Actor('p2', 3.64, 0.6, yaw=-0.4)]
        for q, k in zip(self.n, (0.0,)):
            q.look(510, yaw=-0.60, worry=0.1, smile=0.0, gx=-0.3)
            q.look(T6 + 0.2 + k, brow=0.6, smile=0.15)
            q.look(TTRI + 0.2 + k, yaw=-0.25, pitch=0.16, gx=0.0, gy=0.3, brow=0.5)

    def box(self, t, po, z):
        bx, by = self.o.box_at(t)
        a, b, y0, y1 = bx - self.WB / 2, bx + self.WB / 2, by, by + self.HB
        L = (0.92, 0.80, 0.66)
        self.rect(z, b - 0.01, b + 0.05, y0 + 0.02, y1 + 0.02, (124, 88, 52), light=L, shadow=None)
        self.rect(z, a, b, y0, y1, (186, 138, 86), light=L, edge=0.7)
        self.rect(z - 0.004, bx - 0.05, bx + 0.05, y1 - 0.07, y1, (222, 196, 146), light=L, edge=0, shadow=None)
        self.ink('KITCHEN', bx, by + 0.12, z - 0.01, 0.105, (52, 38, 26), light=1.0)

    def lawn_sign(self, i, x, t):
        """Each loan's rate comes up out of the lawn as it is named."""
        me = i == 2
        d = t - (T6 - 0.14 if me else w(S2, 'mortgages') - 0.15 + 0.07 * abs(i - 2))
        if d <= 0:
            return
        u = ss(d / 0.22) + (0.05 * math.exp(-9 * (d - 0.22)) * math.sin(24 * (d - 0.22)) if d > 0.22 else 0.0)
        z, hw, h = 2.30, 1.10 if me else 1.02, 0.66
        y1 = (0.98 if me else 0.86) * u
        x = x + (0.62 if me else 0.0)
        self.rect(z + 0.02, x - 0.035, x + 0.035, 0, max(0.02, y1 - h + 0.05), (150, 146, 134), tile=120)
        lo = max(0.02, y1 - h)
        self.rect(z, x - hw, x + hw, lo, max(lo + 0.03, y1), (22, 28, 38), r=0.05, light=0.95)
        g = ss((u - 0.75) / 0.25)
        if g > 0:
            self.lamps('6% OR MORE' if me else 'UNDER 6%', x, y1 - h + 0.20, z - 0.02, 0.29, CORAL if me else CREAM, g=(1.35 if me else 0.75) * g)

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(517.2, (0.10, 1.62, -10.4), 0.92, 0.485), (527.4, (0.10, 1.62, -10.0), 0.92, 0.481, 'lin')], t))
        E = self.era('2025')
        self.sky(E, sun=0.62, t=t)
        self.hills(E)
        on = ss((t - T6 + 0.1) / 0.3)
        ox = self.o.pose(t)['pelvis'][0]
        self.field(E, [(HX[i], 1.3, 4.0, 2.3, tuple((0.55 + 0.6 * on if i == 2 else 0.40) * v for v in (0.62, 0.42, 0.22))) for i in range(5)] + [(ox, 1.2, 0.4, 1.8, (0.34, 0.24, 0.13))])
        for i, x in enumerate((-8.6, -4.2, 0.0, 4.3, 8.8)):
            self.tree('s%d' % i, x, 8.6, 4.6 + 0.3 * (i % 3), 3 + 2 * i, t, E)
        self.ground(E, walk=(1.2, -5.2), paths=[((x, 4.0), (x, 1.2), 0.30) for x in HX])
        for i, x in enumerate(HX):
            lit = 0.35 + 0.75 * on if i == 2 else 0.60
            self.house('v%d' % i, x, 4.4, ('sage', 'rose', 'cream', 'blue', 'white')[i], s=0.355, t=t, win=(lit, lit), lit=lit, ppm=210)
        for i, x in enumerate(HX):
            self.lawn_sign(i, x, t)
        for q in self.n:
            q.draw(self, t, 0.45, light=(0.66, 0.68, 0.68), rim=0.45)
        po, L = self.o.pose(t), (1.0, 0.88, 0.72)
        q, kw = self.o.place(po, 0.30), dict(key=(0.55, -0.75), rim=0.68)
        S = duo.draw_one(self, self.o.f, q, L, kw, 0.6, only='body')
        self.box(t, po, 0.29)
        duo.draw_one(self, self.o.f, q, L, kw, 0.0, only='arms', S=S)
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
            self.wall(WX[i] - 0.72, WX[i] + 0.72, h, 'x%d' % i, ('', ''), (186, 104, 78), 0.3 + u)
            z = SW.Z0 - 0.022                                                                      # what is changed, and only that
            self.rect(z, WX[i] - 0.68, WX[i] + 0.68, 0.24, 1.30, (238, 230, 208), r=0.02, light=0.95)
            for s, y, cap, col in (('IF ONLY', 1.00, 0.17, INK), (('RATES', 'PRICES', 'PAY')[i], 0.66, 0.245, RED), (('FELL', 'FELL', 'ROSE')[i], 0.36, 0.20, INK)):
                self.ink(s, WX[i], y, z - 0.01, cap, col, light=1.0)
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
                self.lamps(('NEAR 3%', '31% LOWER', '46% HIGHER')[i], x, y + 0.39, SW.Z0 - 0.03, 0.285, GOLD, g=g)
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
        self.ground(E, walk=None, lawn=tuple(int(round(lerp(a_, b_, u))) for a_, b_ in zip((52, 78, 72), (30, 66, 82))))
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
        if t < TBY:                                                                                 # 1975's figure lifts away before 2025 drops in
            self.board(0.735, 0.180, 0.42, 0.225, [('ABOUT 3 TO 3.5 YEARS', 0.066, STEN, GOLD, 1.1, 0.37), ('EVERY REGION, 1975', 0.033, INTER, CREAM, 0.95, 0.79)], d=t - T3 + 0.3, on=t - T3, out=t - TBY + 0.36)
        if t > TBY:
            self.board(0.092, 0.195, 0.145, 0.100, [('2025', 0.062, STEN, TEAL, 1.1, 0.5)], d=t - TBY, on=t - TBY - 0.3)
        for n, r in RG.items():                                                                     # the name of each region at the foot; its figure over its roof
            X, Y = th.proj(r[1], 0, r[2] - 0.6)
            an = ss((t - w(R1, 'you') - 0.5) / 0.4)
            if an > 0:
                self.print(X / self.W, Y / self.H + 0.022, 0.135 if n != 'NORTHEAST' else 0.150, 0.048, [(n, 0.031, INTER, INK, 0.5)], a=an)
            if t > r[5] - 0.35:
                X, Y = th.proj(r[1], r[0] * BH + 1.42, r[2])
                self.board(X / self.W + {'MIDWEST': -0.020, 'SOUTH': 0.004}.get(n, 0.0), Y / self.H - 0.062, 0.158, 0.098, [(r[4], 0.049, STEN, CORAL if n == 'NORTHEAST' else GOLD, 1.2, 0.5)], d=t - r[5] + 0.35, on=t - r[5], up=0.10, threads=False)
        if t > TFEW - 0.2:
            X, Y = th.proj(RG['NORTHEAST'][1], 1.2, RG['NORTHEAST'][2])
            few = [('FEW NEW', 0.033, INTER, INK, 0.20), ('HOMES SELL', 0.033, INTER, INK, 0.45)]
            self.print(0.900, 0.490, 0.175, 0.200, few + [('LESS PRECISE', 0.042, STEN, RED, 0.79)] if t > TLESS - 0.1 else few, d=t - TFEW + 0.2, slide=0.3)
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


N1, N2, N3 = 'c3_06.1', 'c3_06.2', 'c3_06.3'
TSTILL, TALM, TMID, THALF, TNEW, T61 = w(N1, 'still'), w(N2, 'almost'), w(N3, 'mid-2026'), w(N3, 'half'), w(N3, 'new'), w(N3, 'about', 1)
NIGHT = dict(sky=[(0.006, 0.010, 0.026), (0.014, 0.026, 0.056), (0.030, 0.052, 0.090), (0.075, 0.095, 0.130)], glow=(0.10, 0.12, 0.17), hill=(44, 58, 82), lawn=(40, 62, 66),
             amb=(0.27, 0.32, 0.44), tree=(24, 40, 48), stars=1.0)
HILL = [(4.0, 0.0, 6, 2.42, 0.0), (7.6, 1.05, 7, 2.55, 0.0), (11.4, 2.25, 7, 3.05, 0.0)]            # depth, height of the terrace, houses, spacing
SPOTS = [((i - (n - 1) / 2) * dx, y, z) for z, y, n, dx, _ in HILL for i in range(n)]
WARM = [0, 2, 3, 6, 7, 9, 10, 12, 13, 15, 16, 18, 19]                                              # 13 of 20 (64.2%)
COOL = [2, 10, 16]                                                                                  # 10 of 20 (49.1%)
BUY = 4                                                                                             # the house the new loan buys


class Night(World):
    """Twenty houses on a hillside, one for each twentieth of the country's mortgages."""

    def __init__(self, W, H):
        super().__init__(W, H)
        q = self.q = Actor('single_m', 7.4, 2.2, yaw=-0.6)
        te = q.walk(2.30, TNEW - 1.7, step=0.44, tstep=0.44)
        q.look(480, yaw=-0.6, smile=0.2)
        q.look(te + 0.1, yaw=0.55, pitch=0.14, gx=0.4, gy=0.3, smile=0.35)
        q.look(T61, brow=0.75, smile=-0.35, worry=0.6)

    def frame(self, f):
        t = f / FPS
        th = self.th
        self.start(self.path([(471.4, (0.0, 2.7, -9.6), 0.92, 0.430), (493.8, (0.0, 2.7, -8.9), 0.92, 0.418, 'lin')], t))
        E = NIGHT
        self.sky(E, sun=0.75, t=t, clouds=0.15)
        self.hills(E, gain=0.8)
        g, c_ = [], []
        for i in range(20):
            on = ss((t - (TSTILL - 0.9 + 0.13 * WARM.index(i))) / 0.25) if i in WARM else 0.0
            if i in COOL:
                on *= 1 - ss((t - THALF + 0.5 - 0.28 * COOL.index(i)) / 0.3)
            g.append(on)
        buy = ss((t - T61 + 0.1) / 0.3)
        self.field(E, [(x, y + 0.7, z - 0.8, 1.35, tuple(0.62 * g[i] * v for v in (0.95, 0.62, 0.28))) for i, (x, y, z) in enumerate(SPOTS) if g[i] > 0.01]
                   + [(SPOTS[BUY][0], 0.8, 3.0, 1.6, (0.80 * buy, 0.34 * buy, 0.18 * buy)), (2.3, 1.2, 2.6, 1.5, (0.26, 0.22, 0.18))])
        self.ground(E, walk=(1.4, -5.2))
        for z, y, n, dx, _ in HILL[::-1]:
            if y > 0:                                                                              # the terrace the row stands on
                def bank(c, X, s, z=z, y=y):
                    p = skia.Path()
                    p.moveTo(*X(-20, -0.2))
                    p.lineTo(*X(-20, y - 0.10))
                    p.cubicTo(*X(-9, y + 0.16), *X(-5, y + 0.02), *X(0, y + 0.03))
                    p.cubicTo(*X(5, y + 0.04), *X(9, y + 0.16), *X(20, y - 0.10))
                    p.lineTo(*X(20, -0.2))
                    p.close()
                    c.drawPath(p, th.paper((46, 74, 76) if z < 9 else (40, 64, 74), tile_px=520, seed=int(z)))
                    th.edge(c, p, a=0.35)
                self.card(z - 0.5, bank, (-20, 20, -0.2, y + 0.3), shadow=None)
            for i, (x, yy, zz) in enumerate(SPOTS):
                if zz != z:
                    continue
                b = buy if i == BUY else 0.0
                self.house('n%d' % i, x, zz, ('cream', 'sage', 'rose', 'blue', 'white')[(i * 3) % 5], s=0.27, t=t, y=yy, win=(1.25 * g[i],) * 2, lit=max(g[i], b), gain=lerp(0.50, 1.05, max(g[i], 0.7 * b)),       # (a new loan is no warm window)
                           ppm=170, shrubs=z < 5)
        self.q.draw(self, t, 2.55, light=(0.72, 0.70, 0.70), rim=0.6, side=-1)
        if buy > 0:                                                                                 # the new loan's rate, on its lawn
            x = SPOTS[BUY][0]
            self.rect(2.42, x - 0.03, x + 0.03, 0, 0.3, (150, 146, 134), tile=120)
            self.rect(2.40, x - 0.62, x + 0.62, 0.16, 0.86, (22, 28, 38), r=0.05, light=0.95)
            self.lamps('6.1%', x, 0.34, 2.38, 0.38, CORAL, g=1.35 * buy)
        self.print(0.180, 0.222, 0.32, 0.135, [('WARM WINDOWS', 0.046, STEN, (120, 48, 6), 0.31), ('A RATE UNDER 4%', 0.034, INTER, INK, 0.75)], d=t - w(N1, 'cheap') + 0.1, up=0.4, threads=True, light=0.85)
        if t < T61 - 0.25:
            half = t > THALF - 0.6
            self.board(0.735, 0.195, 0.46, 0.225, [('ABOUT HALF' if half else 'ALMOST 2 IN 3', 0.082, STEN, GOLD, 1.2, 0.37), ('OF MORTGAGES, MID-2026' if half else 'OF MORTGAGES, END OF 2021', 0.032, INTER, CREAM, 0.95, 0.79)],
                       d=t - TALM + 0.45, on=t - (THALF if half else TALM), a=1 - ss((t - T61 + 0.55) / 0.25))
        else:
            self.board(0.735, 0.195, 0.46, 0.225, [('ABOUT 6.1%', 0.082, STEN, CORAL, 1.2, 0.37), ('NEW PURCHASE LOANS, END OF 2025', 0.032, INTER, CREAM, 0.95, 0.79)], d=t - T61 + 0.25, on=t - T61)
        return self.done(f)


Y1 = 'c4_04.1'
TU, T41, T82, TAND, T37, TY25 = w(Y1, 'under'), w(Y1, '41%'), w(Y1, '1982'), w(Y1, 'and'), w(Y1, '37%'), w(Y1, '2025')


class Young(World):
    """Ten people, each for ten households headed by someone under 35. A key: they own their home."""

    def __init__(self, W, H):
        super().__init__(W, H)
        self.ps = []
        for i, kind in enumerate(('p5', 'y1', 'p3', 'single_m', 'y2', 'p1', 'single_w', 'y3', 'p2', 'p6')):
            x = (i - 4.5) * 1.17
            q = Actor(kind, x - 1.6 - 0.12 * i, 0.9 + 1.31 * i, yaw=0.6)
            q.walk(x, 605.2 + 0.05 * i, step=0.40, tstep=0.40)
            q.look(607, yaw=0.12 if i % 2 else -0.12, body=0.0, smile=0.15, gx=0.0)
            if i < 4:
                q.look(T41 - 0.6 + 0.12 * i, smile=0.7, brow=0.4, pitch=0.05)
            else:
                q.look(T41 + 0.2 + 0.04 * i, yaw=-0.55, gx=-0.4, smile=-0.1, worry=0.3)
            if i == 3:
                q.look(T37 - 0.1, yaw=0.3, gx=0.3, gy=0.6, pitch=0.2, smile=-0.45, worry=0.7, brow=0.6)
            self.ps.append(q)

    def key(self, x, y, z, frac, a=1.0):
        """A house key as long as an arm, blade up; the part that is not there is an outline."""
        th = self.th
        h = 0.98

        def shape(X, s):
            p = skia.Path()
            p.addCircle(*X(x, y + 0.17), 0.17 * s)
            p.addRect(skia.Rect.MakeLTRB(*X(x - 0.045, y + h), *X(x + 0.045, y + 0.30)))
            for yy in (0.92, 0.76, 0.62):
                p.addRect(skia.Rect.MakeLTRB(*X(x + 0.03, y + yy), *X(x + 0.17, y + yy - 0.09)))
            q = skia.Path()
            q.addCircle(*X(x, y + 0.17), 0.075 * s)
            return skia.Op(skia.Op(p, skia.Path(), skia.PathOp.kUnion_PathOp), q, skia.PathOp.kDifference_PathOp)

        def d(c, X, s):
            p = shape(X, s)
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(*X(x - 0.4, y + h * frac), *X(x + 0.4, y - 0.1)))
            c.drawPath(p, th.paper((244, 190, 84), tile_px=160))
            th.edge(c, p, a=0.8)
            c.restore()
        if frac > 0.02 and a > 0.02:
            self.card(z, d, (x - 0.35, x + 0.35, y - 0.05, y + h + 0.05), light=1.25 * a + 0.05)
        if frac < 0.98 and a > 0.02:
            s = th.scale(z)
            X = lambda u, v: th.proj(u, v, z)
            p = shape(X, s)

            def ln(c):
                q = th.flat((1, 1, 1), 1.0, stroke=2.6 * self.k)
                q.setPathEffect(skia.DashPathEffect.Make([9 * self.k, 6 * self.k], 0))
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(*X(x - 0.4, y + h + 0.1), *X(x + 0.4, y + h * frac)))
                c.drawPath(p, q)
                c.restore()
            A, B = X(x - 0.35, y + h + 0.05), X(x + 0.35, y - 0.05)
            th.lamp(ln, (A[0], A[1], B[0], B[1]), CORAL, gain=0.9 * a, soft=3.0, softgain=0.1)

    def frame(self, f):
        t = f / FPS
        self.start(self.path([(606.1, (0.0, 1.85, -11.9), 0.92, 0.590), (620.4, (0.0, 1.85, -11.2), 0.92, 0.578, 'lin')], t))
        u = ss((t - TAND + 0.35) / 1.0)
        E = self.era('1981', '2025', u)
        self.sky(E, sun=0.5, t=t)
        self.hills(E)
        ka = [ss((t - T41 + 0.60 - 0.12 * i) / 0.35) for i in range(4)]
        self.field(E, [((i - 4.5) * 1.17, 1.9, 0.6, 1.1, tuple(0.50 * ka[i] * v for v in (0.95, 0.66, 0.30))) for i in range(4)] + [(3.6, 1.2, 0.6, 2.4, (0.10, 0.08, 0.05))])
        for i, x in enumerate((-9.0, -3.1, 3.2, 9.2)):
            self.tree('s%d' % i, x, 9.2, 4.4 + 0.4 * (i % 2), 5 + 3 * i, t, E)
        self.ground(E, walk=(1.5, -6.5))
        for i, x in enumerate((-6.0, 0.0, 6.0)):
            self.house('h%d' % i, x, 6.4, ('sage', 'cream', 'rose')[i], s=0.42, t=t, ppm=170)
        self.fence(4.4, -16, 16, col=(196, 200, 190), h=0.75)
        L = tuple(lerp(a, b, u) for a, b in zip((0.96, 0.80, 0.62), (0.86, 0.84, 0.80)))
        for i, q in enumerate(self.ps):
            po, held = q.pose(t), None
            fr = 1.0 if i < 3 else lerp(1.0, 0.70, ss((t - T37 + 0.25) / 0.5)) if i == 3 else 0.0
            if i < 4 and ka[i] > 0:                                                                 # the key goes up in the hand, by its ring
                u = ss((t - T41 + 0.75 - 0.12 * i) / 0.45)
                po = dict(po, arms=dict(po['arms']))
                px, py = po['pelvis'][:2]
                q.reach(po, 'L', px + 0.345, py + 0.80, u, (0.95, -0.55), dict(z=-0.10, bz=-0.20, hand=(0.06, 1.0, -0.06), palm=(-0.15, 0.0, -0.98), curl=0.55, spread=0.05))

                def held(wd, F, S, p, s, i=i, fr=fr):
                    wr, d, n, _ = F.hand_frame(S, p, s)
                    g = wr + d * 0.085 * F.k
                    self.key(g[0], g[1] - 0.045, g[2], fr, ka[i])
                held = {'L': held}
            q.draw(self, t, 0.35, po=po, held=held, light=tuple(v * (1.0 if i < 4 else 0.80) for v in L), rim=0.75 if i < 4 else 0.45)
        if t < T37 - 0.6:
            self.print(0.760, 0.215, 0.42, 0.170, [('EACH PERSON = 10 HOUSEHOLDS', 0.036, INTER, INK, 0.31), ('A KEY = THEY OWN THEIR HOME', 0.036, INTER, (120, 48, 6), 0.71)], d=t - TU + 0.2, up=0.4, threads=True, a=1 - ss((t - T37 + 0.95) / 0.3))
        self.board(0.250, 0.250, 0.40, 0.225, [('ABOUT 41%', 0.082, STEN, GOLD, 1.2, 0.37), ('OWNED THEIR HOME, 1982', 0.034, INTER, CREAM, 0.95, 0.79)], d=t - T41 + 0.35, on=t - T41)
        self.board(0.750, 0.250, 0.40, 0.225, [('ABOUT 37%', 0.082, STEN, TEAL, 1.2, 0.37), ('OWNED THEIR HOME, 2025', 0.034, INTER, CREAM, 0.95, 0.79)], d=t - T37 + 0.35, on=t - T37)
        return self.done(f)


PARTS = {
    'night': (Night, 14145, 14810, [(471.7, 493.5, 'MEASURED', 'Outstanding mortgages by rate  \u00b7  FHFA')]),
    'young': (Young, 18185, 18607, [(606.4, 620.1, 'MEASURED', 'Homeownership, householders under 35  \u00b7  Census')]),
    'peak': (Peak, 13688, 14144, [(456.7, 471.3, 'MODEL', 'Down-payment clock, 2022 and 2025  \u00b7  Census')]),
    'loose': (Loose, 15518, 15821, [(517.6, 527.2, 'MEASURED', 'Outstanding mortgages by rate  \u00b7  FHFA')]),
    'three': (Three, 15822, 16520, [(527.7, 550.2, 'MODEL', 'Payment share, median full-time worker  \u00b7  Census, FHFA')]),
    'region': (Region, 18608, 19445, [(620.6, 647.4, 'MEASURED', 'Years of local income for a new home  \u00b7  Census')])}

if __name__ == '__main__':
    K, F0, F1, TAG = PARTS[sys.argv.pop(1)]
    main(K, F0, F1, TAG)
