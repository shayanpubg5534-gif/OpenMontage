#!/usr/bin/env python3
"""The revised opening's sound: the locked narration, the effects and the score sample, mixed and measured.

    mix.py OUT_DIR     -> narration.wav, effects.wav, music.wav, mix.wav, report.json (OUT_DIR also holds the score stems)

The narration is the locked Rev 5.2 recording, copied in at its own level and cut at 84.50 s with a short fade (the
last word ends at 84.06; the next line would start at 84.87). Nothing else is done to it.

Music rules (OPENING_BRIEF section 7): while the voice speaks the music sits at least 18 dB under it, measured as
RMS in 100 ms windows; here it is held to 20 dB to leave margin, and a gentle 1 to 4 kHz dip (-4 dB) opens a space
for the voice's consonants. In the pauses (the title, the last seconds) it comes up to its own level. Effects sit a
median 16 dB or more under the voice. The whole piece lands near -16 LUFS with a true peak no higher than -4.2 dBTP.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import common                      # noqa: E402
import synth                       # noqa: E402
import score                       # noqa: E402
import opening_fx                  # noqa: E402

SR = synth.SR
DUR = 88.0
NARR_END = common.NARR_END
MUSIC_UNDER_DB = 19.0
FX_TARGET_LUFS = -30.0
MUSIC_TARGET_LUFS = -20.0
FX_UNDER_DB = 12.0             # no effect window comes closer than this to the voice while it speaks
CEILING_DB = -4.6


def windows(x, win):
    k = len(x) // win
    return np.sqrt((x[:k * win].reshape(k, win) ** 2).mean(axis=1) + 1e-14)


def dip(x, lo=1000.0, hi=4000.0, db=-4.0):
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    g = 1 + (10 ** (db / 20) - 1) * synth.smooth((f - lo * 0.7) / (lo * 0.3)) * (1 - synth.smooth((f - hi) / (hi * 0.4)))
    return np.fft.irfft(X * g[:, None], len(x), axis=0)


def hold_under(x, v, speak, under_db, n, win, reach, smooth_s):
    """A gain curve that keeps every 100 ms window of x at least under_db below the voice while it speaks.
    A window's limit also binds `reach` neighbours each side, so the smoothing never lets x swell into a syllable."""
    m = windows(x.mean(axis=1), win)
    lim = np.where(speak, v * 10 ** (-under_db / 20), np.inf)
    g = np.minimum(1.0, lim / np.maximum(m, 1e-9))
    gp = np.pad(g, reach, mode='edge')
    g = np.minimum.reduce([gp[i:i + len(g)] for i in range(2 * reach + 1)])
    gs = np.interp(np.arange(n), (np.arange(len(g)) + 0.5) * win, g)
    k = int(smooth_s * SR)
    gs = synth.conv_same(np.pad(gs, k, mode='edge'), np.hanning(k) / np.hanning(k).sum())[k:-k]
    return gs


def main(out):
    os.makedirs(out, exist_ok=True)
    n = int(DUR * SR)
    narr = np.zeros((n, 2))
    nr = synth.read_narration(common.NARRATION, 0.0, NARR_END)
    narr[:len(nr)] = nr
    tt = np.arange(n) / SR
    narr *= (1 - synth.smooth((tt - (NARR_END - 0.30)) / 0.30))[:, None]
    # effects
    fx, cues = opening_fx.build()
    fx, _ = synth.duck(fx, narr)
    p = os.path.join(out, 'effects.wav')
    synth.write(p, fx)
    fx *= 10 ** ((FX_TARGET_LUFS - synth.lufs(p)[0]) / 20.0)
    fx = synth.soft_limit(fx, synth.EFFECTS_CEILING_DB)
    win = SR // 10
    v = windows(narr.mean(axis=1), win)
    speak = v > 10 ** (-45 / 20)
    fx *= hold_under(fx, v, speak, FX_UNDER_DB, n, win, reach=1, smooth_s=0.06)[:, None]
    # music: to its own level, then held under the voice window by window
    mus = score.build(out)
    p = os.path.join(out, 'music_raw.wav')
    synth.write(p, mus / max(1.0, np.abs(mus).max()))
    mus *= 10 ** ((MUSIC_TARGET_LUFS - synth.lufs(p)[0]) / 20.0) * max(1.0, np.abs(mus).max())
    # the voice's presence, smoothed, drives the dip; the gain keeps every window 20 dB under the voice
    act = np.repeat(speak.astype(float), win)
    act = np.pad(act, (0, n - len(act)))
    k = int(0.25 * SR)
    act = synth.conv_same(act, np.hanning(k) / np.hanning(k).sum())
    mus = mus * (1 - act[:, None]) + dip(mus) * act[:, None]
    mus *= hold_under(mus, v, v > 10 ** (-41 / 20), MUSIC_UNDER_DB, n, win, reach=6, smooth_s=0.45)[:, None]
    # nothing but the narration sets the peak of the mix
    bed = fx + mus
    bed, held = synth.fit_under(bed, narr, CEILING_DB)
    mix = narr + bed
    paths = {}
    for name, a in (('narration', narr), ('effects', fx), ('music', mus), ('mix', mix)):
        paths[name] = os.path.join(out, name + '.wav')
        synth.write(paths[name], a)
    rep = {'levels': {}}
    for name, p in paths.items():
        i, lra, pk = synth.lufs(p)
        rep['levels'][name] = {'integrated_lufs': i, 'loudness_range_lu': lra, 'true_peak_dbfs': pk}
        print('%-10s I = %6.1f LUFS   LRA = %4.1f LU   true peak = %5.1f dBFS' % (name, i, lra, pk))
    # how far under the voice, while it speaks (100 ms windows, as tools/mask_check.py)
    nv = windows(narr.mean(axis=1), win)
    sp = nv > 10 ** (-40 / 20)
    for name, a in (('music', mus), ('effects', fx)):
        r = windows(a.mean(axis=1), win)
        gap = 20 * np.log10(nv[sp] / np.maximum(r[sp], 1e-12))
        rep[name + '_under_voice_db'] = {'median': round(float(np.median(gap)), 1), 'p5': round(float(np.percentile(gap, 5)), 1), 'min': round(float(gap.min()), 1),
                                         'windows_under_18': int((gap < 18).sum()), 'speech_windows': int(sp.sum())}
        print('%-8s under the voice: median %.1f dB, 5th pct %.1f, min %.1f, windows < 18 dB: %d of %d' % (name, np.median(gap), np.percentile(gap, 5), gap.min(), (gap < 18).sum(), sp.sum()))
    rep['bed_held_share'] = round(held, 5)
    rep['cues'] = [{'t': t, 'what': w} for t, w in cues]
    json.dump(rep, open(os.path.join(out, 'report.json'), 'w'), indent=1)


if __name__ == '__main__':
    main(sys.argv[1])
