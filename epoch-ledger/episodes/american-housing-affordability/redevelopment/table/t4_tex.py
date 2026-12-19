"""Printed paper for styleframe T4, "Eighteen against ten", drawn in code.

    LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib python3 t4_tex.py

Two adding-machine tapes, 57 mm wide, ruled into equal segments: one segment is the 1970 amount, once. The income
tape is 10 segments long, the price tape almost 18. Each image runs from the roll (top) to the free end (bottom), so
type reads upright for a camera that looks back along the tape toward the pin. Also written: the card flags for
the three brass pins (1970, and 2025 at each end), the roll's wrap and end faces, a blank ledger page, a blueprint corner and the table's unevenness.
All sizes are millimetres; the scene (t4_scene.py) imports the constants below and never imports skia.
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
SCRATCH = '/tmp/claude-0/-home-user-OpenMontage/92250858-2334-5f2c-a5f5-e0f89b5b6510/scratchpad/fork_a'
FONTS = os.path.join(os.path.dirname(HERE), 'fonts')

PM = 14                     # pixels per millimetre on the tapes
W = 57.0                    # tape width
SEG = 44.0                  # one segment: the 1970 amount, once
TAB = 40.0                  # the title, printed before the 1970 line
LEAD = 74.0                 # tape that stays under the roll
PRICE_LENGTH = 17.9         # "almost eighteen times": drawn just short of the eighteenth line
FLAG = (92.0, 50.0)          # the card flags on the two pins at the ends
FLAG0 = (88.0, 34.0)         # and the one on the pin where both tapes start
TAPE, CARD, LEDGER = (250, 246, 236), (247, 243, 234), (242, 232, 208)
INK = (58, 52, 92)          # adding-machine violet
TEAL, GOLD = (10, 118, 120), (122, 104, 20)
TAPES = {
    'income': dict(n=10, length=10.0, title=('MEDIAN', 'HOUSEHOLD', 'INCOME'), end=('2025', 'ABOUT', '10', 'TIMES', 'MEDIAN HOUSEHOLD INCOME')),
    'price': dict(n=18, length=PRICE_LENGTH, title=('MEDIAN', 'NEW HOME', 'PRICE'), end=('2025', 'ALMOST', '18', 'TIMES', 'MEDIAN NEW HOME PRICE')),
}
# the light panel of t4_scene.py, metres: (width, depth), centre
PANEL, PANEL_C = (1.7, 1.7), (-0.05, -0.10)


def total(name):
    return LEAD + TAB + TAPES[name]['length'] * SEG


def main():
    import numpy as np
    import skia
    from PIL import Image
    import lightbox

    os.makedirs(SCRATCH, exist_ok=True)
    rng = np.random.default_rng(18)

    def face(name):
        return skia.Typeface.MakeFromFile(os.path.join(FONTS, name))

    FR, IS = face('Fraunces-600.ttf'), face('Inter-SemiBold.otf')

    def text(c, s, x, y, cap, tf, colr, align='c', track=0.0, alpha=1.0):
        f = skia.Font(tf, 100.0)
        f.setSubpixel(True)
        f.setLinearMetrics(True)
        f.setHinting(skia.FontHinting.kNone)
        f.setSize(cap / (f.getMetrics().fCapHeight / 100.0))
        glyphs = f.textToGlyphs(s)
        widths = f.getWidths(glyphs)
        tot = sum(widths) + track * cap * (len(glyphs) - 1)
        ox = x - (tot if align == 'r' else tot / 2 if align == 'c' else 0)
        out = skia.Path()
        for g, w in zip(glyphs, widths):
            gp = f.getPath(g)
            if gp is not None:
                out.addPath(gp, skia.Matrix.Translate(ox, y))
            ox += w + track * cap
        c.drawPath(out, skia.Paint(AntiAlias=True, Color=skia.Color(*colr, int(255 * alpha))))
        return tot

    def stroke(colr, w, a=1.0):
        return skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color=skia.Color(*colr, int(255 * a)))

    def fill(colr, a=1.0):
        return skia.Paint(AntiAlias=True, Color=skia.Color(*colr, int(255 * a)))

    def surface(w_mm, h_mm, pm):
        s = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(int(round(w_mm * pm)), int(round(h_mm * pm))))
        c = s.getCanvas()
        c.scale(pm, pm)
        return s, c

    def save(s, name):
        a = s.toarray(colorType=skia.kRGBA_8888_ColorType)
        Image.fromarray(a).save(os.path.join(SCRATCH, name + '.png'))
        print(name, a.shape[1], a.shape[0])

    # ---- the tapes ------------------------------------------------------------------------------------------------
    for name, d in TAPES.items():
        L = total(name)
        s, c = surface(W, L, PM)
        c.clear(skia.Color(*TAPE))
        y0 = LEAD + TAB                                   # the 1970 line
        end = y0 + d['length'] * SEG
        # the printer's margins and its tenth-of-a-segment ticks
        for x in (3.2, W - 3.2):
            c.drawLine(x, LEAD + 3, x, end, stroke(INK, 0.16, 0.55))
        k = 0
        while y0 + k * SEG / 10 < end - 0.5:
            y = y0 + k * SEG / 10
            n = 2.6 if k % 5 == 0 else 1.5
            if k % 10:
                c.drawLine(0, y, n, y, stroke(INK, 0.14, 0.6))
                c.drawLine(W - n, y, W, y, stroke(INK, 0.14, 0.6))
            k += 1
        # the title, reversed out of a block of ink
        c.drawRect(skia.Rect.MakeLTRB(5.0, LEAD + 5.0, W - 5.0, y0 - 5.5), fill(INK, 0.94))
        for i, line in enumerate(d['title']):
            text(c, line, W / 2, LEAD + 15.2 + i * 7.6, 4.3, IS, TAPE, 'c', 0.13)
        # 1970: where both tapes start
        c.drawLine(0, y0, W, y0, stroke(GOLD, 1.3))
        c.drawLine(0, y0 + 1.5, W, y0 + 1.5, stroke(GOLD, 0.22))
        # segments
        for k in range(1, d['n'] + 1):
            top = y0 + (k - 1) * SEG
            if top + SEG <= end + 0.01 and k < d['n']:
                c.drawLine(0, top + SEG, W, top + SEG, stroke(INK, 0.34))
                c.drawLine(0, top + SEG + 0.9, W, top + SEG + 0.9, stroke(INK, 0.12))
            text(c, str(k), W / 2, top + 30.5, 20.0, FR, INK)
            if k < d['n']:
                text(c, 'THE 1970 AMOUNT, ONCE', W / 2, top + 38.2, 1.8, IS, INK, 'c', 0.16, 0.78)
        a = s.toarray(colorType=skia.kRGBA_8888_ColorType).copy()
        # the tear bar's saw edge at the free end
        m, mc = surface(W, L, PM)
        mc.clear(skia.ColorTRANSPARENT)
        p = skia.Path()
        p.moveTo(0, 0)
        p.lineTo(W, 0)
        x, up = W, True
        p.lineTo(W, end - 0.4)
        while x > 0:
            x -= 1.5
            p.lineTo(max(x, 0), end - (1.5 if up else 0.0) + float(rng.normal(0, 0.10)))
            up = not up
        p.close()
        mc.drawPath(p, fill((255, 255, 255)))
        a[..., 3] = m.toarray(colorType=skia.kRGBA_8888_ColorType)[..., 3]
        Image.fromarray(a).save(os.path.join(SCRATCH, 't4_tape_%s.png' % name))
        print('t4_tape_' + name, a.shape[1], a.shape[0], 'length %.1f mm' % L)

    # ---- the flags on the pins: where both tapes start, and where each one ends -------------------------------------
    fw, fh = FLAG0
    s, c = surface(fw, fh, 12)
    c.clear(skia.Color(*CARD))
    c.drawRect(skia.Rect.MakeLTRB(2.2, 2.2, fw - 2.2, fh - 2.2), stroke(GOLD, 0.9))
    c.drawRect(skia.Rect.MakeLTRB(3.7, 3.7, fw - 3.7, fh - 3.7), stroke(GOLD, 0.2))
    text(c, '1970', fw / 2, fh / 2 + 10.5, 21.0, FR, GOLD)
    save(s, 't4_flag_1970')
    fw, fh = FLAG
    probe = skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(4, 4)).getCanvas()
    for name, d in TAPES.items():
        year, about, fig, times, title = d['end']
        s, c = surface(fw, fh, 12)
        c.clear(skia.Color(*CARD))
        c.drawRect(skia.Rect.MakeLTRB(2.2, 2.2, fw - 2.2, fh - 2.2), stroke(TEAL, 0.9))
        c.drawRect(skia.Rect.MakeLTRB(3.7, 3.7, fw - 3.7, fh - 3.7), stroke(TEAL, 0.2))
        # first line: 2025  ·  ABOUT          second line: 10 TIMES          third: which tape this is
        wy = text(probe, year, 0, 0, 5.8, FR, TEAL, 'l')
        wa = text(probe, about, 0, 0, 4.3, IS, TEAL, 'l', 0.14)
        x = (fw - (wy + 9.0 + wa)) / 2
        text(c, year, x, 12.9, 5.8, FR, TEAL, 'l')
        c.drawCircle(x + wy + 4.5, 10.6, 0.55, fill(TEAL))
        text(c, about, x + wy + 9.0, 12.9, 4.3, IS, TEAL, 'l', 0.14)
        wf = text(probe, fig, 0, 0, 24.0, FR, TEAL, 'l')
        wt = text(probe, times, 0, 0, 4.3, IS, TEAL, 'l', 0.14)
        x = (fw - (wf + 3.6 + wt)) / 2
        text(c, fig, x, 38.2, 24.0, FR, TEAL, 'l')
        text(c, times, x + wf + 3.6, 38.2, 4.3, IS, TEAL, 'l', 0.14)
        text(c, title, fw / 2, 44.3, 2.9, IS, INK, 'c', 0.12, 0.92)
        save(s, 't4_flag_' + name)
        print('  flag', name, 'figure line is %.1f of %.1f mm' % (wf + wt + 3.6, fw))

    # ---- a roll: the wrap in the top half, the two end faces in the bottom half (Blender's cylinder layout) -------------
    n = 1024
    roll = np.empty((n, n, 3), np.float32)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    streak = rng.normal(0, 1, (n, 1)).astype(np.float32)
    roll[:] = np.array([236, 231, 220], np.float32) + streak[..., None] * 2.2
    for cx in (n * 0.25, n * 0.75):
        r = np.hypot(xx - cx, yy - n * 0.75) / (n * 0.25)
        ring = np.array([228, 222, 208], np.float32) + (np.sin(r * 2 * np.pi * 60 + 3 * np.sin(r * 9)) * 7 + rng.normal(0, 2.5, r.shape))[..., None]
        ring = np.where((r < 0.30)[..., None], np.array([156, 118, 76], np.float32), ring)        # the card core
        ring = np.where((r < 0.24)[..., None], np.array([16, 13, 11], np.float32), ring)          # and the hole through it
        roll = np.where((r <= 1.0)[..., None], ring, roll)
    Image.fromarray(np.clip(roll, 0, 255).astype(np.uint8)).save(os.path.join(SCRATCH, 't4_roll.png'))

    # ---- a ledger page, ruled and empty -----------------------------------------------------------------------------
    s, c = surface(200, 280, 5)
    c.clear(skia.Color(*LEDGER))
    for y in np.arange(34.0, 276.0, 7.0):
        c.drawLine(0, float(y), 200, float(y), stroke((96, 132, 178), 0.22, 0.7))
    c.drawLine(0, 26, 200, 26, stroke((170, 52, 44), 0.5, 0.8))
    c.drawLine(0, 27.6, 200, 27.6, stroke((170, 52, 44), 0.2, 0.8))
    for x in (30.0, 31.6, 128.0, 152.0, 153.4, 176.0):
        c.drawLine(x, 26, x, 280, stroke((170, 52, 44), 0.24, 0.75))
    save(s, 't4_ledger')

    # ---- a blueprint corner: a plan in white line, no lettering ---------------------------------------------------------
    s, c = surface(300, 220, 4)
    c.clear(skia.Color(24, 54, 112))
    wl = lambda w, a=0.9: stroke((226, 236, 250), w, a)
    c.drawRect(skia.Rect.MakeLTRB(8, 8, 292, 212), wl(0.7))
    c.drawRect(skia.Rect.MakeLTRB(11, 11, 289, 209), wl(0.2))
    c.drawRect(skia.Rect.MakeLTRB(40, 40, 210, 150), wl(1.1))
    c.drawRect(skia.Rect.MakeLTRB(43, 43, 207, 147), wl(0.3))
    for x1, y1, x2, y2 in ((120, 40, 120, 105), (120, 105, 210, 105), (40, 100, 85, 100), (85, 100, 85, 150), (160, 105, 160, 150)):
        c.drawLine(x1, y1, x2, y2, wl(0.8))
    c.drawArc(skia.Rect.MakeLTRB(85, 88, 109, 112), 270, 90, False, wl(0.3))
    c.drawArc(skia.Rect.MakeLTRB(148, 93, 172, 117), 0, 90, False, wl(0.3))
    for x in (40, 120, 210):
        c.drawLine(x, 160, x, 172, wl(0.25))
    c.drawLine(40, 166, 210, 166, wl(0.25))
    c.drawRect(skia.Rect.MakeLTRB(222, 170, 289, 209), wl(0.5))
    for y in (180, 190, 200):
        c.drawLine(222, y, 289, y, wl(0.2))
    save(s, 't4_blue')

    # ---- fibres and the table's unevenness ---------------------------------------------------------------------------
    fib = lightbox.make_paper(seed=3).toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0]
    Image.fromarray(fib).save(os.path.join(SCRATCH, 'fibre.png'))
    yy, xx = np.mgrid[0:512, 0:448].astype(np.float32)
    mx, my = PANEL_C[0] + (xx / 447 - 0.5) * PANEL[0], PANEL_C[1] + (0.5 - yy / 511) * PANEL[1]
    g = 0.04 + 0.96 * np.exp(-0.5 * (((mx - 0.03) / 0.27) ** 2 + ((my + 0.15) / 0.36) ** 2)) + 0.006 * np.sin(my * 2 * np.pi * 15)
    Image.fromarray(np.clip(g * 255, 0, 255).astype(np.uint8)).save(os.path.join(SCRATCH, 't4_glow.png'))
    print('done')


if __name__ == '__main__':
    main()
