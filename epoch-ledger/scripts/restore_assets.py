#!/usr/bin/env python3
"""Restore the third-party source assets the Epoch Ledger character pipeline needs, with checksum verification.

The public repository never contains third-party asset files (charlab/README.md, "Asset rules"). The originals are
kept in the PRIVATE repository shayanpubg5534-gif/openmontage-renders (folder sources/), from which a fresh session
restores them into the git-ignored .runtime/ tree:

    python3 epoch-ledger/scripts/restore_assets.py                 # clone/pull the private repo, verify, install
    python3 epoch-ledger/scripts/restore_assets.py --from DIR      # install from a local folder (e.g. a chat upload)
    python3 epoch-ledger/scripts/restore_assets.py --check         # report what is installed; exit 1 if anything is missing

    python3 epoch-ledger/scripts/restore_assets.py --ws WORKSPACE  # also install the workspace runtimes (three.min.js, gsap)

The register is assets_register.json beside this script: every file's size, SHA-256, place in the private repository,
install path and licence (Open Peeps sources, three.js r0.186.1 + its single-file bundle, the workspace three.js and
GSAP builds, the Poly Haven CC0 textures). A file is installed only if its size and SHA-256 match the register. The private
repository must be attached to the session first (Claude Code on the web: add_repo with push access, or select it when
starting the session). Original implementation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PRIVATE = "https://github.com/shayanpubg5534-gif/openmontage-renders"
PRIVATE_BRANCH = "claude/pensive-darwin-9kc9yq"
CLONE = REPO.parent / "openmontage-renders"

REGISTER = Path(__file__).with_name("assets_register.json")
ASSETS = json.loads(REGISTER.read_text())


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def ok(p: Path, size: int, digest: str) -> bool:
    return p.is_file() and p.stat().st_size == size and sha256(p) == digest


def private_root() -> Path:
    if (CLONE / ".git").exists():
        subprocess.run(["git", "-C", str(CLONE), "pull", "-q", "--ff-only"], check=False)
    else:
        subprocess.run(["git", "clone", "-q", "--depth", "1", "-b", PRIVATE_BRANCH, PRIVATE, str(CLONE)], check=True)
    return CLONE


def install_path(e: dict, ws: Path | None) -> Path | None:
    if e["install"].startswith("{WS}"):
        return (ws / e["install"][5:]) if ws else None
    return REPO / e["install"]


def find(e: dict, root: Path | None, src: Path | None) -> Path | None:
    if root and ok(root / e["private"], e["bytes"], e["sha256"]):
        return root / e["private"]
    if src:
        for p in src.rglob("*"):
            if p.is_file() and p.stat().st_size == e["bytes"] and sha256(p) == e["sha256"]:
                return p
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="src", type=Path, help="folder holding the original files")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--ws", type=Path, help="HyperFrames workspace to receive the workspace runtimes")
    a = ap.parse_args()
    missing, root = [], None
    for name, e in ASSETS.items():
        dst = install_path(e, a.ws)
        if dst is None:
            continue
        extracted = REPO / e["extract"] / "package" / "package.json" if e.get("extract") else None
        if ok(dst, e["bytes"], e["sha256"]) and (extracted is None or extracted.exists()):
            print(f"present   {name}  ({e['licence']})")
            continue
        if a.check:
            missing.append(name)
            print(f"MISSING   {name}")
            continue
        if root is None and not a.src:
            root = private_root()
        got = find(e, root, a.src)
        if not got:
            missing.append(name)
            print(f"MISSING   {name}: no file with the registered size and SHA-256")
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        if got.resolve() != dst.resolve():
            shutil.copyfile(got, dst)
        if e.get("extract"):
            with tarfile.open(dst) as t:
                t.extractall(REPO / e["extract"], filter="data")
        print(f"restored  {name}  ← {got}  (verified {e['sha256'][:16]}…)")
    tex = REPO / ".runtime/charlab/textures"
    if tex.exists() and not (tex / "manifest.json").exists():
        shutil.copyfile(REPO / "epoch-ledger/charlab/assets/textures_manifest.json", tex / "manifest.json")
    if missing:
        print("\nNot restored:", ", ".join(missing), "\nAttach the private repository to the session (or upload the files and"
              " use --from), then run this again. Never commit these files to the public repository.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
