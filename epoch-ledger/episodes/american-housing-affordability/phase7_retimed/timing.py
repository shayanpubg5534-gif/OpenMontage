"""Sentence-level timing for the narration, Revision 5.1 (same calibration as phase4_final/build_final.py:
125.9 wpm of speech, 0.55 s after each sentence, 2.5 s breath at each chapter change). Estimates, not measured audio;
re-anchor every shot to words.json after Kokoro narration is generated."""
import re, importlib.util
from pathlib import Path
SRC = Path(__file__).resolve().parents[1] / "phase6b" / "script" / "script_source.py"  # Revision 5.1; Revision 5 is preserved in phase4_final/
spec = importlib.util.spec_from_file_location("final_script", SRC); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
WPM, GAP, BREATH = 125.9, 0.55, 2.5
def words(t): return len(re.findall(r"[A-Za-z0-9'’-]+", t))
def sentences():
    """[(key, chapter_id, text, t0, t1)] with key 'c0_01.1' (segment id . sentence number)."""
    out, t = [], 0.0
    for cid, name, segs in S.CHAPTERS:
        if cid != "c0": t += BREATH
        for sid, text, refs, note in segs:
            for i, sent in enumerate(re.split(r'(?<=[.?!])\s+', text.strip()), 1):
                d = words(sent) / WPM * 60
                out.append((f"{sid}.{i}", cid, sent, round(t, 2), round(t + d, 2)))
                t += d + GAP
    return out
CHAPTERS = [(c, n) for c, n, _ in S.CHAPTERS]
if __name__ == "__main__":
    for k, c, s, a, b in sentences(): print(f"{k:9} {a:7.1f} {b:7.1f}  {s[:95]}")

# ── Phase 7 re-time (this copy only; phase5/timing.py is unchanged): the same sentences, real start and end times
#    from the Revision 5.1 Kokoro narration (Whisper-aligned, phase7/anim/data/timing.json).
import json as _json
_REAL = _json.loads((Path(__file__).resolve().parents[1] / "phase7" / "anim" / "data" / "timing.json").read_text())
_est = sentences
def sentences():
    out = []
    for k, c, s, a, b in _est():
        r = _REAL[k]; out.append((k, c, s, round(r["s"], 2), round(r["e"], 2)))
    return out
