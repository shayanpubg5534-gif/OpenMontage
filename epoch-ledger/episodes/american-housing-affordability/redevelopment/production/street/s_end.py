#!/usr/bin/env python3
"""Chapter 6, the ending and the sign-off (film 859.6 to 989.6 s, frames 25789 to 29688; the locked film ends at 28994).

860  The numbered walk of the opening, seen from the side: one stone for each year of saving. The house stands 5.4 stones
     off in 1970, 7.2 in 1981, 9.5 in 2025, and leaves its outline behind each time.
872  The front of the couple's house lifts away. At their kitchen table, the monthly bill, and what is not on it.
903  The two walls, 1981 to 2025. A single earner comes up to the first.
926  Years of income under the house: one earner, the Northeast, two earners.
938  They walk the stones while the house waits. "They didn't.": the house goes.
946  They ride ten blocks of income up. The house rides almost eighteen of price.
960  From behind the first stone: 5.4 stones of walk become nine and a half. Held. Then they take the first one together.
970  The sign-off (Episode 005's recording) over the same street at first light; from 977.6 the end screen, 12 s.
"""
from world import *                                                                                      # noqa: F401,F403
import world as WD
import duo
import dollhouse as D
import s_walls as SW

F0, F1 = 25789, 29687
A1, B1, B2, B3, C1, C2, D1, D2, E1, G1, G2, G3, G4 = ['c6_' + s for s in ('01.1', '02.1', '02.2', '02.3', '03.1', '03.2', '04.1', '04.2', '05.1', '06.1', '06.2', '06.3', '06.4')]
T54, T72, T95 = w(A1, '5.4'), w(A1, '7.2'), w(A1, 'nine')
K0, KC, KD, KE, KG, KH = w(B1) - 0.20, w(C1) - 0.18, w(D1) - 0.18, w(E1) - 0.20, w(G2) - 0.12, w(G4) - 0.12
T_DIDNT = w(G1, "didn't")
V1, V2 = 970.0, 972.64                                                                      # the two recordings
END0, END1 = 977.60, 989.60
BLANK = ('. ' * 22 + '.', 0.046, INTER, (120, 108, 88))                                           # a line on the bill, not filled in yet
P1 = 1.15                                                                                    # metres of side-on walk a year


from duo import lift                                                                          # noqa: E402  a pose, standing on something


class Side(World):
    """The numbered walk from the side: 860 to 872 and 938 to 945.7."""
    Z = 1.35

    def __init__(self, W, H):
        super().__init__(W, H)
        self.a, self.b = Actor('man', -0.75, 2.0, yaw=0.62), Actor('woman', -1.45, 4.4, yaw=0.62)
        for q, k in ((self.a, 0.0), (self.b, 0.2)):
            q.look(859, yaw=0.74, smile=0.45, gx=0.3)
            q.look(T72 - 0.5 + k, brow=0.6, smile=0.1, gx=0.5)
            q.look(T95 - 0.5 + k, brow=0.8, open=0.2, smile=-0.1)
            q.look(T95 + 1.2 + k, open=0.0, worry=0.6, smile=-0.35)
        x0 = 3.55 * P1
        self.m, self.w_ = Actor('man', x0, 2.0, yaw=0.62), Actor('woman', x0 - 0.72, 4.4, yaw=0.62)
        self.m.walk(8.95 * P1, KE - 0.9, step=0.52, tstep=0.485)
        self.w_.walk(8.95 * P1 - 0.72, KE - 0.8, step=0.52, tstep=0.485, first='far')
        for q, k in ((self.m, 0.0), (self.w_, 0.12)):
            q.look(930, yaw=0.80, smile=0.55, gx=0.3)
            q.look(w(E1, 'wait') - 0.3 + k, smile=0.9, brow=0.3)
            q.look(T_DIDNT - 0.05 + k, open=0.45, brow=1.0, smile=-0.2, worry=0.4, gx=0.7, lean=0.10)
        self.w_.look(w(E1, 'assumes'), yaw=0.35, gx=0.5).look(w(E1, 'save') + 0.2, yaw=0.80, gx=0.3)

        def reach(t, po):                                                                    # for the door
            px, py = po['pelvis']
            u = ss((t - w(E1, 'prices') - 0.35) / 0.55)
            return (px + lerp(0.30, 0.49, u), py + lerp(0.10, 0.27, u), u, (-0.2, -1.0), dict(z=-0.16, hand=(1.0, 0.05, 0.0), palm=(0.1, -0.55, 0.85), curl=0.30, spread=0.30)) if u > 0 else None
        self.m.hands['near'] = reach

    def door(self, t):
        if t < 900:
            return lerp(lerp(5.4, 7.2, ss((t - T72 + 0.75) / 0.9)), 9.5, ss((t - T95 + 0.85) / 1.0))
        d = max(0.0, t - T_DIDNT + 0.08)
        return 9.5 + 3.6 * d * d + 1.2 * d

    SIGN = None

    def stones(self, n, t, x0, x1, lit=0.0):
        """Slabs with an upright number each; the last one is cut at the door."""
        th, z = self.th, self.Z
        g_ = self.SIGN if self.SIGN else 1.4 if t < 900 else 1.0           # seen from far off, the numbers are larger
        i = 0
        while i < n - 0.02 and i < 24:
            u = min(1.0, n - i)
            a, b = i * P1 + 0.035, (i + u) * P1 - 0.035
            if b > x0 and a < x1:
                q = th.quad([(a, 0.05, z + 0.55), (b, 0.05, z + 0.55), (b, 0.05, z - 0.45), (a, 0.05, z - 0.45)])
                on = 1.0 if i + 0.5 < lit else 0.0
                th.sheet(lambda c: (c.drawPath(q, th.paper((214, 208, 186), tile_px=260, seed=i + 1)), th.edge(c, q, a=0.7)), light=self.F, gain=1.05 + 0.5 * on, shadow=(0, 4 * self.k, 5 * self.k, 0.4), box=bounds([(q.getBounds().left(), q.getBounds().top()), (q.getBounds().right(), q.getBounds().bottom())], 14))
                self.rect(z - 0.46, a, b, -0.06, 0.05, (150, 144, 126), edge=0, shadow=None)
                if u > 0.45 and i < (9.6 if t > 900 else 99) and not (t > T_DIDNT and i == 9):
                    xm = (a + b) / 2
                    self.rect(z - 0.50, xm - 0.25 * g_, xm + 0.25 * g_, -0.05, 0.43 * g_, (30, 34, 42), r=0.03, light=0.95)
                    self.lamps(str(i + 1) if u > 0.9 else '\u00bd', xm, 0.055 * g_ + 0.01 * (g_ - 1), z - 0.51, 0.27 * g_, GOLD if on else CREAM, g=1.25 if on else 0.95)
            i += 1

    def frame(self, f):
        t = f / FPS
        n = self.door(t)
        one = t < 900
        if one:
            self.start(self.path([(859.5, (2.9, 1.90, -8.6), 0.92, 0.440), (T72 - 0.9, (2.9, 1.90, -8.4), 0.92, 0.440, 'lin'), (T72 + 0.4, (4.0, 2.05, -10.4), 0.92, 0.460), (T95 - 0.9, (4.0, 2.05, -10.3), 0.92, 0.460, 'lin'),
                                  (T95 + 0.4, (5.25, 2.20, -13.2), 0.92, 0.485), (873, (5.25, 2.20, -13.0), 0.92, 0.485, 'lin')], t))
            u = ss((t - T72 + 0.75) / 0.9), ss((t - T95 + 0.85) / 1.0)
            E = self.era('1970', '1981', u[0]) if u[1] <= 0 else self.era('1981', '2025', u[1])
        else:
            xm = self.m.pose(t)['pelvis'][0]
            d = max(0.0, t - T_DIDNT + 0.05)
            z = lerp(-5.2, -4.7, ss((t - KE) / 5)) - 3.0 * ss(d / 1.1)
            self.start((((xm + 0.95) + 2.1 * ss(d / 1.1), 1.55, z), 0.92, lerp(0.385, 0.430, ss(d / 1.1)), 0.0))
            E = self.era('2025')
        self.sky(E, sun=0.35, t=t)
        self.hills(E)
        xd = n * P1
        far = 1.0 if one else 1 - 0.75 * ss((t - T_DIDNT) / 0.9)
        self.field(E, [(xd, 1.1, 3.4, 2.8, (0.80, 0.54, 0.28)), (xd, 0.3, 1.2, 1.6, (0.55, 0.37, 0.18)), (-1.0 if one else xd - 1.6, 1.2, 0.8, 1.7, tuple(v * far for v in (0.34, 0.24, 0.13)))])
        for k_, x, z, h, sd in (('a', -5.5, 8.0, 5.6, 5), ('b', 2.2, 9.5, 5.2, 9), ('c', 9.0, 9.0, 5.8, 14), ('d', 17.5, 8.5, 5.6, 7), ('e', 25.0, 9.0, 5.8, 3)):
            self.tree(k_, x, z, h, sd, t, E)
        self.ground(E, walk=None)
        self.fence(6.0, -30, 40, h=0.75, gain=0.75)
        if one:                                                                              # where it stood before
            for nn, yr, t1 in ((5.4, '1970', T72 - 0.3), (7.2, '1981', T95 - 0.3)):
                a = ss((t - t1) / 0.4)
                if a > 0:
                    self.ghost(nn * P1, 4.65, 0.30, a=0.85 * a, col=GOLD if yr == '1970' else AMBER)
        q = self.th.quad([(xd - 0.24, 0.02, 4.3), (xd + 0.24, 0.02, 4.3), (xd + 0.24, 0.02, self.Z + 0.5), (xd - 0.24, 0.02, self.Z + 0.5)])
        self.th.sheet(lambda c: c.drawPath(q, self.th.paper((190, 186, 170), tile_px=260)), light=self.F)
        self.house('main', xd, 4.6, 'cream', s=0.34, t=t, ppm=230)
        lit = 99 if one else self.m.pose(t)['pelvis'][0] / P1 + 0.1
        self.stones(n, t, self.th.ex - 9.5, self.th.ex + 9.5, lit=lit)
        L = (0.98, 0.88, 0.74) if one else tuple(lerp(a, b, far) for a, b in zip((0.52, 0.62, 0.66), (1.02, 0.90, 0.74)))
        if one:
            self.b.draw(self, t, 0.95, light=L, rim=0.7)
            self.a.draw(self, t, 0.85, light=L, rim=0.7)
            a = ss((t - T54 + 0.3) / 0.3)
            yr, num, col, t0 = ('1970', '5.4', GOLD, T54) if t < T72 - 0.35 else ('1981', '7.2', AMBER, T72) if t < T95 - 0.35 else ('2025', '9.5', TEAL, T95)
            self.board(0.830, 0.205, 0.29, 0.255, [('%s YEARS' % num, 0.094, STEN, col, 1.15, 0.38), ('TO SAVE A DOWN PAYMENT, %s' % yr, 0.0275, INTER, CREAM, 0.95, 0.80)], d=t - T54 + 0.4, on=t - t0 + 0.25)
        else:
            for q, z in ((self.w_, 1.45), (self.m, 1.32)):
                q.draw(self, t, z, light=L, rim=0.25 + 0.6 * far)
        return self.done(f, dark=ss((t - 859.55) / 0.5) if one else 1.0)


CIRCLE = (880, 748)                                                                        # the subscribe circle on the end screen


class Kitchen(World):
    """Their kitchen (chapter 1's), and the monthly bill."""

    def __init__(self, W, H):
        super().__init__(W, H)
        self.d = D.Scene(W, H)
        self.d.th = self.th
        self.T = dict(open=w(B1, 'through') - 0.05, bill=w(B2, '2025') - 0.1, tot=w(B2, '2,500'), pr=w(B2, 'principal'), it=w(B2, 'interest'), tax=w(B2, 'property'), ins=w(B2, 'insurance'),
                      note=w(B2, '2023'), p35=w(B3, '35'), bef=w(B3, 'before'), rep=w(B3, 'repairs'), ut=w(B3, 'utilities'), fee=w(B3, 'fees'))

    def pose(self, who, t):
        """They read the bill, look at each other, look up at the ceiling and the lamp, and down at one more envelope."""
        T, sgn = self.T, -1 if who == 'w' else 1
        q = self.d.cpl.w if who == 'w' else self.d.cpl.m
        k = 0.0 if who == 'm' else 0.25

        def acting(t):
            read = ss((t - T['bill'] - k) / 0.5) * (1 - ss((t - T['note'] - 0.6 - k) / 0.5)) + ss((t - T['p35'] + 0.5 - k) / 0.5) * (1 - ss((t - T['rep'] + 0.05 - k * 0.3) / 0.3))
            each = ss((t - T['note'] - 0.7 - k) / 0.5) * (1 - ss((t - T['p35'] + 0.6 - k) / 0.5))
            sad = ss((t - T['tot'] - 0.1 - k) / 0.5)
            up = bump(t, T['rep'] - 0.15 + k * 0.3, T['ut'] - 0.10) + bump(t, T['ut'] - 0.15, T['fee'] + 0.05)
            fee = ss((t - T['fee'] + 0.02) / 0.3)
            return dict(yaw=q.h_ * (1.0 + 0.16 * each - 0.10 * read), pitch=-0.52 * read + 0.02 * each + 0.42 * up - 0.46 * fee, gy=-0.45 * read + 0.6 * up - 0.5 * fee, lid=0.06 + 0.08 * read,
                        smile=0.35 * (1 - sad) - 0.30 * sad - 0.10 * fee, brow=0.75 * bump(t, T['tot'] - 0.05 + k, T['tot'] + 1.4 + k) + 0.6 * up + 0.3 * fee, worry=0.55 * sad + 0.25 * fee)
        q.acting = acting
        read = ss((t - T['bill'] - k) / 0.6) * (1 - ss((t - T['fee'] - 0.2) / 0.8))
        lean = 0.08 + 0.07 * read
        meet = ss((t - T['note'] - 0.7) / 0.9)                                                # his hand comes a little to meet hers
        r = D.Couple.rest(sgn, lerp(0.24, 0.095, meet) if who == 'm' else 0.31)
        mix = lambda a, b, u: tuple(lerp(i, j, u) for i, j in zip(a, b))
        lean += (0.32 if who == 'm' else 0.0) * meet
        tw = 0.34 * meet if who == 'm' else 0.0
        if who == 'm':                                                                       # a hand to his brow; then it lies on the table for hers
            u = ss((t - T['tot'] - 0.9) / 0.7) * (1 - ss((t - T['note'] - 0.4) / 0.7))
            S = q._state(t)
            J = q.f.solve(q.act(duo.seat(q.f, q.x_, q.h_ * duo.Q90, 0.47 + D.FLOOR, D.FLOOR, t, lean=lean, seed=q.seed), S, S, t)) if u > 0 else None
            if u > 0:
                n = 'L'
                eye = J['chin'] + J['Bhd'] @ np.array((-0.075, 0.170, 0.112))
                h = duo.unit(np.array((-0.30, 0.86, 0.25)))
                w3 = eye - h * 0.115 + J['Bhd'][:, 2] * 0.020
                o = dict(z=lerp(r[4]['z'], w3[2], u), hand=mix(r[4]['hand'], h, u), palm=mix(r[4]['palm'], -J['Bhd'][:, 2], u), curl=lerp(0.34, 0.24, u), spread=lerp(0.35, 0.10, u))
                x, y = lerp(r[0], w3[0], u) + 0.05 * math.sin(math.pi * u), lerp(r[1], w3[1], u)
                r = (x, y, 1.0, (lerp(0.55, 0.25, u), lerp(-0.8, -1.0, u)), o)
        else:                                                                                # hers comes over to his
            u = ss((t - T['note'] - 1.0) / 0.8)
            lean += 0.40 * u
            tw = 0.40 * u
            o = dict(r[4], z=lerp(r[4]['z'], -0.120, u), hand=mix(r[4]['hand'], (0.95, -0.16, 0.04), u), curl=lerp(0.34, 0.42, u), spread=lerp(0.35, 0.20, u))
            r = (lerp(r[0], -0.062, u), r[1] + 0.030 * u + 0.05 * math.sin(math.pi * u), 1.0, r[3], o)
        return q, q.seated(t, lean, {'near': r, 'far': D.Couple.far(sgn, 0.35)}, tw)

    def frame(self, f):
        t = f / FPS
        T, th, k, d = self.T, self.th, self.k, self.d
        ZH, ZT, TY = D.ZH, D.ZT, D.TY
        K = ((0.86, 1.47, ZT - 3.30), 0.80, 0.415)
        cam = self.path([(872, (0.0, 1.62, ZH - 7.0), 0.80, 0.505), (T['open'] + 0.35, (0.0, 1.62, ZH - 6.7), 0.80, 0.500, 'lin'), (T['open'] + 2.5, *K), (904, *K)], t)
        held = t > T['open'] + 2.5
        th.set_cam(*cam)
        th.set_shutter(None)
        th.start('kitchen' if held else None)
        lp = th.proj(0.0, 1.86, ZT)
        s_t = th.scale(ZT)
        flick = 1.0                                                                       # "utilities": the light dips twice, softly
        for q in (T['ut'] + 0.02, T['ut'] + 0.62):                                        # (never more than two dips a second)
            flick = min(flick, 1 - 0.50 * ss((t - q) / 0.10) * (1 - ss((t - q - 0.14) / 0.16)))
        d.g_back(th, '2025')
        d.kitchen(th)
        self.lampshade(lp, s_t, flick)
        Lp = tuple(float(v) * 0.92 for v in D.WARM)
        Q = th.quad
        top = Q([(-0.50, TY, ZT - 0.42), (0.50, TY, ZT - 0.42), (0.50, TY, ZT + 0.42), (-0.50, TY, ZT + 0.42)])
        far_half = Q([(-0.6, TY, ZT), (0.6, TY, ZT), (0.6, TY, ZT + 0.5), (-0.6, TY, ZT + 0.5)])
        near_half = Q([(-0.6, TY, ZT - 0.5), (0.6, TY, ZT - 0.5), (0.6, TY, ZT), (-0.6, TY, ZT)])

        def table_top(c, half):
            c.save()
            c.clipPath(half, doAntiAlias=True)
            c.drawPath(top, th.paper((150, 98, 60), tile_px=240, seed=11))
            th.edge(c, top, rgb255=(255, 226, 180), a=0.45)
            c.restore()
        (pw, ow), (pm, om) = self.pose('w', t), self.pose('m', t)
        wd = duo.Stage(th)
        th.sheet(lambda c: table_top(c, far_half), shadow=(0, 3 * k, 5 * k, 0.35), light=Lp, box=bounds([th.proj(-0.6, TY, ZT + 0.45), th.proj(0.6, TY, ZT - 0.05)], 8))
        pw.lay(wd, ow, Lp, 1, 'body')
        pm.lay(wd, om, Lp, -1, 'body')

        def front(c):
            table_top(c, near_half)
            for sx in (-1, 1):
                c.drawPath(Q([(sx * 0.44 - 0.035, D.FLOOR, ZT - 0.38), (sx * 0.44 + 0.035, D.FLOOR, ZT - 0.38), (sx * 0.44 + 0.035, TY - 0.05, ZT - 0.38), (sx * 0.44 - 0.035, TY - 0.05, ZT - 0.38)]), th.paper((112, 72, 42)))
            c.drawPath(Q([(-0.47, TY - 0.13, ZT - 0.40), (0.47, TY - 0.13, ZT - 0.40), (0.47, TY - 0.04, ZT - 0.40), (-0.47, TY - 0.04, ZT - 0.40)]), th.paper((120, 78, 46)))
            ed = Q([(-0.50, TY - 0.045, ZT - 0.42), (0.50, TY - 0.045, ZT - 0.42), (0.50, TY, ZT - 0.42), (-0.50, TY, ZT - 0.42)])
            c.drawPath(ed, th.paper((132, 86, 52)))
            th.edge(c, ed, rgb255=(255, 226, 180), a=0.6)
        th.sheet(front, shadow=(0, 4 * k, 6 * k, 0.4), light=Lp)
        D.draw_card(th, (0.09, TY + 0.004, 0.0, 0.5 * math.pi, 0.115, 0.15), ZT, Lp)            # the bill on the table
        u = eout(clamp((t - T['fee'] + 0.10) / 0.35))                                         # another envelope
        if u > 0:
            D.draw_card(th, (lerp(0.75, 0.33, u), TY + 0.006, 0.12, 0.5 * math.pi, 0.11, 0.06), ZT - 0.16, Lp, edge=(255, 180, 140))
        pm.lay(wd, om, Lp, -1, 'arms', 0.0)                                                    # her hand lies on his
        pw.lay(wd, ow, Lp, 1, 'arms', 0.0)
        if t > T['rep'] - 0.1:                                                                # the ceiling drips
            for j in range(6):
                q = t - T['rep'] - 0.45 * j
                y = 2.62 - 4.9 * q * q
                if q > 0 and y > TY:
                    X, Y = th.proj(-0.10, y, ZT - 0.32)
                    th.glow(lambda c: c.drawOval(skia.Rect.MakeXYWH(X - 0.018 * s_t, Y - 0.05 * s_t, 0.036 * s_t, 0.085 * s_t), th.flat((0.45, 0.85, 1.0))), gain=1.3, box=bounds([(X, Y)], 0.1 * s_t))
                q2 = q - math.sqrt((2.62 - TY) / 4.9)
                if 0 < q2 < 0.3:
                    X, Y = th.proj(-0.10, TY, ZT - 0.32)
                    r = (0.04 + 0.26 * q2) * s_t
                    th.glow(lambda c: c.drawOval(skia.Rect.MakeXYWH(X - r, Y - 0.28 * r, 2 * r, 0.56 * r), th.flat((0.45, 0.85, 1.0), 1, stroke=3 * k)), gain=1.2 * (1 - q2 / 0.3), box=bounds([(X, Y)], 0.25 * s_t))
        lm = max(0.0, t - T['open'])
        lm = 7.5 * (0.15 * (lm / 1.05) ** 2 + 0.85 * ein(clamp(lm / 1.05), 2.6))
        if not held:
            d.g_front(th, '2025')
            d.house.windows(th, 0.0, 0.0, t)
            if lm < 7.4:
                LL = d.house_light(th)
                d.house.back(th, LL, cut=D.CUT, porch=True, panel=True, lift_px=lm * th.scale(ZH))
                if lm < 0.001:
                    d.house.lamp(th, 1.0)
        else:                                                                                 # the wall's cut edge at the right of the frame
            d.g_front(th, '2025')
        self.F = None
        self.paper(t)
        return self.done(f, bloom=0.70, dark=0.55 + 0.45 * flick)

    def lampshade(self, lp, s, g):
        th, k = self.th, self.k
        sh = poly([(lp[0] - 0.12 * s, lp[1] - 0.16 * s), (lp[0] + 0.12 * s, lp[1] - 0.16 * s), (lp[0] + 0.24 * s, lp[1]), (lp[0] - 0.24 * s, lp[1])])
        th.sheet(lambda c: c.drawPath(sh, th.paper((40, 70, 64))), light=0.9, box=bounds([lp], 0.4 * s))
        th.glow(lambda c: c.drawOval(skia.Rect.MakeXYWH(lp[0] - 0.16 * s, lp[1] - 0.03 * s, 0.32 * s, 0.07 * s), th.flat((1.0, 0.9, 0.7))), blur=2 * k, gain=3.0 * g, box=bounds([lp], 0.4 * s))
        th.glow(lambda c: c.drawCircle(lp[0], lp[1] + 0.25 * s, 0.55 * s, th.flat((1.0, 0.82, 0.55))), blur=0.45 * s, gain=0.22 * g, box=bounds([lp], 1.4 * s))

    def paper(self, t):
        T = self.T
        if t < T['bill'] - 0.1:
            return
        cx = 0.765
        if t < T['bef'] + 0.35:
            L = [('MONTHLY BILL, 2025', 0.036, INTER, INK, 0.105)]
            L.append(('ABOUT $2,500', 0.078, STEN, RED, 0.285) if t > T['tot'] - 0.05 else ('$ ?', 0.078, STEN, (158, 146, 124), 0.285))
            for i, (s, q) in enumerate((('PRINCIPAL', T['pr']), ('INTEREST', T['it']), ('PROPERTY TAX', T['tax']), ('INSURANCE', T['ins']))):
                L.append((s, 0.038, INTER, INK, 0.475 + 0.115 * i) if t > q - 0.05 else BLANK + (0.495 + 0.115 * i,))
            if t > T['note'] - 0.1:
                L.append(('TAX, INSURANCE: 2023 RATIOS', 0.0275, INTER, (84, 76, 68), 0.945))
            self.print(cx, 0.385, 0.375, 0.505, L, d=t - T['bill'], slide=0.5, light=0.95)
        if t > T['bef'] - 0.15:
            L = [('NOT INCLUDED', 0.058, STEN, RED, 0.17)]
            for i, (s, q) in enumerate((('REPAIRS', T['rep']), ('UTILITIES', T['ut']), ('FEES', T['fee']))):
                L.append((s, 0.050, INTER, INK, 0.42 + 0.20 * i) if t > q - 0.05 else BLANK + (0.44 + 0.20 * i,))
            self.print(cx, 0.385, 0.375, 0.505, L, d=t - T['bef'] + 0.1, slide=0.5, light=0.95, paper=(244, 224, 190))
        a = t - T['p35'] + 0.45
        if a > 0:
            self.board(cx, 0.747, 0.375, 0.210, [('ABOUT 35% OF MEDIAN INCOME', 0.0335, INTER, CREAM, 1.05, 0.19)], d=a, up=0.0, threads=False, a=ss(a / 0.26))
            th, W, H = self.th, self.W, self.H
            # twenty parts of a month's median household income, to scale: $2,067 of principal and interest is 28.4%, and with
            # property tax and insurance $2,514 is 34.5% (claims register 13d; the loan at 6.3% on 80% of $417,400)
            split = ss((t - T['p35'] - 0.9) / 0.4)
            x0, dx, bw = (cx - 0.170) * W, 0.0172 * W, 0.0140 * W
            for i in range(20):
                r = skia.Rect.MakeXYWH(x0 + i * dx, 0.722 * H, bw, 0.052 * H)
                bx = (r.left() - 2, r.top() - 2, r.right() + 2, r.bottom() + 2)
                th.glow(lambda c: c.drawRoundRect(r, 3 * self.k, 3 * self.k, th.flat((0.36, 0.60, 0.42))), gain=0.42 * ss(a / 0.4) * (1 - 0.96 * clamp(34.5 / 5 - i) * ss((t - T['p35'] - 0.05 * i) / 0.1)), box=bx)
                on = ss((t - T['p35'] - 0.05 * i) / 0.1)
                for lo, hi, col in ((0.0, 28.4 / 5, (1.0, 0.20, 0.09)), (28.4 / 5, 34.5 / 5, tuple(lerp(p, q, split) for p, q in zip((1.0, 0.20, 0.09), (1.0, 0.56, 0.05))))):
                    u0, u1 = clamp(lo - i), clamp(hi - i)
                    if u1 > u0 and on > 0:
                        q = skia.Rect.MakeLTRB(r.left() + u0 * bw, r.top(), r.left() + u1 * bw, r.bottom())
                        th.glow(lambda c: c.drawRect(q, th.flat(col)), gain=0.62 * on, box=bx)
            if split > 0:                                                                     # what each part is
                for s_, al, xx, col in (('28% LOAN', 'l', x0, (1.0, 0.42, 0.28)), ('+ TAX AND INSURANCE', 'l', x0 + 6.6 * dx, (1.0, 0.70, 0.20))):
                    n, _ = th.text(s_, xx, 0.832 * H, 0.0245 * H, font=INTER, wght=None, align=al, track=0.02)
                    b = n.getBounds()
                    th.lamp(lambda c: c.drawPath(n, th.flat((1, 1, 1))), (b.left() - 4, b.top() - 4, b.right() + 4, b.bottom() + 4), col, gain=1.0 * split, soft=5.0, softgain=0.1)


class Walls(SW.Scene):
    """The two walls of chapter 3, from 1981 to 2025."""

    def __init__(self, W, H):
        World.__init__(self, W, H)
        self.T = dict(y81=w(C2, '1981'), bill=w(C2, 'takes'), less=w(C2, 'less'), y25=w(C2, '2025'), lon=w(C2, 'getting'), price=w(C2, 'price'), one=w(C2, 'most'), sin=w(C2, 'single'), rate=w(C2, 'rates'))
        T = self.T
        self.man, self.woman = Actor('man', -1.72, 2.0, yaw=0.62), Actor('woman', -2.38, 4.4, yaw=0.62)
        self.s = Actor('single_w', -6.45, 1.2, yaw=0.62)
        # December 25: the couple look up at the price that has pulled away, turn, and leave the street to her; nobody crosses
        self.woman.walk(-6.90, 914.80, step=0.62, tstep=0.42)
        self.man.walk(-6.90, 915.15, step=0.60, tstep=0.42)
        self.s.walk(-2.10, 917.12, step=0.62, tstep=0.42)
        self.TL = T['sin'] + 0.73                                                              # the single earner's block is down: every label changes on it
        for a, k in ((self.man, 0.0), (self.woman, 0.2)):
            a.look(890, yaw=0.72, pitch=0.18, gy=0.35, gx=0.4, smile=-0.1, worry=0.3)
            a.look(T['bill'] + 0.3 + k, brow=0.7, smile=0.4, pitch=0.08, worry=0.0)
            a.look(T['lon'] + 0.5 + k, pitch=0.36, gy=0.7, brow=0.7, open=0.2, smile=-0.3, worry=0.6)
            a.look(914.80 + k, yaw=-0.80, gx=-0.3, pitch=-0.10, gy=-0.25, open=0.0, brow=0.1, smile=-0.35, worry=0.6, slump=0.25)
        self.s.look(890, yaw=0.80, smile=0.1)
        self.s.look(T['sin'] - 0.15, pitch=0.36, gy=0.85, brow=0.8, open=0.25, worry=0.5, smile=-0.3)
        self.s.look(T['rate'] + 0.6, open=0.0, worry=0.9, smile=-0.5, slump=0.3)

    def sign(self, x, h, big, small, col, a, sub=None, ssz=0.100, fold=0.0, known=1.0):
        """A figure over a wall, what it is a share of, and what is counted in it. fold: the dark board folds down flat onto the wall, 1: gone.
        known: how far the figure and the year it belongs to are lit; what the wall measures stays lit."""
        if a <= 0.01 and not 0 < fold < 1:
            return
        z = SW.Z0 - 0.03
        y = 0.15 if sub else 0.0
        self.rect(z, x - 0.76, x + 0.76, h + 0.14, h + 0.14 + (0.66 + y) * (1 - fold), (20, 24, 32), r=0.04, light=0.92)
        if a <= 0.01:
            return
        self.lamps(big, x, h + 0.42 + y, z - 0.01, 0.27, col, g=1.2 * a * known)
        self.lamps(small, x, h + 0.235 + y, z - 0.01, 0.100, CREAM, font=INTER, g=0.95 * a * (known if small[-1:].isdigit() else 1.0), track=0.03)
        if sub:
            self.lamps(sub, x, h + 0.215 - 0.9 * (ssz - 0.100), z - 0.01, ssz, col, font=INTER, g=0.95 * a * (known if sub[-1:].isdigit() else 1.0), track=0.02)

    def frame(self, f):
        t = f / FPS
        T = self.T
        self.start(self.path([(KC, (-0.20, 1.90, -8.9), 0.92, 0.490), (T['one'] - 1.0, (-0.25, 1.90, -8.6), 0.92, 0.482, 'lin'), (T['sin'] + 0.3, (-0.70, 1.95, -9.3), 0.92, 0.500), (KD, (-0.70, 1.95, -9.1), 0.92, 0.496, 'lin')], t))
        u = ss((t - T['bill'] + 0.2) / (T['y25'] + 0.3 - T['bill'] + 0.2))
        v = ss((t - T['lon']) / 1.4)
        p = lerp(41.0, 28.0, u)
        yrs = lerp(7.2, 9.5, v)
        hp, he = p * SW.PC, yrs * SW.YR
        E = self.era('1981', '2025', u)
        self.sky(E, sun=0.80, t=t)
        self.hills(E)
        self.field(E, [(5.15, 1.6, 5.4, 5.2, (0.95, 0.62, 0.32)), (-1.9, 1.2, 0.0, 1.9, (0.24, 0.17, 0.10)), (0.6, 1.4, -0.4, 2.2, (0.16, 0.12, 0.08))])
        self.tree('t1', -6.9, 7.5, 6.6, 11, t, E)
        self.tree('t2', 0.9, 9.5, 7.2, 4, t, E)
        self.ground(E, walk=(1.0, -5.0))
        self.house('h', 5.15, 5.4, 'cream', t=t, gain=0.80)
        self.fence(3.3, -14, 2.0, col=(196, 200, 190))
        g = ss((t - KC - 0.5) / 0.4)
        # each wall says its own year: they do not reach 2025 at the same moment
        off = ss((t - T['one'] + 1.25) / 0.35)                                                   # a household's figure: its lamps go out and the board folds away before the single earner comes
        down = ein(clamp((t - T['one'] + 0.90) / 0.60), 2.0)
        # a figure is lit only while it is true: dark while its wall moves, and back with its year when the wall is down
        known = lambda q: max(1 - ss(q / 0.02), ss((q - 0.97) / 0.03))
        solo = t >= self.TL
        bill = lambda: self.sign(2.18, hp, '41%' if u < 0.5 else '28%', 'OF INCOME, 1981' if u < 0.5 else 'OF INCOME, 2025', AMBER if u < 0.5 else TEAL, g * (1 - off), known=known(u), sub='LOAN PAYMENT', fold=max(down, 1e-4) if off > 0 else 0.0)          # dark but standing until it folds: without the floor it was missing for one frame
        self.wall(*SW.W2, hp, 'p', ('MONTHLY', 'PAYMENT'), (186, 104, 78), 1.0)
        more = ss((t - T['sin'] + 0.25) / 1.0)
        he1 = lerp(he, 11.5 * SW.YR, more)
        self.wall(*SW.W1, he1, 'e', ('MONEY TO', 'GET IN'), (122, 128, 140), 0.5)
        if more > 0:                                                                          # the part a single earner adds
            self.rect(SW.Z0 - 0.015, SW.W1[0] - 0.02, SW.W1[1] + 0.02, 9.5 * SW.YR, he1 + 0.06, (214, 96, 66), edge=0.6, light=0.85, shadow=None)
            self.ink('ONE EARNER', sum(SW.W1) / 2, 9.5 * SW.YR + 0.17, SW.Z0 - 0.03, 0.155, (255, 244, 226), light=1.0, a=ss((t - self.TL + 0.04) / 0.10) if solo else 0.0, maxw=SW.W1[1] - SW.W1[0] - 0.16)
        if down < 1:
            bill()
        wait = ss((t - T['bill'] + 0.35) / 0.4) * (1 - ss((t - T['lon'] + 0.25) / 0.3))          # dimmed while the bill is the story, lit again on "getting in"
        self.sign(-0.06, he1, '7.2' if v < 0.5 else '11.5' if solo else '9.5', 'YEARS TO SAVE', AMBER if v < 0.5 else CORAL if solo else TEAL, g * (1 - 0.55 * wait), known=known(v) * (1 + (0.7 * math.exp(-((t - self.TL - 0.04) / 0.14) ** 2) if solo else 0.0)),
                  sub='IN 1981' if v < 0.5 else 'IN 2025', ssz=0.128)
        L = (0.80, 0.76, 0.70)
        for a, z in ((self.woman, 0.12), (self.man, 0.0)):
            a.draw(self, t, z, light=L, rim=0.6)
        if t > T['one'] - 1.2:
            self.s.draw(self, t, -0.10, light=L, rim=0.6)
        if t < T['rate'] - 0.5 + LEAVE:
            s = '1981' if u < 0.01 else '2025' if v > 0.90 else '1981 TO 2025'               # one year only when everything on the picture is of that year
            self.board(0.140, 0.225, 0.235, 0.185, [(s, 0.084 if len(s) == 4 else 0.047, STEN, AMBER if v < 0.55 else TEAL, 1.05, 0.36), ('ONE-EARNER HOUSEHOLD' if solo else 'MEDIAN HOUSEHOLD', 0.030, INTER, CORAL if solo else CREAM, 1.1 if solo else 0.95, 0.80)],
                       d=t - KC - 0.1, on=t - KC - 0.4 if u < 0.55 else t - self.TL + 0.06 if solo else 9, out=t - T['rate'] + 0.5)
        if t < T['lon'] + 0.4:                                                                # the bill at the kitchen table had more in it than this wall
            self.print(0.140, 0.435, 0.235, 0.190, [('LOAN PAYMENT ONLY', 0.040, STEN, INK, 0.22), ('THE 35% ALSO COUNTED', 0.027, INTER, RED, 0.55), ('TAX AND INSURANCE', 0.027, INTER, RED, 0.81)],
                       d=t - KC - 0.45, slide=-0.4, out=t - T['lon'] + 0.1)
        return self.done(f)


class Years(World):
    """Who has it hardest: years of income under the house."""

    def __init__(self, W, H):
        super().__init__(W, H)
        self.T = dict(hi=w(D1, 'highest'), one=w(D1, 'one-income'), reg=w(D1, 'most'), regs=w(D1, 'regions'), two=w(D2, 'two-income'), bar=w(D2, 'barely'), forty=w(D2, '40'))
        self.s = Actor('single_w', -6.55, 1.2, yaw=0.60)
        self.m, self.w_ = Actor('man', 5.15, 2.0, yaw=0.62), Actor('woman', 4.47, 4.4, yaw=0.62)
        self.s.look(900, yaw=0.72, pitch=0.40, gy=0.75, brow=0.6, worry=0.75, smile=-0.35)
        for a, k in ((self.m, 0.0), (self.w_, 0.2)):
            a.look(900, yaw=0.72, pitch=0.12, gy=0.3, smile=0.35, gx=0.3)
            a.look(self.T['bar'] + k, smile=0.6, brow=0.3)

    def frame(self, f):
        t = f / FPS
        T = self.T
        self.start(self.path([(KD, (-2.95, 2.20, -13.1), 0.92, 0.552), (T['two'] - 0.9, (-2.95, 2.20, -12.8), 0.92, 0.550, 'lin'), (T['two'] + 0.5, (7.10, 1.70, -8.3), 0.92, 0.495), (KE, (7.15, 1.70, -8.0), 0.92, 0.488, 'lin')], t))    # past the Northeast tower: no half of its sign at the edge
        E = self.era('2025')
        self.sky(E, sun=0.4, t=t)
        self.hills(E)
        self.field(E, [(-4.4, 3.8, 1.6, 2.8, (0.55, 0.38, 0.20)), (0.2, 5.0, 1.6, 2.8, (0.55, 0.38, 0.20)), (7.40, 2.2, 1.6, 2.6, (0.80, 0.54, 0.28)), (-6.2, 1.2, 0, 1.4, (0.24, 0.17, 0.1)), (4.85, 1.2, 0, 1.4, (0.24, 0.17, 0.1))])
        for k_, x, z, h, sd in (('a', -9.5, 7.0, 5.6, 5), ('b', -2.2, 9.0, 5.2, 9), ('c', 4.0, 9.0, 5.0, 14), ('d', 11.6, 7.5, 5.8, 7)):
            self.tree(k_, x, z, h, sd, t, E)
        self.ground(E, walk=(0.9, -9.0))
        self.fence(4.6, -18, 18, h=0.75, gain=0.8)
        z = 1.7
        for x, n, key, pal, num, a, l1 in ((-4.4, 5.8, 'y1', 'sage', '5.8 YEARS', ss((t - T['one'] + 0.2) / 0.3), 'ONE EARNER'), (0.2, 7.89, 'y2', 'blue', 'NEARLY 8', ss((t - T['reg'] + 0.1) / 0.3), 'NORTHEAST'), (7.40, 2.9, 'y3', 'cream', '2.9', ss((t - T['two'] - 0.4) / 0.3), 'TWO EARNERS')):
            self.blocks(n, x, z, lab='OF INCOME')
            self.house(key, x, z + 0.05, pal, s=0.40, y=n * BL, t=t, shrubs=False, ppm=230)
            if key != 'y3' and a > 0:
                with self.fade(min(1.0, 2.5 * a)):
                    self.rect(z - 0.04, x - 1.18, x + 1.18, n * BL - 1.12, n * BL - 0.08, (20, 24, 32), r=0.04, light=0.95)
                    self.lamps(num, x, n * BL - 0.60, z - 0.05, 0.355, CORAL, g=1.2 * a)
                    self.lamps(l1, x, n * BL - 0.93, z - 0.05, 0.150, CREAM, font=INTER, g=0.95 * a)
        if t < T['two'] + 0.5:
            self.s.draw(self, t, 0.0, light=(0.80, 0.76, 0.70), rim=0.6)
        for q, zz in ((self.w_, 0.10), (self.m, 0.0)):
            q.draw(self, t, zz, light=(0.98, 0.88, 0.72), rim=0.7)
        if t > T['two'] + 0.3:
            self.print(0.195, 0.205, 0.30, 0.150, [('1987:  2.9 YEARS', 0.050, STEN, INK, 0.5)], d=t - T['bar'] + 0.35, up=0.4, threads=True)
            self.board(0.195, 0.375, 0.30, 0.150, [('2025:  2.9 YEARS', 0.050, STEN, TEAL, 1.1, 0.5)], d=t - T['forty'] + 0.35, up=0.5, on=t - T['forty'])
        return self.done(f)


class Tower(World):
    """Pay and price since 1970 in the same blocks; the 1970 block of each is one."""
    BH = 0.42

    def __init__(self, W, H):
        super().__init__(W, H)
        self.T = dict(y0=w(G2, '1970'), y1=w(G2, '2025'), inc=w(G2, 'income'), ten=w(G2, 'tenfold'), pr=w(G3, 'price'), rose=w(G3, 'rose'), e18=w(G3, '18'), over=w(G3, 'over'))
        self.m, self.w_ = Actor('man', -2.05, 2.0, yaw=0.62), Actor('woman', -2.75, 4.4, yaw=0.62)
        T = self.T
        for a, k in ((self.m, 0.0), (self.w_, 0.2)):
            a.look(900, yaw=0.74, smile=0.2, gx=0.3)
            a.look(T['inc'] + 0.4 + k, smile=0.75, brow=0.6, open=0.15)
            a.look(T['pr'] - 0.2 + k, open=0.0, yaw=0.80, pitch=0.0)
            a.look(T['rose'] - 0.6 + k, pitch=0.45, gy=0.85, brow=0.9, open=0.35, smile=-0.1, worry=0.4)
            a.look(T['over'] + 0.1 + k, open=0.05, worry=0.85, smile=-0.5)

    def column(self, x, n, wd, col, z=1.4):
        bh, th = self.BH, self.th
        self.shade(x, z, wd / 2 + 0.2, 0.55, ry=0.10)
        i = 0

        def d(c, X, s):
            y, i = 0.0, 0
            while y < n - 1e-3:
                h = min(1.0, n - y)
                a, b = X(x - wd / 2, (y + h) * bh), X(x + wd / 2, y * bh)
                q = tuple(int(v * (1.0 + 0.05 * ((i * 7) % 3 - 1))) for v in col)
                c.drawRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), th.paper(q, tile_px=260))
                c.drawLine(a[0], a[1] + 1.2 * self.k, b[0], a[1] + 1.2 * self.k, th.flat((1, 0.96, 0.85), 0.55, stroke=2.4 * self.k))
                c.drawLine(a[0], b[1] - 1.2 * self.k, b[0], b[1] - 1.2 * self.k, th.flat((0, 0, 0), 0.45, stroke=2.4 * self.k))
                y += h
                i += 1
        self.card(z, d, (x - wd / 2 - 0.05, x + wd / 2 + 0.05, -0.02, n * bh + 0.05))
        return n * bh

    def frame(self, f):
        t = f / FPS
        T = self.T
        n1 = lerp(1.0, 10.0, ss((t - T['inc'] - 0.1) / (T['ten'] + 0.2 - T['inc'] - 0.1)))
        n2 = lerp(1.0, 17.84, ss((t - T['pr'] - 0.2) / (T['e18'] + 0.1 - T['pr'] - 0.2)))
        y1, y2 = n1 * self.BH, n2 * self.BH
        self.start(self.path([(KG, (-0.10, 1.75, -7.4), 0.92, 0.470), (T['inc'], (-0.10, 1.75, -7.2), 0.92, 0.467, 'lin'), (T['ten'] + 0.2, (-0.60, 3.6, -13.2), 0.92, 0.437), (T['pr'] + 0.2, (-0.60, 3.6, -13.1), 0.92, 0.436, 'lin'),
                              (T['e18'] + 0.2, (0.0, 5.0, -18.4), 0.92, 0.420), (960, (0.0, 5.0, -18.2), 0.92, 0.418, 'lin')], t))
        u = ss((t - T['y0'] - 0.4) / (T['y1'] - T['y0']))
        E = self.era('1970', '2025', u)
        self.sky(E, sun=0.4, t=t)
        self.hills(E)
        self.field(E, [(2.3, y2 + 0.6, 1.4, 3.0, (0.85, 0.57, 0.29)), (-2.4, y1 + 0.8, 0.8, 2.4, (0.50, 0.36, 0.20)), (2.3, 0.5, 1.2, 2.4, (0.20, 0.14, 0.08))])
        for k_, x, z, h, sd in (('a', -8.2, 7.0, 5.6, 5), ('b', -0.4, 10.0, 5.2, 9), ('c', 8.4, 8.0, 5.8, 14)):
            self.tree(k_, x, z, h, sd, t, E)
        self.ground(E, walk=None)
        self.fence(5.0, -24, 24, h=0.75, gain=0.8)
        self.column(-2.4, n1, 1.90, (120, 158, 112))
        self.column(2.3, n2, 1.90, (206, 128, 88))
        self.house('tw', 2.3, 1.45, 'cream', s=0.40, y=y2, t=t, shrubs=False, ppm=230)
        L = (0.96, 0.88, 0.76)
        for q, z in ((self.w_, 1.36), (self.m, 1.30)):
            q.draw(self, t, z, light=L, rim=0.7, po=lift(q.pose(t), y1))
        # the names, on the foot of each column's first blocks; the counts, beside their tops
        a1, a2 = ss((t - T['ten'] + 0.15) / 0.3), ss((t - T['e18'] + 0.1) / 0.3)
        if t < T['inc'] + 0.5:
            yr = int(round(lerp(1970, 2025, ss((t - T['y0'] - 0.5) / (T['y1'] - T['y0'])))))
            self.board(0.5, 0.215, 0.24, 0.165, [(str(yr), 0.100, STEN, GOLD if yr < 2000 else TEAL, 1.1, 0.5)], d=t - T['y0'] + 0.3, on=t - T['y0'], out=t - T['inc'] - 0.1)
        for x, s in ((-2.4, 'INCOME'), (2.3, 'HOME PRICE')):
            self.ink(s, x, 0.11, 1.38, 0.21, INK, light=1.0)
        if a1 > 0:
            x = -5.55
            with self.fade(min(1.0, 2.5 * a1)):                                                    # the plate comes in ahead of its lamps
                self.rect(1.30, x - 1.80, x + 1.80, y1 - 2.00, y1 + 0.12, (20, 24, 32), r=0.05, light=0.95)
                self.lamps('\u00d710', x, y1 - 1.13, 1.29, 1.00, (0.45, 1.0, 0.55), g=1.2 * a1)
                self.lamps('INCOME', x, y1 - 1.70, 1.29, 0.31, CREAM, font=INTER, g=1.0 * a1)
        if a2 > 0:
            x = 6.05
            with self.fade(min(1.0, 2.5 * a2)):
                self.rect(1.30, x - 2.15, x + 2.15, y2 - 2.05, y2 + 0.12, (20, 24, 32), r=0.05, light=0.95)
                self.lamps('\u00d717.8', x, y2 - 1.15, 1.29, 1.02, CORAL, g=1.25 * a2)
                self.lamps('HOME PRICE', x, y2 - 1.75, 1.29, 0.31, CREAM, font=INTER, g=1.0 * a2)
        return self.done(f)


class Last(World):
    """The walk to the door, from the gate; the first stone; first light; the sign-off and the end screen."""
    ZP, PZ, HW = -0.55, 1.70, 0.82

    def __init__(self, W, H):
        super().__init__(W, H)
        self.T = dict(t0=w(G4, 'turned'), n54=w(G4, '5.4'), into=w(G4, 'into'), nine=w(G4, 'nine'), end=w(G4, end=True))
        self.m, self.w_ = Actor('man', -2.35, 2.0, yaw=0.62), Actor('woman', -3.05, 4.4, yaw=0.62)
        T = self.T
        t1 = T['end'] + 3.0                                                                    # the first stone, together
        self.m.walk(-0.62, t1, step=0.50, tstep=0.52)
        self.w_.walk(-1.28, t1, step=0.50, tstep=0.52)
        for a, k in ((self.m, 0.0), (self.w_, 0.2)):
            a.look(950, yaw=0.72, smile=0.15, gx=0.4)
            a.look(T['n54'] + 0.2 + k, smile=0.35)
            a.look(T['into'] + 0.1 + k, brow=0.9, open=0.25, smile=-0.2, worry=0.5, gx=0.5)
            a.look(T['end'] + 0.5 + k, open=0.0, brow=0.3, worry=0.85, smile=-0.45, slump=0.35)
        self.w_.look(T['end'] + 1.7, yaw=0.35, gx=0.7, pitch=0.12, gy=0.3, worry=0.3, smile=0.05, slump=0.1)
        self.m.look(T['end'] + 2.0, yaw=-0.50, gx=-0.6, pitch=-0.05, worry=0.2, smile=0.1, slump=0.0)
        for a, k in ((self.m, 0.0), (self.w_, 0.1)):
            a.look(t1 - 0.25 + k, yaw=0.76, gx=0.35, pitch=0.06, gy=0.1, smile=0.30, worry=0.0, slump=0.0, brow=0.2)
        self.th_ = t1
        meet = lambda t: ss((t - t1 + 1.0) / 0.55)

        def mh(t, po):
            px, py = po['pelvis']
            return (px - 0.33, py - 0.17, meet(t), (-1.0, -0.4)) if meet(t) > 0 else None

        def wh(t, po):
            px, py = po['pelvis']
            return (px + 0.33, py - 0.13, meet(t), (0.6, -1.0)) if meet(t) > 0 else None
        self.m.hands['far'] = mh
        self.w_.hands['near'] = wh
        FR = os.path.join(PROD, 'improve', 'fonts', 'Fraunces-800-latin.ttf')
        IN = os.path.join(os.path.dirname(PROD), 'fonts', 'Inter-Medium.otf')
        self.f_title, self.f_line = (skia.Font(skia.Typeface.MakeFromFile(p), 100) for p in (FR, IN))
        for q in (self.f_title, self.f_line):
            q.setSubpixel(True)
            q.setHinting(skia.FontHinting.kNone)

    def years(self, t):
        T = self.T
        u = clamp((t - T['into'] + 0.45) / (T['end'] - 0.15 - T['into'] + 0.45))
        return lerp(5.4, 9.5, ss(u))

    def px(self, zz):
        return -0.75 + 0.20 * zz

    def quad3(self, a, b, hw):
        return [self.th.proj(self.px(a) - hw, 0.03, self.ZP + a), self.th.proj(self.px(a) + hw, 0.03, self.ZP + a), self.th.proj(self.px(b) + hw, 0.03, self.ZP + b), self.th.proj(self.px(b) - hw, 0.03, self.ZP + b)]

    def frame(self, f):
        t = f / FPS
        T, th, k = self.T, self.th, self.k
        n = self.years(t)
        t1 = self.th_
        self.start(self.path([(KH, (0.15, 3.05, -9.2), 0.92, 0.280), (T['into'], (0.15, 3.05, -9.0), 0.92, 0.278, 'lin'), (T['end'] + 0.2, (0.15, 3.25, -9.7), 0.92, 0.275), (t1 + 0.1, (0.15, 3.25, -9.5), 0.92, 0.272, 'lin'),
                              (t1 + 3.0, (0.55, 1.75, -10.2), 0.92, 0.660), (END1 + 0.1, (0.75, 1.75, -9.4), 0.92, 0.655, 'lin')], t))
        dw = ss((t - t1) / 9.0)
        E = self.era('2025', 'dawn', 0.92 * dw)
        E = dict(E, amb=tuple(v * (1 - 0.28 * ss((n - 5.4) / 4.1) * (1 - ss((t - t1) / 2.5))) for v in E['amb']))
        self.sky(E, sun=lerp(0.62, 0.60, dw), t=t)
        self.hills(E)
        away = ss((n - 5.4) / 4.1)
        zz = n * self.PZ
        xd, zd = self.px(zz), self.ZP + zz
        back = 0.35 * ss((t - t1) / 1.5)
        lit = lerp(1.0, 0.42, away) + back
        self.field(E, [(xd, 1.6, zd, 5.2, (0.95, 0.63, 0.33)), (xd - 0.3, 0.2, zd - 3.0, 3.4, (0.52, 0.35, 0.18)), (-2.2, 1.2, 0.0, 2.0, tuple(lit * v for v in (0.42, 0.29, 0.16)))])
        for k_, x, z, h, sd in (('a', -9.5, 9.0, 6.4, 5), ('b', -5.4, 16.5, 6.6, 9), ('c', 9.8, 12.0, 6.6, 14), ('d', 6.8, 21.0, 6.8, 7)):
            self.tree(k_, x, z, h, sd, t, E)
        self.ground(E, walk=(-0.75, -9.0), joints=True)
        # the stones, one a year; new ones are left behind the door as it goes
        i = int(math.ceil(n)) - 1
        smp = None
        while i >= 0:
            u = min(1.0, n - i)
            a, b = (i + 0.07) * self.PZ, (i + u - 0.05) * self.PZ
            if b > a + 0.05:
                q = self.quad3(a, b, self.HW)
                new = ss((i + 1 - 5.4) / 0.6)
                on = 0.55 * bump(t, T['nine'], T['nine'] + 2.2) * new
                step = ss((t - t1 - 0.55) / 0.4) if i == 0 else 0.0                              # the first one lights under them
                p = poly(q)
                th.sheet(lambda c: (c.drawPath(p, th.paper((216, 208, 184), tile_px=260, seed=i + 1)), th.edge(c, p, a=0.7)), light=self.F, gain=1.0 + on + 0.5 * step, shadow=(0, 3 * k, 5 * k, 0.45), box=bounds(q, 12))
                if u > 0.42:
                    s = str(i + 1) if u > 0.9 else '\u00bd'
                    m = skia.Matrix()
                    m.setPolyToPoly([skia.Point(0, 170), skia.Point(164, 170), skia.Point(164, 0), skia.Point(0, 0)], [skia.Point(*v) for v in q])
                    n_, _ = th.text(s, 82, 142, 112, font=STEN, wght=800)

                    def num(c):
                        c.concat(m)
                        c.drawPath(n_, skia.Paint(AntiAlias=True, Color=skia.Color(*(INK if new < 0.5 else RED))))
                    th.sheet(num, light=self.F, gain=1.0, box=bounds(q, 4))
                    if step > 0:
                        th.lamp(num2(n_, m, th), bounds(q, 20), GOLD, gain=0.9 * step, soft=8.0, softgain=0.4)
            i -= 1
        self.house('last', xd, zd, 'cream', s=0.62, t=t, ppm=200)
        L = tuple(lerp(p, q, clamp(0.35 + 0.65 * lit)) for p, q in zip((0.46, 0.58, 0.64), (1.04, 0.90, 0.72)))
        self.w_.draw(self, t, 0.10, light=L, rim=0.3 + 0.5 * lit)
        self.m.draw(self, t, 0.0, light=L, rim=0.3 + 0.5 * lit)
        g = 1 - ss((t - t1 - 0.2) / 0.7)
        if g > 0:
            col = TEAL if n > 6 else GOLD
            self.board(0.848, 0.235, 0.272, 0.330, [('%.1f' % n, 0.165, STEN, col, 1.25, 0.385), ('YEARS OF SAVING', 0.034, INTER, CREAM, 0.95, 0.84)], d=t - T['n54'] + 0.75, on=t - T['n54'] + 0.35, a=g, up=0.45)
        im = self.done(f, dark=1.0)
        return self.type(im, t) if t > t1 + 0.5 else im

    # ---- the series title and the end screen (type, colours, layout: Episode 005 and the kit) -----------------------------
    @staticmethod
    def line(c, font, s, size, x, y, rgb, a, track=0.0, align='c'):
        font.setSize(size)
        g = font.textToGlyphs(s)
        wd = font.getWidths(g)
        tot = sum(wd) + track * size * len(g)
        xs, xx = [], x - (tot / 2 if align == 'c' else 0)
        for wi in wd:
            xs.append(skia.Point(xx, y))
            xx += wi + track * size
        b = skia.TextBlobBuilder()
        b.allocRunPos(font, g, xs)
        c.drawTextBlob(b.make(), 0, 0, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)))
        return tot

    def type(self, im, t):
        out = 1 - ss((t - (END0 - 0.35)) / 0.45)
        e = ss((t - END0) / 0.6)
        if e > 0:
            F = im.astype(np.float32)
            g = F @ np.array((0.2126, 0.7152, 0.0722), np.float32)
            im = (F * (1 - e) + 0.55 * (g[..., None] * 0.1 + F * 0.9) * e).astype(np.uint8)
        im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)]).copy()
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeN32Premul(self.W, self.H).makeColorType(skia.kRGBA_8888_ColorType), im)
        c = sf.getCanvas()
        c.scale(self.W / 1920.0, self.W / 1920.0)
        a = ss((t - (V1 + 0.45)) / 0.8) * out
        ink = (255, 246, 228)
        if a > 0:
            b, d = ss((t - (V2 - 0.02)) / 0.45) * out, ss((t - (V2 + 1.70)) / 0.45) * out
            pb, pd = ss((t - (V2 - 0.20)) / 0.35) * out, ss((t - (V2 + 1.18)) / 0.50)                # the plate is in place before the words on it
            c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.DropShadow(0, 4, 15, 15, skia.Color4f(20 / 255, 20 / 255, 40 / 255, 0.75).toColor())))
            c.save()
            z = 1.03 - 0.03 * a
            c.translate(960, 212 + 14 * (1 - a))
            c.scale(z, z)
            self.line(c, self.f_title, 'The Epoch Ledger', 140, 0, 45, ink, a, track=0.02 * (1 - a))
            c.restore()
            s1, s2 = 'Understanding the past.', ' Decoding the present.'
            self.f_line.setSize(52)
            ww = [sum(self.f_line.getWidths(self.f_line.textToGlyphs(s))) + 0.03 * 52 * len(s) for s in (s1, s2)]
            x0 = 960 - sum(ww) / 2
            c.restore()
            # the spoken line, on the captions' dark plate: it crosses treetops and pale sky
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0 - 30, 318, x0 + ww[0] + ww[1] * pd + 30, 404), 12, 12), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.03, 0.05, 0.10, 0.86 * pb)))
            self.line(c, self.f_line, s1, 52, x0, 379, ink, b, track=0.03, align='l')
            self.line(c, self.f_line, s2, 52, x0 + ww[0], 379, ink, d, track=0.03, align='l')
        if e > 0:
            self.line(c, self.f_title, 'Next on The Epoch Ledger', 64, 960, 205, (243, 227, 195), ss((t - END0 - 0.2) / 0.6))
            for i, (x, y, wd, h, r) in enumerate(((150, 300, 760, 428, 14), (1010, 300, 760, 428, 14), CIRCLE + (160, 160, 80))):
                u = ss((t - END0 - 0.3 - 0.12 * i) / 0.5)
                if u <= 0:
                    continue
                c.save()
                c.translate(x + wd / 2, y + h / 2)
                c.scale(0.96 + 0.04 * u, 0.96 + 0.04 * u)
                R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-wd / 2 + 1.5, -h / 2 + 1.5, wd - 3, h - 3), r, r)
                c.drawRRect(R, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(10 / 255, 8 / 255, 6 / 255, 0.40 * u)))
                c.drawRRect(R, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3, Color4f=skia.Color4f(242 / 255, 198 / 255, 109 / 255, 0.65 * u)))
                c.restore()
            u = ss((t - END0 - 0.9) / 0.6)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(110, 934, 1810, 1016), 12, 12), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.03, 0.05, 0.10, 0.78 * u)))
            self.line(c, self.f_line, 'Sources: Census Bureau, FHFA, BLS, GAO, Federal Reserve Board  \u00b7  full list in the description', 37, 960, 988, (243, 232, 210), u)
        sf.flushAndSubmit()
        im = im[..., :3]
        g = 1 - ss((t - (END1 - 0.65)) / 0.6)
        return np.ascontiguousarray(im) if g >= 1 else (im * g).astype(np.uint8)


def num2(n_, m, th):
    def d(c):
        c.save()
        c.concat(m)
        c.drawPath(n_, th.flat((1, 1, 1)))
        c.restore()
    return d


class Scene:
    def __init__(self, W=1920, H=1080):
        self.WH, self.s = (W, H), {}

    def frame(self, f):
        t = f / FPS
        K = Side if t < K0 or KE <= t < KG else Kitchen if t < KC else Walls if t < KD else Years if t < KE else Tower if t < KH else Last
        if K not in self.s:
            self.s = {K: K(*self.WH)}
        return self.s[K].frame(f)


TAG = [(860.2, K0 - 0.1, 'MODEL', 'A tenth of median household income a year, toward 20% down  \u00b7  Census'),
       (w(B2) + 0.6, w(B3, 'before') - 0.1, 'MODEL', 'Estimate, 20% down  \u00b7  Census, FHFA, American Housing Survey'),
       (w(B3, 'before'), KC - 0.1, 'ILLUSTRATION', 'Costs outside the $2,500'),
       (KC + 0.1, KD - 0.1, 'MODEL', 'Clock and payment share  \u00b7  Census, FHFA'),
       (KD + 0.1, KE - 0.1, 'MODEL', 'Home price in years of income  \u00b7  Census'),
       (KE + 0.1, T_DIDNT - 0.3, 'ILLUSTRATION', 'The clock holds prices still'),
       (T_DIDNT - 0.1, KG - 0.1, 'ILLUSTRATION', 'Real prices kept rising'),
       (KG + 0.1, KH - 0.1, 'MEASURED', 'Growth since 1970, not adjusted for inflation  \u00b7  Census'),
       (KH + 0.1, 968.0, 'MODEL', 'The down-payment clock, 1970 and 2025  \u00b7  Census')]

if __name__ == '__main__':
    main(Scene, F0, F1 if os.environ.get('ENDING') == 'first' else 28788, TAG)
