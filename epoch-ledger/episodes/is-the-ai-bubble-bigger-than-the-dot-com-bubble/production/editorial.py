"""Editorial illustration toolkit for this episode's environments (style-frame direction, 2026-12).

Why this exists (style_direction.md): the rejected opening put flat Open Peeps people on raster low-poly 3D plates,
so two drawing languages clashed in every frame. Here the environment is drawn in the *same* language as the people:
flat colour fields under the artist's ink line, with designed light (gradient pools, shafts, rim), atmospheric depth,
editorial hatching in shadow and a paper grain over the whole frame. Architecture is laid out with a real perspective
camera (kit/camera3d.Camera, the same maths as the people's foot-point scale), so people stand on the floor they are
drawn on, at the size the camera says.

All output is plain SVG markup in the 1920x1080 design canvas; nothing is rasterised at build time.
Original implementation.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from kit.camera3d import Camera  # noqa: E402,F401

INK = "#1e1b19"          # the Open Peeps ink (kit/peeps.py INK): environments and people share one line


# ── colour ────────────────────────────────────────────────────────────────────────────────────────────────────────────
def _rgb(c: str):
    c = c.lstrip("#")
    return [int(c[i:i + 2], 16) for i in (0, 2, 4)]


def _hex(v) -> str:
    return "#" + "".join(f"{max(0, min(255, round(x))):02x}" for x in v)


def mix(a: str, b: str, t: float) -> str:
    A, B = _rgb(a), _rgb(b)
    return _hex([A[i] + (B[i] - A[i]) * t for i in range(3)])


def shade(c: str, k: float) -> str:
    """k<1 darkens toward a cool shadow (not black), k>1 lifts toward warm light"""
    return mix(c, "#2a2430", 1 - k) if k < 1 else mix(c, "#fff4dc", min(1, k - 1))


# ── svg primitives ──────────────────────────────────────────────────────────────────────────────────────────────────
def f(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


def pts(P) -> str:
    return " ".join(f"{f(x)},{f(y)}" for x, y in P)


def poly(P, fill, sw=3.0, ink=INK, op=1.0, extra="") -> str:
    o = f' opacity="{op}"' if op != 1 else ""
    s = f' stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ""
    return f'<polygon points="{pts(P)}" fill="{fill}"{s}{o} {extra}/>'


def line(P, sw=3.0, ink=INK, op=1.0, extra="") -> str:
    o = f' opacity="{op}"' if op != 1 else ""
    return f'<polyline points="{pts(P)}" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{o} {extra}/>'


def rect(x, y, w, h, fill, sw=3.0, rx=0, ink=INK, op=1.0, extra="") -> str:
    o = f' opacity="{op}"' if op != 1 else ""
    s = f' stroke="{ink}" stroke-width="{sw}"' if sw else ""
    r = f' rx="{rx}"' if rx else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"{r} fill="{fill}"{s}{o} {extra}/>'


def text(x, y, s, size=24, fill=INK, weight=700, family="Inter", anchor="start", op=1.0, extra="") -> str:
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<text x="{f(x)}" y="{f(y)}" font-family="{family}" font-weight="{weight}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}"{o} {extra}>{s}</text>')


# ── perspective ─────────────────────────────────────────────────────────────────────────────────────────────────────
def proj(cam, P):
    if len(P) > 1 and any(_cam(cam, p)[2] <= NEAR for p in P):
        return clip(cam, P, closed=False)        # a polyline crossing the near plane
    out = []
    for p in P:
        q = cam.project(p)
        if q is None:
            raise ValueError(f"point {p} is behind the camera")
        out.append((q[0], q[1]))
    return out


NEAR = .25


def _cam(cam, p):
    d = [p[i] - cam.pos[i] for i in range(3)]
    return [sum(d[i] * cam.r[i] for i in range(3)), sum(d[i] * cam.u[i] for i in range(3)), sum(d[i] * cam.f[i] for i in range(3))]


def _scr(cam, c):
    return (cam.w / 2 + cam.shift[0] + c[0] * cam.focal / c[2], cam.h / 2 + cam.shift[1] - c[1] * cam.focal / c[2])


def clip(cam, P3, closed=True):
    """project a polygon (or polyline) after clipping it at the camera's near plane (Sutherland-Hodgman)"""
    Q = [_cam(cam, p) for p in P3]
    out = []
    n = len(Q)
    for i in range(n if closed else n - 1):
        a, b = Q[i], Q[(i + 1) % n]
        ia, ib = a[2] > NEAR, b[2] > NEAR
        if ia:
            out.append(a)
        if ia != ib:
            t = (NEAR - a[2]) / (b[2] - a[2])
            out.append([a[k] + (b[k] - a[k]) * t for k in range(3)])
    if not closed and Q[-1][2] > NEAR:
        out.append(Q[-1])
    return [_scr(cam, c) for c in out]


def face(cam, P3, fill, sw=3.0, **kw) -> str:
    P = clip(cam, P3)
    return poly(P, fill, sw, **kw) if len(P) >= 3 else ""


def visible(cam, P3) -> bool:
    """a planar face (counter-clockwise seen from outside) faces the camera"""
    a, b, c = P3[0], P3[1], P3[2]
    u = [b[i] - a[i] for i in range(3)]
    v = [c[i] - a[i] for i in range(3)]
    n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
    e = [cam.pos[i] - a[i] for i in range(3)]
    return sum(n[i] * e[i] for i in range(3)) > 0


LIGHT = {"top": 1.12, "front": 0.86, "side": 0.66}     # default key from above, front-left


def box(cam, x0, x1, y0, y1, z0, z1, col, sw=3.0, light=None, ink=INK, fills=None) -> str:
    """a solid box, lit by face (top / +z front / ±x side) and drawn with only the faces the camera sees"""
    L = dict(LIGHT, **(light or {}))
    F = {
        "top": [[x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0]],
        "bottom": [[x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]],
        "front": [[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]],
        "back": [[x1, y0, z0], [x0, y0, z0], [x0, y1, z0], [x1, y1, z0]],
        "right": [[x1, y0, z1], [x1, y0, z0], [x1, y1, z0], [x1, y1, z1]],
        "left": [[x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0]],
    }
    k = {"top": L["top"], "bottom": .5, "front": L["front"], "back": L["front"] * .9,
         "right": L.get("right", L["side"]), "left": L.get("left", L["side"])}
    out = []
    for name, P in F.items():
        if visible(cam, P):
            c = (fills or {}).get(name) or shade(col, k[name])
            out.append(face(cam, P, c, sw, ink=ink))
    return "".join(out)


def carton(cam, x, z, w, d, h, y=0.0, col="#b88a55", sw=2.6, tape=True, label=None, light=None) -> str:
    """a shipping carton: lit faces, centre tape on the top and front, an optional label on the front"""
    x0, x1, z0, z1, y1 = x - w / 2, x + w / 2, z - d / 2, z + d / 2, y + h
    s = box(cam, x0, x1, y, y1, z0, z1, col, sw, light=light)
    if tape:
        s += face(cam, [[x - w * .07, y1, z1], [x + w * .07, y1, z1], [x + w * .07, y1, z0], [x - w * .07, y1, z0]],
                  shade(col, 1.25), 0, op=.9)
        s += face(cam, [[x - w * .07, y1 - h * .28, z1], [x + w * .07, y1 - h * .28, z1], [x + w * .07, y1, z1], [x - w * .07, y1, z1]],
                  shade(col, 1.15), 0, op=.9)
    if label:
        s += face(cam, [[x0 + w * .12, y + h * .2, z1], [x0 + w * .42, y + h * .2, z1], [x0 + w * .42, y + h * .5, z1], [x0 + w * .12, y + h * .5, z1]],
                  label, 1.2)
    return s


# ── light, atmosphere, texture ──────────────────────────────────────────────────────────────────────────────────────
def defs_common(sid: str) -> str:
    """paper grain, hatching and blur filters, namespaced per frame"""
    return (f'<filter id="{sid}-grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" '
            f'numOctaves="2" seed="7" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .12  0 0 0 0 .1  0 0 0 0 .08  0 0 0 .55 -.18"/></filter>'
            f'<filter id="{sid}-mottle" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".008 .012" '
            f'numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .2  0 0 0 0 .16  0 0 0 0 .12  0 0 0 .5 -.12"/></filter>'
            f'<pattern id="{sid}-hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">'
            f'<line x1="0" y1="0" x2="0" y2="9" stroke="{INK}" stroke-width="1.6" opacity=".55"/></pattern>'
            f'<pattern id="{sid}-hatch2" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(-52)">'
            f'<line x1="0" y1="0" x2="0" y2="7" stroke="{INK}" stroke-width="1.4" opacity=".5"/></pattern>'
            f'<filter id="{sid}-soft"><feGaussianBlur stdDeviation="14"/></filter>'
            f'<filter id="{sid}-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>')


def radial(gid: str, col: str, a: float = 1.0, stops=((0, 1), (.45, .45), (1, 0))) -> str:
    s = "".join(f'<stop offset="{o}" stop-color="{col}" stop-opacity="{a * v:.3f}"/>' for o, v in stops)
    return f'<radialGradient id="{gid}">{s}</radialGradient>'


def linear(gid: str, stops, x1=0, y1=0, x2=0, y2=1) -> str:
    s = "".join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<linearGradient id="{gid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def pool(cx, cy, rx, ry, gid, op=1.0, blend="screen") -> str:
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="url(#{gid})" opacity="{op}" style="mix-blend-mode:{blend}"/>'


def shaft(P, gid, op=.5) -> str:
    """a volumetric light shaft (window to floor), screened over the scene"""
    return f'<polygon points="{pts(P)}" fill="url(#{gid})" opacity="{op}" style="mix-blend-mode:screen"/>'


def grain_overlay(sid: str, op: float = .55) -> str:
    """paper grain and a faint mottle over the whole frame (the illustration's 'paper')"""
    return (f'<svg class="full" viewBox="0 0 1920 1080" style="mix-blend-mode:multiply;opacity:{op}">'
            f'<rect width="1920" height="1080" filter="url(#{sid}-mottle)"/><rect width="1920" height="1080" filter="url(#{sid}-grain)"/></svg>')


def dust(sid: str, box_, n: int = 60, seed: int = 3, col="#fff3d6") -> tuple[str, str]:
    """floating dust motes in a light volume: markup + a deterministic drift tween"""
    import random
    r = random.Random(seed)
    x0, y0, x1, y1 = box_
    dots = "".join(f'<circle cx="{f(r.uniform(x0, x1))}" cy="{f(r.uniform(y0, y1))}" r="{f(r.uniform(1.2, 3.4))}" fill="{col}" '
                   f'opacity="{r.uniform(.25, .8):.2f}"/>' for _ in range(n))
    return f'<g id="{sid}-dust" style="mix-blend-mode:screen">{dots}</g>', sid + "-dust"


def svg(inner: str, extra: str = "", vid: str = "") -> str:
    i = f' id="{vid}"' if vid else ""
    return f'<svg class="full"{i} viewBox="0 0 1920 1080" overflow="visible" {extra}>{inner}</svg>'


def ellipse_shadow(cx, cy, rx, ry, op=.35) -> str:
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="#1a1420" opacity="{op}" style="mix-blend-mode:multiply"/>'


def crt(x, y, w, h, screen_svg: str, body="#d9d2c0", sw=3.0, glow=None, tilt=0) -> str:
    """a late-1990s CRT monitor (front view, slight depth) with a screen drawn in its own coordinates (0..1 of the glass)"""
    d = h * .18
    s = (f'<g transform="translate({f(x)},{f(y)}) rotate({tilt})">'
         f'<path d="M{f(w * .12)} {f(h)} L{f(w * .2)} {f(h + d)} L{f(w * .8)} {f(h + d)} L{f(w * .88)} {f(h)} Z" fill="{shade(body, .7)}" stroke="{INK}" stroke-width="{sw}"/>'
         f'<rect x="{f(w * .3)}" y="{f(h + d)}" width="{f(w * .4)}" height="{f(h * .07)}" fill="{shade(body, .8)}" stroke="{INK}" stroke-width="{sw}"/>'
         f'<rect x="0" y="0" width="{f(w)}" height="{f(h)}" rx="{f(w * .05)}" fill="{body}" stroke="{INK}" stroke-width="{sw}"/>'
         f'<rect x="{f(w * .08)}" y="{f(h * .08)}" width="{f(w * .84)}" height="{f(h * .74)}" rx="{f(w * .04)}" fill="#0f1a16" stroke="{INK}" stroke-width="{sw * .7}"/>'
         f'<svg x="{f(w * .1)}" y="{f(h * .1)}" width="{f(w * .8)}" height="{f(h * .7)}" viewBox="0 0 100 70" preserveAspectRatio="none">{screen_svg}</svg>'
         f'<rect x="{f(w * .08)}" y="{f(h * .08)}" width="{f(w * .84)}" height="{f(h * .3)}" rx="{f(w * .04)}" fill="#ffffff" opacity=".07"/>'
         f'<circle cx="{f(w * .86)}" cy="{f(h * .9)}" r="{f(h * .025)}" fill="#7ad08a"/>'
         + (f'<ellipse cx="{f(w / 2)}" cy="{f(h * .45)}" rx="{f(w * .9)}" ry="{f(h * .8)}" fill="{glow}" opacity=".18" style="mix-blend-mode:screen" filter="url(#glowblur)"/>' if glow else "")
         + '</g>')
    return s


def chart_up(col="#5fe08a", seed=1, rise=True) -> str:
    """a small rising (or falling) price chart for a CRT screen, in 100x70 screen units"""
    import random
    r = random.Random(seed)
    P, y = [], 52 if rise else 14
    for i in range(21):
        P.append((4 + i * 4.6, y))
        y += (-r.uniform(.4, 3.4) if rise else r.uniform(.4, 3.6)) + r.uniform(-1.4, 1.4)
        y = max(6, min(64, y))
    grid = "".join(f'<line x1="2" y1="{g}" x2="98" y2="{g}" stroke="{col}" stroke-width=".4" opacity=".3"/>' for g in (15, 30, 45, 60))
    ln = " ".join(f"{x:.1f},{y:.1f}" for x, y in P)
    area = f"4,66 {ln} {P[-1][0]:.1f},66"
    return (grid + f'<polygon points="{area}" fill="{col}" opacity=".18"/>'
            f'<polyline points="{ln}" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round"/>')


def on_plane(cam, origin, ux, uy, w: float, h: float, inner: str, vw: float, vh: float) -> str:
    """draw `inner` (authored in a vw x vh box, y down) onto a world rectangle: origin = top-left corner, ux/uy = unit
    world directions of its width and height (downwards). Affine fit from three projected corners: exact for planes
    that are small or nearly frontal, which is how signs, boards and screens are used here."""
    o = cam.project(origin)
    a = cam.project([origin[i] + ux[i] * w for i in range(3)])
    b = cam.project([origin[i] + uy[i] * h for i in range(3)])
    if o is None or a is None or b is None:
        return ""                  # behind the camera: not in this view
    m = [(a[0] - o[0]) / vw, (a[1] - o[1]) / vw, (b[0] - o[0]) / vh, (b[1] - o[1]) / vh, o[0], o[1]]
    return f'<g transform="matrix({",".join(f"{v:.5f}" for v in m)})">{inner}</g>'
