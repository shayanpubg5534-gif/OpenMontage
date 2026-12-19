"""Pilot B, "The sheet of one hundred": what every piece of paper is doing in every picture.

The clip is film time 274.30 to 294.30 s: 600 frames at 30 a second, animated on twos, so 300 pictures. Picture p is
shown on frames 2p and 2p + 1 and is posed for clip time (p + 0.5) / 15. Nothing here knows about Blender: the scene
script asks for vertex positions and sets them; `python3 anim.py` writes events.json for the sound.

A row is torn the way a hand would do it, without the hand: one end is pinched and lifted, the tear runs along the
perforation from that end, the freed length swings a few degrees away from the sheet and rises toward the pinched
end, and when the last bridge parts the strip is carried to its place in the block and set down.
"""
import json
import math
import os

import numpy as np

import layout as Y

T0 = 274.30
PICS = 300
RATE = 15.0
SHOTS = (('B1', 0, 40), ('B2', 40, 114), ('B3', 114, 210), ('B4', 210, 300))
Z_REST = 0.00035

SLIDE = {'1981': (0.28, 1.34), '2025': (15.22, 16.16)}
SLIDE_FROM = {'1981': (-0.36, 0.33, math.radians(11.0)), '2025': (0.36, 0.33, math.radians(-10.0))}
# piece: (pinch, first bridge parts, last bridge parts, set down, direction the tear runs: -1 right to left)
TEAR = {
    '1981': {'row9': (2.86, 3.24, 6.72, 7.26, -1), 'row8': (7.66, 7.80, 8.36, 8.74, +1), 'row7': (8.34, 8.46, 8.98, 9.36, -1),
             'row6': (8.96, 9.08, 9.58, 9.96, +1), 'part': (9.56, 9.68, 9.92, 10.24, -1)},
    '2025': {'row9': (16.32, 16.45, 16.92, 17.28, -1), 'row8': (16.90, 17.00, 17.45, 17.81, +1), 'part': (17.43, 17.53, 17.95, 18.32, -1)},
}
# The 2025 card is seen from nearly overhead, where a card standing on edge all but vanishes for a picture. Its turn is
# timed so the pictures catch it at about 140, 70 and 10 degrees: back tilting up, face coming over, face nearly flat.
FLIP = {'1981': (10.17, 10.45), '2025': (18.562, 18.800)}
LAMP_ON = (14.40, 15.27)
TEAL_START = (0.0, 0.40, 0.05, 0.0, 0.0, 0.58, 0.20, 0.72, 0.96, 0.50, 1.10, 0.92, 1.03, 1.0)   # one value a picture
FOOTER = (0.45, 0.95)


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ss(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def shot(p):
    for name, a, b in SHOTS:
        if a <= p < b:
            return name
    raise ValueError(p)


def when(p):
    """Clip time a picture is posed for."""
    return (p + 0.5) / RATE


# ---- the sheet as a whole ------------------------------------------------------------------------------------------------
def sheet_pose(year, t):
    """(centre x, centre y, yaw) of the sheet. It slides in on the glass, slowing all the way, and stops."""
    zx, zy = Y.ZONE[year]
    cx, cy, yaw = zx + Y.SHEET_C[0], zy + Y.SHEET_C[1], Y.YAW[year]
    a, b = SLIDE[year]
    k = (1 - clamp((t - a) / (b - a))) ** 3
    dx, dy, dyaw = SLIDE_FROM[year]
    return cx + dx * k, cy + dy * k, yaw + dyaw * k


def sheet_visible(year, t):
    return t >= SLIDE[year][0]


def to_world(pose, x, y):
    """Printed millimetres -> table metres under a sheet pose."""
    cx, cy, yaw = pose
    px, py = (x - Y.WM / 2) / 1000.0, (Y.HMM / 2 - y) / 1000.0
    c, s = math.cos(yaw), math.sin(yaw)
    return cx + c * px - s * py, cy + s * px + c * py


# ---- one piece -----------------------------------------------------------------------------------------------------------
def _torn(rect, d, f, pinch, x, y, slow):
    """A piece part-way through its tear, in printed millimetres plus height in metres.

    f: how far the tear has run (0..1). The front always stands on a bridge between two holes. Behind it the paper
    swings away from the sheet about the front and rises toward the pinched end."""
    xa, ya, xb, yb = rect
    W, h = xb - xa, yb - ya
    start = xb if d < 0 else xa
    if f >= 1.0:
        xf = xa if d < 0 else xb
    else:
        xf = start + d * f * W
        xf = Y.X0 + (math.floor((xf - Y.X0) / Y.PITCH_X) + 0.5) * Y.PITCH_X
        xf = min(max(xf, xa), xb)
        if (xf - start) * d <= 0:
            xf = start
    run = abs(xf - start)
    s = (xf - x) * d                                  # distance behind the front, > 0 where the paper is free
    free = s > 0
    sc = np.where(free, s, 0.0)
    alpha = math.radians(3.2 if slow else 4.0 if W > 60 else 9.0)
    sgn = -d
    dxl, dyl = x - xf, y - ya
    wq = np.clip(sc / 8.0, 0, 1)
    wq = wq * wq * (3 - 2 * wq)
    ox = np.where(free, xf + dxl * math.cos(alpha) - sgn * dyl * math.sin(alpha) * wq, x)
    oy = np.where(free, ya + sgn * dxl * math.sin(alpha) + dyl * math.cos(alpha), y)
    hmax = (0.026 if slow else 0.020) if W > 60 else 0.011
    top = hmax * ss(run / min(70.0, 0.6 * W))
    frac = sc / max(run, 1e-6)
    z = top * frac ** 1.5 * (1.0 + 0.35 * dyl / h)
    # the pinch: the outer corner of the starting end comes up before the first bridge goes
    near = np.clip(1 - np.abs(x - start) / 34.0, 0, 1)
    near = near * near * (3 - 2 * near)
    z = z + pinch * 0.0042 * near * (dyl / h) * (1 - ss(run / 40.0))
    return ox, oy, z


def piece(year, name, rect, x, y, t, order=0):
    """World positions (n, 3) of a piece's vertices at clip time t. x, y: printed millimetres. `order` is the piece's
    place in the tearing order; it only sets a hair's difference in resting height, so strips never fight."""
    pose = sheet_pose(year, t)
    out = np.empty((len(x), 3), np.float32)
    if name not in TEAR[year] or t < TEAR[year][name][0]:
        out[:, 0], out[:, 1] = to_world(pose, x, y)
        out[:, 2] = Z_REST
        return out
    ta, t0, t1, t2, d = TEAR[year][name]
    slow = (t1 - t0) > 1.5
    xa, ya, xb, yb = rect
    W = xb - xa
    start = xb if d < 0 else xa
    if t < t1:
        if t < t0:
            f, pinch = 0.0, ss((t - ta) / (t0 - ta))
        else:
            u = (t - t0) / (t1 - t0)
            f, pinch = (0.55 * u ** 1.7 + 0.45 * u) if slow else u ** 1.15, 1.0
        ox, oy, z = _torn(rect, d, f, pinch, x, y, slow)
        out[:, 0], out[:, 1] = to_world(pose, ox, oy)
        out[:, 2] = Z_REST + z
        return out
    # free: carried from where the tear left it to its place in the block
    ox, oy, z = _torn(rect, d, 1.0, 1.0, x, y, slow)
    x1, y1 = to_world(pose, ox, oy)
    zx, zy = Y.ZONE[year]
    lx, ly, lyaw = Y.landing(year)[name]
    a, b = (x - (xa + xb) / 2) / 1000.0, ((ya + yb) / 2 - y) / 1000.0
    c, s = math.cos(lyaw), math.sin(lyaw)
    x2, y2 = zx + lx + c * a - s * b, zy + ly + s * a + c * b
    u = clamp((t - t1) / (t2 - t1))
    e = u * u * (3 - 2 * u)
    held = np.clip(1 - np.abs(x - start) / max(60.0, 0.5 * W), 0, 1)       # 1 at the pinched end
    out[:, 0] = x1 + (x2 - x1) * e
    out[:, 1] = y1 + (y2 - y1) * e
    arc = (0.017 if W > 60 else 0.012) * math.sin(math.pi * e) ** 0.9
    v = clamp((t - t2) / 0.15)
    out[:, 2] = Z_REST + order * 0.00003 + z * (1 - e) + arc * (0.55 + 0.45 * held) + (0.0026 * held * (1 - v) ** 2 if u >= 1 else 0.0)
    return out


def card(year, t):
    """(x, y, z, yaw, psi) of the figure card: psi is pi lying face down, 0 face up. It turns over about its long axis."""
    zx, zy = Y.ZONE[year]
    a, b = FLIP[year]
    u = clamp((t - a) / (b - a))
    e = u * u * (3 - 2 * u)
    psi = math.pi * (1 - e)
    v = (t - b) / 0.14
    if 0 < v < 1:
        psi = -0.05 * (1 - v) ** 2                    # it lands a hair past flat and settles
    return zx + Y.CARD_C[year][0], zy + Y.CARD_C[year][1], Y.CARD_H / 2000.0 * abs(math.sin(psi)) + 0.0007, Y.CARD_YAW[year], psi


# ---- light ---------------------------------------------------------------------------------------------------------------
def _noise(n, k):
    return math.sin(n * 12.9898 + k * 78.233) * 43758.5453 % 1.0 * 2 - 1


def lamps(frame):
    """Gains for one frame (0..599): the amber lamp, the teal lamp, the room light on the right half in the wide shot.

    The amber lamp breathes a little. The teal lamp is off until the narration turns to 2025, then starts like a
    fluorescent tube: a flash, darkness, a stutter, then it holds."""
    t = frame / 30.0
    amber = 1.0 + 0.011 * _noise(frame, 1) + 0.008 * math.sin(2 * math.pi * 0.31 * t)
    k = int(math.floor((t - LAMP_ON[0]) * RATE + 1e-6))
    if k < 0:
        teal, lit = 0.0, 0.0
    elif k < len(TEAL_START):
        teal = TEAL_START[k]
        lit = clamp(k / (len(TEAL_START) - 1.0))
    else:
        teal, lit = 1.0 + 0.011 * _noise(frame, 2) + 0.008 * math.sin(2 * math.pi * 0.27 * t + 1.0), 1.0
    return {'amber': amber, 'teal': teal, 'room_right': 0.30 + 0.70 * max(lit, min(1.0, teal))}


def footer_alpha(frame):
    return ss((frame / 30.0 - FOOTER[0]) / (FOOTER[1] - FOOTER[0]))


# ---- for the sound -------------------------------------------------------------------------------------------------------
def events():
    """Sound-relevant events, timed to the frames that are rendered.

    t        film seconds of the first frame that shows the event (this is what the picture does; cut sound to it)
    frame    that frame's index in the clip (0..599 at 30 fps)
    t_model  film seconds of the event in the animation function, before it is sampled into pictures

    Paper moves on twos: the first picture posed at or after the model time shows the event, and that picture comes on
    screen half a picture (1/30 s) before its pose time, so t lies within 1/30 s of t_model. Light and the footer are
    mixed per frame and are exact."""
    ev = []

    def add(t, what, per_frame=False):
        if per_frame:
            f = int(math.ceil(t * 30.0 - 1e-6))
        else:
            f = 2 * min(PICS - 1, max(0, int(math.ceil(t * RATE - 0.5 - 1e-6))))
        ev.append({'t': round(T0 + f / 30.0, 3), 'frame': f, 't_model': round(T0 + t, 3), 'what': what})

    for name, a, b in SHOTS:
        label = {'B1': 'B1 wide, amber zone', 'B2': 'B2 macro on the perforation', 'B3': 'B3 high view, amber zone', 'B4': 'B4 wide, both zones'}[name]
        add(a / RATE, 'cut: ' + label, per_frame=True)
    add(FOOTER[0], 'footer line starts to fade in (0.5 s)', per_frame=True)
    for year in ('1981', '2025'):
        a, b = SLIDE[year]
        add(a, '%s sheet starts sliding in on the glass' % year)
        add(a + 0.62 * (b - a), '%s sheet nearly stopped (paper hiss dies away)' % year)
        add(b, '%s sheet at rest' % year)
        n = 0
        for name, x_a, y_a, x_b, y_b in Y.pieces(year):
            if name not in TEAR[year]:
                continue
            ta, t0, t1, t2, d = TEAR[year][name]
            coupons = int(round((x_b - x_a - (Y.MS if x_b < Y.WM else 2 * Y.MS)) / Y.CW))
            n += coupons
            what = '%s %s (%d coupon%s)' % (year, name, coupons, '' if coupons == 1 else 's')
            add(ta, what + ': corner pinched and lifted')
            add(t0, what + ': tear starts, running %s' % ('right to left' if d < 0 else 'left to right'))
            add(t1, what + ': last bridge parts, strip free')
            off = ' [off screen: the macro shot does not show the block]' if shot(int(t2 * RATE)) == 'B2' else ''
            add(t2, what + ': set down in the block (%d of 100 torn off and lying in the block)%s' % (n, off))
        a, b = FLIP[year]
        add(a, '%s card starts to turn over' % year)
        add(b, '%s card lands face up: "about %d%%"' % (year, Y.TORN[year]))
    for k, g in enumerate(TEAL_START):
        if g > 0.3 and (k == 0 or TEAL_START[k - 1] < g - 0.25):
            add(LAMP_ON[0] + k / RATE, 'teal lamp flickers up (level %.2f)' % g, per_frame=True)
    add(LAMP_ON[0] + (len(TEAL_START) - 1) / RATE, 'teal lamp steady', per_frame=True)
    ev.sort(key=lambda e: (e['frame'], e['t_model']))
    return ev


def teal_levels():
    """The teal lamp's level on each frame of its start (frame index, film seconds, level): for a tube buzz that follows it."""
    out = []
    f0 = int(round(LAMP_ON[0] * 30))
    for k, g in enumerate(TEAL_START):
        out.append({'t': round(T0 + (f0 + 2 * k) / 30.0, 3), 'frame': f0 + 2 * k, 'level': g})
    return out


if __name__ == '__main__':
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'events.json')
    json.dump({'clip': [T0, T0 + PICS / RATE], 'fps': 30, 'frames': 2 * PICS,
               'note': 'Film seconds on the locked narration (Rev 5.2). t is the first frame that shows the event (cut sound to it); frame is its index '
                       'in the clip; t_model is the event in the animation function. Paper moves on twos, so t is within 1/30 s of t_model; light is per frame.',
               'counts': {'1981': Y.TORN['1981'], '2025': Y.TORN['2025'], 'of': 100},
               'events': events(), 'teal_lamp_levels': teal_levels()}, open(path, 'w'), indent=1)
    for e in events():
        print('%8.3f  f%03d  (model %8.3f)  %s' % (e['t'], e['frame'], e['t_model'], e['what']))
