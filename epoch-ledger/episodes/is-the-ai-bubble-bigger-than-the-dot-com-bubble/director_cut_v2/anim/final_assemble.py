"""Final V2 Director's Cut assembly (smart cut, no creative change).

V1 master is the timeline. The seven approved V2 spans replace V1 frames at their
absolute positions (frame f = narration time f/30 s). Audio is V1's AAC track,
stream-copied unchanged (the narration is identical in V1 and V2).

Video pieces, in order:
  v1_copy     V1 packets stream-copied between V1 keyframes (bit-exact).
  v1_junction V1 frames from a V1 keyframe to a cut (or from a cut to the next
              V1 keyframe) where a GOP is split; only these frames are re-encoded
              (libx264 preset medium crf 14, the same x264 settings as V1 otherwise).
  v2_chunk    The approved V2 render chunks, stream-copied (bit-exact).

Every piece goes through h264_redundant_pps (lossless: one PPS for all pieces,
slice_qp_delta adjusted) and h264_metadata (VUI = V1's BT.709 tv-range tags), so
the joined stream has a single SPS/PPS. Pieces are joined by the concat demuxer
with stream copy. Nothing in V1 or the renders repo is modified.

Usage: python3 final_assemble.py WORKDIR
"""
import hashlib, json, re, subprocess, sys
from pathlib import Path

ROOT = Path("/home/user/OpenMontage")
SLUG = "is-the-ai-bubble-bigger-than-the-dot-com-bubble"
V1 = ROOT / f"projects/{SLUG}/renders/epoch_ledger_ai_bubble_full_v1_1440p.mp4"
OUT = ROOT / f"projects/{SLUG}/renders/epoch_ledger_ai_bubble_full_v2_directors_cut_1440p.mp4"
RENDERS = Path("/home/user/openmontage-renders/ep1/v2")
N = 41842
SPANS = [("E", 12838, 12957), ("A-S1", 13441, 17345), ("A-S2", 18823, 19172), ("A-S3", 20223, 20843),
         ("C", 23010, 24414), ("B", 31386, 32975), ("D", 41235, 41842)]
BSF = ("h264_redundant_pps,h264_metadata=sample_aspect_ratio=1/1:video_format=5:video_full_range_flag=0:"
       "colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:chroma_sample_loc_type=1")
X264 = ["-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]


def run(*a):
    subprocess.run([str(x) for x in a], check=True)


def out(*a):
    return subprocess.run([str(x) for x in a], check=True, capture_output=True, text=True).stdout


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def keyframes():
    s = out("ffprobe", "-v", "error", "-select_streams", "v", "-skip_frame", "nokey", "-show_entries",
            "frame=pts", "-of", "csv=p=0", V1)
    return sorted(int(x.strip().rstrip(",")) // 512 for x in s.split() if x.strip().rstrip(","))


def chunks():
    c = []
    for p in RENDERS.glob("seq*/chunks/*.mp4"):
        m = re.search(r"_(\d+)_(\d+)\.mp4$", p.name)
        c.append((int(m[1]), int(m[2]), p))
    return sorted(c)


def plan():
    K = keyframes()
    C = chunks()
    pieces, cur = [], 0
    for name, a, b in SPANS + [("END", N, N)]:
        s, e = cur, a  # V1 segment [s, e)
        if e > s:
            kn = next(k for k in K if k >= s) if s not in K else s
            kn = min(kn, e)
            kp = max(k for k in K if k <= e)
            if kn > s:
                pieces.append(dict(kind="v1_junction", a=s, b=kn))
            if kp > kn:
                pieces.append(dict(kind="v1_copy", a=kn, b=kp))
            if e > max(kp, kn):
                pieces.append(dict(kind="v1_junction", a=max(kp, kn), b=e))
        sel = [x for x in C if x[0] >= a and x[1] <= b]
        if name != "END":
            assert sel[0][0] == a and sel[-1][1] == b and all(sel[i][1] == sel[i + 1][0] for i in range(len(sel) - 1)), name
            for f0, f1, p in sel:
                pieces.append(dict(kind="v2_chunk", seq=name, a=f0, b=f1, src=str(p), src_sha256=sha(p)))
        cur = b
    # contiguity
    assert pieces[0]["a"] == 0 and pieces[-1]["b"] == N
    assert all(pieces[i]["b"] == pieces[i + 1]["a"] for i in range(len(pieces) - 1))
    return pieces


def build(work):
    work.mkdir(parents=True, exist_ok=True)
    P = plan()
    for i, p in enumerate(P):
        f = work / f"p{i:03d}_{p['kind']}_{p['a']}_{p['b']}.mp4"
        n = p["b"] - p["a"]
        if p["kind"] == "v1_copy":
            run("ffmpeg", "-v", "error", "-y", "-ss", f"{p['a'] / 30:.6f}", "-i", V1, "-map", "0:v", "-c", "copy",
                "-frames:v", n, "-bsf:v", BSF, "-video_track_timescale", 15360, f)
        elif p["kind"] == "v1_junction":
            pre = min(2.0, p["a"] / 30)
            tmp = work / "tmp_junction.mp4"
            run("ffmpeg", "-v", "error", "-y", "-ss", f"{p['a'] / 30 - pre:.6f}", "-i", V1, "-ss", f"{pre:.6f}",
                "-map", "0:v", "-frames:v", n, *X264, "-video_track_timescale", 15360, tmp)
            run("ffmpeg", "-v", "error", "-y", "-i", tmp, "-c", "copy", "-bsf:v", BSF, "-video_track_timescale", 15360, f)
            tmp.unlink()
        else:
            run("ffmpeg", "-v", "error", "-y", "-i", p["src"], "-map", "0:v", "-c", "copy", "-bsf:v", BSF,
                "-video_track_timescale", 15360, f)
        got = int(out("ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=nb_read_packets",
                      "-of", "csv=p=0", f).strip().rstrip(","))
        assert got == n, (f, got, n)
        p["piece"] = f.name
        print(f"{i:3d} {p['kind']:12s} {p['a']:6d}-{p['b']:6d} ({n})", flush=True)
    # one SPS/PPS for the whole stream
    xs = {out("ffprobe", "-v", "error", "-show_entries", "stream=extradata", "-show_data", "-of", "json",
              work / p["piece"]) for p in P}
    lst = work / "concat.txt"
    lst.write_text("".join(f"file '{work / p['piece']}'\n" for p in P))
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", 0, "-i", lst, "-i", V1, "-map", "0:v", "-map", "1:a",
        "-c", "copy", "-video_track_timescale", 15360, "-movflags", "+faststart", OUT)
    (work / "pieces.json").write_text(json.dumps(dict(pieces=P, distinct_extradata=len(xs)), indent=1))
    print("distinct extradata across pieces:", len(xs))
    print("wrote", OUT)


if __name__ == "__main__":
    build(Path(sys.argv[1]))
