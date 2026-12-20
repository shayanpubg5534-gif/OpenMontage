"""Chapter 3, cheap money and its return (387.24 to 550.69 s), on the low table in 2020's white light, then teal.

    387.24  the two walls again, white: the payment wall drops to about 20.5% (lowest since 1972); 3.1% in 2021
    409.43  the other wall stays; the stacks: almost 4.9 years of pay in 2021, 4.8 in 2025
    421.92  the payment wall comes back; the same homes resold: +52% from 2020 to 2025; rates double, 3.1 to 6.3
    441.26  the same loan at 2025 prices: two monthly coupons, 3.3% and 6.3%, the second 41% taller
    456.38  the clock passes 11.5 (2022), the payment share peaks (2023), 2025 a little lower: 9.5
    471.69  night: a sheet of a hundred small houses, one per mortgage; warm windows under 4%: almost two in three
            (end of 2021), about half (mid-2026); new loans about 6.1
    494.30  lock-in: an owner by his house, 3% against 6%; one flag for sale; buyers crowd it; measured and inferred
    517.45  loosening: teal windows, 6% or more, nearly tripled to more than one in five
    527.57  three roads back to 2020: rates near 3%, prices about 31% lower, or pay about 46% higher; NOT A FORECAST
    547.50  the next question on a card
"""
import math

import numpy as np
import skia

from stage import (Stage, wt, win, ramp, ss, eout, ein, clamp, lerp, mix3, F_CUT, F_FIG, F_LABB, DOT, INK, GEL, CARD, LEDGER,
                   fill, stroke, lin4, _e, _b4, craft, LT, alb, wall_item, clock_flat, town, heading, stack_tab)

T0, T1 = 387.24, 550.69
# ---- times from the locked narration ----------------------------------------------------------------------------------
Y20 = wt('2020,', 387.3)
DROPPED = wt('dropped.', 389)
P205 = wt('20', 395)
HALF = wt('half', 396)
LOWEST = wt('lowest', 398)
Y72 = wt('1972.', 399)
Y21 = wt('2021,', 402)
R31 = wt('3.1%.', 406)
OTHER = wt('other', 409)
EVEN = wt('Even', 412)
Y49 = wt('4.9', 414)
YRS49 = wt('years', 416)
Y25A = wt('2025.', 419)
CAMEBACK = wt('came', 422.5)
HOME = wt('Home', 424)
INDEX = wt('index', 426)
P52 = wt('52%', 431)
I2020 = wt('2020', 432.6)
I2025 = wt('2025.', 434)
RATES = wt('rates', 437.5)
DOUBLED = wt('doubled,', 438)
R63 = wt('6.3%.', 438.8)
SAMELOAN = wt('same', 441.3)
L2020 = wt('2020', 445.5)
R33 = wt('3.3%', 447)
R63B = wt('6.3%', 449)
RAISES = wt('raises', 451)
P41 = wt('41%.', 454)
PEAKED = wt('peaked', 457.5)
P115 = wt('11', 461)
HALF2 = wt('half', 461.9)
Y23 = wt('2023.', 464)
Y25B = wt('2025', 466.5)
BETTER = wt('better,', 469)
RELIEF = wt('relief.', 470)
CHEAP = wt('cheap', 471.7)
END21 = wt('end', 475.3)
TWO3 = wt('two-thirds', 478)
U4 = wt('4%.', 481.5)
MID26 = wt('mid-2026,', 483.5)
HALF3 = wt('half', 486)
DID = wt('did,', 486.5)
NEWP = wt('new', 487.5)
R61 = wt('6.1.', 492)
TRADE = wt('Trade', 494)
P3 = wt('3%', 494.5)
P6 = wt('6%', 495.8)
FARMORE = wt('far', 498.5)
STAYPUT = wt('stay', 501)
LOCKIN = wt('lock-in.', 503.5)
FEWER = wt('fewer', 506.5)
SALE = wt('sale,', 508.4)
BUYERS = wt('buyers', 509.3)
LISTINGS = wt('listings.', 510.6)
GAP = wt('gap', 512.2)
MEASURED = wt('measured;', 512.8)
INFERRED = wt('inferred.', 516)
LOOSEN = wt('loosening.', 517.5)
SHARE6 = wt('share', 519)
TRIPLED = wt('tripled', 522.3)
FIVE = wt('five.', 526.2)
TOGET = wt('To', 527.5)
WORKER = wt('full-time', 528.5)
NEAR3 = wt('3%,', 533.5)
P31 = wt('31%', 535.8)
LOWER = wt('lower,', 536.8)
P46 = wt('46%', 538.4)
HIGHER = wt('higher.', 539.6)
NONE = wt('None', 540.7)
FORECAST = wt('forecast.', 542)
MEASURE = wt('measure', 543.6)
NOW = wt('now.', 547)
CARD4 = 547.50

# ---- places on the glass (mm) ---------------------------------------------------------------------------------------
WALL_X = {'in': -200.0, 'stay': 200.0}
WALL_Y = -60.0
STK = {'2021': (-120.0, -280.0), '2025': (140.0, -280.0)}
IDX = {'2020': (-170.0, -160.0), '2025': (-10.0, -160.0)}
RT = {'2021': (300.0, -160.0), '2025': (440.0, -160.0)}
COUP = {'2020': -180.0, '2025': 180.0}
TOWN = (0.0, -10.0)
HOUSES = [-500.0, -250.0, 0.0, 250.0, 500.0]
OWNER_HOUSE = -250.0
SALE_HOUSE = 250.0
ROADS = [(-330.0, 20.0, 22.0), (0.0, 20.0, 0.0), (330.0, 20.0, -22.0)]


def _cams():
    k = []
    # the two walls, low and frontal, as chapter 2 left them; a drift to the payment wall, then across to the other
    k += [(T0, (60.0, 830.0, 270.0), (0.0, -60.0, 130.0), 0.86),
          (P205 - 0.5, (130.0, 860.0, 290.0), (110.0, -40.0, 110.0), 0.86),
          (R31 + 0.6, (180.0, 880.0, 300.0), (170.0, -40.0, 110.0), 0.86),
          (OTHER - 0.2, (175.0, 882.0, 300.0), (165.0, -40.0, 110.0), 0.86),
          (EVEN - 0.3, (-120.0, 800.0, 290.0), (-160.0, -60.0, 150.0), 0.90),
          (EVEN - 0.27, (-10.0, 720.0, 370.0), (10.0, -320.0, 170.0), 0.90)]
    # the stacks (cut on "Even"), held, a slow push
    k += [(Y25A + 0.5, (0.0, 680.0, 350.0), (10.0, -320.0, 170.0), 0.92),
          (CAMEBACK - 0.62, (0.0, 678.0, 349.0), (10.0, -320.0, 170.0), 0.92)]
    # cut back to the walls: the payment wall comes back
    k += [(CAMEBACK - 0.6, (90.0, 820.0, 270.0), (60.0, -60.0, 130.0), 0.86),
          (HOME - 0.05, (100.0, 812.0, 272.0), (70.0, -60.0, 130.0), 0.87)]
    # cut: the same homes resold, and the rates, low; a drift right to the rates
    k += [(HOME - 0.02, (-80.0, 900.0, 380.0), (-80.0, -140.0, 150.0), 0.86),
          (I2025 + 0.4, (-40.0, 880.0, 390.0), (-40.0, -140.0, 160.0), 0.86),
          (RATES - 0.2, (60.0, 900.0, 400.0), (60.0, -140.0, 160.0), 0.84),
          (SAMELOAN - 0.05, (90.0, 890.0, 400.0), (90.0, -140.0, 160.0), 0.85)]
    # cut: the two coupons from above
    k += [(SAMELOAN - 0.02, (0.0, 330.0, 960.0), (0.0, -20.0, 0.0), 0.86),
          (P41 + 1.0, (0.0, 300.0, 900.0), (0.0, -20.0, 0.0), 0.88),
          (PEAKED - 1.6, (0.0, 298.0, 898.0), (0.0, -20.0, 0.0), 0.88)]
    # cut: the clock
    k += [(PEAKED - 1.57, (-240.0, 480.0, 860.0), (40.0, -20.0, 0.0), 0.78),
          (RELIEF + 0.6, (-200.0, 470.0, 820.0), (40.0, -20.0, 0.0), 0.80),
          (CHEAP - 0.05, (-199.0, 469.0, 819.0), (40.0, -20.0, 0.0), 0.80)]
    # cut: night, the sheet of houses, high and oblique; a slow descent
    k += [(CHEAP - 0.02, (0.0, 580.0, 900.0), (0.0, -50.0, 0.0), 0.84),
          (DID + 0.5, (0.0, 550.0, 850.0), (0.0, -50.0, 0.0), 0.86),
          (R61 + 1.0, (100.0, 540.0, 830.0), (90.0, -50.0, 0.0), 0.86),
          (TRADE - 0.05, (101.0, 539.0, 829.0), (90.0, -50.0, 0.0), 0.86)]
    # cut: lock-in, a street of standing houses, low; across to the one flag as the buyers come
    k += [(TRADE - 0.02, (-200.0, 820.0, 260.0), (-220.0, -60.0, 90.0), 0.88),
          (LOCKIN + 0.4, (-150.0, 830.0, 270.0), (-170.0, -60.0, 90.0), 0.88),
          (FEWER - 0.3, (0.0, 900.0, 300.0), (0.0, -60.0, 90.0), 0.84),
          (LISTINGS + 0.6, (170.0, 860.0, 290.0), (170.0, -40.0, 80.0), 0.88),
          (GAP - 0.4, (20.0, 900.0, 480.0), (10.0, 60.0, 40.0), 0.84),
          (LOOSEN - 0.05, (15.0, 895.0, 478.0), (10.0, 60.0, 40.0), 0.84)]
    # cut: night again, the same sheet
    k += [(LOOSEN - 0.02, (0.0, 550.0, 850.0), (0.0, -50.0, 0.0), 0.86),
          (FIVE + 0.6, (40.0, 520.0, 820.0), (40.0, -40.0, 0.0), 0.87),
          (TOGET - 0.05, (41.0, 519.0, 819.0), (40.0, -40.0, 0.0), 0.87)]
    # cut: the roads back to 2020, from NOW; up and back as the distance is named; then the card
    k += [(TOGET - 0.02, (0.0, 880.0, 560.0), (0.0, 30.0, 40.0), 0.84),
          (HIGHER + 0.5, (0.0, 850.0, 600.0), (0.0, 30.0, 40.0), 0.84),
          (MEASURE - 0.2, (0.0, 830.0, 640.0), (0.0, 20.0, 30.0), 0.84),
          (NOW + 0.3, (0.0, 980.0, 900.0), (0.0, -60.0, 0.0), 0.84),
          (CARD4 + 0.4, (0.0, 600.0, 620.0), (0.0, 40.0, 0.0), 0.86),
          (T1, (0.0, 590.0, 610.0), (0.0, 40.0, 0.0), 0.86)]
    return k


class Scene(Stage):
    RANGE = (T0, T1)
    KEYS = _cams()

    def __init__(self, W=1920, H=1080):
        super().__init__(W, H)
        T = self.two
        self.tabs = [
            # the walls
            self.tab(T('MONEY TO GET IN', '', 15.0, 1.0)[:1], (WALL_X['in'], 70.0, 0.0), '2020', T0 - 0.5, T0 + 0.2, lean=28.0, paper=True, gone=EVEN - 0.27),
            self.tab(T('PAYMENT TO STAY IN', '', 15.0, 1.0)[:1], (WALL_X['stay'], 70.0, 0.0), '2020', T0 - 0.5, T0 + 0.2, lean=28.0, paper=True, gone=EVEN - 0.27),
            self.tab(T('ABOUT 20.5%', 'OF INCOME' + DOT + '2020', 36.0, 13.0), (WALL_X['stay'], 130.0, 0.0), '2020', P205 - 0.5, HALF + 0.2, lean=24.0, gone=EVEN - 0.27),
            self.tab(T('ABOUT 3.1%', 'PURCHASE RATE' + DOT + '2021', 32.0, 12.0), (WALL_X['stay'] + 290.0, 20.0, -8.0), '2020', Y21 - 0.3, R31, lean=26.0, gone=EVEN - 0.27),
            # the stacks
            stack_tab(self, 4.9, '2021', STK['2021'][0], STK['2021'][1], Y49 - 0.6, YRS49, CAMEBACK - 0.6, label='ALMOST 4.9 YEARS'),
            stack_tab(self, 4.8, '2025', STK['2025'][0], STK['2025'][1], Y25A - 0.9, Y25A + 0.1, CAMEBACK - 0.6),
            # resold, and rates
            self.tab(T('ABOUT +52%', 'SAME HOMES, RESOLD' + DOT + '2020 TO 2025', 40.0, 13.0), (-90.0, 60.0, 0.0), '2025', P52 - 0.6, P52 + 0.3, lean=30.0, gone=SAMELOAN - 0.02),
            self.tab(T('DOUBLED', 'PURCHASE RATE' + DOT + '2021 TO 2025', 34.0, 13.0), (370.0, 60.0, 0.0), '2025', DOUBLED - 0.5, DOUBLED + 0.25, lean=30.0, gone=SAMELOAN - 0.02),
            # the clock
            self.tab([('PAST 11.5' + DOT + '2022', 46.0, F_CUT, 800, 0.08)], (360.0, 150.0, 0.0), '2025', P115 - 0.5, HALF2 + 0.2, lean=40.0, gone=CHEAP - 0.02),
            self.tab([('9.5' + DOT + '2025', 46.0, F_CUT, 800, 0.08)], (360.0, 275.0, 0.0), '2025', Y25B - 0.3, BETTER, lean=40.0, gone=CHEAP - 0.02),
            # night: shares of mortgages
            self.tab(T('ALMOST 2 IN 3', 'UNDER 4%' + DOT + 'END OF 2021', 34.0, 13.0), (-170.0, 300.0, 0.0), '2020', TWO3 - 0.6, TWO3 + 0.3, lean=34.0, gone=TRADE - 0.02),
            self.tab(T('ABOUT HALF', 'UNDER 4%' + DOT + 'MID-2026', 34.0, 13.0), (170.0, 300.0, 0.0), '2020', MID26 + 0.3, DID, lean=34.0, gone=TRADE - 0.02),
            self.tab(T('ABOUT 6.1%', 'NEW PURCHASE LOANS' + DOT + 'END OF 2025', 30.0, 12.0), (430.0, 140.0, -8.0), '2025', NEWP, R61, lean=30.0, gone=TRADE - 0.02),
            # lock-in
            self.tab(T('3%', 'HIS LOAN', 44.0, 13.0), (OWNER_HOUSE - 110.0, 120.0, 6.0), '2020', P3 - 0.5, P3 + 0.1, lean=26.0, paper=True, gone=GAP - 0.4),
            self.tab(T('6%', 'A NEW LOAN', 44.0, 13.0), (OWNER_HOUSE + 120.0, 120.0, -6.0), '2025', P6 - 0.5, P6 + 0.1, lean=26.0, gone=GAP - 0.4),
            # loosening
            self.tab(T('MORE THAN 1 IN 5', 'AT 6% OR MORE' + DOT + 'NEARLY TRIPLED SINCE 2021', 32.0, 12.0), (170.0, 300.0, 0.0), '2025', TRIPLED - 0.3, FIVE + 0.1, lean=34.0, gone=TOGET - 0.02),
            # the three roads back
            self.tab(T('RATES', 'NEAR 3%', 16.0, 24.0), (-410.0, 90.0, 12.0), '2020', NEAR3 - 0.7, NEAR3 + 0.1, lean=34.0, paper=True, gone=CARD4),
            self.tab(T('PRICES', 'ABOUT 31% LOWER', 16.0, 24.0), (0.0, 90.0, 0.0), '2020', P31 - 0.5, LOWER, lean=34.0, paper=True, gone=CARD4),
            self.tab(T('PAY', 'ABOUT 46% HIGHER', 16.0, 24.0), (410.0, 90.0, -12.0), '2020', P46 - 0.5, HIGHER, lean=34.0, paper=True, gone=CARD4),
        ]

    # ---- light ------------------------------------------------------------------------------------------------------
    def look(self, t):
        if t < CAMEBACK - 0.6:
            return self.look_era('2020', '2020', 0.0)
        if t < CHEAP - 0.02:
            return self.look_era('2020', '2025', ramp(t, CAMEBACK - 0.5, CAMEBACK + 0.6))
        if t < TRADE - 0.02:                       # night
            return self.look_era('2020', '2020', 0.0, dark=0.34)
        if t < LOOSEN - 0.02:                      # dusk on the street
            return self.look_era('2020', '2025', 0.55, dark=0.78)
        if t < TOGET - 0.02:
            return self.look_era('2020', '2025', 0.3 * ramp(t, SHARE6, FIVE), dark=0.34)
        return self.look_era('2025', '2020', ramp(t, MEASURE, NOW + 0.3))

    # ---- on the glass -------------------------------------------------------------------------------------------------
    def flat(self, c, t, through):
        if t < EVEN - 0.27:
            self.flat_walls(c, t, through)
        elif t < CAMEBACK - 0.6:
            for era, (x, y) in STK.items():
                self.gel(c, through, '2025' if era == '2025' else '2020', skia.Rect.MakeLTRB(x - 140, y - 90, x + 140, y + 100), 0.4)
        elif t < HOME - 0.02:
            pass
        elif t < SAMELOAN - 0.02:
            self.flat_resold(c, t, through)
        elif t < PEAKED - 1.57:
            self.flat_coupons(c, t, through)
        elif t < CHEAP - 0.02:
            self.flat_clock(c, t, through)
        elif t < TRADE - 0.02:
            self.flat_night(c, t, through, False)
        elif t < LOOSEN - 0.02:
            self.flat_street(c, t, through)
        elif t < TOGET - 0.02:
            self.flat_night(c, t, through, True)
        else:
            self.flat_roads(c, t, through)
        if t >= CARD4:
            self.chapter_card(c, through, t, CARD4, 'Who barely felt it,', 'and who felt it most?', 'CHAPTER FOUR', at=(0.0, 60.0, -2.0))

    def flat_walls(self, c, t, through):
        a = ramp(t, LOWEST - 0.3, LOWEST + 0.2)
        if a > 0:
            self.card_flat(c, through, WALL_X['stay'] + 10.0, 200.0, -1.5, 330, 56, [('LOWEST SINCE 1972', 21.0, F_LABB, INK['2020'])],
                           seed=201, stock=LEDGER, lift=8 * (1 - a))

    def flat_resold(self, c, t, through):
        for era, (x, y) in IDX.items():
            self.gel(c, through, '2025' if era == '2025' else '2020', skia.Rect.MakeLTRB(x - 40, y - 60, x + 160, y + 80), 0.3)

    def flat_coupons(self, c, t, through):
        a = ramp(t, SAMELOAN - 0.2, SAMELOAN + 0.4)
        self.card_flat(c, through, 0.0, -300.0, 0.0, 640, 96, [('THE SAME LOAN, AT 2025 PRICES', 24.0, F_LABB, INK['ink']),
                                                              ('MONTHLY PRINCIPAL AND INTEREST', 16.0, F_LABB, (90, 80, 70))],
                       seed=231, stock=LEDGER, lift=10 * (1 - a), ledger=True, y0=-12.0)
        base_y, h0, w = 230.0, 260.0, 270.0
        for yr, x, tw in (('2020', COUP['2020'], L2020), ('2025', COUP['2025'], R63B)):
            if t < tw - 0.5:
                continue
            u = eout(clamp((t - (tw - 0.5)) / 0.45), 3.0)
            grow = 1.0 + 0.41 * ss(ramp(t, RAISES - 0.1, RAISES + 1.6)) if yr == '2025' else 1.0
            h = h0 * grow
            y = base_y - h / 2
            rate = '3.3%' if yr == '2020' else '6.3%'
            sub = '2020 AVERAGE RATE' if yr == '2020' else '2025 AVERAGE RATE'

            def ink(c, through, h=h, rate=rate, sub=sub, yr=yr, grow=grow):
                p, _ = self.tp('MONTHLY PAYMENT', 13.0, F_LABB, 'c', 0.14)
                c.save()
                c.translate(0, h / 2 - 22.0)
                c.drawPath(p, self.ink(through, (70, 62, 52), 0.8))
                c.restore()
                p, _ = self.tp(rate, 56.0, F_CUT, 'c', 0.04)
                c.save()
                c.translate(0, h / 2 - 96.0)
                c.drawPath(p, self.ink(through, INK['2025'] if yr == '2025' else INK['2020'], 0.95))
                c.restore()
                p, _ = self.tp(sub, 13.0, F_LABB, 'c', 0.12)
                c.save()
                c.translate(0, h / 2 - 66.0)
                c.drawPath(p, self.ink(through, (70, 62, 52), 0.85))
                c.restore()
                if grow > 1.001:                   # the extra, hatched
                    ex = h - h0
                    top = -h / 2
                    c.save()
                    c.clipRect(skia.Rect.MakeLTRB(-w / 2 + 8, top + 8, w / 2 - 8, top + ex))
                    hp = stroke(skia.Color4f(0, 0, 0, 0.45) if through else _b4(INK['red'], 0.55), 2.0)
                    for k in range(-20, 30):
                        c.drawLine(-w / 2 + k * 18, top, -w / 2 + k * 18 + 120, top + 120, hp)
                    c.restore()
                    c.drawLine(-w / 2 + 8, top + ex, w / 2 - 8, top + ex, stroke(skia.Color4f(0, 0, 0, 0.6) if through else _b4(INK['red'], 0.8), 2.2))
            self.card_flat(c, through, x + 220 * (1 - u), y, 0.0, w, h, (), seed=240 + int(grow * 10), stock=(0.95, 0.93, 0.86),
                           lift=8 * (1 - u), after=ink, shadow=0.4)
        a = ramp(t, P41 - 0.3, P41 + 0.1)
        if a > 0:                                  # the bracket and +41%
            top = base_y - h0 * 1.41
            x = COUP['2025'] + 150.0
            br = stroke(skia.Color4f(0, 0, 0, 0.7 * a) if through else _b4(INK['red'], 0.9 * a), 3.0)
            c.drawLine(x, top, x + 14, top, br)
            c.drawLine(x + 14, top, x + 14, base_y - h0, br)
            c.drawLine(x, base_y - h0, x + 14, base_y - h0, br)
            p, _ = self.tp('+41%', 40.0, F_CUT, 'l', 0.04)
            c.save()
            c.translate(x + 28, (top + base_y - h0) / 2 + 14)
            c.drawPath(p, fill(skia.Color4f(0, 0, 0, 0.7 * a)) if through else craft.ink_paint(_b4(INK['red'], 0.95 * a), 30.0))
            c.restore()

    def clock_years(self, t):
        up = 11.6 * ss(ramp(t, PEAKED - 1.0, HALF2 + 0.2))
        return lerp(up, 9.5, ss(ramp(t, Y25B - 0.2, BETTER)))

    def flat_clock(self, c, t, through):
        ghosts = [(11.6, (0.20, 0.62, 0.60))] if t > Y25B - 0.2 else []
        clock_flat(self, c, t, through, self.clock_years(t), '2025', ghosts)
        a = ramp(t, Y23 - 0.4, Y23 + 0.1)
        if a > 0:
            self.card_flat(c, through, -300.0, -270.0, 1.0, 420, 60, [('PAYMENT SHARE PEAKED: 2023', 21.0, F_LABB, INK['2025'])],
                           seed=251, stock=LEDGER, lift=8 * (1 - a))

    def night_counts(self, t):
        lit = 65.0 * ss(ramp(t, END21, TWO3 + 0.3))
        lit = lerp(lit, 50.0, ss(ramp(t, MID26 + 0.2, HALF3 + 0.3)))
        return lit

    def flat_night(self, c, t, through, loosening):
        if not loosening:
            lit, teal = self.night_counts(t), 0.0
            head = [('EACH HOUSE: ONE IN A HUNDRED MORTGAGES', 20.0, F_LABB, (236, 226, 204)), ('WARM WINDOW: A RATE UNDER 4%', 20.0, F_LABB, (250, 214, 140))]
        else:
            lit = 50.0
            teal = lerp(8.0, 22.0, ss(ramp(t, TRIPLED - 0.3, FIVE)))
            teal *= ramp(t, SHARE6 - 0.5, SHARE6 + 0.2)
            head = [('EACH HOUSE: ONE IN A HUNDRED MORTGAGES', 20.0, F_LABB, (236, 226, 204)), ('TEAL WINDOW: A RATE OF 6% OR MORE', 20.0, F_LABB, (110, 220, 210))]
        town(self, c, through, TOWN[0], TOWN[1], 10, 10, lit, '2020', teal)
        # the key, on a dark card above the sheet (lit from the lamp only through its letters)
        r = craft.rect_path(-330, -402, 330, -316)
        craft.paper(c, self.kit, r, through, (_e(0.02), _e(0.02), _e(0.02)) if through else (0.10, 0.11, 0.14), tile=260, grain=0.4, seed=261, shadow=0.4)
        y = -368.0
        for s, cap, font, rgb in head:
            p, _ = self.tp(s, cap, font, 'c', 0.08)
            c.save()
            c.translate(0, y)
            c.drawPath(p, fill(skia.Color4f(*[v / 255.0 * 0.85 for v in rgb], 1.0)) if through else fill(_b4(rgb, 0.95)))
            c.restore()
            y += cap * 1.6

    def flat_street(self, c, t, through):
        a = ramp(t, LOCKIN - 0.3, LOCKIN + 0.1)
        if a > 0:
            self.card_flat(c, through, OWNER_HOUSE + 20.0, 300.0, -2.0, 300, 80, [('LOCK-IN', 40.0, F_CUT, INK['ink'])], seed=271, stock=LEDGER, lift=10 * (1 - a))
        a = ramp(t, MEASURED - 0.4, MEASURED)
        if a > 0:
            self.card_flat(c, through, -260.0, 230.0, -1.0, 380, 56, [('THE RATE GAP: MEASURED', 19.0, F_LABB, INK['ink'])], seed=272, stock=LEDGER, lift=8 * (1 - a))
        a = ramp(t, INFERRED - 0.6, INFERRED - 0.1)
        if a > 0:
            def dash(c, through, a=a):
                self.dashed(c, through, skia.Rect.MakeLTRB(-232, -30, 232, 30), INK['red'], a, 2.4, (10.0, 7.0))
            self.card_flat(c, through, 210.0, 230.0, 1.0, 470, 66, [('HOMES KEPT OFF THE MARKET: INFERRED', 18.0, F_LABB, INK['red'])],
                           seed=273, stock=LEDGER, lift=8 * (1 - a), after=dash)

    def flat_roads(self, c, t, through):
        # NOW, near; 2020, far; three paper roads between them
        for i, (x, y, d) in enumerate(ROADS):
            a = ramp(t, TOGET - 0.4 + 0.25 * i, TOGET + 0.2 + 0.25 * i)
            if a <= 0:
                continue
            L = 560.0 if i == 1 else 600.0

            def ink(c, through, L=L):
                dp = stroke(skia.Color4f(0, 0, 0, 0.35) if through else _b4((236, 226, 204), 0.9), 3.0)
                dp.setPathEffect(skia.DashPathEffect.Make([22.0, 18.0], 0))
                c.drawLine(0, -L / 2 + 20, 0, L / 2 - 20, dp)
            self.card_flat(c, through, x * a, y, d, 120, L * a, (), seed=281 + i, stock=(0.40, 0.38, 0.36), after=ink, shadow=0.35)
        a = ramp(t, WORKER - 0.3, WORKER + 0.3)
        self.card_flat(c, through, 0.0, -330.0, 0.0, 300, 150, [('2020', 64.0, F_CUT, INK['2020']), ('A MEDIAN FULL-TIME WORKER\u2019S', 12.0, F_LABB, INK['ink']),
                                                              ('PAYMENT SHARE', 12.0, F_LABB, INK['ink'])],
                       seed=291, stock=CARD, lift=8 * (1 - a), y0=-14.0)
        self.card_flat(c, through, 0.0, 330.0, 0.0, 220, 90, [('NOW', 48.0, F_CUT, INK['2025'])], seed=292, stock=CARD, y0=8.0)
        for i, tw in enumerate((LOWER - 0.6, HIGHER - 0.8)):
            a = ramp(t, tw - 0.2, tw + 0.1)
            if a > 0:
                x = -215.0 if i == 0 else 215.0
                p, _ = self.tp('OR', 26.0, F_LABB, 'c', 0.2)
                c.save()
                c.translate(x, 95.0)
                c.drawPath(p, self.ink(through, (60, 56, 52), 0.85 * a))
                c.restore()
        if t > FORECAST - 0.05:                   # what the stamp printed
            a = clamp((t - (FORECAST - 0.05)) / 0.08)
            p, _ = self.tp('NOT A FORECAST', 46.0, F_CUT, 'c', 0.08)
            c.save()
            c.translate(0.0, 222.0)
            c.rotate(-5.0)
            c.drawRect(skia.Rect.MakeLTRB(-220, -50, 220, 16), stroke(skia.Color4f(0, 0, 0, 0.6 * a) if through else _b4(INK['red'], 0.85 * a), 3.0))
            c.drawPath(p, fill(skia.Color4f(0, 0, 0, 0.7 * a)) if through else craft.ink_paint(_b4(INK['red'], 0.92 * a), 34.0))
            c.restore()

    # ---- standing ------------------------------------------------------------------------------------------------------
    def items(self, cam, t):
        out = [tb.item(cam, t) for tb in self.tabs]
        if t < EVEN - 0.27 or CAMEBACK - 0.6 <= t < HOME - 0.02:
            out += self.walls(cam, t)
        elif t < CAMEBACK - 0.6:
            out.append(heading(self, cam, 10.0, -500.0, 1.0))
            for i, (era, yrs, land) in enumerate((('2021', 4.9, YRS49), ('2025', 4.8, Y25A + 0.1))):
                x, y = STK[era]
                out += self.stack(cam, x, y, yrs, land, t, seed=31 + i)
        elif t < SAMELOAN - 0.02:
            out += self.resold(cam, t)
        elif PEAKED - 1.57 <= t < CHEAP - 0.02:
            out.append(self.ck.clock_item(cam, 100.0))
        elif TRADE - 0.02 <= t < LOOSEN - 0.02:
            out += self.street(cam, t)
        elif t >= TOGET - 0.02 and NONE - 0.2 < t < MEASURE + 0.5:
            out.append(self.stamp(cam, t))
        return out

    def walls(self, cam, t):
        out = []
        if t < CAMEBACK - 0.6:
            h_stay = lerp(28.0, 20.5, ss(ramp(t, DROPPED - 0.5, DROPPED + 0.9))) * 6.8
            era = '2020'
        else:
            h_stay = lerp(20.5, 28.0, ss(ramp(t, CAMEBACK - 0.2, CAMEBACK + 1.0))) * 6.8
            era = '2025'
        out.append(wall_item(self, cam, WALL_X['in'], WALL_Y, 240.0, 9.5 * 30.0, era))
        out.append(wall_item(self, cam, WALL_X['stay'], WALL_Y, 240.0, h_stay, era))
        return out

    def resold(self, cam, t):
        out = [self.house(cam, -430.0, -120.0, 190.0)]
        # the index: 2020 = 100 (2.4 mm a point), 2025 rises 52% higher
        a = eout(clamp((t - (INDEX - 0.2)) / 0.6), 3.0)
        g = ss(ramp(t, P52 - 0.3, I2025 + 0.4))
        if a > 0:
            out.append(self.bar(cam, IDX['2020'][0], IDX['2020'][1], 0.0, 120.0, 240.0 * a, alb((200, 200, 204)), label='2020', cap=22.0))
            out.append(self.bar(cam, IDX['2025'][0], IDX['2025'][1], 0.0, 120.0, 240.0 * a * (1.0 + 0.52 * g), alb(INK['2025']), label='+52%' if g > 0.6 else None, cap=24.0))
        # the rate: 3.1 (2021) to 6.3 (2025), 40 mm a point
        r1 = eout(clamp((t - (RATES - 0.3)) / 0.5), 3.0)
        r2 = ss(ramp(t, DOUBLED - 0.1, R63 + 0.2))
        if r1 > 0:
            out.append(self.bar(cam, RT['2021'][0], RT['2021'][1], 0.0, 120.0, 3.1 * 40.0 * r1, alb((200, 200, 204)), label='3.1%', cap=22.0))
        if r2 > 0:
            out.append(self.bar(cam, RT['2025'][0], RT['2025'][1], 0.0, 120.0, lerp(3.1, 6.3, r2) * 40.0, alb(INK['2025']), label='6.3%' if r2 > 0.7 else None, cap=24.0))
        return out

    def street(self, cam, t):
        out = []
        for i, x in enumerate(HOUSES):
            out.append(self.house(cam, x, -150.0, 150.0, albedo=(0.80, 0.78, 0.74) if x != SALE_HOUSE else (0.86, 0.82, 0.74)))
        # the owner by his house: he takes a step back toward it as he decides to stay
        back = ss(ramp(t, STAYPUT - 0.2, STAYPUT + 0.8))
        out.append(self.buyer(cam, OWNER_HOUSE + 10.0, 40.0 - 60.0 * back, 0.0, 170.0, 0.0, 1))
        # one flag for sale
        if t > FEWER - 0.2:
            z = 120.0 * (1 - eout(clamp((t - (FEWER - 0.2)) / 0.35), 2.0))
            out.append(self.flag(cam, SALE_HOUSE + 70.0, -60.0, z))
        # buyers come and crowd the one listing
        for k in range(4):
            tk = BUYERS - 0.4 + 0.25 * k
            if t < tk:
                continue
            u = ss(clamp((t - tk) / 1.6))
            x = lerp(720.0 + 60 * k, SALE_HOUSE - 60.0 + 50.0 * k, u)
            y = 60.0 + 30.0 * (k % 2)
            out.append(self.buyer(cam, x, y, -10.0 + 7 * k, 150.0 - 8 * (k % 2), 0.0, k + 2, press=ss(ramp(t, LISTINGS, LISTINGS + 0.8))))
        return out

    def stamp(self, cam, t):
        # the stamp comes down once on "forecast" and lifts away as the distance is named
        t0 = NONE - 0.2
        if t < FORECAST - 0.05:
            lift = 160.0 * (1 - ss(clamp((t - t0) / (FORECAST - 0.05 - t0))))
        else:
            lift = 160.0 * ss(clamp((t - (FORECAST + 0.15)) / 0.6))
        return craft.stamp_item(cam, 0.0, 205.0, lift, -5.0, 2.0)
