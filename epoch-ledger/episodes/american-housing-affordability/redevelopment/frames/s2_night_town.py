"""Styleframe S2, "The cheap loans are still out there" (lock-in, 471 to 527 s).

One hundred paper houses on a hill at night; each house is one percent of outstanding mortgages. The light in a window
is the year the loan was written: the white glare of the 2020 to 2021 window still burns in 49 of them (loans under 4%,
mid-2026), the teal of the present has moved into 22 (loans at 6% or more), and the rest are dark. What the rate gap
keeps off the market is inferred, so it appears only as a for-sale sign's shadow with no sign to cast it.

Figures: FHFA National Mortgage Database, claims 19 and 20 (64.2% and 49.1% under 4%; 7.8% and 22.5% at 6% or more).
"""
import math
import os
import sys

import numpy as np
import skia

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import rd                                   # noqa: E402
from dio import Dio, poly, Rng, lin, tree_on, Tree  # noqa: E402,F401

WHITE = (1.00, 0.93, 0.78)                  # the 2020 to 2021 window, still lit
TEAL = rd.LAMP_2025_LIN


def build(out):
    d = Dio(rd.W, rd.H)
    k = d.k
    W, H = d.W, d.H
    rng = Rng(2026)

    # ---- sky: the white window has set behind the ridge ---------------------------------------------------------
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    xx = np.linspace(0, 1, W, dtype=np.float32)[None, :]
    sky = np.zeros((H, W, 3), np.float32)
    top = np.asarray((0.0035, 0.008, 0.020), np.float32)
    low = np.asarray((0.012, 0.040, 0.060), np.float32)
    g = np.clip(yy / 0.26, 0, 1) ** 1.4
    sky[:] = top[None, None, :] * (1 - g[..., None]) + low[None, None, :] * g[..., None]
    r2 = ((xx - 0.50) / 0.34) ** 2 + ((yy - 0.215) / 0.17) ** 2
    sky += np.exp(-r2 * 2.2)[..., None] * np.asarray(rd.LAMP_2020_LIN, np.float32) * 0.26
    d.L += sky

    def stars(c):
        p = skia.Paint(AntiAlias=True)
        for _ in range(240):
            x, y = rng.u(0, W), rng.u(0, 300 * k)
            a = rng.u(0.25, 0.95) * (1 - y / (330 * k))
            p.setColor4f(skia.Color4f(0.85, 0.95, 1.0, max(0.0, a)))
            c.drawCircle(x, y, rng.u(0.7, 1.9) * k, p)
    d.glow(stars, blur=0.6 * k, gain=0.55)

    # ---- the ridge and its trees ----------------------------------------------------------------------------------
    def ridge(c):
        pts = [(0, H)]
        for i in range(0, 65):
            x = W * i / 64
            y = (292 + 22 * math.sin(i * 0.21 + 1.0) + 10 * math.sin(i * 0.63) - 34 * math.exp(-((i - 32) / 16.0) ** 2)) * k
            pts.append((x, y))
        pts.append((W, H))
        c.drawPath(poly(pts), d.paper((38, 66, 70), tile_px=520))
        p = d.paper((20, 36, 40), tile_px=300, seed=4)
        for i in range(46):
            x = rng.u(0, W)
            if x < 0.27 * W or x > 0.73 * W or rng.u() < 0.45:
                continue
            y = (300 + rng.u(-8, 26)) * k
            r = rng.u(24, 50) * k
            c.drawCircle(x, y, r, p)
            c.drawCircle(x + r * 0.7, y + r * 0.2, r * 0.7, p)
            c.drawCircle(x - r * 0.6, y + r * 0.25, r * 0.62, p)
    d.sheet(ridge, light=0.105)

    # ---- the hundred houses ---------------------------------------------------------------------------------------
    kinds = ['w'] * 49 + ['t'] * 22 + ['d'] * 29
    order = np.random.default_rng(11).permutation(100)
    kinds = [kinds[i] for i in order]
    ROWS, COLS = 10, 10
    y = 398.0
    rows = []
    for r in range(ROWS):
        s = 0.74 + 0.26 * (r / (ROWS - 1)) ** 0.9
        if r:
            y += 89.0 * s
        rows.append((s, y))
    counts = {'w': 0, 't': 0, 'd': 0}

    def base(r, cx):
        s, yb = rows[r]
        u = (cx - W / 2) / (W / 2)
        return yb * k + (16 * u * u * s + 5 * math.sin(cx * 0.004 + r * 1.7)) * k

    def house_paths(x, yb, s, variant, flip):
        w = (124 + 14 * ((variant * 37) % 3 - 1)) * s * k
        wall = 55 * s * k
        rise = 37 * s * k
        xl, xr = x - w / 2, x + w / 2
        body = poly([(xl, yb), (xr, yb), (xr, yb - wall), (xl, yb - wall)])
        if variant % 3 == 0:        # gable to the street
            roof = poly([(xl - 7 * s * k, yb - wall + 2), (x, yb - wall - rise), (xr + 7 * s * k, yb - wall + 2)])
        elif variant % 3 == 1:      # side gable: a long roof slab
            roof = poly([(xl - 8 * s * k, yb - wall + 2), (xl + 16 * s * k, yb - wall - rise * 0.78), (xr - 16 * s * k, yb - wall - rise * 0.78), (xr + 8 * s * k, yb - wall + 2)])
        else:                       # hip with a small dormer
            roof = poly([(xl - 8 * s * k, yb - wall + 2), (xl + 26 * s * k, yb - wall - rise * 0.70), (xr - 26 * s * k, yb - wall - rise * 0.70), (xr + 8 * s * k, yb - wall + 2)])
        side = -1 if flip else 1
        wx = x + side * 0.20 * w
        ww, wh = 38 * s * k, 34 * s * k
        win = skia.Rect.MakeXYWH(wx - ww / 2, yb - wall * 0.80, ww, wh)
        dx = x - side * 0.24 * w
        door = skia.Rect.MakeXYWH(dx - 9 * s * k, yb - 37 * s * k, 18 * s * k, 37 * s * k)
        chim = skia.Rect.MakeXYWH(x - side * 0.26 * w, yb - wall - rise * 0.86, 11 * s * k, 26 * s * k)
        return body, roof, win, door, chim

    idx = 0
    for r in range(ROWS):
        s, yb0 = rows[r]
        pitch = 228 * s * k
        off = (0.25 if r % 2 else -0.25) * pitch
        xs = [W / 2 + (c - 4.5) * pitch + off + rng.u(-10, 10) * s * k for c in range(COLS)]
        hs = []
        for c in range(COLS):
            kind = kinds[idx]
            idx += 1
            counts[kind] += 1
            hs.append((xs[c], base(r, xs[c]), kind, int(rng.u(0, 9)), rng.u() < 0.5))

        # the terrace this row stands on
        def terrace(c, r=r, s=s):
            pts = [(0, H)]
            for i in range(0, 81):
                x = W * i / 80
                pts.append((x, base(r, x) - 6 * s * k))
            pts.append((W, H))
            tp = poly(pts)
            c.drawPath(tp, d.paper((40, 72, 66), tile_px=460, seed=2 + r % 3))
            d.edge(c, tp, rgb255=(120, 190, 190), width=1.2, a=0.30)
        ter_light = 0.085 + 0.045 * (r / 9)
        d.sheet(terrace, shadow=(0, -5 * k, 9 * k, 0.35), light=ter_light)

        # light the windows throw on the lawn
        def pools(c, hs=hs, s=s):
            p = skia.Paint(AntiAlias=True)
            for (x, yb, kind, v, flip) in hs:
                if kind == 'd':
                    continue
                col = WHITE if kind == 'w' else TEAL
                p.setColor4f(skia.Color4f(col[0], col[1], col[2], 1.0))
                side = -1 if flip else 1
                c.drawOval(skia.Rect.MakeXYWH(x + side * 22 * s * k - 46 * s * k, yb + 3 * s * k, 92 * s * k, 26 * s * k), p)
        d.glow(pools, blur=13 * s * k, gain=0.060)

        gaps = [(0.5 * (xs[c] + xs[c + 1]), rng.u(0.75, 1.25), rng.u(-1, 1)) for c in range(COLS - 1) if rng.u() < 0.42]
        gaps += [(xs[0] - 0.62 * pitch, rng.u(0.9, 1.3), 0.0), (xs[-1] + 0.62 * pitch, rng.u(0.9, 1.3), 0.0)]

        def houses(c, hs=hs, s=s, gaps=gaps, r=r):
            tp = d.paper((22, 44, 42), tile_px=260, seed=4)
            for (gx_, gs, gj) in gaps:
                yb = base(r, gx_) - 4 * s * k
                rr = 24 * s * gs * k
                tr = skia.Path()
                h0 = int(abs(gx_) * 7 + r * 13) % 97
                for q in range(6):
                    ang = q * 1.05 + h0
                    rad = rr * (0.55 + 0.35 * ((h0 * (q + 3)) % 7) / 6.0)
                    tr.addCircle(gx_ + math.cos(ang) * rr * 0.62, yb - 34 * s * gs * k + math.sin(ang) * rr * 0.36, rad)
                c.drawPath(tr, tp)
                d.edge(c, tr, rgb255=(110, 200, 200), width=0.9, a=0.14)
            for (x, yb, kind, v, flip) in hs:
                body, roof, win, door, chim = house_paths(x, yb, s, v, flip)
                wallc = [(150, 160, 168), (168, 160, 146), (140, 152, 150), (160, 150, 156)][v % 4]
                c.drawRect(chim, d.paper((70, 56, 52), tile_px=200))
                c.drawPath(body, d.paper(wallc, tile_px=260, seed=1 + v % 3))
                # clapboards
                lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.0 * k)
                lp.setColor4f(skia.Color4f(0, 0, 0, 0.16))
                b = body.getBounds()
                yy_ = b.top() + 7 * s * k
                while yy_ < b.bottom() - 2:
                    c.drawLine(b.left(), yy_, b.right(), yy_, lp)
                    yy_ += 7 * s * k
                c.drawPath(roof, d.paper((46, 50, 62), tile_px=240, seed=5))
                d.edge(c, roof, rgb255=(150, 215, 225), width=1.3, a=0.55)
                c.drawRect(door, d.paper((60, 40, 36) if v % 2 else (40, 52, 66), tile_px=200))
                # window frame (the glass is lit afterwards)
                fr = skia.Rect.MakeLTRB(win.left() - 3 * s * k, win.top() - 3 * s * k, win.right() + 3 * s * k, win.bottom() + 3 * s * k)
                c.drawRect(fr, d.paper((226, 222, 210), tile_px=200))
                dark = skia.Paint(AntiAlias=True)
                dark.setColor4f(skia.Color4f(0.035, 0.055, 0.075, 1.0))
                c.drawRect(win, dark)
        d.sheet(houses, shadow=(0, 7 * s * k, 6 * s * k, 0.55), light=0.135 + 0.085 * (r / 9))

        def panes(c, hs=hs, s=s, want='w'):
            p = skia.Paint(AntiAlias=True)
            for (x, yb, kind, v, flip) in hs:
                if kind != want:
                    continue
                body, roof, win, door, chim = house_paths(x, yb, s, v, flip)
                col = WHITE if kind == 'w' else TEAL
                p.setColor4f(skia.Color4f(col[0], col[1], col[2], 1.0))
                gx = 2.2 * s * k
                hw, hh = (win.width() - gx) / 2, (win.height() - gx) / 2
                for i in range(2):
                    for j in range(2):
                        c.drawRect(skia.Rect.MakeXYWH(win.left() + i * (hw + gx), win.top() + j * (hh + gx), hw, hh), p)
        d.glow(lambda c: panes(c, want='w'), blur=0.5 * k, gain=1.55)
        d.glow(lambda c: panes(c, want='w'), blur=9 * s * k, gain=0.34)
        d.glow(lambda c: panes(c, want='t'), blur=0.5 * k, gain=1.30)
        d.glow(lambda c: panes(c, want='t'), blur=9 * s * k, gain=0.34)

        # night air between the terraces
        d.veil((0.012, 0.040, 0.050), 0.42 * (1 - r / 9) ** 1.5, y0=(yb0 - 150) * k, y1=(yb0 + 10) * k)

    assert counts == {'w': 49, 't': 22, 'd': 29}, counts

    # ---- the two billboards on the ridge: the key to the lights ---------------------------------------------------
    def board(x0, top, lamp, big, l1, l2):
        bw, bh = 560 * k, 236 * k

        def legs(c):
            p = d.paper((30, 34, 38), tile_px=200)
            for fx in (0.14, 0.86):
                c.drawRect(skia.Rect.MakeXYWH(x0 + bw * fx - 6 * k, top + bh, 12 * k, 84 * k), p)
            lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3 * k)
            lp.setColor4f(skia.Color4f(0.10, 0.12, 0.13, 1))
            c.drawLine(x0 + bw * 0.14, top + bh + 8 * k, x0 + bw * 0.86, top + bh + 70 * k, lp)
            c.drawLine(x0 + bw * 0.86, top + bh + 8 * k, x0 + bw * 0.14, top + bh + 70 * k, lp)
        d.sheet(legs, light=0.12)

        face = skia.Path()
        face.addRoundRect(skia.Rect.MakeXYWH(x0, top, bw, bh), 6 * k, 6 * k)

        def panel(c):
            c.drawPath(face, d.paper((20, 28, 34), tile_px=320))
            d.edge(c, face, rgb255=(170, 200, 205), width=1.8, a=0.6)
        d.sheet(panel, shadow=(0, 8 * k, 12 * k, 0.5), light=0.36)

        def lit(c, soft=False):
            p = d.flat(lamp)
            sw, gx = 74 * k, 6 * k
            wx, wy = x0 + 36 * k, top + 40 * k
            for i in range(2):
                for j in range(2):
                    c.drawRect(skia.Rect.MakeXYWH(wx + i * (sw / 2 + gx / 2), wy + j * (sw / 2 + gx / 2), sw / 2 - gx / 2, sw / 2 - gx / 2), p)
            t, tw = d.text(big, x0 + 142 * k, top + 124 * k, 98 * k, font='Fraunces-600.ttf', wght=None, align='l')
            c.drawPath(t, p)
            if not soft:
                t2, _ = d.text('OF 100', x0 + 142 * k + tw + 20 * k, top + 124 * k, 33 * k, font='Inter-SemiBold.otf', wght=None, align='l', track=0.10)
                c.drawPath(t2, p)
                t3, _ = d.text(l1, x0 + 36 * k, top + 180 * k, 33 * k, font='Inter-SemiBold.otf', wght=None, align='l', track=0.10)
                c.drawPath(t3, p)
        d.glow(lit, blur=0.4 * k, gain=1.20)
        d.glow(lambda c: lit(c, soft=True), blur=16 * k, gain=0.26)

        def small(c):
            t4, _ = d.text(l2, x0 + 36 * k, top + 215 * k, 18.5 * k, font='Inter-Medium.otf', wght=None, align='l', track=0.08)
            c.drawPath(t4, d.flat((0.60, 0.64, 0.64)))
        d.glow(small, blur=0.3 * k, gain=0.60)

    board(56 * k, 34 * k, WHITE, '49', 'RATE UNDER 4%', 'MID-2026   ·   64 AT THE END OF 2021')
    board(W - 616 * k, 34 * k, TEAL, '22', 'RATE 6% OR MORE', 'MID-2026   ·   8 AT THE END OF 2021')

    # ---- the street at the foot of the hill -----------------------------------------------------------------------
    y_st = 1124 * k

    def street(c):
        c.drawRect(skia.Rect.MakeLTRB(0, y_st, W, H), d.paper((92, 96, 100), tile_px=360, seed=7))
        c.drawRect(skia.Rect.MakeLTRB(0, y_st, W, y_st + 30 * k), d.paper((150, 152, 148), tile_px=300, seed=3))
        lp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.4 * k)
        lp.setColor4f(skia.Color4f(0, 0, 0, 0.35))
        x = -40.0
        while x < W:
            c.drawLine(x, y_st, x + 14 * k, y_st + 30 * k, lp)
            x += 118 * k
        c.drawLine(0, y_st + 30 * k, W, y_st + 30 * k, lp)
    # the street lamp's pool of light
    lx, ly = 1760 * k, y_st + 96 * k
    px_ = 1500 * k
    gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
    pool = np.exp(-(((gx - px_) / (640 * k)) ** 2 + ((gy - ly) / (120 * k)) ** 2) * 1.5)
    d.sheet(street, shadow=(0, -6 * k, 10 * k, 0.4), light=0.075 + 1.9 * pool[..., None] * np.asarray((1.0, 0.86, 0.62), np.float32)[None, None, :])

    # the shadow of a for-sale sign, and no sign: what lock-in keeps off the market is inferred, not counted
    def sign_shadow(c):
        p = skia.Paint(AntiAlias=True)
        p.setColor4f(skia.Color4f(0, 0, 0, 1))
        m = skia.Matrix()
        # lay an upright sign down on the street, thrown to the left of the lamp
        src = skia.Point(0, 0), skia.Point(300, 0), skia.Point(300, 300), skia.Point(0, 300)
        ox, oy = 1650 * k, y_st + 34 * k
        dst = (skia.Point(ox - 430 * k, oy + 66 * k), skia.Point(ox - 318 * k, oy + 126 * k), skia.Point(ox + 44 * k, oy + 26 * k), skia.Point(ox - 26 * k, oy))
        m.setPolyToPoly(list(src), list(dst))
        c.save()
        c.concat(m)
        # the sign, drawn upright in a 300 box: post, arm, hanging board
        c.drawRect(skia.Rect.MakeXYWH(36, 10, 22, 290), p)
        c.drawRect(skia.Rect.MakeXYWH(36, 30, 232, 16), p)
        c.drawRect(skia.Rect.MakeXYWH(84, 62, 176, 122), p)
        c.drawRect(skia.Rect.MakeXYWH(104, 44, 7, 20), p)
        c.drawRect(skia.Rect.MakeXYWH(234, 44, 7, 20), p)
        c.restore()
    sh = d._raster(sign_shadow, 3.5 * k)[..., 3:4].astype(np.float32) / 255.0
    d.L *= 1.0 - 0.86 * sh

    # road-paint lettering by the shadow
    def paint(c):
        m = skia.Matrix()
        m.setAll(1.0, -0.55, 0, 0, 0.42, 0, 0, 0, 1)
        t, tw = d.text('INFERRED, NOT MEASURED', 0, 0, 58 * k, wght=700, align='l', track=0.10)
        c.save()
        c.translate(960 * k, y_st + 188 * k)
        c.concat(m)
        c.drawPath(t, d.paper((214, 208, 190), tile_px=160, seed=9, rough=0.5))
        c.restore()
    d.sheet(paint, light=0.16 + 1.9 * pool)

    # the lamp itself
    def lamp_post(c):
        p = d.paper((26, 30, 34), tile_px=200)
        c.drawRect(skia.Rect.MakeXYWH(lx + 138 * k, y_st - 250 * k, 9 * k, 290 * k), p)
        c.drawRect(skia.Rect.MakeXYWH(lx + 60 * k, y_st - 252 * k, 86 * k, 7 * k), p)
        c.drawRect(skia.Rect.MakeXYWH(lx + 44 * k, y_st - 250 * k, 40 * k, 12 * k), p)
    d.sheet(lamp_post, light=0.16)

    def lamp_head(c):
        c.drawRect(skia.Rect.MakeXYWH(lx + 48 * k, y_st - 239 * k, 32 * k, 5 * k), d.flat((1.0, 0.90, 0.70)))
    d.glow(lamp_head, blur=1.2 * k, gain=2.6)
    d.glow(lamp_head, blur=30 * k, gain=1.4)

    img = d.develop(bloom=0.62, thresh=0.80, grain=0.013, exposure=1.50)
    from PIL import Image
    im = Image.fromarray(img)
    im = rd.footer(im, 'MODEL', 'Each house is one percent of outstanding U.S. mortgages, rounded  ·  FHFA National Mortgage Database')
    im.save(out)
    im.resize((1600, 900), Image.LANCZOS).save(out.replace('.png', '_preview.jpg'), quality=90)
    print('wrote', out)


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(rd.OUT, 'S2_night_town_2560x1440.png'))
