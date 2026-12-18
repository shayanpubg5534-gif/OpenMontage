"""Printed paper for styleframe T1, "The sheet of one hundred", drawn in code.

    LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib python3 t1_tex.py

A sheet is 100 coupons, 10 rows of 10, perforated like a sheet of stamps, with a header in the top margin. For each
year it writes the sheet with the payment's coupons torn away, the torn-off rows as separate strips, and the band
that lies across them. Ink is in the colour channels; perforation holes and everything torn away are in alpha.
All sizes are millimetres; the scene (t1_scene.py) imports the constants below and never imports skia.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
SCRATCH = '/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/fork_a'
FONTS = os.path.join(os.path.dirname(HERE), 'fonts')

PM = 16                    # pixels per millimetre
CW, CH = 22.0, 15.0        # one coupon
MS, HH = 6.0, 26.0         # margin all round, header above the coupons
WM, HMM = 2 * MS + 10 * CW, MS + HH + 10 * CH + MS
X0, Y0 = MS, MS + HH
PAD = 1.0                  # clear border round every piece, so a torn edge is never clipped by the image
HOLE, PITCH_X, PITCH_Y = 0.52, 2.0, 1.875
BAND = (190.0, 36.0)
LEDGER, CARD = (242, 232, 208), (247, 243, 234)
SHEETS = {'1981': dict(ink=(190, 92, 18), torn=41), '2025': dict(ink=(10, 118, 120), torn=28)}


def layout(torn):
    """Which pieces a sheet falls into when `torn` coupons are taken from the bottom up.

    Returns (kept_polygon_spec, pieces). A piece is (name, x_a, y_a, x_b, y_b, torn_sides)."""
    full, rem = divmod(torn, 10)
    rk = 9 - full                                  # the row that is partly taken
    pieces = []
    for r in range(9, 9 - full, -1):
        pieces.append(('row%d' % r, 0.0, Y0 + r * CH, WM, (HMM if r == 9 else Y0 + (r + 1) * CH), 'tb' if r < 9 else 't'))
    if rem:
        pieces.append(('part', X0 + (10 - rem) * CW, Y0 + rk * CH, WM, Y0 + (rk + 1) * CH, 'tlb'))
    return (rk, rem), pieces


def main():
    import numpy as np
    import skia
    from PIL import Image
    import lightbox

    os.makedirs(SCRATCH, exist_ok=True)
    rng = np.random.default_rng(41)

    def face(name):
        return skia.Typeface.MakeFromFile(os.path.join(FONTS, name))

    FR, IS, IM = face('Fraunces-600.ttf'), face('Inter-SemiBold.otf'), face('Inter-Medium.otf')

    def text(c, s, x, y, cap, tf, colr, align='l', track=0.0, alpha=1.0):
        f = skia.Font(tf, 100.0)
        f.setSubpixel(True)
        f.setLinearMetrics(True)
        f.setHinting(skia.FontHinting.kNone)
        size = cap / (f.getMetrics().fCapHeight / 100.0)
        f.setSize(size)
        glyphs = f.textToGlyphs(s)
        widths = f.getWidths(glyphs)
        total = sum(widths) + track * cap * (len(glyphs) - 1)
        ox = x - (total if align == 'r' else total / 2 if align == 'c' else 0)
        p = skia.Paint(AntiAlias=True, Color=skia.Color(*colr, int(255 * alpha)))
        out = skia.Path()
        for g, w in zip(glyphs, widths):
            gp = f.getPath(g)
            if gp is not None:
                out.addPath(gp, skia.Matrix.Translate(ox, y))
            ox += w + track * cap
        c.drawPath(out, p)
        return total

    def stroke(colr, w, a=1.0):
        return skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(*colr, int(255 * a)))

    def art(c, year, ink):
        """The whole printed sheet, in millimetres with the origin at its top left corner."""
        c.drawRect(skia.Rect.MakeLTRB(-PAD, -PAD, WM + PAD, HMM + PAD), skia.Paint(Color=skia.Color(*LEDGER)))
        # header
        text(c, year, X0 + 0.5, MS + 19.2, 12.5, FR, ink)
        text(c, 'MEDIAN HOUSEHOLD INCOME', WM - MS - 0.8, MS + 9.6, 2.75, IS, ink, 'r', 0.16)
        text(c, 'IN 100 PARTS', WM - MS - 0.8, MS + 15.6, 2.75, IS, ink, 'r', 0.16)
        c.drawLine(X0 + 0.5, Y0 - 3.3, WM - MS - 0.5, Y0 - 3.3, stroke(ink, 0.34))
        c.drawLine(X0 + 0.5, Y0 - 2.5, WM - MS - 0.5, Y0 - 2.5, stroke(ink, 0.12))
        # a small house in line, between the year and the legend
        hx, hy = X0 + 62.0, MS + 19.2
        h = skia.Path()
        h.moveTo(hx, hy); h.lineTo(hx, hy - 6.4); h.lineTo(hx + 5.6, hy - 11.0); h.lineTo(hx + 11.2, hy - 6.4); h.lineTo(hx + 11.2, hy); h.close()
        h.moveTo(hx + 4.2, hy); h.lineTo(hx + 4.2, hy - 4.4); h.lineTo(hx + 7.0, hy - 4.4); h.lineTo(hx + 7.0, hy)
        c.drawPath(h, stroke(ink, 0.42))
        # coupons
        for j in range(10):
            for i in range(10):
                x, y = X0 + i * CW, Y0 + j * CH
                c.drawRect(skia.Rect.MakeLTRB(x + 1.25, y + 1.25, x + CW - 1.25, y + CH - 1.25), stroke(ink, 0.24))
                inner = skia.Rect.MakeLTRB(x + 1.85, y + 1.85, x + CW - 1.85, y + CH - 1.85)
                c.drawRect(inner, stroke(ink, 0.10))
                c.save()
                c.clipRect(inner, True)
                cy = y + CH / 2
                for k in range(-4, 5):                      # engine-turned lines, two families crossing
                    for sgn in (1, -1):
                        p = skia.Path()
                        for n in range(0, 61):
                            xx = x + 1.85 + (CW - 3.7) * n / 60
                            yy = cy + k * 1.22 + sgn * 0.95 * math.sin(2 * math.pi * (xx - x) / 4.9 + k * 0.8)
                            p.moveTo(xx, yy) if n == 0 else p.lineTo(xx, yy)
                        c.drawPath(p, stroke(ink, 0.075, 0.62))
                c.restore()
                cart = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x + CW / 2 - 7.3, cy - 2.2, x + CW / 2 + 7.3, cy + 2.2), 2.2, 2.2)
                c.drawRRect(cart, skia.Paint(AntiAlias=True, Color=skia.Color(*LEDGER)))
                c.drawRRect(cart, stroke(ink, 0.17))
                text(c, 'ONE PART', x + CW / 2, cy + 0.74, 1.48, IS, ink, 'c', 0.20)

    def holes(c):
        p = skia.Paint(AntiAlias=True, Color=skia.ColorBLACK)
        nxp = int(round(WM / PITCH_X))
        for i in range(11):                                  # lines between columns, right through the margins
            x = X0 + i * CW
            n = int(HMM / PITCH_Y) + 2
            for k in range(-2, n):
                c.drawCircle(x, Y0 + k * PITCH_Y, HOLE, p)
        for j in range(11):
            y = Y0 + j * CH
            for k in range(-4, nxp + 2):
                c.drawCircle(X0 + k * PITCH_X, y, HOLE, p)

    def ragged(pts, a, b, torn):
        """Append the edge a -> b: straight if cut, wandering if torn (the bridges between holes pull unevenly)."""
        if not torn:
            pts.append(b)
            return
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        n = max(2, int(L / 0.30))
        ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        drift = 0.0
        for k in range(1, n):
            drift = 0.72 * drift + rng.normal(0, 0.085)
            d = max(-0.30, min(0.30, drift + rng.normal(0, 0.05)))
            pts.append((a[0] + ux * L * k / n - uy * d, a[1] + uy * L * k / n + ux * d))
        pts.append(b)

    def write(name, year, ink, x_a, y_a, x_b, y_b, poly):
        w, h = int(round((x_b - x_a + 2 * PAD) * PM)), int(round((y_b - y_a + 2 * PAD) * PM))
        info = skia.ImageInfo.MakeN32Premul(w, h)
        s1, s2 = skia.Surface.MakeRaster(info), skia.Surface.MakeRaster(info)
        for s in (s1, s2):
            c = s.getCanvas()
            c.scale(PM, PM)
            c.translate(PAD - x_a, PAD - y_a)
        art(s1.getCanvas(), year, ink)
        c = s2.getCanvas()
        c.clear(skia.ColorBLACK)
        path = skia.Path()
        path.moveTo(*poly[0])
        for q in poly[1:]:
            path.lineTo(*q)
        path.close()
        c.drawPath(path, skia.Paint(AntiAlias=True, Color=skia.ColorWHITE))
        holes(c)
        rgb = s1.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
        al = s2.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0]
        Image.fromarray(np.dstack([rgb, al])).save(os.path.join(SCRATCH, name + '.png'))
        print(name, w, h)

    for year, d in SHEETS.items():
        ink = d['ink']
        (rk, rem), pieces = layout(d['torn'])
        ya, yb, xc = Y0 + rk * CH, Y0 + (rk + 1) * CH, X0 + (10 - rem) * CW
        pts = [(0.0, 0.0), (WM, 0.0)]
        if rem:
            pts.append((WM, ya))
            ragged(pts, (WM, ya), (xc, ya), True)
            ragged(pts, (xc, ya), (xc, yb), True)
            ragged(pts, (xc, yb), (0.0, yb), True)
        else:
            pts.append((WM, yb))
            ragged(pts, (WM, yb), (0.0, yb), True)
        write('t1_sheet_%s' % year, year, ink, 0.0, 0.0, WM, HMM, pts)
        for name, x_a, y_a, x_b, y_b, sides in pieces:
            pts = [(x_a, y_a)]
            ragged(pts, (x_a, y_a), (x_b, y_a), 't' in sides)
            ragged(pts, (x_b, y_a), (x_b, y_b), False)
            ragged(pts, (x_b, y_b), (x_a, y_b), 'b' in sides)
            ragged(pts, (x_a, y_b), (x_a, y_a), 'l' in sides)
            write('t1_%s_%s' % (name, year), year, ink, x_a, y_a, x_b, y_b, pts[:-1])
        # the band that lies across the torn-off coupons
        bw, bh = BAND
        s = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(int(bw * PM), int(bh * PM)))
        c = s.getCanvas()
        c.scale(PM, PM)
        c.clear(skia.Color(*CARD))
        for y in (2.6, bh - 2.6):
            c.drawLine(0, y, bw, y, stroke(ink, 1.1))
        for y in (4.3, bh - 4.3):
            c.drawLine(0, y, bw, y, stroke(ink, 0.18))
        wy = text(c, year, 8.0, 28.3, 12.5, FR, ink)
        rx = 8.0 + wy + 5.5
        c.drawLine(rx, 8.4, rx, 28.3, stroke(ink, 0.30))
        wfig = text(c, '%d%%' % d['torn'], rx + 5.5, 28.3, 20.5, FR, ink)
        tx = rx + 5.5 + wfig + 7.0
        wl = text(c, 'PRINCIPAL', tx, 20.0, 4.5, IS, ink, 'l', 0.14)
        wl = max(wl, text(c, 'AND INTEREST', tx, 28.3, 4.5, IS, ink, 'l', 0.14))
        print('band', year, 'used to %.1f of %.1f mm' % (tx + wl, bw))
        Image.fromarray(s.toarray(colorType=skia.kRGBA_8888_ColorType)).save(os.path.join(SCRATCH, 't1_band_%s.png' % year))

    # the paper's fibres (the lightbox renderer's own sheet) and the table's unevenness
    fib = lightbox.make_paper(seed=3).toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0]
    Image.fromarray(fib).save(os.path.join(SCRATCH, 'fibre.png'))
    # glow.png covers the panel of t1_scene.py (1.7 x 0.83 m centred on x 0.06, y -0.10); the tubes are brightest
    # between the two sheets and fall away toward the edges of the panel
    yy, xx = np.mgrid[0:384, 0:512].astype(np.float32)
    mx, my = 0.06 + (xx / 511 - 0.5) * 1.7, -0.10 + (0.5 - yy / 383) * 0.83
    g = 0.05 + 0.95 * np.exp(-0.5 * (((mx - 0.03) / 0.30) ** 2 + ((my - 0.03) / 0.175) ** 2)) + 0.006 * np.sin(mx * 2 * np.pi * 15)
    Image.fromarray(np.clip(g * 255, 0, 255).astype(np.uint8)).save(os.path.join(SCRATCH, 'glow.png'))
    print('done')


if __name__ == '__main__':
    main()
