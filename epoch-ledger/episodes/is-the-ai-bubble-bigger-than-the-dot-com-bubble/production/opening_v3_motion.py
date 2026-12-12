"""Opening v3, the two compositions revised after review (2026-12-03): the industries AI is expected to transform
(s02e) and the AI campus in the closing question (s02g). Every element moves on the GSAP timeline `tl`, so a seek
to any frame renders the same picture. Original implementation."""
from __future__ import annotations

import json
import math

GOLD, CORAL, CREAM, TEAL = "#e8b64c", "#ff7a5c", "#f3ead8", "#3fe0c0"


def js(d: dict) -> str:
    return json.dumps(d)


def loop(sel: str, frm: dict, to: dict, start: float, end: float, period: float, yoyo: bool = False, ease: str = "none") -> str:
    """a repeating motion from `start` to the end of the shot (a whole number of cycles, so seeking is exact)"""
    n = max(0, int((end - start) / period))
    to = dict(to, duration=period, repeat=n, yoyo=yoyo, ease=ease, immediateRender=False)
    return f"tl.fromTo('{sel}', {js(frm)}, {js(to)}, {start:.3f});"


def once(sel: str, frm: dict, to: dict, at: float, a: float, dur: float = .4, ease: str = "power2.out") -> str:
    to = dict(to, duration=dur, ease=ease, immediateRender=False)
    return f"tl.set('{sel}', {js(frm)}, {a:.3f}); tl.fromTo('{sel}', {js(frm)}, {js(to)}, {at:.3f});"


# ═══ s02e · ten industries, each a small machine at work (an expectation, not a result) ═══════════════════════════
# viewBox 0 0 208 140 each; `act` is when the AI pulse reaches the tile, `end` the end of the shot
def v_health(p, act, a, end):
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#0c1824" stroke="#2c4a64" stroke-width="2"/>'
           f'<ellipse cx="80" cy="72" rx="27" ry="44" fill="none" stroke="#8fb8d8" stroke-width="3"/>'
           f'<ellipse cx="128" cy="72" rx="27" ry="44" fill="none" stroke="#8fb8d8" stroke-width="3"/>'
           f'<path d="M104 26 V118" stroke="#5f84a2" stroke-width="3"/>'
           + "".join(f'<path d="M{66 + 0 * i} {44 + i * 16} Q104 {38 + i * 16} 142 {44 + i * 16}" fill="none" stroke="#3f6280" stroke-width="2"/>' for i in range(4))
           + f'<rect id="{p}-sc" x="14" y="14" width="180" height="4" fill="{TEAL}"/>'
           f'<circle id="{p}-f" cx="138" cy="90" r="11" fill="none" stroke="{CORAL}" stroke-width="4"/>')
    return svg, [loop(f"#{p}-sc", {"y": 0}, {"y": 108}, act, end, 1.0, True, "sine.inOut"),
                 once(f"#{p}-f", {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "transformOrigin": "50% 50%"}, act + .55, a, .35, "back.out(3)")]


def v_finance(p, act, a, end):
    rows = "".join(f'<rect x="20" y="{22 + i * 22}" width="{70 + (i * 37) % 40}" height="9" rx="3" fill="#56607a"/>'
                   f'<rect x="{150 - (i * 13) % 20}" y="{22 + i * 22}" width="{40 + (i * 13) % 20}" height="9" rx="3" fill="#7d879c"/>' for i in range(5))
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#131a26" stroke="#2c3a54" stroke-width="2"/>'
           f'<rect id="{p}-hl" x="12" y="60" width="184" height="24" rx="4" fill="{CORAL}" opacity="0"/>' + rows
           + f'<text id="{p}-fl" x="184" y="78" font-family="Inter" font-weight="800" font-size="22" fill="#fff" text-anchor="middle" opacity="0">!</text>'
           f'<rect id="{p}-sc" x="12" y="14" width="184" height="3" fill="{TEAL}"/>')
    return svg, [loop(f"#{p}-sc", {"y": 0}, {"y": 112}, act, end, 1.3),
                 once(f"#{p}-hl", {"opacity": 0}, {"opacity": .55}, act + .55, a, .2),
                 once(f"#{p}-fl", {"opacity": 0}, {"opacity": 1}, act + .6, a, .2)]


def v_manufacturing(p, act, a, end):
    boxes = "".join(f'<rect x="{-30 + i * 50}" y="96" width="18" height="16" rx="2" fill="#c9a35a"/>' for i in range(6))
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#141922" stroke="#2c3442" stroke-width="2"/>'
           f'<clipPath id="{p}-c"><rect x="8" y="6" width="192" height="128" rx="8"/></clipPath>'
           f'<g clip-path="url(#{p}-c)"><g id="{p}-bx">{boxes}</g></g>'
           f'<rect x="10" y="112" width="188" height="9" fill="#3a4254"/>'
           + "".join(f'<circle cx="{20 + i * 24}" cy="125" r="4" fill="#59627a"/>' for i in range(8))
           + f'<rect x="34" y="66" width="28" height="12" fill="#59627a"/>'
           f'<g id="{p}-arm"><path d="M48 66 L48 34 L92 28" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
           f'<circle cx="48" cy="34" r="6" fill="#20262f" stroke="{GOLD}" stroke-width="3"/><path d="M92 28 V48 M84 48 H100" stroke="#cfd6e2" stroke-width="4"/></g>')
    return svg, [loop(f"#{p}-bx", {"x": 0}, {"x": 50}, act, end, .7),
                 loop(f"#{p}-arm", {"rotation": -8, "svgOrigin": "48 66"}, {"rotation": 22, "svgOrigin": "48 66"}, act, end, .7, True, "sine.inOut")]


def v_transport(p, act, a, end):
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#121a22" stroke="#2c3a48" stroke-width="2"/>'
           f'<path d="M8 40 H200 M8 100 H200 M60 6 V134 M150 6 V134" stroke="#2f3b4c" stroke-width="10"/>'
           f'<polyline id="{p}-rt" points="20,100 60,100 60,40 190,40" pathLength="1" fill="none" stroke="{TEAL}" stroke-width="4" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<circle cx="190" cy="40" r="6" fill="{GOLD}"/><rect id="{p}-tk" x="12" y="94" width="18" height="12" rx="2" fill="{CREAM}"/>')
    out = [once(f"#{p}-rt", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, act, a, .45, "power1.inOut"),
           f"tl.set('#{p}-tk', {{ x: 0, y: 0 }}, {a:.3f});"]
    P, c = 1.6, 0
    while act + .3 + c * P + P <= end + P:
        t = act + .3 + c * P
        out.append(f"tl.set('#{p}-tk', {{ x: 0, y: 0 }}, {t:.3f}); tl.to('#{p}-tk', {{ x: 40, duration: .3, ease: 'none' }}, {t:.3f});"
                   f" tl.to('#{p}-tk', {{ y: -60, duration: .4, ease: 'none' }}, {t + .3:.3f}); tl.to('#{p}-tk', {{ x: 170, duration: .7, ease: 'none' }}, {t + .7:.3f});")
        c += 1
    return svg, out


def v_retail(p, act, a, end):
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#16151d" stroke="#33303e" stroke-width="2"/>'
           + "".join(f'<rect x="16" y="{40 + i * 34}" width="80" height="4" fill="#5a5468"/>' for i in range(3))
           + "".join(f'<rect x="{20 + j * 22}" y="{24 + i * 34}" width="16" height="16" rx="2" fill="#8a7a5a"/>' for i in range(3) for j in range(3) if (i, j) != (0, 1))
           + f'<g id="{p}-van"><rect x="118" y="84" width="52" height="32" rx="3" fill="#d8dde6"/><path d="M170 92 h16 l8 12 v12 h-24z" fill="#aeb7c6"/>'
           f'<circle cx="132" cy="120" r="7" fill="#20232b"/><circle cx="180" cy="120" r="7" fill="#20232b"/></g>'
           f'<rect id="{p}-pk" x="42" y="24" width="16" height="16" rx="2" fill="{GOLD}"/>')
    out = [f"tl.set('#{p}-pk', {{ x: 0, y: 0, opacity: 1 }}, {a:.3f}); tl.set('#{p}-van', {{ x: 0, opacity: 1 }}, {a:.3f});"]
    P, c = 1.7, 0
    while act + c * P < end:
        t = act + c * P
        out.append(f"tl.set('#{p}-pk', {{ x: 0, y: 0, opacity: 1 }}, {t:.3f}); tl.set('#{p}-van', {{ x: 0, opacity: 1 }}, {t:.3f});"
                   f" tl.to('#{p}-pk', {{ x: 94, y: 70, duration: .55, ease: 'power2.inOut' }}, {t:.3f}); tl.set('#{p}-pk', {{ opacity: 0 }}, {t + .58:.3f});"
                   f" tl.to('#{p}-van', {{ x: 90, opacity: 0, duration: .7, ease: 'power2.in' }}, {t + .7:.3f});")
        c += 1
    return svg, out


def v_energy(p, act, a, end):
    houses = "".join(f'<path d="M{x - 13} {104} L{x} {90} L{x + 13} {104} V124 H{x - 13}Z" fill="#2a3040" stroke="#4a5266" stroke-width="2"/>'
                     f'<rect id="{p}-w{i}" x="{x - 5}" y="108" width="10" height="9" fill="{GOLD}" opacity=".12"/>' for i, x in enumerate((120, 152, 184)))
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#10161f" stroke="#2a3444" stroke-width="2"/>'
           f'<path d="M44 128 L48 52 L52 128Z" fill="#b8c2d2"/>'
           f'<g id="{p}-bl">' + "".join(f'<path d="M48 50 L48 16" stroke="{CREAM}" stroke-width="5" stroke-linecap="round" transform="rotate({k * 120} 48 50)"/>' for k in range(3))
           + f'<circle cx="48" cy="50" r="5" fill="#8a93a6"/></g>'
           f'<path d="M52 80 H184 M120 80 V90 M152 80 V90 M184 80 V90" stroke="#5a6478" stroke-width="3" fill="none"/>' + houses
           + f'<circle id="{p}-ep" cx="56" cy="80" r="5" fill="{GOLD}"/>')
    return svg, [loop(f"#{p}-bl", {"rotation": 0, "svgOrigin": "48 50"}, {"rotation": 120, "svgOrigin": "48 50"}, a, end, .9),
                 loop(f"#{p}-ep", {"attr": {"cx": 56}}, {"attr": {"cx": 184}}, act, end, .6),
                 *[once(f"#{p}-w{i}", {"opacity": .12}, {"opacity": 1}, act + .2 + i * .2, a, .15) for i in range(3)]]


def v_media(p, act, a, end):
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#151320" stroke="#332e48" stroke-width="2"/>'
           f'<rect x="20" y="16" width="168" height="66" rx="4" fill="#2a2440"/><path d="M96 34 L120 49 L96 64Z" fill="{CREAM}"/>'
           + "".join(f'<rect id="{p}-m{i}" x="20" y="{92 + i * 13}" width="{(168, 120, 146)[i]}" height="7" rx="3" fill="{(GOLD, "#a99cd6", "#a99cd6")[i]}"/>' for i in range(3)))
    out = [f"tl.set('#{p}-m0, #{p}-m1, #{p}-m2', {{ scaleX: 0, transformOrigin: '0% 50%' }}, {a:.3f});"]
    P, c = 1.5, 0
    while act + c * P < end:
        t = act + c * P
        out.append(f"tl.set('#{p}-m0, #{p}-m1, #{p}-m2', {{ scaleX: 0 }}, {t:.3f});"
                   + "".join(f" tl.to('#{p}-m{i}', {{ scaleX: 1, duration: .35, ease: 'none' }}, {t + i * .38:.3f});" for i in range(3)))
        c += 1
    return svg, out


def v_education(p, act, a, end):
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#121a1c" stroke="#2c4044" stroke-width="2"/>'
           f'<rect x="22" y="14" width="112" height="104" rx="4" fill="#e9e4d6"/>'
           + "".join(f'<path d="M32 {32 + i * 22} h{60 + (i * 23) % 30}" stroke="#5a5a64" stroke-width="4" stroke-linecap="round"/>' for i in range(4))
           + "".join(f'<path id="{p}-k{i}" d="M{106} {28 + i * 22} l5 6 l10 -12" pathLength="1" fill="none" stroke="#1e9e62" stroke-width="4" stroke-dasharray="1 1" stroke-dashoffset="1"/>' for i in range(4))
           + f'<rect x="146" y="20" width="14" height="96" rx="7" fill="#26343a"/><rect id="{p}-pb" x="146" y="20" width="14" height="96" rx="7" fill="{TEAL}"/>')
    return svg, [*[once(f"#{p}-k{i}", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, act + .15 + i * .35, a, .25) for i in range(4)],
                 once(f"#{p}-pb", {"scaleY": 0, "transformOrigin": "50% 100%"}, {"scaleY": 1, "transformOrigin": "50% 100%"}, act + .1, a, 1.5, "power1.inOut")]


def v_law(p, act, a, end):
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#17151a" stroke="#3a3440" stroke-width="2"/>'
           f'<rect x="62" y="18" width="96" height="112" fill="#bcb6a8"/><rect x="52" y="12" width="100" height="116" fill="#efe9dc"/>'
           + "".join(f'<rect id="{p}-h{i}" x="58" y="{29 + i * 30}" width="86" height="14" fill="#ffe14a" opacity=".6"/>' for i in range(3))
           + "".join(f'<path d="M62 {36 + i * 15} h{78 - (i * 17) % 26}" stroke="#55505e" stroke-width="3"/>' for i in range(6)))
    out = [f"tl.set('#{p}-h0, #{p}-h1, #{p}-h2', {{ scaleX: 0, transformOrigin: '0% 50%' }}, {a:.3f});"]
    P, c = 1.5, 0
    while act + c * P < end:
        t = act + c * P
        out.append(f"tl.set('#{p}-h0, #{p}-h1, #{p}-h2', {{ scaleX: 0 }}, {t:.3f});"
                   + "".join(f" tl.to('#{p}-h{i}', {{ scaleX: 1, duration: .3, ease: 'power1.inOut' }}, {t + i * .38:.3f});" for i in range(3)))
        c += 1
    return svg, out


def v_farming(p, act, a, end):
    rows = "".join(f'<path d="M{18 + i * 30} 128 L{36 + i * 30} 60 L{48 + i * 30} 60 L{30 + i * 30} 128Z" fill="#5c4630"/>'
                   f'<path id="{p}-g{i}" d="M{18 + i * 30} 128 L{36 + i * 30} 60 L{48 + i * 30} 60 L{30 + i * 30} 128Z" fill="#4caa58" opacity="0"/>' for i in range(6))
    svg = (f'<rect x="8" y="6" width="192" height="128" rx="8" fill="#141a14" stroke="#2c3a2c" stroke-width="2"/>' + rows
           + f'<g id="{p}-dr"><rect x="14" y="30" width="22" height="8" rx="3" fill="{CREAM}"/>'
           f'<path d="M10 28 h10 M30 28 h10" stroke="#9fa8b8" stroke-width="3"/><path d="M25 38 V44" stroke="{TEAL}" stroke-width="2"/></g>')
    out = [once(f"#{p}-dr", {"x": 0}, {"x": 160}, act, a, 1.6, "none")]
    for i in range(6):
        out.append(once(f"#{p}-g{i}", {"opacity": 0}, {"opacity": 1}, act + (i * 30 + 12) / 160 * 1.6, a, .25))
    return svg, out


VIGNETTES = [("Health care", v_health), ("Finance", v_finance), ("Manufacturing", v_manufacturing), ("Transport", v_transport),
             ("Retail", v_retail), ("Energy", v_energy), ("Media", v_media), ("Education", v_education), ("Law", v_law), ("Farming", v_farming)]


def industries(sid: str, a: float, b: float, t_show: float, t0: float, t1: float, left: int = 700, top: int = 420):
    """a pulse leaves an AI chip and runs along a circuit trace between two rows of industries; each comes alive as
    the pulse reaches it (t0 → t1). Returns html, js."""
    W_, G, TW, TH, LAB = 1120, 18, 208, 140, 34
    row2 = top + TH + LAB + 44
    bus = top + TH + LAB + 22
    html, js_ = [], []
    chip = (f'<div id="{sid}-chip" style="position:absolute;left:{left - 92}px;top:{bus - 34}px;width:68px;height:68px;border-radius:8px;background:#1a2030;'
            f'border:3px solid {GOLD};box-shadow:0 0 0 6px rgba(232,182,76,.12);font:800 24px/62px Inter;color:{GOLD};text-align:center">AI</div>')
    html.append(chip)
    html.append(f'<div style="position:absolute;left:{left - 24}px;top:{bus - 2}px;width:{W_ + 24}px;height:4px;background:#3a3420"></div>'
                f'<div id="{sid}-trace" style="position:absolute;left:{left - 24}px;top:{bus - 2}px;width:{W_ + 24}px;height:4px;background:{GOLD};transform-origin:0 50%"></div>'
                f'<div id="{sid}-pulse" style="position:absolute;left:{left - 24 - 14}px;top:{bus - 14}px;width:28px;height:28px;border-radius:50%;'
                f'background:radial-gradient(circle,#fff6d8 0%,{GOLD} 45%,rgba(232,182,76,0) 72%)"></div>')
    js_.append(once(f"#{sid}-trace", {"scaleX": 0}, {"scaleX": 1}, t0, a, t1 - t0, "none"))
    js_.append(once(f"#{sid}-pulse", {"x": 0, "opacity": 0}, {"x": W_ + 24, "opacity": 1}, t0, a, t1 - t0, "none"))
    js_.append(once(f"#{sid}-chip", {"boxShadow": "0 0 0 6px rgba(232,182,76,.12)"}, {"boxShadow": "0 0 0 16px rgba(232,182,76,.0)"}, t0 - .1, a, .5))
    js_.append(once(f"#{sid}-grid", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0}, t_show, a, .5))
    tiles = []
    for k, (name, fn) in enumerate(VIGNETTES):
        r, c = divmod(k, 5)
        x = c * (TW + G)
        y = (top if r == 0 else row2) - top
        act = t0 + (x + TW / 2 + 24) / (W_ + 24) * (t1 - t0)
        p = f"{sid}-v{k}"
        svg, vj = fn(p, act, a, b)
        br = (f'<div id="{p}-br" style="position:absolute;left:{x + TW / 2 - 2}px;top:{(TH + LAB) if r == 0 else -22}px;width:4px;height:22px;background:{GOLD};'
              f'transform-origin:50% {"0%" if r == 0 else "100%"}"></div>')
        tiles.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{TW}px;height:{TH + LAB}px">'
                     f'<svg width="{TW}" height="{TH}" viewBox="0 0 208 140" style="display:block">{svg}</svg>'
                     f'<div style="font:700 24px/{LAB}px Inter;color:{CREAM};text-align:center">{name}</div>'
                     f'<div id="{p}-dim" style="position:absolute;inset:0;background:rgba(9,13,22,.72);border-radius:8px"></div>{br}</div>')
        js_ += vj
        js_.append(once(f"#{p}-dim", {"opacity": 1}, {"opacity": 0}, act, a, .3))
        js_.append(once(f"#{p}-br", {"scaleY": 0}, {"scaleY": 1}, act - .08, a, .12, "none"))
    html.append(f'<div id="{sid}-grid" style="position:absolute;left:{left}px;top:{top}px;width:{W_}px;height:{row2 - top + TH + LAB}px">{"".join(tiles)}</div>')
    return "".join(html), js_


# ═══ s02g · an AI campus at work: power in, heat out, and one more hall going up ════════════════════════════════════
S_, OX, OY = 21.0, 250.0, 170.0
C30, S30 = math.cos(math.pi / 6), .5


def P(x, y, z=0.0):
    return OX + (x - y) * C30 * S_, OY + (x + y) * S30 * S_ - z * S_


def pts(*xyz):
    return " ".join(f"{u:.1f},{v:.1f}" for u, v in (P(*q) for q in xyz))


def box(x, y, w, d, h, top, left, right, extra="", z0=0.0):
    return (f'<polygon points="{pts((x, y + d, z0), (x + w, y + d, z0), (x + w, y + d, z0 + h), (x, y + d, z0 + h))}" fill="{left}" {extra}/>'
            f'<polygon points="{pts((x + w, y, z0), (x + w, y + d, z0), (x + w, y + d, z0 + h), (x + w, y, z0 + h))}" fill="{right}" {extra}/>'
            f'<polygon points="{pts((x, y, z0 + h), (x + w, y, z0 + h), (x + w, y + d, z0 + h), (x, y + d, z0 + h))}" fill="{top}" {extra}/>')


def campus(sid: str, a: float, b: float, t_build: float):
    """an isometric AI campus (illustrative): power pulses in from a substation, cooling vapour rises from the roofs,
    and on "building" a crane lowers the roof onto a new hall, which then powers up. Returns svg (960×640), js."""
    HW, HD, HH = 8.0, 3.2, 2.2
    halls = [(0, 0), (10, 0), (20, 0), (0, 5.5), (10, 5.5), (20, 5.5)]
    new = (20, 5.5)
    g, js_ = [], []
    g.append(f'<polygon points="{pts((-9, -3), (31, -3), (31, 11), (-9, 11))}" fill="#0f2236" stroke="#1d3a58" stroke-width="2"/>')
    # power: substation → corridor → each row
    g.append(box(-7.5, 1.5, 3, 3, 1.2, "#3a4a5e", "#263244", "#2e3c50"))
    for k in range(4):
        u, v = P(-7 + k * .7, 2.0 + k * .5, 1.2)
        g.append(f'<path d="M{u:.1f} {v:.1f} v-14" stroke="#9fb0c8" stroke-width="2"/>')
    line = [(-4.5, 3, 1.6), (-4.5, 4.6, 1.6), (29, 4.6, 1.6)]
    g.append(f'<polyline points="{pts(*line)}" fill="none" stroke="#c9a35a" stroke-width="3" opacity=".7"/>')
    for i, (hx, hy) in enumerate(halls):
        u, v = P(hx + HW / 2, 4.6, 1.6)
        u2, v2 = P(hx + HW / 2, hy + (HD if hy == 0 else 0), 1.6)
        g.append(f'<path d="M{u:.1f} {v:.1f} L{u2:.1f} {v2:.1f}" stroke="#c9a35a" stroke-width="2" opacity=".6"/>')
    (ua, va), (ub, vb) = P(-4.5, 4.6, 1.6), P(29, 4.6, 1.6)
    for k in range(3):
        pid = f"{sid}-pw{k}"
        g.append(f'<circle id="{pid}" cx="{ua:.1f}" cy="{va:.1f}" r="7" fill="#fff2c4"/>')
        js_.append(f"tl.set('#{pid}', {{ attr: {{ cx: {ua:.1f}, cy: {va:.1f} }}, opacity: 0 }}, {a:.3f});")
        js_.append(loop(f"#{pid}", {"attr": {"cx": ua, "cy": va}, "opacity": 1}, {"attr": {"cx": ub, "cy": vb}, "opacity": 1}, a + .15 + k * .5, b, 1.5))
    # halls, far to near
    for hx, hy in sorted(halls, key=lambda q: q[0] + q[1]):
        hid = f"{sid}-h{int(hx)}_{int(hy * 10)}"
        if (hx, hy) == new:
            g.append(f'<polygon points="{pts((hx, hy), (hx + HW, hy), (hx + HW, hy + HD), (hx, hy + HD))}" fill="#22364c" stroke="#9fd0ff" stroke-width="2" stroke-dasharray="6 5"/>')
            g.append(f'<g id="{hid}-frame" fill="none" stroke="#9fd0ff" stroke-width="3" opacity=".85">'
                     + "".join(f'<polyline points="{pts(*q)}"/>' for q in (
                         [(hx, hy + HD, 0), (hx, hy + HD, HH)], [(hx + HW, hy + HD, 0), (hx + HW, hy + HD, HH)], [(hx + HW, hy, 0), (hx + HW, hy, HH)],
                         [(hx, hy, 0), (hx, hy, HH)], [(hx + HW / 2, hy + HD, 0), (hx + HW / 2, hy + HD, HH)]))
                     + '</g>')
            g.append(f'<g id="{hid}-walls" opacity="0">{box(hx, hy, HW, HD, HH, "#33475f", "#1d2b3d", "#26374c")}</g>')
        else:
            g.append(box(hx, hy, HW, HD, HH, "#33475f", "#1d2b3d", "#26374c"))
        led = f'<polyline id="{hid}-led" points="{pts((hx + .4, hy + HD, HH * .55), (hx + HW - .4, hy + HD, HH * .55))}" stroke="#7fd4ff" stroke-width="3" stroke-dasharray="4 5"'
        g.append(led + (' opacity="0"/>' if (hx, hy) == new else ' opacity=".9"/>'))
        if (hx, hy) != new:
            for j in range(3):
                cx, cy = hx + 1.4 + j * 2.6, hy + HD / 2
                g.append(box(cx - .6, cy - .6, 1.2, 1.2, .5, "#56688a", "#33415a", "#3c4b66", z0=HH))
                u, v = P(cx, cy, HH + .6)
                for m in range(2):
                    vid = f"{hid}-va{j}{m}"
                    g.append(f'<circle id="{vid}" cx="{u:.1f}" cy="{v:.1f}" r="7" fill="#cfe2f5" opacity="0"/>')
                    st = a + ((hx * 7 + hy * 3 + j * 5 + m * 11) % 13) / 13 * 1.4
                    js_.append(loop(f"#{vid}", {"y": 0, "opacity": .55, "scale": .6, "transformOrigin": "50% 50%"},
                                    {"y": -46, "opacity": 0, "scale": 1.6, "transformOrigin": "50% 50%"}, st, b, 1.4, ease="power1.out"))
    # the crane and the roof module of the new hall
    nx, ny = new
    mast = pts((nx + HW + 2.2, ny + 1.6, 0), (nx + HW + 2.2, ny + 1.6, 9.5))
    jib = pts((nx + HW + 3.6, ny + 1.6, 9.5), (nx + 1.0, ny + 1.6, 9.5))
    g.append(f'<polyline points="{mast}" stroke="{GOLD}" stroke-width="6"/><polyline points="{jib}" stroke="{GOLD}" stroke-width="5"/>')
    lift = 4.6 * S_                                 # the module starts 4.6 units above its seat
    hu, hv = P(nx + HW / 2, ny + HD / 2, 9.5)
    _, rv = P(nx + HW / 2, ny + HD / 2, HH)
    g.append(f'<line id="{sid}-cab" x1="{hu:.1f}" y1="{hv:.1f}" x2="{hu:.1f}" y2="{rv - lift:.1f}" stroke="#cfd6e2" stroke-width="2"/>')
    g.append(f'<g id="{sid}-mod"><g transform="translate(0,{-lift:.1f})">{box(nx, ny, HW, HD, .35, "#5a7090", "#2c3c52", "#34465e", z0=HH)}</g></g>')
    js_.append(once(f"#{sid}-mod", {"y": 0}, {"y": lift}, t_build - .2, a, 1.2, "power2.inOut"))
    js_.append(once(f"#{sid}-cab", {"attr": {"y2": rv - lift}}, {"attr": {"y2": rv}}, t_build - .2, a, 1.2, "power2.inOut"))
    hid = f"{sid}-h{int(nx)}_{int(ny * 10)}"
    js_.append(once(f"#{hid}-walls", {"opacity": 0}, {"opacity": 1}, t_build + 1.0, a, .5))
    js_.append(once(f"#{hid}-frame", {"opacity": .85}, {"opacity": 0}, t_build + 1.2, a, .4))
    js_.append(once(f"#{hid}-led", {"opacity": 0}, {"opacity": .95}, t_build + 1.5, a, .25))
    js_.append(once(f"#{sid}-cab", {"opacity": 1}, {"opacity": 0}, t_build + 1.3, a, .3))
    return f'<svg width="960" height="640" viewBox="0 0 960 640" style="position:absolute;left:0;top:60px;overflow:visible">{"".join(g)}</svg>', js_
