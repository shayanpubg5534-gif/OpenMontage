#!/usr/bin/env python3
"""Per-shot lifts that clear the caption band (b/lifts.json, read by b/stage.lift_at).

    band_fit.py fit T1,T2,...    for each shot containing one of these film times (shots with picture under the captions,
                                 found on the film's contact sheets and a band scan), measure where the picture's busy
                                 content ends (8 px blocks with dense edges, 640 x 360, six frames a second) and choose the
                                 smallest change that brings it above 0.82 of the frame height: first a move up while the
                                 top keeps 4% clear, then drawing smaller about the top edge (not below 0.80).
The caption plate (52 px, one line) spans 0.853 to 0.944 of the height.
"""
import importlib, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PROD, 'b'))
sys.path.insert(0, PROD)
import section_b    # noqa: E402
import stage        # noqa: E402

W, H = 640, 360
LIMIT, TOPM, SMIN = 0.82, 0.04, 0.80


def extent(im):
    g = im.astype(np.float32).mean(axis=2)
    e = np.zeros_like(g, bool)
    e[:, :-1] |= np.abs(np.diff(g, axis=1)) > 28
    e[:-1, :] |= np.abs(np.diff(g, axis=0)) > 28
    blk = e[:H // 8 * 8, :W // 8 * 8].reshape(H // 8, 8, W // 8, 8).mean(axis=(1, 3)) > 0.12
    rows = np.where(blk.any(axis=1))[0]
    if not len(rows):
        return None, None
    return rows.min() * 8 / H, (rows.max() + 1) * 8 / H


def fit(times):
    out = {}
    stage._LIFTS = {}                      # measure the unlifted picture
    for a, b, m in section_b.CHAPTERS:
        mod = importlib.import_module(m)
        ts = [t for t in times if a / 30.0 <= t <= b / 30.0]
        if not ts:
            continue
        sc = mod.Scene(W, H)
        for t0, t1 in stage.shots(mod.Scene.KEYS, mod.Scene.RANGE):
            if not any(t0 <= t < t1 for t in ts):
                continue
            f0, f1 = max(a, int(round(t0 * 30))), min(b, int(round(t1 * 30)) - 1)
            tops, bots = [], []
            for f in range(f0, f1 + 1, 5):
                tp, bt = extent(sc.frame(f))
                if bt is not None:
                    tops.append(tp)
                    bots.append(bt)
            B = float(np.percentile(bots, 98))
            T = float(np.percentile(tops, 2))
            if B <= 0.84:
                continue
            s, dy = 1.0, B - LIMIT
            if T - dy < TOPM:
                s = LIMIT / B if T < TOPM else (LIMIT - TOPM) / (B - T)
                s = max(SMIN, min(1.0, s))
                dy = max(0.0, s * B - LIMIT)
            out.setdefault(m, []).append([round(t0, 3), round(t1, 3), round(s, 4), round(dy, 4)])
            print('%s %7.2f-%7.2f  top %.3f bottom %.3f  ->  s %.3f dy %.3f' % (m, t0, t1, T, B, s, dy), flush=True)
    json.dump(out, open(os.path.join(PROD, 'b', 'lifts.json'), 'w'), indent=1)


if __name__ == '__main__':
    fit([float(v) for v in sys.argv[2].split(',')])
