"""Chapter 0, the cold open (0 to 60.4 s), the title and the first rules of the clock (to 84.87 s).

Where the approved opening's staging stays, the animatic shows the approved production code itself, rendered at the
animatic's size (marker "APPROVED OPENING"). Where the user's notes change the staging, a board shows the change:
  - 8.83 to 17.0  the median, slower and visible: households sorted by income, counted from both ends to the middle;
                  then new homes in order of price, the middle one picked (point 1);
  - 38.6 to 41.9  the crane over the 1981 wall no longer passes the wall's tabs through the caption band (point 2);
  - 54.6 to 60.4  the couple come home one after the other, each lighting a window, and the door frames are tagged
                  "DOOR IN 1987" and "DOOR IN 2025" (point 3).
The three table shots (0 to 8.83, 35.2 to 38.6, 60.4 to 63.5) need the two authentic photographs, which live in the
renders backup; when they are restored the approved shots are used, otherwise a board stands in.
"""
import os

import numpy as np
import skia

import kit as K
import scenes as Z
from base import W, S, E

PHOTOS_OK = all(os.path.exists(os.path.join('/home/user/OpenMontage/projects/american-housing-affordability/phase7b/work/use', f))
                for f in ('p_springville_2022.jpg', 'p_heritage_1982.jpg'))

APPROVED = 'APPROVED OPENING, low-res'


def film(ctx, t):
    return ctx.film().frame(int(round(t * 30)))


# ---- 0 to 8.83: the 9.5 card, the photograph, the price tag cut, the stamp ------------------------------------------
def lamp_board(b, t, ctx):
    c = b.begin((960, 500, 1.0 + 0.10 * K.ss(t / 8.8)))
    on = K.ramp(t, 0.15, 0.25) * (0.6 + 0.4 * K.ramp(t, 0.35, 0.6)) if t < 0.6 else 1.0
    K.table(c, '2025', on=on)
    Z.photo_record(c, 900, 470, 980, 560, 'New homes, Springville, Utah, 2022\n(restored from the renders backup at assembly)',
                   'Carol M. Highsmith · Library of Congress', rot=-1.0, mood=(90, 110, 120))
    # the 9.5 card drawn off at 2.3
    u = K.ein(K.ramp(t, 2.2, 3.0))
    if u < 1:
        K.card(c, 900 - 1400 * u, 470, 700, 380, (24, 22, 20), -2, 12)
        K.text(c, '9.5', 0, 60, 230, (250, 244, 226), 1.0, K.F_SERIF, 'center')
        K.text(c, 'YEARS', 0, 140, 40, Z.TEAL, 1.0, K.F_INTER_SB, 'center', 6)
        c.restore()
    # the price tag, ruled in fifths; the scissors cut one fifth on "down payment"
    td = W('c0_01.3', 'down')
    tu = K.eout(K.ramp(t, 3.2, 4.2))
    if tu > 0:
        tx, ty = 1240 + 600 * (1 - tu), 470
        K.card(c, tx, ty, 360, 170, K.PAPER, 4, 10)
        K.text(c, 'PRICE', -150, -40, 30, K.INK, 1.0, K.F_INTER_SB)
        for i in range(1, 5):
            c.drawLine(-180 + 72 * i, 10, -180 + 72 * i, 84, K.paint((120, 100, 80), 0.6, stroke=1.5))
        c.restore()
        cu = K.ss(K.ramp(t, td - 0.3, td + 0.5))
        if cu > 0:
            off = 60 * K.eout(K.ramp(t, td + 0.4, td + 1.2))
            K.card(c, tx - 144 + off * 0.3, ty + 47 + off, 72, 74, K.mixc(K.PAPER, K.GOLD, 0.35), 4 - 10 * K.ramp(t, td + 0.4, td + 1.2), 12)
            c.restore()
            if t > td + 0.8:
                K.text(c, 'DOWN PAYMENT', tx - 120 + off * 0.3, ty + 140 + off, 22, Z.CREAM, K.ramp(t, td + 0.8, td + 1.2), K.F_INTER_SB, 'center', 1.5)
            if cu < 1:
                K.hand(c, tx - 140, ty + 160 - 40 * cu, rot=-10, pinch=cu)
    # the stamp comes in from beyond the frame on "model" and marks the tag
    tm = W('c0_02.1', 'model')
    su = K.ramp(t, tm - 0.6, tm)
    if su > 0:
        x = K.lerp(1900, 1250, K.eout(su))
        lift = 80 * (1 - K.ss(K.ramp(t, tm - 0.1, tm + 0.15))) + 60 * K.ss(K.ramp(t, tm + 0.35, tm + 0.8))
        if t > tm + 0.1:
            Z.K.stamp_mark(c, 1250, 470, 'MODEL', -7, K.ramp(t, tm + 0.1, tm + 0.2), px=38)
        K.stamp_tool(c, x + 900 * K.ein(K.ramp(t, tm + 0.8, tm + 1.3)), 470 - 0, lift=lift)
    K.vignette(c, 0.65)


# ---- 8.83 to 13.2: what "median" means ---------------------------------------------------------------------------------
def median_households(b, t, ctx):
    t0 = 8.83
    c = b.begin((960, 560, 1.06 - 0.06 * K.ss((t - t0) / 4.4)))
    K.table(c, '2025', on=1.0)
    t_sort, t_count, t_pick = t0 + 0.15, W('c0_02.1', 'median') - 1.6, W('c0_02.1', 'median')
    mid = Z.household_row(c, t, t_sort, t_count, t_pick, n=9, y=470, era='2025', t_tear=W('c0_02.1', 'year'))
    a = K.ramp(t, t_pick, t_pick + 0.4)
    if a > 0:
        K.label_card(c, mid[0], 270, ['THE HOUSEHOLD IN THE MIDDLE', 'half earn less, half earn more'], 30, a=a, rot=-1)
        K.thread(c, mid[0], 310, mid[0], mid[1] - 120, 0.5 * a)
    if t < t_pick:
        K.text(c, 'EVERY HOUSEHOLD, IN ORDER OF INCOME', 960, 250, 30, Z.CREAM, K.ramp(t, t0 + 0.3, t0 + 0.8), K.F_INTER_SB, 'center', 2)
    K.vignette(c, 0.6)


# ---- 13.2 to 17.0: the median new home, and 20% down ---------------------------------------------------------------------
def median_homes(b, t, ctx):
    t0 = 13.2
    c = b.begin((960, 520, 1.0 + 0.05 * K.ss((t - t0) / 3.8)))
    era = K.mixc(Z.CREAM, Z.TEAL, K.ramp(t, W('c0_02.1', '2025') - 0.3, W('c0_02.1', '2025') + 0.4))
    K.table(c, era, on=1.0)
    tp = W('c0_02.1', 'median', 1)
    Z.homes_row(c, t, tp, n=7, y=420, era=era, t_in=t0)
    if t < tp:
        K.text(c, 'NEW HOMES SOLD, IN ORDER OF PRICE (TALLER = PRICIER)', 960, 240, 30, Z.CREAM, K.ramp(t, t0 + 0.2, t0 + 0.6), K.F_INTER_SB, 'center', 2)
    a = K.ramp(t, tp, tp + 0.4)
    if a > 0:
        K.label_card(c, 1280, 260, ['THE MEDIAN NEW HOME', 'the one in the middle'], 30, a=a, rot=1)
    # 20% down: the slice of its tag (the same grammar as the opening's price tag)
    td = W('c0_02.1', 'down')
    du = K.eout(K.ramp(t, td, td + 0.6))
    if du > 0:
        K.card(c, 960 + 160 * du, 380 - 40 * du, 60, 40, K.mixc(K.PAPER, K.GOLD, 0.4), -6, 10)
        K.text(c, '20%', 0, 9, 20, K.INK, 1, K.F_INTER_B, 'center')
        c.restore()
    K.vignette(c, 0.6)


# ---- 38.6 to 41.9: the rise over the wall, re-timed so its tabs stay above the caption ------------------------------------
def over_wall(b, t, ctx):
    """Cut straight to the high setup the crane reached in the approved shot, with a slow settle instead of the
    climb; the wall's tabs never enter the caption band."""
    img = film(ctx, 41.9)
    u = K.ss((t - 38.6) / 3.3)
    z = 1.07 - 0.07 * u
    H, Wd = img.shape[:2]
    from PIL import Image
    im = Image.fromarray(img)
    cw, ch = Wd / z, H / z
    x0, y0 = (Wd - cw) / 2, (H - ch) * (0.2 + 0.3 * u)
    im = im.resize((Wd, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    return np.asarray(im)


# ---- 54.6 to 60.4: the couple at their own door ---------------------------------------------------------------------------
def couple(b, t, ctx):
    t0 = 54.6
    c = b.begin((960, 560 - 20 * K.ss((t - t0) / 5.8), 1.0 + 0.05 * K.ss((t - t0) / 5.8)))
    t_one = W('c0_07.1', 'one')
    t_door = W('c0_07.1', 'door')
    t_40 = W('c0_07.1', '40')
    sweep = K.ss(K.ramp(t, t_door, t_40))
    era = K.mixc(K.mixc(Z.TEAL, (40, 60, 70), 0.3), K.mixc(K.ERA['1987'], Z.TEAL, sweep), K.ramp(t, t_door - 0.3, t_door + 0.3))
    K.sky(c, era, 0.35)
    K.hills(c, era, 380, 0.3)
    K.ground(c, era, 430, 0.25)
    K.tree(c, 280, 430, 1.4, seed=3)
    K.tree(c, 1700, 430, 1.5, seed=8)
    w1 = K.ramp(t, t_one + 0.6, t_one + 0.9)
    w2 = K.ramp(t, t_one + 1.9, t_one + 2.2)
    K.house(c, 960, 760, 900, 400, era, lit=(w1, w2), door=(56, 96, 150), night=0.15)
    # door frames standing almost exactly where the door stands: 1987 ghosted, 2025 solid
    fa = K.ramp(t, t_door - 0.2, t_door + 0.4)
    if fa > 0:
        for dx, e, lab, aa in ((-16, '1987', 'DOOR IN 1987', 0.6), (10, '2025', 'DOOR IN 2025', 1.0)):
            fc = K.ERA[e]
            p = K.paint(fc, aa * fa, stroke=7)
            if e == '1987':
                p.setPathEffect(skia.DashPathEffect.Make([18, 10], 0))
            c.drawRect(skia.Rect.MakeXYWH(960 - 78 + dx, 760 - 240, 156, 240), p)
        # both tabs hang over the door itself, one above the other, so neither can be read as a person's year
        K.label_card(c, 960, 396, ['DOOR IN 1987'], 24, rgb=(30, 30, 36), ink=K.ERA['1987'], a=fa, rot=-1.5)
        K.thread(c, 920, 412, 960 - 78 - 16 + 20, 520, 0.6 * fa)
        f25 = fa * K.ramp(t, t_door + 0.4, t_door + 0.8)
        K.label_card(c, 960, 466, ['DOOR IN 2025'], 24, rgb=(30, 30, 36), ink=Z.TEAL, a=f25, rot=1.5)
        K.thread(c, 1000, 482, 960 + 78 + 10 - 20, 520, 0.6 * f25)
    # mailbox with the household's post: two pay envelopes
    c.drawRect(skia.Rect.MakeXYWH(1460, 640, 14, 160), K.paint((60, 50, 40)))
    c.drawRoundRect(skia.Rect.MakeXYWH(1410, 600, 110, 56), 20, 20, K.paint((70, 80, 96)))
    K.label_card(c, 1465, 690, ['TWO EARNERS'], 20, rgb=(244, 236, 212), ink=(30, 30, 36), a=K.ramp(t, t_one - 0.2, t_one + 0.2), rot=-2)
    for i in range(2):
        if (w1, w2)[i] > 0.5:
            K.card(c, 1440 + i * 30, 594 - i * 6, 54, 34, (244, 236, 212), -8 + i * 12, 3)
            c.restore()
    # she arrives first, he after her; each holds a pay envelope; they turn to each other, then to the door, then to us
    xa = K.lerp(-160, 805, K.eout(K.ramp(t, t0 + 0.1, t_one + 0.6), 2))
    xb = K.lerp(2080, 1115, K.eout(K.ramp(t, t_one + 0.8, t_one + 1.9), 2))
    walk_a = 1.0 - K.ramp(t, t_one + 0.4, t_one + 0.6)
    walk_b = 1.0 - K.ramp(t, t_one + 1.7, t_one + 1.9)
    import math
    look_each = K.ramp(t, t_one + 2.0, t_one + 2.4) * (1 - K.ramp(t, t_door, t_door + 0.3))
    look_door = K.ramp(t, t_door, t_door + 0.3) * (1 - K.ramp(t, t_40 - 0.2, t_40 + 0.2))
    look_us = K.ramp(t, t_40 - 0.2, t_40 + 0.2)
    fa_ = 0.8 * look_each - 0.2 * look_door
    fb_ = -0.8 * look_each - 0.2 * look_door
    mood_a = 'smile' if look_each > 0.5 else ('thinking' if look_door > 0.5 else 'calm')
    mood_b = 'smile' if look_each > 0.5 else ('thinking' if look_door > 0.5 else 'calm')
    breath = math.sin(t * 2.2)
    K.person(c, xa, 900, 400, 'woman', facing=fa_ if walk_a < 0.5 else 0.8, look=fa_ - 0.4 * look_door, step=walk_a * math.sin(t * 9),
             arm_r=10 + 25 * look_each, hold='envelope', mood=mood_a, breath=breath, nod=look_door * -1)
    K.person(c, xb, 900, 420, 'man', facing=fb_ if walk_b < 0.5 else -0.8, look=fb_ - 0.4 * look_door, step=walk_b * math.sin(t * 9 + 1),
             arm_r=10, hold='envelope', mood=mood_b, breath=math.sin(t * 2.0 + 1), nod=look_door * -1)
    K.vignette(c, 0.6)


# ---- 60.4 to 63.5: title and the first chapter question (board when the photograph is not restored) -----------------------
def title_board(b, t, ctx):
    t0 = 60.4
    if t < 61.9:
        c = b.begin((960, 540, 1.0 + 0.03 * K.ss((t - t0) / 1.5)))
        K.table(c, 'neutral', on=0.6)
        a = K.ramp(t, t0, t0 + 0.4)
        K.card(c, 960, 500, 1300, 360, (26, 24, 22), -1, 10, a=a)
        K.text(c, 'THE EPOCH LEDGER', 0, -110, 30, K.GOLD, a, K.F_INTER_SB, 'center', 8)
        K.text(c, 'Why Buying a House in', 0, -10, 72, (246, 238, 222), a, K.F_SERIF, 'center')
        K.text(c, 'America Got So Hard', 0, 80, 72, (246, 238, 222), a, K.F_SERIF, 'center')
        c.restore()
        K.vignette(c, 0.6)
    else:
        Z.chapter_card(b, t, 61.9, 63.5, 1, 'How do you measure \u201charder\u201d?')


def heritage_board(b, t, ctx):
    c = b.begin((960, 470, 1.02 + 0.04 * K.ss((t - 35.2) / 3.4)))
    K.table(c, (255, 226, 190), on=1.0)
    Z.photo_record(c, 900, 440, 900, 600, 'Heritage Savings and Loan, Winchester, Virginia, 1982\n(restored from the renders backup at assembly)',
                   'John Margolies · Library of Congress', rot=1.2, mood=(130, 110, 90))
    Z.ratebar(c, 1520, 640, '14.1', '1981', scale=0.8, caption='1981 AVERAGE RATE')
    K.vignette(c, 0.6)


def lamp(b, t, ctx):
    return film(ctx, t) if PHOTOS_OK else lamp_board(b, t, ctx)


def heritage(b, t, ctx):
    return film(ctx, t) if PHOTOS_OK else heritage_board(b, t, ctx)


def title(b, t, ctx):
    return film(ctx, t) if PHOTOS_OK else title_board(b, t, ctx)


def approved(b, t, ctx):
    return film(ctx, t)


def _m(fn_ok):
    return APPROVED if PHOTOS_OK else 'BOARD STAND-IN (photo not restored)'


SHOTS = [
    (0.0, 8.83, lamp, _m(1)),
    (8.83, 13.2, median_households, 'BOARD · new median beat'),
    (13.2, 17.0, median_homes, 'BOARD · new median beat'),
    (17.0, 35.2, approved, APPROVED),
    (35.2, 38.6, heritage, _m(1)),
    (38.6, 41.9, over_wall, 'APPROVED FRAME · re-timed'),
    (41.9, 54.6, approved, APPROVED),
    (54.6, 60.4, couple, 'BOARD · new couple beat'),
    (60.4, 63.5, title, _m(1)),
    (63.5, 84.87, approved, APPROVED),
]

SV = 'Springville, Utah, 2022  ·  Carol M. Highsmith  ·  Library of Congress'
HE = 'Heritage Savings and Loan, Winchester, Virginia, 1982  ·  John Margolies  ·  Library of Congress  ·  Rate: FHFA'
TAGS = [
    (0.45, 2.24, 'MODEL', '2025  ·  Census'),
    (2.40, 7.45, 'RECORD', SV),
    (7.55, 8.80, 'MODEL', 'Not real savings: one fixed rule, applied to every year'),
    (8.95, 13.15, 'MODEL', 'Median household income: the household in the middle  ·  Census'),
    (13.3, 16.95, 'MODEL', 'Median new home: the home in the middle  ·  Census'),
    (17.1, 24.75, 'MODEL', 'A tenth of median household income a year, toward 20% down on the median new home  ·  Census'),
    (24.95, 35.15, 'ILLUSTRATION', 'Monthly payment on a 30-year loan with 20% down, as a share of median household income  ·  Census, FHFA'),
    (35.30, 38.55, 'RECORD', HE),
    (38.75, 54.50, 'MODEL', 'Down-payment model and payment illustration, median household income  ·  Census, FHFA'),
    (54.70, 60.30, 'MODEL', 'The same model, for one kind of household; the people are illustrative  ·  Census'),
    (63.70, 84.70, 'MODEL', 'How the down-payment clock works'),
]
