"""Chapter 1, the clock (84.87 to 220.9 s, after the approved opening's first rules).

Question (asked on the card at 61.9 s): How do you measure "harder"?
Explanation: the clock fed by a tenth of a year's pay; the price in years of pay; the house changed; three forces.
Revelation: on one paycheck the clock more than doubles; the household from the opening has two.
Transition: on price alone 1981 looks easier, so the next card asks why 1981 felt so hard.
"""
import math

import skia

import kit as K
import scenes as Z
from base import W, S, E

GOLDL, TEAL, AMBER = Z.GOLDL, Z.TEAL, Z.AMBER


def _strip_row(c, t, t_in, t_pick, era, y=640, n=7, label=None, a=1.0):
    """Pay strips laid on the glass shortest to longest; a brass pin goes into the middle one (the median)."""
    L = Z.era_rgb(era)
    lens = [120, 170, 210, 250, 300, 360, 440][:n]
    mid = n // 2
    for i, ln in enumerate(lens):
        u = K.eout(K.ramp(t, t_in + i * 0.12, t_in + i * 0.12 + 0.5))
        if u <= 0:
            continue
        x = 300 + i * 200
        dim = 0.5 * K.ramp(t, t_pick, t_pick + 0.4) if i != mid else 0.0
        r = skia.Rect.MakeXYWH(x - 30, y - ln * u, 60, ln * u)
        K.shadow(c, r, 6, 0.4 * a)
        c.drawRect(r, K.paint(K.mixc((240, 232, 210), K.GOLD if (i == mid and t > t_pick) else L, 0.22), a * (1 - dim)))
        for j in range(1, 10):
            c.drawLine(x - 30, y - ln * u * j / 10, x + 30, y - ln * u * j / 10, K.paint((140, 120, 90), 0.3 * a * (1 - dim), stroke=1))
    pu = K.ramp(t, t_pick, t_pick + 0.3)
    if pu > 0:
        K.pin(c, 300 + mid * 200, y - lens[mid] - 10, a=a, lift=30 * (1 - pu))
        if label:
            K.label_card(c, 300 + mid * 200, y - lens[mid] - 120, label, 28, a=a * pu, rot=-1)
    K.text(c, 'HOUSEHOLDS, LOWEST TO HIGHEST INCOME', 900, y + 50, 22, Z.CREAM, 0.8 * a * K.ramp(t, t_in, t_in + 0.5), K.F_INTER_SB, 'center', 1.5)


def numbers_1970(b, t, ctx):
    """84.87 to 100.9: the median again, slower and on the table: homes by price, households by income, then the
    clock fills to 5.4 one tenth-slice at a time."""
    t0 = 84.87
    tc = W('c1_03.2', 'Save')
    zoom = 1.0 + 0.04 * K.ss((t - t0) / 16)
    c = b.begin((960, 520, zoom))
    K.table(c, '1970')
    if t < tc - 0.4:
        # the price: a house card picked from the middle of a row of new homes
        a_h = 1.0 - K.ramp(t, W('c1_03.1', 'and') - 0.3, W('c1_03.1', 'and'))
        if a_h > 0:
            Z.homes_row(c, t, W('c1_03.1', 'median'), n=7, y=360, era='1970', t_in=t0)
            pu = K.ramp(t, W('c1_03.1', '$23'), W('c1_03.1', '$23') + 0.4)
            if pu > 0:
                K.label_card(c, 1300, 250, ['ABOUT $23,000', 'median new home, 1970'], 34, a=pu * a_h, rot=1.5)
        a_s = K.ramp(t, W('c1_03.1', 'and'), W('c1_03.1', 'and') + 0.3)
        if a_s > 0:
            _strip_row(c, t, W('c1_03.1', 'and'), W('c1_03.1', 'median', 1), '1970', y=760,
                       label=['UNDER $9,000 A YEAR', 'median household, 1970'] if t > W('c1_03.1', 'under') else ['THE MIDDLE ONE'], a=a_s)
    else:
        u = K.ramp(t, tc - 0.4, tc)
        yrs = 5.4 * K.ss(K.ramp(t, tc + 0.3, W('c1_03.2', '5.4')))
        Z.K.clock(c, 1180, 520, 300, yrs, GOLDL, a=u)
        # tenth-slices of the year's pay drop into the clock, one per year
        for i in range(6):
            ts = tc + 0.3 + i * 0.62
            su = K.ramp(t, ts, ts + 0.5)
            if 0 < su < 1:
                K.card(c, K.lerp(560, 1100, K.ein(su)), K.lerp(520, 420, su), 90, 40, K.mixc(K.PAPER, K.GOLD, 0.3), -10 + 20 * su, 8 * (1 - su))
                c.restore()
        K.envelope(c, 480, 560, 260, 160, -4, label='ONE YEAR OF PAY', light=GOLDL)
        K.text(c, 'a tenth a year', 480, 690, 28, Z.CREAM, u, K.F_CRIMSON_I, 'center')
        if t > W('c1_03.2', '5.4'):
            K.label_card(c, 480, 330, ['5.4 YEARS', '1970'], 34, rgb=(26, 24, 22), ink=GOLDL, a=K.ramp(t, W('c1_03.2', '5.4'), W('c1_03.2', '5.4') + 0.3))
    K.vignette(c, 0.6)


def numbers_2025(b, t, ctx):
    """100.95 to 115.9: teal; same layout with 2025's figures; the hand runs past the 1970 mark to 9.5."""
    t0 = 100.95
    c = b.begin((960, 520, 1.04 - 0.04 * K.ss((t - t0) / 14)))
    era = K.mixc(GOLDL, TEAL, K.ramp(t, t0, t0 + 0.8))
    K.table(c, era)
    tc = W('c1_04.2', 'clock')
    if t < tc - 0.6:
        ah = 1 - K.ramp(t, W('c1_04.1', 'against') - 0.4, W('c1_04.1', 'against'))
        if ah > 0:
            Z.homes_row(c, t, t0 + 0.6, n=7, y=360, era=era, t_in=t0 - 1)
            K.label_card(c, 1300, 250, ['ABOUT $417,000', 'median new home, 2025'], 34, a=ah * K.ramp(t, W('c1_04.1', '$417'), W('c1_04.1', '$417') + 0.4), rot=1.5)
        a2 = K.ramp(t, W('c1_04.1', 'against'), W('c1_04.1', 'against') + 0.4)
        if a2 > 0:
            _strip_row(c, t, W('c1_04.1', 'against') - 0.5, W('c1_04.1', 'against'), era, y=780,
                       label=['ABOUT $87,000 A YEAR', 'median household, 2025'], a=a2)
    else:
        u = K.ramp(t, tc - 0.6, tc - 0.2)
        yrs = 9.5 * K.ss(K.ramp(t, tc - 0.2, W('c1_04.2', 'half')))
        # the 1970 sector stays as a gold ghost under the teal one
        K.clock(c, 1180, 520, 300, max(yrs, 0.01), TEAL, a=u)
        sp = skia.Path()
        sp.moveTo(1180, 520)
        sp.arcTo(skia.Rect.MakeXYWH(1180 - 258, 520 - 258, 516, 516), -90, 360 * 5.4 / 14, False)
        sp.close()
        p = K.paint(GOLDL, 0.9 * u, stroke=4)
        p.setPathEffect(skia.DashPathEffect.Make([10, 8], 0))
        c.drawPath(sp, p)
        K.text(c, '1970', 1180 + 200, 300, 24, GOLDL, u, K.F_INTER_SB, 'center')
        K.envelope(c, 480, 560, 260, 160, -4, label='ONE YEAR OF PAY', light=TEAL)
        if t > W('c1_04.2', 'half') - 0.2:
            K.label_card(c, 480, 330, ['9.5 YEARS', '2025'], 34, rgb=(26, 24, 22), ink=TEAL, a=K.ramp(t, W('c1_04.2', 'half') - 0.2, W('c1_04.2', 'half') + 0.2))
    K.vignette(c, 0.6)


def blueprint(b, t, ctx):
    """115.9 to 142.26: it isn't the same house. A cyanotype plan: the 1981 footprint, the 2014 walls drawn outward
    around it, pulling in a little after; one square foot lights teal on "nearly 38%"."""
    t0 = 115.91
    c = b.begin((960 + 60 * K.ss((t - 131) / 10) * 2, 520, 1.0 + 0.12 * K.ss((t - 131) / 10)))
    K.table(c, (120, 170, 230), on=0.9)
    bp = skia.Rect.MakeXYWH(260, 150, 1400, 760)
    K.shadow(c, bp, 10, 0.5)
    c.drawRect(bp, K.paint((22, 60, 120)))
    K.texture_rect(c, bp, 81, 0.25)
    gp = K.paint((140, 190, 240), 0.18, stroke=1)
    for x in range(260, 1661, 40):
        c.drawLine(x, 150, x, 910, gp)
    for y in range(150, 911, 40):
        c.drawLine(260, y, 1660, y, gp)
    # "or built in the same places": a small locator moves outward from a town center in the corner
    if t < 119.9:
        u = K.ss(K.ramp(t, t0 + 1.2, 119.0))
        c.drawCircle(1500, 260, 60, K.paint((200, 230, 255), 0.6, stroke=2))
        c.drawCircle(1500, 260, 8, K.paint((240, 250, 255), 0.9))
        K.pin(c, 1500 + 70 * u, 260 + 50 * u, a=1.0)
        K.text(c, 'farther from the center', 1500, 360, 24, (220, 236, 255), K.ramp(t, t0 + 1.5, t0 + 2), K.F_CRIMSON_I, 'center')
    line = K.paint((236, 246, 255), 0.95, stroke=4)
    s81 = 1.0
    t81 = W('c1_05.2', '1981')
    a81 = K.ramp(t, W('c1_05.2', 'fifteen') - 0.4, t81)
    if a81 > 0:
        w81, h81 = 420, 300
        r81 = skia.Rect.MakeXYWH(960 - w81 / 2, 530 - h81 / 2, w81 * a81, h81)
        c.drawRect(skia.Rect.MakeXYWH(960 - w81 / 2, 530 - h81 / 2, w81, h81), K.paint(AMBER, 0.22 * a81))
        c.drawRect(r81, K.paint(AMBER, 0.95, stroke=5))
        K.text(c, '1981 · ABOUT 1,560 SQ FT', 960, 530 + 8, 26, (255, 230, 200), a81, K.F_INTER_SB, 'center', 1.5)
    t14 = W('c1_05.2', '2014')
    g = K.ss(K.ramp(t, W('c1_05.2', 'over') - 0.2, t14 + 0.3))
    shrink = 0.06 * K.ss(K.ramp(t, W('c1_05.3', 'shrinking'), W('c1_05.3', 'since') + 0.5))
    if g > 0:
        sc = 1.0 + (1.27 - 1.0) * g - shrink
        w2, h2 = 420 * sc, 300 * sc * 1.0 + 30 * g
        c.drawRect(skia.Rect.MakeXYWH(960 - w2 / 2, 530 - h2 / 2, w2, h2), line)
        hp = K.paint((236, 246, 255), 0.25, stroke=1.5)
        for i in range(-40, 40):
            x = 960 - w2 / 2 + i * 22
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(960 - w2 / 2, 530 - h2 / 2, w2, h2))
            c.clipRect(skia.Rect.MakeXYWH(960 - 210, 530 - 150, 420, 300), skia.ClipOp.kDifference)
            c.drawLine(x, 530 - h2 / 2, x + h2, 530 + h2 / 2, hp)
            c.restore()
        K.text(c, '2014 · OVER 2,500 SQ FT', 960, 530 - h2 / 2 - 18, 26, (236, 246, 255), g, K.F_INTER_SB, 'center', 1.5)
    # one square foot, called out: +38% (2020 to 2025)
    sq = K.ramp(t, W('c1_05.3', 'square') - 0.3, W('c1_05.3', 'square'))
    if sq > 0:
        c.drawRect(skia.Rect.MakeXYWH(1120, 560, 40, 40), K.paint(TEAL, 0.9 * sq))
        c.drawCircle(1140, 580, 70, K.paint((236, 246, 255), sq, stroke=3))
        c.drawLine(1190, 530, 1300, 440, K.paint((236, 246, 255), sq, stroke=2))
        K.text(c, 'ONE SQUARE FOOT', 1310, 430, 24, (236, 246, 255), sq, K.F_INTER_SB)
        p38 = K.ramp(t, W('c1_05.3', '38%') - 0.2, W('c1_05.3', '38%') + 0.2)
        if p38 > 0:
            K.text(c, 'PRICE: NEARLY +38%', 1310, 470, 30, TEAL, p38, K.F_INTER_B)
            K.text(c, '2020 to 2025', 1310, 502, 22, (236, 246, 255), p38, K.F_INTER)
    K.vignette(c, 0.6)


def ingredients(b, t, ctx):
    """142.26 to 157.6: what a price is made of. The paper house lifts apart into three layers, each tabbed; each can
    push the price tag up; the three tabs are set aside at the table's edge, to come back in chapter 5."""
    t0 = 142.26
    c = b.begin((960, 520, 1.03))
    K.table(c, 'neutral')
    parts = [('COST TO BUILD', W('c1_06b.1', 'build'), (214, 160, 110)), ('LAND', W('c1_06b.1', 'land'), (130, 170, 110)),
             ('BUYERS COMPETING', W('c1_06b.1', 'buyers'), (120, 150, 210))]
    aside = K.ss(K.ramp(t, W('c1_06b.2', 'film') - 0.3, W('c1_06b.2', 'each') + 0.4))
    push = K.ramp(t, W('c1_06b.2', 'push'), W('c1_06b.2', 'push') + 0.6)
    for i, (name, tw, rgb) in enumerate(parts):
        u = K.eout(K.ramp(t, tw - 0.2, tw + 0.4))
        x = K.lerp(K.lerp(960, 560 + i * 400, u), 400 + i * 560, aside)
        y = K.lerp(K.lerp(560, 600, u), 930, aside)
        sc = K.lerp(1.0, 0.55, aside)
        r = skia.Rect.MakeXYWH(x - 160 * sc, y - (110 - i * 10) * sc, 320 * sc, (220 - i * 20) * sc)
        K.shadow(c, r, 8 + 14 * u * (1 - aside), 0.45)
        c.drawRect(r, K.paint(K.mixc(K.PAPER, rgb, 0.45)))
        K.texture_rect(c, r, 90 + i, 0.18)
        K.card(c, x, y - (140 - i * 10) * sc, 250 * sc + 30, 44 * sc + 6, K.mixc(K.PAPER, rgb, 0.7), 0, 4)
        K.text(c, name, 0, 10 * sc, 24 * sc + 2, K.INK, 1, K.F_INTER_SB, 'center', 1.2)
        c.restore()
    # the price tag rising as any one of them pushes
    pt = 400 - 120 * (math.sin(math.pi * push) if push < 1 else 0) - 40 * (1 - aside) * push
    pa = K.ramp(t, t0, t0 + 0.6) * (1 - aside)
    if pa > 0:
        K.label_card(c, 1560, pt, ['PRICE'], 34, a=pa, rot=3)
        c.drawLine(1560, pt + 40, 1560, 600, K.paint((236, 230, 214), 0.5 * pa, stroke=1.4))
    if aside > 0.5:
        K.text(c, 'set aside: the film comes back to each', 960, 830, 28, Z.CREAM, aside, K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def years_of_pay(b, t, ctx):
    """157.58 to 170.6: one bundle of pay slips = one year of household income. 2.7 bundles in 1970, 4.8 in 2025."""
    t0 = 157.58
    c = b.begin((960, 540 - 40 * K.ss((t - t0) / 12), 1.0 + 0.04 * K.ss((t - t0) / 12)))
    t25 = W('c1_07.1', '2025')
    era = K.mixc(GOLDL, TEAL, K.ramp(t, W('c1_07.1', 'and', 0) - 0.2, t25))
    K.table(c, era)
    K.house(c, 560, 760, 420, 230, era, lit=(1, 1))
    K.label_card(c, 560, 860, ['THE MEDIAN NEW HOME'], 24, a=1, rot=-1)
    n70 = 2.7 * K.ss(K.ramp(t, W('c1_07.1', 'about') - 0.5, W('c1_07.1', '2.7') + 0.3))
    K.bundle_stack(c, 1080, 820, n70, GOLDL, label='1970' if n70 > 0.1 else None)
    if n70 > 2.6:
        K.figure_tag(c, 1080, 820 - 2.7 * 58 - 30, '2.7 YEARS OF PAY', GOLDL, 1, 28)
    n25 = 4.8 * K.ss(K.ramp(t, W('c1_07.1', '4.8') - 0.8, W('c1_07.1', '4.8') + 0.3))
    if n25 > 0:
        K.bundle_stack(c, 1450, 820, n25, TEAL, label='2025')
        if n25 > 4.7:
            K.figure_tag(c, 1400, 820 - 4.8 * 58 - 30, '4.8 YEARS OF PAY', TEAL, 1, 28)
    K.label_card(c, 1240, 230, ['ONE BUNDLE = ONE YEAR', 'of household income'], 26, a=K.ramp(t, t0, t0 + 0.5) * (1 - K.ramp(t, 166, 167)), rot=1)
    K.vignette(c, 0.6)


def single_pay(b, t, ctx):
    """170.61 to 193.3: one paycheck. Two people on their own, each at their own gate, with one lit window. Their
    walks are laid in 1970 gold, then stretch in 2025 teal; each reacts as the door goes away."""
    t0 = 170.61
    man = t < W('c1_08.3', 'For') - 0.3
    if man:
        tA, tB = W('c1_08.2', '5.2'), W('c1_08.2', '11')
        y1, y2, who, lab = 5.2, 11.5, 'single_m', 'MAN, MEDIAN FULL-TIME PAY'
    else:
        tA, tB = W('c1_08.3', '8.8'), W('c1_08.3', '14')
        y1, y2, who, lab = 8.8, 14.0, 'single_w', 'WOMAN, MEDIAN FULL-TIME PAY'
    tB0 = tB - 1.2
    grow = K.ss(K.ramp(t, tB0, tB + 0.3))
    era = K.mixc(GOLDL, TEAL, K.ramp(t, tB0 - 0.5, tB0))
    zoom = 1.0 - 0.10 * grow
    c = b.begin((960, 600, zoom))
    years = K.lerp(y1, y2, grow) if t > tA - 0.6 else y1 * K.ss(K.ramp(t, t0, tA))
    Z.street(c, era, years=max(0.01, years), lit=(1.0, 0.0), neighbours=False, ghost=None)
    K.label_card(c, 400, 330, ['ONE PAYCHECK', lab], 26, a=1, rot=-1.5)
    flip = K.ramp(t, tA - 0.2, tA + 0.2) if grow < 0.01 else 1.0
    val = ('%.1f' % y2 if grow > 0.95 else '%.1f' % y1).replace('14.0', '14')
    foot = ('NEARLY 14 YEARS · 2025' if val == '14' else 'YEARS · %s' % ('2025' if grow > 0.5 else '1970'))
    K.flipsign(c, 1500, 560, val, light=era, foot=foot, flip=flip)
    # the person at the gate: looks down the walk, and as it stretches steps back, shoulders drop
    back = 40 * grow
    mood = 'worried' if grow > 0.6 else 'thinking'
    K.person(c, 700 - back, 930, 300, who, facing=0.5, look=0.6 - 0.9 * grow, arm_r=10 + 20 * (1 - grow), mood=mood,
             hold='envelope', breath=math.sin(t * 2.0), step=0.0)
    if who == 'single_w' and grow > 0.9:
        K.text(c, 'the walk runs out of the frame', 960, 260, 26, Z.CREAM, K.ramp(t, tB + 0.3, tB + 0.8), K.F_CRIMSON_I, 'center')
    K.vignette(c, 0.6)


def it_has_two(b, t, ctx):
    """193.34 to 203.2: the number of paychecks changes the answer; the household from the opening comes in."""
    t0 = 193.34
    tt = W('c1_09.2', 'two')
    pull = K.ss(K.ramp(t, t0, W('c1_09.1', 'household') - 0.3))
    arrive = K.ss(K.ramp(t, W('c1_09.1', 'household') - 0.3, tt - 0.3))
    c = b.begin((K.lerp(960, 1500, arrive), K.lerp(520, 560, arrive), K.lerp(1.0, 1.55, arrive)))
    era = TEAL
    K.sky(c, era, 0.3)
    K.hills(c, era, 470, 0.3)
    K.ground(c, era, 520, 0.25)
    # three houses side by side: one window, one window, then the couple's
    K.house(c, 340, 640, 360, 190, era, lit=(1.0, 0.0), night=0.2, label='ONE PAYCHECK')
    K.house(c, 860, 640, 360, 190, era, lit=(0.0, 1.0), night=0.2, label='ONE PAYCHECK')
    w2 = K.ramp(t, tt - 0.1, tt + 0.2)
    K.house(c, 1500, 680, 520, 260, era, lit=(1.0, w2), door=(56, 96, 150), night=0.15)
    K.person(c, 1410, 820, 150, 'woman', facing=0.6 * w2, look=0.8 * w2, mood='smile' if w2 > 0.5 else 'calm', hold='envelope', arm_r=10 + 30 * w2,
             breath=math.sin(t * 2))
    K.person(c, 1600, 820, 158, 'man', facing=-0.6 * w2, look=-0.8 * w2, mood='smile' if w2 > 0.5 else 'calm', hold='envelope', arm_r=10 + 30 * w2,
             breath=math.sin(t * 2 + 1))
    if w2 > 0:
        K.label_card(c, 1500, 380, ['TWO PAYCHECKS'], 26, a=w2, rot=1)
    K.vignette(c, 0.6)


def price_alone(b, t, ctx):
    """203.18 to 217.6: on price alone, 1981 looks easier: 3.6 bundles in amber beside 4.8 in teal. Then the amber light
    spreads over the whole table and stays for chapter 2 (the open question: then why was 1981 hard?)."""
    t0 = 203.18
    c = b.begin((960, 540, 1.0 + 0.03 * K.ss((t - t0) / 14)))
    spread = K.ss(K.ramp(t, W('c1_10.2', 'In'), W('c1_10.2', '3.6') + 1.5))
    K.table(c, K.mixc(K.mixc(TEAL, AMBER, 0.3), AMBER, spread))
    K.bundle_stack(c, 1300, 820, 4.8, TEAL, label='2025')
    K.figure_tag(c, 1300, 820 - 4.8 * 58 - 30, '4.8', TEAL)
    n81 = 3.6 * K.ss(K.ramp(t, W('c1_10.2', 'about') - 0.4, W('c1_10.2', '3.6') + 0.3))
    if n81 > 0:
        K.bundle_stack(c, 900, 820, n81, AMBER, label='1981')
        if n81 > 3.5:
            K.figure_tag(c, 900, 820 - 3.6 * 58 - 30, '3.6', AMBER)
    K.label_card(c, 600, 300, ['YEARS OF PAY', 'for the median new home'], 26, rot=-1.5)
    if t > 214.5:
        K.text(c, 'So why did 1981 feel so hard?', 960, 240, 40, (255, 236, 210), K.ramp(t, 214.5, 215.5), K.F_SERIF, 'center')
    K.vignette(c, 0.6)


def card2(b, t, ctx):
    Z.chapter_card(b, t, 217.61, 220.87, 2, 'If the house cost less,\nwhy was 1981 so hard?', era='1981')


SHOTS = [
    (84.87, 100.95, numbers_1970, 'BOARD'),
    (100.95, 115.91, numbers_2025, 'BOARD'),
    (115.91, 142.26, blueprint, 'BOARD'),
    (142.26, 157.58, ingredients, 'BOARD'),
    (157.58, 170.61, years_of_pay, 'BOARD'),
    (170.61, 193.34, single_pay, 'BOARD'),
    (193.34, 203.18, it_has_two, 'BOARD'),
    (203.18, 217.61, price_alone, 'BOARD'),
    (217.61, 220.87, card2, 'BOARD · chapter card'),
]

TAGS = [
    (85.0, 115.8, 'MODEL', 'Median new-home price and median household income  ·  Census'),
    (116.0, 131.0, 'MEASURED', 'Median floor area of new single-family homes  ·  Census'),
    (131.1, 142.1, 'MEASURED', 'Median price per square foot, 2020 to 2025  ·  Census'),
    (142.4, 157.4, 'ILLUSTRATION', 'What a new home\u2019s price reflects'),
    (157.7, 170.4, 'MEASURED', 'Median new-home price in years of median household income  ·  Census'),
    (170.7, 193.2, 'MODEL', 'One full-time earner at median full-time pay; the people are illustrative  ·  Census'),
    (193.5, 203.0, 'MODEL', 'Households by number of paychecks; the people are illustrative'),
    (203.3, 217.4, 'MEASURED', 'Median new-home price in years of median household income  ·  Census'),
]
