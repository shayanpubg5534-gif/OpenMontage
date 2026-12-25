"""Act 3: q14–q18 (≈ 695 s → 1099 s), the growing role of debt and "is it bigger?", in the editorial direction of
Acts 1–2 (no characters). Standard: art-direction.md items 1–22 (craftsmanship, one identity per entity, foreground
lighting on navy, MW/MWh-style unit care, meaningful motion).

  q14 · financing the build
    s14a  "Another important development…being financed."                       the build-out, and where its money comes from
    s14b  "Imagine…$10B operating cash flow…$6B…$4B…free cash flow."             a lit cash-flow bridge beside an illustrated company
    s14c  "…requirements rise to $14B…free cash flow becomes negative."          the capital bar grows through zero
    s14d  "…cash reserves, sell assets, raise equity or borrow…"                 four illustrated sources fill the gap
    s14e  "By 2026…ECB…negative for most large American cloud companies."        the ECB sentence; the cloud company's gauge below zero
    s14f  "…IMF…share of investment-grade bond issuance…<1%…10%."                two 100-tile waffles, 2024 and 2026 (DATA)
  q15 · debt and shares
    s15a  "…debt creates obligations…Lenders…Interest payments…"                 payments keep leaving while demand falls
    s15b  "Shares work differently…cannot demand their money back."              the price falls; shareholders lose; no claim
    s15c  "…pension funds and ordinary households…wider economy."                savings fall, spending falls, the shops dim
    s15d  "With debt…defaults…lenders…cut back lending…how losses spread."       default → lender → credit lines cut → ripple
  q16 · commitments that outlast the technology
    s16a  "…long-term financial commitments…technology becomes outdated."        a long loan bar under a chip that ages
    s16b  "Consider a data centre financed with a long-term loan…"               the earned-back meter stops short when newer chips arrive
    s16c  "The technology may have improved…economics…deteriorated."            two lines diverge
    s16d  "…building and power…decades…chips…one to three years…"                lifespans on one ruler (ESTIMATE)
    s16e  "…spread the cost of their servers over six years, up from three…"     the depreciation schedule, the yearly slice halves
    s16f  "But if…obsolete faster…write-downs…debt…still has to be repaid."      value falls early; write-down; the debt runs on
    s16g  "…a fundamental tension…"                                              a fast belt of chip generations tethered to a fixed beam
  q17 · how big, by which measure
    s17a  "The answer depends on how we measure…"                                four measuring instruments, four different readings
    s17b  "…ECB…more than 3%…the internet boom…about 1.1%."                      two lit bars, share of US output a year (ESTIMATE / DATA)
    s17c  "…a projection of a full build-out…not exact…considerably larger…"    the projection marked; the comparison qualified
    s17d  "But larger investment does not…IMF…valuation pressure…eased."        investment ≠ bubble; earnings outgrow prices; the gauge eases
    s17e  "Debt is where the picture changes…shares…unemployment…"              1990s financing; the real unemployment line (FRED)
    s17f  "Today…borrowing…more than $4 trillion…fixed…conditions…"             the balance sheet above the line, hatched commitments below
    s17g  "The last measure…profits not yet earned."                             price against an outline of value
  q18 · the verdict
    s18a  "A railway connecting productive cities…financial disaster."           two railways: busy and paying; costly and empty
    s18b  "So, is the AI bubble bigger…As an investment boom…probably bigger…"  the question; verdict 1
    s18c  "As a bubble in share prices…weaker…real profits."                     verdict 2
    s18d  "As a risk to the financial system, it is different…"                  verdict 3
    s18e  "And whether it is a bubble at all depends on the returns."            the open returns meter
Companies are not named (the narration names none here). Figures come from production/figures.py and the cited
sources (ECB FSR Nov 2026, IMF GFSR Oct 2026, FRED UNRATE). Illustrative values are labelled. Original implementation.
"""
from __future__ import annotations

import csv
import math
import random
from pathlib import Path

import act1 as A1
import act2 as A2
import studio as SD
import editorial_frames as EF
import explain as X
from common import line
from figures import F

W, rev, mv, count, bg, head, grain, js = A1.W, A1.rev, A1.mv, A1.count, A1.bg, A1.head, A1.grain, A1.js
GOLD, CREAM, CORAL, MUTED, BLUE, GREEN, TEAL = A1.GOLD, A1.CREAM, A1.CORAL, A1.MUTED, A1.BLUE, A1.GREEN, A1.TEAL
loop, label, driver, shade, Iso = A1.loop, A2.label, A2.driver, A2.shade, A2.Iso
LIT, COIN, COIN_G, BUNDLE, HATCH, source_card = A2.LIT, A2.COIN, A2.COIN_G, A2.BUNDLE, A2.HATCH, A2.source_card
INTERP = A1._interp_js()
ECB, IMF = "ECB Financial Stability Review, Nov 2026", "IMF Global Financial Stability Report, Oct 2026"
EP = Path(__file__).resolve().parent.parent


def cut(lid, d=.25):
    return round(line(lid)[0] - d, 3)


# ── illustrations ───────────────────────────────────────────────────────────────────────────────────────────────
def fig(name, model=None, hpx=200, **o):
    """a plate rendered sharp enough to be shown hpx tall (1080 space) in the 1440p film"""
    p = SD.get(name, model, **o)
    need = hpx * 1.333 * 1.1 / (p.h * SD.DENSITY)
    if need > 1:
        p = SD.get(name, model, zoom=min(2.0, math.ceil(need * 4) / 4), **o)
    return p


def put(p, cx, by, hpx, idd="", extra=""):
    """a plate as an SVG <image>, bottom-centred on (cx, by), hpx tall"""
    w = p.w * hpx / p.h
    a = f' id="{idd}"' if idd else ""
    return (f'<image{a} href="{p.href}" x="{cx - w / 2:.1f}" y="{by - hpx:.1f}" width="{w:.1f}" height="{hpx:.1f}" '
            f'preserveAspectRatio="none" {extra}/>')


def ill(name, cx, by, hpx, idd="", model=None, extra="", **o):
    return put(fig(name, model, hpx, **o), cx, by, hpx, idd, extra)


def wrap(idd, inner, extra=""):
    """an outer <g> for GSAP moves (never tween x/y on an element carrying its own transform)"""
    return f'<g id="{idd}" {extra}>{inner}</g>'


def stream(idd, d, token, t0, t1, a, b, n=6, period=2.4):
    """a continuous stream: n tokens circulate along path d from t0 to t1 (one deterministic clock)"""
    svg_ = f'<path id="{idd}-p" d="{d}" fill="none" stroke="none"/>' + "".join(f'<g id="{idd}-t{k}" opacity="0">{token}</g>' for k in range(n))
    body = (f"for (let k = 0; k < {n}; k++) {{ const g = G[k]; if (t < {t0:.3f} || t > {t1:.3f}) {{ g.setAttribute('opacity', 0); continue; }}"
            f" const u = (((t - {t0:.3f}) / {period} + k / {n}) % 1 + 1) % 1, p = P.getPointAtLength(u * Lp);"
            f" g.setAttribute('transform', 'translate(' + p.x.toFixed(1) + ',' + p.y.toFixed(1) + ')');"
            f" g.setAttribute('opacity', Math.max(0, Math.min(1, u * 8, (1 - u) * 8, (t - {t0:.3f}) * 3, ({t1:.3f} - t) * 3))); }}")
    pre = f"const P = document.getElementById('{idd}-p'), Lp = P.getTotalLength(), G = [...Array({n}).keys()].map(k => document.getElementById('{idd}-t' + k));"
    return svg_, driver(a, b, body, pre)


def playhead(idd, x0, x1, y0, y1, t0, t1, a, b, col=CREAM):
    """a vertical playhead walking from x0 to x1 between t0 and t1: time passing on a ruler of years"""
    svg_ = (f'<g id="{idd}" opacity="0"><line x1="0" x2="0" y1="{y0}" y2="{y1}" stroke="{col}" stroke-width="3" stroke-dasharray="6 6" opacity=".7"/>'
            f'<path d="M-10,{y1 + 2} l10,-14 l10,14 z" fill="{col}"/></g>')
    body = (f"const u = Math.min(1, Math.max(0, (t - {t0:.3f}) / {t1 - t0:.3f})); g.setAttribute('transform', 'translate(' + ({x0} + u * {x1 - x0}).toFixed(1) + ',0)');"
            f" g.setAttribute('opacity', t < {t0:.3f} ? 0 : Math.min(1, (t - {t0:.3f}) * 3));")
    return svg_, driver(a, b, body, f"const g = document.getElementById('{idd}');")


BOND = ('<g><rect x="-15" y="-11" width="30" height="22" rx="2" fill="#f5ecd6" stroke="#8a6a30" stroke-width="2"/>'
        '<line x1="-9" x2="9" y1="-3" y2="-3" stroke="#a08a60" stroke-width="2"/><line x1="-9" x2="4" y1="4" y2="4" stroke="#a08a60" stroke-width="2"/></g>')


def floor_shadow(cx, by, rx, ry=None, op=.55):
    return f'<ellipse cx="{cx}" cy="{by - 4}" rx="{rx}" ry="{ry or rx * .16:.0f}" fill="#000" opacity="{op}" filter="url(#soft)"/>'


SOFT = '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>'


def svg(inner, defs=""):
    return f'<svg class="full" viewBox="0 0 1920 1080"><defs>{SOFT}{defs}</defs>{inner}</svg>'


# ── lit 3D bars (front, side and top faces; set every frame by BAR) ──────────────────────────────────────────────
BARJS = ("const BAR = (g, y0, y1) => { const x = +g.dataset.x, w = +g.dataset.w, d = +g.dataset.d, t = Math.min(y0, y1), b = Math.max(y0, y1), P = g.children;"
         " P[0].setAttribute('points', x + ',' + t + ' ' + (x + w) + ',' + t + ' ' + (x + w) + ',' + b + ' ' + x + ',' + b);"
         " P[1].setAttribute('points', (x + w) + ',' + t + ' ' + (x + w + d) + ',' + (t - d * .6) + ' ' + (x + w + d) + ',' + (b - d * .6) + ' ' + (x + w) + ',' + b);"
         " P[2].setAttribute('points', x + ',' + t + ' ' + (x + d) + ',' + (t - d * .6) + ' ' + (x + w + d) + ',' + (t - d * .6) + ' ' + (x + w) + ',' + t);"
         " g.setAttribute('opacity', b - t > .5 ? 1 : 0); };")


def bar3(idd, x, w, col, d=18, fill=None):
    f = fill or col
    e = 'stroke="#0a0e16" stroke-width="1.5" stroke-linejoin="round"'
    return (f'<g id="{idd}" data-x="{x}" data-w="{w}" data-d="{d}" opacity="0"><polygon fill="{f}" {e}/><polygon fill="{shade(col, .55)}" {e}/>'
            f'<polygon fill="{shade(col, 1.3)}" {e}/></g>')


def grad(idd, col):
    """a lit front face: brighter at the upper left (the key light), darker at the base"""
    return (f'<linearGradient id="{idd}" x1="0" x2=".35" y1="0" y2="1"><stop offset="0" stop-color="{shade(col, 1.25)}"/>'
            f'<stop offset=".55" stop-color="{col}"/><stop offset="1" stop-color="{shade(col, .72)}"/></linearGradient>')


def hatch(idd, col, op=.32):
    return (f'<pattern id="{idd}" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<rect width="14" height="14" fill="{col}" fill-opacity=".08"/><line x1="0" y1="0" x2="0" y2="14" stroke="{col}" stroke-opacity="{op}" stroke-width="5"/></pattern>')


def tag(idd, x, y, text, col=CREAM, size=26, border=None, extra=""):
    b = border or col
    return (f'<div id="{idd}" style="position:absolute;left:{x}px;top:{y}px;padding:6px 14px;background:rgba(8,12,20,.88);border:2px solid {b};border-radius:8px;'
            f'font:800 {size}px Inter;color:{col};white-space:nowrap;{extra}">{text}</div>')


def stamp(idd, x, y, text, col=CORAL, rot=-6, size=34, extra=""):
    return (f'<div id="{idd}" style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);padding:6px 18px;border:4px solid {col};border-radius:8px;'
            f'font:900 {size}px Inter;letter-spacing:.08em;color:{col};background:rgba(10,8,8,.55);white-space:nowrap;opacity:0;{extra}">{text}</div>')


def doc(idd, x, y, w, title, lines_html, rot=-1.5, extra=""):
    """a paper document (contract, certificate, filing) with a lit shadow"""
    return (f'<div id="{idd}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;padding:16px 20px;background:linear-gradient(170deg,#fbf5e8,#ece2cc);'
            f'color:#1a1a1a;border-radius:4px;box-shadow:0 18px 40px rgba(0,0,0,.55),0 0 0 1px rgba(0,0,0,.15);transform:rotate({rot}deg);{extra}">'
            f'<div style="font:800 17px Inter;letter-spacing:.14em;color:#6a5a40">{title}</div>{lines_html}</div>')


def stamp_in(sel, at, a, rot=-6):
    return rev(sel, {"opacity": 0, "scale": 1.8, "rotation": rot - 8}, {"opacity": 1, "scale": 1, "rotation": rot}, at, a, .35, "back.out(2)")


def fade_up(sel, at, a, dur=.45, dy=14):
    return rev(sel, {"opacity": 0, "y": dy}, {"opacity": 1, "y": 0}, at, a, dur)


# reusable SVG props
VAULT = ('<g><circle r="46" fill="#5a6476" stroke="#1a2030" stroke-width="3"/><circle r="38" fill="#8a96aa" stroke="#2a3244" stroke-width="2"/>'
         + "".join(f'<line x1="0" y1="0" x2="{30 * math.cos(k * math.pi / 3):.1f}" y2="{30 * math.sin(k * math.pi / 3):.1f}" stroke="#2a3244" stroke-width="5" stroke-linecap="round"/>' for k in range(6))
         + '<circle r="9" fill="#c9d2e0" stroke="#2a3244" stroke-width="2"/>'
         + "".join(f'<rect x="{-50 + (k % 2) * 92}" y="{-24 + (k // 2) * 34}" width="8" height="14" rx="2" fill="#3a4252"/>' for k in range(4)) + '</g>')
CERT = ('<g><rect x="-48" y="-34" width="96" height="68" rx="3" fill="#f5ecd6" stroke="#8a6a30" stroke-width="2.5"/>'
        '<rect x="-42" y="-28" width="84" height="56" fill="none" stroke="#b8924a" stroke-width="1.5" stroke-dasharray="3 3"/>'
        '<text x="0" y="-8" text-anchor="middle" font-family="Liberation Serif" font-weight="700" font-size="13" fill="#5a4220">SHARE</text>'
        '<line x1="-30" x2="30" y1="4" y2="4" stroke="#a08a60" stroke-width="2"/><line x1="-30" x2="14" y1="13" y2="13" stroke="#a08a60" stroke-width="2"/>'
        '<circle cx="28" cy="18" r="10" fill="#c0392b" stroke="#7a1a10" stroke-width="2"/></g>')
LOANDOC = ('<g><rect x="-40" y="-50" width="80" height="100" rx="3" fill="#f5efe1" stroke="#7a6a50" stroke-width="2"/>'
           '<text x="0" y="-30" text-anchor="middle" font-family="Inter" font-weight="800" font-size="11" fill="#5a2a20">LOAN</text>'
           + "".join(f'<line x1="-28" x2="{28 - (k % 3) * 10}" y1="{-14 + k * 11}" y2="{-14 + k * 11}" stroke="#b8a888" stroke-width="2.5"/>' for k in range(5))
           + '<path d="M-24,40 q8,-10 16,0 t16,0" fill="none" stroke="#1a3a7a" stroke-width="2"/></g>')
COUPON = (f'<rect x="-22" y="-13" width="44" height="26" rx="3" fill="{CORAL}" stroke="#5a1a10" stroke-width="2"/>'
          '<text y="5" text-anchor="middle" font-family="Inter" font-weight="800" font-size="12" fill="#2a0a06">INT</text>')
COIN_C = f'<circle r="10" fill="{CORAL}" stroke="#5a1a10" stroke-width="2.5"/><circle r="4" fill="none" stroke="#5a1a10" stroke-width="1.5"/>'
BUBBLE = ('<g><circle r="120" fill="url(#bub)" stroke="#c8e6ff" stroke-opacity=".7" stroke-width="3"/>'
          '<ellipse cx="-42" cy="-48" rx="30" ry="16" fill="#fff" opacity=".45" transform="rotate(-30 -42 -48)"/></g>')
BUB_DEF = ('<radialGradient id="bub" cx=".38" cy=".34" r=".7"><stop offset="0" stop-color="#9fd8ff" stop-opacity=".1"/><stop offset=".75" stop-color="#5ab8ff" stop-opacity=".18"/>'
           '<stop offset=".95" stop-color="#e8b6ff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity=".2"/></radialGradient>')


def plate_card(idd, x, y, w, h, inner, extra=""):
    return (f'<div id="{idd}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:14px;'
            f'background:linear-gradient(180deg,#16213a,#0c1322);border:2px solid #2e3e5e;box-shadow:0 22px 44px rgba(0,0,0,.5);{extra}">{inner}</div>')


# ═══ q14 · financing the build ══════════════════════════════════════════════════════════════════════════════════
def s14a(sid, a, b):
    """the campus under construction; three money lines feed it: own cash, shares, borrowing (the act's question)"""
    t_imp, t_inf, t_fin = W("important", 695.3), W("infrastructure", 698.0), W("financed.", 699.7)
    site = (ill("dchall_s", 1130, 700, 250, f"{sid}-h0", "dchall", w=120, d=110, h=56)
            + ill("dcframe_s", 1480, 640, 210, f"{sid}-h1", "dchall", w=120, d=110, h=56, frame=.45)
            + wrap(f"{sid}-cr", ill("crane2", 1600, 560, 380, "", "crane", h=230, jib=170)))
    src = [("own cash", GREEN, 330), ("shares", GOLD, 470), ("borrowing", CORAL, 610)]
    paths, fl, tiles = "", [], ""
    for k, (n, c, y) in enumerate(src):
        d = f"M410,{y} C640,{y} 760,{560 + (k - 1) * 30} 1000,{570 + (k - 1) * 30}"
        paths += X.path(f"{sid}-p{k}", d, c, 10, 'stroke-opacity=".55"')
        s_, j_ = X.flow(sid, f"{sid}-f{k}", d, 13, COIN if k == 1 else (COIN_G if k == 0 else COIN_C), t_inf + .3 + k * .12, a, .34, 1.4, "power1.inOut")
        paths += s_
        fl.append(j_)
        tiles += (f'<div id="{sid}-t{k}" style="position:absolute;left:130px;top:{y - 32}px;width:270px;height:64px;border-radius:10px;background:#111a2c;'
                  f'border:2px solid {c};font:800 28px/60px Inter;color:{c};text-align:center;opacity:0">{n}</div>')
    html = (bg(LIT) + head("ACT 3 · THE GROWING ROLE OF DEBT", "Who pays for the build?", 110, 96, 1200, 52)
            + svg(floor_shadow(1250, 700, 520) + site + paths) + tiles
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a generic data-centre site under construction", 56, 30))
    js_ = [rev(f"#{sid}-h0", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .05, a, .6),
           rev(f"#{sid}-h1", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_imp, a, .6),
           rev(f"#{sid}-cr", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, t_imp + .4, a, .8),
           loop(f"#{sid}-cr", {"x": 0}, {"x": -10}, a + .7, b, 1.6, True),
           *[fade_up(f"#{sid}-t{k}", t_imp + .5 + .3 * k, a) for k in range(3)],
           *[X.draw(f"#{sid}-p{k}", t_imp + .9 + .45 * k, a, 1.2, "power1.inOut") for k in range(3)], *fl,
           mv(f"#{sid}-t2", {"scale": 1.08, "boxShadow": "0 0 30px rgba(232,104,80,.6)"}, t_fin + .4, .4)]
    return html, "\n".join(js_)


# the free-cash-flow bridge (s14b–s14d): one geometry, $B on a vertical scale
FY0, FS = 600, 30                      # zero line y, px per $1B
FX = {"ocf": 640, "cap": 900, "fcf": 1160}
FW = 170
FCF_LABELS = [("ocf", "operating cash flow", GREEN), ("cap", "capital spending", CORAL), ("fcf", "free cash flow", GOLD)]


def fy(v):
    return FY0 - v * FS


def fcf_base(sid, extra_svg="", show_icons=True, company=True):
    defs = grad(f"{sid}-gG", GREEN) + grad(f"{sid}-gC", CORAL) + grad(f"{sid}-gF", GOLD) + grad(f"{sid}-gN", "#c0504a")
    bars = (bar3(f"{sid}-ocf", FX["ocf"], FW, GREEN, fill=f"url(#{sid}-gG)") + bar3(f"{sid}-cap", FX["cap"], FW, CORAL, fill=f"url(#{sid}-gC)")
            + bar3(f"{sid}-fcf", FX["fcf"], FW, GOLD, fill=f"url(#{sid}-gF)"))
    grid = "".join(f'<line x1="600" x2="1380" y1="{fy(v)}" y2="{fy(v)}" stroke="#22304a" stroke-width="1.5"/>'
                   f'<text x="588" y="{fy(v) + 7}" text-anchor="end" font-family="Inter" font-weight="600" font-size="20" fill="{MUTED}">{v:+d}</text>'
                   for v in (-4, 0, 4, 8, 10) if v)
    zero = (f'<line id="{sid}-z" x1="600" x2="1380" y1="{FY0}" y2="{FY0}" stroke="#8a98b4" stroke-width="3"/>'
            f'<text x="588" y="{FY0 + 7}" text-anchor="end" font-family="Inter" font-weight="700" font-size="20" fill="{CREAM}">0</text>')
    co = (ill("hq", 330, 640, 290, f"{sid}-co") + f'<text x="330" y="680" text-anchor="middle" font-family="Inter" font-weight="700" font-size="24" fill="{CREAM}">a technology company</text>'
          f'<text x="330" y="708" text-anchor="middle" font-family="Inter" font-weight="600" font-size="20" fill="{MUTED}">illustrative · $ billions a year</text>') if company else ""
    labs = "".join(f'<text x="{FX[k] + FW / 2}" y="770" text-anchor="middle" font-family="Inter" font-weight="700" font-size="24" fill="{c}">{n}</text>' for k, n, c in FCF_LABELS)
    vals = "".join(f'<div id="{sid}-v{k}" style="position:absolute;left:{FX[k] - 20}px;top:0;width:{FW + 40}px;text-align:center;font:800 40px Fraunces;color:{c};opacity:0">$0B</div>'
                   for k, _, c in FCF_LABELS)
    icons = ""
    if show_icons:
        icons = (ill("dchall_s", 1640, 360, 120, f"{sid}-i0", "dchall", w=120, d=110, h=56) + ill("rack", 1640, 520, 120, f"{sid}-i1")
                 + ill("crane", 1640, 690, 150, f"{sid}-i2")
                 + "".join(f'<text id="{sid}-il{k}" x="1760" y="{y}" font-family="Inter" font-weight="700" font-size="22" fill="{CREAM}" opacity="0">{n}</text>'
                           for k, (n, y) in enumerate([("buildings", 320), ("equipment", 480), ("other capital", 640)])))
    s = svg(floor_shadow(330, 640, 200) + co + grid + zero + bars + labs + icons + extra_svg, defs)
    return s + vals


def fcf_drive(sid, a, b, K, extra=""):
    """K: {bar: [[t, v0, v1-keys]]} → bar from y(lo) to y(hi); value tags ride the bar tops"""
    body = (f"const o_ = I(OCF, t), c0 = I(C0, t), c1 = I(C1, t), f_ = I(FC, t);"
            f" BAR(g('ocf'), {FY0}, {FY0} - o_ * {FS}); BAR(g('cap'), {FY0} - c0 * {FS}, {FY0} - c1 * {FS}); BAR(g('fcf'), {FY0}, {FY0} - f_ * {FS});"
            f" const fb = g('fcf').children[0], fs = g('fcf').children[1], ft = g('fcf').children[2], neg = f_ < -.05;"
            f" fb.setAttribute('fill', neg ? 'url(#{sid}-gN)' : 'url(#{sid}-gF)'); fs.setAttribute('fill', neg ? '#6a2a26' : '{shade(GOLD, .55)}'); ft.setAttribute('fill', neg ? '#e07a70' : '{shade(GOLD, 1.3)}');"
            f" const V = (k, v, top) => {{ const e = h('v' + k); e.textContent = (v < -.05 ? '−$' : '$') + Math.abs(v).toFixed(Math.abs(v - Math.round(v)) < .05 ? 0 : 1) + 'B'; e.style.top = (top - 58) + 'px'; }};"
            f" V('ocf', o_, {FY0} - o_ * {FS}); V('cap', c0 - c1, {FY0} - c0 * {FS}); V('fcf', f_, f_ >= 0 ? {FY0} - f_ * {FS} : {FY0} - 4);"
            f" h('vfcf').style.color = neg ? '{CORAL}' : '{GOLD}'; {extra}")
    pre = (INTERP + BARJS + f" const g = id => document.getElementById('{sid}-' + id), h = id => document.getElementById('{sid}-' + id);"
           f" const OCF = {js(K['ocf'])}, C0 = {js(K['c0'])}, C1 = {js(K['c1'])}, FC = {js(K['fcf'])};")
    return driver(a, b, body, pre)


def cash_in(sid, a, b, t0=None):
    """the company's operating cash, arriving continuously in the green bar"""
    return stream(f"{sid}-ci", f"M440,560 C520,560 560,{FY0 - 30} {FX['ocf'] + 30},{FY0 - 30}", COIN_G, a + .4 if t0 is None else t0, b - .1, a, b, 5, 2.0)


def s14b(sid, a, b):
    """$10B in; $6B out to buildings, equipment and other capital; $4B left: free cash flow (simplified)"""
    t_ima, t_gen, t_10, t_ope = W("Imagine", 701.1), W("generates", 703.4), W("$10", 704.0), W("operating", 705.8)
    t_6, t_bui, t_equ, t_cap, t_4, t_lef, t_sim, t_fre = (W("$6", 708.4), W("buildings,", 709.9), W("equipment,", 710.9), W("capital", 711.9),
                                                          W("$4", 713.8), W("left", 714.7), W("simplified", 716.4), W("free", 718.0))
    K = {"ocf": [[a, 0, "l"], [t_10 - .1, 0, "l"], [t_10 + 1.2, 10, "s"]],
         "c0": [[a, 10, "l"]], "c1": [[a, 10, "l"], [t_6 - .1, 10, "l"], [t_6 + 1.0, 4, "s"]],
         "fcf": [[a, 0, "l"], [t_4 - .1, 0, "l"], [t_4 + .8, 4, "s"]]}
    fl_svg, fl_js = "", []
    for k, (t, y) in enumerate(((t_bui, 330), (t_equ, 470), (t_cap, 620))):
        d = f"M{FX['cap'] + FW},{fy(7)} C1400,{fy(7)} 1450,{y} 1560,{y}"
        s_, j_ = X.flow(sid, f"{sid}-m{k}", d, 6, COIN, t - .3, a, .22, .9, "power1.inOut")
        fl_svg += s_
        fl_js.append(j_)
    ci_svg, ci_js = cash_in(sid, a, b)
    brace = X.path(f"{sid}-br", f"M{FX['fcf'] + FW + 30},{fy(4)} q16,0 16,16 L{FX['fcf'] + FW + 46},{FY0 - 16} q0,16 -16,16", GOLD, 4)
    html = (bg(LIT) + head("A SIMPLE EXAMPLE", "Cash in, cash out", 110, 96, 900, 46)
            + fcf_base(sid, fl_svg + brace + ci_svg)
            + label(f"{sid}-sm", FX["fcf"] - 90, 800, "a simplified measure of free cash flow", 24, GOLD, 700, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a fictional company; $ billions a year", 56, 30))
    js_ = [fcf_drive(sid, a, b, K), ci_js,
           rev(f"#{sid}-co", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_ima, a, .6),
           rev(f"#{sid}-vocf", {"opacity": 0}, {"opacity": 1}, t_10 - .1, a, .3),
           rev(f"#{sid}-vcap", {"opacity": 0}, {"opacity": 1}, t_6 - .1, a, .3),
           rev(f"#{sid}-vfcf", {"opacity": 0}, {"opacity": 1}, t_4 - .1, a, .3),
           *[rev(f"#{sid}-i{k}, #{sid}-il{k}", {"opacity": 0, "x": 30}, {"opacity": 1, "x": 0}, t - .35, a, .45) for k, t in enumerate((t_bui, t_equ, t_cap))], *fl_js,
           X.draw(f"#{sid}-br", t_lef, a, .5, "power1.out"), fade_up(f"#{sid}-sm", t_sim - .2, a),
           mv(f"#{sid}-vfcf", {"scale": 1.15}, t_fre - .1, .3), mv(f"#{sid}-vfcf", {"scale": 1}, t_fre + .6, .4)]
    _ = (t_gen, t_ope)
    return html, "\n".join(js_)


def s14c(sid, a, b):
    """capital spending rises to $14B; the bar pushes through zero; free cash flow turns to −$4B"""
    t_now, t_req, t_14, t_ope, t_unc, t_bec, t_neg = (W("Now", 719.7), W("requirements", 721.5), W("$14", 723.1), W("operating", 725.1),
                                                      W("unchanged.", 727.1), W("becomes", 729.8), W("negative.", 730.4))
    K = {"ocf": [[a, 10, "l"]], "c0": [[a, 10, "l"]], "c1": [[a, 4, "l"], [t_req, 4, "l"], [t_14 + 1.4, -4, "s"]],
         "fcf": [[a, 4, "l"], [t_req, 4, "l"], [t_14 + 1.4, -4, "s"]]}
    lock = (f'<div id="{sid}-lk" style="position:absolute;left:{FX["ocf"] + 10}px;top:{fy(10) - 120}px;padding:4px 12px;border:2px solid {GREEN};border-radius:6px;'
            f'background:rgba(8,20,14,.85);font:800 20px Inter;color:{GREEN};opacity:0">UNCHANGED</div>')
    gap = (f'<rect id="{sid}-gap" x="{FX["fcf"] - 10}" y="{FY0}" width="{FW + 40}" height="{4 * FS}" fill="none" stroke="{CORAL}" stroke-width="3" stroke-dasharray="10 8" opacity="0"/>')
    html = (bg(LIT) + head("A SIMPLE EXAMPLE", "Spending outruns cash", 110, 96, 900, 46)
            + fcf_base(sid, gap + cash_in(sid, a, b)[0], show_icons=True) + lock
            + stamp(f"{sid}-ng", FX["fcf"] - 40, 470, "NEGATIVE", CORAL, -5, 30)
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a fictional company; $ billions a year", 56, 30))
    pulse = (f"g('z').setAttribute('stroke', t > {t_14 + .6:.3f} && t < {t_bec + 1.2:.3f} && Math.floor(t * 4) % 2 ? '{CORAL}' : '#8a98b4');")
    js_ = [fcf_drive(sid, a, b, K, pulse), cash_in(sid, a, b)[1],
           f"tl.set('#{sid}-vocf, #{sid}-vcap, #{sid}-vfcf, #{sid}-i0, #{sid}-i1, #{sid}-i2, #{sid}-il0, #{sid}-il1, #{sid}-il2', {{ opacity: 1 }}, {a:.3f});",
           rev(f"#{sid}-i0, #{sid}-i1, #{sid}-i2", {"scale": 1, "transformOrigin": "50% 100%"}, {"scale": 1.12, "transformOrigin": "50% 100%"}, t_req, a, 1.4, "power1.inOut"),
           fade_up(f"#{sid}-lk", t_unc - .3, a), rev(f"#{sid}-gap", {"opacity": 0}, {"opacity": 1}, t_bec, a, .4),
           stamp_in(f"#{sid}-ng", t_neg - .1, a, -5)]
    _ = (t_now, t_ope)
    return html, "\n".join(js_)


def s14d(sid, a, b):
    """four illustrated ways to cover the gap; their money fills it back to zero"""
    t_cas, t_sel, t_rai, t_bor, t_cov = W("cash", 733.3), W("sell", 734.7), W("raise", 735.9), W("borrow", 737.3), W("cover", 738.4)
    K = {"ocf": [[a, 10, "l"]], "c0": [[a, 10, "l"]], "c1": [[a, -4, "l"]], "fcf": [[a, -4, "l"]]}
    ys = (250, 395, 540, 685)
    cards = ""
    names = [("existing cash reserves", GREEN), ("sell assets", CREAM), ("raise equity: new shares", GOLD), ("borrow money", CORAL)]
    for k, ((n, c), y) in enumerate(zip(names, ys)):
        cards += (f'<div id="{sid}-c{k}" style="position:absolute;left:1450px;top:{y}px;width:400px;height:122px;border-radius:12px;background:linear-gradient(180deg,#16213a,#0c1322);'
                  f'border:2px solid {c};box-shadow:0 14px 30px rgba(0,0,0,.45);opacity:0"><div style="position:absolute;left:150px;top:0;height:122px;display:flex;align-items:center;'
                  f'font:800 26px/1.15 Inter;color:{c};width:240px">{n}</div></div>')
    props = (f'<g id="{sid}-pr0" opacity="0" transform="translate(1525,{ys[0] + 61})">{VAULT}</g>'
             + f'<g id="{sid}-pr1" opacity="0">' + ill("office0", 1525, ys[1] + 112, 100, "", "office2000", lit=.7)
             + f'<g transform="translate(1560,{ys[1] + 30}) rotate(8)"><rect x="-30" y="-14" width="60" height="28" rx="3" fill="{CORAL}"/>'
               f'<text y="7" text-anchor="middle" font-family="Inter" font-weight="900" font-size="15" fill="#fff">SOLD</text></g></g>'
             + f'<g id="{sid}-pr2" opacity="0" transform="translate(1525,{ys[2] + 61})">{CERT}</g>'
             + f'<g id="{sid}-pr3" opacity="0">' + ill("bank", 1525, ys[3] + 112, 96) + '</g>')
    fill = f'<rect id="{sid}-fill" x="{FX["fcf"]}" y="{fy(-4)}" width="{FW}" height="0" fill="url(#{sid}-mix)" stroke="{GOLD}" stroke-width="2"/>'
    defs = (f'<linearGradient id="{sid}-mix" x1="0" x2="0" y1="1" y2="0">' + "".join(f'<stop offset="{o0}" stop-color="{c}"/><stop offset="{o1}" stop-color="{c}"/>'
            for o0, o1, c in ((0, .25, GREEN), (.25, .5, "#9aa4b4"), (.5, .75, GOLD), (.75, 1, CORAL))) + '</linearGradient>')
    fl_svg, fl_js = "", []
    for k, y in enumerate(ys):
        d = f"M1450,{y + 61} C1380,{y + 61} 1400,{fy(-2)} {FX['fcf'] + FW + 10},{fy(-2)}"
        s_, j_ = X.flow(sid, f"{sid}-m{k}", d, 4, [COIN_G, COIN, COIN, COIN_C][k], t_cov - .3 + k * .1, a, .2, .8, "power1.in")
        fl_svg += s_
        fl_js.append(j_)
    html = (bg(LIT) + head("COVERING THE GAP", "Four ways to pay the difference", 110, 96, 1000, 46)
            + fcf_base(sid, f'<defs>{defs}</defs>' + fill + fl_svg + cash_in(sid, a, b)[0], show_icons=False) + cards + svg(props)
            + tag(f"{sid}-cv", FX["fcf"] - 60, 640, "difference covered", GOLD, 22, extra="opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a fictional company; any mix of the four", 56, 30))
    js_ = [fcf_drive(sid, a, b, K), cash_in(sid, a, b)[1], f"tl.set('#{sid}-vocf, #{sid}-vcap, #{sid}-vfcf', {{ opacity: 1 }}, {a:.3f});"]
    for k, t in enumerate((t_cas, t_sel, t_rai, t_bor)):
        js_ += [rev(f"#{sid}-c{k}", {"opacity": 0, "x": 60}, {"opacity": 1, "x": 0}, t - .3, a, .45, "power2.out"),
                rev(f"#{sid}-pr{k}", {"opacity": 0}, {"opacity": 1}, t - .1, a, .4)]
    js_ += [*fl_js, rev(f"#{sid}-fill", {"attr": {"y": fy(-4) + 4 * FS, "height": 0}}, {"attr": {"y": FY0, "height": 4 * FS}}, t_cov + .2, a, 1.0, "power1.inOut"),
            fade_up(f"#{sid}-cv", t_cov + .9, a),
            rev(f"#{sid}-pr0", {"rotation": 0, "svgOrigin": f"1525 {ys[0] + 61}"}, {"rotation": 120, "svgOrigin": f"1525 {ys[0] + 61}"}, t_cas, a, 1.0, "power2.inOut")]
    return html, "\n".join(js_)


def s14e(sid, a, b):
    """2026: the ECB sentence; the cloud company (Act 2's identity) and its free-cash-flow gauge swinging below zero"""
    t_by, t_hyp, t_eur, t_fre, t_neg, t_mos = W("By", 740.0), W("hypothetical.", 742.5), W("European", 744.0), W("free", 746.5), W("negative", 748.4), W("most", 749.5)
    src = (f'<div id="{sid}-src" style="position:absolute;left:110px;top:250px;width:700px;padding:26px 30px;background:#f3ead8;color:#1a1a1a;border-radius:6px;'
           f'box-shadow:0 22px 50px rgba(0,0,0,.55);transform:rotate(-1deg);opacity:0">'
           f'<div style="font:700 20px Inter;letter-spacing:.14em;color:#6a5a40">EUROPEAN CENTRAL BANK</div>'
           f'<div style="font:700 30px \'Liberation Serif\';margin-top:6px">Financial Stability Review</div>'
           f'<div style="font:500 22px Inter;color:#6a5a40;margin-top:2px">November 2026</div>'
           f'<div style="position:relative;margin-top:22px;font:italic 28px/1.42 \'Liberation Serif\'">'
           f'<span id="{sid}-hl" style="position:absolute;left:-6px;top:2px;width:650px;height:80px;background:rgba(232,182,76,.45);border-radius:4px"></span>'
           f'<span style="position:relative">“…free cash flows turned negative for most US hyperscalers in 2026, as capital expenditure on AI infrastructure exceeded operating cash flows.”</span></div>'
           f'<div style="font:500 18px Inter;color:#6a5a40;margin-top:14px">quoted from the review; “hyperscalers” = the largest cloud companies</div></div>')
    yr = (f'<div id="{sid}-yr" style="position:absolute;left:1180px;top:170px;font:800 120px Fraunces;color:{GOLD};opacity:0">2026</div>'
          + stamp(f"{sid}-rl", 1500, 220, "NOT HYPOTHETICAL", GOLD, -4, 24))
    cx, cy, r = 1440, 760, 150
    arc = lambda a0, a1, col: (f'<path d="M{cx + r * math.cos(math.radians(a0)):.1f},{cy - r * math.sin(math.radians(a0)):.1f} A{r},{r} 0 0 1 '
                               f'{cx + r * math.cos(math.radians(a1)):.1f},{cy - r * math.sin(math.radians(a1)):.1f}" fill="none" stroke="{col}" stroke-width="22"/>')
    gauge = (f'<g id="{sid}-gg" opacity="0">' + arc(180, 90, CORAL) + arc(90, 0, GREEN)
             + f'<line x1="{cx}" x2="{cx}" y1="{cy - r - 18}" y2="{cy - r + 18}" stroke="{CREAM}" stroke-width="4"/>'
             + f'<text x="{cx - r - 10}" y="{cy + 34}" font-family="Inter" font-weight="700" font-size="22" fill="{CORAL}" text-anchor="middle">below zero</text>'
             + f'<text x="{cx + r + 10}" y="{cy + 34}" font-family="Inter" font-weight="700" font-size="22" fill="{GREEN}" text-anchor="middle">positive</text>'
             + f'<text x="{cx}" y="{cy - r - 30}" font-family="Inter" font-weight="700" font-size="20" fill="{CREAM}" text-anchor="middle">0</text>'
             + f'<g id="{sid}-nd"><line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r + 26}" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"/>'
             + f'<circle cx="{cx}" cy="{cy}" r="14" fill="{CREAM}"/></g></g>')
    co = wrap(f"{sid}-co", ill("cloud", 1440, 560, 230))
    html = (bg(LIT) + head("NO LONGER HYPOTHETICAL", "Below zero", 110, 96, 900, 46) + src + yr
            + svg(floor_shadow(1440, 560, 300) + co + gauge)
            + label(f"{sid}-gl", 1440, 826, "free cash flow · most large US cloud companies · 2026", 24, CREAM, 700, "opacity:0", "center")
            + grain(sid, .1) + EF.badge("SOURCE", f"{ECB} · the gauge is schematic (direction only)", 56, 30))
    js_ = [rev(f"#{sid}-yr", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_by, a, .5),
           count(f"{sid}-yr", 2023, 2026, t_by, t_hyp + .2 - t_by, "String(Math.round(v))", "power1.out"),
           stamp_in(f"#{sid}-rl", t_hyp - .1, a, -4),
           rev(f"#{sid}-co", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_by + .3, a, .6),
           rev(f"#{sid}-src", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_eur - .2, a, .6),
           X.sweep(f"#{sid}-hl", t_eur + .5, a, t_fre + 1.6 - t_eur - .5),
           rev(f"#{sid}-gg", {"opacity": 0}, {"opacity": 1}, t_fre - .3, a, .4),
           rev(f"#{sid}-nd", {"rotation": 35, "svgOrigin": f"{cx} {cy}"}, {"rotation": -42, "svgOrigin": f"{cx} {cy}"}, t_neg - .3, a, 1.1, "back.out(1.3)"),
           loop(f"#{sid}-nd", {"rotation": -42, "svgOrigin": f"{cx} {cy}"}, {"rotation": -38, "svgOrigin": f"{cx} {cy}"}, t_neg + .9, b, .7, True),
           fade_up(f"#{sid}-gl", t_mos - .2, a)]
    return html, "\n".join(js_)


def s14f(sid, a, b):
    """all investment-grade bond issuance as 100 tiles: 2024, under one tile; 2026 (to July), ten (IMF) (DATA)"""
    t_bor, t_imf, t_sha, t_mar, t_ros, t_les, t_24, t_10 = (W("borrowing.", 752.6), W("IMF,", 754.3), W("share", 756.3), W("market", 759.8),
                                                             W("rose", 762.1), W("less", 763.1), W("2024", 764.7), W("10%.", 765.9))
    P, T = 44, 38
    tiles = ""
    for side, x0 in ((0, 300), (1, 1140)):
        for i in range(100):
            r, c = divmod(i, 10)
            tiles += (f'<rect class="{sid}-w{side}" x="{x0 + c * P}" y="{280 + r * P}" width="{T}" height="{T}" rx="5" fill="#26365a" stroke="#4e6490" stroke-width="1.5"/>')
    lit = "".join(f'<rect id="{sid}-k{i}" x="{1140 + i * P}" y="{280 + 9 * P}" width="{T}" height="{T}" rx="5" fill="url(#{sid}-bt)" stroke="#ffd0c4" stroke-width="2" opacity="0"/>'
                  for i in range(10))
    sliver = f'<rect id="{sid}-sl" x="300" y="{280 + 9 * P}" width="{T * .8:.1f}" height="{T}" rx="4" fill="url(#{sid}-bt)" stroke="#ffd0c4" stroke-width="2" opacity="0"/>'
    defs = (f'<linearGradient id="{sid}-bt" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#ff9a84"/><stop offset=".6" stop-color="{CORAL}"/>'
            f'<stop offset="1" stop-color="#a83a2c"/></linearGradient>')
    labs = (label(f"{sid}-y0", 300 + 5 * P - 3, 726, "2024", 34, CREAM, 800, "opacity:0", "center")
            + label(f"{sid}-y1", 1140 + 5 * P - 3, 726, "2026 (to July)", 34, CREAM, 800, "opacity:0", "center")
            + f'<div id="{sid}-v0" style="position:absolute;left:300px;top:770px;width:{10 * P}px;text-align:center;font:800 40px Fraunces;color:{CORAL};opacity:0">less than 1%</div>'
            + f'<div id="{sid}-v1" style="position:absolute;left:1140px;top:770px;width:{10 * P}px;text-align:center;font:800 40px Fraunces;color:{CORAL};opacity:0">0%</div>'
            + label(f"{sid}-lg", 960, 214, "all global investment-grade bond issuance = 100 tiles · the most creditworthy borrowers", 24, MUTED, 600, "opacity:0", "center")
            + label(f"{sid}-who", 960, 250, "■ share issued by large cloud companies", 24, CORAL, 800, "opacity:0", "center"))
    bond = (f'<div id="{sid}-bd" style="position:absolute;left:820px;top:430px;width:280px;opacity:0">'
            + doc("", 0, 0, 280, "CORPORATE BOND", '<div style="font:700 26px \'Liberation Serif\';margin-top:8px">5.25% notes due 2036</div>'
                  '<div style="font:500 18px Inter;color:#6a5a40;margin-top:6px">investment grade · illustrative</div>', -3) + '</div>')
    s0, j0 = stream(f"{sid}-n0", "M960,560 C880,560 820,520 752,520", BOND, t_imf + .8, b - .1, a, b, 4, 1.8)
    s1, j1 = stream(f"{sid}-n1", "M960,560 C1040,560 1080,520 1128,520", BOND, t_imf + 1.0, b - .1, a, b, 4, 1.8)
    html = (bg(LIT) + head("AND THEY ARE BORROWING", "A tenth of the bond market", 110, 96, 1100, 46)
            + svg(tiles + sliver + lit + s0 + s1, defs) + labs + bond
            + grain(sid, .1) + EF.badge("DATA", f"{IMF} · share of global investment-grade bond issuance; 2026 data to July", 56, 30))
    js_ = [rev(f"#{sid}-bd", {"opacity": 0, "y": 40, "scale": .9}, {"opacity": 1, "y": 0, "scale": 1}, t_bor - .2, a, .5, "back.out(1.5)"),
           loop(f"#{sid}-bd", {"rotation": -2}, {"rotation": 2}, t_bor + .3, t_imf + .3, .5, True),
           mv(f"#{sid}-bd", {"opacity": 0, "y": -40, "scale": .7}, t_imf + .3, .5), j0, j1,
           rev(f"#{sid} .{sid}-w0", {"opacity": 0, "scale": .3, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "stagger": {"each": .006, "from": "start"}}, t_imf + .4, a, .3),
           rev(f"#{sid} .{sid}-w1", {"opacity": 0, "scale": .3, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "stagger": {"each": .006, "from": "start"}}, t_imf + .7, a, .3),
           fade_up(f"#{sid}-lg", t_sha, a), fade_up(f"#{sid}-who", t_mar - .3, a),
           fade_up(f"#{sid}-y0", t_les - .6, a), fade_up(f"#{sid}-y1", t_ros, a),
           rev(f"#{sid}-sl", {"opacity": 0, "attr": {"width": 0}}, {"opacity": 1, "attr": {"width": T * .8}}, t_les - .2, a, .6),
           fade_up(f"#{sid}-v0", t_24 - .3, a), rev(f"#{sid}-v1", {"opacity": 0}, {"opacity": 1}, t_ros + .1, a, .3),
           *[rev(f"#{sid}-k{i}", {"opacity": 0, "scale": 1.6, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, t_ros + .3 + i * (t_10 + .2 - t_ros - .3) / 10, a, .25, "back.out(2)")
             for i in range(10)],
           count(f"{sid}-v1", 0, 10, t_ros + .3, t_10 + .45 - t_ros - .3, "Math.round(v) + '%'", "none")]
    return html, "\n".join(js_)


# ═══ q15 · debt and shares ══════════════════════════════════════════════════════════════════════════════════════
def s15a(sid, a, b):
    """the borrower (Act 2's cloud company) pays the lender on schedule; demand falls; the payments keep leaving"""
    t_deb, t_obl, t_dis, t_dem, t_wea, t_len, t_rep, t_int = (W("debt", 768.5), W("obligations", 769.4), W("disappear", 771.1), W("demand", 773.6),
                                                              W("weakens.", 774.3), W("Lenders", 775.6), W("repayment.", 777.2), W("Interest", 778.5))
    co = wrap(f"{sid}-co", ill("cloud", 360, 560, 220))
    bk = wrap(f"{sid}-bk", ill("bank", 1560, 560, 230))
    d_pay = "M560,470 Q960,380 1400,470"
    n_pay = int((b - (t_obl + .4)) / .95) + 1
    p_svg, p_js = X.flow(sid, f"{sid}-pc", d_pay, n_pay, COIN_C, t_obl + .4, a, .95, 1.6, "power1.inOut")
    i_svg, i_js = X.flow(sid, f"{sid}-ic", "M560,500 Q960,440 1400,500", 3, COUPON, t_int - .1, a, .5, 1.4, "power1.inOut")
    sched = "".join(f'<g id="{sid}-q{k}" opacity="0"><rect x="{600 + k * 92}" y="640" width="80" height="70" rx="8" fill="#111a2c" stroke="#34466a" stroke-width="2"/>'
                    f'<text x="{640 + k * 92}" y="668" text-anchor="middle" font-family="Inter" font-weight="700" font-size="18" fill="{MUTED}">Q{k % 4 + 1}</text>'
                    f'<path id="{sid}-ck{k}" d="M{622 + k * 92},688 l10,10 l18,-20" fill="none" stroke="{CORAL}" stroke-width="4" opacity="0"/></g>' for k in range(8))
    due = (f'<g id="{sid}-due" opacity="0"><rect x="1340" y="634" width="150" height="82" rx="8" fill="#2a1410" stroke="{CORAL}" stroke-width="3"/>'
           f'<text x="1415" y="668" text-anchor="middle" font-family="Inter" font-weight="800" font-size="18" fill="{CORAL}">PRINCIPAL</text>'
           f'<text x="1415" y="696" text-anchor="middle" font-family="Inter" font-weight="800" font-size="18" fill="{CORAL}">DUE</text></g>')
    dem = (f'<div id="{sid}-dm" style="position:absolute;left:140px;top:640px;width:380px;opacity:0"><div style="font:700 20px Inter;color:{MUTED};letter-spacing:.1em">CUSTOMER DEMAND</div>'
           f'<div style="margin-top:8px;height:30px;border-radius:6px;background:#1a2438;overflow:hidden"><div id="{sid}-dmb" style="height:30px;width:100%;'
           f'background:linear-gradient(90deg,#1e6a40,{GREEN})"></div></div></div>')
    contract = (f'<div id="{sid}-ct" style="position:absolute;left:800px;top:190px;width:320px;opacity:0">'
                + doc("", 0, 0, 320, "LOAN AGREEMENT", f'<div style="font:600 19px/1.5 Inter;margin-top:8px">borrower pays interest every quarter<br>and repays the principal on schedule</div>'
                      f'<div style="font:italic 22px \'Liberation Serif\';color:#1a3a7a;margin-top:8px">— signed</div>', -2) + '</div>')
    html = (bg(LIT) + head("DEBT", "Payments do not wait for demand", 110, 96, 1100, 46)
            + svg(floor_shadow(360, 560, 220) + floor_shadow(1560, 560, 220) + co + bk + p_svg + i_svg + sched + due) + contract + dem
            + label(f"{sid}-l0", 360, 580, "borrower", 26, CREAM, 700, "", "center") + label(f"{sid}-l1", 1560, 580, "lender", 26, CREAM, 700, "", "center")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a generic borrower and lender", 56, 30))
    n_q = 8
    js_ = [rev(f"#{sid}-co, #{sid}-bk", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .05, a, .6),
           rev(f"#{sid}-ct", {"opacity": 0, "y": 40, "rotation": -6}, {"opacity": 1, "y": 0, "rotation": 0}, t_deb - .2, a, .6, "power2.out"),
           p_js, *[rev(f"#{sid}-q{k}", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_obl + .1 + k * .08, a, .3) for k in range(n_q)],
           *[rev(f"#{sid}-ck{k}", {"opacity": 0}, {"opacity": 1}, t_obl + .4 + 1.6 + k * .95, a, .2) for k in range(min(n_q, n_pay))],
           fade_up(f"#{sid}-dm", t_dis - .3, a),
           rev(f"#{sid}-dmb", {"width": "100%"}, {"width": "28%"}, t_dem - .1, a, 1.6, "power2.inOut"),
           rev(f"#{sid}-due", {"opacity": 0, "scale": 1.3, "transformOrigin": "1415px 675px"}, {"opacity": 1, "scale": 1}, t_rep - .5, a, .4, "back.out(2)"),
           mv(f"#{sid}-bk", {"y": -8}, t_len, .3), mv(f"#{sid}-bk", {"y": 0}, t_len + .3, .3), i_js]
    _ = t_wea
    return html, "\n".join(js_)


SH_X = [(1150, "pension fund"), (1420, "household"), (1680, "household")]


def shareholders(sid, by=640):
    out = (wrap(f"{sid}-sh0", ill("office1", SH_X[0][0], by, 190, "", "office2000", lit=.7))
           + wrap(f"{sid}-sh1", ill("house_a", SH_X[1][0], by, 140, "", "house", seed=301))
           + wrap(f"{sid}-sh2", ill("house_b", SH_X[2][0], by, 140, "", "house", seed=305, col="#b9c4cf", roof=0x3a4a5a)))
    return out


def s15b(sid, a, b):
    """shares: the company disappoints, its price falls, its shareholders lose, and no one can demand repayment"""
    t_sha, t_dis, t_pri, t_fal, t_los, t_ord, t_can, t_bac = (W("Shares", 781.6), W("disappoints,", 784.0), W("price", 785.6), W("falls", 786.0),
                                                              W("lose,", 787.5), W("ordinary", 788.7), W("cannot", 789.8), W("back.", 791.3))
    co = wrap(f"{sid}-co", ill("cloud", 300, 600, 200))
    rnd = random.Random(4)
    pts = []
    for i in range(41):
        u = i / 40
        v = 100 + 18 * math.sin(u * 7) * (1 - u) + (-50 * max(0, (u - .45) / .55) ** 1.2) + rnd.uniform(-3, 3)
        pts.append([round(560 + u * 440, 1), round(420 - (v - 40) * 2.2, 1), round(v, 1)])
    chart = (f'<g id="{sid}-ch" opacity="0"><rect x="540" y="200" width="480" height="260" rx="12" fill="#0e1626" stroke="#2e3e5e" stroke-width="2"/>'
             f'<text x="562" y="236" font-family="Inter" font-weight="700" font-size="20" fill="{MUTED}" letter-spacing="2">SHARE PRICE · illustrative</text>'
             f'<path id="{sid}-pl" d="M{pts[0][0]},{pts[0][1]}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round"/>'
             f'<circle id="{sid}-pd" cx="{pts[0][0]}" cy="{pts[0][1]}" r="8" fill="{CREAM}"/></g>')
    certs = "".join(f'<g id="{sid}-ce{k}" opacity="0"><g transform="translate({x},{395})">{CERT}</g></g>' for k, (x, _) in enumerate(SH_X))
    vals = "".join(tag(f"{sid}-sv{k}", x - 70, 660, "−30%", CORAL, 24, extra="opacity:0") for k, (x, _) in enumerate(SH_X))
    names = "".join(label(f"{sid}-sn{k}", x, 708, n, 22, CREAM, 700, "opacity:0", "center") for k, (x, n) in enumerate(SH_X))
    claim = (X.path(f"{sid}-cl", "M1100,540 C900,600 600,620 430,560", MUTED, 5, 'stroke-dasharray="14 12"')
             + f'<g id="{sid}-x" opacity="0" transform="translate(760,606)"><circle r="30" fill="#2a1410" stroke="{CORAL}" stroke-width="4"/>'
               f'<path d="M-12,-12 L12,12 M12,-12 L-12,12" stroke="{CORAL}" stroke-width="6" stroke-linecap="round"/></g>')
    html = (bg(LIT) + head("SHARES WORK DIFFERENTLY", "Owners lose; nobody can demand it back", 110, 96, 1300, 46)
            + svg(floor_shadow(300, 600, 200) + co + chart + shareholders(sid) + certs + claim) + vals + names
            + label(f"{sid}-nr", 760, 650, "no right to repayment", 24, CORAL, 800, "opacity:0", "center")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a generic company and its shareholders; values illustrative", 56, 30))
    js_ = [rev(f"#{sid}-co", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, a + .05, a, .5),
           *[rev(f"#{sid}-sh{k}", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_sha - .1 + k * .15, a, .5) for k in range(3)],
           *[rev(f"#{sid}-ce{k}", {"opacity": 0}, {"opacity": 1}, t_sha + .3 + k * .15, a, .4) for k in range(3)],
           *[fade_up(f"#{sid}-sn{k}", t_sha + .3 + k * .15, a) for k in range(3)],
           rev(f"#{sid}-ch", {"opacity": 0}, {"opacity": 1}, a + .5, a, .4),
           X.trace(f"{sid}-pl", pts, a + .6, t_fal + 1.0 - a - .6, "power1.inOut",
                   f"const d_ = document.getElementById('{sid}-pd'); d_.setAttribute('cx', x); d_.setAttribute('cy', y); el.setAttribute('stroke', v < 80 ? '{CORAL}' : '{GOLD}');"),
           *[rev(f"#{sid}-sv{k}", {"opacity": 0, "y": -10}, {"opacity": 1, "y": 0}, t_los - .3 + k * .12, a, .4) for k in range(3)],
           *[mv(f"#{sid}-ce{k}", {"opacity": .45}, t_los + k * .12, .5) for k in range(3)],
           X.draw(f"#{sid}-cl", t_ord, a, .9, "power1.inOut"),
           rev(f"#{sid}-x", {"opacity": 0, "scale": 2, "svgOrigin": "760 606"}, {"opacity": 1, "scale": 1, "svgOrigin": "760 606"}, t_can, a, .35, "back.out(2)"),
           fade_up(f"#{sid}-nr", t_can + .3, a)]
    js_.append(loop(f"#{sid}-x", {"rotation": -8, "svgOrigin": "760 606"}, {"rotation": 8, "svgOrigin": "760 606"}, t_can + .5, b, .35, True))
    _ = (t_pri, t_bac)
    return html, "\n".join(js_)


def s15c(sid, a, b):
    """the same owners: savings fall, they spend less, the shops on the high street dim: the wider economy"""
    t_inc, t_pen, t_hou, t_spe, t_sav, t_los, t_wid = (W("include", 793.1), W("pension", 793.8), W("households", 795.9), W("spend", 797.6),
                                                       W("savings", 798.7), W("losses", 800.4), W("wider", 801.9))
    by = 560
    owners = (wrap(f"{sid}-sh0", ill("office1", 300, by, 200, "", "office2000", lit=.7)) + wrap(f"{sid}-sh1", ill("house_a", 560, by, 150, "", "house", seed=301))
              + wrap(f"{sid}-sh2", ill("house_b", 780, by, 150, "", "house", seed=305, col="#b9c4cf", roof=0x3a4a5a)))
    shops = "".join(wrap(f"{sid}-sp{k}", ill(f"shop{k}", x, 620, 170, "", "house", shop=True, seed=320 + k, col=c, band=bd))
                    for k, (x, c, bd) in enumerate([(1240, "#d9cdb4", "#7a3a5a"), (1480, "#c9d4dc", "#2e6a5a"), (1720, "#e0d0b8", "#8a5a2a")]))
    dims = ""
    meters = "".join(f'<div style="position:absolute;left:{x - 70}px;top:600px;width:140px"><div style="font:700 16px Inter;color:{MUTED};letter-spacing:.1em;text-align:center">SAVINGS</div>'
                     f'<div style="margin-top:6px;height:22px;border-radius:5px;background:#1a2438;overflow:hidden"><div id="{sid}-m{k}" style="height:22px;width:90%;background:linear-gradient(90deg,#8a6418,{GOLD})"></div></div></div>'
                     for k, x in enumerate((300, 560, 780)))
    sp_svg, sp_js = "", []
    for k, (x0, x1) in enumerate(((560, 1240), (780, 1480), (560, 1720))):
        d = f"M{x0},440 Q{(x0 + x1) / 2},330 {x1},450"
        s_, j_ = X.flow(sid, f"{sid}-c{k}", d, 14, COIN, a + .3 + k * .25, a, .55 if k else .5, 1.4, "power1.inOut")
        sp_svg += s_
        sp_js.append(j_)
    ripple = "".join(f'<circle class="{sid}-rp" cx="1480" cy="560" r="40" fill="none" stroke="{CORAL}" stroke-width="3" opacity="0"/>' for _ in range(3))
    names = (label(f"{sid}-n0", 300, 650, "pension fund", 22, CREAM, 700, "", "center") + label(f"{sid}-n1", 670, 650, "households", 22, CREAM, 700, "", "center")
             + label(f"{sid}-n2", 1480, 650, "the wider economy: shops, services, jobs", 24, CREAM, 700, "opacity:0", "center"))
    html = (bg(LIT) + head("SHARES WORK DIFFERENTLY", "The losses still travel", 110, 96, 1100, 46)
            + svg(floor_shadow(540, by, 380) + floor_shadow(1480, 620, 380) + owners + shops + dims + sp_svg + ripple)
            + meters.replace("top:600px", "top:690px") + names
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic owners and high street", 56, 30))
    js_ = [f"tl.set('#{sid}-sh0, #{sid}-sh1, #{sid}-sh2', {{ opacity: 1 }}, {a:.3f});",
           *[rev(f"#{sid}-sp{k}", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .1 + k * .12, a, .5) for k in range(3)], *sp_js,
           mv(f"#{sid}-sh0", {"y": -10}, t_pen - .1, .3), mv(f"#{sid}-sh0", {"y": 0}, t_pen + .25, .3),
           mv(f"#{sid}-sh1, #{sid}-sh2", {"y": -10}, t_hou - .2, .3), mv(f"#{sid}-sh1, #{sid}-sh2", {"y": 0}, t_hou + .15, .3),
           *[rev(f"#{sid}-m{k}", {"width": "90%"}, {"width": "38%"}, t_sav - .4 + k * .1, a, 1.0, "power2.inOut") for k in range(3)],
           *[mv(f"#{sid} .{sid}-c{k}-t", {"opacity": 0}, t_spe + .3 + k * .2, .01) for k in range(3) if k == 2],
           *[rev(f"#{sid}-sp{k}", {"filter": "brightness(1) saturate(1)"}, {"filter": "brightness(.45) saturate(.4)"}, t_los + k * .25, a, .8) for k in range(3)],
           rev(f"#{sid} .{sid}-rp", {"attr": {"r": 40}, "opacity": .9}, {"attr": {"r": 420}, "opacity": 0, "stagger": .5}, t_wid - .3, a, 1.6, "power1.out"),
           fade_up(f"#{sid}-n2", t_wid - .2, a)]
    _ = t_inc
    return html, "\n".join(js_)


def s15d(sid, a, b):
    """debt: the borrower defaults; the loss passes to the lender; the lender pulls credit from everyone else"""
    t_wit, t_can, t_def, t_los, t_len, t_cut, t_eve, t_spr = (W("With", 803.4), W("cannot", 804.8), W("defaults", 805.5), W("loss", 806.7),
                                                              W("lenders", 807.9), W("cut", 809.2), W("everyone", 810.4), W("spread.", 812.8))
    co = wrap(f"{sid}-co", ill("cloud", 300, 560, 200))
    bk = wrap(f"{sid}-bk", ill("bank", 900, 560, 220))
    others = [(1480, 330, "shop1", dict(model="house", shop=True, seed=321, col="#c9d4dc", band="#2e6a5a"), 130, "a shop"),
              (1700, 520, "house_a", dict(model="house", seed=301), 120, "a family"),
              (1460, 720, "clec_s", dict(model="clec", floors=3, lit=.7, seed=12), 140, "a small firm")]
    oth, credit, dims, olabs = "", "", "", ""
    for k, (x, y, n, o, h, lab) in enumerate(others):
        oth += wrap(f"{sid}-o{k}", ill(n, x, y, h, **o))
        credit += X.path(f"{sid}-cr{k}", f"M1000,{460 + (k - 1) * 30} C1180,{460 + (k - 1) * 30} 1250,{y - h / 2} {x - 110},{y - h / 2}", BLUE, 7)
        olabs += label(f"{sid}-ol{k}", x, y + 6, lab, 22, CREAM, 700, "", "center")
    loss = (f'<g id="{sid}-ls" opacity="0"><rect x="-40" y="-24" width="80" height="48" rx="6" fill="{CORAL}" stroke="#5a1a10" stroke-width="3"/>'
            f'<text y="9" text-anchor="middle" font-family="Inter" font-weight="900" font-size="22" fill="#2a0a06">LOSS</text></g>')
    ripple = "".join(f'<circle class="{sid}-rp" cx="900" cy="480" r="60" fill="none" stroke="{CORAL}" stroke-width="4" opacity="0"/>' for _ in range(3))
    html = (bg(LIT) + head("WITH DEBT", "How losses spread", 110, 96, 900, 46)
            + svg(floor_shadow(300, 560, 200) + floor_shadow(900, 560, 220) + co + bk + credit + oth + dims + ripple + loss)
            + label(f"{sid}-lb", 300, 580, "borrower", 24, CREAM, 700, "", "center") + label(f"{sid}-ll", 900, 580, "lender", 24, CREAM, 700, "", "center") + olabs
            + stamp(f"{sid}-df", 190, 330, "DEFAULT", CORAL, -8, 34)
            + label(f"{sid}-cb", 1180, 180, "lending cut back", 26, CORAL, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a generic borrower, lender and other customers", 56, 30))
    js_ = [rev(f"#{sid}-co, #{sid}-bk", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .05, a, .5),
           *[rev(f"#{sid}-o{k}", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .3 + k * .15, a, .5) for k in range(3)],
           *[X.draw(f"#{sid}-cr{k}", a + .5 + k * .2, a, .8, "power1.inOut") for k in range(3)],
           mv(f"#{sid}-co", {"filter": "grayscale(.8) brightness(.6)"}, t_can, .6),
           stamp_in(f"#{sid}-df", t_def - .1, a, -8),
           rev(f"#{sid}-ls", {"opacity": 0, "x": 300, "y": 430}, {"opacity": 1, "x": 300, "y": 430}, t_los - .3, a, .2),
           mv(f"#{sid}-ls", {"x": 900, "y": 430}, t_los - .1, 1.0, "power2.inOut"), mv(f"#{sid}-ls", {"scale": 1.3, "svgOrigin": "0 0"}, t_len, .3),
           mv(f"#{sid}-bk", {"y": 10}, t_len + .1, .25, "power2.in"), mv(f"#{sid}-bk", {"y": 0}, t_len + .35, .4),
           *[X.draw_more(f"#{sid}-cr{k}", t_cut + k * .35, .6, 1, "power2.in") for k in range(3)],
           fade_up(f"#{sid}-cb", t_cut, a),
           *[rev(f"#{sid}-o{k}", {"filter": "brightness(1) saturate(1)"}, {"filter": "brightness(.45) saturate(.4)"}, t_eve + k * .3, a, .8) for k in range(3)],
           rev(f"#{sid} .{sid}-rp", {"attr": {"r": 60}, "opacity": .9}, {"attr": {"r": 900}, "opacity": 0, "stagger": .45}, t_spr - .6, a, 1.8, "power1.out")]
    _ = t_wit
    return html, "\n".join(js_)


# ═══ q16 · commitments that outlast the technology ══════════════════════════════════════════════════════════════
YRX0, YRX1 = 360, 1720


def year_axis(idd, x0, x1, y, years, step, label_fn=lambda v: f"{v}", col="#55607a"):
    px = (x1 - x0) / years
    ticks = "".join(f'<line x1="{x0 + v * px:.1f}" x2="{x0 + v * px:.1f}" y1="{y}" y2="{y + 12}" stroke="{col}" stroke-width="2"/>'
                    f'<text x="{x0 + v * px:.1f}" y="{y + 38}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="20" fill="{MUTED}">{label_fn(v)}</text>'
                    for v in range(0, years + 1, step))
    return f'<g id="{idd}"><line x1="{x0}" x2="{x1}" y1="{y}" y2="{y}" stroke="{col}" stroke-width="3"/>{ticks}</g>', px


def s16a(sid, a, b):
    """a long loan bar runs under a chip; a newer chip arrives; the old one greys out; the loan bar does not move"""
    t_lon, t_com, t_rem, t_tec, t_out = W("long", 814.1), W("commitments", 815.4), W("remain", 816.7), W("technology", 818.6), W("outdated.", 819.9)
    ax, px = year_axis(f"{sid}-ax", YRX0, YRX1, 720, 20, 5, lambda v: f"year {v}")
    loan = (f'<rect id="{sid}-ln" x="{YRX0}" y="600" width="{15 * px:.0f}" height="60" rx="8" fill="url(#{sid}-gl)" stroke="#5a1a10" stroke-width="2"/>'
            f'<text id="{sid}-lt" x="{YRX0 + 24}" y="640" font-family="Inter" font-weight="800" font-size="26" fill="#2a0a06" opacity="0">LONG-TERM LOAN · illustrative term</text>')
    chip0 = wrap(f"{sid}-c0", ill("processor", YRX0 + 160, 520, 190))
    chip1 = wrap(f"{sid}-c1", ill("processor", YRX0 + 7 * px + 160, 520, 190, extra='style="filter:hue-rotate(160deg) saturate(1.4) brightness(1.15)"'))
    rp_svg, rp_js = stream(f"{sid}-rp", f"M{YRX0 + 20},690 L{YRX0 + 15 * px - 20:.0f},690", COIN_C, t_lon + 1.2, b - .1, a, b, 7, 2.6)
    html = (bg(LIT) + head("COMMITMENTS AND TECHNOLOGY", "The loan outlives the chip", 110, 96, 1100, 46)
            + svg(ax + loan + rp_svg + chip0 + chip1, grad(f"{sid}-gl", CORAL))
            + label(f"{sid}-l0", YRX0 + 60, 300, "today's chips", 24, CREAM, 700, "opacity:0") + label(f"{sid}-l1", int(YRX0 + 7 * px + 60), 300, "newer chips", 24, TEAL, 800, "opacity:0")
            + stamp(f"{sid}-ou", YRX0 + 60, 360, "OUTDATED", MUTED, -6, 26)
            + label(f"{sid}-st", int(YRX0 + 15 * px) + 20, 612, "still in place", 26, CORAL, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · timings illustrative", 56, 30))
    js_ = [rev(f"#{sid}-ax", {"opacity": 0}, {"opacity": 1}, a + .05, a, .4),
           rev(f"#{sid}-ln", {"attr": {"width": 0}}, {"attr": {"width": round(15 * px)}}, t_lon - .1, a, 1.4, "power2.inOut"),
           fade_up(f"#{sid}-lt", t_com, a),
           rev(f"#{sid}-c0", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_lon, a, .5), fade_up(f"#{sid}-l0", t_lon + .2, a),
           fade_up(f"#{sid}-st", t_rem, a), rp_js,
           rev(f"#{sid}-c1", {"opacity": 0, "x": 120}, {"opacity": 1, "x": 0}, t_tec - .2, a, .7, "power2.out"), fade_up(f"#{sid}-l1", t_tec + .2, a),
           mv(f"#{sid}-c0", {"filter": "grayscale(1) brightness(.55)"}, t_out - .3, .8), stamp_in(f"#{sid}-ou", t_out, a, -6),
           loop(f"#{sid}-c1", {"y": 0}, {"y": -6}, t_out + .5, b, .9, True)]
    return html, "\n".join(js_)


def s16b(sid, a, b):
    """a hall on a long loan; its earnings climb toward the original cost; newer chips arrive next door; the climb
    slows and stops short; the gap is what the owner still owes"""
    t_con, t_dat, t_loa, t_new, t_les, t_bef, t_ear, t_ori, t_own, t_dif = (W("Consider", 821.3), W("data", 821.9), W("loan.", 824.7), W("newer", 825.9),
                                                                         W("less", 828.1), W("before", 829.6), W("earned", 831.1), W("original", 832.0),
                                                                         W("owner", 833.6), W("difficulties.", 835.1))
    hall = wrap(f"{sid}-h", ill("dchall_l", 420, 640, 260, "", "dchall", w=170, d=150, h=70))
    nh = wrap(f"{sid}-nh", ill("dchall_s", 1500, 780, 150, "", "dchall", w=120, d=110, h=56, extra='style="filter:hue-rotate(150deg) saturate(1.5) brightness(1.2)"'))
    loan = f'<g id="{sid}-ld" opacity="0"><g transform="translate(640,360) rotate(8) scale(1.3)">{LOANDOC}</g></g>'
    MX0, MX1, MY = 860, 1740, 330
    meter = (f'<div id="{sid}-mt" style="position:absolute;left:{MX0}px;top:{MY - 80}px;width:{MX1 - MX0}px;opacity:0">'
             f'<div style="font:700 22px Inter;color:{MUTED};letter-spacing:.1em">EARNED BACK SO FAR</div>'
             f'<div style="position:relative;margin-top:12px;height:54px;border-radius:10px;background:#141e32;border:2px solid #2e3e5e;overflow:hidden">'
             f'<div id="{sid}-mb" style="position:absolute;left:0;top:0;bottom:0;width:0;background:linear-gradient(180deg,#5ae09a,{GREEN} 50%,#1e6a40)"></div></div>'
             f'<div style="position:absolute;right:-6px;top:22px;height:96px;border-left:4px dashed {GOLD}"></div>'
             f'<div style="position:absolute;right:0;top:124px;font:800 22px Inter;color:{GOLD}">original cost</div></div>')
    gap = (f'<div id="{sid}-gp" style="position:absolute;left:{MX0 + int(.56 * (MX1 - MX0))}px;top:{MY + 50}px;width:{int(.44 * (MX1 - MX0))}px;height:20px;'
           f'border:3px solid {CORAL};border-top:none;opacity:0"></div>'
           + label(f"{sid}-gl", MX0 + int(.78 * (MX1 - MX0)), MY + 160, "not yet earned back · the loan is still owed", 24, CORAL, 800, "opacity:0", "center"))
    leds = "".join(f'<circle class="{sid}-led" cx="{330 + i * 26}" cy="{520 - i * 4}" r="4" fill="{GREEN}"/>' for i in range(6))
    html = (bg(LIT) + head("CONSIDER A DATA CENTRE", "Overtaken before it pays back", 110, 96, 1100, 46)
            + svg(floor_shadow(420, 640, 300) + floor_shadow(1500, 780, 170) + hall + leds + nh + loan) + meter + gap
            + label(f"{sid}-nl", 1500, 800, "newer processors, next door", 24, TEAL, 800, "opacity:0", "center")
            + label(f"{sid}-hl", 420, 670, "financed with a long-term loan", 24, CREAM, 700, "opacity:0", "center")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a generic data centre; proportions illustrative", 56, 30))
    K = [[a, 0, "l"], [t_dat, 0, "l"], [t_new + .2, .3, "l"], [t_les + .2, .42, "l"], [t_ori, .54, "s"], [b + 1, .56, "s"]]
    js_ = [rev(f"#{sid}-h", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_con - .1, a, .6), fade_up(f"#{sid}-hl", t_dat, a),
           rev(f"#{sid}-ld", {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0}, t_loa - .4, a, .45, "back.out(1.6)"),
           fade_up(f"#{sid}-mt", t_dat + .3, a),
           driver(a, b, f"mb.style.width = (I(K, t) * 100).toFixed(2) + '%';", INTERP + f" const K = {js(K)}, mb = document.getElementById('{sid}-mb');"),
           rev(f"#{sid}-nh", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_new - .2, a, .6, "power2.out"), fade_up(f"#{sid}-nl", t_new + .2, a),
           loop(f"#{sid} .{sid}-led", {"opacity": 1}, {"opacity": .35}, a, t_les, .4, True),
           mv(f"#{sid} .{sid}-led", {"opacity": .2}, t_les, .5), mv(f"#{sid}-h", {"filter": "brightness(.7) saturate(.6)"}, t_les, .8),
           rev(f"#{sid}-gp", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1}, t_own - .2, a, .6),
           fade_up(f"#{sid}-gl", t_dif - .3, a)]
    _ = (t_bef, t_ear)
    return html, "\n".join(js_)


def s16c(sid, a, b):
    """two lines diverge: what the technology can do rises; what the original investment is worth falls"""
    t_tec, t_imp, t_eco, t_ori, t_det = W("technology", 836.8), W("improved.", 838.2), W("economics", 839.8), W("original", 841.1), W("deteriorated.", 843.2)
    X0, X1, Y0 = 300, 1380, 760
    tech = [[X0 + u * (X1 - X0), Y0 - 60 - 420 * (u ** 1.35), 0] for u in [i / 24 for i in range(25)]]
    econ = [[X0 + u * (X1 - X0), Y0 - 420 + 330 * (u ** 1.1), 0] for u in [i / 24 for i in range(25)]]
    tech = [[round(x, 1), round(y, 1), 0] for x, y, _ in tech]
    econ = [[round(x, 1), round(y, 1), 0] for x, y, _ in econ]
    chip = wrap(f"{sid}-ci", ill("processor", 0, 0, 90))
    hall = wrap(f"{sid}-hi", ill("dchall_s", 0, 0, 90, "", "dchall", w=120, d=110, h=56))
    s = svg(f'<line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/><line x1="{X0}" x2="{X0}" y1="{Y0}" y2="260" stroke="#55607a" stroke-width="3"/>'
            f'<text x="{X1}" y="{Y0 + 40}" text-anchor="end" font-family="Inter" font-weight="600" font-size="22" fill="{MUTED}">time →</text>'
            f'<path id="{sid}-tl" d="M{tech[0][0]},{tech[0][1]}" fill="none" stroke="{TEAL}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path id="{sid}-el" d="M{econ[0][0]},{econ[0][1]}" fill="none" stroke="{CORAL}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<g id="{sid}-cw" opacity="0">{chip}</g><g id="{sid}-hw" opacity="0">{hall}</g>')
    html = (bg(LIT) + head("TWO DIFFERENT STORIES", "Better technology, worse economics", 110, 96, 1100, 46) + s
            + label(f"{sid}-t1", 1420, int(tech[-1][1]) - 20, "what the technology can do", 28, TEAL, 800, "opacity:0")
            + label(f"{sid}-t2", 1420, int(econ[-1][1]) - 20, "what the original investment<br>is worth", 28, CORAL, 800, "opacity:0;white-space:normal;width:440px")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · schematic, no scale", 56, 30))
    ride = lambda wid: (f"const w_ = document.getElementById('{wid}'); w_.setAttribute('transform', 'translate(' + x + ',' + (y - 6) + ')');")
    js_ = [rev(f"#{sid}-cw", {"opacity": 0}, {"opacity": 1}, t_tec - .2, a, .35),
           X.trace(f"{sid}-tl", tech, t_tec - .2, t_imp + .9 - t_tec, "power1.inOut", ride(f"{sid}-cw")),
           rev(f"#{sid}-hw", {"opacity": 0}, {"opacity": 1}, t_eco - .3, a, .35),
           X.trace(f"{sid}-el", econ, t_eco - .3, t_det + .8 - t_eco, "power1.inOut", ride(f"{sid}-hw")),
           fade_up(f"#{sid}-t1", t_imp, a), fade_up(f"#{sid}-t2", t_det, a)]
    _ = t_ori
    return html, "\n".join(js_)


def s16d(sid, a, b):
    """one ruler of years: the building and its power connections run for decades; the chips 1–3 years (ESTIMATE),
    with a faint tail where older chips still do lighter work"""
    t_bui, t_pow, t_dec, t_chi, t_mar, t_one, t_thr, t_old, t_les = (W("building", 847.4), W("power", 848.0), W("decades.", 850.2), W("chips", 851.9),
                                                                     W("Market", 854.9), W("one", 860.7), W("three", 861.1), W("older", 862.6), W("less", 864.9))
    X0, X1, YRS = 560, 1760, 30
    ax, px = year_axis(f"{sid}-ax", X0, X1, 760, YRS, 5, lambda v: f"{v} yrs" if v else "0")
    defs = grad(f"{sid}-gb", BLUE) + grad(f"{sid}-gc", TEAL) + hatch(f"{sid}-hc", TEAL, .5) + (
        f'<linearGradient id="{sid}-fade" x1="0" x2="1"><stop offset=".75" stop-color="{BLUE}"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></linearGradient>')
    rows = (f'<rect id="{sid}-b0" x="{X0}" y="370" width="0" height="64" rx="8" fill="url(#{sid}-fade)"/>'
            f'<rect id="{sid}-c0" x="{X0}" y="600" width="0" height="64" rx="8" fill="url(#{sid}-gc)"/>'
            f'<rect id="{sid}-c1" x="{X0 + px:.1f}" y="600" width="0" height="64" rx="0" fill="url(#{sid}-hc)" stroke="{TEAL}" stroke-width="2" stroke-dasharray="8 6"/>'
            f'<rect id="{sid}-c2" x="{X0 + 3 * px:.1f}" y="616" width="0" height="32" rx="6" fill="{TEAL}" opacity=".18"/>')
    icons = (wrap(f"{sid}-i0", ill("dchall_s", 230, 460, 140, "", "dchall", w=120, d=110, h=56) + ill("pylon", 430, 470, 170, "", "pylon", h=120))
             + wrap(f"{sid}-i1", ill("processor", 330, 680, 120)))
    pw_svg, pw_js = stream(f"{sid}-pw", f"M470,402 L{X1},402", A2.PULSE, a + .5, b - .1, a, b, 8, 3.2)
    html = (bg(LIT) + head("HOW LONG THINGS LAST", "Decades for the building, a few years for the chips", 110, 96, 1400, 46)
            + svg(ax + rows + pw_svg + icons, defs)
            + label(f"{sid}-l0", X0 + 20, 320, "building and power connections: decades", 26, BLUE, 800, "opacity:0")
            + label(f"{sid}-l1", X0 + 20, 548, "advanced chips: about 1–3 years of economic life (ESTIMATE)", 26, TEAL, 800, "opacity:0")
            + label(f"{sid}-l2", int(X0 + 3 * px) + 20, 676, "older chips: less demanding work", 22, MUTED, 700, "opacity:0")
            + grain(sid, .1) + EF.badge("FORECAST", f"Market estimates cited by the {ECB} · building lifetimes illustrative", 56, 30))
    js_ = [rev(f"#{sid}-ax", {"opacity": 0}, {"opacity": 1}, a + .05, a, .4),
           rev(f"#{sid}-i0", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_bui - .2, a, .5),
           rev(f"#{sid}-b0", {"attr": {"width": 0}}, {"attr": {"width": X1 - X0}}, t_pow - .2, a, t_dec + .6 - t_pow, "power1.inOut"),
           fade_up(f"#{sid}-l0", t_dec - .2, a),
           rev(f"#{sid}-i1", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_chi - .2, a, .5),
           fade_up(f"#{sid}-l1", t_mar, a),
           rev(f"#{sid}-c0", {"attr": {"width": 0}}, {"attr": {"width": round(px, 1)}}, t_one - .2, a, .4, "power2.out"),
           rev(f"#{sid}-c1", {"attr": {"width": 0}}, {"attr": {"width": round(2 * px, 1)}}, t_thr - .2, a, .5, "power2.out"),
           rev(f"#{sid}-c2", {"attr": {"width": 0}}, {"attr": {"width": round(4 * px, 1)}}, t_old - .1, a, 1.4, "power1.out"),
           fade_up(f"#{sid}-l2", t_les - .2, a),
           loop(f"#{sid}-c0", {"opacity": 1}, {"opacity": .7}, t_thr + .5, b, .6, True), pw_js,
           loop(f"#{sid}-i1", {"filter": "brightness(1)"}, {"filter": "brightness(1.35)"}, t_chi + .4, b, .5, True)]
    return html, "\n".join(js_)


DEP_X0, DEP_W = 560, 1020          # the servers' cost as one bar; split into yearly slices


def dep_rows(sid, show3=True):
    """2020: 3 slices; now: 6 slices; each slice a year's expense"""
    out = ""
    for row, (n, y, col, lab) in enumerate(((6, 300, TEAL, "now: spread over 6 years"), (3, 460, BLUE, "2020: spread over 3 years"))):
        if row == 1 and not show3:
            continue
        w = DEP_W / n
        out += f'<g id="{sid}-r{row}" opacity="0">' + "".join(
            f'<rect class="{sid}-s{row}" id="{sid}-s{row}{k}" x="{DEP_X0 + k * w + 3:.1f}" y="{y}" width="{w - 6:.1f}" height="76" rx="8" fill="url(#{sid}-g{row})" stroke="#0a0e16" stroke-width="1.5"/>'
            f'<text x="{DEP_X0 + k * w + w / 2:.1f}" y="{y + 48}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="#08121e">year {k + 1}</text>'
            for k in range(n)) + f'<text x="{DEP_X0 - 24}" y="{y + 46}" text-anchor="end" font-family="Inter" font-weight="800" font-size="24" fill="{col}">{lab}</text></g>'
    return out


def s16e(sid, a, b):
    """the servers' cost spread over 6 years, up from 3 in 2020: each year's slice halves; reported profit rises —
    reasonable if they really last that long"""
    t_acc, t_spr, t_six, t_thr, t_low, t_rai, t_rea, t_las = (W("accounts,", 867.1), W("spread", 870.2), W("six", 872.1), W("three", 873.7),
                                                              W("lowers", 876.2), W("raises", 878.2), W("reasonable", 880.5), W("lasts", 882.4))
    rack = wrap(f"{sid}-rk", ill("rack", 250, 840, 230))
    defs = grad(f"{sid}-g0", TEAL) + grad(f"{sid}-g1", BLUE) + grad(f"{sid}-gp", GREEN) + grad(f"{sid}-ge", CORAL)
    PY = 640
    pnl = (f'<g id="{sid}-pn" opacity="0"><text x="{DEP_X0}" y="{PY - 14}" font-family="Inter" font-weight="700" font-size="22" fill="{MUTED}" letter-spacing="2">THIS YEAR · illustrative</text>'
           f'<rect id="{sid}-ex" x="{DEP_X0}" y="{PY}" width="{DEP_W / 3:.1f}" height="56" rx="6" fill="url(#{sid}-ge)"/>'
           f'<text x="{DEP_X0 - 24}" y="{PY + 37}" text-anchor="end" font-family="Inter" font-weight="800" font-size="24" fill="{CORAL}">yearly expense</text>'
           f'<rect id="{sid}-pf" x="{DEP_X0}" y="{PY + 70}" width="300" height="56" rx="6" fill="url(#{sid}-gp)"/>'
           f'<text x="{DEP_X0 - 24}" y="{PY + 107}" text-anchor="end" font-family="Inter" font-weight="800" font-size="24" fill="{GREEN}">reported profit</text></g>')
    cond = (f'<div id="{sid}-cd" style="position:absolute;left:1300px;top:690px;width:500px;padding:12px 18px;border-radius:10px;border:2px solid {GOLD};'
            f'background:rgba(30,24,8,.8);font:700 24px/1.3 Inter;color:{CREAM};opacity:0">✓ reasonable <span style="color:{GOLD}">if the servers really last 6 years</span></div>')
    cs_svg, cs_js = stream(f"{sid}-cs", f"M250,600 C250,420 420,338 {DEP_X0 - 10},338", COIN, t_acc + .3, t_spr + 1.2, a, b, 5, 1.6)
    ph_svg, ph_js = playhead(f"{sid}-ph", DEP_X0, DEP_X0 + DEP_W, 280, 556, t_spr + 1.0, b - .3, a, b)
    html = (bg(LIT) + head("IN THE ACCOUNTS", "Six years instead of three", 110, 96, 1000, 46)
            + svg(floor_shadow(250, 840, 120) + rack + dep_rows(sid) + pnl + cs_svg + ph_svg, defs) + cond
            + label(f"{sid}-rl", 250, 856, "the servers' cost", 24, CREAM, 700, "opacity:0", "center")
            + grain(sid, .1) + EF.badge("SOURCE", f"{ECB}: most large cloud companies · amounts illustrative", 56, 30))
    js_ = [rev(f"#{sid}-rk", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_acc - .2, a, .5), fade_up(f"#{sid}-rl", t_acc, a),
           rev(f"#{sid}-r0", {"opacity": 0}, {"opacity": 1}, t_spr - .2, a, .3),
           rev(f"#{sid} .{sid}-s0", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1, "stagger": .12}, t_spr, a, .35, "power2.out"),
           mv(f"#{sid}-s05", {"scale": 1.06, "transformOrigin": "50% 50%"}, t_six - .1, .25), mv(f"#{sid}-s05", {"scale": 1}, t_six + .2, .3),
           rev(f"#{sid}-r1", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_thr - .3, a, .45),
           rev(f"#{sid}-pn", {"opacity": 0}, {"opacity": 1}, t_low - .6, a, .4),
           rev(f"#{sid}-ex", {"attr": {"width": round(DEP_W / 3, 1)}}, {"attr": {"width": round(DEP_W / 6, 1)}}, t_low, a, .9, "power2.inOut"),
           rev(f"#{sid}-s10", {"opacity": 1}, {"opacity": .45}, t_low, a, .5),
           rev(f"#{sid}-pf", {"attr": {"width": 300}}, {"attr": {"width": round(300 + DEP_W / 6, 1)}}, t_rai - .1, a, .9, "power2.inOut"),
           rev(f"#{sid}-cd", {"opacity": 0, "x": 30}, {"opacity": 1, "x": 0}, t_rea - .2, a, .5),
           loop(f"#{sid} .{sid}-s0", {"opacity": 1}, {"opacity": .75, "stagger": .1}, t_las, b, .5, True), cs_js, ph_js]
    return html, "\n".join(js_)


def s16f(sid, a, b):
    """the servers lose value faster than their six slices assume: profit overstated, the later slices fall in as a
    write-down, and the coral loan bar runs on past them all"""
    t_obs, t_fas, t_tod, t_ove, t_wri, t_deb, t_out, t_rep = (W("obsolete", 885.5), W("faster", 886.1), W("today's", 888.1), W("overstated", 889.4),
                                                              W("write", 890.7), W("debt", 893.0), W("outlasts", 895.0), W("repaid.", 897.8))
    FX0 = 330
    defs = grad(f"{sid}-g0", TEAL) + grad(f"{sid}-gl", CORAL) + hatch(f"{sid}-ho", CORAL, .6)
    w = DEP_W / 6
    slices = "".join(f'<rect id="{sid}-s{k}" x="{FX0 + k * w + 3:.1f}" y="300" width="{w - 6:.1f}" height="76" rx="8" fill="url(#{sid}-g0)" stroke="#0a0e16" stroke-width="1.5"/>'
                     f'<text id="{sid}-st{k}" x="{FX0 + k * w + w / 2:.1f}" y="348" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="#08121e">year {k + 1}</text>'
                     for k in range(6))
    value = [[round(FX0 + u * DEP_W, 1), round(250 - 0 * u, 1), 0] for u in (0,)]
    vpts = [[round(FX0 + (i / 30) * DEP_W, 1), round(250 + 180 * min(1, (i / 30) * 6 / 2.5) ** .8, 1), 0] for i in range(31)]
    over = (f'<rect id="{sid}-ov" x="{FX0 + 3}" y="270" width="{w - 6:.1f}" height="30" rx="4" fill="url(#{sid}-ho)" stroke="{CORAL}" stroke-width="2" opacity="0"/>'
            f'<rect id="{sid}-ov2" x="{FX0 + w + 3:.1f}" y="270" width="{w - 6:.1f}" height="30" rx="4" fill="url(#{sid}-ho)" stroke="{CORAL}" stroke-width="2" opacity="0"/>')
    wd = (f'<g id="{sid}-wd" opacity="0"><rect x="{FX0 + 3 * w + 3:.1f}" y="300" width="{3 * w - 6:.1f}" height="76" rx="8" fill="#3a1410" stroke="{CORAL}" stroke-width="4"/>'
          f'<text x="{FX0 + 4.5 * w:.1f}" y="348" text-anchor="middle" font-family="Inter" font-weight="900" font-size="28" fill="{CORAL}" letter-spacing="3">WRITE-DOWN</text></g>')
    loan = (f'<rect id="{sid}-ln" x="{FX0}" y="560" width="{DEP_W * 8 / 6:.0f}" height="62" rx="8" fill="url(#{sid}-gl)" stroke="#5a1a10" stroke-width="2"/>'
            f'<text x="{FX0 + 20}" y="600" font-family="Inter" font-weight="800" font-size="24" fill="#2a0a06">the debt that paid for them · illustrative term</text>')
    ax, _ = year_axis(f"{sid}-ax", FX0, FX0 + DEP_W * 8 / 6, 680, 8, 1, lambda v: f"yr {v}")
    ph_svg, ph_js = playhead(f"{sid}-ph", FX0, FX0 + DEP_W * 8 / 6, 250, 666, a + .3, b - .2, a, b)
    s = svg(slices + over + wd + f'<g id="{sid}-lg" opacity="0">{loan}</g>' + ax + ph_svg
            + f'<path id="{sid}-vl" d="M{vpts[0][0]},{vpts[0][1]}" fill="none" stroke="{CREAM}" stroke-width="5" stroke-dasharray="2 0"/>'
            + f'<circle id="{sid}-vd" cx="{vpts[0][0]}" cy="{vpts[0][1]}" r="8" fill="{CREAM}" opacity="0"/>', defs)
    html = (bg(LIT) + head("IF THEY AGE FASTER", "Profits overstated, debt still due", 110, 96, 1100, 46) + s
            + label(f"{sid}-vlb", FX0 + 10, 206, "what the servers are really worth", 24, CREAM, 700, "opacity:0")
            + label(f"{sid}-ovl", FX0 - 10, 226, "", 1, CREAM)
            + tag(f"{sid}-ot", 1360, 220, "today's profits: overstated", CORAL, 22, extra="opacity:0")
            + label(f"{sid}-sr", int(FX0 + DEP_W * 8 / 6) - 200, 636, "still to be repaid", 24, CORAL, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a hypothetical case; timings illustrative", 56, 30))
    js_ = [f"tl.set('#{sid}-ax', {{ opacity: 1 }}, {a:.3f});", ph_js,
           rev(f"#{sid}-vd", {"opacity": 0}, {"opacity": 1}, t_obs - .3, a, .2), fade_up(f"#{sid}-vlb", t_obs - .3, a),
           X.trace(f"{sid}-vl", vpts, t_obs - .2, t_fas + 1.4 - t_obs, "power1.out",
                   f"const d_ = document.getElementById('{sid}-vd'); d_.setAttribute('cx', x); d_.setAttribute('cy', y);"),
           rev(f"#{sid}-ov, #{sid}-ov2", {"opacity": 0, "scaleY": 0, "transformOrigin": "50% 100%"}, {"opacity": 1, "scaleY": 1, "stagger": .2}, t_tod - .1, a, .4),
           fade_up(f"#{sid}-ot", t_ove - .2, a),
           *[mv(f"#{sid}-s{k}, #{sid}-st{k}", {"opacity": 0, "y": 40}, t_wri - .2 + (k - 3) * .1, .35, "power2.in") for k in range(3, 6)],
           rev(f"#{sid}-wd", {"opacity": 0, "scale": 1.3, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, t_wri + .2, a, .4, "back.out(2)"),
           rev(f"#{sid}-lg", {"opacity": 0, "x": -60}, {"opacity": 1, "x": 0}, t_deb - .3, a, .6),
           mv(f"#{sid}-ln", {"filter": "drop-shadow(0 0 18px rgba(232,104,80,.7))"}, t_out, .5),
           fade_up(f"#{sid}-sr", t_rep - .6, a)]
    _ = value
    return html, "\n".join(js_)


def s16g(sid, a, b):
    """a fast belt of chip generations above; a fixed coral beam of commitments below; a cable between them pulls taut"""
    t_cre, t_fun, t_ten, t_rap, t_evo, t_fin, t_com, t_bui = (W("creates", 899.1), W("fundamental", 899.8), W("tension", 900.3), W("rapid", 901.8),
                                                              W("evolution", 902.2), W("financial", 905.5), W("commitments", 906.1), W("build", 908.0))
    p = fig("processor", None, 110)
    chips = "".join(f'<g class="{sid}-ch" id="{sid}-ch{k}">' + put(p, 0, 0, 110) + '</g>' for k in range(6))
    belt = (f'<rect x="200" y="400" width="1520" height="20" rx="10" fill="#2a3446" stroke="#4a5a7a" stroke-width="2"/>'
            + "".join(f'<circle cx="{x}" cy="410" r="22" fill="#3a465a" stroke="#8a98b4" stroke-width="3"/>' for x in (210, 1710)))
    beam = (f'<rect id="{sid}-bm" x="320" y="640" width="1280" height="70" rx="8" fill="url(#{sid}-gl)" stroke="#5a1a10" stroke-width="2"/>'
            + "".join(f'<path d="M{x},{710} l-18,40 h36 z" fill="#55607a"/>' for x in (420, 1500)))
    cable = f'<path id="{sid}-cb" d="M960,420 Q960,530 960,640" fill="none" stroke="{GOLD}" stroke-width="6"/>'
    s = svg(belt + chips + beam + cable, grad(f"{sid}-gl", CORAL))
    html = (bg(LIT) + head("A FUNDAMENTAL TENSION", "Fast technology, fixed commitments", 110, 96, 1200, 46) + s
            + label(f"{sid}-l0", 220, 470, "the rapid evolution of AI: new chip generations", 26, TEAL, 800, "opacity:0")
            + label(f"{sid}-l1", 340, 724, "", 1)
            + label(f"{sid}-l2", 960, 660, "the financial commitments to build it", 26, "#2a0a06", 800, "opacity:0", "center")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · schematic", 56, 30))
    body = (f"const sp = t < {t_rap:.3f} ? .35 : .35 + Math.min(1, (t - {t_rap:.3f}) / 1.2) * .9, ph = (t - {a:.3f}) * 0 + P(t);"
            f" for (let k = 0; k < C.length; k++) {{ let u = ((ph + k / C.length) % 1 + 1) % 1, x = 240 + u * 1440; C[k].setAttribute('transform', 'translate(' + x + ',400)');"
            f" C[k].setAttribute('opacity', Math.min(1, Math.min(u, 1 - u) * 10)); C[k].style.filter = 'hue-rotate(' + (k * 55) + 'deg)'; }}"
            f" const pull = Math.min(1, Math.max(0, (t - {t_ten - .3:.3f}) / .6)), sway = Math.sin(t * 9) * 26 * (1 - pull * .7) * Math.min(1, Math.max(0, t - {a + .3:.3f}));"
            f" cb.setAttribute('d', 'M' + (960 + sway) + ',420 Q' + (960 + sway * .5) + ',' + (530 + 60 * (1 - pull)) + ' 960,640');"
            f" cb.setAttribute('stroke-width', 6 + pull * 3);")
    pre = (f"const C = [...document.querySelectorAll('#{sid} .{sid}-ch')], cb = document.getElementById('{sid}-cb');"
           f" const P = t => {{ const t0 = {a:.3f}, t1 = {t_rap:.3f}; return t < t1 ? (t - t0) * .06 : (t1 - t0) * .06 + (t - t1) * .06 + Math.max(0, t - t1 - .6) * .1; }};")
    js_ = [driver(a, b, body, pre),
           rev(f"#{sid}-bm", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .1, a, .5),
           fade_up(f"#{sid}-l0", t_rap - .2, a), fade_up(f"#{sid}-l2", t_fin - .2, a),
           mv(f"#{sid}-bm", {"filter": "drop-shadow(0 0 20px rgba(232,104,80,.6))"}, t_com, .5)]
    _ = (t_cre, t_fun, t_evo, t_bui)
    return html, "\n".join(js_)


# ═══ q17 · how big, by which measure ════════════════════════════════════════════════════════════════════════════
M4 = [("infrastructure being built", GOLD), ("market value of tech companies", GREEN), ("debt behind the expansion", CORAL), ("price vs underlying value", BLUE)]
M4X = [110, 545, 980, 1415]


def m4_card(sid, k, inner_svg, dim=False):
    n, c = M4[k]
    return (f'<div id="{sid}-m{k}" style="position:absolute;left:{M4X[k]}px;top:220px;width:400px;height:560px;border-radius:16px;'
            f'background:linear-gradient(180deg,#17223a,#0c1322);border:2px solid {c};box-shadow:0 24px 48px rgba(0,0,0,.5);opacity:{0 if not dim else .5}">'
            f'<svg width="400" height="300" viewBox="0 0 400 300" style="position:absolute;left:0;top:10px">{inner_svg}</svg>'
            f'<div style="position:absolute;left:22px;right:22px;top:316px;font:800 28px/1.2 Inter;color:{c}">{n}</div>'
            f'<svg width="400" height="160" viewBox="0 0 400 160" style="position:absolute;left:0;top:390px">'
            f'<path d="M80,130 A120,120 0 0 1 320,130" fill="none" stroke="#2e3e5e" stroke-width="18"/>'
            f'<path d="M80,130 A120,120 0 0 1 320,130" fill="none" stroke="{c}" stroke-width="18" stroke-dasharray="4 18" opacity=".6"/>'
            f'<g id="{sid}-nd{k}"><line x1="200" y1="130" x2="200" y2="30" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/><circle cx="200" cy="130" r="12" fill="{CREAM}"/></g></svg></div>')


def s17a(sid, a, b):
    """four measuring instruments, revealed on their words; their needles settle at four different readings"""
    t_ans, t_mea, t_inf, t_mar, t_deb, t_dif, t_dif2 = (W("answer", 911.4), W("measure", 913.4), W("infrastructure", 917.5), W("market", 919.9),
                                                         W("debt", 924.0), W("difference", 926.8), W("different", 934.7))
    p_cr, p_hl, p_bk = fig("crane", None, 200), fig("dchall_s", "dchall", 120, w=120, d=110, h=56), fig("bank", None, 150)
    rnd = random.Random(9)
    pl = "M30,240 " + " ".join(f"L{30 + i * 17},{240 - i * 8 - rnd.uniform(-14, 14):.0f}" for i in range(1, 21))
    ins = [put(p_hl, 160, 270, 120) + put(p_cr, 280, 280, 240),
           f'<rect x="20" y="40" width="360" height="240" rx="10" fill="#0e1626"/><path d="{pl}" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round"/>',
           put(p_bk, 200, 270, 160) + "".join(f'<g transform="translate({90 + k * 26},{200 - k * 10}) rotate({-8 + k * 5}) scale(.7)">{LOANDOC}</g>' for k in range(3)),
           f'<rect x="90" y="60" width="90" height="210" rx="6" fill="{GOLD}"/><rect x="220" y="150" width="90" height="120" rx="6" fill="none" stroke="{BLUE}" stroke-width="4" stroke-dasharray="10 7"/>'
           f'<path d="M190,60 h20 v90 h-20" fill="none" stroke="{CREAM}" stroke-width="3"/><text x="220" y="110" font-family="Inter" font-weight="800" font-size="24" fill="{CREAM}">gap?</text>'
           f'<text x="135" y="296" text-anchor="middle" font-family="Inter" font-weight="700" font-size="20" fill="{MUTED}">price</text>'
           f'<text x="265" y="296" text-anchor="middle" font-family="Inter" font-weight="700" font-size="20" fill="{MUTED}">value</text>']
    cards = "".join(m4_card(sid, k, ins[k]) for k in range(4))
    ticks = "".join(f'<line x1="{-300 + k * 20}" x2="{-300 + k * 20}" y1="0" y2="{18 if k % 5 == 0 else 10}" stroke="#3a2c10" stroke-width="2"/>' for k in range(31))
    intro = svg(f'<g id="{sid}-in"><g id="{sid}-bw"><g transform="translate(960,470) scale(1.5)">{BUBBLE}</g></g>'
                f'<g transform="translate(960,700)"><g id="{sid}-tp"><rect x="-310" y="-4" width="620" height="40" rx="4" fill="#e8c860" stroke="#6a5020" stroke-width="2"/>{ticks}</g></g>'
                f'<text x="960" y="790" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="40" fill="{CREAM}">how big? measured how?</text></g>', BUB_DEF)
    html = (bg(LIT) + head("IS IT BIGGER?", "It depends what you measure", 110, 96, 1100, 46) + intro + cards
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · four ways to measure a bubble; needles schematic", 56, 30))
    ends = (62, -30, 48, 5)
    js_ = [rev(f"#{sid}-in", {"opacity": 0}, {"opacity": 1}, a + .1, a, .5),
           rev(f"#{sid}-bw", {"scale": .4, "svgOrigin": "960 470"}, {"scale": 1, "svgOrigin": "960 470"}, a + .1, a, 1.0, "elastic.out(1,.6)"),
           loop(f"#{sid}-bw", {"y": 0}, {"y": -14}, a + 1.1, t_inf - .3, .9, True),
           loop(f"#{sid}-tp", {"x": -40}, {"x": 40}, a + .4, t_inf - .3, 1.1, True),
           mv(f"#{sid}-in", {"opacity": 0}, t_inf - .7, .4)]
    for k, t in enumerate((t_inf, t_mar, t_deb, t_dif)):
        js_ += [rev(f"#{sid}-m{k}", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t - .3, a, .5, "power2.out"),
                rev(f"#{sid}-nd{k}", {"rotation": -70, "svgOrigin": "200 130"}, {"rotation": 0, "svgOrigin": "200 130"}, t, a, .6),
                loop(f"#{sid}-nd{k}", {"rotation": -8, "svgOrigin": "200 130"}, {"rotation": 8, "svgOrigin": "200 130"}, t + .6, t_dif2 - .2, .5 + k * .07, True),
                mv(f"#{sid}-nd{k}", {"rotation": ends[k], "svgOrigin": "200 130"}, t_dif2 - .1 + k * .12, .7, "back.out(1.6)")]
    _ = (t_ans, t_mea)
    return html, "\n".join(js_)


BY0, BS = 760, 120                 # % of GDP chart: zero line, px per 1 percentage point
BXA, BXI, BWD = 620, 1020, 220


def gdp_chart(sid, ai_h=None):
    defs = grad(f"{sid}-gi", BLUE) + hatch(f"{sid}-ha", GOLD, .45)
    grid = "".join(f'<line x1="520" x2="1340" y1="{BY0 - v * BS}" y2="{BY0 - v * BS}" stroke="#22304a" stroke-width="1.5"/>'
                   f'<text x="508" y="{BY0 - v * BS + 7}" text-anchor="end" font-family="Inter" font-weight="600" font-size="20" fill="{MUTED}">{v}%</text>' for v in (1, 2, 3, 4))
    ai = (f'<rect id="{sid}-ai" x="{BXA}" y="{BY0}" width="{BWD}" height="0" fill="url(#{sid}-ha)" stroke="{GOLD}" stroke-width="4" stroke-dasharray="14 9"/>'
          f'<g id="{sid}-up" opacity="0"><path d="M{BXA + BWD + 44},{BY0 - 3 * BS + 40} l0,-80 m-18,22 l18,-22 l18,22" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round"/>'
          f'<text x="{BXA + BWD + 70}" y="{BY0 - 3 * BS + 10}" font-family="Inter" font-weight="800" font-size="22" fill="{GOLD}">more than</text></g>')
    net = bar3(f"{sid}-in", BXI, BWD, BLUE, 22, f"url(#{sid}-gi)")
    base = f'<line x1="520" x2="1340" y1="{BY0}" y2="{BY0}" stroke="#8a98b4" stroke-width="3"/>'
    labs = (f'<text x="{BXA + BWD / 2}" y="{BY0 + 36}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="24" fill="{GOLD}">AI build-out</text>'
            f'<text x="{BXA + BWD / 2}" y="{BY0 + 64}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="20" fill="{MUTED}">2025–2032 · ESTIMATE</text>'
            f'<text x="{BXI + BWD / 2}" y="{BY0 + 36}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="24" fill="{BLUE}">internet boom</text>'
            f'<text x="{BXI + BWD / 2}" y="{BY0 + 64}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="20" fill="{MUTED}">1996–2003</text>')
    vals = (f'<div id="{sid}-va" style="position:absolute;left:{BXA - 20}px;top:{BY0 - 3 * BS - 64}px;width:{BWD + 40}px;text-align:center;font:800 46px Fraunces;color:{GOLD};opacity:0">&gt;3%</div>'
            f'<div id="{sid}-vi" style="position:absolute;left:{BXI - 20}px;top:{BY0 - 1.1 * BS - 64:.0f}px;width:{BWD + 40}px;text-align:center;font:800 46px Fraunces;color:{BLUE};opacity:0">1.1%</div>')
    yl = label(f"{sid}-yl", 520, 250, "investment, share of US economic output (GDP) per year", 22, MUTED, 600, "")
    return svg(grid + base + ai + net + labs, defs) + vals + yl


def s17b(sid, a, b):
    """the ECB-cited estimate as an outline bar beyond 3% a year; the internet boom's 1.1% as a solid, lit bar"""
    t_sta, t_res, t_nov, t_est, t_3, t_eac, t_com, t_int, t_11 = (W("Start", 936.2), W("Research", 938.5), W("November", 941.8), W("estimated", 943.8),
                                                                  W("3%", 947.5), W("each", 950.3), W("comparison,", 955.0), W("internet", 956.2), W("1.1%.", 962.4))
    src = source_card(f"{sid}-src", 1400, 250, "EUROPEAN CENTRAL BANK", "Financial Stability Review", "Nov 2026 · research it cites: NBER WP 35865", 420)
    iv_svg, iv_js = stream(f"{sid}-iv", "M120,520 Q150,640 250,690", BUNDLE, a + .4, b - .1, a, b, 5, 1.6)
    site = svg(iv_svg + floor_shadow(300, 760, 150) + wrap(f"{sid}-st", ill("dchall_s", 260, 760, 110, "", "dchall", w=120, d=110, h=56)) + wrap(f"{sid}-cr", ill("crane", 380, 760, 260)))
    html = (bg(LIT) + head("MEASURE 1 · INFRASTRUCTURE", "Bigger, relative to the economy", 110, 96, 1200, 46) + site + gdp_chart(sid) + src
            + label(f"{sid}-ea", 1400, 420, "each year, 2025 to 2032", 24, GOLD, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("FORECAST", f"AI: research cited by the {ECB} (ESTIMATE) · internet boom 1.10%, same source", 56, 30))
    pre = INTERP + BARJS + f" const g = document.getElementById('{sid}-in'), K = {js([[a, 0, 'l'], [t_11 - .9, 0, 'l'], [t_11 + .4, 1.1, 's']])};"
    js_ = [rev(f"#{sid}-st, #{sid}-cr", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, a + .1, a, .5),
           loop(f"#{sid}-cr", {"x": 0}, {"x": -10}, a + .6, b, 1.6, True), iv_js,
           rev(f"#{sid}-ai", {"attr": {"stroke-dashoffset": 0}}, {"attr": {"stroke-dashoffset": -400}}, t_est, a, b - t_est, "none"),
           rev(f"#{sid}-src", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_res - .2, a, .5),
           rev(f"#{sid}-ai", {"attr": {"y": BY0, "height": 0}}, {"attr": {"y": BY0 - 3 * BS, "height": 3 * BS}}, t_est, a, t_3 + .4 - t_est, "power1.inOut"),
           rev(f"#{sid}-va", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_3 - .1, a, .4),
           rev(f"#{sid}-up", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_3 + .3, a, .5),
           loop(f"#{sid}-up", {"y": 0}, {"y": -10}, t_3 + .9, b, .7, True),
           fade_up(f"#{sid}-ea", t_eac - .2, a),
           driver(a, b, f"BAR(g, {BY0}, {BY0} - I(K, t) * {BS});", pre),
           rev(f"#{sid}-vi", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_11 - .2, a, .4)]
    _ = (t_sta, t_nov, t_com, t_int)
    return html, "\n".join(js_)


def s17c(sid, a, b):
    """the AI bar is stamped PROJECTION; a ≈ sign qualifies the comparison; then an arrow: considerably larger"""
    t_fig, t_pro, t_ful, t_not, t_nev, t_con, t_rel = (W("figure", 965.1), W("projection", 966.2), W("full", 967.0), W("not", 969.7),
                                                       W("Nevertheless,", 971.0), W("considerably", 975.9), W("relative", 977.2))
    pre = INTERP + BARJS + f" const g = document.getElementById('{sid}-in');"
    arrow = X.arrow(f"{sid}-ar", BXI + BWD / 2, BY0 - 1.1 * BS - 80, BXA + BWD + 60, BY0 - 3 * BS + 20, GREEN, 6, 20)
    html = (bg(LIT) + head("MEASURE 1 · INFRASTRUCTURE", "A projection, not a like-for-like count", 110, 96, 1300, 46) + gdp_chart(sid)
            + svg(arrow)
            + stamp(f"{sid}-pj", BXA - 40, BY0 - 1.3 * BS, "PROJECTION · FULL BUILD-OUT", GOLD, -8, 24)
            + tag(f"{sid}-ne", 1380, 470, "≈ not an exact comparison", CREAM, 26, MUTED, "opacity:0")
            + label(f"{sid}-cl", 1380, 260, "considerably larger,<br>relative to the economy", 34, GREEN, 800, "opacity:0;white-space:normal;width:480px")
            + grain(sid, .1) + EF.badge("FORECAST", f"AI: research cited by the {ECB} (ESTIMATE) · internet boom 1.10%, same source", 56, 30))
    js_ = [f"tl.set('#{sid}-ai', {{ attr: {{ y: {BY0 - 3 * BS}, height: {3 * BS} }} }}, {a:.3f}); tl.set('#{sid}-va, #{sid}-vi, #{sid}-up', {{ opacity: 1 }}, {a:.3f});",
           driver(a, b, f"BAR(g, {BY0}, {BY0 - 1.1 * BS});", pre),
           stamp_in(f"#{sid}-pj", t_pro - .1, a, -8),
           rev(f"#{sid}-ai", {"attr": {"stroke-dashoffset": 0}}, {"attr": {"stroke-dashoffset": -460}}, a + .05, a, b - a - .05, "none"),
           rev(f"#{sid}-ne", {"opacity": 0, "x": 30}, {"opacity": 1, "x": 0}, t_not - .3, a, .45),
           X.arrow_grow(f"{sid}-ar", BXI + BWD / 2, BY0 - 1.1 * BS - 80, BXA + BWD + 60, BY0 - 3 * BS + 20, t_con - .3, a, .8, "power2.out"),
           fade_up(f"#{sid}-cl", t_con, a),
           mv(f"#{sid}-ne", {"opacity": .55}, t_nev, .5)]
    _ = (t_fig, t_rel)
    return html, "\n".join(js_)


def s17d(sid, a, b):
    """investment ≠ bubble; then the market-value measure: earnings outgrow prices and the valuation gauge eases (IMF)"""
    t_but, t_lar, t_not, t_bub, t_mar, t_imf, t_ear, t_gre, t_mea, t_eas = (W("But", 979.6), W("larger", 979.7), W("not", 981.5), W("bubble.", 984.2),
                                                                         W("Market", 985.4), W("IMF", 987.8), W("earnings", 991.4), W("grew,", 991.7),
                                                                         W("measures", 992.7), W("eased.", 994.8))
    hall = fig("dchall_s", "dchall", 150, w=120, d=110, h=56)
    top = (f'<g id="{sid}-tp">' + f'<g id="{sid}-iv" opacity="0">' + put(hall, 560, 470, 150) + put(fig("crane"), 680, 480, 230) + '</g>'
           + f'<text id="{sid}-ne" x="960" y="430" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="140" fill="{CREAM}" opacity="0">≠</text>'
           + f'<g id="{sid}-bf"><g id="{sid}-bb" opacity="0" transform="translate(1340,380)">{BUBBLE}</g></g>'
           + f'<text id="{sid}-t0" x="600" y="540" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" fill="{GOLD}" opacity="0">larger investment</text>'
           + f'<text id="{sid}-t1" x="1340" y="540" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" fill="#9fd8ff" opacity="0">larger financial bubble?</text></g>')
    defs = BUB_DEF + grad(f"{sid}-gp", GOLD) + grad(f"{sid}-ge", GREEN)
    bars = "".join(bar3(f"{sid}-p{k}", 260 + k * 170, 56, GOLD, 12, f"url(#{sid}-gp)") + bar3(f"{sid}-e{k}", 322 + k * 170, 56, GREEN, 12, f"url(#{sid}-ge)") for k in range(4))
    panel = (f'<g id="{sid}-pn" opacity="0"><line x1="220" x2="960" y1="820" y2="820" stroke="#8a98b4" stroke-width="3"/>{bars}'
             f'<text x="220" y="600" font-family="Inter" font-weight="700" font-size="20" fill="{MUTED}" letter-spacing="2">LEADING AI COMPANIES · illustrative</text>'
             f'<rect x="230" y="616" width="18" height="18" fill="{GOLD}"/><text x="256" y="632" font-family="Inter" font-weight="700" font-size="20" fill="{CREAM}">share prices</text>'
             f'<rect x="430" y="616" width="18" height="18" fill="{GREEN}"/><text x="456" y="632" font-family="Inter" font-weight="700" font-size="20" fill="{CREAM}">earnings</text></g>')
    cx, cy, r = 1420, 810, 170
    gauge = (f'<g id="{sid}-gg" opacity="0"><path d="M{cx - r},{cy} A{r},{r} 0 0 1 {cx + r},{cy}" fill="none" stroke="url(#{sid}-gz)" stroke-width="26"/>'
             f'<text x="{cx - r}" y="{cy + 36}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="20" fill="{GREEN}">low</text>'
             f'<text x="{cx + r}" y="{cy + 36}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="20" fill="{CORAL}">high</text>'
             f'<text x="{cx}" y="{cy - r - 50}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="24" fill="{CREAM}">valuation pressure</text>'
             f'<text x="{cx}" y="{cy - r - 22}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="19" fill="{MUTED}">e.g. share price ÷ expected earnings</text>'
             f'<g id="{sid}-nd"><line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r + 30}" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="14" fill="{CREAM}"/></g></g>')
    defs += (f'<linearGradient id="{sid}-gz" x1="0" x2="1"><stop offset="0" stop-color="{GREEN}"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{CORAL}"/></linearGradient>')
    P0 = [130, 160, 190, 230]
    E1 = [80, 120, 170, 230]
    keys = []
    for k in range(4):
        keys.append(([[a, 0, "l"], [t_mar + .2 + k * .15, 0, "l"], [t_mar + .9 + k * .15, P0[k] * .8, "s"], [t_eas, P0[k], "s"]],
                     [[a, 0, "l"], [t_mar + .3 + k * .15, 0, "l"], [t_mar + 1.0 + k * .15, E1[k] * .45, "s"], [t_ear - .2, E1[k] * .55, "l"], [t_gre + 1.4, E1[k] * 1.05, "s"]]))
    body = " ".join(f"BAR(g('p{k}'), 820, 820 - I(PK[{k}], t)); BAR(g('e{k}'), 820, 820 - I(EK[{k}], t));" for k in range(4))
    pre = INTERP + BARJS + f" const g = id => document.getElementById('{sid}-' + id), PK = {js([k[0] for k in keys])}, EK = {js([k[1] for k in keys])};"
    html = (bg(LIT) + head("MEASURE 2 · MARKET VALUES", "A different story", 110, 96, 1100, 46) + svg(top + panel + gauge, defs)
            + grain(sid, .1) + EF.badge("SOURCE", f"{IMF}: valuation pressure eased as earnings grew · bars illustrative", 56, 30))
    js_ = [rev(f"#{sid}-iv", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_but, a, .5), fade_up(f"#{sid}-t0", t_lar, a),
           rev(f"#{sid}-ne", {"opacity": 0, "scale": 1.6, "svgOrigin": "960 380"}, {"opacity": 1, "scale": 1, "svgOrigin": "960 380"}, t_not - .1, a, .4, "back.out(2)"),
           rev(f"#{sid}-bb", {"opacity": 0, "scale": .3, "svgOrigin": "1340 380"}, {"opacity": 1, "scale": 1, "svgOrigin": "1340 380"}, t_not + .4, a, .8, "elastic.out(1,.6)"),
           fade_up(f"#{sid}-t1", t_bub - .3, a),
           loop(f"#{sid}-bf", {"y": 0}, {"y": -16}, t_not + 1.0, b, 1.0, True),
           loop(f"#{sid}-iv", {"x": 0}, {"x": -8}, t_but + .5, t_mar, .9, True),
           mv(f"#{sid}-tp", {"y": -110, "scale": .6, "svgOrigin": "960 300", "opacity": .9}, t_mar - .3, .7, "power2.inOut"),
           rev(f"#{sid}-pn", {"opacity": 0}, {"opacity": 1}, t_mar, a, .4),
           driver(a, b, body, pre),
           rev(f"#{sid}-gg", {"opacity": 0}, {"opacity": 1}, t_imf - .2, a, .5),
           rev(f"#{sid}-nd", {"rotation": 55, "svgOrigin": f"{cx} {cy}"}, {"rotation": 55, "svgOrigin": f"{cx} {cy}"}, t_imf - .2, a, .1),
           mv(f"#{sid}-nd", {"rotation": 8, "svgOrigin": f"{cx} {cy}"}, t_mea, t_eas + .6 - t_mea, "power2.inOut")]
    return html, "\n".join(js_)


def unrate():
    rows = list(csv.reader(open(EP / "data/fred_UNRATE_1999_2004.csv")))[1:]
    return [(r[0], float(r[1])) for r in rows]


def s17e(sid, a, b):
    """1990s: mostly shares, some telecom borrowing (illustrative proportions); the 2001 recession; the real
    unemployment line traced from 3.8% to 6.3% (FRED UNRATE)"""
    t_deb, t_dot, t_sha, t_tel, t_bor, t_eur, t_rec, t_sha2, t_eve, t_une, t_und, t_six = (
        W("Debt", 996.1), W("dot", 998.4), W("shares,", 1000.6), W("telecom", 1001.6), W("borrowed.", 1003.2), W("European", 1004.5), W("recession", 1007.2),
        W("shallow.", 1008.4), W("Even", 1009.6), W("unemployment", 1011.1), W("under", 1012.8), W("six.", 1014.4))
    stack = "".join(f'<g class="{sid}-cs"><g transform="translate({300 + (k % 2) * 8},{690 - k * 34})">{CERT}</g></g>' for k in range(10))
    loans = "".join(f'<g class="{sid}-ls"><g transform="translate({520},{700 - k * 40}) scale(.75)">{LOANDOC}</g></g>' for k in range(3))
    U = unrate()
    X0, X1, Y0, Y1, V0, V1 = 980, 1760, 740, 300, 3.0, 7.0
    n = len(U)
    px = lambda i: X0 + i * (X1 - X0) / (n - 1)
    py = lambda v: Y0 - (v - V0) / (V1 - V0) * (Y0 - Y1)
    pts = [[round(px(i), 1), round(py(v), 1), v] for i, (_, v) in enumerate(U)]
    i0 = next(i for i, (d, _) in enumerate(U) if d == "2000-04-01")
    i1 = next(i for i, (d, _) in enumerate(U) if d == "2003-06-01")
    r0 = next(i for i, (d, _) in enumerate(U) if d == "2001-03-01")
    r1 = next(i for i, (d, _) in enumerate(U) if d == "2001-11-01")
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{py(v):.1f}" y2="{py(v):.1f}" stroke="#22304a" stroke-width="1.5"/>'
                   f'<text x="{X0 - 12}" y="{py(v) + 7:.1f}" text-anchor="end" font-family="Inter" font-weight="600" font-size="20" fill="{MUTED}">{v}%</text>' for v in (4, 5, 6, 7))
    years = "".join(f'<text x="{px(12 * k):.1f}" y="{Y0 + 34}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="20" fill="{MUTED}">{1999 + k}</text>' for k in range(6))
    rec = (f'<rect id="{sid}-rc" x="{px(r0):.1f}" y="{Y1}" width="{px(r1) - px(r0):.1f}" height="{Y0 - Y1}" fill="#8a98b4" opacity="0"/>'
           f'<text id="{sid}-rt" x="{(px(r0) + px(r1)) / 2:.1f}" y="{Y1 - 12}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="20" fill="{MUTED}" opacity="0">recession 2001</text>')
    chart = (f'<g id="{sid}-uc" opacity="0">{grid}{years}{rec}<line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#8a98b4" stroke-width="3"/>'
             f'<path id="{sid}-ul" d="M{pts[0][0]},{pts[0][1]}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<circle id="{sid}-ud" cx="{pts[0][0]}" cy="{pts[0][1]}" r="8" fill="{CREAM}"/>'
             f'<text x="{X0}" y="{Y1 - 50}" font-family="Inter" font-weight="700" font-size="20" fill="{MUTED}" letter-spacing="2">US UNEMPLOYMENT RATE · monthly</text></g>'
             f'<g id="{sid}-k0" opacity="0"><circle cx="{px(i0):.1f}" cy="{py(3.8):.1f}" r="11" fill="none" stroke="{CREAM}" stroke-width="3"/>'
             f'<text x="{px(i0):.1f}" y="{py(3.8) + 40:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="24" fill="{CREAM}">3.8% · Apr 2000</text></g>'
             f'<g id="{sid}-k1" opacity="0"><circle cx="{px(i1):.1f}" cy="{py(6.3):.1f}" r="11" fill="none" stroke="{CORAL}" stroke-width="3"/>'
             f'<text x="{px(i1):.1f}" y="{py(6.3) - 22:.1f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="24" fill="{CORAL}">6.3% · Jun 2003</text></g>')
    left = (f'<g id="{sid}-lf" opacity="0"><text x="200" y="300" font-family="Inter" font-weight="800" font-size="24" fill="{CREAM}" letter-spacing="2">DOT-COM BOOM · FINANCING</text>'
            f'{stack}{loans}<text x="300" y="780" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="{GOLD}">mostly shares</text>'
            f'<text x="520" y="780" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="{CORAL}">telecom loans</text></g>')
    m_svg, m_js = stream(f"{sid}-mn", "M150,440 Q210,330 300,330", COIN, a + .4, b - .1, a, b, 4, 1.5)
    l_svg, l_js = stream(f"{sid}-ml", "M650,420 Q600,380 530,420", COIN_C, t_tel, b - .1, a, b, 3, 1.8)
    shallow = label(f"{sid}-sh", 200, 810, "ECB: this helped keep the recession that followed shallow", 22, MUTED, 700, "opacity:0")
    html = (bg(LIT) + head("MEASURE 3 · DEBT", "Where the picture changes", 110, 96, 1000, 46) + svg(left + chart + m_svg + l_svg) + shallow
            + grain(sid, .1) + EF.badge("DATA", "FRED UNRATE (BLS); NBER recession 2001 · ECB FSR Nov 2026 · financing mix illustrative", 56, 30))
    js_ = [rev(f"#{sid}-lf", {"opacity": 0}, {"opacity": 1}, t_deb, a, .4),
           rev(f"#{sid} .{sid}-cs", {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0, "stagger": .08}, t_dot - .2, a, .3, "power2.out"),
           rev(f"#{sid} .{sid}-ls", {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0, "stagger": .15}, t_tel - .2, a, .35, "power2.out"),
           fade_up(f"#{sid}-sh", t_eur, a),
           rev(f"#{sid}-uc", {"opacity": 0}, {"opacity": 1}, t_eur - .3, a, .5),
           rev(f"#{sid}-rc", {"opacity": 0}, {"opacity": .18}, t_rec - .2, a, .5), fade_up(f"#{sid}-rt", t_rec, a),
           m_js, l_js,
           X.trace(f"{sid}-ul", pts, t_eur + .2, t_six + .4 - t_eur - .2, "power1.inOut",
                   f"const d_ = document.getElementById('{sid}-ud'); d_.setAttribute('cx', x); d_.setAttribute('cy', y);"),
           fade_up(f"#{sid}-k0", t_und - .1, a), fade_up(f"#{sid}-k1", t_six - .1, a)]
    _ = (t_sha, t_bor, t_sha2, t_une)
    return html, "\n".join(js_)


def s17f(sid, a, b):
    """today: borrowing on the balance sheet grows; below the line, two hatched blocks the accounts do not show as
    liabilities: fixed commitments and contingent ones, together more than $4 trillion (ECB, Q2 2026)"""
    t_tod, t_lea, t_bor, t_eur, t_big, t_4, t_not, t_acc, t_fix, t_lse, t_oth, t_con = (
        W("Today,", 1015.5), W("leaning", 1017.3), W("borrowing,", 1018.4), W("European", 1019.8), W("big", 1022.3), W("$4", 1024.5), W("not", 1027.5),
        W("accounting", 1030.1), W("fixed", 1032.2), W("leases", 1034.1), W("Others", 1036.3), W("conditions", 1038.0))
    firm = wrap(f"{sid}-fm", ill("hq", 280, 500, 260))
    bs = (f'<div id="{sid}-bs" style="position:absolute;left:560px;top:200px;width:820px;height:280px;border-radius:12px;background:linear-gradient(180deg,#f6f0e2,#e6dcc4);'
          f'box-shadow:0 20px 44px rgba(0,0,0,.5);color:#1a1a1a;opacity:0"><div style="padding:14px 22px;font:800 20px Inter;letter-spacing:.14em;color:#6a5a40">BALANCE SHEET · a big tech firm</div>'
          f'<div style="position:absolute;left:22px;top:60px;width:360px;font:700 22px/1.9 Inter">assets<br>data centres, chips…</div>'
          f'<div style="position:absolute;left:420px;top:60px;width:380px;font:700 22px/1.9 Inter">liabilities<div style="position:relative;height:40px;margin-top:6px">'
          f'<div id="{sid}-bb" style="position:absolute;left:0;top:0;height:40px;width:60px;border-radius:6px;background:linear-gradient(180deg,#f08a78,{CORAL} 55%,#a83a2c)"></div>'
          f'<div style="position:absolute;left:12px;top:6px;font:800 20px Inter;color:#2a0a06">borrowing</div></div></div></div>')
    line_ = (f'<g id="{sid}-hz" opacity="0"><line x1="520" x2="1820" y1="520" y2="520" stroke="#8a98b4" stroke-width="3" stroke-dasharray="16 10"/>'
             f'<text x="1820" y="508" text-anchor="end" font-family="Inter" font-weight="700" font-size="20" fill="{MUTED}">shown as liabilities ↑</text>'
             f'<text x="1820" y="552" text-anchor="end" font-family="Inter" font-weight="700" font-size="20" fill="{MUTED}">not shown as liabilities ↓ (US accounting rules)</text></g>')
    defs = (hatch(f"{sid}-h1", GOLD, .5) + hatch(f"{sid}-h2", "#b8a0e8", .5)
            + f'<radialGradient id="{sid}-lg"><stop offset="0" stop-color="#fff4c8" stop-opacity=".35"/><stop offset="1" stop-color="#fff4c8" stop-opacity="0"/></radialGradient>')
    lamp = f'<ellipse id="{sid}-lp" cx="640" cy="685" rx="200" ry="110" fill="url(#{sid}-lg)" opacity="0"/>'
    blocks = (f'<g id="{sid}-b1" opacity="0"><rect x="560" y="590" width="390" height="190" rx="10" fill="url(#{sid}-h1)" stroke="{GOLD}" stroke-width="3" stroke-dasharray="12 8"/>'
              f'<text x="584" y="632" font-family="Inter" font-weight="800" font-size="24" fill="{GOLD}">fixed payments</text>'
              f'<text x="584" y="664" font-family="Inter" font-weight="600" font-size="21" fill="{CREAM}">future leases and purchases,</text>'
              f'<text x="584" y="692" font-family="Inter" font-weight="600" font-size="21" fill="{CREAM}">e.g. data-centre capacity</text></g>'
              f'<g id="{sid}-b2" opacity="0"><rect x="990" y="590" width="390" height="190" rx="10" fill="url(#{sid}-h2)" stroke="#b8a0e8" stroke-width="3" stroke-dasharray="12 8"/>'
              f'<text x="1014" y="632" font-family="Inter" font-weight="800" font-size="24" fill="#cdb8f4">contingent</text>'
              f'<text x="1014" y="664" font-family="Inter" font-weight="600" font-size="21" fill="{CREAM}">fall due only if certain</text>'
              f'<text x="1014" y="692" font-family="Inter" font-weight="600" font-size="21" fill="{CREAM}">conditions arise</text></g>'
              + X.path(f"{sid}-br", "M1400,590 q18,0 18,18 L1418,666 q0,19 18,19 q-18,0 -18,19 L1418,762 q0,18 -18,18", CREAM, 4))
    tot = (f'<div id="{sid}-tot" style="position:absolute;left:1460px;top:640px;opacity:0"><div style="font:800 52px Fraunces;color:{CREAM}">&gt; $4 trillion</div>'
           f'<div style="font:600 21px Inter;color:{MUTED}">future commitments · Q2 2026 · ECB estimate</div><div style="font:600 21px Inter;color:{MUTED}">blocks not to scale</div></div>')
    html = (bg(LIT) + head("MEASURE 3 · DEBT", "Leaning on borrowing, some of it hard to see", 110, 96, 1300, 46)
            + svg(floor_shadow(280, 500, 160) + firm + line_ + lamp + blocks, defs) + bs + tot
            + label(f"{sid}-fl", 280, 520, "a big tech firm", 24, CREAM, 700, "opacity:0", "center")
            + grain(sid, .1) + EF.badge("SOURCE", f"{ECB}, box chart A: commitments of US big tech firms, fixed + contingent", 56, 30))
    js_ = [rev(f"#{sid}-fm", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_tod - .2, a, .5), fade_up(f"#{sid}-fl", t_tod, a),
           rev(f"#{sid}-bs", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_tod, a, .5),
           rev(f"#{sid}-bb", {"width": 60}, {"width": 340}, t_tod + .4, a, t_bor + .6 - t_tod - .4, "power1.in"),
           rev(f"#{sid}-lp", {"opacity": 0}, {"opacity": 1}, t_eur + .3, a, .4), mv(f"#{sid}-lp", {"opacity": 0}, t_4 + .1, .5),
           loop(f"#{sid}-lp", {"attr": {"cx": 640}}, {"attr": {"cx": 1300}}, t_eur + .3, t_4 + .6, 1.4, True),
           rev(f"#{sid}-hz", {"opacity": 0}, {"opacity": 1}, t_eur, a, .5),
           rev(f"#{sid}-b1", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_4 - .4, a, .6), rev(f"#{sid}-b2", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_4 - .2, a, .6),
           X.draw(f"#{sid}-br", t_4, a, .5), fade_up(f"#{sid}-tot", t_4 + .1, a),
           mv(f"#{sid}-hz", {"opacity": .6}, t_not, .2), mv(f"#{sid}-hz", {"opacity": 1}, t_acc, .3),
           mv(f"#{sid}-b1", {"scale": 1.04, "svgOrigin": "755 685"}, t_fix - .1, .3), mv(f"#{sid}-b1", {"scale": 1, "svgOrigin": "755 685"}, t_lse + .4, .4),
           mv(f"#{sid}-b2", {"scale": 1.04, "svgOrigin": "1185 685"}, t_oth - .1, .3), mv(f"#{sid}-b2", {"scale": 1, "svgOrigin": "1185 685"}, t_con + .4, .4),
           loop(f"#{sid}-b1 rect, #{sid}-b2 rect", {"attr": {"stroke-dashoffset": 0}}, {"attr": {"stroke-dashoffset": -40}}, t_4, b, 1.2, False)]
    _ = t_big
    return html, "\n".join(js_)


def s17g(sid, a, b):
    """price, solid; real value, an outline that future profits (outline coins) have yet to fill"""
    t_las, t_gap, t_pri, t_rea, t_dep, t_pro, t_ear = (W("last", 1040.1), W("gap", 1041.4), W("price", 1042.0), W("real", 1042.7), W("depends", 1043.7),
                                                       W("profits", 1044.4), W("earned.", 1045.4))
    pre = INTERP + BARJS + f" const g = document.getElementById('{sid}-pr');"
    coins = "".join(f'<g class="{sid}-fc"><circle cx="{1040 + (k % 3) * 60}" cy="{420 + (k // 3) * 60}" r="22" fill="none" stroke="{GREEN}" stroke-width="3" stroke-dasharray="5 4"/></g>' for k in range(6))
    s = svg(f'<line x1="560" x2="1360" y1="780" y2="780" stroke="#8a98b4" stroke-width="3"/>' + bar3(f"{sid}-pr", 700, 200, GOLD, 22, f"url(#{sid}-gp)")
            + f'<rect id="{sid}-vo" x="1000" y="380" width="200" height="400" fill="none" stroke="{GREEN}" stroke-width="4" stroke-dasharray="14 9" opacity="0"/>'
            + f'<rect id="{sid}-vf" x="1000" y="640" width="200" height="140" fill="{GREEN}" opacity="0"/>'
            + X.path(f"{sid}-gb", "M920,300 h40 v80", CREAM, 4) + coins, grad(f"{sid}-gp", GOLD))
    html = (bg(LIT) + head("MEASURE 4 · PRICE VS VALUE", "Profits not yet earned", 110, 96, 1000, 46) + s
            + label(f"{sid}-l0", 800, 800, "price", 26, GOLD, 800, "", "center") + label(f"{sid}-l1", 1100, 800, "real value", 26, GREEN, 800, "opacity:0", "center")
            + label(f"{sid}-gl", 980, 300, "the gap", 26, CREAM, 800, "opacity:0")
            + label(f"{sid}-pl", 1240, 420, "future profits?", 26, GREEN, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · schematic", 56, 30))
    js_ = [driver(a, b, f"BAR(g, 780, 780 - Math.min(1, Math.max(0, (t - {a + .1:.3f}) / .8)) * 480);", pre),
           rev(f"#{sid}-vo", {"opacity": 0}, {"opacity": 1}, t_las, a, .4), rev(f"#{sid}-vf", {"opacity": 0}, {"opacity": .85}, t_las + .2, a, .4),
           fade_up(f"#{sid}-l1", t_las + .2, a), X.draw(f"#{sid}-gb", t_gap - .1, a, .5), fade_up(f"#{sid}-gl", t_gap, a),
           mv(f"#{sid}-l0", {"scale": 1.12}, t_pri - .1, .25), mv(f"#{sid}-l0", {"scale": 1}, t_pri + .3, .3),
           mv(f"#{sid}-l1", {"scale": 1.12}, t_rea - .1, .25), mv(f"#{sid}-l1", {"scale": 1}, t_rea + .3, .3),
           rev(f"#{sid} .{sid}-fc", {"opacity": 0, "y": -60}, {"opacity": 1, "y": 0, "stagger": .18}, t_dep, a, .6, "bounce.out"),
           fade_up(f"#{sid}-pl", t_pro - .2, a),
           loop(f"#{sid} .{sid}-fc", {"opacity": 1}, {"opacity": .4}, t_ear, b, .5, True)]
    return html, "\n".join(js_)


# ═══ q18 · the verdict ══════════════════════════════════════════════════════════════════════════════════════════
def rail(iso, x0, x1, y, idd, col="#8a8478", sl="#4a3e34", draw=True):
    """iso track along x from x0 to x1 at depth y: sleepers and two rails"""
    sleepers = "".join(f'<line x1="{iso.p(x, y - 3)[0]:.1f}" y1="{iso.p(x, y - 3)[1]:.1f}" x2="{iso.p(x, y + 13)[0]:.1f}" y2="{iso.p(x, y + 13)[1]:.1f}" stroke="{sl}" stroke-width="5"/>'
                       for x in range(int(x0), int(x1), 5))
    rails = "".join(f'<line x1="{iso.p(x0, y + r)[0]:.1f}" y1="{iso.p(x0, y + r)[1]:.1f}" x2="{iso.p(x1, y + r)[0]:.1f}" y2="{iso.p(x1, y + r)[1]:.1f}" stroke="{col}" stroke-width="3"/>' for r in (1, 9))
    bed = (f'<polygon points="{" ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in (iso.p(x0, y - 6), iso.p(x1, y - 6), iso.p(x1, y + 16), iso.p(x0, y + 16)))}" fill="#3a3a3e"/>')
    return f'<g id="{idd}">{bed}{sleepers}{rails}</g>'


def s18a(sid, a, b):
    """two railways: busy cities at both ends, full trains and returns flowing back; then a costly line between
    empty places, a near-empty train, rust and losses"""
    t_rai, t_pro, t_enr, t_gen, t_ret, t_exp, t_pla, t_ins, t_dis = (W("railway", 1046.5), W("productive", 1047.5), W("enormous", 1049.6), W("generate", 1052.1),
                                                                     W("returns.", 1054.2), W("expensive", 1055.6), W("places", 1057.3), W("insufficient", 1058.4), W("disaster.", 1061.0))
    SC = 1.3
    ia, ib = Iso(330, 420, SC), Iso(1060, 250, SC)
    L = 560
    tA = rail(ia, 0, L, 0, f"{sid}-ra")
    tB = rail(ib, 0, L, 0, f"{sid}-rb", "#7a5a44", "#3a2c22")
    tw = fig("town", None, 150)
    of = fig("office0", "office2000", 170, lit=.7)
    cities = (wrap(f"{sid}-a0", put(tw, *ia.p(-50, 8), 150)) + wrap(f"{sid}-a1", put(of, *ia.p(L + 50, 8), 170)))
    hs = fig("house_a", "house", 90, seed=301)
    places = wrap(f"{sid}-b0", put(hs, *ib.p(-40, 8), 90)) + wrap(f"{sid}-b1", put(hs, *ib.p(L + 40, 8), 90))
    trA = fig("train_go", "train", 170, n=3, full=.95, notrack=True)
    trB = fig("train_empty", "train", 140, n=2, full=.08, notrack=True)
    trR = fig("train_rust2", "train", 140, n=2, full=0, rust=1, notrack=True)
    pa, pb = ia.p(60, 5), ib.p(80, 5)
    trains = (f'<g id="{sid}-ta" opacity="0">' + put(trA, pa[0], pa[1] + 40, 170) + '</g>'
              + f'<g id="{sid}-tb" opacity="0">' + put(trB, pb[0], pb[1] + 32, 140) + f'<g id="{sid}-tr" opacity="0">' + put(trR, pb[0], pb[1] + 32, 140) + '</g></g>')
    dx, dy = .866 * SC, .5 * SC
    q = lambda P: f"{P[0]:.0f},{P[1]:.0f}"
    ret_d = f"M{q(ia.p(L, -70))} Q{q(ia.p(L / 2, -190))} {q(ia.p(0, -90))}"
    r_svg, r_js = X.flow(sid, f"{sid}-rt", ret_d, 10, COIN_G, t_gen - .2, a, .3, 1.6, "power1.inOut")
    m_a, m_b = ia.p(L / 2, 0), ib.p(L / 2, 0)
    i_svg, i_js = X.flow(sid, f"{sid}-iv", f"M{m_a[0] - 260:.0f},{m_a[1] - 300:.0f} L{m_a[0]:.0f},{m_a[1] - 30:.0f}", 8, BUNDLE, t_enr - .3, a, .15, .8, "power1.in")
    i2_svg, i2_js = X.flow(sid, f"{sid}-i2", f"M{m_b[0]:.0f},{m_b[1] - 230:.0f} L{m_b[0]:.0f},{m_b[1] - 30:.0f}", 8, BUNDLE, t_exp - .1, a, .15, .8, "power1.in")
    defs = f'<filter id="{sid}-rust"><feColorMatrix type="matrix" values=".9 .3 .1 0 0  .3 .5 .1 0 0  .1 .15 .2 0 0  0 0 0 1 0"/></filter>'
    s_ = svg(tA + tB + cities + places + trains + r_svg + i_svg + i2_svg, defs)
    html = (bg(LIT) + head("AN OLDER STORY", "Two railways", 110, 96, 800, 46) + s_
            + label(f"{sid}-la", 110, 700, "productive cities<br>substantial long-term returns", 26, GREEN, 800, "opacity:0;white-space:normal;width:420px")
            + label(f"{sid}-lb", 1330, 700, "too few passengers<br>a financial disaster", 26, CORAL, 800, "opacity:0;white-space:normal;width:420px")
            + stamp(f"{sid}-ls", 1520, 560, "LOSSES", CORAL, -6, 30)
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic railways, an analogy", 56, 30))
    js_ = [rev(f"#{sid}-ra", {"opacity": 0}, {"opacity": 1}, t_rai - .1, a, .6),
           rev(f"#{sid}-a0, #{sid}-a1", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_pro - .2, a, .5),
           i_js, rev(f"#{sid}-ta", {"opacity": 0}, {"opacity": 1}, t_pro + .2, a, .4),
           rev(f"#{sid}-ta", {"x": 0, "y": 0}, {"x": 330 * dx, "y": 330 * dy}, t_pro + .2, a, t_ret + 1.4 - t_pro - .2, "power1.inOut"),
           r_js, fade_up(f"#{sid}-la", t_gen, a),
           rev(f"#{sid}-rb", {"opacity": 0}, {"opacity": 1}, t_exp - .2, a, .6), i2_js,
           rev(f"#{sid}-b0, #{sid}-b1", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_pla - .2, a, .5),
           rev(f"#{sid}-tb", {"opacity": 0}, {"opacity": 1}, t_ins - .4, a, .4),
           rev(f"#{sid}-tb", {"x": 0, "y": 0}, {"x": 200 * dx, "y": 200 * dy}, t_ins - .4, a, t_dis - t_ins + .2, "power1.out"),
           rev(f"#{sid}-tr", {"opacity": 0}, {"opacity": 1}, t_dis - .3, a, 1.0),
           mv(f"#{sid}-rb", {"filter": f"url(#{sid}-rust)"}, t_dis - .3, .01),
           fade_up(f"#{sid}-lb", t_ins, a), stamp_in(f"#{sid}-ls", t_dis, a, -6)]
    return html, "\n".join(js_)


V3 = [("AS AN INVESTMENT BOOM", "measured against the economy", "PROBABLY BIGGER", "if current plans go ahead", GOLD),
      ("AS A SHARE-PRICE BUBBLE", "prices against profits", "EVIDENCE WEAKER", "today's leaders earn real profits", GREEN),
      ("AS A FINANCIAL-SYSTEM RISK", "how it is financed", "DIFFERENT", "more borrowing, some hard to see", CORAL)]
VX = [110, 700, 1290]


def verdict_cards(sid, n_shown, mini=True):
    out = ""
    for k, (t1, t2, v, c_, col) in enumerate(V3):
        inner = ""
        if k == 0:
            inner = (f'<svg width="520" height="210" viewBox="0 0 520 210" style="position:absolute;left:0;top:110px">'
                     f'<rect class="vdash" x="120" y="30" width="110" height="150" fill="url(#vh)" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 7"/>'
                     f'<rect x="290" y="125" width="110" height="55" fill="{BLUE}"/><line x1="90" x2="430" y1="180" y2="180" stroke="#8a98b4" stroke-width="3"/>'
                     f'<text x="175" y="20" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="30" fill="{GOLD}">&gt;3%</text>'
                     f'<text x="345" y="115" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="30" fill="{BLUE}">1.1%</text>'
                     f'<text x="175" y="204" text-anchor="middle" font-family="Inter" font-weight="700" font-size="17" fill="{MUTED}">AI · estimate</text>'
                     f'<text x="345" y="204" text-anchor="middle" font-family="Inter" font-weight="700" font-size="17" fill="{MUTED}">internet boom</text></svg>')
        elif k == 1:
            inner = (f'<svg width="520" height="210" viewBox="0 0 520 210" style="position:absolute;left:0;top:110px"><line x1="90" x2="430" y1="180" y2="180" stroke="#8a98b4" stroke-width="3"/>'
                     + "".join(f'<rect x="{110 + i * 80}" y="{180 - h}" width="30" height="{h}" fill="{GOLD}"/><rect x="{142 + i * 80}" y="{180 - e}" width="30" height="{e}" fill="{GREEN}"/>'
                               for i, (h, e) in enumerate(((60, 40), (85, 70), (110, 105), (135, 140))))
                     + f'<text x="110" y="24" font-family="Inter" font-weight="700" font-size="18" fill="{GOLD}">■ prices</text><text x="230" y="24" font-family="Inter" font-weight="700" font-size="18" fill="{GREEN}">■ earnings</text>'
                     f'<text x="260" y="204" text-anchor="middle" font-family="Inter" font-weight="700" font-size="17" fill="{MUTED}">illustrative</text></svg>')
        else:
            inner = (f'<svg width="520" height="210" viewBox="0 0 520 210" style="position:absolute;left:0;top:110px">'
                     f'<rect x="80" y="70" width="170" height="60" rx="6" fill="{CORAL}"/><text x="96" y="108" font-family="Inter" font-weight="800" font-size="20" fill="#2a0a06">borrowing</text>'
                     f'<rect class="vdash" x="80" y="140" width="170" height="50" rx="6" fill="url(#vh2)" stroke="#b8a0e8" stroke-width="3" stroke-dasharray="8 6"/>'
                     f'<text x="96" y="172" font-family="Inter" font-weight="800" font-size="18" fill="#cdb8f4">hard to see</text></svg>'
                     f'<div id="{sid}-res" style="position:absolute;left:280px;top:150px;width:220px;opacity:{1 if n_shown >= 3 else 0}"><svg width="220" height="130" viewBox="0 0 220 130">'
                     f'<path d="M110,8 L190,30 L190,70 Q190,110 110,126 Q30,110 30,70 L30,30 Z" fill="#14304a" stroke="{BLUE}" stroke-width="4"/>'
                     f'<path d="M80,68 l20,20 l40,-42" fill="none" stroke="{GREEN}" stroke-width="8" stroke-linecap="round"/></svg>'
                     f'<div style="font:700 18px/1.25 Inter;color:{CREAM};text-align:center">IMF: banks expected to remain broadly resilient</div></div>')
        out += (f'<div id="{sid}-v{k}" style="position:absolute;left:{VX[k]}px;top:250px;width:520px;height:560px;border-radius:16px;'
                f'background:linear-gradient(180deg,#17223a,#0c1322);border:2px solid {col};box-shadow:0 24px 48px rgba(0,0,0,.5);opacity:{1 if k < n_shown else 0}">'
                f'<div style="position:absolute;left:26px;top:22px;font:800 26px Inter;letter-spacing:.06em;color:{col}">{t1}</div>'
                f'<div style="position:absolute;left:26px;top:60px;font:600 22px Inter;color:{MUTED}">{t2}</div>{inner if mini else ""}'
                f'<div id="{sid}-vv{k}" style="position:absolute;left:26px;top:{350 if k < 2 else 350}px;font:900 40px Fraunces;color:{col};opacity:{1 if k < n_shown else 0}">{v}</div>'
                f'<div id="{sid}-vc{k}" style="position:absolute;left:26px;top:410px;width:470px;font:700 24px/1.3 Inter;color:{CREAM};opacity:{1 if k < n_shown else 0}">{c_}</div></div>')
    defs = (f'<svg width="0" height="0" style="position:absolute"><defs>{hatch("vh", GOLD, .45)}{hatch("vh2", "#b8a0e8", .5)}</defs></svg>')
    return defs + out


def q_title(sid, shown=True):
    return (f'<div id="{sid}-q" style="position:absolute;left:110px;top:110px;width:1700px;font:800 56px/1.15 Fraunces;color:{CREAM};opacity:{1 if shown else 0}">'
            f'Is the AI bubble bigger than the dot-com bubble?</div>')


def vdash(sid, a, b):
    return rev(f"#{sid} .vdash", {"attr": {"stroke-dashoffset": 0}}, {"attr": {"stroke-dashoffset": -(b - a) * 24}}, a, a, b - a, "none")


def s18b(sid, a, b):
    """the question, then verdict 1 (investment boom: probably bigger, if current plans go ahead)"""
    t_so, t_bub, t_inv, t_eco, t_pro, t_if = W("So", 1062.9), W("bubble?", 1066.0), W("investment", 1067.4), W("economy,", 1069.6), W("probably", 1070.9), W("if", 1071.8)
    html = (bg(LIT) + q_title(sid, False) + verdict_cards(sid, 0) + grain(sid, .1)
            + EF.badge("EXPLAINER", f"Summary of the evidence in this film · {ECB}; {IMF}", 56, 30))
    js_ = [rev(f"#{sid}-q", {"opacity": 0}, {"opacity": 1}, t_so - .1, a, .3),
           X.type_on(f"{sid}-q", "Is the AI bubble bigger than the dot-com bubble?", t_so - .1, t_bub + .3 - t_so), vdash(sid, a, b),
           mv(f"#{sid}-q", {"color": GOLD}, t_bub - .2, .4), mv(f"#{sid}-q", {"color": CREAM}, t_bub + .6, .5),
           rev(f"#{sid}-v0", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_inv - .2, a, .5),
           rev(f"#{sid}-v0 svg rect", {"scaleY": 0, "transformOrigin": "50% 100%"}, {"scaleY": 1, "stagger": .6}, t_inv + .3, a, 1.0, "power2.out"),
           stamp_in(f"#{sid}-vv0", t_pro - .1, a, 0), fade_up(f"#{sid}-vc0", t_if - .1, a)]
    return html, "\n".join(js_)


def s18c(sid, a, b):
    t_sha, t_wea, t_bec, t_rea = W("share", 1075.0), W("weaker", 1077.1), W("because", 1077.9), W("real", 1079.6)
    pf_svg, pf_js = stream(f"{sid}-pf", "M1260,300 Q1180,290 1100,400", COIN_G, t_bec, b - .1, a, b, 5, 1.4)
    html = (bg(LIT) + q_title(sid) + verdict_cards(sid, 1) + svg(pf_svg) + grain(sid, .1)
            + EF.badge("EXPLAINER", f"Summary of the evidence in this film · {ECB}; {IMF}", 56, 30))
    js_ = [rev(f"#{sid}-v1", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_sha - .5, a, .5),
           rev(f"#{sid}-v1 svg rect", {"scaleY": 0, "transformOrigin": "50% 100%"}, {"scaleY": 1, "stagger": .45}, t_sha - .3, a, 1.2, "power2.out"),
           stamp_in(f"#{sid}-vv1", t_wea - .1, a, 0), fade_up(f"#{sid}-vc1", t_bec, a),
           mv(f"#{sid}-v0", {"opacity": .55}, t_sha, .5), vdash(sid, a, b), pf_js]
    _ = t_rea
    return html, "\n".join(js_)


def s18d(sid, a, b):
    t_ris, t_dif, t_lea, t_har, t_imf, t_res = W("risk", 1081.4), W("different.", 1083.5), W("leans", 1084.6), W("hard", 1087.2), W("IMF", 1088.9), W("resilient.", 1092.7)
    bw_svg, bw_js = stream(f"{sid}-bw", "M1880,330 Q1700,330 1460,450", COIN_C, t_ris + .2, b - .1, a, b, 5, 1.5)
    html = (bg(LIT) + q_title(sid) + verdict_cards(sid, 2) + svg(bw_svg) + grain(sid, .1)
            + EF.badge("EXPLAINER", f"Summary of the evidence in this film · {ECB}; {IMF}", 56, 30))
    js_ = [f"tl.set('#{sid}-v0', {{ opacity: .55 }}, {a:.3f});", vdash(sid, a, b),
           rev(f"#{sid}-v2", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_ris - .3, a, .5), mv(f"#{sid}-v1", {"opacity": .55}, t_ris, .5),
           stamp_in(f"#{sid}-vv2", t_dif - .1, a, 0), fade_up(f"#{sid}-vc2", t_lea, a),
           rev(f"#{sid}-v2 svg rect", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1, "stagger": .6}, t_ris + .3, a, .9, "power2.out"), bw_js,
           rev(f"#{sid}-res", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_imf - .1, a, .6),
           mv(f"#{sid}-res", {"scale": 1.06}, t_res - .2, .3), mv(f"#{sid}-res", {"scale": 1}, t_res + .2, .4)]
    return html, "\n".join(js_)


def s18e(sid, a, b):
    """the three verdicts step back; an empty returns meter rises; it is the question that decides"""
    t_whe, t_bub, t_dep, t_ret = W("whether", 1094.1), W("bubble", 1094.9), W("depends", 1095.7), W("returns.", 1096.8)
    meter = (f'<div id="{sid}-mt" style="position:absolute;left:760px;top:830px;width:400px;opacity:0"><div style="font:800 26px Inter;color:{GREEN};text-align:center;letter-spacing:.1em">RETURNS</div>'
             f'<div style="margin-top:8px;height:46px;border-radius:10px;border:3px dashed {GREEN};background:rgba(20,40,28,.5);position:relative">'
             f'<div id="{sid}-sh" style="position:absolute;left:0;top:0;width:90px;height:40px;border-radius:8px;background:linear-gradient(90deg,rgba(90,224,154,0),rgba(90,224,154,.55),rgba(90,224,154,0))"></div>'
             f'<div style="position:absolute;left:0;right:0;top:4px;text-align:center;font:900 30px Fraunces;color:{GREEN}">?</div></div></div>')
    html = (bg(LIT) + q_title(sid) + verdict_cards(sid, 3) + meter + grain(sid, .1)
            + EF.badge("EXPLAINER", f"Summary of the evidence in this film · {ECB}; {IMF}", 56, 30))
    js_ = [f"tl.set('#{sid}-v0, #{sid}-v1', {{ opacity: .55 }}, {a:.3f});", vdash(sid, a, b),
           mv(f"#{sid}-v0, #{sid}-v1, #{sid}-v2", {"y": -40, "scale": .8, "transformOrigin": "50% 0%", "opacity": .6, "stagger": .08}, t_whe - .2, .8, "power2.inOut"),
           mv(f"#{sid}-q", {"y": -20, "opacity": .7}, t_whe - .2, .8),
           rev(f"#{sid}-mt", {"opacity": 0, "y": 40}, {"opacity": 1, "y": -100}, t_bub - .2, a, .7, "power2.out"),
           mv(f"#{sid}-mt", {"scale": 1.12}, t_ret - .1, .3), mv(f"#{sid}-mt", {"scale": 1}, t_ret + .3, .4),
           loop(f"#{sid}-mt", {"opacity": 1}, {"opacity": .7}, t_ret + .8, b, .5, True),
           loop(f"#{sid}-sh", {"x": 0}, {"x": 304}, t_bub + .3, b, 1.1, True)]
    _ = t_dep
    return html, "\n".join(js_)


# ── assembly ───────────────────────────────────────────────────────────────────────────────────────────────────
CUTS = {"s14a": A2.END, "s14b": cut("c06_02"), "s14c": cut("c06_04"), "s14d": cut("c06_06"), "s14e": cut("c06_06a"), "s14f": cut("c06_07"),
        "s15a": cut("c06_08"), "s15b": cut("c06_10a"), "s15c": cut("c06_10b"), "s15d": cut("c06_10c"),
        "s16a": cut("c06_11"), "s16b": cut("c06_12"), "s16c": cut("c06_14"), "s16d": cut("c06_16"), "s16e": cut("c06_16b"), "s16f": cut("c06_16c"),
        "s16g": cut("c06_16d"),
        "s17a": cut("c07_01"), "s17b": cut("c07_06a"), "s17c": cut("c07_09"), "s17d": cut("c07_11"), "s17e": cut("c07_11b"), "s17f": cut("c07_11c"),
        "s17g": cut("c07_11d"),
        "s18a": cut("c07_12"), "s18b": cut("c07_16"), "s18c": cut("c07_18"), "s18d": cut("c07_19"), "s18e": cut("c07_20")}
END = cut("c08_01")
FNS = {k: globals()[k] for k in CUTS}
_ids = list(CUTS)
SHOTS = [(sid, FNS[sid], CUTS[sid], CUTS[_ids[k + 1]] if k + 1 < len(_ids) else END) for k, sid in enumerate(_ids)]
assert F["ig_share_2026"].value == 10 and F["ai_gdp"].value == 3 and abs(F["net_gdp"].value - 1.10) < 1e-9 and F["offbs"].value == 4


def build():
    out = []
    for sid, fn, a, b in SHOTS:
        html, js_ = fn(sid, a, b)
        out.append((sid, a, b, f'<div class="shot" id="{sid}">{html}</div>', js_))
    return out


if __name__ == "__main__":
    for sid, a, b, h, j in build():
        print(f"{sid} {a:8.3f} {b:8.3f} {b - a:6.2f}s html {len(h):6d} js {len(j):6d}")
