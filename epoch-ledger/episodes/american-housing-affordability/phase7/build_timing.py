#!/usr/bin/env python3
"""Phase 7: real narration timing for the animated tests.

Reads the Kokoro/Whisper outputs written by epoch-ledger/scripts/narrate.py for Revision 5.1 (phase7/artifacts/) and
writes, for the animation pages (phase7/anim/data/):
  timing.json  {sentence key: {s, e, w: [[start, end, word], ...]}}  script words on Whisper times (narrate.reconcile)
  caps.json    caption pages in the runtime's format (the film's own pages, kit look and timing as Episode 005)
and phase7/TEST_SPANS.json: each test's frame range on the real timeline (frame f = narration f/30 s).
Also writes phase7/timing_vs_estimate.json: real sentence onsets against the Phase 5 estimates (phase5/timing.py)."""
import json, math, sys, importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO / "epoch-ledger" / "scripts"))
import narrate  # noqa: E402
FPS = 30
art = HERE / "artifacts"
segs = json.loads((art / "narration_timing.json").read_text())["segments"]
words = json.loads((art / "words.json").read_text())
lines = narrate.reconcile(words, segs)
T = {l["id"]: {"s": round(l["start"], 3), "e": round(l["end"], 3), "w": [[w["start"], w["end"], w["word"]] for w in l["words"]]} for l in lines}
(HERE / "anim" / "data").mkdir(parents=True, exist_ok=True)
(HERE / "anim" / "data" / "timing.json").write_text(json.dumps(T))

P = json.loads((art / "caption_phrases.json").read_text())
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
caps = []
for i, p in enumerate(P):
    s_ms = int(p["words"][0]["start"] * 1000); e_ms = int(p["words"][-1]["end"] * 1000)
    n_ms = int(P[i + 1]["words"][0]["start"] * 1000) if i + 1 < len(P) else math.inf
    fr = round(s_ms / 1000 * FPS); du = max(1, round((min(n_ms, e_ms + 700) - s_ms) / 1000 * FPS))
    caps.append({"i": i, "s": fr / FPS, "d": du / FPS, "w": [[int(w["start"] * 1000), int(w["end"] * 1000), esc(w["word"])] for w in p["words"]]})
(HERE / "anim" / "data" / "caps.json").write_text(json.dumps(caps))

def S(k): return T[k]["s"]
def E(k): return T[k]["e"]
# test spans: from the first sentence's onset (less a lead-in) to the last sentence's end (plus a hold)
SPANS = {
    "T1": (0.0, E("c0_05.1") + 0.8, "Cold open, c0_01.1 to c0_05.1 (s01a to s03e)"),
    "T7": (S("c1_08.1") - 0.6, E("c1_09.2") + 0.9, "One paycheck, then two, c1_08.1 to c1_09.2 (s07b to s07e)"),
    "T2": (S("c2_09.1") - 0.6, E("c2_09.3") + 0.8, "The two walls, c2_09.1 to c2_09.3 (s10a to s10b)"),
    "T3": (S("c3_06.1") - 0.6, E("c3_08.2") + 0.8, "Lock-in street, c3_06.1 to c3_08.2 (s12a to s12g)"),
    "T4": (S("c5_02.1") - 0.6, E("c5_02.4") + 0.9, "Construction time-lapse, c5_02.1 to c5_02.4 (s15b)"),
    "T5": (S("c6_05.1") - 0.6, E("c6_06.4") + 3.0, "Ending, c6_05.1 to c6_06.4 (s18i) and the final hold"),
}
keys = list(T)
def nxt(k): i = keys.index(k); return T[keys[i + 1]]["s"] if i + 1 < len(keys) else 1e9
def prv(k): i = keys.index(k); return T[keys[i - 1]]["e"] if i > 0 else 0.0
LAST = {"T1": "c0_05.1", "T7": "c1_09.2", "T2": "c2_09.3", "T3": "c3_08.2", "T4": "c5_02.4", "T5": "c6_06.4"}
FIRST = {"T1": "c0_01.1", "T7": "c1_08.1", "T2": "c2_09.1", "T3": "c3_06.1", "T4": "c5_02.1", "T5": "c6_05.1"}
out = {}
for k, (a, b, what) in SPANS.items():
    a = max(a, prv(FIRST[k]) + 0.12) if k != "T1" else a   # never include the previous sentence's last word
    b = min(b, nxt(LAST[k]) - 0.12)                          # nor the next sentence's first word
    f0, f1 = round(max(0, a) * FPS), round(b * FPS)
    out[k] = {"f0": f0, "f1": f1, "t0": round(f0 / FPS, 3), "t1": round(f1 / FPS, 3), "seconds": round((f1 - f0) / FPS, 2), "what": what}
(HERE / "TEST_SPANS.json").write_text(json.dumps(out, indent=1))

spec = importlib.util.spec_from_file_location("tm", HERE.parent / "phase5" / "timing.py"); tm = importlib.util.module_from_spec(spec); spec.loader.exec_module(tm)
est = {k: a for k, c, s, a, b in tm.sentences()}
cmp = {k: {"real": T[k]["s"], "estimate": est.get(k), "shift": round(T[k]["s"] - est[k], 2) if k in est else None} for k in T}
(HERE / "timing_vs_estimate.json").write_text(json.dumps(cmp, indent=1))
total = json.loads((art / "narration_timing.json").read_text())["total"]
print(f"{len(T)} sentences, {len(caps)} caption pages, narration {total:.2f} s ({int(total // 60)}:{total % 60:05.2f})")
for k, v in out.items(): print(k, v)
