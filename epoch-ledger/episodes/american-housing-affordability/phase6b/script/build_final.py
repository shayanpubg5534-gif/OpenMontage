#!/usr/bin/env python3
"""Build the Revision 5.1 script outputs from script_source.py: clean narration, annotated script, runtime estimate.
Runtime is calibrated on Episode 005's measured Kokoro bm_george narration at speed 0.95
(artifacts/narration_timing.json: 2,713 words, 186 lines, 1,394.75 s total; 125.9 wpm of speech, 0.55 s mean gap).
    python3 build_final.py"""
import re, json
from pathlib import Path
from script_source import CHAPTERS, TITLE
HERE = Path(__file__).resolve().parent
WPM_SPEECH, GAP, CHAPTER_BREATH, WPM_OVERALL = 125.9, 0.55, 2.5, 116.7

def words(t): return len(re.findall(r"[A-Za-z0-9'’-]+", t))
def sentences(t): return max(1, len(re.findall(r"[.?!](\s|$)", t)))

rows, clean, ann, t = [], [f"# {TITLE}: narration (clean)\n", "*Narration, Revision 5.1: Revision 5 plus the authorized c5_07 accuracy correction (CORRECTION_C5_07.md). Narration only; numbers are written as spoken.*\n"], [], 0.0
ann += [f"# {TITLE}: annotated script\n",
        "Claim references point to `research/04_CLAIMS_REGISTER.md`, or to `phase4b/EVIDENCE_ADDENDUM_4B.md` (IDs 4B-) and `phase4_final/EVIDENCE_ADDENDUM_FINAL.md` (IDs F-); 'R:' marks an editorial rule from that register's final closeout; 'C' marks a calculation from register inputs.\n",
        "Timecodes are estimates (see runtime method), not measured audio.\n"]
total_words = total_sent = 0
for cid, name, segs in CHAPTERS:
    cw = sum(words(s[1]) for s in segs); cs = sum(sentences(s[1]) for s in segs)
    dur = cw / WPM_SPEECH * 60 + cs * GAP + (CHAPTER_BREATH if cid != "c0" else 0)
    rows.append((cid, name, cw, cs, t, dur)); 
    clean.append(f"\n## {name}\n")
    ann.append(f"\n## {name} (est. {int(t//60)}:{int(t%60):02d}–{int((t+dur)//60)}:{int((t+dur)%60):02d})\n")
    tt = t + (CHAPTER_BREATH if cid != "c0" else 0)
    for sid, text, refs, note in segs:
        clean.append(text + "\n")
        ann.append(f"**{sid}** `[{int(tt//60)}:{int(tt%60):02d}]` {text}\n")
        ann.append(f"- *Claims:* {refs or 'none (connective)'}" + (f"\n- *Note:* {note}" if note else "") + "\n")
        tt += words(text) / WPM_SPEECH * 60 + sentences(text) * GAP
    t += dur; total_words += cw; total_sent += cs

est = ["# Runtime estimate (Kokoro bm_george, speed 0.95)\n",
       "Method: Episode 005's measured narration (same voice and speed): 125.9 spoken words per minute, a 0.55 s mean pause between lines (one line per sentence), plus 2.5 s of breathing room at each chapter change.",
       "A cross-check uses Episode 005's overall rate including all pauses (116.7 wpm).\n",
       "| Chapter | Words | Lines | Starts | Est. length |", "|---|---|---|---|---|"]
for cid, name, cw, cs, st, d in rows:
    est.append(f"| {name} | {cw} | {cs} | {int(st//60)}:{int(st%60):02d} | {int(d//60)}:{int(d%60):02d} |")
est.append(f"| **Total** | **{total_words}** | **{total_sent}** | | **{int(t//60)}:{int(t%60):02d}** |\n")
alt = total_words / WPM_OVERALL * 60
est.append(f"- Cross-check at 116.7 wpm overall: **{int(alt//60)}:{int(alt%60):02d}**.")
est.append(f"- Expected narration runtime: **{int(min(t,alt)//60)}:{int(min(t,alt)%60):02d}–{int(max(t,alt)//60)}:{int(max(t,alt)%60):02d}**, before visual holds the edit may add (typically 30–60 s across a film this length).")
(HERE / "NARRATION_CLEAN.md").write_text("\n".join(clean))
(HERE / "SCRIPT_ANNOTATED.md").write_text("\n".join(ann))
(HERE / "RUNTIME_ESTIMATE.md").write_text("\n".join(est) + "\n")
json.dump({"title": TITLE, "words": total_words, "lines": total_sent, "estimate_s": round(t, 1), "estimate_overall_s": round(alt, 1),
           "chapters": [{"id": c, "name": n, "words": w, "lines": s, "start_s": round(st, 1), "dur_s": round(d, 1)} for c, n, w, s, st, d in rows]},
          open(HERE / "runtime_estimate.json", "w"), indent=1)
print("\n".join(est))
