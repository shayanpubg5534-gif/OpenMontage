#!/usr/bin/env python3
"""The first sample of the film's score: the revised opening (0 to 88 s), composed here as notes and played by the
FluidR3 General MIDI soundfont (Frank Wen, MIT licence; Debian/Ubuntu package fluid-soundfont-gm) through fluidsynth.

Key: D minor, with F major for the warm past. Three motifs, to be reused across the film:
  the clock  a small stepping figure on felt-soft piano, one note a step, that counts years;
  the wall   a low cello tone that climbs by half steps as the payment wall rises, and later glides up to the door;
  the door   one chord, B-flat major seventh with a raised eleventh, left open (it resolves only at payoffs later).
Restraint: nothing for the first fifteen seconds; the clock enters on "in 2025"; the strings open up once, over the
wall (38.7 s); the title has its own low chord; chapter 1 runs on a quiet pizzicato pulse that stops dead when the
pins go in, and the clock's first tick brings the only resolved chord of the piece.

    score.py OUT_DIR       -> score_<stem>.wav (dry), score.wav (stereo, with hall), score.mid
"""
import os
import subprocess
import sys

import mido
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import synth                       # noqa: E402

SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
SR = 48000
DUR = 88.0
NAMES = ['C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab', 'A', 'Bb', 'B']


def n(s):
    """'D4' -> MIDI note number."""
    name, octv = s[:-1], int(s[-1])
    return 12 * (octv + 1) + NAMES.index(name)


# stems: (name, GM program, pan -1..1, level)
STEMS = {'piano': (0, -0.15, 1.0), 'strings': (49, 0.10, 1.0), 'cello': (42, 0.25, 1.0), 'pizz': (45, -0.25, 1.0), 'celesta': (8, 0.35, 1.0)}
NOTES = {k: [] for k in STEMS}           # (start s, duration s, note, velocity)
EXPR = {k: [] for k in STEMS}            # (time s, CC11 value): swells


def add(stem, t, dur, notes, vel, roll=0.0):
    for i, s in enumerate(notes.split()):
        NOTES[stem].append((t + i * roll, dur - i * roll, n(s), vel))


def swell(stem, pts):
    EXPR[stem] += pts


def compose():
    # ---- 2025 and 1970 (16.15 to 24.7): the clock motif enters on "in 2025" -----------------------------------------
    swell('strings', [(16.0, 20), (17.6, 70), (19.0, 64), (20.5, 80), (23.6, 72), (24.7, 10)])
    add('strings', 16.15, 3.25, 'D3 A3 F4', 52)
    add('strings', 19.25, 5.45, 'F3 C4 A4', 54)
    for t, s in [(16.71, 'A4'), (17.16, 'D5'), (17.61, 'E5'), (18.06, 'F5'), (18.51, 'E5')]:
        add('piano', t, 0.9, s, 40)
    add('celesta', 16.71, 1.6, 'A5', 34)
    for t, s, v in [(19.40, 'C5', 40), (19.85, 'F5', 42), (20.30, 'A5', 44), (20.75, 'G5', 40), (21.61, 'F5', 38), (22.45, 'C5 F5', 46)]:
        add('piano', t, 1.3 if t > 22 else 0.9, s, v)
    add('celesta', 22.45, 1.8, 'F6', 30)

    # ---- 1981: the wall (26.9 to 38.6) ------------------------------------------------------------------------------
    swell('cello', [(26.8, 40), (29.6, 92), (34.5, 84), (37.8, 70), (38.6, 60)])
    for t0, t1, s in [(26.90, 27.60, 'D2'), (27.60, 28.30, 'Eb2'), (28.30, 28.95, 'E2'), (28.95, 38.70, 'F2')]:
        add('cello', t0, t1 - t0 + 0.05, s, 56)
    add('piano', 30.30, 2.4, 'A3', 34)                       # the thread at the height of 2025

    # ---- over the wall: the score opens up (38.7 to 47.4) -------------------------------------------------------------
    swell('strings', [(38.6, 24), (40.2, 92), (44.5, 100), (46.6, 84), (47.4, 40)])
    for t, d, ch, bass in [(38.70, 2.95, 'F3 Bb3 D4', 'Bb2'), (41.62, 2.0, 'F3 C4 A4', 'A2'), (43.60, 1.85, 'F3 Bb3 D4', 'G2'), (45.43, 1.20, 'G3 C4 F4', 'C3'),
                           (46.61, 0.90, 'G3 C4 E4', 'C3')]:
        add('strings', t, d + 0.08, ch, 60)
        add('cello', t, d + 0.08, bass, 54)
    swell('cello', [(38.7, 70), (44.0, 84), (47.3, 50)])
    for t, s, v in [(39.40, 'D5', 42), (39.75, 'F5', 44), (40.10, 'A5', 46), (40.80, 'C6', 42), (42.00, 'A4', 40), (42.35, 'C5', 42), (42.70, 'F5', 44),
                    (44.10, 'Bb4', 40), (44.45, 'D5', 42), (44.80, 'G5', 44), (46.07, 'F5', 46), (46.61, 'E5', 44)]:
        add('piano', t, 1.1, s, v)
    add('celesta', 41.62, 1.6, 'C6', 30)
    add('celesta', 45.57, 1.6, 'G5', 28)

    # ---- since then: the wall's tone glides up to the door (47.7 to 54.6) -----------------------------------------------
    swell('strings', [(47.5, 40), (49.0, 64), (54.4, 60), (55.0, 30)])
    add('strings', 47.60, 2.65, 'D3 A3 F4', 48)
    add('strings', 50.25, 1.80, 'D3 Bb3 F4', 48)
    add('strings', 52.05, 2.80, 'D3 A3 E4', 46)
    swell('cello', [(49.2, 50), (51.8, 84), (54.4, 70), (55.0, 20)])
    for t0, t1, s in [(49.30, 49.90, 'G2'), (49.90, 50.50, 'A2'), (50.50, 51.10, 'Bb2'), (51.10, 51.70, 'C3'), (51.70, 54.80, 'D3')]:
        add('cello', t0, t1 - t0 + 0.05, s, 54)
    add('piano', 51.90, 1.4, 'D5 A5', 40)
    add('piano', 53.27, 1.0, 'F5', 38)
    add('piano', 54.31, 1.6, 'E5', 36)

    # ---- the door motif: one chord, left open (55.3 to 60.3) ------------------------------------------------------------
    swell('strings', [(55.2, 20), (57.0, 74), (59.4, 70), (60.4, 30)])
    add('strings', 55.30, 5.10, 'Bb2 F3 A3 C4 E4', 50)
    add('piano', 56.02, 4.2, 'Bb2 F3 A3 C4 E4', 44, roll=0.08)
    add('celesta', 58.48, 2.0, 'E6', 26)

    # ---- the title (60.4 to 63.5) -----------------------------------------------------------------------------------
    swell('strings', [(60.5, 20), (61.4, 70), (63.0, 64), (63.6, 30)])
    add('strings', 60.60, 3.0, 'D3 A3 D4 F4', 50)
    add('piano', 61.30, 2.3, 'D2 A2 D3', 58)
    add('celesta', 62.10, 1.4, 'A5', 30)

    # ---- chapter 1: the clock's pulse (64.13 to 81.66), stopped by the pins ---------------------------------------------
    beat = 60.0 / 72.0
    t0 = 64.13
    prog = [('D2', 'A2', 'D3 A3 F4', 'A4 F4'), ('Bb1', 'F2', 'D3 Bb3 F4', 'Bb4 F4'), ('F2', 'C3', 'C3 A3 F4', 'A4 C5'), ('C2', 'G2', 'C3 G3 E4', 'G4 E4'),
            ('D2', 'A2', 'D3 A3 F4', 'A4 F4'), ('Bb1', 'F2', 'D3 Bb3 F4', 'D5 F4')]
    swell('pizz', [(64.0, 76), (80.0, 76)])
    swell('strings', [(63.8, 30), (65.0, 46), (81.5, 46), (81.8, 24)])
    stop = 81.66
    for bar, (root, fifth, chord, motif) in enumerate(prog):
        tb = t0 + bar * 4 * beat
        for k in range(4):
            tk = tb + k * beat
            if tk >= stop - 0.05:
                break
            add('pizz', tk, 0.5, root if k % 2 == 0 else fifth, 46 if k == 0 else 38)
        if tb < stop:
            add('strings', tb, min(4 * beat, stop - tb) + 0.05, chord, 34)
            m1, m2 = motif.split()
            if tb + 0.05 < stop:
                add('piano', tb + 0.02, 1.2, m1, 34)
            if tb + 2 * beat < stop:
                add('piano', tb + 2 * beat, 1.2, m2, 30)
    # the pins: two high notes, then near silence
    add('piano', 81.66, 2.0, 'F5', 34)
    add('piano', 82.40, 2.2, 'A5', 32)
    swell('strings', [(82.0, 18), (84.4, 30)])
    add('strings', 82.30, 2.35, 'A3 D4', 30)
    # the first tick: the only resolved chord of the piece
    swell('strings', [(84.55, 30), (85.6, 66), (86.6, 56), (88.0, 0)])
    add('strings', 84.62, 3.40, 'D3 A3 D4 F4 A4', 48)
    add('piano', 84.62, 3.30, 'D2 A2 D3 F3 A3 E4', 46, roll=0.06)
    add('celesta', 84.62, 2.4, 'D6', 30)
    swell('cello', [(84.5, 40), (85.5, 64), (88.0, 0)])
    add('cello', 84.62, 3.3, 'D2', 44)


def write_midi(stem, path):
    prog, pan, _ = STEMS[stem]
    mid = mido.MidiFile(ticks_per_beat=480)
    tr = mido.MidiTrack()
    mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=1000000))          # one beat = one second, so ticks are 1/480 s
    ev = [(0.0, 0, mido.Message('program_change', program=prog, channel=0))]
    ev.append((0.0, 0, mido.Message('control_change', control=7, value=100, channel=0)))
    ev.append((0.0, 0, mido.Message('control_change', control=10, value=int(64 + 63 * pan), channel=0)))
    ex = sorted(EXPR[stem]) or [(0.0, 100)]
    ev.append((0.0, 0, mido.Message('control_change', control=11, value=ex[0][1], channel=0)))
    for (ta, va), (tb, vb) in zip(ex, ex[1:]):                         # expression ramps in 50 ms steps
        for t in np.arange(ta, tb, 0.05):
            v = int(round(va + (vb - va) * (t - ta) / (tb - ta)))
            ev.append((float(t), 1, mido.Message('control_change', control=11, value=max(0, min(127, v)), channel=0)))
    if stem in ('piano', 'celesta'):
        ev.append((0.0, 0, mido.Message('control_change', control=64, value=0, channel=0)))
    for (t, d, note, vel) in NOTES[stem]:
        ev.append((t, 2, mido.Message('note_on', note=note, velocity=vel, channel=0)))
        ev.append((t + d, 0, mido.Message('note_off', note=note, velocity=0, channel=0)))
    ev.sort(key=lambda e: (e[0], e[1]))
    now = 0
    for t, _, msg in ev:
        tick = int(round(t * 480))
        msg.time = max(0, tick - now)
        now = max(now, tick)
        tr.append(msg)
    mid.save(path)


def render(stem, out_dir):
    mp = os.path.join(out_dir, 'score_%s.mid' % stem)
    wp = os.path.join(out_dir, 'score_%s.wav' % stem)
    write_midi(stem, mp)
    subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.5', '-R', '0', '-C', '0', '-r', str(SR), '-F', wp, SF2, mp], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    a, sr = sf.read(wp, always_2d=True)
    assert sr == SR
    out = np.zeros((int(DUR * SR), 2))
    m = min(len(a), len(out))
    out[:m] = a[:m]
    return out


def hall(x, seed, rt60=2.4):
    """A soft concert-hall tail made of decaying noise: highs die faster than lows, a little pre-delay, no box
    reflections. Each channel gets its own seed, so the tail is wide."""
    rng = np.random.default_rng(seed)
    n = int(3.6 * SR)
    t = np.arange(n) / SR
    lo = synth.band(rng.standard_normal(n), 120, 1400) * np.exp(-t * 6.91 / rt60)
    hi = synth.band(rng.standard_normal(n), 1400, 7000) * np.exp(-t * 6.91 / (0.55 * rt60))
    ir = np.concatenate([np.zeros(int(0.028 * SR)), (lo + 0.7 * hi) * synth.smooth(t / 0.06)])
    ir /= np.sqrt((ir ** 2).sum())
    return synth.convolve(x, ir)


def lowpass(x, fc):
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    g = 1.0 / np.sqrt(1.0 + (f / fc) ** 4)
    return np.fft.irfft(X * g[:, None], len(x), axis=0)


def build(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    compose()
    mix = np.zeros((int(DUR * SR), 2))
    # felt: the GM grand is bright, so the piano and celesta are darkened; strings a little
    tone = {'piano': 2600.0, 'celesta': 5200.0, 'strings': 5000.0, 'cello': 3200.0, 'pizz': 3000.0}
    wet = {'piano': 0.34, 'celesta': 0.45, 'strings': 0.42, 'cello': 0.32, 'pizz': 0.30}
    gain = {'piano': 1.0, 'celesta': 0.55, 'strings': 0.85, 'cello': 0.95, 'pizz': 0.80}
    for i, stem in enumerate(STEMS):
        dry = lowpass(render(stem, out_dir), tone[stem])
        rev = np.stack([hall(dry[:, 0], 40 + 2 * i), hall(dry[:, 1], 41 + 2 * i)], axis=1)[:len(dry)]
        rev *= np.sqrt(np.mean(dry ** 2) / (np.mean(rev ** 2) + 1e-12))
        s = (dry * (1 - wet[stem]) + rev * wet[stem]) * gain[stem]
        sf.write(os.path.join(out_dir, 'score_%s_wet.wav' % stem), s.astype(np.float32), SR, subtype='FLOAT')
        mix += s
    tt = np.arange(len(mix)) / SR
    mix *= (1 - synth.smooth((tt - 87.2) / 0.8))[:, None]           # the last notes die with the picture
    sf.write(os.path.join(out_dir, 'score.wav'), mix.astype(np.float32), SR, subtype='FLOAT')
    return mix


if __name__ == '__main__':
    m = build(sys.argv[1])
    print('score peak %.1f dBFS' % (20 * np.log10(np.abs(m).max() + 1e-12)))
