"""Chapter 6, the door (859.99 to 966.5 s).

Question (card at 856.7): So what does it take to get in, and to stay?
Explanation: the clock again (5.4, 7.2, 9.5); through the door, the monthly bill (about $2,500, about 35% of income,
before repairs, utilities and fees); the barrier moved; who it is hardest for.
Revelation: the clock was generous: it pinned prices still. The pin from chapter 1 is pulled; the door slides away
while the household walks: income grew ten times, prices almost eighteen.
Transition: the lamp goes out. The end.
"""
import math

import skia

import kit as K
import scenes as Z
from base import W, FILM_END

TEAL, GOLDL, AMBER = Z.TEAL, Z.GOLDL, Z.AMBER


def back_to_clock(b, t, ctx):
    """859.99 to 872.46: the walk at full length with three door frames on it, each lit in its year's colour as it is
    spoken: 5.4 gold, 7.2 amber, 9.5 teal."""
    t0 = 859.99
    c = b.begin((960, 600 - 40 * K.ss((t - t0) / 12), 1.0 + 0.08 * K.ss((t - t0) / 12)))
    frames = []
    for yrs, e, wd in ((5.4, '1970', '5.4'), (7.2, '1981', '7.2'), (9.5, '2025', 'nine')):
        if t > W('c6_01.1', wd) - 0.2:
            frames.append((yrs, e, '%s · %s' % ('%.1f' % yrs, e)))
    Z.street(c, '2025', years=9.5, lit=(1, 1), door_frames=frames)
    K.vignette(c, 0.6)


def through_door(b, t, ctx):
    """872.46 to 903.35: for the first time the camera passes through the door. Inside, a paper kitchen; on the table
    the sheet of one hundred again: 35 coupons tear away for principal, interest, property tax and insurance (about
    $2,500 a month). Three more slips are only shadows: repairs, utilities, fees."""
    t0 = 872.46
    push = K.ss(K.ramp(t, t0, W('c6_02.1', 'door') + 0.6))
    if push < 1:
        c = b.begin((960, 380, 1.0 + 4.0 * K.ein(push, 2)))
        Z.street(c, '2025', years=9.5, lit=(1, 1), door_glow=push)
        K.vignette(c, 0.6)
        return
    c = b.begin((960, 520, 1.0 + 0.03 * K.ss((t - 876) / 26)))
    K.table(c, (250, 226, 180), on=0.85)
    # a kitchen wall and window behind the table
    c.drawRect(skia.Rect.MakeXYWH(170, 110, 1580, 230), K.paint((70, 60, 50)))
    c.drawRect(skia.Rect.MakeXYWH(1300, 140, 260, 170), K.paint((40, 60, 70)))
    c.drawRect(skia.Rect.MakeXYWH(1300, 140, 260, 170), K.paint((200, 190, 170), 1, stroke=6))
    t35 = W('c6_02.3', '35%')
    n = int(35 * K.ss(K.ramp(t, W('c6_02.2', 'principal') - 0.3, W('c6_02.2', 'insurance') + 0.4)))
    K.coupons(c, 360, 400, 10, 10, n, cell=(62, 40), light=TEAL)
    K.label_card(c, 670, 380 - 10, ['ONE YEAR OF MEDIAN HOUSEHOLD INCOME'], 22, rot=-0.5)
    ta = W('c6_02.2', '$2,500')
    if t > ta - 0.3:
        K.figure_tag(c, 1380, 470, 'ABOUT $2,500 A MONTH · 2025', TEAL, K.ramp(t, ta - 0.3, ta), 26)
        K.text(c, 'principal, interest, property tax, insurance', 1380, 520, 24, Z.CREAM, K.ramp(t, ta, ta + 0.6), K.F_CRIMSON_I, 'center')
    if t > t35 - 0.3:
        K.figure_tag(c, 1380, 600, 'ABOUT 35% OF INCOME', TEAL, K.ramp(t, t35 - 0.3, t35), 30)
    tr = W('c6_02.3', 'repairs')
    for i, (wd, lab) in enumerate((('repairs', 'REPAIRS'), ('utilities', 'UTILITIES'), ('fees', 'FEES'))):
        tw = W('c6_02.3', wd)
        if t > tw - 0.2:
            Z.unfilled(c, 1160 + i * 160, 690, 140, 80, lab, K.ramp(t, tw - 0.2, tw + 0.1))
    K.vignette(c, 0.6)


def barrier_moved(b, t, ctx):
    """903.35 to 925.8: the barrier moved. The two walls once more, as the viewer has learned to read them: 1981 a high
    payment wall and a low entry; 2025 the payment lower, the entry high and the walk long. A small rate board for
    'about double their 2021 low' sits on top."""
    t0 = 903.35
    sw = K.ss(K.ramp(t, W('c6_03.2', '2025') - 0.4, W('c6_03.2', 'getting') + 0.3))
    era = K.mixc(AMBER, TEAL, sw)
    c = b.begin((960, 560, 1.0))
    K.sky(c, era, 0.2)
    K.hills(c, era, 470, 0.2)
    K.ground(c, era, 520, 0.2)
    Z.wall_pair(c, 960, 820, K.lerp(0.95, 0.65, sw), K.lerp(0.55, 0.92, sw), era)
    K.figure_tag(c, 960, 290, '2025' if sw > 0.5 else '1981', era, 1, 40)
    ts = W('c6_03.2', 'single')
    if t > ts - 0.3:
        K.text(c, 'most of all for a single income', 960, 200, 28, Z.CREAM, K.ramp(t, ts - 0.3, ts), K.F_CRIMSON_I, 'center')
    tr = W('c6_03.2', 'double')
    if t > tr - 0.5:
        K.flipsign(c, 1600, 380, '6.3', caption='RATES, 2025', foot='ABOUT DOUBLE THE 2021 LOW', light=TEAL, a=K.ramp(t, tr - 0.5, tr), scale=0.7)
    K.person(c, 420, 840, 230, 'shadow', facing=0.6, look=0.4, a=0.7)
    K.vignette(c, 0.6)


def two_houses(b, t, ctx):
    """925.8 to 938.05: highest for one-income households and expensive regions; for two incomes, barely changed. The
    two neighbouring houses, one window and two, side by side; the couple at their door, the frames tabbed 1987 and
    2025 almost touching (the opening's promise, kept)."""
    t0 = 925.8
    c = b.begin((K.lerp(960, 1240, K.ss(K.ramp(t, W('c6_04.2', 'For') - 0.4, W('c6_04.2', 'For') + 1.0))), 560,
                 K.lerp(1.0, 1.3, K.ss(K.ramp(t, W('c6_04.2', 'For') - 0.4, W('c6_04.2', 'For') + 1.0)))))
    era = TEAL
    K.sky(c, era, 0.35)
    K.hills(c, era, 470, 0.3)
    K.ground(c, era, 520, 0.25)
    K.house(c, 560, 720, 520, 260, era, lit=(1, 0), night=0.2, label='ONE INCOME')
    K.house(c, 1300, 720, 560, 280, era, lit=(1, 1), door=(56, 96, 150), night=0.15, label='TWO INCOMES')
    fa = K.ramp(t, W('c6_04.2', 'barely') - 0.3, W('c6_04.2', 'barely'))
    if fa > 0:
        for dx, e, aa in ((-10, '1987', 0.6), (8, '2025', 1.0)):
            p = K.paint(K.ERA[e], aa * fa, stroke=6)
            if e == '1987':
                p.setPathEffect(skia.DashPathEffect.Make([14, 8], 0))
            c.drawRect(skia.Rect.MakeXYWH(1300 - 44 + dx, 720 - 150, 88, 150), p)
        K.label_card(c, 1100, 470, ['DOOR IN 1987'], 20, rgb=(30, 30, 36), ink=K.ERA['1987'], a=fa, rot=-2)
        K.label_card(c, 1500, 470, ['DOOR IN 2025'], 20, rgb=(30, 30, 36), ink=TEAL, a=fa, rot=2)
    K.person(c, 1210, 820, 170, 'woman', facing=0.4, look=0.5 - 0.6 * fa, mood='smile', hold='envelope', arm_r=20, breath=math.sin(t * 2))
    K.person(c, 1395, 820, 180, 'man', facing=-0.4, look=-0.5 - 0.3 * fa, mood='smile', hold='envelope', arm_r=20, breath=math.sin(t * 2 + 1))
    K.person(c, 700, 810, 160, 'single_w', facing=0.2, look=0.0, mood='thinking', hold='envelope', breath=math.sin(t * 1.6))
    K.vignette(c, 0.6)


def they_didnt(b, t, ctx):
    """938.05 to 966.5: the clock's generous assumption. The pin marked PRICES HOLD STILL (pressed in at 1:20) is
    pulled out of the price tag. Then the walk: the household walks toward the door at the pace of income while the
    door slides away at the pace of prices. Two adding-machine tapes feed across the bottom of the picture: income in
    ten lengths, price in almost eighteen. On "nine and a half" the lamp goes out."""
    t0 = 938.05
    tp = W('c6_05.1', 'prices')
    td = W('c6_06.1', 'didn')
    if t < td - 0.2:
        c = b.begin((960, 520, 1.2 + 0.1 * K.ss((t - t0) / 6)))
        K.table(c, TEAL)
        K.card(c, 960, 520, 560, 260, K.PAPER, 3, 8)
        K.text(c, 'PRICE', -220, -60, 40, K.INK, 1, K.F_INTER_SB)
        c.restore()
        pull = K.ss(K.ramp(t, tp + 0.4, W('c6_05.1', 'you', 1) + 0.4))
        K.pin(c, 1000, 520, flag='PRICES HOLD STILL', lift=180 * pull, a=1.0)
        if pull > 0.1:
            K.hand(c, 1030, 380 - 180 * pull, rot=-10, pinch=1.0, scale=0.9)
        K.vignette(c, 0.6)
        return
    # the walk: the door slides away
    tend = W('c6_06.4', 'nine')
    off = K.ramp(t, tend + 0.3, FILM_END - 0.1)
    c = b.begin((960, 560, 1.0))
    era = TEAL
    walk = K.ramp(t, td, W('c6_06.4', 'That'))
    yrs = K.lerp(5.4, 9.5, K.ss(K.ramp(t, td, W('c6_06.4', 'turned') + 1.0)))
    Z.street(c, era, years=yrs, lit=(1, 1), neighbours=True, show_house=True)
    # the median household has no fixed number of earners, so the walker is a buyer's shadow, not the couple
    K.person(c, 800 + 60 * walk, 940, 240, 'shadow', facing=0.3, look=0.3, step=math.sin(t * 7) * (walk < 1), a=0.8)
    # adding-machine tapes
    ti, tq = W('c6_06.2', 'tenfold'), W('c6_06.3', '18')
    for i, (tw, n, lab, rgb) in enumerate(((ti, 10, 'INCOME · ABOUT 10 TIMES', (250, 246, 230)), (tq, 17.6, 'PRICE · ALMOST 18 TIMES', TEAL))):
        u = K.ss(K.ramp(t, tw - 1.5, tw + 0.3))
        if u <= 0:
            continue
        y = 300 + i * 70
        w = 70 * n * u
        r = skia.Rect.MakeXYWH(140, y, w, 44)
        K.shadow(c, r, 5, 0.4)
        c.drawRect(r, K.paint((246, 242, 228)))
        for k in range(1, int(n * u) + 1):
            c.drawLine(140 + k * 70, y, 140 + k * 70, y + 44, K.paint((120, 110, 90), 0.7, stroke=1.5))
        K.figure_tag(c, 140 + w + 160, y + 34, lab, rgb, u, 20)
    if t > W('c6_06.4', '18') - 0.3:
        K.figure_tag(c, 960, 500, '18 AGAINST 10', K.GOLD, K.ramp(t, W('c6_06.4', '18') - 0.3, W('c6_06.4', '18')), 40)
    if t > W('c6_06.4', 'turned') - 0.2:
        K.flipsign(c, 1520, 620, '9.5' if t > W('c6_06.4', 'nine') - 0.2 else '5.4', light=era, foot='YEARS', scale=0.8)
    if off > 0:
        c2 = b.screen(c)
        c2.drawRect(skia.Rect.MakeWH(1920, 1080), K.paint((0, 0, 0), K.ss(off)))
    else:
        K.vignette(c, 0.6)


SHOTS = [
    (859.99, 872.46, back_to_clock, 'BOARD'),
    (872.46, 903.35, through_door, 'BOARD'),
    (903.35, 925.8, barrier_moved, 'BOARD'),
    (925.8, 938.05, two_houses, 'BOARD'),
    (938.05, FILM_END + 0.1, they_didnt, 'BOARD · the ending'),
]

TAGS = [
    (860.1, 872.3, 'MODEL', 'Down-payment clock  ·  Census'),
    (872.6, 903.2, 'MODEL', 'Estimated monthly cost, 20% down, with 2023 tax and insurance ratios  ·  Census, FHFA, American Housing Survey'),
    (903.5, 925.6, 'MODEL', 'Down-payment clock and payment illustration  ·  Census, FHFA'),
    (925.9, 937.9, 'MEASURED', 'By number of earners and by region  ·  Census; the people are illustrative'),
    (938.2, 944.1, 'MODEL', 'The clock\u2019s assumption: prices hold still while you save'),
    (944.4, 965.5, 'MEASURED', 'Median household income and median new-home price, 1970 to 2025  ·  Census'),
]
