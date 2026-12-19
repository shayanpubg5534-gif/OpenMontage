#!/usr/bin/env python3
"""Motion audit of a rendered MP4 against the narration (QUALITY_CHECKLIST.md, steps 3–5).

Measures the delivered footage itself, not the plan:
  * dead time: stretches of at least --still seconds where nothing changes on screen (caption band excluded)
    while the narrator is speaking, listed with the words spoken over them;
  * pop-ins: an element that appears complete in a single frame (a one-frame change with stillness either side),
    away from cuts;
  * strips: for each shot, a contact strip of frames every --step seconds (intermediate animation states), to be
    looked at with the narration.

    python3 production/motion_audit.py RENDER.mp4 --t0 73.733 --module act1 [--strips OUTDIR]

--t0 is the timeline time of the MP4's first frame. --module names a production module with SHOTS
[(id, fn, start, end)]. Grain is static in this film, so an unchanged frame is truly unchanged. Original implementation.
"""
from __future__ import annotations

import argparse
import importlib
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as C  # noqa: E402

W, H, CAP = 320, 180, .78          # analysis size; the caption band (bottom 22 %) is excluded
PIX = 6                            # a pixel "changes" when it moves by more than this (0–255)


def frames(mp4: str) -> np.ndarray:
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.uint8).reshape(-1, H, W)[:, :int(H * CAP), :].astype(np.int16)


def audit(mp4: str, t0: float, shots, still: float = 1.0, moving_px: int = 4, fps: int = 30):
    a = frames(mp4)
    changed = (np.abs(np.diff(a, axis=0)) > PIX).sum(axis=(1, 2))         # pixels changed between frame i and i+1
    moving = changed >= moving_px
    t_of = lambda i: t0 + (i + 1) / fps
    shot_of = lambda t: next((s[0] for s in shots if s[2] - 1e-6 <= t < s[3] + 1e-6), "?")
    cuts = [s[2] for s in shots]
    dead, i, n = [], 0, len(moving)
    while i < n:
        if moving[i]:
            i += 1
            continue
        j = i
        while j < n and not moving[j]:
            j += 1
        ta, tb = t_of(i), t_of(j)
        if tb - ta >= still:
            words = [w["word"] for w in C.WORDS if ta <= w["start"] < tb - .15]
            if words:
                dead.append({"shot": shot_of(ta), "from": round(ta, 2), "to": round(tb, 2), "seconds": round(tb - ta, 2), "spoken": " ".join(words)})
        i = j
    pops = []
    area = changed / (a.shape[1] * a.shape[2])
    for k in range(1, n - 1):
        t = t_of(k)
        if min(abs(t - c) for c in cuts) < .1:
            continue
        if area[k] > .0015 and not moving[k - 1] and not moving[k + 1]:
            pops.append({"shot": shot_of(t), "t": round(t, 2), "area_pct": round(area[k] * 100, 2)})
    return {"frames": int(a.shape[0]), "dead_time": dead, "pop_ins": pops}


def strips(mp4: str, t0: float, shots, out: Path, step: float = .5):
    out.mkdir(parents=True, exist_ok=True)
    for sid, _fn, a, b in shots:
        ts = list(np.arange(a + .1, b, step))
        tiles = []
        for k, t in enumerate(ts):
            f = out / f"{sid}_{k:02d}.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t - t0:.3f}", "-i", mp4, "-frames:v", "1", "-vf",
                            "scale=480:270,drawtext=text='%s':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6" % f"{t:.1f}",
                            str(f)], check=True)
            tiles.append(f)
        cols = 6
        rows = (len(tiles) + cols - 1) // cols
        args = []
        for f in tiles:
            args += ["-i", str(f)]
        lay = "|".join(f"{(k % cols) * 480}_{(k // cols) * 270}" for k in range(len(tiles)))
        if len(tiles) == 1:
            Path(tiles[0]).rename(out / f"strip_{sid}.jpg")
            continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex",
                        "".join(f"[{k}:v]" for k in range(len(tiles))) + f"xstack=inputs={len(tiles)}:layout={lay}:fill=black",
                        str(out / f"strip_{sid}.jpg")], check=True)
        for f in tiles:
            f.unlink(missing_ok=True)
        _ = rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("mp4")
    ap.add_argument("--t0", type=float, required=True)
    ap.add_argument("--module", required=True)
    ap.add_argument("--still", type=float, default=1.0)
    ap.add_argument("--strips", type=Path)
    ap.add_argument("--step", type=float, default=.5)
    ap.add_argument("--only", help="comma-separated shot ids")
    a = ap.parse_args()
    shots = importlib.import_module(a.module).SHOTS
    if a.only:
        keep = set(a.only.split(","))
        shots_sel = [s for s in shots if s[0] in keep]
    else:
        shots_sel = shots
    rep = audit(a.mp4, a.t0, shots, a.still)
    if a.only:
        rep["dead_time"] = [d for d in rep["dead_time"] if d["shot"] in keep]
        rep["pop_ins"] = [p for p in rep["pop_ins"] if p["shot"] in keep]
    for d in rep["dead_time"]:
        print(f"DEAD  {d['shot']} {d['from']:7.2f}–{d['to']:7.2f} ({d['seconds']:.1f}s) over: {d['spoken']}")
    for p in rep["pop_ins"]:
        print(f"POP   {p['shot']} {p['t']:7.2f} ({p['area_pct']}% of the frame in one frame)")
    print(json.dumps({"frames": rep["frames"], "dead_time": len(rep["dead_time"]), "pop_ins": len(rep["pop_ins"])}))
    if a.strips:
        strips(a.mp4, a.t0, shots_sel, a.strips, a.step)
    return 0


if __name__ == "__main__":
    sys.exit(main())
