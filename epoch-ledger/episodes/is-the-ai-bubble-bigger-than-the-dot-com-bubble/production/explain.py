"""Explanatory motion helpers for the remaining acts (art-direction.md, "Documentary-wide creative and motion standard").

Every helper animates a change as a process on the GSAP timeline `tl` (deterministic seeking):
  draw     a path draws along its own geometry (pathLength 1 + dash offset)
  arrow    an arrow whose shaft extends while its head rides the tip; an optional counter rides with it and counts
  flow     tokens (coins, notes, packets) travel a visible path from giver to receiver, one after another
  write    text writes on left to right (width sweep inside an overflow-hidden box)
  sweep    a highlighter stroke sweeps across a line of text
Original implementation.
"""
from __future__ import annotations

import json


def js(o) -> str:
    return json.dumps(o)


def path(idd: str, d: str, col: str, w: float = 5, extra: str = "") -> str:
    """an SVG path ready for draw(): hidden until drawn"""
    return (f'<path id="{idd}" pathLength="1" d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" '
            f'stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0" {extra}/>')


def draw(sel: str, at: float, a: float, dur: float, ease: str = "none", to: float = 0.0) -> str:
    """draw a path() from nothing (set at the shot start) to `to` (0 = complete). Tweens the attribute, not the CSS
    property: GSAP rounds CSS pixel values, which would make a pathLength-1 dash jump from 1 to 0 in one frame.
    The path is hidden until its draw starts (a round line cap would otherwise show a dot at its start)."""
    return (f"tl.set('{sel}', {{ attr: {{ 'stroke-dashoffset': 1 }}, opacity: 0 }}, {a:.3f}); tl.set('{sel}', {{ opacity: 1 }}, {at:.3f});"
            f" tl.fromTo('{sel}', {{ attr: {{ 'stroke-dashoffset': 1 }} }}, {{ attr: {{ 'stroke-dashoffset': {to} }}, duration: {dur:.3f}, ease: '{ease}', immediateRender: false }}, {at:.3f});")


def draw_more(sel: str, at: float, dur: float, to: float = 0.0, ease: str = "none") -> str:
    """continue drawing a partly drawn path"""
    return f"tl.to('{sel}', {{ attr: {{ 'stroke-dashoffset': {to} }}, duration: {dur:.3f}, ease: '{ease}' }}, {at:.3f});"


def arrow(idd: str, x0: float, y0: float, x1: float, y1: float, col: str, w: float = 8, head: float = 22) -> str:
    """SVG for an arrow from (x0, y0) to (x1, y1): shaft + head (a group positioned at the tip by arrow_grow)"""
    import math
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return (f'<g id="{idd}" opacity="0"><line id="{idd}-s" x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<g id="{idd}-h" transform="translate({x0},{y0}) rotate({ang:.2f})"><path d="M{-head},{-head * .6} L0,0 L{-head},{head * .6}" fill="none" '
            f'stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></g></g>')


def arrow_grow(idd: str, x0: float, y0: float, x1: float, y1: float, at: float, a: float, dur: float, ease: str = "power2.inOut",
               ride: str | None = None, ride_dx: float = 0, ride_dy: float = 0, count: tuple | None = None) -> str:
    """grow arrow() from its origin to its tip; `ride` (an element id, absolutely positioned in the 1920×1080 frame)
    rides the tip; `count` = (element id, v0, v1, JS format expression of v) counts in step with the growth"""
    import math
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    upd = [f"const u = o.u, x = {x0} + ({x1 - x0}) * u, y = {y0} + ({y1 - y0}) * u;",
           f"s.setAttribute('x2', x); s.setAttribute('y2', y); h.setAttribute('transform', 'translate(' + x + ',' + y + ') rotate({ang:.2f})');"]
    if ride:
        upd.append(f"r.style.left = (x + {ride_dx}) + 'px'; r.style.top = (y + {ride_dy}) + 'px';")
    if count:
        cid, v0, v1, fmt = count
        upd.append(f"{{ const v = {v0} + ({v1 - v0}) * u; c.textContent = {fmt}; }}")
    return (f"(() => {{ const g = document.getElementById('{idd}'), s = document.getElementById('{idd}-s'), h = document.getElementById('{idd}-h'),"
            f" r = {f'document.getElementById({js(ride)})' if ride else 'null'}, c = {f'document.getElementById({js(count[0])})' if count else 'null'}, o = {{ u: 0 }};"
            f" const f = () => {{ {' '.join(upd)} }};"
            f" tl.set(g, {{ opacity: 0 }}, {a:.3f}); tl.set(g, {{ opacity: 1 }}, {at:.3f});"
            f" tl.fromTo(o, {{ u: 0 }}, {{ u: 1, duration: {dur:.3f}, ease: '{ease}', immediateRender: false, onUpdate: f }}, {at:.3f}); }})();")


def flow(sid: str, idd: str, d: str, n: int, token: str, at: float, a: float, every: float, dur: float, ease: str = "power1.inOut",
         keep: bool = False) -> tuple[str, str]:
    """n tokens travel the SVG path d, one every `every` s, each taking `dur` s; returns (svg, js).
    `token` is SVG markup centred on (0, 0). With keep=True a token stays at the destination."""
    svg = (f'<path id="{idd}-p" d="{d}" fill="none" stroke="none"/>'
           + "".join(f'<g class="{idd}-t" id="{idd}-t{k}" opacity="0">{token}</g>' for k in range(n)))
    total = (n - 1) * every + dur
    jsx = (f"(() => {{ const P = document.getElementById('{idd}-p'), L = P.getTotalLength(), T = [...document.querySelectorAll('#{sid} .{idd}-t')], o = {{ t: 0 }};"
           f" const e = gsap.parseEase('{ease}');"
           f" const f = () => {{ T.forEach((g, k) => {{ let p = (o.t - k * {every}) / {dur}; const on = p > 0 && (p < 1 || {str(keep).lower()});"
           f" p = Math.max(0, Math.min(1, p)); const q = P.getPointAtLength(e(p) * L); g.setAttribute('transform', 'translate(' + q.x + ',' + q.y + ')');"
           f" g.setAttribute('opacity', on ? 1 : 0); }}); }};"
           f" tl.set(o, {{ t: 0, onUpdate: f }}, {a:.3f});"
           f" tl.fromTo(o, {{ t: 0 }}, {{ t: {total:.3f}, duration: {total:.3f}, ease: 'none', immediateRender: false, onUpdate: f }}, {at:.3f});"
           + ("" if keep else f" tl.set(T, {{ attr: {{ opacity: 0 }} }}, {at + total + .02:.3f});") + " })();")
    return svg, jsx


def write(sel: str, width: float, at: float, a: float, dur: float, ease: str = "none") -> str:
    """write on left to right: the element needs overflow:hidden; white-space:nowrap (its full width is `width`)"""
    return (f"tl.set('{sel}', {{ width: 0 }}, {a:.3f});"
            f" tl.fromTo('{sel}', {{ width: 0 }}, {{ width: {width}, duration: {dur:.3f}, ease: '{ease}', immediateRender: false }}, {at:.3f});")


def sweep(sel: str, at: float, a: float, dur: float = .45) -> str:
    """a highlighter stroke (an absolutely positioned element with transform-origin left) sweeps across"""
    return (f"tl.set('{sel}', {{ scaleX: 0, transformOrigin: '0% 50%' }}, {a:.3f});"
            f" tl.fromTo('{sel}', {{ scaleX: 0 }}, {{ scaleX: 1, duration: {dur:.3f}, ease: 'power1.inOut', immediateRender: false }}, {at:.3f});")


def ride(path_id: str, dot_id: str, at: float, a: float, dur: float, ease: str = "none", attr: bool = True,
         dx: float = 0, dy: float = 0) -> str:
    """a marker rides along a path as it draws (same timing and ease as draw()): an SVG circle (attr=True, cx/cy)
    or an absolutely positioned element (attr=False, left/top + dx/dy). Measures a copy without pathLength."""
    set_ = ("d.setAttribute('cx', q.x); d.setAttribute('cy', q.y);" if attr
            else f"d.style.left = (q.x + {dx}) + 'px'; d.style.top = (q.y + {dy}) + 'px';")
    return (f"(() => {{ const P = document.getElementById('{path_id}'), d = document.getElementById('{dot_id}'),"
            f" M = document.createElementNS('http://www.w3.org/2000/svg', 'path'); M.setAttribute('d', P.getAttribute('d'));"
            f" M.setAttribute('fill', 'none'); M.setAttribute('stroke', 'none'); P.parentNode.appendChild(M);"
            f" const L = M.getTotalLength(), o = {{ u: 0 }}, f = () => {{ const q = M.getPointAtLength(o.u * L); {set_} }};"
            f" tl.fromTo(o, {{ u: 0 }}, {{ u: 1, duration: {dur:.3f}, ease: '{ease}', immediateRender: false, onUpdate: f }}, {at:.3f}); }})();")


def trace(idd: str, pts: list, at: float, dur: float, ease: str = "none", on: str = "") -> str:
    """draw a data line point by point: path `idd` gets the points pts[0..k] (+ the interpolated next point) as the
    tween runs, so the line is drawn along its data; `on` is JS run each update with x, y, v (the leading point)
    and u (0..1). The path's static d should be just its first point. pts = [[x, y, v], …]"""
    return (f"(() => {{ const P = {js(pts)}, N = P.length - 1, el = document.getElementById('{idd}'), o = {{ u: 0 }};"
            f" const f = () => {{ const u = o.u, r = u * N, k = Math.min(N - 1, Math.floor(r)), w = r - k;"
            f" let d = 'M' + P[0][0] + ',' + P[0][1]; for (let i = 1; i <= k; i++) d += 'L' + P[i][0] + ',' + P[i][1];"
            f" const x = P[k][0] + (P[k + 1][0] - P[k][0]) * w, y = P[k][1] + (P[k + 1][1] - P[k][1]) * w, v = P[k][2] + (P[k + 1][2] - P[k][2]) * w;"
            f" d += 'L' + x.toFixed(1) + ',' + y.toFixed(1); el.setAttribute('d', d); {on} }};"
            f" tl.fromTo(o, {{ u: 0 }}, {{ u: 1, duration: {dur:.3f}, ease: '{ease}', immediateRender: false, onUpdate: f }}, {at:.3f}); }})();")


def type_on(el_id: str, text: str, at: float, dur: float) -> str:
    """type text character by character into an element that starts empty"""
    return (f"(() => {{ const T = {js(text)}, el = document.getElementById('{el_id}'), o = {{ n: 0 }};"
            f" tl.fromTo(o, {{ n: 0 }}, {{ n: T.length, duration: {dur:.3f}, ease: 'none', immediateRender: false,"
            f" onUpdate: () => {{ el.textContent = T.slice(0, Math.round(o.n)); }} }}, {at:.3f}); }})();")
