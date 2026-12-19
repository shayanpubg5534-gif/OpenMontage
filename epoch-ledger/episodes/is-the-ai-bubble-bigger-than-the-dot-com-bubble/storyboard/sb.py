#!/usr/bin/env python3
"""Hero storyboard stills for "Is the AI Bubble Bigger Than the Dot-Com Bubble?" (STANDARD §3A storyboard gate).

Every frame is authored here from kit capabilities (scene3d sets, lightfx light, rig v4 characters, HTML type) and
rendered with scripts/still.mjs. Sets and cast defined here are this episode's own and are reused in production.

  python epoch-ledger/episodes/is-the-ai-bubble-bigger-than-the-dot-com-bubble/storyboard/sb.py [frame ...]
Writes storyboard/frames/<frame>.jpg (and the page to the git-ignored storyboard workspace).
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
EL = EP.parents[1]
ROOT = EL.parent
sys.path.insert(0, str(EL))
from kit import lightfx as LF  # noqa: E402

WS = ROOT / "projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/storyboard_ws"
OUT = HERE / "frames"

# ── palette (series) and the episode's colour grammar ──────────────────────────────────────────────────────────
INK, PAPER, BRASS, GREEN, TEAL, CORAL, SKY = "#14213d", "#f4ead5", "#d4a24c", "#2f7d5b", "#1f7a78", "#e0603a", "#9cc9e6"
EXPECT, EARNED, DEBT = BRASS, "#3fa06f", CORAL          # brass = expected/promised · green = earned · coral = debt

# ── cast (illustrative characters; rig v4 looks) ────────────────────────────────────────────────────────────────
def look(skin, hair, style, jacket, shirt, trousers, shoes, **x):
    sh = lambda h, k=.18: "#%02x%02x%02x" % tuple(int(int(h[i:i + 2], 16) * (1 - k)) for i in (1, 3, 5))
    d = {"skin": skin[0], "skinShade": skin[1], "skinLite": skin[2], "hair": hair, "hairStyle": style,
         "shirt": shirt, "shirtShade": sh(shirt), "tie": None, "trousers": trousers, "trousersShade": sh(trousers),
         "shoes": shoes, "iris": "#3a2a1e"}
    if jacket:
        d.update(jacket=jacket, jacketShade=sh(jacket))
    d.update(x)
    return d

SK_DALE = ("#eab48e", "#c98d68", "#ffd5b4")          # fair, sun-reddened
SK_INES = ("#b97c55", "#97603d", "#d99c72")          # warm brown; she has her father's freckles
DALE_FACE = dict(faceW=1.06, jaw=.97, eyes="hooded", browW=1.45, nose="broad", freckles=1, cheeks="#d0705a", moustache="horseshoe")
INES_FACE = dict(faceW=.95, jaw=.8, eyes="almond", nose="button", freckles=1, lips="#7a3a30", lashes=1)
HIVIS = "#e8732a"                                    # her hi-vis jacket (2026); his canvas work jacket (1999)
CAST = {   # this episode's own designs (rig v4 skeleton; face, hair, clothes and silhouettes are new — see production/castsheet.py)
    "dale99": {"look": look(SK_DALE, "#b08a48", "cropped", "#9a7440", "#9a3328", "#3d5470", "#4a3020", hairHi="#d8b46a", sleeves="rolled", **DALE_FACE),
               "build": {"shW": 1.12, "waistW": 1.12, "torso": 1.0, "chestD": 1.08}, "cap": "#2f4a6a"},
    "dale00": {"look": look(SK_DALE, "#b08a48", "cropped", None, "#9a3328", "#3d5470", "#4a3020", hairHi="#d8b46a", **DALE_FACE),
               "build": {"shW": 1.12, "waistW": 1.12, "torso": 1.0, "chestD": 1.08}},                      # at home, 2000: flannel shirt
    "dale02": {"look": look(SK_DALE, "#b08a48", "cropped", None, "#7a7a76", "#3d5470", "#4a3020", hairHi="#d8b46a", **DALE_FACE),
               "build": {"shW": 1.12, "waistW": 1.12, "torso": 1.0, "chestD": 1.08}},                      # at home, 2002: grey sweatshirt
    "dale26": {"look": look(SK_DALE, "#c8c2b6", "cropped", "#5a6a5a", "#d8d2c4", "#3d3a36", "#2a2018", hairHi="#e8e4dc", glasses=1,
                            **dict(DALE_FACE, cheeks="#c8806a")),
               "build": {"shW": 1.06, "waistW": 1.2, "torso": .97, "chestD": 1.08}},
    "ines26": {"look": look(SK_INES, "#3a2016", "curls", HIVIS, "#2d3340", "#3a4250", "#2a2420", hairHi="#7a4428", glasses=1, **INES_FACE),
               "build": {"shW": .92, "waistW": .84, "hipW": 1.0, "torso": 1.02, "head": .96}, "hat": "#2f6fb3", "hivis": 1},
    "ines09": {"look": look(SK_INES, "#3a2016", "curls", None, TEAL, "#3a4a6a", "#c9c2b4", hairHi="#7a4428", **dict(INES_FACE, lashes=0)),
               "build": {"shW": .74, "waistW": .76, "torso": .66, "uarm": .66, "farm": .66, "thigh": .64, "shin": .64, "head": 1.12, "neck": .7}},
    # the online store's packers, 1999: store polo (teal-blue), lanyard; one wiry and young, one tall with a long braid
    "pack1": {"look": look(("#d9a47c", "#b8835c", "#f2c29c"), "#1e1a18", "buzz", None, "#2a6a8a", "#5a5248", "#2a2420", sleeves="rolled",
                            faceW=.94, jaw=.84, eyes="round", eyeSize=1.08, nose="button", stubble=1),
              "build": {"shW": .94, "waistW": .9, "torso": 1.0, "head": 1.02}},
    "pack2": {"look": look(("#7a4a30", "#5e3622", "#9a6446"), "#141012", "cropped", None, "#2a6a8a", "#3a3e48", "#1a1a1c",
                            faceW=1.0, jaw=.88, eyes="almond", nose="broad", lips="#5a2a22", lashes=1),
              "build": {"shW": .92, "waistW": .86, "hipW": 1.04, "torso": 1.04, "thigh": 1.04, "shin": 1.04}},
}

# ── page ───────────────────────────────────────────────────────────────────────────────────────────────────────
SB_JS = r"""
const SB = {
  // a sprite holder for rig v4 inside a scene3d set (viewBox 0 0 W 1000, feet at y=990)
  holder: (id, w) => `<svg viewBox="0 0 ${w || 400} 1000" overflow="visible"><g id="${id}"></g></svg>`,
  person(id, who, o) {
    const c = CAST[who]; o = o || {};
    R4.create(id, Object.assign({ look: c.look, build: c.build || {}, x: o.x ?? 200, yaw: o.yaw ?? 30, ground: 990, scale: o.scale || 1 }, o.extra || {}));
    return id;
  },
  // hard hat drawn on the head after R4 has drawn the character (rig v4 has no hat slot)
  hat(id, colour, t) {
    const c = R4.chars[id], J = R4._solve(c, t), H = J.head, R = c.b.head, f = J.headAx.f[0];
    const g = document.getElementById(id + '-body'), cx = H[0] + f * R * .08, top = H[1] - R * 1.32, bw = R * 1.22;
    g.insertAdjacentHTML('beforeend',
      `<path d="M${cx - bw} ${H[1] - R * .42} Q${cx - bw * .95} ${top} ${cx} ${top} Q${cx + bw * .95} ${top} ${cx + bw} ${H[1] - R * .42} Z" fill="${colour}" stroke="#1b1410" stroke-width="3"/>` +
      `<path d="M${cx - bw * 1.08 + f * R * .25} ${H[1] - R * .42} L${cx + bw * 1.08 + f * R * .45} ${H[1] - R * .42}" stroke="#1b1410" stroke-width="9" stroke-linecap="round"/>` +
      `<path d="M${cx - bw * 1.08 + f * R * .25} ${H[1] - R * .42} L${cx + bw * 1.08 + f * R * .45} ${H[1] - R * .42}" stroke="${colour}" stroke-width="5" stroke-linecap="round"/>` +
      `<path d="M${cx} ${top + 4} L${cx} ${H[1] - R * .5}" stroke="#1b1410" stroke-width="2" opacity=".35"/>`);
  },
  // reflective stripes on a vest: two horizontal bands across the torso
  stripes(id, t) {
    const c = R4.chars[id], J = R4._solve(c, t), b = c.b, g = document.getElementById(id + '-body');
    const w = b.shW * 1.0;
    [J.chest[1] + 90, J.waist[1] + 10].forEach(y => g.insertAdjacentHTML('beforeend',
      `<rect x="${J.chest[0] - w}" y="${y}" width="${w * 2}" height="13" fill="#e8e6dc" opacity=".85" stroke="#1b1410" stroke-width="1.5"/>`));
  },
};
"""

TAGS = {"ACTUAL": GREEN, "FORECAST": BRASS, "ESTIMATE": TEAL, "ILLUSTRATION": "#8a6fb0"}


def tag(kind: str, text: str, x: int = 64, y: int = 56, anchor: str = "left") -> str:
    """Evidence tag (sources.md): ACTUAL / FORECAST / ESTIMATE / ILLUSTRATION · what · period · source."""
    pos = f"{anchor}:{x}px;top:{y}px"
    return (f'<div class="tag" style="{pos}"><b style="background:{TAGS[kind]}">{kind}</b><span>{text}</span></div>')


def caption(text: str) -> str:
    """The narration line this frame lands on, shown in the approved caption style (storyboard reference)."""
    return f'<div class="cap">{text}</div>'


def frame_label(code: str, note: str) -> str:
    return f'<div class="flabel"><b>{code}</b> {note}</div>'


CSS = f"""
@font-face{{font-family:Fraunces;font-weight:800;src:url(fonts/fraunces-latin-800-normal.woff2)}}
@font-face{{font-family:Fraunces;font-weight:600;src:url(fonts/fraunces-latin-600-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:700;src:url(fonts/inter-latin-700-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:500;src:url(fonts/inter-latin-500-normal.woff2)}}
html,body{{margin:0;background:#000}}#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:{INK}}}
.full{{position:absolute;left:0;top:0;width:1920px;height:1080px}}
.tag{{position:absolute;display:flex;align-items:stretch;font:500 22px Inter;color:#f6efe0;background:rgba(14,18,32,.72);border-radius:6px;overflow:hidden}}
.tag b{{font:700 18px Inter;letter-spacing:.08em;padding:8px 12px;color:#fff}}.tag span{{padding:7px 14px}}
.cap{{position:absolute;left:50%;bottom:60px;transform:translateX(-50%);max-width:1500px;padding:12px 26px;border-radius:12px;
  background:rgba(20,33,61,.82);color:#F8FAFC;font:700 44px Inter;text-align:center;line-height:1.25}}
.flabel{{position:absolute;right:20px;bottom:14px;font:500 15px Inter;color:rgba(255,255,255,.45)}}.flabel b{{font-weight:700}}
.fr{{font-family:Fraunces}}.in{{font-family:Inter}}
"""


def page(name: str, body: str, js: str = "", grade: dict | None = None) -> Path:
    over, filt = LF.grade(**(grade or {"vignette": .5, "grain": .06}))
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style>
<script src="vendor/scene3d.js"></script><script src="vendor/rig4.js"></script></head>
<body><div id="root" style="filter:{filt}">{body}{over}</div>
<script>const TEX='tex/';const CAST={json.dumps(CAST)};{SB_JS}
try {{ {js} }} catch (e) {{ document.body.insertAdjacentHTML('beforeend', '<pre style="position:absolute;top:0;color:red;font:20px monospace">' + e.stack + '</pre>'); throw e; }}
</script></body></html>"""
    p = WS / f"{name}.html"
    p.write_text(html)
    return p


def shoot(name: str, p: Path) -> Path:
    OUT.mkdir(exist_ok=True)
    png = WS / f"{name}.png"
    r = subprocess.run(["node", str(EL / "scripts/still.mjs"), str(p), str(png), "--wait", "1200"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stdout + r.stderr)
    jpg = OUT / f"{name}.jpg"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(png), "-q:v", "3", str(jpg)], check=True)
    return jpg



# ── data (episode data/, saved from the primary sources in sources.md) ─────────────────────────────────────────
DATA = EP / "data"


def csv_series(name: str) -> list[tuple[str, float]]:
    rows = (DATA / name).read_text().split("\n")[1:]
    return [(r.split(",")[0], float(r.split(",")[1])) for r in rows if r.strip() and r.split(",")[1] not in ("", ".")]


def path(pts, x0, y0, w, h, xmin, xmax, ymin, ymax, log=False) -> str:
    """SVG path through (x, y) data points mapped into the box (x0, y0, w, h); y grows up."""
    import math
    f = (lambda v: math.log(v)) if log else (lambda v: v)
    out = []
    for i, (x, y) in enumerate(pts):
        px = x0 + (x - xmin) / (xmax - xmin) * w
        py = y0 + h - (f(y) - f(ymin)) / (f(ymax) - f(ymin)) * h
        out.append(f"{'M' if i == 0 else 'L'}{px:.1f} {py:.1f}")
    return " ".join(out)


def yearfrac(d: str) -> float:
    y, m, dd = (int(v) for v in d.split("-"))
    return y + (m - 1) / 12 + (dd - 1) / 365


FRAMES = {}


def frame(fn):
    FRAMES[fn.__name__] = fn
    return fn


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    import importlib
    import sb as S                                            # the registry the frame modules fill
    for m in ("frames_h1", "frames_h2", "frames_h3", "frames_h4", "frames_h5"):
        if (HERE / f"{m}.py").exists():
            importlib.import_module(m)
    names = sys.argv[1:] or list(S.FRAMES)
    for n in names:
        out = S.FRAMES[n]()
        print("wrote", S.shoot(n, S.page(n, out[0], out[1], out[2] if len(out) > 2 else None)))
