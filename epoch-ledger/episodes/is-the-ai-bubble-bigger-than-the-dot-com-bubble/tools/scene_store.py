#!/usr/bin/env python3
"""Scene-by-scene render persistence: validate rendered chunks, store them outside the session, recover them later.

render.py already caches each chunk under WS/.render-cache/<key>.mp4, where the key hashes everything that can change
the chunk's pixels (scene source, shared document, assets, time range, render settings). This tool makes that cache
outlive the container: after a scene renders, each of its chunks is validated, checksummed, uploaded to a store and
recorded in renders/manifest.json (committed). A fresh session runs `recover`: every chunk whose key still matches
the current build and whose checksum verifies is restored into the cache, so render.py treats it as rendered and
nothing valid is rendered twice. Narration audio (not in the public repo) is stored and recovered the same way.

  python3 scene_store.py status   WS
  python3 scene_store.py commit   WS SCENE --store STORE       # after `render.py scene WS SCENE --isolate`
  python3 scene_store.py inputs   WS --store STORE             # store the narration audio (FLAC)
  python3 scene_store.py recover  WS --store STORE [--scene S]

STORE: dir:/abs/path (a mounted or synced folder; used for the local test)
       release:OWNER/REPO@TAG (GitHub draft-release assets, via gh api; needs a session allowed to edit releases)
       git:DIR (a clone of a PRIVATE repository; each chunk is a normal file under 100 MB, committed and pushed)
Never point a store at a public location: the film is unpublished. Original implementation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
EL = EP.parents[1]
sys.path.insert(0, str(EL / "scripts"))
import render as R  # noqa: E402  (the production renderer's own planner, so keys are identical)

MANIFEST = EP / "renders" / "manifest.json"
ART = EP / "artifacts"


# ── hashing and validation ────────────────────────────────────────────────────────────────────────────────────
def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def scene_plan(ws: Path, sid: str) -> tuple[dict, list[dict], tuple[float, float]]:
    settings = dict(R.FINAL)
    p = R.plan(ws, settings, 2.0, True)
    comp = R.parse((ws / "index.html").read_text())
    clip = next((c for c in comp.clips if c.id == sid), None)
    if clip is None:
        sys.exit(f"no top-level clip {sid!r}")
    chunks = [c for c in p["chunks"] if c["start"] < clip.end and c["end"] > clip.start]
    return p, chunks, (clip.start, clip.end)


def timing_hash(a: float, b: float) -> str:
    """Hash of the narration timing that falls inside the scene (segments, Whisper words, caption pages)."""
    t = json.loads((ART / "narration_timing.json").read_text())
    w = json.loads((ART / "words.json").read_text())
    pg = json.loads((ART / "caption_phrases.json").read_text())
    inside = lambda s, e: s < b and e > a
    blob = {"total": t["total"], "seg": [s for s in t["segments"] if inside(s["start"], s["end"])],
            "words": [x for x in w if inside(x["start"], x["end"])], "pages": [x for x in pg if inside(x["start"], x["end"])]}
    return hashlib.sha256(json.dumps(blob, sort_keys=True).encode()).hexdigest()


def probe(p: Path) -> dict:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
                        "stream=width,height,r_frame_rate,nb_read_frames,codec_name,pix_fmt", "-of", "json", str(p)],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)["streams"][0]


def validate(p: Path, want_frames: int, w: int, h: int, fps: int) -> list[str]:
    """Problems with a rendered chunk (empty list = valid): size, rate, frame count, full decode, no black frames."""
    if not p.exists() or p.stat().st_size == 0:
        return ["missing or empty"]
    s, bad = probe(p), []
    if (s["width"], s["height"]) != (w, h):
        bad.append(f"size {s['width']}x{s['height']} != {w}x{h}")
    if s["r_frame_rate"] != f"{fps}/1":
        bad.append(f"rate {s['r_frame_rate']}")
    if int(s["nb_read_frames"]) != want_frames:
        bad.append(f"frames {s['nb_read_frames']} != {want_frames}")
    dec = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "null", "-"], capture_output=True, text=True)
    if dec.returncode or dec.stderr.strip():
        bad.append("decode errors: " + dec.stderr.strip()[:200])
    bl = subprocess.run(["ffmpeg", "-i", str(p), "-vf", "blackdetect=d=0.5:pix_th=0.04", "-an", "-f", "null", "-"],
                        capture_output=True, text=True)
    if "black_start" in bl.stderr:
        bad.append("black stretch ≥0.5 s")
    return bad


# ── stores ────────────────────────────────────────────────────────────────────────────────────────────────────
class DirStore:
    def __init__(self, root: str):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def ref(self, name: str) -> str:
        return f"dir:{name}"

    def put(self, src: Path, name: str) -> str:
        dst = self.root / name
        if not dst.exists() or sha256(dst) != sha256(src):
            tmp = dst.with_suffix(".part")
            tmp.write_bytes(src.read_bytes())
            tmp.rename(dst)
        return self.ref(name)

    def get(self, name: str, dst: Path) -> bool:
        s = self.root / name
        if not s.exists():
            return False
        dst.write_bytes(s.read_bytes())
        return True


class ReleaseStore:
    """GitHub release assets on a DRAFT release (drafts are visible only to people with push access)."""

    def __init__(self, spec: str):
        self.repo, self.tag = spec.split("@")

    def _release(self) -> dict:
        r = subprocess.run(["gh", "api", f"repos/{self.repo}/releases", "--paginate"], capture_output=True, text=True, check=True)
        rel = next((x for x in json.loads(r.stdout) if x["tag_name"] == self.tag), None)
        if rel is None:
            sys.exit(f"no release with tag {self.tag} on {self.repo} (create it as a draft first)")
        if not rel["draft"]:
            sys.exit(f"release {self.tag} is published, not a draft: refusing to upload unpublished footage to it")
        return rel

    def ref(self, name: str) -> str:
        return f"release:{self.repo}@{self.tag}/{name}"

    def put(self, src: Path, name: str) -> str:
        rel = self._release()
        if any(a["name"] == name for a in rel["assets"]):
            return self.ref(name)
        subprocess.run(["gh", "api", "-X", "POST", f"https://uploads.github.com/repos/{self.repo}/releases/{rel['id']}/assets?name={name}",
                        "-H", "Content-Type: application/octet-stream", "--input", str(src)], check=True, capture_output=True)
        return self.ref(name)

    def get(self, name: str, dst: Path) -> bool:
        a = next((x for x in self._release()["assets"] if x["name"] == name), None)
        if a is None:
            return False
        with dst.open("wb") as f:
            subprocess.run(["gh", "api", f"repos/{self.repo}/releases/assets/{a['id']}", "-H", "Accept: application/octet-stream"],
                           stdout=f, check=True)
        return True


TRAILER = ("Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
           "Claude-Session: https://claude.ai/code/session_01M6wjYrAn2gzx2o8v331nr1")


class GitStore(DirStore):
    """A clone of a private repository: files are committed and pushed after each put."""

    def put(self, src: Path, name: str) -> str:
        super().put(src, name)
        subprocess.run(["git", "-C", str(self.root), "add", name], check=True)
        subprocess.run(["git", "-C", str(self.root), "commit", "-q", "-m", f"render: {name}\n\n{TRAILER}"], check=False)
        subprocess.run(["git", "-C", str(self.root), "push", "-q"], check=True)
        return f"git:{name}"

    def get(self, name: str, dst: Path) -> bool:
        subprocess.run(["git", "-C", str(self.root), "pull", "-q"], check=False)
        return super().get(name, dst)


def store(spec: str):
    kind, _, rest = spec.partition(":")
    return {"dir": DirStore, "release": ReleaseStore, "git": GitStore}[kind](rest)


# ── manifest ──────────────────────────────────────────────────────────────────────────────────────────────────
def load() -> dict:
    if MANIFEST.exists():
        return json.loads(MANIFEST.read_text())
    return {"note": "Scene render manifest (committed). Clips and narration audio live in a private store, never in this public repo.",
            "scenes": {}, "inputs": {}}


def save(m: dict) -> None:
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(json.dumps(m, indent=1) + "\n")


def cmd_commit(ws: Path, sid: str, st) -> None:
    p, chunks, (a, b) = scene_plan(ws, sid)
    cache = R.cache_dir(ws)
    entry = {"scene": sid, "start": a, "end": b, "fps": p["fps"], "width": p["width"], "height": p["height"],
             "settings": p["settings"], "hyperframes": R.HF_VERSION,
             "source_hash": hashlib.sha256("|".join(c["key"] for c in chunks).encode()).hexdigest(),
             "timing_hash": timing_hash(a, b), "frames": sum(c["end_frame"] - c["start_frame"] for c in chunks),
             "chunks": [], "validated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    for c in chunks:
        f = cache / f"{c['key']}.mp4"
        n = c["end_frame"] - c["start_frame"]
        bad = validate(f, n, p["width"], p["height"], p["fps"])
        if bad:
            sys.exit(f"{sid}: chunk {c['key']} ({c['start']}–{c['end']} s) is not valid: {'; '.join(bad)} — not stored")
        name = f"chunk-{c['key']}.mp4"
        ref = st.put(f, name)
        entry["chunks"].append({"key": c["key"], "start": c["start"], "end": c["end"], "frames": n, "bytes": f.stat().st_size,
                                "sha256": sha256(f), "asset": ref})
    m = load()
    m["scenes"][sid] = entry
    save(m)
    print(f"{sid}: {len(chunks)} chunks validated and stored, {entry['frames']} frames, "
          f"{sum(c['bytes'] for c in entry['chunks']) / 1e6:.1f} MB → {MANIFEST.relative_to(EP.parents[2])}")


def cmd_inputs(ws: Path, st) -> None:
    wav = ws / "narration.wav"
    flac = ws / "narration.flac"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-c:a", "flac", str(flac)], check=True)
    m = load()
    m["inputs"]["narration"] = {"file": "narration.flac", "sha256": sha256(flac), "bytes": flac.stat().st_size,
                                "wav_sha256": sha256(wav), "duration": json.loads((ART / "narration_timing.json").read_text())["total"],
                                "asset": st.put(flac, f"narration-{sha256(wav)[:12]}.flac"),
                                "timing_files": {f: sha256(ART / f) for f in ("narration_timing.json", "words.json", "caption_phrases.json")}}
    save(m)
    print("narration stored:", m["inputs"]["narration"]["asset"], f"{flac.stat().st_size / 1e6:.1f} MB")


def cmd_recover(ws: Path, st, only: str | None) -> dict:
    m, cache, rep = load(), R.cache_dir(ws), {"restored": [], "present": [], "stale": [], "missing": [], "audio": None}
    cache.mkdir(parents=True, exist_ok=True)
    n = m["inputs"].get("narration")
    if n:
        wav = ws / "narration.wav"
        if wav.exists() and sha256(wav) == n["wav_sha256"]:
            rep["audio"] = "present"
        else:
            name = n["asset"].split("/")[-1].split(":")[-1]
            flac = ws / "narration.flac"
            if st.get(name, flac) and sha256(flac) == n["sha256"]:
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(flac), "-c:a", "pcm_s16le", str(wav)], check=True)
                rep["audio"] = "restored" + ("" if sha256(wav) == n["wav_sha256"] else " (WAV bytes differ; audio samples verified via FLAC)")
            else:
                rep["audio"] = "MISSING"
        for f, h in n["timing_files"].items():
            if sha256(ART / f) != h:
                rep.setdefault("timing_changed", []).append(f)
    for sid, e in m["scenes"].items():
        if only and sid != only:
            continue
        _, chunks, (a, b) = scene_plan(ws, sid)
        want = {c["key"] for c in chunks}
        if timing_hash(a, b) != e["timing_hash"]:
            rep["stale"].append(f"{sid}: narration timing changed")
        for c in e["chunks"]:
            f = cache / f"{c['key']}.mp4"
            if c["key"] not in want:
                rep["stale"].append(f"{sid}: chunk {c['key']} no longer matches the build (source changed) → re-render")
                continue
            if f.exists() and sha256(f) == c["sha256"]:
                rep["present"].append(c["key"])
                continue
            name = c["asset"].split("/")[-1].split(":")[-1]
            tmp = f.with_suffix(".dl")
            if st.get(name, tmp) and sha256(tmp) == c["sha256"] and not validate(tmp, c["frames"], e["width"], e["height"], e["fps"]):
                tmp.rename(f)
                rep["restored"].append(c["key"])
            else:
                tmp.unlink(missing_ok=True)
                rep["missing"].append(c["key"])
    print(json.dumps(rep, indent=1))
    return rep


def cmd_status(ws: Path) -> None:
    m, cache = load(), R.cache_dir(ws)
    for sid, e in m["scenes"].items():
        _, chunks, (a, b) = scene_plan(ws, sid)
        cur = hashlib.sha256("|".join(c["key"] for c in chunks).encode()).hexdigest()
        local = sum((cache / f"{c['key']}.mp4").exists() for c in e["chunks"])
        print(f"{sid}: {e['frames']} frames, {len(e['chunks'])} chunks, local {local}/{len(e['chunks'])}, "
              f"source {'OK' if cur == e['source_hash'] else 'CHANGED'}, timing {'OK' if timing_hash(a, b) == e['timing_hash'] else 'CHANGED'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["status", "commit", "inputs", "recover"])
    ap.add_argument("ws", type=Path)
    ap.add_argument("scene", nargs="?")
    ap.add_argument("--store")
    ap.add_argument("--scene", dest="only")
    a = ap.parse_args()
    ws = a.ws.resolve()
    if a.cmd == "status":
        return cmd_status(ws)
    st = store(a.store)
    if a.cmd == "commit":
        cmd_commit(ws, a.scene, st)
    elif a.cmd == "inputs":
        cmd_inputs(ws, st)
    else:
        cmd_recover(ws, st, a.only)


if __name__ == "__main__":
    main()
