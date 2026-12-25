#!/usr/bin/env python3
"""Attach the Phase 6B hero key frames to ../treatment.json (STANDARD §3A storyboard gate).
phase5/build_treatment.py writes every sequence with an empty storyboard list; run this right after it.
Each key frame keeps its Phase 6A shot and offset inside the shot; the timecode follows the shot's start in
phase5/scene_plan.json (Revision 5.1 timing). Approval stays False until the user approves the batch.
    python3 phase6b/attach_keyframes.py"""
import json
from pathlib import Path
EP = Path(__file__).resolve().parents[1]
# (sequence, frame, shot, offset into the shot in seconds, caption): shots, offsets and captions as in Phase 6A
KF = [
    ("q0", "k01", "s01a", 1.0, "Frame 1: the hourglass wears its full model tag"),
    ("q0", "k02", "s01a", 8.0, "Pull back: the down-payment jar"),
    ("q0", "k03", "s02a", 2.31, "Time-slip: the same counter in 1970"),
    ("q0", "k04", "s03c", 1.39, "1981 loan desk: the rate board"),
    ("q0", "k05", "s03e", 4.35, "1981 glass against the 2025 ghost"),
    ("q2c", "k09", "s10a", 5.38, "The two walls"),
    ("q2c", "k10", "s10b", 2.82, "1981: stopped at the payment wall"),
    ("q3b", "k11", "s12a", 1.7, "Dusk porch: the cheap loan stays"),
    ("q3b", "k12", "s12b", 3.38, "The street as a count: 19 of 30"),
    ("q5", "k13", "s15b", 4.58, "One lot, 2005: the framing crew"),
    ("q5", "k14", "s15b", 12.58, "Same lot, 2011: weeds"),
    ("q5", "k15", "s15b", 20.58, "Same lot, 2025: the carpenter returns"),
    ("q6", "k16", "s18a", 4.15, "Evening counter: three clocks"),
    ("q6", "k17", "s18i", 24.84, "The receding door"),
]
def main():
    plan = json.loads((EP / "phase5" / "scene_plan.json").read_text())
    start = {s["id"]: float(s["beat"]["t"].split("-")[0]) for s in plan["shots"]}
    T = json.loads((EP / "treatment.json").read_text())
    seqs = {s["id"]: s for s in T["sequences"]}
    for s in T["sequences"]: s["storyboard"] = []
    for q, k, shot, off, cap in KF:
        t = start[shot] + off
        seqs[q]["storyboard"].append({"frame": f"phase6b/frames/{k}.png", "shows": f"{shot} at {int(t//60)}:{int(t%60):02d}: {cap}"})
    (EP / "treatment.json").write_text(json.dumps(T, indent=1, ensure_ascii=False) + "\n")
    print({q: len(s["storyboard"]) for q, s in seqs.items() if s["storyboard"]})
if __name__ == "__main__": main()
