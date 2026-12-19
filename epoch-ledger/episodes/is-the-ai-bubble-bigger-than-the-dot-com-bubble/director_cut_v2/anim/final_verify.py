"""Technical QC of the assembled V2 master against its sources.

Usage: python3 final_verify.py WORKDIR   (WORKDIR as given to final_assemble.py; needs WORKDIR/../v1.framemd5)
Writes WORKDIR/qc.json.
"""
import json, re, subprocess, sys
from pathlib import Path
import final_assemble as fa


def sh(*a):
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True)
    return r.stdout, r.stderr


def md5s(path, extra=()):
    o, e = sh("ffmpeg", "-v", "error", *extra, "-i", path, "-map", "0:v", "-f", "framemd5", "-")
    return [l.split(",")[-1].strip() for l in o.splitlines() if l and not l.startswith("#")], e


def main(work):
    work = Path(work)
    P = json.loads((work / "pieces.json").read_text())
    M, V1 = fa.OUT, fa.V1
    qc = dict(file=str(M), size_bytes=M.stat().st_size, distinct_extradata=P["distinct_extradata"])
    o, _ = sh("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", M)
    j = json.loads(o)
    qc["streams"] = [{k: s.get(k) for k in ("codec_name", "profile", "level", "width", "height", "pix_fmt", "r_frame_rate",
                      "avg_frame_rate", "time_base", "duration", "nb_frames", "bit_rate", "sample_rate", "channels",
                      "color_range", "color_space", "color_primaries", "color_transfer")} for s in j["streams"]]
    qc["format_duration"] = j["format"]["duration"]
    # timestamps: exactly one frame every 512 ticks (1/15360), 0..N-1
    o, _ = sh("ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "packet=pts,flags", "-of", "csv=p=0", M)
    rows = [l.split(",") for l in o.split()]
    pts = sorted(int(r[0]) for r in rows)
    qc["video_packets"] = len(pts)
    qc["pts_exact_grid"] = pts == [i * 512 for i in range(fa.N)]
    qc["keyframes"] = sum(1 for r in rows if "K" in r[1])
    # decoded-frame identity
    v1 = [l.split(",")[-1].strip() for l in (work.parent / "v1.framemd5").read_text().splitlines() if l and not l.startswith("#")]
    cache = work / "master.framemd5"
    if cache.exists():
        m, err = json.loads(cache.read_text())
    else:
        m, err = md5s(M, ("-xerror",))
        cache.write_text(json.dumps([m, err]))
    qc["decode_errors"] = err.strip()[:2000]
    qc["decoded_frames"] = len(m)
    assert len(v1) == fa.N, len(v1)
    res = []
    for p in P["pieces"]:
        a, b = p["a"], p["b"]
        r = dict(kind=p["kind"], a=a, b=b)
        if p["kind"] == "v1_copy":
            r["identical_to_v1"] = m[a:b] == v1[a:b]
        elif p["kind"] == "v2_chunk":
            c, _ = md5s(p["src"])
            r["identical_to_approved_chunk"] = m[a:b] == c
        else:
            # re-encoded junction: PSNR vs V1, and check alignment (offset 0 must be best)
            ps = {}
            for off in (-1, 0, 1):
                _, e = sh("ffmpeg", "-v", "info", "-ss", f"{a / 30:.6f}", "-t", f"{(b - a + 2) / 30:.6f}", "-i", M,
                          "-ss", f"{(a + off) / 30:.6f}", "-t", f"{(b - a + 2) / 30:.6f}", "-i", V1,
                          "-filter_complex", f"[0:v]trim=end_frame={b - a},setpts=N/30/TB[x];"
                          f"[1:v]trim=end_frame={b - a},setpts=N/30/TB[y];[x][y]psnr", "-f", "null", "-")
                g = re.findall(r"PSNR .*average:([\d.inf]+) min:([\d.inf]+)", e)
                ps[off] = g[-1] if g else None
            r["psnr_vs_v1_avg_min"] = ps[0]
            r["psnr_offsets"] = ps
            assert all(ps.values()), ps
            r["aligned"] = float(ps[0][0]) > max(float(ps[-1][0]), float(ps[1][0]))
        res.append(r)
        print(r, flush=True)
    qc["pieces"] = res
    # duplicate frames across each cut (identical consecutive decoded frames at a piece boundary)
    cuts = sorted({p["a"] for p in P["pieces"]} - {0})
    qc["identical_frames_across_cuts"] = [c for c in cuts if m[c] == m[c - 1]]
    qc["identical_consecutive_frames_total"] = sum(1 for i in range(1, len(m)) if m[i] == m[i - 1])
    qc["identical_consecutive_frames_total_v1"] = sum(1 for i in range(1, len(v1)) if v1[i] == v1[i - 1])
    # audio: bit-identical to V1's packets
    am = sh("ffmpeg", "-v", "error", "-i", M, "-map", "0:a", "-c", "copy", "-f", "md5", "-")[0].strip()
    av = sh("ffmpeg", "-v", "error", "-i", V1, "-map", "0:a", "-c", "copy", "-f", "md5", "-")[0].strip()
    qc["audio_identical_to_v1"] = am == av
    _, e = sh("ffmpeg", "-v", "info", "-i", M, "-map", "0:a", "-af", "astats=measure_perchannel=none,ebur128=peak=true",
              "-f", "null", "-")
    qc["audio_stats"] = {k: re.findall(rf"{k}:\s*(-?[\d.inf]+)", e)[-1] for k in
                         ("Peak level dB", "RMS level dB", "Number of samples")} if "Peak level dB" in e else e[-500:]
    qc["audio_clipped_samples"] = re.findall(r"Peak count:\s*(\d+)", e)[-1:] if e else None
    lu = re.findall(r"I:\s*(-?[\d.]+) LUFS", e)
    tp = re.findall(r"Peak:\s*(-?[\d.]+) dBFS", e)
    qc["integrated_lufs"], qc["true_peak_dbfs"] = (lu[-1] if lu else None), (tp[-1] if tp else None)
    # long silences (> 2.5 s) vs V1
    def sil(path):
        _, e = sh("ffmpeg", "-v", "info", "-i", path, "-map", "0:a", "-af", "silencedetect=n=-50dB:d=2.5", "-f", "null", "-")
        return re.findall(r"silence_start: ([\d.]+)", e)
    qc["silences_over_2_5s"], qc["silences_over_2_5s_v1"] = sil(M), sil(V1)
    # black frames vs V1
    def black(path):
        _, e = sh("ffmpeg", "-v", "info", "-i", path, "-map", "0:v", "-vf", "blackdetect=d=0.1:pix_th=0.06", "-f", "null", "-")
        return re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)
    qc["black_segments"], qc["black_segments_v1"] = black(M), black(V1)
    (work / "qc.json").write_text(json.dumps(qc, indent=1))
    print(json.dumps({k: v for k, v in qc.items() if k != "pieces"}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
