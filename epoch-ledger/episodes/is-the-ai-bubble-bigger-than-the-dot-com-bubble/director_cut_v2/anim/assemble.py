"""Join Sequence A chunks into the three replacement spans and a review reel (V1 between the spans).

  python3 assemble.py RUN_DIR

RUN_DIR/chunks/<shot>_<f0>_<f1>.mp4 (rec.mjs) → RUN_DIR/out/
  seqA_S1.mp4 / S2 / S3   video by stream copy of the chunks (no re-encode) + the narration of that span (AAC 48 kHz)
  seqA_review_1440p.mp4   448.033–694.767 s: S1, V1 578.17–627.43, S2, V1 639.07–674.10, S3; narration muxed once
V1 is only read. Frame counts are checked against the span boundaries.
"""
from __future__ import annotations
import json, subprocess, sys
from pathlib import Path
import anim

ROOT = anim.EP.parents[2] / "projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble"
V1 = ROOT / "renders/epoch_ledger_ai_bubble_full_v1_1440p.mp4"
NARR = ROOT / "hyperframes/narration.wav"
X264 = ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30"]


def run(*a): subprocess.run([str(x) for x in a], check=True)


def nframes(p: Path) -> int:
    o = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True).stdout
    return int(o.strip())


def main(run_dir: Path, seq: str = "A", pad: int = 0) -> None:
    """seq: key of anim.SEQ_SPANS; pad: frames of V1 shown before the first and after the last span in the review reel."""
    spans = anim.SEQ_SPANS[seq]
    ch, out = run_dir / "chunks", run_dir / "out"; out.mkdir(exist_ok=True)
    chunks = sorted((int(p.stem.split("_")[-2]), int(p.stem.split("_")[-1]), p) for p in ch.glob("*_*_*.mp4") if not p.name.startswith("tmp"))
    report = {}
    for span, (a, b) in spans.items():
        seq_c = [c for c in chunks if a <= c[0] < b]
        f = a
        for c0, c1, p in seq_c:
            assert c0 == f, f"{span}: gap at frame {f} (next chunk starts {c0})"
            n = nframes(p); assert n == c1 - c0, f"{p.name}: {n} frames, expected {c1 - c0}"
            f = c1
        assert f == b, f"{span}: ends at {f}, expected {b}"
        lst = out / f"{span}.txt"; lst.write_text("".join(f"file '{p}'\n" for _, _, p in seq_c))
        vid = out / f"{span}_video.mp4"
        run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid)
        run("ffmpeg", "-v", "error", "-y", "-i", vid, "-ss", f"{a / 30:.6f}", "-t", f"{(b - a) / 30:.6f}", "-i", NARR, "-map", "0:v", "-map", "1:a",
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", out / f"seq{seq}_{span}.mp4")
        report[span] = {"frames": [a, b], "count": nframes(vid), "t": [round(a / 30, 4), round(b / 30, 4)]}
    # review reel: [V1 pad] span, V1 gap, span, … [V1 pad]; V1 parts re-encoded for review only
    items = sorted(spans.items(), key=lambda kv: kv[1][0]); order = []
    first, last = items[0][1][0], items[-1][1][1]
    if pad: order.append(("V1", first - pad, first))
    for k, (name, (a, b)) in enumerate(items):
        order.append((name,))
        if k + 1 < len(items): order.append(("V1", b, items[k + 1][1][0]))
    v1n = nframes(Path(V1))   # the film ends with V1's last frame: no pad past it
    if pad and last < v1n: order.append(("V1", last, min(last + pad, v1n)))
    parts = []
    for o in order:
        if o[0] == "V1":
            p = out / f"v1_{o[1]}_{o[2]}.mp4"
            if not p.exists():
                run("ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, o[1] / 30 - 2):.6f}", "-i", V1, "-ss", f"{min(2, o[1] / 30):.6f}", "-frames:v", o[2] - o[1], "-an", *X264, p)
            assert nframes(p) == o[2] - o[1], p
            parts.append(p)
        else:
            parts.append(out / f"{o[0]}_video.mp4")
    lst = out / f"review_{seq}.txt"; lst.write_text("".join(f"file '{p}'\n" for p in parts))
    rv = out / f"review_{seq}_video.mp4"; run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", rv)
    a, b = first - pad, min(last + pad, v1n)
    run("ffmpeg", "-v", "error", "-y", "-i", rv, "-ss", f"{a / 30:.6f}", "-t", f"{(b - a) / 30:.6f}", "-i", NARR, "-map", "0:v", "-map", "1:a",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", out / f"seq{seq}_review_1440p.mp4")
    report["review"] = {"frames": nframes(rv), "expected": b - a, "t0": round(a / 30, 4)}
    assert report["review"]["frames"] == b - a
    (out / f"assemble_{seq}.json").write_text(json.dumps(report, indent=1)); print(json.dumps(report))


if __name__ == "__main__":
    main(Path(sys.argv[1]), *(sys.argv[2:3] or ["A"]), *([int(x) for x in sys.argv[3:4]]))
