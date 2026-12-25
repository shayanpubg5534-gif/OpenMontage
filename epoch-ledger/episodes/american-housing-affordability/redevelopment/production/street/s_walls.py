#!/usr/bin/env python3
"""Chapter 3, the payment wall (film 387.27 to 456.27 s, frames 11618 to 13687).

The two walls a buyer has to get past, one behind the other on the way to a lit house: first the money to get in, then
the monthly payment. The couple of the opening stand before them. When the payment wall drops, the light of the house
comes over it and reaches their faces; the first wall has not moved. Then the payment wall comes back, and the light goes.

Heights are to scale within each wall: 0.28 m a year of saving; 7.07 cm a percent of income (20.5% is chin high, 28% is
over their heads). The two scales differ, so the walls are never compared with each other.
"""
from world import *                                                                                      # noqa: F401,F403
import world as WD

F0, F1 = 11618, 13687
A1, A2, A3, B1, B2, C1, C2, C3, D1 = 'c3_01.1', 'c3_01.2', 'c3_01.3', 'c3_02.1', 'c3_02.2', 'c3_03.1', 'c3_03.2', 'c3_03.3', 'c3_04.1'
T_DROP, T_205, T_LOW, T_21, T_31 = w(A1, 'dropped'), w(A2, '20'), w(A2, 'lowest'), w(A3, '2021'), w(A3, '3.1')
T_OTHER, T_49 = w(B1, 'other'), w(B2, '4.9')
T_BACK, T_52, T_63 = w(C1, 'came'), w(C2, '52'), w(C3, '6.3')
T_SAME, T_33, T_63B, T_41 = w(D1, 'same'), w(D1, '3.3'), w(D1, '6.3'), w(D1, '41')
Z0, Z1 = -0.55, 2.3
W1, W2 = (-0.62, 0.50), (1.62, 2.74)
YR, PC = 0.28, 0.0707
H_ENTRY = 9.7 * YR
RATIO = (0.063 / 12 / (1 - (1 + 0.063 / 12) ** -360)) / (0.033 / 12 / (1 - (1 + 0.033 / 12) ** -360))


def pay(t):
    """The payment wall's height, in percent of a median income."""
    a = 28.0 - 7.5 * ss((t - (T_DROP - 0.25)) / 1.15) + 0.35 * math.sin(26 * (t - T_DROP - 0.9)) * math.exp(-7 * max(0, t - T_DROP - 0.9)) * (1 if t > T_DROP + 0.9 else 0)
    return lerp(a, 28.0, ss((t - T_BACK) / (T_63 + 0.3 - T_BACK)) * 0.92 + 0.08 * ss((t - T_63) / 0.5)) if t > T_BACK else a


class Scene(World):
    def __init__(self, W=1920, H=1080):
        super().__init__(W, H)
        self.man, self.woman = Actor('man', -2.62, 2.0, yaw=0.62), Actor('woman', -3.30, 4.4, yaw=0.62)
        m, f = self.man, self.woman
        # he steps up to the wall when it drops; she follows; both step back when it returns
        t = T_DROP + 0.9
        m.walk(-1.155, t, step=0.34, tstep=0.50)
        f.walk(-1.86, t + 0.35, step=0.33, tstep=0.50)
        m.walk(-1.95, T_BACK + 1.2, step=0.26, tstep=0.55, yaw=0.72)
        f.walk(-2.62, T_BACK + 1.5, step=0.26, tstep=0.55, yaw=0.72)
        for a, k in ((m, 0.0), (f, 0.25)):
            a.look(386.0, yaw=0.68, pitch=0.10, gy=0.30, gx=0.40, smile=-0.10, worry=0.35)
            a.look(T_DROP + 0.15 + k, brow=0.85, open=0.35, worry=0.0, pitch=0.02, gy=0.10, smile=0.25)
            a.look(T_DROP + 1.3 + k, open=0.05, brow=0.45, smile=0.75, pitch=0.06, gy=0.15)
        f.look(T_205 - 0.2, yaw=0.95, smile=0.9)
        m.look(T_LOW, yaw=-0.45, gx=-0.5, smile=0.85, pitch=0.0).look(T_LOW + 2.0, yaw=0.70, gx=0.4)
        for a, k in ((m, 0.1), (f, 0.0)):                                    # the first wall is still there, over their heads
            a.look(T_OTHER + 0.35 + k, yaw=0.60, pitch=0.42, gy=0.75, gx=0.3, smile=-0.10, brow=0.40, worry=0.45, open=0.12)
            a.look(T_49 + 0.3 + k, smile=-0.35, open=0.0, worry=0.65, pitch=0.34)
            a.look(T_BACK + 0.25 + k, yaw=0.88, pitch=0.12, gy=0.25, gx=0.5, brow=0.9, open=0.40, smile=-0.35, worry=0.7)
            a.look(T_BACK + 2.4 + k, open=0.05, brow=0.35, smile=-0.55, worry=0.95, pitch=0.24, gy=0.5)
        f.look(T_52 - 1.2, yaw=0.30, gx=0.75, pitch=0.12)
        m.look(T_63 + 0.4, slump=0.55, pitch=-0.10, gy=-0.35, worry=1.0)
        f.look(T_63 + 0.9, yaw=0.95, pitch=0.05, gx=0.5, gy=0.0, worry=0.7)
        for a, k in ((m, 0.0), (f, 0.2)):                                    # the two sheets
            a.look(T_SAME - 0.3 + k, yaw=0.80, pitch=0.22, gy=0.4, gx=0.5, worry=0.35, smile=-0.1, slump=0.1)
            a.look(T_63B + 0.2 + k, brow=0.7, open=0.25, pitch=0.30)
            a.look(T_41 + 0.2 + k, open=0.05, worry=0.95, smile=-0.6, brow=0.2)

        def touch(t, po):                                                    # his hand goes to the first wall as he looks up
            u = ss((t - T_OTHER - 0.45) / 0.85) * (1 - ss((t - T_OTHER - 2.15) / 0.75))         # a touch, and his hand comes away
            return (W1[0] + 0.002, 1.36, u, (-0.35, -1.0), dict(z=-0.20, hand=(0.10, 1.0, 0.0), palm=(1.0, -0.10, 0.0), curl=0.05, spread=0.55)) if u > 0 else None
        m.hands['near'] = touch

        def close(t, po):                                                    # hers to her collar when it comes back
            u = ss((t - T_BACK - 1.0) / 0.6) * (1 - ss((t - T_SAME - 2.0) / 0.7))
            px, py = po['pelvis']
            return (px + 0.175, py + 0.330, u, (-0.35, -1.0), dict(z=-0.115, hand=(-0.42, 0.90, 0.22), palm=(-0.75, -0.25, 0.60), curl=0.34, spread=0.10)) if u > 0 else None
        f.hands['near'] = close

    def cam(self, t):
        # the payment wall alone, and the house behind it as it drops; the walls and the couple; the couple in the light;
        # the other wall from low down; the payment wall again as it climbs in front of the house; the couple, shut out
        P0, P1 = ((3.16, 1.50, -5.60), 0.92, 0.458), ((3.10, 1.50, -5.25), 0.92, 0.452)
        B, B2 = ((0.04, 1.52, -7.0), 0.92, 0.472), ((0.08, 1.51, -6.8), 0.92, 0.468)
        M, M2 = ((-1.42, 1.46, -5.0), 0.92, 0.440), ((-1.36, 1.46, -4.75), 0.92, 0.432)
        U, U2 = ((0.02, 1.02, -6.1), 0.92, 0.560), ((0.00, 0.98, -5.95), 0.92, 0.566)
        V = 0.99 / (460 - T_63 - 2.21)
        return self.path([(387.2, *P0), (T_DROP + 1.0, *P1, 'lin'), (T_205 - 0.2, *B), (T_31 - 5.4, *B2, 'lin'), (T_31 - 3.4, *M), (T_OTHER - 0.35, *M2, 'lin'), (T_OTHER + 1.5, *U), (T_BACK - 0.7, *U2, 'lin'),
                          (T_BACK + 0.9, (0.10, 1.52, -6.9), 0.92, 0.468), (T_BACK + 2.4, (0.12, 1.52, -6.8), 0.92, 0.467, 'lin'), (T_BACK + 5.0, (3.22, 1.50, -5.75), 0.92, 0.460), (T_63 - 3.4, (3.12, 1.50, -5.35), 0.92, 0.453, 'lin'),
                          (T_63 - 1.3, (0.14, 1.52, -6.75), 0.92, 0.466), (T_63 + 2.2, (0.16, 1.52, -6.6), 0.92, 0.462, 'lin'),
                          (T_63 + 3.2, tuple(lerp(p, q, V) for p, q in zip((0.42, 1.5, -6.9), (0.46, 1.5, -6.6))), 0.92, lerp(0.468, 0.462, V)), (460, (0.46, 1.5, -6.6), 0.92, 0.462, 'lin')], t)

    def wall(self, x0, x1, h, name, words, col, glow, plate=1.0):
        """A brick wall that crosses the way: its near end, the side that faces the camera's axis, and its top."""
        th = self.th
        key = 'wall%s' % name

        def bricks(S):
            S.c.drawRect(skia.Rect.MakeWH(S.W, S.H), th.paper(tuple(int(v * 0.62) for v in col), tile_px=260))
            r = Rng(3 if name == 'e' else 8)
            bh, bw = 0.155, 0.36
            for j in range(int(4.2 / bh)):
                off = 0.0 if j % 2 else -bw / 2
                x = off
                while x < S.x1:
                    v = r.u(0.88, 1.10)
                    a, b = S.proj(max(0, x) + 0.008, j * bh + bh - 0.010), S.proj(min(S.x1, x + bw) - 0.008, j * bh + 0.004)
                    if b[0] > a[0]:
                        S.c.drawRoundRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), 0.012 * S.ppm, 0.012 * S.ppm, th.paper(tuple(int(min(255, c * v)) for c in col), tile_px=200))
                        S.c.drawLine(a[0], a[1] + 1, b[0], a[1] + 1, th.flat((1, 0.95, 0.85), 0.28, stroke=1.4 * self.k))
                    x += bw
        wd = x1 - x0
        near = self.pic(key, (0, wd, 0, 4.2), bricks, 330 * self.k)
        side = self.pic(key + 's', (0, Z1 - Z0, 0, 4.2), bricks, 200 * self.k)
        img, _, pp, _ = side
        # the side that shows: left faces for a wall to the right of the eye, right faces for one to its left
        xs = x0 if th.ex < x0 else x1 if th.ex > x1 else None
        smp = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
        self.shade((x0 + x1) / 2, Z0, 0.75, 0.55, ry=0.06)
        if xs is not None:
            p = [th.proj(xs, h, Z0), th.proj(xs, h, Z1), th.proj(xs, 0, Z1), th.proj(xs, 0, Z0)]
            u0 = (4.2 - h) * pp
            src = [skia.Point(0, u0), skia.Point(img.width(), u0), skia.Point(img.width(), img.height()), skia.Point(0, img.height())]
            m = skia.Matrix()
            m.setPolyToPoly(src, [skia.Point(*q) for q in p])

            def sd(c):
                c.clipPath(poly(p), True)
                c.concat(m)
                c.drawImage(img, 0, 0, smp)
            th.sheet(sd, light=self.F, gain=0.62 if xs == x0 else 0.85 + 0.5 * glow, box=bounds(p, 3))
        top = [th.proj(x0, h, Z0), th.proj(x1, h, Z0), th.proj(x1, h, Z1), th.proj(x0, h, Z1)]
        if th.ey > h:
            th.sheet(lambda c: (c.drawPath(poly(top), th.paper(tuple(min(255, int(v * 1.12)) for v in col), tile_px=260)), th.edge(c, poly(top), a=0.6)), light=self.F, gain=1.0 + 0.6 * glow, box=bounds(top, 3))
        # the near end sinks into the ground as the wall drops
        self.lay(near, Z0, x=x0, y=h - 4.2, light=self.F, gain=1.05, clip=0.0, shadow=0)
        self.rect(Z0 - 0.01, x0 - 0.04, x1 + 0.04, h - 0.03, h + 0.07, tuple(min(255, int(v * 1.15)) for v in col), edge=0.8, shadow=(0, 0.03, 0.03, 0.4))
        # the name, on a pale card let into the wall
        ch = 0.62
        yt = min(h - 0.16, 1.30)
        if plate < 0.01:
            return
        self.rect(Z0 - 0.02, x0 + 0.07, x1 - 0.07, yt - ch, yt, tuple(int(c0 + (c1 - c0) * plate) for c0, c1 in zip(col, (236, 226, 202))), r=0.02, edge=0.6 * plate, light=0.92)
        for i, s in enumerate(words):
            self.ink(s, (x0 + x1) / 2, yt - (0.265 if i == 0 else 0.51), Z0 - 0.02, 0.165 if len(s) < 8 else 0.155, light=1.0, a=plate, maxw=x1 - x0 - 0.24)

    def frame(self, f):
        t = f / FPS
        th, k = self.th, self.k
        self.start(self.cam(t))
        p = pay(t)
        hp = p * PC
        two = t > T_63 + 2.2                                                   # the last beat: the two payment sheets
        u25 = ss((t - T_BACK) / 3.0)
        E = self.era('2020', '2025', u25)
        self.sky(E, sun=0.80, t=t)
        self.hills(E, clear=(-19.5, -4.5))
        open_ = ss((28.0 - p) / 7.0)                                             # how much light comes over
        xh, zh = 5.15, 5.4
        pools = [(xh, 1.6, zh, 5.2, (0.95, 0.62, 0.32)), (xh - 3.0, 1.0, 2.0, 3.0, (0.42 * open_ + 0.08, 0.28 * open_ + 0.05, 0.14 * open_ + 0.02)),
                 (-2.1, 1.2, 0.0, 1.7, (0.42 * open_, 0.28 * open_, 0.15 * open_))]
        self.field(E, pools)
        self.tree('t1', -6.9, 7.5, 6.6, 11, t, E)
        self.tree('t2', 0.9, 9.5, 7.2, 4, t, E)
        self.ground(E, walk=(1.0, -5.0))
        self.house('h', xh, zh, 'cream', t=t, gain=0.80)
        self.fence(3.3, -14, 2.0, col=(196, 200, 190))
        # the beam of the house over the payment wall, to where they stand
        if open_ > 0.02 and not two:
            q = [th.proj(xh - 2.6, 2.2, 3.0), th.proj(xh - 2.6, 1.3, 3.0), th.proj(-2.9, 0.9, 0.2), th.proj(-2.9, 2.05, 0.2)]

            def beam(c):
                pt = skia.Paint(AntiAlias=True)
                pt.setShader(grad([q[0], q[3]], [(0.0, (0.55, 0.36, 0.17)), (0.75, (0.20, 0.13, 0.06)), (1.0, (0, 0, 0))]))
                c.drawPath(poly(q), pt)
            th.glow(beam, blur=26 * k, gain=0.55 * open_, box=bounds(q, 90 * k))
        # its name goes to the two sheets, which carry the same words
        self.wall(*W2, hp, 'p', ('MONTHLY', 'PAYMENT'), (186, 104, 78), 1.0, 1 - ss((t - T_33 + 0.35) / 0.30))
        self.wall(*W1, H_ENTRY, 'e', ('MONEY TO', 'GET IN'), (122, 128, 140), open_)
        lw = 0.45 + 0.65 * open_
        L = (lerp(0.52, 1.02, lw), lerp(0.58, 0.88, lw), lerp(0.62, 0.70, lw))
        self.woman.draw(self, t, 0.12, light=L, rim=0.25 + 0.65 * open_)
        self.man.draw(self, t, 0.0, light=L, rim=0.25 + 0.65 * open_)
        # what the walls are, in numbers
        if t < T_BACK:
            g = 1 - ss((t - T_BACK + 0.5) / 0.4)
            # every figure on the left, in the sky over the couple: the house and its door stay clear
            if t < T_OTHER + 0.2 + LEAVE:
                low = t > T_LOW - 0.05
                self.board(0.200, 0.240, 0.33, 0.225, [('ABOUT 20.5%', 0.088, STEN, GOLD, 1.0, 0.38), ('LOWEST SINCE 1972' if low else 'OF INCOME  \u00b7  2020', 0.032, INTER, GOLD if low else CREAM, 1.0 if low else 0.85, 0.78)],
                           d=t - T_205 + 0.30, on=t - T_205, out=t - T_21 + 0.40)         # 2020's share leaves with 2020
                self.print(0.200, 0.225, 0.32, 0.165, [('ABOUT 3.1%', 0.060, STEN, RED, 0.36), ('AVERAGE RATE  \u00b7  2021', 0.030, INTER, INK, 0.76)], d=t - T_31 + 0.15, up=0.35, out=t - T_OTHER - 0.2)
            else:
                self.board(0.200, 0.228, 0.36, 0.210, [('ALMOST 4.9 YEARS', 0.074, STEN, CREAM, 1.0, 0.36), ('OF INCOME, FOR THE MEDIAN NEW HOME', 0.029, INTER, CREAM, 0.9, 0.76)], d=t - T_49 + 0.30, on=t - T_49, out=t - T_BACK + 0.40)
        elif not two:
            self.print(0.795, 0.140, 0.32, 0.170, [('ABOUT +52%', 0.066, STEN, RED, 0.36), ('HOME PRICES, 2020 TO 2025', 0.028, INTER, INK, 0.77)], d=t - T_52 + 0.25, up=0.4, threads=True, out=t - T_63 + 2.75)
            self.board(0.200, 0.235, 0.32, 0.215, [('3.1%  \u2192  6.3%', 0.074, STEN, CORAL, 1.15, 0.38), ('AVERAGE RATE, 2021 TO 2025', 0.028, INTER, CREAM, 0.85, 0.78)], d=t - T_63 + 0.55, on=t - T_63, out=t - T_63 - 1.85)
        if two:
            self.sheets(t)
        return self.done(f, dark=ss((t - 387.0) / 0.5) if t < 387.6 else 1.0)

    def sheets(self, t):
        """The same loan, two rates: the monthly payment as the height of a sheet, to scale (1 to 1.41)."""
        x0, wd, h = 0.66, 1.34, 1.56
        yb = 0.52
        dr = lambda d: (1 - back_out(d / 0.5, 1.2)) * 3.2 if d < 0.5 else 0.0
        for i, (rate, yr, hh, t0) in enumerate((('3.3%', '2020 AVERAGE', h, T_33 - 0.35), ('6.3%', '2025 AVERAGE', h * RATIO, T_63B - 0.35))):
            if t < t0:
                continue
            x = x0 + i * (wd + 0.26)
            grow = 1.0 if i == 0 else ss((t - T_63B - 1.0) / 1.5)
            hn = h + (hh - h) * grow
            y = yb + dr(t - t0)

            def d(c, X, s, i=i, x=x, y=y, hn=hn):
                th = self.th
                for sx in (0.12, wd - 0.12):
                    a, b = X(x + sx, y + hn), X(x + sx, y + 9)
                    c.drawLine(*a, *b, th.flat((0.55, 0.50, 0.40), 0.9, stroke=2.4 * self.k))
                a, b = X(x, y + hn), X(x + wd, y)
                pth = skia.Path()
                pth.addRoundRect(skia.Rect.MakeLTRB(a[0], a[1], b[0], b[1]), 0.02 * s, 0.02 * s)
                c.drawPath(pth, th.paper((234, 226, 204), tile_px=260))
                if hn > h + 0.01:
                    q = X(x, y + h)
                    r = skia.Rect.MakeLTRB(a[0], a[1], b[0], q[1])
                    c.save()
                    c.clipRect(r)
                    c.drawRect(r, th.paper((226, 116, 84), tile_px=260))
                    for j in range(-10, 40):
                        c.drawLine(r.left() + j * 0.11 * s, r.bottom(), r.left() + (j + 6) * 0.11 * s, r.bottom() - 0.66 * s, th.flat((0.40, 0.06, 0.03), 0.35, stroke=2.2 * self.k))
                    c.restore()
                    c.drawLine(r.left(), r.bottom(), r.right(), r.bottom(), th.flat((0.1, 0.05, 0.04), 0.8, stroke=2.2 * self.k))
                th.edge(c, pth, a=0.7)
            self.card(-0.75, d, (x - 0.05, x + wd + 0.05, y - 0.05, y + hn + 6), light=0.94)
            self.ink(rate, x + wd / 2, y + 1.02, -0.76, 0.34, INK if i == 0 else RED, light=1.0)
            self.ink(yr, x + wd / 2, y + 0.76, -0.76, 0.108, font=INTER, light=1.0)
            self.ink('MONTHLY', x + wd / 2, y + 0.36, -0.76, 0.170, light=1.0)
            self.ink('PAYMENT', x + wd / 2, y + 0.13, -0.76, 0.170, light=1.0)
        self.ink('+41%', x0 + wd + 0.26 + wd / 2, yb + h + 0.20, -0.77, 0.27, (255, 244, 224), light=1.15, a=ss((t - T_41 + 0.1) / 0.2))
        self.print(0.205, 0.225, 0.32, 0.165, [('THE SAME LOAN', 0.056, STEN, INK, 0.36), ('AT 2025 PRICES', 0.031, INTER, INK, 0.77)], d=t - T_SAME + 0.1, up=0.4, threads=True)


TAG = [
    (387.6, T_21 - 0.3, 'ILLUSTRATION', 'Principal and interest as a share of median household income  \u00b7  Census, FHFA'),
    (T_21, T_OTHER - 0.3, 'MEASURED', 'Average rate on purchase mortgages  \u00b7  FHFA'),
    (T_OTHER, T_BACK - 0.3, 'MEASURED', 'Median new-home price in years of median household income  \u00b7  Census'),
    (T_BACK, T_63 + 2.0, 'MEASURED', 'All-transactions house price index; average purchase rates  \u00b7  FHFA'),
    (T_63 + 2.4, 456.2, 'ILLUSTRATION', 'The same loan, 2020 and 2025 average rates; sheet heights to scale  \u00b7  FHFA'),
]

if __name__ == '__main__':
    main(Scene, F0, F1, TAG)
