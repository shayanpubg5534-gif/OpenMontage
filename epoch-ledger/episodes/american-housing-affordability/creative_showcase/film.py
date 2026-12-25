"""Two walls: one continuous 20-second shot in a paper lightbox.

Narration (clip time, seconds): "Think of two walls every buyer has to get past [0.0-2.8]: the money to get in
[3.3-4.3], and the payment to stay in [4.8-6.0]. Compared with 2025 [6.7-8.6], the 1981 buyer [9.4-11.5] faced a
higher payment wall [11.5-13.5] and a lower entry wall [13.5-15.3]. By 2025 [15.9-18.0], that had reversed [18.0-19.2]."
"""
import math

import numpy as np
import skia

import world as w
from lightbox import Cam, Stage, clamp, col, eout, lerp, ramp, spring, ss

FPS, DUR, NF = 30, 20.0, 600

# ---- the verified figures ----------------------------------------------------------------------------------------
E81, E25 = 7.2, 9.5            # entry wall: years of saving for the down payment, 1981 and 2025
P81, P25 = 4.1, 2.8            # payment wall: tenths of household income (41% and 28%)
UE = 0.36                      # metres per year
UP = E25 * UE / P81            # metres per ten percent: each wall has its own scale; 9.5 years and 41% reach one height
TOP = E25 * UE

ENTRY = w.Wall(-0.85, 0.85, UE, [str(i) for i in range(1, 10)], 0.60, 1)
PAY = w.Wall(3.15, 4.85, UP, ['10%', '20%', '30%', '40%'], 0.40, 2)
ENTRY_LANDS = [0.60 + 0.12 * i for i in range(7)] + [1.46]
PAY_LANDS = [1.10, 1.30, 1.50, 1.70, 1.88]
ST_E = w.Staffs(ENTRY, -1)
ST_P = w.Staffs(PAY, +1)
T_STAFF = 6.05
# level lines: (staffs, height, colour, draw start, draw end, flag text)
T_TEAL_E, T_TEAL_P, T_AMB_E, T_AMB_P = 6.80, 7.50, 9.55, 10.15
FLAG_W_E, FLAG_W_P = 1.26, 1.44
PLAC_E = w.Placard(ENTRY.cx, 3.98, 2.56, 0.76, 'THE MONEY TO GET IN', 'YEARS OF SAVING FOR THE DOWN PAYMENT', 3.18, 0.0)
PLAC_P = w.Placard(PAY.cx, 3.98, 2.56, 0.76, 'THE PAYMENT TO STAY IN', 'SHARE OF INCOME FOR THE MONTHLY PAYMENT', 4.62, 1.7)
SIGN = w.YearSign(-3.30, 2.30, 9.22, w=1.16, h=0.58)
HOUSE = w.House(7.1)
YARD = w.Yard(HOUSE)
TL0, TL1 = 16.05, 18.75        # the time-lapse: forty-four years
T_ARRIVE = 18.72               # the walls meet their 2025 lines

BG_TREES = [w.Tree(-15.5, 8.2, 3, spread=1.05), w.Tree(-6.6, 6.6, 12, spread=0.95), w.Tree(22.0, 9.0, 4, spread=1.1), w.Tree(31.0, 7.0, 8)]
HOUSE_TREE = w.Tree(HOUSE.x0 + 10.3, 8.4, 5, spread=1.05, density=1.3)
SIDE_TREE = w.Tree(HOUSE.x0 - 1.9, 5.4, 17, spread=0.9, density=1.2)
NEAR_BRANCH = w.Tree(-5.55, 7.0, 21, spread=1.15, leaf=0.10, lean=-0.10, density=1.2)

# ---- camera --------------------------------------------------------------------------------------------------------
#        t      cx     cy    width  eye
KEYS = [(0.00, -3.55, 1.45, 6.2, 1.00),
        (0.60, -2.75, 1.50, 6.4, 1.00),
        (1.35, -0.55, 2.00, 9.4, 1.00),
        (2.70, 1.50, 2.30, 12.3, 1.00),
        (4.60, 1.56, 2.34, 12.1, 1.02),
        (6.40, 1.60, 2.38, 11.9, 1.05),
        (9.10, 1.54, 2.40, 11.7, 1.08),
        (10.9, 1.15, 2.42, 11.2, 1.10),
        (11.55, 1.70, 2.55, 10.4, 1.25),
        (12.70, 3.30, 3.27, 6.6, 1.85),
        (13.45, 3.22, 3.28, 6.5, 1.88),
        (14.55, -0.95, 2.72, 7.6, 1.50),
        (15.55, -1.00, 2.74, 7.5, 1.46),
        (17.30, 2.10, 3.22, 14.4, 1.20),
        (18.80, 2.18, 3.20, 14.1, 1.15),
        (20.00, 2.22, 3.18, 13.9, 1.12)]


def _cr(vals, ts, t):
    """Catmull-Rom through unevenly spaced keys, with finite-difference tangents."""
    n = len(ts)
    if t <= ts[0]:
        return vals[0]
    if t >= ts[-1]:
        return vals[-1]
    i = max(k for k in range(n - 1) if ts[k] <= t)
    h = ts[i + 1] - ts[i]
    u = (t - ts[i]) / h

    def tan(k):
        if k == 0 or k == n - 1:
            return 0.0
        d0 = (vals[k] - vals[k - 1]) / (ts[k] - ts[k - 1])
        d1 = (vals[k + 1] - vals[k]) / (ts[k + 1] - ts[k])
        if d0 * d1 <= 0:
            return 0.0
        return 2 * d0 * d1 / (d0 + d1)                       # harmonic mean: no overshoot

    m0, m1 = tan(i) * h, tan(i + 1) * h
    u2, u3 = u * u, u * u * u
    return (2 * u3 - 3 * u2 + 1) * vals[i] + (u3 - 2 * u2 + u) * m0 + (-2 * u3 + 3 * u2) * vals[i + 1] + (u3 - u2) * m1


def camera(t, W):
    ts = [k[0] for k in KEYS]
    cx = _cr([k[1] for k in KEYS], ts, t)
    cy = _cr([k[2] for k in KEYS], ts, t)
    width = math.exp(_cr([math.log(k[3]) for k in KEYS], ts, t))
    eye = _cr([k[4] for k in KEYS], ts, t)
    # a hand on the stand: slow drift that never repeats
    cx += 0.030 * math.sin(t * 0.53 + 1.0) + 0.012 * math.sin(t * 1.31)
    cy += 0.018 * math.sin(t * 0.71 + 2.0)
    sx = sy = 0.0
    for lands, amp in ((ENTRY_LANDS, 3.2), (PAY_LANDS, 6.5)):
        for i, L in enumerate(lands):
            tau = t - L
            if 0 <= tau < 0.5:
                k = amp * math.exp(-tau * 11) * (W / 1920.0)
                sy += k * math.sin(tau * 58 + i)
                sx += 0.45 * k * math.sin(tau * 47 + 2 * i)
    tau = t - T_ARRIVE
    if 0 <= tau < 0.5:
        sy += 3.0 * math.exp(-tau * 10) * math.sin(tau * 50) * (W / 1920.0)
    ap = 0.075 + 0.075 * (ramp(t, 11.5, 12.6) - ramp(t, 15.6, 17.0))        # open up for the two close looks
    ap = lerp(0.19, ap, ramp(t, 0.6, 2.4))                                    # and at the start, close on the walkers
    return Cam(cx=cx, cy=cy, D=12.0, width=width, focus=0.0, ap=ap, sx=sx, sy=sy, eye=eye).setup(W)


# ---- the state of the world at time t -----------------------------------------------------------------------------
SUN_C, SUN_R = (2.0, -8.0), 21.5
SUN_WARP = 0.72


def _orbit_param(angle):
    """The orbit parameter whose warped angle is the one asked for (bisection; the warp is monotone)."""
    lo, hi = angle - 1.0, angle + 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if mid + SUN_WARP * math.cos(mid) < angle:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


_P81, _P25 = _orbit_param(math.radians(33.0)), _orbit_param(math.radians(57.0))      # where the sun rests in each year


TWILIGHT = 0.085                # seconds: half the time a dusk or a dawn is spread over while the years run


def _sky_clock(t):
    """Where the sun and moon stand at time t, and how far the days have turned."""
    e = ss(clamp((t - TL0) / (TL1 - TL0)))
    th = 2 * math.pi * 3 * e                                 # three days and nights stand in for forty-four years
    p = lerp(_P81, _P25, e) - th
    phi = p + SUN_WARP * math.cos(p)                         # lingers over the day, hurries through the night
    sun = (SUN_C[0] + SUN_R * math.cos(phi), SUN_C[1] + SUN_R * math.sin(phi))
    moon = (SUN_C[0] - SUN_R * 0.8 * math.cos(phi), SUN_C[1] + 3.0 - SUN_R * 0.8 * math.sin(phi))
    return sun, moon, th


def _night(t):
    """How far into night the light is at time t.

    While the years run the sun crosses the horizon inside a single frame, and a sky that followed it exactly would
    strobe: full day to full night five times in under two seconds. So twilight is spread in time. The sky begins
    to turn a few frames before the sun reaches the horizon and finishes a few frames after."""
    tot = 0.0
    for k in range(-8, 9):
        wk = 1.0 - abs(k) / 9.0
        tot += wk * (1 - ramp(_sky_clock(t + k * TWILIGHT / 8)[0][1], -5.0, 1.5))
    return tot / 9.0


def state(t):
    u = clamp((t - TL0) / (TL1 - TL0))
    e = ss(u)
    S = {'t': t, 'u': u, 'era': e, 'year': 1981 + 44 * e}
    S['sun'], S['moon'], th = _sky_clock(t)
    S['night'] = _night(t) if 0 < u < 1 else 0.0
    S['sun_gain'] = ramp(S['sun'][1], -2.5, 0.8)
    S['theta'] = th
    S['moving'] = math.sin(math.pi * u) if 0 < u < 1 else 0.0
    S['wind'] = 1.0 + 2.2 * S['moving']
    S['tw'] = t + 9.0 * e                                    # the clock the leaves and grass run on
    S['windows'] = lerp(1.0, clamp(0.25 + S['night'] * 1.2), S['moving']) * lerp(1.0, 0.62, e)       # by day the lamps matter less
    S['flicker'] = S['moving']
    S['car_year'] = S['year']
    S['car'] = 1.0 if S['moving'] < 0.05 else clamp(0.55 + 0.45 * math.sin(S['year'] * 2.9))
    S['sale'] = 1.0
    S['grow'] = lerp(0.72, 1.0, e)
    S['season'] = 0.5 - 0.5 * math.cos(2 * math.pi * 3 * e) if 0 < u < 1 else 0.0
    S['He'] = lerp(E81, E25, ss(clamp((u - 0.22) / 0.72)))
    S['Hp'] = lerp(P81, P25, ss(clamp((u - 0.26) / 0.70)))
    S['lands'] = t < TL0
    # the lightbox is switched on: a tube that catches on the third try
    pw = 1.0
    if t < 0.40:
        pw = 0.42 if t < 0.07 else 0.10 if t < 0.12 else 0.80 if t < 0.19 else 0.50 if t < 0.24 else lerp(0.85, 1.0, ramp(t, 0.24, 0.40))
    S['power'] = pw
    S['cloud_x'] = 0.22 * t + 95.0 * e
    return S


# ---- sheets ----------------------------------------------------------------------------------------------------------
CLOUDS = [(-26, 10.5, 13, 1.5, 1), (-2, 13.5, 10, 1.2, 2), (17, 9.2, 15, 1.7, 3), (36, 12.6, 11, 1.3, 4), (-48, 12.0, 14, 1.6, 5), (58, 10.4, 12, 1.4, 6)]
TOWN = [(-70 + 6.1 * i + (i * 37 % 5) * 0.45, 3.5 + (i * 13 % 4) * 0.35, 2.1 + (i % 3) * 0.25, 1.25 + (i % 2) * 0.25) for i in range(24)]
STARS = np.random.default_rng(5).uniform(0, 1, (260, 3))


def draw_sky_lamps(c, st, S, cam):
    n = S['night']
    if n < 0.15:
        return
    a = S['theta'] * 0.35
    ca, sa = math.cos(a), math.sin(a)
    px, py = 2.0, 30.0
    for (u, v, b) in STARS:
        x0, y0 = (u - 0.5) * 150, v * 60 - 6
        x = px + (x0 - px) * ca - (y0 - py) * sa
        y = py + (x0 - px) * sa + (y0 - py) * ca
        c.drawCircle(x, y, 0.035 + 0.07 * b * b, w.lamp((0.9, 0.95, 1.0), (n - 0.15) * (0.6 + 1.2 * b)))


def draw_clouds(c, st, S):
    era = S['era']
    pp = st.paper(lerp(0.74, 0.80, era), lerp(0.60, 0.84, era), lerp(0.60, 0.90, era), tile=6.0)
    for (x, y, cw, ch, sd) in CLOUDS:
        xx = (x + S['cloud_x'] * (0.8 + 0.1 * sd) + 70) % 140 - 70
        c.drawPath(w.cloud(xx, y, cw, ch, sd), pp)


def draw_hills(c, st, S):
    c.drawPath(w.hills(-120, 120, 3.4, 2.4, 5, step=0.8, floor=-12), st.paper(0.80, 0.68, 0.70, tile=5.0))
    c.drawPath(w.hills(-120, 120, 1.6, 1.6, 9, step=0.8, floor=-12), st.paper(0.78, 0.64, 0.66, tile=5.0))
    # a water tower on the ridge
    x = -17.0
    pp = st.paper(0.60, 0.46, 0.50)
    c.drawOval(w.rect(x - 1.3, 6.6, x + 1.3, 8.4), pp)
    c.drawRect(w.rect(x - 1.3, 7.2, x + 1.3, 7.6), pp)
    for dx in (-1.0, -0.35, 0.35, 1.0):
        c.drawLine(x + dx, 7.0, x + dx * 1.25, 2.0, w.paperline(st, (0.60, 0.46, 0.50), 0.09))


def draw_town(c, st, S):
    pp = st.paper(0.56, 0.40, 0.44, tile=3.0)
    for i, (x, bw, bh, roof) in enumerate(TOWN):
        c.drawPath(w.small_house(x, bw, bh, roof, i + 3, chimney=(i % 3 != 1)), pp)
    c.drawRect(w.rect(-90, -8, 90, 0.35), pp)
    for i, x in enumerate(range(-62, 70, 15)):                           # round street trees between the houses
        c.drawRect(w.rect(x - 0.07, 0, x + 0.07, 1.5), pp)
        c.drawCircle(x, 2.05 + 0.2 * (i % 2), 0.78 + 0.14 * (i % 3), pp)


def draw_town_lamps(c, st, S):
    on = S['windows']
    for i, (x, bw, bh, roof) in enumerate(TOWN):
        for k in range(2):
            if (i + k) % 3 == 0:
                continue
            g = on * (0.5 + 0.5 * ((i * 7 + k * 3) % 5) / 4) * (0.6 + 0.4 * math.sin(S['year'] * 3.1 + i * 1.7 + k) if S['flicker'] > 0.05 else 1.0)
            xx = x + bw * (0.22 + 0.45 * k)
            c.drawRect(w.rect(xx, 1.05, xx + 0.42, 1.60), w.lamp((1.0, 0.62, 0.24), 0.50 * clamp(g)))


def leaf_paper(st, S, base=(0.26, 0.40, 0.09), autumn=(0.80, 0.30, 0.05)):
    k = S['season']
    return st.paper(*[lerp(a, b, k) for a, b in zip(base, autumn)], tile=0.7)


def draw_trees(c, st, S):
    pl, wires = w.poles([-21, -8.5, 4.0, 16.5, 29], 7.6, S['tw'])
    ink = st.paper(0.085, 0.052, 0.062)
    c.drawPath(pl, ink)
    c.drawPath(wires, w.paperline(st, (0.10, 0.06, 0.07), 0.028))
    for T in BG_TREES:
        a, b = T.paths(S['tw'], S['wind'])
        c.drawPath(a, ink)
        c.drawPath(b, leaf_paper(st, S, (0.22, 0.34, 0.10)))
    c.drawRect(w.rect(-90, -6, 90, 0.16), st.paper(0.13, 0.08, 0.085))


def draw_house(c, st, S):
    ink = st.paper(0.050, 0.030, 0.034)
    for T, k in ((HOUSE_TREE, S['grow']), (SIDE_TREE, lerp(0.6, 1.0, S['era']))):
        a, b = T.paths(S['tw'], S['wind'])
        c.save(); c.translate(T.x, 0); c.scale(k, k); c.translate(-T.x, 0)
        c.drawPath(a, ink)
        c.drawPath(b, leaf_paper(st, S))
        c.restore()
    HOUSE.paper(c, st, S)
    c.drawRect(w.rect(-90, -5, 90, 0.05), st.paper(0.060, 0.036, 0.040))


def flags(S):
    """(staffs, height, colour, flag width, year, value, unit, line progress, flag progress, pluck time)."""
    t = S['t']
    out = []
    for stf, y, colr, fw, yr, val, unit, t0 in (
            (ST_E, E25 * UE, w.TEAL, FLAG_W_E, '2025', '9.5', 'YEARS', T_TEAL_E),
            (ST_P, P25 * UP, w.TEAL, FLAG_W_P, '2025', '28%', 'OF INCOME', T_TEAL_P),
            (ST_E, E81 * UE, w.AMBER, FLAG_W_E, '1981', '7.2', 'YEARS', T_AMB_E),
            (ST_P, P81 * UP, w.AMBER, FLAG_W_P, '1981', '41%', 'OF INCOME', T_AMB_P)):
        pluck = t0 + 0.62
        if colr is w.TEAL and t >= T_ARRIVE:
            pluck = T_ARRIVE
        out.append((stf, y, colr, fw, yr, val, unit, clamp((t - t0) / 0.62), clamp((t - t0 - 0.45) / 0.45), pluck))
    return out


def emphasis(S, colr, stf):
    """How brightly a flag burns: each is lifted while the narrator speaks of it."""
    t = S['t']
    g = 1.0
    if stf is ST_P:
        g += 0.9 * (ramp(t, 12.2, 12.5) - ramp(t, 13.3, 13.9)) * (1.0 if colr is w.AMBER else 0.25)
    else:
        g += 0.9 * (ramp(t, 14.0, 14.3) - ramp(t, 15.2, 15.8)) * (1.0 if colr is w.AMBER else 0.25)
    if colr is w.TEAL:
        g += 1.1 * math.exp(-max(t - T_ARRIVE, 0) * 2.2) * (t >= T_ARRIVE)
    return g


def draw_action(c, st, S, puppets=None):
    ink = st.paper(*w.INK)
    c.drawRect(w.rect(-90, -6, 90, 0.0), ink)
    c.drawPath(w.grass(-13, 9, 0, 2, S['tw'], h=0.17, n_per_m=24, wind=S['wind']), ink)
    show = clamp((S['t'] - T_STAFF) / 0.7)
    ST_E.paper(c, st, S, show)
    ST_P.paper(c, st, S, show)
    lands = S['lands']
    ENTRY.paper(c, st, S, S['He'], ENTRY_LANDS if lands else None)
    PAY.paper(c, st, S, S['Hp'], PAY_LANDS if lands else None)
    if lands:
        ENTRY.dust(c, st, S, ENTRY_LANDS)
        PAY.dust(c, st, S, PAY_LANDS)
    for (stf, y, colr, fw, yr, val, unit, lp, fp, pluck) in flags(S):
        stf.flag_paper(c, st, y, fw, fp)
    if puppets is not None:
        puppets.paper(c, st, S)


def draw_action_lamps(c, st, S, puppets=None):
    lands = S['lands']
    colr = w.era_light(S['era'])
    g = 1.15 * lerp(1.0, 1.4, S['era'])
    ENTRY.lamps(c, st, S, S['He'], colr, ENTRY_LANDS if lands else None, g)
    PAY.lamps(c, st, S, S['Hp'], colr, PAY_LANDS if lands else None, g)
    for (stf, y, fc, fw, yr, val, unit, lp, fp, pluck) in flags(S):
        g = emphasis(S, fc, stf)
        stf.line_lamp(c, st, S, y, fc, lp, pluck, 1.2 * g)
        stf.flag_lamp(c, st, y, fw, yr, val, unit, fc, fp, g)
    if puppets is not None:
        puppets.lamps(c, st, S)


def draw_cards(c, st, S):
    PLAC_E.paper(c, st, S)
    PLAC_P.paper(c, st, S)
    SIGN.paper(c, st, S)


def draw_card_lamps(c, st, S):
    PLAC_E.lamps(c, st, S)
    PLAC_P.lamps(c, st, S)
    SIGN.lamps(c, st, S, w.era_light(S['era']))


def draw_near(c, st, S):
    ink = st.paper(0.012, 0.008, 0.010)
    p = skia.Path()
    p.addPath(w.hills(-40, 40, 0.16, 0.20, 14, step=0.5, floor=-6))
    c.drawPath(p, ink)
    c.drawPath(w.grass(-18, 18, 0.12, 41, S['tw'], h=0.42, n_per_m=9, wind=S['wind']), ink)
    a, b = NEAR_BRANCH.paths(S['tw'], S['wind'])
    c.drawPath(a, ink)
    c.drawPath(b, st.paper(0.030, 0.045, 0.014))


FOOT_1 = 'Each wall drawn to its own scale'
FOOT_2 = 'Model: 20% down, 30-year loan, median household income  ·  Census, FHFA'
FOOT_3 = 'Figures are for 1981 and 2025 only. The years between are animated, not plotted.'


def footer(L, st, a, note=0.0):
    """The disclosure line, in the lens rather than in the paper: it stays put while the camera moves.

    note: how visible the second line is. It comes up as the years start to run, so that a paused frame of the
    time-lapse cannot be read as a measurement for a year in between."""
    if a <= 0.01:
        return
    W, H = st.W, st.H
    k = W / 1920.0
    band = int(150 * k)
    g = np.linspace(1.0, 0.0, band, dtype=np.float32)
    L[H - band:] *= (1 - a * 0.84 * (1 - g * g))[:, None, None]

    def draw(c):
        cream = w.lamp((1.0, 0.92, 0.80), 0.80 * a)
        dim = w.lamp((1.0, 0.92, 0.80), 0.62 * a)
        box = w.stroke((1.0, 0.92, 0.80), 1.6 * k, 0.55 * a)
        x, y = 64 * k, H - 38 * k
        fs = st.sized('Inter-SemiBold.otf', 17.5 * k)
        for tag in ('ILLUSTRATION', 'MODEL'):
            tw_ = fs.measureText(tag)
            c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x, y - 21 * k, x + tw_ + 22 * k, y + 9 * k), 4 * k, 4 * k), box)
            c.drawString(tag, x + 11 * k, y, fs, cream)
            x += tw_ + 34 * k
        fb = st.sized('Inter-SemiBold.otf', 22.5 * k)
        x1 = x + 6 * k
        c.drawString(FOOT_1, x1, y + 1 * k, fb, cream)
        x += fb.measureText(FOOT_1) + 34 * k
        fm = st.sized('Inter-Medium.otf', 22.5 * k)
        c.drawString(FOOT_2, x, y + 1 * k, fm, dim)
        if note > 0.01:
            c.drawString(FOOT_3, x1, y - 36 * k, fm, w.lamp((1.0, 0.92, 0.80), 0.78 * a * note))

    st.emit(L, None, 0, draw, 1.0, screen_space=True)


def foot_alpha(t):
    return ramp(t, 0.9, 1.6)


def foot_note(t):
    return ramp(t, TL0 - 0.35, TL0 + 0.05)


def foot_shade(st, t):
    """A gain for each row of the frame, for the lamps on the walls.

    A lit numeral low in the frame would glow straight through the disclosure lettering, so the wall lamps are held
    down where that lettering sits. The shade follows the lettering: it reaches higher once the second line is up."""
    k = st.W / 1920.0
    top = st.H - lerp(64.0, 98.0, foot_note(t)) * k                     # the top of the lettering
    s = np.clip((np.arange(st.H, dtype=np.float32) - (top - 30 * k)) / (30 * k), 0.0, 1.0)
    return (1.0 - foot_alpha(t) * 0.93 * s * s * (3 - 2 * s)).astype(np.float32)


def light(st, t, puppets=None, final=True, shutter=0.0, spread=0.289):
    """The light reaching the lens at time t (linear, before the lens does anything to it).

    shutter: how long the shutter stays open around t, in seconds. The camera's own travel in that time is drawn as
    a streak on each sheet; things that move by themselves need the sub-frames gathered in render().
    spread: gaussian sigma per unit of streak length. 0.289 matches one even streak; sub-frames that must join into
    one streak without ripples need about 0.6."""
    W, H = st.W, st.H
    S = state(t)
    cam = camera(t, W)
    if shutter > 0:
        cam.shutter = (camera(t - shutter / 2, W), camera(t + shutter / 2, W), spread)
    S['cam'] = cam
    era, night = S['era'], S['night']
    if shutter > 0 and S['moving'] > 0:                     # the sun and moon leave streaks while the years run
        Sa, Sb = state(t - shutter / 2), state(t + shutter / 2)
        L = w.sky(st, cam, era=era, night=night, sun=Sa['sun'], sun_gain=S['sun_gain'], moon=Sa['moon'], sun_to=Sb['sun'], moon_to=Sb['moon'])
    else:
        L = w.sky(st, cam, era=era, night=night, sun=S['sun'], sun_gain=S['sun_gain'], moon=S['moon'])
    haze = np.array([lerp(1.9, 0.55, era), lerp(0.95, 1.15, era), lerp(0.42, 1.35, era)], np.float32) * (1 - night)
    haze += np.array([0.035, 0.055, 0.12], np.float32) * night          # moonlight on the paper, weaker than the night sky
    st.emit(L, cam, w.Z_SKY, lambda c: draw_sky_lamps(c, st, S, cam))
    st.transmit(L, cam, w.Z_CLOUD, lambda c: draw_clouds(c, st, S), front=haze, fill=0.10)
    st.transmit(L, cam, w.Z_HILLS, lambda c: draw_hills(c, st, S), front=haze, fill=0.20)
    st.transmit(L, cam, w.Z_TOWN, lambda c: draw_town(c, st, S), front=haze, fill=0.13)
    st.emit(L, cam, w.Z_TOWN, lambda c: draw_town_lamps(c, st, S), 1.2)
    st.transmit(L, cam, w.Z_TREES, lambda c: draw_trees(c, st, S), front=haze, fill=0.055)
    st.transmit(L, cam, w.Z_HOUSE, lambda c: draw_house(c, st, S), front=haze, fill=0.020)
    if final:                                               # sunlight in the air, before any lamp is lit
        sx, sy = cam.to_screen(S['sun'][0], S['sun'][1], w.Z_SKY, W, H)
        st.shafts(L, sx, sy, 0.50 * S['sun_gain'] * (1 - night))
    st.emit(L, cam, w.Z_HOUSE, lambda c: HOUSE.lamps(c, st, S), 2.3)
    st.transmit(L, cam, w.Z_YARD, lambda c: YARD.paper(c, st, S), front=haze, fill=0.012)
    st.emit(L, cam, w.Z_YARD, lambda c: YARD.lamps(c, st, S), 1.6)
    front = np.array([lerp(0.55, 0.30, era), lerp(0.30, 0.34, era), lerp(0.16, 0.36, era)], np.float32) * (1 - 0.85 * night)
    st.transmit(L, cam, w.Z_ACT, lambda c: draw_action(c, st, S, puppets), front=front, fill=0.030)
    st.emit(L, cam, w.Z_ACT, lambda c: draw_action_lamps(c, st, S, puppets), 1.55, rows=foot_shade(st, t))
    st.transmit(L, cam, -0.45, lambda c: draw_cards(c, st, S), front=front, fill=0.030)
    st.emit(L, cam, -0.45, lambda c: draw_card_lamps(c, st, S), 1.5)
    st.transmit(L, cam, w.Z_NEAR, lambda c: draw_near(c, st, S))
    L *= np.float32(S['power'])
    return L


def shutter_samples(t):
    """How many moments one frame gathers: more where things move fast."""
    if 0.25 <= t <= 2.10:
        return 8          # blocks falling, the camera pulling back
    if TL0 - 0.1 <= t <= TL1 + 0.15:
        return 6          # the years going by
    return 1              # elsewhere only the camera moves, and its streak is drawn sheet by sheet in one pass


def render(st, t, puppets=None, final=True, blur=False):
    """One frame, as 8-bit RGB. blur: gather light over a half-open shutter (1/60 s)."""
    n = shutter_samples(t) if blur else 1
    open_for = 0.5 / FPS if blur else 0.0
    if n == 1:
        L = light(st, t, puppets, final, open_for)
    else:
        L = None
        for k in range(n):
            Lk = light(st, t + ((k + 0.5) / n - 0.5) * open_for, puppets, final, open_for / n, 0.6)
            L = Lk if L is None else L + Lk
        L /= np.float32(n)
    st.bloom(L, 0.55)
    footer(L, st, foot_alpha(t), foot_note(t))
    return st.develop(L, int(round(t * FPS)), exposure=1.0)
