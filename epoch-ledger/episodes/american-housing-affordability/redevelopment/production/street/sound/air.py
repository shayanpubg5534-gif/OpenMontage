#!/usr/bin/env python3
"""Quiet outdoor air under Chapters 3 to 6, as Chapters 1 and 2 already have.

    air.py IN_DIR OUT_DIR        (each holds mix.flac, effects.flac, music.flac, narration.flac; from film frame 11618)

Measured on December 22, 2026: without it the sound fell to -45 to -58 dBFS in 77 pauses between sentences, so each
effect started out of nothing. The bed is fx_a.py's own air, room tone (kitchen) and crickets (the 1981 night), set to
-45 dBFS, half that under the voice; it leaves with the coda. Voice, music and effects keep their samples.
"""
import os
import shutil
import sys

import numpy as np
import soundfile as sf

PROD = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [os.path.join(PROD, 'sound'), PROD]
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import fx_a as FA                  # noqa: E402
from ride import ceiling           # noqa: E402

SR, T0 = 48000, 11618 / 30
NIGHT, KITCHEN, OUT = (471.5, 493.7), (895.6, 903.3), (966.0, 975.0)
DB = -45.0


def bed(dur, *kinds):
    """dur seconds of the film's own background sound, in stereo."""
    D = FA.Desk(dur)
    FA.beds_render(D, [(-2.0, dur + 2.0) + k for k in kinds])
    x = np.asarray(FA.desk_render(D, fade_out=0.02), np.float32)[:int(dur * SR)]
    return x


def loop(x, n, cross=3.0):
    """x joined to itself with long equal-power fades until it is n samples long."""
    c = int(cross * SR)
    u = np.linspace(0, np.pi / 2, c, dtype=np.float32)[:, None]
    body = x[c // 3: -c // 3]
    y = np.zeros((n, 2), np.float32)
    i = 0
    while i < n:
        q = body.copy()
        if i:
            q[:c] *= np.sin(u)
        q[-c:] *= np.cos(u)
        m = min(len(q), n - i)
        y[i:i + m] += q[:m]
        i += len(q) - c
    return y


def main():
    src, dst = sys.argv[1:3]
    os.makedirs(dst, exist_ok=True)
    mix = sf.read(os.path.join(src, 'mix.flac'), dtype='float32', always_2d=True)[0]
    n = len(mix)
    k = lambda q: int(round((q - T0) * SR))
    rms = lambda q: float(np.sqrt((q ** 2).mean()))
    a = bed(64.0, ('air',))
    x = loop(a * (10 ** (DB / 20) / rms(a[SR * 5:-SR * 5])), n)

    def place(y, p, q, g, solo):
        """y over the stretch p..q with half-second fades; solo: in place of the air."""
        i, m = k(p), min(len(y), k(q) - k(p))
        f = np.clip(np.minimum(np.arange(m), np.arange(m)[::-1]) / (0.5 * SR), 0, 1).astype(np.float32)[:, None]
        x[i:i + m] = x[i:i + m] * (1 - f * solo) + y[:m] * f * g
    y = bed(KITCHEN[1] - KITCHEN[0], ('room', 1.0))
    place(y, *KITCHEN, 10 ** (DB / 20) / rms(y[SR:-SR]), 1.0)
    y = bed(NIGHT[1] - NIGHT[0], ('crickets', 1.0))
    place(y, *NIGHT, 10 ** ((DB - 5) / 20) / rms(y[SR:-SR]), 0.0)
    # half as loud while the voice speaks: it is there for the pauses
    v = sf.read(os.path.join(src, 'narration.flac'), dtype='float32', always_2d=True)[0]
    w = SR // 100
    e = np.sqrt((v[:len(v) // w * w] ** 2).mean(1).reshape(-1, w).mean(1))
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    sp = uniform_filter1d(maximum_filter1d((e > 10 ** (-42 / 20)).astype(np.float32), 9), 25)
    t = np.arange(n) / SR
    g = 1 - 0.5 * np.interp(t, (np.arange(len(sp)) + 0.5) * w / SR, sp)
    g *= np.interp(T0 + t, OUT, [1.0, 0.0])
    x *= g.astype(np.float32)[:, None]
    del v, g, t
    for f in ('mix.flac', 'effects.flac'):
        y = (mix if f == 'mix.flac' else sf.read(os.path.join(src, f), dtype='float32', always_2d=True)[0]) + x
        y = ceiling(y) if f == 'mix.flac' else y
        print(f, 'peak %.2f dBFS' % (20 * np.log10(np.abs(y).max())))
        sf.write(os.path.join(dst, f), y, SR, subtype='PCM_24')
    for f in ('music.flac', 'narration.flac'):
        shutil.copy2(os.path.join(src, f), os.path.join(dst, f))


if __name__ == '__main__':
    main()
