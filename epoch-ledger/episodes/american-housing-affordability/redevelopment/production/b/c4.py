"""Chapter 4, who felt it (550.69 to 648.19 s), on the low table.

    550.69  two paychecks slide in by a paper couple; Census counts by number of earners from 1987
    559.77  two-earner stacks: about 2.9 years of income in 1987, and still 2.9 in 2025
    571.22  their clock: 5.7 to 5.9 years
    579.65  their payment on a sheet of a hundred: about 14% (2021) to 17.5% (2025)
    591.31  one earner, alone: 4.8 years (1987) to 5.8 (2025), beside the couple's level stacks; a clock of 11.5 years
    606.36  under 35: two boards of a hundred hooks; a key for each household that owns its home: about 41 (1982), 37 (2025)
    620.45  four Census regions as paper tiles: every stack about 3 to 3.5 years in 1975; by 2025, 4.5, 4.5, 5.5, nearly 8
            (the Northeast's figure less precise)
    644.81  the next question on a card
"""
import math

import numpy as np
import skia

from stage import (Stage, wt, ramp, ss, eout, ein, clamp, lerp, F_CUT, F_FIG, F_LABB, DOT, INK, GEL, CARD, LEDGER,
                   fill, stroke, lin4, _e, _b4, craft, LT, alb, clock_flat, heading, stack_tab, stack_seq)

T0, T1 = 550.69, 648.19
# ---- times from the locked narration ----------------------------------------------------------------------------------
TWOPAY = wt('two', 551.9)
CENSUS = wt('Census', 553.5)
Y87 = wt('1987.', 556.9)
THATYEAR = wt('That', 559.6)
P29 = wt('2.9', 564.5)
YRS29 = wt('years', 565.5)
IN25 = wt('2025,', 567.4)
DID = wt('did.', 570)
CLOCK = wt('clock', 571.3)
C57 = wt('5.7', 572.3)
C59 = wt('5.9.', 574.3)
MONTHLY = wt('monthly', 579.7)
P14 = wt('14%', 583)
Y21 = wt('2021', 585)
P175 = wt('17,', 586.6)
HALF = wt('half', 588.1)
Y25P = wt('2025.', 588.7)
ONE = wt('Households', 591.2)
P48 = wt('4.8', 594.5)
YRS48 = wt('years', 595.5)
P58 = wt('5.8', 599.2)
Y25O = wt('2025,', 600.7)
CLK11 = wt('11', 603.9)
HALF11 = wt('half', 604.8)
AMONG = wt('Among', 606.3)
UNDER35 = wt('35,', 608.3)
P41 = wt('41%', 611.6)
Y82 = wt('1982,', 613.3)
P37 = wt('37%', 615.9)
Y25K = wt('2025.', 617.6)
WHERE = wt('Where', 620.4)
Y75 = wt('1975,', 623.3)
EVERY = wt('every', 625.4)
HALF35 = wt('half', 628.6)
BY25 = wt('2025,', 632.2)
FOUR = wt('four', 634.6)
MIDWEST = wt('Midwest', 635.7)
SOUTH = wt('South,', 636.4)
FIVE = wt('five', 637.4)
WEST = wt('West,', 638.5)
NEARLY = wt('nearly', 639.4)
EIGHT = wt('eight', 639.6)
NORTHEAST = wt('Northeast,', 640.4)
FEW = wt('few', 641.5)
PRECISE = wt('precise.', 644.2)
CARD5 = 644.81

# ---- places on the glass (mm) ---------------------------------------------------------------------------------------
STK = {'two87': (-330.0, -280.0), 'two25': (-110.0, -280.0), 'one87': (190.0, -280.0), 'one25': (410.0, -280.0)}
COUPLE = (-560.0, -200.0)
SINGLE = (620.0, -200.0)
BOARDS = {'1982': (-250.0, -10.0), '2025': (250.0, -10.0)}
KCELL = 40.0
REG = {'WEST': (-470.0, -40.0), 'MIDWEST': (-110.0, -170.0), 'SOUTH': (130.0, 170.0), 'NORTHEAST': (380.0, -120.0)}
REG25 = {'WEST': (5.5, FIVE, WEST), 'MIDWEST': (4.5, FOUR, MIDWEST), 'SOUTH': (4.5, FOUR + 0.25, SOUTH), 'NORTHEAST': (7.8, NEARLY, NORTHEAST)}
REG_LABEL = {'WEST': 'ABOUT 5.5', 'MIDWEST': 'ABOUT 4.5', 'SOUTH': 'ABOUT 4.5', 'NORTHEAST': 'NEARLY 8'}


def _cams():
    k = []
    # the two paychecks and the couple, close; then back to their stacks
    k += [(T0, (-420.0, 800.0, 520.0), (-400.0, 60.0, 80.0), 0.90),
          (CENSUS + 0.4, (-380.0, 840.0, 560.0), (-360.0, 120.0, 60.0), 0.90),
          (THATYEAR - 0.63, (-405.0, 842.0, 562.0), (-385.0, 122.0, 60.0), 0.90),
          # cut on the new sentence: their stacks (the cards stay with the paycheck shot)
          (THATYEAR - 0.6, (-300.0, 700.0, 380.0), (-260.0, -280.0, 150.0), 0.92),
          (DID + 0.6, (-260.0, 680.0, 370.0), (-230.0, -290.0, 150.0), 0.94),
          (CLOCK - 0.25, (-258.0, 678.0, 369.0), (-230.0, -290.0, 150.0), 0.94)]
    # cut: their clock from above
    k += [(CLOCK - 0.22, (-240.0, 480.0, 860.0), (40.0, -20.0, 0.0), 0.78),
          (MONTHLY - 0.4, (-200.0, 470.0, 820.0), (40.0, -20.0, 0.0), 0.80),
          (MONTHLY - 0.37, (30.0, 600.0, 700.0), (10.0, 20.0, 0.0), 0.86)]
    # the sheet of a hundred for their payment
    k += [(Y25P + 0.6, (20.0, 580.0, 670.0), (10.0, 20.0, 0.0), 0.88),
          (ONE - 0.25, (19.0, 579.0, 669.0), (10.0, 20.0, 0.0), 0.88)]
    # cut: the four stacks, from the couple's to the one earner's
    k += [(ONE - 0.22, (-120.0, 860.0, 470.0), (-60.0, -300.0, 130.0), 0.84),
          (P48 - 0.5, (0.0, 800.0, 440.0), (120.0, -290.0, 150.0), 0.86),
          (Y25O + 0.6, (100.0, 770.0, 425.0), (200.0, -290.0, 150.0), 0.87),
          (HALF11 + 0.8, (95.0, 775.0, 430.0), (200.0, -290.0, 150.0), 0.87),
          (AMONG - 0.05, (94.0, 776.0, 431.0), (200.0, -290.0, 150.0), 0.87)]
    # cut: the two boards of keys
    k += [(AMONG - 0.02, (0.0, 620.0, 800.0), (0.0, 20.0, 0.0), 0.88),
          (Y25K + 1.0, (0.0, 600.0, 780.0), (0.0, 20.0, 0.0), 0.90),
          (WHERE - 0.05, (0.0, 599.0, 779.0), (0.0, 20.0, 0.0), 0.90)]
    # cut: the four regions; a slow arc toward the Northeast
    k += [(WHERE - 0.02, (-60.0, 940.0, 660.0), (-30.0, 0.0, 100.0), 0.74),
          (BY25, (-50.0, 920.0, 640.0), (-30.0, -20.0, 120.0), 0.76),
          (NORTHEAST + 0.5, (100.0, 800.0, 540.0), (70.0, -40.0, 140.0), 0.86),
          (CARD5 - 0.03, (130.0, 795.0, 540.0), (90.0, -40.0, 140.0), 0.86),
          (CARD5, (0.0, 610.0, 630.0), (0.0, 40.0, 0.0), 0.86),
          (CARD5 + 0.4, (0.0, 600.0, 620.0), (0.0, 40.0, 0.0), 0.86),
          (T1, (0.0, 590.0, 610.0), (0.0, 40.0, 0.0), 0.86)]
    return k


class Scene(Stage):
    RANGE = (T0, T1)
    KEYS = _cams()

    def __init__(self, W=1920, H=1080):
        super().__init__(W, H)
        T = self.two
        G1, G2 = CLOCK - 0.22, ONE - 0.22          # stacks leave for the clock, and come back for the one earner
        self.tabs = [
            stack_tab(self, 2.9, '1987', *STK['two87'], P29 - 0.6, YRS29, G1, label='ABOUT 2.9 YEARS'),
            stack_tab(self, 2.9, '2025', *STK['two25'], IN25 - 0.3, DID, G1, label='STILL 2.9'),
            self.tab([('TWO EARNERS', 22.0, F_CUT, 800, 0.08)], (-220.0, -40.0, 0.0), '1987', THATYEAR - 0.3, THATYEAR + 0.6, lean=30.0, paper=True, gone=G1),
            # the clock
            self.tab([('5.7' + DOT + '1987', 46.0, F_CUT, 800, 0.08)], (360.0, 150.0, 0.0), '1987', C57 - 0.5, C57 + 0.2, lean=40.0, gone=MONTHLY - 0.37),
            self.tab([('5.9' + DOT + '2025', 46.0, F_CUT, 800, 0.08)], (360.0, 275.0, 0.0), '2025', C59 - 0.5, C59 + 0.1, lean=40.0, gone=MONTHLY - 0.37),
            # their payment
            self.tab(T('ABOUT 14%', 'OF INCOME' + DOT + '2021', 44.0, 14.0), (-200.0, 300.0, 0.0), '2025', P14 - 0.5, P14 + 0.2, lean=32.0, gone=ONE - 0.22),
            self.tab(T('17.5%', 'OF INCOME' + DOT + '2025', 44.0, 14.0), (200.0, 300.0, 0.0), '2025', P175 - 0.3, HALF + 0.1, lean=32.0, gone=ONE - 0.22),
            # the four stacks again
            stack_tab(self, 2.9, '1987', *STK['two87'], G2 - 0.01, G2, AMONG - 0.02, label='ABOUT 2.9 YEARS'),
            stack_tab(self, 2.9, '2025', *STK['two25'], G2 - 0.01, G2, AMONG - 0.02, label='STILL 2.9'),
            self.tab([('TWO EARNERS', 22.0, F_CUT, 800, 0.08)], (-220.0, -40.0, 0.0), '1987', G2 - 0.01, G2, lean=30.0, paper=True, gone=AMONG - 0.02),
            self.tab([('ONE EARNER', 22.0, F_CUT, 800, 0.08)], (300.0, -40.0, 0.0), '1987', ONE, ONE + 0.9, lean=30.0, paper=True, gone=AMONG - 0.02),
            stack_tab(self, 4.8, '1987', *STK['one87'], P48 - 0.6, YRS48, AMONG - 0.02, label='ABOUT 4.8 YEARS'),
            stack_tab(self, 5.8, '2025', *STK['one25'], P58 - 0.5, Y25O, AMONG - 0.02),
            self.tab(T('11.5 YEARS', 'THEIR DOWN-PAYMENT CLOCK' + DOT + '2025', 30.0, 12.0), (520.0, 20.0, -12.0), '2025', CLK11 - 0.4, HALF11, lean=28.0, gone=AMONG - 0.02),
            # keys
            self.tab(T('ABOUT 41%', 'OWN THEIR HOME' + DOT + '1982', 40.0, 13.0), (BOARDS['1982'][0], 290.0, 0.0), '1981', P41 - 0.5, P41 + 0.2, lean=32.0, gone=WHERE - 0.02),
            self.tab(T('ABOUT 37%', 'OWN THEIR HOME' + DOT + '2025', 40.0, 13.0), (BOARDS['2025'][0], 290.0, 0.0), '2025', P37 - 0.5, P37 + 0.2, lean=32.0, gone=WHERE - 0.02),
            # regions
            self.tab(T('ABOUT 3 TO 3.5 YEARS', 'EVERY REGION' + DOT + '1975', 28.0, 12.0), (-40.0, 300.0, 0.0), '1975', HALF35 - 0.5, HALF35 + 0.1, lean=32.0, paper=True, gone=BY25 + 0.6),
        ]
        for name, (x, y) in REG.items():
            yrs, land, word = REG25[name]
            self.tabs.append(self.tab([(REG_LABEL[name], 22.0, F_CUT, 800, 0.06), (name + DOT + '2025', 11.5, F_LABB, None, 0.10)],
                                      (x + 85.0, y + 100.0, -3.0), '2025', land - 0.4, word, paper=True, gone=CARD5, lean=30.0))

    # ---- light ------------------------------------------------------------------------------------------------------
    def look(self, t):
        if t < CLOCK - 0.22:
            return self.look_era('neutral', '1987', ramp(t, CENSUS, Y87 + 0.4) * (1 - ramp(t, IN25 - 0.2, DID)) + 0.0) if t < IN25 - 0.2 else \
                self.look_era('1987', '2025', ramp(t, IN25 - 0.2, DID))
        if t < ONE - 0.22:
            return self.look_era('2025', '2025', 0.0)
        if t < AMONG - 0.02:
            return self.look_era('1987', '2025', 0.5 * ramp(t, P58 - 0.4, Y25O))
        if t < WHERE - 0.02:
            return self.look_era('1981', '2025', ramp(t, P37 - 0.4, P37 + 0.4))
        return self.look_era('1975', '2025', ramp(t, BY25 - 0.2, BY25 + 1.2))

    # ---- on the glass -------------------------------------------------------------------------------------------------
    def flat(self, c, t, through):
        if t < CLOCK - 0.22:
            self.flat_paychecks(c, t, through)
            for k, era in (('two87', '1987'), ('two25', '2025')):
                x, y = STK[k]
                self.gel(c, through, era, skia.Rect.MakeLTRB(x - 140, y - 90, x + 140, y + 100), 0.4)
        elif t < MONTHLY - 0.37:
            ghosts = [(5.7, (1.0, 0.56, 0.18))] if t > C59 - 0.3 else []
            y = 5.7 * ss(ramp(t, CLOCK - 0.1, C57 + 0.1))
            y = lerp(y, 5.9, ss(ramp(t, C59 - 0.3, C59 + 0.3)))
            clock_flat(self, c, t, through, y, '2025' if t > C59 - 0.3 else '1987', ghosts)
        elif t < ONE - 0.22:
            n = 14.0 * ss(ramp(t, P14 - 0.6, P14 + 0.3))
            n = lerp(n, 17.5, ss(ramp(t, P175 - 0.3, HALF + 0.2)))
            self.coupons(c, through, 0.0, -20.0, 0.0, 10, 10, n, '2025', cell=(58.0, 38.0))
            self.card_flat(c, through, 0.0, -260.0, 0.0, 620, 84, [('A TWO-EARNER HOUSEHOLD\u2019S YEAR OF INCOME', 19.0, F_LABB, INK['ink']),
                                                                  ('= 100 COUPONS  \u00b7  THEIR PAYMENT, IN COUPONS', 15.0, F_LABB, (90, 80, 70))],
                           seed=401, stock=LEDGER, y0=-8.0)
        elif t < AMONG - 0.02:
            for k, era in (('two87', '1987'), ('two25', '2025'), ('one87', '1987'), ('one25', '2025')):
                x, y = STK[k]
                self.gel(c, through, era, skia.Rect.MakeLTRB(x - 140, y - 90, x + 140, y + 100), 0.4)
        elif t < WHERE - 0.02:
            self.flat_keys(c, t, through)
        elif t < CARD5:
            self.flat_regions(c, t, through)
        if t >= CARD5:
            self.chapter_card(c, through, t, CARD5, 'Who, or what, pushed', 'prices away from pay?', 'CHAPTER FIVE', at=(0.0, 60.0, -2.0))

    def flat_paychecks(self, c, t, through):
        if t >= THATYEAR - 0.6:                                         # they stay with the paycheck shot
            return
        for i in range(2):
            ti = TWOPAY - 0.4 + 0.25 * i
            if t < ti:
                continue
            u = eout(clamp((t - ti) / 0.45), 3.0)
            x, y = -470.0 + 190.0 * i, 140.0 + 10.0 * i

            def ink(c, through, i=i):
                p, _ = self.tp('PAY TO THE ORDER OF', 10.0, F_LABB, 'l', 0.14)
                c.save()
                c.translate(-118, -22)
                c.drawPath(p, self.ink(through, (70, 64, 54), 0.75))
                c.restore()
                c.drawLine(-118, 2, 118, 2, stroke(skia.Color4f(0, 0, 0, 0.4) if through else _b4((70, 64, 54), 0.5), 1.0))
                p, _ = self.tp('EARNER %d' % (i + 1), 15.0, F_CUT, 'l', 0.08)
                c.save()
                c.translate(-118, 30)
                c.drawPath(p, self.ink(through, INK['1987'], 0.9))
                c.restore()
            self.card_flat(c, through, x - 180 * (1 - u), y + 30 * (1 - u), -4.0 + 6 * i, 270, 110,
                           [('PAYCHECK', 16.0, F_LABB, INK['ink'])], seed=411 + i, stock=(0.90, 0.93, 0.86), lift=8 * (1 - u), after=ink, y0=-36.0)
        a = ramp(t, CENSUS - 0.3, CENSUS + 0.3)
        if a > 0:
            self.card_flat(c, through, -360.0, 215.0, -1.0, 470, 64, [('CENSUS: COUNTED BY NUMBER OF EARNERS', 15.0, F_LABB, INK['ink']),
                                                                    ('FROM 1987', 15.0, F_LABB, INK['1987'])],
                           seed=421, stock=LEDGER, lift=8 * (1 - a), y0=-6.0)

    def flat_keys(self, c, t, through):
        a = ramp(t, AMONG - 0.2, AMONG + 0.5)
        self.card_flat(c, through, 0.0, -290.0, 0.0, 700, 84, [('100 HOUSEHOLDS HEADED BY SOMEONE UNDER 35', 19.0, F_LABB, INK['ink']),
                                                              ('A KEY ON A HOOK: THEY OWN THEIR HOME', 15.0, F_LABB, (90, 80, 70))],
                       seed=431, stock=LEDGER, lift=8 * (1 - a), y0=-8.0)
        n82 = 41.0 * ss(ramp(t, P41 - 1.4, P41 + 0.2))
        n25 = 37.0 * ss(ramp(t, P37 - 1.2, P37 + 0.2))
        self.keyboard(c, through, *BOARDS['1982'], n82, '1981', '1982', seed=441)
        self.keyboard(c, through, *BOARDS['2025'], n25, '2025', '2025', seed=442)

    def keyboard(self, c, through, x, y, n, era, year, seed=0):
        """A board of a hundred hooks; a key hangs on the first n (row by row), each dropping onto its hook."""
        w = 10 * KCELL
        r = craft.rect_path(x - w / 2 - 16, y - w / 2 - 16, x + w / 2 + 16, y + w / 2 + 16)
        craft.paper(c, self.kit, r, through, (_e(0.34), _e(0.31), _e(0.26)) if through else (0.86, 0.80, 0.68), tile=280, grain=0.5, seed=seed, shadow=0.4)
        self.gel(c, through, era, skia.Rect.MakeLTRB(x - w / 2, y - w / 2, x + w / 2, y + w / 2), 0.35, blur=40.0, oval=False)
        hook = fill(skia.Color4f(0, 0, 0, 0.8)) if through else fill(_b4((60, 54, 46), 0.9))
        nf = int(math.floor(n + 1e-6))
        fr = n - nf
        keys = skia.Path()
        for k in range(100):
            i, j = k % 10, k // 10
            cx, cy = x - w / 2 + (i + 0.5) * KCELL, y - w / 2 + (j + 0.5) * KCELL - 10.0
            c.drawCircle(cx, cy, 2.2, hook)
            if k < nf or (k == nf and fr > 0.05):
                d = 0.0 if k < nf else 14.0 * (1 - fr)
                kp = skia.Path()
                kp.addCircle(cx, cy + 7.0 - d, 7.5)
                kp.addCircle(cx, cy + 4.0 - d, 2.4)
                kp.addRect(skia.Rect.MakeLTRB(cx - 2.4, cy + 13.5 - d, cx + 2.4, cy + 33.0 - d))
                kp.addRect(skia.Rect.MakeLTRB(cx + 2.4, cy + 24.0 - d, cx + 7.0, cy + 27.5 - d))
                kp.addRect(skia.Rect.MakeLTRB(cx + 2.4, cy + 29.5 - d, cx + 5.5, cy + 33.0 - d))
                kp.setFillType(skia.PathFillType.kEvenOdd)
                keys.addPath(kp)
        if through:
            c.drawPath(keys, fill(skia.Color4f(0, 0, 0, 0.92)))
        else:
            c.drawPath(keys, fill(skia.Color4f(0.78, 0.60, 0.26, 1.0)))
        p, _ = self.tp(year, 26.0, F_CUT, 'c', 0.08)
        c.save()
        c.translate(x, y + w / 2 + 50.0)
        c.drawPath(p, self.ink(through, INK[era], 0.9))
        c.restore()

    def flat_regions(self, c, t, through):
        for i, (name, (x, y)) in enumerate(REG.items()):
            a = eout(clamp((t - (WHERE - 0.1 + 0.15 * i)) / 0.45), 3.0)
            if a <= 0:
                continue
            w, h = (340.0, 230.0)
            stock = (0.88, 0.84, 0.74)
            ne = name == 'NORTHEAST'

            def ink(c, through, name=name, ne=ne):
                p, _ = self.tp(name, 22.0, F_CUT, 'r' if ne else 'l', 0.08)
                c.save()
                c.translate(w / 2 - 16 if ne else -w / 2 + 16, h / 2 - 16)   # the Northeast's name sits clear of the South stack
                c.drawPath(p, self.ink(through, (60, 54, 46), 0.85))
                c.restore()
                if ne and t > FEW - 0.3:
                    aa = ramp(t, FEW - 0.3, FEW + 0.2)
                    self.dashed(c, through, skia.Rect.MakeLTRB(-w / 2 + 8, -h / 2 + 8, w / 2 - 8, h / 2 - 8), INK['red'], aa, 2.4, (12.0, 8.0))
            self.card_flat(c, through, x, y - 60 * (1 - a), 0.0, w, h, (), seed=451 + i, stock=stock, lift=10 * (1 - a), after=ink, shadow=0.4)
            self.gel(c, through, '2025' if t > BY25 else '1975', skia.Rect.MakeLTRB(x - 40, y - 90, x + 200, y + 70), 0.35)
        a = ramp(t, FEW - 0.2, FEW + 0.3)
        if a > 0:
            x, y = REG['NORTHEAST']
            self.card_flat(c, through, x + 40.0, y + 185.0, 2.0, 320, 50, [('FEW NEW HOMES SELL: LESS PRECISE', 14.0, F_LABB, INK['red'])],
                           seed=461, stock=LEDGER, lift=8 * (1 - a))

    # ---- standing ------------------------------------------------------------------------------------------------------
    def items(self, cam, t):
        out = [tb.item(cam, t) for tb in self.tabs]
        if t < CLOCK - 0.22:
            out.append(heading(self, cam, -220.0, -500.0, eout(clamp((t - (THATYEAR - 0.4)) / 0.6), 2.4)))
            out += stack_seq(self, cam, *STK['two87'], [(2.9, YRS29)], t, seed=41)
            out += stack_seq(self, cam, *STK['two25'], [(2.9, DID)], t, seed=42)
            for k, dx in ((0, -40.0), (1, 40.0)):
                out.append(self.buyer(cam, COUPLE[0] + dx, COUPLE[1] + 60.0, 6.0 - 12 * k, 200.0 - 12 * k, 0.0, k))
        elif t < MONTHLY - 0.37:
            out.append(self.ck.clock_item(cam, 100.0))
        elif ONE - 0.22 <= t < AMONG - 0.02:
            out.append(heading(self, cam, 40.0, -520.0, 1.0))
            out += stack_seq(self, cam, *STK['two87'], [(2.9, 0.0)], t, seed=41)
            out += stack_seq(self, cam, *STK['two25'], [(2.9, 0.0)], t, seed=42)
            out += stack_seq(self, cam, *STK['one87'], [(4.8, YRS48)], t, seed=43)
            out += stack_seq(self, cam, *STK['one25'], [(5.8, Y25O)], t, seed=44)
            for k, dx in ((0, -40.0), (1, 40.0)):
                out.append(self.buyer(cam, COUPLE[0] + dx, COUPLE[1] + 60.0, 6.0 - 12 * k, 200.0 - 12 * k, 0.0, k))
            a = ramp(t, ONE - 0.1, ONE + 0.8)
            out.append(self.buyer(cam, SINGLE[0], SINGLE[1] + 60.0, -8.0, 200.0, 80.0 * (1 - a), 2))
        elif WHERE - 0.02 <= t < CARD5:
            for i, (name, (x, y)) in enumerate(REG.items()):
                yrs, land, word = REG25[name]
                out += stack_seq(self, cam, x + 85.0, y - 20.0, [(3.0, EVERY + 0.15 * i), (yrs, word + 0.1)], t, seed=50 + i)
        return out
