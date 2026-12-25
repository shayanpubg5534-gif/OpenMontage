#!/usr/bin/env python3
"""Section A's effects engine: EVENTS lists [(film seconds, 'action'), ...] in, one stereo effects stem out.

Every sound is made here from noise and decaying resonances (modal synthesis), except the footsteps and the door's
open and close, which since r2 are real recordings (Kenney "RPG Audio", CC0, vendored in samples/kenney/). No
generator is used. Each is modelled on what physically makes the sound, and kept short:
  paper slide   friction hiss whose brightness follows the speed, plus the stick-slip grain of fibres on glass;
  paper tear    fibres breaking (a crackle whose density follows the tear) over the sheet's own rip;
  scissors      blades shearing (a metallic hiss with blade modes), the paper cut (a crackle), the blades meeting;
  stamp         a short fall of air, the wooden block's knock, the rubber's squash, the table's thump, the lift's peel;
  brass pin     the point piercing paper, the needle into the felt, the domed head seating (small brass modes);
  split-flap    each leaf a plastic click and a housing knock, a run of leaves landing on the event's time;
  string tie    the string drawn round the bundle (a friction zip with a faint tone), two tugs, the knot settling;
  envelope      the cushion of air, the paper's slap, the contents' soft thump, a settle;
  footsteps     recorded steps (r2; the r1 synthesis is kept as footstep_synth);
  door          recorded open and close (r2; door_synth kept); or a paper door sliding on its track (synthesized);
  window light  a distant switch, the filament's tick and a brief electrical bloom (or its decay when it goes dark);
  receipt       a paper roll unwinding: a tick a turn, friction, the free end's flutter, the end laid flat;
  lamp hum      a bed per lamp colour (gold, amber, teal, white) cross-faded at each change, with the relay's click.

    PYTHONPATH=/dev/shm/pylib python3 fx_a.py EVENTS_FILE [EVENTS_FILE ...] OUT_DIR [--dur 220.87] [--no-beds]
      EVENTS_FILE: a .py file defining EVENTS (and optionally BEDS), or .json {"events": [...], "beds": [...]};
      an event is (t, 'action') or (t, 'action', {'sound': name, 'gain_db': x, 'pan': p, 'dur': d, ...}).
      -> OUT_DIR/effects_raw.wav (before the mix's levelling) and OUT_DIR/fx_cues.json (what was placed where)
    fx_a.py --list   prints the sound names and the words that select them.
    fx_a.py --plan EVENTS_FILE ...   prints which sound each event gets (no rendering): check a new list with this.
"""
import json
import math
import os
import re
import runpy
import sys
import zlib

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import synth                       # noqa: E402
from synth import SR, band, decay, smooth, bell, swept, layer, Desk, conv_same   # noqa: E402

DUR = 220.87
TAU = 2 * math.pi


# ---- building blocks -----------------------------------------------------------------------------------------------------
def N(d):
    return max(1, int(d * SR))           # truncated, as synth.py does, so lengths agree


def burst(rng, dur, lo, hi, tau, attack=0.0004):
    n = N(dur)
    return band(rng.standard_normal(n), lo, hi) * decay(n, tau, attack)


def modal(rng, dur, spec, jitter=0.015, attack=0.0002):
    """Decaying resonances: spec [(freq, tau, amp)]. Each mode a little detuned, with a random phase."""
    n = N(dur)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for f, tau, a in spec:
        f = f * (1 + rng.uniform(-jitter, jitter))
        if f >= SR / 2 * 0.95:
            continue
        out += a * np.sin(TAU * f * t + rng.uniform(0, TAU)) * np.exp(-t / tau)
    m = max(1, int(attack * SR))
    out[:m] *= np.linspace(0, 1, m)
    return out


def at(sig, t, total):
    """Place sig at t seconds inside an array of total seconds."""
    out = np.zeros(N(total))
    i = int(round(t * SR))
    if i < len(out):
        m = min(len(sig), len(out) - i)
        out[i:i + m] += sig[:m]
    return out


def fade_end(x, d=0.04):
    m = min(len(x), N(d))
    x = x.copy()
    x[-m:] *= np.linspace(1, 0, m) ** 2
    return x


def unit(x):
    return x / (np.abs(x).max() + 1e-12)


def norm(x, peak=1.0):
    return x * (peak / (np.abs(x).max() + 1e-12))


def crackle(rng, dur, rate, lo=1500.0, hi=9000.0, sigma=0.7, grain=0.0012):
    """A Poisson run of tiny clicks: rate (clicks per second) is a function of u in 0..1. Each click is a grain of
    band-limited noise; amplitudes are log-normal, so a few fibres snap louder than the rest."""
    n = N(dur)
    u = np.arange(n) / max(n - 1, 1)
    r = rate(u) if callable(rate) else np.full(n, float(rate))
    p = np.clip(r / SR, 0, 1)
    hits = rng.random(n) < p
    amps = np.exp(rng.normal(0, sigma, n)) * hits
    out = np.zeros(n)
    for k in range(3):                                   # three grain shapes, so the clicks are not all alike
        g = burst(rng, grain * (0.6 + 0.6 * k), lo * (0.8 + 0.3 * k), hi, grain * (0.25 + 0.15 * k), 0.0001)
        sel = amps * (rng.integers(0, 3, n) == k)
        if sel.any():
            out += synth.convolve(sel, g)
    return out


def profile(kind, n):
    u = np.arange(n) / max(n - 1, 1)
    if kind == 'ease_out':                               # thrown on, then settling: fast, then slower
        return smooth(u / 0.07) * (1 - u) ** 1.3
    if kind == 'ease_in':
        return u ** 1.3 * smooth((1 - u) / 0.07)
    if kind == 'even':
        return np.sin(np.pi * u) ** 0.5
    return np.sin(np.pi * u) ** 1.1                      # ease in and out


# ---- the sounds ------------------------------------------------------------------------------------------------------------
def paper_slide(rng, dur=0.6, kind='ease_out', weight=1.0, bright=1.0, grain=1.0, settle=True):
    """Paper drawn over glass or card. The hiss gets brighter and louder with speed; the stick-slip of fibres on the
    surface gives the grain; a heavier sheet adds the low flex of its body; it ends with a soft settle."""
    dur = max(0.08, dur)
    n = N(dur)
    v = profile(kind, n)
    vf = lambda x: np.interp(x, np.linspace(0, 1, n), v)      # noqa: E731
    hiss = swept(rng, dur, lambda x: 1100 + 2600 * bright * vf(x), width=0.85, lo=400, hi=11000, bands=12) * (v ** 0.9)
    grit = crackle(rng, dur, lambda x: 40 + 1100 * vf(x) * grain, 1800, 9000, 0.6, 0.0009)
    body = band(rng.standard_normal(n), 90, 650) * v * (0.6 + 0.4 * unit(band(rng.standard_normal(n), 3, 18)))
    out = 0.65 * norm(hiss) + 0.35 * norm(grit) * grain + 0.28 * weight * norm(body)
    if settle:
        out = layer(out, at(tap(rng, 0.4 * weight, 0.6), dur - 0.01, dur + 0.12))
    return norm(out)


def tap(rng, weight=1.0, bright=1.0):
    """Paper or card set down on the glass: the slap of the sheet, a little air pushed out, the glass's dull knock."""
    s = burst(rng, 0.05, 350, 4200 * bright, 0.009)
    knock = modal(rng, 0.12, [(190, 0.03, 0.5), (520, 0.012, 0.25), (2350, 0.006, 0.05 * bright)])
    air = band(rng.standard_normal(N(0.04)), 80, 500) * bell(N(0.04), 0.3)
    return norm(layer(0.8 * norm(s), weight * 0.55 * norm(knock), 0.15 * norm(air)))


def card_set(rng, weight=1.0):
    """A stiffer card laid down: the edge touches first, then the face."""
    a = tap(rng, 0.5 * weight, 1.1)
    b = tap(rng, weight, 0.8)
    return norm(layer(0.45 * a, at(b, 0.018 + rng.uniform(0, 0.01), 0.2)))


def tear(rng, dur=0.45, perforated=False, pops=10):
    """Paper torn: fibres breaking as the tear runs (crackle), the sheet's own rip in the low mids, the piece springing
    free at the end. Along a perforation the breaks bunch at the holes."""
    n = N(dur)
    if perforated:
        centres = (np.arange(pops) + 0.5) / pops + rng.uniform(-0.02, 0.02, pops)
        rate = lambda u: 300 + 9000 * np.exp(-0.5 * ((u[:, None] - centres[None, :]) / 0.012) ** 2).sum(1)   # noqa: E731
    else:
        rate = lambda u: 400 + 5200 * smooth(u / 0.25) * (1 - 0.6 * u)                                        # noqa: E731
    fib = crackle(rng, dur, rate, 1300, 10000, 0.8, 0.0011)
    env = np.sqrt(np.maximum(conv_same(fib ** 2, np.ones(N(0.012)) / N(0.012)), 0.0))
    rip = band(rng.standard_normal(n), 450, 3200) * env
    free = modal(rng, 0.08, [(160, 0.02, 1.0), (430, 0.01, 0.4)])
    return norm(layer(0.7 * norm(fib), 0.45 * norm(rip), at(0.18 * free, dur - 0.03, dur + 0.06)))


def scissors_open(rng):
    """The blades opening: a light metallic slide and a short ring of the steel."""
    slide = band(rng.standard_normal(N(0.06)), 3500, 12000) * bell(N(0.06), 0.4)
    ring = modal(rng, 0.25, [(2870, 0.05, 0.6), (4630, 0.035, 0.4), (7120, 0.02, 0.25)])
    return norm(layer(0.6 * norm(slide), at(0.35 * ring, 0.04, 0.3)))


def snip(rng):
    """One cut: the blades shear (a bright metallic hiss with the blades' modes), the paper parts between them (a short
    crackle), the blades meet at the pivot (a hard click with a steel ring), the dark handles knock."""
    shear = band(rng.standard_normal(N(0.035)), 4000, 14000) * smooth(np.arange(N(0.035)) / N(0.035) / 0.7)
    cut = crackle(rng, 0.03, lambda u: 3000 + 9000 * u, 1500, 9000, 0.6, 0.0008)
    click = layer(burst(rng, 0.01, 2500, 14000, 0.0012, 0.0001),
                  modal(rng, 0.2, [(3150, 0.028, 1.0), (4870, 0.020, 0.7), (6930, 0.014, 0.5), (9400, 0.008, 0.3), (12100, 0.005, 0.2)]) * 0.35)
    handle = modal(rng, 0.06, [(420, 0.012, 1.0), (760, 0.007, 0.5)])
    out = layer(0.35 * norm(shear), at(0.55 * norm(cut), 0.012, 0.3), at(norm(click), 0.034, 0.35), at(0.25 * norm(handle), 0.036, 0.35))
    return norm(out), 0.034                                # the click lands on the event's time


def stamp(rng, lift=True):
    """A rubber stamp pressed onto paper over the glass: a short fall of air, the block's wooden knock, the rubber's
    squash, the table's low thump and a faint glass tick; the hand rocks it once; then the inked rubber peels away."""
    pre = 0.11
    air = band(rng.standard_normal(N(pre)), 120, 900) * smooth(np.arange(N(pre)) / N(pre)) ** 2
    knock = modal(rng, 0.2, [(410, 0.022, 1.0), (960, 0.014, 0.55), (1630, 0.008, 0.35), (2700, 0.004, 0.2)])
    squash = burst(rng, 0.08, 150, 1600, 0.022)
    n = N(0.3)
    tt = np.arange(n) / SR
    thump = np.sin(TAU * np.cumsum(70 + 80 * np.exp(-tt / 0.012)) / SR) * decay(n, 0.04, 0.002)
    glass = modal(rng, 0.05, [(2240, 0.006, 1.0), (3710, 0.004, 0.6), (5150, 0.003, 0.4)])
    rock = layer(0.3 * modal(rng, 0.08, [(430, 0.015, 1.0), (1000, 0.008, 0.4)]), 0.2 * burst(rng, 0.03, 200, 1500, 0.01))
    hit = layer(0.75 * norm(knock), 0.5 * norm(squash), 0.45 * norm(thump), 0.08 * norm(glass), at(0.35 * norm(rock), 0.045, 0.2))
    parts = [0.06 * norm(air), at(hit, pre, pre + 0.4)]
    if lift:
        peel = layer(crackle(rng, 0.05, lambda u: 2500 * (1 - u), 900, 6000, 0.5, 0.001), 0.5 * burst(rng, 0.02, 300, 2500, 0.006))
        parts.append(at(0.22 * norm(peel), pre + 0.32, pre + 0.45))
    return norm(layer(*parts)), pre


def stamp_lift(rng):
    peel = layer(crackle(rng, 0.06, lambda u: 2500 * (1 - u), 900, 6000, 0.5, 0.001), 0.5 * burst(rng, 0.02, 300, 2500, 0.006))
    return norm(peel)


def pin(rng):
    """A brass drawing pin pressed in: the point pierces the paper (a few fibres), the needle slides into the felt
    under it, the domed head seats with a small, high brass ring and the thumb's soft thud."""
    pierce = crackle(rng, 0.012, 2200, 2000, 9000, 0.4, 0.0006)
    needle = band(rng.standard_normal(N(0.035)), 300, 1400) * decay(N(0.035), 0.012)
    seat = layer(burst(rng, 0.006, 1500, 9000, 0.0008, 0.0001),
                 modal(rng, 0.06, [(4820, 0.012, 1.0), (7310, 0.008, 0.6), (9870, 0.005, 0.35)]) * 0.45,
                 modal(rng, 0.06, [(180, 0.016, 1.0), (390, 0.008, 0.4)]) * 0.6)
    return norm(layer(0.5 * norm(pierce), at(0.3 * norm(needle), 0.006, 0.1), at(norm(seat), 0.03, 0.12))), 0.03


def leaf(rng, pitch=1.0, weight=1.0):
    """One leaf of a split-flap sign dropping onto the leaf below: a plastic click and the housing's knock."""
    click = layer(burst(rng, 0.006, 1200 * pitch, 9000, 0.0009, 0.0001),
                  modal(rng, 0.03, [(1720 * pitch, 0.006, 1.0), (2930 * pitch, 0.004, 0.7), (4400 * pitch, 0.0025, 0.5)]) * 0.6)
    housing = modal(rng, 0.05, [(210 * pitch, 0.012, 1.0), (520 * pitch, 0.006, 0.4)])
    return layer(norm(click), 0.35 * weight * norm(housing))


def flip(rng, leaves=7, interval=0.034, pitch=1.0, span=None, turns=1, flaps=2):
    """A mechanical flip: a run of leaves (slightly accelerating), the last landing louder on the event's time, with a
    tiny bounce. Returns (sound, pre) so the landing is placed on the event.
    With span (seconds from the flap's first movement to its landing, as the picture draws it): the mechanism trips at
    the start (a soft release tick), then `turns` turns (2 = through blank and on to the new reading), each one the
    `flaps` flaps of the sign (value and year, or the digits) clacking down within a few milliseconds; the last flap of
    the last turn lands exactly on the event's time, which is the frame of the word."""
    if span is not None:
        span = max(0.04, float(span))
        tail = 0.14
        tot = span + tail
        out = at(0.22 * norm(layer(burst(rng, 0.004, 2000, 9000, 0.0007, 0.0001), modal(rng, 0.02, [(3100 * pitch, 0.004, 1.0)]))), 0.0, tot)
        for k in range(turns):
            last = k == turns - 1
            tk = span * (k + 1) / turns
            g = 1.0 if last else 0.55
            for j in range(flaps):
                lead = j == flaps - 1
                dt = 0.0 if lead else rng.uniform(0.004, 0.016)
                lv = 1.0 if lead else rng.uniform(0.55, 0.8)
                out += at(leaf(rng, pitch * rng.uniform(0.97, 1.03) * (0.94 if last else 1.0), 1.4 if last else 0.9) * g * lv, tk - dt, tot)
        out += at(leaf(rng, pitch * 0.9, 0.5) * 0.15, span + 0.013, tot)
        return norm(out), span
    gaps = interval * (1.15 - 0.3 * np.linspace(0, 1, max(leaves - 1, 1))) * rng.uniform(0.9, 1.1, max(leaves - 1, 1))
    times = np.concatenate([[0.0], np.cumsum(gaps)])[:leaves]
    pre = times[-1]
    out = np.zeros(N(pre + 0.12))
    for k, t in enumerate(times):
        last = k == len(times) - 1
        g = 1.0 if last else 0.45 + 0.15 * rng.random()
        out += at(leaf(rng, pitch * (0.94 if last else rng.uniform(0.98, 1.04)), 1.4 if last else 0.8) * g, t, pre + 0.12)
    out += at(leaf(rng, pitch * 0.9, 0.5) * 0.18, pre + 0.013, pre + 0.12)
    return norm(out), pre


def string_tie(rng, dur=0.9):
    """A bundle tied with string: drawn round the paper (a friction zip with a faint tone as the string tautens), two
    tugs at the knot (a pull and the bundle's soft thump, a short thrum of the string), the knot settling."""
    d1 = 0.32
    n = N(d1)
    u = np.arange(n) / n
    zip_ = swept(rng, d1, lambda x: 1500 + 2200 * x, width=0.5, lo=700, hi=7000) * bell(n, 0.6, 0.8)
    f = 140 + 120 * u
    tone = sum(np.sin(TAU * k * np.cumsum(f) / SR) / k ** 1.4 for k in range(1, 9)) * bell(n, 0.75, 1.5)
    draw = layer(0.7 * norm(zip_), 0.12 * norm(band(tone, 120, 3000)))
    parts = [draw]
    for k, t in enumerate((d1 + 0.12, d1 + 0.34)):
        pull = band(rng.standard_normal(N(0.06)), 1200, 6000) * bell(N(0.06), 0.4)
        thump = modal(rng, 0.1, [(95, 0.03, 1.0), (240, 0.012, 0.4)])
        thrum = synth.pluck(rng, 220 * (1 + 0.04 * k), 0.25, 0.08, 0.2, 0.7)
        parts.append(at(layer(0.5 * norm(pull), 0.5 * norm(thump), 0.12 * norm(thrum)), t, dur))
    settle = crackle(rng, 0.12, lambda u: 500 * (1 - u), 1200, 6000, 0.5)
    parts.append(at(0.25 * norm(settle), d1 + 0.42, dur))
    return norm(layer(*parts))


def envelope_down(rng, weight=1.0):
    """An envelope with pay in it set down on the glass: a cushion of air pressed out, the paper's slap, the contents'
    soft thump, a moment of settling paper. Returns (sound, pre): the slap lands on the event."""
    pre = 0.08
    air = band(rng.standard_normal(N(pre + 0.03)), 60, 520) * smooth(np.arange(N(pre + 0.03)) / N(pre + 0.03)) ** 1.5
    slap = burst(rng, 0.05, 300, 3600, 0.011)
    thump = modal(rng, 0.12, [(110, 0.03, 1.0), (260, 0.014, 0.5)])
    settle = layer(*[at(burst(rng, 0.02, 1500, 6000, 0.004) * rng.uniform(0.3, 0.7), rng.uniform(0.04, 0.14), 0.2) for _ in range(4)])
    hit = layer(0.8 * norm(slap), 0.6 * weight * norm(thump), 0.15 * norm(settle))
    return norm(layer(0.25 * norm(air), at(hit, pre, pre + 0.25))), pre


def bundle_down(rng, weight=1.0):
    """A bundle of paper (a year of pay, tied) set down: heavier than an envelope, the edges of the notes ruffle."""
    e, pre = envelope_down(rng, 1.5 * weight)
    ruffle = crackle(rng, 0.09, lambda u: 1800 * (1 - u), 1500, 8000, 0.6)
    return norm(layer(e, at(0.2 * norm(ruffle), pre + 0.01, pre + 0.12))), pre


FOOT_PRE = 0.10                    # a footstep's sound starts this long before its heel strike (the leg's swing)


def footstep_synth(rng, weight=1.0, heel=True, scuff=0.5, shoe='leather'):
    """(r1, kept for reference; r2 uses the recorded steps in footstep() below.) One step of a person (a paper puppet on a paper sidewalk over the stage floor), heel to toe:
      the swing   the trouser or skirt brushing (a faint cloth swish) as the leg comes forward;
      the heel    the sole's edge meeting the paving: a short click shaped by the shoe (a harder, brighter heel for
                  'heel', a duller leather sole for 'leather'), the slab's knock, the body's weight arriving (a low
                  thump that falls in pitch), a few grains of grit crushed under it;
      the roll    60 to 110 ms later the ball of the foot comes down: softer, duller, with its own grit;
      the scuff   the sole leaving the ground (a short friction of the sole on the paving).
    Every step is a little different (level, timing, the slab's pitch). Returns (sound, FOOT_PRE): the heel strike
    lands on the event's time."""
    hard = shoe == 'heel'
    pre = FOOT_PRE
    roll = rng.uniform(0.065, 0.10) * (1.12 if weight > 1.05 else 1.0)
    br = rng.uniform(0.9, 1.1) * (1.3 if hard else 1.0)
    edge = burst(rng, 0.007, 450 * br, 6500 * br, (0.0009 if hard else 0.0016), 0.0001)
    if hard:
        edge = layer(edge, 0.35 * modal(rng, 0.03, [(2900 * rng.uniform(0.95, 1.05), 0.006, 1.0), (4700, 0.004, 0.5)]))
    slab = modal(rng, 0.09, [(300 * rng.uniform(0.9, 1.1), 0.013, 1.0), (610 * rng.uniform(0.95, 1.05), 0.008, 0.45), (1150, 0.004, 0.2)])
    n = N(0.14)
    tt = np.arange(n) / SR
    body = np.sin(TAU * np.cumsum(68 + 52 * np.exp(-tt / 0.012)) / SR) * decay(n, 0.030 * (1.15 if weight > 1.05 else 1.0), 0.003)
    grit = crackle(rng, 0.035, lambda u: 2600 * (1 - u), 2200, 9500, 0.7, 0.0007)
    strike = layer(0.72 * norm(edge), 0.42 * norm(slab), 0.55 * weight * norm(body), 0.16 * norm(grit))
    toe_edge = burst(rng, 0.012, 300, 3200 * br, 0.004, 0.0008)
    toe = layer(0.6 * norm(toe_edge), 0.22 * norm(modal(rng, 0.05, [(340 * rng.uniform(0.9, 1.1), 0.010, 1.0), (690, 0.006, 0.4)])),
                0.25 * weight * norm(body[:N(0.08)]), 0.12 * norm(crackle(rng, 0.03, lambda u: 1800 * (1 - u), 2200, 9000, 0.6, 0.0007)))
    m = N(0.07)
    sc = band(rng.standard_normal(m), 1200, 6500) * bell(m, 0.35, 1.2)
    k = N(pre + 0.05)
    swing = band(rng.standard_normal(k), 300, 2600) * bell(k, 0.55, 1.4)
    tot = pre + roll + 0.16
    parts = [at(0.05 * norm(swing), 0.0, tot), at(strike if heel else 0.45 * strike, pre, tot), at(0.40 * toe, pre + roll, tot),
             at(scuff * 0.14 * norm(sc), pre + roll + 0.03, tot)]
    return norm(layer(*parts)) * rng.uniform(0.84, 1.0), pre



# ---- recorded steps and doors (r2) ------------------------------------------------------------------------------------
# The user found the synthesized footsteps and door artificial. These are real recordings from Kenney's "RPG Audio"
# pack (CC0, kenney.nl; samples/kenney/License_RPG_Audio.txt): ten footsteps of a shoe on a hard floor (heel, then
# the ball of the foot) and four door closes and two door opens. Each step is the recording, chosen so the same one
# never plays twice running for a walker, its speed varied by up to 4 % and its level by up to 1.5 dB.
SAMPLES = os.path.join(HERE, 'samples', 'kenney')
FOOT_HIS = ['footstep00', 'footstep01', 'footstep02', 'footstep04', 'footstep06', 'footstep08', 'footstep09']   # duller
FOOT_HER = ['footstep03', 'footstep05', 'footstep07', 'footstep08']                                            # brighter
_SMP, _LAST = {}, {}
FOOT_GAIN = 10 ** (3.4 / 20)          # the recorded steps at the r1 steps' loudness (measured: 3.4 dB quieter at 1.0)


def smp(name):
    """A vendored recording, mono at SR, at a common loudness (the RMS of its loudest 20 ms is 0.25)."""
    if name not in _SMP:
        x, sr = sf.read(os.path.join(SAMPLES, name + '.ogg'), always_2d=True)
        x = x.mean(1)
        if sr != SR:
            from scipy.signal import resample_poly
            g = math.gcd(SR, sr)
            x = resample_poly(x, SR // g, sr // g)
        w = N(0.02)
        e = np.sqrt(np.convolve(x * x, np.ones(w) / w, 'same'))
        _SMP[name] = x * 0.25 / max(1e-9, e.max())
    return _SMP[name]


def onset(x, frac=0.1):
    """The first sample above frac of the peak (where the heel or the door meets the frame)."""
    return int(np.argmax(np.abs(x) > frac * np.abs(x).max()))


def vary(rng, x, speed):
    """Played speed x faster (pitch and length together, as a tape would)."""
    i = np.arange(0, len(x) - 1, speed)
    return np.interp(i, np.arange(len(x)), x)


def footstep(rng, weight=1.0, heel=True, scuff=0.5, shoe='leather'):
    """One recorded step. weight scales the level (a light step is a little quicker and higher); heel=False is a
    softer step (the ball of the foot first). Returns (sound, pre): the heel's contact lands on the event's time."""
    pool = FOOT_HER if shoe == 'heel' else FOOT_HIS
    pick = [p for p in pool if p != _LAST.get(shoe)]
    name = pick[int(rng.integers(len(pick)))]
    _LAST[shoe] = name
    x = vary(rng, smp(name), rng.uniform(0.96, 1.04) * (1.03 if weight < 0.9 else 1.0))
    x = x * FOOT_GAIN * 10 ** (rng.uniform(-1.5, 0.0) / 20.0) * min(1.0, weight) ** 0.5 * (1.0 if heel else 0.6)
    k = N(0.006)
    x[:k] *= np.linspace(0.0, 1.0, k) if onset(x) > k else 1.0
    tail = N(0.04)
    x[-tail:] *= np.linspace(1.0, 0.0, tail)
    return x, onset(x) / SR


DOOR_CLOSE = ['doorClose_1', 'doorClose_3', 'doorClose_4', 'doorClose_2']
DOOR_OPEN = ['doorOpen_1', 'doorOpen_2']
_DOORS = {'open': 0, 'close': 0}


def door(rng, kind='open'):
    """A door. open and close (r2): the recordings above, taken in turn, returning (sound, pre) with pre the time to
    the loudest moment (the door meeting its frame), which lands on the event's time. slide: a paper door on its
    track (made here, returns the sound alone)."""
    if kind in ('open', 'close'):
        pool = DOOR_OPEN if kind == 'open' else DOOR_CLOSE
        name = pool[_DOORS[kind] % len(pool)]
        _DOORS[kind] += 1
        x = vary(rng, smp(name), rng.uniform(0.98, 1.02))
        w = N(0.01)
        e = np.convolve(np.abs(x), np.ones(w) / w, 'same')
        return x, int(np.argmax(e)) / SR
    return door_synth(rng, kind)


def door_synth(rng, kind='open'):
    """(r1) A small wooden door in a paper house. open: the latch, then the hinge's creak (stick-slip pulses through the
    door's resonances), a breath of air. close: the frame's knock and the latch. slide: a paper door on its track."""
    if kind == 'slide':
        return norm(layer(paper_slide(rng, 1.0, 'in_out', 1.6, 0.6, 0.6, False), 0.3 * band(rng.standard_normal(N(1.0)), 50, 220) * bell(N(1.0), 0.5)))
    latch = layer(burst(rng, 0.006, 2000, 10000, 0.001, 0.0001), modal(rng, 0.08, [(2610, 0.018, 1.0), (4330, 0.012, 0.6), (6120, 0.007, 0.4)]) * 0.5)
    if kind == 'close':
        frame = modal(rng, 0.2, [(92, 0.05, 1.0), (205, 0.03, 0.6), (430, 0.015, 0.4), (980, 0.006, 0.2)])
        return norm(layer(norm(frame), at(0.5 * norm(latch), 0.03, 0.25)))
    d = 0.65
    n = N(d)
    u = np.arange(n) / n
    rate = 28 + 45 * np.sin(np.pi * u) + 8 * unit(band(rng.standard_normal(n), 1, 6))
    ph = np.cumsum(np.maximum(rate, 5)) / SR
    pulses = np.diff(np.floor(ph), prepend=0) * np.exp(rng.normal(0, 0.3, n))
    creak = sum(a * synth.convolve(pulses, modal(rng, 0.03, [(f, 0.006, 1.0)])) for f, a in ((430, 1.0), (910, 0.7), (1620, 0.5), (2710, 0.3)))
    creak = creak * bell(n, 0.4, 0.8)
    air = band(rng.standard_normal(n), 60, 400) * bell(n, 0.5)
    return norm(layer(0.7 * norm(latch), at(0.4 * norm(creak), 0.06, d + 0.1), at(0.15 * norm(air), 0.05, d + 0.1)))


def slide_track(rng, dur=1.4, stones=4, weight=1.6, land=True, leave=False, kind='in_out'):
    """A paper door in its frame (or a whole paper house) slid along the walk over the walk's paper stones:
      the start   static friction letting go: a small tick and the frame's creak;
      the run     the card base's friction on the paper (brighter and louder with speed) over a low rumble of the
                  stage floor carrying the weight;
      the stones  at each stone edge the base crosses, a soft double knock (the front of the base drops over the edge,
                  then the back), louder when it moves fast;
      the end     the frame comes to rest (a wooden knock and a short rattle of the door in it), or, if it leaves the
                  frame, the sound recedes instead (duller and quieter)."""
    dur = max(0.2, dur)
    n = N(dur)
    v = profile(kind, n)
    pos = np.cumsum(v)
    pos /= pos[-1]
    fr = paper_slide(rng, dur, kind, weight, 0.6, 0.6, False)
    rumble = band(rng.standard_normal(n), 45, 230) * v * (0.7 + 0.3 * unit(band(rng.standard_normal(n), 4, 14)))
    tot = dur + 0.35
    parts = [at(0.55 * norm(fr), 0.0, tot), at(0.38 * norm(rumble), 0.0, tot)]
    unstick = layer(burst(rng, 0.005, 800, 5000, 0.001, 0.0001), modal(rng, 0.06, [(520, 0.012, 1.0), (1240, 0.006, 0.4), (2350, 0.003, 0.2)]))
    parts.append(at(0.28 * norm(unstick), 0.0, tot))
    k_ = max(0, int(round(stones)))
    for k in range(k_):
        u = (k + 0.5) / k_
        i = int(np.searchsorted(pos, u))
        if i >= n - N(0.03):
            break
        sp = float(v[i] / (v.max() + 1e-9))
        ti = i / SR
        for j, g in ((0, 1.0), (1, 0.55)):
            knock = layer(modal(rng, 0.07, [(250 * rng.uniform(0.9, 1.1), 0.014, 1.0), (580 * rng.uniform(0.95, 1.05), 0.008, 0.5), (1320, 0.004, 0.25)]),
                          0.4 * burst(rng, 0.006, 600, 4000, 0.0012, 0.0001))
            parts.append(at((0.16 + 0.22 * sp) * g * norm(knock), ti + j * (0.02 + 0.05 * (1 - sp)), tot))
    if land and not leave:
        frame = modal(rng, 0.25, [(88, 0.05, 1.0), (196, 0.03, 0.6), (410, 0.015, 0.4), (930, 0.006, 0.2)])
        rattle = layer(*[at(modal(rng, 0.03, [(1650 * rng.uniform(0.9, 1.1), 0.005, 1.0), (2900, 0.003, 0.4)]) * (0.6 - 0.15 * q), 0.03 + 0.045 * q, 0.2) for q in range(3)])
        parts.append(at(0.62 * norm(layer(norm(frame), 0.25 * norm(rattle), 0.3 * burst(rng, 0.02, 300, 2500, 0.006))), dur - 0.01, tot))
    out = layer(*parts)
    if leave:                                             # it slides out of the frame: the sound recedes
        g = np.ones(len(out))
        a = int(0.55 * n)
        g[a:] = np.linspace(1.0, 0.12, len(out) - a) ** 1.5
        out = out * g
        out = layer(0.6 * out, 0.4 * band(out, 60, 2200))
    return norm(out)


def rustle_paper(rng, dur=0.35, weight=1.0):
    """An envelope of pay lifted or lowered in a hand: a few crisp crinkles as the paper flexes, the brush of paper
    on paper, a soft push of air and the contents' slight weight."""
    dur = max(0.12, dur)
    n = N(dur)
    crink = crackle(rng, dur, lambda u: 120 + 900 * np.sin(np.pi * u) ** 0.7, 1500, 8000, 0.8, 0.0012)
    sw = synth.rustle(rng, dur, 1400, 6500, 7)
    air = band(rng.standard_normal(n), 150, 900) * bell(n, 0.4, 1.0)
    return norm(layer(0.6 * norm(crink), 0.5 * norm(sw), 0.2 * weight * norm(air)))


def cloth(rng, dur=0.4):
    """A body turning or reaching: clothes brushing (a soft swish with a little texture)."""
    n = N(dur)
    s = band(rng.standard_normal(n), 250, 3000) * bell(n, 0.45, 1.3) * (0.7 + 0.3 * unit(band(rng.standard_normal(n), 6, 25)))
    g = crackle(rng, dur, lambda u: 300 * np.sin(np.pi * u), 1500, 6000, 0.6, 0.002)
    return norm(layer(norm(s), 0.25 * norm(g)))


def leaves(rng, dur=0.55):
    """A leafy branch brushing past the lens: leaves slapping and brushing (dense bright crackle), the branch's swing
    (a low swish)."""
    n = N(dur)
    env = bell(n, 0.45, 0.9)
    hits = crackle(rng, dur, lambda u: 200 + 2600 * np.sin(np.pi * u) ** 1.2, 1500, 10000, 0.9, 0.003)
    brush = band(rng.standard_normal(n), 2000, 9000) * env * (0.6 + 0.4 * unit(band(rng.standard_normal(n), 8, 30)))
    swing = band(rng.standard_normal(n), 120, 800) * env
    return fade_end(norm(layer(0.55 * norm(hits), 0.4 * norm(brush), 0.3 * norm(swing))), 0.08)


def glass_set(rng):
    """The clock's domed glass set onto its brass bezel: the rim touches (a small bright clink and the glass's own
    ring), the brass answers, the dome's body settles; a second, softer touch as it seats all round."""
    def hit(g):
        clink = burst(rng, 0.004, 2500, 12000, 0.0008, 0.0001)
        ring = modal(rng, 0.6, [(2210, 0.22, 1.0), (3570, 0.15, 0.6), (5230, 0.09, 0.45), (7350, 0.05, 0.3)], jitter=0.01)
        brass = modal(rng, 0.3, [(1840, 0.05, 1.0), (4170, 0.03, 0.5)])
        body = modal(rng, 0.1, [(420, 0.02, 1.0), (830, 0.01, 0.4)])
        return g * layer(0.6 * norm(clink), 0.3 * norm(ring), 0.3 * norm(brass), 0.3 * norm(body))
    return norm(layer(hit(1.0), at(hit(0.35), 0.045, 0.7)))


def pin_pull(rng):
    """A map pin pulled out of a card: the needle's friction leaving the fibres (a short rising squeak), the pop as it
    comes free. Returns (sound, pre): it comes free on the event's time."""
    d = 0.06
    n = N(d)
    fr = crackle(rng, d, lambda u: 600 + 3000 * u, 1800, 8000, 0.5, 0.0007)
    sq = band(rng.standard_normal(n), 900, 3500) * smooth(np.arange(n) / n / 0.6)
    pop = layer(burst(rng, 0.004, 1200, 8000, 0.0008, 0.0001), modal(rng, 0.05, [(4600, 0.01, 1.0), (7000, 0.006, 0.5)]) * 0.4)
    return norm(layer(0.5 * norm(fr), 0.3 * norm(sq), at(norm(pop), d, d + 0.06))), d


def toy_car(rng, dur=0.9):
    """A tiny paper car rolled into a garage bay: wheels on paper (a soft rumble turning with the wheels), the seams of
    the plan under them, a small stop."""
    n = N(dur)
    v = profile('ease_out', n)
    rate = 6 + 18 * v
    ph = np.cumsum(rate) / SR
    roll = band(rng.standard_normal(n), 150, 1500) * (0.6 + 0.4 * np.sin(TAU * ph) ** 2) * v ** 0.8
    seams = synth.convolve(np.diff(np.floor(ph * 2), prepend=0) * 0.5, modal(rng, 0.02, [(1900, 0.004, 1.0)]))
    stop = modal(rng, 0.06, [(700, 0.01, 1.0), (1500, 0.005, 0.4)])
    return norm(layer(0.7 * norm(roll), 0.2 * norm(seams), at(0.25 * norm(stop), dur - 0.02, dur + 0.08)))


def blade_score(rng, dur=0.9, strokes=4):
    """One square of paper scored round with a blade: four strokes (one a side), each a fine scratch of fibres parting
    under the point."""
    seg = dur / strokes
    out = np.zeros(N(dur + 0.05))
    for k in range(strokes):
        d = seg * 0.82
        n = N(d)
        fine = crackle(rng, d, lambda u: 2500 + 3000 * np.sin(np.pi * u), 2500, 11000, 0.5, 0.0005)
        hiss = band(rng.standard_normal(n), 3000, 9000) * bell(n, 0.5, 0.6)
        out += at(layer(0.6 * norm(fine), 0.4 * norm(hiss)) * (0.85 + 0.15 * rng.random()), k * seg, dur + 0.05)
    return norm(out)


def ratchet(rng, dur=0.8, rate=12.0):
    """A paper strip pulled out a notch at a time: the paper's friction and a ratchet's pawl clicking."""
    fr = paper_slide(rng, dur, 'even', 0.8, 0.9, 0.8, False)
    parts = [at(0.5 * norm(fr), 0.0, dur + 0.05)]
    t = 0.03
    while t < dur:
        click = layer(burst(rng, 0.003, 2000, 10000, 0.0006, 0.0001), modal(rng, 0.03, [(3600 * rng.uniform(0.97, 1.03), 0.005, 1.0), (5900, 0.003, 0.5)]) * 0.5)
        parts.append(at(0.5 * norm(click), t, dur + 0.05))
        t += rng.uniform(0.9, 1.1) / rate
    return norm(layer(*parts))


def shimmer(rng, dur=0.95):
    """A very light shimmer (a fine grid drawn over the plan): a high, soft sweep with a few glints."""
    n = N(dur)
    s = swept(rng, dur, lambda x: 3500 + 4000 * x, width=0.4, lo=2500, hi=12000, bands=10) * bell(n, 0.5, 1.0)
    g = crackle(rng, dur, lambda u: 400 * np.sin(np.pi * u), 4000, 11000, 0.4, 0.0005)
    return norm(layer(0.7 * norm(s), 0.3 * norm(g)))


def tab_flap(rng, fall=0.30):
    """A card tab released on its threads: the release (a tiny tick, on the event's time), the card falling open (a
    short swish of air), the threads catching it taut (a soft card snap, a thrum, a small bounce)."""
    rel = 0.25 * norm(layer(burst(rng, 0.004, 1500, 7000, 0.0008, 0.0001), modal(rng, 0.03, [(2400, 0.005, 1.0)])))
    n = N(fall)
    sw = band(rng.standard_normal(n), 400, 3000) * (np.arange(n) / n) ** 1.5
    snap = layer(burst(rng, 0.008, 600, 6000, 0.0018, 0.0001), modal(rng, 0.06, [(330, 0.012, 1.0), (880, 0.006, 0.4)]) * 0.5)
    thread = modal(rng, 0.12, [(190, 0.04, 1.0), (380, 0.02, 0.3)])
    tot = fall + 0.25
    return norm(layer(at(rel, 0.0, tot), at(0.25 * norm(sw), 0.0, tot), at(norm(snap), fall, tot), at(0.12 * norm(thread), fall, tot),
                      at(0.3 * norm(snap), fall + 0.11, tot)))


def stand(rng, weight=0.6):
    """A card tab stood up on the glass: its foot touches (a light tap, on the event's time) and a tiny scrape as it is
    set upright."""
    sc = band(rng.standard_normal(N(0.05)), 1500, 7000) * bell(N(0.05), 0.4)
    return norm(layer(card_set(rng, weight), at(0.15 * norm(sc), 0.02, 0.12)))


def fold(rng, dur=0.32, weight=0.6):
    """A card tab laid face down: it tips over (a little air, from the event's time), and its face lands on the glass."""
    n = N(dur)
    air = band(rng.standard_normal(n), 300, 2500) * (np.arange(n) / n) ** 2
    return norm(layer(0.18 * norm(air), at(card_set(rng, weight), dur, dur + 0.2)))


def light_ticks(rng, count=5, interval=0.27):
    """Numerals lighting one by one: a small filament tick and a short electrical bloom for each."""
    tot = count * interval + 0.4
    out = np.zeros(N(tot))
    tt = np.arange(N(0.25)) / SR
    for k in range(count):
        tk = modal(rng, 0.05, [(5600 * rng.uniform(0.95, 1.05), 0.008, 1.0), (7800, 0.005, 0.5)])
        bloom = (np.sin(TAU * 120 * tt) + 0.4 * np.sin(TAU * 240 * tt)) * smooth(tt / 0.03) * np.exp(-tt / 0.07)
        out += at(layer(0.8 * norm(tk), 0.12 * norm(bloom)) * (0.8 + 0.2 * k / max(count - 1, 1)), k * interval, tot)
    return norm(out)


def notch(rng):
    """A tag lifted a notch on its thread: a short pull of the thread, then the brass peg's click as it catches (on the
    event's time). Returns (sound, pre)."""
    d = 0.16
    pull = synth.zip_(rng, d, 900, 2400, 40, 95)
    click = layer(burst(rng, 0.004, 2000, 10000, 0.0007, 0.0001), modal(rng, 0.08, [(3900, 0.012, 1.0), (6100, 0.008, 0.5), (8700, 0.004, 0.3)]) * 0.5)
    return norm(layer(at(0.45 * norm(pull), 0.0, d + 0.12), at(norm(click), d, d + 0.12))), d


def dip(rng):
    """The lamp dips and comes back in another light: the filament sags (a soft electrical flutter), then the colour's
    relay clicks as it comes back."""
    return norm(layer(0.6 * flicker(rng), at(0.8 * relay(rng), 0.20, 0.3)))


def window(rng, on=True):
    """A window lighting in a paper house: a distant switch, the filament's tick, a brief electrical bloom of mains hum
    (on); or the switch and the bloom's short decay (dark)."""
    sw = layer(burst(rng, 0.006, 1500, 7000, 0.001, 0.0001), modal(rng, 0.05, [(2200, 0.008, 1.0), (310, 0.012, 0.5)]) * 0.6)
    n = N(0.9)
    t = np.arange(n) / SR
    hum = (np.sin(TAU * 120 * t) + 0.5 * np.sin(TAU * 240 * t + 0.4) + 0.25 * np.sin(TAU * 360 * t + 1.0))
    if on:
        env = smooth(t / 0.10) * np.exp(-np.maximum(t - 0.10, 0) / 0.15)
        fil = modal(rng, 0.05, [(6400, 0.012, 1.0), (8100, 0.008, 0.5)])
        return fade_end(norm(layer(0.7 * norm(sw), at(0.12 * norm(fil), 0.025, 0.9), 0.045 * hum * env))[:N(0.6)])
    env = 0.6 * np.exp(-t / 0.10)
    return fade_end(norm(layer(0.5 * norm(sw), 0.04 * hum * env))[:N(0.5)])


def receipt(rng, dur=1.8, big=False, end=True):
    """A paper roll unwinding over the glass: a soft tick at each turn of the roll (the rate rises as it rolls, then
    eases), the paper's friction on the glass, the free end's flutter, and the end laid flat (unless end=False, when
    the picture lands the end as its own event)."""
    n = N(dur)
    v = profile('in_out', n) ** 0.7
    rate = (3 if big else 5) + (9 if big else 16) * v
    ph = np.cumsum(rate) / SR
    turns = np.diff(np.floor(ph), prepend=0)
    k = layer(modal(rng, 0.04, [(700 if big else 1100, 0.006, 1.0), (1900, 0.003, 0.5)]), burst(rng, 0.01, 800, 5000, 0.002))
    ticks = synth.convolve(turns * np.exp(rng.normal(0, 0.25, n)), k)
    fr = paper_slide(rng, dur, 'in_out', 1.4 if big else 0.8, 0.8, 0.7, False)
    flutter = band(rng.standard_normal(n), 250, 1400) * (0.5 + 0.5 * np.sin(TAU * ph)) * v
    parts = [0.45 * norm(ticks), 0.6 * norm(fr), 0.25 * norm(flutter)]
    if end:
        parts.append(at(0.45 * tap(rng, 1.4 if big else 0.8, 0.8), dur - 0.02, dur + 0.12))
    return norm(layer(*parts))


def zip_(rng, dur=0.7, up=False):
    """A tag on a thread drawn through an eyelet (the opening's sound, kept)."""
    return norm(synth.zip_(rng, dur, 900, 2600, 40, 95) if up else synth.zip_(rng, dur, 2600, 900))


def clip(rng):
    """An index tab clipped to the table's edge: the spring clip opens (a small metallic creak) and snaps shut."""
    open_ = modal(rng, 0.05, [(3300, 0.01, 1.0), (5600, 0.006, 0.5)]) * 0.3
    snap = layer(burst(rng, 0.008, 1500, 10000, 0.0012, 0.0001), modal(rng, 0.1, [(3240, 0.016, 1.0), (5510, 0.011, 0.6), (8100, 0.006, 0.35)]) * 0.4,
                 modal(rng, 0.06, [(260, 0.012, 1.0)]) * 0.5)
    return norm(layer(open_, at(norm(snap), 0.07, 0.25))), 0.07


def clock_tick(rng):
    """The clock's escapement: a small dry click with a woody body (the opening's, kept)."""
    n = N(0.3)
    t = np.arange(n) / SR
    body = np.sin(TAU * 1650 * t) * np.exp(-t / 0.018) + 0.5 * np.sin(TAU * 820 * t) * np.exp(-t / 0.03)
    return norm(layer(synth.tick(rng, 2900.0, 520.0), body * 0.6))


def chalk(rng, dur=1.2, dashes=12):
    n = N(dur)
    out = np.zeros(n)
    for k in range(dashes):
        a, b = int((k + 0.08) / dashes * n), int((k + 0.62) / dashes * n)
        if b - a > 50:
            out[a:b] += band(rng.standard_normal(b - a), 1800, 9000) * bell(b - a, 0.3, 0.8) * (0.7 + 0.3 * rng.uniform())
    return norm(out)


def lift(rng):
    """A sheet lifted off the glass: a faint peel and a small rustle."""
    return norm(layer(crackle(rng, 0.05, lambda u: 1500 * (1 - u), 1500, 7000, 0.5), 0.6 * synth.rustle(rng, 0.25, 1400, 6000, 5)))


def whoosh(rng, dur=1.2):
    return norm(synth.whoosh(rng, dur, 300, 1500, 0.55))


def lamp_switch(rng, on=True):
    """The table lamp: a switch click and, switching on, the filament's catch."""
    sw = layer(synth.tick(rng, 1500.0, 300.0), synth.thump(180, 90, 0.05, 0.012) * 0.5)
    if not on:
        return norm(sw)
    catch = layer(synth.swell(110.0, 0.9, 0.06, 0.35) * 0.4, burst(rng, 0.06, 1200, 6000, 0.015) * 0.3)
    return norm(layer(norm(sw), at(0.5 * norm(catch), 0.05, 1.0)))


def flicker(rng):
    return norm(layer(burst(rng, 0.04, 1800, 7000, 0.008), synth.swell(120.0, 0.08, 0.008, 0.03) * 0.5))


def relay(rng):
    """The lamp's colour changing: a soft relay click (the hum bed cross-fades around it)."""
    return norm(layer(modal(rng, 0.04, [(1900, 0.006, 1.0), (3100, 0.004, 0.5)]), 0.5 * burst(rng, 0.01, 300, 2000, 0.004)))


def stack_course(rng, k=0):
    """One course of the payment wall set in place (the opening's, kept)."""
    return norm(layer(synth.tick(rng, 1500.0 + 22 * k, 300.0 + 6 * k) * 0.6, synth.slap(rng, 0.04, 500, 3000, 0.010) * 0.6))


def heavy(rng):
    """Something large coming to rest: a low thump."""
    return norm(synth.thump(92, 58, 0.25, 0.08))


def stakes(rng):
    """A cut parcel with survey stakes: the card slides, the little wooden stakes knock."""
    s = paper_slide(rng, 0.7, 'ease_out', 1.2, 0.8)
    knocks = layer(*[at(modal(rng, 0.05, [(880 * rng.uniform(0.9, 1.1), 0.01, 1.0), (1900, 0.005, 0.4)]), 0.62 + 0.05 * i, 0.9) for i in range(3)])
    return norm(layer(s, 0.35 * norm(knocks)))


def lumber(rng):
    """A bundle of paper lumber set down: the sticks clack a little as they settle."""
    base, pre = bundle_down(rng, 0.9)
    sticks = layer(*[at(modal(rng, 0.06, [(620 * rng.uniform(0.85, 1.2), 0.014, 1.0), (1500, 0.006, 0.4)]), pre + 0.01 + 0.025 * i + rng.uniform(0, 0.01), pre + 0.2)
                     for i in range(4)])
    return norm(layer(base, 0.4 * norm(sticks))), pre


def gather(rng, people=4, dur=1.4):
    """Small paper buyers gathering at a gate: light footsteps from a few directions."""
    out = np.zeros(N(dur + 0.2))
    for p in range(people):
        t = rng.uniform(0, 0.3)
        for s in range(3):
            st, pre = footstep(rng, 0.35, True, 0.3)
            out += at(st * rng.uniform(0.4, 0.7), max(0.0, t - pre), dur + 0.2)
            t += rng.uniform(0.28, 0.4)
    return norm(out)


def walk(rng, steps=4, cadence=0.52, weight=1.0, shoe='leather'):
    """Returns (sound, pre): the first heel strike lands on the event's time."""
    tot = steps * cadence + 0.3 + FOOT_PRE
    out = np.zeros(N(tot))
    for s in range(steps):
        st, pre = footstep(rng, weight * (1.0 if s % 2 == 0 else 0.85), True, 0.5, shoe)
        out += at(st, FOOT_PRE - pre + s * cadence * (rng.uniform(0.96, 1.04) if s else 1.0), tot)
    return norm(out), FOOT_PRE


def step_back(rng, shoe='leather'):
    """A step back: the ball of the foot first with a scuff of the sole drawn back, then the heel; the event's time is
    the first contact."""
    out = np.zeros(N(1.0))
    for i, t in enumerate((0.0, 0.42)):
        st, pre = footstep(rng, 0.8, False, 1.0, shoe)
        out += at(st * (1.0 - 0.2 * i), max(0.0, t + FOOT_PRE - pre), 1.0 + FOOT_PRE)
        out += at(0.5 * norm(band(rng.standard_normal(N(0.08)), 800, 4500) * bell(N(0.08), 0.6)), t + FOOT_PRE + 0.02, 1.0 + FOOT_PRE)
    return norm(out), FOOT_PRE


def knock(rng, weight=1.0):
    """A small wooden knock: a survey stake tapped in, a wooden rule set down."""
    f = 880.0 * rng.uniform(0.9, 1.1) / max(0.3, weight) ** 0.3
    body = modal(rng, 0.08, [(f, 0.012, 1.0), (f * 2.17, 0.006, 0.4), (f * 3.9, 0.003, 0.15)])
    return norm(layer(body, 0.3 * norm(burst(rng, 0.004, 1500, 6000, 0.0008))))


def scuff(rng, dur=0.22):
    """A sole drawn back over the paving (a short friction with a little grit) before the foot settles."""
    n = N(dur)
    s = band(rng.standard_normal(n), 900, 6000) * bell(n, 0.4, 1.1)
    g = crackle(rng, dur, lambda u: 1500 * np.sin(np.pi * u), 2200, 9000, 0.6, 0.0007)
    return norm(layer(0.7 * norm(s), 0.35 * norm(g), 0.2 * norm(cloth(rng, dur))))


# ---- the vocabulary: which words choose which sound ----------------------------------------------------------------------
# (pattern, sound name, gain in dB relative to the loudest effects, default pan, room send). First match wins.
RULES = [
    (r'\b(hum|lamp (warms|turns|changes|goes (gold|teal|amber))|light turns|colou?r change)', 'relay', -24, 0.0, 0.2),
    (r'switch', 'switch', -16, -0.1, 0.3),
    (r'lamp (catches|comes on|on\b)', 'lamp_on', -14, -0.1, 0.3),
    (r'lamp (out|off|goes out|goes down)', 'lamp_off', -16, 0.0, 0.3),
    (r'flicker|blip|stutter|lamp dip', 'flicker', -20, 0.0, 0.3),
    (r'scissors? open', 'scissors_open', -20, 0.4, 0.25),
    (r'\bsnip|scissors', 'snip', -9, 0.4, 0.3),
    (r'stamp.*lift|lift.*stamp', 'stamp_lift', -20, 0.0, 0.3),
    (r'stamp', 'stamp', -8, 0.0, 0.35),
    (r'\btears?\b|torn|\brip', 'tear', -14, -0.3, 0.35),
    (r'\bties?\b|\btied\b|string', 'string_tie', -16, 0.1, 0.3),
    (r'\bpin', 'pin', -11, 0.0, 0.3),
    (r'clip|index tab', 'clip', -14, 0.5, 0.3),
    (r'\bflips?\b|\bflap|tab (shows|reads)|clock (shows|reads)|sign (shows|reads)|counter', 'flip', -12, 0.5, 0.3),
    (r'receipt|unroll', 'receipt', -15, 0.0, 0.35),
    (r'step(s|ping)? back', 'step_back', -15, 0.0, 0.35),
    (r'gather|crowd', 'gather', -20, 0.2, 0.4),
    (r'\bwalks?\b|footstep|\bsteps?\b|heel|stride', 'footstep', -15, 0.0, 0.35),
    (r'door (opens|open\b|swings)', 'door_open', -14, 0.0, 0.4),
    (r'door (closes|shuts|close\b)', 'door_close', -13, 0.0, 0.4),
    (r'door .*(slides?|moves|recedes|away)|(slides?|moves) .*door', 'door_slide', -15, 0.0, 0.35),
    (r'window.*(dark|off|out)|(dark|off).*window|lights? (go|goes) (out|dark)', 'window_off', -22, 0.0, 0.4),
    (r'window|lights? (on|up)|\bglows?\b|stones light', 'window_on', -20, 0.0, 0.4),
    (r'envelope', 'envelope', -13, 0.0, 0.3),
    (r'lumber', 'lumber', -12, -0.3, 0.3),
    (r'stake|parcel', 'stakes', -14, 0.0, 0.3),
    (r'bundle|stack (set|placed|grows)|stacks? (up|set)', 'bundle', -12, 0.0, 0.3),
    (r'course|wall stacks', 'course', -24, 0.3, 0.4),
    (r'wall (complete|comes down|home)|is home|thump', 'heavy', -16, 0.0, 0.5),
    (r'chalk', 'chalk', -20, -0.4, 0.3),
    (r'\btick', 'tick', -12, 0.0, 0.45),
    (r'thread|eyelet|comes down|hangs|hanging', 'zip', -20, 0.0, 0.4),
    (r'\blifts?\b|picks? up|peel', 'lift', -18, 0.0, 0.3),
    (r'whoosh|sweep|light of|crane|camera', 'whoosh', -26, 0.0, 0.5),
    (r'slide|slides|slid|drawn|glide|slips? in|unfold|unfolds|opens out', 'slide', -13, 0.0, 0.3),
    (r'lands?\b|set down|\blaid\b|\blay\b|placed|drops?|settles?|card (in|on)\b|joins?', 'tap', -17, 0.0, 0.3),
    # sounds added for the picture modules' own EVENTS (events_a.py names them explicitly; these words are a fallback)
    (r'branch|leaves? brush', 'leaves', -18, 0.0, 0.3),
    (r'domed glass|glass on brass', 'glass_set', -16, 0.0, 0.4),
    (r'pulled out', 'pin_pull', -16, 0.0, 0.3),
    (r'\bcar\b', 'toy_car', -24, 0.0, 0.3),
    (r'scored|blade', 'blade_score', -20, 0.0, 0.3),
    (r'ratchet', 'ratchet', -18, 0.0, 0.3),
    (r'shimmer', 'shimmer', -30, 0.0, 0.4),
    (r'falls open', 'tab_flap', -17, 0.0, 0.35),
    (r'stands up', 'stand', -20, 0.0, 0.3),
    (r'face down', 'fold', -21, 0.0, 0.3),
    (r'numerals light', 'light_ticks', -24, 0.0, 0.35),
    (r'notch', 'notch', -16, 0.0, 0.3),
    (r'lamp dips', 'dip', -20, 0.0, 0.3),
    (r'rustle', 'rustle', -20, 0.0, 0.3),
    (r'cloth', 'cloth', -26, 0.0, 0.3),
    (r'scuff', 'scuff', -19, 0.0, 0.3),
    (r'along the walk', 'slide_track', -15, 0.0, 0.35),
    (r'glass rim', 'glass', -18, 0.0, 0.4),
    (r'\bknock', 'knock', -18, 0.0, 0.3),
]
PRE = {'snip': 0.034, 'stamp': 0.11, 'pin': 0.03, 'envelope': 0.08, 'bundle': 0.08, 'lumber': 0.08, 'clip': 0.07, 'notch': 0.16, 'pin_pull': 0.06,
       'footstep': FOOT_PRE, 'step_back': FOOT_PRE}


def pre_of(name, opt):
    """The pre-roll a sound will have (for --plan), without rendering it."""
    if name == 'flip':
        return float(opt['span']) if opt.get('span') is not None else None
    return PRE.get(name, 0.0)


def make(name, rng, opt):
    """name -> (mono sound, pre-roll seconds): the sound is placed so that its pre-roll ends on the event's time."""
    d = opt.get('dur')
    if name == 'slide':
        return paper_slide(rng, d or 0.6, opt.get('kind', 'ease_out'), opt.get('weight', 1.0), opt.get('bright', 1.0), opt.get('grain', 1.0),
                           opt.get('settle', True)), 0.0
    if name == 'tap':
        return card_set(rng, opt.get('weight', 1.0)), 0.0
    if name == 'leaves':
        return leaves(rng, d or 0.55), 0.0
    if name == 'glass_set':
        return glass_set(rng), 0.0
    if name == 'pin_pull':
        return pin_pull(rng)
    if name == 'toy_car':
        return toy_car(rng, d or 0.9), 0.0
    if name == 'blade_score':
        return blade_score(rng, d or 0.9, opt.get('strokes', 4)), 0.0
    if name == 'ratchet':
        return ratchet(rng, d or 0.8, opt.get('rate', 12.0)), 0.0
    if name == 'shimmer':
        return shimmer(rng, d or 0.95), 0.0
    if name == 'tab_flap':
        return tab_flap(rng, opt.get('fall', 0.30)), 0.0
    if name == 'stand':
        return stand(rng, opt.get('weight', 0.6)), 0.0
    if name == 'fold':
        return fold(rng, d or 0.32, opt.get('weight', 0.6)), 0.0
    if name == 'light_ticks':
        return light_ticks(rng, opt.get('count', 5), opt.get('interval', 0.27)), 0.0
    if name == 'notch':
        return notch(rng)
    if name == 'dip':
        return dip(rng), 0.0
    if name == 'rustle':
        return rustle_paper(rng, d or 0.35, opt.get('weight', 1.0)), 0.0
    if name == 'cloth':
        return cloth(rng, d or 0.4), 0.0
    if name == 'scuff':
        return scuff(rng, d or 0.22), 0.0
    if name == 'slide_track':
        return slide_track(rng, d or 1.4, opt.get('stones', 4), opt.get('weight', 1.6), opt.get('land', True), opt.get('leave', False), opt.get('kind', 'in_out')), 0.0
    if name == 'glass':
        return glass_set(rng), 0.0
    if name == 'knock':
        return knock(rng, opt.get('weight', 1.0)), 0.0
    if name == 'tear':
        return tear(rng, d or 0.45, opt.get('perforated', False)), 0.0
    if name == 'scissors_open':
        return scissors_open(rng), 0.0
    if name == 'snip':
        return snip(rng)
    if name == 'stamp':
        return stamp(rng, opt.get('lift', True))
    if name == 'stamp_lift':
        return stamp_lift(rng), 0.0
    if name == 'pin':
        return pin(rng)
    if name == 'flip':
        return flip(rng, opt.get('leaves', 7), opt.get('interval', 0.034), opt.get('pitch', 1.0), opt.get('span'), opt.get('turns', 1), opt.get('flaps', 2))
    if name == 'string_tie':
        return string_tie(rng, d or 0.9), 0.0
    if name == 'envelope':
        return envelope_down(rng, opt.get('weight', 1.0))
    if name == 'bundle':
        return bundle_down(rng, opt.get('weight', 1.0))
    if name == 'lumber':
        return lumber(rng)
    if name == 'stakes':
        return stakes(rng), 0.0
    if name == 'footstep':
        if opt.get('steps', 1) > 1:
            return walk(rng, opt['steps'], opt.get('cadence', 0.52), opt.get('weight', 1.0), opt.get('shoe', 'leather'))
        return footstep(rng, opt.get('weight', 1.0), opt.get('heel', True), opt.get('scuff', 0.5), opt.get('shoe', 'leather'))
    if name == 'step_back':
        return step_back(rng, opt.get('shoe', 'leather'))
    if name == 'gather':
        return gather(rng, opt.get('people', 4), d or 1.4), 0.0
    if name == 'door_slide':                            # a paper door on its track, over the walk's stones
        return slide_track(rng, d or 1.0, opt.get('stones', 3), opt.get('weight', 1.6), opt.get('land', True), opt.get('leave', False)), 0.0
    if name in ('door_open', 'door_close'):
        return door(rng, name.split('_')[1])
    if name in ('window_on', 'window_off'):
        return window(rng, name == 'window_on'), 0.0
    if name == 'receipt':
        return receipt(rng, d or 1.8, opt.get('big', False), opt.get('end', True)), 0.0
    if name == 'zip':
        return zip_(rng, d or 0.7, opt.get('up', False)), 0.0
    if name == 'clip':
        return clip(rng)
    if name == 'tick':
        return clock_tick(rng), 0.0
    if name == 'chalk':
        return chalk(rng, d or 1.2, opt.get('dashes', 12)), 0.0
    if name == 'lift':
        return lift(rng), 0.0
    if name == 'whoosh':
        return whoosh(rng, d or 1.2), 0.0
    if name in ('lamp_on', 'lamp_off', 'switch'):
        return lamp_switch(rng, name == 'lamp_on'), 0.0
    if name == 'flicker':
        return flicker(rng), 0.0
    if name == 'relay':
        return relay(rng), 0.0
    if name == 'course':
        return stack_course(rng, opt.get('k', 0)), 0.0
    if name == 'heavy':
        return heavy(rng), 0.0
    if name == 'silence':
        return np.zeros(1), 0.0
    raise KeyError(name)


def classify(action):
    a = action.lower()
    for pat, name, g, pan, wet in RULES:
        if re.search(pat, a):
            return name, g, pan, wet
    return None, None, None, None


SLIDE_LIKE = ('zip', 'door_slide')                  # paper_slide and receipt end with their own settle


def plan(events):
    """Turn events into placements [(t, sound, opt, gain dB, pan, wet, action)]. 'X start' ... 'X stop' pairs give a
    sliding sound its length, and its stop gets a settle tap."""
    ev = []
    for e in events:
        t, action = float(e[0]), str(e[1])
        opt = dict(e[2]) if len(e) > 2 and e[2] else {}
        ev.append((t, action, opt))
    ev.sort(key=lambda x: x[0])
    used = set()
    out = []
    for i, (t, action, opt) in enumerate(ev):
        if i in used:
            continue
        name = opt.get('sound')
        g = pan = wet = None
        if name:
            _, g, pan, wet = next(((r[1], r[2], r[3], r[4]) for r in RULES if r[1] == name), (None, -15, 0.0, 0.3))
        else:
            name, g, pan, wet = classify(action)
        if name is None:
            out.append((t, None, opt, 0, 0, 0, action))
            continue
        a = action.lower()
        if re.search(r'\bstart', a) and 'dur' not in opt and opt.get('pair', True):
            for j in range(i + 1, len(ev)):
                tj, aj, _ = ev[j]
                if tj - t > 5.0:
                    break
                if re.search(r'\b(stop|end|ends|settles)\b', aj.lower()) and j not in used:
                    opt['dur'] = max(0.12, tj - t)
                    used.add(j)
                    if name in SLIDE_LIKE:
                        out.append((tj, 'tap', {'weight': 0.6}, -21, opt.get('pan', pan), wet, aj + ' (settle)'))
                    break
        if 'perforat' in a or 'tenth' in a:
            opt.setdefault('perforated', True)
        if 'blueprint' in a or 'big' in a:
            opt.setdefault('big', True)
        gain = g + opt.get('gain_db', 0.0)
        out.append((t, name, opt, gain, opt.get('pan', pan), opt.get('wet', wet), action))
    return out


# ---- beds: the lamp's hum, the street's air ---------------------------------------------------------------------------
# Each bed is made only over its own stretch (plus its fades), in film time, so a long film needs little memory and two
# stretches of the same lamp join without a seam (the hum's tones run on film time; their fades are complementary).
BED_FADE = 0.4


def hum_era_at(i0, i1, era, seed=3):
    """The lamp's hum in each light over film samples i0..i1: gold (an old filament: round, low), amber (a little more
    buzz), teal (a modern driver: thinner, a 120 Hz buzz with higher partials), white (the opening's table lamp, as
    approved: synth.hum's tones)."""
    n = i1 - i0
    t = np.arange(i0, i1) / SR
    rng = np.random.default_rng(seed * 1000 + i0 % 997)
    slow = 1 + 0.08 * np.sin(TAU * 0.23 * t) + 0.05 * np.sin(TAU * 0.61 * t + 1.0)
    if era == 'white':
        f = 60.0
        s = np.sin(TAU * f * t) + 0.55 * np.sin(TAU * 2 * f * t + 0.6) + 0.22 * np.sin(TAU * 3 * f * t + 1.1) + 0.10 * np.sin(TAU * 5 * f * t + 0.3)
        buzz = band(rng.standard_normal(n), 1800, 5200) * (0.5 + 0.5 * np.sign(np.sin(TAU * 2 * f * t))) * 0.05
        return (s * 0.30 + buzz) * slow
    ph = np.random.default_rng(seed).uniform(0, TAU, 8)               # the same phases for every stretch of a light
    parts = {'gold': [(60, 1.0), (120, 0.45), (180, 0.12)], 'amber': [(60, 0.9), (120, 0.6), (180, 0.25), (300, 0.08)],
             'teal': [(120, 0.8), (240, 0.45), (360, 0.3), (480, 0.18), (600, 0.08)]}[era]
    s = sum(a * np.sin(TAU * f * t + ph[k]) for k, (f, a) in enumerate(parts))
    buzz_amt = {'gold': 0.02, 'amber': 0.04, 'teal': 0.06}[era]
    buzz = band(rng.standard_normal(n), 1800, 6000) * (0.5 + 0.5 * np.sign(np.sin(TAU * 120 * t))) * buzz_amt
    return (s * 0.30 + buzz) * slow


def bed_at(D, i0, sig, gain=1.0, width=0.0006, wet=0.2):
    """Desk.bed for a stretch that starts at film sample i0."""
    i1 = min(D.n, i0 + len(sig))
    if i1 <= i0:
        return
    x = sig[:i1 - i0] * gain
    w = int(width * SR)
    D.dry[i0:i1, 0] += x
    D.dry[i0 + w:i1, 1] += x[:max(0, i1 - i0 - w)]
    D.send[i0:i1, 0] += x * wet
    D.send[i0:i1, 1] += x * wet


def beds_render(D, beds, seed=5):
    """beds: [(start, end, 'hum', era[, level]), (start, end, 'air'[, level]), (start, end, 'crickets'[, level]),
    (start, end, 'room'[, level])]. Neighbouring hum segments cross-fade over 0.4 s; level scales a bed (default 1)."""
    rng = np.random.default_rng(seed)
    pad = BED_FADE / 2 + 0.01

    def stretch(a, e):
        i0, i1 = max(0, int((a - pad) * SR)), min(D.n, int((e + pad) * SR) + 1)
        tt = np.arange(i0, i1) / SR
        return i0, i1, tt, smooth((tt - a + BED_FADE / 2) / BED_FADE) * smooth((e + BED_FADE / 2 - tt) / BED_FADE)
    for b in beds:
        a, e, kind = float(b[0]), float(b[1]), b[2]
        if kind == 'hum':
            era = b[3] if len(b) > 3 else 'white'
            i0, i1, tt, g = stretch(a, e)
            bed_at(D, i0, hum_era_at(i0, i1, era) * g * (float(b[4]) if len(b) > 4 else 1.0), 0.045, wet=0.15)
        elif kind == 'crickets':
            i0, i1, tt, g = stretch(a, e)
            cr = np.zeros(i1 - i0)
            for f, rate, off, lev in ((4250.0, 2.3, 0.0, 1.0), (4720.0, 1.8, 0.21, 0.7), (3890.0, 2.9, 0.37, 0.5)):
                ch = (tt * rate + off) % 1.0
                pulses = (ch < 0.20) * (0.5 - 0.5 * np.cos(TAU * ch / 0.20 * 3)) ** 2
                cr += lev * np.sin(TAU * f * tt + 3 * np.sin(TAU * 51 * tt)) * pulses
            bed_at(D, i0, cr * g, 0.006 * (b[3] if len(b) > 3 else 1.0), wet=0.3)
    # air and room tone: one noise for each run of stretches that meet, so they join
    ar = sorted((float(b[0]), float(b[1]), b) for b in beds if b[2] in ('air', 'room'))
    groups = []
    for a, e, b in ar:
        if groups and a <= groups[-1][1] + 0.05:
            groups[-1][1] = max(groups[-1][1], e)
            groups[-1][2].append(b)
        else:
            groups.append([a, e, [b]])
    for a, e, members in groups:
        i0, i1, tt, _ = stretch(a, e)
        air = band(rng.standard_normal(i1 - i0), 120, 900) * (1 + 0.3 * np.sin(TAU * 0.11 * tt))
        air /= np.abs(air).max()
        for b in members:
            j0, j1, _, g = stretch(float(b[0]), float(b[1]))
            seg = air[j0 - i0:j1 - i0]
            lev = float(b[3]) if len(b) > 3 else 1.0
            if b[2] == 'room':                             # a room tone: the same air, darker and closer
                bed_at(D, j0, band(seg, 80, 500) * g * lev, 0.016, wet=0.25)
            else:
                bed_at(D, j0, seg * g * lev, 0.012, wet=0.4)


def desk_render(D, room=1.9, seeds=(11, 12), rt60=0.85, fade_in=0.02, fade_out=0.30):
    """Desk.render, the same sound, with less memory: the room by overlap-add, the band filter a channel at a time,
    in place."""
    from scipy.signal import oaconvolve
    out = D.dry
    for c in range(2):
        out[:, c] += room * oaconvolve(D.send[:, c], synth.room_ir(seeds[c], rt60))[:D.n]
    D.send = None
    for c in range(2):
        out[:, c] = band(out[:, c], 38, 15000)
    tt = np.arange(D.n) / SR
    out *= (smooth(tt / fade_in) * smooth((D.dur - tt) / fade_out))[:, None]
    return out


# ---- the engine ---------------------------------------------------------------------------------------------------------
def render(events, beds=(), dur=DUR, seed=1970, t0=0.0):
    """events: [(t, 'action'[, opt])]; beds: see beds_render. Returns (stereo array, cue log)."""
    rng = np.random.default_rng(seed)
    D = Desk(dur)
    log = []
    for (t, name, opt, gain, pan, wet, action) in plan(events):
        t = t - t0
        if name is None:
            log.append({'t': round(t + t0, 3), 'action': action, 'sound': None})
            continue
        erng = np.random.default_rng([seed, int(round((t + t0) * 1000)), zlib.crc32(name.encode())])   # r2: per event
        sig, pre = make(name, erng, opt)
        p = float(np.clip(pan + erng.uniform(-0.06, 0.06), -0.9, 0.9))
        D.add(t - pre, sig, 10 ** (gain / 20.0), p, wet)
        log.append({'t': round(t + t0, 3), 'action': action, 'sound': name, 'gain_db': round(gain, 1), 'pan': round(p, 2), 'dur': round(len(sig) / SR, 3)})
    if beds:
        beds_render(D, [(b[0] - t0, b[1] - t0) + tuple(b[2:]) for b in beds])
    return desk_render(D, fade_out=0.25), log


def load(path):
    if path.endswith('.json'):
        d = json.load(open(path))
        return [tuple(e) for e in d.get('events', d if isinstance(d, list) else [])], [tuple(b) for b in d.get('beds', [])] if isinstance(d, dict) else []
    g = runpy.run_path(path)
    return list(g.get('EVENTS', [])), list(g.get('BEDS', []))


def main(argv):
    if argv and argv[0] == '--list':
        for pat, name, g, pan, wet in RULES:
            print('%-14s %+4d dB  %s' % (name, g, pat))
        return
    if argv and argv[0] == '--plan':                     # show which sound each event gets, without rendering
        print('     hit   onset  sound        gain      event (the hit is where the sound lands: a flip\'s last flap, a heel, a snip)')
        for f in argv[1:]:
            e, _ = load(f)
            for (t, name, opt, gain, pan, wet, action) in plan(e):
                pre = pre_of(name, opt) if name else 0.0
                onset = '%7.3f' % (t - pre) if pre is not None else '      ?'
                print('%8.3f %s  %-12s %+6.1f dB  %s' % (t, onset, name or '(none)', gain, action))
        return
    dur = DUR
    beds_on = True
    if '--dur' in argv:
        i = argv.index('--dur')
        dur = float(argv[i + 1])
        del argv[i:i + 2]
    if '--no-beds' in argv:
        argv.remove('--no-beds')
        beds_on = False
    *files, out = argv
    os.makedirs(out, exist_ok=True)
    events, beds = [], []
    for f in files:
        e, b = load(f)
        events += e
        beds += b
    fx, log = render(events, beds if beds_on else (), dur)
    sf.write(os.path.join(out, 'effects_raw.wav'), fx.astype(np.float32), SR, subtype='FLOAT')
    json.dump(log, open(os.path.join(out, 'fx_cues.json'), 'w'), indent=1)
    miss = [c for c in log if c['sound'] is None]
    print('%d events placed, %d with no sound%s' % (len(log) - len(miss), len(miss), (': ' + '; '.join('%.2f %s' % (c['t'], c['action']) for c in miss)) if miss else ''))


if __name__ == '__main__':
    main(sys.argv[1:])
