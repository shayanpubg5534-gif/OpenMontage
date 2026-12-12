"""Shared production pieces: narration timing lookups, Open Peeps people in a set, layers, tags, page CSS and JS helpers.

Every time in a shot comes from the locked narration (line start/end or a Whisper word start), never typed seconds.
Original implementation.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent
EL = EP.parents[1]
ROOT = EL.parent
sys.path.insert(0, str(EL))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(EP / "storyboard"))

WS = ROOT / "projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/hyperframes"
PLATES = WS / "plates"
ART = EP / "artifacts"
TIMING = json.loads((ART / "narration_timing.json").read_text())
WORDS = json.loads((ART / "words.json").read_text())
PAGES = json.loads((ART / "caption_phrases.json").read_text())
LINES = {s["id"]: s for s in TIMING["segments"]}
D = TIMING["total"]

INK, PAPER = "#14213d", "#f4ead5"
BRASS, EARNED, CORAL, TEAL, ILLUS = "#d4a24c", "#3fa06f", "#e0603a", "#1f7a78", "#8a6fb0"
GREEN_ACTUAL = "#2f7d5b"


def line(i: str) -> tuple[float, float]:
    return LINES[i]["start"], LINES[i]["end"]


def W(word: str, after: float = 0.0) -> float:
    """Start of the first Whisper word matching `word` (punctuation and case ignored) at or after `after` seconds."""
    k = word.lower().strip(".,!?;:")
    for w in WORDS:
        if w["start"] >= after - 1e-6 and w["word"].lower().strip(".,!?;:") == k:
            return round(w["start"], 3)
    raise KeyError(f"{word} after {after}")


def WE(word: str, after: float = 0.0) -> float:
    """End of that word."""
    k = word.lower().strip(".,!?;:")
    for w in WORDS:
        if w["start"] >= after - 1e-6 and w["word"].lower().strip(".,!?;:") == k:
            return round(w["end"], 3)
    raise KeyError(word)


# ── people in a set: Open Peeps (kit/peeps.py + kit/peeps.js) placed at a projected foot point ────────────────────
H_REF_M = 1.78          # an adult's height in metres
H_REF_U = 2870.0        # the same adult in the artist's root units (Short 4 head on walking-1, foot to hair top)
_CAST = None


def cast():
    """the approved cast (production/peeps_cast.py), composed once per build"""
    global _CAST
    if _CAST is None:
        import peeps_cast
        _CAST = peeps_cast.cast()
    return _CAST


def unit_at(cam, foot, k: float = 1.0) -> float:
    """design px per artist root unit for a person standing at world point `foot` (k: their height relative to 1.78 m)"""
    f, h = cam.project(foot), cam.project([foot[0], foot[1] + 1.0, foot[2]])
    return (f[1] - h[1]) * H_REF_M / H_REF_U * k


def person(pid: str, cid: str, body: str, cam, foot, host: str, k: float = 1.0, t0: float = 0, t1: float = 0, seed: int = 1,
           dx: float = 0, dy: float = 0, **kw) -> str:
    """Peeps.add(...) for a character standing at world point `foot` seen by `cam` (in the host's 1920x1080 design px)"""
    p = cam.project(foot)
    kw.setdefault("blinks", __import__("kit.peeps", fromlist=["blinks"]).blinks(seed, t0, t1))
    kw.setdefault("zoom", 1.5)
    return cast().add_js(pid, cid, body, host=host, x=round(p[0] + dx, 1), y=round(p[1] + dy, 1), height=0,
                         unit=round(unit_at(cam, foot, k), 5), **kw)


def work(t0: float, t1: float, lo: float, hi: float, period: float = 1.25) -> list[list[float]]:
    """joint keys for a repeated working stroke (feeding, pulling): reach (lo) and draw (hi), a little uneven like hands"""
    out, t, k = [[round(t0, 3), 0.0]], t0 + .15, 0
    while t < t1 - .2:
        out.append([round(t, 3), lo if k % 2 == 0 else hi * (1 - .15 * (k % 3))])
        t += period * (.45 if k % 2 == 0 else .55)
        k += 1
    out.append([round(t1, 3), 0.0])
    return out


def layer(sid: str, k: str, depth: float, inner: str, style: str = "") -> str:
    return f'<div class="layer" id="{sid}-L{k}" data-depth="{depth}" style="{style}">{inner}</div>'


TAGS = {"ACTUAL": GREEN_ACTUAL, "FORECAST": BRASS, "ESTIMATE": TEAL, "ILLUSTRATION": ILLUS}


def tag(tid: str, kind: str, text: str, top: int = 44, left: int = 56) -> str:
    """Evidence tag (sources.md): KIND · what · period · source. Hidden until the shot reveals it."""
    return (f'<div class="etag" id="{tid}" style="left:{left}px;top:{top}px;opacity:0"><b style="background:{TAGS[kind]}">{kind}</b>'
            f'<span>{text}</span></div>')


def fade_in(sel: str, t: float, d: float = .5, y: float = 10) -> str:
    return f"tl.fromTo('{sel}', {{ opacity: 0, y: {y} }}, {{ opacity: 1, y: 0, duration: {d}, ease: 'power2.out' }}, {t:.3f});"


def fade_out(sel: str, t: float, d: float = .5) -> str:
    return f"tl.to('{sel}', {{ opacity: 0, duration: {d}, ease: 'power1.in' }}, {t:.3f});"


CSS = """
@font-face{font-family:Fraunces;font-weight:800;src:url(fonts/fraunces-latin-800-normal.woff2)}
@font-face{font-family:Fraunces;font-weight:600;src:url(fonts/fraunces-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:700;src:url(fonts/inter-latin-700-normal.woff2)}
@font-face{font-family:Inter;font-weight:500;src:url(fonts/inter-latin-500-normal.woff2)}
.shot{position:absolute;inset:0;overflow:hidden;background:#05060a}
.layer{position:absolute;left:0;top:0;width:1920px;height:1080px;will-change:transform}
.plate{position:absolute;left:0;top:0;width:1920px;height:1080px}
.full{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:visible}
.etag{position:absolute;display:flex;align-items:stretch;font:500 26px Inter;color:#f6efe0;background:rgba(12,16,28,.78);border-radius:8px;overflow:hidden;box-shadow:0 4px 14px rgba(0,0,0,.35)}
.etag b{font:700 21px Inter;letter-spacing:.08em;padding:10px 14px;color:#fff;display:flex;align-items:center}.etag span{padding:9px 16px;display:flex;align-items:center}
.fr{font-family:Fraunces}.in{font-family:Inter}
.plabel{position:absolute;transform:translate(-50%,-100%);text-align:center;white-space:nowrap;font:700 34px Inter;color:#f6efe0;
  padding:8px 18px;border-radius:10px;background:rgba(12,16,28,.82);border:3px solid rgba(246,239,224,.85);box-shadow:0 6px 18px rgba(0,0,0,.45)}
.plabel small{display:block;font:500 22px Inter;color:#cfc8b8}
.ledger{position:absolute;width:590px;background:#f4ead5;border-radius:10px;box-shadow:0 14px 34px rgba(0,0,0,.55);color:#14213d}
.ledger .lh{background:#14213d;color:#f4ead5;font:700 26px Inter;letter-spacing:.06em;padding:12px 22px;border-radius:10px 10px 0 0}
.ledger .lr{display:flex;justify-content:space-between;align-items:center;padding:14px 22px;border-top:2px solid #d8ccb0;font:500 32px Inter;gap:18px;position:relative}
.ledger .lr b{font:800 40px Fraunces;white-space:nowrap}
.ledger .lr i{font-style:normal;font:500 22px Inter;color:#6a604e;display:block}
.token{position:absolute;left:0;top:0;transform:translate(-50%,-50%);display:flex;align-items:center;justify-content:center;border-radius:14px;
  font:800 44px Fraunces;color:#14213d;box-shadow:0 10px 24px rgba(0,0,0,.55)}
.note{position:absolute;font:700 34px Inter;color:#fff3d6;text-shadow:0 2px 10px #000,0 0 2px #000;white-space:nowrap}
"""

# shared page JS: effects that follow a person's hand, and a seekable tween along a path
SHARED_JS = r"""
// a cable or strand: from a reel, through a hand, into a duct; its jacket marks slide while it is being fed
function cableFX(sel, o) { const el = document.querySelector(sel); if (!el) return;
  Peeps.onFrame(t => { if (t < o.t0 - .1 || t > o.t1 + .1) return; const r = o.reel, q = o.into, h = Peeps.at(o.who, o.grip, o.joint);
    const feed = Math.max(0, Math.min(t, o.stop || o.t1) - o.t0) * (o.speed || 90);
    let d = `M${r[0]} ${r[1]} Q${(r[0] + h[0]) / 2} ${Math.max(r[1], h[1]) + (o.sag || 80)} ${h[0]} ${h[1]}`;
    if (q) d += ` Q${(h[0] + q[0]) / 2 + (o.bend || 0)} ${Math.max(h[1], q[1]) + 20} ${q[0]} ${q[1]}`;
    el.innerHTML = `<path d="${d}" stroke="#14110e" stroke-width="${o.w + 5}" fill="none" stroke-linecap="round"/>` +
      `<path d="${d}" stroke="${o.col}" stroke-width="${o.w}" fill="none" stroke-linecap="round"/>` +
      `<path d="${d}" stroke="${o.mark || '#fff3e0'}" stroke-width="${o.w * .3}" fill="none" stroke-dasharray="3 40" stroke-dashoffset="${-feed}" opacity=".7"/>` +
      (o.glint ? (() => { const g = Math.max(0, 1 - Math.abs(t - o.glint - .35) / .9) * (t >= o.glint ? 1 : 0), tip = [h[0] + o.tip[0], h[1] + o.tip[1]];
        return `<path d="M${h[0]} ${h[1]} Q${h[0] + o.tip[0] * .4} ${h[1] + o.tip[1] * .9} ${tip[0]} ${tip[1]}" stroke="#efe6cf" stroke-width="2.6" fill="none" stroke-linecap="round"/>` +
          (g > 0 ? `<circle cx="${tip[0]}" cy="${tip[1]}" r="${30 + 70 * g}" fill="url(#glint)" opacity="${g}"/><path d="M${tip[0] - 90 * g} ${tip[1]} H${tip[0] + 90 * g} M${tip[0]} ${tip[1] - 60 * g} V${tip[1] + 60 * g}" stroke="#fffbe8" stroke-width="2.5" opacity="${g}"/>`
                 : `<circle cx="${tip[0]}" cy="${tip[1]}" r="3.5" fill="#fffbe8" opacity=".85"/>`); })() : ''); }); }
// tween a set of keyframed points over time as a function of time (deterministic and seekable)
function along(sel, pts, t0, t1, o) { o = o || {}; const el = document.querySelector(sel); if (!el) return; const n = pts.length - 1;
  const L = [0]; for (let i = 1; i <= n; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const place = u => { const s = u * L[n]; let i = 1; while (i < n && L[i] < s) i++; const p = (s - L[i - 1]) / Math.max(1e-6, L[i] - L[i - 1]);
    const x = pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * p, y = pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * p, sc = o.scale ? o.scale[0] + (o.scale[1] - o.scale[0]) * u : 1;
    el.style.transform = `translate(${x}px, ${y}px) translate(-50%, -50%) scale(${sc})`; };
  const ease = gsap.parseEase(o.ease || 'power1.inOut'); place(0);
  tl.fromTo(el, { '--u': 0 }, { '--u': 1, duration: t1 - t0, ease: 'none', immediateRender: false, onUpdate() { place(ease(this.progress())); } }, t0); }
"""
