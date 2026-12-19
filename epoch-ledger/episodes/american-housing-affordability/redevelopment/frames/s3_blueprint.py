"""Styleframe S3, "It isn't the same house" (house size, 115.9 to 141.5 s).

A cyanotype blueprint on the light table. The white lines of a blueprint are the only places the paper lets light
through, so the drawing glows. The 1981 median new home (about 1,560 square feet) is drawn inside the 2014 one (over
2,500), both to scale by area; the table's amber lamp, the light of 1981, burns only under the older plan. One square
foot is called out as a detail and lit in the teal of 2025: its median price rose nearly 38% from 2020 to 2025.

The plan is drawn flat, then laid on the table in perspective; ruler and pencil are opaque, so they sit dark on the
light. Room layout is illustrative and carries no dimensions, because none are on the record.
"""
import math
import os
import sys

import numpy as np
import skia
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import rd                                   # noqa: E402
from dio import Dio, poly, Rng, lin, _DEC   # noqa: E402,F401

FW, FH = 3400, 2300                         # the flat drawing
FT = 26.0                                   # pixels per foot on the sheet
SHEET = skia.Rect.MakeLTRB(150, 120, 3250, 2180)

# plans, in feet from the 2014 plan's top-left corner
MAIN = (60.0, 36.0)                         # 2,160 sq ft
WING = (20.0, 18.3)                         # 366 sq ft: 2,526 in all
OLD = (52.0, 30.0)                          # 1,560 sq ft
PX, PY = 400.0, 690.0                       # where the 2014 main block's top-left corner sits on the sheet


def P(xf, yf):
    return PX + xf * FT, PY + yf * FT


def new_surface(w=FW, h=FH):
    return skia.Surface.MakeRaster(skia.ImageInfo.Make(w, h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))


def build(out):
    d = Dio(rd.W, rd.H)
    k = d.k
    W, H = d.W, d.H
    rng = Rng(1981)

    def T(s, x, y, cap, font='Inter-SemiBold.otf', align='l', track=0.10):
        return d.text(s, x, y, cap, font=font, wght=None, align=align, track=track)[0]

    # ---- the two footprints -------------------------------------------------------------------------------------
    x0, y0 = P(0, 0)
    x1, y1 = P(MAIN[0], MAIN[1])
    wx0, wy0 = P(MAIN[0] - WING[0], -WING[1])
    new_plan = poly([(x0, y0), (wx0, y0), (wx0, wy0), (x1, wy0), (x1, y1), (x0, y1)])
    ox0, oy0 = P(0, MAIN[1] - OLD[1])
    ox1, oy1 = P(OLD[0], MAIN[1])
    old_rect = skia.Rect.MakeLTRB(ox0, oy0, ox1, oy1)
    old_plan = skia.Path()
    old_plan.addRect(old_rect)
    # detail A: one square foot
    DAx, DAy, DAr = 2700.0, 760.0, 300.0
    sq = skia.Rect.MakeXYWH(DAx - 110, DAy - 190, 220, 220)

    # ---- the line drawing: white where the paper lets light through ----------------------------------------------
    lines = new_surface()
    c = lines.getCanvas()
    c.clear(0x00000000)
    white = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)

    def stroke(w, dash=None, a=1.0):
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w)
        p.setColor4f(skia.Color4f(1, 1, 1, a))
        p.setStrokeJoin(skia.Paint.kMiter_Join)
        if dash:
            p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0))
        return p

    def wall(path, outer=16.0, inner=8.0):
        """A wall drawn the draughtsman's way: two lines with the paper showing between."""
        c.drawPath(path, stroke(outer))
        clr = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=inner)
        clr.setBlendMode(skia.BlendMode.kClear)
        clr.setStrokeJoin(skia.Paint.kMiter_Join)
        c.drawPath(path, clr)

    def gap(xa, ya, xb, yb, w=20.0):
        clr = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w)
        clr.setBlendMode(skia.BlendMode.kClear)
        c.drawLine(xa, ya, xb, yb, clr)

    # sheet border and trim marks
    c.drawRect(skia.Rect.MakeLTRB(SHEET.left() + 46, SHEET.top() + 46, SHEET.right() - 46, SHEET.bottom() - 46), stroke(3.0))
    c.drawRect(skia.Rect.MakeLTRB(SHEET.left() + 58, SHEET.top() + 58, SHEET.right() - 58, SHEET.bottom() - 58), stroke(1.2))

    # hatching over the floor area that 1981 did not have
    c.save()
    c.clipPath(new_plan, True)
    c.clipRect(old_rect, skia.ClipOp.kDifference, True)
    hp = stroke(1.5, a=0.62)
    t = -FH
    while t < FW:
        c.drawLine(t, FH, t + FH, 0, hp)
        t += 30
    c.restore()

    # the 2014 plan: outer walls, and a few dashed partitions to say there are rooms
    wall(new_plan)
    dp = stroke(2.4, dash=(22, 14), a=0.85)
    c.drawLine(*P(MAIN[0] - WING[0], 0), *P(MAIN[0] - WING[0], MAIN[1] - OLD[1]), dp)
    c.drawLine(*P(OLD[0], 0), *P(OLD[0], MAIN[1]), dp)
    c.drawLine(*P(20, 0), *P(20, MAIN[1] - OLD[1]), dp)
    c.drawLine(*P(MAIN[0] - WING[0], -6.0), *P(MAIN[0], -6.0), dp)

    # the 1981 plan: walls, rooms, doors, windows
    wall(old_plan)
    f0 = MAIN[1] - OLD[1]                      # top of the old plan, in feet

    def Q(xf, yf):
        return P(xf, f0 + yf)
    part = poly([Q(0, 13), Q(30, 13)], close=False)
    wall(part, 11, 5)
    for seg in ([Q(12, 0), Q(12, 13)], [Q(24, 0), Q(24, 13)], [Q(30, 0), Q(30, 30)], [Q(30, 17), Q(52, 17)], [Q(40, 17), Q(40, 30)], [Q(0, 22), Q(11, 22)], [Q(11, 13), Q(11, 30)]):
        wall(poly(seg, close=False), 11, 5)
    # door openings and their swings
    doors = [(Q(5, 13), 0), (Q(17, 13), 0), (Q(26, 13), 0), (Q(30, 8), 1), (Q(34, 17), 0), (Q(45, 17), 0), (Q(11, 25), 1), (Q(30, 23), 1)]
    for (dx, dy), vert in doors:
        r = 3.0 * FT
        if vert:
            gap(dx, dy - 4, dx, dy + r + 4)
            c.drawLine(dx, dy, dx + r, dy, stroke(2.2))
            arc = skia.Path()
            arc.addArc(skia.Rect.MakeLTRB(dx - r, dy - r, dx + r, dy + r), 0, 90)
            c.drawPath(arc, stroke(1.6, a=0.9))
        else:
            gap(dx - 4, dy, dx + r + 4, dy)
            c.drawLine(dx, dy, dx, dy + r, stroke(2.2))
            arc = skia.Path()
            arc.addArc(skia.Rect.MakeLTRB(dx - r, dy - r, dx + r, dy + r), 0, 90)
            c.drawPath(arc, stroke(1.6, a=0.9))
    # front door
    fx, fy = Q(27, 30)
    gap(fx - 4, fy, fx + 3.2 * FT + 4, fy, 24)
    c.drawLine(fx, fy, fx, fy - 3.2 * FT, stroke(2.2))
    arc = skia.Path()
    arc.addArc(skia.Rect.MakeLTRB(fx - 3.2 * FT, fy - 3.2 * FT, fx + 3.2 * FT, fy + 3.2 * FT), 270, 90)
    c.drawPath(arc, stroke(1.6, a=0.9))
    # windows: three fine lines across the wall
    wins = [(Q(4, 0), Q(9, 0)), (Q(15, 0), Q(21, 0)), (Q(34, 0), Q(46, 0)), (Q(0, 4), Q(0, 9)), (Q(0, 16), Q(0, 20)), (Q(3, 30), Q(8, 30)), (Q(15, 30), Q(23, 30)), (Q(34, 30), Q(38, 30)), (Q(43, 30), Q(49, 30)), (Q(52, 5), Q(52, 12)), (Q(52, 21), Q(52, 27))]
    for (a, b) in wins:
        gap(a[0], a[1], b[0], b[1], 18)
        for off in (-6, 0, 6):
            if abs(a[1] - b[1]) < 1:
                c.drawLine(a[0], a[1] + off, b[0], b[1] + off, stroke(1.6))
            else:
                c.drawLine(a[0] + off, a[1], b[0] + off, b[1], stroke(1.6))
    # kitchen counter, bath fixtures
    c.drawRect(skia.Rect.MakeLTRB(*Q(31.2, 0.9), *Q(51, 3.2)), stroke(1.6))
    c.drawRect(skia.Rect.MakeLTRB(*Q(38, 1.2), *Q(41.5, 2.9)), stroke(1.4))
    c.drawOval(skia.Rect.MakeLTRB(*Q(1.2, 23.2), *Q(3.6, 26.2)), stroke(1.4))
    c.drawRect(skia.Rect.MakeLTRB(*Q(5.4, 22.8), *Q(10.2, 25.4)), stroke(1.4))
    # room names
    for name, (rx, ry) in (('BED', (6, 7.2)), ('BED', (18, 7.2)), ('BATH', (27, 5.0)), ('KITCHEN', (41, 9.5)), ('LIVING', (20.5, 21.0)), ('DINING', (35, 24.6)), ('BED', (46, 24.6))):
        c.drawPath(T(name, *Q(rx, ry), 24, font='Inter-Medium.otf', align='c', track=0.16), white)

    # the two area labels, each beside its plan
    cap81 = skia.Rect.MakeLTRB(ox0 - 10, y1 + 60, ox0 + 1500, y1 + 250)
    c.drawPath(T('1981', ox0, y1 + 190, 118, font='Fraunces-600.ttf', track=0.0), white)
    c.drawPath(T('ABOUT 1,560 SQ FT', ox0 + 420, y1 + 146, 54), white)
    c.drawPath(T('MEDIAN NEW HOME SOLD', ox0 + 420, y1 + 196, 26, font='Inter-Medium.otf', track=0.14), white)
    c.drawPath(T('2014', x0, y0 - 150, 104, font='Fraunces-600.ttf', track=0.0), white)
    c.drawPath(T('OVER 2,500 SQ FT', x0 + 372, y0 - 190, 43), white)
    c.drawPath(T('MEDIAN NEW HOME SOLD', x0 + 372, y0 - 148, 23, font='Inter-Medium.otf', track=0.14), white)
    # leaders from each label to its plan
    c.drawLine(x0 + 150, y0 - 112, x0 + 150, y0 - 14, stroke(1.8))
    c.drawLine(ox0 + 150, y1 + 20, ox0 + 150, y1 + 76, stroke(1.8))

    # detail A: one square foot
    tiny = skia.Rect.MakeXYWH(*P(56.2, 9.0), FT, FT)
    c.drawRect(tiny, stroke(2.2))
    circ = skia.Path()
    circ.addCircle(DAx, DAy, DAr)
    c.drawPath(circ, stroke(3.0))
    ang = math.atan2(tiny.centerY() - DAy, tiny.centerX() - DAx)
    c.drawLine(tiny.right() + 4, tiny.centerY(), DAx + math.cos(ang) * DAr, DAy + math.sin(ang) * DAr, stroke(1.8))
    c.drawRect(sq, stroke(5.0))
    for i in range(1, 12):
        tl = 16 if i % 3 == 0 else 9
        st_ = sq.width() / 12.0
        c.drawLine(sq.left() + i * st_, sq.bottom(), sq.left() + i * st_, sq.bottom() + tl, stroke(1.6))
        c.drawLine(sq.left() - tl, sq.top() + i * st_, sq.left(), sq.top() + i * st_, stroke(1.6))
    c.drawPath(T('ONE SQUARE FOOT', DAx, DAy + 118, 34, align='c', track=0.14), white)
    c.drawPath(T('DETAIL A', DAx, DAy + 186, 25, font='Inter-Medium.otf', align='c', track=0.2), white)
    c.drawPath(T('NEARLY 38%', DAx, DAy + DAr + 112, 78, font='Fraunces-600.ttf', align='c', track=0.0), white)
    c.drawPath(T('MORE PER SQUARE FOOT', DAx, DAy + DAr + 176, 35, align='c'), white)
    c.drawPath(T('MEDIAN PRICE, 2020 TO 2025', DAx, DAy + DAr + 226, 24, font='Inter-Medium.otf', align='c', track=0.14), white)

    # title block
    tb = skia.Rect.MakeLTRB(2236, 1770, 3150, 2096)
    c.drawRect(tb, stroke(3.0))
    for yy_ in (1856, 1938, 2016):
        c.drawLine(tb.left(), yy_, tb.right(), yy_, stroke(1.6))
    c.drawLine(2960, 2016, 2960, 2096, stroke(1.6))
    c.drawPath(T('IT IS NOT THE SAME HOUSE', tb.left() + 26, 1828, 30), white)
    c.drawPath(T('FLOOR AREA, MEDIAN NEW HOME SOLD, TO SCALE', tb.left() + 26, 1908, 21, font='Inter-Medium.otf', track=0.10), white)
    c.drawPath(T('ROOM LAYOUT IS ILLUSTRATIVE', tb.left() + 26, 1988, 21, font='Inter-Medium.otf', track=0.10), white)
    c.drawPath(T('SOURCE: CENSUS BUREAU', tb.left() + 26, 2068, 21, font='Inter-Medium.otf', track=0.10), white)
    c.drawPath(T('A-1', 3055, 2072, 38, align='c', track=0.06), white)
    # a scale bar with no numbers on it
    sbx, sby = 1500.0, 1990.0
    for i in range(6):
        r_ = skia.Rect.MakeXYWH(sbx + i * 4 * FT, sby, 4 * FT, 14)
        c.drawRect(r_, white if i % 2 == 0 else stroke(1.6))
    c.drawPath(T('EACH BLOCK IS FOUR FEET', sbx, sby + 52, 22, font='Inter-Medium.otf', track=0.12), white)
    line_img = lines.makeImageSnapshot()

    # ---- what the sheet looks like under room light (albedo) ----------------------------------------------------
    alb = new_surface()
    c = alb.getCanvas()
    c.clear(0xFF000000)
    c.drawRect(skia.Rect.MakeWH(FW, FH), d.paper(rd.BLACK_CARD, tile_px=700, seed=3))
    c.drawRect(SHEET, d.paper((30, 66, 124), tile_px=900, seed=2))
    # the uneven wash of a hand-coated cyanotype
    c.save()
    c.clipRect(SHEET)
    bl = skia.Paint(AntiAlias=True)
    bl.setImageFilter(skia.ImageFilters.Blur(90, 90))
    for _ in range(46):
        bl.setColor4f(skia.Color4f(0.02, 0.05, 0.12, rng.u(0.10, 0.34)) if rng.u() < 0.6 else skia.Color4f(0.25, 0.42, 0.66, rng.u(0.05, 0.16)))
        c.drawCircle(rng.u(SHEET.left(), SHEET.right()), rng.u(SHEET.top(), SHEET.bottom()), rng.u(80, 300), bl)
    # two fold lines
    fl = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5)
    fl.setColor4f(skia.Color4f(0.55, 0.68, 0.86, 0.20))
    fl.setImageFilter(skia.ImageFilters.Blur(2.2, 2.2))
    c.drawLine(SHEET.centerX() + 20, SHEET.top(), SHEET.centerX() + 20, SHEET.bottom(), fl)
    c.drawLine(SHEET.left(), SHEET.centerY() + 40, SHEET.right(), SHEET.centerY() + 40, fl)
    c.restore()
    lp = skia.Paint()
    lp.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(0.86, 0.91, 0.97, 1.0).toColor(), skia.BlendMode.kSrcIn))
    c.drawImage(line_img, 0, 0, skia.SamplingOptions(), lp)
    alb_img = alb.makeImageSnapshot()

    # ---- the light coming up through it: lines (bright), paper (a little), in the colour of the lamp below --------
    def lamp_map(cv, base, amber, teal, caption=False):
        cv.clear(0xFF000000)
        p = skia.Paint(AntiAlias=True)
        p.setColor4f(skia.Color4f(*base, 1))
        cv.drawRect(SHEET, p)
        p.setColor4f(skia.Color4f(*amber, 1))
        soft = skia.Paint(AntiAlias=True)
        soft.setColor4f(skia.Color4f(*amber, 1))
        soft.setImageFilter(skia.ImageFilters.Blur(7, 7))
        cv.save()
        cv.clipRect(SHEET)
        cv.drawRect(old_rect, soft)
        if caption:
            cv.drawRect(cap81, soft)
        soft.setColor4f(skia.Color4f(*teal, 1))
        cv.drawRect(sq, soft)
        cv.restore()

    tl_s = new_surface()
    c = tl_s.getCanvas()
    lamp_map(c, (1.0, 0.965, 0.90), (1.0, 0.72, 0.38), (0.30, 0.95, 0.90), caption=True)
    mp = skia.Paint()
    mp.setBlendMode(skia.BlendMode.kDstIn)
    c.drawImage(line_img, 0, 0, skia.SamplingOptions(), mp)
    tl_img = tl_s.makeImageSnapshot()

    tw_s = new_surface()
    c = tw_s.getCanvas()
    lamp_map(c, (0.12, 0.27, 0.56), (1.0, 0.60, 0.22), (0.10, 0.52, 0.50))
    # the gap between the sheet and the black card that masks the table
    gp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7)
    gp.setColor4f(skia.Color4f(1.0, 0.95, 0.86, 1))
    c.drawRect(skia.Rect.MakeLTRB(SHEET.left() - 5, SHEET.top() - 5, SHEET.right() + 5, SHEET.bottom() + 5), gp)
    tw_img = tw_s.makeImageSnapshot()

    # ---- lay it on the table in perspective -----------------------------------------------------------------------
    M = skia.Matrix()
    src = [skia.Point(0, 0), skia.Point(FW, 0), skia.Point(FW, FH), skia.Point(0, FH)]
    dst = [skia.Point(318 * k, 44 * k), skia.Point(2246 * k, 2 * k), skia.Point(2640 * k, 1296 * k), skia.Point(-34 * k, 1372 * k)]
    M.setPolyToPoly(src, dst)
    samp = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

    def laid(img, blur=0.0, clear=0xFF000000):
        def draw(cv):
            cv.save()
            cv.concat(M)
            cv.drawImage(img, 0, 0, samp)
            cv.restore()
        return d._raster(draw, blur, clear=clear)

    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    far = np.clip((0.40 - yy) / 0.40, 0, 1) ** 1.3            # the far end of the table falls out of focus

    def focus(img):
        a = _DEC[laid(img)[..., :3]]
        b = _DEC[laid(img, 5.0 * k)[..., :3]]
        return a * (1 - far) + b * far

    # the table under everything: black card in room light
    d.sheet(lambda cv: cv.drawRect(skia.Rect.MakeWH(W, H), d.paper(rd.BLACK_CARD, tile_px=520, seed=3)), light=0.30)
    A = focus(alb_img)
    xx = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
    room = 0.115 + 0.10 * np.exp(-(((xx - 0.30) / 0.5) ** 2 + ((yy - 0.25) / 0.6) ** 2))      # a cool room light from the upper left
    d.L = A * room * np.asarray((0.86, 0.94, 1.0), np.float32)
    TL = focus(tl_img)
    TWs = focus(tw_img)
    d.L += TL * 1.55 + TWs * 0.105
    # soft glow of the lines into the paper around them
    glow = _DEC[laid(tl_img, 12.0 * k)[..., :3]]
    d.L += glow * 0.20

    # ---- things lying on the sheet: opaque, so they read dark against the light -----------------------------------
    def to_screen(x, y):
        pt = M.mapXY(x, y)
        return pt.x(), pt.y()

    def scale_rule(cv):
        # an architect's triangular scale, lying across the lower left of the sheet
        a = to_screen(210, 2262)
        b = to_screen(1380, 1900)
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy)
        ux, uy = dx / ln, dy / ln
        nx, ny = -uy, ux
        wdt = 66 * k
        body = poly([(a[0], a[1]), (b[0], b[1]), (b[0] + nx * wdt, b[1] + ny * wdt), (a[0] + nx * wdt, a[1] + ny * wdt)])
        cv.drawPath(body, d.paper((210, 200, 176), tile_px=300, seed=6))
        ridge = poly([(a[0] + nx * wdt * 0.42, a[1] + ny * wdt * 0.42), (b[0] + nx * wdt * 0.42, b[1] + ny * wdt * 0.42), (b[0] + nx * wdt * 0.58, b[1] + ny * wdt * 0.58), (a[0] + nx * wdt * 0.58, a[1] + ny * wdt * 0.58)])
        cv.drawPath(ridge, d.paper((120, 44, 36), tile_px=300, seed=6))
        tp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.3 * k)
        tp.setColor4f(skia.Color4f(0.08, 0.07, 0.06, 0.9))
        n = int(ln / (9 * k))
        for i in range(1, n):
            t_ = 15 * k if i % 10 == 0 else 10 * k if i % 5 == 0 else 6 * k
            px_, py_ = a[0] + ux * i * 9 * k, a[1] + uy * i * 9 * k
            cv.drawLine(px_, py_, px_ + nx * t_, py_ + ny * t_, tp)
            cv.drawLine(px_ + nx * wdt, py_ + ny * wdt, px_ + nx * (wdt - t_), py_ + ny * (wdt - t_), tp)
    d.sheet(scale_rule, shadow=(6 * k, 9 * k, 9 * k, 0.55), light=room * 1.9)

    def pencil(cv):
        a = to_screen(2990, 1500)
        b = to_screen(2200, 1640)
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy)
        ux, uy = dx / ln, dy / ln
        nx, ny = -uy, ux
        w2 = 13 * k
        tip = 58 * k
        body = poly([(a[0] - nx * w2, a[1] - ny * w2), (b[0] - ux * tip - nx * w2, b[1] - uy * tip - ny * w2), (b[0] - ux * tip + nx * w2, b[1] - uy * tip + ny * w2), (a[0] + nx * w2, a[1] + ny * w2)])
        cv.drawPath(body, d.paper((196, 150, 40), tile_px=260, seed=5))
        hi = poly([(a[0] - nx * w2 * 0.2, a[1] - ny * w2 * 0.2), (b[0] - ux * tip - nx * w2 * 0.2, b[1] - uy * tip - ny * w2 * 0.2), (b[0] - ux * tip - nx * w2, b[1] - uy * tip - ny * w2), (a[0] - nx * w2, a[1] - ny * w2)])
        hp_ = skia.Paint(AntiAlias=True)
        hp_.setColor4f(skia.Color4f(1, 1, 1, 0.22))
        cv.drawPath(hi, hp_)
        cone = poly([(b[0] - ux * tip - nx * w2, b[1] - uy * tip - ny * w2), (b[0] - ux * 14 * k, b[1] - uy * 14 * k - 0), (b[0] - ux * tip + nx * w2, b[1] - uy * tip + ny * w2)])
        cv.drawPath(cone, d.paper((214, 184, 140), tile_px=200, seed=2))
        lead = poly([(b[0] - ux * 20 * k - nx * w2 * 0.30, b[1] - uy * 20 * k - ny * w2 * 0.30), (b[0], b[1]), (b[0] - ux * 20 * k + nx * w2 * 0.30, b[1] - uy * 20 * k + ny * w2 * 0.30)])
        cv.drawPath(lead, d.paper((40, 40, 42), tile_px=200))
        fer = poly([(a[0] - nx * w2, a[1] - ny * w2), (a[0] + ux * 40 * k - nx * w2, a[1] + uy * 40 * k - ny * w2), (a[0] + ux * 40 * k + nx * w2, a[1] + uy * 40 * k + ny * w2), (a[0] + nx * w2, a[1] + ny * w2)])
        cv.drawPath(fer, d.paper((150, 150, 146), tile_px=200))
        er = poly([(a[0] - nx * w2, a[1] - ny * w2), (a[0] - ux * 30 * k - nx * w2, a[1] - uy * 30 * k - ny * w2), (a[0] - ux * 30 * k + nx * w2, a[1] - uy * 30 * k + ny * w2), (a[0] + nx * w2, a[1] + ny * w2)])
        cv.drawPath(er, d.paper((190, 96, 90), tile_px=200))
    d.sheet(pencil, shadow=(5 * k, 8 * k, 7 * k, 0.55), light=room * 2.0)

    # strips of drafting tape at the near corners: translucent, so they glow a little
    def tape(cv):
        for (cx_, cy_, rot) in ((166, 2166, -40), (3236, 2166, 40), (166, 134, 40), (3236, 134, -40)):
            sx_, sy_ = to_screen(cx_, cy_)
            cv.save()
            cv.translate(sx_, sy_)
            cv.rotate(rot)
            cv.drawRect(skia.Rect.MakeXYWH(-64 * k, -19 * k, 128 * k, 38 * k), d.paper((226, 208, 160), tile_px=200, seed=8, rough=0.6))
            cv.restore()
    d.sheet(tape, shadow=(2 * k, 3 * k, 4 * k, 0.3), light=room * 2.6)

    img = d.develop(bloom=0.80, thresh=0.72, grain=0.014, exposure=1.42)
    im = Image.fromarray(img)
    im = rd.footer(im, 'ILLUSTRATION', 'The two floor areas are to scale; the rooms are not a record  ·  Census Bureau, Characteristics of New Housing')
    im.save(out)
    im.resize((1600, 900), Image.LANCZOS).save(out.replace('.png', '_preview.jpg'), quality=90)
    print('wrote', out)


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(rd.OUT, 'S3_blueprint_2560x1440.png'))
