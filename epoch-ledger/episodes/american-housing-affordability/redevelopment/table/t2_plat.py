"""T2, "The pop-up bust": the drawn plat and the seventeen lots. Shared by t2_tex.py (the printing) and
t2_render.py (the paper engineering). Millimetres; the spread is 660 x 350, the fold is x = 0, +y is away from the reader.

Seventeen lots, one for every 100,000 single-family homes started in 2005 (about 1.7 million). In 2011 (about 430,000)
four houses stand, a fifth stands about a third raised, and twelve lie folded flat.
"""
import math
import random

HALF_W, HALF_H = 330.0, 175.0
COLS = {'L1': (-318.0, -244.0), 'L2': (-244.0, -170.0), 'L3': (-170.0, -96.0), 'L4': (-96.0, -22.0),
        'R1': (22.0, 96.0), 'R2': (96.0, 170.0), 'R3': (170.0, 244.0), 'R4': (244.0, 318.0)}
SETBACK = 12.0


def sA(x):
    return -151.0 + 3.5 * math.sin(x / 150.0 - 0.5)


def sB(x):
    return -43.0 + 6.0 * math.sin(x / 120.0 + 0.4)


def sC(x):
    return 63.0 + 5.0 * math.sin(x / 135.0 + 1.3)


def rear(x):
    return 158.0 + 2.5 * math.sin(x / 170.0 + 0.3)


HALF_ST = {'A': 9.0, 'B': 11.0, 'C': 11.0}
ROWS = {1: (lambda x: sA(x) + 9.0, lambda x: sB(x) - 11.0),
        2: (lambda x: sB(x) + 11.0, lambda x: sC(x) - 11.0),
        3: (lambda x: sC(x) + 11.0, rear)}

# lot number -> (row, column)
LOTS = {1: (1, 'L2'), 2: (1, 'L3'), 3: (1, 'L4'),
        4: (2, 'L2'), 5: (2, 'L3'), 6: (2, 'L4'), 7: (2, 'R1'), 8: (2, 'R2'), 9: (2, 'R3'),
        10: (3, 'L1'), 11: (3, 'L2'), 12: (3, 'L3'), 13: (3, 'L4'), 14: (3, 'R1'), 15: (3, 'R2'), 16: (3, 'R3'), 17: (3, 'R4')}
STANDING = (2, 9, 10, 15)
PARTIAL = (7,)
HERO = 2

# the title block, on the right-hand page nearest the reader
TITLE = (34.0, -163.0, 304.0, -62.0)        # x0, y0, x1, y1

# three house patterns: width, eave height, peak height, depth; door and window openings in the front card (a0, a1, b0, b1)
VARIANTS = {
    'A': dict(dims=(34.0, 21.0, 35.0, 16.0),
              holes=[(-12.0, -5.5, 2.0, 14.0), (-1.5, 5.0, 8.0, 15.0), (8.0, 14.0, 8.0, 15.0), (-2.6, 2.6, 23.5, 28.5)],
              side=[(4.5, 10.5, 8.0, 15.0)], chimney=0.17),
    'B': dict(dims=(38.0, 18.0, 30.0, 15.0),
              holes=[(-3.2, 3.2, 2.0, 13.0), (-15.0, -7.0, 7.0, 13.0), (7.0, 15.0, 7.0, 13.0)],
              side=[(4.0, 10.0, 7.0, 13.0)], chimney=-0.2),
    'C': dict(dims=(28.0, 28.0, 40.0, 16.0),
              holes=[(-9.5, -3.5, 2.0, 13.0), (1.0, 9.0, 6.0, 12.0), (-9.5, -3.5, 17.0, 24.0), (1.0, 9.0, 17.0, 24.0)],
              side=[(4.5, 11.0, 16.5, 23.5)], chimney=0.2),
}
PATTERN = {1: 'B', 2: 'A', 3: 'C', 4: 'A', 5: 'B', 6: 'C', 7: 'A', 8: 'B', 9: 'C', 10: 'B', 11: 'C', 12: 'A', 13: 'B',
           14: 'C', 15: 'A', 16: 'B', 17: 'A'}


def lot_outline(n, step=4.0):
    """The lot as a closed polygon (front edge, right side, back edge, left side)."""
    row, col = LOTS[n]
    x0, x1 = COLS[col]
    front, back = ROWS[row]
    k = max(2, int((x1 - x0) / step))
    xs = [x0 + (x1 - x0) * i / k for i in range(k + 1)]
    return [(x, front(x)) for x in xs] + [(x, back(x)) for x in reversed(xs)]


def houses():
    """One record per lot: where its house is hinged, how it is turned, and how far it is raised."""
    out = []
    for n in sorted(LOTS):
        r = random.Random(4100 + n)
        row, col = LOTS[n]
        x0, x1 = COLS[col]
        front = ROWS[row][0]
        xc = (x0 + x1) / 2 + r.uniform(-2.0, 2.0)
        yc = front(xc) + SETBACK + r.uniform(-0.8, 1.2)
        slope = math.degrees(math.atan((front(xc + 1) - front(xc - 1)) / 2.0))
        V = VARIANTS[PATTERN[n]]
        if n in STANDING:
            state, theta, bs, br = 'standing', r.uniform(87.5, 90.0), r.uniform(86.0, 90.0), r.uniform(87.0, 90.0)
        elif n in PARTIAL:
            state, theta, bs, br = 'partial', 30.0, -14.0, 24.0
        else:
            state, theta, bs, br = 'flat', r.uniform(1.3, 2.2), -r.uniform(2.5, 6.5), -r.uniform(2.5, 6.5)
        if n == HERO:
            theta, bs, br = 89.0, 88.5, 89.0
        out.append(dict(n=n, state=state, variant=PATTERN[n], dims=V['dims'], holes=V['holes'], side=V['side'], chimney=V['chimney'],
                        x=xc, y=yc, yaw=slope + r.uniform(-2.5, 2.5), theta=theta, beta_side=bs, beta_roof=br, seed=4100 + n))
    return out


if __name__ == '__main__':
    hs = houses()
    print(len(hs), 'lots;', sum(h['state'] == 'standing' for h in hs), 'standing;', sum(h['state'] == 'partial' for h in hs),
          'part raised;', sum(h['state'] == 'flat' for h in hs), 'flat')
