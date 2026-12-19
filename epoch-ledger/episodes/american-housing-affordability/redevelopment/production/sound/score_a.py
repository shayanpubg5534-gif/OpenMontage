#!/usr/bin/env python3
"""Section A's score (film 0 to 220.87 s): the approved opening, re-cued where the picture was restaged, and chapter 1,
composed here as notes and played by MuseScore General (MuseScore_General_Full.sf2, S. Christian Collins, MIT; the
Splendid Grand piano samples are public domain; the ensemble strings are VSCO 2 Community Edition, CC0; celesta and
harp come from Fluid R3, MIT) through fluidsynth.

The opening's notes are not copied: they are read from score.py (the approved composition, 0 to 84.5 s) and only
moved where the picture moved. Key: D minor, with F major for the warm past. The three motifs carry on:
  the clock  a felt-piano stepping figure that lands on the word of every clock reading (1970 lands on C5+F5, 2025 on
             D5+A5, 1981 on D5+F5);
  the wall   a cello that climbs by half steps (here under the single earners' walks, as the door slides away);
  the door   B-flat major seventh with a raised eleventh, left open (the couple; "It has two"; the chapter card).
New in chapter 1: "the middle" is the note A4 (the median household, the median home); curiosity for the blueprint
(a syncopated pizzicato over the door chord's Lydian colour), a lighter pulse for the ingredients (whose three entries
stack an F major chord and then lift the price tag a notch at a time), gravity for the single paychecks (celli and
basses, the wall's half steps, darker and lower for the woman), warmth for the couple (two piano voices in thirds),
and a pause and a short open phrase under the chapter card.

Picture cues the score follows are in CUES (film seconds). By default they are read live from the picture modules
(events_a.score_cues(): the module EVENTS and timing constants), so a re-run follows any later fix to the picture; a
cue the picture does not give keeps its default here (the narration's word times, from common.word). A JSON file
{cue name: seconds or [seconds, ...]} given with --cues overrides both; --no-live uses the defaults alone.
TRIM (dB, by film time) rebalances a stem against the approved opening through its channel volume (CC7).

    LD_LIBRARY_PATH=/home/user/el_lab/showcase_lib/eglshim PYTHONPATH=/home/user/el_lab/showcase_lib:/dev/shm/pylib \
        python3 score_a.py OUT_DIR [--cues cues.json] [--no-live] [--stems a,b]
    python3 score_a.py calibrate OUT_DIR      (stem gains against the approved stems; the harp against the blueprint's bed)
      -> score_<stem>.mid (and score_all.mid), score_<stem>_dry.flac, score_<stem>_wet.flac, score.wav, score_report.json
"""
import json
import os
import subprocess
import sys

import mido
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import common                      # noqa: E402
import synth                       # noqa: E402
import score as approved           # noqa: E402  (the approved opening: its notes, hall and lowpass)

SF2 = os.environ.get('SECTION_A_SF2', '/dev/shm/apt/root/usr/share/sounds/sf2/MuseScore_General_Full.sf2')
FLUID = os.environ.get('SECTION_A_FLUIDSYNTH', '/dev/shm/apt/root/usr/bin/fluidsynth')
FLUID_LIB = os.environ.get('SECTION_A_FLUID_LIB', '/dev/shm/apt/root/usr/lib/x86_64-linux-gnu')
SR = synth.SR
DUR = 220.87
OPENING_END = 84.5                 # the approved composition is kept up to here (plus the clock's first tick)
SHARP = {'C#': 'Db', 'D#': 'Eb', 'F#': 'Gb', 'G#': 'Ab', 'A#': 'Bb'}


def n(s):
    """'D4', 'F#2' or 'Bb1' -> MIDI note number."""
    name, octv = s[:-1], s[-1]
    return approved.n(SHARP.get(name, name) + octv)
TM = common.timing()


def W(line, k):
    """Start of a word of a narration line: k is its index, or the text it starts with (first match)."""
    if isinstance(k, int):
        return common.word(line, k, TM)
    for w in TM[line]['w']:
        if w[2].lower().startswith(k.lower()):
            return w[0]
    raise KeyError((line, k))


# ---- picture cues (film seconds). Defaults follow the plan's beat rows and the narration; override with --cues. ----
CUES = {
    # opening, restaged: the median demonstration (8.83 to 17.0)
    'median_pairs_dark': [9.90, 10.18, 10.46, 10.74],   # the windows go dark in pairs from both ends
    'median_card': 11.00,                               # THE HOUSEHOLD IN THE MIDDLE (held about 2.5 s)
    'median_card_off': 13.30,
    'homes_median': 15.15,                              # the median new home steps forward ("median" 15.09)
    # opening, restaged: the crane over the 1981 wall (38.6 to 41.9)
    'crane_top': 41.90,
    # opening, restaged: the couple's own shot (54.6 to 60.4)
    'couple_win1': 55.75, 'couple_win2': 56.95, 'couple_door': 58.10, 'couple_tabs': 59.02,
    # chapter 1
    'c1_gold': W('c1_03.1', '1970'),                         # the lamp warms to 1970 gold
    'c1_house_70': W('c1_03.1', '$23'),                     # ABOUT $23,000: the middle house steps forward
    'c1_pin_70': W('c1_03.1', '9,000'),                      # UNDER $9,000: the middle strip is pinned
    'c1_clock_54': W('c1_03.2', '5.4'),                    # tab flips to 5.4 on "5.4"
    'c1_teal': W('c1_04.1', '2025'),
    'c1_receipt': [104.40, 106.25],                     # the price tag unrolls like a receipt (start, end)
    'c1_clock_95': W('c1_04.2', 'nine'),                     # 9.5 on "nine"
    'bp_unroll': 116.00,                                # the blueprint is unrolled and pinned
    'bp_2014': W('c1_05.2', '2,500'),                        # "2,500": the walls slide out
    'bp_bedroom': 128.30,                               # a fourth bedroom appears
    'bp_shrink': W('c1_05.3', 'shrinking'),                       # "shrinking": the walls pull in a little
    'bp_tile': W('c1_05.3', 'price'),                        # "price": the square-foot tile lifts off
    'bp_38': W('c1_05.3', '38'),                          # NEARLY +38%
    'ing_build': W('c1_06b.1', 'build'), 'ing_land': W('c1_06b.1', 'land'), 'ing_buyers': W('c1_06b.1', 'buyers'),
    'ing_push': [W('c1_06b.2', 'push'), W('c1_06b.2', 'push') + 0.40, W('c1_06b.2', 'push') + 0.80],   # each lifts the tag a notch
    'ing_tabs': [W('c1_06b.2', 'comes'), W('c1_06b.2', 'comes') + 0.40, W('c1_06b.2', 'comes') + 0.80],  # clipped as index tabs
    'bundles_27': W('c1_07.1', '2.7'), 'bundles_48': W('c1_07.1', '4.8'),
    'walk_man_52': W('c1_08.2', '5.2'), 'walk_man_115': W('c1_08.2', '11'), 'man_lowers': 181.60,
    'walk_woman_88': W('c1_08.3', '8.8'), 'walk_woman_14': W('c1_08.3', '14'), 'woman_steps_back': 191.30,
    'it_has_two': W('c1_09.2', 'It'),
    'c1_amber': W('c1_10.2', '1981'), 'stack_81': W('c1_10.2', '3.6'),
    'card2': 218.10,                                    # CHAPTER TWO slides onto the glass
}

# ---- the rebalance against the approved opening (dB by film time, through each channel's volume, CC7) -------------------
# strings: 66 to 82 s sat 2 to 6 dB over the approved stem (68 to 72 the most); the wall cello (26.9 to 38.6) 4 to 5 dB
# under it, and 4 dB over it where the couple's shot begins.
TRIM = {
    'strings': [(65.8, 0), (66.6, -2), (67.8, -2), (68.2, -5.5), (71.8, -5.5), (72.2, -4), (73.8, -4), (74.2, -3), (75.8, -3),
                (76.2, -2), (77.8, -2), (78.3, 0), (79.7, 0), (80.2, -3), (81.8, -3), (82.3, 0)],
    'cello': [(28.8, 0), (29.8, 4.2), (38.5, 4.2), (39.0, 0), (53.2, 0), (53.7, -4), (55.6, -4), (56.0, 0)],
}


def upper_db(note):
    """The piano's upper register, 3 to 5 dB down (the Mellow Grand speaks brighter up there than the approved piano);
    its C5 sample a further 3 dB (measured note by note against the approved stem over the opening)."""
    return float(np.interp(note, [64, 69, 74], [0.0, -3.0, -5.0])) - (3.0 if note == 72 else 0.0)

# ---- instruments -------------------------------------------------------------------------------------------------------
# stem -> list of channels: (bank, program, lowest note, highest note, pan, volume CC7, expressive)
# expressive presets (MuseScore General's "Expr." banks) take their dynamics from CC2; the others from CC11.
STEMS = {
    'piano':   [(8, 0, 0, 127, -0.15, 100, False)],                                  # Mellow Grand (Splendid Grand, PD)
    'strings': [(21, 49, 67, 127, -0.30, 100, True),                                 # Violins Slow Expr. (VSCO 2, CC0)
                (31, 49, 52, 66, 0.05, 100, True),                                   # Violas Slow Expr.
                (41, 49, 0, 51, 0.30, 100, True)],                                   # Celli Slow Expr.
    'cello':   [(41, 48, 36, 127, 0.25, 100, True),                                  # Celli Fast Expr.: the wall's voice
                (51, 49, 0, 35, 0.15, 96, True)],                                    # Basses Slow Expr.
    'pizz':    [(50, 45, 0, 39, 0.10, 86, False), (40, 45, 40, 54, 0.25, 92, False),  # basses, celli pizzicato
                (30, 45, 55, 66, 0.05, 112, False), (20, 45, 67, 127, -0.30, 127, False)],  # violas, violins
    'celesta': [(0, 8, 0, 127, 0.35, 100, False)],                                   # Fluid R3 (MIT)
    'harp':    [(0, 46, 0, 127, -0.40, 100, False)],                                 # Fluid R3 (MIT)
}
NOTES = {k: [] for k in STEMS}
EXPR = {k: [] for k in STEMS}
TONE = {'piano': 4200.0, 'celesta': 5200.0, 'strings': 6500.0, 'cello': 4200.0, 'pizz': 4500.0, 'harp': 5000.0}
WET = {'piano': 0.34, 'celesta': 0.45, 'strings': 0.40, 'cello': 0.30, 'pizz': 0.32, 'harp': 0.40}
RNG = np.random.default_rng(2025)
EXPR_K = 3.6                       # CC2 scale for the expressive presets (see midi_events)


def add(stem, t, dur, notes, vel, roll=0.0, human=True):
    """Notes from a string like 'D3 A3 F4'. human: a few milliseconds of spread and a little velocity life."""
    for i, s in enumerate(notes.split()):
        dt = float(RNG.uniform(0.0, 0.018)) if (human and roll == 0 and len(notes.split()) > 1) else 0.0
        dv = int(RNG.integers(-2, 3)) if human else 0
        NOTES[stem].append((t + i * roll + dt, max(0.05, dur - i * roll - dt), n(s), max(1, min(127, vel + dv))))


def swell(stem, pts):
    EXPR[stem] += [(float(a), float(b)) for a, b in pts]


# ---- the approved opening, re-cued --------------------------------------------------------------------------------------
def warp(pairs):
    xs = np.array([a for a, _ in pairs])
    ys = np.array([b for _, b in pairs])
    return lambda t: float(np.interp(t, xs, ys))


def opening(C):
    approved.compose()
    crane = warp([(38.60, 38.60), (41.62, C['crane_top']), (45.43, 45.43)])

    def moved(t):
        return crane(t) if 38.6 <= t <= 45.43 else t
    for stem in approved.STEMS:
        for (t, d, note, vel) in approved.NOTES[stem]:
            if 55.2 <= t < 60.35 and stem in ('strings', 'piano', 'celesta'):
                continue                                    # the door chord on the couple is re-cued below
            t2 = moved(t)
            d2 = moved(t + d) - t2 if 38.6 <= t <= 45.43 else d
            if 60.5 <= t < 63.5 and stem == 'piano':
                vel = min(127, vel + 8)                     # the title: the new piano speaks ~3 dB softer here
            if stem == 'piano' and vel <= 31:
                vel = vel * 0.6                             # the approved piano's soft layer (below velocity 32) sat ~9 dB
                                                            # under its next; the Mellow Grand's does not: the echoes stay soft
            NOTES[stem].append((t2, d2, note, vel))
        for (t, v) in approved.EXPR[stem]:
            if stem in ('strings', 'cello') and t >= 87.9:
                continue                                    # the bloom hands over to chapter 1 (see chapter1)
            if stem == 'strings' and 55.2 <= t <= 60.4:
                continue
            EXPR[stem].append((moved(t), v))

    # the median (8.83 to 17.0): the windows go dark in pairs from both ends; the notes close in from both registers
    # until one note is left, A4, the household in the middle. The new homes' median steps forward on the same note.
    pairs = ['D4 E5', 'E4 D5', 'F4 C5', 'G4 Bb4']
    for (t, p), v in zip(zip(C['median_pairs_dark'], pairs), (24, 25, 26, 27)):
        add('piano', t, 0.9, p, v)
    add('piano', C['median_card'], 2.4, 'A4', 32)
    add('celesta', C['median_card'] + 0.02, 1.8, 'A5', 22)
    swell('strings', [(C['median_card'] - 0.3, 10), (C['median_card'] + 0.9, 30), (C['median_card_off'] - 0.4, 28), (C['median_card_off'] + 0.6, 8)])
    add('strings', C['median_card'] - 0.2, C['median_card_off'] - C['median_card'] + 0.9, 'A3 A4', 30)
    add('piano', C['homes_median'], 1.0, 'A4', 30)
    add('piano', C['homes_median'] + 0.36, 0.9, 'F4', 24)
    swell('strings', [(15.9, 10), (16.0, 20)])          # hands back to the approved entry on "in" (16.15)

    # the couple (54.6 to 60.4): her window lights the door chord's lower half, his the upper half; the full chord
    # blooms when they look at their door, and the celesta answers the tabs DOOR IN 1987 / DOOR IN 2025.
    w1, w2, dr, tb = C['couple_win1'], C['couple_win2'], C['couple_door'], C['couple_tabs']
    tb = list(tb) if isinstance(tb, (list, tuple)) else [tb]
    add('piano', w1, 4.6, 'Bb2 F3 A3', 37, roll=0.09)
    add('piano', w2, 3.4, 'C4 E4', 35, roll=0.11)
    add('strings', w1 + 0.05, 60.40 - w1, 'Bb2 F3', 46)
    add('strings', w2 + 0.05, 60.40 - w2, 'A3 C4 E4', 46)
    swell('strings', [(w1 - 0.2, 14), (w2, 48), (dr + 0.4, 76), (59.6, 68), (60.4, 30)])
    for i, t in enumerate(tb):                               # DOOR IN 1987, then DOOR IN 2025: E, then C under it
        add('celesta', t, 1.9 - 0.3 * i, ('E6', 'C6')[i % 2], 24 - 3 * i)

    # the first tick (84.6): the approved bloom, kept whole (the approved notes and swells above), handed to chapter 1


# ---- chapter 1 -----------------------------------------------------------------------------------------------------------
def clock(arrive, steps, landing, gap=0.45, last_gap=None, vel=(32, 40), short=None, cel=None):
    """The clock's stepping figure on felt piano, landing on the word of the reading. steps: notes before the landing;
    short: an extra, softer and shorter step just before the landing (the fraction of a year)."""
    k = len(steps)
    lg = last_gap if last_gap is not None else gap
    times = [arrive - lg - gap * (k - 1 - i) for i in range(k)]
    for i, (t, s) in enumerate(zip(times, steps)):
        add('piano', t, 0.9, s, int(vel[0] + (vel[1] - vel[0]) * i / max(k - 1, 1)))
    if short:
        add('piano', arrive - min(0.30, lg * 0.55), 0.35, short, vel[0] - 4)
    add('piano', arrive, 2.0, landing, vel[1] + 4)
    if cel:
        add('celesta', arrive + 0.01, 1.8, cel, 26)
    return times


def chapter1(C):
    # ---- 1970 (84.87 to 100.95): gold, F major; the middle is A4; the 1970 clock figure lands on "5.4" ------------------
    g = C['c1_gold'] + 0.85
    swell('strings', [(max(g + 1.6, 86.9), 40), (C['c1_clock_54'] - 3.4, 36), (C['c1_clock_54'] + 0.6, 48), (100.4, 40), (101.0, 26)])
    swell('cello', [(max(g + 1.8, 87.0), 46), (99.5, 40), (101.0, 20)])
    h70, p70, k54 = C['c1_house_70'], C['c1_pin_70'], C['c1_clock_54']
    for a, b, ch in ((g, h70, 'F3 C4 A4'), (h70, h70 + 2.25, 'F3 Bb3 D4'), (h70 + 2.25, p70, 'F3 C4 A4'), (p70, k54 - 3.05, 'E3 C4 G4'),
                     (k54 - 3.05, k54, 'F3 Bb3 D4'), (k54, 101.0, 'F3 C4 A4')):
        add('strings', a, b - a + 0.12, ch, 40)
    for a, b, s in ((g, k54 - 3.05, 'F2'), (k54 - 3.05, k54, 'D2'), (k54, 101.0, 'F2')):
        add('cello', a, b - a + 0.08, s, 40)
    add('piano', h70, 1.6, 'A4', 32)
    add('celesta', h70 + 0.01, 1.4, 'A5', 22)
    add('piano', p70, 1.4, 'A4', 28)
    add('piano', p70 + 0.02, 1.2, 'F4', 22)
    # the approved 1970 figure (19.40 to 22.45), moved to land on "5.4"
    for dt, s, v in ((-3.05, 'C5', 34), (-2.60, 'F5', 36), (-2.15, 'A5', 38), (-1.70, 'G5', 35), (-0.84, 'F5', 33)):
        add('piano', k54 + dt, 0.9, s, v)
    add('piano', k54, 2.1, 'C5 F5', 42)
    add('celesta', k54 + 0.01, 1.9, 'F6', 28)

    # ---- 2025 (100.95 to 115.91): teal, D minor; the receipt unrolls in a long falling run; the pay strip grows by one
    # small step; the 2025 figure walks the 1970 shape (the ghost) and goes on past it, landing on "nine" ----------------
    te, (r0, r1), k95 = C['c1_teal'], C['c1_receipt'], C['c1_clock_95']
    swell('strings', [(te - 0.2, 20), (te + 1.4, 44), (r0, 42), (r1 + 0.3, 56), (r1 + 2.0, 40), (k95 - 0.4, 44), (k95 + 0.8, 54), (115.3, 40), (116.2, 18)])
    swell('cello', [(te - 0.2, 20), (te + 1.6, 44), (r1, 52), (112.0, 38), (k95 + 0.6, 46), (116.0, 16)])
    f0 = k95 - 9 * 0.32
    for a, b, ch, bass in ((te, r0, 'D3 A3 F4', 'D2'), (r0, 107.9, 'D3 Bb3 F4', 'D2'), (107.9, f0, 'D3 A3 F4', 'D2'), (f0, k95, 'D3 Bb3 G4', 'D2'),
                           (k95, 116.1, 'D3 A3 E4', 'D2')):
        add('strings', a, b - a + 0.12, ch, 42)
        add('cello', a, b - a + 0.08, bass, 40)
    run = 'A5 F5 D5 Bb4 A4 F4 E4 D4'.split()               # the receipt: a long fall, a step at a time, toward us
    for i, s in enumerate(run):
        add('piano', r0 + (r1 - r0) * i / (len(run) - 1), 0.6 if i < len(run) - 1 else 1.6, s, 24 + i)
    add('pizz', 110.65, 0.4, 'D4', 34)
    add('pizz', 110.98, 0.4, 'E4', 30)
    ghost = ['A4', 'D5', 'F5', 'E5', 'D5']                  # the 1970 shape, softer
    past = ['F5', 'G5', 'A5', 'Bb5']                       # and on past it
    for i, s in enumerate(ghost + past):
        add('piano', f0 + 0.32 * i, 0.6, s, (26 if i < 5 else 32 + 2 * (i - 5)))
    add('piano', k95, 2.4, 'D5 A5', 42)
    add('celesta', k95 + 0.01, 2.0, 'E6', 26)

    # ---- the blueprint (115.91 to 142.26): curiosity. A syncopated pizzicato over the door chord's Lydian colour;
    # the 2014 walls slide out and the voicing opens wide; a celesta for the fourth bedroom; it narrows on "shrinking";
    # the tile lifts on a rising line and the price tag's +38% lands on an open A chord that does not resolve -------------
    b0 = C['bp_unroll']
    beat = 0.625
    bars = [('Bb2', 'F3 A3 C4 E4', 'Bb1'), ('G2', 'D3 F3 A3 Bb3', 'G1'), ('D2', 'A2 D3 F3 A3', 'D2'), ('C2', 'D3 F3 A3 C4', 'C2'),
            ('Bb1', 'F3 A3 C4 E4 G4', 'Bb1'), ('F2', 'A3 C4 E4 G4', 'F2'), ('G2', 'D3 F3 Bb3', 'G1'), ('F2', 'F3 Bb3 D4', 'F1'),
            ('E2', 'G3 Bb3 D4', 'E2'), ('A2', 'D3 E3 G3', 'A1')]
    # Bbmaj7#11 (unrolled), Gm9 (the same places), D minor (1981), Dm/C, the wide Bbmaj7#11 on "2,500", Fmaj9 (2014),
    # G minor (shrinking), Gm/F, E half-diminished (the tile), A suspended (+38%, unresolved)
    bar_t = [b0 + 4 * beat * i for i in range(len(bars))]
    i2014 = int(np.argmin([abs(t - C['bp_2014']) for t in bar_t]))
    bar_t[i2014] = C['bp_2014']                              # the widest bar lands exactly on "2,500"
    for i in range(i2014 + 1, len(bar_t)):
        bar_t[i] = bar_t[i2014] + 4 * beat * (i - i2014)
    end_bp = 141.70
    swell('strings', [(b0 - 0.2, 10), (b0 + 1.5, 30), (C['bp_2014'] - 0.4, 30), (C['bp_2014'] + 0.8, 52), (C['bp_shrink'], 36), (C['bp_tile'], 34),
                      (C['bp_38'] + 0.2, 56), (end_bp, 40), (142.3, 20)])
    swell('pizz', [(b0 - 0.5, 84), (C['bp_shrink'], 78), (142.0, 78)])
    swell('cello', [(b0, 20), (b0 + 2, 34), (142.0, 30)])
    pat = [(0.0, 0, 40), (0.5, 1, 34), (1.5, 2, 36), (2.5, 3, 34), (3.0, 1, 30)]           # beat offset, chord tone, velocity
    for i, (root, chord, low) in enumerate(bars):
        t = bar_t[i]
        if t >= end_bp - 0.2:
            break
        nxt = min(bar_t[i + 1] if i + 1 < len(bars) else end_bp, end_bp)
        tones = chord.split()
        wide = i == i2014 or i == i2014 + 1
        narrow = bar_t[i] >= C['bp_shrink'] - 0.3
        for off, k, v in pat:
            tk = t + off * beat
            if tk >= nxt - 0.05:
                continue
            if k == 0:
                add('pizz', tk, 0.5, root, v)
            else:
                s = tones[min(len(tones) - 1, (k * 2 - 1) if wide else k)]
                if narrow and not wide:
                    s = tones[min(len(tones) - 1, k - 1)]
                add('pizz', tk, 0.4, s, v - (2 if narrow else 0))
        add('strings', t, nxt - t + 0.15, chord, 30 if not wide else 36)
        if i % 2 == 0 or wide:
            add('cello', t, nxt - t + 0.1, low, 32)
    # the blueprint unrolls: a harp opens upward; on "2,500" a wider one
    add('harp', b0, 1.6, 'Bb2 F3 A3 C4 E4 F4', 38, roll=0.07)
    add('harp', C['bp_2014'], 2.2, 'Bb1 F2 Bb2 F3 A3 C4 E4 G4 A4', 40, roll=0.055)
    add('celesta', C['bp_bedroom'], 1.6, 'E6', 26)
    add('celesta', C['bp_bedroom'] + 0.34, 1.4, 'G6', 22)
    add('piano', C['bp_shrink'] + 0.05, 1.2, 'A4', 28)
    add('piano', C['bp_shrink'] + 0.50, 1.4, 'G4', 26)
    # the tile lifts toward the lens on a rising line; NEARLY +38% lands on A over an unresolved A chord
    rise = ['D5', 'E5', 'F5', 'G5']
    ta, tz = C['bp_tile'], C['bp_38']
    for i, s in enumerate(rise):
        add('piano', ta + (tz - ta - 0.4) * i / len(rise), 0.8, s, 30 + 2 * i)
    add('piano', tz, 2.2, 'E5 A5', 40)
    add('celesta', tz + 0.01, 1.6, 'A6', 20)

    # ---- the ingredients (142.26 to 157.58): a lighter pulse in F. Build, land and buyers each add a note that stacks
    # an F major chord; on "push the price up" the top lifts a notch at a time; three plucks clip the index tabs -------
    beat = 0.66
    p0 = 142.40
    tabs = C['ing_tabs']
    stop = tabs[-1] + 0.02
    prog = [('F2', 'C3', 'A3 C4 F4'), ('Bb1', 'F2', 'Bb3 D4 F4'), ('C2', 'G2', 'G3 C4 E4'), ('F2', 'C3', 'A3 C4 F4'), ('Bb1', 'F2', 'Bb3 D4 F4'),
            ('C2', 'G2', 'G3 C4 E4'), ('F2', 'C3', 'A3 C4 F4')]
    swell('pizz', [(p0 - 0.3, 84), (156.0, 82), (157.0, 78)])
    swell('strings', [(p0 - 0.2, 14), (p0 + 1.4, 28), (C['ing_push'][0], 32), (C['ing_push'][-1] + 0.4, 40), (stop + 0.4, 34), (157.6, 22)])
    swell('cello', [(142.2, 26), (157.0, 26)])
    for bar, (root, fifth, chord) in enumerate(prog):
        tb = p0 + bar * 4 * beat
        if tb >= stop:
            break
        for k in range(4):
            tk = tb + k * beat
            if tk >= stop - 0.05:
                break
            add('pizz', tk, 0.45, root if k % 2 == 0 else fifth, 40 if k == 0 else 34)
            add('pizz', tk + beat / 2, 0.3, chord, 26)          # the light off-beat
        add('strings', tb, min(4 * beat, stop + 0.8 - tb) + 0.05, chord, 24)
    for t, s in ((C['ing_build'], 'F3'), (C['ing_land'], 'C4'), (C['ing_buyers'], 'A4')):
        add('piano', t, C['ing_push'][0] - t, s, 34)            # held: the three stack into one chord
    for t, s in zip(C['ing_push'], ('Bb4', 'C5', 'D5')):
        add('piano', t, 0.8, s, 34)
    for t, s in zip(tabs, ('F5', 'C5', 'A5')):
        add('pizz', t, 0.4, s, 44)
    add('strings', stop, 157.6 - stop, 'G3 C4 F4', 30)        # a suspended chord: questions the film keeps

    # ---- years of pay (157.58 to 170.61): bundles counted by the clock figure. 2.7: two steps and a short third, gold,
    # landing C5+F5; 4.8: four steps, teal, landing D5+A5. Both stacks stay. ------------------------------------------
    k27, k48 = C['bundles_27'], C['bundles_48']
    swell('strings', [(157.5, 18), (158.6, 34), (k27 + 0.5, 46), (k48 - 1.6, 36), (k48 + 0.6, 50), (169.0, 40), (170.4, 22)])
    swell('cello', [(157.5, 20), (158.8, 38), (k48 - 1.6, 34), (k48 + 0.8, 44), (170.4, 24)])
    add('strings', 157.65, k48 - 1.5 - 157.65, 'F3 C4 A4', 38)
    add('cello', 157.65, k48 - 1.5 - 157.65, 'F2', 36)
    add('strings', k48 - 1.5, 170.5 - (k48 - 1.5), 'D3 A3 F4', 40)
    add('cello', k48 - 1.5, 170.5 - (k48 - 1.5), 'D2', 38)
    clock(k27, ['C5', 'F5'], 'C5 F5', gap=0.46, last_gap=0.68, short='A5', cel='F6')
    clock(k48, ['A4', 'D5', 'F5', 'E5'], 'D5 A5', gap=0.42, last_gap=0.52, short='D5', cel='E6')

    # ---- single paychecks (170.61 to 193.34): gravity. Celli and basses; the man's reading in gold (C4+F4), then the wall's
    # half steps climb as his door slides away, landing A2 on "half"; he lowers the envelope (a falling half step). The
    # woman's line is lower and darker: gold turned minor for 8.8, then the climb goes on past the top of the frame and
    # does not land (A against B-flat); she steps back and the basses drop. --------------------------------------------
    m52, m115, ml = C['walk_man_52'], C['walk_man_115'], C['man_lowers']
    w88, w14, wb = C['walk_woman_88'], C['walk_woman_14'], C['woman_steps_back']
    swell('cello', [(170.0, 16), (171.5, 50), (174.0, 46), (m52 - 0.8, 40), (m115 + 0.6, 70), (ml + 0.4, 46), (182.0, 40), (w88, 52),
                    (w14 - 1.6, 56), (w14 + 0.4, 82), (wb - 0.2, 40), (wb + 1.2, 54), (193.0, 34), (193.6, 30)])
    swell('strings', [(170.0, 12), (171.6, 30), (m52 - 0.7, 30), (m52 + 0.3, 40), (m115 + 0.5, 46), (182.0, 30), (w88 + 0.3, 40),
                      (w14 + 0.3, 48), (wb + 0.4, 30), (192.9, 22), (193.4, 28)])
    hr = W('c1_08.1', 'harsher')
    add('cello', 170.30, hr - 170.30, 'D2', 46)
    add('cello', 170.30, 174.10 - 170.30, 'D1', 40)
    add('cello', hr, 1.0, 'Eb2', 44)                          # "harsher": the wall's first half step
    add('cello', hr + 1.0, m52 - 0.9 - hr - 1.0, 'D2', 42)
    add('strings', 170.40, m52 - 0.7 - 170.40, 'D3 F3 A3', 34)
    # the man
    add('strings', m52 - 0.7, m115 - (m52 - 0.7), 'F3 C4 A4', 36)
    add('cello', m52 - 0.9, 179.30 - (m52 - 0.9), 'F2', 46)
    add('piano', m52, 1.6, 'C4 F4', 36)
    climb = ['F#2', 'G2', 'G#2', 'A2']
    for i, s in enumerate(climb):
        a = 179.30 + i * (m115 + 0.70 - 179.30) / len(climb)
        b = 179.30 + (i + 1) * (m115 + 0.70 - 179.30) / len(climb)
        add('cello', a, (b - a) + 0.05 if i < len(climb) - 1 else 182.0 - a, s, 48)
    add('strings', m115, 182.1 - m115, 'D3 A3 E4', 40)
    add('piano', m115, 1.4, 'A3 E4', 34)
    add('piano', ml, 0.9, 'Bb3', 28)
    add('piano', ml + 0.45, 1.6, 'A3', 26)
    # the woman
    add('cello', 182.0, w88 - 0.6 - 182.0, 'D2', 46)
    add('cello', 182.0, w88 - 0.6 - 182.0, 'A1', 44)
    add('strings', 182.0, w88 - 0.3 - 182.0, 'D3 F3 Bb3', 34)
    add('strings', w88 - 0.3, w14 - 1.6 - (w88 - 0.3), 'F3 Ab3 C4', 38)     # gold, turned minor
    add('cello', w88 - 0.6, w14 - 1.6 - (w88 - 0.6), 'F2', 48)
    add('cello', w88 - 0.6, w14 - 1.6 - (w88 - 0.6), 'F1', 44)
    add('piano', w88, 1.8, 'Ab3 C4', 34)
    climb = ['F#2', 'G2', 'Ab2', 'A2', 'Bb2', 'B2', 'C3']
    c0 = w14 - 1.6
    for i, s in enumerate(climb):
        add('cello', c0 + 0.36 * i, 0.41 if i < len(climb) - 1 else wb - (c0 + 0.36 * i), s, 50)
    add('cello', c0, wb - c0, 'D1', 42)
    add('strings', w14 - 1.6, w14 - (w14 - 1.6) + 0.1, 'D3 F3 A3', 38)
    add('strings', w14, 193.3 - w14, 'D3 A3 Bb3', 42)
    add('piano', w14, 2.0, 'A3 Bb3', 34)
    add('cello', wb, 193.4 - wb, 'A1', 46)                    # she steps back: the floor drops
    add('cello', wb, 193.4 - wb, 'D2', 40)

    # ---- the couple (193.34 to 203.18): warmth. B-flat, two piano voices in thirds (two earners); on "It has two" the
    # door chord in full, its lower half then its upper half, laid side by side; left open ----------------------------
    two = C['it_has_two']
    swell('strings', [(193.3, 28), (194.6, 46), (197.5, 44), (two - 0.3, 42), (two + 0.75, 88), (202.95, 80), (203.7, 40)])
    swell('cello', [(193.3, 30), (194.8, 44), (two, 42), (two + 0.75, 66), (203.7, 30)])
    add('strings', 193.36, 197.56 - 193.36, 'F3 A3 D4', 40)
    add('cello', 193.36, 197.56 - 193.36, 'Bb2', 42)
    add('cello', 193.36, 197.56 - 193.36, 'Bb1', 38)
    add('strings', 197.56, two - 197.56 + 0.1, 'F3 C4 G4', 40)
    add('cello', 197.56, two - 197.56 + 0.1, 'C3', 40)
    for t, p, v in ((194.00, 'D4 F4', 30), (195.44, 'E4 G4', 31), (196.74, 'F4 A4', 32), (198.32, 'E4 G4', 30), (199.72, 'D4 F4', 29), (200.52, 'C4 E4', 28)):
        add('piano', t, 1.5, p, v)
    add('strings', two, 204.2 - two, 'Bb2 F3 A3 C4 E4', 48)
    add('cello', two, 204.2 - two, 'Bb1', 40)
    add('piano', two + 0.02, 3.2, 'Bb2 F3 A3', 46, roll=0.09)
    add('piano', W('c1_09.2', 'two'), 2.9, 'C4 E4', 46, roll=0.11)
    add('celesta', W('c1_09.2', 'two') + 0.20, 2.2, 'E6', 30)

    # ---- 1981 (203.18 to 217.61): amber. The early eighties look easier (F over D); the third stack's figure lands on
    # "3.6" on D5+F5, and under it the cello takes the wall's first half step (D to E-flat): the next chapter's question
    am, k36 = C['c1_amber'], C['stack_81']
    swell('strings', [(203.6, 40), (204.8, 34), (206.2, 40), (209.0, 34), (209.8, 40), (am + 1.0, 36), (k36 + 0.6, 48), (216.6, 30), (217.5, 6)])
    swell('cello', [(203.6, 30), (204.8, 36), (am + 1.0, 36), (k36 + 0.5, 44), (k36 + 1.4, 54), (216.8, 30), (217.5, 4)])
    add('strings', 204.10, 205.50 - 204.10, 'D3 F3 A3', 36)
    add('strings', 205.50, am - 0.4 - 205.50, 'F3 A3 C4', 36)
    add('cello', 204.10, am - 0.4 - 204.10, 'D2', 36)
    add('piano', 209.30, 1.6, 'A4', 26)                       # the pause: the middle note, alone
    add('strings', am - 0.4, 217.5 - (am - 0.4), 'D3 A3 F4', 40)
    add('cello', am - 0.4, k36 + 0.55 - (am - 0.4), 'D2', 40)
    clock(k36, ['A4', 'D5', 'F5'], 'D5 F5', gap=0.45, last_gap=0.60, short='E5', cel='D6')
    add('cello', k36 + 0.55, 217.4 - (k36 + 0.55), 'Eb2', 44)

    # ---- the chapter card (217.61 to 220.87): a breath, then a short open phrase: the clock's first steps over the door
    # chord, ending on its raised eleventh (E), unresolved ---------------------------------------------------------------
    c2 = C['card2']
    swell('strings', [(c2 - 0.1, 14), (c2 + 0.9, 74), (219.8, 70), (220.75, 6)])
    swell('cello', [(c2 - 0.1, 14), (c2 + 0.9, 64), (220.75, 6)])
    add('strings', c2 + 0.05, 220.80 - c2 - 0.05, 'F3 A3 D4', 50)
    add('cello', c2 + 0.05, 220.80 - c2 - 0.05, 'Bb2', 48)
    add('cello', c2 + 0.05, 220.80 - c2 - 0.05, 'Bb1', 40)
    for t, s, v in ((c2 + 0.15, 'A4', 46), (c2 + 0.60, 'D5', 48), (c2 + 1.05, 'E5', 52)):
        add('piano', t, 1.9 if s == 'E5' else 0.8, s, v)
    add('piano', c2 + 0.15, 2.4, 'Bb2 F3', 40)
    add('celesta', c2 + 1.06, 1.6, 'E6', 28)


# ---- MIDI and rendering --------------------------------------------------------------------------------------------------
def channel_of(stem, note):
    for i, (bank, prog, lo, hi, pan, vol, expr) in enumerate(STEMS[stem]):
        if lo <= note <= hi:
            return i
    return 0


def midi_events(stem):
    ev = []
    chans = STEMS[stem]
    ex = sorted(EXPR[stem]) or [(0.0, 100.0)]
    for ch, (bank, prog, lo, hi, pan, vol, expr) in enumerate(chans):
        ev.append((0.0, 0, mido.Message('control_change', control=0, value=bank, channel=ch)))
        ev.append((0.0, 0, mido.Message('program_change', program=prog, channel=ch)))
        ev.append((0.0, 0, mido.Message('control_change', control=7, value=vol, channel=ch)))
        if TRIM.get(stem):                                     # the rebalance: channel volume ~ 40 log10(CC7/127) dB
            pts = TRIM[stem]
            last = vol
            for t in np.arange(pts[0][0], pts[-1][0] + 0.05, 0.05):
                v = int(round(min(127, max(1, vol * 10 ** (np.interp(t, [a for a, _ in pts], [b for _, b in pts]) / 40)))))
                if v != last:
                    ev.append((float(t), 1, mido.Message('control_change', control=7, value=v, channel=ch)))
                    last = v
        ev.append((0.0, 0, mido.Message('control_change', control=10, value=int(64 + 63 * pan), channel=ch)))
        ev.append((0.0, 0, mido.Message('control_change', control=64, value=0, channel=ch)))
        if expr:
            # Expressive presets ignore velocity: their loudness and tone follow CC2 alone. The score was written as
            # velocity x swell (a General MIDI player: level ~ 40 log10(vel/127) + 40 log10(swell/127) dB), and CC2
            # moves these presets by about 30 log10(CC2/127) dB, so CC2 = K (vel/127 . swell/127)^(4/3) keeps the
            # written dynamics. vel is the velocity of the channel's latest chord, eased over 0.15 s.
            ev.append((0.0, 0, mido.Message('control_change', control=11, value=127, channel=ch)))
            ons = sorted((t, vel) for (t, d, note, vel) in NOTES[stem] if channel_of(stem, note) == ch)
            ts = np.arange(0.0, DUR, 0.05)
            sw = np.interp(ts, [a for a, _ in ex], [b for _, b in ex])
            if ons:
                vt = np.array([a for a, _ in ons])
                vv = np.array([b for _, b in ons], float)
                idx = np.clip(np.searchsorted(vt, ts, side='right') - 1, 0, len(vv) - 1)
                vel = vv[idx]
                k = 3
                vel = np.convolve(np.pad(vel, k, mode='edge'), np.ones(2 * k + 1) / (2 * k + 1), 'valid')
            else:
                vel = np.full_like(ts, 64.0)
            cc2 = np.clip(np.round(127 * EXPR_K * (np.maximum(sw, 0) / 127 * vel / 127) ** (4 / 3)), 1, 127).astype(int)
            last = -1
            for t, v in zip(ts, cc2):
                if v != last:
                    ev.append((float(t), 1, mido.Message('control_change', control=2, value=int(v), channel=ch)))
                    last = v
            continue
        ev.append((0.0, 0, mido.Message('control_change', control=11, value=int(ex[0][1]), channel=ch)))
        for (ta, va), (tb, vb) in zip(ex, ex[1:]):           # expression ramps in 50 ms steps
            if tb <= ta:
                continue
            for t in np.arange(ta, tb, 0.05):
                v = int(round(va + (vb - va) * (t - ta) / (tb - ta)))
                ev.append((float(t), 1, mido.Message('control_change', control=11, value=max(1, min(127, v)), channel=ch)))
        ev.append((ex[-1][0], 1, mido.Message('control_change', control=11, value=max(1, min(127, int(ex[-1][1]))), channel=ch)))
    # notes; a repeated pitch on one channel ends the earlier note just before the next begins
    per = {}
    for (t, d, note, vel) in sorted(NOTES[stem]):
        if t >= DUR:
            continue
        ch = channel_of(stem, note)
        if stem == 'piano':                                    # the Mellow Grand's upper register speaks louder than
            vel = vel * (0.80 if note >= 72 else 0.92 if note >= 60 else 1.0 if note >= 48 else 1.15)   # the GM piano's
            vel = vel * 10 ** (upper_db(note) / 40)
        per.setdefault((ch, note), []).append([t, min(t + d, DUR), max(1, min(127, int(round(vel))))])
    for (ch, note), lst in per.items():
        for a, b in zip(lst, lst[1:]):
            if a[1] > b[0] - 0.012:
                a[1] = max(a[0] + 0.03, b[0] - 0.012)
        for t, e, vel in lst:
            ev.append((t, 2, mido.Message('note_on', note=note, velocity=int(vel), channel=ch)))
            ev.append((e, 0, mido.Message('note_off', note=note, velocity=0, channel=ch)))
    ev.sort(key=lambda e: (e[0], e[1]))
    return ev


def write_midi(stem, path):
    mid = mido.MidiFile(ticks_per_beat=480)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=1000000))          # one beat = one second, so ticks are 1/480 s
    tr.append(mido.MetaMessage('track_name', name=stem))
    now = 0
    for t, _, msg in midi_events(stem):
        tick = int(round(t * 480))
        msg.time = max(0, tick - now)
        now = max(now, tick)
        tr.append(msg)
    mid.save(path)
    return mid


def write_all_midi(path):
    """One file with a track per stem (channels renumbered so the stems do not collide), for reading the score."""
    mid = mido.MidiFile(ticks_per_beat=480, type=1)
    base = 0
    for stem in STEMS:
        tr = mido.MidiTrack()
        mid.tracks.append(tr)
        tr.append(mido.MetaMessage('set_tempo', tempo=1000000))
        tr.append(mido.MetaMessage('track_name', name=stem))
        now = 0
        for t, _, msg in midi_events(stem):
            m = msg.copy(channel=(msg.channel + base) % 16 if (msg.channel + base) % 16 != 9 else 15)
            tick = int(round(t * 480))
            m.time = max(0, tick - now)
            now = max(now, tick)
            tr.append(m)
        base += len(STEMS[stem])
    mid.save(path)


def hall_ir(seed, rt60=2.4):
    """score.hall's impulse response, built exactly as score.hall builds it (applied here by overlap-add)."""
    rng = np.random.default_rng(seed)
    n = int(3.6 * SR)
    t = np.arange(n) / SR
    lo = synth.band(rng.standard_normal(n), 120, 1400) * np.exp(-t * 6.91 / rt60)
    hi = synth.band(rng.standard_normal(n), 1400, 7000) * np.exp(-t * 6.91 / (0.55 * rt60))
    ir = np.concatenate([np.zeros(int(0.028 * SR)), (lo + 0.7 * hi) * synth.smooth(t / 0.06)])
    return ir / np.sqrt((ir ** 2).sum())


def lowpass(x, fc):
    """score.lowpass, a channel at a time (in place)."""
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    g = 1.0 / np.sqrt(1.0 + (f / fc) ** 4)
    for c in range(x.shape[1]):
        x[:, c] = np.fft.irfft(np.fft.rfft(x[:, c]) * g, len(x))
    return x


def fluid(mid_path, wav_path):
    env = dict(os.environ, LD_LIBRARY_PATH=FLUID_LIB)
    subprocess.run([FLUID, '-ni', '-q', '-g', '0.5', '-R', '0', '-C', '0', '-r', str(SR), '-o', 'audio.file.format=float', '-F', wav_path, SF2, mid_path],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)
    a, sr = sf.read(wav_path, always_2d=True)
    open(wav_path, 'w').close()                                # the scratch render is emptied once read
    assert sr == SR
    out = np.zeros((int(round(DUR * SR)), 2))
    m = min(len(a), len(out))
    out[:m] = a[:m]
    return out


# stem gains, set so that over the approved opening (0 to 84.5 s) each stem sits at the approved stem's loudness
# (measured against the renders backup's score_<stem>_wet.flac by calibrate()); harp has no approved stem.
GAIN = {'piano': 1.0, 'celesta': 0.55, 'strings': 0.85, 'cello': 0.95, 'pizz': 0.80, 'harp': 0.50}
GAIN_FILE = os.path.join(HERE, 'score_a_gains.json')


LIVE = {}


def live_cues(out_dir):
    """The cues the picture gives (events_a.score_cues()), read in a separate process (the picture modules are large)
    and kept in OUT_DIR/cues_from_picture.json; {} if the picture modules cannot be imported."""
    path = os.path.join(out_dir or '.', 'cues_from_picture.json')
    r = subprocess.run([sys.executable, os.path.join(HERE, 'events_a.py'), 'cues', path], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if r.returncode != 0 or not os.path.exists(path):
        print('score_a: live cues unavailable (%s); using the defaults' % r.stderr.strip().splitlines()[-1:])
        return {}
    return {k: v for k, v in json.load(open(path)).items() if k in CUES}


def load_cues(path, live=True, out_dir=None):
    C = dict(CUES)
    LIVE.clear()
    if live:
        LIVE.update(live_cues(out_dir))
        C.update(LIVE)
    if path:
        for k, v in json.load(open(path)).items():
            if k not in C:
                raise KeyError('unknown cue %r (known: %s)' % (k, ', '.join(sorted(C))))
            C[k] = v
    return C


def compose(cues_path=None, live=True, out_dir=None):
    for d in (NOTES, EXPR):
        for k in d:
            d[k].clear()
    for k in approved.NOTES:
        approved.NOTES[k].clear()
        approved.EXPR[k].clear()
    C = load_cues(cues_path, live, out_dir)
    opening(C)
    chapter1(C)
    return C


def build(out_dir, cues_path=None, stems=None, live=True):
    os.makedirs(out_dir, exist_ok=True)
    C = compose(cues_path, live, out_dir)
    gains = dict(GAIN)
    if os.path.exists(GAIN_FILE):
        gains.update(json.load(open(GAIN_FILE)))
    write_all_midi(os.path.join(out_dir, 'score_all.mid'))
    nn = int(round(DUR * SR))
    mix = np.zeros((nn, 2))
    tt = np.arange(nn) / SR
    tail = (1 - synth.smooth((tt - 220.62) / 0.25))[:, None]          # nothing rings past the section's end
    info = {}
    for i, stem in enumerate(STEMS):
        if stems and stem not in stems:
            s, _ = sf.read(os.path.join(out_dir, 'score_%s_wet.flac' % stem), always_2d=True)
            old = json.load(open(os.path.join(out_dir, 'score_report.json')))['stems'][stem]
            if abs(gains[stem] - old['gain']) > 1e-6:
                s = s * (gains[stem] / old['gain'])
                sf.write(os.path.join(out_dir, 'score_%s_wet.flac' % stem), np.clip(s, -1, 1), SR, subtype='PCM_24')
                d, _ = sf.read(os.path.join(out_dir, 'score_%s_dry.flac' % stem), always_2d=True)
                sf.write(os.path.join(out_dir, 'score_%s_dry.flac' % stem), np.clip(d * (gains[stem] / old['gain']), -1, 1), SR, subtype='PCM_24')
            s = s[:nn]
            mix[:len(s)] += s
            info[stem] = dict(old, gain=gains[stem])
            continue
        mp = os.path.join(out_dir, 'score_%s.mid' % stem)
        write_midi(stem, mp)
        raw = fluid(mp, os.path.join(out_dir, '_fluid_%s.wav' % stem))
        from scipy.signal import oaconvolve
        dry = lowpass(raw, TONE[stem])
        rev = np.stack([oaconvolve(dry[:, 0], hall_ir(40 + 2 * i))[:len(dry)], oaconvolve(dry[:, 1], hall_ir(41 + 2 * i))[:len(dry)]], axis=1)
        rev *= np.sqrt(np.mean(dry ** 2) / (np.mean(rev ** 2) + 1e-12))
        s = (dry * (1 - WET[stem]) + rev * WET[stem]) * gains[stem] * tail
        del rev
        sf.write(os.path.join(out_dir, 'score_%s_dry.flac' % stem), np.clip(dry * gains[stem] * tail, -1, 1), SR, subtype='PCM_24')
        sf.write(os.path.join(out_dir, 'score_%s_wet.flac' % stem), np.clip(s, -1, 1), SR, subtype='PCM_24')
        mix += s
        info[stem] = {'notes': len(NOTES[stem]), 'peak_dbfs': round(float(20 * np.log10(np.abs(s).max() + 1e-12)), 1), 'gain': gains[stem]}
    sf.write(os.path.join(out_dir, 'score.wav'), mix.astype(np.float32), SR, subtype='FLOAT')
    json.dump({'cues': C, 'cues_from_picture': sorted(LIVE), 'cues_default': sorted(k for k in C if k not in LIVE), 'trim_db': TRIM,
               'stems': info, 'soundfont': SF2}, open(os.path.join(out_dir, 'score_report.json'), 'w'), indent=1)
    return mix


def calibrate(out_dir, ref_dir='/dev/shm/w/sound_a/ref'):
    """Match each stem's loudness over 0 to 84.5 s to the approved stem's (ref score_<stem>_wet.flac): the median of the
    level differences in 2 s windows where the approved stem sounds (what is heard: a passage, not a decaying tail; and
    no single passage decides). Writes score_a_gains.json next to this file."""
    gains = {}
    used = json.load(open(os.path.join(out_dir, 'score_report.json')))['stems']        # the gains the renders carry
    for stem in ('piano', 'strings', 'cello', 'pizz', 'celesta'):
        ref, _ = sf.read(os.path.join(ref_dir, 'score_%s_wet.flac' % stem), always_2d=True)
        new, _ = sf.read(os.path.join(out_dir, 'score_%s_wet.flac' % stem), always_2d=True)
        m = int(84.5 * SR)
        win = 2 * SR
        r = np.sqrt((ref[:m].mean(1)[:m // win * win].reshape(-1, win) ** 2).mean(1))
        x = np.sqrt((new[:m].mean(1)[:m // win * win].reshape(-1, win) ** 2).mean(1))
        act = (r > r.max() * 10 ** (-40 / 20)) & (x > 1e-7)
        cur = used[stem]['gain']
        ratio = 10 ** (np.median(20 * np.log10(r[act] / x[act])) / 20)
        gains[stem] = round(float(cur * ratio), 4)
        print('%-8s approved %.1f dB, new %.1f dB -> gain %.3f' % (stem, 20 * np.log10(np.sqrt((r[act] ** 2).mean())), 20 * np.log10(np.sqrt((x[act] ** 2).mean())), gains[stem]))
    gains['harp'] = calibrate_harp(out_dir)
    old = json.load(open(GAIN_FILE)) if os.path.exists(GAIN_FILE) else {}
    old.update(gains)
    json.dump(old, open(GAIN_FILE, 'w'), indent=1)


def calibrate_harp(out_dir, lift_db=3.0):
    """The harp has no approved stem. Its two chords (the blueprint unrolled; "2,500") are accents: each chord's loudest
    half second sits lift_db over the blueprint's bed (strings, cello, pizzicato: their median half-second level over
    the same shot) -> the harp's gain."""
    win = SR // 2
    a, b = int(115.9 * SR), int(142.2 * SR)

    def lv(x):
        x = x[a:b].mean(1)
        k = len(x) // win
        return np.sqrt((x[:k * win].reshape(k, win) ** 2).mean(1)) + 1e-12
    bed = sum(sf.read(os.path.join(out_dir, 'score_%s_wet.flac' % s), always_2d=True)[0] for s in ('strings', 'cello', 'pizz'))
    harp, _ = sf.read(os.path.join(out_dir, 'score_harp_wet.flac'), always_2d=True)
    hb, hh = lv(bed), lv(harp)
    target = 20 * np.log10(np.median(hb)) + lift_db
    peaks = np.sort(hh)[-2:]                                   # the two chords
    cur = json.load(open(os.path.join(out_dir, 'score_report.json')))['stems']['harp']['gain']
    g = round(float(cur * 10 ** ((target - 20 * np.log10(peaks.mean())) / 20)), 4)
    print('harp     bed %.1f dB, chords %.1f dB -> gain %.3f (chords %.0f dB over the bed)' % (20 * np.log10(np.median(hb)), 20 * np.log10(peaks.mean()), g, lift_db))
    return g


if __name__ == '__main__':
    args = sys.argv[1:]
    cues = None
    if '--cues' in args:
        i = args.index('--cues')
        cues = args[i + 1]
        del args[i:i + 2]
    live = '--no-live' not in args
    if not live:
        args.remove('--no-live')
    stems = None
    if '--stems' in args:
        i = args.index('--stems')
        stems = args[i + 1].split(',')
        del args[i:i + 2]
    if args and args[0] == 'calibrate':
        calibrate(args[1])
    else:
        m = build(args[0], cues, stems, live)
        print('score peak %.1f dBFS' % (20 * np.log10(np.abs(m).max() + 1e-12)))
