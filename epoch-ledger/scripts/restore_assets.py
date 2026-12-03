#!/usr/bin/env python3
"""Restore the third-party source assets the Epoch Ledger character pipeline needs, with checksum verification.

The public repository never contains third-party asset files (charlab/README.md, "Asset rules"). The originals are
kept in the PRIVATE repository shayanpubg5534-gif/openmontage-renders (folder sources/), from which a fresh session
restores them into the git-ignored .runtime/ tree:

    python3 epoch-ledger/scripts/restore_assets.py                 # clone/pull the private repo, verify, install
    python3 epoch-ledger/scripts/restore_assets.py --from DIR      # install from a local folder (e.g. a chat upload)
    python3 epoch-ledger/scripts/restore_assets.py --check         # report what is installed; exit 1 if anything is missing

A file is installed only if its size and SHA-256 match the register below (the values recorded at P8). The private
repository must be attached to the session first (Claude Code on the web: add_repo with push access, or select it when
starting the session). Original implementation.
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PRIVATE = "https://github.com/shayanpubg5534-gif/openmontage-renders"
PRIVATE_BRANCH = "claude/pensive-darwin-9kc9yq"
CLONE = REPO.parent / "openmontage-renders"

# name → (bytes, sha256, install path relative to the repo, licence)
ASSETS = {
    "open-peeps.fig": (7057755, "d32f1937a6a8e7ab54c1acbb1fbedb008ff8a565d5461701c1f0362e6b437dd9",
                       ".runtime/charlab/p8/src/open-peeps.fig", "CC0 (Pablo Stanley, openpeeps.com)"),
    "Flat Assets.zip": (43935130, "2e0a4e79c868ae71f7d1b010ecd111c5015103e097d712955964636cad89ceb5",
                        ".runtime/charlab/p8/src/Flat Assets.zip", "CC0 (Pablo Stanley, openpeeps.com)"),
}


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def ok(p: Path, size: int, digest: str) -> bool:
    return p.is_file() and p.stat().st_size == size and sha256(p) == digest


def private_sources() -> Path:
    if (CLONE / ".git").exists():
        subprocess.run(["git", "-C", str(CLONE), "pull", "-q", "--ff-only"], check=False)
    else:
        subprocess.run(["git", "clone", "-q", "--depth", "1", "-b", PRIVATE_BRANCH, PRIVATE, str(CLONE)], check=True)
    return CLONE / "sources" / "open-peeps"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="src", type=Path, help="folder holding the original files")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    missing = []
    for name, (size, digest, rel, lic) in ASSETS.items():
        dst = REPO / rel
        if ok(dst, size, digest):
            print(f"present   {name}  ({lic})")
            continue
        if a.check:
            missing.append(name)
            print(f"MISSING   {name}")
            continue
        src_dir = a.src or private_sources()
        cand = [p for p in src_dir.rglob("*") if p.is_file() and p.stat().st_size == size and sha256(p) == digest]
        if not cand:
            missing.append(name)
            print(f"MISSING   {name}: no file in {src_dir} with the registered size and SHA-256")
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(cand[0], dst)
        print(f"restored  {name}  ← {cand[0]}  (verified {digest[:16]}…)")
    if missing:
        print("\nNot restored:", ", ".join(missing), "\nAttach the private repository to the session (or upload the files and"
              " use --from), then run this again. Never commit these files to the public repository.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
