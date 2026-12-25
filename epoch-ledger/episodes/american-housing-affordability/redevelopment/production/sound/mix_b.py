#!/usr/bin/env python3
"""Section B's sound (film 220.87 to 966.5 s, chapters 2 to 6): the locked narration, the effects and the score, mixed by
Section A's approved rules (mix_a.py), measured, and joined to Section A's approved mix into the film's mix.

    PYTHONPATH=/dev/shm/pylib python3 mix_b.py OUT_DIR --fx FX_DIR --score SCORE_DIR [--join A_MIX.wav]
      FX_DIR/effects_raw.wav from fx_b.py, SCORE_DIR/score.wav from score_b.py (both start at 220.87 s)
      -> OUT_DIR/narration.flac, effects.flac, music.flac, mix.flac (24-bit, 48 kHz, section B only), mix_aac192.m4a,
         report.json; with --join: OUT_DIR/film_mix.flac (0 to 966.5 s: Section A's mix, then this one, sample for
         sample), film_aac192.m4a and the film's levels in report.json

The rules are mix_a.py's, unchanged:
  narration  the locked Rev 5.2 recording at its own level, untouched (chapter 2's first word begins at 220.865 s; the
             section starts at 220.87 with a 3 ms fade so the onset keeps its attack);
  music      at chapter 1's level (Section A's raw score got +22.3 dB, which put its chapter 1 at -28.9 LUFS;
             chapters 2 to 6 are set to the same -28.9 over the section), so the score keeps one level across the cut; a 1 to 4 kHz dip (-4 dB) while the voice speaks; held at
             least 20 dB under the voice in every 100 ms window; its 1 to 4 kHz band 6 dB under the voice's;
  effects    ducked under the voice, set to -30 LUFS, peaks rounded at -13 dBFS, at least 12 dB under the voice in every
             speech window, their 1 to 4 kHz band 9 dB under the voice's;
  peaks      only the narration sets the peak; the bed's ceiling is lowered until the AAC 192k export is at most -4.2 dBTP.

Memory: the picture renders share this machine, so the section is processed in blocks of 60 s with 6 s of context on
each side (every rule is local: 100 ms windows, holds that reach 0.6 s, smoothing under 0.5 s), and the one global value,
the effects' loudness, is measured between two passes. Nothing here holds more than a few hundred MB.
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
import mix_a as MA                 # noqa: E402

SR = synth.SR
T0, T1 = 220.87, 966.5
DUR = round(T1 - T0, 2)            # 745.63
N = int(round(DUR * SR))
WIN = SR // 10
BLOCK = 600 * WIN                  # 60 s
PAD = 60 * WIN                     # 6 s
# Section A's raw score got +22.3 dB (its first 88 s, -42.3 LUFS, to the approved -20). Its chapter 1 (88 to 220.87 s, the
# same table world) measured -51.2 LUFS raw, so -28.9 after that gain; chapters 2 to 6 are brought to the same -28.9 over
# the section, so the score does not drop 5 dB at the chapter 2 card (their raw score measures -56.5).
MUSIC_TARGET_LUFS = -28.9
# Section A's review found the held music falling into holes in short pauses and lifted three of them by 6 dB; here every
# short pause (0.4 to 1.6 s) gets that breath, still capped by the voice rule (block-local times, so one span covers all).
LIFTS = ((-1e9, 1e9, 6.0),)
TAIL_S = 0.25


def blocks(n=N):
    a = 0
    while a < n:
        b = min(n, a + BLOCK)
        yield a, b, max(0, a - PAD), min(n, b + PAD)
        a = b


def read_narration():
    cmd = ['ffmpeg', '-v', 'error', '-ss', '%.4f' % T0, '-t', '%.4f' % DUR, '-i', common.NARRATION, '-f', 's16le', '-ac', '2',
           '-ar', str(SR), '-']
    raw = subprocess.run(cmd, check=True, capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.int16).reshape(-1, 2)
    out = np.zeros((N, 2), dtype=np.float32)
    out[:min(N, len(a))] = a[:N] / np.float32(32768.0)
    k = int(0.003 * SR)
    out[:k] *= synth.smooth(np.arange(k) / k)[:, None].astype(np.float32)
    return out


def seg(path, pa, pb):
    with sf.SoundFile(path) as f:
        f.seek(pa)
        x = f.read(pb - pa, dtype='float64', always_2d=True)
    return np.pad(x, ((0, pb - pa - len(x)), (0, 0)))


def speech(nb):
    v = MA.windows(nb.mean(axis=1), WIN)
    return v, v > 10 ** (-45 / 20)


def tail_gain(a, b):
    t = (np.arange(a, b) / SR)
    return 1 - synth.smooth((t - (DUR - TAIL_S)) / TAIL_S)


def effects(raw_path, narr, out_path):
    # pass 1: ducked under the voice, written whole so its loudness can be measured once
    duck_path = out_path + '.ducked.wav'
    with sf.SoundFile(duck_path, 'w', SR, 2, subtype='FLOAT') as w:
        for a, b, pa, pb in blocks():
            fx, _ = synth.duck(seg(raw_path, pa, pb), narr[pa:pb].astype(np.float64))
            w.write(fx[a - pa:b - pa].astype(np.float32))
    gain_db = MA.FX_TARGET_LUFS - MA.ebur128(duck_path)['integrated_lufs']
    # pass 2: level, peaks rounded, held under the voice, the consonant band held under the voice's
    info = {'windows_cut': 0, 'windows_cut_over_6db': 0, 'windows_at_floor': 0}
    with sf.SoundFile(out_path, 'w', SR, 2, subtype='FLOAT') as w:
        for a, b, pa, pb in blocks():
            fx = seg(duck_path, pa, pb) * 10 ** (gain_db / 20)
            nb = narr[pa:pb].astype(np.float64)
            v, sp = speech(nb)
            n = pb - pa
            fx = synth.soft_limit(fx, synth.EFFECTS_CEILING_DB)
            fx *= MA.hold_under(fx, v, sp, MA.FX_UNDER_DB, n, WIN, reach=1, smooth_s=0.06)[:, None]
            fx, bi = MA.band_hold(fx, nb, sp, n, WIN)
            fx = fx[a - pa:b - pa] * tail_gain(a, b)[:, None]
            w.write(fx.astype(np.float32))
            for k in info:                                     # counted over each block with its context windows
                info[k] += bi[k]
    os.remove(duck_path)
    return round(gain_db, 2), info


def music(raw_path, narr, out_path):
    gain_db = MUSIC_TARGET_LUFS - MA.ebur128(raw_path)['integrated_lufs']
    pauses = []
    info = {'windows_cut': 0, 'windows_cut_over_6db': 0, 'windows_at_floor': 0}
    g = 10 ** (gain_db / 20)
    k = int(0.25 * SR)
    hk = np.hanning(k) / np.hanning(k).sum()
    with sf.SoundFile(out_path, 'w', SR, 2, subtype='FLOAT') as w:
        for a, b, pa, pb in blocks():
            mus = seg(raw_path, pa, pb) * g
            nb = narr[pa:pb].astype(np.float64)
            v, sp = speech(nb)
            n = pb - pa
            act = np.repeat(sp.astype(float), WIN)
            act = np.pad(act, (0, n - len(act)))
            act = synth.conv_same(act, hk)
            mb = MA.band_split(mus)
            mb *= ((1 - 10 ** (-4.0 / 20)) * act)[:, None]
            mus -= mb
            del mb, act
            mg, ps = MA.hold_music(mus, v, v > 10 ** (-41 / 20), MA.MUSIC_UNDER_DB, n, WIN, lifts=LIFTS)
            mus *= mg[:, None]
            mus, bi = MA.band_hold(mus, nb, sp, n, WIN, MA.MUSIC_BAND_UNDER_DB, MA.MUSIC_BAND_FLOOR_DB)
            mus = mus[a - pa:b - pa] * tail_gain(a, b)[:, None]
            w.write(mus.astype(np.float32))
            pauses += [(round(p0 + pa / SR + T0, 1), round(p1 + pa / SR + T0, 1), d) for p0, p1, d in ps if a <= p0 * SR + pa < b]
            for key in info:
                info[key] += bi[key]
    return round(gain_db, 2), pauses, info


def write_mix(narr, fx_path, mus_path, out, ceiling):
    held = 0
    paths = {k: os.path.join(out, k + '.flac') for k in ('narration', 'effects', 'music', 'mix')}
    ws = {k: sf.SoundFile(p, 'w', SR, 2, subtype='PCM_24') for k, p in paths.items()}
    for a, b, pa, pb in blocks():
        fx, mus = seg(fx_path, pa, pb), seg(mus_path, pa, pb)
        nb = narr[pa:pb].astype(np.float64)
        bed, h = synth.fit_under(fx + mus, nb, ceiling)
        c = slice(a - pa, b - pa)
        held += h * (pb - pa)
        for k, x in (('narration', nb[c]), ('effects', fx[c]), ('music', mus[c]), ('mix', nb[c] + bed[c])):
            ws[k].write(np.clip(x, -1, 1))
    for f in ws.values():
        f.close()
    return paths, held / sum(pb - pa for _, _, pa, pb in blocks())


def gaps(narr, fx_path, mus_path):
    """Section A's checks, window by window: each layer under the voice, and its 1 to 4 kHz band under the voice's."""
    nv, nbd, lv = [], [], {'music': [], 'effects': []}
    lb = {'music': [], 'effects': []}
    for a, b, pa, pb in blocks():
        c = slice((a - pa) // WIN, (a - pa) // WIN + (b - a) // WIN)
        nm = narr[pa:pb].astype(np.float64).mean(axis=1)
        nv.append(MA.windows(nm, WIN)[c])
        nbd.append(MA.windows(MA.band_split(nm), WIN)[c])
        for name, p in (('music', mus_path), ('effects', fx_path)):
            xm = seg(p, pa, pb).mean(axis=1)
            lv[name].append(MA.windows(xm, WIN)[c])
            lb[name].append(MA.windows(MA.band_split(xm), WIN)[c])
    nv, nbd = np.concatenate(nv), np.concatenate(nbd)
    sp = nv > 10 ** (-40 / 20)
    rep = {}
    for name in ('music', 'effects'):
        x, xb = np.concatenate(lv[name]), np.concatenate(lb[name])
        g = 20 * np.log10(nv[sp] / np.maximum(x[sp], 1e-12))
        gb = 20 * np.log10(nbd[sp] / np.maximum(xb[sp], 1e-12))
        worst = np.argsort(gb)[:5]
        idx = np.nonzero(sp)[0]
        rep[name + '_under_voice_db'] = {'median': round(float(np.median(g)), 1), 'p5': round(float(np.percentile(g, 5)), 1),
                                         'min': round(float(g.min()), 1), 'windows_under_18': int((g < 18).sum()),
                                         'windows_under_16': int((g < 16).sum()), 'speech_windows': int(sp.sum())}
        rep[name + '_speech_band_under_voice_db'] = {
            'median': round(float(np.median(gb)), 1), 'p5': round(float(np.percentile(gb, 5)), 1), 'min': round(float(gb.min()), 1),
            'windows_under_12': int((gb < 12).sum()), 'windows_under_6': int((gb < 6).sum()), 'windows_under_0': int((gb < 0).sum()),
            'worst_windows_film_s': [[round(float(idx[i] * WIN / SR + T0), 1), round(float(gb[i]), 1)] for i in worst]}
        q = ~sp
        rep[name + '_in_pauses_dbfs_rms'] = {'p50': round(float(20 * np.log10(np.median(x[q]) + 1e-12)), 1),
                                             'p95': round(float(20 * np.log10(np.percentile(x[q], 95) + 1e-12)), 1)}
    return rep


def join(a_mix, b_mix, dst):
    """Section A's approved mix, then section B's, sample for sample, into one 24-bit FLAC."""
    with sf.SoundFile(dst, 'w', SR, 2, subtype='PCM_24') as w:
        for p in (a_mix, b_mix):
            with sf.SoundFile(p) as f:
                assert f.samplerate == SR and f.channels == 2
                while True:
                    x = f.read(BLOCK, dtype='int32', always_2d=True)
                    if not len(x):
                        break
                    w.write(x)
    return sf.info(dst).frames


def aac_tp(src, dst):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), dst], check=True)
    return MA.ebur128(dst)


def main(out, fx_dir, score_dir, a_mix=None):
    os.makedirs(out, exist_ok=True)
    rep = {'section': [T0, T1], 'duration_s': DUR, 'music_target_lufs': MUSIC_TARGET_LUFS}
    narr = read_narration()
    fx_path, mus_path = os.path.join(out, '_effects.wav'), os.path.join(out, '_music.wav')
    rep['effects_gain_db'], rep['effects_band_hold'] = effects(os.path.join(fx_dir, 'effects_raw.wav'), narr, fx_path)
    print('effects: gain %.2f dB to %.0f LUFS; band hold %s' % (rep['effects_gain_db'], MA.FX_TARGET_LUFS, rep['effects_band_hold']))
    rep['music_gain_db'], rep['music_pauses_lifted'], rep['music_band_hold'] = music(os.path.join(score_dir, 'score.wav'), narr, mus_path)
    print('music: gain %.2f dB; band hold %s' % (rep['music_gain_db'], rep['music_band_hold']))
    ceiling = MA.CEILING_DB
    for attempt in range(8):
        paths, held = write_mix(narr, fx_path, mus_path, out, ceiling)
        m = aac_tp(paths['mix'], os.path.join(out, 'mix_aac192.m4a'))
        print('ceiling %.2f dB: AAC true peak %.2f dBTP, I %.1f LUFS' % (ceiling, m['true_peak_dbtp'], m['integrated_lufs']))
        if m['true_peak_dbtp'] <= MA.AAC_TP_MAX - 0.05:
            break
        ceiling -= 0.2
    rep['bed_ceiling_dbfs'], rep['bed_held_share'] = round(ceiling, 2), round(held, 5)
    rep['levels'] = {k: MA.ebur128(p) for k, p in paths.items()}
    rep['levels']['mix_aac192'] = m
    for k, v in rep['levels'].items():
        print('%-10s I = %6.1f LUFS   LRA = %4.1f LU   true peak = %5.1f dBTP' % ((k,) + tuple(v.values())))
    rep.update(gaps(narr, fx_path, mus_path))
    for k in ('music_under_voice_db', 'effects_under_voice_db', 'music_speech_band_under_voice_db', 'effects_speech_band_under_voice_db'):
        print(k, rep[k])
    os.remove(fx_path)
    os.remove(mus_path)
    if a_mix:
        film = os.path.join(out, 'film_mix.flac')
        frames = join(a_mix, paths['mix'], film)
        rep['film'] = {'frames': frames, 'seconds': frames / SR, 'levels': MA.ebur128(film),
                       'aac192': aac_tp(film, os.path.join(out, 'film_aac192.m4a'))}
        print('film mix: %d samples (%.3f s); %s; AAC %s' % (frames, frames / SR, rep['film']['levels'], rep['film']['aac192']))
    json.dump(rep, open(os.path.join(out, 'report.json'), 'w'), indent=1)
    return rep


if __name__ == '__main__':
    args = sys.argv[1:]
    opts = {}
    for key in ('--score', '--fx', '--join'):
        if key in args:
            i = args.index(key)
            opts[key] = args[i + 1]
            del args[i:i + 2]
    main(args[0], opts['--fx'], opts['--score'], opts.get('--join'))
