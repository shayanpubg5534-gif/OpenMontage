#!/usr/bin/env python3
"""Section B's score (film 220.87 to 966.5 s, chapters 2 to 6), written in score_a.py's language and played by the same
instruments (MuseScore General through fluidsynth; see score_a.py for the sources and licences).

Key D minor, F major for the warm past. The motifs carry on from the opening and chapter 1:
  the clock   the felt-piano stepping figure, landing on the word of each reading (1970 on C5+F5, 1981 on D5+F5,
              2025 on D5+A5; the readings above 9.5 land on E5+A5, unresolved)
  the wall    a cello climbing by half steps while a wall rises (falling while one drops)
  the door    B-flat major seventh with a raised eleventh, left open: every chapter card, and the door in chapter 6
  the middle  A4, the median
New here: a pizzicato pulse for money moving (rates, prices, investors), two piano voices in thirds for two earners,
the low strings alone for one earner, a celesta for lit things (coupons, windows, keys), and two rising lines for the
two tapes of the last minute (income ten steps, price eighteen) that end held against each other.

Cue times are the chapters' own word times (b/cues_dump.py writes them into obs_<chapter>.json with the rest of what
the picture shows), so the music follows the picture.

    LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib:/dev/shm/pylib \
        python3 score_b.py OBS_DIR OUT_DIR      -> OUT_DIR/score.wav (from 220.87 s), score_<stem>_wet.flac, score_report.json
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score_a as SA               # noqa: E402
import synth                       # noqa: E402

T0B, T1B = 220.87, 966.5
add, swell = SA.add, SA.swell
DOOR = 'Bb2 F3 A3 C4 E4'


def lvl(stem, a, b, v):
    swell(stem, [(a, v), (b, v)])


def pad(a, b, chords, v=38, sw=40, cello=True, cv=36, csw=40):
    """Strings (and the celli's bass) holding a chord at each (t, 'notes', 'bass') until the next, from a to b."""
    for i, (t, notes, bass) in enumerate(chords):
        e = chords[i + 1][0] if i + 1 < len(chords) else b
        add('strings', t, e - t + 0.15, notes, v)
        if cello and bass:
            add('cello', t, e - t + 0.10, bass, cv)
    lvl('strings', a + 0.8, b - 0.6, sw)
    if cello:
        lvl('cello', a + 0.8, b - 0.6, csw)


def rest(t, stems=('strings', 'cello')):
    for s in stems:
        swell(s, [(t, 6)])


def pulse(a, b, chords, beat=0.6, v=32, pat=((0.0, 0, 6), (0.5, 1, 0), (1.5, 2, 2), (2.5, 3, 0), (3.0, 1, -4))):
    """The pizzicato pulse over chords [(t, root, 'tones')]: a bar of four beats per chord step."""
    t = a
    i = 0
    while t < b - 0.2:
        while i + 1 < len(chords) and chords[i + 1][0] <= t + 1e-6:
            i += 1
        root, tones = chords[i][1], chords[i][2].split()
        for off, k, dv in pat:
            tk = t + off * beat
            if tk >= b - 0.1:
                break
            add('pizz', tk, 0.45, root if k == 0 else tones[min(len(tones) - 1, k - 1)], v + dv)
        t += 4 * beat


def door_card(t, v=36):
    """The chapter card: the door chord, unrolled on the harp and held in the strings, left open."""
    add('harp', t, 2.2, 'Bb1 F2 Bb2 F3 A3 C4 E4', 36, roll=0.06)
    add('strings', t, 3.0, DOOR, v)
    add('cello', t, 3.0, 'Bb1', 34)
    add('piano', t + 0.6, 2.2, 'E5', 26)
    swell('strings', [(t - 0.2, 14), (t + 0.8, 48), (t + 2.6, 40), (t + 3.2, 10)])
    swell('cello', [(t - 0.2, 12), (t + 0.8, 40), (t + 3.2, 8)])


def climb(a, b, start, steps, v=38, down=False):
    """The wall: celli by half steps from `start`, evenly from a to b."""
    n0 = SA.n(start)
    for k in range(steps):
        t = a + (b - a) * k / steps
        add('cello', t, (b - a) / steps + 0.1, _name(n0 - k if down else n0 + k), v + (k if not down else -k // 2))


NAMES = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']


def _name(m):
    return NAMES[m % 12] + str(m // 12 - 1)


def chapter2(c):
    T = c['T0']
    # the money (to inflation): rates of 14%, a pulse of money moving, D minor
    pad(T, c['INFL'] - 0.3, [(T, 'D3 A3 F4', 'D2'), (c['R145'], 'D3 Bb3 F4', 'Bb1'), (c['MIX'] - 0.5, 'D3 G3 Bb3', 'G1'), (c['MIX'] + 2.0, 'E3 A3 C#4', 'A1')],
        v=36, sw=34, csw=36)
    swell('strings', [(T - 0.4, 8)])
    swell('pizz', [(0, 80)])
    pulse(T + 0.6, c['INFL'] - 0.2, [(T, 'D3', 'A3 D4 F4'), (c['R145'], 'Bb2', 'F3 Bb3 D4'), (c['MIX'] - 0.5, 'G2', 'D3 G3 Bb3'), (c['MIX'] + 2.0, 'A2', 'E3 A3 C#4')])
    add('piano', c['R141'], 1.4, 'D5 A5', 34)
    add('piano', c['R145'] + 0.6, 1.4, 'E5 A5', 32)
    add('piano', c['MIX'], 1.2, 'F4 A4', 28)
    add('piano', c['MIX'] + 0.5, 1.4, 'G4 Bb4', 28)
    # inflation: prices climbing, sticker over sticker
    pad(c['INFL'] - 0.3, c['OCT'] - 0.2, [(c['INFL'] - 0.3, 'D3 A3 F4', 'D2'), (c['P10'], 'D3 Bb3 G4', 'D2'), (c['Y79'] + 2.0, 'E3 A3 C#4', 'A1')], v=38, sw=38)
    pulse(c['INFL'], c['OCT'] - 0.4, [(c['INFL'], 'D3', 'A3 D4 F4'), (c['P10'], 'D3', 'Bb3 D4 G4'), (c['Y79'] + 2.0, 'A2', 'E3 A3 C#4')], beat=0.5, v=34)
    for k, s in enumerate(('A4', 'Bb4', 'C5', 'D5')):
        add('piano', c['P10'] - 0.2 + 1.1 * k, 0.8, s, 28 + 2 * k)
    # October 1979: the pulse stops; a low pedal; the change
    pad(c['OCT'] - 0.2, c['FELL'] - 0.3, [(c['OCT'] - 0.2, 'D3 A3 D4', 'D2'), (c['CHANGED'], 'D3 F3 Bb3', 'Bb1'), (c['BRING'], 'D3 G3 Bb3', 'G1')], v=40, sw=42, csw=46)
    add('piano', c['VOLCKER'], 2.0, 'D4', 30)
    add('piano', c['CHANGED'], 1.6, 'F4 Bb4', 30)
    # inflation fell fast; rates followed slowly
    pad(c['FELL'] - 0.3, c['ILLU'] - 0.2, [(c['FELL'] - 0.3, 'F3 A3 D4', 'D2'), (c['FOLLOWED'], 'E3 A3 C4', 'A1'), (c['Y86'], 'F3 A3 D4', 'D2')], v=34, sw=34)
    for k, s in enumerate('D5 C5 Bb4 A4 G4 F4 E4 D4'.split()):
        add('piano', c['FELL'] + 0.13 * k, 0.5 if k < 7 else 1.6, s, 34 - k)
    climb(c['FOLLOWED'], c['Y86'] + 0.6, 'A2', 5, v=34, down=True)
    # the sheet of a hundred: lit coupons, F major opening out of D minor
    pad(c['ILLU'] - 0.2, c['PAR81'] - 0.5, [(c['ILLU'] - 0.2, 'F3 C4 A4', 'F2'), (c['P41'], 'D3 A3 F4', 'D2'), (c['SAME'], 'D3 Bb3 F4', 'Bb1'), (c['P28'], 'F3 C4 A4', 'F2')],
        v=34, sw=32, csw=30)
    add('celesta', c['P41'], 1.6, 'A5 C6 F6', 24, roll=0.08)
    add('celesta', c['P28'], 1.4, 'A5 C6', 22, roll=0.08)
    add('piano', c['P41'] + 0.02, 1.6, 'A4', 30)
    # the parents: warm, two voices in thirds; 1970's F major
    pad(c['PAR81'] - 0.5, c['SIGNED'] - 3.6, [(c['PAR81'] - 0.5, 'D3 A3 F4', 'D2'), (c['PAR70'], 'F3 C4 A4', 'F2'), (c['R8'], 'F3 Bb3 D4', 'Bb1'),
                                               (c['P19'], 'F3 C4 A4', 'F2'), (c['LOWEST'], 'E3 G3 C4', 'C2')], v=38, sw=40, csw=36)
    for k, (a, b) in enumerate((('F4', 'A4'), ('G4', 'Bb4'), ('A4', 'C5'), ('G4', 'Bb4'), ('F4', 'A4'))):
        add('piano', c['PAR70'] + 1.4 * k, 1.3, a + ' ' + b, 28 + (k % 2))
    add('piano', c['LOWEST'], 2.0, 'A4', 30)
    # the year they signed: a held chord under the three stamps
    pad(c['SIGNED'] - 3.6, c['WHO'] - 0.2, [(c['SIGNED'] - 3.6, 'F3 C4 A4', 'F2'), (c['SIGNED'] - 1.2, 'D3 F3 Bb3', 'Bb1')], v=32, sw=30)
    # who they were: the lamp lowers; single notes over a pedal; NOT IN THIS MODEL left hanging
    pad(c['WHO'] - 0.2, c['C72'] - 3.2, [(c['WHO'] - 0.2, 'D3 A3', 'D2'), (c['MODEL'], 'D3 G3', 'G1')], v=28, sw=26, csw=30)
    for k, s in enumerate(('A4', 'F4', 'D4', 'E4')):
        add('piano', c['WHO'] + 2.2 * k, 1.8, s, 24)
    add('piano', c['MODEL'], 2.6, 'E4', 26)
    # the clock: 7.2 (1981), 9.5 (2025); then the walls rise
    pad(c['C72'] - 3.2, c['WALLS'] - 0.4, [(c['C72'] - 3.2, 'D3 A3 F4', 'D2'), (c['C95'] - 2.5, 'D3 Bb3 G4', 'D2'), (c['C95'], 'D3 A3 E4', 'D2')], v=36, sw=36)
    SA.clock(c['C72'], ['A4', 'D5', 'F5', 'E5'], 'D5 F5', gap=0.42)
    SA.clock(c['C95'], ['A4', 'D5', 'F5', 'G5', 'A5', 'Bb5'], 'D5 A5', gap=0.34, cel='E6')
    pad(c['WALLS'] - 0.4, c['SERIES'] - 0.4, [(c['WALLS'] - 0.4, 'D3 A3 F4', None), (c['HIGHER'], 'D3 Bb3 F4', None), (c['BY25'], 'D3 G3 Bb3', None),
                                              (c['REV'], 'E3 G3 Bb3 D4', None)], v=36, sw=38, cello=False)
    lvl('cello', c['WALLS'], c['SERIES'] - 0.6, 42)
    climb(c['WALLS'] - 0.2, c['HIGHER'], 'D2', 6, v=36)
    climb(c['BY25'] - 0.4, c['REV'], 'G2', 4, v=36, down=True)
    add('cello', c['REV'], 2.4, 'E2', 36)
    # the caution: quiet
    pad(c['SERIES'] - 0.4, c['CARD3'] - 0.3, [(c['SERIES'] - 0.4, 'D3 A3 F4', 'D2'), (c['NEXT14'], 'D3 A3 E4', 'A1')], v=28, sw=26, csw=26)
    add('piano', c['TENTHS'], 1.4, 'A4', 24)
    add('piano', c['NEXT14'], 1.6, 'D5', 28)
    add('piano', c['SMALL'], 1.6, 'A4', 22)
    rest(c['CARD3'] - 0.25)
    door_card(c['CARD3'])


def chapter3(c):
    T = c['T0']
    # 2020: cheap money; the payment wall drops; lighter, F major and the door's Lydian colour
    rest(T + 0.4)
    pad(T + 0.5, c['OTHER'] - 0.3, [(T + 0.5, 'F3 C4 A4', 'F2'), (c['P205'], 'F3 A3 C4 E4', 'F2'), (c['Y21'], 'Bb2 F3 A3 D4', 'Bb1'), (c['R31'], 'F3 C4 A4', 'F2')],
        v=34, sw=36, csw=30)
    climb(c['DROPPED'] - 0.4, c['P205'] + 0.6, 'A2', 5, v=34, down=True)
    add('celesta', c['R31'], 1.6, 'C6', 26)
    add('piano', c['LOWEST'], 1.6, 'A4', 28)
    # the stacks barely moved: 4.9, 4.8
    pad(c['OTHER'] - 0.3, c['CAMEBACK'] - 0.5, [(c['OTHER'] - 0.3, 'F3 C4 A4', 'F2'), (c['Y49'], 'D3 A3 F4', 'D2'), (c['Y25A'], 'D3 A3 F4', 'D2')], v=34, sw=34)
    add('piano', c['Y49'], 1.4, 'A4 C5', 28)
    add('piano', c['Y25A'], 1.4, 'A4 C5', 26)
    # the wall comes back: D minor, the pulse returns; rates double (an octave)
    pad(c['CAMEBACK'] - 0.5, c['SAMELOAN'] - 0.3, [(c['CAMEBACK'] - 0.5, 'D3 A3 F4', 'D2'), (c['P52'], 'D3 Bb3 F4', 'Bb1'), (c['RATES'], 'E3 A3 C#4', 'A1'),
                                                   (c['R63'], 'D3 A3 F4', 'D2')], v=38, sw=38)
    pulse(c['CAMEBACK'], c['SAMELOAN'] - 0.4, [(c['CAMEBACK'], 'D3', 'A3 D4 F4'), (c['P52'], 'Bb2', 'F3 Bb3 D4'), (c['RATES'], 'A2', 'E3 A3 C#4'),
                                                (c['R63'], 'D3', 'A3 D4 F4')], beat=0.55)
    for k, s in enumerate('D4 F4 A4 D5'.split()):
        add('piano', c['P52'] - 0.6 + 0.2 * k, 0.6 if k < 3 else 1.4, s, 28 + 2 * k)
    add('piano', c['DOUBLED'], 1.0, 'A4', 30)
    add('piano', c['DOUBLED'] + 0.45, 1.6, 'A5', 32)
    # the same loan: two coupons, the second 41% taller
    pad(c['SAMELOAN'] - 0.3, c['PEAKED'] - 0.5, [(c['SAMELOAN'] - 0.3, 'D3 A3 F4', 'D2'), (c['R33'], 'F3 C4 A4', 'F2'), (c['R63B'], 'D3 Bb3 F4', 'Bb1'),
                                                 (c['P41'], 'E3 A3 C#4', 'A1')], v=36, sw=36)
    add('piano', c['R33'], 1.2, 'F4', 28)
    add('piano', c['R63B'], 1.6, 'C5', 32)
    add('strings', c['P41'], 1.8, 'A4 C#5', 34)
    # the clock passes 11.5; 2025 a little lower, 9.5
    pad(c['PEAKED'] - 0.5, c['CHEAP'] - 0.5, [(c['PEAKED'] - 0.5, 'D3 A3 F4', 'D2'), (c['P115'], 'E3 A3 C4', 'A1'), (c['Y25B'], 'D3 A3 F4', 'D2')], v=38, sw=38)
    SA.clock(c['P115'], ['A4', 'D5', 'F5', 'G5', 'A5', 'Bb5', 'C6'], 'E5 A5', gap=0.30, cel='B6')
    SA.clock(c['Y25B'], ['C6', 'Bb5'], 'D5 A5', gap=0.40, cel='E6')
    add('piano', c['RELIEF'], 1.6, 'F4', 22)
    # night: a sheet of houses; warm windows; a celesta for the lit ones
    rest(c['CHEAP'] - 0.4)
    pad(c['CHEAP'] - 0.2, c['TRADE'] - 0.4, [(c['CHEAP'] - 0.2, 'A3 D4 F4', None), (c['MID26'], 'G3 D4 F4', None), (c['NEWP'], 'A3 C#4 E4', None)], v=26, sw=26, cello=False)
    add('harp', c['CHEAP'], 2.0, 'D3 A3 D4 F4 A4', 30, roll=0.12)
    for t, s in ((c['TWO3'], 'A5 D6'), (c['U4'], 'F5'), (c['HALF3'], 'A5'), (c['R61'], 'E5')):
        add('celesta', t, 1.6, s, 22, roll=0.05)
    # lock-in: a held drone; the gap measured, its effect inferred (left unresolved)
    pad(c['TRADE'] - 0.4, c['LOOSEN'] - 0.4, [(c['TRADE'] - 0.4, 'D3 E3 A3', 'A1'), (c['LOCKIN'], 'D3 E3 A3 D4', 'A1'), (c['GAP'], 'D3 G3 A3', 'A1')], v=34, sw=34, csw=40)
    add('piano', c['P3'], 1.0, 'D4', 28)
    add('piano', c['P6'], 1.4, 'D5', 30)
    add('piano', c['LOCKIN'], 2.0, 'D4 E4', 30)
    pulse(c['BUYERS'] - 0.2, c['LISTINGS'] + 1.2, [(c['BUYERS'] - 0.2, 'A2', 'E3 A3 D4')], beat=0.45, v=28)
    add('piano', c['MEASURED'], 1.6, 'A4', 30)
    add('piano', c['INFERRED'], 2.2, 'A4 Bb4', 26)
    # loosening: teal windows multiply, a rising celesta
    pad(c['LOOSEN'] - 0.4, c['TOGET'] - 0.3, [(c['LOOSEN'] - 0.4, 'D3 A3 F4', 'D2'), (c['TRIPLED'], 'F3 C4 A4', 'F2')], v=30, sw=30)
    for k, s in enumerate('D5 E5 F5 A5 C6'.split()):
        add('celesta', c['SHARE6'] + 1.2 * k, 1.2, s, 20 + k)
    # three roads back to 2020: three open chords; none a forecast
    pad(c['TOGET'] - 0.3, c['CARD4'] - 0.3, [(c['TOGET'] - 0.3, 'D3 A3 E4', 'D2'), (c['NEAR3'], 'F3 C4 G4', 'F2'), (c['P31'], 'Bb2 F3 C4', 'Bb1'),
                                            (c['P46'], 'G2 D3 A3', 'G1'), (c['NONE'], 'D3 E3 A3', 'A1')], v=34, sw=34)
    for t, s in ((c['NEAR3'], 'C5 G5'), (c['P31'], 'C5 F5'), (c['P46'], 'D5 A5')):
        add('harp', t, 1.8, s, 32, roll=0.07)
    add('piano', c['NOW'], 1.6, 'A4', 26)
    rest(c['CARD4'] - 0.25)
    door_card(c['CARD4'])


def chapter4(c):
    T = c['T0']
    # two paychecks, the couple: two voices in thirds; their stacks at 2.9, still 2.9
    rest(T + 0.4)
    pad(T + 0.5, c['CLOCK'] - 0.4, [(T + 0.5, 'F3 C4 A4', 'F2'), (c['Y87'], 'F3 Bb3 D4', 'Bb1'), (c['P29'], 'F3 C4 A4', 'F2'), (c['IN25'], 'F3 C4 A4', 'F2')],
        v=36, sw=38, csw=34)
    for k, (a, b) in enumerate((('A4', 'C5'), ('Bb4', 'D5'), ('A4', 'C5'))):
        add('piano', c['TWOPAY'] + 1.6 * k, 1.5, a + ' ' + b, 28)
    add('piano', c['P29'], 1.8, 'F4 A4', 30)
    add('piano', c['IN25'], 1.8, 'F4 A4', 30)
    # their clock: 5.7 to 5.9
    pad(c['CLOCK'] - 0.4, c['MONTHLY'] - 0.3, [(c['CLOCK'] - 0.4, 'F3 C4 A4', 'F2'), (c['C59'], 'F3 C4 G4', 'C2')], v=34, sw=34)
    SA.clock(c['C57'], ['C5', 'F5', 'A5', 'G5'], 'C5 F5', gap=0.32)
    SA.clock(c['C59'], ['F5'], 'C5 G5', gap=0.40)
    # their payment: 14% to 17.5%, a light pulse
    pad(c['MONTHLY'] - 0.3, c['ONE'] - 0.4, [(c['MONTHLY'] - 0.3, 'F3 C4 A4', 'F2'), (c['P175'], 'D3 A3 F4', 'D2')], v=32, sw=32)
    pulse(c['MONTHLY'], c['ONE'] - 0.5, [(c['MONTHLY'], 'F2', 'C3 F3 A3'), (c['P175'], 'D2', 'A2 D3 F3')], beat=0.6, v=28)
    # one earner, alone: the low strings, the wall's half steps; their clock of 11.5
    pad(c['ONE'] - 0.4, c['AMONG'] - 0.4, [(c['ONE'] - 0.4, 'D3 A3', None), (c['P58'], 'D3 Bb3', None), (c['CLK11'] - 1.0, 'E3 A3 C4', None)], v=34, sw=34, cello=False)
    lvl('cello', c['ONE'], c['AMONG'] - 0.6, 44)
    add('cello', c['ONE'] - 0.4, c['P48'] - c['ONE'] + 0.5, 'D2', 38)
    climb(c['P48'], c['P58'] + 0.4, 'D2', 5, v=38)
    add('cello', c['P58'] + 0.4, c['AMONG'] - c['P58'] - 0.6, 'A1', 36)
    SA.clock(c['CLK11'], ['A4', 'D5', 'F5', 'A5', 'C6'], 'E5 A5', gap=0.30)
    # under 35: keys on hooks; a celesta key for each board
    pad(c['AMONG'] - 0.4, c['WHERE'] - 0.4, [(c['AMONG'] - 0.4, 'D3 A3 F4', 'D2'), (c['P37'], 'D3 G3 Bb3', 'G1')], v=30, sw=30)
    add('celesta', c['P41'], 1.6, 'A5 C6 E6', 24, roll=0.07)
    add('celesta', c['P37'], 1.6, 'A5 C6', 22, roll=0.07)
    # four regions: one chord in 1975; by 2025 each its own note, the Northeast highest
    pad(c['WHERE'] - 0.4, c['CARD5'] - 0.3, [(c['WHERE'] - 0.4, 'F3 C4 A4', 'F2'), (c['BY25'], 'D3 A3 F4', 'D2'), (c['NORTHEAST'], 'D3 A3 E4', 'A1')], v=34, sw=34)
    add('harp', c['EVERY'], 2.0, 'F2 C3 F3 A3 C4', 30, roll=0.08)
    for w, s in (('MIDWEST', 'A4'), ('SOUTH', 'A4'), ('WEST', 'C5'), ('NORTHEAST', 'F5')):
        add('piano', c[w], 1.4 if w != 'NORTHEAST' else 2.2, s, 28 if w != 'NORTHEAST' else 32)
    add('piano', c['PRECISE'] - 0.4, 1.4, 'E5', 22)
    rest(c['CARD5'] - 0.25)
    door_card(c['CARD5'])


def chapter5(c):
    T = c['T0']
    # four causes, graded: curiosity, the door's Lydian colour on a pizzicato
    rest(T + 0.4)
    pad(T + 0.5, c['START'] - 0.3, [(T + 0.5, 'F3 A3 C4 E4', 'Bb1'), (c['POPULAR'], 'D3 F3 A3 Bb3', 'G1')], v=30, sw=30, csw=28)
    pulse(T + 0.8, c['START'] - 0.3, [(T, 'Bb2', 'F3 A3 E4'), (c['POPULAR'], 'G2', 'D3 F3 Bb3')], beat=0.62, v=30)
    # the bust: full rows in 2005, thin in 2011, half again by 2025
    pad(c['START'] - 0.3, c['RATIO'] - 0.4, [(c['START'] - 0.3, 'F3 C4 A4', 'F2'), (c['Y05'], 'F3 A3 C4 F4', 'F2'), (c['Y11'], 'D3 A3', 'D2'),
                                            (c['Y25'], 'D3 A3 F4', 'D2'), (c['P45'], 'D3 Bb3 F4', 'Bb1')], v=34, sw=34)
    add('harp', c['M17'], 2.0, 'F2 C3 F3 A3 C4 F4 A4 C5', 32, roll=0.06)
    add('harp', c['K430'], 1.6, 'D3 A3', 28, roll=0.1)
    add('harp', c['K940'], 1.8, 'D3 A3 D4 F4', 30, roll=0.08)
    climb(c['QUARTERS'] - 0.8, c['K430'], 'F2', 4, v=34, down=True)
    # the ratio: a pointer; steady
    pad(c['RATIO'] - 0.4, c['BUILDING'] - 0.3, [(c['RATIO'] - 0.4, 'D3 A3 E4', 'D2'), (c['N84'], 'F3 C4 A4', 'F2'), (c['POINTER'], 'D3 G3 Bb3', 'G1'),
                                               (c['NONE_'], 'D3 E3 A3', 'A1')], v=30, sw=30)
    add('piano', c['N84'], 1.6, 'A4', 30)
    add('piano', c['POINTER'], 1.4, 'E4', 24)
    # costs: the break-even rises past what buyers can pay, and the project stalls
    pad(c['BUILDING'] - 0.3, c['STALL'] + 0.2, [(c['BUILDING'] - 0.3, 'D3 A3 F4', 'D2'), (c['P42'], 'D3 Bb3 F4', 'Bb1'), (c['RAISE'], 'E3 Bb3 D4', None)],
        v=36, sw=38)
    add('piano', c['P42'], 1.4, 'F4 Bb4', 30)
    climb(c['RAISE'] - 0.3, c['STALL'], 'D2', 7, v=36)
    add('strings', c['STALL'], 2.0, 'E3 Bb3', 30)
    swell('strings', [(c['STALL'] + 0.4, 30), (c['STALL'] + 1.0, 8)])
    swell('cello', [(c['STALL'] + 0.2, 34), (c['STALL'] + 0.8, 6)])
    # land and zoning: forms pending; a rule with no numbers
    pad(c['RESEARCH'] + 0.2, c['INVESTORS'] - 1.3, [(c['RESEARCH'] + 0.2, 'D3 A3', 'D2'), (c['APPROVALS'], 'D3 G3 Bb3', 'G1'), (c['MEASURE'], 'D3 A3', 'D2')],
        v=28, sw=28, csw=28)
    for k in range(3):
        add('pizz', c['APPROVALS'] - 0.3 + 0.35 * k + 0.3, 0.4, ('Bb3', 'A3', 'G3')[k], 32)
    add('piano', c['MEASURE'], 2.0, 'A4', 24)
    # large investors: curiosity in G minor, the record, bulk, June 2022
    pad(c['INVESTORS'] - 1.3, c['THERES'] - 0.4, [(c['INVESTORS'] - 1.3, 'D3 G3 Bb3', 'G1'), (c['FORECL'], 'D3 F3 Bb3', 'Bb1'), (c['JUNE'], 'D3 A3 F4', 'D2'),
                                                  (c['CLUSTER'], 'D3 G3 Bb3', 'G1'), (c['SIX'], 'D3 A3 F4', 'D2'), (c['FELL'], 'E3 A3 C#4', 'A1')], v=32, sw=32)
    pulse(c['INVESTORS'] - 1.0, c['NONE2'] - 0.3, [(c['INVESTORS'], 'G2', 'D3 G3 Bb3')], beat=0.62, v=28)
    pulse(c['FORECL'] - 0.2, c['JUNE'] - 0.2, [(c['FORECL'], 'Bb2', 'F3 Bb3 D4')], beat=0.45, v=32)
    pulse(c['CLUSTER'], c['OVER'] - 0.5, [(c['CLUSTER'], 'G2', 'D3 G3 Bb3')], beat=0.62, v=28)
    pulse(c['SIX'], c['FELL'] - 0.3, [(c['SIX'], 'D3', 'A3 D4 F4')], beat=0.62, v=28)
    add('piano', c['K450'], 1.6, 'D5 F5', 30)
    add('piano', c['NATION'] - 0.4, 1.4, 'A4', 28)
    add('piano', c['QUARTER'], 1.4, 'C5', 28)
    add('piano', c['OVER'] - 0.3, 1.8, 'C5 Db5', 22)
    add('piano', c['P22'], 1.2, 'D5', 28)
    add('piano', c['P3B'], 1.4, 'A4', 28)
    for k, s in enumerate(('A4', 'G4', 'F4')):
        add('piano', c['FELL'] + 0.3 * k, 0.8 if k < 2 else 1.6, s, 28 - k)
    # the research, two sides; the 2020s not measured
    pad(c['THERES'] - 0.4, c['WHERE'] - 0.3, [(c['THERES'] - 0.4, 'D3 F3 Bb3', 'Bb1'), (c['CONCEN'], 'D3 G3 Bb3', 'G1'), (c['STABIL'], 'D3 F3 Bb3', 'Bb1'),
                                             (c['Y2020S'] - 0.6, 'D3 E3 A3', 'A1')], v=32, sw=32)
    add('piano', c['CONTRIB'], 1.4, 'F4 Bb4', 26)
    add('piano', c['STABIL'], 1.4, 'G4 Bb4', 26)
    # nationally the gap was already wide: 2.7 (1970) and 4.6 (2008)
    pad(c['WHERE'] - 0.3, c['CARD6'] - 0.3, [(c['WHERE'] - 0.3, 'F3 C4 A4', 'F2'), (c['Y2008'], 'D3 A3 F4', 'D2')], v=32, sw=32)
    SA.clock(c['NATIONALLY'] + 0.8, ['C5', 'F5'], 'C5 F5', gap=0.36)
    SA.clock(c['P46'], ['A4', 'D5', 'F5'], 'D5 F5', gap=0.36)
    rest(c['CARD6'] - 0.25)
    door_card(c['CARD6'])


def chapter6(c):
    T = c['T0']
    # the clock, the film's motif three times: 5.4, 7.2, 9.5
    rest(T + 0.4)
    pad(T + 0.5, c['DOOR0'] - 0.3, [(T + 0.5, 'F3 C4 A4', 'F2'), (c['C72'] - 2.4, 'D3 A3 F4', 'D2'), (c['C95'] - 2.2, 'D3 Bb3 G4', 'D2'), (c['C95'], 'D3 A3 E4', 'D2')],
        v=36, sw=38)
    SA.clock(c['C54'], ['C5', 'F5', 'A5', 'G5'], 'C5 F5', gap=0.40, cel='F6')
    SA.clock(c['C72'], ['A4', 'D5', 'F5', 'E5'], 'D5 F5', gap=0.40)
    SA.clock(c['C95'], ['A4', 'D5', 'F5', 'G5', 'A5', 'Bb5'], 'D5 A5', gap=0.32, cel='E6')
    # the door opens: the door chord in full, and this time it resolves to F, onto the bill
    d = c['DOOR']
    add('harp', d - 0.9, 2.4, 'Bb1 F2 Bb2 F3 A3 C4 E4 F4', 38, roll=0.06)
    add('strings', c['DOOR0'] - 0.3, d - c['DOOR0'] + 1.6, DOOR, 40)
    add('cello', c['DOOR0'] - 0.3, d - c['DOOR0'] + 1.6, 'Bb1', 38)
    swell('strings', [(c['DOOR0'] - 0.3, 20), (d - 0.6, 50), (d + 0.6, 46)])
    swell('cello', [(c['DOOR0'] - 0.3, 18), (d - 0.6, 42), (d + 0.6, 38)])
    add('piano', d, 2.2, 'E5', 30)
    pad(d + 1.2, c['BARRIER'] - 0.4, [(d + 1.2, 'F3 C4 A4', 'F2'), (c['D2500'], 'F3 A3 C4 E4', 'F2'), (c['AHS'], 'D3 A3 F4', 'D2'), (c['P35'], 'F3 C4 A4', 'F2'),
                                      (c['REPAIRS'], 'D3 G3 Bb3', 'G1')], v=34, sw=34)
    for w, s in (('PRINC', 'F4'), ('INTER', 'A4'), ('PTAX', 'C5'), ('INSUR', 'F5')):
        add('piano', c[w], 0.9, s, 26)
    add('piano', c['D2500'], 1.8, 'A4 F5', 30)
    add('celesta', c['P35'], 1.6, 'A5 C6', 22, roll=0.06)
    # the barrier moved: the walls; getting in takes longer; for one income, longer still
    pad(c['BARRIER'] - 0.4, c['TWOINC'] - 0.3, [(c['BARRIER'] - 0.4, 'D3 A3 F4', None), (c['LESS'], 'F3 C4 A4', None), (c['Y25'], 'D3 A3 F4', None),
                                                (c['SINGLE'], 'D3 Bb3 F4', None), (c['DOUBLE'], 'E3 A3 C#4', None), (c['ONEINC'], 'E3 Bb3 D4', None)],
        v=36, sw=38, cello=False)
    lvl('cello', c['BARRIER'], c['TWOINC'] - 0.5, 42)
    add('cello', c['BARRIER'] - 0.4, c['Y25'] - c['BARRIER'] + 0.4, 'D2', 36)
    climb(c['Y25'], c['LONGER'] + 0.3, 'D2', 4, v=36)
    add('cello', c['LONGER'] + 0.3, c['ONEINC'] - c['LONGER'] - 0.6, 'F2', 36)
    climb(c['ONEINC'] - 0.3, c['REGIONS'], 'F#2', 3, v=40)
    # two incomes: the couple's thirds
    pad(c['TWOINC'] - 0.3, c['GENEROUS'] - 0.4, [(c['TWOINC'] - 0.3, 'F3 C4 A4', 'F2'), (c['BARELY'], 'F3 C4 A4', 'F2')], v=34, sw=36)
    for k, (a, b) in enumerate((('A4', 'C5'), ('Bb4', 'D5'), ('A4', 'C5'))):
        add('piano', c['TWOINC'] + 1.5 * k, 1.4, a + ' ' + b, 28)
    # the clock assumes prices wait; they didn't
    pad(c['GENEROUS'] - 0.4, c['BETWEEN'] - 0.3, [(c['GENEROUS'] - 0.4, 'D3 G3 A3', 'A1'), (c['DIDNT'], 'D3 F3 Bb3', 'Bb1')], v=32, sw=32)
    add('piano', c['WAIT'], 1.8, 'A4', 28)
    add('piano', c['DIDNT'], 1.8, 'Bb4', 26)
    # two tapes from 1970: income ten steps, price eighteen; they end held against each other
    pad(c['BETWEEN'] - 0.3, c['TURNED'] - 0.4, [(c['BETWEEN'] - 0.3, 'D3 A3 F4', 'D2'), (c['TENFOLD'], 'F3 C4 A4', 'F2'), (c['PRICE'], 'D3 Bb3 F4', 'Bb1'),
                                                (c['X18'], 'E3 Bb3 D4', 'A1'), (c['AGAINST'], 'D3 A3 E4', 'A1')], v=34, sw=36)
    scale = 'D4 E4 F4 G4 A4 Bb4 C5 D5 E5 F5 G5 A5 Bb5 C6 D6 E6 F6 G6'.split()
    a, b = c['Y70'], c['TENFOLD']
    for k in range(10):
        add('piano', a + (b - a) * k / 9, 0.6 if k < 9 else 2.4, scale[k], 24 + k)
    a, b = c['PRICE'], c['X18']
    for k in range(18):
        add('celesta', a + (b - a) * k / 17, 0.5 if k < 17 else 2.4, scale[k], 18 + k // 2)
    add('piano', c['AGAINST'], 2.4, 'E5', 30)
    add('celesta', c['AGAINST'] + 0.02, 2.4, 'G6', 22)
    # the clock again, 5.4 turning into 9.5; the door chord, left open; the lamp goes out
    T1 = c['T1']
    pad(c['TURNED'] - 0.4, T1 - 0.3, [(c['TURNED'] - 0.4, 'F3 C4 A4', 'F2'), (c['NINE'] - 1.6, 'D3 A3 F4', 'D2'), (c['HALF'], DOOR, 'Bb1')], v=34, sw=34)
    ghost = ['C5', 'F5', 'A5', 'G5', 'F5']
    past = ['A5', 'Bb5']
    f0 = c['NINE'] - 0.30 * (len(ghost) + len(past))
    for k, s in enumerate(ghost + past):
        add('piano', f0 + 0.30 * k, 0.6, s, 26 if k < 5 else 30)
    add('piano', c['NINE'], 2.0, 'D5 A5', 36)
    add('celesta', c['HALF'], 1.4, 'E6', 22)
    swell('strings', [(c['HALF'] + 0.2, 34), (T1 - 0.2, 4)])
    swell('cello', [(c['HALF'] + 0.2, 30), (T1 - 0.2, 4)])


def compose(consts):
    for d in (SA.NOTES, SA.EXPR):
        for k in d:
            d[k].clear()
    swell('pizz', [(T0B, 82)])
    chapter2(consts['c2'])
    chapter3(consts['c3'])
    chapter4(consts['c4'])
    chapter5(consts['c5'])
    chapter6(consts['c6'])
    for stem in SA.NOTES:                                       # to section time
        SA.NOTES[stem] = [(t - T0B, d, n_, v) for (t, d, n_, v) in SA.NOTES[stem] if T0B <= t < T1B]
        SA.EXPR[stem] = sorted((max(0.0, t - T0B), v) for (t, v) in SA.EXPR[stem])


def build(obs_dir, out):
    os.makedirs(out, exist_ok=True)
    consts = {}
    for ch in ('c2', 'c3', 'c4', 'c5', 'c6'):
        d = json.load(open(os.path.join(obs_dir, 'obs_%s.json' % ch)))
        consts[ch] = dict(d['consts'], T0=d['T0'], T1=d['T1'])
    compose(consts)
    SA.DUR = T1B - T0B
    SA.TRIM = {}
    gains = dict(SA.GAIN)
    if os.path.exists(SA.GAIN_FILE):
        gains.update(json.load(open(SA.GAIN_FILE)))
    nn = int(round(SA.DUR * SA.SR))
    mix = np.zeros((nn, 2))
    tt = np.arange(nn) / SA.SR
    tail = (1 - synth.smooth((tt - (SA.DUR - 0.35)) / 0.3))[:, None]
    info = {}
    from scipy.signal import oaconvolve
    for i, stem in enumerate(SA.STEMS):
        mp = os.path.join(out, 'score_%s.mid' % stem)
        SA.write_midi(stem, mp)
        raw = SA.fluid(mp, os.path.join(out, '_fluid_%s.wav' % stem))
        dry = SA.lowpass(raw, SA.TONE[stem])
        rev = np.stack([oaconvolve(dry[:, 0], SA.hall_ir(40 + 2 * i))[:len(dry)], oaconvolve(dry[:, 1], SA.hall_ir(41 + 2 * i))[:len(dry)]], axis=1)
        rev *= np.sqrt(np.mean(dry ** 2) / (np.mean(rev ** 2) + 1e-12))
        s = (dry * (1 - SA.WET[stem]) + rev * SA.WET[stem]) * gains[stem] * tail
        del rev, dry, raw
        sf.write(os.path.join(out, 'score_%s_wet.flac' % stem), np.clip(s, -1, 1), SA.SR, subtype='PCM_24')
        mix += s
        info[stem] = {'notes': len(SA.NOTES[stem]), 'peak_dbfs': round(float(20 * np.log10(np.abs(s).max() + 1e-12)), 1), 'gain': gains[stem]}
        print(stem, info[stem], flush=True)
    sf.write(os.path.join(out, 'score.wav'), mix.astype(np.float32), SA.SR, subtype='FLOAT')
    json.dump({'t0': T0B, 'stems': info, 'soundfont': SA.SF2}, open(os.path.join(out, 'score_report.json'), 'w'), indent=1)


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
