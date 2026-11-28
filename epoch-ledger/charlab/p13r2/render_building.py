"""P13R2: re-render ONLY the first building composition (B1), with the family's payment made visible: their gold drop
leaves their house in the foundation on "the families' payments", crosses to the servicer's pipe and climbs it; the
other payments follow it. Camera, timing and everything else as P13R (its plan is reused). B2 (the losses) is
unchanged and reused from P13R.

    python3 epoch-ledger/charlab/p13r2/render_building.py RESOLVED_MAP.json OUT_DIR [WORKERS]
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[2]
import importlib.util  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod
    spec.loader.exec_module(mod); return mod


_load("render_building", HERE.parent / "p13/render_building.py")         # P13's renderer (what P13R imports by that name)
plan = _load("p13r_render_building", HERE.parent / "p13r/render_building.py").plan   # P13R's plan, unchanged


def render(sid, D, keys, ev, out, workers, scene):
    N = round(D * 30); per = -(-N // workers); tmp = Path(tempfile.mkdtemp()); procs, parts = [], []
    for w in range(workers):
        a, b = w * per, min(N - 1, w * per + per - 1)
        if a >= N: break
        p = tmp / f"p{w}.mp4"; parts.append(p)
        procs.append(subprocess.Popen(["node", str(ROOT / "epoch-ledger/charlab/p12/three_shot.mjs"), str(scene), str(p), str(D),
                                       json.dumps(keys), json.dumps(ev), "--from", str(a), "--to", str(b)], cwd=ROOT, stdout=subprocess.PIPE, text=True))
    logs = [json.loads(p.communicate()[0].strip().splitlines()[-1]) for p in procs]
    if any(p.returncode for p in procs): raise SystemExit(f"{sid}: a worker failed")
    (tmp / "list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy", str(tmp / "raw.mp4")], check=True)
    paint = (ROOT / "epoch-ledger/charlab/p9/paint_filter.txt").read_text().strip()
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp / "raw.mp4"), "-filter_complex", f"{paint},vignette=angle=0.4,noise=alls=4:allf=t,format=yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-preset", "medium", "-crf", "16", str(out)], check=True)
    return {"shot": sid, "frames": N, "rendered": sum(l["rendered"] for l in logs)}


def b1(R):
    D, keys, ev = plan(R)["B1"]
    E = {e["id"]: e["t"] for e in R["events"]}; t0 = next(s for s in R["shots"] if s["id"] == "S5")["t0"]
    fd = round(E["e_flow"] - t0 - .55, 3)              # their payment sets off just before "payments" is said
    return D, keys, {**ev, "famdrop": fd, "flow": round(fd + 1.1, 3)}   # the others follow once theirs reaches the pipe


if __name__ == "__main__":
    resolved, out_dir = sys.argv[1], Path(sys.argv[2]); W = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    D, keys, ev = b1(json.load(open(resolved)))
    if "--frame" in sys.argv:                          # a one-frame preview at shot-local seconds
        f = float(sys.argv[sys.argv.index("--frame") + 1]); n = round(f * 30)
        subprocess.run(["node", str(ROOT / "epoch-ledger/charlab/p12/three_shot.mjs"), str(HERE / "scenes/building.js"), str(out_dir / "b1_preview.mp4"), str(D),
                        json.dumps(keys), json.dumps(ev), "--from", str(n), "--to", str(n)], cwd=ROOT, check=True)
    else:
        print(json.dumps(render("B1", D, keys, ev, out_dir / "shotB1.mp4", W, HERE / "scenes/building.js")))
