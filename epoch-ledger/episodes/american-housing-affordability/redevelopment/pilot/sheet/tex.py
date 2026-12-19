"""Printed paper for pilot B, "The sheet of one hundred", drawn in code.

    LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib python3 tex.py

For each year it writes one sheet (100 coupons, 10 rows of 10, perforated like a sheet of stamps): ink in the colour
channels, perforation holes in alpha. Every piece that tears off is a part of the same image, so nothing can shift
when a row leaves. It also writes the two figure cards (face and back), the lamp's unevenness and the paper's fibres.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RD = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, RD)
import layout as Y

SCRATCH = '/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/pl/sheet'
FONTS = os.path.join(RD, 'fonts')
CARD_PM = 12


def main():
    import numpy as np
    import skia
    from PIL import Image
    import lightbox

    os.makedirs(SCRATCH, exist_ok=True)

    def face(name):
        return skia.Typeface.MakeFromFile(os.path.join(FONTS, name))

    FR, IS, IM = face('Fraunces-600.ttf'), face('Inter-SemiBold.otf'), face('Inter-Medium.otf')

    def text(c, s, x, y, cap, tf, colr, align='l', track=0.0, alpha=1.0, measure=False):
        f = skia.Font(tf, 100.0)
        f.setSubpixel(True)
        f.setLinearMetrics(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setSize(cap / (f.getMetrics().fCapHeight / 100.0))
        glyphs = f.textToGlyphs(s)
        widths = f.getWidths(glyphs)
        total = sum(widths) + track * cap * (len(glyphs) - 1)
        if measure:
            return total
        ox = x - (total if align == 'r' else total / 2 if align == 'c' else 0)
        out = skia.Path()
        for g, w in zip(glyphs, widths):
            gp = f.getPath(g)
            if gp is not None:
                out.addPath(gp, skia.Matrix.Translate(ox, y))
            ox += w + track * cap
        c.drawPath(out, skia.Paint(AntiAlias=True, Color=skia.Color(*colr, int(255 * alpha))))
        return total

    def stroke(colr, w, a=1.0):
        return skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(*colr, int(255 * a)))

    def fill(colr, a=1.0):
        return skia.Paint(AntiAlias=True, Color=skia.Color(*colr, int(255 * a)))

    def house(c, hx, hy, k, paint):
        h = skia.Path()
        h.moveTo(hx, hy); h.lineTo(hx, hy - 6.4 * k); h.lineTo(hx + 5.6 * k, hy - 11.0 * k); h.lineTo(hx + 11.2 * k, hy - 6.4 * k); h.lineTo(hx + 11.2 * k, hy); h.close()
        h.moveTo(hx + 4.2 * k, hy); h.lineTo(hx + 4.2 * k, hy - 4.4 * k); h.lineTo(hx + 7.0 * k, hy - 4.4 * k); h.lineTo(hx + 7.0 * k, hy)
        c.drawPath(h, paint)

    def art(c, year, ink):
        """The whole printed sheet, in millimetres with the origin at its top left corner."""
        WM, HMM, MS, X0, Y0, CW, CH = Y.WM, Y.HMM, Y.MS, Y.X0, Y.Y0, Y.CW, Y.CH
        c.drawRect(skia.Rect.MakeLTRB(-1, -1, WM + 1, HMM + 1), fill(Y.LEDGER))
        # header: the year, what the sheet is, a double rule
        wy = text(c, year, X0 + 0.6, MS + 20.6, 15.0, FR, ink)
        house(c, X0 + wy + 9.0, MS + 20.6, 1.18, stroke(ink, 0.55))
        text(c, 'MEDIAN HOUSEHOLD INCOME', WM - MS - 0.8, MS + 9.4, 3.3, IS, ink, 'r', 0.15)
        text(c, 'ONE YEAR, IN 100 PARTS', WM - MS - 0.8, MS + 16.6, 3.3, IS, ink, 'r', 0.15)
        c.drawLine(X0 + 0.5, Y0 - 3.5, WM - MS - 0.5, Y0 - 3.5, stroke(ink, 0.50))
        c.drawLine(X0 + 0.5, Y0 - 2.5, WM - MS - 0.5, Y0 - 2.5, stroke(ink, 0.16))
        # coupons: a frame that reads from across the room, engine turning that reads up close, "1%" in the middle
        for j in range(10):
            for i in range(10):
                x, y = X0 + i * CW, Y0 + j * CH
                cy = y + CH / 2
                frame = skia.Rect.MakeLTRB(x + 1.55, y + 1.55, x + CW - 1.55, y + CH - 1.55)
                c.drawRect(frame, fill(ink, 0.13))
                c.drawRect(frame, stroke(ink, 0.42))
                inner = skia.Rect.MakeLTRB(x + 2.25, y + 2.25, x + CW - 2.25, y + CH - 2.25)
                c.drawRect(inner, stroke(ink, 0.13))
                c.save()
                c.clipRect(inner, True)
                for k in range(-4, 5):                      # engine-turned lines, two families crossing
                    for sgn in (1, -1):
                        p = skia.Path()
                        for n in range(0, 61):
                            xx = x + 2.25 + (CW - 4.5) * n / 60
                            yy = cy + k * 1.22 + sgn * 0.95 * math.sin(2 * math.pi * (xx - x) / 4.9 + k * 0.8)
                            p.moveTo(xx, yy) if n == 0 else p.lineTo(xx, yy)
                        c.drawPath(p, stroke(ink, 0.085, 0.70))
                c.restore()
                cart = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x + CW / 2 - 5.9, cy - 3.75, x + CW / 2 + 5.9, cy + 3.75), 1.5, 1.5)
                c.drawRRect(cart, fill(Y.LEDGER))
                c.drawRRect(cart, stroke(ink, 0.22))
                text(c, '1%', x + CW / 2, cy + 0.85, 3.55, FR, ink, 'c')
                text(c, 'ONE PART', x + CW / 2, cy + 2.85, 0.86, IS, ink, 'c', 0.22)

    def holes(c):
        """Perforations: across the full width between rows (and above the first row, below the last), and down
        between columns from the top of the coupons to the foot of the sheet."""
        p = skia.Paint(AntiAlias=True, Color=skia.ColorBLACK)
        for j in range(11):
            y = Y.Y0 + j * Y.CH
            k = -2
            while Y.X0 + k * Y.PITCH_X < Y.WM + 1:
                c.drawCircle(Y.X0 + k * Y.PITCH_X, y, Y.HOLE, p)
                k += 1
        for i in range(11):
            x = Y.X0 + i * Y.CW
            k = 0
            while Y.Y0 + k * Y.PITCH_Y < Y.HMM + 1:
                c.drawCircle(x, Y.Y0 + k * Y.PITCH_Y, Y.HOLE, p)
                k += 1

    for year in ('1981', '2025'):
        ink = Y.INK[year]
        w, h = int(round(Y.WM * Y.PM)), int(round(Y.HMM * Y.PM))
        info = skia.ImageInfo.MakeN32Premul(w, h)
        s1, s2 = skia.Surface.MakeRaster(info), skia.Surface.MakeRaster(info)
        s1.getCanvas().scale(Y.PM, Y.PM)
        s2.getCanvas().scale(Y.PM, Y.PM)
        art(s1.getCanvas(), year, ink)
        c = s2.getCanvas()
        c.clear(skia.ColorWHITE)
        holes(c)
        rgb = s1.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
        al = s2.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0]
        Image.fromarray(np.dstack([rgb, al])).save(os.path.join(SCRATCH, 'sheet_%s.png' % year), compress_level=6)
        print('sheet', year, w, h)

        # the figure card: face and back
        cw, ch = Y.CARD_W, Y.CARD_H
        for side in ('face', 'back'):
            s = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(int(round(cw * CARD_PM)), int(round(ch * CARD_PM))))
            c = s.getCanvas()
            c.scale(CARD_PM, CARD_PM)
            c.clear(skia.Color(*Y.CARD))
            c.drawRect(skia.Rect.MakeLTRB(3.6, 3.6, cw - 3.6, ch - 3.6), stroke(ink, 1.05))
            c.drawRect(skia.Rect.MakeLTRB(5.6, 5.6, cw - 5.6, ch - 5.6), stroke(ink, 0.26))
            if side == 'face':
                # "about" stands over the figure, large enough to be read with it; the figure is 50 mm tall
                fig = '%d%%' % Y.TORN[year]
                cap_f, cap_a = 50.0, 19.0
                wf = text(c, fig, 0, 0, cap_f, FR, ink, measure=True)
                x = (cw - wf) / 2
                text(c, 'about', x + 1.0, 31.5, cap_a, FR, ink)
                text(c, fig, x, 90.0, cap_f, FR, ink)
                c.drawLine(13.0, 98.6, cw - 13.0, 98.6, stroke(ink, 0.34))
                text(c, 'PRINCIPAL AND INTEREST  \u00b7  %s' % year, cw / 2, 110.6, 5.2, IS, ink, 'c', 0.13)
                print('card', year, 'figure %.1f of %.1f mm' % (wf, cw))
            else:
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(7.4, 7.4, cw - 7.4, ch - 7.4), True)
                for k in range(-50, 70):                    # a quiet ruled back, the year's ink
                    c.drawLine(k * 3.6, ch, k * 3.6 + ch, 0, stroke(ink, 0.18, 0.55))
                c.restore()
                r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(cw / 2 - 22, ch / 2 - 20, cw / 2 + 22, ch / 2 + 20), 4, 4)
                c.drawRRect(r, fill(Y.CARD))
                c.drawRRect(r, stroke(ink, 0.6))
                house(c, cw / 2 - 12.3, ch / 2 + 11.5, 2.2, stroke(ink, 1.0))
            Image.fromarray(s.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]).save(os.path.join(SCRATCH, 'card_%s_%s.png' % (side, year)))

    # the paper's fibres (the lightbox renderer's own sheet)
    fib = lightbox.make_paper(seed=3).toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0]
    Image.fromarray(fib).save(os.path.join(SCRATCH, 'fibre.png'))
    # the lamp behind one window: tubes run across, brightest in the middle, falling off into the corners, and a
    # soft edge where the mask under the glass begins
    hh, ww = 640, 528
    yy, xx = np.mgrid[0:hh, 0:ww].astype(np.float32)
    u, v = xx / (ww - 1), yy / (hh - 1)
    g = 0.40 + 0.60 * np.exp(-0.5 * (((u - 0.5) / 0.40) ** 2 + ((v - 0.5) / 0.44) ** 2))
    g *= 1.0 + 0.05 * np.cos(2 * np.pi * v * 6.0)
    edge_mm = 1.6
    eu, ev = edge_mm / (Y.WIN_W['1981'] * 1000), edge_mm / (Y.WIN_H * 1000)
    m = np.clip(np.minimum(np.minimum(u, 1 - u) / eu, np.minimum(v, 1 - v) / ev), 0, 1)
    g = g * m * m * (3 - 2 * m)
    Image.fromarray(np.clip(g * 255, 0, 255).astype(np.uint8)).save(os.path.join(SCRATCH, 'lamp.png'))
    print('done')


if __name__ == '__main__':
    main()
