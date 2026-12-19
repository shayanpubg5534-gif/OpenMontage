"""External asset sourcing for Epoch Ledger episodes (STANDARD §3D): search several legitimate sources, verify, register.

    python3 epoch-ledger/scripts/source_assets.py search "dot-com 2000 trading floor" [--kind image] [--sources a,b]
        fans out over every available free source (tools/video/stock_sources: Wikimedia Commons, Library of Congress,
        NARA, Openverse, Internet Archive, NASA ... and keyed ones such as Pexels only when their key is set). Each source
        is asked ONCE: a source that fails or times out is reported and skipped, never retried in a loop. Every result
        carries its licence class, so unusable results are visible as such.

    python3 epoch-ledger/scripts/source_assets.py verify EP/assets.json [--dest DIR]
        downloads every entry of an episode's asset register and refuses it unless ALL of these hold:
          - licence allows commercial use (public domain / CC0 / PDM / CC BY / CC BY-SA, or a named free licence);
            NC, ND, "all rights reserved", "verify per-file" or an unknown licence is refused;
          - attribution text is present when the licence requires it;
          - the historical record is filled in: what it depicts, its date, and the independent source that confirms both;
          - the download is real: HTTP success, non-empty, the expected media type, decodes (PIL / ffprobe), at least the
            minimum resolution, and its SHA-256 is recorded (and matches, when the register already holds one).
          - STANDARD §3G: the source is not a stock library (Pexels, Pixabay, Unsplash, Mixkit, Coverr, Videvo, Dareful,
            ...), and the entry carries item-level provenance (archive, item id, creator, date, place), the verbatim
            rights statement, the permissions checked (commercial use, modification, attribution, AI processing) and
            the narration line it serves. A file already downloaded can be checked in place with "local_file".
        An entry that fails is reported with its reason and the alternatives listed in the register (`alternatives`),
        so the producer switches source instead of retrying or inserting a placeholder. Writes <register>.verified.json.

Register entry (EP/assets.json, a list):
  {"id": "nyse-floor-2000", "use": "s01a backdrop", "url": "<direct file url>", "page": "<landing page>",
   "source": "wikimedia", "licence": "CC BY-SA 4.0", "attribution": "Photo: J. Doe / Wikimedia Commons, CC BY-SA 4.0",
   "historical": {"depicts": "...", "date": "2000-03", "verified_against": "<independent source>"},
   "provenance": {"archive": "Library of Congress", "item_id": "2017706125", "creator": "...", "date": "1982",
                  "place": "Winchester, Virginia"},
   "rights_statement": "<verbatim from the item record>",
   "permissions": {"commercial_use": "...", "modification": "...", "attribution": "...", "ai_processing": "..."},
   "connection": "<narration line and why this asset belongs there>",
   "min_width": 1920, "sha256": "", "local_file": "", "alternatives": [{"source": "loc", "page": "..."}]}

Only the private renders repository stores downloaded third-party files; the public repository keeps the register.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FutTimeout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

UA = "OpenMontage-asset-check/1.0"          # generic client name: no personal details in requests
TIMEOUT = 60

# licence classes: ok = commercial use allowed; attrib = also needs attribution; sa = share-alike (allowed, flagged)
_RULES = [
    (r"\b(nc|noncommercial|non-commercial)\b", "refused: non-commercial"),
    (r"\b(nd|noderiv|no-deriv|noderivatives)\b", "refused: no derivatives"),
    (r"all rights reserved|copyrighted", "refused: rights reserved"),
    (r"verify per|varies|unknown", "check item: rights are stated per item"),   # search hit only: record the item's own statement
    (r"public domain|\bpd\b|pdm|cc0|no known copyright|no known restrictions|us-gov|nasa|work of the (us|united states)", "ok"),
    (r"cc[ -]?by[ -]?sa|by-sa", "attrib+sa"),
    (r"cc[ -]?by\b|attribution", "attrib"),
    # STANDARD §3G: stock libraries are never eligible, whatever their licence says. Checked before anything else.
]
_STOCK = r"pexels|pixabay|unsplash|mixkit|coverr|videvo|dareful|storyblocks|shutterstock|istock|getty ?images|adobe ?stock|pond5|envato|artgrid|motion ?array"
PROVENANCE = ("archive", "item_id", "creator", "date", "place")
PERMISSIONS = ("commercial_use", "modification", "attribution", "ai_processing")


def licence_class(s: str) -> str:
    t = (s or "").lower().replace("_", " ")
    if not t.strip(): return "refused: no licence"
    if re.search(_STOCK, t): return "refused: stock library (STANDARD §3G)"
    for pat, cls in _RULES:
        if re.search(pat, t): return cls
    return "refused: unrecognised licence"


def search(query: str, kind: str, names: list[str] | None, per: int) -> list[dict]:
    from tools.video.stock_sources import all_sources, SearchFilters
    srcs = [s for s in all_sources() if (not names or s.name in names) and not re.search(_STOCK, s.name)]
    out, f = [], SearchFilters(kind=kind, per_page=per)
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {}
        for s in srcs:
            if not s.is_available():
                print(f"  - {s.name}: not configured (key missing), skipped"); continue
            futs[s.name] = ex.submit(s.search, query, f)
        for name, fu in futs.items():
            try:
                res = fu.result(timeout=TIMEOUT)
            except FutTimeout:
                print(f"  - {name}: timed out, skipped (switch source; not retried)"); continue
            except Exception as e:  # noqa: BLE001 — one failing source must not stop the search
                print(f"  - {name}: failed ({type(e).__name__}: {str(e)[:80]}), skipped"); continue
            print(f"  - {name}: {len(res)} result(s)")
            for c in res:
                out.append({"source": c.source, "page": c.source_url, "url": c.download_url, "kind": c.kind, "w": c.width,
                            "h": c.height, "creator": c.creator, "licence": c.license, "licence_class": licence_class(c.license),
                            "title": c.source_tags[:120]})
    return out


def _fetch(url: str, dest: Path) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT * 4) as r, open(dest, "wb") as fh:
        ctype = r.headers.get("Content-Type", "")
        while chunk := r.read(1 << 20): fh.write(chunk)
        return r.status, ctype


def _decode(p: Path) -> tuple[str, int, int]:
    if p.read_bytes()[:5] == b"%PDF-":                 # official documents
        r = subprocess.run(["pdfinfo", str(p)], capture_output=True, text=True)
        m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", r.stdout)
        if r.returncode == 0 and m: return "pdf", int(float(m.group(1)) * 300 / 72), int(float(m.group(2)) * 300 / 72)
        raise ValueError("PDF does not open")
    try:
        from PIL import Image
        with Image.open(p) as im: im.verify()
        with Image.open(p) as im: return "image", im.width, im.height
    except Exception:  # noqa: BLE001
        pass
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(p)], capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip():
        w, h = (int(x) for x in r.stdout.strip().split(",")[:2]); return "video", w, h
    raise ValueError("does not decode as an image or a video")


def verify(reg_path: Path, dest: Path) -> int:
    reg = json.loads(reg_path.read_text()); dest.mkdir(parents=True, exist_ok=True)
    ok, bad = [], []
    for e in reg:
        why = []
        cls = licence_class(e.get("licence", ""))
        if not cls.startswith(("ok", "attrib")): why.append(f"licence {e.get('licence')!r}: {cls}")
        if "attrib" in cls and not e.get("attribution", "").strip(): why.append("licence requires attribution; none given")
        if re.search(_STOCK, " ".join(str(e.get(k, "")) for k in ("source", "url", "page")).lower()):
            why.append("stock library source: never eligible (STANDARD §3G)")
        pv, pm = e.get("provenance") or {}, e.get("permissions") or {}
        why += [f"provenance.{k} missing" for k in PROVENANCE if not str(pv.get(k, "")).strip()]
        why += [f"permissions.{k} missing" for k in PERMISSIONS if not str(pm.get(k, "")).strip()]
        for k in ("rights_statement", "connection"):
            if not str(e.get(k, "")).strip(): why.append(f"{k} missing")
        h = e.get("historical") or {}
        for k in ("depicts", "date", "verified_against"):
            if not str(h.get(k, "")).strip(): why.append(f"historical.{k} missing")
        rec = dict(e, licence_class=cls)
        if not why:
            ext = Path(e["url"].split("?")[0]).suffix[:6] or ".bin"
            p = dest / f"{e['id']}{ext}"
            try:
                if e.get("local_file"):                  # already downloaded once: check that file, do not re-download
                    p = (reg_path.parent / e["local_file"]).resolve() if not Path(e["local_file"]).is_absolute() else Path(e["local_file"])
                    if not p.exists(): raise ValueError(f"local_file {p} not found")
                    st, ctype = 200, ""
                else:
                    st, ctype = _fetch(e["url"], p)
                if st >= 400: raise ValueError(f"HTTP {st}")
                if p.stat().st_size < 1024: raise ValueError(f"only {p.stat().st_size} bytes")
                if "html" in ctype: raise ValueError(f"served {ctype}, not media (a landing page, not the file)")
                kind, w, hh = _decode(p)
                if w < int(e.get("min_width", 0)): raise ValueError(f"{w}x{hh} is below the {e['min_width']} px minimum")
                sha = hashlib.sha256(p.read_bytes()).hexdigest()
                if e.get("sha256") and e["sha256"] != sha: raise ValueError("SHA-256 differs from the registered file")
                rec.update(file=str(p), bytes=p.stat().st_size, sha256=sha, media=kind, width=w, height=hh)
            except Exception as ex:  # noqa: BLE001
                why.append(f"download: {ex}")
        if why:
            alts = ", ".join(f"{a.get('source')}: {a.get('page', a.get('url', ''))}" for a in e.get("alternatives", [])) or "none listed: search another source"
            bad.append(e["id"]); print(f"REFUSED {e['id']}: " + "; ".join(why) + f"\n    switch to → {alts}")
        else:
            ok.append(rec); print(f"ok      {e['id']}: {rec['media']} {rec['width']}x{rec['height']}, {cls}, sha256 {rec['sha256'][:12]}")
    out = reg_path.with_suffix(".verified.json"); out.write_text(json.dumps(ok, indent=1))
    print(f"{len(ok)} verified, {len(bad)} refused → {out}")
    return 1 if bad else 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("--kind", default="image")
    s.add_argument("--sources", default=""); s.add_argument("--per", type=int, default=8); s.add_argument("--json")
    v = sub.add_parser("verify"); v.add_argument("register"); v.add_argument("--dest", default="")
    a = ap.parse_args()
    if a.cmd == "search":
        res = search(a.query, a.kind, [x for x in a.sources.split(",") if x] or None, a.per)
        for r in res:
            print(f"[{r['licence_class']:<28}] {r['source']:<12} {r['w']}x{r['h']}  {r['title'][:60]}  {r['page']}")
        if a.json: Path(a.json).write_text(json.dumps(res, indent=1))
    else:
        reg = Path(a.register)
        sys.exit(verify(reg, Path(a.dest) if a.dest else reg.parent / "_assets_verified"))


if __name__ == "__main__":
    main()
