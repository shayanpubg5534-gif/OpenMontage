"""Chapter 3, the 2020 window (387.24 to 550.69 s).

Question (card at 383.9): What happened when borrowing got cheap?
Explanation: the payment wall dropped in 2020 while the entry wall stayed; then prices (one house resold) and rates
doubled brought the payment back; the cheap loans still out there keep owners in place (lock-in).
Revelation: lock-in is a human choice the viewer can see: an owner with a 3% key who will not trade it for 6%.
Transition: three dotted roads back to 2020, none of them a forecast; then the card: who barely felt it?
"""
import math

import skia

import kit as K
import scenes as Z
from base import W

TEAL, GOLDL, AMBER, WHITE = Z.TEAL, Z.GOLDL, Z.AMBER, Z.WHITE


def wall_drop(b, t, ctx):
    """387.24 to 421.92: white 2020 light floods the street; the payment wall sinks (to 20.5 of 100 coupons); the
    rate board flips to 3.1 for 2021; a buyer's shadow steps forward, then stops: the step at the door has not moved
    (4.9 years of income in 2021, about the same as 2025)."""
    t0 = 387.24
    drop = K.ss(K.ramp(t, W('c3_01.1', 'dropped') - 0.6, W('c3_01.1', 'dropped') + 0.8))
    other = t > W('c3_02.1', 'other') - 0.3
    pan = K.ss(K.ramp(t, W('c3_02.1', 'other') - 0.3, W('c3_02.1', 'stayed') + 0.4))
    c = b.begin((K.lerp(960, 960, pan), K.lerp(600, 470, pan), K.lerp(1.0, 1.7, pan)))
    era = K.mixc(TEAL, WHITE, K.ramp(t, t0 - 0.2, t0 + 1.0))
    Z.street(c, era, years=9.5, lit=(1, 1), wall=K.lerp(0.68, 0.5, drop), entry=0.9,
             entry_label='MONEY TO GET IN' if other else None, wall_label='PAYMENT' if not other else None)
    if not other:
        t205 = W('c3_01.2', '20')
        if t > t205 - 0.3:
            K.figure_tag(c, 600, 520, '20.5% OF INCOME', WHITE, K.ramp(t, t205 - 0.3, t205 + 0.2), 30)
            K.text(c, 'the lowest share since 1972', 600, 580, 26, Z.CREAM, K.ramp(t, W('c3_01.2', 'lowest') - 0.2, W('c3_01.2', 'lowest') + 0.3), K.F_CRIMSON_I, 'center')
        t31 = W('c3_01.3', '3.1%')
        if t > t31 - 1.5:
            K.flipsign(c, 1450, 600, '3.1', caption='AVERAGE PURCHASE RATE', foot='PERCENT · 2021', light=(200, 210, 210), a=K.ramp(t, t31 - 1.5, t31 - 1.0))
        stepu = K.ss(K.ramp(t, W('c3_01.1', 'dropped'), W('c3_01.1', 'dropped') + 1.5))
        K.person(c, 700 + 120 * stepu, 930, 260, 'shadow', facing=0.5, look=0.5, step=math.sin(t * 8) * (0 < stepu < 1), a=0.8)
    else:
        a = K.ramp(t, W('c3_02.2', '4.9') - 0.3, W('c3_02.2', '4.9') + 0.2)
        if a > 0:
            K.figure_tag(c, 720, 420, '4.9 YEARS OF INCOME · 2021', WHITE, a, 22)
            K.figure_tag(c, 1200, 420, '4.8 · 2025', TEAL, K.ramp(t, W('c3_02.2', '2025') - 0.3, W('c3_02.2', '2025')), 22)
    K.vignette(c, 0.6)


def resold(b, t, ctx):
    """421.92 to 441.26: the payment wall came back. The index that follows the same homes: one house, photographed
    at each sale, the prints dealt on top of each other with a sold rider each time, until the tag reads +52%. Then
    the rate board flips to 6.3 (rates doubled) as the white light drains to teal."""
    t0 = 421.92
    c = b.begin((960, 520, 1.0 + 0.05 * K.ss((t - t0) / 19)))
    era = K.mixc(WHITE, TEAL, K.ramp(t, W('c3_03.3', 'doubled') - 0.8, W('c3_03.3', 'doubled')))
    K.table(c, era)
    ti = W('c3_03.2', 'index')
    for i in range(5):
        td = ti + i * 1.4
        u = K.eout(K.ramp(t, td, td + 0.4))
        if u <= 0:
            continue
        x, y = 760 + i * 22, 470 - i * 14
        K.card(c, x + 400 * (1 - u), y, 520, 380, (246, 244, 238), -4 + i * 2.2, 6 + 30 * (1 - u))
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, -170), skia.Point(0, 170)], [K.col((170, 196, 210)), K.col((70, 96, 70))]))
        c.drawRect(skia.Rect.MakeXYWH(-240, -170, 480, 300), p)
        K.house(c, 0, 90, 240, 130, era, lit=(1, 1))
        K.text(c, 'SOLD', 150, 150, 26, (170, 40, 30), 1, K.F_INTER_B, 'center', 3)
        c.restore()
    K.label_card(c, 760, 160, ['THE SAME HOMES, EACH TIME THEY RESELL'], 26, a=K.ramp(t, ti - 0.3, ti + 0.3), rot=-1)
    t52 = W('c3_03.2', '52%')
    if t > t52 - 0.3:
        K.figure_tag(c, 1380, 300, '+52% · 2020 TO 2025', TEAL if era[0] < 200 else (240, 240, 240), K.ramp(t, t52 - 0.3, t52 + 0.2), 30)
    t63 = W('c3_03.3', '6.3%')
    if t > t63 - 1.2:
        K.flipsign(c, 1470, 640, '6.3', caption='AVERAGE PURCHASE RATE', foot='PERCENT · 2025', light=TEAL, a=K.ramp(t, t63 - 1.2, t63 - 0.8), scale=0.9)
    K.vignette(c, 0.6)


def same_loan(b, t, ctx):
    """441.26 to 456.38: the same loan at 2025 prices: a payment book strip at 3.3%, and the same strip at 6.3%, which
    grows by a tinted extension marked +41%."""
    t0 = 441.26
    c = b.begin((960, 520, 1.0))
    K.table(c, TEAL)
    K.label_card(c, 960, 220, ['THE SAME LOAN, AT 2025 PRICES', 'monthly principal and interest'], 28, rot=-0.5)
    for i, (rate, yr, ln, rgb, wrd) in enumerate((('3.3%', '2020 AVERAGE', 1.0, WHITE, '3.3%'), ('6.3%', '', 1.41, TEAL, '6.3%'))):
        tw = W('c3_04.1', wrd)
        a = K.ramp(t, tw - 0.3, tw + 0.2)
        if a <= 0:
            continue
        y = 430 + i * 200
        grow = 1.0 if i == 0 else K.lerp(1.0, 1.41, K.ss(K.ramp(t, W('c3_04.1', 'raises'), W('c3_04.1', '41%') + 0.3)))
        w = 760 * grow
        r = skia.Rect.MakeXYWH(420, y, w, 90)
        K.shadow(c, r, 8, 0.4 * a)
        c.drawRect(skia.Rect.MakeXYWH(420, y, 760, 90), K.paint(K.PAPER, a))
        if grow > 1.0:
            c.drawRect(skia.Rect.MakeXYWH(1180, y, w - 760, 90), K.paint(K.mixc(K.PAPER, TEAL, 0.6), a))
        for k in range(1, int(w / 76) + 1):
            c.drawLine(420 + k * 76, y, 420 + k * 76, y + 90, K.paint((130, 120, 100), 0.5 * a, stroke=1.2))
        K.figure_tag(c, 330, y + 58, rate, rgb, a, 30)
        if yr:
            K.text(c, yr, 330, y + 100, 18, Z.CREAM, a, K.F_INTER_SB, 'center', 1)
    t41 = W('c3_04.1', '41%')
    if t > t41 - 0.3:
        K.figure_tag(c, 1340, 600, '+41%', TEAL, K.ramp(t, t41 - 0.3, t41 + 0.2), 36)
    K.vignette(c, 0.6)


def peaked(b, t, ctx):
    """456.38 to 471.69: the yard sign flips up past 11.5 in 2022 and settles at 9.5 for 2025: a little better, no relief."""
    t0 = 456.38
    c = b.begin((1300, 560, 1.4))
    era = TEAL
    t25 = W('c3_05.2', '2025')
    yrs = 11.5 if t < t25 - 0.3 else 9.5
    Z.street(c, era, years=K.lerp(9.5, 11.6, K.ss(K.ramp(t, t0, W('c3_05.1', '2022')))) if t < t25 - 0.3 else 9.5, lit=(1, 1), neighbours=True)
    K.flipsign(c, 1450, 600, '11.5' if t < t25 - 0.3 else '9.5', light=era, foot='PEAK · 2022' if t < t25 - 0.3 else 'YEARS · 2025',
               flip=K.ramp(t, W('c3_05.1', 'passing') - 0.2, W('c3_05.1', 'passing') + 0.2) if t < t25 - 0.3 else K.ramp(t, t25 - 0.3, t25))
    if t < t25 - 0.3 and t > W('c3_05.1', 'passing'):
        K.text(c, 'briefly passing', 1450, 470, 26, Z.CREAM, 1, K.F_CRIMSON_I, 'center')
    if t > W('c3_05.2', 'relief') - 0.3:
        K.text(c, 'a little better, no relief', 1450, 760, 28, Z.CREAM, K.ramp(t, W('c3_05.2', 'relief') - 0.3, W('c3_05.2', 'relief')), K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def night(b, t, ctx):
    """471.69 to 494.3: the cheap loans are still out there. A hundred houses on a hill at night, one for each
    hundredth of outstanding mortgages: almost two-thirds burn white (under 4%, end of 2021); by mid-2026 about
    half still do. (Shares drawn, not printed.)"""
    t0 = 471.69
    t26 = W('c3_06.3', 'mid-2026')
    frac = 0.64 if t < t26 else K.lerp(0.64, 0.5, K.ss(K.ramp(t, t26, t26 + 1.5)))
    on = K.ramp(t, W('c3_06.2', 'almost'), W('c3_06.2', 'two-thirds') + 0.3)
    c = b.begin((960, 560 - 30 * K.ss((t - t0) / 22), 1.0 + 0.05 * K.ss((t - t0) / 22)))
    Z.night_town(c, frac * on)
    K.label_card(c, 960, 190, ['EACH HOUSE: ONE IN A HUNDRED MORTGAGES', 'white window: a rate under 4%'], 26, rgb=(30, 32, 44), ink=Z.CREAM,
                 a=K.ramp(t, t0 + 2, t0 + 2.6), rot=0)
    lab = 'END OF 2021: ALMOST TWO-THIRDS' if t < t26 else 'MID-2026: ABOUT HALF'
    K.figure_tag(c, 960, 900 - 40, lab, (250, 246, 230), on, 26)
    t61 = W('c3_06.3', '6.1')
    if t > t61 - 0.3:
        K.flipsign(c, 1660, 300, '6.1', caption='NEW PURCHASE LOANS', foot='PERCENT · END OF 2025', light=TEAL, a=K.ramp(t, t61 - 0.3, t61 + 0.1), scale=0.7)
    K.vignette(c, 0.55)


def porch(b, t, ctx):
    """494.3 to 517.45: lock-in, told as a person. An owner on the porch, a moving box in hand and a key tagged 3% at
    the belt; across the street a door tagged 6%. He looks, weighs it, sets the box down and goes back in. Then the
    street: few for-sale signs, and buyers crowding the one there is. The signs that would have gone up are drawn
    dashed: inferred, not measured."""
    t0 = 494.3
    tl = W('c3_07.3', 'When') - 0.3
    if t < tl:
        c = b.begin((960, 560, 1.0 + 0.06 * K.ss((t - t0) / 10)))
        era = (120, 140, 180)
        K.sky(c, era, 0.5)
        K.hills(c, era, 400, 0.5)
        K.ground(c, era, 460, 0.45)
        K.house(c, 620, 820, 760, 360, era, lit=(1, 1), door=(70, 100, 140), night=0.35,
                door_open=K.ramp(t, W('c3_07.1', 'stay') - 0.2, W('c3_07.1', 'stay') + 0.5) * (1 - K.ramp(t, W('c3_07.2', 'lock-in'), W('c3_07.2', 'lock-in') + 0.4)))
        K.house(c, 1560, 600, 360, 180, era, lit=(0.3, 0.3), door=(150, 60, 50), night=0.4)
        K.label_card(c, 1560, 330, ['A NEW LOAN: 6%'], 26, rgb=(30, 32, 44), ink=TEAL, rot=2)
        K.label_card(c, 380, 420, ['HIS LOAN: 3%'], 26, rgb=(30, 32, 44), ink=(250, 246, 230), rot=-2)
        look = K.ss(K.ramp(t, t0 + 0.5, t0 + 1.5)) * (1 - K.ss(K.ramp(t, W('c3_07.1', 'costs') - 0.3, W('c3_07.1', 'costs') + 0.4)))
        down = K.ss(K.ramp(t, W('c3_07.1', 'costs'), W('c3_07.1', 'month') + 0.2))
        inside = K.ss(K.ramp(t, W('c3_07.1', 'stay'), W('c3_07.1', 'put') + 0.8))
        x = K.lerp(820, 640, inside)
        K.person(c, x, 900, 330, 'owner', facing=0.8 * look - 0.6 * inside, look=0.9 * look - 0.3 * down, arm_r=40 * (1 - down), arm_l=30 * (1 - down),
                 hold='box' if down < 0.5 else 'key', mood='thinking' if look > 0.5 else ('worried' if down > 0.5 else 'calm'),
                 breath=math.sin(t * 2), step=math.sin(t * 7) * (0.05 < inside < 0.95), a=1 - K.ramp(inside, 0.85, 1.0))
        if down > 0.5:
            c.drawRect(skia.Rect.MakeXYWH(900, 850, 90, 60), K.paint((170, 130, 84)))
            c.drawRect(skia.Rect.MakeXYWH(900, 850, 90, 8), K.paint((140, 100, 60)))
        K.vignette(c, 0.6)
        return
    # the street: few signs, buyers crowd one; the missing signs are dashed (inferred)
    c = b.begin((960, 540, 1.0))
    era = TEAL
    K.sky(c, era, 0.3)
    K.hills(c, era, 420, 0.3)
    K.ground(c, era, 470, 0.25)
    for i in range(6):
        K.house(c, 200 + i * 304, 620, 240, 130, era, lit=(1, 0.6), night=0.2)
    c.drawRect(skia.Rect.MakeXYWH(760, 676, 96, 34), K.paint((170, 40, 30), 0.85))
    K.text(c, 'FOR SALE', 808, 700, 18, (250, 246, 236), 1, K.F_INTER_B, 'center', 1)
    for j in range(5):
        K.person(c, 700 + j * 50, 860, 150, 'shadow', facing=0.3 - j * 0.15, a=0.75)
    ia = K.ramp(t, W('c3_07.4', 'inferred') - 0.4, W('c3_07.4', 'inferred'))
    for x in (200, 504, 1112, 1416):
        if ia > 0:
            K.dashed_rect(c, x + 40, 676, 96, 34, Z.CREAM, ia, 2, (6, 5), 3)
    if ia > 0:
        K.text(c, 'the listings lock-in keeps off the market: inferred, not measured', 960, 300, 28, Z.CREAM, ia, K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def loosening(b, t, ctx):
    """517.45 to 527.57: it's loosening. The night town again, and teal windows (6% or more) spread to more than one
    house in five."""
    t0 = 517.45
    c = b.begin((960, 530, 1.05))
    teal = K.lerp(0.08, 0.22, K.ss(K.ramp(t, W('c3_08.2', 'tripled') - 0.5, W('c3_08.2', 'five') + 0.2)))
    Z.night_town(c, 0.5, teal)
    K.label_card(c, 960, 190, ['TEAL WINDOW: A RATE OF 6% OR MORE'], 26, rgb=(30, 32, 44), ink=TEAL, rot=0)
    if t > W('c3_08.2', 'one') - 0.3:
        K.figure_tag(c, 960, 860, 'MORE THAN ONE IN FIVE', TEAL, K.ramp(t, W('c3_08.2', 'one') - 0.3, W('c3_08.2', 'one')), 28)
    K.vignette(c, 0.55)


def roads(b, t, ctx):
    """527.57 to 547.5: how far away 2020 is: a folded road map; three dotted roads lead back to a small white house
    marked 2020, each with its condition, shown while spoken. NOT A FORECAST is stamped across the legend."""
    t0 = 527.57
    c = b.begin((960, 520, 1.0 + 0.04 * K.ss((t - t0) / 20)))
    K.table(c, TEAL)
    mp = skia.Rect.MakeXYWH(260, 160, 1400, 720)
    K.shadow(c, mp, 10, 0.5)
    c.drawRect(mp, K.paint((232, 226, 204)))
    K.texture_rect(c, mp, 121, 0.2)
    for k in (1, 2, 3):
        c.drawLine(260 + k * 350, 160, 260 + k * 350, 880, K.paint((150, 140, 120), 0.35, stroke=2))
    K.house(c, 1440, 470, 150, 90, WHITE, lit=(1, 1))
    K.text(c, '2020', 1440, 520, 30, K.INK, 1, K.F_SERIF, 'center')
    K.house(c, 400, 520, 150, 90, TEAL, lit=(1, 1))
    K.text(c, 'TODAY', 400, 570, 24, K.INK, 1, K.F_INTER_SB, 'center', 2)
    for i, (word, name, fig, dy) in enumerate((('rates', 'RATES', 'NEAR 3%', -220), ('prices', 'PRICES', 'ABOUT 31% LOWER', 0), ('pay', 'PAY', 'ABOUT 46% HIGHER', 220))):
        tw = W('c3_09.1', word)
        u = K.ss(K.ramp(t, tw - 0.3, tw + 1.0))
        if u <= 0:
            continue
        p = K.paint((60, 60, 70), 0.9, stroke=5)
        p.setPathEffect(skia.DashPathEffect.Make([4, 14], 0))
        p.setStrokeCap(skia.Paint.kRound_Cap)
        pth = skia.Path()
        pth.moveTo(480, 470)
        pth.cubicTo(800, 470 + dy, 1100, 470 + dy, 1360, 440)
        meas = skia.PathMeasure(pth, False)
        seg = skia.Path()
        meas.getSegment(0, meas.getLength() * u, seg, True)
        c.drawPath(seg, p)
        K.text(c, name, 920, 470 + dy * 0.78 - 14, 26, K.INK, u, K.F_INTER_B, 'center', 2)
        nxt = (('prices', 'pay', 'None')[i])
        tn = W('c3_09.1', nxt) if nxt != 'None' else W('c3_09.2', 'None')
        fa = K.ramp(t, tw - 0.1, tw + 0.3) * (1 - K.ramp(t, tn - 0.2, tn + 0.2))
        if fa > 0:
            K.figure_tag(c, 920, 470 + dy * 0.78 + 40, fig, (250, 246, 230), fa, 24)
    tn = W('c3_09.2', 'forecast')
    if t > tn - 0.3:
        K.stamp_mark(c, 960, 800, 'NOT A FORECAST', -4, K.ramp(t, tn - 0.3, tn - 0.1), px=40)
    K.vignette(c, 0.6)


def card4(b, t, ctx):
    Z.chapter_card(b, t, 547.5, 550.69, 4, 'Who barely felt it,\nand who felt it most?', era='1987')


SHOTS = [
    (387.24, 421.92, wall_drop, 'BOARD'),
    (421.92, 441.26, resold, 'BOARD'),
    (441.26, 456.38, same_loan, 'BOARD'),
    (456.38, 471.69, peaked, 'BOARD'),
    (471.69, 494.3, night, 'BOARD'),
    (494.3, 517.45, porch, 'BOARD'),
    (517.45, 527.57, loosening, 'BOARD'),
    (527.57, 547.5, roads, 'BOARD'),
    (547.5, 550.69, card4, 'BOARD · chapter card'),
]

TAGS = [
    (387.4, 409.2, 'ILLUSTRATION', 'Principal and interest as a share of median household income  ·  Census, FHFA'),
    (409.6, 421.7, 'MEASURED', 'Median new-home price in years of median household income  ·  Census'),
    (422.1, 441.0, 'MEASURED', 'Repeat-sales house price index, the same homes each time they resell  ·  FHFA'),
    (441.4, 456.2, 'ILLUSTRATION', 'The same loan at 2025 prices, 2020 average rate against 2025  ·  FHFA, Census'),
    (456.5, 471.5, 'MODEL', 'Down-payment clock  ·  Census'),
    (471.8, 494.1, 'MEASURED', 'Outstanding mortgages by rate (shares drawn, not counted)  ·  FHFA National Mortgage Database'),
    (494.5, 512.0, 'ILLUSTRATION', 'Lock-in; the people are illustrative'),
    (512.1, 517.3, 'INFERRED', 'How many homes lock-in keeps off the market'),
    (517.6, 527.4, 'MEASURED', 'Share of outstanding mortgages at 6% or more  ·  FHFA National Mortgage Database'),
    (527.7, 547.3, 'MODEL', 'What it would take to match a median full-time worker\u2019s 2020 payment share; not a forecast'),
]
