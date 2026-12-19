"""Shared production pieces: narration timing lookups, rig-v4 sprites in a set, layers, tags, page CSS and JS helpers.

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


# ── characters in a set: a rig-v4 sprite placed at a projected foot point ────────────────────────────────────────
H_M = 1.88                      # metres spanned by a sprite's 1000 units


class Sprite:
    def __init__(self, pid: str, cam, foot, width: int = 800, anchor: float = .5, height_m: float = H_M):
        f = cam.project(foot)
        h = cam.project([foot[0], foot[1] + height_m, foot[2]])
        self.pid, self.cam, self.foot, self.W, self.hm = pid, cam, list(foot), width, height_m
        self.s = (f[1] - h[1]) / 1000
        self.x, self.y = f[0] - width * anchor * self.s, h[1]
        self.cx = width * anchor

    def local(self, p):
        """World point → sprite-local px (x, y, z toward the viewer)."""
        q = self.cam.project(p)
        return [round((q[0] - self.x) / self.s, 1), round((q[1] - self.y) / self.s, 1), round((p[2] - self.foot[2]) * 1000 / self.hm, 1)]

    def screen(self, p):
        q = self.cam.project(p)
        return [round(q[0], 1), round(q[1], 1)]

    def svg(self, extra: str = "") -> str:
        return (f'<svg class="spr" x="{self.x:.1f}" y="{self.y:.1f}" width="{self.W * self.s:.1f}" height="{1000 * self.s:.1f}" '
                f'viewBox="0 0 {self.W} 1000" overflow="visible"><g id="{self.pid}"></g>{extra}</svg>')

    def reg(self) -> str:
        return f"SPR['{self.pid}'] = [{self.x:.2f}, {self.y:.2f}, {self.s:.5f}];"


def person_js(pid: str, who: str, x: float, yaw: float, blink_seed: int, t0: float, t1: float) -> str:
    return (f"R4.create('{pid}', Object.assign({{ look: CAST['{who}'].look, build: CAST['{who}'].build || {{}}, x: {x}, yaw: {yaw}, "
            f"ground: 990, blinkSeed: {blink_seed}, t0: {t0:.2f}, t1: {t1:.2f} }})); DECO.add('{pid}', '{who}');")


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

# per-frame decorations drawn after rig v4 redraws a character (hard hat, vest stripes) and live FX callbacks
DECO_JS = r"""
const SPR = {};
const DECO = { list: [], fx: [],
  add(id, who) { DECO.list.push([id, who]); },
  onFrame(fn) { DECO.fx.push(fn); },
  hand(id, side) { const c = R4.chars[id], S = SPR[id]; if (!c || !c.J || !S) return [0, 0]; const w = c.J['wrist' + side];
    return [S[0] + w[0] * S[2], S[1] + w[1] * S[2]]; },
  grip(id, side, k) { const c = R4.chars[id], S = SPR[id]; if (!c || !c.J || !S) return [0, 0]; const w = c.J['wrist' + side], e = c.J['elbow' + side];
    const a = Math.atan2(w[1] - e[1], w[0] - e[0]); return [S[0] + (w[0] + Math.cos(a) * (k || 30)) * S[2], S[1] + (w[1] + Math.sin(a) * (k || 30)) * S[2]]; },
  draw(t) {
    for (const [id, who] of DECO.list) { const c = R4.chars[id]; if (!c || !c.J) continue; const cast = CAST[who];
      if (cast.hivis) DECO.bands(c);
      if (cast.hat) DECO.hat(c, cast.hat);
      if (cast.cap) DECO.cap(c, cast.cap); }
    for (const f of DECO.fx) f(t);
  },
  hat(c, colour) { const J = c.J, H = J.head, R = c.b.head, f = J.headAx.f[0], cx = H[0] + f * R * .08, top = H[1] - R * 1.32, bw = R * 1.22;
    c.body.insertAdjacentHTML('beforeend',
      `<path d="M${cx - bw} ${H[1] - R * .42} Q${cx - bw * .95} ${top} ${cx} ${top} Q${cx + bw * .95} ${top} ${cx + bw} ${H[1] - R * .42} Z" fill="${colour}" stroke="#1b1410" stroke-width="3"/>` +
      `<path d="M${cx - bw * .5} ${top + R * .12} Q${cx} ${top - R * .02} ${cx + bw * .5} ${top + R * .12}" stroke="#fff" stroke-width="5" fill="none" opacity=".55" stroke-linecap="round"/>` +
      `<path d="M${cx - bw * 1.08 + f * R * .25} ${H[1] - R * .42} L${cx + bw * 1.08 + f * R * .45} ${H[1] - R * .42}" stroke="#1b1410" stroke-width="9" stroke-linecap="round"/>` +
      `<path d="M${cx - bw * 1.08 + f * R * .25} ${H[1] - R * .42} L${cx + bw * 1.08 + f * R * .45} ${H[1] - R * .42}" stroke="${colour}" stroke-width="5" stroke-linecap="round"/>`); },
  // a baseball cap: crown on the skull, brim toward where the face points (1999 crew cap)
  cap(c, colour) { const J = c.J, H = J.head, R = c.b.head, f = J.headAx.f[0], fz = J.headAx.f[2], cx = H[0] + f * R * .04, top = H[1] - R * 1.2, bw = R * 1.04, y0 = H[1] - R * .5;
    const bx = cx + f * R * 1.15, bl = R * (.55 + .5 * Math.abs(f));
    c.body.insertAdjacentHTML('beforeend',
      `<path d="M${cx - bw} ${y0} Q${cx - bw} ${top} ${cx} ${top} Q${cx + bw} ${top} ${cx + bw} ${y0} Z" fill="${colour}" stroke="#1b1410" stroke-width="3"/>` +
      `<path d="M${cx} ${top + 2} L${cx + f * R * .2} ${y0}" stroke="#1b1410" stroke-width="2" opacity=".4"/>` +
      `<circle cx="${cx}" cy="${top + 3}" r="${R * .06}" fill="${colour}" stroke="#1b1410" stroke-width="2"/>` +
      `<rect x="${cx - R * .28 + f * R * .45}" y="${y0 - R * .42}" width="${R * .5}" height="${R * .2}" rx="3" fill="#e8dcc4" opacity="${Math.abs(fz) > .4 ? .9 : 0}"/>` +
      `<path d="M${cx - bw * (f > .2 ? .2 : 1.02)} ${y0} Q${bx} ${y0 - R * .02 + R * .12 * (1 - Math.abs(f))} ${cx + (f >= 0 ? bw * 1.02 + bl * Math.abs(f) : bw * .2)} ${y0}` +
      ` L${cx + (f >= 0 ? bw * 1.02 + bl * Math.abs(f) : bw * .2)} ${y0 + R * .07} Q${bx} ${y0 + R * .14 + R * .14 * (1 - Math.abs(f))} ${cx - bw * (f > .2 ? .2 : 1.02) - (f < 0 ? bl * Math.abs(f) : 0)} ${y0 + R * .07} Z" fill="${colour}" stroke="#1b1410" stroke-width="3" stroke-linejoin="round"/>`); },
  // hi-vis reflective bands, clipped to the torso shape so they never float off the body
  bands(c) { const J = c.J, b = c.b, w = b.shW * 1.3, tor = c.body.querySelector(`path[fill*="${c.id}-gt"]`);
    if (!tor) return; const id = c.id + '-tclip', d = tor.getAttribute('d');
    // inserted right after the torso shape, so arms drawn in front still cover the bands
    tor.insertAdjacentHTML('afterend', `<clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})">` + [J.chest[1] + 70, J.waist[1] - 6].map(y =>
      `<rect x="${J.chest[0] - w}" y="${y}" width="${w * 2}" height="16" fill="#e8eef0" stroke="#1b1410" stroke-width="1.5" opacity=".95"/><rect x="${J.chest[0] - w}" y="${y + 5}" width="${w * 2}" height="5" fill="#b8c4c8"/>`).join('') + '</g>'); },
  stripes(c) { const J = c.J, b = c.b, w = b.shW;
    [J.chest[1] + 90, J.waist[1] + 10].forEach(y => c.body.insertAdjacentHTML('beforeend',
      `<rect x="${J.chest[0] - w}" y="${y}" width="${w * 2}" height="13" fill="#eceadf" opacity=".9" stroke="#1b1410" stroke-width="1.5"/>`)); },
  attach(tl) { DECO.draw(tl.time()); tl.fromTo(document.body, { '--deco': 0 }, { '--deco': 1, duration: tl.duration(), ease: 'none', immediateRender: false,
      onUpdate() { DECO.draw(this.startTime() + this.time()); } }, 0); },
};
// tween a set of keyframed points over time as a function of time (deterministic and seekable)
function along(sel, pts, t0, t1, o) { o = o || {}; const el = document.querySelector(sel); if (!el) return; const n = pts.length - 1;
  const L = [0]; for (let i = 1; i <= n; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const place = u => { const s = u * L[n]; let i = 1; while (i < n && L[i] < s) i++; const p = (s - L[i - 1]) / Math.max(1e-6, L[i] - L[i - 1]);
    const x = pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * p, y = pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * p, sc = o.scale ? o.scale[0] + (o.scale[1] - o.scale[0]) * u : 1;
    el.style.transform = `translate(${x}px, ${y}px) translate(-50%, -50%) scale(${sc})`; };
  const ease = gsap.parseEase(o.ease || 'power1.inOut'); place(0);
  tl.fromTo(el, { '--u': 0 }, { '--u': 1, duration: t1 - t0, ease: 'none', immediateRender: false, onUpdate() { place(ease(this.progress())); } }, t0); }
"""


def cast_json() -> str:
    import sb  # storyboard cast (the approved looks)
    cast = json.loads(json.dumps(sb.CAST))
    return json.dumps(cast)
