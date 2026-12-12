"""Motion and visual audit of the rendered trailer MP4 (QUALITY_CHECKLIST B3–B5, adapted to the vertical Short).

  python3 audit_v.py trailer.mp4 OUTDIR [step]

- motion: per-frame mean absolute difference (luma, 270×480). DEAD = ≥ 1 s with no visible change; JUMP = a frame whose
  change is far above its neighbours (cuts are expected only at the segment boundaries listed in trailer.SEGMENTS).
- strips: a frame every `step` s (default 0.5) under the simulated Shorts interface (phone_check.overlay), at phone
  size, with the keep-clear zones outlined, as sheets of 12 for review by eye.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import phone_check, trailer  # noqa: E402

mp4, out = Path(sys.argv[1]), Path(sys.argv[2]); step = float(sys.argv[3]) if len(sys.argv) > 3 else .5
out.mkdir(parents=True, exist_ok=True)
w, h = 270, 480
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-vf", f"scale={w}:{h},format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.int16); n = len(F)
d = np.abs(np.diff(F, axis=0)).mean(axis=(1, 2))           # d[i]: change from frame i to i+1
cuts = sorted({s[2] for s in trailer.SEGMENTS[1:]} - {trailer.SEGMENTS[[x[0] for x in trailer.SEGMENTS].index(trailer.XFADE[1])][2]})
rep = {"frames": n, "cuts_expected": cuts, "dead": [], "jumps": []}
run = 0
for i, v in enumerate(d):
    run = run + 1 if v < .08 else 0
    if run == 30: rep["dead"].append(round((i - 29) / 30, 2))
med = np.array([np.median(d[max(0, i - 6):i + 7]) for i in range(len(d))])
for i, v in enumerate(d):
    if v > 6 and v > 5 * (med[i] + .3): rep["jumps"].append({"t": round((i + 1) / 30, 3), "f": i + 1, "diff": round(float(v), 2), "cut": (i + 1) in cuts})
(out / "motion.json").write_text(json.dumps(rep, indent=1))
print("frames", n, "dead", rep["dead"], "jumps", [(j["f"], j["diff"], j["cut"]) for j in rep["jumps"]])
# strips with the Shorts overlay
ts = np.arange(0, n / 30, step); tiles = []
for t in ts:
    p = out / "f.png"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(mp4), "-frames:v", "1", str(p)], check=True)
    tiles.append((t, phone_check.overlay(Image.open(p), zones=True).resize((300, 533), Image.LANCZOS)))
for k in range(0, len(tiles), 12):
    S = Image.new("RGB", (6 * 306, 2 * 560), (24, 24, 28)); dr = ImageDraw.Draw(S)
    for j, (t, im) in enumerate(tiles[k:k + 12]):
        x, y = (j % 6) * 306, (j // 6) * 560; S.paste(im, (x, y + 24)); dr.text((x + 4, y + 4), f"{t:.1f} s · f{int(round(t * 30))}", fill=(235, 235, 235))
    S.save(out / f"strip_{k // 12:02d}.jpg", quality=82)
print("strips", out, (len(tiles) + 11) // 12)
