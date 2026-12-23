#!/usr/bin/env python3
"""Mandatory Epoch Ledger production preflight (PRODUCTION_AUDIT.md action B). No silent substitution.

    python3 epoch-ledger/scripts/preflight.py EPISODE_DIR [--ws WORKSPACE ...] [--stage scenes|cast] [--tests]
    from preflight import require; require(EP_DIR, [WS], stage="scenes")     # episode build.py, beside the treatment gate

Four groups of checks; exit 1 (or SystemExit from require) naming every failure:
  runtime      HyperFrames (pinned version), Node, ffmpeg, Chromium via Playwright, the .venv with Kokoro and Whisper
  assets       every asset the needed capabilities list (scripts/assets_register.json, size + SHA-256) and every
               workspace's vendor files (config/capabilities.json "workspace_vendor")
  capabilities each needed capability has status "production", its implementation files exist, and its tests passed
               for the current code (pytest run once per change of implementation + test files; cached by hash)
  compliance   treatment checks (STANDARD §3A); scene_plan.json with "direction": 2 and no errors; the pacing plan has
               no "high" finding; visual_map.json checks; people come from the production character layer (no legacy rig
               unless an approved decision is cited); figures come from one kit.finstate.Ledger; the private store is
               reachable
Stage "cast" (character sheets) needs runtime, assets and the characters capability only. Stage "scenes" (any scene
build or render) needs everything. There is no bypass switch: fix what is named, or record an approved exception.
Original implementation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

EL = Path(__file__).resolve().parents[1]
REPO = EL.parent
sys.path.insert(0, str(EL))
sys.path.insert(0, str(EL / "scripts"))

REG = json.loads((EL / "config" / "capabilities.json").read_text())["capabilities"]
CACHE = REPO / ".runtime" / "preflight" / "tests.json"
VENV = REPO / ".venv" / "bin" / "python"
LEGACY_IMPORTS = re.compile(r"\b(rig3|rig4|characters|maya_svg)\b")
NEEDS = {"cast": ["characters", "assets"], "scenes": list(REG)}


def run(cmd, timeout=120, **kw):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, **kw)
    except (OSError, subprocess.TimeoutExpired) as e:
        return subprocess.CompletedProcess(cmd, 99, "", str(e))


# ── runtime ───────────────────────────────────────────────────────────────────────────────────────────────────────
def runtime(stage: str) -> list[str]:
    errs = []
    for tool in ("node", "ffmpeg", "npx"):
        if not shutil.which(tool):
            errs.append(f"runtime: {tool} not found")
    if run(["node", "-e", "require('playwright').chromium.executablePath()"]).returncode:
        errs.append("runtime: Playwright/Chromium not available to node")
    if stage == "scenes":
        from render import HF_VERSION  # noqa: E402  (scripts/render.py pins it)
        r = run(["npx", "--yes", f"hyperframes@{HF_VERSION}", "--version"], timeout=240)
        if r.returncode or HF_VERSION not in r.stdout + r.stderr:
            errs.append(f"runtime: hyperframes@{HF_VERSION} not runnable ({(r.stderr or r.stdout).strip()[-160:]})")
        if not VENV.exists() or run([str(VENV), "-c", "import kokoro_onnx, faster_whisper"]).returncode:
            errs.append("runtime: .venv with kokoro_onnx and faster_whisper missing (narration must use .venv/bin/python)")
    return errs


# ── assets ────────────────────────────────────────────────────────────────────────────────────────────────────────
def assets(caps: list[str], workspaces: list[Path]) -> list[str]:
    import restore_assets as RA  # noqa: E402
    errs = []
    for cap in caps:
        for name in REG[cap].get("assets", []):
            e = RA.ASSETS[name]
            if e["install"].startswith("{WS}"):
                continue                                         # checked per workspace below
            if not RA.ok(REPO / e["install"], e["bytes"], e["sha256"]):
                errs.append(f"assets: {name} ({cap}) missing or altered at {e['install']}; run scripts/restore_assets.py")
    for ws in workspaces:
        for cap in caps:
            for f in REG[cap].get("workspace_vendor", []):
                if not (ws / "vendor" / f).is_file():
                    errs.append(f"assets: {ws}/vendor/{f} missing ({cap})")
    return errs


# ── capabilities ──────────────────────────────────────────────────────────────────────────────────────────────────
def impl_paths(cap: str) -> list[Path]:
    out = []
    for item in REG[cap].get("implementation", []):
        p = item.split(" (")[0]
        out.append((EL / p).resolve())
    return out


def capabilities(caps: list[str], tests: bool) -> list[str]:
    errs, files, test_files = [], [], set()
    for cap in caps:
        c = REG[cap]
        if c["status"] != "production":
            errs.append(f"capabilities: {cap} is {c['status']}, not production")
        for p in impl_paths(cap):
            if not p.exists():
                errs.append(f"capabilities: {cap} implementation missing: {p.relative_to(REPO)}")
            else:
                files += sorted(p.rglob("*")) if p.is_dir() else [p]
        for t in c.get("tests", []):
            tp = REPO / t
            (test_files.add(tp) if tp.exists() else errs.append(f"capabilities: {cap} test missing: {t}"))
    if errs:
        return errs
    h = hashlib.sha256()
    for f in sorted(set(files) | test_files | {REPO / "tests" / "epoch_ledger" / "pilot.py"}):
        if f.is_file():
            h.update(str(f.relative_to(REPO)).encode()); h.update(f.read_bytes())
    key = h.hexdigest()
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    if cache.get("key") == key and cache.get("ok"):
        return []
    if not tests:
        return [f"capabilities: tests have not passed for the current code; run: python3 epoch-ledger/scripts/preflight.py EP --tests"]
    r = run([sys.executable, "-m", "pytest", "-q", *sorted(str(t) for t in test_files)], timeout=1800, cwd=REPO)
    tail = (r.stdout or r.stderr).strip().splitlines()[-1:] or [""]
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps({"key": key, "ok": r.returncode == 0, "summary": tail[0]}, indent=1))
    return [] if r.returncode == 0 else [f"capabilities: tests failed: {tail[0]}"]


# ── compliance ────────────────────────────────────────────────────────────────────────────────────────────────────
def decisions(ep: Path) -> dict:
    f = ep / "artifacts" / "decision_log.json"
    d = json.loads(f.read_text()) if f.exists() else {}
    return {x["decision_id"]: x for x in d.get("decisions", [])}


def compliance(ep: Path, exception: str | None = None) -> list[str]:
    from kit import treatment, scene_plan  # noqa: E402
    errs = []
    t = ep / "treatment.json"
    if not t.exists():
        errs.append("compliance: treatment.json missing (STANDARD §3A)")
    else:
        errs += [f"compliance: treatment: {e}" for e in treatment.review(json.loads(t.read_text()), ep, "motion")["errors"]]
    sp = ep / "scene_plan.json"
    if not sp.exists():
        errs.append("compliance: scene_plan.json missing (full-film plan, \"direction\": 2)")
    else:
        plan = json.loads(sp.read_text())
        if plan.get("direction") != 2:
            errs.append("compliance: scene_plan.json must declare \"direction\": 2")
        errs += [f"compliance: scene plan: {e}" for e in scene_plan.review(plan)["errors"]]
        dec = decisions(ep)
        for s in plan.get("shots", []):
            x = s.get("legacy_exception")
            if x and not (x in dec and dec[x].get("approved_by", "").startswith("user")):
                errs.append(f"compliance: {s.get('id')}: legacy_exception {x!r} is not an approved decision in the log")
    vm = ep / "visual_map.json"
    if not vm.exists():
        errs.append("compliance: visual_map.json missing (narration-to-visual map)")
    else:
        r = run([sys.executable, str(EL / "charlab" / "p11" / "visual_map.py"), "check", str(vm)], timeout=300, cwd=REPO)
        if r.returncode:
            errs.append("compliance: visual_map check failed: " + (r.stdout + r.stderr).strip()[-300:])
        r = run([sys.executable, "-m", "kit.pacing", "plan", str(vm), "--out", str(REPO / ".runtime" / "preflight" / "pacing")],
                timeout=300, cwd=EL)
        if r.returncode:
            # an approved, scoped decision may accept named findings (never a blanket pass: any other high still fails)
            dx = decisions(ep).get(exception or "", {})
            ok = dx.get("approved_by", "").startswith("user") and dx.get("category") == "preflight-exception"
            rep = json.loads((REPO / ".runtime" / "preflight" / "pacing" / "pacing.json").read_text())
            rep = rep.get("plan", rep)
            left = [f["where"] for f in rep["findings"] if f["severity"] == "high" and not (ok and f["where"] in dx.get("accepted_findings", []))]
            if left:
                errs.append("compliance: pacing plan has high findings: " + ", ".join(left[:12]))
    prod = ep / "production"
    exceptions = {s.get("legacy_exception") for s in (json.loads(sp.read_text()).get("shots", []) if sp.exists() else [])} - {None}
    for f in sorted(prod.glob("*.py")) if prod.exists() else []:
        src = f.read_text()
        for m in re.finditer(r"^\s*(?:from\s+(?:kit\.)?(\S+)\s+import|import\s+(?:kit\.)?(\S+))", src, re.M):
            mod = (m.group(1) or m.group(2)).split(".")[-1].split(",")[0]
            if LEGACY_IMPORTS.fullmatch(mod) and not exceptions:
                errs.append(f"compliance: {f.relative_to(REPO)} imports legacy {mod} (people are Open Peeps: kit/peeps.py)")
        if "rig4.js" in src or "R4." in src:
            if not exceptions:
                errs.append(f"compliance: {f.relative_to(REPO)} uses the legacy rig v4 runtime")
    figs = prod / "figures.py"
    if not figs.exists() or "Ledger" not in figs.read_text():
        errs.append("compliance: production/figures.py with one kit.finstate.Ledger missing (STANDARD §2)")
    import restore_assets as RA  # noqa: E402
    if run(["git", "ls-remote", "--heads", RA.PRIVATE, RA.PRIVATE_BRANCH], timeout=60).returncode:
        errs.append("compliance: private store openmontage-renders not reachable (attach it to the session)")
    return errs


def check(ep: Path, workspaces: list[Path] = (), stage: str = "scenes", tests: bool = False, exception: str | None = None) -> list[str]:
    caps = NEEDS[stage]
    errs = runtime(stage) + assets(caps, list(workspaces)) + capabilities(caps, tests)
    if stage == "scenes":
        errs += compliance(ep, exception)
    return errs


def require(ep, workspaces=(), stage: str = "scenes", exception: str | None = None) -> None:
    """exception: the id of a user-approved "preflight-exception" decision (decision_log.json) naming accepted findings"""
    errs = check(Path(ep), [Path(w) for w in workspaces], stage, tests=True, exception=exception)
    if exception:
        print(f"preflight: approved exception {exception} applied (named pacing findings only; all other checks ran)")
    if errs:
        raise SystemExit("production preflight failed (scripts/preflight.py; no fallback to older implementations):\n  " +
                         "\n  ".join(errs))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("episode", type=Path)
    ap.add_argument("--ws", type=Path, action="append", default=[])
    ap.add_argument("--stage", choices=list(NEEDS), default="scenes")
    ap.add_argument("--tests", action="store_true", help="run the needed capabilities' tests if not cached for this code")
    a = ap.parse_args()
    print("Read before planning: the production retrospective in the private repository (start with §0A; route: top of "
          "epoch-ledger/README.md), STANDARD.md §3I, presets/README.md. A foundation, not a ceiling.", file=sys.stderr)
    errs = check(a.episode.resolve(), a.ws, a.stage, a.tests)
    print(json.dumps({"stage": a.stage, "ok": not errs, "failures": errs}, indent=1))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
