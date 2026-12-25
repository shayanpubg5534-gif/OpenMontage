"""Chapter 1 on the low light table (builder C): every low-table beat of chapter 1.

    film frames 2546-3474   84.87 to 115.91 s   1970 in gold, 2025 in teal: houses and their price tags, pay strips,
                                                the tenth torn into the savings envelope, the clock's sectors
    film frames 4268-5118  142.26 to 170.61 s   the ingredients that push the price up (lumber, land, buyers), then
                                                bundles of pay: 2.7 years in 1970, 4.8 in 2025
    film frames 6095-6625  203.18 to 220.87 s   amber 1981: a third stack between them, 3.6; the chapter two card

r2 (Dec 20): the camera travels low along the ingredients as each is named, each with its index tab standing up on its
word, and the buyers are a queue of five dark figures with lit edges; on "In years of pay" a cut to the house, its price
and the first bundle (no empty glass), and a heading card stands behind the stacks: HOME PRICE IN YEARS OF HOUSEHOLD
INCOME, one bundle = one year of median household income, so the stacks cannot be read as the down-payment clock. Amber
and 1981's blank tab come into the empty middle place on "early eighties"; its stack lands on "3.6".

It continues the clock shot (opening/clock.py) on the same glass, from that shot's camera. The table, the glass,
paper, brass and the lens are opening/craft.py's (craft.LowTable). Table units are millimetres, y runs towards the
viewer, z up. One scale for every price and every income on the table: 1 mm of paper is $100.

Labels are split-flap tabs standing on the glass: a tab is blank until its number is spoken, then its rows (the
figure and the year with it) flip together in six frames and land on the word (rule 4).

    lowtable.py still T[,T...] OUT_%.jpg [W H]
"""
import math
import os
import sys

import numpy as np
import skia
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
OPEN = os.path.join(PROD, 'opening')
for _p in (PROD, OPEN):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import table_shots as ts                   # noqa: E402
import craft                               # noqa: E402
import clock as ck                         # noqa: E402
import lightbox as lb                      # noqa: E402
import rd                                  # noqa: E402
import common                              # noqa: E402

FPS = common.FPS
RANGES = [(2546, 3476), (4268, 5117), (6095, 6625)]          # film frames, inclusive
ss, ramp, lerp, clamp, eout, ein = lb.ss, lb.ramp, lb.lerp, lb.clamp, lb.eout, lb.ein
_e = ts._e
F_CUT, F_FIG, F_LABB = ts.F_CUT, ts.F_FIG, ts.F_LABB
GLASS = ck.GLASS
R = ck.R
lin4, fill, stroke, soft = craft.lin4, craft.fill, craft.stroke, craft.soft

ERA = craft.ERA
AMB = {'neutral': (1.00, 0.86, 0.66), '1970': (1.00, 0.82, 0.56), '1981': (1.00, 0.72, 0.46), '2025': (0.70, 0.90, 0.92)}
ACCENT = {'1970': (0.62, 0.42, 0.06), '1981': (0.70, 0.26, 0.04), '2025': (0.03, 0.42, 0.44)}       # linear, the tabs' era rule
GEL = {'1970': (1.00, 0.80, 0.42), '1981': (1.00, 0.66, 0.36), '2025': (0.50, 0.92, 0.92)}          # encoded, what a gel lets through
DOT = ' \u00b7 '

# ---- times (film seconds, from the locked narration) -------------------------------------------------------------------
DIP70 = 84.87                    # "In 1970": the lamp dips and comes back gold
HOUSES_IN = 87.15                # "median new home": five paper houses, in order of price
TAG70 = 89.25                    # "$23,000"
STRIPS_IN = 91.89                # "household": five pay strips, in order of length
PIN70 = 93.20                    # the median strip is pinned
PAY70 = 93.45                    # "9,000"
TEAR = 95.90                     # "tenth": the tenth tears off
INTO_ENV = (96.05, 96.70)        # and slides into the savings envelope
SWEEP70 = (97.25, 98.62)         # the hand steps out the years; "5.4" lands
DIP25 = 100.95                   # "In 2025": the lamp dips and comes back teal
RECEIPT = (104.55, 105.45)       # the median's tag unrolls towards the lens; "$417,000"
GROW25 = (109.55, 110.65)        # the pay strip grows; "87,000"
SWEEP25 = (112.55, 113.50)       # the teal sector; "nine"
# finishing pass (Dec 20): on "income" the 2025 pay strip lights gold, the opening's light for income (opening/median.py
# GOLD10), so the short income strip stands apart from the lit glass and from the white receipt; once it has grown, its
# length is stepped out along the receipt in gold: four whole lengths, and the receipt runs on about 0.8 of a fifth
INCOME25 = 109.21                # "income"
GOLD_INC = (1.00, 0.70, 0.34)    # linear, opening/median.py GOLD10: the glow around it
GOLD_DEEP = (1.00, 0.52, 0.13)   # the strip itself, deeper so it stays gold (not cream) after the film's tone curve
GOLD_LEVEL = 0.46
PAPER_TAB = np.asarray((1.00, 0.93, 0.76))    # finishing pass: the stacks' cream tabs (linear)
TICKS25 = (111.00, 111.22, 111.44, 111.66)

BUILD, LAND, BUYERS = 146.16, 147.34, 149.58
LIFTS = (153.71, 154.17, 154.45)         # "push the price up": a notch for each
CLIPS = (155.70, 156.05, 156.45)         # "comes back to each": index tabs clipped to the edge
STACK70 = 161.04                         # "2.7"
STACK25 = 166.52                         # "4.8"
LAMP81 = 210.37                          # "In 1981"
STACK81 = 214.85                         # "3.6"
CARD2 = (217.61, 220.87)

# ---- places on the glass (mm) ------------------------------------------------------------------------------------
HOUSES = [(-720.0, 140.0, 78.0), (-600.0, 180.0, 88.0), (-480.0, 230.0, 100.0), (-360.0, 290.0, 112.0), (-240.0, 370.0, 126.0)]   # x, tag length, width
HOUSE_Y = -360.0
TAG_Y0 = -300.0                  # where the tags start, in front of the houses
STRIPS = [(240.0, 50.0), (320.0, 70.0), (400.0, 88.0), (480.0, 115.0), (560.0, 150.0)]   # x, length (mm = $100)
STRIP_Y0 = -420.0
STRIP_W = 30.0
MED = 2
ENVELOPE = (690.0, -215.0, -6.0)
TAB_HOUSE = (-480.0, -55.0, 0.0)            # stands where the median's tag ends; the 2025 receipt runs under its foot
TAB_PAY70 = (400.0, -185.0, 0.0)
TAB_REC25 = (-650.0, 180.0, 0.0)          # beside the receipt, facing the reveal (r2: lower, clear of the corner note)
TAB_X25 = -175.0                          # r2: the comparison's two tabs stand just beyond the strips, each ending where its strip ends
TAB_READ = (430.0, 30.0, 62.0)          # the clock's reading, beside the dial where the eye already is
STRIP25_X = -320.0                        # in 2025 the pay strip lies beside the receipt
STRIP25_Y0 = TAG_Y0                       # r2: and starts on the receipt's own line (r1: 120 mm behind it, at STRIP_Y0)

HOUSE2 = (-420.0, -210.0)        # the house of the ingredients and of the bundles
POST = (-255.0, -175.0)
NOTCH = (150.0, 40.0)            # the post's first peg, and the step between pegs
# r2 (Dec 20): the three ingredients come forward to the front edge, each with its index tab in front of it, and stand up on
# their own words; the buyers are a queue of five dark figures, bigger, heading for the house (r1: three small grey ones)
LUMBER = (-560.0, 372.0, 6.0)
PARCEL = (-250.0, 392.0, -4.0)
BUYERS_AT = [(62.0, 440.0, 8.0, 138.0), (24.0, 384.0, 2.0, 128.0), (-14.0, 328.0, -4.0, 142.0),
             (-52.0, 272.0, 6.0, 124.0), (-90.0, 216.0, -6.0, 134.0)]       # x, y, turn, height: front of the queue first
INDEX = [('COST TO BUILD', -560.0), ('LAND', -250.0), ('BUYERS', 40.0)]
INDEX_UP = (BUILD, LAND, BUYERS)          # r2: each tab stands up as its ingredient is named; the clips come on "each"
COMPETE = 150.32                          # "competing": the queue presses forward
STACKS = {'1970': (-60.0, -280.0, 2.7, STACK70), '1981': (160.0, -280.0, 3.6, STACK81), '2025': (380.0, -280.0, 4.8, STACK25)}
BUNDLE = (150.0, 70.0, 45.0)     # one year of household income: footprint and height
FIRST_PAY = 157.90               # r2: the first bundle falls straight after the cut and lands on "of pay": the first year of 1970
HEAD = (160.0, -500.0)           # r2: the stacks' heading card, standing behind them, tall enough to read over the 4.8 stack
HEAD_UP = (158.30, 158.80)       # it stands up after the first bundle, before "the median new home"
EIGHTIES = 204.74                # r2: "early eighties": amber comes into the empty place and its tab stands up blank
CARD2_AT = (350.0, 262.0, -2.0)
GOODS_OFF = 157.58               # cut to the stacks: the lumber, the land, the buyers and the index tabs are left behind


# the 2025 comparison (f3): weights that are exactly 0 outside 103.5..112.52 s
# r2 (Dec 20): the side view is wide and high enough to hold both strips whole, the whole $417,000 receipt to its end on
# the desk, with the house standing at their common start; it holds until a cut to the clock on "The clock reads". r1 lifted
# the house out of frame for a closer side view in which the receipt ran off the edge, and opened on empty glass.
SIDE = (107.95, 109.20, 112.50, 112.52)      # the side view: the bands widen as the camera goes round; the cut ends it
POOL = (103.50, 104.50, 112.50, 112.52)      # the warm pool of lamp light on the desk beyond the glass
POOL_RGB = (1.00, 0.70, 0.40)                # a warm desk lamp (linear)
DESK = (-2400.0, -2000.0, 2600.0, 4600.0)    # the desk the light table stands on (mm); long enough for the whole receipt


def _win(t, w):
    """0 before w[0], up to 1 by w[1], 1 until w[2], back to 0 by w[3]; exactly 0 outside (w[0], w[3])."""
    a, b, c_, d = w
    if t <= a or t >= d:
        return 0.0
    if t < b:
        return ss((t - a) / (b - a))
    if t > c_:
        return 1.0 - ss((t - c_) / (d - c_))
    return 1.0


def _clip_front(poly, cam, near=150.0):
    """The part of a polygon on the table that lies at least `near` mm in front of the lens (Sutherland-Hodgman)."""
    E, f = np.asarray(cam.E, float), np.asarray(cam.f, float)
    k = float(f @ E) + near

    def dist(p):
        return f[0] * p[0] + f[1] * p[1] - k
    out = []
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        dp, dq = dist(p), dist(q)
        if dp >= 0:
            out.append(p)
        if (dp >= 0) != (dq >= 0):
            u = dp / (dp - dq)
            out.append((p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])))
    return out


def _lifted(make, cam, z, *args, **kw):
    """An Item made by `make`, lifted z mm off the glass: drawn from a camera lowered by z, its shadow fading."""
    low = craft.Cam(cam.W, cam.H, np.asarray(cam.E, float) - np.array((0.0, 0.0, z)), cam.r, cam.u, cam.f, cam.F, cy=cam.cy)
    it = make(low, *args, **kw)
    a = clamp(1.0 - z / 160.0)

    def shadow(c, through):
        if a > 0.01 and it.shadow is not None:
            c.saveLayer(None, fill(skia.Color4f(0, 0, 0, a)))
            it.shadow(c, through)
            c.restore()
    return craft.Item(it.key, lambda c, cam_, light: it.draw(c, low, light),
                      (lambda c, cam_, code: it.depth(c, low, code)) if it.depth is not None else None, shadow)


def _ease_spring(u, k=0.18):
    """0 -> 1 with a small overshoot, for a hand that steps."""
    if u <= 0:
        return 0.0
    if u >= 1:
        return 1.0
    return 1.0 - math.exp(-5.0 * u) * math.cos(9.0 * u) * (1 - u)


def dip(t, t0):
    """The lamp going down and coming back: 1 at rest, 0 dark. Four frames down, two dark, then warming up."""
    a, b, c_ = t0 + 4 / 30.0, t0 + 6 / 30.0, t0 + 0.62
    if t < t0:
        return 1.0
    if t < a:
        return 1.0 - ss((t - t0) / (a - t0))
    if t < b:
        return 0.0
    if t < c_:
        u = (t - b) / (c_ - b)
        return u ** 1.6 * (1.0 + 0.10 * math.sin(u * 14.0) * (1 - u))
    return 1.0


def sweep(t, t0, t1, years):
    """Years shown by the hand: it steps one year at a time from t0, the last part lands at t1."""
    n = int(years)
    frac = years - n
    if t <= t0:
        return 0.0
    if t >= t1:
        return years
    steps = n + (1 if frac > 1e-6 else 0)
    dt = (t1 - t0) / steps
    k = min(steps - 1, int((t - t0) / dt))
    u = (t - (t0 + k * dt)) / min(dt, 0.14)
    size = 1.0 if k < n else frac
    base = float(k)
    return base + size * _ease_spring(clamp(u))


def tick_times(t0, t1, years):
    n = int(years)
    steps = n + (1 if years - n > 1e-6 else 0)
    dt = (t1 - t0) / steps
    return [t0 + k * dt for k in range(steps)]


# =====================================================================================================================
# Split-flap tabs
# =====================================================================================================================
class Tab:
    """A split-flap tab standing on the glass, leaning back. rows: [(text, cap mm, font, weight, track)].
    Blank from `appear` until six frames before `land`, when every row flips at once and lands on `land`."""

    def __init__(self, kit, rows, at, era, appear, land, gone=1e9, lean=24.0, fold=1e9, paper=False, slide=None, glow=False, known=False):
        self.known = known                                          # Dec 24: what the figure is and its year are printed from the start; only the figure waits
        self.at, self.era, self.appear, self.land, self.lean, self.fold = at, era, appear, land, lean, fold
        self.slide = slide                                          # (t0, t1, dx, dy): drawn off the glass, out of shot
        self.paper = paper                                          # finishing pass: cream card, dark ink (the stacks' tabs)
        self.glow = glow                                            # Dec 21: lit from the glass below (the stacks' tabs only)
        self.gone = min(gone, fold + 0.6)                           # once laid down, it is taken off the table out of shot
        self.rows = []
        pad = 9.0
        widths = []
        for (s, cap, font, wght, track) in rows:
            _, w = kit.text(s, 0, 0, cap, font, wght, 'l', track)
            widths.append(w)
        self.w = max(widths) + 2 * pad + 6.0
        y = 7.0
        for (s, cap, font, wght, track), w in zip(rows, widths):
            rh = cap * 1.62
            p, _ = kit.text(s, self.w / 2, y + rh / 2 + cap / 2, cap, font, wght, 'c', track)
            self.rows.append((p, (pad, y, self.w - pad, y + rh), cap))
            y += rh + 4.0
        self.h = y + 4.0

    def basis(self, t):
        x, y, d = self.at
        if self.slide is not None:
            t0, t1, dx, dy = self.slide
            k = ein(clamp((t - t0) / (t1 - t0)), 2.2)
            x, y = x + dx * k, y + dy * k
        a = math.radians(d)
        U = np.array((math.cos(a), math.sin(a), 0.0))
        back = np.array((math.sin(a), -math.cos(a), 0.0))
        st = eout(clamp((t - self.appear) / 0.30), 2.4)           # it is stood up as it arrives
        fd = ein(clamp((t - self.fold) / 0.32), 2.0)                # and laid face down once its moment has passed
        lean = math.radians(lerp(lerp(84.0, self.lean, st), -86.0, fd))
        up = np.array((0.0, 0.0, 1.0)) * math.cos(lean) + back * math.sin(lean)
        base = np.array((x, y, 0.0))
        O = base + up * self.h - U * self.w / 2
        N = -back * math.cos(lean) + np.array((0.0, 0.0, 1.0)) * math.sin(lean)
        return O, U, -up, N, base

    def flip(self, t):
        """0 blank .. 1 landed."""
        return clamp((t - (self.land - 6 / 30.0)) / (6 / 30.0))

    def live(self, t):
        return self.appear <= t < self.gone

    def item(self, cam, t):
        if not self.live(t):
            return None
        O, U, V, N, base = self.basis(t)
        M = cam.plane_matrix(O, U, V)
        centre = O + U * self.w / 2 + V * self.h / 2
        u = self.flip(t)
        w, h = self.w, self.h
        era = self.era
        paper = self.paper

        def draw(c, cam, light):
            front = _visible(cam, centre, N)
            irr, _ = craft.shade(craft.Mat('matte', (1.0, 1.0, 1.0)), centre[None, :], (N if front else -N)[None, :], cam.E, light)
            k = np.clip(irr[0], 0.05, 3.0)
            if self.glow and front:                                    # Dec 21: the stacks' cream tabs catch the light table's glow
                k = np.maximum(k, 0.82)                                # from below, so they never read as dark plates
            kk = float(np.mean(k))
            c.save()
            c.setMatrix(M)
            body = craft.rect_path(0, 0, w, h, 3.5)
            if not front:                                              # its back: plain card
                c.drawPath(body, fill(lin4(*(0.030 * k))))
                c.drawPath(body, stroke(lin4(*(np.asarray((0.94, 0.70, 0.34)) * 0.30 * k)), 1.1))
                c.restore()
                return
            g = skia.Paint(AntiAlias=True)
            if paper:
                g.setShader(skia.GradientShader.MakeLinear([(0, 0), (0, h)], [lin4(*(PAPER_TAB * k)), lin4(*(PAPER_TAB * 0.86 * k))]))
            else:
                g.setShader(skia.GradientShader.MakeLinear([(0, 0), (0, h)], [lin4(*(0.060 * k)), lin4(*(0.016 * k))]))
            c.drawPath(body, g)
            c.drawRect(skia.Rect.MakeLTRB(3.0, 2.2, w - 3.0, 4.6 if not paper else 5.6), fill(lin4(*(np.asarray(ACCENT[era]) * (0.9 + 0.6 * kk)))))
            for i, (p, (x0, y0, x1, y1), cap) in enumerate(self.rows):
                self._row(c, p, x0, y0, x1, y1, cap, 1.0 if self.known and i else u, k, paper)
            c.drawPath(body, stroke(lin4(*(np.asarray((0.94, 0.70, 0.34)) * 0.35 * k)), 1.1))
            c.restore()

        def depth(c, cam, code):
            c.save()
            c.setMatrix(M)
            c.drawRect(skia.Rect.MakeLTRB(0, 0, w, h), fill(craft.argb4(code)))
            c.restore()

        def shadow(c, through):
            x, y, d = self.at
            if self.slide is not None and self.fold < 1e8:                 # a tab that is laid down and carried off takes its shadow along
                x, y = float(base[0]), float(base[1])
            a = math.radians(d)
            c.save()
            c.translate(x, y)
            c.rotate(d)
            if through:
                c.drawRect(skia.Rect.MakeLTRB(-w / 2, -2.0, w / 2, 1.0), soft(skia.Color4f(0, 0, 0, 0.30), 1.6))
            else:
                lean = math.sin(math.radians(self.lean)) * h
                c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 4, -lean, w / 2 + 10, 6.0), soft(skia.Color4f(0, 0, 0, 0.36), 9.0))
                c.drawRect(skia.Rect.MakeLTRB(-w / 2, -2.0, w / 2, 2.0), soft(skia.Color4f(0, 0, 0, 0.55), 1.2))
            c.restore()
        return craft.Item(float(np.linalg.norm(centre - cam.E)), draw, depth, shadow)

    @staticmethod
    def _row(c, p, x0, y0, x1, y1, cap, u, k, paper=False):
        ym = (y0 + y1) / 2
        base = PAPER_TAB * 0.93 if paper else np.full(3, 0.030)
        flap = lin4(*(base * k))
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fill(flap))
        cw = cap * 0.78
        n = max(1, int((x1 - x0) / cw)) if not paper else 1        # a paper card has no slats
        gap = stroke(skia.Color4f(0, 0, 0, 0.85), 0.7)
        for i in range(1, n):
            xx = x0 + (x1 - x0) * i / n
            c.drawLine(xx, y0, xx, y1, gap)
        kk = float(np.mean(k))
        lit = np.asarray((0.95, 0.91, 0.80)) * max(0.80, 1.3 * kk) if not paper else np.asarray((0.022, 0.020, 0.018))
        ink = fill(lin4(*np.clip(lit, 0, 1.0)))

        def half(top, scale=1.0, dim=1.0, text=True):
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0, y0 if top else ym, x1, ym if top else y1))
            if scale != 1.0:
                c.translate(0, ym)
                c.scale(1.0, max(scale, 0.02))
                c.translate(0, -ym)
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fill(lin4(*(base * k * dim))))
            if text:
                c.drawPath(p, ink if dim >= 0.999 else fill(lin4(*np.clip(lit * dim, 0, 1.0))))
            c.restore()
        if u >= 1.0:
            half(True)
            half(False)
        elif u > 0.0:
            th = u * math.pi
            half(True, text=True)                                    # the new top, revealed behind the falling flap
            half(False, text=False)                                  # the old bottom: blank
            if th < math.pi / 2:
                half(True, scale=math.cos(th), dim=1.0 - 0.5 * math.sin(th), text=False)    # the old flap falls
            else:
                half(False, scale=-math.cos(th), dim=1.0 - 0.5 * math.sin(th), text=True)   # the new bottom comes down
        if not paper:
            c.drawLine(x0, ym, x1, ym, stroke(skia.Color4f(0, 0, 0, 0.95), 0.9))
            c.drawLine(x0, ym + 0.9, x1, ym + 0.9, stroke(lin4(*(0.10 * k), 0.6), 0.5))


# =====================================================================================================================
# Things made of card that stand on the glass
# =====================================================================================================================
PAPER = craft.Mat('matte', (0.80, 0.76, 0.66))


def _face_rgb(cam, light, P, N, albedo):
    """Card lit by the room, the glass below and the soft light from behind the camera (the room's open side)."""
    rad, _ = craft.shade(craft.Mat('matte', albedo), np.asarray(P, np.float64)[None, :], np.asarray(N, np.float64)[None, :], cam.E, light)
    V = cam.E - np.asarray(P, np.float64)
    V /= np.linalg.norm(V)
    front = max(0.0, float(np.dot(np.asarray(N, np.float64), V)))
    return np.clip(rad[0] + np.asarray(albedo) * light.key_rgb * (0.30 + 0.55 * front), 0, 1.2)


def _face(c, cam, O, U, V, path, rgb, kit, tile=260.0, grain=0.55, edge=0.35, shade_down=0.0, size=None):
    """A flat piece of card at O + a U + b V, drawn with the paper texture; shade_down darkens towards b = 0."""
    c.save()
    c.setMatrix(cam.plane_matrix(O, U, V))
    c.drawPath(path, kit.paper(tuple(craft.enc(float(v)) for v in rgb), tile, None, grain))
    if shade_down and size is not None:
        g = skia.Paint(AntiAlias=True)
        g.setShader(skia.GradientShader.MakeLinear([(0, 0), (0, size)], [skia.Color4f(0, 0, 0, shade_down), skia.Color4f(0, 0, 0, 0)]))
        c.save()
        c.clipPath(path, skia.ClipOp.kIntersect, True)
        c.drawPaint(g)
        c.restore()
    if edge:
        c.drawPath(path, stroke(lin4(*(np.asarray(rgb) * 1.25), edge), 0.9))
    c.restore()


def _visible(cam, P, N):
    return float(np.dot(N, cam.E - np.asarray(P))) > 0


def house_item(cam, x, y, w, kit, t_in=None, t=0.0, albedo=(0.86, 0.80, 0.68), ink=(0.26, 0.20, 0.14), slide=0.0):
    """A folded paper house: gable front, side walls, roof. w: width; its depth and heights follow."""
    d, hw, hr = w * 0.80, w * 0.62, w * 1.02
    x = x - slide
    yf, yb = y + d / 2, y - d / 2
    faces = []
    front = craft.poly([(0, 0), (w, 0), (w, hw), (w / 2, hr), (0, hw)])
    faces.append(((x - w / 2, yf, 0.0), (1, 0, 0), (0, 0, 1), front, (0, 1, 0), 'front'))
    faces.append(((x + w / 2, yb, 0.0), (-1, 0, 0), (0, 0, 1), front, (0, -1, 0), 'back'))
    wall = craft.poly([(0, 0), (d, 0), (d, hw), (0, hw)])
    faces.append(((x + w / 2, yf, 0.0), (0, -1, 0), (0, 0, 1), wall, (1, 0, 0), 'side'))
    faces.append(((x - w / 2, yb, 0.0), (0, 1, 0), (0, 0, 1), wall, (-1, 0, 0), 'side'))
    L = math.hypot(w / 2, hr - hw)
    roof = craft.poly([(0, 0), (d + 8, 0), (d + 8, L + 3), (0, L + 3)])
    vr = np.array((-w / 2, 0, hr - hw)) / L
    vl = np.array((w / 2, 0, hr - hw)) / L
    faces.append(((x + w / 2 + 2, yf + 4, hw), (0, -1, 0), tuple(vr), roof, tuple(np.cross((0, -1, 0), vr) * -1), 'roof'))
    faces.append(((x - w / 2 - 2, yb - 4, hw), (0, 1, 0), tuple(vl), roof, tuple(np.cross((0, 1, 0), vl) * -1), 'roof'))
    door = craft.poly([(w * 0.42, 0), (w * 0.58, 0), (w * 0.58, hw * 0.46), (w * 0.42, hw * 0.46)])
    win = skia.Path()
    for wx in (0.16, 0.66):
        win.addRect(skia.Rect.MakeLTRB(w * wx, hw * 0.56, w * (wx + 0.18), hw * 0.78))
    centre = np.array((x, y, hw / 2))

    def draw(c, cam, light):
        vis = []
        for O, U, V, path, N, kind in faces:
            N = np.asarray(N, np.float64)
            N /= np.linalg.norm(N)
            if not _visible(cam, O, N):
                continue
            vis.append((float(np.linalg.norm(np.asarray(O) - cam.E)), O, U, V, path, N, kind))
        vis.sort(key=lambda v: -v[0])
        for _, O, U, V, path, N, kind in vis:
            P = np.asarray(O) + np.asarray(U) * 20 + np.asarray(V) * 20
            rgb = _face_rgb(cam, light, P, N, albedo if kind != 'roof' else tuple(0.85 * a for a in albedo))
            _face(c, cam, O, U, V, path, rgb, kit, edge=0.5)
            if kind == 'front':
                c.save()
                c.setMatrix(cam.plane_matrix(O, U, V))
                c.drawPath(door, fill(lin4(*(np.asarray(ink) * rgb * 1.2))))
                c.drawPath(win, fill(lin4(*(np.asarray(ink) * rgb * 1.6))))
                c.restore()

    def depth(c, cam, code):
        for O, U, V, path, N, kind in faces:
            c.save()
            c.setMatrix(cam.plane_matrix(O, U, V))
            c.drawPath(path, fill(craft.argb4(code)))
            c.restore()

    def shadow(c, through):
        if through:
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2, yb, x + w / 2, yf), soft(skia.Color4f(0, 0, 0, 0.10), 2.0))
        else:
            c.drawRect(skia.Rect.MakeLTRB(x - w / 2 + 6, yb + 4, x + w / 2 + 16, yf + 12), soft(skia.Color4f(0, 0, 0, 0.42), 10.0))
    return craft.Item(float(np.linalg.norm(centre - cam.E)), draw, depth, shadow)


def card_item(cam, kit, base, deg, w, h, path, albedo, lean=0.0, ink_fn=None, centre_z=None):
    """A card standing on its bottom edge at base (x, y), facing +y turned by deg, leaning back by lean degrees.
    path: its outline in (a right, b down from the top) over (0..w, 0..h)."""
    a = math.radians(deg)
    U = np.array((math.cos(a), math.sin(a), 0.0))
    back = np.array((math.sin(a), -math.cos(a), 0.0))
    lr = math.radians(lean)
    up = np.array((0.0, 0.0, 1.0)) * math.cos(lr) + back * math.sin(lr)
    B = np.array((base[0], base[1], 0.0))
    O = B + up * h - U * w / 2
    V = -up
    N = -back * math.cos(lr) + np.array((0, 0, 1.0)) * math.sin(lr)
    centre = O + U * w / 2 + V * h / 2

    def draw(c, cam, light):
        rgb = _face_rgb(cam, light, centre, N if _visible(cam, centre, N) else -N, albedo)
        _face(c, cam, O, U, V, path, rgb, kit, edge=0.5)
        if ink_fn is not None:
            c.save()
            c.setMatrix(cam.plane_matrix(O, U, V))
            ink_fn(c, rgb)
            c.restore()

    def depth(c, cam, code):
        c.save()
        c.setMatrix(cam.plane_matrix(O, U, V))
        c.drawPath(path, fill(craft.argb4(code)))
        c.restore()

    def shadow(c, through):
        c.save()
        c.translate(base[0], base[1])
        c.rotate(deg)
        if through:
            c.drawRect(skia.Rect.MakeLTRB(-w / 2, -1.5, w / 2, 1.0), soft(skia.Color4f(0, 0, 0, 0.25), 1.4))
        else:
            c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 5, -h * 0.30, w / 2 + 12, 5.0), soft(skia.Color4f(0, 0, 0, 0.30), 9.0))
            c.drawRect(skia.Rect.MakeLTRB(-w / 2, -1.5, w / 2, 1.5), soft(skia.Color4f(0, 0, 0, 0.5), 1.0))
        c.restore()
    return craft.Item(float(np.linalg.norm(centre - cam.E)), draw, depth, shadow)


# ---- bundles of pay -----------------------------------------------------------------------------------------------------
def bundle_item(cam, kit, x, y, z, frac, deg, light_seed=0, size=None, wood=False):
    """One year of household income: a bundle of pay slips tied with string. frac < 1: part of a year.
    wood: a board of lumber of the given size instead."""
    w, d, h0 = size or BUNDLE
    h = h0 * frac
    a = math.radians(deg)
    ux = np.array((math.cos(a), math.sin(a), 0.0))
    uy = np.array((-math.sin(a), math.cos(a), 0.0))
    C0 = np.array((x, y, z))
    corner = lambda sx, sy, sz: C0 + ux * sx * w / 2 + uy * sy * d / 2 + np.array((0, 0, sz))      # noqa: E731
    faces = [
        ('top', corner(-1, -1, h), ux, uy, w, d, np.array((0, 0, 1.0))),
        ('front', corner(-1, 1, h), ux, np.array((0, 0, -1.0)), w, h, uy),
        ('back', corner(1, -1, h), -ux, np.array((0, 0, -1.0)), w, h, -uy),
        ('right', corner(1, 1, h), -uy, np.array((0, 0, -1.0)), d, h, ux),
        ('left', corner(-1, -1, h), uy, np.array((0, 0, -1.0)), d, h, -ux),
    ]
    centre = C0 + np.array((0, 0, h / 2))
    slip = (0.62, 0.42, 0.22) if wood else (0.26, 0.34, 0.27)
    string = (0.62, 0.50, 0.34) if wood else (0.96, 0.90, 0.74)

    def draw(c, cam, light):
        vis = [f for f in faces if _visible(cam, f[1], f[6])]
        vis.sort(key=lambda f: -float(np.linalg.norm(f[1] - cam.E)))
        for kind, O, U, V, fw, fh, N in vis:
            rgb = _face_rgb(cam, light, O + U * fw / 2 + V * fh / 2, N, slip)
            path = craft.rect_path(0, 0, fw, fh, 0.8)
            _face(c, cam, O, U, V, path, rgb, kit, tile=200.0, edge=0.6)
            c.save()
            c.setMatrix(cam.plane_matrix(O, U, V))
            st = stroke(lin4(*np.clip(np.asarray(string) * float(np.mean(rgb)) * (1.3 if wood else 3.4), 0, 1.3)), 1.6 if wood else 2.6)
            if wood:
                gl = stroke(lin4(*(rgb * 0.62), 0.7), 0.6)
                n = max(3, int(fh / 3.0))
                for i in range(1, n):
                    yy = fh * i / n
                    c.drawLine(0.0, yy, fw, yy + 1.2 * math.sin(i * 2.3 + light_seed), gl)
                c.restore()
                continue
            if kind == 'top':
                c.drawRect(skia.Rect.MakeLTRB(6, 6, fw - 6, fh - 6), stroke(lin4(*(np.asarray((0.15, 0.30, 0.18)) * rgb * 1.2), 0.5), 0.8))
                c.drawLine(fw / 2, 0, fw / 2, fh, st)
                c.drawLine(0, fh / 2, fw, fh / 2, st)
                c.drawCircle(fw / 2, fh / 2, 3.2, fill(lin4(*(np.asarray(string) * rgb * 1.1))))
            else:
                n = max(3, int(fh / 1.6))                       # the edges of the slips
                ln = stroke(lin4(*(rgb * 0.70), 0.55), 0.45)
                for i in range(1, n):
                    yy = fh * i / n
                    c.drawLine(1.0, yy, fw - 1.0, yy + 0.4 * math.sin(i * 1.7 + light_seed), ln)
                c.drawLine(fw / 2, 0, fw / 2, fh, st)
            c.restore()

    def depth(c, cam, code):
        for kind, O, U, V, fw, fh, N in faces:
            c.save()
            c.setMatrix(cam.plane_matrix(O, U, V))
            c.drawRect(skia.Rect.MakeLTRB(0, 0, fw, fh), fill(craft.argb4(code)))
            c.restore()

    def shadow(c, through):
        if z > 1.0:
            return
        c.save()
        c.translate(x, y)
        c.rotate(deg)
        if through:
            c.drawRect(skia.Rect.MakeLTRB(-w / 2 - 3, -d / 2 - 3, w / 2 + 3, d / 2 + 3), soft(skia.Color4f(0, 0, 0, 0.96), 2.5))
        else:
            c.drawRect(skia.Rect.MakeLTRB(-w / 2 + 4, -d / 2 + 6, w / 2 + 22, d / 2 + 20), soft(skia.Color4f(0, 0, 0, 0.62), 12.0))
            c.drawRect(skia.Rect.MakeLTRB(-w / 2 - 1, -d / 2 - 1, w / 2 + 2, d / 2 + 2), soft(skia.Color4f(0, 0, 0, 0.88), 1.6))
        c.restore()
    return craft.Item(float(np.linalg.norm(centre - cam.E)), draw, depth, shadow)


# ---- meshes: the price post, lumber, stakes, a receipt roll, binder clips ------------------------------------------------
_M = {}


POST_H = NOTCH[0] + 3 * NOTCH[1] + 45.0


def _post_meshes():
    if 'post' not in _M:
        upright = craft.box(-11.0, -7.0, 0.0, 11.0, 7.0, POST_H, craft.MAPLE, bevel=1.5)
        base = craft.box(-42.0, -30.0, 0.0, 42.0, 30.0, 12.0, craft.WALNUT, bevel=2.0)
        notches = [craft.box(-11.6, 4.0, z - 2.2, 11.6, 7.6, z + 2.2, craft.WALNUT_DARK) for z in (NOTCH[0] + NOTCH[1] * i - 14.0 for i in range(4))]
        pegs = [craft.box(-4.0, 7.0, z - 3.0, 4.0, 24.0, z + 3.0, craft.BRASS, bevel=0.8) for z in (NOTCH[0] + NOTCH[1] * i for i in range(4))]
        _M['post'] = [base, upright] + notches + pegs
    return _M['post']


def _roll_mesh(r=15.0, width=28.0, mat=None):
    key = ('roll', r, width)
    if key not in _M:
        m = craft.lathe([(0.0, -width / 2), (r, -width / 2), (r, width / 2), (0.0, width / 2)], 28, mat or craft.Mat('gloss', (0.86, 0.86, 0.83), coat=0.03))
        _M[key] = m
    return _M[key]


def roll_item(cam, x, y, r=15.0, width=28.0, spin=0.0, rgb=(0.86, 0.86, 0.83)):
    m = _roll_mesh(r, width, craft.Mat('gloss', rgb, coat=0.03)).moved(craft.rot_y(90.0), (x, y, r))
    return craft.mesh_item(cam, [m], at=(x, y, r))


def clip_item(cam, x, y, drop=0.0):
    """A black binder clip on the table's front edge, its steel handles folded back. drop: still coming down onto it (r2).

    r2 final check: the clip keeps its landed depth while it drops, so it stays behind its index tab and only its lower
    edge snaps into view under the tab (from 150 mm up and sorted by its moving height, it crossed the tab's word)."""
    body = craft.box(-13.0, -5.0, -14.0, 13.0, 5.0, 10.0, craft.BLACK_LACQUER, bevel=1.5).moved(None, (x, y, drop))
    h1 = craft.box(-9.0, -1.0, 10.0, -7.6, 1.0, 26.0, craft.STEEL).moved(craft.rot_x(-35.0), (x, y - 3.0, drop))
    h2 = craft.box(7.6, -1.0, 10.0, 9.0, 1.0, 26.0, craft.STEEL).moved(craft.rot_x(-35.0), (x, y - 3.0, drop))
    return craft.mesh_item(cam, [body, h1, h2], at=(x, y, 5.0))


# =====================================================================================================================
# The scene
# =====================================================================================================================
class _Clock(ck.Clock):
    """The clock shot, carried on for the frames before the lamp dips, and the dial of chapter 1."""
    years = None

    def hand_angle(self, t):
        if self.years is None:
            return super().hand_angle(t)
        return 30.0 * self.years(t)

    def look(self, t):
        d = dip(t, DIP70)
        return craft.Look(lamp=ck.LAMP, gain=0.90 * d, amb=ck.AMB, amb_gain=0.62 * (0.08 + 0.92 * d), window=3.5 * (0.1 + 0.9 * d))


def receipt_clip(cam, x, near=200.0, far=4400.0):        # r2: far was 2600, short of the receipt's end (3870)
    """Where the receipt (along +y at x, on the glass) comes within `near` mm of the lens plane: it is drawn up to there."""
    E, f = np.asarray(cam.E, float), np.asarray(cam.f, float)
    if f[1] > -1e-3:
        return far
    y = E[1] + (near - (x - E[0]) * f[0] + E[2] * f[2]) / f[1]
    return min(far, y)


def _keys(t, keys):
    if t <= keys[0][0]:
        k = keys[0]
        return k[1], k[2], k[3]
    for a, b in zip(keys, keys[1:]):
        if t <= b[0]:
            if b[0] - a[0] < 1 / 30.0 and t < b[0]:   # a cut (keys closer than a frame): the earlier view holds to the
                ga = tuple(a[2]) + (0.0,) * (3 - len(a[2]))   # cut, never a frame in between (r2 final check: 157.567)
                return a[1], ga, a[3]
            u = (t - a[0]) / (b[0] - a[0])
            u = u * u * u * (u * (u * 6 - 15) + 10)
            e = tuple(lerp(p, q, u) for p, q in zip(a[1], b[1]))
            ga, gb = tuple(a[2]) + (0.0,) * (3 - len(a[2])), tuple(b[2]) + (0.0,) * (3 - len(b[2]))
            g = tuple(lerp(p, q, u) for p, q in zip(ga, gb))
            return e, g, lerp(a[3], b[3], u)
    k = keys[-1]
    return k[1], k[2], k[3]


CAM1 = [(85.07, (-300.0, 560.0, 440.0), (-440.0, -170.0), 1.05),
        (86.40, (-470.0, 340.0, 440.0), (-480.0, -228.0), 0.84),
        (88.35, (-470.0, 330.0, 430.0), (-480.0, -228.0), 0.84),
        (90.90, (-465.0, 325.0, 425.0), (-480.0, -226.0), 0.845),
        (92.00, (400.0, 300.0, 380.0), (400.0, -270.0), 1.15),
        (94.80, (405.0, 295.0, 378.0), (405.0, -268.0), 1.16),
        (95.55, (560.0, 350.0, 520.0), (590.0, -240.0), 1.05),
        (96.70, (562.0, 352.0, 520.0), (592.0, -238.0), 1.05),
        (97.22, (-600.0, 450.0, 850.0), (40.0, -32.0), 0.74),          # the reading: dial and tab above the captions
        (101.09, (-605.0, 455.0, 852.0), (40.0, -32.0), 0.745),
        (101.11, (-500.0, 175.0, 330.0), (-470.0, -290.0, 45.0), 0.92),  # cut in the dark of the dip: the median house on the glass
        (104.40, (-505.0, 140.0, 312.0), (-470.0, -290.0, 45.0), 0.94),  # a slow push through "the median new home"
        (105.70, (-600.0, 1250.0, 1250.0), (-470.0, 120.0, 0.0), 0.92),  # the receipt runs off the glass towards us: up and back
        (107.95, (-606.0, 1270.0, 1262.0), (-470.0, 130.0, 0.0), 0.92),
        (109.20, (-2420.0, 1740.0, 3900.0), (-300.0, 1740.0, 0.0), 0.93),  # the comparison, from the side and high: both strips whole
        (112.50, (-2412.0, 1746.0, 3892.0), (-300.0, 1746.0, 0.0), 0.93),
        (112.52, (-660.0, 470.0, 860.0), (-10.0, -60.0), 0.72),        # cut to the clock on "The clock reads" (r2: the house whole)
        (115.91, (-665.0, 475.0, 862.0), (-10.0, -60.0), 0.725)]

CAM2 = [(142.26, (-380.0, 700.0, 560.0), (-420.0, -40.0, 80.0), 0.82),
        (145.00, (-385.0, 705.0, 562.0), (-420.0, -38.0, 80.0), 0.83),
        # finishing pass (Dec 20): low and close on the first ingredient, then the camera stands back a step for each one
        # named, so every index tab already standing stays whole in the frame (r2 tracked sideways along them and cut
        # COST TO BUILD at the left edge from 2:27.8 to 2:31.3)
        (146.05, (-520.0, 1211.0, 381.0), (-520.0, 330.0, 25.0), 1.05),
        (146.90, (-521.0, 1212.0, 382.0), (-521.0, 330.0, 25.0), 1.05),
        (147.95, (-415.0, 1222.0, 436.0), (-415.0, 322.0, 28.0), 0.95),       # COST TO BUILD and LAND
        (148.70, (-411.0, 1223.0, 438.0), (-411.0, 321.0, 28.0), 0.952),
        # Dec 21: the wide is 45 mm further left and a touch wider (r2 fin left COST TO BUILD about 4% from the left edge)
        (150.05, (-282.0, 1231.0, 561.0), (-281.0, 300.0, 30.0), 0.842),      # all three, the queue whole (r2's wide)
        (151.45, (-280.0, 1230.0, 560.0), (-280.0, 300.0, 30.0), 0.844),
        (152.78, (-276.0, 1226.0, 558.0), (-279.0, 300.0, 30.0), 0.849),
        # r2 (motion review): cut on "Any" to the post and its tag, a slow push while it rises a notch a word, and cut
        # back to the wide on "and the film" (the 0.5 s swoop flew through the buyers' queue)
        (152.80, (-478.0, 470.0, 286.0), (-440.0, -150.0, 125.0), 0.80),     # the post and its tag, big
        (155.18, (-492.0, 425.0, 262.0), (-440.0, -150.0, 125.0), 0.80),
        (155.20, (-280.0, 1230.0, 560.0), (-280.0, 300.0, 30.0), 0.844),
        (157.56, (-276.0, 1226.0, 558.0), (-279.0, 300.0, 30.0), 0.849),
        # r2: cut on "In years of pay" to the house, its price and the first year of pay; no empty glass
        (157.58, (-120.0, 780.0, 420.0), (-40.0, -300.0, 95.0), 0.86),
        (160.10, (-112.0, 772.0, 416.0), (-40.0, -300.0, 95.0), 0.865),
        (161.40, (-150.0, 690.0, 380.0), (-90.0, -300.0, 85.0), 0.95),       # in on 1970 as it is counted
        (164.40, (-146.0, 686.0, 378.0), (-88.0, -300.0, 85.0), 0.955),
        (166.20, (-20.0, 860.0, 470.0), (-10.0, -300.0, 110.0), 0.82),      # out again as 2025 is counted: the house whole
        (170.61, (-12.0, 866.0, 474.0), (-8.0, -300.0, 110.0), 0.825)]

# r2: from the same view the camera drifts down towards the empty place of 1981 as the amber comes in, holds the
# three stacks for the count, then rises to the chapter two card (r1 held the two stacks almost still to 213.6)
CAM3 = [(203.18, (-12.0, 866.0, 474.0), (-8.0, -300.0, 110.0), 0.825),
        (204.60, (-10.0, 864.0, 473.0), (-8.0, -300.0, 110.0), 0.825),
        (209.60, (90.0, 770.0, 420.0), (90.0, -300.0, 120.0), 0.90),
        (213.40, (80.0, 790.0, 440.0), (80.0, -300.0, 122.0), 0.88),
        (217.30, (82.0, 796.0, 444.0), (80.0, -300.0, 122.0), 0.882),
        (218.60, (330.0, 640.0, 760.0), (340.0, 180.0), 1.10),
        (220.87, (330.0, 635.0, 770.0), (340.0, 185.0), 1.11)]


class Scene:
    """Chapter 1 on the low light table. frame(f): uint8 RGB (H, W, 3) for the film frames in RANGES."""

    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.ck = _Clock(W, H)
        self.lt = self.ck.lt
        self.kit = self.lt.kit
        kit = self.kit
        cap_v, cap_c, tr = 18.0, 12.0, 0.06

        def two(v, cap, cv=cap_v, cc=cap_c):
            return [(v, cv, F_CUT, 800, tr), (cap, cc, F_LABB, None, 0.10)]
        self.tabs = [
            Tab(kit, two('ABOUT $23,000', 'MEDIAN NEW HOME, 1970'), TAB_HOUSE, '1970', TAG70 - 0.55, TAG70, gone=DIP25 + 0.17, fold=91.55),
            Tab(kit, two('UNDER $9,000 A YEAR', 'MEDIAN HOUSEHOLD, 1970'), TAB_PAY70, '1970', PAY70 - 0.55, PAY70, gone=DIP25 + 0.17, fold=95.25),
            Tab(kit, [('5.4' + DOT + '1970', 58.0, F_CUT, 800, 0.08)], TAB_READ, '1970', SWEEP70[1] - 0.75, SWEEP70[1], gone=DIP25 + 0.17, lean=50.0),
            Tab(kit, two('ABOUT $417,000', 'MEDIAN NEW HOME, 2025'), TAB_REC25, '2025', RECEIPT[1] - 0.45, RECEIPT[1], fold=107.95),
            Tab(kit, two('ABOUT $417,000', 'MEDIAN NEW HOME, 2025', 84.0, 46.0), (TAB_X25, 0.0, 90.0), '2025', 109.0, 109.0, gone=112.51, lean=36.0),
            Tab(kit, two('ABOUT $87,000 A YEAR', 'MEDIAN HOUSEHOLD, 2025', 84.0, 46.0), (TAB_X25, 0.0, 90.0), '2025', GROW25[1] - 0.45, GROW25[1], gone=112.51, lean=36.0),
            Tab(kit, [('9.5' + DOT + '2025', 58.0, F_CUT, 800, 0.08)], TAB_READ, '2025', SWEEP25[1] - 0.75, SWEEP25[1], lean=50.0),
        ]
        side = [tb for tb in self.tabs if tb.at == (TAB_X25, 0.0, 90.0)]
        for tb, end in zip(side, (TAG_Y0 + 4170.0, STRIP25_Y0 + 870.0)):    # the receipt's tab, then the pay strip's
            tb.at = (TAB_X25, end - tb.w / 2.0, 90.0)
        self.stack_tabs = {}
        for era, (sx, sy, yrs, land) in STACKS.items():
            appear = EIGHTIES + 0.45 if era == '1981' else land - 0.9      # r2: 1981's stands blank in its place from "eighties"
            # finishing pass: cream tabs that say what they count, so they are not read as the clock's black readings;
            # Dec 21: OF INCOME (the heading's and the narration's word, r2 said OF PAY), a larger second line
            self.stack_tabs[era] = Tab(kit, [('%.1f YEARS' % yrs, 21.0, F_CUT, 800, 0.06), ('OF INCOME' + DOT + era, 13.0, F_LABB, None, 0.08)],
                                       (sx, sy + 96.0, -3.0), era, appear, land, paper=True, glow=True)
        self.index = []
        for i, (word, x) in enumerate(INDEX):
            p, w = kit.text(word, 0, 0, 25.0, F_LABB, None, 'c', 0.10)
            self.index.append((word, x, p, w + 40.0))
        self.receipt = self._receipt_picture()
        self.card2 = self._card2_build()
        self.head = self._head_build()
        self._tag_paths = ts._tag_build(kit)

    # ---- things made once ----------------------------------------------------------------------------------------
    def _receipt_picture(self):
        """The print on the 2025 receipt: rows of figures as a till prints them, along 4200 mm."""
        rng = np.random.default_rng(23)
        rec = skia.PictureRecorder()
        c = rec.beginRecording(skia.Rect.MakeLTRB(-20, -20, 20, 4300))
        y = 14.0
        while y < 4200:
            a = rng.uniform(1.5, 5.0)
            b = rng.uniform(4.0, 9.0)
            c.drawRect(skia.Rect.MakeLTRB(-11.0, y, -11.0 + a + 3.0, y + 1.4), fill(skia.Color4f(0, 0, 0, 1)))
            c.drawRect(skia.Rect.MakeLTRB(11.0 - b, y, 11.0, y + 1.4), fill(skia.Color4f(0, 0, 0, 1)))
            if rng.uniform() < 0.12:
                c.drawLine(-11.0, y + 4.0, 11.0, y + 4.0, stroke(skia.Color4f(0, 0, 0, 1), 0.5))
            y += rng.uniform(4.5, 7.5)
        return rec.finishRecordingAsPicture()

    def _card2_build(self):
        kit = self.kit
        w, h = 600.0, 236.0
        head, _ = kit.text('CHAPTER TWO', 0, -h / 2 + 46, 15.0, F_LABB, None, 'c', 0.34)
        l1, l2 = 'If the house cost less,', 'why was 1981 so hard?'
        cap = min(36.0, kit.fit(l2, w - 80, F_FIG), kit.fit(l1, w - 80, F_FIG))
        p1, _ = kit.text(l1, 0, -h / 2 + 122, cap, F_FIG, None, 'c')
        p2, _ = kit.text(l2, 0, -h / 2 + 184, cap, F_FIG, None, 'c')
        ink = skia.Path()
        ink.addPath(p1)
        ink.addPath(p2)
        return {'w': w, 'h': h, 'head': head, 'ink': ink}

    def _head_build(self):
        """r2: the stacks' heading, a ledger card: what the stacks measure, and what one bundle is."""
        kit = self.kit
        w, h = 640.0, 380.0
        la, lb_ = 'HOME PRICE IN YEARS', 'OF HOUSEHOLD INCOME'
        cap1 = min(32.0, kit.fit(la, w - 80, F_LABB, None, 0.06), kit.fit(lb_, w - 80, F_LABB, None, 0.06))
        pa, _ = kit.text(la, w / 2, 52.0, cap1, F_LABB, None, 'c', 0.06)
        pb, _ = kit.text(lb_, w / 2, 52.0 + cap1 * 1.45, cap1, F_LABB, None, 'c', 0.06)
        p1 = skia.Path()
        p1.addPath(pa)
        p1.addPath(pb)
        rule = 52.0 + cap1 * 1.45 + 20.0
        # finishing pass: the key in two lines at 25 mm (was one line at 17), beside a drawn bundle, on the card's left so
        # the 4.8 stack never covers it
        cap2 = 25.0
        x0, icon_w, gap = 44.0, 74.0, 18.0
        yb = rule + 50.0
        pk1, _ = kit.text('= ONE YEAR OF MEDIAN', x0 + icon_w + gap, yb, cap2, F_LABB, None, 'l', 0.06)
        pk2, _ = kit.text('HOUSEHOLD INCOME', x0 + icon_w + gap, yb + cap2 * 1.45, cap2, F_LABB, None, 'l', 0.06)
        p2 = skia.Path()
        p2.addPath(pk1)
        p2.addPath(pk2)
        icon = skia.Rect.MakeLTRB(x0, yb - cap2 + 2.0, x0 + icon_w, yb + cap2 * 1.45 - 2.0)
        return {'w': w, 'h': h, 'l1': p1, 'l2': p2, 'icon': icon, 'rule': rule}

    def heading_item(self, cam, t):
        """r2: the heading card stands up behind the stacks after the first bundle lands (slides forward as it stands)."""
        b = self.head
        w, h = b['w'], b['h']
        u = eout(clamp((t - HEAD_UP[0]) / (HEAD_UP[1] - HEAD_UP[0])), 2.4) if t < HEAD_UP[1] else 1.0
        if t < HEAD_UP[0]:
            return None
        alb = tuple(v / 255.0 * 0.96 for v in rd.CARD)

        def ink_fn(c, rgb, b=b):
            ink = fill(lin4(*(np.asarray((0.13, 0.12, 0.11)) * rgb * 1.2)))
            c.drawPath(b['l1'], ink)
            c.drawLine(36.0, b['rule'], w - 36.0, b['rule'], stroke(lin4(*(np.asarray(rd.RULE_RED) / 255.0 * rgb * 0.9), 0.9), 1.6))
            for i in range(1, 6):            # ledger rulings down the card
                yy = b['rule'] + 46.0 * i + 22.0
                c.drawLine(36.0, yy, w - 36.0, yy, stroke(lin4(*(np.asarray(rd.RULE_BLUE) / 255.0 * rgb), 0.30), 1.0))
            r = b['icon']
            for j in range(3):                                   # a small stack of notes, banded like the bundles
                rr = skia.Rect.MakeLTRB(r.left(), r.top() + j * r.height() / 3 + 1.0, r.right(), r.top() + (j + 1) * r.height() / 3 - 1.0)
                c.drawRRect(skia.RRect.MakeRectXY(rr, 2.0, 2.0), fill(lin4(*(np.asarray((0.26, 0.34, 0.27)) * rgb * (1.0 + 0.1 * j)))))
            c.drawLine(r.centerX(), r.top(), r.centerX(), r.bottom(), stroke(lin4(*(np.asarray((0.96, 0.90, 0.74)) * rgb), 0.9), 3.0))
            c.drawPath(b['l2'], ink)
        path = craft.rect_path(0, 0, w, h, 4.0)
        return card_item(cam, self.kit, (HEAD[0], HEAD[1] - 90.0 * (1 - u)), 0.0, w, h, path, alb, lean=lerp(84.0, 9.0, u), ink_fn=ink_fn)

    # ---- state -------------------------------------------------------------------------------------------------
    @staticmethod
    def era_mix(t):
        """(lamp rgb linear, ambient rgb, 'era' of the moment) on the low table."""
        if t < 115.95:
            if t < DIP25:
                u = ramp(t, DIP70 + 0.20, DIP70 + 0.75)
                return tuple(lerp(a, b, u) for a, b in zip(ERA['neutral'], ERA['1970'])), tuple(lerp(a, b, u) for a, b in zip(AMB['neutral'], AMB['1970']))
            u = ramp(t, DIP25 + 0.20, DIP25 + 0.75)
            return tuple(lerp(a, b, u) for a, b in zip(ERA['1970'], ERA['2025'])), tuple(lerp(a, b, u) for a, b in zip(AMB['1970'], AMB['2025']))
        if t < 200.0:
            g = ramp(t, STACK70 - 1.2, STACK70 - 0.2) * (1 - ramp(t, STACK25 - 1.4, STACK25 - 0.4))
            q = ramp(t, STACK25 - 1.4, STACK25 - 0.4)
            lamp = tuple(n * (1 - 0.55 * g - 0.55 * q) + 0.55 * g * a + 0.55 * q * b for n, a, b in zip(ERA['neutral'], ERA['1970'], ERA['2025']))
            amb = tuple(n * (1 - 0.55 * g - 0.55 * q) + 0.55 * g * a + 0.55 * q * b for n, a, b in zip(AMB['neutral'], AMB['1970'], AMB['2025']))
            return lamp, amb
        u = 0.45 * ramp(t, EIGHTIES, EIGHTIES + 1.2) + 0.55 * ramp(t, LAMP81, LAMP81 + 0.9)      # r2: amber begins on "eighties"
        base_l = tuple(n * 0.45 + 0.55 * b for n, b in zip(ERA['neutral'], ERA['2025']))
        base_a = tuple(n * 0.45 + 0.55 * b for n, b in zip(AMB['neutral'], AMB['2025']))
        return tuple(lerp(a, b, u) for a, b in zip(base_l, ERA['1981'])), tuple(lerp(a, b, u) for a, b in zip(base_a, AMB['1981']))

    def years(self, t):
        """The hand of the clock, in years."""
        if t < DIP25 + 6 / 30.0:
            return sweep(t, SWEEP70[0], SWEEP70[1], 5.4) if t >= DIP70 + 6 / 30.0 else 0.25
        return sweep(t, SWEEP25[0], SWEEP25[1], 9.5)

    def strip_len(self, i, t):
        x, L = STRIPS[i]
        if i == MED and t >= GROW25[0]:
            return lerp(L, 870.0, eout(clamp((t - GROW25[0]) / (GROW25[1] - GROW25[0])), 1.6))
        return L

    def tag_len(self, i, t):
        x, L, w = HOUSES[i]
        if i == MED and t >= RECEIPT[0]:
            return lerp(L, 4170.0, ein(clamp((t - RECEIPT[0]) / (RECEIPT[1] - RECEIPT[0])), 1.35))
        return L

    def in_1970(self, t):
        return t < DIP25 + 6 / 30.0

    # ---- the flat things ---------------------------------------------------------------------------------------
    def ink(self, through, rgb, a=0.95):
        return self.ck.ink(through, rgb, a)

    def _strip(self, c, x, y0, L, w, through, stock, ink_rgb, segs=0, head=None, seed=1, show=(0.0, 1.0)):
        kit = self.kit
        a, b = show
        r = craft.rect_path(x - w / 2, y0 + a * L, x + w / 2, y0 + b * L, 0.6)
        craft.paper(c, kit, r, through, stock, tile=220, grain=0.6, seed=seed, curl=((0.0, 1.0), 0.4))
        inkp = self.ink(through, ink_rgb, 0.85)
        if segs:
            per = stroke(skia.Color4f(0, 0, 0, 0.45) if through else ts._b4(ink_rgb, 0.55), 0.8)
            per.setPathEffect(skia.DashPathEffect.Make([2.0, 2.0], 0))
            for k in range(1, segs):
                yy = y0 + L * k / segs
                if y0 + a * L < yy < y0 + b * L:
                    c.drawLine(x - w / 2 + 1, yy, x + w / 2 - 1, yy, per)
        if head is not None and a == 0.0:
            c.save()
            c.translate(x, y0 + 13)
            c.rotate(90)
            c.drawPath(head, inkp)
            c.restore()

    def flat_ch1(self, c, t, through):
        kit = self.kit
        y70 = self.in_1970(t)
        if _win(t, SIDE) > 0:
            self._desk(c, through, _win(t, SIDE))
        # tags in front of the houses
        tag_stock = (_e(0.12), _e(0.10), _e(0.07)) if through else (rd.LEDGER[0] / 255, rd.LEDGER[1] / 255, rd.LEDGER[2] / 255)
        rec_stock = (_e(0.30), _e(0.30), _e(0.28)) if through else (0.93, 0.93, 0.90)
        for i, (x, L, w) in enumerate(HOUSES):
            if not y70 and i != MED:
                continue
            s = self.house_slide(i, t)
            if s is None:
                continue
            Lt = self.tag_len(i, t)
            if i == MED and not y70 and Lt > L + 0.5 and _win(t, SIDE) > 0:
                self._receipt_wide(c, x, min(TAG_Y0 + Lt, receipt_clip(self._cam, x)), through, _win(t, SIDE))
            elif i == MED and not y70 and Lt > L + 0.5:
                y1 = min(TAG_Y0 + Lt, receipt_clip(self._cam, x))
                craft.paper(c, kit, craft.rect_path(x - 12, TAG_Y0, x + 12, y1, 0.5), through, rec_stock, tile=200, grain=0.35, seed=41)
                c.save()
                c.clipRect(skia.Rect.MakeLTRB(x - 14, TAG_Y0, x + 14, y1))
                c.translate(x, TAG_Y0)
                c.saveLayer(None, fill(skia.Color4f(0, 0, 0, 0.75 if through else 0.55)))
                c.drawPicture(self.receipt)
                c.restore()
                c.restore()
            else:
                xs = x - s
                craft.paper(c, kit, craft.rect_path(xs - 11, TAG_Y0, xs + 11, TAG_Y0 + Lt, 0.5), through, tag_stock, tile=220, grain=0.6, seed=30 + i)
                c.drawCircle(xs, TAG_Y0 + 8, 2.6, fill(skia.Color4f(0, 0, 0, 0.7 if through else 0.55)))
                c.drawLine(xs, TAG_Y0 + 8, xs, HOUSE_Y + 0.4 * w, stroke(skia.Color4f(0, 0, 0, 0.4) if through else ts._b4((150, 128, 96), 0.9), 0.8))
        # pay strips
        for i, (x, L) in enumerate(STRIPS):
            if not y70 and i != MED:
                continue
            s = self.strip_slide(i, t)
            if s is None:
                continue
            Ls = self.strip_len(i, t)
            stock = (_e(0.09), _e(0.10), _e(0.07)) if through else (0.80, 0.86, 0.74)
            if i == MED and y70 and t >= TEAR:
                self._strip(c, x, STRIP_Y0, L, STRIP_W, through, stock, (38, 60, 44), segs=10, seed=50 + i, show=(0.0, 0.9))
            elif not y70 and _win(t, SIDE) > 0:
                self._strip_wide(c, STRIP25_X, STRIP25_Y0, Ls, through, _win(t, SIDE), seed=50 + i)
            elif not y70:
                self._strip(c, STRIP25_X, STRIP25_Y0, Ls, STRIP_W, through, stock, (38, 60, 44), segs=0, seed=50 + i)
            else:
                self._strip(c, x + s, STRIP_Y0, Ls, STRIP_W, through, stock, (38, 60, 44), segs=10 if Ls < 200 else 0, seed=50 + i)
        # the savings envelope, and the tenth going into it
        if y70 and t >= TEAR:
            u = ss(clamp((t - INTO_ENV[0]) / (INTO_ENV[1] - INTO_ENV[0])))
            x, L = STRIPS[MED]
            px = lerp(x + 2.0, ENVELOPE[0] - 30.0, u)
            py = lerp(STRIP_Y0 + 0.95 * L + 3.0 * clamp((t - TEAR) / 0.12), ENVELOPE[1] - 10.0, u)
            deg = lerp(0.0, -30.0, u) + 8.0 * clamp((t - TEAR) / 0.15) * (1 - u)
            if u < 0.98:
                c.save()
                c.translate(px, py)
                c.rotate(deg)
                stock = (_e(0.09), _e(0.10), _e(0.07)) if through else (0.80, 0.86, 0.74)
                torn = craft.rect_path(-STRIP_W / 2, -0.05 * L, STRIP_W / 2, 0.05 * L)
                craft.paper(c, kit, torn, through, stock, tile=220, grain=0.6, seed=58, deckle=0.9, lift=4.0 * math.sin(math.pi * u))
                c.restore()
        self.ck._envelope(c, ENVELOPE, through)
        # the dial, its sectors and the hand
        self.draw_dial(c, t, through)

    # ---- the 2025 comparison (f3) ---------------------------------------------------------------------------------
    def _band(self, c, x, y0, y1, hw, through, stock_t, stock_c, ws, seed):
        """A paper band lying on the glass and running on over the desk: lighter stock, a visible edge and shadow."""
        u = 1.0 + 2.0 * ws
        r = craft.rect_path(x - hw, y0, x + hw, y1, 0.6 * u)
        craft.paper(c, self.kit, r, through, stock_t if through else stock_c, unit=u, tile=220, grain=0.45, seed=seed,
                    curl=((1.0, 0.0), 0.5), shadow=0.40 + 0.20 * ws, lift=2.0 * ws, edge=1.0 + 0.8 * ws)
        if not through:                                  # the cut edges, a hair darker where the band meets the glass
            e = stroke(skia.Color4f(0, 0, 0, 0.30 * ws), 0.9 * u)
            c.drawLine(x - hw, y0, x - hw, y1, e)
            c.drawLine(x + hw, y0, x + hw, y1, e)

    def _receipt_wide(self, c, x, y1, through, ws):
        k = 1.0 + 5.0 * ws
        hw = 12.0 * k
        self._band(c, x, TAG_Y0, y1, hw, through, (_e(0.30 + 0.16 * ws), _e(0.30 + 0.16 * ws), _e(0.28 + 0.15 * ws)),
                   (lerp(0.93, 0.97, ws), lerp(0.93, 0.96, ws), lerp(0.90, 0.92, ws)), ws, 41)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x - hw + 2.0 * k, TAG_Y0, x + hw - 2.0 * k, y1))
        c.translate(x, TAG_Y0)
        c.scale(k, 1.0)
        c.saveLayer(None, fill(skia.Color4f(0, 0, 0, 0.75 if through else 0.55)))
        c.drawPicture(self.receipt)
        c.restore()
        c.restore()

    def _strip_wide(self, c, x, y0, Ls, through, ws, seed):
        hw = STRIP_W / 2 * (1.0 + 3.8 * ws)
        self._band(c, x, y0, y0 + Ls, hw, through, (_e(0.09 + 0.12 * ws), _e(0.10 + 0.13 * ws), _e(0.07 + 0.09 * ws)),
                   (lerp(0.80, 0.90, ws), lerp(0.86, 0.94, ws), lerp(0.74, 0.83, ws)), ws, seed)
        per = stroke(skia.Color4f(0, 0, 0, 0.30 * ws) if through else ts._b4((38, 60, 44), 0.40 * ws), 1.0)
        per.setPathEffect(skia.DashPathEffect.Make([3.0, 3.0], 0))
        c.drawLine(x - hw + 6.0, y0 + 24.0, x + hw - 6.0, y0 + 24.0, per)

    def _desk(self, c, through, ws):
        """The desk the table stands on, beyond its wooden frame, so the receipt has wood to run out over."""
        g = self.lt.glass
        x0, y0, x1, y1 = DESK
        poly = _clip_front([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], self._cam)
        if len(poly) < 3:
            return
        p = craft.poly(poly)
        p = skia.Op(p, g._wood_path(), skia.PathOp.kDifference_PathOp)
        gl = skia.Path()
        gl.addRect(skia.Rect.MakeLTRB(*g.rect))
        p = skia.Op(p, gl, skia.PathOp.kDifference_PathOp)
        if through:
            c.drawPath(p, fill(skia.Color4f(0, 0, 0, ws)))
        else:
            wp = skia.Paint(g.wood)
            wp.setAlphaf(ws)
            c.drawPath(p, wp)

    def _pool(self, L, cam, wp):
        """A warm pool of lamp light on the desk and the table's frame beyond the glass (not on the glass)."""
        X, Y, Z, far = cam.plane(1)
        C, cov = craft.read_lin(self.kit.sC)
        K, A = craft.read_lin(self.lt.sS)
        din, dout = craft.rect_dist(X, Y, GLASS)
        out = np.clip(dout / 25.0, 0.0, 1.0).astype(np.float32)
        spill = 0.80 * np.exp(-dout / 420.0)
        lampp = 0.60 * np.exp(-((X + 420.0) ** 2 + (Y - 1050.0) ** 2) / (2 * 650.0 ** 2))
        w = ((spill + lampp) * out).astype(np.float32) * np.float32(wp)
        w[far] = 0.0
        w *= (1.0 - A)
        L += C * (w[..., None] * np.asarray(POOL_RGB, np.float32))
        return L

    def draw_dial(self, c, t, through):
        kit, b = self.kit, self.ck.b
        if through:
            craft.paper(c, kit, b['disc'], True, (_e(0.62), _e(0.55), _e(0.44)), tile=360, grain=0.55, seed=9, shadow=0.0)
        else:
            craft.paper(c, kit, b['disc'], False, (rd.LEDGER[0] / 255, rd.LEDGER[1] / 255, rd.LEDGER[2] / 255), tile=360, grain=0.6, seed=9, shadow=0.0)
        y = self.years(t)
        r = R - 26.0
        box = skia.Rect.MakeLTRB(-r, -r, r, r)

        def wedge(years):
            p = skia.Path()
            p.moveTo(0, 0)
            p.arcTo(box, -90.0, 30.0 * years, False)
            p.close()
            return p
        if self.in_1970(t):
            if y > 0.01 and t >= SWEEP70[0]:
                g = wedge(y)
                if through:
                    c.drawPath(g, fill(skia.Color4f(*GEL['1970'], 1.0), skia.BlendMode.kModulate))
                else:
                    c.drawPath(g, fill(ts._b4(rd.INK_1970 if hasattr(rd, 'INK_1970') else (122, 104, 20), 0.22)))
        else:
            if y > 0.01:
                g = wedge(y)
                if through:
                    c.drawPath(g, fill(skia.Color4f(*GEL['2025'], 1.0), skia.BlendMode.kModulate))
                else:
                    c.drawPath(g, fill(ts._b4((10, 118, 120), 0.22)))
            # the 1970 ghost, drawn over the teal in gold ink: a hatch and an outline (they block the lamp, so the
            # gold is the ink's own colour under the light from above, never gold through teal)
            ghost = wedge(5.4)
            gold = skia.Color4f(0.02, 0.012, 0.0, 0.92) if through else skia.Color4f(1.0, 0.66, 0.10, 1.0)
            c.save()
            c.clipPath(ghost, skia.ClipOp.kIntersect, True)
            hp = stroke(gold, 2.6)
            for k in range(-18, 19):
                o = k * 14.0
                c.drawLine(o - 280.0, -280.0, o + 280.0, 280.0, hp)
            c.restore()
            c.drawPath(ghost, stroke(gold, 3.6))
        self.ck.years = self.years
        self.ck.dial_print(c, t, through)

    def flat_ch2(self, c, t, through):
        kit = self.kit
        # the land parcel: a surveyed piece of paper
        if LAND - 0.40 <= t < GOODS_OFF:
            u = eout(clamp((t - (LAND - 0.40)) / 0.40), 3.0)
            x, y, d = PARCEL
            c.save()
            c.translate(x + 320 * (1 - u), y + 60 * (1 - u))
            c.rotate(d + 10 * (1 - u))
            r = craft.rect_path(-105, -72, 105, 72)
            craft.paper(c, kit, r, through, (_e(0.10), _e(0.11), _e(0.07)) if through else (0.78, 0.84, 0.66), tile=260, grain=0.6, seed=61,
                        curl=((1.0, 1.0), 0.5), lift=6.0 * (1 - u))
            dash = stroke(skia.Color4f(0, 0, 0, 0.6) if through else ts._b4((60, 70, 40), 0.75), 1.4)
            dash.setPathEffect(skia.DashPathEffect.Make([7.0, 4.0], 0))
            c.drawRect(skia.Rect.MakeLTRB(-82, -52, 82, 52), dash)
            c.drawPath(self._land_word(), self.ink(through, (60, 70, 40), 0.8))
            c.restore()
        # the gel pools under the stacks
        for era, (sx, sy, yrs, land) in STACKS.items():
            if era == '1981':                # r2: amber comes into the empty place on "early eighties", full on "In 1981"
                if t < EIGHTIES:
                    continue
                a = 0.8 * ramp(t, EIGHTIES, EIGHTIES + 1.1) + 0.2 * ramp(t, LAMP81, LAMP81 + 0.9)    # (0.55 was too faint on a phone)
                if t < STACK81 - 0.6:
                    self._place(c, sx, sy, t, through)
            elif t < land - 1.0:
                continue
            else:
                a = ramp(t, land - 0.4, land + 0.2)
            if through:
                p = fill(skia.Color4f(*[lerp(1.0, v, a) for v in GEL[era]], 1.0), skia.BlendMode.kModulate)
                p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30.0))
                c.drawOval(skia.Rect.MakeLTRB(sx - 125, sy - 75, sx + 125, sy + 85), p)
        # the chapter two card
        if t >= CARD2[0]:
            self._card2(c, t, through)

    def _place(self, c, sx, sy, t, through):
        """r2: the empty place of 1981, a dashed outline of one bundle's footprint drawn on the glass."""
        a = ramp(t, EIGHTIES + 0.2, EIGHTIES + 0.8) * (1 - ramp(t, STACK81 - 1.0, STACK81 - 0.6))
        if a <= 0:
            return
        w, d = BUNDLE[0] + 10.0, BUNDLE[1] + 10.0
        p = stroke(skia.Color4f(0, 0, 0, 0.75 * a) if through else ts._b4((120, 60, 20), 0.8 * a), 2.2)
        p.setPathEffect(skia.DashPathEffect.Make([10.0, 7.0], 0))
        c.drawRect(skia.Rect.MakeLTRB(sx - w / 2, sy - d / 2, sx + w / 2, sy + d / 2), p)

    def _land_word(self):
        if not hasattr(self, '_lw'):
            self._lw, _ = self.kit.text('PARCEL', 0, 8, 16.0, F_CUT, 800, 'c', 0.2)
        return self._lw

    def _card2(self, c, t, through):
        kit, b = self.kit, self.card2
        u = eout(clamp((t - CARD2[0]) / 0.55), 3.0)
        x, y, d = CARD2_AT
        w, h = b['w'], b['h']
        c.save()
        c.translate(x + 760 * (1 - u), y + 90 * (1 - u))
        c.rotate(d + 7 * (1 - u))
        r = craft.rect_path(-w / 2, -h / 2, w / 2, h / 2)
        stock = (_e(0.11), _e(0.10), _e(0.08)) if through else (rd.CARD[0] / 255, rd.CARD[1] / 255, rd.CARD[2] / 255)
        craft.paper(c, kit, r, through, stock, tile=300, grain=0.45, seed=71, curl=((1.0, -1.0), 0.5), lift=10.0 * (1 - u), shadow=0.5)
        c.drawLine(-w / 2 + 30, -h / 2 + 66, w / 2 - 30, -h / 2 + 66, stroke(skia.Color4f(0, 0, 0, 0.4) if through else ts._b4(rd.RULE_RED, 0.6), 1.4))
        for i in range(1, 3):
            yy = -h / 2 + 66 + i * 62
            c.drawLine(-w / 2 + 30, yy + 8, w / 2 - 30, yy + 8, stroke(skia.Color4f(0, 0, 0, 0.15) if through else ts._b4(rd.RULE_BLUE, 0.35), 1.0))
        c.drawPath(b['head'], fill(skia.Color4f(0.2, 0.0, 0.0, 0.85)) if through else craft.ink_paint(ts._b4(rd.RULE_RED, 0.95), 36.0))
        c.drawPath(b['ink'], self.ink(through, (34, 32, 30), 0.96))
        c.restore()

    # ---- arrivals ----------------------------------------------------------------------------------------------
    def house_slide(self, i, t):
        a = HOUSES_IN + 0.10 * i
        if t < a:
            return None
        return 420.0 * (1 - eout(clamp((t - a) / 0.45), 3.0))

    def strip_slide(self, i, t):
        a = STRIPS_IN + 0.09 * i
        if t < a:
            return None
        return -360.0 * (1 - eout(clamp((t - a) / 0.42), 3.0))

    # ---- things that stand ---------------------------------------------------------------------------------------
    def standing_ch1(self, cam, t):
        kit = self.kit
        out = [self.ck.clock_item(cam, max(t, 84.0))]
        y70 = self.in_1970(t)
        for i, (x, L, w) in enumerate(HOUSES):
            if not y70 and i != MED:
                continue
            s = self.house_slide(i, t)
            if s is None:
                continue
            out.append(house_item(cam, x, HOUSE_Y, w, kit, slide=s))
        if y70 and t >= PIN70 - 0.28:
            x, L = STRIPS[MED]
            h = 140.0 * ein(clamp((PIN70 - t) / 0.28), 1.6) if t < PIN70 else 0.0
            out.append(craft.pin_item(cam, x, STRIP_Y0 + 8.0, h, scale=1.25))
        if not y70:
            x = STRIP25_X
            out.append(craft.pin_item(cam, x, STRIP25_Y0 + 8.0, 0.0, scale=1.25))
            Lt = self.tag_len(MED, t)
            ws = _win(t, SIDE)
            if RECEIPT[0] <= t and TAG_Y0 + Lt < receipt_clip(cam, HOUSES[MED][0]) - 150.0:
                rr = 15.0 * (1 + 0.8 * ws)
                out.append(roll_item(cam, HOUSES[MED][0], TAG_Y0 + Lt + rr, r=rr, width=round(26.0 * (1 + 4.6 * ws), 1)))
            Ls = self.strip_len(MED, t)
            if GROW25[0] <= t < GROW25[1] + 0.4 and ws > 0:
                out.append(roll_item(cam, x, STRIP25_Y0 + Ls + 9.0 * (1 + ws), r=9.0 * (1 + ws), width=round(32.0 * (1 + 3.5 * ws), 1),
                                     rgb=(lerp(0.80, 0.90, ws), lerp(0.86, 0.94, ws), lerp(0.74, 0.83, ws))))
            elif GROW25[0] <= t < GROW25[1] + 0.4:
                out.append(roll_item(cam, x, STRIP25_Y0 + Ls + 9.0, r=9.0, width=32.0, rgb=(0.80, 0.86, 0.74)))
        for tb in self.tabs:
            it = tb.item(cam, t)
            if it is not None:
                out.append(it)
        return out

    def standing_ch2(self, cam, t, eras=('1970', '2025')):
        kit = self.kit
        out = [house_item(cam, HOUSE2[0], HOUSE2[1], 200.0, kit)]
        # the price post and its tag on a thread
        px, py = POST
        out.append(craft.mesh_item(cam, [m.moved(None, (px, py, 0.0)) for m in _post_meshes()], at=(px, py, 120.0),
                                   albedo_fns=None))
        lifts = sum(eout(clamp((t - a) / 0.22), 2.0) for a in LIFTS)
        zn = NOTCH[0] + NOTCH[1] * lifts
        sway = 2.5 * math.sin(2 * math.pi * 0.7 * t) * math.exp(-max(0.0, t - LIFTS[-1]) / 2.0) if t > LIFTS[0] else 0.8 * math.sin(2 * math.pi * 0.5 * t)
        out.append(self.hang_tag(cam, px + 2.0, py + 8.0, zn, sway))
        if t >= GOODS_OFF:                   # r2: the cut to the stacks; the house and its price stay, the ingredients do not
            hd = self.heading_item(cam, t)
            if hd is not None:
                out.append(hd)
            return out + self.stack_items(cam, t, eras)
        # lumber, stakes, buyers
        if t >= BUILD - 0.45:
            u = eout(clamp((t - (BUILD - 0.45)) / 0.45), 2.6)
            x, y, d = LUMBER
            for k, (dx, dy, dz, dd) in enumerate([(0, 0, 0, 0), (6, -44, 0, 3), (-4, -20, 20, -6)]):
                drop = 90.0 * (1 - eout(clamp((t - (BUILD - 0.45) - 0.08 * k) / 0.37), 2.0))
                out.append(bundle_item(cam, kit, x + dx - 260 * (1 - u), y + dy, dz + drop, 1.0, d + dd, k, size=(220.0, 36.0, 20.0), wood=True))
        if t >= LAND - 0.10:
            x, y, d = PARCEL
            a = math.radians(d)
            for k, (sx, sy) in enumerate([(-82, -52), (82, -52), (82, 52), (-82, 52)]):
                tk = LAND - 0.10 + 0.09 * k
                if t < tk:
                    continue
                h = 120.0 * (1 - eout(clamp((t - tk) / 0.18), 2.0))
                wx, wy = x + sx * math.cos(a) - sy * math.sin(a), y + sx * math.sin(a) + sy * math.cos(a)
                stake = craft.box(-3.0, -3.0, 0.0, 3.0, 3.0, 62.0, craft.MAPLE).moved(None, (wx, wy, h))
                out.append(craft.mesh_item(cam, [stake], at=(wx, wy, 30.0 + h)))
                out.append(self.flag_item(cam, wx, wy, 62.0 + h))
        for k, (bx, by, bd, bh) in enumerate(BUYERS_AT):
            tk = BUYERS + 0.12 * k
            if t < tk - 0.05:
                continue
            st = eout(clamp((t - tk) / 0.30), 2.6)
            press = math.sin(math.pi * clamp((t - (COMPETE + 0.07 * k)) / 0.55))      # r2: the queue leans in, front to back
            out.append(self.buyer_item(cam, bx, by, bd, bh, 80.0 * (1 - st), k, press=press))
        # index tabs at the front edge: each stands up as its ingredient is named, and is clipped on "each"
        for k, (word, x, p, w) in enumerate(self.index):
            tk = INDEX_UP[k]
            if t < tk - 0.25:
                continue
            u = eout(clamp((t - (tk - 0.25)) / 0.25), 3.0)
            out.append(self.index_item(cam, x, p, w, u))
            if t >= CLIPS[k]:
                out.append(clip_item(cam, x, GLASS[3] + 8.0, drop=30.0 * (1 - eout(clamp((t - CLIPS[k]) / 0.12), 2.0))))
        return out

    def standing_ch3(self, cam, t):
        return self.standing_ch2(cam, t, ('1970', '2025', '1981'))

    def stack_times(self, era, n, land):
        times = [land - 0.30 * (n - 1 - k) for k in range(n)]
        if era == '1970':                    # r2: the first year lands on "pay", the rest as 2.7 is counted
            times[0] = FIRST_PAY
        return times

    def stack_items(self, cam, t, eras):
        kit = self.kit
        out = []
        for era in eras:
            sx, sy, yrs, land = STACKS[era]
            n = int(math.ceil(yrs - 1e-6))
            times = self.stack_times(era, n, land)
            z = 0.0
            for k in range(n):
                frac = min(1.0, yrs - k)
                tk = times[k]
                if t < tk - 0.30:
                    break
                fall = 160.0 * (1 - ein(clamp((t - (tk - 0.30)) / 0.30), 2.2))
                bounce = 2.0 * math.sin(clamp((t - tk) / 0.12) * math.pi) if t > tk else 0.0
                rng = np.random.default_rng({'1970': 10, '1981': 20, '2025': 30}[era] + k)
                dx, dy, dd = rng.uniform(-4, 4), rng.uniform(-3, 3), rng.uniform(-3.0, 3.0)
                out.append(bundle_item(cam, kit, sx + dx, sy + dy, z + fall + bounce, frac, dd, k))
                z += BUNDLE[2] * frac
            it = self.stack_tabs[era].item(cam, t)
            if it is not None:
                out.append(it)
        return out

    def hang_tag(self, cam, x, y, zn, sway):
        """The price tag hanging from a peg of the post by a V of thread, big enough to read: each lift is a peg."""
        kit, tb = self.kit, self._tag_paths
        sc = 0.85
        w, h = ts.TAG_W * sc, ts.TAG_H * sc
        peg = np.array((x, y + 22.0, zn))
        drop = 30.0
        a = math.radians(sway)
        Uv = np.array((math.cos(a), 0.0, math.sin(a)))
        Vv = np.array((math.sin(a), 0.0, -math.cos(a)))
        top_c = peg + Vv * drop + np.array((0.0, 2.0, 0.0))
        O = top_c - Uv * w / 2
        N = np.array((0.0, 1.0, 0.0))
        centre = O + Uv * w / 2 + Vv * h / 2
        k = self.W / 1920.0

        def draw(c, cam, light):
            rgb = _face_rgb(cam, light, centre, N, (rd.LEDGER[0] / 255.0 * 0.92, rd.LEDGER[1] / 255.0 * 0.92, rd.LEDGER[2] / 255.0 * 0.92))
            p0 = cam.proj(*peg)
            th = stroke(lin4(0.36, 0.30, 0.20), 1.6 * k)
            for e in (O + Uv * 0.16 * w, O + Uv * 0.84 * w):
                p1 = cam.proj(*e)
                c.drawLine(p0[0], p0[1], p1[0], p1[1], th)
            c.save()
            c.setMatrix(cam.plane_matrix(O, Uv, Vv))
            c.scale(sc, sc)
            c.translate(ts.TAG_W / 2, ts.TAG_H / 2)
            c.drawPath(tb['body'], kit.paper(tuple(craft.enc(float(v)) for v in rgb), 300, None, 0.6))
            c.drawPath(tb['body'], stroke(lin4(*np.clip(rgb * 1.3, 0, 1.2), 0.6), 1.2))
            ink = fill(lin4(*(np.asarray((0.16, 0.15, 0.14)) * rgb * 1.2)))
            c.drawPath(tb['price'], ink)
            c.drawPath(tb['house'], ink)
            for e in (-ts.TAG_W * 0.34, ts.TAG_W * 0.34):
                c.drawCircle(e, -ts.TAG_H / 2 + 9.0, 3.2, fill(lin4(*(rgb * 0.25))))
            c.restore()

        def depth(c, cam, code):
            c.save()
            c.setMatrix(cam.plane_matrix(O, Uv, Vv))
            c.scale(sc, sc)
            c.translate(ts.TAG_W / 2, ts.TAG_H / 2)
            c.drawPath(tb['body'], fill(craft.argb4(code)))
            c.restore()

        def shadow(c, through):
            if not through:
                c.drawOval(skia.Rect.MakeLTRB(x - w / 2 + 20, y + 18, x + w / 2 + 40, y + 60), soft(skia.Color4f(0, 0, 0, 0.20), 16.0))
        return craft.Item(float(np.linalg.norm(centre - cam.E)), draw, depth, shadow)

    def flag_item(self, cam, x, y, z):
        """Survey flagging on a stake."""
        O = np.array((x + 3.0, y, z - 2.0))
        U = np.array((0.94, 0.0, -0.34))
        V = np.array((0.0, 0.0, -1.0))
        path = craft.poly([(0, 0), (24, 3), (2, 13)])
        N = np.array((0.0, 1.0, 0.0))

        def draw(c, cam, light):
            rgb = _face_rgb(cam, light, O, N, (0.85, 0.12, 0.06))
            c.save()
            c.setMatrix(cam.plane_matrix(O, U, V))
            c.drawPath(path, fill(lin4(*rgb)))
            c.restore()
        return craft.Item(float(np.linalg.norm(O - cam.E)), draw, None, None)

    def buyer_item(self, cam, x, y, deg, h, rise, k, press=0.0):
        """A paper buyer: a cut-out figure (head, shoulders, a coat; one with a hat, one with a bag) in dark card.
        r2: darker card and a warm lit edge so the figure reads as a silhouette on the bright glass; press 0..1 leans it in."""
        w = h * 0.56
        cx = w / 2
        hr = h * 0.085
        hy = h * 0.14
        p = skia.Path()
        p.addCircle(cx, hy, hr)
        coat = skia.Path()
        coat.moveTo(cx - hr * 0.55, hy + hr * 0.9)                 # neck
        coat.lineTo(cx - h * 0.17, hy + hr * 1.55)                 # shoulder
        coat.quadTo(cx - h * 0.21, hy + hr * 1.8, cx - h * 0.20, hy + hr * 3.0)
        coat.lineTo(cx - h * 0.21, h * 0.76)                       # the hem of the coat
        coat.lineTo(cx - h * 0.075, h * 0.76)
        coat.lineTo(cx - h * 0.07, h)                              # legs
        coat.lineTo(cx - h * 0.015, h)
        coat.lineTo(cx, h * 0.80)
        coat.lineTo(cx + h * 0.015, h)
        coat.lineTo(cx + h * 0.07, h)
        coat.lineTo(cx + h * 0.075, h * 0.76)
        coat.lineTo(cx + h * 0.21, h * 0.76)
        coat.lineTo(cx + h * 0.20, hy + hr * 3.0)
        coat.quadTo(cx + h * 0.21, hy + hr * 1.8, cx + h * 0.17, hy + hr * 1.55)
        coat.lineTo(cx + hr * 0.55, hy + hr * 0.9)
        coat.close()
        p = skia.Op(p, coat, skia.PathOp.kUnion_PathOp)
        if k % 3 == 0:                                               # a hat
            hat = skia.Path()
            hat.addRect(skia.Rect.MakeLTRB(cx - hr * 1.75, hy - hr * 0.55, cx + hr * 1.75, hy - hr * 0.25))
            hat.addRect(skia.Rect.MakeLTRB(cx - hr * 1.0, hy - hr * 1.55, cx + hr * 1.0, hy - hr * 0.4))
            p = skia.Op(p, hat, skia.PathOp.kUnion_PathOp)
        if k % 3 == 1:                                               # a bag on its strap
            bag = skia.Path()
            bag.addRect(skia.Rect.MakeLTRB(cx + h * 0.20, h * 0.50, cx + h * 0.34, h * 0.66))
            strap = skia.Path()
            strap.addRect(skia.Rect.MakeLTRB(cx + h * 0.16, hy + hr * 1.6, cx + h * 0.20, h * 0.52))
            p = skia.Op(p, skia.Op(bag, strap, skia.PathOp.kUnion_PathOp), skia.PathOp.kUnion_PathOp)
        alb = [(0.060, 0.050, 0.042), (0.040, 0.050, 0.070), (0.080, 0.045, 0.036), (0.050, 0.058, 0.046), (0.070, 0.052, 0.060)][k % 5]
        seam = skia.Path()                                           # the coat's front edge and a collar, scored in the card
        seam.moveTo(cx, hy + hr * 1.3)
        seam.lineTo(cx, h * 0.74)
        seam.moveTo(cx - hr * 0.9, hy + hr * 1.4)
        seam.lineTo(cx, hy + hr * 2.4)
        seam.lineTo(cx + hr * 0.9, hy + hr * 1.4)

        def ink_fn(c, rgb, p=p, seam=seam):
            c.drawPath(seam, stroke(lin4(*(rgb * 0.45)), 0.9))
            e = stroke(lin4(0.95, 0.62, 0.30, 0.9), 1.6)               # the cut edge catches the lamp: a warm rim
            e.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.6))
            c.drawPath(p, e)
        return card_item(cam, self.kit, (x, y), deg, w, h, p, alb, lean=lerp(0.0, 80.0, rise / 80.0) - 7.0 * press, ink_fn=ink_fn)

    def index_item(self, cam, x, p, w, u):
        """An index tab clipped to the table's front edge, standing up off it."""
        h = 64.0
        y = GLASS[3] + 8.0

        def ink_fn(c, rgb):
            c.drawPath(p, fill(lin4(*(np.asarray((0.16, 0.15, 0.14)) * rgb * 1.2))))
        path = craft.rect_path(0, 0, w, h, 4.0)
        lp = skia.Path()
        lp.addPath(p, w / 2, h * 0.64 + 6.0)
        p_shift = lp
        alb = (0.92, 0.86, 0.66)
        it = card_item(cam, self.kit, (x, y + 45.0 * (1 - u)), 0.0, w, h, path, alb, lean=8.0,
                       ink_fn=lambda c, rgb: c.drawPath(p_shift, fill(lin4(*(np.asarray((0.10, 0.09, 0.08)) * 1.0)))))
        return it

    # ---- the 2025 income in gold (finishing pass) ---------------------------------------------------------------------
    def _income_gold(self, L, cam, t):
        """The 2025 pay strip lit gold from "income" on, and its length stepped out along the receipt (ticks)."""
        if self.in_1970(t) or t < INCOME25 or t >= 116.0:
            return L
        g = ss(clamp((t - INCOME25) / 0.35))
        ws = _win(t, SIDE)
        surf = skia.Surface(self.W, self.H)
        c = surf.getCanvas()
        c.clear(skia.Color4f(0, 0, 0, 0))
        c.setMatrix(cam.matrix())
        p = skia.Paint(AntiAlias=True, Color=skia.ColorWHITE)
        Ls = self.strip_len(MED, t)
        hw = STRIP_W / 2 * (1.0 + 3.8 * ws)
        c.drawRect(skia.Rect.MakeLTRB(STRIP25_X - hw, STRIP25_Y0, STRIP25_X + hw, STRIP25_Y0 + Ls), p)
        strip = surf.toarray()[..., 3].astype(np.float32) / 255.0
        c.clear(skia.Color4f(0, 0, 0, 0))
        xr = HOUSES[MED][0]
        y1 = min(TAG_Y0 + self.tag_len(MED, t), receipt_clip(cam, xr))
        kr = 1.0 + 5.0 * ws
        any_tick = False
        for k, tk in enumerate(TICKS25):
            yk = TAG_Y0 + 870.0 * (k + 1)
            if t < tk or yk > y1:
                continue
            u = eout(clamp((t - tk) / 0.16), 2.2)
            half = (12.0 * kr + 26.0) * u
            th = 7.0 * kr
            c.drawRoundRect(skia.Rect.MakeLTRB(xr - half, yk - th / 2, xr + half, yk + th / 2), th / 2, th / 2, p)
            any_tick = True
        ticks = surf.toarray()[..., 3].astype(np.float32) / 255.0 if any_tick else None
        _, A = craft.read_lin(self.lt.sS)                   # what stands on the glass in front keeps its own light
        vis = np.clip(1.0 - A, 0.0, 1.0)
        gold = np.asarray(GOLD_DEEP, np.float32)
        m = strip * vis * np.float32(g)
        halo = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9.0 * self.W / 1920.0)),
                          np.float32) / 255.0
        L = L * (1.0 - 0.82 * m)[..., None] + (m * GOLD_LEVEL)[..., None] * gold
        L += (np.clip(halo - m, 0.0, 1.0) * 0.20)[..., None] * np.asarray(GOLD_INC, np.float32)
        if ticks is not None:
            mt = ticks * vis
            L = L * (1.0 - 0.90 * mt)[..., None] + (mt * GOLD_LEVEL * 1.15)[..., None] * gold
        return L

    # ---- one frame -----------------------------------------------------------------------------------------------
    def cam_at(self, t):
        if t < 85.07:
            return ck.cam_at(t)
        if t < 120.0:
            if 101.09 < t < DIP25 + 6 / 30.0:          # the two dark frames of the dip keep the clock's view, so the cut lands
                t = 101.09                               # with the change of set (r2 final check: 101.100 and 101.133)
            return _keys(t, CAM1)
        if t < 190.0:
            return _keys(t, CAM2)
        return _keys(t, CAM3)

    def look(self, t):
        lamp, amb = self.era_mix(t)
        d = 1.0
        if t < 120.0:
            d = dip(t, DIP70) if t < DIP25 else dip(t, DIP25)
        v = 1.0 + 0.006 * math.sin(2 * math.pi * 7.3 * t)
        return craft.Look(lamp=lamp, gain=0.90 * v * d, amb=amb, amb_gain=0.62 * (0.08 + 0.92 * d), window=3.5 * (0.1 + 0.9 * d))

    def light(self, t):
        eye, target, lens = self.cam_at(t)
        cam = craft.Cam.look(self.W, self.H, eye, target[:2], lens, target[2] if len(target) > 2 else 0.0)
        self._cam, self._target = cam, target
        if t < DIP70 + 5 / 30.0:                     # the clock shot's table, as the lamp goes down
            self.ck.years = None
            return self.lt.light(cam, lambda c, th: self.ck.draw_table(c, t, th), self.ck.standing(cam, t), self.ck.look(t))
        if t < 120.0 and _win(t, POOL) > 0:
            L = self.lt.light(cam, lambda c, th: self.flat_ch1(c, t, th), self.standing_ch1(cam, t), self.look(t))
            return self._income_gold(self._pool(L, cam, _win(t, POOL)), cam, t)
        if t < 120.0:
            L = self.lt.light(cam, lambda c, th: self.flat_ch1(c, t, th), self.standing_ch1(cam, t), self.look(t))
            return self._income_gold(L, cam, t)
        if t < 190.0:
            flat, items = (lambda c, th: self.flat_ch2(c, t, th)), self.standing_ch2(cam, t)
        else:
            flat, items = (lambda c, th: self.flat_ch2(c, t, th)), self.standing_ch3(cam, t)
        return self.lt.light(cam, flat, items, self.look(t))

    def frame(self, f):
        if not any(a <= f <= b for a, b in RANGES):
            raise ValueError('lowtable: frame %d is outside %s' % (f, RANGES))
        t = f / FPS
        L = self.light(t)
        tg = self._target
        fz = float((np.array((tg[0], tg[1], tg[2] if len(tg) > 2 else 0.0)) - self._cam.E) @ self._cam.f)
        return self.lt.finish(L, f, fz)


def _events():
    ev = [(DIP70, 'lamp dips; comes back gold (1970)'),
          (HOUSES_IN, 'five paper houses slide in, in order of price (paper slide x5)'),
          (TAG70 - 0.55, 'flip tab stands up (blank)'),
          (TAG70, 'flip: ABOUT $23,000 / MEDIAN NEW HOME, 1970'),
          (STRIPS_IN, 'five pay strips slide in (paper slide x5)'),
          (91.55, 'tab laid face down (card tap)'),
          (PAY70 - 0.55, 'flip tab stands up (blank)'),
          (PIN70, 'brass pin into the median pay strip'),
          (PAY70, 'flip: UNDER $9,000 A YEAR / MEDIAN HOUSEHOLD, 1970'),
          (TEAR, 'tear: a tenth torn off the pay strip'),
          (INTO_ENV[1], 'the tenth slips into the savings envelope'),
          (95.25, 'tab laid face down (card tap)'),
          (SWEEP70[1] - 0.75, 'flip tab stands up (blank)')]
    ev += [(round(x, 3), 'clock hand steps one year (tick)') for x in tick_times(SWEEP70[0], SWEEP70[1], 5.4)]
    ev += [(SWEEP70[1], 'flip: 5.4 \u00b7 1970'),
           (DIP25, 'lamp dips; comes back teal (2025); the other houses and strips are gone'),
           (RECEIPT[0], 'receipt starts unrolling towards the lens (paper roll)'),
           (RECEIPT[1] - 0.45, 'flip tab stands up (blank)'),
           (RECEIPT[1], 'flip: ABOUT $417,000 / MEDIAN NEW HOME, 2025'),
           (107.95, 'tab laid face down (card tap); the camera rises and swings round to the side'),
           (109.0, 'side view: the $417,000 label stands up at the receipt\'s far end, already showing (card)'),
           (GROW25[1] - 0.45, 'flip tab stands up (blank)'),
           (GROW25[0], 'pay strip unrolls (paper roll, shorter)'),
           (GROW25[1], 'flip: ABOUT $87,000 A YEAR / MEDIAN HOUSEHOLD, 2025')]
    ev += [(round(x, 3), 'clock hand steps one year (tick)') for x in tick_times(SWEEP25[0], SWEEP25[1], 9.5)]
    ev += [(112.52, 'cut from the side view to the clock (the two labels stay behind in the other view)'),
           (SWEEP25[1] - 0.75, 'flip tab stands up (blank)'),
           (SWEEP25[1], 'flip: 9.5 \u00b7 2025'),
           (142.26, 'cut from the overhead blueprint to the low table'),
           (BUILD, 'lumber set down (wood on glass, three boards)'),
           (LAND, 'land parcel slides in; four survey stakes tapped in (x4, 0.09 s apart)'),
           (BUYERS, 'five paper buyers stand up, front of the queue first (paper, x5, 0.12 s apart)'),
           (COMPETE, 'the queue of buyers leans in (soft paper)')]
    ev += [(round(x - 0.25, 3), 'index tab stands up at the table edge (card)') for x in INDEX_UP]
    ev += [(x, 'price tag lifted a notch (thread, small brass click)') for x in LIFTS]
    ev += [(round(x + 0.12, 3), 'binder clip snaps onto the index tab at the table edge') for x in CLIPS]
    ev += [(GOODS_OFF, 'cut on "In years of pay" to the house, its price and the place of the stacks'),
           (HEAD_UP[0], 'heading card stands up behind the stacks (card)')]
    sc = Scene.__new__(Scene)
    for era in ('1970', '2025', '1981'):
        sx, sy, yrs, land = STACKS[era]
        n = int(math.ceil(yrs - 1e-6))
        ev += [(round(x, 3), 'bundle of pay lands on the stack (%s)' % era) for x in sc.stack_times(era, n, land)]
        up = EIGHTIES + 0.45 if era == '1981' else land - 0.9
        ev += [(round(up, 3), 'flip tab stands up (blank)'), (land, 'flip: %.1f \u00b7 %s' % (yrs, era))]
    ev += [(EIGHTIES, 'amber begins to come into the empty place of 1981 (lamp warms halfway)'),
           (LAMP81, 'lamp warms to amber (1981)'), (CARD2[0], 'chapter two card slides onto the glass (paper slide)')]
    return sorted(ev)


EVENTS = _events()


if __name__ == '__main__':
    import time
    if sys.argv[1] == 'still':
        W, H = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (1920, 1080)
        sc = Scene(W, H)
        for tt in [float(v) for v in sys.argv[2].split(',')]:
            t0 = time.time()
            Image.fromarray(sc.frame(int(round(tt * FPS)))).save(sys.argv[3].replace('%', '%06.2f' % tt), quality=90)
            print('t=%.2f %.2f s' % (tt, time.time() - t0), flush=True)
    elif sys.argv[1] == 'events':
        for t, e in EVENTS:
            print('%7.2f  %s' % (t, e))
