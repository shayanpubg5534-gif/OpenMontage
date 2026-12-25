"""Chapter 2, the money (220.87 to 387.24 s), on the low table in 1981's amber.

    220.87  the money: a year of monthly coupons slides out, each stamped INTEREST; the lender's tabs 14.1 (1981) and
            14.5 (1982); two slips, FIXED and ADJUSTABLE, clipped together: the averages mix both
    239.21  inflation: the 1980 check-out photograph (Library of Congress) as a print on the glass; price stickers
            stuck over one another, 1979, 1980, 1981; MORE THAN 10% A YEAR
    251.55  October 1979: Paul Volcker (photograph of 1983, dated as such) and the Fed's change as a typed legend
            (the release's scan may not be shown)
    263.44  inflation fell fast, rates slowly: two standing bars, the light one drops to 3 (1983), the brass one
            follows late, under 10 (1986)
    274.82  the sheet of one hundred: a year's median income as 100 coupons; 41 lit for the 1981 payment, then 28 for 2025
    294.46  the parents: three sheets side by side, 1970 (19), 1981 (41), 2025 (28), two paper figures by 1981, then
            by 1970, with 1970's advantages as tabs
    323.98  the year they signed: a contract; the stamp prints the year
    328.85  who they were: the lamp lowers; the figures' shadows and an empty dashed place NOT IN THIS MODEL
    340.60  the clock: 7.2 (1981), 9.5 (2025); then two walls before a buyer: the money to get in (the clock's years)
            and the payment to stay in (the share of income); 1981's payment wall is the high one; by 2025, reversed
    370.48  the caution: two rate tapes joined at 2019, a hair out of line; beside 14 against 6 the hair is small
    383.94  the next question on a card
"""
import math

import numpy as np
import skia

from stage import (Stage, wt, win, ramp, ss, eout, ein, clamp, lerp, mix3, F_CUT, F_FIG, F_LABB, DOT, INK, GEL, CARD, LEDGER,
                   P_CHECKOUT, P_VOLCKER, fill, stroke, soft, lin4, _e, _b4, craft, LT)

T0, T1 = 220.87, 387.24
# ---- times from the locked narration ----------------------------------------------------------------------------------
MONEY = wt('money.', 222.0)
Y81 = wt('1981,', 223.5)
R141 = wt('14.1%,', 225)
R145 = wt('fourteen', 229)
Y82 = wt('1982:', 232)
MIX = wt('mix', 234)
INFL = wt('inflation.', 239)
P10 = wt('10%', 242)
Y79 = wt('1979', 244)
OCT = wt('October', 251)
FED = wt('Federal', 254)
VOLCKER = wt('Volcker,', 255)
CHANGED = wt('changed', 257)
BRING = wt('bringing', 259)
FELL = wt('fell,', 263)
P3 = wt('3%', 264)
FOLLOWED = wt('followed,', 268)
UNDER10 = wt('10%', 270)
Y86 = wt('1986.', 271)
ILLU = math.ceil(wt('illustration.', 274.5) * 30 - 1e-6) / 30        # a cut lands on a frame, so no frame falls between its two camera keys
DOWN20 = wt('20%', 276)
P41 = wt('41%', 283)
SAME = wt('same', 288)
P28 = wt('28.', 292)
PAR81 = wt('1981,', 295)
PAY81 = wt('payment', 298)
PAR70 = wt('1970,', 307)
UNDER3 = wt('under', 313)
R8 = wt('8%,', 315)
P19 = wt('19%', 318)
LOWEST = wt('lowest', 321)
SIGNED = wt('signed.', 325)
STAMPP = 3.5 / 3.0                                        # the stamp: one print every 1.17 s
STAMP0 = SIGNED - 3.3 + 0.3 * STAMPP                      # when it first touches the paper
WHO = math.ceil(wt('who', 328.8) * 30 - 1e-6) / 30
ACCESS = wt('access', 331)
MODEL = wt('model', 336)
C72 = wt('7.2', 342)
C95 = wt('nine', 346)
WALLS = wt('walls', 350)
GETIN = wt('in,', 353.5)
STAYIN = wt('stay', 354)
HIGHER = wt('higher', 360)
LOWER = wt('lower', 362)
BY25 = wt('2025,', 366)
REV = wt('reversed.', 368)
SERIES = wt('series,', 374)
TENTHS = wt('tenths', 378)
NEXT14 = wt('14%', 380)
SMALL = wt('small.', 383)
CARD3 = 383.94
PHOTO_LIGHT = 2.0

# ---- places on the glass (mm) ---------------------------------------------------------------------------------------
HOUSE = (-600.0, -60.0)
STRIP_Y = 150.0                   # the year of coupons
TAB141 = (-60.0, -170.0, -4.0)
TAB145 = (230.0, -150.0, 4.0)
SLIPS = (470.0, 180.0)
PH_CHECK = (-330.0, -40.0, -2.0, 560.0)
PH_VOL = (150.0, -70.0, 2.5, 290.0)
STICK = (120.0, 160.0)
BARS = {'inf': (-110.0, -120.0), 'rate': (110.0, -120.0)}
SHEETS = {'1970': (-470.0, -40.0), '1981': (0.0, -40.0), '2025': (470.0, -40.0)}
CELL = (40.0, 27.0)
WALL_X = {'in': -200.0, 'stay': 200.0}


def _cams():
    k = []
    # the coupons and the house, low; up to the lender's tabs on "1981"; across to the slips on "mix"
    k += [(T0, (-320.0, 780.0, 560.0), (-250.0, 40.0, 0.0), 0.92),
          (Y81 - 0.5, (-260.0, 760.0, 540.0), (-200.0, 40.0, 0.0), 0.94),
          (R141 - 0.6, (90.0, 560.0, 380.0), (90.0, -150.0, 60.0), 0.92),
          (MIX - 0.8, (110.0, 560.0, 380.0), (110.0, -140.0, 60.0), 0.92),
          (MIX + 0.6, (280.0, 800.0, 560.0), (290.0, 20.0, 40.0), 0.90),      # Dec 22: the two rates stay below the source tag
          (INFL - 0.002, (285.0, 806.0, 562.0), (295.0, 24.0, 40.0), 0.90)]
    # a cut to the photograph on the word "inflation", then a slow drift to the stickers and across to Volcker.
    # Dec 22: camera, pictures, objects and tag all change on this one frame (the camera used to cut 0.22 s early and
    # showed seven frames of the old coupons and house from the photograph's position)
    k += [(INFL - 0.001, (-322.0, 70.0, 700.0), (-322.0, -90.0, 0.0), 0.86),
          (INFL + 1.9, (-300.0, 100.0, 760.0), (-296.0, -58.0, 0.0), 0.86),
          (P10 + 0.1, (-130.0, 390.0, 900.0), (-60.0, 120.0, 0.0), 0.86),
          (Y79 + 2.5, (0.0, 500.0, 900.0), (60.0, 120.0, 0.0), 0.86),
          (OCT - 0.3, (150.0, 430.0, 900.0), (200.0, 20.0, 0.0), 0.86),
          (VOLCKER, (300.0, 330.0, 840.0), (320.0, -40.0, 0.0), 0.88),
          (BRING + 1.5, (310.0, 360.0, 800.0), (320.0, -20.0, 0.0), 0.90),
          (FELL - 0.55, (312.0, 362.0, 798.0), (320.0, -18.0, 0.0), 0.90)]
    # cut: the two bars, low and frontal
    k += [(FELL - 0.52, (0.0, 760.0, 320.0), (0.0, -100.0, 120.0), 0.88),
          (Y86 + 1.4, (0.0, 740.0, 330.0), (0.0, -100.0, 120.0), 0.90),
          (ILLU - 0.002, (0.0, 739.0, 331.0), (0.0, -100.0, 120.0), 0.90)]
    # cut: the sheet of one hundred, low across the glass; then up and back to all three sheets
    k += [(ILLU - 0.001, (40.0, 640.0, 700.0), (20.0, 30.0, 0.0), 0.86),
          (P28 + 0.6, (30.0, 610.0, 680.0), (20.0, 30.0, 0.0), 0.88),
          (PAR81 - 0.3, (0.0, 780.0, 760.0), (0.0, 0.0, 0.0), 0.80),
          (PAR70 - 0.5, (0.0, 770.0, 750.0), (0.0, 0.0, 0.0), 0.81),
          (PAR70 + 1.2, (-325.0, 878.0, 704.0), (-374.0, 66.0, 0.0), 0.88),      # December 25: a step back, so the parents' hat is in the frame
          (LOWEST + 1.2, (-335.0, 868.0, 693.0), (-384.0, 70.0, 0.0), 0.89),
          (SIGNED - 3.5, (-336.0, 867.0, 692.0), (-384.0, 70.0, 0.0), 0.89)]
    # cut: the contract and the stamp
    k += [(SIGNED - 3.47, (0.0, 420.0, 640.0), (0.0, 60.0, 0.0), 0.95),
          (WHO - 0.002, (0.0, 400.0, 600.0), (0.0, 60.0, 0.0), 0.97)]
    # cut: who they were, the lamp lowered
    k += [(WHO - 0.001, (0.0, 760.0, 420.0), (0.0, -60.0, 60.0), 0.92),
          (C72 - 1.6, (0.0, 700.0, 400.0), (0.0, -60.0, 60.0), 0.95)]
    # cut: the clock from above, then the walls
    k += [(C72 - 1.55, (-240.0, 480.0, 860.0), (0.0, -20.0, 0.0), 0.78),
          (WALLS - 0.6, (-200.0, 470.0, 820.0), (0.0, -20.0, 0.0), 0.80),
          (WALLS - 0.56, (20.0, 820.0, 270.0), (-20.0, -60.0, 140.0), 0.86),
          (REV + 1.6, (20.0, 790.0, 280.0), (-20.0, -60.0, 140.0), 0.88),
          (TENTHS - 3.2, (10.0, 785.0, 282.0), (-20.0, -60.0, 140.0), 0.88)]
    # cut: the tapes, close on the join, pulling back to 14 against 6
    k += [(TENTHS - 3.17, (250.0, 470.0, 300.0), (250.0, 160.0, 0.0), 1.00),
          (NEXT14 - 0.4, (240.0, 480.0, 310.0), (250.0, 160.0, 0.0), 1.00),
          (SMALL + 0.3, (0.0, 840.0, 640.0), (0.0, 0.0, 60.0), 0.86),
          (CARD3 + 0.2, (0.0, 600.0, 620.0), (0.0, 40.0, 0.0), 0.86),
          (T1, (0.0, 590.0, 610.0), (0.0, 40.0, 0.0), 0.86)]
    return k


class Scene(Stage):
    RANGE = (T0, T1)
    KEYS = _cams()
    # Dec 21: the contract and its stamp wait for the cut (no flash at 5:24.20). Dec 22: so do the things and the light at
    # every cut with a frame between its keys (the lamp changed color one frame early at 6:15.33).
    HOLD_ITEMS_AT = tuple(a[0] for a, b in zip(KEYS, KEYS[1:]) if 0 < b[0] - a[0] < 0.1)

    def __init__(self, W=1920, H=1080):
        super().__init__(W, H)
        self.tabs = [
            self.tab(self.two('14.1%', 'MORTGAGE RATE' + DOT + '1981', 64.0, 16.0), TAB141, '1981', R141 - 0.7, R141, lean=20.0, gone=INFL),
            self.tab(self.two('14.5%', '1982', 64.0, 16.0), TAB145, '1981', R145 - 0.5, R145, lean=20.0, gone=INFL),
            self.tab(self.two('MORE THAN 10%', 'A YEAR' + DOT + '1979 TO 1981', 44.0, 15.0), (150.0, 330.0, 0.0), '1981', P10 - 0.6, P10, lean=30.0,
                     slide=(OCT - 2.65, OCT - 1.9, 1100.0, 0.0), gone=OCT - 1.85),
            self.tab(self.two('ABOUT 3%', 'INFLATION' + DOT + '1983', 40.0, 14.0), (BARS['inf'][0] - 250.0, BARS['inf'][1] + 40.0, 6.0), '1970', P3 - 0.5, P3, lean=22.0, paper=True, glow=True, gone=ILLU),
            self.tab(self.two('UNDER 10%', 'RATES' + DOT + '1986', 40.0, 14.0), (BARS['rate'][0] + 236.0, BARS['rate'][1] + 40.0, -6.0), '1981', UNDER10 - 0.6, UNDER10, lean=22.0, paper=True, glow=True, gone=ILLU),
            self.tab(self.two('41%', 'OF INCOME' + DOT + '1981', 56.0, 15.0), (390.0, 60.0, -10.0), '1981', P41 - 0.6, P41, lean=26.0, fold=SAME - 0.3,
                     slide=(SAME - 0.3, SAME, 430.0, 0.0), gone=SAME + 0.02),                    # Dec 25: laid down and taken off the table (on its sound), not gone in one frame
            self.tab(self.two('28%', 'OF INCOME' + DOT + '2025', 56.0, 15.0), (390.0, 60.0, -10.0), '2025', P28 - 0.6, P28, lean=26.0, gone=PAR81 - 0.3),
            self.tab([('7.2' + DOT + '1981', 56.0, F_CUT, 800, 0.08)], (330.0, 150.0, 0.0), '1981', C72 - 0.6, C72, lean=40.0, gone=WALLS - 0.56),
            self.tab([('9.5' + DOT + '2025', 56.0, F_CUT, 800, 0.08)], (330.0, 270.0, 0.0), '2025', C95 - 0.6, C95, lean=40.0, gone=WALLS - 0.56),
        ]
        # the three sheets' tabs (parents)
        self.tabs += [
            self.tab(self.two('41%', 'PAYMENT' + DOT + '1981', 48.0, 15.0), (SHEETS['1981'][0], SHEETS['1981'][1] + 250.0, 0.0), '1981', PAR81 - 0.3, PAY81, lean=45.0, known=True, gone=SIGNED - 3.47),
            self.tab(self.two('28%', 'PAYMENT' + DOT + '2025', 48.0, 15.0), (SHEETS['2025'][0], SHEETS['2025'][1] + 250.0, 0.0), '2025', PAR81 - 0.3, PAY81 + 0.25, lean=45.0, known=True, gone=SIGNED - 3.47),
            self.tab(self.two('ABOUT 19%', 'PAYMENT' + DOT + '1970', 48.0, 15.0), (SHEETS['1970'][0], SHEETS['1970'][1] + 250.0, 0.0), '1970', PAR70 - 0.3, P19, lean=45.0, known=True, gone=SIGNED - 3.47),
        ]
        self.adv = [(UNDER3, 'PRICE: UNDER 3 YEARS OF INCOME'), (R8, 'RATE: A LITTLE OVER 8%'), (LOWEST, 'AMONG THE LOWEST IN THIS DATA')]
        self.wall_tabs = [
            self.tab(self.two('7.2 YEARS', 'MONEY TO GET IN' + DOT + '1981', 30.0, 12.0), (WALL_X['in'], 70.0, 0.0), '1981', GETIN - 0.5, GETIN, lean=26.0, gone=BY25, paper=True, glow=True),
            self.tab(self.two('41% OF INCOME', 'PAYMENT TO STAY IN' + DOT + '1981', 30.0, 12.0), (WALL_X['stay'], 70.0, 0.0), '1981', STAYIN - 0.4, STAYIN + 0.2, lean=26.0, gone=BY25, paper=True, glow=True),
            self.tab(self.two('9.5 YEARS', 'MONEY TO GET IN' + DOT + '2025', 30.0, 12.0), (WALL_X['in'], 70.0, 0.0), '2025', BY25, BY25 + 0.45, lean=26.0, gone=TENTHS - 3.17, paper=True, glow=True),
            self.tab(self.two('28% OF INCOME', 'PAYMENT TO STAY IN' + DOT + '2025', 30.0, 12.0), (WALL_X['stay'], 70.0, 0.0), '2025', BY25, BY25 + 0.65, lean=26.0, gone=TENTHS - 3.17, paper=True, glow=True),
        ]

    # ---- light ------------------------------------------------------------------------------------------------------
    def era(self, t):
        if t < ILLU:
            return '1981', '1981', 0.0
        if t < PAR81 - 0.3:                       # the sheet: amber, then teal for 2025
            return '1981', '2025', ramp(t, SAME - 0.4, SAME + 0.4)
        if t < SIGNED - 3.5:
            return '1981', '1970', 0.55 * ramp(t, PAR70 - 0.3, PAR70 + 0.6)
        if t < C72 - 1.55:
            return 'neutral', 'neutral', 0.0
        if t < TENTHS - 3.2:
            return '1981', '2025', ramp(t, C95 - 0.4, C95 + 0.3) * (1 - ramp(t, WALLS - 0.6, WALLS - 0.5)) + ramp(t, BY25 - 0.2, REV + 0.3)
        return 'neutral', '2020', 0.0

    def look(self, t):
        a, b, u = self.era(t)
        dark = 1.0
        if WHO <= t < C72 - 1.55:          # who they were: the lamp lowers
            dark = 1.0 - 0.45 * ramp(t, WHO, ACCESS + 1.0)
        lk = self.look_era(a, b, u, dark=dark)
        if INFL <= t < FELL - 0.5:               # Dec 22: more light from above on the photographs, which stop the lamp
            lk.amb = tuple(v * PHOTO_LIGHT for v in lk.amb)
        return lk

    # ---- on the glass -------------------------------------------------------------------------------------------------
    def flat(self, c, t, through):
        if t < INFL:
            self.flat_money(c, t, through)
        elif t < FELL - 0.5:
            self.flat_records(c, t, through)
        elif t < ILLU:
            pass
        elif t < SIGNED - 3.5:
            self.flat_sheets(c, t, through)
        elif t < WHO:
            self.flat_contract(c, t, through)
        elif t < C72 - 1.55:
            self.flat_who(c, t, through)
        elif t < WALLS - 0.56:
            self.flat_clock(c, t, through)
        elif t < TENTHS - 3.17:
            pass
        else:
            self.flat_tapes(c, t, through)
        if t >= CARD3:
            self.chapter_card(c, through, t, CARD3, 'What happened when', 'borrowing got cheap?', 'CHAPTER THREE', at=(0.0, 60.0, -2.0))

    def flat_money(self, c, t, through):
        # a year of monthly coupons slides out of the coupon book, each stamped INTEREST
        for i in range(12):
            ti = MONEY - 0.9 + 0.11 * i
            if t < ti:
                break
            u = eout(clamp((t - ti) / 0.35), 3.0)
            x = -650.0 + 118.0 * i
            y = STRIP_Y + 3.0 * math.sin(i * 1.7)
            stamped = t > ti + 0.45
            w = self._coupon(c, through, x + 60.0 * (1 - u), y, (i % 3 - 1) * 1.2, i, stamped, t - ti - 0.45)
        # FIXED and ADJUSTABLE slips, slid in and clipped together on "mix"
        if t > MIX - 0.7:
            u = eout(clamp((t - (MIX - 0.7)) / 0.45), 3.0)
            j = eout(clamp((t - (MIX + 0.1)) / 0.4), 3.0)
            x, y = SLIPS
            self.card_flat(c, through, x - 70 + 200 * (1 - u) + 30 * j, y - 40, -6 + 4 * j, 230, 96, [('FIXED', 30.0, F_CUT, INK['ink'])], seed=51, lift=6 * (1 - u))
            self.card_flat(c, through, x + 80 + 260 * (1 - u) - 40 * j, y + 36, 5 - 3 * j, 290, 104, [('ADJUSTABLE', 30.0, F_CUT, INK['ink'])], seed=52, lift=6 * (1 - u), y0=10.0)
            if j > 0.5:
                self.card_flat(c, through, x + 10, y + 124, -1.0, 460, 70, [('AVERAGED TOGETHER', 22.0, F_LABB, INK['1981'])], seed=53,
                               stock=LEDGER, lift=4 * (1 - ramp(j, 0.5, 1.0)))

    def _coupon(self, c, through, x, y, deg, i, stamped, ts_):
        w, h = 108.0, 150.0
        c.save()
        c.translate(x, y)
        c.rotate(deg)
        r = craft.rect_path(-w / 2, -h / 2, w / 2, h / 2)
        craft.paper(c, self.kit, r, through, (_e(0.28), _e(0.26), _e(0.22)) if through else (0.93, 0.90, 0.80), tile=240, grain=0.5, seed=60 + i, shadow=0.35)
        p, _ = self.tp('PAYMENT', 11.0, F_LABB, 'c', 0.12)
        c.save()
        c.translate(0, -h / 2 + 22)
        c.drawPath(p, self.ink(through, (60, 54, 46), 0.8))
        c.restore()
        p, _ = self.tp('MONTH %d' % (i + 1), 10.0, F_LABB, 'c', 0.10)
        c.save()
        c.translate(0, h / 2 - 12)
        c.drawPath(p, self.ink(through, (60, 54, 46), 0.7))
        c.restore()
        if stamped:
            a = clamp(ts_ / 0.10)
            c.save()
            c.rotate(-58.0)
            p, _ = self.tp('INTEREST', 20.0, F_CUT, 'c', 0.10)
            c.translate(0, 6)
            c.drawRect(skia.Rect.MakeLTRB(-62, -20, 62, 7), stroke(skia.Color4f(0, 0, 0, 0.6 * a) if through else _b4(INK['red'], 0.85 * a), 2.0))
            c.drawPath(p, fill(skia.Color4f(0, 0, 0, 0.7 * a)) if through else craft.ink_paint(_b4(INK['red'], 0.9 * a), 30.0))
            c.restore()
        c.restore()
        return w

    def flat_records(self, c, t, through):
        x, y, d, w = PH_CHECK
        h = self.photo(c, through, P_CHECKOUT, x, y, d, w, seed=81)
        self.slip(c, through, x + 70, y + h / 2 + 52, -1.0, ['SHOPPERS IN CHECK-OUT LINES AT A FOOD STORE, MAY 29, 1980',
                                                           'PHOTOGRAPH: WARREN K. LEFFLER  \u00b7  LIBRARY OF CONGRESS'], cap=12.5)
        # price stickers, each year stuck over the last
        for i, yr in enumerate(('1979', '1980', '1981')):
            ti = Y79 - 0.3 + i * 0.9
            if t < ti:
                break
            u = eout(clamp((t - ti) / 0.3), 3.0)
            sx, sy = STICK
            self.card_flat(c, through, sx + 14 * i, sy - 12 * i - 50 * (1 - u), -4 + 4 * i, 170, 96,
                           [('PRICE', 13.0, F_LABB, (70, 60, 50)), (yr, 36.0, F_FIG, INK['red'])], seed=90 + i,
                           stock=(0.98, 0.90 - 0.05 * i, 0.70 - 0.08 * i), lift=8 * (1 - u), shadow=0.3)
        # Volcker, and the Fed's change as a typed legend
        x, y, d, w = PH_VOL
        if t > OCT - 1.6:                  # slides onto the glass from the right, its slip just behind it
            q = 1.0 - eout(clamp((t - (OCT - 1.6)) / 0.42), 3.0)
            q2 = 1.0 - eout(clamp((t - (OCT - 1.54)) / 0.42), 3.0)
            h = self.photo(c, through, P_VOLCKER, x + 760 * q, y - 60 * q, d + 7 * q, w, lift=10 * q, seed=82)
            self.slip(c, through, x + 820 * q2, y + h / 2 + 46 - 40 * q2, 1.5 + 5 * q2, ['PAUL VOLCKER AT THE SENATE BANKING COMMITTEE,', 'FEBRUARY 16, 1983  \u00b7  CHICK HARRITY  \u00b7  LIBRARY OF CONGRESS'], cap=11.0)
        if t > OCT - 0.2:
            u = eout(clamp((t - (OCT - 0.2)) / 0.45), 3.0)
            def under_rule(c, through):          # the typed legend stands below the card's red rule, never on it
                if t > FED - 0.2:
                    self.lines_on(c, [('THE FEDERAL RESERVE CHANGES', 15.0, F_LABB, INK['ink']),
                                      ('HOW IT RUNS MONETARY POLICY', 15.0, F_LABB, INK['ink'])], through, -28.0, gap=1.75)
                if t > BRING - 0.25:
                    self.lines_on(c, [('AIM: BRING INFLATION DOWN', 17.0, F_LABB, INK['red'])], through, 50.0)
            self.card_flat(c, through, 520 + 200 * (1 - u), -60.0, 2.0, 440, 240, [('OCTOBER 1979', 30.0, F_CUT, INK['1981'])], seed=95, stock=LEDGER,
                           lift=8 * (1 - u), ledger=True, after=under_rule)

    def flat_sheets(self, c, t, through):
        if t < PAR81 - 0.3:                      # one sheet, the payment's share torn off in coupons
            lab_a = ramp(t, ILLU - 0.3, ILLU + 0.4)
            n = 0.0
            era = '1981'
            wash = 1.0
            if t < SAME:
                n = 41.0 * ss(ramp(t, DOWN20, P41 + 0.1))
                wash = 1.0 - ss(ramp(t, SAME - 0.32, SAME))          # the color leaves the coupons as 1981's light goes
            else:
                era = '2025'
                n = 28.0 * ss(ramp(t, SAME + 0.4, P28 + 0.1))
            self.coupons(c, through, 0.0, -40.0, 0.0, 10, 10, n, era, cell=(64.0, 40.0), wash=wash)
            self.card_flat(c, through, 0.0, -290.0, 0.0, 600, 70, [('ONE YEAR OF MEDIAN HOUSEHOLD INCOME  =  100 COUPONS', 19.0)], seed=97,
                           stock=LEDGER, lift=10 * (1 - lab_a))
            if t > DOWN20 - 0.3:
                self.card_flat(c, through, 0.0, 235.0, -1.0, 360, 100, [('PRINCIPAL AND INTEREST', 16.0, F_LABB, INK['ink']),
                                                                          ('20% DOWN  \u00b7  30-YEAR LOAN', 16.0, F_LABB, INK['ink'])],
                               seed=98, stock=LEDGER, lift=6 * (1 - ramp(t, DOWN20 - 0.3, DOWN20 + 0.2)))
            return
        # three sheets: 1970, 1981, 2025
        for era, (x, y) in SHEETS.items():
            n = {'1970': 19.0, '1981': 41.0, '2025': 28.0}[era]
            if era == '1970':
                u = ss(ramp(t, PAR70 - 0.3, P19 + 0.1))
                n *= u
            self.coupons(c, through, x, y, 0.0, 10, 10, n, era, cell=CELL)
            self.gel(c, through, era, skia.Rect.MakeLTRB(x - 220, y - 150, x + 220, y + 160), 0.35)
        # 1970's advantages, one at a time (Dec 24: under the 1970 board; they lay under 1981's)
        for i, (tw, txt) in enumerate(self.adv):
            if t < tw - 0.3:
                break
            u = eout(clamp((t - (tw - 0.3)) / 0.35), 3.0)
            self.card_flat(c, through, -452.0 + 120 * (1 - u), 250.0 + 62 * i, -1.0 + i, 512, 52, [(txt, 18.0, F_LABB, (62, 52, 14))],
                           seed=110 + i, stock=LEDGER, lift=8 * (1 - u))

    def flat_contract(self, c, t, through):
        def ink(c, through):
            c.drawLine(-260, 60, 200, 60, stroke(skia.Color4f(0, 0, 0, 0.6) if through else _b4((40, 36, 32), 0.7), 1.6))
            p, _ = self.tp('SIGNED', 13.0, F_LABB, 'l', 0.2)
            c.save()
            c.translate(-260, 84)
            c.drawPath(p, self.ink(through, (40, 36, 32), 0.7))
            c.restore()
            su = ramp(t, SIGNED - 2.4, SIGNED - 0.6)
            if su > 0:
                sp = skia.Path()
                sp.moveTo(-240, 50)
                n = int(120 * su)
                for i in range(1, n):
                    u = i / 120.0
                    sp.lineTo(-240 + 380 * u + 11 * math.cos(u * 2 * math.pi * 6), 50 - 15 * math.sin(u * 2 * math.pi * 6) - 7 * math.sin(u * 2 * math.pi * 1.3))
                pp = stroke(skia.Color4f(0, 0, 0, 0.7) if through else _b4((24, 36, 92), 0.9), 2.4)
                pp.setStrokeCap(skia.Paint.kRound_Cap)
                c.drawPath(sp, pp)
            # the year the stamp prints
            yrs = ('1970', '1981', '2025')
            k = min(2, int((t - STAMP0) / STAMPP))                    # a year changes only while the stamp is down on it
            if t > STAMP0:
                p, _ = self.tp(yrs[k], 44.0, F_CUT, 'c', 0.1)
                c.save()
                c.translate(170, -10)
                c.rotate(-6)
                c.drawPath(p, fill(skia.Color4f(0, 0, 0, 0.7)) if through else craft.ink_paint(_b4((40, 60, 120), 0.9), 30.0))
                c.restore()
        self.card_flat(c, through, 0.0, 60.0, -1.0, 720, 300, [('PURCHASE AGREEMENT', 22.0, F_LABB, INK['ink'])], seed=120, stock=LEDGER,
                       ledger=True, after=ink)

    def flat_who(self, c, t, through):
        a = ramp(t, MODEL - 0.4, MODEL + 0.2)
        if a > 0:
            self.dashed(c, through, skia.Rect.MakeLTRB(-170, -40, 170, 120), (236, 226, 204), a, 3.0, (14.0, 9.0))
            for words, y in (('NOT IN', 30.0), ('THIS MODEL', 76.0)):            # inside the dashes, in ink that reads on the lit glass
                p, _ = self.tp(words, 30.0, F_LABB, 'c', 0.12)
                c.save()
                c.translate(0, y)
                c.drawPath(p, self.ink(through, (52, 44, 38), 0.9 * a))
                c.restore()

    def flat_clock(self, c, t, through):
        kit, b = self.kit, self.ck.b
        if through:
            craft.paper(c, kit, b['disc'], True, (_e(0.62), _e(0.55), _e(0.44)), tile=360, grain=0.55, seed=9, shadow=0.0)
        else:
            craft.paper(c, kit, b['disc'], False, LEDGER, tile=360, grain=0.6, seed=9, shadow=0.0)
        y = self.clock_years(t)
        r = LT.R - 26.0
        box = skia.Rect.MakeLTRB(-r, -r, r, r)

        def wedge(years):
            p = skia.Path()
            p.moveTo(0, 0)
            p.arcTo(box, -90.0, 30.0 * years, False)
            p.close()
            return p
        era = '2025' if t > C95 - 0.1 else '1981'
        if y > 0.01:
            g = wedge(y)
            if through:
                c.drawPath(g, fill(skia.Color4f(*GEL[era], 1.0), skia.BlendMode.kModulate))
            else:
                c.drawPath(g, fill(_b4(INK[era], 0.22)))
        if era == '2025':                        # 1981's 7.2 stays as an amber outline
            gp = wedge(7.2)
            c.drawPath(gp, stroke(skia.Color4f(0.02, 0.01, 0.0, 0.9) if through else skia.Color4f(1.0, 0.50, 0.12, 1.0), 3.4))
        self.ck.years = self.clock_years
        self.ck.dial_print(c, t, through)

    def clock_years(self, t):
        if t < C95 - 0.1:
            return 7.2 * ss(ramp(t, C72 - 1.2, C72 + 0.05))
        return lerp(7.2, 9.5, ss(ramp(t, C95 - 0.1, C95 + 0.7)))

    def flat_tapes(self, c, t, through):
        # two paper tapes joined at 2019: the newer runs a hair higher
        for i, (x0, x1, dy, lab, stock) in enumerate(((-560.0, 250.0, 0.0, 'OLDER FEDERAL SERIES', (0.93, 0.84, 0.56)),
                                                       (250.0, 640.0, -4.0, 'NEWER FEDERAL SERIES', (0.90, 0.88, 0.70)))):
            y = 150.0 + dy

            def ink(c, through, w=x1 - x0, lab=lab):
                for k in range(int(w / 16)):
                    xx = -w / 2 + k * 16
                    c.drawLine(xx, -22, xx, -22 + (10 if k % 5 else 18), stroke(skia.Color4f(0, 0, 0, 0.5) if through else _b4((40, 36, 32), 0.7), 1.0))
                p, _ = self.tp(lab, 13.0, F_LABB, 'c', 0.16)
                c.save()
                c.translate(0, 16)
                c.drawPath(p, self.ink(through, (40, 36, 32), 0.8))
                c.restore()
            self.card_flat(c, through, (x0 + x1) / 2, y, 0.0, x1 - x0, 50, (), seed=130 + i, stock=stock, after=ink, shadow=0.3)
        # the joining tape and its year
        self.card_flat(c, through, 250.0, 148.0, 0.0, 30, 76, (), seed=135, stock=(0.95, 0.94, 0.88), shadow=0.2)
        self.card_flat(c, through, 250.0, 214.0, 0.0, 110, 44, [('2019', 22.0, F_CUT, INK['ink'])], seed=136, stock=LEDGER)
        a = ramp(t, TENTHS - 0.3, TENTHS + 0.2)
        if a > 0:
            # whole in the close frame and clear of the caption
            self.card_flat(c, through, 238.0, 268.0, 1.0, 330, 42, [('NEWER SERIES: A FEW TENTHS HIGHER', 13.5, F_LABB, INK['2025'])],
                           seed=137, stock=LEDGER, y0=5.0, lift=6 * (1 - a))

    # ---- standing ------------------------------------------------------------------------------------------------------
    def items(self, cam, t):
        out = []
        for tb in self.tabs:
            it = tb.item(cam, t)
            if it is not None:
                out.append(it)
        if t < INFL:
            out.append(self.house(cam, HOUSE[0], HOUSE[1], 190.0))
            if t > MIX + 0.4:
                j = eout(clamp((t - (MIX + 0.4)) / 0.15), 2.0)
                out.append(LT.clip_item(cam, SLIPS[0] + 62, SLIPS[1] - 18, drop=30.0 * (1 - j)))
        elif FELL - 0.5 <= t < ILLU:
            out += self.bars(cam, t)
        elif PAR81 - 0.3 <= t < SIGNED - 3.5:
            # two paper figures, the parents: by 1981, then they cross to 1970
            go = ss(ramp(t, PAR70 - 0.2, PAR70 + 1.3))
            for k, dx in ((0, -40.0), (1, 40.0)):
                x = lerp(SHEETS['1981'][0], SHEETS['1970'][0], go) + dx + 150.0
                step = math.sin(math.pi * 2 * 1.6 * t) * 4.0 * math.sin(math.pi * go)
                out.append(self.buyer(cam, x, -215.0 + step, -8.0 + 16 * k, 210.0 - 14 * k, 0.0, k))
        elif SIGNED - 3.5 <= t < WHO:
            out.append(self.stamp(cam, t))
        elif WHO <= t < C72 - 1.55:
            for k, (x, y, d) in enumerate(((-300.0, 40.0, 10.0), (-200.0, -20.0, -6.0), (230.0, -10.0, 8.0), (330.0, 50.0, -4.0))):
                a = ramp(t, ACCESS + 0.5 * k, ACCESS + 0.5 * k + 0.6)
                if a > 0:
                    out.append(self.buyer(cam, x, y, d, 150.0, 80.0 * (1 - a), k + 2))
        elif C72 - 1.55 <= t < WALLS - 0.56:
            out.append(self.ck.clock_item(cam, 100.0))
        elif WALLS - 0.56 <= t < TENTHS - 3.17:
            out += self.walls(cam, t)
        elif t >= TENTHS - 3.17:
            p = ramp(t, NEXT14 - 0.4, NEXT14 + 0.6)
            if p > 0 and t < CARD3:
                # Dec 24: the red bar and its number stood partly above the frame; one shared, smaller scale keeps both whole
                out.append(self.bar(cam, -270.0, -150.0, 0.0, 130.0, 14.0 * 15.0 * ss(p), _alb(INK['1981']), label='14%', cap=36.0))
                out.append(self.bar(cam, -100.0, -150.0, 0.0, 130.0, 6.0 * 15.0 * ss(p), _alb(INK['2025']), label='6%', cap=36.0))
        return out

    def bars(self, cam, t):
        """Inflation falls fast, rates follow slowly (heights: 24 mm a point)."""
        out = []
        u_inf = eout(ramp(t, FELL - 0.1, FELL + 1.4), 3.0)
        u_rate = ss(ramp(t, FOLLOWED + 0.2, Y86 + 0.2))
        h_inf = lerp(10.5, 3.0, u_inf) * 16.0
        h_rate = lerp(14.5, 9.6, u_rate) * 16.0
        out.append(self.bar(cam, BARS['inf'][0], BARS['inf'][1], 0.0, 160.0, h_inf, _alb((210, 170, 90)), label='INFLATION', cap=22.0))
        out.append(self.bar(cam, BARS['rate'][0], BARS['rate'][1], 0.0, 160.0, h_rate, _alb(INK['1981']), label='RATES', cap=22.0))
        return out

    def walls(self, cam, t):
        """Two walls before a buyer: the money to get in (7.2 -> 9.5 years) and the payment to stay in (41 -> 28%)."""
        out = []
        show = eout(clamp((t - (WALLS - 0.3)) / 0.5), 3.0)
        rev = ss(ramp(t, BY25 - 0.1, REV + 0.3))
        h_in = lerp(7.2, 9.5, rev) * 30.0
        h_stay = lerp(41.0, 28.0, rev) * 6.8
        up_in = eout(clamp((t - (WALLS - 0.25)) / 0.7), 3.0)          # both rise on "walls"; their tabs land on their words
        up_stay = eout(clamp((t - (WALLS - 0.05)) / 0.7), 3.0)
        hi = 1.0 + 0.0 * show
        era = '2025' if rev > 0.5 else '1981'
        out.append(self.wall(cam, WALL_X['in'], -60.0, 240.0, h_in * up_in, era, 'IN'))
        out.append(self.wall(cam, WALL_X['stay'], -60.0, 240.0, h_stay * up_stay, era, 'STAY'))
        out.append(self.buyer(cam, -400.0, 130.0, 20.0, 170.0, 80.0 * (1 - show), 0))
        for tb in self.wall_tabs:
            it = tb.item(cam, t)
            if it is not None:
                out.append(it)
        return out

    def wall(self, cam, x, y, w, h, era, word):
        h = max(h, 2.0)
        p = craft.rect_path(0, 0, w, h, 2.0)

        def ink_fn(c, rgb):
            for k in range(int(h / 24.0)):                     # courses of brick drawn on the card
                yy = h - (k + 1) * 24.0
                c.drawLine(0, yy, w, yy, stroke(lin4(*(rgb * 0.55)), 1.0))
                off = 0 if k % 2 else 32.0
                for xx in np.arange(off, w, 64.0):
                    c.drawLine(xx, yy, xx, yy + 24.0, stroke(lin4(*(rgb * 0.55)), 1.0))
        alb = {'1981': (0.62, 0.36, 0.20), '2025': (0.30, 0.48, 0.48)}[era]
        return LT.card_item(cam, self.kit, (x, y), 0.0, w, h, p, alb, lean=0.0, ink_fn=ink_fn)

    def stamp(self, cam, t):
        # the rubber stamp comes down three times, once a year: 1970, 1981, 2025
        # (Dec 25: between two prints it waits, raised, over the year it has printed; it used to drop back in one frame)
        ph = (t - (SIGNED - 3.3)) / STAMPP
        f = ph - math.floor(ph) if ph < 3 else 1.0
        lift = 140.0 * (1 - math.sin(math.pi * clamp(f / 0.6)))
        if t > SIGNED + 0.2:
            lift = 140.0 + 40.0 * ss(ramp(t, SIGNED + 0.2, SIGNED + 0.7))
        return craft.stamp_item(cam, 170.0, 50.0, lift, -6.0, 1.6)


def _alb(rgb255):
    return tuple((v / 255.0) ** 2.2 for v in rgb255)


def _rgbl(rgb255):
    return _alb(rgb255)
