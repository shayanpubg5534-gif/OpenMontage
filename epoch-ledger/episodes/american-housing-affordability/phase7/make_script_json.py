#!/usr/bin/env python3
"""Phase 7: write phase7/script.json from Revision 5.1 (phase6b/script/script_source.py), unchanged text, one line per
sentence so every shot can be keyed to its sentence's real audio (keys 'c0_01.1' as in phase5/timing.py).
Breaths follow the Phase 5 calibration: 0.55 s after each sentence, 2.5 s more at each chapter change."""
import json, re, importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "phase6b" / "script" / "script_source.py"
spec = importlib.util.spec_from_file_location("s51", SRC); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
GAP, BREATH = 0.55, 2.5
lines = []
for ci, (cid, name, segs) in enumerate(S.CHAPTERS):
    for sid, text, refs, note in segs:
        for i, sent in enumerate(re.split(r'(?<=[.?!])\s+', text.strip()), 1):
            lines.append({"id": f"{sid}.{i}", "chapter": cid, "text": sent, "pause_after": GAP})
    if ci < len(S.CHAPTERS) - 1: lines[-1]["pause_after"] = GAP + BREATH
(HERE / "script.json").write_text(json.dumps({"title": S.TITLE, "source": "phase6b/script/script_source.py (Revision 5.1)", "lines": lines}, indent=1))
print(len(lines), "lines", sum(len(l["text"].split()) for l in lines), "words")
