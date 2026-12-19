"""Sizes and places for pilot B, "The sheet of one hundred". Pure Python: imported by the texture script (skia),
the animation and the scene script (Blender), so the three can never disagree.

Sheet sizes are millimetres with the origin at the sheet's top left corner, x to the right, y down, as printed.
The table is metres: x to the right, y away from the camera, z up. There are two zones on the one table. Each is a
lit window in the dark glass (amber on the left for 1981, teal on the right for 2025) with a figure card lying on
the dark glass to its right.
"""
import math

PM = 26                    # texture pixels per millimetre
CW, CH = 22.0, 15.0        # one coupon
MS, HH = 6.0, 26.0         # margin all round, header above the coupons
WM, HMM = 2 * MS + 10 * CW, MS + HH + 10 * CH + MS          # 232 x 188
X0, Y0 = MS, MS + HH
HOLE = 0.60                # perforation hole radius
PITCH_X, PITCH_Y = CW / 10.0, CH / 7.0                       # holes fall exactly on every coupon corner
LEDGER, CARD, BLACK_CARD = (242, 232, 208), (247, 243, 234), (27, 25, 23)
INK = {'1981': (172, 74, 12), '2025': (8, 102, 106)}
LAMP = {'1981': (1.00, 0.54, 0.13), '2025': (0.07, 0.88, 0.84)}     # rd.LAMP_1981_LIN, rd.LAMP_2025_LIN
TORN = {'1981': 41, '2025': 28}
CARD_W, CARD_H = 172.0, 122.0    # the figure is 50 mm tall: it has to read on a phone in the widest shot

# ---- the table ---------------------------------------------------------------------------------------------------
ZONE = {'1981': (-0.310, 0.0), '2025': (0.157, 0.0)}         # centre of each window
WIN_W, WIN_H = {'1981': 0.272, '2025': 0.250}, 0.335
CARD_GAP = 0.012                                             # window edge to card
SHEET_C = (0.0, 0.0535)                                      # sheet centre in its zone
YAW = {'1981': math.radians(-1.2), '2025': math.radians(1.0)}
BASE_Y = -0.1475                                             # the line both blocks of torn coupons stand on
GAP = 0.0030                                                 # between strips in a block
CARD_C = {y: (WIN_W[y] / 2 + CARD_GAP + CARD_W / 2000.0, BASE_Y + CARD_H / 2000.0 - 0.002) for y in WIN_W}   # the figure card, in its zone
CARD_YAW = {'1981': math.radians(1.6), '2025': math.radians(-1.3)}


def lattice():
    """The one grid of mesh lines every piece of a sheet is cut from, so shared edges have identical vertices.
    Lines fall on every perforation hole and on every bridge between two holes."""
    us = [0.0, 2.0, 4.0] + [X0 + k * PITCH_X / 2 for k in range(201)] + [WM - 4.0, WM - 2.0, WM]
    vs = [0.0, 2.0, 4.0] + [MS + k * HH / 13.0 for k in range(13)] + [Y0 + k * PITCH_Y / 2 for k in range(141)] + [HMM - 4.0, HMM - 2.0, HMM]
    return us, vs


def pieces(year):
    """[(name, x_a, y_a, x_b, y_b)] for the pieces that tear off, in the order they tear. Whole rows come off from
    the foot of the sheet upward; what is left over comes off the left end of the next row."""
    full, rem = divmod(TORN[year], 10)
    out = []
    for k in range(full):
        r = 9 - k
        out.append(('row%d' % r, 0.0, Y0 + r * CH, WM, HMM if r == 9 else Y0 + (r + 1) * CH))
    r = 9 - full
    if rem:
        out.append(('part', 0.0, Y0 + r * CH, X0 + rem * CW, Y0 + (r + 1) * CH))
    return out


def landing(year):
    """Where each torn piece comes to rest: {name: (x, y, yaw)} of its centre in zone metres. Strips stand on the
    baseline in the order they were torn, left ends in line, so the block can be counted."""
    import random
    rnd = random.Random(7 if year == '1981' else 11)
    y = BASE_Y
    out = {}
    for name, xa, ya, xb, yb in pieces(year):
        w, h = (xb - xa) / 1000.0, (yb - ya) / 1000.0
        x = -WM / 2000.0 + w / 2 + rnd.uniform(-0.0010, 0.0010)
        out[name] = (x, y + h / 2, math.radians(rnd.uniform(-0.32, 0.32)))
        y += h + GAP
    return out
