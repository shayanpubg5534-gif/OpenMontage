#!/usr/bin/env python3
"""Narration Revision 5.3: Revision 5.2 with one line changed, c5_06.4 (film 12:56.7), authorized December 25, 2026.

    .venv/bin/python build_r53.py voice      voices the line (Kokoro bm_george, speed 0.95: the settings of the whole film)
    .venv/bin/python build_r53.py track OUT  OUT/narration.wav: the Revision 5.2 track with that line's window replaced
    .venv/bin/python build_r53.py data       data/timing.json, data/caps.json, artifacts/words_film.json and the checks

The line begins at the same sample as before (776.672 s) and ends before the next line begins (790.105 s), so nothing
else in the film moves. Four pauses inside the new line are cut to the length the narrator gives them elsewhere, in the
silence itself; the speech is not sped up. The 5.2 track is the voice at one gain (1.3683, 2.7 dB) with its peaks held at 0.595:
`voice` proves that by making the old line the same way and comparing it with the track.
"""
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

HERE = Path(__file__).resolve().parent
EP = HERE.parents[2]
KIT = EP.parents[1]
HOME = Path(os.environ.get('OPENMONTAGE_HOME', '/home/user/OpenMontage'))        # the checkout with the tools, the voice cache and the 5.2 track
sys.path[:0] = [str(KIT / 'scripts'), str(HOME)]
R52 = EP / 'phase8' / 'narration_r52'
TRACK = HOME / 'projects/american-housing-affordability/phase7/hyperframes_r52/narration.wav'
CACHE = HOME / 'projects/american-housing-affordability/phase7/assets/audio'
WORK = Path(os.environ.get('VOX_OUT', '/dev/shm/w/vox/r53'))
LINE, NEXT = 'c5_06.4', 'c5_07.1'
OLD = 'By June 2022, the thirty-two with more than a thousand homes each held nearly four hundred fifty thousand homes: about three percent of single-family rentals nationally.'
NEW = 'By June 2022, thirty-two investors each owned more than a thousand homes. Together, nearly four hundred fifty thousand: about three percent of single-family rentals nationally.'
GAIN, PEAK, LAG = 1.3683, 0.595, -12
PAGES = ['By June 2022,', '32 investors each owned', 'more than a thousand homes.', 'Together, nearly 450,000:', 'about 3% of single-family rentals nationally.']      # one thought to a page
PAUSES = [0.33, 0.20, 0.46, 0.25, 0.37]          # s: after "2022,", before "each", after "homes.", after "Together,", after "thousand:"
GATE, SR, FPS = -34.0, 48000, 30


def tts(text, name):
    from tools.audio import kokoro_tts as K
    t = next(c for c in vars(K).values() if isinstance(c, type) and c.__module__ == K.__name__)()
    raw, cut = WORK / ('v_%s.wav' % name), WORK / ('vt_%s.wav' % name)
    r = t.execute({'text': text, 'voice': 'bm_george', 'speed': 0.95, 'output_path': str(raw)})
    assert r.success, r.error
    edge = 'silenceremove=start_periods=1:start_threshold=-50dB'
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', str(raw), '-af', edge + ',areverse,' + edge + ',areverse', '-ar', '24000', '-ac', '1', str(cut)], check=True)
    return cut


def pauses(x, sr):
    w = sr // 100
    r = np.sqrt(np.maximum((x[:len(x) // w * w].reshape(-1, w) ** 2).mean(1), 1e-12))
    q = 20 * np.log10(r / r.max()) < GATE
    out, i = [], 0
    while i < len(q):
        j = i
        while j < len(q) and q[j]:
            j += 1
        if j - i >= 12 and i > 0 and j < len(q):
            out.append((i * w, j * w))
        i = max(j, i + 1)
    return out


def tighten(x, sr, want):
    """Takes the middle out of each pause, where it is quietest, with a 6 ms cross-fade."""
    P = pauses(x, sr)
    assert len(P) == len(want), [(a / sr, (b - a) / sr) for a, b in P]
    k, out, at, log = int(0.006 * sr), [], 0, []
    fade = np.linspace(0, 1, k)
    for (a, b), t in zip(P, want):
        cut = (b - a) - int(t * sr)
        log.append((round(a / sr, 2), round((b - a) / sr, 2), t))
        if cut <= 0:
            continue
        e = np.convolve(x[a:b] ** 2, np.ones(cut + k), 'valid')                    # the quietest stretch of that length
        c = a + int(np.argmin(e))
        head = x[at:c + k].copy()
        head[-k:] = head[-k:] * (1 - fade) + x[c + cut:c + cut + k] * fade
        out.append(head)
        at = c + cut + k
    out.append(x[at:])
    return np.concatenate(out), log


def film(path):
    """The line at 48 kHz stereo, at the track's gain, its peaks held where the track holds them."""
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-af', 'aresample=48000,volume=%.4f,aresample=192000,alimiter=limit=%.4f:attack=10:release=100:level=0:latency=1,aresample=48000' % (GAIN, PEAK),
                        '-f', 'f32le', '-ac', '1', '-'], capture_output=True, check=True).stdout
    return np.clip(np.frombuffer(r, np.float32).astype(float), -PEAK, PEAK)


def seg(k):
    return next(s for s in json.loads((R52 / 'artifacts/narration_timing.json').read_text())['segments'] if s['id'] == k)


def voice():
    WORK.mkdir(parents=True, exist_ok=True)
    old = tts(OLD, 'old')
    cached = CACHE / ('vt_%s.wav' % seg(LINE)['key'])
    same = old.read_bytes() == cached.read_bytes()
    y = film(old)
    a = int(round(seg(LINE)['start'] * SR)) + LAG
    with sf.SoundFile(TRACK) as f:
        f.seek(a)
        z = f.read(len(y))
    z = z[:, 0]
    c = np.fft.irfft(np.fft.rfft(np.pad(z, (2000, 2000)), 1 << 20) * np.conj(np.fft.rfft(y, 1 << 20)), 1 << 20)[:4000]
    off = int(c.argmax()) - 2000                                                   # 0: the chain adds no delay
    err = 20 * math.log10(np.sqrt(((y - z) ** 2).mean()) / np.sqrt((z ** 2).mean()))
    x, sr = sf.read(tts(NEW, 'new_raw'))
    t, log = tighten(x, sr, PAUSES)
    sf.write(WORK / 'vt_new.wav', t, sr, subtype='PCM_16')
    rep = {'line': LINE, 'text': NEW, 'voice': 'kokoro bm_george, speed 0.95 (unchanged)', 'old_line_voiced_again_is_the_same_file': same,
           'old_line_through_this_chain_against_the_track_db': round(err, 1), 'chain_delay_samples': off, 'raw_s': round(len(x) / sr, 3), 'final_s': round(len(t) / sr, 3),
           'pauses_at_was_now_s': log, 'old_line_s': round(seg(LINE)['end'] - seg(LINE)['start'], 3)}
    (HERE / 'artifacts/voice.json').write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1))


def track(out):
    y = film(WORK / 'vt_new.wav')
    a = int(round(seg(LINE)['start'] * SR)) + LAG
    lo, hi = int(776.40 * SR), int(789.95 * SR)                                  # both ends in digital silence of the 5.2 track
    x, sr = sf.read(TRACK, dtype='int16', always_2d=True)
    assert sr == SR and np.abs(x[lo - 2400:lo + 2400]).max() <= 40 and np.abs(x[hi - 2400:hi + 2400]).max() <= 40
    n = x.copy()
    n[lo:hi] = 0
    k = int(0.004 * SR)
    y[:k] *= np.linspace(0, 1, k)
    y[-k:] *= np.linspace(1, 0, k)
    n[a:a + len(y)] = np.round(y * 32767).astype(np.int16)[:, None]
    assert a + len(y) < hi
    Path(out).mkdir(parents=True, exist_ok=True)
    sf.write(Path(out) / 'narration.wav', n, SR, subtype='PCM_16')
    b, _ = sf.read(Path(out) / 'narration.wav', dtype='int16', always_2d=True)
    d = np.nonzero((b != x).any(1))[0]
    rep = {'samples': len(b), 'same_length': len(b) == len(x), 'first_changed_s': d[0] / SR, 'last_changed_s': d[-1] / SR,
           'line_s': [a / SR, (a + len(y)) / SR], 'peak': float(np.abs(y).max())}
    (HERE / 'artifacts/splice.json').write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep))


def data():
    import narrate
    s0, dur = seg(LINE)['start'], sf.info(WORK / 'vt_new.wav').duration
    sg = [{'id': LINE, 'text': NEW, 'file': str(WORK / 'vt_new.wav'), 'start': s0, 'end': round(s0 + dur, 3)}]
    words = narrate.transcribe_lines(sg, 'small.en')
    heard = ' '.join(w['word'] for w in words)
    line = narrate.reconcile(words, sg)[0]
    for w in line['words']:
        w['word'] = w['word'].replace(',:', ':')                                   # the transcript's comma and the script's colon
    mism = narrate.audio_check(words, sg)
    for w, (a, b, o) in zip(line['words'], json.loads((R52 / 'data/timing.json').read_text())[LINE]['w'][:3]):
        assert w['word'] == o and abs(w['start'] - a) < 0.034 and abs(w['end'] - b) < 0.034         # "By June 2022,": the same words within a frame:
        w['start'], w['end'] = a, b                                                                 # the approved highlight stays, and so do those frames
    T = json.loads((R52 / 'data/timing.json').read_text())
    T2 = {k: v for k, v in T.items()}
    T2[LINE] = {'s': round(line['start'], 3), 'e': round(line['end'], 3), 'w': [[w['start'], w['end'], w['word']] for w in line['words']]}
    (HERE / 'data/timing.json').write_text(json.dumps(T2))
    P = json.loads((R52 / 'data/caps.json').read_text())
    a, b = seg(LINE)['start'] - 0.02, seg(NEXT)['start'] - 0.02
    keep0, keep1 = [p for p in P if p['s'] < a], [p for p in P if p['s'] >= b]
    pg, left = [], list(line['words'])
    for text in PAGES:
        k = len(text.split())
        assert ' '.join(w['word'] for w in left[:k]) == text, (text, left[:k])
        pg.append({'words': left[:k]})
        left = left[k:]
    assert not left
    esc = lambda q: q.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    new = []
    for i, p in enumerate(pg):
        s_ms, e_ms = int(p['words'][0]['start'] * 1000), int(p['words'][-1]['end'] * 1000)
        n_ms = int(pg[i + 1]['words'][0]['start'] * 1000) if i + 1 < len(pg) else int(keep1[0]['w'][0][0])
        fr = round(s_ms / 1000 * FPS)
        new.append({'i': 0, 's': fr / FPS, 'd': max(1, round((min(n_ms, e_ms + 700) - s_ms) / 1000 * FPS)) / FPS, 'w': [[int(w['start'] * 1000), int(w['end'] * 1000), esc(w['word'])] for w in p['words']]})
    Q = keep0 + new + keep1
    Q = [dict(p, i=i) for i, p in enumerate(Q)]
    (HERE / 'data/caps.json').write_text(json.dumps(Q))
    strip = lambda L: [{k: v for k, v in p.items() if k != 'i'} for p in L]
    rep = {'heard': heard, 'mismatches': mism, 'pages': [len(P), len(Q)], 'line_52': [T[LINE]['s'], T[LINE]['e']], 'line_53': [T2[LINE]['s'], T2[LINE]['e']],
           'every_other_line_identical': all(T[k] == T2[k] for k in T if k != LINE) and list(T) == list(T2),
           'pages_before_and_after_identical': strip(Q[:len(keep0)]) == strip(keep0) and strip(Q[-len(keep1):]) == strip(keep1),
           'words': T2[LINE]['w']}
    (HERE / 'data/check.json').write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=0))


if __name__ == '__main__':
    {'voice': voice, 'data': data}.get(sys.argv[1], lambda: track(sys.argv[2]))()
