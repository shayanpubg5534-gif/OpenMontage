#!/usr/bin/env python3
"""Chapter 1 begins: the down-payment clock is built on the light table (film 63.51 to 88.00 s).

The camera works low over the glass, a few centimetres above the paper, in one continuous take that moves with
reason: to the clock as it is set down, left to the empty dashed frame ("how long people actually saved", which the
clock does not measure), back to the clock for its MODEL stamp, right to three paychecks that slide together into
one household's income, then wide while the clock's rules are fixed in place: the interest that is offered and
taken away, and the pins pressed into the price tag and the pay strip, after which the paper stops stirring. The
clock's hand gives its first tick, and the lamp goes down.

Everything lies on the glass, so one projective map (a homography) carries the table's own coordinates to the
screen: the whole table is drawn with Skia under that map, twice, as in table_shots.py: what each point lets
through of the lamp below (T) and what it gives back of the dim light above (C). Things that stand up from the
glass (the stamp, the pins) are projected point by point. Depth of field follows the plane's distance from the lens.

Table units are millimetres; the clock's dial is 400 mm across. Y runs towards the viewer.

    clock.py still T[,T...] OUT_%.jpg [W H]
"""
import math
import os
import sys

import numpy as np
import skia
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import table_shots as ts                   # noqa: E402  (the kit: paper paints, type, photographs)
import lightbox as lb                      # noqa: E402
import rd                                  # noqa: E402
import common                              # noqa: E402

FPS = common.FPS
T0, T1 = 1905 / 30.0, 88.0                  # 63.50 to 88.00 s
ss, ramp, lerp, clamp, eout, ein = lb.ss, lb.ramp, lb.lerp, lb.clamp, lb.eout, lb.ein
_e, _b4, _fill, _stroke, _soft, _rr, _SRGB = ts._e, ts._b4, ts._fill, ts._stroke, ts._soft, ts._rr, ts._SRGB
F_CUT, F_FIG, F_LABB, F_BODY_I = ts.F_CUT, ts.F_FIG, ts.F_LABB, ts.F_BODY_I

GLASS = (-780.0, -460.0, 780.0, 500.0)      # the lit glass; beyond it the table's dark wooden frame
R = 200.0                                    # the dial
YEARS = 12                                   # the dial goes round once in twelve years
LAMP = (1.00, 0.90, 0.76)
AMB = (1.00, 0.86, 0.66)

# the events, on the narration's words
DIAL_IN = (63.50, 64.13)                    # "Call it the down-payment clock": the dial is set down
FRAME_DRAW = (66.30, 67.55)                 # "It doesn't measure how long people": the dashed frame is drawn
FRAME_SLIP = (67.70, 68.25)                 # "...actually saved": the slip under it
STAMP = (72.06, 72.40, 72.62, 72.98)        # "if nothing else changed": MODEL on the dial (contact on "nothing")
SLIPS = [(74.75, 75.25), (75.55, 76.02), (76.35, 76.82)]   # "income", "means", "everyone"
JOIN = (77.45, 77.86)                       # "combined": they slide together
BAND = (77.95, 78.45)
INTEREST = (79.40, 79.92, 80.24, 80.70)     # offered, waits, "no": taken away
PIN_TAG = 81.66                             # "prices"
PIN_PAY = 82.40                             # "pay"
TICK = 84.60                                # the clock's first tick
DARK = (86.60, 88.00)

EVENTS = [(DIAL_IN[1], 'dial lands'), (FRAME_DRAW[0], 'chalk frame starts'), (FRAME_SLIP[1], 'slip lands'), (STAMP[1], 'stamp'),
          (SLIPS[0][1], 'pay slip 1'), (SLIPS[1][1], 'pay slip 2'), (SLIPS[2][1], 'pay slip 3'), (JOIN[1], 'slips join'), (BAND[1], 'band'),
          (INTEREST[1], 'interest offered'), (INTEREST[2], 'interest taken away'), (PIN_TAG, 'pin tag'), (PIN_PAY, 'pin pay'), (TICK, 'tick')]

# placements on the table: centre (x, y), turn in degrees
TAG = (-370.0, 235.0, 9.0, 1.30)
SLICE = (-175.0, 300.0, 17.0, 1.30)
ENV = (310.0, -175.0, -6.0)
STRIP = (390.0, 225.0, -3.0)
SLIP_L = (150.0, 104.0, 70.0)
FRAME = (-520.0, -60.0, 300.0, 210.0)

# the camera: (time, eye x, y, height, target x, y, lens in frame widths)
KEYS = [(63.50, -60, 640, 210, 10, -10, 1.55), (65.70, -120, 650, 230, -60, -20, 1.50),
        (66.55, -420, 640, 250, -470, -50, 1.45), (69.20, -470, 660, 255, -500, -40, 1.45),
        (70.40, 40, 560, 300, 0, 10, 1.55), (73.70, 80, 520, 290, 10, 10, 1.62),
        (74.70, 250, 810, 320, 370, 180, 1.45), (78.70, 280, 770, 300, 380, 190, 1.50),
        (79.55, 420, 430, 300, 330, -150, 1.55), (80.80, 380, 470, 320, 310, -140, 1.55),
        (81.40, -20, 1240, 650, 20, 130, 1.00), (84.20, 0, 1180, 630, 20, 120, 1.04),
        (85.30, 0, 860, 700, 0, 10, 1.30), (88.00, 0, 800, 720, 0, 5, 1.34)]


def cam_at(t):
    """(eye, target, lens) at film time t: smooth moves between keys, slow drift within a key pair."""
    if t <= KEYS[0][0]:
        k = KEYS[0]
        return k[1:4], k[4:6], k[6]
    for a, b in zip(KEYS, KEYS[1:]):
        if t <= b[0]:
            u = (t - a[0]) / (b[0] - a[0])
            u = u * u * u * (u * (u * 6 - 15) + 10)
            v = [lerp(p, q, u) for p, q in zip(a[1:], b[1:])]
            return v[0:3], v[3:5], v[5]
    k = KEYS[-1]
    return k[1:4], k[4:6], k[6]


class Cam:
    def __init__(self, W, H, eye, target, lens):
        self.W, self.H = W, H
        E = np.array(eye, np.float64)
        Tg = np.array((target[0], target[1], 0.0))
        f = Tg - E
        f /= np.linalg.norm(f)
        up = np.array((0.0, 0.0, 1.0))
        r = np.cross(up, f)
        r /= np.linalg.norm(r)
        u = np.cross(f, r)
        self.E, self.r, self.u, self.f = E, r, u, f
        self.F = lens * W
        F, W2, H2 = self.F, W / 2.0, H / 2.0
        cr, cu, cf = -r @ E, -u @ E, -f @ E
        self.Hm = np.array([[F * r[0] + W2 * f[0], F * r[1] + W2 * f[1], F * cr + W2 * cf],
                            [-F * u[0] + H2 * f[0], -F * u[1] + H2 * f[1], -F * cu + H2 * cf],
                            [f[0], f[1], cf]])
        self.Hi = np.linalg.inv(self.Hm)

    def matrix(self):
        m = skia.Matrix()
        h = self.Hm / self.Hm[2, 2]
        m.setAll(h[0, 0], h[0, 1], h[0, 2], h[1, 0], h[1, 1], h[1, 2], h[2, 0], h[2, 1], h[2, 2])
        return m

    def proj(self, x, y, z=0.0):
        d = np.array((x, y, z)) - self.E
        zc = d @ self.f
        return self.W / 2.0 + self.F * (d @ self.r) / zc, self.H / 2.0 - self.F * (d @ self.u) / zc, zc

    def plane(self, step=1):
        """Table coordinates and lens distance of every pixel (sampled every `step` pixels); far for the sky."""
        ys, xs = np.mgrid[0:self.H:step, 0:self.W:step].astype(np.float64)
        xs += 0.5 * step
        ys += 0.5 * step
        q0 = self.Hi[0, 0] * xs + self.Hi[0, 1] * ys + self.Hi[0, 2]
        q1 = self.Hi[1, 0] * xs + self.Hi[1, 1] * ys + self.Hi[1, 2]
        q2 = self.Hi[2, 0] * xs + self.Hi[2, 1] * ys + self.Hi[2, 2]
        ok = q2 > 1e-9
        q2s = np.where(ok, q2, 1.0)
        X, Y = q0 / q2s, q1 / q2s
        Z = self.f[0] * X + self.f[1] * Y + (-self.f @ self.E)
        far = ~ok | (Z > 9000) | (Z < 0)
        Z = np.where(far, 9000.0, Z)
        return X.astype(np.float32), Y.astype(np.float32), Z.astype(np.float32), far


class Clock:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.st = lb.Stage(W, H)
        self.kit = ts._kit(self.st)
        self.b = self._build()

    # ---- what is made once --------------------------------------------------------------------------------------
    def _build(self):
        kit = self.kit
        b = {}
        # the dial: year ticks and numbers, the name, the unit
        ticks_major, ticks_minor = skia.Path(), skia.Path()
        nums = skia.Path()
        for i in range(YEARS * 4):
            a = 2 * math.pi * i / (YEARS * 4)
            sx, sy = math.sin(a), -math.cos(a)
            r0 = R - (22 if i % 4 == 0 else 11)
            p = ticks_major if i % 4 == 0 else ticks_minor
            p.moveTo(sx * (R - 6), sy * (R - 6))
            p.lineTo(sx * r0, sy * r0)
            if i % 4 == 0:
                n = i // 4
                tp, _ = kit.text(str(n), 0, 0, 19.0, F_FIG, None, 'c')
                m = skia.Matrix()
                m.setTranslate(sx * (R - 42), sy * (R - 42) + 9.5)
                o = skia.Path()
                tp.transform(m, o)
                nums.addPath(o)
        b['ticks_major'], b['ticks_minor'], b['nums'] = ticks_major, ticks_minor, nums
        b['name'], _ = kit.text('DOWN-PAYMENT CLOCK', 0, -52, 9.0, F_LABB, None, 'c', 0.18)
        b['unit'], _ = kit.text('YEARS', 0, 62, 12.0, F_LABB, None, 'c', 0.40)
        hand = skia.Path()
        for i, (x, y) in enumerate([(-7, 26), (-4.5, -150), (0, -168), (4.5, -150), (7, 26)]):
            hand.moveTo(x, y) if i == 0 else hand.lineTo(x, y)
        hand.close()
        b['hand'] = hand
        # the frame nobody measured
        fx, fy, fw, fh = FRAME
        b['frame'] = skia.Rect.MakeLTRB(fx - fw / 2, fy - fh / 2, fx + fw / 2, fy + fh / 2)
        l1, _ = kit.text('HOW LONG PEOPLE ACTUALLY SAVED', 0, -8, 10.0, F_LABB, None, 'c', 0.16)
        l2, _ = kit.text('not what this clock measures', 0, 18, 15.0, F_BODY_I, None, 'c')
        b['fslip1'], b['fslip2'] = l1, l2
        # the envelope
        e1, _ = kit.text('SAVINGS', 0, 14, 17.0, F_CUT, 800, 'c', 0.20)
        b['env_word'] = e1
        i1, _ = kit.text('INTEREST', 0, 4, 7.0, F_LABB, None, 'c', 0.12)
        b['int_word'] = i1
        pl, _ = kit.text('+', 0, -9, 12.0, F_FIG, None, 'c')
        b['int_plus'] = pl
        # pay slips and the band
        b['pay'] = [kit.text('PAY', -L / 2 + 30, 7, 13.0, F_CUT, 800, 'c', 0.2)[0] for L in SLIP_L]
        b['band'], _ = kit.text('HOUSEHOLD INCOME', 0, 6, 11.0, F_LABB, None, 'c', 0.22)
        b['tag'] = ts._tag_build(kit)
        b['dust'] = ts._dust(77, (GLASS[0], GLASS[1], GLASS[2], GLASS[3]), 300, 30, big=1.4, alpha=(0.15, 0.5))
        return b

    # ---- the state of things at time t ------------------------------------------------------------------------
    def flutter(self, t, seed, pin):
        """Draft from the room stirs loose paper; a pin stops it."""
        if t >= pin:
            k = math.exp(-(t - pin) / 0.10)
        else:
            k = 1.0
        a = 0.9 * math.sin(2 * math.pi * 0.62 * t + seed) + 0.5 * math.sin(2 * math.pi * 1.37 * t + 2 * seed)
        return k * a, k * (1.6 * math.sin(2 * math.pi * 0.48 * t + 3 * seed)), k

    def hand_angle(self, t):
        """Degrees: 0 until the first tick, then one quarter year (7.5 degrees) with a small overshoot."""
        if t < TICK:
            return 0.0
        u = (t - TICK) / 0.16
        return 7.5 * (1.0 + 0.22 * math.exp(-u * 1.3) * math.sin(u * 5.5)) if u < 6 else 7.5

    # ---- drawing the table ------------------------------------------------------------------------------------
    def draw_table(self, c, t, through):
        kit, b = self.kit, self.b
        if through:
            c.drawPaint(kit.glass)
        else:
            c.drawPaint(_fill(skia.Color4f(0.0, 0.0, 0.0, 1.0)))
        # the wooden frame of the table, around the glass
        out = skia.Path()
        out.addRect(skia.Rect.MakeLTRB(-6000, -9000, 6000, 3000))
        g = skia.Path()
        g.addRect(skia.Rect.MakeLTRB(*GLASS))
        wood = skia.Op(out, g, skia.PathOp.kDifference_PathOp)
        c.drawPath(wood, _fill(skia.Color4f(0, 0, 0, 1)) if through else kit.paper((_e(0.030), _e(0.020), _e(0.013)), 900, None, 0.6))
        if not through:
            c.drawRect(skia.Rect.MakeLTRB(*GLASS), _stroke(skia.Color4f(0.30, 0.26, 0.20, 0.8), 3.0))
        c.drawPicture(b['dust'])

        # the empty dashed frame, drawn in chalk, and the slip under it
        u = clamp((t - FRAME_DRAW[0]) / (FRAME_DRAW[1] - FRAME_DRAW[0]))
        if u > 0:
            fr = b['frame']
            per = 2 * (fr.width() + fr.height())
            p = skia.Path()
            p.addRect(fr)
            meas = skia.PathMeasure(p, False)
            seg = skia.Path()
            meas.getSegment(0, per * ss(u), seg, True)
            ch = _stroke(skia.Color4f(0.0, 0.0, 0.0, 0.45) if through else skia.Color4f(0.92, 0.90, 0.84, 0.95), 3.2)
            ch.setPathEffect(skia.DashPathEffect.Make([16.0, 11.0], 0))
            c.drawPath(seg, ch)
        if t >= FRAME_SLIP[0]:
            v = eout(clamp((t - FRAME_SLIP[0]) / (FRAME_SLIP[1] - FRAME_SLIP[0])), 3.0)
            fx, fy, fw, fh = FRAME
            self._slip(c, fx + 260 * (1 - v), fy + fh / 2 + 52, -2.0 + 6 * (1 - v), 300.0, 62.0, through,
                       [(b['fslip1'], (36, 34, 33)), (b['fslip2'], (60, 56, 52))], ledger=False)

        # the envelope of savings, and the interest that is offered and taken away
        ex, ey, ed = ENV
        c.save()
        c.translate(ex, ey)
        c.rotate(ed)
        r = skia.Rect.MakeLTRB(-95, -60, 95, 60)
        c.drawRect(r.makeOffset(5, 8), _soft(skia.Color4f(0, 0, 0, 0.4), 8))
        c.drawRect(r, kit.paper((_e(0.060), _e(0.040), _e(0.020)), 300, None, 0.5) if through else kit.paper((rd.KRAFT[0] / 255, rd.KRAFT[1] / 255, rd.KRAFT[2] / 255), 300, None, 0.6))
        flap = skia.Path()
        flap.moveTo(-95, -60)
        flap.lineTo(0, 4)
        flap.lineTo(95, -60)
        c.drawPath(flap, _stroke(skia.Color4f(0, 0, 0, 0.5 if through else 0.35), 1.6))
        c.drawPath(b['env_word'], _fill(skia.Color4f(0, 0, 0, 0.8)) if through else _fill(_b4((52, 36, 22), 0.9)))
        c.restore()
        if INTEREST[0] <= t < INTEREST[3]:
            if t < INTEREST[1]:
                v = eout((t - INTEREST[0]) / (INTEREST[1] - INTEREST[0]), 3.0)
                off = 300 * (1 - v)
            elif t < INTEREST[2]:
                off = 0.0
            else:
                off = 340 * ein((t - INTEREST[2]) / (INTEREST[3] - INTEREST[2]), 2.0)
            cx, cy = ex + 128 + off, ey + 20 - 0.2 * off
            c.save()
            c.translate(cx, cy)
            c.scale(1.35, 1.35)
            c.drawCircle(4, 6, 34, _soft(skia.Color4f(0, 0, 0, 0.4), 6))
            c.drawCircle(0, 0, 34, kit.paper((_e(0.13), _e(0.11), _e(0.05)), 200, None, 0.5) if through else kit.paper((0.86, 0.72, 0.40), 200, None, 0.5))
            inkp = _fill(skia.Color4f(0, 0, 0, 0.8)) if through else _fill(_b4((70, 48, 16), 0.95))
            c.drawPath(b['int_plus'], inkp)
            c.drawPath(b['int_word'], inkp)
            c.restore()

        # the price tag of the opening, its slice beside it
        tx, ty, td, tsz = TAG
        fa, fy_, _ = self.flutter(t, 0.7, PIN_TAG)
        self._tag(c, tx + fy_, ty, td + fa, tsz, through, slice_=False)
        sx_, sy_, sd_, _ = SLICE
        fa2, fy2, _ = self.flutter(t, 2.1, PIN_TAG)
        self._tag(c, sx_ + fy2 * 0.6, sy_, sd_ + fa2 * 1.3, tsz, through, slice_=True)

        # the pay slips: three from one home, sliding together
        self._slips(c, t, through)

        # the dial
        if t >= DIAL_IN[0]:
            v = eout(clamp((t - DIAL_IN[0]) / (DIAL_IN[1] - DIAL_IN[0])), 2.6)
            dx, dy, dd = -330 * (1 - v), -260 * (1 - v), -14 * (1 - v)
            c.save()
            c.translate(dx, dy)
            c.rotate(dd)
            c.drawCircle(6, 10, R + 4, _soft(skia.Color4f(0, 0, 0, 0.5), 12))
            if through:
                c.drawCircle(0, 0, R, kit.paper((_e(0.62), _e(0.55), _e(0.44)), 360, None, 0.35))       # backlit paper: it glows
                ink = _fill(skia.Color4f(0, 0, 0, 0.9))
            else:
                c.drawCircle(0, 0, R, kit.paper((rd.LEDGER[0] / 255, rd.LEDGER[1] / 255, rd.LEDGER[2] / 255), 360, None, 0.45))
                ink = _fill(_b4((40, 36, 32), 0.95))
            c.drawCircle(0, 0, R - 4, _stroke(ink.getColor4f(), 2.2))
            c.drawPath(b['ticks_major'], _stroke(ink.getColor4f(), 2.6))
            c.drawPath(b['ticks_minor'], _stroke(ink.getColor4f(), 1.2))
            c.drawPath(b['nums'], ink)
            c.drawPath(b['name'], ink)
            c.drawPath(b['unit'], ink)
            if t >= STAMP[1]:
                c.save()
                c.translate(0, 128)
                c.rotate(-5)
                c.scale(0.80, 0.80)
                inkc = skia.Color4f(0.34, 0.02, 0.0, 0.92) if through else _b4(rd.VERMILION, 0.92)
                c.saveLayer(None, None)
                c.drawPath(b['tag']['stamp_frame'], _fill(inkc))
                c.drawPath(b['tag']['stamp_word'], _fill(inkc))
                c.drawPath(b['tag']['stamp_gaps'], _fill(skia.Color4f(1, 1, 1, 1), skia.BlendMode.kDstOut))
                c.restore()
                c.restore()
            # the hand: black card on a brass rivet
            c.save()
            c.rotate(self.hand_angle(t))
            hs = skia.Path()
            b['hand'].offset(3, 5, hs)
            c.drawPath(hs, _soft(skia.Color4f(0, 0, 0, 0.35), 3))
            c.drawPath(b['hand'], _fill(skia.Color4f(0, 0, 0, 1)) if through else kit.card_paint())
            c.restore()
            c.drawCircle(0, 0, 11, _fill(skia.Color4f(0, 0, 0, 1)) if through else _fill(_b4((176, 140, 74))))
            if not through:
                c.drawCircle(-2.5, -2.5, 4, _fill(_b4((236, 214, 150), 0.9)))
            c.restore()

    def _slip(self, c, x, y, d, w, h, through, lines, ledger=True):
        kit = self.kit
        c.save()
        c.translate(x, y)
        c.rotate(d)
        r = skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2)
        c.drawRect(r.makeOffset(4, 7), _soft(skia.Color4f(0, 0, 0, 0.4), 7))
        if through:
            c.drawRect(r, kit.paper((_e(0.10), _e(0.085), _e(0.06)), 300, None, 0.5))
        else:
            col = rd.LEDGER if ledger else rd.CARD
            c.drawRect(r, kit.paper((col[0] / 255, col[1] / 255, col[2] / 255), 300, None, 0.45))
        for p, colr in lines:
            c.drawPath(p, _fill(skia.Color4f(0, 0, 0, 0.8)) if through else _fill(_b4(colr, 0.95)))
        c.restore()

    def _tag(self, c, x, y, d, sz, through, slice_):
        kit, tb = self.kit, self.b['tag']
        c.save()
        c.translate(x, y)
        c.rotate(d)
        c.scale(sz, sz)
        paper = kit.paper((_e(0.110), _e(0.090), _e(0.060)), 300, None, 0.5) if through else kit.paper((rd.LEDGER[0] / 255, rd.LEDGER[1] / 255, rd.LEDGER[2] / 255), 300, None, 0.45)
        ink = _fill(skia.Color4f(0, 0, 0, 0.82)) if through else _fill(_b4(rd.GRAPHITE, 0.95))
        if slice_:
            c.translate(-(tb['xc'] + ts.TAG_W / 2) / 2, 0)
            sh = skia.Path()
            tb['slice'].offset(4, 6, sh)
            c.drawPath(sh, _soft(skia.Color4f(0, 0, 0, 0.4), 6))
            c.drawPath(tb['slice'], paper)
            c.drawPath(tb['stub'], ink)
        else:
            sh = skia.Path()
            tb['body'].offset(4, 6, sh)
            c.drawPath(sh, _soft(skia.Color4f(0, 0, 0, 0.4), 6))
            c.drawPath(tb['body'], paper)
            c.drawPath(tb['price'], ink)
            c.drawPath(tb['house'], ink)
            dash = _stroke(skia.Color4f(0, 0, 0, 0.55) if through else _b4(rd.GRAPHITE, 0.55), 1.1)
            dash.setPathEffect(skia.DashPathEffect.Make([4.0, 4.0], 0))
            for i in range(1, 4):
                xi = -ts.TAG_W / 2 + ts.TAG_W * i / 5
                c.drawLine(xi, -ts.TAG_H / 2 + 6, xi, ts.TAG_H / 2 - 6, dash)
            c.save()
            c.translate(-14.0, 30.0)
            c.rotate(-5.0)
            c.scale(0.86, 0.86)
            inkc = skia.Color4f(0.34, 0.02, 0.0, 0.92) if through else _b4(rd.VERMILION, 0.90)
            c.saveLayer(None, None)
            c.drawPath(tb['stamp_frame'], _fill(inkc))
            c.drawPath(tb['stamp_word'], _fill(inkc))
            c.drawPath(tb['stamp_gaps'], _fill(skia.Color4f(1, 1, 1, 1), skia.BlendMode.kDstOut))
            c.restore()
            c.restore()
        c.restore()

    def slip_pose(self, i, t):
        """(x, y, turn) of pay slip i."""
        L = SLIP_L
        total = sum(L) + 2 * 3.0
        x0 = STRIP[0] - total / 2
        xs = [x0 + L[0] / 2, x0 + L[0] + 3 + L[1] / 2, x0 + L[0] + L[1] + 6 + L[2] / 2]
        spread = [(-70, -120, -14), (40, 110, 11), (120, -40, -8)]       # where each rests before they are pushed together
        start = [(-60, -700, -30), (300, 520, 25), (700, -60, -20)]      # where each comes from
        a, b = SLIPS[i]
        if t < a:
            return None
        v = eout(clamp((t - a) / (b - a)), 3.0)
        j = ss(clamp((t - JOIN[0]) / (JOIN[1] - JOIN[0])))
        sx, sy, sd = [lerp(s0, s1, v) for s0, s1 in zip(start[i], spread[i])]
        x = xs[i] + sx * (1 - j)
        y = STRIP[1] + sy * (1 - j)
        d = STRIP[2] + sd * (1 - j)
        if j >= 1.0:
            fa, fy, _ = self.flutter(t, 4.0, PIN_PAY)
            d += 0.6 * fa
            y += 0.4 * fy
        return x, y, d

    def _slips(self, c, t, through):
        kit, b = self.kit, self.b
        for i in range(3):
            p = self.slip_pose(i, t)
            if p is None:
                continue
            x, y, d = p
            L = SLIP_L[i]
            c.save()
            c.translate(x, y)
            c.rotate(d)
            r = skia.Rect.MakeLTRB(-L / 2, -26, L / 2, 26)
            c.drawRect(r.makeOffset(4, 7), _soft(skia.Color4f(0, 0, 0, 0.4), 7))
            c.drawRect(r, kit.paper((_e(0.09), _e(0.10), _e(0.07)), 260, None, 0.5) if through else kit.paper((0.80, 0.86, 0.74), 260, None, 0.5))
            ink = _fill(skia.Color4f(0, 0, 0, 0.8)) if through else _fill(_b4((38, 60, 44), 0.95))
            c.drawPath(b['pay'][i], ink)
            per = _stroke(skia.Color4f(0, 0, 0, 0.4) if through else _b4((38, 60, 44), 0.5), 1.0)
            per.setPathEffect(skia.DashPathEffect.Make([3.0, 3.0], 0))
            c.drawLine(-L / 2 + 58, -22, -L / 2 + 58, 22, per)
            for k in range(3):
                c.drawLine(-L / 2 + 68, -10 + k * 9, L / 2 - 10, -10 + k * 9, _stroke(skia.Color4f(0, 0, 0, 0.25) if through else _b4((38, 60, 44), 0.25), 1.0))
            c.restore()
        if t >= BAND[0]:
            v = eout(clamp((t - BAND[0]) / (BAND[1] - BAND[0])), 3.0)
            fa, fy, _ = self.flutter(t, 4.0, PIN_PAY)
            self._slip(c, STRIP[0] + 10, STRIP[1] + 58 + 200 * (1 - v), STRIP[2] + 0.6 * fa, 236.0, 40.0, through, [(b['band'], (38, 60, 44))])

    # ---- things that stand up from the glass -------------------------------------------------------------------
    def standing(self, cam, t):
        """[(screen path, colour (encoded), through)] for the pins and the stamp, back to front."""
        out = []
        # pins: (where on the table, when pressed, head colour)
        tx, ty, td, tsz = TAG
        a = math.radians(td)
        hole = (-ts.TAG_W / 2 + 19) * tsz
        pins = [((tx + hole * math.cos(a), ty + hole * math.sin(a)), PIN_TAG, (0.66, 0.12, 0.08)),
                ((STRIP[0] - (sum(SLIP_L) + 6) / 2 + 22, STRIP[1]), PIN_PAY, (0.80, 0.62, 0.22))]
        for (px, py), tp, col in pins:
            if t < tp - 0.28:
                continue
            h = 140.0 * ein(clamp((tp - t) / 0.28), 1.6) if t < tp else 0.0
            # the needle, then the head: a short cylinder seen from the side, its top an ellipse
            base = cam.proj(px, py, h)
            top = cam.proj(px, py, h + 12)
            needle = skia.Path()
            nb = cam.proj(px, py, max(0.0, h - 14))
            needle.moveTo(nb[0], nb[1])
            needle.lineTo(base[0], base[1])
            out.append((needle, (0.55, 0.55, 0.55), 'stroke'))
            hp = skia.Path()
            pts = []
            for k in range(24):
                th = 2 * math.pi * k / 24
                pts.append(cam.proj(px + 17 * math.cos(th), py + 17 * math.sin(th), h + 6))
            for k in range(24):
                th = 2 * math.pi * (23 - k) / 24
                pts.append(cam.proj(px + 20 * math.cos(th), py + 20 * math.sin(th), h + 24))
            hull = _hull([(p[0], p[1]) for p in pts])
            for k, (x, y) in enumerate(hull):
                hp.moveTo(x, y) if k == 0 else hp.lineTo(x, y)
            hp.close()
            out.append((hp, col, 'fill'))
            cap = skia.Path()
            for k in range(24):
                th = 2 * math.pi * k / 24
                q = cam.proj(px + 20 * math.cos(th), py + 20 * math.sin(th), h + 24)
                cap.moveTo(q[0], q[1]) if k == 0 else cap.lineTo(q[0], q[1])
            cap.close()
            out.append((cap, tuple(min(1.0, v * 1.45 + 0.08) for v in col), 'fill'))
        # the stamp, coming down on the dial
        if STAMP[0] <= t < STAMP[3]:
            d_, c_, l_, g_ = STAMP
            if t < c_:
                h = 150.0 * (1.0 - eout((t - d_) / (c_ - d_), 2.0))
            elif t < l_:
                h = 0.0
            else:
                h = 190.0 * ein((t - l_) / (g_ - l_), 1.8)
            cx, cy = 0.0, 128.0
            for (w2, d2, z0, z1, col) in ((56, 24, h + 2, h + 22, (0.20, 0.13, 0.08)), (9, 9, h + 22, h + 62, (0.30, 0.20, 0.11)), (20, 20, h + 62, h + 88, (0.36, 0.24, 0.13))):
                pts = [cam.proj(cx + sx * w2, cy + sy * d2, z) for sx in (-1, 1) for sy in (-1, 1) for z in (z0, z1)]
                hull = _hull([(p[0], p[1]) for p in pts])
                pp = skia.Path()
                for k, (x, y) in enumerate(hull):
                    pp.moveTo(x, y) if k == 0 else pp.lineTo(x, y)
                pp.close()
                out.append((pp, col, 'fill'))
                # its top catches the light from above; the face towards the lens is a little lighter than the sides
                top = [cam.proj(cx + sx * w2, cy + sy * d2, z1) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                tp = skia.Path()
                for k, q in enumerate(top):
                    tp.moveTo(q[0], q[1]) if k == 0 else tp.lineTo(q[0], q[1])
                tp.close()
                out.append((tp, tuple(min(1.0, v * 1.9 + 0.05) for v in col), 'fill'))
                fr = [cam.proj(cx + sx * w2, cy + d2, z) for sx, z in ((-1, z0), (1, z0), (1, z1), (-1, z1))]
                fp = skia.Path()
                for k, q in enumerate(fr):
                    fp.moveTo(q[0], q[1]) if k == 0 else fp.lineTo(q[0], q[1])
                fp.close()
                out.append((fp, tuple(v * 1.3 for v in col), 'fill'))
        return out

    # ---- one frame ------------------------------------------------------------------------------------------------
    def light(self, t):
        kit, W, H = self.kit, self.W, self.H
        eye, target, lens = cam_at(t)
        cam = Cam(W, H, eye, target, lens)
        M = cam.matrix()
        stand = self.standing(cam, t)
        surfaces = []
        for through, surf in ((True, kit.sT), (False, kit.sC)):
            c = surf.getCanvas()
            c.resetMatrix()
            c.clear(skia.ColorWHITE if through else skia.ColorBLACK)
            c.setMatrix(M)
            self.draw_table(c, t, through)
            c.resetMatrix()
            for path, col, kind in stand:
                if kind == 'stroke':
                    p = _stroke(skia.Color4f(0, 0, 0, 1) if through else skia.Color4f(*col, 1), max(1.2, 1.8 * W / 1920))
                else:
                    p = _fill(skia.Color4f(0, 0, 0, 1) if through else skia.Color4f(*col, 1))
                c.drawPath(path, p)
            surfaces.append(ts._read(surf))
        T, C = surfaces
        X, Y, Z, far = cam.plane(1)
        r = np.hypot(X - 20.0, (Y - 40.0) * 1.15)
        fall = 1.0 / (1.0 + (r / 560.0) ** 4) ** 0.85
        fall[far] = 0.0
        # the lamp is never quite steady until the pins go in
        steady = 1.0 - ramp(t, PIN_PAY, PIN_PAY + 0.3)
        v = 1.0 + steady * (0.012 * math.sin(2 * math.pi * 7.3 * t) + 0.007 * math.sin(2 * math.pi * 17.9 * t + 0.4))
        dark = 1.0 - ss((t - DARK[0]) / (DARK[1] - DARK[0]))
        tick_glow = 1.0 + 0.10 * math.exp(-max(0.0, t - TICK) / 0.25) * (t >= TICK)
        L = T * (fall[..., None] * np.asarray(LAMP, np.float32) * np.float32(0.72 * v * dark * tick_glow))
        # the light from above rakes in from the left
        rake = (0.30 + 0.30 * np.clip((X + 900.0) / 1800.0, 0, 1) * (1 - np.clip((X - 600) / 900, 0, 1)))
        rake = np.where(far, 0.08, rake).astype(np.float32)
        L += C * (rake[..., None] * np.asarray(AMB, np.float32) * np.float32(0.62 * dark))
        # the room behind: a faint warm haze where the lens sees past the table
        if far.any():
            yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
            L += (far * (0.010 + 0.012 * (1 - yy)))[..., None] * np.asarray((1.0, 0.8, 0.6), np.float32) * np.float32(dark)
        self._Z, self._focus = Z, self._focus_dist(cam, target)
        return L

    def _focus_dist(self, cam, target):
        d = np.array((target[0], target[1], 0.0)) - cam.E
        return float(d @ cam.f)

    def frame(self, f):
        t = f / FPS
        L = self.light(t)
        self.st.bloom(L, 0.60, 0.80)
        img = self.st.develop(L, frame=f, grain=0.014, exposure=1.55)
        return self.dof(img)

    def dof(self, img):
        """Shallow focus: blur grows with the distance in front of or behind the focused plane."""
        Z, fz = self._Z, self._focus
        coc = np.abs(1.0 / np.maximum(Z, 1.0) - 1.0 / fz) * fz          # 0 at focus
        k = self.W / 1920.0
        s1 = np.clip(coc / 0.35, 0, 1)
        s2 = np.clip((coc - 0.35) / 0.65, 0, 1)
        im = Image.fromarray(img)
        b1 = np.asarray(im.filter(ImageFilter.GaussianBlur(3.0 * k)), np.float32)
        b2 = np.asarray(im.filter(ImageFilter.GaussianBlur(9.0 * k)), np.float32)
        a = img.astype(np.float32)
        out = a + (b1 - a) * s1[..., None]
        out = out + (b2 - out) * s2[..., None]
        return (out + 0.5).astype(np.uint8)


def _hull(pts):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))
    if len(pts) < 3:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]


if __name__ == '__main__':
    import time
    if sys.argv[1] == 'still':
        W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1920, 1080)
        ck = Clock(W, H)
        for tt in [float(v) for v in sys.argv[2].split(',')]:
            t0 = time.time()
            Image.fromarray(ck.frame(int(round(tt * FPS)))).save(sys.argv[3].replace('%', '%05.2f' % tt), quality=90)
            print('t=%.2f %.2f s' % (tt, time.time() - t0), flush=True)
