#!/usr/bin/env python3
"""Revision 5.2 narration data for the animation pages and the plan.

Revision 5.2 is Revision 5.1 with one authorized correction (c5_03.2, see CHANGE.md). Run after
    .venv/bin/python epoch-ledger/scripts/narrate.py <this folder> --workspace projects/american-housing-affordability/phase7/hyperframes_r52
(which voices and transcribes only the changed line; every other line comes from the Revision 5.1 cache) and after the
splice that builds the 5.2 track from the 5.1 track (artifacts/splice.json). Writes, the same way as
phase7/build_timing.py does for 5.1:
  data/timing.json  {sentence key: {s, e, w: [[start, end, word], ...]}}
  data/caps.json    caption pages in the runtime's format
and checks that everything before the corrected line is identical to Revision 5.1 and everything after it is shifted
by the same amount."""
import json, math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO / "epoch-ledger" / "scripts"))
import narrate  # noqa: E402
FPS = 30
art = HERE / "artifacts"
segs = json.loads((art / "narration_timing.json").read_text())["segments"]
words = json.loads((art / "words.json").read_text())
lines = narrate.reconcile(words, segs)
T = {l["id"]: {"s": round(l["start"], 3), "e": round(l["end"], 3), "w": [[w["start"], w["end"], w["word"]] for w in l["words"]]} for l in lines}
(HERE / "data" / "timing.json").write_text(json.dumps(T))
P = json.loads((art / "caption_phrases.json").read_text())
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
caps = []
for i, p in enumerate(P):
    s_ms = int(p["words"][0]["start"] * 1000); e_ms = int(p["words"][-1]["end"] * 1000)
    n_ms = int(P[i + 1]["words"][0]["start"] * 1000) if i + 1 < len(P) else math.inf
    fr = round(s_ms / 1000 * FPS); du = max(1, round((min(n_ms, e_ms + 700) - s_ms) / 1000 * FPS))
    caps.append({"i": i, "s": fr / FPS, "d": du / FPS, "w": [[int(w["start"] * 1000), int(w["end"] * 1000), esc(w["word"])] for w in p["words"]]})
(HERE / "data" / "caps.json").write_text(json.dumps(caps))

# ── checks against Revision 5.1 ──
EP = HERE.parents[1]
T51 = json.loads((EP / "phase7" / "anim" / "data" / "timing.json").read_text())
C51 = json.loads((EP / "phase7" / "anim" / "data" / "caps.json").read_text())
keys = list(T51); k = keys.index("c5_03.2")
assert list(T) == keys
same = all(T[x] == T51[x] for x in keys[:k])
shifts = sorted({round(T[x]["s"] - T51[x]["s"], 3) for x in keys[k + 1:]} | {round(T[x]["e"] - T51[x]["e"], 3) for x in keys[k + 1:]})
cut = T51["c5_03.2"]["s"]
caps_same = [c for c in caps if c["s"] < cut] == [c for c in C51 if c["s"] < cut]
report = {"lines_before_identical": same, "caption_pages_before_identical": caps_same, "shift_after_s": shifts,
          "c5_03.2_rev51": [T51["c5_03.2"]["s"], T51["c5_03.2"]["e"]], "c5_03.2_rev52": [T["c5_03.2"]["s"], T["c5_03.2"]["e"]],
          "pages": [len(C51), len(caps)]}
(HERE / "data" / "check.json").write_text(json.dumps(report, indent=1))
print(json.dumps(report))
