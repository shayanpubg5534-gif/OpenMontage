#!/usr/bin/env python3
"""Section A's sound (film 0 to 220.87 s): the locked narration, the effects and the score, mixed, measured, and
measured again after AAC compression.

    PYTHONPATH=/dev/shm/pylib python3 mix_a.py OUT_DIR [--score SCORE_DIR] [--fx EFFECTS_RAW.wav | --events FILE ...]
      SCORE_DIR holds score.wav from score_a.py (default OUT_DIR/../score); the effects come from fx_a.py's
      effects_raw.wav (default OUT_DIR/../fx/effects_raw.wav) or are rendered here from EVENTS files.
      -> narration.wav, effects.wav, music.wav, mix.wav (24-bit, 48 kHz), mix_aac192.m4a, report.json

The approved mix rules (mix.py, the revised opening), carried over unchanged; mix.py's helpers are copied here rather
than imported, because importing mix.py pulls in the opening's picture modules, which are being rebuilt:
  narration  the locked Rev 5.2 recording at its own level, untouched, cut at 220.80 s with a short fade (the next
             line, chapter 2's first, starts at 220.87);
  music      to the approved raw level (-20 LUFS over the opening's first 88 s), a gentle 1 to 4 kHz dip (-4 dB)
             while the voice speaks, and held at least 20 dB under the voice in every 100 ms window while it speaks
             (the rule is 18); in the pauses it comes up to its own level;
  effects    ducked under the voice, set to -30 LUFS, peaks rounded at -13 dBFS, never closer than 12 dB to the voice
             in any speech window; the median sits well over 16 dB under it;
  peaks      nothing but the narration sets the peak: the bed is held back only at instants where narration plus bed
             would pass the ceiling; the ceiling is lowered until the AAC 192k export measures no higher than -4.2 dBTP.
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import common                      # noqa: E402
import synth                       # noqa: E402

SR = synth.SR
DUR = 220.87
NARR_CUT = 220.80
MUSIC_UNDER_DB = 20.0
MUSIC_REF = (0.0, 88.0, -20.0)     # the approved raw music level: -20 LUFS over the opening's 88 s
FX_TARGET_LUFS = -30.0
FX_UNDER_DB = 12.0
CEILING_DB = -4.6
AAC_TP_MAX = -4.2
TARGET_LUFS = -16.0


# ---- the approved mix's helpers (mix.py), unchanged ------------------------------------------------------------------------
def windows(x, win):
    k = len(x) // win
    return np.sqrt((x[:k * win].reshape(k, win) ** 2).mean(axis=1) + 1e-14)


def dip(x, lo=1000.0, hi=4000.0, db=-4.0):
    X = np.fft.rfft(x, axis=0)
    f = np.fft.rfftfreq(len(x), 1.0 / SR)
    g = 1 + (10 ** (db / 20) - 1) * synth.smooth((f - lo * 0.7) / (lo * 0.3)) * (1 - synth.smooth((f - hi) / (hi * 0.4)))
    return np.fft.irfft(X * g[:, None], len(x), axis=0)


def hold_under(x, v, speak, under_db, n, win, reach, smooth_s):
    m = windows(x.mean(axis=1), win)
    lim = np.where(speak, v * 10 ** (-under_db / 20), np.inf)
    g = np.minimum(1.0, lim / np.maximum(m, 1e-9))
    gp = np.pad(g, reach, mode='edge')
    g = np.minimum.reduce([gp[i:i + len(g)] for i in range(2 * reach + 1)])
    gs = np.interp(np.arange(n), (np.arange(len(g)) + 0.5) * win, g)
    k = int(smooth_s * SR)
    gs = synth.conv_same(np.pad(gs, k, mode='edge'), np.hanning(k) / np.hanning(k).sum())[k:-k]
    return gs


# ---- measuring ------------------------------------------------------------------------------------------------------------
def ebur128(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    return {'integrated_lufs': float(tail.split('I:')[1].split('LUFS')[0]), 'loudness_range_lu': float(tail.split('LRA:')[1].split('LU')[0]),
            'true_peak_dbtp': float(tail.split('Peak:')[1].split('dBFS')[0])}


def lufs_of(a, tmp):
    synth.write(tmp, a / max(1.0, np.abs(a).max()))
    return ebur128(tmp)['integrated_lufs'] + 20 * math.log10(max(1.0, np.abs(a).max()))


def aac(src, dst):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), dst], check=True)
    m = ebur128(dst)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', dst, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], check=True, capture_output=True).stdout
    dec = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).astype(np.float64)
    return m, dec


def under_voice(narr, x, win, thr_db=-40.0):
    nv = windows(narr.mean(axis=1), win)
    sp = nv > 10 ** (thr_db / 20)
    r = windows(x.mean(axis=1), win)
    m = min(len(nv), len(r))
    gap = 20 * np.log10(nv[:m][sp[:m]] / np.maximum(r[:m][sp[:m]], 1e-12))
    return {'median': round(float(np.median(gap)), 1), 'p5': round(float(np.percentile(gap, 5)), 1), 'min': round(float(gap.min()), 1),
            'windows_under_18': int((gap < 18).sum()), 'windows_under_16': int((gap < 16).sum()), 'speech_windows': int(sp[:m].sum())}


# ---- the mix --------------------------------------------------------------------------------------------------------------
def main(out, score_dir=None, fx_path=None, events=None):
    os.makedirs(out, exist_ok=True)
    tmp = os.path.join(out, '_tmp_measure.wav')
    n = int(round(DUR * SR))
    tt = np.arange(n) / SR
    win = SR // 10

    # narration: the locked recording, cut at 220.80 with a short fade (the room after the last word is silence)
    narr = np.zeros((n, 2))
    nr = synth.read_narration(common.NARRATION, 0.0, NARR_CUT)
    narr[:len(nr)] = nr
    narr *= (1 - synth.smooth((tt - (NARR_CUT - 0.08)) / 0.08))[:, None]
    v = windows(narr.mean(axis=1), win)
    speak = v > 10 ** (-45 / 20)

    # effects
    if events:
        import fx_a
        ev, beds = [], []
        for f in events:
            e, b = fx_a.load(f)
            ev += e
            beds += b
        fx, cues = fx_a.render(ev, beds, DUR)
    else:
        fx_path = fx_path or os.path.join(os.path.dirname(out.rstrip('/')), 'fx', 'effects_raw.wav')
        fx, _ = sf.read(fx_path, always_2d=True)
        cp = os.path.join(os.path.dirname(fx_path), 'fx_cues.json')
        cues = json.load(open(cp)) if os.path.exists(cp) else []
    fx = np.pad(fx, ((0, max(0, n - len(fx))), (0, 0)))[:n]
    fx, _ = synth.duck(fx, narr)
    fx *= 10 ** ((FX_TARGET_LUFS - lufs_of(fx, tmp)) / 20.0)
    fx = synth.soft_limit(fx, synth.EFFECTS_CEILING_DB)
    fx *= hold_under(fx, v, speak, FX_UNDER_DB, n, win, reach=1, smooth_s=0.06)[:, None]

    # music
    score_dir = score_dir or os.path.join(os.path.dirname(out.rstrip('/')), 'score')
    mus, _ = sf.read(os.path.join(score_dir, 'score.wav'), always_2d=True)
    mus = np.pad(mus, ((0, max(0, n - len(mus))), (0, 0)))[:n]
    a, b, target = MUSIC_REF
    mus *= 10 ** ((target - lufs_of(mus[int(a * SR):int(b * SR)], tmp)) / 20.0)
    act = np.repeat(speak.astype(float), win)
    act = np.pad(act, (0, n - len(act)))
    k = int(0.25 * SR)
    act = synth.conv_same(act, np.hanning(k) / np.hanning(k).sum())
    mus = mus * (1 - act[:, None]) + dip(mus) * act[:, None]
    mus *= hold_under(mus, v, v > 10 ** (-41 / 20), MUSIC_UNDER_DB, n, win, reach=6, smooth_s=0.45)[:, None]
    tail = 1 - synth.smooth((tt - (DUR - 0.25)) / 0.25)            # the section's last frame is quiet
    mus *= tail[:, None]
    fx *= tail[:, None]

    # peaks: only the narration sets them; lower the bed's ceiling until the AAC export passes
    ceiling = CEILING_DB
    for attempt in range(8):
        bed, held = synth.fit_under(fx + mus, narr, ceiling)
        mix = narr + bed
        paths = {}
        for name, x in (('narration', narr), ('effects', fx), ('music', mus), ('mix', mix)):
            paths[name] = os.path.join(out, name + '.wav')
            synth.write(paths[name], x)
        m_aac, dec = aac(paths['mix'], os.path.join(out, 'mix_aac192.m4a'))
        print('ceiling %.2f dB: AAC true peak %.2f dBTP, I %.1f LUFS' % (ceiling, m_aac['true_peak_dbtp'], m_aac['integrated_lufs']))
        if m_aac['true_peak_dbtp'] <= AAC_TP_MAX - 0.05:
            break
        ceiling -= 0.2
    rep = {'duration_s': DUR, 'narration_cut_s': NARR_CUT, 'bed_ceiling_dbfs': round(ceiling, 2), 'bed_held_share': round(held, 5), 'levels': {}}
    for name, p in paths.items():
        rep['levels'][name] = ebur128(p)
        print('%-10s I = %6.1f LUFS   LRA = %4.1f LU   true peak = %5.1f dBTP' % ((name,) + tuple(rep['levels'][name].values())))
    rep['levels']['mix_aac192'] = m_aac
    print('AAC 192k   I = %6.1f LUFS   LRA = %4.1f LU   true peak = %5.1f dBTP' % tuple(m_aac.values()))
    # the decoded AAC against the mix: same length, no dropout, small error
    m = min(len(dec), len(mix))
    from scipy.signal import correlate
    seg = slice(int(10 * SR), int(20 * SR))
    xc = correlate(dec[seg, 0], mix[seg, 0], mode='full', method='fft')
    lag = int(np.argmax(xc)) - (len(mix[seg, 0]) - 1)
    d0 = dec[max(0, lag):m + min(0, lag)]
    m0 = mix[max(0, -lag):max(0, -lag) + len(d0)]
    err = d0 - m0[:len(d0)]
    rep['aac_check'] = {'decoded_seconds': round(len(dec) / SR, 3), 'encoder_delay_samples': int(lag),
                        'error_vs_mix_db': round(float(10 * np.log10(np.mean(err ** 2) / np.mean(m0 ** 2))), 1),
                        'silent_100ms_windows_where_mix_sounds': int(((windows(d0.mean(1), win) < 1e-5) & (windows(m0.mean(1), win) > 1e-3)).sum())}
    rep['music_under_voice_db'] = under_voice(narr, mus, win)
    rep['effects_under_voice_db'] = under_voice(narr, fx, win)
    for k in ('music_under_voice_db', 'effects_under_voice_db'):
        g = rep[k]
        print('%-22s median %.1f dB, 5th pct %.1f, min %.1f, windows < 18 dB: %d of %d' % (k, g['median'], g['p5'], g['min'], g['windows_under_18'], g['speech_windows']))
    # the music in the pauses: how loud it gets where the voice is silent (100 ms windows)
    mv = windows(mus.mean(1), win)
    q = ~(v > 10 ** (-45 / 20))
    rep['music_in_pauses_dbfs_rms'] = {'p50': round(float(20 * np.log10(np.median(mv[q[:len(mv)]]) + 1e-12)), 1),
                                       'p95': round(float(20 * np.log10(np.percentile(mv[q[:len(mv)]], 95) + 1e-12)), 1)}
    rep['fx_cues'] = cues
    json.dump(rep, open(os.path.join(out, 'report.json'), 'w'), indent=1)
    return rep


if __name__ == '__main__':
    args = sys.argv[1:]
    opts = {}
    for key in ('--score', '--fx'):
        if key in args:
            i = args.index(key)
            opts[key] = args[i + 1]
            del args[i:i + 2]
    ev = None
    if '--events' in args:
        i = args.index('--events')
        ev = args[i + 1:]
        del args[i:]
    main(args[0], opts.get('--score'), opts.get('--fx'), ev)
