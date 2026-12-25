#!/usr/bin/env python3
"""Chapter 1: "It isn't the same house" (film 115.91 to 142.23 s, frames 3477 to 4267).

Seen from straight above the light table, as the opening's table shots are. A blueprint is unrolled over the glass
and pinned at its corners with domed brass pins; the lamp shines through it, so the cyanotype paper glows blue,
its fibres show and its white lines are the brightest thing on it. From its first second it shows a 1981
single-family plan of 1,560 square feet (52 by 30 feet of living space, a one-car garage beside it): labelled rooms,
furniture in plan, doors with their swings, windows, a car in the garage.

    115.91  the roll is already crossing the glass; it runs out, the free edge drops, two pins go in
    117.0   "or built in the same places": a street-grid card slides in beside the plan; its map pin is pulled out of
            one block and pressed into another (the old hole stays lit). No direction, no place is claimed.
    121.3   "fifteen hundred and sixty": a split-flap label lands at the top: ABOUT 1,560 SQ FT | 1981
    122.9   "square feet": a one-foot grid sweeps across the floor (the garage is not counted)
    126.9   "over 2,500": the walls slide out into the 2014 plan (70 by 36 feet, a two-car garage). Furniture keeps its
            size, so the growth reads: the same car, the same beds, the same three-foot doors. A fourth bedroom opens
            between two walls, the kitchen opens to the living room, a second car rolls in. The 1981 outline stays as
            a dashed ghost. The label flips value and year together: OVER 2,500 SQ FT | 2014, landing on "2,500".
    131.4   "shrinking since": the walls pull in a little (no number); the label is taken away
    132.8   the camera follows to one square of the floor in the living room, which is scored round
    137.6   "price per square foot": the square foot lifts off the plan towards the lens, its shadow growing below it,
            the hole it leaves lit by the lamp; a price strip slides out from under it
    139.6   "rose nearly 38%": the strip grows by nearly 38% (the 2020 end stays as a dashed line); a label lands on
            "38%": NEARLY +38% | 2020 TO 2025. Held to the cut at 142.23.

The lamp is warm for 1981, a neutral white for 2014 and the modern teal from "2020 to 2025".

How a frame is made (as in opening/table_shots.py, whose kit this uses): the table is drawn twice with Skia at the
frame's own size, as what each point lets through of the lamp below (T) and what it gives back of the dim light
above (C); a third drawing holds what glows by itself (E: the glass edge, the pin holes, the cut, glints). In linear
light: L = T x lamp x fall-off + C x room light + E; then the paper theater's bloom and film curve. Things lifted
towards the lens are drawn larger about the middle of the frame, with their shadows on the paper below.

    Scene(W, H).frame(f)   uint8 RGB (H, W, 3) for film frame f (3477..4267), caption-free and tag-free
    EVENTS                 [(film seconds, what)] for sound
    blueprint.py still T[,T...] OUT_%.jpg [W H] [--cap]     (--cap draws the tag and caption over the still)

The room layouts are illustrative (the tag says so); only the two areas, the years and the 38% are figures, all
from the locked narration (lines c1_05.1 to c1_05.3).
"""
import math
import os
import sys

import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
RD = os.path.dirname(PROD)
for _p in (os.path.join(PROD, 'opening'), PROD, RD):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import table_shots as ts                    # noqa: E402  (the kit: paper paints, type, dust, fall-off)
import lightbox as lb                       # noqa: E402
import common                               # noqa: E402

FPS = common.FPS
F0, F1 = 3477, 4267                         # film frames of this shot, inclusive
T0, T1 = F0 / FPS, (F1 + 1) / FPS
SHUTTER = 0.5 / FPS
BLOOM, THRESH, EXPOSURE, GRAIN = 0.70, 0.78, 1.55, 0.014      # the paper theater's finish (film.py)

ss, ramp, lerp, clamp, eout, ein = lb.ss, lb.ramp, lb.lerp, lb.clamp, lb.eout, lb.ein
_e, _fill, _stroke, _soft, _rr, _SRGB = ts._e, ts._fill, ts._stroke, ts._soft, ts._rr, ts._SRGB
F_LAB, F_LABB, F_FIG = ts.F_LAB, ts.F_LABB, ts.F_FIG

# ---- the words ------------------------------------------------------------------------------------------------------
_TM = common.timing()


def W(line, n):
    return common.word(line, n, _TM)


W_HOUSE = W('c1_05.1', 4)          # 116.63 "house,"
W_OR = W('c1_05.1', 5)             # 117.03 "or"
W_BUILT = W('c1_05.1', 6)          # 117.57 "built"
W_SAME = W('c1_05.1', 9)           # 118.35 "same" (places)
W_NEW = W('c1_05.2', 0)            # 119.87
W_FIFTEEN = W('c1_05.2', 5)        # 121.33
W_SQUARE = W('c1_05.2', 9)         # 122.93
W_1981 = W('c1_05.2', 12)          # 124.47
W_OVER = W('c1_05.2', 14)          # 126.89
W_2500 = W('c1_05.2', 15)          # 127.11
W_2014 = W('c1_05.2', 17)          # 128.79
W_SHRINK = W('c1_05.3', 2)         # 131.42
W_SINCE = W('c1_05.3', 3)          # 131.78
W_YET = W('c1_05.3', 4)            # 132.78
W_2020 = W('c1_05.3', 6)           # 133.20
W_2025 = W('c1_05.3', 8)           # 134.90
W_PRICE = W('c1_05.3', 11)         # 137.62
W_SQFT = W('c1_05.3', 13)          # 138.30 "square"
W_ROSE = W('c1_05.3', 16)          # 139.64
W_38 = W('c1_05.3', 18)            # 140.42

# ---- when things happen (film seconds) --------------------------------------------------------------------------------
ROLL = (115.694, 116.40)                  # the roll's run; it is already moving at the cut
FLOP = (116.40, 116.58)                     # the free edge drops flat
PINS_R = (116.50, 116.68)                   # the two right-hand pins go in (contact)
MAP_IN = (W_OR - 0.20, W_OR + 0.26)         # the map card slides in beside the plan
MAP_PULL = (W_BUILT - 0.04, W_BUILT + 0.24)  # the pin is pulled
MAP_MOVE = (W_BUILT + 0.22, W_SAME - 0.06)  # carried to another block
MAP_PRESS = W_SAME + 0.05                   # pressed in
MAP_OUT = (W_NEW - 0.40, W_NEW + 0.10)      # the card is drawn away before "New homes grew"
CARD_IN = (W_FIFTEEN - 0.10, W_FIFTEEN + 0.20)   # the size label lands
GRID = (W_SQUARE, W_SQUARE + 0.95)          # the one-foot grid sweeps across the floor
GROW = (W_OVER + 0.02, W_2500 + 0.72)       # the walls slide out
FLIP = (W_2500 + 0.02, W_2500 + 0.27)       # value and year flip together, landing on "2,500"
CAR2 = (W_2500 + 0.42, W_2500 + 1.35)       # the second car rolls into the new bay
SHRINK = (W_SHRINK - 0.02, W_SINCE + 0.62)  # the walls pull in a little
CARD_OUT = (W_SHRINK + 0.05, W_SHRINK + 0.90)
PUSH = (W_SINCE + 0.75, 136.75)             # the camera follows to one square foot
SCORE = (W_2020 + 0.15, W_2020 + 1.05)      # the square is scored round
LIFT = (W_PRICE - 0.08, W_PRICE + 1.00)     # it lifts towards the lens
STRIP = (W_SQFT + 0.05, W_SQFT + 0.55)      # the price strip slides out from under it
STRETCH = (W_ROSE, W_38 - 0.02)             # the strip grows by nearly 38%
LAB38 = (W_38 - 0.18, W_38 + 0.06)          # the label lands on "38%"
LAMP_81 = (T0 + 0.6, W_FIFTEEN + 0.3)       # the lamp warms for 1981
LAMP_14 = (W_OVER, W_2500 + 0.5)            # a neutral white for 2014
LAMP_25 = (W_2020, W_2025 + 0.2)            # modern teal from "2020 to 2025"

EVENTS = [
    (T0, 'cut in: overhead on the glass; the blueprint roll is already running out over it (paper unrolling on glass)'),
    (ROLL[1], 'the roll runs out; the free edge drops flat on the glass (soft paper slap)'),
    (PINS_R[0], 'brass pin pressed through the paper into the board (top right)'),
    (PINS_R[1], 'brass pin pressed in (bottom right)'),
    (MAP_IN[0], 'map card slides in over the blueprint (card on paper)'),
    (MAP_IN[1], 'map card stops'),
    (MAP_PULL[0], 'map pin pulled out of the card (small pluck)'),
    (MAP_PRESS, 'map pin pressed into another block (small push)'),
    (MAP_OUT[0], 'map card drawn away to the right'),
    (CARD_IN[1], 'the size label lands on the blueprint (card tap): ABOUT 1,560 SQ FT | 1981'),
    (GRID[0], 'one-foot grid sweeps across the floor (very light chalk or a shimmer)'),
    (GROW[0], 'walls slide out (paper slides, a wooden rule) to the 2014 plan'),
    (FLIP[0], 'split-flap: value and year flip together (clack), landing at %.2f: OVER 2,500 SQ FT | 2014' % FLIP[1]),
    (GROW[1], 'walls settle'),
    (CAR2[0], 'second car rolls into the new garage bay (tiny, soft)'),
    (SHRINK[0], 'walls pull in a little (short paper slide)'),
    (CARD_OUT[0], 'the size label is pulled up and off the top edge'),
    (PUSH[0], 'camera starts to follow to one square foot in the living room (no sound, or air)'),
    (SCORE[0], 'one square foot scored round with a blade (fine scratch, 0.9 s)'),
    (LIFT[0], 'the square foot lifts off the plan (paper peel, then air)'),
    (STRIP[0], 'price strip slides out from under it (paper slide)'),
    (STRETCH[0], 'price strip grows by nearly 38% (paper pulled, ratchet)'),
    (LAB38[1], 'label lands on "38%": NEARLY +38% | 2020 TO 2025 (card tap)'),
    (T1 - 1.0 / FPS, 'cut out (142.23); the next shot is the low camera on the glass'),
]
EVENTS.sort(key=lambda e: e[0])

# ---- the table, in table units (the frame is 1920 x 1080 of them at the base framing) --------------------------------
GLASS = (36.0, 26.0, 1884.0, 1300.0)        # the lit glass; beyond it the table's dark wooden frame
SHEET = (128.0, 90.0, 1792.0, 1040.0)       # the blueprint
PIN_IN = 34.0
PIN_R = {'brass': 25.0, 'red': 20.0}          # domed pin heads, radius in table units
LAMP_AT = (960.0, 560.0, 700.0)             # the lamp under the glass and the width of its pool
LAMP_BROAD = 760.0                           # the broad pool's width
LAMP_CORE = (400.0, 0.55, 0.85)              # the hot core: width, strength; the broad pool's share
GLASS_DIM = 0.20                             # the bare glass lets through a little less than the paper's lamp needs
BLEED = (1.8, 0.55)                          # light spreading in the paper: blur (table units), how much
LAMP_WARM = (1.00, 0.76, 0.48)              # 1981
LAMP_START = (1.00, 0.90, 0.76)             # before a year is named
LAMP_NEUTRAL = (0.98, 0.96, 0.92)           # 2014
LAMP_TEAL = (0.58, 0.93, 1.00)              # 2025
AMB_WARM, AMB_NEUTRAL, AMB_TEAL = (1.00, 0.84, 0.62), (1.00, 0.96, 0.90), (0.80, 0.95, 1.00)
G_T, G_C, G_E = 1.42, 0.62, 1.0             # lamp, room light and glow gains

# the blueprint's own colours, as light: what it lets through (T) and its face in the room light (C)
BP_T = (0.008, 0.050, 0.180)                # cyanotype against the lamp
BP_C = (0.010, 0.040, 0.150)
LINE_T = (0.40, 0.50, 0.60)                 # the white lines: paper where the blue never formed
LINE_C = (0.66, 0.72, 0.78)
GHOST_T = (0.62, 0.42, 0.18)                # the 1981 outline, a warm grease pencil
GHOST_C = (0.85, 0.55, 0.22)
CARD_T = (0.090, 0.075, 0.053)              # cream card against the lamp
CARD_C = (0.86, 0.80, 0.68)
INK_C = (0.035, 0.032, 0.03)

# ---- the plans, in feet. x runs right, y runs from the back wall (0) to the front (36). -------------------------------
PF = 16.5                                    # table units per foot
PX0, PY0 = 960.0 - 46.0 * PF, 250.0          # the 2014 house, 92 by 36 feet, sits centred under the label
CX, CY = 46.0, 18.0                          # the middle of both houses

# 1981: 52 x 30 = 1,560 sq ft of living space, a one-car garage. 2014: 70 x 36 = 2,520 sq ft, a two-car garage.
ROOMS_81 = {
    'GARAGE': (14, 11, 26, 33),
    'KITCHEN': (26, 3, 38, 14), 'DINING': (38, 3, 48, 14), 'LIVING': (26, 14, 48, 33),
    'BATH': (48, 3, 56, 14), 'BATH2': (56, 3, 62, 14), 'BED1': (62, 3, 78, 14),
    'HALL': (48, 14, 78, 18),
    'BED2': (48, 18, 63, 33), 'BED3': (63, 18, 78, 33), 'BED4': (78, 18, 78, 33),
}
ROOMS_14 = {
    'GARAGE': (0, 12, 22, 36),
    'KITCHEN': (22, 0, 38, 14), 'DINING': (38, 0, 52, 14), 'LIVING': (22, 14, 52, 36),
    'BATH': (52, 0, 60, 14), 'BATH2': (60, 0, 70, 14), 'BED1': (70, 0, 92, 14),
    'HALL': (52, 14, 92, 18),
    'BED2': (52, 18, 66, 36), 'BED3': (66, 18, 79, 36), 'BED4': (79, 18, 92, 36),
}
EXT_81 = [(14, 11), (26, 11), (26, 3), (78, 3), (78, 33), (14, 33)]
EXT_14 = [(0, 12), (22, 12), (22, 0), (92, 0), (92, 36), (0, 36)]
SHRINK_K = (0.966, 0.955)                    # "shrinking since": a little, about the middle; no figure is shown
TILE = (40.0, 29.0)                          # the square foot that lifts (world feet; a free patch of living-room floor)
HOLE_T = (0.40, 0.40, 0.38)                  # the bare glass seen through the hole, as the lamp gets through
HOLE_HAIRS = [(s, p, l, k) for s, p, l, k in zip((0, 0, 1, 1, 2, 2, 2, 3, 3, 0), (0.18, 0.66, 0.30, 0.81, 0.12, 0.47, 0.88, 0.40, 0.72, 0.90),
              (0.08, 0.05, 0.07, 0.10, 0.06, 0.09, 0.05, 0.07, 0.06, 0.04), (0.03, -0.02, 0.02, -0.03, 0.02, -0.01, 0.03, -0.02, 0.01, 0.02))]
WI, WE = 0.40, 0.72                          # wall thickness, interior and exterior
DOOR = 3.0                                   # every door is the same person-sized three feet

# where the camera ends its follow, and how near the lens the square foot comes
CAM_END_S = 2.4
TILE_K = 4.8                                 # the lifted square foot is drawn this much larger (it is that much nearer)
TILE_AT = (650.0, 420.0)                     # where it hangs on the screen when lifted (1920 x 1080)


def fx(x):
    return PX0 + x * PF


def fy(y):
    return PY0 + y * PF


def _tile_world():
    return fx(TILE[0] + 0.5), fy(TILE[1] + 0.5)


def _cam_end():
    """The camera's last framing: the square foot sits where, lifted TILE_K times nearer, it lands on TILE_AT."""
    tx, ty = _tile_world()
    s = CAM_END_S
    gx = 960.0 + (TILE_AT[0] - 960.0) / TILE_K            # where its ground point must be on the screen
    gy = 540.0 + (TILE_AT[1] - 540.0) / TILE_K
    return tx - (gx - 960.0) / s, ty - (gy - 540.0) / s, s


def cam_at(t):
    u = ramp(t, *PUSH)                                      # it follows, then arrives and holds
    ex, ey, es = _cam_end()
    s = math.exp(lerp(0.0, math.log(es), u))
    # keep the tile's path on screen straight while the scale changes
    return lerp(960.0, ex, u), lerp(540.0, ey, u), s


# ---- the state of the plan at t ---------------------------------------------------------------------------------------
def grow_at(t):
    u = clamp((t - GROW[0]) / (GROW[1] - GROW[0]))
    if u <= 0:
        return 0.0
    if u >= 1:
        return 1.0
    v = eout(u, 2.6)                                        # pushed out fast, then eased to the stop
    return v + 0.012 * math.sin(math.pi * u) * (1 - u)      # a little weight as the walls settle


def shrink_at(t):
    return ss(ramp(t, *SHRINK))


def _rect_lerp(a, b, u):
    return tuple(lerp(p, q, u) for p, q in zip(a, b))


def _shr(x, y, k):
    return CX + (x - CX) * lerp(1.0, SHRINK_K[0], k), CY + (y - CY) * lerp(1.0, SHRINK_K[1], k)


def plan_at(u, k):
    """Rooms {name: (x0, y0, x1, y1)} and the outline [(x, y)], in feet, for growth u (1981 -> 2014) and shrink k."""
    rooms = {}
    for n in ROOMS_81:
        r = _rect_lerp(ROOMS_81[n], ROOMS_14[n], u)
        if k > 0:
            x0, y0 = _shr(r[0], r[1], k)
            x1, y1 = _shr(r[2], r[3], k)
            r = (x0, y0, x1, y1)
        rooms[n] = r
    ext = []
    for (ax, ay), (bx, by) in zip(EXT_81, EXT_14):
        x, y = lerp(ax, bx, u), lerp(ay, by, u)
        ext.append(_shr(x, y, k) if k > 0 else (x, y))
    return rooms, ext


# ---- drawing helpers ---------------------------------------------------------------------------------------------------
def _c4lin(rgb, a=1.0):
    return skia.Color4f(_e(rgb[0]), _e(rgb[1]), _e(rgb[2]), a)


def _mix(a, b, u):
    return tuple(lerp(p, q, u) for p, q in zip(a, b))


def _path_rect(x0, y0, x1, y1):
    p = skia.Path()
    p.addRect(skia.Rect.MakeLTRB(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)))
    return p


def _circle_path(x, y, r):
    p = skia.Path()
    p.addCircle(x, y, r)
    return p


def _union(paths):
    b = skia.OpBuilder()
    for p in paths:
        b.add(p, skia.PathOp.kUnion_PathOp)
    out = b.resolve()
    return out if out is not None else skia.Path()


def _poly(pts, close=True):
    p = skia.Path()
    for i, (x, y) in enumerate(pts):
        p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
    if close:
        p.close()
    return p


class Pen:
    """Paints for one drawing of the plan: mode 'T' (what the lamp gets through) or 'C' (the face in room light).
    Everything on the blueprint is white line on blue; alpha says how strongly a line was printed."""

    def __init__(self, kit, mode):
        self.kit, self.mode = kit, mode
        self.line_rgb = LINE_T if mode == 'T' else LINE_C
        self.ghost_rgb = GHOST_T if mode == 'T' else GHOST_C
        self._c = {}

    def _paint(self, rgb, a, width=None, dash=None, cap=False):
        key = (rgb, round(a, 3), width, dash, cap)
        if key not in self._c:
            p = skia.Paint(AntiAlias=True)
            p.setColor4f(_c4lin(rgb, a))
            if width is not None:
                p.setStyle(skia.Paint.kStroke_Style)
                p.setStrokeWidth(width)
                if cap:
                    p.setStrokeCap(skia.Paint.kRound_Cap)
                if dash is not None:
                    p.setPathEffect(skia.DashPathEffect.Make(list(dash), 0.0))
            self._c[key] = p
        return self._c[key]

    def line(self, a=0.9, w=0.085, dash=None):
        return self._paint(self.line_rgb, a, w, dash)

    def fill(self, a=1.0):
        return self._paint(self.line_rgb, a)

    def ghost(self, a=1.0, w=0.20, dash=(1.1, 0.7)):
        return self._paint(self.ghost_rgb, a, w, dash, True)

    def ghost_fill(self, a=1.0):
        return self._paint(self.ghost_rgb, a)


# ---- furniture, in feet, drawn about its own middle ------------------------------------------------------------------
def _rrect(c, x0, y0, x1, y1, r, p):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r), p)


def f_car(c, P, a=1.0):
    """A car, 15.5 by 6.3 feet, nose towards -y."""
    L, Wd = 15.5, 6.3
    x0, y0 = -Wd / 2, -L / 2
    _rrect(c, x0, y0, -x0, -y0, 1.25, P.fill(0.16 * a))
    _rrect(c, x0, y0, -x0, -y0, 1.25, P.line(0.95 * a, 0.10))
    # windscreen, roof, rear window
    ws = _poly([(-2.75, -2.6), (2.75, -2.6), (2.35, -0.9), (-2.35, -0.9)])
    c.drawPath(ws, P.fill(0.30 * a))
    c.drawPath(ws, P.line(0.85 * a, 0.07))
    _rrect(c, -2.35, -0.9, 2.35, 3.3, 0.5, P.line(0.85 * a, 0.07))
    rw = _poly([(-2.35, 3.3), (2.35, 3.3), (2.6, 4.6), (-2.6, 4.6)])
    c.drawPath(rw, P.fill(0.30 * a))
    c.drawPath(rw, P.line(0.85 * a, 0.07))
    c.drawLine(-2.2, -5.9, 2.2, -5.9, P.line(0.55 * a, 0.06))         # the hood's crease
    c.drawLine(-1.6, -7.0, -2.2, -5.9, P.line(0.45 * a, 0.05))
    c.drawLine(1.6, -7.0, 2.2, -5.9, P.line(0.45 * a, 0.05))
    for s in (-1, 1):                                                   # mirrors
        _rrect(c, s * 3.15 - (0.55 if s > 0 else 0), -2.4, s * 3.15 + (0 if s > 0 else 0.55), -1.9, 0.15, P.fill(0.8 * a))
    for s in (-1, 1):                                                   # wheels, just showing
        for wy in (-4.7, 4.4):
            c.drawRect(skia.Rect.MakeLTRB(s * 3.15 - 0.18, wy - 1.0, s * 3.15 + 0.18, wy + 1.0), P.fill(0.7 * a))


def f_bed(c, P, w, l, pillows, a=1.0):
    """A bed, head towards -y."""
    x0, y0, x1, y1 = -w / 2, -l / 2, w / 2, l / 2
    _rrect(c, x0, y0, x1, y1, 0.25, P.fill(0.10 * a))
    _rrect(c, x0, y0, x1, y1, 0.25, P.line(0.95 * a, 0.09))
    c.drawLine(x0, y0 + 0.45, x1, y0 + 0.45, P.line(0.7 * a, 0.06))   # headboard
    pw = (w - 0.6 - 0.3 * (pillows - 1)) / pillows
    for i in range(pillows):
        px = x0 + 0.3 + i * (pw + 0.3)
        _rrect(c, px, y0 + 0.7, px + pw, y0 + 1.85, 0.4, P.line(0.8 * a, 0.06))
    fy_ = y0 + 2.35                                                     # the turned-down cover
    c.drawLine(x0, fy_, x1, fy_, P.line(0.75 * a, 0.06))
    c.drawPath(_poly([(x1, fy_), (x1 - w * 0.42, fy_ + 1.0), (x1, fy_ + 1.6)], False), P.line(0.6 * a, 0.05))


def f_sofa(c, P, a=1.0, l=7.6, d=3.1):
    """A sofa, its back towards -y."""
    x0, y0, x1, y1 = -l / 2, -d / 2, l / 2, d / 2
    _rrect(c, x0, y0, x1, y1, 0.45, P.fill(0.10 * a))
    _rrect(c, x0, y0, x1, y1, 0.45, P.line(0.95 * a, 0.09))
    c.drawLine(x0 + 0.75, y0 + 0.85, x1 - 0.75, y0 + 0.85, P.line(0.8 * a, 0.06))    # back
    c.drawLine(x0 + 0.75, y0 + 0.85, x0 + 0.75, y1, P.line(0.8 * a, 0.06))           # arms
    c.drawLine(x1 - 0.75, y0 + 0.85, x1 - 0.75, y1, P.line(0.8 * a, 0.06))
    n = 3
    for i in range(1, n):
        xi = lerp(x0 + 0.75, x1 - 0.75, i / n)
        c.drawLine(xi, y0 + 0.85, xi, y1 - 0.15, P.line(0.55 * a, 0.05))


def f_armchair(c, P, a=1.0, s=2.9):
    x0, y0, x1, y1 = -s / 2, -s / 2, s / 2, s / 2
    _rrect(c, x0, y0, x1, y1, 0.4, P.line(0.9 * a, 0.08))
    c.drawLine(x0 + 0.6, y0 + 0.75, x1 - 0.6, y0 + 0.75, P.line(0.7 * a, 0.06))
    c.drawLine(x0 + 0.6, y0 + 0.75, x0 + 0.6, y1, P.line(0.7 * a, 0.06))
    c.drawLine(x1 - 0.6, y0 + 0.75, x1 - 0.6, y1, P.line(0.7 * a, 0.06))


def f_table(c, P, w, l, chairs, a=1.0, round_=False):
    """A table with chairs: chairs is a list of (x, y, degrees) relative to the table's middle."""
    for (x, y, d) in chairs:
        c.save()
        c.translate(x, y)
        c.rotate(d)
        _rrect(c, -0.75, -0.7, 0.75, 0.7, 0.2, P.line(0.75 * a, 0.06))
        c.drawLine(-0.75, -0.45, 0.75, -0.45, P.line(0.6 * a, 0.05))
        c.restore()
    if round_:
        c.drawOval(skia.Rect.MakeLTRB(-w / 2, -l / 2, w / 2, l / 2), P.fill(0.10 * a))
        c.drawOval(skia.Rect.MakeLTRB(-w / 2, -l / 2, w / 2, l / 2), P.line(0.95 * a, 0.09))
    else:
        _rrect(c, -w / 2, -l / 2, w / 2, l / 2, 0.2, P.fill(0.10 * a))
        _rrect(c, -w / 2, -l / 2, w / 2, l / 2, 0.2, P.line(0.95 * a, 0.09))


def f_dining(c, P, a=1.0):
    ch = [(-1.6, -2.45, 0), (1.6, -2.45, 0), (-1.6, 2.45, 180), (1.6, 2.45, 180), (-3.7, 0, -90), (3.7, 0, 90)]
    f_table(c, P, 6.0, 3.4, ch, a)


def f_tub(c, P, a=1.0):
    _rrect(c, -2.5, -1.25, 2.5, 1.25, 0.15, P.line(0.95 * a, 0.09))
    _rrect(c, -2.15, -0.92, 2.2, 0.92, 0.75, P.line(0.8 * a, 0.07))
    c.drawCircle(-1.6, 0, 0.16, P.line(0.8 * a, 0.05))


def f_toilet(c, P, a=1.0):
    """Tank against the wall at -y."""
    _rrect(c, -0.85, -1.3, 0.85, -0.65, 0.12, P.line(0.95 * a, 0.08))
    c.drawOval(skia.Rect.MakeLTRB(-0.62, -0.7, 0.62, 1.2), P.line(0.95 * a, 0.08))
    c.drawOval(skia.Rect.MakeLTRB(-0.40, -0.45, 0.40, 0.92), P.line(0.6 * a, 0.05))


def f_vanity(c, P, w=2.6, a=1.0, sinks=1):
    """A counter against the wall at -y, with its basins."""
    _rrect(c, -w / 2, -0.95, w / 2, 0.95, 0.08, P.line(0.95 * a, 0.08))
    for i in range(sinks):
        sx = 0.0 if sinks == 1 else lerp(-w / 4, w / 4, i)
        c.drawOval(skia.Rect.MakeLTRB(sx - 0.65, -0.55, sx + 0.65, 0.55), P.line(0.85 * a, 0.065))


def f_shower(c, P, s=3.2, a=1.0):
    c.drawRect(skia.Rect.MakeLTRB(-s / 2, -s / 2, s / 2, s / 2), P.line(0.95 * a, 0.08))
    c.drawLine(-s / 2, -s / 2, s / 2, s / 2, P.line(0.5 * a, 0.05))
    c.drawLine(-s / 2, s / 2, s / 2, -s / 2, P.line(0.5 * a, 0.05))
    c.drawCircle(0, 0, 0.18, P.line(0.8 * a, 0.05))


def f_kitchen(c, P, r, island, a=1.0):
    """A refrigerator in the back corner, counters along the back wall with a range and a double sink under the
    window, a short return on the garage side; an island when there is room for one (2014)."""
    x0, y0, x1, y1 = r
    d = 2.1
    back_end = x1 - 0.2
    cnt = _poly([(x0 + 2.9, y0), (back_end, y0), (back_end, y0 + d), (x0 + d, y0 + d), (x0 + d, y0 + 6.2), (x0, y0 + 6.2),
                 (x0, y0 + 2.7), (x0 + 2.9, y0 + 2.7)])
    c.drawPath(cnt, P.fill(0.08 * a))
    c.drawPath(cnt, P.line(0.95 * a, 0.085))
    c.drawRect(skia.Rect.MakeLTRB(x0 + 0.1, y0 + 0.1, x0 + 2.8, y0 + 2.6), P.fill(0.10 * a))       # refrigerator
    c.drawRect(skia.Rect.MakeLTRB(x0 + 0.1, y0 + 0.1, x0 + 2.8, y0 + 2.6), P.line(0.9 * a, 0.075))
    c.drawLine(x0 + 0.1, y0 + 2.3, x0 + 2.8, y0 + 2.3, P.line(0.55 * a, 0.05))
    rx = x0 + 3.3                                                          # range: four burners
    c.drawRect(skia.Rect.MakeLTRB(rx, y0 + 0.1, rx + 2.5, y0 + d), P.line(0.85 * a, 0.065))
    for bx, by in ((0.6, 0.55), (1.9, 0.55), (0.6, 1.5), (1.9, 1.5)):
        c.drawCircle(rx + bx, y0 + by, 0.36, P.line(0.75 * a, 0.05))
    sx = lerp(x0, x1, 0.62)                                                # double sink, under the window
    for o in (-1.05, 1.05):
        _rrect(c, sx + o - 0.85, y0 + 0.45, sx + o + 0.85, y0 + 1.75, 0.3, P.line(0.85 * a, 0.065))
    c.drawCircle(sx, y0 + 0.3, 0.12, P.line(0.7 * a, 0.05))
    if island > 0.01:
        ix, iy = (x0 + d + x1) / 2 + 0.4, (y0 + d + y1) / 2 + 1.0
        _rrect(c, ix - 3.6, iy - 1.6, ix + 3.6, iy + 1.6, 0.2, P.fill(0.08 * a * island))
        _rrect(c, ix - 3.6, iy - 1.6, ix + 3.6, iy + 1.6, 0.2, P.line(0.95 * a * island, 0.085))
        for k in (-2.2, 0.0, 2.2):                                       # stools
            c.drawCircle(ix + k, iy + 2.45, 0.6, P.line(0.75 * a * island, 0.06))


# ---- the plan ----------------------------------------------------------------------------------------------------------
class Plan:
    """Draws the house at growth u and shrink k in feet (the canvas already maps feet to table units)."""

    def __init__(self, kit):
        self.kit = kit
        self.labels = {}

    def label(self, s, cap):
        key = (s, cap)
        if key not in self.labels:
            self.labels[key] = self.kit.text(s, 0, 0, cap, F_LABB, None, 'l', 0.07)
        return self.labels[key]

    def put_label(self, c, P, s, x, y, cap=1.45, a=1.0, align='c'):
        if a <= 0.01:
            return
        path, w = self.label(s, cap)
        c.save()
        c.translate(x - (w / 2 if align == 'c' else 0), y + cap / 2)
        c.drawPath(path, P.fill(0.96 * a))
        c.restore()

    def geometry(self, u, k):
        R, ext = plan_at(u, k)
        return R, ext

    def walls(self, R, ext, u):
        """The walls as one path, with the door, window and open-plan openings cut out of it. Also returns the
        doors, windows and openings to draw."""
        bars = []
        hw = WI / 2
        for n, (x0, y0, x1, y1) in R.items():
            if x1 - x0 < 0.05:
                continue
            bars += [_path_rect(x0 - hw, y0 - hw, x1 + hw, y0 + hw), _path_rect(x0 - hw, y1 - hw, x1 + hw, y1 + hw),
                     _path_rect(x0 - hw, y0 - hw, x0 + hw, y1 + hw), _path_rect(x1 - hw, y0 - hw, x1 + hw, y1 + hw)]
        he = WE / 2
        n = len(ext)
        for i in range(n):
            (ax, ay), (bx, by) = ext[i], ext[(i + 1) % n]
            bars.append(_path_rect(min(ax, bx) - he, min(ay, by) - he, max(ax, bx) + he, max(ay, by) + he))
        wall = _union(bars)
        doors, windows, opens, gdoors = [], [], [], []
        g, kt, dn, lv = R['GARAGE'], R['KITCHEN'], R['DINING'], R['LIVING']
        ba, b2, b1, hl = R['BATH'], R['BATH2'], R['BED1'], R['HALL']
        r2, r3, r4 = R['BED2'], R['BED3'], R['BED4']
        # doors: (wall 'h' at y or 'v' at x, position of the wall, start, hinge side 0/1, swing sign, alpha)
        doors.append(('h', lv[3], lv[2] - 6.6, 0, -1, 1.0))                       # the front door
        doors.append(('v', lv[0], lv[1] + 2.0, 0, -1, 1.0))                       # garage to living room
        doors.append(('h', ba[3], ba[0] + 1.0, 0, -1, 1.0))                       # bath
        doors.append(('v', b2[2], b2[3] - 4.6, 1, -1, clamp((b2[2] - b2[0] - 4.0) / 1.5)))   # master bath, from the bedroom
        doors.append(('h', b1[3], b1[0] + 1.4, 0, -1, 1.0))                       # bedroom 1
        doors.append(('h', r2[1], r2[2] - 4.6, 1, 1, 1.0))                        # bedroom 2
        doors.append(('h', r3[1], r3[0] + 1.4, 0, 1, 1.0))                        # bedroom 3
        a4 = clamp((r4[2] - r4[0] - 6.0) / 4.0)
        doors.append(('h', r4[1], r4[0] + 1.4, 0, 1, a4))                         # bedroom 4, once there is room
        for d in doors:
            if d[5] > 0.02:
                o, wpos, s0 = d[0], d[1], d[2]
                opens.append(_path_rect(s0, wpos - 0.6, s0 + DOOR, wpos + 0.6) if o == 'h' else _path_rect(wpos - 0.6, s0, wpos + 0.6, s0 + DOOR))
        # the hall opens into the living room; the kitchen and dining room open up as the house grows
        opens.append(_path_rect(hl[0] - 0.6, hl[1] + 0.5, hl[0] + 0.6, hl[3] - 0.5))
        # (as fractions of the wall: a doorway-sized gap in 1981, an open plan in 2014)
        fk = (lerp(0.36, 0.05, u), lerp(0.70, 0.96, u))          # kitchen to living room
        fd = (lerp(0.18, 0.03, u), lerp(0.82, 0.97, u))          # dining room to living room
        fkd = (lerp(0.45, 0.12, u), lerp(0.82, 0.88, u))         # kitchen to dining room
        openings = [('h', kt[3], lerp(kt[0], kt[2], fk[0]), lerp(kt[0], kt[2], fk[1])),
                    ('h', dn[3], lerp(dn[0], dn[2], fd[0]), lerp(dn[0], dn[2], fd[1])),
                    ('v', kt[2], lerp(kt[1], kt[3], fkd[0]), lerp(kt[1], kt[3], fkd[1]))]
        for o, wpos, a0, a1 in openings:
            opens.append(_path_rect(a0, wpos - 0.6, a1, wpos + 0.6) if o == 'h' else _path_rect(wpos - 0.6, a0, wpos + 0.6, a1))
        # windows on the outside walls: (wall, position, start, end)
        def win_h(r, wy, w, at=0.5):
            m = lerp(r[0], r[2], at)
            return ('h', wy, m - w / 2, m + w / 2)

        def win_v(r, wx, w, at=0.5):
            m = lerp(r[1], r[3], at)
            return ('v', wx, m - w / 2, m + w / 2)
        top = min(p[1] for p in ext)
        front = max(p[1] for p in ext)
        right = max(p[0] for p in ext)
        left = min(p[0] for p in ext)
        windows += [win_h(kt, top, 4.0, 0.58), win_h(dn, top, 5.0), win_h(ba, top, 2.6), win_h(b1, top, 5.0),
                    win_h(lv, front, 6.0, 0.36), win_h(r2, front, 4.0), win_h(r3, front, 4.0), win_v(b1, right, 4.0),
                    win_v(g, left, 3.0, 0.4)]
        if b2[2] - b2[0] > 7.5:
            windows.append(win_h(b2, top, 2.6))
        w4 = clamp((r4[2] - r4[0] - 7.0) / 3.0)
        if w4 > 0:
            windows.append(win_h(r4, front, 4.0) + (w4,))
            windows.append(win_v(r4, right, 4.0) + (w4,))
        else:
            windows.append(win_v(r3, right, 4.0) + (1.0 - clamp((r4[2] - r4[0]) / 1.0),))
        for wd in windows:
            o, wpos, a0, a1 = wd[:4]
            opens.append(_path_rect(a0, wpos - 0.6, a1, wpos + 0.6) if o == 'h' else _path_rect(wpos - 0.6, a0, wpos + 0.6, a1))
        # the garage's overhead doors: one bay in 1981, two in 2014
        gw = g[2] - g[0]
        gdoors.append((g[2] - 10.6, g[2] - 1.4, 1.0))
        a2 = clamp((gw - 17.0) / 4.0)
        if a2 > 0:
            gdoors.append((g[0] + 1.4, g[0] + 10.6, a2))
        for x0, x1, aa in gdoors:
            opens.append(_path_rect(x0, g[3] - 0.6, x1, g[3] + 0.6))
        wall = skia.Op(wall, _union(opens), skia.PathOp.kDifference_PathOp) or wall
        return wall, doors, windows, gdoors, openings

    def draw(self, c, P, t, u, k, mode):
        R, ext = self.geometry(u, k)
        g, kt, dn, lv = R['GARAGE'], R['KITCHEN'], R['DINING'], R['LIVING']
        ba, b2, b1, hl = R['BATH'], R['BATH2'], R['BED1'], R['HALL']
        r2, r3, r4 = R['BED2'], R['BED3'], R['BED4']
        living = _union([_path_rect(*R[n]) for n in R if n != 'GARAGE' and R[n][2] - R[n][0] > 0.05])
        # the one-foot grid: square feet of living space (the garage is not counted)
        ga = 0.15 * ramp(t, GRID[0], GRID[1] + 0.3)
        if ga > 0.004:
            c.save()
            c.clipPath(living, skia.ClipOp.kIntersect, True)
            bx0, by0 = int(math.floor(min(p[0] for p in ext))), int(math.floor(min(p[1] for p in ext)))
            bx1, by1 = int(math.ceil(max(p[0] for p in ext))), int(math.ceil(max(p[1] for p in ext)))
            span = 0.6
            for xi in range(bx0, bx1 + 1):
                a = ga * ramp(t, GRID[0] + (xi - 14) / 64.0 * span, GRID[0] + (xi - 14) / 64.0 * span + 0.35)
                if t > GRID[1] + 0.4:
                    a = ga
                if a > 0.003:
                    c.drawLine(xi, by0, xi, by1, P.line(a, 0.05))
            for yi in range(by0, by1 + 1):
                a = ga * ramp(t, GRID[0] + 0.15, GRID[0] + span + 0.35)
                if a > 0.003:
                    c.drawLine(bx0, yi, bx1, yi, P.line(a, 0.05))
            c.restore()
        # furniture, each piece at its own size, riding with its room
        a = 1.0
        # garage: the car in the bay beside the house, and a second car once there is a second bay
        c.save()
        c.translate(g[2] - 5.6, g[3] - 1.2 - 15.5 / 2)
        f_car(c, P, a)
        c.restore()
        c2 = ss(ramp(t, *CAR2))
        if c2 > 0 and g[2] - g[0] > 17.0:
            c.save()
            c.translate(g[0] + 5.6, g[3] - 1.2 - 15.5 / 2 + 19.0 * (1 - eout(c2, 2.2)))
            f_car(c, P, a * clamp(c2 * 4))
            c.restore()
        c.drawLine(g[0] + 0.6, g[1] + 1.8, g[2] - 0.6, g[1] + 1.8, P.line(0.5, 0.06))      # a shelf on the back wall
        # kitchen
        f_kitchen(c, P, kt, clamp((u - 0.55) / 0.35), a)
        # dining
        c.save()
        c.translate((dn[0] + dn[2]) / 2, (dn[1] + dn[3]) / 2 + 0.9)
        f_dining(c, P, a)
        c.restore()
        # living: sofa on the garage-side wall facing in, two chairs, a low table, a rug, a console
        lx, ly = lv[0], (lv[1] + lv[3]) / 2 - 0.5
        c.save()
        c.translate(lx + 2.1, ly)
        c.rotate(-90)
        f_sofa(c, P, a)
        c.restore()
        _rrect(c, lx + 4.6, ly - 2.0, lx + 6.6, ly + 2.0, 0.3, P.line(0.85, 0.07))
        for s in (-1, 1):
            c.save()
            c.translate(lx + 9.4, ly + s * 3.2)
            c.rotate(90 + 15 * s)
            f_armchair(c, P, a)
            c.restore()
        c.drawRect(skia.Rect.MakeLTRB(lx + 3.6, ly - 5.4, lx + 11.2, ly + 5.4), P.line(0.45, 0.05, (0.5, 0.35)))
        # bath
        c.save()
        c.translate(ba[0] + 2.75 + 0.1, ba[1] + 1.45)
        f_tub(c, P, a)
        c.restore()
        c.save()
        c.translate(ba[2] - 1.2, ba[3] - 2.0)
        c.rotate(90)
        f_toilet(c, P, a)
        c.restore()
        c.save()
        c.translate(ba[0] + 1.15, ba[1] + 2.75 + 1.5)
        c.rotate(-90)
        f_vanity(c, P, 2.6, a)
        c.restore()
        # master bath: shower, toilet, vanity (two basins once it is wide enough)
        b2w = b2[2] - b2[0]
        c.save()
        c.translate(b2[0] + 1.85, b2[1] + 1.85)
        f_shower(c, P, 3.2, a)
        c.restore()
        c.save()
        c.translate(b2[2] - 1.2, b2[1] + 1.4)
        f_toilet(c, P, a)
        c.restore()
        c.save()
        c.translate(b2[0] + 1.15, b2[3] - (2.4 if b2w < 8 else 3.0))
        c.rotate(-90)
        f_vanity(c, P, 3.0 if b2w < 8 else 4.6, a, 1 if b2w < 8 else 2)
        c.restore()
        # bedroom 1 (the largest): a queen bed against the back wall, two night tables, a dresser
        bx = (b1[0] + b1[2]) / 2 + 0.6
        c.save()
        c.translate(bx, b1[1] + 0.3 + 6.67 / 2)
        f_bed(c, P, 5.0, 6.67, 2, a)
        c.restore()
        for s in (-1, 1):
            c.drawRect(skia.Rect.MakeLTRB(bx + s * 3.45 - 0.8, b1[1] + 0.3, bx + s * 3.45 + 0.8, b1[1] + 1.8), P.line(0.75, 0.06))
        c.drawRect(skia.Rect.MakeLTRB(b1[2] - 2.0, b1[1] + 4.5, b1[2] - 0.3, b1[1] + 9.0), P.line(0.75, 0.06))
        # the bedrooms on the front: a bed against the side wall, a desk, a closet with sliding doors
        for r, aa in ((r2, 1.0), (r3, 1.0), (r4, clamp((r4[2] - r4[0] - 7.0) / 4.0))):
            if aa <= 0.01:
                continue
            c.save()
            c.translate(r[2] - 0.3 - 6.67 / 2, r[3] - 0.4 - 3.6 / 2 - 0.2)
            c.rotate(90)
            f_bed(c, P, 3.6, 6.67, 1, aa)
            c.restore()
            c.drawRect(skia.Rect.MakeLTRB(r[0] + 0.3, r[3] - 4.8, r[0] + 2.3, r[3] - 0.3), P.line(0.75 * aa, 0.06))      # desk
            c.drawCircle(r[0] + 3.0, r[3] - 2.6, 0.7, P.line(0.65 * aa, 0.05))
            cl = (r[0] + 0.25, r[1] + 0.25, r[0] + 2.25, r[1] + 0.25 + min(6.0, (r[3] - r[1]) * 0.42))     # closet
            c.drawRect(skia.Rect.MakeLTRB(*cl), P.line(0.75 * aa, 0.06))
            c.drawLine(cl[0] + 1.0, cl[1] + 0.2, cl[0] + 1.0, (cl[1] + cl[3]) / 2 + 0.3, P.line(0.6 * aa, 0.05))
            c.drawLine(cl[0] + 1.25, (cl[1] + cl[3]) / 2 - 0.3, cl[0] + 1.25, cl[3] - 0.2, P.line(0.6 * aa, 0.05))
        # walls, doors, windows
        wall, doors, windows, gdoors, openings = self.walls(R, ext, u)
        c.drawPath(wall, P.fill(1.0))
        for o, wpos, s0, hinge, sw, aa in doors:
            if aa <= 0.02:
                continue
            hx = s0 + (DOOR if hinge else 0.0)
            other = s0 + (0.0 if hinge else DOOR)
            if o == 'h':
                tip = (hx, wpos + sw * DOOR)
                c.drawLine(hx, wpos, tip[0], tip[1], P.line(0.95 * aa, 0.12))
                start = math.degrees(math.atan2(tip[1] - wpos, tip[0] - hx))
                end = math.degrees(math.atan2(0.0, other - hx))
            else:
                tip = (wpos + sw * DOOR, hx)
                c.drawLine(wpos, hx, tip[0], tip[1], P.line(0.95 * aa, 0.12))
                start = math.degrees(math.atan2(tip[1] - hx, tip[0] - wpos))
                end = math.degrees(math.atan2(other - hx, 0.0))
            sweep = (end - start + 540.0) % 360.0 - 180.0
            arc = skia.Path()
            cxy = (hx, wpos) if o == 'h' else (wpos, hx)
            arc.addArc(skia.Rect.MakeLTRB(cxy[0] - DOOR, cxy[1] - DOOR, cxy[0] + DOOR, cxy[1] + DOOR), start, sweep)
            c.drawPath(arc, P.line(0.65 * aa, 0.06, (0.35, 0.25)))
        for wd in windows:
            o, wpos, a0, a1 = wd[:4]
            aa = wd[4] if len(wd) > 4 else 1.0
            if aa <= 0.02:
                continue
            hh = WE / 2
            if o == 'h':
                c.drawRect(skia.Rect.MakeLTRB(a0, wpos - hh, a1, wpos + hh), P.line(0.9 * aa, 0.07))
                c.drawLine(a0, wpos, a1, wpos, P.line(0.9 * aa, 0.06))
            else:
                c.drawRect(skia.Rect.MakeLTRB(wpos - hh, a0, wpos + hh, a1), P.line(0.9 * aa, 0.07))
                c.drawLine(wpos, a0, wpos, a1, P.line(0.9 * aa, 0.06))
        for x0, x1, aa in gdoors:
            c.drawLine(x0, g[3] - 0.35, x1, g[3] - 0.35, P.line(0.9 * aa, 0.08, (0.6, 0.35)))
        for o, wpos, a0, a1 in openings:                     # a beam over each opening, dashed
            if abs(a1 - a0) > 0.5:
                if o == 'h':
                    c.drawLine(a0, wpos, a1, wpos, P.line(0.45, 0.05, (0.45, 0.35)))
                else:
                    c.drawLine(wpos, a0, wpos, a1, P.line(0.45, 0.05, (0.45, 0.35)))
        # the porch step, the walk and the drive, drawn lightly
        fd = lv[2] - 6.6
        c.drawRect(skia.Rect.MakeLTRB(fd - 1.2, lv[3] + WE / 2, fd + DOOR + 1.2, lv[3] + 3.4), P.line(0.6, 0.06))
        c.drawLine(fd - 0.4, lv[3] + 3.4, fd - 0.4, lv[3] + 9.0, P.line(0.35, 0.05))
        c.drawLine(fd + DOOR + 0.4, lv[3] + 3.4, fd + DOOR + 0.4, lv[3] + 9.0, P.line(0.35, 0.05))
        c.drawLine(g[0] + 0.5, g[3] + WE / 2, g[0] + 0.5, g[3] + 9.0, P.line(0.35, 0.05))
        c.drawLine(g[2] - 0.5, g[3] + WE / 2, g[2] - 0.5, g[3] + 9.0, P.line(0.35, 0.05))
        # a dimension line down the garage side: how deep the house is, without a figure
        top, front = min(p[1] for p in ext), max(p[1] for p in ext)
        left = min(p[0] for p in ext)
        dx = left - 3.2
        c.drawLine(dx, top, dx, front, P.line(0.7, 0.06))
        for yy in (top, front):
            c.drawLine(dx - 0.55, yy + 0.55, dx + 0.55, yy - 0.55, P.line(0.85, 0.09))
            c.drawLine(dx - 0.9, yy, left - 0.8, yy, P.line(0.45, 0.045))
        # "shrinking since": small chalk arrows at the outside walls, pointing in (no figure)
        aa = ramp(t, SHRINK[0] + 0.1, SHRINK[0] + 0.45) * (1.0 - ramp(t, SHRINK[1] + 0.5, SHRINK[1] + 1.1))
        if aa > 0.01:
            right = max(p[0] for p in ext)
            midy = (top + front) / 2
            for (ax, ay, dx_, dy_) in ((left - 1.2, midy + 4.0, 1, 0), (right + 1.2, midy, -1, 0), ((left + right) / 2 - 12.0, top - 1.2, 0, 1)):
                L_ = 2.6
                bx_, by_ = ax - dx_ * L_, ay - dy_ * L_
                c.drawLine(bx_, by_, ax, ay, P.line(0.95 * aa, 0.16))
                hx_, hy_ = -dx_ * 0.9, -dy_ * 0.9
                c.drawLine(ax, ay, ax + hx_ - dy_ * 0.8, ay + hy_ - dx_ * 0.8, P.line(0.95 * aa, 0.16))
                c.drawLine(ax, ay, ax + hx_ + dy_ * 0.8, ay + hy_ + dx_ * 0.8, P.line(0.95 * aa, 0.16))
        # rooms, named
        cap = 1.36
        self.put_label(c, P, 'GARAGE', (g[0] + g[2]) / 2 - 3.6 * ss(u), g[1] + 2.75, cap)          # clear of the dashed 1981 wall
        self.put_label(c, P, 'KITCHEN', (kt[0] + 2.1 + kt[2]) / 2 + 0.2, lerp(kt[1] + 2.1 + (kt[3] - kt[1] - 2.1) * 0.56, kt[1] + 4.75, ss(u)), cap)
        self.put_label(c, P, 'DINING', (dn[0] + dn[2]) / 2, lerp(dn[1] + 2.25, dn[3] - 1.7, ss(u)), cap)
        self.put_label(c, P, 'LIVING', (lv[0] + lv[2]) / 2 + 4.4, lv[1] + (lv[3] - lv[1]) * 0.36, cap)
        self.put_label(c, P, 'BATH', (ba[0] + ba[2]) / 2 + 0.75, ba[1] + 6.9 + 0.9 * u, cap)
        self.put_label(c, P, 'BATH', (b2[0] + b2[2]) / 2 + 0.9, b2[1] + 7.6 + 0.4 * u, cap, clamp((b2[2] - b2[0] - 7.0) / 1.5))
        self.put_label(c, P, 'BEDROOM', (b1[0] + b1[2]) / 2 + 1.5 + 2.6 * u, b1[3] - 2.3, cap)
        for r, aa in ((r2, 1.0), (r3, 1.0), (r4, clamp((r4[2] - r4[0] - 9.0) / 3.0))):
            self.put_label(c, P, 'BEDROOM', (r[0] + r[2]) / 2 - 0.4, r[1] + (r[3] - r[1]) * 0.42 + 0.4, cap, aa)
        return R, ext, living

    def ghost(self, c, P, a, t):
        """The 1981 outline, left behind as a dashed grease-pencil line, and what it is."""
        if a <= 0.01:
            return
        pts = EXT_81
        c.drawPath(_poly(pts), P.ghost(0.95 * a, 0.24, (1.0, 0.62)))
        path, w = self.label('1981 OUTLINE', 1.3)
        c.save()
        c.translate(26.6, 33.0 - 0.75)                       # inside the 2014 living room, on the old front wall
        c.drawPath(path, P.ghost_fill(0.98 * a))
        c.restore()


# ---- the glass ----------------------------------------------------------------------------------------------------------
_OPAL = {}


def _opal_image(n=512, seed=17):
    """Flashed opal, the milky diffuser glass of a light table: cloudy at two scales, a fine grain. Tileable; values
    (linear) about 0.96, a few percent either way."""
    if seed in _OPAL:
        return _OPAL[seed]
    from PIL import Image
    rng = np.random.default_rng(seed)

    def cloud(k):
        a = rng.standard_normal((k, k)).astype(np.float32)
        a = np.asarray(Image.fromarray(np.tile(a, (3, 3)), 'F').resize((3 * n, 3 * n), Image.BICUBIC))[n:2 * n, n:2 * n]
        return a / (np.abs(a).max() + 1e-6)
    v = 0.955 + 0.030 * cloud(5) + 0.016 * cloud(17) + 0.006 * rng.standard_normal((n, n)).astype(np.float32)
    v = np.clip(v, 0, 1)
    u8 = (np.where(v <= 0.0031308, 12.92 * v, 1.055 * v ** (1 / 2.4) - 0.055) * 255 + 0.5).astype(np.uint8)
    _OPAL[seed] = skia.Image.fromarray(np.ascontiguousarray(np.dstack([u8, u8, u8, np.full_like(u8, 255)])))
    return _OPAL[seed]


def _lamp_fall(kit, cam):
    """The lamp's pool under the glass: a broad fall-off towards the frame and a hot core under the middle of the
    sheet (a little wider than tall, like the tubes)."""
    base = ts._fall(kit, cam, LAMP_AT[:2], LAMP_BROAD)
    cx, cy, s = cam
    z = kit.k * s
    px, py = kit.W / 2.0 + z * (LAMP_AT[0] - cx), kit.H / 2.0 + z * (LAMP_AT[1] - cy)
    q = (kit.xx - np.float32(px)) ** 2
    q += ((kit.yy - np.float32(py)) * np.float32(1.25)) ** 2
    q *= np.float32(1.0 / (LAMP_CORE[0] * z) ** 2)
    q += 1.0
    base *= np.float32(LAMP_CORE[2])
    base += np.float32(LAMP_CORE[1]) / q
    return base


_FIBER = {}


def _fiber_images(w, h, seed=23):
    """The blueprint paper against the lamp, at one texel per table unit over the whole sheet:
    (dark, light, gain). dark: a grey to multiply by (encoded): the coating laid on in long brush strokes, a slow
    cloud of thicker and thinner coating, and the paper's fibres, which hold back a little more light. light: white
    with alpha, the fibres and thin spots that let a little more through. gain: what the sheet's blue is multiplied by
    so that, on average, it lets through as much as before."""
    key = (w, h, seed)
    if key in _FIBER:
        return _FIBER[key]
    from PIL import Image
    rng = np.random.default_rng(seed)

    def noise(ny, nx):
        a = rng.standard_normal((ny, nx)).astype(np.float32)
        a = np.asarray(Image.fromarray(a, 'F').resize((w, h), Image.BICUBIC))
        return a / (np.abs(a).max() + 1e-6)
    streak = noise(max(4, h // 9), 6) + 0.5 * noise(max(4, h // 4), 14)          # brushed along the sheet
    cloud = noise(7, 12) + 0.6 * noise(20, 34)
    f = np.exp(0.10 * streak + 0.09 * cloud).astype(np.float32)                 # linear transmission factor
    f /= f.max()
    gain = 1.0 / float(f.mean())
    g8 = (np.clip(f, 0, 1) ** (1 / 2.2) * 255 + 0.5).astype(np.uint8)
    dark_s = skia.Surface(w, h)
    dc = dark_s.getCanvas()
    dc.drawImage(skia.Image.fromarray(np.ascontiguousarray(np.dstack([g8, g8, g8, np.full_like(g8, 255)]))), 0, 0)
    light_s = skia.Surface(w, h)
    lc = light_s.getCanvas()
    lc.clear(skia.Color4f(0, 0, 0, 0))
    n = int(w * h / 300)
    for i in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        L = rng.uniform(3.0, 13.0) * (1.0 if rng.uniform() < 0.9 else 2.0)
        a0 = rng.uniform(0, math.pi)
        bend = rng.uniform(-0.35, 0.35)
        x1, y1 = x + L * math.cos(a0), y + L * math.sin(a0)
        mx = (x + x1) / 2 - bend * L * 0.3 * math.sin(a0)
        my = (y + y1) / 2 + bend * L * 0.3 * math.cos(a0)
        p = skia.Path()
        p.moveTo(x, y)
        p.quadTo(mx, my, x1, y1)
        wd = rng.uniform(0.5, 1.0)
        if rng.uniform() < 0.62:
            dc.drawPath(p, _stroke(skia.Color4f(0, 0, 0, rng.uniform(0.05, 0.12)), wd))
        else:
            lc.drawPath(p, _stroke(skia.Color4f(1, 1, 1, rng.uniform(0.06, 0.13)), wd))
    for i in range(int(w * h / 9000)):                                            # specks of thin coating
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        r = rng.uniform(0.8, 2.2)
        lc.drawCircle(x, y, r, _soft(skia.Color4f(1, 1, 1, rng.uniform(0.10, 0.25)), r * 0.6))
    _FIBER[key] = (dark_s.makeImageSnapshot(), light_s.makeImageSnapshot(), gain)
    return _FIBER[key]


def draw_glass(c, kit, mode, cam, t):
    """The light table under everything, in table units: the dark wooden frame, the opal glass set in it. T: what
    the lamp gets through (the opal, a shadowed rabbet along the frame, faint fingerprints); C: the frame's wood and
    the glass's top surface, which shows a soft reflection of the room that slides as the camera moves.

    The glow of the glass edge and the lamp's spill onto the frame's lip are in glass_glow(). Builder C's craft.py
    provides the shared glass: craft_glass() below uses it and is the default GLASS_FN."""
    T = mode == 'T'
    g = skia.Rect.MakeLTRB(*GLASS)
    if T:
        c.clear(skia.Color4f(0, 0, 0, 1))
        m = skia.Matrix()
        m.setScale(1100 / 512.0, 1100 / 512.0)
        p = skia.Paint()
        p.setShader(_opal_image().makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear), m))
        c.drawRect(g, p)
        inner = skia.Rect.MakeLTRB(GLASS[0] + 1, GLASS[1] + 1, GLASS[2] - 1, GLASS[3] - 1)
        c.drawRect(inner, _stroke(skia.Color4f(0, 0, 0, 0.40), 7.0))               # the rabbet: the frame's lip shades the glass
        c.drawRect(inner, _stroke(skia.Color4f(0, 0, 0, 0.18), 22.0))
        for (fx_, fy_, rr, ang) in ((1846.0, 560.0, 26.0, 30.0), (82.0, 310.0, 22.0, -20.0), (1690.0, 58.0, 22.0, 75.0), (300.0, 60.0, 20.0, 100.0)):
            c.save()
            c.translate(fx_, fy_)
            c.rotate(ang)
            for i in range(10):                                                   # a fingerprint's ridges
                q = rr * (0.22 + 0.085 * i)
                c.drawOval(skia.Rect.MakeLTRB(-q * 0.72, -q, q * 0.72, q), _stroke(skia.Color4f(0, 0, 0, 0.06), 1.2))
            c.restore()
    else:
        c.drawPaint(kit.paper((0.115, 0.080, 0.052), 900, None, 0.55))
        c.drawRect(skia.Rect.MakeLTRB(GLASS[0] - 9, GLASS[1] - 9, GLASS[2] + 9, GLASS[3] + 9), _stroke(_c4lin((0.30, 0.20, 0.12)), 4.0))   # the lip, worn
        cx, cy, s = cam
        ox = 1180.0 - (cx - 960.0) * 0.6                                         # the room's window, reflected
        sheen = skia.Paint(AntiAlias=True)
        sheen.setShader(skia.GradientShader.MakeLinear([(ox - 520, -300), (ox + 420, 1300)],
                        [skia.Color4f(0.03, 0.03, 0.03, 1), skia.Color4f(0.10, 0.10, 0.10, 1), skia.Color4f(0.42, 0.42, 0.42, 1),
                         skia.Color4f(0.12, 0.12, 0.12, 1), skia.Color4f(0.30, 0.30, 0.30, 1), skia.Color4f(0.03, 0.03, 0.03, 1)],
                        [0.0, 0.40, 0.47, 0.55, 0.60, 0.70]))
        c.drawRect(g, sheen)


def glass_glow(c, kit, cam, t):
    """What the glass gives off by itself, in table units: light running inside the pane escapes at its cut edge (a
    thin, slightly green line), and spills onto the lip of the frame."""
    c.drawRect(skia.Rect.MakeLTRB(*GLASS), _stroke(skia.Color4f(0.70, 1.0, 0.82, 1.0), 2.4))
    halo = _stroke(skia.Color4f(0.85, 1.0, 0.88, 0.30), 10.0)
    halo.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8.0))
    c.drawRect(skia.Rect.MakeLTRB(*GLASS), halo)
    spill = _stroke(skia.Color4f(0.55, 0.42, 0.28, 0.55), 26.0)
    spill.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9.0))
    c.save()
    c.clipRect(skia.Rect.MakeLTRB(*GLASS), skia.ClipOp.kDifference)
    c.drawRect(skia.Rect.MakeLTRB(GLASS[0] - 6, GLASS[1] - 6, GLASS[2] + 6, GLASS[3] + 6), spill)
    c.restore()


_CRAFT = {}
CRAFT_PRINTS = [(1846.0, 560.0, 30.0), (82.0, 310.0, -20.0), (1690.0, 58.0, 75.0), (300.0, 60.0, 100.0), (1860.0, 1180.0, 150.0),
                (70.0, 1120.0, 60.0), (980.0, 1270.0, 5.0)]


def craft_glass(c, kit, mode, cam, t):
    """The same glass as the other table shots, from craft.py (diffuser, dust, fingerprints, walnut frame), with this
    shot's rabbet shadow and room reflection on top. Falls back to draw_glass() if craft.py cannot be imported."""
    g = _CRAFT.get('g')
    if g is None:
        try:
            import craft
            g = craft.Glass(GLASS, unit=1.18, prints=CRAFT_PRINTS, seed=77, n_dust=260)
        except Exception:
            g = False
        _CRAFT['g'] = g
    if g is False:
        return draw_glass(c, kit, mode, cam, t)
    gr = skia.Rect.MakeLTRB(*GLASS)
    if mode == 'T':
        c.clear(skia.Color4f(0, 0, 0, 1))
        try:
            g.draw_through(c)
        except Exception:
            _CRAFT['g'] = False
            return draw_glass(c, kit, mode, cam, t)
        c.drawRect(gr, _fill(skia.Color4f(0, 0, 0, GLASS_DIM)))        # so the pool's fall-off shows on the bare glass
        inner = skia.Rect.MakeLTRB(GLASS[0] + 1, GLASS[1] + 1, GLASS[2] - 1, GLASS[3] - 1)
        c.drawRect(inner, _stroke(skia.Color4f(0, 0, 0, 0.40), 7.0))
        c.drawRect(inner, _stroke(skia.Color4f(0, 0, 0, 0.18), 22.0))
    else:
        c.clear(skia.Color4f(0, 0, 0, 1))
        cx, cy, s = cam
        ox = 1180.0 - (cx - 960.0) * 0.6
        sheen = skia.Paint(AntiAlias=True)
        sheen.setShader(skia.GradientShader.MakeLinear([(ox - 520, -300), (ox + 420, 1300)],
                        [skia.Color4f(0.03, 0.03, 0.03, 1), skia.Color4f(0.10, 0.10, 0.10, 1), skia.Color4f(0.42, 0.42, 0.42, 1),
                         skia.Color4f(0.12, 0.12, 0.12, 1), skia.Color4f(0.30, 0.30, 0.30, 1), skia.Color4f(0.03, 0.03, 0.03, 1)],
                        [0.0, 0.40, 0.47, 0.55, 0.60, 0.70]))
        c.drawRect(gr, sheen)
        try:
            g.draw_over(c)
        except Exception:
            _CRAFT['g'] = False
            return draw_glass(c, kit, mode, cam, t)


GLASS_FN, GLASS_GLOW_FN = craft_glass, glass_glow      # draw_glass is this shot's own glass, kept as the fallback


# ---- the scene ----------------------------------------------------------------------------------------------------------
def _sub_n(t):
    """How many instants the open shutter is sampled at: more while something moves fast."""
    if t < ROLL[1] + 0.05:
        return 4 if t < ROLL[1] - 0.25 else 3
    if CARD_OUT[0] + 0.1 <= t <= CARD_OUT[1] + 0.03 or MAP_OUT[0] + 0.1 <= t <= MAP_OUT[1] + 0.03 or MAP_IN[0] - 0.03 <= t <= MAP_IN[0] + 0.2:
        return 4
    for a, b in (GROW, MAP_PULL, MAP_MOVE, MAP_IN, LIFT, CARD_IN, STRETCH, CAR2):
        if a - 0.03 <= t <= b + 0.03:
            return 2
    return 1


def _flip_draw(c, rect, old, new, p, P_old, P_new, flap_paint, font_path_fn):
    """A split-flap window at rect showing old -> new at phase p (0..1). P_old/P_new: paint per text. font_path_fn(s)
    -> (path, width) of a text whose capital height fills the window's middle."""
    x0, y0, x1, y1 = rect
    ym = (y0 + y1) / 2
    def text(s, paint):
        pth, w = font_path_fn(s)
        c.save()
        c.translate((x0 + x1) / 2 - w / 2, 0)
        c.drawPath(pth, paint)
        c.restore()

    def half(s, paint, top, scale=1.0, shade=0.0):
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0, y0 if top else ym, x1, ym if top else y1))
        c.translate(0, ym)
        c.scale(1.0, max(0.0, scale))
        c.translate(0, -ym)
        c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), flap_paint)
        text(s, paint)
        if shade > 0:
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), _fill(skia.Color4f(0, 0, 0, shade)))
        c.restore()

    if p <= 0:
        half(old, P_old, True)
        half(old, P_old, False)
    elif p >= 1:
        half(new, P_new, True)
        half(new, P_new, False)
    elif p < 0.5:
        th = p / 0.5
        half(new, P_new, True)
        half(old, P_old, False)
        half(old, P_old, True, math.cos(th * math.pi / 2), 0.45 * th)       # the old top falls towards us
    else:
        th = (p - 0.5) / 0.5
        half(new, P_new, True)
        half(old, P_old, False, 1.0, 0.0)
        half(new, P_new, False, math.sin(th * math.pi / 2), 0.45 * (1 - th))   # the new bottom comes down over it
    c.drawLine(x0, ym, x1, ym, _stroke(skia.Color4f(0, 0, 0, 0.55), 1.4))


class Scene:
    def __init__(self, W=1920, H=1080):
        self.W, self.H = W, H
        self.st = lb.Stage(W, H)
        self.kit = ts._kit(self.st)
        self.plan = Plan(self.kit)
        self.pens = {'T': Pen(self.kit, 'T'), 'C': Pen(self.kit, 'C')}
        self._fibp = {}
        self._built = False

    # ---- things made once -------------------------------------------------------------------------------------
    def _build(self):
        if self._built:
            return
        kit = self.kit
        self.dust_dark = ts._dust(41, (GLASS[0], GLASS[1], GLASS[2], 1100), 260, 26, big=1.5, tone=0.0, alpha=(0.18, 0.5))
        self.dust_light = ts._dust(41, (GLASS[0], GLASS[1], GLASS[2], 1100), 260, 26, big=1.5, tone=1.0, alpha=(0.10, 0.32))
        # the label's texts
        self.cap_v = 34.0
        vals = ['ABOUT 1,560 SQ FT', 'OVER 2,500 SQ FT']
        self.val_paths = {s: kit.text(s, 0, 0, self.cap_v, F_LABB, None, 'l', 0.06) for s in vals}
        self.yr_paths = {s: kit.text(s, 0, 0, self.cap_v, F_LABB, None, 'l', 0.06) for s in ('1981', '2014')}
        vw = max(w for _, w in self.val_paths.values()) + 44.0
        yw = max(w for _, w in self.yr_paths.values()) + 40.0
        h = 64.0
        pad = 18.0
        cw = pad + vw + 16.0 + yw + pad
        ch = h + 2 * pad
        self.card_size = (cw, ch)
        self.card_win = ((-cw / 2 + pad, -h / 2, -cw / 2 + pad + vw, h / 2), (cw / 2 - pad - yw, -h / 2, cw / 2 - pad, h / 2))
        self.card_at = (SHEET[2] - 80.0 - cw / 2, 92.0 + ch / 2 + 32.0)     # clear of the corner pin
        # the map card's streets
        # a tall card in the free strip right of the 1981 house: big blocks, a big pin, a 34 px heading on two lines
        self.map_size = (352.0, 712.0)
        rng = np.random.default_rng(7)
        self.map_lots = []
        mw, mh = self.map_size
        gx0, gy0, gx1, gy1 = -mw / 2 + 22, -mh / 2 + 128, mw / 2 - 22, mh / 2 - 22
        nx, ny = 3, 4
        st_w = 16.0
        bw = (gx1 - gx0 - (nx - 1) * st_w) / nx
        bh = (gy1 - gy0 - (ny - 1) * st_w) / ny
        self.map_blocks = []
        for j in range(ny):
            for i in range(nx):
                bx0, by0 = gx0 + i * (bw + st_w), gy0 + j * (bh + st_w)
                self.map_blocks.append((bx0, by0, bx0 + bw, by0 + bh))
                park = (i, j) == (1, 0)
                lots = []
                if not park:
                    for q in range(2):                       # two rows of lots back to back, each facing its street
                        for r in range(4):
                            if rng.uniform() < 0.84:
                                lx0 = bx0 + 5 + q * (bw - 10) / 2
                                ly0 = by0 + 5 + r * (bh - 10) / 4
                                lots.append((lx0 + 3.0 + (0 if q == 0 else 2), ly0 + 3.0, lx0 + (bw - 10) / 2 - 3.0 - (2 if q == 0 else 0), ly0 + (bh - 10) / 4 - 3.0))
                self.map_lots.append((park, lots))
        b_from, b_to = self.map_blocks[3], self.map_blocks[8]
        self.map_pin_a = ((b_from[0] + b_from[2]) / 2 - 3, (b_from[1] + b_from[3]) / 2 + 4)
        self.map_pin_b = ((b_to[0] + b_to[2]) / 2 + 3, (b_to[1] + b_to[3]) / 2 - 4)
        self.map_head = [kit.text(s, 0, 0, 34.0, F_LABB, None, 'l', 0.05) for s in ('WHERE IT\u2019S', 'BUILT')]
        # the title block of the drawing
        self.tb = [kit.text('FLOOR PLAN', 0, 0, 15.0, F_LABB, None, 'l', 0.12),
                   kit.text('SINGLE-FAMILY HOUSE', 0, 0, 10.5, F_LAB, None, 'l', 0.10),
                   kit.text('LAYOUT IS ILLUSTRATIVE', 0, 0, 10.5, F_LAB, None, 'l', 0.10)]
        # the price strip and its label
        self.strip_txt = kit.text('PRICE', 0, 0, 40.0, F_LABB, None, 'l', 0.10)
        self.tile_txt = (kit.text('ONE', 0, 0, 1.0, F_LABB, None, 'l', 0.08), kit.text('SQ FT', 0, 0, 1.0, F_LABB, None, 'l', 0.08))
        self.l38 = kit.text('NEARLY +38%', 0, 0, 46.0, F_LABB, None, 'l', 0.04)
        self.l38y = kit.text('2020 TO 2025', 0, 0, 27.0, F_LABB, None, 'l', 0.10)
        self._built = True

    # ---- the lamp -----------------------------------------------------------------------------------------------
    @staticmethod
    def lamp(t):
        a = ss(ramp(t, *LAMP_81))
        b = ss(ramp(t, *LAMP_14))
        c = ss(ramp(t, *LAMP_25))
        rgb = _mix(_mix(_mix(LAMP_START, LAMP_WARM, a), LAMP_NEUTRAL, b), LAMP_TEAL, c)
        amb = _mix(_mix(_mix(AMB_WARM, AMB_WARM, a), AMB_NEUTRAL, b), AMB_TEAL, c)
        v = 1.0 + 0.006 * math.sin(2 * math.pi * 7.3 * t) + 0.003 * math.sin(2 * math.pi * 19.7 * t + 0.6)
        return np.asarray(rgb, np.float32) * np.float32(v), np.asarray(amb, np.float32)

    # ---- the roll -----------------------------------------------------------------------------------------------
    @staticmethod
    def roll_at(t):
        """(x of the roll's middle, its radius) while the paper is unrolling, else None."""
        if t >= ROLL[1]:
            return None
        u = clamp((t - ROLL[0]) / (ROLL[1] - ROLL[0]))
        e = 1 - (1 - u) ** 2.2
        x = lerp(560.0, SHEET[2], e)
        r = lerp(40.0, 13.0, e)
        return x - r, r

    # ---- the drawings --------------------------------------------------------------------------------------------
    def draw_table(self, c, t, mode, st):
        """Everything lying on the glass, in table units (the camera is already on the canvas)."""
        kit = self.kit
        P = self.pens[mode]
        T = mode == 'T'
        GLASS_FN(c, kit, mode, st['cam'], t)
        if T:
            c.drawPicture(self.dust_dark)
        # the blueprint
        self.draw_sheet(c, t, mode, st)
        # pins at the corners
        for (px, py, tp) in self.corner_pins():
            self.pin(c, mode, px, py, t, tp, 'brass')
        # the map card
        self.draw_map(c, t, mode, st)
        # the size label
        self.draw_card(c, t, mode, st)
        if not T:
            c.drawPicture(self.dust_light)
        else:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(*SHEET))
            c.drawPicture(self.dust_dark)
            c.restore()

    def corner_pins(self):
        x0, y0, x1, y1 = SHEET
        d = PIN_IN
        # (the top left one a little lower, clear of the tag)
        return [(x0 + d + 4, y0 + d + 18, -10.0), (x0 + d, y1 - d, -10.0), (x1 - d, y0 + d, PINS_R[0]), (x1 - d, y1 - d, PINS_R[1])]

    def draw_sheet(self, c, t, mode, st):
        kit = self.kit
        P = self.pens[mode]
        T = mode == 'T'
        x0, y0, x1, y1 = SHEET
        roll = self.roll_at(t)
        xr = roll[0] - roll[1] * 0.3 if roll else x1
        lift = 1.0 - ss(ramp(t, *FLOP)) if roll is None else 1.0
        # contact shadow of the sheet on the glass
        sh = _soft(skia.Color4f(0, 0, 0, 0.40 if T else 0.55), 7.0)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 2, y0 + 4, min(xr, x1) + 5, y1 + 6), sh)
        c.save()
        c.clipRect(skia.Rect.MakeLTRB(x0, y0, xr, y1))
        rect = skia.Rect.MakeLTRB(x0, y0, x1, y1)
        dk, lt, fgain = _fiber_images(int(x1 - x0), int(y1 - y0))
        base = tuple(v * fgain for v in BP_T) if T else BP_C
        c.drawRect(rect, kit.paper(tuple(_e(v) for v in base), 340, None, 1.0))
        mott = kit.paper((1.0, 1.0, 1.0), 2600, skia.BlendMode.kModulate, 0.55)        # cyanotype is never even
        c.drawRect(rect, mott)
        # the coating's brush strokes and the paper's fibres, which the lamp shows up
        fp = self._fibp.get(mode)
        if fp is None:
            lm = skia.Matrix()
            lm.setTranslate(x0, y0)
            fp = []
            for img, blend, a in ((dk, skia.BlendMode.kModulate, 1.0 if T else 0.45), (lt, skia.BlendMode.kSrcOver, 1.0 if T else 0.35)):
                p = skia.Paint()
                p.setShader(img.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear), lm))
                p.setBlendMode(blend)
                p.setAlphaf(a)
                fp.append(p)
            self._fibp[mode] = fp
            if T:                                               # again over the drawn lines: they are paper too
                p = skia.Paint()
                p.setShader(dk.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear), lm))
                p.setBlendMode(skia.BlendMode.kModulate)
                p.setAlphaf(0.6)
                self._fibp['T2'] = p
        for p in fp:
            c.drawRect(rect, p)
        # the drawing's border and title block
        bd = 26.0
        c.drawRect(skia.Rect.MakeLTRB(x0 + bd, y0 + bd, x1 - bd, y1 - bd), P.line(0.75, 2.2))
        c.drawRect(skia.Rect.MakeLTRB(x0 + bd + 6, y0 + bd + 6, x1 - bd - 6, y1 - bd - 6), P.line(0.45, 0.9))
        tbx0, tby0 = x0 + bd + 58, y0 + bd + 6                   # upper left, clear of the caption band, the tag and the pin
        tbx1, tby1 = tbx0 + 330, tby0 + 104
        c.drawRect(skia.Rect.MakeLTRB(tbx0, tby0, tbx1, tby1), P.line(0.7, 1.4))
        c.drawLine(tbx0, tby0 + 40, tbx1, tby0 + 40, P.line(0.6, 1.0))
        for (pth, w), (yy) in zip(self.tb, (tby0 + 28, tby0 + 64, tby0 + 88)):
            c.save()
            c.translate(tbx0 + 16, yy)
            c.drawPath(pth, P.fill(0.85))
            c.restore()
        # the plan, in feet
        c.save()
        c.translate(PX0, PY0)
        c.scale(PF, PF)
        R, ext, living = self.plan.draw(c, P, t, st['u'], st['k'], mode)
        self.plan.ghost(c, P, st['ghost'], t)
        if T:
            c.save()
            c.scale(1.0 / PF, 1.0 / PF)
            c.translate(-PX0, -PY0)
            c.drawRect(rect, self._fibp['T2'])
            c.restore()
        # the square foot: scored round, then lifted out
        if st['score'] > 0 and st['lift'] <= 0.0:
            tx, ty = TILE
            n = st['score']
            per = 4.0 * n
            pth = skia.Path()
            pth.moveTo(tx, ty)
            pts = [(tx + 1, ty), (tx + 1, ty + 1), (tx, ty + 1), (tx, ty)]
            px, py = tx, ty
            for (qx, qy) in pts:
                seg = min(1.0, per)
                if seg <= 0:
                    break
                pth.lineTo(px + (qx - px) * seg, py + (qy - py) * seg)
                per -= 1.0
                px, py = qx, qy
            c.drawPath(pth, P.line(1.0, 0.07))
        if st['lift'] > 0.0:
            # the hole, exactly the square's footprint: the lit glass below, the cut edge round it (the paper's white
            # core), the paper's thickness shading the glass just inside two sides, torn fibres standing into it
            tx, ty = TILE
            hole = skia.Rect.MakeLTRB(tx, ty, tx + 1, ty + 1)
            # (the glass is the lamp's hot core here: a little less of it, so that it is not burnt out to a white tile)
            c.drawRect(hole, kit.paper(tuple(_e(v) for v in HOLE_T), 300, None, 0.8) if T else _fill(skia.Color4f(0.02, 0.02, 0.02, 1)))
            c.save()
            c.clipRect(hole)
            sh_ = 0.20                                           # the paper's cut wall shades the glass inside two sides
            for (gx0, gy0, gx1, gy1) in ((tx, ty, tx + 1, ty + sh_), (tx, ty, tx + sh_, ty + 1)):
                gp = skia.Paint(AntiAlias=True)
                pts = [(gx0, gy0), (gx0, gy1)] if gx1 - gx0 > gy1 - gy0 else [(gx0, gy0), (gx1, gy0)]
                gp.setShader(skia.GradientShader.MakeLinear(pts, [skia.Color4f(0, 0, 0, 0.62 if T else 0.5), skia.Color4f(0, 0, 0, 0.0)], [0.0, 1.0]))
                c.drawRect(skia.Rect.MakeLTRB(gx0, gy0, gx1, gy1), gp)
            c.restore()
            # the cut wall facing the room light, bright, on the other two sides
            c.drawLine(tx + 1 - 0.03, ty + 0.06, tx + 1 - 0.03, ty + 1, P.line(0.95, 0.06))
            c.drawLine(tx + 0.06, ty + 1 - 0.03, tx + 1, ty + 1 - 0.03, P.line(0.95, 0.06))
            hair = _stroke(skia.Color4f(0, 0, 0, 0.7) if T else _c4lin(LINE_C, 0.8), 0.014)
            for (side_, pos, ln, sk) in HOLE_HAIRS:
                if side_ == 0:
                    a, b = (tx + pos, ty), (tx + pos + sk, ty + ln)
                elif side_ == 1:
                    a, b = (tx + 1, ty + pos), (tx + 1 - ln, ty + pos + sk)
                elif side_ == 2:
                    a, b = (tx + pos, ty + 1), (tx + pos + sk, ty + 1 - ln)
                else:
                    a, b = (tx, ty + pos), (tx + ln, ty + pos + sk)
                c.drawLine(a[0], a[1], b[0], b[1], hair)
        c.restore()
        c.restore()
        # pin holes in the paper (the map card's are on the card)
        # the roll, the paper still on it: a cylinder lying on the glass, lit from above, its own shadow beside it
        if roll:
            xm, r = roll
            if T:
                c.drawRect(skia.Rect.MakeLTRB(xm + r * 0.6, y0 + 3, xm + r + 34, y1 + 3), _soft(skia.Color4f(0, 0, 0, 0.55), 12.0))
                lp = skia.Paint(AntiAlias=True)                   # the sheet curving up into the roll lets less through
                lp.setShader(skia.GradientShader.MakeLinear([(xm - r * 3.0, 0), (xm - r * 0.6, 0)],
                             [skia.Color4f(0, 0, 0, 0.0), skia.Color4f(0, 0, 0, 0.55)], [0.0, 1.0]))
                c.drawRect(skia.Rect.MakeLTRB(xm - r * 3.0, y0, xm - r * 0.6, y1), lp)
                c.drawRect(skia.Rect.MakeLTRB(xm - r, y0, xm + r, y1), _fill(_c4lin((0.010, 0.016, 0.030))))
            else:
                p = skia.Paint(AntiAlias=True)
                p.setShader(skia.GradientShader.MakeLinear([(xm - r, 0), (xm + r, 0)],
                            [_c4lin((0.10, 0.13, 0.20)), _c4lin((0.46, 0.52, 0.62)), _c4lin((0.92, 0.94, 0.96)),
                             _c4lin((0.55, 0.60, 0.68)), _c4lin((0.16, 0.19, 0.25)), _c4lin((0.03, 0.04, 0.06))],
                            [0.0, 0.18, 0.36, 0.55, 0.85, 1.0]))
                c.drawRect(skia.Rect.MakeLTRB(xm - r, y0, xm + r, y1), p)
                for k in range(3):                                 # the edges of the turns, seen at the ends of the roll
                    yy = y0 + 1.5 + k * 1.2
                    c.drawLine(xm - r * (0.9 - 0.25 * k), yy, xm + r * (0.9 - 0.25 * k), yy, _stroke(_c4lin((0.05, 0.06, 0.09), 0.6), 0.8))
                    yy = y1 - 1.5 - k * 1.2
                    c.drawLine(xm - r * (0.9 - 0.25 * k), yy, xm + r * (0.9 - 0.25 * k), yy, _stroke(_c4lin((0.05, 0.06, 0.09), 0.6), 0.8))
                lp = skia.Paint(AntiAlias=True)
                lp.setShader(skia.GradientShader.MakeLinear([(xm - r * 3.0, 0), (xm - r * 0.6, 0)],
                             [_c4lin((0.5, 0.55, 0.62), 0.0), _c4lin((0.5, 0.55, 0.62), 0.35)], [0.0, 1.0]))
                c.drawRect(skia.Rect.MakeLTRB(xm - r * 3.0, y0, xm - r * 0.6, y1), lp)
        elif lift > 0.01:
            # the free edge is still a little off the glass: light under it, a soft line of shadow
            if T:
                c.drawRect(skia.Rect.MakeLTRB(x1 - 3, y0, x1 + 16 * lift, y1), _soft(skia.Color4f(0, 0, 0, 0.35 * lift), 8.0))
        # curl: the sheet's edges stand a hair off the glass between the pins
        if not T:
            c.drawRect(skia.Rect.MakeLTRB(x0, y0, min(xr, x1), y0 + 3), _fill(_c4lin((0.55, 0.62, 0.72), 0.35)))
        else:
            c.drawRect(skia.Rect.MakeLTRB(x0, y1 - 18, min(xr, x1), y1), _soft(skia.Color4f(0, 0, 0, 0.12), 9.0))

    def pin(self, c, mode, x, y, t, t_in, kind, h=None):
        """A domed pin seen from above. t_in: when it is pressed in (h falls from 1 to 0 just before). kind: 'brass' or
        'red'. h overrides the height (0 on the paper, 1 well above it)."""
        if h is None:
            if t < t_in - 0.22:
                return
            u = clamp((t - (t_in - 0.22)) / 0.22)
            h = (1 - eout(u, 2.0)) if u < 1 else 0.0
            if t > t_in:
                h = -0.04 * math.exp(-(t - t_in) / 0.05) * math.sin((t - t_in) * 60)       # it seats
        T = mode == 'T'
        rr = PIN_R[kind]
        hp = max(0.0, h)
        sc = 1.0 + 0.9 * hp
        cx_, cy_ = self._cam_now
        # perspective: what is nearer the lens moves away from the middle of the frame
        hx = x + (x - cx_) * 0.06 * hp
        hy = y + (y - cy_) * 0.06 * hp
        # its shadow from the room light above and to the upper left: close and sharp when seated, wide and soft lifted
        off = rr * (0.42 + 3.2 * hp)
        a_sh = (0.62 if not T else 0.42) * (1 - 0.5 * hp)
        c.drawCircle(x + off * 0.62, y + off * 0.85, rr * sc * 0.98, _soft(skia.Color4f(0, 0, 0, a_sh), rr * 0.20 + 14.0 * hp))
        if hp < 0.08:                                         # where the dome's rim meets the paper
            c.drawCircle(x + rr * 0.10, y + rr * 0.14, rr * 1.02, _soft(skia.Color4f(0, 0, 0, 0.45 * (1 - hp / 0.08)), rr * 0.08))
        if h > 0.05:                                          # the needle shows while it is lifted
            c.drawLine(x, y, hx, hy, _stroke(_c4lin((0.0, 0.0, 0.0) if T else (0.55, 0.55, 0.56)), 2.2))
        if T:
            c.drawCircle(hx, hy, rr * sc, _fill(skia.Color4f(0, 0, 0, 1)))
            return
        r = rr * sc
        p = skia.Paint(AntiAlias=True)
        if kind == 'brass':
            cols = [_c4lin((1.0, 0.88, 0.56)), _c4lin((0.80, 0.55, 0.20)), _c4lin((0.42, 0.24, 0.07)), _c4lin((0.12, 0.07, 0.02))]
            bounce = (0.95, 0.70, 0.36)
        else:
            cols = [_c4lin((1.0, 0.55, 0.45)), _c4lin((0.72, 0.08, 0.05)), _c4lin((0.32, 0.02, 0.01)), _c4lin((0.08, 0.01, 0.0))]
            bounce = (0.85, 0.25, 0.18)
        p.setShader(skia.GradientShader.MakeRadial((hx - r * 0.34, hy - r * 0.40), r * 1.50, cols, [0.0, 0.32, 0.74, 1.0]))
        c.drawCircle(hx, hy, r, p)
        # the lit glass below bounces light into the lower right of the dome
        bp = skia.Paint(AntiAlias=True)
        bp.setShader(skia.GradientShader.MakeRadial((hx + r * 0.55, hy + r * 0.60), r * 0.75,
                     [_c4lin(bounce, 0.55), _c4lin(bounce, 0.0)], [0.0, 1.0]))
        c.save()
        c.clipPath(_circle_path(hx, hy, r))
        c.drawCircle(hx + r * 0.55, hy + r * 0.60, r * 0.75, bp)
        c.restore()
        c.drawCircle(hx, hy, r - 0.8, _stroke(skia.Color4f(0, 0, 0, 0.40), 1.6))
        # the window's highlight on the dome: a crisp small spot
        c.drawOval(skia.Rect.MakeLTRB(hx - r * 0.56, hy - r * 0.60, hx - r * 0.18, hy - r * 0.34), _soft(_c4lin((1.0, 0.98, 0.92), 0.95), r * 0.05))

    @staticmethod
    def _glint(c, x, y, rr, col):
        """A pin's specular highlight, for the glow drawing: a hot spot with a little halo."""
        c.drawOval(skia.Rect.MakeLTRB(x - rr * 0.62, y - rr * 0.66, x - rr * 0.12, y - rr * 0.28), _soft(skia.Color4f(*col, 0.55), rr * 0.14))
        c.drawOval(skia.Rect.MakeLTRB(x - rr * 0.52, y - rr * 0.58, x - rr * 0.24, y - rr * 0.38), _soft(skia.Color4f(*col, 1.0), rr * 0.04))

    def pin_glints(self, c, t):
        """The specular highlights of the pins, for the glow drawing."""
        for (x, y, tp) in self.corner_pins():
            if t < tp - 0.22:
                continue
            self._glint(c, x, y, PIN_R['brass'], (1, 0.93, 0.78))

    # ---- the map card ---------------------------------------------------------------------------------------------
    def map_pose(self, t):
        """(x, y, degrees) of the map card, or None."""
        if t < MAP_IN[0] or t > MAP_OUT[1]:
            return None
        u = eout(clamp((t - MAP_IN[0]) / (MAP_IN[1] - MAP_IN[0])), 3.0)
        v = ss(clamp((t - MAP_OUT[0]) / (MAP_OUT[1] - MAP_OUT[0])))
        x = 1696.0 + 440.0 * (1 - u) + 560.0 * v                # in the free strip right of the 1981 house
        y = 506.0 - 24.0 * (1 - u) + 16.0 * v
        return x, y, -1.0 + 3.0 * (1 - u) - 2.0 * v

    def map_pin_state(self, t):
        """(x, y in card units, height) of the map pin, and whether the first hole is open."""
        (ax, ay), (bx, by) = self.map_pin_a, self.map_pin_b
        if t < MAP_PULL[0]:
            return ax, ay, 0.0, False
        if t < MAP_MOVE[0]:
            u = eout(clamp((t - MAP_PULL[0]) / (MAP_PULL[1] - MAP_PULL[0])), 2.0)
            return ax, ay, 0.45 * u, True
        if t < MAP_PRESS - 0.16:
            u = ss(clamp((t - MAP_MOVE[0]) / (MAP_MOVE[1] - MAP_MOVE[0])))
            return lerp(ax, bx, u), lerp(ay, by, u) - 34.0 * math.sin(math.pi * u), 0.45 + 0.08 * math.sin(math.pi * u), True
        if t < MAP_PRESS:
            u = clamp((t - (MAP_PRESS - 0.16)) / 0.16)
            return bx, by, 0.45 * (1 - ein(u, 2.0)), True
        return bx, by, 0.0, True

    def draw_map(self, c, t, mode, st):
        pose = self.map_pose(t)
        if pose is None:
            return
        self._build()
        kit = self.kit
        T = mode == 'T'
        x, y, d = pose
        mw, mh = self.map_size
        c.save()
        c.translate(x, y)
        c.rotate(d)
        c.drawRect(skia.Rect.MakeLTRB(-mw / 2 + 5, -mh / 2 + 8, mw / 2 + 8, mh / 2 + 11), _soft(skia.Color4f(0, 0, 0, 0.42 if T else 0.55), 7.0))
        card = kit.paper(tuple(_e(v) for v in (CARD_T if T else CARD_C)), 300, None, 0.55)
        c.drawRect(skia.Rect.MakeLTRB(-mw / 2, -mh / 2, mw / 2, mh / 2), card)
        ink = (lambda a: _fill(skia.Color4f(0, 0, 0, a))) if T else (lambda a: _fill(_c4lin(INK_C, a)))
        block = _fill(skia.Color4f(0, 0, 0, 0.30)) if T else _fill(_c4lin((0.52, 0.56, 0.50)))
        parkp = _fill(skia.Color4f(0, 0, 0, 0.42)) if T else _fill(_c4lin((0.30, 0.46, 0.26)))
        lotp = _fill(skia.Color4f(0, 0, 0, 0.50)) if T else _fill(_c4lin((0.22, 0.22, 0.24)))
        for (b, (park, lots)) in zip(self.map_blocks, self.map_lots):
            c.drawRect(skia.Rect.MakeLTRB(*b), parkp if park else block)
            for lt in lots:
                c.drawRect(skia.Rect.MakeLTRB(*lt), lotp)
            if park:
                for k in range(6):
                    c.drawCircle(b[0] + 24 + (k % 2) * 44, b[1] + 22 + (k // 2) * 40, 8.0, ink(0.35) if T else _fill(_c4lin((0.12, 0.25, 0.12))))
        c.drawRect(skia.Rect.MakeLTRB(-mw / 2 + 9, -mh / 2 + 9, mw / 2 - 9, mh / 2 - 9), _stroke(skia.Color4f(0, 0, 0, 0.5) if T else _c4lin(INK_C, 0.6), 1.6))
        for (hp, hw), yb in zip(self.map_head, (-mh / 2 + 58, -mh / 2 + 104)):
            c.save()
            c.translate(-mw / 2 + 24, yb)
            c.drawPath(hp, ink(0.85 if T else 0.92))
            c.restore()
        # the hole the pin leaves
        px, py, ph, open1 = self.map_pin_state(t)
        if not T and open1:
            c.drawCircle(*self.map_pin_a, 3.4, _fill(skia.Color4f(0, 0, 0, 0.6)))
        # the pin
        save_cam = self._cam_now
        self._cam_now = (save_cam[0] - x, save_cam[1] - y)       # perspective is about the frame's middle
        self.pin(c, mode, px, py, t, 0.0, 'red', h=ph)
        self._cam_now = save_cam
        c.restore()

    def map_glow(self, c, t):
        pose = self.map_pose(t)
        if pose is None:
            return
        px, py, ph, open1 = self.map_pin_state(t)
        x, y, d = pose
        c.save()
        c.translate(x, y)
        c.rotate(d)
        if open1:                                                  # the lamp through the empty hole
            c.drawCircle(*self.map_pin_a, 2.9, _fill(skia.Color4f(1, 1, 1, 1)))
            c.drawCircle(*self.map_pin_a, 8.0, _soft(skia.Color4f(1, 1, 1, 0.35), 4.5))
        rr = PIN_R['red'] * (1.0 + 0.9 * ph)
        self._glint(c, px, py, rr, (1, 0.9, 0.85))
        c.restore()

    def occlude(self, c, t):
        """Black out the glow layer under the cards: the glass's lit edge and the pins' glints do not shine through them."""
        blk = _fill(skia.Color4f(0, 0, 0, 1))
        pose = self.map_pose(t)
        if pose is not None:
            x, y, d = pose
            mw, mh = self.map_size
            c.save()
            c.translate(x, y)
            c.rotate(d)
            c.drawRect(skia.Rect.MakeLTRB(-mw / 2, -mh / 2, mw / 2, mh / 2), blk)
            c.restore()
        pose = self.card_pose(t)
        if pose is not None:
            x, y, d, h = pose
            cw, ch = self.card_size
            sc = 1.0 + max(0.0, h)
            c.save()
            c.translate(x, y)
            c.rotate(d)
            c.scale(sc, sc)
            c.drawRect(skia.Rect.MakeLTRB(-cw / 2, -ch / 2, cw / 2, ch / 2), blk)
            c.restore()

    # ---- the split-flap size label -----------------------------------------------------------------------------
    def card_pose(self, t):
        """(x, y, degrees, height above the paper) of the size label, or None."""
        if t < CARD_IN[0] - 0.25 or t > CARD_OUT[1]:
            return None
        x, y = self.card_at
        u = clamp((t - (CARD_IN[0] - 0.25)) / (CARD_IN[1] - CARD_IN[0] + 0.25))
        h = (1 - eout(u, 2.4)) * 0.30
        if t > CARD_IN[1]:
            h = -0.012 * math.exp(-(t - CARD_IN[1]) / 0.06)
        d = 0.8 + 2.4 * h
        v = clamp((t - CARD_OUT[0]) / (CARD_OUT[1] - CARD_OUT[0]))
        if v > 0:
            h = 0.06 * math.sin(math.pi * min(1.0, v * 1.4))
            e = ss(v)
            x += 360.0 * e                     # pulled up and away, off the top edge
            y -= 340.0 * e
            d += 5.0 * v
        return x, y - 40.0 * max(0.0, h) / 0.30, d, h

    def draw_card(self, c, t, mode, st):
        pose = self.card_pose(t)
        if pose is None:
            return
        self._build()
        kit = self.kit
        T = mode == 'T'
        x, y, d, h = pose
        cw, ch = self.card_size
        sc = 1.0 + max(0.0, h)
        off = 6.0 + 60.0 * max(0.0, h)
        c.save()
        c.translate(x + off * 0.5, y + off)
        c.rotate(d)
        c.scale(sc, sc)
        c.drawRect(skia.Rect.MakeLTRB(-cw / 2, -ch / 2, cw / 2, ch / 2), _soft(skia.Color4f(0, 0, 0, (0.45 if T else 0.6) * (1 - 1.5 * max(0.0, h))), 6.0 + 30 * max(0.0, h)))
        c.restore()
        c.save()
        c.translate(x, y)
        c.rotate(d)
        c.scale(sc, sc)
        card = kit.paper(tuple(_e(v) for v in (CARD_T if T else CARD_C)), 300, None, 0.5)
        c.drawRect(skia.Rect.MakeLTRB(-cw / 2, -ch / 2, cw / 2, ch / 2), card)
        if not T:
            c.drawRect(skia.Rect.MakeLTRB(-cw / 2, -ch / 2, cw / 2, ch / 2), _stroke(skia.Color4f(1, 1, 1, 0.35), 1.2))
        p = clamp((t - FLIP[0]) / (FLIP[1] - FLIP[0]))
        flap = _fill(skia.Color4f(0, 0, 0, 1)) if T else _fill(_c4lin((0.030, 0.028, 0.026)))
        cream = _fill(skia.Color4f(0, 0, 0, 1)) if T else _fill(_c4lin((0.92, 0.88, 0.78)))
        amber = _fill(skia.Color4f(0, 0, 0, 1)) if T else _fill(_c4lin((1.0, 0.62, 0.20)))
        cool = _fill(skia.Color4f(0, 0, 0, 1)) if T else _fill(_c4lin((0.80, 0.92, 1.0)))
        cap = self.cap_v

        def vfont(s):
            pth, w = self.val_paths[s]
            m = skia.Matrix()
            m.setTranslate(0, cap / 2)
            out = skia.Path()
            pth.transform(m, out)
            return out, w

        def yfont(s):
            pth, w = self.yr_paths[s]
            m = skia.Matrix()
            m.setTranslate(0, cap / 2)
            out = skia.Path()
            pth.transform(m, out)
            return out, w
        _flip_draw(c, self.card_win[0], 'ABOUT 1,560 SQ FT', 'OVER 2,500 SQ FT', p, cream, cream, flap, vfont)
        _flip_draw(c, self.card_win[1], '1981', '2014', p, amber, cool, flap, yfont)
        c.restore()

    # ---- what is lifted towards the lens: the square foot, its price strip, the label ------------------------------
    def near(self, t):
        """None, or the state of the lifted square foot: k, how much larger it is drawn (it is that much nearer the
        lens), h = 1 - 1/k, how far up it is, and e, its eased progress."""
        if t < LIFT[0]:
            return None
        u = clamp((t - LIFT[0]) / (LIFT[1] - LIFT[0]))
        e = eout(u, 2.6)
        k = lerp(1.0, TILE_K, e)
        bob = 0.010 * math.sin(2 * math.pi * 0.45 * (t - LIFT[1])) * ramp(t, LIFT[1] - 0.2, LIFT[1] + 0.5)
        k *= 1.0 + bob
        return {'k': k, 'h': 1.0 - 1.0 / k, 'u': u, 'e': e}

    def near_geo(self, t, st):
        """Screen geometry (1920 x 1080 units) of the lifted things."""
        n = st['near']
        cam = st['cam']
        k, h, e = n['k'], n['h'], n['e']
        tx, ty = _tile_world()
        gx, gy = 960.0 + cam[2] * (tx - cam[0]), 540.0 + cam[2] * (ty - cam[1])      # its place on the plan
        sx, sy = 960.0 + (gx - 960.0) * k, 540.0 + (gy - 540.0) * k                    # where it is now
        side = PF * cam[2] * k
        ang = -7.0 * e + 0.6 * math.sin(2 * math.pi * 0.31 * max(0.0, t - LIFT[1]))
        sh = (24.0 + 70.0 * h, 36.0 + 100.0 * h)                                          # its shadow's offset
        # the strip hangs from its top right corner; the 2020 length, and the length now
        L0 = 500.0
        gr = clamp((t - STRETCH[0]) / (STRETCH[1] - STRETCH[0]))
        gr = ss(gr) if gr < 1 else 1.0
        if t > STRETCH[1]:
            gr = 1.0 + 0.006 * math.exp(-(t - STRETCH[1]) / 0.08) * math.sin((t - STRETCH[1]) * 50)   # the ratchet stops
        sp = eout(clamp((t - STRIP[0]) / (STRIP[1] - STRIP[0])), 2.4)
        x0 = sx + side * 0.5 + 34.0
        y0 = sy - side * 0.5 - 6.0
        # it tips a little as it comes up, as a square of paper lifted by one corner would, and keeps a slight tilt
        tilt = 13.0 * e + 7.0 * math.sin(math.pi * n['u'])
        if t > LIFT[1]:
            tilt += 1.2 * math.sin(2 * math.pi * 0.27 * (t - LIFT[1]))
        return {'g': (gx, gy), 's': (sx, sy), 'side': side, 'gside': PF * cam[2], 'ang': ang, 'sh': sh, 'h': h,
                'tilt': tilt, 'L0': L0, 'L': L0 * (1.0 + 0.375 * gr), 'gr': gr, 'sp': sp, 'strip': (x0, y0, 124.0)}

    @staticmethod
    def tile_faces(G):
        """Screen corners of the lifted square's top face and of its underside (clockwise from the top left). The
        square is tipped by G['tilt'] degrees about a diagonal-ish axis and seen in a little perspective; its
        underside is a paper's thickness farther from the lens, so it shows towards the middle of the frame."""
        sx, sy = G['s']
        side, ang, th = G['side'], math.radians(G['ang']), math.radians(G['tilt'])
        kx, ky = math.cos(math.radians(35.0)), math.sin(math.radians(35.0))
        ct, st_ = math.cos(th), math.sin(th)
        ca, sa = math.cos(ang), math.sin(ang)
        f = 2.6

        def proj(x, y, z):
            kv = kx * x + ky * y
            rx = x * ct + (ky * z) * st_ + kx * kv * (1 - ct)
            ry = y * ct + (-kx * z) * st_ + ky * kv * (1 - ct)
            rz = z * ct + (kx * y - ky * x) * st_
            q = f / (f - rz)
            px, py = rx * q, ry * q
            return sx + side * (px * ca - py * sa), sy + side * (px * sa + py * ca)
        corners = ((-0.5, -0.5), (0.5, -0.5), (0.5, 0.5), (-0.5, 0.5))
        top = [proj(x, y, 0.0) for x, y in corners]
        bot = [proj(x, y, -0.03) for x, y in corners]
        dx, dy = 960.0 - sx, 540.0 - sy
        dl = math.hypot(dx, dy) + 1e-6
        rev = side * 0.075 * G['h']
        bot = [(x + dx / dl * rev, y + dy / dl * rev) for x, y in bot]
        return top, bot

    def draw_near(self, c, t, mode, st):
        """The square foot, its price strip and the label, drawn with the screen's own matrix (1920 x 1080 units)."""
        if st['near'] is None:
            return
        kit = self.kit
        T = mode == 'T'
        G = self.near_geo(t, st)
        sx, sy = G['s']
        side, h = G['side'], G['h']
        shx, shy = G['sh']
        paper = kit.paper(tuple(_e(v) for v in (CARD_T if T else CARD_C)), 260, None, 0.5)
        ink = _fill(skia.Color4f(0, 0, 0, 0.88)) if T else _fill(_c4lin(INK_C, 0.95))
        # shadows first, all on the plan below. The square's own falls beside the hole it came out of: wider and
        # softer the higher it goes. It is cast by the room light, so it does not dim the lamp shining up the hole.
        shade = (0.50 if not T else 0.40) * (1.0 - 0.25 * h)
        gx, gy = G['g']
        gs = G['gside']
        c.save()
        if T:
            c.clipRect(skia.Rect.MakeXYWH(gx - gs / 2, gy - gs / 2, gs, gs), skia.ClipOp.kDifference)
        c.translate(gx + gs * (0.12 + 0.30 * h), gy + gs * (0.18 + 0.42 * h))
        c.rotate(G['ang'] * 0.6)
        q = gs * (0.50 + 0.55 * h)
        c.drawRect(skia.Rect.MakeLTRB(-q, -q, q, q), _soft(skia.Color4f(0, 0, 0, (0.58 if not T else 0.28) * (1.0 - 0.40 * h)), 2.0 + 0.50 * gs * h))
        c.restore()
        x0, y0, hg = G['strip']
        vis = G['L'] * G['sp']
        if G['sp'] > 0:
            c.drawRect(skia.Rect.MakeLTRB(x0 + shx, y0 + shy, x0 + vis + shx, y0 + hg + shy), _soft(skia.Color4f(0, 0, 0, shade * 0.7), 8.0 + 24.0 * h))
        la = clamp((t - LAB38[0]) / (LAB38[1] - LAB38[0]))
        lab = None
        if la > 0:
            (p1, w1), (p2, w2) = self.l38, self.l38y
            cw = max(w1, w2) + 64.0
            chh = 46.0 + 27.0 + 30.0 + 44.0
            hh = (1 - eout(la, 2.4)) * 0.28 if la < 1 else -0.010 * math.exp(-(t - LAB38[1]) / 0.06)
            lx = x0 + G['L'] - cw / 2 + 6.0
            ly = y0 + hg + 36.0 + chh / 2
            lab = (lx, ly, cw, chh, hh, p1, w1, p2, w2)
            c.save()
            c.translate(lx + shx * (0.5 + hh), ly + shy * (0.5 + hh))
            c.rotate(1.4)
            c.scale(1 + max(0.0, hh), 1 + max(0.0, hh))
            c.drawRect(skia.Rect.MakeLTRB(-cw / 2, -chh / 2, cw / 2, chh / 2), _soft(skia.Color4f(0, 0, 0, shade), 7.0 + 26 * max(0.0, hh)))
            c.restore()
        # the price strip: a paper tag on a thread, PRICE PER SQ FT; it grows by nearly 38%
        if G['sp'] > 0:
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x0 - 4, y0 - 6, x0 + vis + 4, y0 + hg + 6))
            L, L0 = G['L'], G['L0']
            body = _poly([(x0, y0 + 20), (x0 + 20, y0), (x0 + L, y0), (x0 + L, y0 + hg), (x0 + 20, y0 + hg), (x0, y0 + hg - 20)])
            c.drawPath(body, paper)
            if G['gr'] > 0:
                ext = skia.Rect.MakeLTRB(x0 + L0, y0, x0 + L, y0 + hg)
                c.drawRect(ext, _fill(skia.Color4f(0, 0, 0, 0.12)) if T else _fill(_c4lin((0.36, 0.80, 0.84), 0.62)))
                dash = _stroke(skia.Color4f(0, 0, 0, 0.6) if T else _c4lin((0.10, 0.09, 0.08), 0.85), 2.6)
                dash.setPathEffect(skia.DashPathEffect.Make([10.0, 7.0], 0.0))
                c.drawLine(x0 + L0, y0 + 5, x0 + L0, y0 + hg - 5, dash)
            if not T:
                c.drawPath(body, _stroke(skia.Color4f(1, 1, 1, 0.45), 1.6))
            c.drawCircle(x0 + 26, y0 + hg / 2, 8.0, _fill(skia.Color4f(0, 0, 0, 1)) if T else _fill(_c4lin((0.04, 0.04, 0.04))))
            c.drawCircle(x0 + 26, y0 + hg / 2, 12.0, _stroke(skia.Color4f(0, 0, 0, 0.3) if T else _c4lin((0.55, 0.50, 0.40)), 2.0))
            pth, w = self.strip_txt
            c.save()
            c.translate(x0 + 56, y0 + hg / 2 + 20)
            c.drawPath(pth, ink)
            c.restore()
            c.restore()
        # the thread from the square to the strip
        cx_, cy_ = sx + side * 0.36, sy - side * 0.36
        if G['sp'] > 0:
            thr = skia.Path()
            thr.moveTo(cx_, cy_)
            thr.quadTo((cx_ + x0 + 26) / 2, max(cy_, y0 + hg / 2) + 22, x0 + 26, y0 + hg / 2)
            c.drawPath(thr, _stroke(skia.Color4f(0, 0, 0, 0.85) if T else _c4lin((0.62, 0.50, 0.34)), 2.2))
        # the square foot: a piece of the blueprint with its share of the grid. First its cut sides, the paper's
        # white core, where they show (towards the middle of the frame), lit or shaded by the room light.
        top, bot = self.tile_faces(G)
        mx_, my_ = sum(p[0] for p in top) / 4, sum(p[1] for p in top) / 4
        for i in range(4):
            a, b = top[i], top[(i + 1) % 4]
            quad = _poly([a, b, bot[(i + 1) % 4], bot[i]])
            if T:
                c.drawPath(quad, _fill(skia.Color4f(0, 0, 0, 1)))
                continue
            nx_, ny_ = (a[0] + b[0]) / 2 - mx_, (a[1] + b[1]) / 2 - my_
            nl = math.hypot(nx_, ny_) + 1e-6
            lit = clamp(0.5 + 0.5 * (-(nx_ * 0.6 + ny_ * 0.8) / nl))
            c.drawPath(quad, _fill(_c4lin(_mix((0.30, 0.31, 0.33), (0.86, 0.87, 0.86), lit))))
        m = skia.Matrix()
        m.setPolyToPoly([skia.Point(0, 0), skia.Point(PF, 0), skia.Point(PF, PF), skia.Point(0, PF)], [skia.Point(*p) for p in top])
        c.save()
        c.concat(m)
        base = tuple(v * (0.80 if T else 1.0) for v in (BP_T if T else BP_C))
        c.drawRect(skia.Rect.MakeLTRB(0, 0, PF, PF), kit.paper(tuple(_e(v) for v in base), 340, None, 1.0))
        P = self.pens[mode]
        c.drawRect(skia.Rect.MakeLTRB(0, 0, PF, PF), P._paint(P.line_rgb, 0.30, 0.6))
        c.drawRect(skia.Rect.MakeLTRB(0.4, 0.4, PF - 0.4, PF - 0.4), P._paint(P.line_rgb, 0.95, 0.8))
        (p1, w1), (p2, w2) = self.tile_txt                     # lettered like the rooms
        capf = PF * 0.70 / w2
        for pth, w, yb in ((p1, w1, PF / 2 - capf * 0.30), (p2, w2, PF / 2 + capf * 1.30)):
            c.save()
            c.translate(PF / 2 - w * capf / 2, yb)
            c.scale(capf, capf)
            c.drawPath(pth, P.fill(0.96))
            c.restore()
        c.restore()
        if t >= SCORE[0]:
            pass
        # the label, landing on "38%"
        if lab is not None:
            lx, ly, cw, chh, hh, p1, w1, p2, w2 = lab
            c.save()
            c.translate(lx, ly - 30.0 * max(0.0, hh))
            c.rotate(1.4 + 4.0 * max(0.0, hh))
            sc = 1 + max(0.0, hh)
            c.scale(sc, sc)
            c.drawRect(skia.Rect.MakeLTRB(-cw / 2, -chh / 2, cw / 2, chh / 2), paper)
            if not T:
                c.drawRect(skia.Rect.MakeLTRB(-cw / 2, -chh / 2, cw / 2, chh / 2), _stroke(skia.Color4f(1, 1, 1, 0.4), 1.4))
            teal_ink = _fill(skia.Color4f(0, 0, 0, 0.92)) if T else _fill(_c4lin((0.0, 0.26, 0.30)))
            c.save()
            c.translate(-w1 / 2, -chh / 2 + 22 + 46)
            c.drawPath(p1, teal_ink)
            c.restore()
            c.save()
            c.translate(-w2 / 2, -chh / 2 + 22 + 46 + 30 + 27)
            c.drawPath(p2, ink)
            c.restore()
            c.restore()

    def near_glow(self, c, t, st):
        """The hole the square foot leaves, lit by the lamp, and its bright cut edges (screen units)."""
        if st['near'] is None:
            return
        G = self.near_geo(t, st)
        gx, gy = G['g']
        gs = G['gside']
        a = clamp(st['near']['u'] * 4)
        # the lamp, seen straight through the hole: exactly the square's footprint, a little light spilling round it
        c.drawRect(skia.Rect.MakeXYWH(gx - gs / 2 + gs * 0.2, gy - gs / 2 + gs * 0.2, gs * 0.8 - 1.5, gs * 0.8 - 1.5), _fill(skia.Color4f(1, 1, 1, 0.05 * a)))
        c.drawRect(skia.Rect.MakeXYWH(gx - gs / 2, gy - gs / 2, gs, gs), _soft(skia.Color4f(1, 1, 1, 0.07 * a), 9.0))
        top, bot = self.tile_faces(G)
        c.drawPath(_poly(top), _stroke(skia.Color4f(1, 1, 1, 0.26 * a), 1.8))

    # ---- one instant ----------------------------------------------------------------------------------------------
    def state(self, t):
        u = grow_at(t)
        k = shrink_at(t)
        return {'cam': cam_at(t), 'u': u, 'k': k, 'ghost': ss(ramp(u, 0.25, 0.9)) * (1.0 - ss(ramp(t, W_SINCE + 0.45, W_SINCE + 1.25))),
                'score': clamp((t - SCORE[0]) / (SCORE[1] - SCORE[0])) if t >= SCORE[0] else 0.0,
                'lift': clamp((t - LIFT[0]) / (LIFT[1] - LIFT[0])) if t >= LIFT[0] else 0.0,
                'near': self.near(t)}

    def light(self, t):
        self._build()
        kit = self.kit
        st = self.state(t)
        cam = st['cam']
        self._cam_now = (cam[0], cam[1])
        M = kit.mat(*cam)
        Ms = kit.mat(960.0, 540.0, 1.0)
        # rack focus: once the square foot is near the lens, the plan below goes a little soft
        soft = 4.0 * ss(ramp(t, LIFT[0] + 0.15, LIFT[1] + 0.1)) * kit.k
        layers = {}
        for mode, surf in (('T', kit.sT), ('C', kit.sC)):
            c = surf.getCanvas()
            c.resetMatrix()
            c.clear(skia.Color4f(0, 0, 0, 1))
            c.setMatrix(M)
            self.draw_table(c, t, mode, st)
            if mode == 'T' and soft <= 0.3:
                # the lamp's light spreads a little in the paper: the white lines bleed into the blue
                img = surf.makeImageSnapshot()
                c.resetMatrix()
                bs = BLEED[0] * kit.k * cam[2]
                p = skia.Paint()
                p.setImageFilter(skia.ImageFilters.Blur(bs, bs, skia.TileMode.kClamp))
                p.setBlendMode(skia.BlendMode.kLighten)
                p.setAlphaf(BLEED[1])
                c.drawImage(img, 0, 0, skia.SamplingOptions(), p)
                c.setMatrix(M)
            if soft > 0.3:
                img = surf.makeImageSnapshot()
                c.resetMatrix()
                p = skia.Paint()
                p.setImageFilter(skia.ImageFilters.Blur(soft, soft, skia.TileMode.kClamp))
                p.setBlendMode(skia.BlendMode.kSrc)
                c.drawImage(img, 0, 0, skia.SamplingOptions(), p)
            c.setMatrix(Ms)
            self.draw_near(c, t, mode, st)
            layers[mode] = _SRGB[surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]]
        # what glows by itself
        c = kit.sK.getCanvas()
        c.resetMatrix()
        c.clear(skia.Color4f(0, 0, 0, 1))
        c.setMatrix(M)
        GLASS_GLOW_FN(c, kit, cam, t)
        self.pin_glints(c, t)
        self.occlude(c, t)
        self.map_glow(c, t)
        if st['score'] > 0 and st['near'] is None:
            tx, ty = fx(TILE[0]), fy(TILE[1])
            n = st['score']
            ga = 1.0 if n < 1 else 0.55 + 0.45 * math.exp(-(t - SCORE[1]) / 0.5)
            c.save()
            c.translate(tx, ty)
            c.scale(PF, PF)
            pth = skia.Path()
            per = 4.0 * n
            px, py = 0.0, 0.0
            pth.moveTo(0, 0)
            for (qx, qy) in ((1, 0), (1, 1), (0, 1), (0, 0)):
                seg = min(1.0, per)
                if seg <= 0:
                    break
                pth.lineTo(px + (qx - px) * seg, py + (qy - py) * seg)
                per -= 1.0
                px, py = qx, qy
            wpx = max(0.07, 2.4 / (PF * cam[2]))
            c.drawPath(pth, _stroke(skia.Color4f(1, 1, 1, ga), wpx))
            hl = _stroke(skia.Color4f(1, 1, 1, 0.45 * ga), wpx * 3.5)
            hl.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, wpx * 1.6))
            c.drawPath(pth, hl)
            if n < 1:                                                     # the blade's bright point
                c.drawCircle(px + 0.0, py + 0.0, 0.0, _fill(skia.Color4f(0, 0, 0, 0)))
            c.restore()
        c.setMatrix(Ms)
        self.near_glow(c, t, st)
        E = _SRGB[kit.sK.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]]
        lamp, amb = self.lamp(t)
        fall = _lamp_fall(kit, cam)
        L = layers['T'] * (fall[..., None] * (lamp * np.float32(G_T)))
        L += layers['C'] * (amb * np.float32(G_C))
        L += E * (lamp * np.float32(G_E * 1.6))
        return L

    def frame(self, f):
        t = f / FPS
        n = _sub_n(t)
        if n <= 1:
            L = self.light(t)
        else:
            L = None
            for j in range(n):
                Lj = self.light(t + SHUTTER * (j + 0.5) / n - SHUTTER / 2)
                L = Lj if L is None else L + Lj
            L *= np.float32(1.0 / n)
        self.st.bloom(L, BLOOM, THRESH)
        return self.st.develop(L, frame=f, grain=GRAIN, exposure=EXPOSURE)


def _overlay(a, t):
    import captions
    import tags
    captions.LAST, captions._P = 1e9, None
    a = tags.draw(a, t)
    return captions.draw(a, t, 52)


if __name__ == '__main__':
    import time
    from PIL import Image
    args = sys.argv[1:]
    cap = '--cap' in args
    args = [a for a in args if a != '--cap']
    if args and args[0] == 'still':
        W_, H_ = (int(args[3]), int(args[4])) if len(args) > 4 else (1920, 1080)
        sc = Scene(W_, H_)
        for tv in [float(v) for v in args[1].split(',')]:
            f = int(round(tv * FPS))
            f = min(max(f, F0), F1)
            t0 = time.time()
            a = sc.frame(f)
            dt = time.time() - t0
            if cap:
                a = _overlay(a, f / FPS)
            out = args[2].replace('%', '%06.2f' % tv)
            Image.fromarray(a).save(out, quality=92)
            print('ok %.2f  frame %d  %.2f s' % (tv, f, dt), flush=True)
    else:
        print(__doc__)
