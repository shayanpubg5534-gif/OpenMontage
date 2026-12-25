#!/usr/bin/env python3
"""Chapter 4, two paychecks and one (film 550.7 to 606.2 s, frames 16521 to 18184).

A price in years of income is a height: each block under a house is one year of that household's whole income. The couple
of the opening stand by a house on 2.9 blocks and can look in at the door, in 1987 and in 2025. The woman who lives on
one paycheck stands by hers: 4.8 blocks in 1987, 5.8 in 2025. The same people, the same block height, the same camera.

A block is 0.60 m, so 2.9 blocks are 1.74 m (their eye level), 4.8 are 2.88 m, 5.8 are 3.48 m.
"""
from world import *                                                                                      # noqa: F401,F403

F0, F1 = 16521, 18184
A1, A2, A3, A4, A5 = ['c4_01.%d' % i for i in range(1, 6)]
B1, B2, D1 = 'c4_02.1', 'c4_02.2', 'c4_03.1'
T_TWO, T_87, T_29, T_25, T_CLK, T_59 = w(A1, 'two'), w(A2, '1987'), w(A4, 'did') * 0 + w(A3, '2.9'), w(A4, '2025'), w(A5, '5.7'), w(A5, '5.9')
T_PACE, T_PAY, T_14, T_17 = w(B1, 'pace'), w(B2, 'payment'), w(B2, '14'), w(B2, '17')
T_ONE, T_48, T_58, T_11 = w(D1, 'one'), w(D1, '4.8'), w(D1, '5.8'), w(D1, 'clock')
CUT = w(D1) - 0.18
XH1, XH2 = 1.55, 1.75
HS = 0.40


class Scene(World):
    def __init__(self, W=1920, H=1080):
        super().__init__(W, H)
        self.man, self.woman = Actor('man', -4.6, 2.0, yaw=0.62), Actor('woman', -5.3, 4.4, yaw=0.62)
        m, f = self.man, self.woman
        m.walk(-1.55, 550.2, step=0.42, tstep=0.46)
        f.walk(-2.25, 550.35, step=0.40, tstep=0.46)
        for a, k in ((m, 0.0), (f, 0.2)):
            a.look(549, yaw=0.80, smile=0.55, gx=0.3)
            a.look(T_29 - 0.6 + k, yaw=0.74, pitch=0.05, gx=0.5, gy=0.1, brow=0.5, smile=0.6)
            a.look(T_25 + k, brow=0.75, open=0.15, pitch=0.08)
            a.look(w(A4, 'did') + k, open=0.0, brow=0.3, smile=0.9)
            a.look(T_CLK - 0.2 + k, pitch=0.25, gy=0.5, smile=0.4)
        m.look(T_PACE - 0.4, yaw=-0.55, gx=-0.5, pitch=0.0, gy=0.0, smile=0.95)
        f.look(T_PACE - 0.2, yaw=0.95, gx=0.5, pitch=0.0, gy=0.0, smile=0.95)
        for a, k in ((m, 0.0), (f, 0.15)):                                       # the bill
            a.look(T_PAY - 0.2 + k, yaw=0.70, gx=0.35, pitch=-0.16, gy=-0.45, smile=0.1, brow=0.2)
            a.look(T_17 + 0.1 + k, brow=0.6, worry=0.55, smile=-0.25, open=0.1)
            a.look(T_17 + 1.8 + k, open=0.0)

        def hold(t, po):                                                         # he takes the statement out of his jacket
            u = ss((t - T_PAY + 0.55) / 0.5)
            px, py = po['pelvis']
            return (px + 0.300, py + 0.235, u, (-0.45, -1.0), dict(z=-0.13, hand=(0.86, 0.50, 0.05), palm=(0.05, 0.10, 1.0), curl=0.30, spread=0.10)) if u > 0 else None
        m.hands['near'] = hold
        self.one = Actor('single_w', -4.2, 1.2, yaw=0.62)
        s = self.one
        s.walk(-1.45, CUT - 0.5, step=0.42, tstep=0.46)
        s.look(580, yaw=0.80, smile=0.35)
        s.look(T_48 - 0.8, yaw=0.72, pitch=0.35, gy=0.6, gx=0.4, smile=0.0, brow=0.5)
        s.look(T_58 - 0.6, pitch=0.46, gy=0.85, brow=0.8, open=0.35, worry=0.4)
        s.look(T_58 + 1.0, open=0.0, worry=0.85, smile=-0.45)
        s.look(T_11 + 1.8, pitch=0.05, gy=-0.2, slump=0.5, smile=-0.55)

        def visor(t, po):                                                        # a hand over her eyes to see that high
            u = ss((t - T_48 - 0.2) / 0.5) * (1 - ss((t - T_11 - 1.6) / 0.6))
            px, py = po['pelvis']
            return (px + 0.112, py + 0.712, u, (0.55, -0.85), dict(z=-0.09, bz=-0.55, hand=(0.30, 0.42, 0.85), palm=(0.30, -0.95, 0.30), curl=0.10, spread=0.0)) if u > 0 else None
        s.hands['near'] = visor

    def frame(self, f):
        t = f / FPS
        return self.done_(f, self.pair(t) if t < CUT else self.single(t))

    def done_(self, f, dark):
        return self.done(f, dark=dark)

    # ---- the couple ----------------------------------------------------------------------------------------------------
    def pair(self, t):
        u = ss((t - T_25 + 1.0) / 1.3)                                             # 1987 becomes 2025 around them
        bill = ss((t - T_PAY + 0.9) / 1.0)
        self.start(self.path([(550.6, (-0.75, 1.50, -8.2), 0.92, 0.470), (T_29 + 1.5, (0.05, 1.50, -7.6), 0.92, 0.455), (T_PAY - 1.4, (0.10, 1.50, -7.4), 0.92, 0.450, 'lin'),
                              (T_PAY + 0.4, (-1.05, 1.50, -6.3), 0.92, 0.455), (CUT, (-1.05, 1.50, -6.1), 0.92, 0.450, 'lin')], t))
        E = self.era('1987', '2025', u)
        self.sky(E, sun=0.30, t=t)
        self.hills(E)
        top = 2.9 * BL
        self.field(E, [(XH1, 1.6 + top * 0.5, 1.6, 2.7, (0.72, 0.48, 0.24)), (-1.6, 1.2, 0.0, 1.5, (0.24, 0.18, 0.11))])
        self.tree('a', -6.4, 6.0, 5.6, 5, t, E)
        self.tree('b', 6.6, 7.0, 6.4, 9, t, E)
        self.tree('c', -2.7, 9.5, 5.0, 14, t, E)
        self.ground(E, walk=(0.9, -5.4))
        self.fence(4.6, -14, 14, h=0.75, gain=0.8)
        z = 1.7
        self.blocks(2.9, XH1, z, lab='OF THEIR INCOME')
        self.house('two', XH1, z + 0.05, 'cream', s=HS, y=top, t=t, shrubs=False, ppm=230)
        # the year, over the street
        L = (0.98, 0.86, 0.70)
        if u < 0.5:
            self.board(0.860, 0.135, 0.20, 0.135, [('1987', 0.085, STEN, AMBER, 1.0, 0.5)], d=t - T_87 + 0.35, on=t - T_87, out=t - T_25 + 0.71)
        elif t < T_PAY - 0.7:
            self.board(0.860, 0.135, 0.20, 0.135, [('2025', 0.085, STEN, TEAL, 1.0, 0.5)], d=t - T_25 + 0.35, on=t - T_25, out=t - T_CLK + 0.95)
        self.woman.draw(self, t, 0.10, light=L, rim=0.8)
        self.man.draw(self, t, 0.0, light=L, rim=0.8, held={'near': self.slip(t)} if t > T_PAY - 0.5 else None)
        # the measure, against the blocks
        a = ss((t - T_29 + 0.1) / 0.25) * (1 - ss((t - T_CLK + 1.0) / 0.3))
        if a > 0.01:
            self.measure(XH1 + 1.25 + 0.30, z, top, '2.9', a)
        if T_CLK - 0.8 < t < T_PAY - 0.8:
            # December 24: each figure with its own year, both up to the end, as in the last chapter; the big 2025 leaves first
            a = 1 - ss((t - T_PAY + 1.1) / 0.3)
            if t > T_59 - 0.45:                                                             # comes down from behind the 1987 card
                self.board(0.200, 0.3140, 0.33, 0.096, [('2025:  5.9 YEARS', 0.056, STEN, TEAL, 1.0, 0.5)], d=t - T_59 + 0.40, on=t - T_59 + 0.05, up=0.12, out=t - T_PAY + 1.1)
            self.print(0.200, 0.199, 0.33, 0.122, [('THEIR DOWN-PAYMENT CLOCK', 0.0235, INTER, INK, 0.185), ('1987:  5.7 YEARS', 0.056, STEN, INK, 0.645)], d=t - T_CLK + 0.6, up=0.4, threads=True, a=a)
        if T_PACE - 0.3 < t < T_PAY - 0.8:
            self.print(0.700, 0.330, 0.0001, 0.0001, [], d=-1)
        if t > T_PAY - 0.5:
            self.statement(t)
        return ss((t - 550.55) / 0.35)

    def slip(self, t):
        """The payment statement in his hand, drawn between his fingers and his thumb."""
        a = ss((t - T_PAY + 0.25) / 0.3)
        if a <= 0:
            return None

        def draw(wd, F, S, po, s_):
            wr, d_, n, th_ = F.hand_frame(S, po, s_)
            q = wr + d_ * 0.090
            x, y, z = float(q[0]), float(q[1]), float(q[2])

            def d(c, X, s):
                c.save()
                p0 = X(x, y)
                c.rotate(-13, *p0)
                r = skia.Rect.MakeLTRB(p0[0] - 0.035 * s, p0[1] - 0.235 * s, p0[0] + 0.195 * s, p0[1] + 0.055 * s)
                pp = skia.Path()
                pp.addRect(r)
                c.drawPath(pp, self.th.paper((244, 238, 222), tile_px=200))
                self.th.edge(c, pp, a=0.6)
                for i in range(4):
                    c.drawLine(r.left() + 0.03 * s, r.top() + (0.05 + 0.045 * i) * s, r.right() - (0.03 + 0.03 * (i % 2)) * s, r.top() + (0.05 + 0.045 * i) * s, self.th.flat((0.2, 0.2, 0.2), 0.5, stroke=0.010 * s))
                c.restore()
            self.card(z, d, (x - 0.3, x + 0.4, y - 0.3, y + 0.5), light=1.0)
        return draw

    def statement(self, t):
        """A month of their income as a strip of 20 notes; the payment takes 14%, then 17.5% of it. In the sky over
        them, clear of their faces and of the house and its door."""
        th, W, H, k = self.th, self.W, self.H, self.k
        d_ = t - T_PAY + 0.35
        e = settle(d_, 0.45)
        X0, X1, Y0, hh = 0.030 * W, 0.560 * W, (0.140 - 0.5 * (1 - e)) * H, 0.200 * H
        r = skia.Rect.MakeLTRB(X0, Y0, X1, Y0 + hh)
        p = skia.Path()
        p.addRoundRect(r, 8 * k, 8 * k)
        sh = 14.0 + 3.5 * ss((t - T_17 + 0.25) / 0.55) if t > T_14 - 0.3 else 0.0
        show = ss((t - T_14 + 0.15) / 0.4)
        bx0, bx1, by0, by1 = X0 + 0.025 * W, X1 - 0.025 * W, Y0 + 0.084 * H, Y0 + 0.147 * H
        cut = bx0 + (bx1 - bx0) * sh / 100 * show

        def d(c):
            tp = th.flat((0.55, 0.50, 0.40), 0.9, stroke=2.2 * k)
            for sx in (0.06, 0.94):
                c.drawLine(X0 + sx * (X1 - X0), Y0 + 2, X0 + sx * (X1 - X0), -10, tp)
            c.drawPath(p, th.paper((232, 222, 198), tile_px=260))
            th.edge(c, p, width=2.0, a=0.7)
            c.drawRect(skia.Rect.MakeLTRB(bx0, by0, bx1, by1), th.paper((120, 158, 122), tile_px=220))
            if show > 0:
                c.drawRect(skia.Rect.MakeLTRB(bx0, by0, cut, by1), th.paper((204, 72, 48), tile_px=220))
            for i in range(1, 10):
                x = bx0 + (bx1 - bx0) * i / 10
                c.drawLine(x, by0, x, by1, th.flat((0.05, 0.05, 0.04), 0.35, stroke=1.6 * k))
        th.sheet(d, shadow=(5 * k, 10 * k, 11 * k, 0.45), light=0.98, box=(r.left() - 20, -14, r.right() + 20, r.bottom() + 20))
        L = []
        n, _ = th.text("ONE MONTH OF INCOME", bx0, Y0 + 0.055 * H, 0.030 * H, font=INTER, wght=None, align='l', track=0.03)
        L.append((n, INK))
        if show > 0.3:
            v, _ = th.text('ABOUT 14%' if t < T_17 - 0.05 else '17.5%', bx1, Y0 + 0.066 * H, 0.050 * H, font=STEN, wght=800, align='r', track=0.02)
            L.append((v, RED))
            y_, _ = th.text('PAYMENT  \u00b7  %d' % (2021 if t < T_17 - 0.05 else 2025), bx0, Y0 + 0.184 * H, 0.026 * H, font=INTER, wght=None, align='l', track=0.03)
            L.append((y_, RED))

        def tx(c):
            for q, col in L:
                c.drawPath(q, skia.Paint(AntiAlias=True, Color=skia.Color(*col)))
        th.sheet(tx, light=0.98, box=(r.left(), r.top(), r.right(), r.bottom()))

    # ---- one paycheck ----------------------------------------------------------------------------------------------------
    def single(self, t):
        u = ss((t - T_58 + 1.3) / 1.3)
        n = lerp(4.8, 5.8, ss((t - T_58 + 0.55) / 0.75))
        # December 24: we meet her first, close enough to know her, and only then see how high the house stands
        self.start(self.path([(CUT, (-2.95, 1.45, -6.5), 0.92, 0.476), (CUT + 0.9, (-2.35, 1.46, -6.7), 0.92, 0.476, 'lin'), (T_48 + 0.8, (-0.35, 1.70, -10.4), 0.92, 0.575), (T_58 - 0.9, (-0.35, 1.70, -10.3), 0.92, 0.575, 'lin'),
                              (T_58 + 0.8, (-0.30, 1.90, -11.6), 0.92, 0.560), (606.2, (-0.30, 1.90, -11.3), 0.92, 0.560, 'lin')], t))
        E = self.era('1987', '2025', u)
        self.sky(E, sun=0.30, t=t)
        self.hills(E)
        top = n * BL
        self.field(E, [(XH2, top + 0.3, 1.6, 3.3, (0.80, 0.54, 0.27)), (-1.6, 1.2, 0.0, 1.5, (0.12, 0.10, 0.08))])
        self.tree('a', -6.4, 6.0, 5.6, 5, t, E)
        self.tree('b', 7.4, 7.0, 6.4, 9, t, E)
        self.tree('c', -2.7, 9.5, 5.0, 14, t, E)
        self.ground(E, walk=(0.9, -9.6))
        self.fence(4.6, -14, 14, h=0.75, gain=0.8)
        z = 1.7
        self.blocks(n, XH2, z, lab='OF HER INCOME')
        self.house('two', XH2, z + 0.05, 'cream', s=HS, y=top, t=t, shrubs=False, ppm=230)
        yb = (0.415, 0.214, 0.17, 0.125)                                                       # the year hangs between her and the house, clear of both
        # December 25: 1987 goes and takes its 4.8 with it; the sign is blank until 2025 is lit; 5.8 comes as it is spoken
        if t < T_58 - 0.77:
            self.board(*yb, [('1987', 0.078, STEN, AMBER, 1.0, 0.5)], d=t - CUT + 0.0, on=t - CUT - 0.3, out=t - T_58 + 1.13)
        else:
            self.board(*yb, [('2025', 0.078, STEN, TEAL, 1.0, 0.5)], d=t - T_58 + 0.75, on=t - T_58 + 0.40)
        self.one.draw(self, t, 0.0, light=(0.96, 0.84, 0.70), rim=0.75)
        a = ss((t - T_48 + 0.1) / 0.25) * (1 - ss((t - T_58 + 1.15) / 0.22)) + ss((t - T_58 + 0.10) / 0.22)
        if a > 0.01:
            self.measure(XH2 + 1.25 + 0.30, z, top, '4.8' if t < T_58 - 0.5 else '5.8', a)
        if t > T_11 - 0.4:
            self.print(0.168, 0.300, 0.30, 0.190, [('11.5 YEARS', 0.074, STEN, RED, 0.36), ('HER DOWN-PAYMENT CLOCK  \u00b7  2025', 0.026, INTER, INK, 0.79)], d=t - T_11 + 0.2, up=0.5, threads=True)
        return 1.0 - 0.0


TAG = [
    (551.0, T_CLK - 1.0, 'MODEL', 'Home price in years of income, two-earner households  \u00b7  Census'),
    (T_CLK - 0.8, T_PAY - 0.9, 'MODEL', 'The down-payment clock for two-earner households  \u00b7  Census'),
    (T_PAY - 0.5, CUT - 0.1, 'ILLUSTRATION', 'Principal and interest, share of two-earner income  \u00b7  Census, FHFA'),
    (CUT + 0.1, 606.0, 'MODEL', 'Home price in years of income, one-earner households  \u00b7  Census'),
]

if __name__ == '__main__':
    main(Scene, F0, F1, TAG)
