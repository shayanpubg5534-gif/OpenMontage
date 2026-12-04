"""Act 4: q19–q21 (≈ 1099 s → 1394.75 s), what is different, a scenario, and the lesson, in the editorial direction of
Acts 1–3 (no characters). Standard: art-direction.md ("Documentary-wide creative and motion standard") and
QUALITY_CHECKLIST.md. Every composition is used once; the palette moves from sepia and night (ch 8) through dusk
(ch 9) to night and dawn (ch 10), and the film ends on the dawn.

  q19 · what is different (ch 8)
    s19a  "There are several important differences…"                         1999 page | 2026 campus, a divider drawn between
    s19b  "…startups…sky-high valuations…weak business models…limited…"     storefronts under price tags on strings; empty jars
    s19c  "Today…highly profitable…cloud, advertising, software…commerce."  five revenue rivers into one company; profit gauge
    s19d  "This gives them resources…never possessed."                       a lit pedestal of resources | a dot-com on stilts
    s19e  "…practical applications today…genuine economic benefits."        a dolly along four working screens; value collects
    s19f  "…can still make unprofitable investments…every company…"         a project that earns too little; a core that pays some
    s19g  "During the internet boom…fibre…more slowly than expected."         a cross-section: fibre laid, mostly dark; losses
    s19h  "Yet those networks eventually…digital economy."                    the same strands light; the town above wakes
    s19i  "…similar pattern…Society could benefit…original investors."       light threads to homes; the investors' ledger red
    s19j  "Technological success and investment success…"                    two plaques under two lights
  q20 · a scenario (ch 9, dusk)
    s20a  "Imagine that AI adoption continues growing, but…"                 the use line soars; the payments trickle into a vast basin
    s20b  "Cloud companies…fewer orders…tenants…mounting pressure."          a dusk panorama, station by station
    s20c  "Investors would begin revising…before…visible."                   a trading screen: prices fall before the economy
    s20d  "…beyond technology companies. Retirement funds…institutions…"     ripples on dark water reach three floats
    s20e  "Construction companies, electricity providers…expansion."          suppliers along one road into a build site
    s20f  "But a collapse is not inevitable…difficult to anticipate today."  dawn; three streams fill the returns meter
    s20g  "…a gradual adjustment rather than a dramatic crash."              a gentle slope beside a cliff; the train descends
    s20h  "The future depends on how these competing forces develop."         a balance in fog that never settles
  q21 · the lesson (ch 10)
    s21a  "…correctly identify…misunderstand its financial value."           the Nasdaq printed in a 2002 paper, annotated in ink
    s21b  "The internet changed the world."                                   US internet use fills with light (DATA)
    s21c  "But not every internet company deserved its valuation."           the opening's 1999 holdings fall away
    s21d  "Artificial intelligence may also transform the global economy."   the campus on the curve of a turning world
    s21e  "Yet none of that eliminates…disappointing returns."               a storm gathers over the hall
    s21f  "The most important question is not whether AI is useful."         a typed card, set aside
    s21g  "It is whether the profits…commitments being made today."          the second card; profits against commitments
    s21h  "History does not tell us exactly what will happen next."          the calendar runs past 2026 to 20??
    s21i  "…when financial expectations move too far ahead of…reality."      a kite pulling away from its stake
    s21j  "The dot-com generation learned that lesson the hard way."         the 1999 page yellows; −77.9 % stamped
    s21k  "Whether the AI generation will learn it differently…"            dawn over the campus
    s21l  "This is The Epoch Ledger. Understanding the past…"                the title over the dawn; fade to black
Companies are fictional or generic (the narration names none here). Data: Nasdaq daily closes (EF.nasdaq_daily), World
Bank IT.NET.USER.ZS. Everything else is illustration, labelled. Original implementation.
"""
from __future__ import annotations

import math
import random
from datetime import date

import act1 as A1
import act2 as A2
import act3 as A3
import editorial_frames as EF
import explain as X
import opening_v3 as O
from common import line
import common as C

W, rev, mv, count, bg, head, grain = A1.W, A1.rev, A1.mv, A1.count, A1.bg, A1.head, A1.grain
GOLD, CREAM, CORAL, MUTED, BLUE, GREEN, TEAL = A1.GOLD, A1.CREAM, A1.CORAL, A1.MUTED, A1.BLUE, A1.GREEN, A1.TEAL
loop, label, driver, Iso = A1.loop, A2.label, A2.driver, A2.Iso
LIT, SEPIA, COIN, COIN_G, BUNDLE, PULSE, BOLT = A2.LIT, A2.SEPIA, A2.COIN, A2.COIN_G, A2.BUNDLE, A2.PULSE, A2.BOLT
fig, put, ill, wrap, stream, svg, floor_shadow = A3.fig, A3.put, A3.ill, A3.wrap, A3.stream, A3.svg, A3.floor_shadow
tag, stamp, stamp_in, fade_up, hatch, COUPON, COIN_C = A3.tag, A3.stamp, A3.stamp_in, A3.fade_up, A3.hatch, A3.COUPON, A3.COIN_C
INTERP = A1._interp_js()
cut = A3.cut

DUSK = "radial-gradient(ellipse 70% 66% at 50% 62%,#3b2c42,#1a1428 62%,#09070f)"
SEPIA_F = "sepia(.8) saturate(.75) brightness(.9)"
INK = "#2a2218"
OFFICE = dict(lit=.7)
HOUSE_B = dict(seed=305, col="#b9c4cf", roof=0x3a4a5a)
K8, K9, K10 = "ACT 4 · WHAT IS DIFFERENT", "A SCENARIO · IF RETURNS DISAPPOINT", "THE LESSON"


# ── small shared devices ────────────────────────────────────────────────────────────────────────────────────────
def motes(idd, n, box, a, b, col="#ffe6b8", seed=1, vy=-16, r=(3, 6), op=.75):
    """drifting light motes (dust in a beam, embers): one deterministic clock"""
    x0, y0, x1, y1 = box
    rng = random.Random(seed)
    P = [[round(rng.uniform(x0, x1), 1), round(rng.uniform(y0, y1), 1), round(rng.uniform(.6, 1.4), 2), round(rng.uniform(0, 6.28), 2)] for _ in range(n)]
    s = f'<g id="{idd}">' + "".join(f'<circle r="{rng.uniform(*r):.1f}" fill="{col}" opacity="0"/>' for _ in range(n)) + "</g>"
    body = (f"const P = {P}; for (let k = 0; k < P.length; k++) {{ const p = P[k], c = C[k];"
            f" const y = {y0} + ((((p[1] - {y0}) + {vy} * p[2] * (t - {a:.3f})) % {y1 - y0}) + {y1 - y0}) % {y1 - y0};"
            f" const x = p[0] + 26 * Math.sin((t - {a:.3f}) * .45 * p[2] + p[3]);"
            f" c.setAttribute('cx', x.toFixed(1)); c.setAttribute('cy', y.toFixed(1));"
            f" c.setAttribute('opacity', ({op} * (.55 + .45 * Math.sin((t - {a:.3f}) * 1.3 * p[2] + p[3])) * Math.min(1, (t - {a:.3f}) * 2, ({b:.3f} - t) * 2)).toFixed(3)); }}")
    return s, driver(a, b, body, f"const C = [...document.getElementById('{idd}').children];")


def push(sel, a, b, s1=1.05, origin="50% 50%", s0=1.0):
    """a slow camera push over the whole shot"""
    return rev(sel, {"scale": s0, "transformOrigin": origin}, {"scale": s1, "transformOrigin": origin}, a, a, b - a - .03, "none")


def sky(idd, stops):
    return (f'<linearGradient id="{idd}" x1="0" x2="0" y1="0" y2="1">'
            + "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops) + "</linearGradient>")


def typed(idd, x, y, w, size, col=CREAM, font="Fraunces", weight=800, extra=""):
    return f'<div id="{idd}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;font:{weight} {size}px/1.15 {font};color:{col};{extra}"></div>'


# ═══ q19 · what is different ═══════════════════════════════════════════════════════════════════════════════════
def s19a(sid, a, b):
    """1999 (a recreated brokerage page, sepia) | 2026 (the lit campus); a gold divider is drawn between them"""
    t_sev, t_dif, t_dot, t_cur, t_boo = W("several", 1099.7), W("differences", 1100.6), W("dot", 1102.1), W("current", 1103.6), W("boom.", 1104.6)
    left = (f'<div id="{sid}-L" style="position:absolute;left:0;top:0;width:958px;height:1080px;overflow:hidden;background:{SEPIA}">'
            f'<div id="{sid}-pg" style="position:absolute;left:60px;top:320px;width:1096px;transform:scale(.8);transform-origin:0 0;filter:{SEPIA_F};'
            f'box-shadow:0 30px 60px rgba(0,0,0,.6);background:#fff">{EF._page()}</div>'
            f'<div style="position:absolute;left:70px;top:206px;font:800 80px/1 Fraunces;color:#e8d2a0">1999</div>'
            f'<svg id="{sid}-cur" viewBox="0 0 22 30" style="position:absolute;left:0;top:0;width:26px;height:36px"><path d="M1 1 L1 23 L7 17 L11 27 L15 25 L11 16 L19 16 Z" fill="#fff" stroke="#000" stroke-width="1.4"/></svg></div>')
    R = 962
    pl = (floor_shadow(R + 470, 760, 420) + ill("dchall_l", R + 380, 760, 250, "", "dchall", w=170, d=150, h=70)
          + ill("cloud", R + 720, 720, 210) + ill("hq", R + 150, 700, 230))
    p_svg, p_js = stream(f"{sid}-pk", f"M{R + 200},{690} Q{R + 420},{800} {R + 700},{700}", A2.PULSE, t_cur - .3, b, a, b, 7, 1.8)
    right = (f'<div id="{sid}-R" style="position:absolute;left:{R}px;top:0;width:{1920 - R}px;height:1080px;overflow:hidden;background:{LIT}"></div>'
             f'<div id="{sid}-y1" style="position:absolute;left:{R + 70}px;top:206px;font:800 80px/1 Fraunces;color:{BLUE}">2026</div>')
    html = (left + right + svg(f'<g id="{sid}-pl">{pl}</g>' + p_svg)
            + f'<div id="{sid}-dv" style="position:absolute;left:956px;top:0;width:6px;height:1080px;background:linear-gradient(180deg,{GOLD},#8a6418);box-shadow:0 0 26px rgba(232,182,76,.7)"></div>'
            + f'<div style="position:absolute;left:0;top:0;width:1920px;height:190px;background:linear-gradient(180deg,rgba(6,8,12,.92),rgba(6,8,12,0))"></div>'
            + f'<div class="kick" style="position:absolute;left:110px;top:80px">{K8}</div>' + typed(f"{sid}-t", 110, 116, 1500, 56)
            + grain(sid, .1) + EF.badge("EXPLAINER", "1999: recreated web page, fictional broker · 2026: illustration", 56, 30))
    cur = (f"const u = Math.max(0, t - {t_dot - .2:.3f}); c.style.left = (300 + 120 * Math.sin(u * .7) + u * 40).toFixed(1) + 'px';"
           f" c.style.top = (560 + 60 * Math.sin(u * 1.1 + 1)).toFixed(1) + 'px';")
    js_ = [X.type_on(f"{sid}-t", "Several important differences", a + .1, t_dif + .5 - a),
           rev(f"#{sid}-dv", {"scaleY": 0, "transformOrigin": "50% 0%"}, {"scaleY": 1}, t_dif - .1, a, 1.1, "power2.inOut"),
           rev(f"#{sid}-L", {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, t_dot - .4, a, .7),
           rev(f"#{sid}-pg", {"y": 0}, {"y": -40}, t_dot - .4, a, b - t_dot + .3, "none"),
           driver(a, b, cur, f"const c = document.getElementById('{sid}-cur');"),
           rev(f"#{sid}-R, #{sid}-y1", {"opacity": 0}, {"opacity": 1}, t_cur - .5, a, .6),
           rev(f"#{sid}-pl", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_cur - .4, a, .8), p_js,
           mv(f"#{sid}-dv", {"boxShadow": "0 0 50px rgba(232,182,76,1)"}, t_boo, .4)]
    _ = t_sev
    return html, "\n".join(js_)


VAL = [6.1, 4.3, 1.9, 1.2, 8.4]                         # illustrative peak valuations ($ billions) of the five fictional names


def s19b(sid, a, b):
    """five fictional 1999 storefronts; their price tags float sky-high on strings; the business models crack; the
    cash jars below are nearly empty and draining"""
    t_man, t_att, t_sky, t_val, t_wea, t_bus, t_lim, t_res = (W("Many", 1105.6), W("attracted", 1107.9), W("sky", 1108.4), W("valuations", 1109.1),
                                                             W("weak", 1113.3), W("business", 1113.6), W("limited", 1115.1), W("resources.", 1116.2))
    X0, CW, CY = 130, 300, 520
    cards, tags, jars, cracks = "", "", "", ""
    cols = ["#2a5ab8", "#7a2a8a", "#2a8a4a", "#c86a1a", "#b8202a"]
    for k, n in enumerate(A1.DOTCOMS):
        x = X0 + k * 340
        cards += (f'<g id="{sid}-c{k}"><rect x="{x}" y="{CY}" width="{CW}" height="190" fill="#efe6d2" stroke="#5a4a30" stroke-width="3"/>'
                  f'<rect x="{x}" y="{CY}" width="{CW}" height="34" fill="{cols[k]}"/><circle cx="{x + 16}" cy="{CY + 17}" r="5" fill="#fff" opacity=".8"/>'
                  f'<text x="{x + CW / 2}" y="{CY + 86}" text-anchor="middle" font-family="Liberation Serif" font-weight="700" font-size="34" fill="{INK}">{n}</text>'
                  f'<text x="{x + CW / 2}" y="{CY + 116}" text-anchor="middle" font-family="Liberation Sans" font-size="18" fill="#6a5a40">.com</text>'
                  f'<rect x="{x + 40}" y="{CY + 140}" width="{CW - 80}" height="22" fill="#d8c8a0" stroke="#8a7a50"/>'
                  f'<text x="{x + CW / 2}" y="{CY + 157}" text-anchor="middle" font-family="Liberation Sans" font-weight="700" font-size="14" fill="#5a4a30">ENTER SITE &gt;&gt;</text></g>')
        tags += (f'<line id="{sid}-s{k}" x1="{x + CW / 2}" y1="{CY}" x2="{x + CW / 2}" y2="{CY}" stroke="#d8c8a0" stroke-width="2"/>'
                 f'<g id="{sid}-g{k}"><path d="M-70,-28 h120 l22,28 l-22,28 h-120 z" fill="#f5e6b8" stroke="#8a6a30" stroke-width="2.5"/><circle cx="34" cy="0" r="6" fill="#2a2014"/>'
                 f'<text id="{sid}-v{k}" x="-12" y="10" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="28" fill="{INK}">$0.0B</text></g>')
        jars += (f'<g transform="translate({x + CW / 2},{CY + 250}) scale(.8)"><path d="M-46,-62 h92 v8 q-6,4 -6,12 v86 q0,10 -10,10 h-60 q-10,0 -10,-10 v-86 q0,-8 -6,-12 z" fill="rgba(240,230,200,.08)" stroke="#d8c8a0" stroke-width="3"/>'
                 f'<rect id="{sid}-j{k}" x="-38" y="44" width="76" height="0" rx="3" fill="{GREEN}" opacity=".85"/></g>')
        cracks += X.path(f"{sid}-k{k}", f"M{x + 30 + k * 9},{CY + 34} l30,40 l-18,26 l34,48 l-12,40", "#3a2a1a", 4)
    s_ = svg(cards + cracks + tags + f'<g id="{sid}-jr" opacity="0">{jars}</g>')
    body = ("for (let k = 0; k < 5; k++) { const r = I(R, t) * (0.75 + .1 * (k % 3)), bob = Math.sin(t * 1.6 + k * 1.3) * 7, x = " + str(X0 + CW // 2) + " + k * 340;"
            f" const y = {CY} - 70 - r + bob; G[k].setAttribute('transform', 'translate(' + x + ',' + y.toFixed(1) + ') rotate(' + (Math.sin(t * 1.1 + k) * 4).toFixed(2) + ')');"
            " S[k].setAttribute('y2', (y + 28).toFixed(1));"
            f" const v = V[k] * Math.min(1, I(R, t) / 190); T[k].textContent = '$' + v.toFixed(1) + 'B';"
            f" const h = Math.max(0, I(J, t) * (k === 4 ? .7 : 1) - (k * 3)); Q[k].setAttribute('height', h.toFixed(1)); Q[k].setAttribute('y', (44 - h).toFixed(1)); }}")
    pre = (INTERP + f" const R = [[{a:.3f}, 0], [{t_att:.3f}, 20, 's'], [{t_val + .6:.3f}, 190, 's']], J = [[{t_lim - .3:.3f}, 26], [{b:.3f}, 6]], V = {VAL};"
           f" const G = [0,1,2,3,4].map(k => document.getElementById('{sid}-g' + k)), S = [0,1,2,3,4].map(k => document.getElementById('{sid}-s' + k)),"
           f" T = [0,1,2,3,4].map(k => document.getElementById('{sid}-v' + k)), Q = [0,1,2,3,4].map(k => document.getElementById('{sid}-j' + k));")
    html = (bg(SEPIA) + head("THE DOT-COM ERA", "Sky-high valuations, thin foundations", 110, 96, 1500, 52) + s_
            + label(f"{sid}-lw", 130, 826, "weak business models", 28, "#e8c890", 800, "opacity:0")
            + label(f"{sid}-lj", 1300, 826, "cash to survive: limited", 28, "#e8c890", 800, "opacity:0")
            + grain(sid, .16) + EF.badge("EXPLAINER", "Fictional companies · illustrative valuations", 56, 30))
    js_ = [driver(a, b, body, pre),
           *[rev(f"#{sid}-c{k}", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .1 + .25 * k, a, .5) for k in range(5)],
           *[X.draw(f"#{sid}-k{k}", t_wea + .1 * k, a, .5, "power1.in") for k in range(5)],
           loop(f"#{sid}-c0, #{sid}-c2, #{sid}-c4", {"rotation": -.8, "svgOrigin": "960 710"}, {"rotation": .8, "svgOrigin": "960 710"}, t_bus, b, .9, True),
           fade_up(f"#{sid}-lw", t_bus, a),
           rev(f"#{sid}-jr", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_lim - .3, a, .5), fade_up(f"#{sid}-lj", t_res - .3, a)]
    _ = t_man, t_sky
    return html, "\n".join(js_)


RIV = [("cloud computing", "cloud", 1127.5), ("advertising", "advertising,", 1129.1), ("software", "software,", 1130.2),
       ("subscriptions", "subscriptions,", 1131.1), ("digital commerce", "commerce.", 1132.6)]


def s19c(sid, a, b):
    """several large companies (generic, illustrated); profit; then five revenue rivers converge on one of them"""
    t_tod, t_lar, t_pro, t_bus, t_gen = W("Today,", 1117.5), W("largest", 1118.9), W("profitable", 1124.2), W("businesses.", 1124.8), W("generate", 1126.2)
    HX, HB = 1180, 720
    comp = (wrap(f"{sid}-h1", ill("hq", HX - 250, HB - 70, 220, "", None, 'style="filter:brightness(.6)"'))
            + wrap(f"{sid}-h2", ill("hq", HX + 260, HB - 60, 230, "", None, 'style="filter:brightness(.6)"'))
            + floor_shadow(HX, HB, 260) + wrap(f"{sid}-h0", ill("hq", HX, HB, 360)))
    riv, sj = "", []
    for k, (cx, top) in enumerate(((HX, HB - 330), (HX - 250, HB - 270), (HX + 260, HB - 270))):
        s_, j_ = stream(f"{sid}-up{k}", f"M{cx},{top} L{cx + 20},{top - 190}", COIN_G, a + .4 + .3 * k, b, a, b, 4, 1.8)
        riv += s_
        sj.append(j_)
    for k, (n, w, tw) in enumerate(RIV):
        y = 300 + k * 92
        d = f"M420,{y} C700,{y} 820,{HB - 150 + k * 18} {HX - 90},{HB - 120 + k * 14}"
        riv += X.path(f"{sid}-r{k}", d, GREEN, 9, 'stroke-opacity=".5"')
        s_, j_ = stream(f"{sid}-f{k}", d, COIN_G, W(w, tw) + .1, b, a, b, 6, 2.2)
        riv += s_
        sj += [X.draw(f"#{sid}-r{k}", W(w, tw) - .15, a, .9, "power1.inOut"), j_]
    lbl = "".join(label(f"{sid}-n{k}", 110, 280 + k * 92, n, 28, CREAM, 800, "opacity:0") for k, (n, *_r) in enumerate(RIV))
    gauge = (f'<div id="{sid}-pm" style="position:absolute;left:1620px;top:300px;width:150px;opacity:0"><div style="font:800 22px Inter;letter-spacing:.12em;color:{GREEN};text-align:center">PROFIT</div>'
             f'<div style="margin-top:8px;height:380px;border-radius:12px;border:3px solid #5a8a70;background:#0b1a14;position:relative;overflow:hidden">'
             f'<div id="{sid}-pf" style="position:absolute;left:0;right:0;bottom:0;height:0;background:linear-gradient(90deg,#1f6a44,{GREEN} 45%,#8af0b8 55%,#1f6a44)"></div></div></div>')
    html = (bg(LIT) + head("DIFFERENCE 1 · PROFITS", "Today's largest investors already earn", 110, 96, 1400, 52)
            + svg(comp + riv) + lbl + gauge
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic large technology companies", 56, 30))
    js_ = [rev(f"#{sid}-h0", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, a + .05, a, .8),
           rev(f"#{sid}-h1, #{sid}-h2", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_lar - .2, a, .6),
           loop(f"#{sid}-h0", {"y": 0}, {"y": -6}, a + .9, b, 2.4, True),
           rev(f"#{sid}-pm", {"opacity": 0, "x": 30}, {"opacity": 1, "x": 0}, t_pro - .6, a, .5),
           rev(f"#{sid}-pf", {"height": 0}, {"height": 300}, t_pro - .2, a, 1.6, "power2.out"),
           loop(f"#{sid}-pf", {"filter": "brightness(1)"}, {"filter": "brightness(1.35)"}, t_bus + .6, b, .8, True),
           *[fade_up(f"#{sid}-n{k}", W(w, tw) - .3, a) for k, (n, w, tw) in enumerate(RIV)], *sj,
           mv(f"#{sid}-h1, #{sid}-h2", {"opacity": .35}, t_gen - .3, .6)]
    _ = t_tod
    return html, "\n".join(js_)


def s19d(sid, a, b):
    """resources: a lit pedestal of reserves, cash flow and customers under the company | a sepia dot-com office on stilts"""
    t_giv, t_res, t_man, t_spe, t_nev, t_pos = (W("gives", 1133.9), W("resources", 1134.5), W("many", 1135.7), W("speculative", 1136.0),
                                                W("never", 1137.9), W("possessed.", 1138.6))
    LX, PY = 560, 760
    layers = [("existing customers", "#2f6a8a"), ("cash reserves", "#2f7a4a"), ("cash flow", "#3f9a5a")]
    ped = ""
    for k, (n, c) in enumerate(layers):
        y = PY - (k + 1) * 74
        ped += (f'<g id="{sid}-p{k}"><rect x="{LX - 250 + k * 18}" y="{y}" width="{500 - k * 36}" height="70" rx="6" fill="{c}" stroke="#0a0e16" stroke-width="2"/>'
                f'<rect x="{LX - 250 + k * 18}" y="{y}" width="{500 - k * 36}" height="10" rx="4" fill="#fff" opacity=".18"/>'
                f'<text x="{LX}" y="{y + 45}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" fill="#eaf6ee">{n}</text></g>')
    top = PY - 3 * 74
    co = wrap(f"{sid}-co", ill("hq", LX, top + 4, 240))
    RX = 1420
    stilts = "".join(f'<line x1="{RX - 120 + k * 80}" y1="{PY - 200}" x2="{RX - 130 + k * 86}" y2="{PY}" stroke="#a08a60" stroke-width="7"/>' for k in range(4))
    dot = (f'<g id="{sid}-dc"><g id="{sid}-dw">{stilts}<rect x="{RX - 170}" y="{PY - 212}" width="340" height="14" fill="#8a7450"/>'
           + put(fig("office0", "office2000", 200, **OFFICE), RX, PY - 210, 200, "", f'style="filter:{SEPIA_F}"') + "</g></g>")
    ghost = (f'<g id="{sid}-gh" opacity="0">' + "".join(f'<rect x="{RX - 250 + k * 18}" y="{PY - (k + 1) * 74}" width="{500 - k * 36}" height="70" rx="6" fill="none" '
                                                       f'stroke="#e8c890" stroke-width="3" stroke-dasharray="12 9"/>' for k in range(3)) + "</g>")
    cf_svg, cf_js = stream(f"{sid}-cf", f"M110,{PY - 120} Q260,{PY - 40} {LX - 250},{PY - 60}", COIN_G, a + .3, b, a, b, 6, 1.8)
    html = (bg(LIT) + f'<div style="position:absolute;left:960px;top:0;width:960px;height:1080px;background:{SEPIA};opacity:.92"></div>'
            + head("DIFFERENCE 2 · RESOURCES", "What the dot-coms never had", 110, 96, 1400, 52)
            + svg(floor_shadow(LX, PY, 300) + ped + co + floor_shadow(RX, PY, 220) + ghost + dot + cf_svg)
            + label(f"{sid}-l0", LX, 800, "today's large investors", 28, CREAM, 800, "opacity:0", "center")
            + label(f"{sid}-l1", RX, 800, "a speculative dot-com (fictional)", 28, "#e8c890", 800, "opacity:0", "center")
            + label(f"{sid}-l2", RX, 296, "never possessed", 30, "#e8c890", 800, "opacity:0", "center")
            + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · generic companies", 56, 30))
    js_ = [rev(f"#{sid}-co", {"opacity": 0}, {"opacity": 1}, a + .05, a, .6), cf_js,
           *[rev(f"#{sid}-p{k}", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_res - .1 + .3 * k, a, .5, "back.out(1.4)") for k in range(3)],
           rev(f"#{sid}-co", {"y": 230}, {"y": 0}, t_res - .1, a, 1.2, "power2.out"),
           fade_up(f"#{sid}-l0", t_res + .6, a),
           rev(f"#{sid}-dc", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_man - .3, a, .6),
           loop(f"#{sid}-dw", {"rotation": -1.6, "svgOrigin": f"{RX} {PY}"}, {"rotation": 1.6, "svgOrigin": f"{RX} {PY}"}, t_man, b, .7, True),
           fade_up(f"#{sid}-l1", t_spe, a),
           rev(f"#{sid}-gh", {"opacity": 0}, {"opacity": 1}, t_nev - .1, a, .6), fade_up(f"#{sid}-l2", t_pos - .2, a)]
    _ = t_giv
    return html, "\n".join(js_)


SCR = [("software development", "software", 1145.9), ("customer support", "customer", 1147.6), ("research", "research,", 1148.9), ("administrative work", "administrative", 1149.7)]
CODE = "def total(orders):\n    s = 0\n    for o in orders:\n        s += o.price * o.qty\n    return s"


def screen(sid, k, x):
    """a lit monitor doing one kind of work"""
    n = SCR[k][0]
    inner = ""
    if k == 0:
        inner = f'<pre id="{sid}-code" style="margin:0;font:600 26px/1.4 \'DejaVu Sans Mono\';color:#bfe8ff;white-space:pre"></pre>'
    elif k == 1:
        inner = "".join(f'<div class="{sid}-b" style="max-width:420px;margin:{"0 0 14px auto" if i % 2 else "0 0 14px 0"};padding:12px 18px;border-radius:16px;'
                        f'background:{"#2f6a8a" if i % 2 else "#2a3448"};font:600 24px Inter;color:#eaf2ff;opacity:0">{m}</div>'
                        for i, m in enumerate(("My order hasn't arrived.", "It ships today: here is the tracking link.", "Thanks!")))
    elif k == 2:
        inner = ("".join(f'<div style="height:16px;margin:0 0 16px;border-radius:4px;background:#3a4660;width:{w}%"></div>' for w in (92, 84, 96, 70, 88))
                 + f'<div id="{sid}-hl" style="position:absolute;left:30px;top:94px;height:20px;width:0;background:rgba(232,182,76,.55);border-radius:4px"></div>'
                 + f'<svg width="560" height="120" viewBox="0 0 560 120"><path id="{sid}-rl" d="M0,110" fill="none" stroke="{TEAL}" stroke-width="5"/></svg>')
    else:
        inner = ('<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:6px">'
                 + "".join(f'<div class="{sid}-cell" style="height:46px;border-radius:4px;background:#1e2840;font:600 20px/46px \'DejaVu Sans Mono\';color:#bfe8ff;text-align:center;opacity:.25">'
                           f'{["Q1", "Q2", "Q3", "Q4"][i % 4] if i < 4 else f"{(i * 37) % 90 + 10}.{i % 10}"}</div>' for i in range(20)) + "</div>")
    return (f'<div id="{sid}-m{k}" style="position:absolute;left:{x}px;top:250px;width:700px;height:430px;border-radius:18px;background:#0b0f18;'
            f'border:10px solid #232a38;box-shadow:0 30px 60px rgba(0,0,0,.55),0 0 80px rgba(127,200,240,.12)">'
            f'<div style="position:absolute;left:0;right:0;top:0;height:40px;background:#161d2c;font:700 20px/40px Inter;color:{MUTED};padding-left:18px;letter-spacing:.08em">{n.upper()}</div>'
            f'<div style="position:absolute;left:30px;right:30px;top:62px;bottom:20px;overflow:hidden">{inner}</div></div>'
            f'<div style="position:absolute;left:{x + 300}px;top:690px;width:100px;height:50px;background:linear-gradient(#232a38,#151a24)"></div>')


def s19e(sid, a, b):
    """a slow dolly along four screens at work; then pull back: value collects from all four"""
    t_art, t_pra, t_bus = W("Artificial", 1139.8), W("practical", 1141.9), W("Businesses", 1144.5)
    tw = [W(w, t) for _n, w, t in SCR]
    t_cre, t_gen, t_ben = W("creating", 1151.1), W("genuine", 1151.5), W("benefits.", 1152.7)
    XS = [200, 980, 1760, 2540]
    strip = f'<div id="{sid}-st" style="position:absolute;left:0;top:0;width:3400px;height:1080px">' + "".join(screen(sid, k, x) for k, x in enumerate(XS)) + "</div>"
    cam = f'<div id="{sid}-cam" style="position:absolute;left:0;top:0;width:3400px;height:1080px">{strip}</div>'
    # after the pull-back (scale .56, x -2, y 150) the screens' bottoms sit near y 540 and their centres at:
    cx = [(x + 350) * .56 - 2 for x in XS]
    vs, vj = "", []
    for k, c in enumerate(cx):
        d = f"M{c:.0f},{560} C{c:.0f},{650} {960 + (c - 960) * .3:.0f},{640} 960,{720}"
        s_, j_ = stream(f"{sid}-v{k}", d, COIN_G, t_gen - .1, b, a, b, 4, 1.4)
        vs += s_
        vj.append(j_)
    pool = (f'<div id="{sid}-vb" style="position:absolute;left:760px;top:715px;width:400px;height:70px;border-radius:12px;border:3px solid {GREEN};'
            f'background:rgba(20,50,32,.75);font:800 28px/64px Inter;color:{GREEN};text-align:center;opacity:0">economic benefits</div>')
    html = (bg(LIT) + cam + svg(vs) + pool
            + f'<div style="position:absolute;left:0;top:0;width:1920px;height:220px;background:linear-gradient(180deg,rgba(6,9,16,.95),rgba(6,9,16,0))"></div>'
            + f'<div class="kick" style="position:absolute;left:110px;top:80px">DIFFERENCE 3 · IN USE TODAY</div>' + typed(f"{sid}-t", 110, 116, 1500, 52)
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic workplace uses", 56, 30))
    J = [X.type_on(f"{sid}-t", "Practical applications, already at work", t_art, t_pra + 1.3 - t_art),
         rev(f"#{sid}-m0", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .05, a, .6),
         rev(f"#{sid}-st", {"x": 0}, {"x": -1330}, t_bus, a, t_cre - t_bus, "power1.inOut"),
         X.type_on(f"{sid}-code", CODE, a + .3, tw[1] - a),
         *[rev(f".{sid}-b:nth-child({i + 1})", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0}, tw[1] + .1 + .6 * i, a, .35) for i in range(3)],
         rev(f"#{sid}-hl", {"width": 0}, {"width": 440}, tw[2] - .1, a, .8, "power1.inOut"),
         X.trace(f"{sid}-rl", [[i * 40, round(110 - 90 * (1 - math.exp(-i / 5)) - 6 * math.sin(i), 1), 0] for i in range(15)], tw[2] - .2, 2.2, "none"),
         *[rev(f".{sid}-cell:nth-child({i + 1})", {"opacity": .25}, {"opacity": 1}, tw[3] - .4 + .07 * i, a, .2) for i in range(20)],
         rev(f"#{sid}-cam", {"scale": 1, "x": 0, "y": 0, "transformOrigin": "0px 0px"}, {"scale": .56, "x": -2, "y": 150, "transformOrigin": "0px 0px"}, t_cre - .3, a, 1.0, "power2.inOut"),
         f"tl.to('#{sid}-st', {{ x: 0, duration: 1.0, ease: 'power2.inOut' }}, {t_cre - .3:.3f});",
         rev(f"#{sid}-vb", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_gen + .2, a, .5), *vj,
         mv(f"#{sid}-vb", {"boxShadow": "0 0 40px rgba(63,191,122,.8)"}, t_ben, .4)]
    return html, "\n".join(J)


CORE = [("chip maker", "fab", None, {}), ("cloud company", "cloud", None, {}), ("AI developer", "dev", None, {}),
        ("data-centre owner", "dchall_s", "dchall", dict(w=120, d=110, h=56)), ("start-up", "office1", "office2000", OFFICE), ("lender", "bank", None, {})]
PAID = {0, 1}                                         # illustrative: the returns reach only some of them


def s19f(sid, a, b):
    """A: a profitable company's project returns less than it cost. B: one useful technology at the centre; all invest,
    returns reach only some"""
    t_how, t_pro, t_unp, t_inv = W("However,", 1154.0), W("profitable", 1155.0), W("unprofitable", 1156.9), W("investments.", 1157.8)
    t_use, t_gua, t_att, t_eve, t_dev = W("useful", 1159.5), W("guarantee", 1161.5), W("attractive", 1162.0), W("every", 1163.9), W("developing", 1165.8)
    # A
    A_ = (floor_shadow(420, 720, 220) + wrap(f"{sid}-ah", ill("hq", 420, 720, 300))
          + wrap(f"{sid}-ap", ill("dcframe_s", 1060, 720, 220, "", "dchall", w=120, d=110, h=56, frame=.45)))
    inv_svg, inv_js = stream(f"{sid}-ai", "M560,560 Q760,470 960,560", COIN, t_how + .2, t_use - .2, a, b, 6, 1.4)
    ret = (f'<div id="{sid}-am" style="position:absolute;left:1360px;top:300px;width:380px;opacity:0">'
           f'<div style="font:800 22px Inter;letter-spacing:.1em;color:{MUTED}">THE PROJECT</div>'
           f'<div style="margin-top:14px;position:relative;height:380px;border-left:3px solid #8a98b4;border-bottom:3px solid #8a98b4">'
           f'<div style="position:absolute;left:30px;bottom:0;width:120px;height:300px;background:linear-gradient(90deg,#8a6418,{GOLD},#8a6418)"></div>'
           f'<div id="{sid}-ar" style="position:absolute;left:200px;bottom:0;width:120px;height:0;background:linear-gradient(90deg,#8a2a1a,{CORAL},#8a2a1a)"></div>'
           f'<div style="position:absolute;left:10px;top:400px;width:160px;text-align:center;font:700 22px Inter;color:{GOLD}">cost</div>'
           f'<div style="position:absolute;left:180px;top:400px;width:160px;text-align:center;font:700 22px Inter;color:{CORAL}">returns</div></div></div>')
    # B
    CX, CY, RX, RY = 960, 520, 560, 250
    nodes, ns, nj = "", "", []
    for k, (n, key, model, o) in enumerate(CORE):
        ang = -math.pi / 2 + k * math.pi / 3 + math.pi / 6
        x, y = CX + RX * math.cos(ang), CY + RY * math.sin(ang) + 40
        p = fig(key, model, 120, **o)
        nodes += (f'<g id="{sid}-n{k}">' + floor_shadow(x, y + 50, 80, None, .45) + put(p, x, y + 50, 120)
                  + f'<text x="{x:.0f}" y="{y + 86:.0f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="24" fill="{CREAM}">{n}</text></g>')
        d_in = f"M{x:.0f},{y:.0f} L{CX + (x - CX) * .22:.0f},{CY + (y - CY) * .22:.0f}"
        s_, j_ = stream(f"{sid}-i{k}", d_in, COIN, t_use - .3 + .1 * k, b, a, b, 4, 1.6)
        ns += s_
        nj.append(j_)
        if k in PAID:
            d_out = f"M{CX + (x - CX) * .22:.0f},{CY + (y - CY) * .22 - 30:.0f} Q{(CX + x) / 2 + 40:.0f},{(CY + y) / 2 - 90:.0f} {x:.0f},{y - 40:.0f}"
            s_, j_ = stream(f"{sid}-o{k}", d_out, COIN_G, t_att, b, a, b, 4, 1.4)
            ns += s_
            nj.append(j_)
    core = (f'<g id="{sid}-core"><circle cx="{CX}" cy="{CY}" r="120" fill="{TEAL}" opacity=".12" filter="url(#soft)" id="{sid}-halo"/>'
            + put(fig("processor", None, 170), CX, CY + 85, 170) + "</g>")
    dim = [k for k in range(6) if k not in PAID]
    html = (bg(LIT) + f'<div id="{sid}-A" style="position:absolute;inset:0">' + svg(A_ + inv_svg) + ret
            + label(f"{sid}-la", 420, 760, "a profitable company", 28, GREEN, 800, "opacity:0", "center")
            + label(f"{sid}-lb", 1060, 760, "a new investment", 28, CREAM, 800, "opacity:0", "center")
            + stamp(f"{sid}-su", 1380, 230, "UNPROFITABLE", CORAL, -5, 32) + "</div>"
            + f'<div id="{sid}-B" style="position:absolute;inset:0;opacity:0">' + svg(nodes + ns + core)
            + label(f"{sid}-lc", CX, CY - 175, "a useful technology", 30, TEAL, 800, "opacity:0", "center") + "</div>"
            + head("BUT…", "Useful is not the same as profitable", 110, 96, 1400, 52)
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic companies", 56, 30))
    js_ = [rev(f"#{sid}-ah", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, a + .05, a, .5), fade_up(f"#{sid}-la", t_pro - .2, a),
           rev(f"#{sid}-ap", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_how + .3, a, .6), fade_up(f"#{sid}-lb", t_how + .6, a), inv_js,
           rev(f"#{sid}-am", {"opacity": 0}, {"opacity": 1}, t_pro + .2, a, .4),
           rev(f"#{sid}-ar", {"height": 0}, {"height": 150}, t_unp - .5, a, 1.0, "power2.out"),
           stamp_in(f"#{sid}-su", t_unp + .3, a, -5),
           mv(f"#{sid}-A", {"opacity": 0, "scale": .92, "transformOrigin": "50% 50%"}, t_use - .7, .6, "power2.in"),
           rev(f"#{sid}-B", {"opacity": 0, "scale": 1.08, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, t_use - .4, a, .7),
           fade_up(f"#{sid}-lc", t_use + .1, a), *nj,
           loop(f"#{sid}-halo", {"attr": {"r": 110}, "opacity": .12}, {"attr": {"r": 160}, "opacity": .4}, t_use, b, .9, True),
           *[mv(f"#{sid}-n{k}", {"filter": "brightness(.4) saturate(.4)"}, t_eve - .1 + .12 * i, .5) for i, k in enumerate(dim)],
           *[mv(f"#{sid}-n{k}", {"filter": "brightness(1.15) drop-shadow(0 0 14px rgba(63,191,122,.7))"}, t_att + .4, .5) for k in PAID]]
    _ = t_inv, t_gua, t_dev
    return html, "\n".join(js_)


# the fibre cross-section (s19g–s19h): one geometry
GY = 430                                     # ground surface
STR = [530 + 12 * k for k in range(6)]       # strand depths


def fibre_scene(sid, drawn=False):
    sk = sky(f"{sid}-sk", [(0, "#1a1712"), (1, "#3a2e1e")]) + sky(f"{sid}-sk2", [(0, "#060b1a"), (1, "#16264a")])
    soil = sky(f"{sid}-so", [(0, "#4a3a28"), (1, "#1e160e")])
    town = wrap(f"{sid}-tw", ill("town", 1240, GY + 6, 240))
    ground = (f'<rect width="1920" height="{GY}" fill="url(#{sid}-sk)"/><rect id="{sid}-nsky" width="1920" height="{GY}" fill="url(#{sid}-sk2)" opacity="0"/>'
              f'<rect y="{GY}" width="1920" height="{1080 - GY}" fill="url(#{sid}-so)"/>'
              + "".join(f'<path d="M0,{y} Q480,{y + 10} 960,{y - 4} T1920,{y + 6}" fill="none" stroke="#2a2014" stroke-width="3" opacity=".6"/>' for y in (620, 700, 790))
              + f'<rect x="0" y="{GY}" width="1920" height="12" fill="#5a4a32"/>'
              + f'<path d="M0,{GY + 60} H1920 V{STR[-1] + 40} H0 Z" fill="#2e2418" opacity=".7"/>')
    strands = "".join(f'<path id="{sid}-x{k}" pathLength="1" d="M-20,{y} H1940" fill="none" stroke="#6a5a44" stroke-width="7" '
                      f'stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="{0 if drawn else 1}"/>' for k, y in enumerate(STR))
    conduit = f'<rect x="-20" y="{STR[0] - 14}" width="1960" height="{STR[-1] - STR[0] + 28}" rx="20" fill="none" stroke="#8a7a5a" stroke-width="3" opacity=".7"/>'
    return sk + soil, ground + town + conduit + strands


def plough(idd):
    return (f'<g id="{idd}"><g transform="translate(0,{GY - 4})"><rect x="-90" y="-62" width="150" height="50" rx="6" fill="#c89a3a" stroke="#2a2014" stroke-width="3"/>'
            '<rect x="20" y="-100" width="56" height="44" rx="4" fill="#d8b050" stroke="#2a2014" stroke-width="3"/><rect x="30" y="-92" width="36" height="22" fill="#6a8aa0"/>'
            '<circle cx="-56" cy="-8" r="16" fill="#2a2014"/><circle cx="34" cy="-8" r="16" fill="#2a2014"/>'
            f'<path d="M-90,-30 L-140,-30 L-150,{STR[-1] - GY + 10}" fill="none" stroke="#3a2e20" stroke-width="10" stroke-linecap="round"/></g></g>')


def s19g(sid, a, b):
    """sepia: a cable plough lays a conduit of fibre under the ground ahead of demand; most strands stay dark; the
    builder (fictional, from the opening's portfolio) loses money; one slow pulse crawls along one strand"""
    t_dur, t_con, t_fib, t_fut, t_som, t_unp, t_dem, t_slo = (W("During", 1167.1), W("constructed", 1169.1), W("fiber", 1170.6), W("future", 1173.3),
                                                              W("Some", 1175.2), W("unsuccessful", 1178.2), W("demand", 1180.0), W("slowly", 1181.5))
    defs, scene = fibre_scene(sid)
    exp = (f'<g id="{sid}-ex" opacity="0"><rect x="60" y="{STR[0] - 60}" width="1800" height="{STR[-1] - STR[0] + 120}" rx="40" fill="none" stroke="{GOLD}" '
           f'stroke-width="4" stroke-dasharray="16 12" class="{sid}-dash"/></g>')
    pl_svg, pl_js = stream(f"{sid}-sp", f"M-20,{STR[2]} H1940", A2.PULSE, t_fib + 1.2, b, a, b, 2, 7.0)
    s_ = svg(f'<g id="{sid}-W" style="filter:{SEPIA_F}">{scene}{exp}{pl_svg}{plough(f"{sid}-pl")}</g>', defs)
    meter = (f'<div id="{sid}-mt" style="position:absolute;left:1380px;top:700px;width:420px;opacity:0;font:800 22px Inter;letter-spacing:.08em;color:#e8c890">STRANDS CARRYING TRAFFIC'
             f'<div style="margin-top:8px;display:flex;gap:8px">' + "".join(f'<div style="flex:1;height:28px;border-radius:5px;background:{"#4ae0d0" if k == 2 else "#3a3024"};border:2px solid #8a7a5a"></div>' for k in range(6))
             + "</div></div>")
    card = A3.doc(f"{sid}-dc", 120, 680, 380, "THE BUILDER · FIBERSPAN NETWORKS (FICTIONAL)", f'<div style="font:700 22px Inter;color:#5a2a20;margin-top:8px">heavy borrowing · traffic below plan</div>', -1.5, "opacity:0")
    html = (bg(SEPIA) + s_ + head("THE 1990s · BUILT AHEAD OF DEMAND", "Fibre laid for traffic that had not arrived", 110, 96, 1500, 50)
            + label(f"{sid}-lf", 110, STR[0] - 56, "fibre-optic cable", 26, "#e8c890", 800, "opacity:0")
            + label(f"{sid}-le", 1500, STR[0] - 104, "sized for expected traffic", 26, GOLD, 800, "opacity:0")
            + meter + card + stamp(f"{sid}-ls", 330, 640, "LOSSES", CORAL, -6, 30)
            + grain(sid, .18) + EF.badge("EXPLAINER", "Illustration · a generic 1990s fibre route; no measured share shown", 56, 30))
    js_ = [rev(f"#{sid}-pl", {"x": 130}, {"x": 2090}, a + .4, a, t_fut - a - .3, "power1.inOut"),
           *[X.draw(f"#{sid}-x{k}", a + .4 + .05 * k, a, t_fut - a - .3, "power1.inOut") for k in range(6)],
           fade_up(f"#{sid}-lf", t_fib, a),
           rev(f"#{sid}-ex", {"opacity": 0}, {"opacity": 1}, t_fut - .2, a, .6), fade_up(f"#{sid}-le", t_fut, a),
           rev(f".{sid}-dash", {"attr": {"stroke-dashoffset": 0}}, {"attr": {"stroke-dashoffset": -200}}, t_fut, a, b - t_fut, "none"),
           rev(f"#{sid}-mt", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_som, a, .5),
           rev(f"#{sid}-dc", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_unp - .8, a, .5), stamp_in(f"#{sid}-ls", t_unp + .1, a, -6),
           pl_js, rev(f"#{sid}-tw", {"opacity": .6}, {"opacity": .85}, t_dem, a, 1.5)]
    _ = t_dur, t_con, t_slo
    return html, "\n".join(js_)


def s19h(sid, a, b):
    """the same strands light: colour returns, pulses run, the years pass, the town above wakes"""
    t_yet, t_eve, t_hel, t_exp, t_dig = W("Yet", 1183.7), W("eventually", 1184.8), W("helped", 1185.5), W("expansion", 1186.8), W("digital", 1188.2)
    defs, scene = fibre_scene(sid, True)
    pul, pj = "", []
    for k, y in enumerate(STR):
        s_, j_ = stream(f"{sid}-p{k}", f"M-20,{y} H1940", A2.PULSE, t_eve + .2 + .15 * k, b, a, b, 5, 2.2 + .25 * k)
        pul += s_
        pj.append(j_)
    s_, j_ = stream(f"{sid}-sp", f"M-20,{STR[2]} H1940", A2.PULSE, a, t_eve + .4, a, b, 2, 7.0)
    pul += s_
    pj.append(j_)
    ups = "".join(X.path(f"{sid}-u{k}", f"M{x},{STR[0] - 10} L{x},{GY - 40 - 30 * (k % 2)}", "#4ae0d0", 4) for k, x in enumerate((1080, 1240, 1400)))
    glow = f'<ellipse id="{sid}-gl" cx="1240" cy="{GY - 60}" rx="380" ry="120" fill="#ffcf7a" opacity="0" filter="url(#soft)"/>'
    s_ = svg(f'<g id="{sid}-W" style="filter:{SEPIA_F}">{glow}{scene}{pul}{ups}</g>', defs)
    yr, n = O.odometer(sid, "yr", 2001, 2015, 1560, 200, 110, CREAM)
    html = (bg(SEPIA) + s_ + yr + head("LATER", "The same cables, eventually busy", 110, 96, 1300, 50)
            + label(f"{sid}-ld", 820, GY - 150, "the digital economy", 30, "#ffd890", 800, "opacity:0", "center")
            + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · the general pattern; no measured share shown", 56, 30))
    js_ = [f"tl.set('#{sid}-W', {{ filter: '{SEPIA_F}' }}, {a:.3f});",
           mv(f"#{sid}-W", {"filter": "sepia(0) saturate(1.1) brightness(1)"}, t_yet + .1, 1.6, "power1.inOut"),
           *[mv(f"#{sid}-x{k}", {"attr": {"stroke": "#4ae0d0"}}, t_eve - .1 + .15 * k, .4) for k in range(6)], *pj,
           rev(f"#{sid}-nsky", {"opacity": 0}, {"opacity": 1}, t_yet + .1, a, 1.6),
           rev(f"#{sid}-yr", {"y": 0}, {"y": -(n - 1) * 110}, t_eve - .2, a, t_dig - t_eve + .2, "power1.inOut"),
           *[X.draw(f"#{sid}-u{k}", t_hel + .2 * k, a, .6) for k in range(3)],
           rev(f"#{sid}-gl", {"opacity": 0}, {"opacity": .5}, t_exp - .3, a, 1.0),
           mv(f"#{sid}-tw", {"filter": "brightness(1.35) saturate(1.2)"}, t_exp - .3, 1.0),
           fade_up(f"#{sid}-ld", t_dig - .1, a)]
    return html, "\n".join(js_)


SOC = [("house_a", "house", dict(seed=301), 140, 250, 520, "homes"), ("office1", "office2000", OFFICE, 160, 300, 790, "workplaces"),
       ("house_b", "house", HOUSE_B, 140, 1240, 520, "homes"), ("town", None, {}, 170, 1250, 800, "shops & services"), ("bank", None, {}, 130, 640, 300, "")]


def s19i(sid, a, b):
    """a new hall at night; light threads run out to homes, workplaces and shops, which wake; beside it, the
    original investors' ledger turns red"""
    t_pos, t_fol, t_sim, t_soc, t_ben, t_dis, t_inv = (W("possible", 1190.5), W("follows", 1193.1), W("similar", 1194.3), W("Society", 1195.8),
                                                       W("benefit", 1196.8), W("disappointing", 1200.2), W("investors.", 1204.3))
    HX, HB = 760, 660
    hall = floor_shadow(HX, HB, 260) + wrap(f"{sid}-h", ill("dchall_l", HX, HB, 250, "", "dchall", w=170, d=150, h=70))
    bl, th, tj, glows = "", "", [], ""
    for k, (name, model, o, hp, x, by, n) in enumerate(SOC[:4]):
        bl += (f'<g id="{sid}-b{k}" style="filter:brightness(.45)">' + put(fig(name, model, hp, **o), x, by, hp) + "</g>")
        glows += f'<ellipse id="{sid}-w{k}" cx="{x}" cy="{by - hp * .45:.0f}" rx="{hp * .9:.0f}" ry="{hp * .55:.0f}" fill="#ffcf7a" opacity="0" filter="url(#soft)"/>'
        d = f"M{HX},{HB - 110} Q{(HX + x) / 2:.0f},{min(HB, by) - 220:.0f} {x},{by - hp * .5:.0f}"
        th += X.path(f"{sid}-th{k}", d, TEAL, 4, 'stroke-opacity=".7"')
        s_, j_ = stream(f"{sid}-s{k}", d, A2.PULSE, t_soc + .3 * k, b, a, b, 4, 1.8)
        th += s_
        tj += [X.draw(f"#{sid}-th{k}", t_soc - .2 + .3 * k, a, .8), j_]
    feed_svg, feed_js = stream(f"{sid}-fd", f"M-20,{HB + 120} Q{HX - 300},{HB + 100} {HX - 120},{HB - 40}", A2.PULSE, a + .1, b, a, b, 5, 2.0)
    feed = f'<path d="M-20,{HB + 120} Q{HX - 300},{HB + 100} {HX - 120},{HB - 40}" fill="none" stroke="#4ae0d0" stroke-width="5" opacity=".55"/>' + feed_svg
    LX, LY, LW, LH = 1470, 290, 360, 300
    pts = [(0, 0), (1, 40), (2, 95), (3, 120), (4, 60), (5, -40), (6, -90), (7, -110)]
    P = [[round(LX + 30 + i * 42, 1), round(LY + 190 - v, 1), v] for i, v in pts]
    ledger = (f'<div id="{sid}-lg" style="position:absolute;left:{LX - 20}px;top:{LY - 70}px;width:{LW + 40}px;height:{LH + 160}px;border-radius:14px;'
              f'background:linear-gradient(180deg,#16213a,#0c1322);border:2px solid #2e3e5e;box-shadow:0 22px 44px rgba(0,0,0,.5);opacity:0">'
              f'<div style="position:absolute;left:24px;top:18px;font:800 22px Inter;letter-spacing:.1em;color:{MUTED}">ORIGINAL INVESTORS</div>'
              f'<div style="position:absolute;left:24px;top:52px;font:600 20px Inter;color:{MUTED}">value of their stake · illustrative</div></div>')
    lsvg = (f'<line x1="{LX + 20}" x2="{LX + LW}" y1="{LY + 190}" y2="{LY + 190}" stroke="#55607a" stroke-width="2" id="{sid}-l0" opacity="0"/>'
            f'<path id="{sid}-ll" d="M{P[0][0]},{P[0][1]}" fill="none" stroke="{GOLD}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
    html = (bg(LIT) + svg(feed + glows + hall + bl + th) + ledger + svg(lsvg)
            + head("AND TODAY?", "A similar pattern is possible", 110, 96, 1300, 52)
            + label(f"{sid}-q", HX, HB - 330, "a similar pattern?", 28, TEAL, 800, "opacity:0", "center")
            + label(f"{sid}-sl", 110, 860 - 40, "society benefits", 30, "#ffd890", 800, "opacity:0")
            + stamp(f"{sid}-ls", LX + 150, LY + 250, "LOSSES", CORAL, -6, 30)
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a possible pattern, not a forecast", 56, 30))
    on = f"el.setAttribute('stroke', v < 0 ? '{CORAL}' : '{GOLD}');"
    js_ = [feed_js, rev(f"#{sid}-h", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .1, a, .8),
           loop(f"#{sid}-h", {"filter": "brightness(1)"}, {"filter": "brightness(1.2)"}, a + 1, b, 1.4, True),
           fade_up(f"#{sid}-q", t_sim - .2, a), *tj,
           *[mv(f"#{sid}-b{k}", {"filter": "brightness(1.15)"}, t_soc + .3 * k + .4, .6) for k in range(4)],
           *[rev(f"#{sid}-w{k}", {"opacity": 0}, {"opacity": .45}, t_soc + .3 * k + .4, a, .7) for k in range(4)],
           fade_up(f"#{sid}-sl", t_ben, a),
           rev(f"#{sid}-lg, #{sid}-l0", {"opacity": 0}, {"opacity": 1}, t_ben + .6, a, .5),
           X.trace(f"{sid}-ll", P, t_ben + .9, t_inv - t_ben - .6, "none", on),
           stamp_in(f"#{sid}-ls", t_inv, a, -6)]
    _ = t_pos, t_fol, t_dis
    return html, "\n".join(js_)


def s19j(sid, a, b):
    """two plaques under two lights: technological success, investment success; they are not the same thing"""
    t_tec, t_inv, t_not, t_sam = W("technological", 1205.7), W("investment", 1207.5), W("not", 1209.2), W("same", 1210.7)
    beams = "".join(f'<path id="{sid}-bm{k}" d="M{x - 40},0 L{x + 40},0 L{x + 300},1080 L{x - 300},1080 Z" fill="url(#{sid}-bg)" opacity="0"/>' for k, x in enumerate((560, 1360)))
    defs = (f'<linearGradient id="{sid}-bg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff3d8" stop-opacity=".22"/><stop offset="1" stop-color="#fff3d8" stop-opacity="0"/></linearGradient>')
    m1, j1 = motes(f"{sid}-m1", 18, (300, 120, 820, 860), a, b, seed=7)
    m2, j2 = motes(f"{sid}-m2", 18, (1100, 120, 1620, 860), a, b, seed=8)
    up = "M40,150 C120,140 180,80 260,30"
    flat = "M40,60 C110,40 160,120 260,140"
    plaque = lambda k, x, title, col, d: (
        f'<div id="{sid}-pq{k}" style="position:absolute;left:{x - 300}px;top:340px;width:600px;height:400px;border-radius:12px;'
        f'background:linear-gradient(165deg,#2a2418,#14100a);border:3px solid {col};box-shadow:0 40px 80px rgba(0,0,0,.7);opacity:0">'
        f'<div style="position:absolute;left:0;right:0;top:46px;text-align:center;font:800 50px/1.1 Fraunces;color:{col}">{title}</div>'
        f'<svg width="300" height="180" viewBox="0 0 300 180" style="position:absolute;left:150px;top:180px"><line x1="30" x2="280" y1="170" y2="170" stroke="#6a5a40" stroke-width="3"/>'
        f'<path id="{sid}-pl{k}" pathLength="1" d="{d}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1"/></svg></div>')
    html = (f'<div class="full" style="background:radial-gradient(ellipse 80% 70% at 50% 60%,#1a1610,#07060a 70%)"></div>'
            + svg(beams + m1 + m2, defs)
            + plaque(0, 560, "Technological<br>success", TEAL, up) + plaque(1, 1360, "Investment<br>success", GOLD, flat)
            + f'<div id="{sid}-ne" style="position:absolute;left:910px;top:470px;width:100px;text-align:center;font:800 110px Fraunces;color:{CREAM};opacity:0">≠</div>'
            + label(f"{sid}-nn", 960, 790, "not necessarily the same thing", 32, CREAM, 700, "opacity:0", "center")
            + grain(sid, .14) + EF.badge("EXPLAINER", "Illustration", 56, 30))
    js_ = [j1, j2, rev(f"#{sid}-bm0", {"opacity": 0}, {"opacity": 1}, a + .05, a, .8),
           rev(f"#{sid}-pq0", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_tec - .1, a, .6),
           rev(f"#{sid}-pl0", {"attr": {"stroke-dashoffset": 1}}, {"attr": {"stroke-dashoffset": 0}}, t_tec + .4, a, 1.0, "power1.inOut"),
           rev(f"#{sid}-bm1", {"opacity": 0}, {"opacity": 1}, t_inv - .5, a, .6),
           rev(f"#{sid}-pq1", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_inv - .2, a, .6),
           rev(f"#{sid}-pl1", {"attr": {"stroke-dashoffset": 1}}, {"attr": {"stroke-dashoffset": 0}}, t_inv + .3, a, 1.0, "power1.inOut"),
           rev(f"#{sid}-ne", {"opacity": 0, "scale": 1.6}, {"opacity": 1, "scale": 1}, t_not - .1, a, .5, "back.out(2)"),
           fade_up(f"#{sid}-nn", t_sam - .4, a),
           push(f"#{sid}-pq0, #{sid}-pq1", a, b, 1.04)]
    return html, "\n".join(js_)


# ═══ q20 · a scenario (dusk) ══════════════════════════════════════════════════════════════════════════════════
def s20a(sid, a, b):
    """adoption soars; payments trickle into a vast basin sized to justify the investment"""
    t_ima, t_ado, t_gro, t_cus, t_unw, t_jus, t_eno = (W("Imagine", 1213.3), W("adoption", 1214.6), W("growing,", 1215.9), W("customers", 1217.2),
                                                       W("unwilling", 1218.2), W("justify", 1220.0), W("enormous", 1221.7))
    pts = [[round(160 + i * 40, 1), round(760 - 420 * (i / 16) ** 1.7, 1), 0] for i in range(17)]
    chart = (f'<line x1="150" x2="860" y1="760" y2="760" stroke="#6a5a7a" stroke-width="3"/><line x1="150" x2="150" y1="300" y2="760" stroke="#6a5a7a" stroke-width="3"/>'
             f'<path id="{sid}-ad" d="M{pts[0][0]},{pts[0][1]}" fill="none" stroke="{TEAL}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<circle id="{sid}-ap" r="12" cx="{pts[0][0]}" cy="{pts[0][1]}" fill="{TEAL}"/>')
    BX, BY, BW, BH = 1160, 300, 560, 460
    basin = (X.path(f"{sid}-bs", f"M{BX},{BY} V{BY + BH} H{BX + BW} V{BY}", GOLD, 5, f'class="{sid}-mar"')
             + f'<rect id="{sid}-fl" x="{BX + 6}" y="{BY + BH}" width="{BW - 12}" height="0" fill="{GREEN}" opacity=".8"/>')
    town = wrap(f"{sid}-tw", ill("town", 980, 820, 130))
    tr_svg, tr_js = stream(f"{sid}-tr", f"M1000,690 Q1080,560 {BX + 120},{BY + BH - 20}", COIN_G, t_cus + .2, b, a, b, 3, 2.6)
    html = (bg(DUSK) + svg(chart + town + basin + tr_svg) + head(K9, "Imagine: use grows, payment lags", 110, 96, 1500, 52)
            + label(f"{sid}-la", 200, 300, "AI use keeps growing", 28, TEAL, 800, "opacity:0")
            + label(f"{sid}-lc", 980, 830, "customers pay too little", 26, CREAM, 700, "opacity:0", "center")
            + label(f"{sid}-lb", BX + BW / 2, BY - 50, "revenue needed to justify the investment", 26, GOLD, 800, "opacity:0;white-space:normal;width:520px;text-align:center", "center")
            + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · a hypothetical scenario, not a forecast", 56, 30))
    js_ = [X.trace(f"{sid}-ad", pts, a + .2, t_gro + .8 - a, "power1.in", f"const c = document.getElementById('{sid}-ap'); c.setAttribute('cx', x); c.setAttribute('cy', y);"),
           fade_up(f"#{sid}-la", t_ado, a),
           rev(f"#{sid}-tw", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_cus - .4, a, .5), fade_up(f"#{sid}-lc", t_unw, a), tr_js,
           X.draw(f"#{sid}-bs", t_jus - .5, a, 1.1, "power1.inOut"), fade_up(f"#{sid}-lb", t_jus, a),
           rev(f"#{sid}-fl", {"attr": {"height": 0, "y": BY + BH}}, {"attr": {"height": 46, "y": BY + BH - 46}}, t_cus + .8, a, b - t_cus - 1, "none"),
           mv(f"#{sid}-bs", {"strokeWidth": 9}, t_eno - .1, .4), loop(f"#{sid}-ap", {"attr": {"r": 12}}, {"attr": {"r": 18}}, t_gro + 1, b, .6, True)]
    _ = t_ima
    return html, "\n".join(js_)


def s20b(sid, a, b):
    """a dusk panorama; the camera travels station by station as the lights go down: expansion plans cut, orders thin,
    an empty hall to let, payments that keep leaving under pressure"""
    t_clo, t_red, t_sem, t_few, t_dat, t_str, t_ten, t_bus, t_obl, t_pre = (
        W("cloud", 1223.9), W("reduce", 1225.4), W("Semiconductor", 1228.1), W("fewer", 1230.9), W("data", 1232.6), W("struggle", 1234.7),
        W("tenants.", 1235.8), W("businesses", 1236.9), W("obligations", 1239.1), W("pressure.", 1241.6))
    GB = 720
    ST = [380, 1180, 1980, 2760]
    cl = floor_shadow(ST[0], GB, 220) + wrap(f"{sid}-cl", ill("cloud", ST[0], GB, 240))
    plans = "".join(f'<g id="{sid}-pn{k}" opacity="0">' + ill("dcframe_s", ST[0] + 260 + k * 150, GB - 40 + k * 30, 120, "", "dchall", w=120, d=110, h=56, frame=.45,
                                                         extra='style="filter:hue-rotate(180deg) brightness(1.3)" opacity=".55"') + "</g>" for k in range(3))
    fab = floor_shadow(ST[1], GB, 220) + wrap(f"{sid}-fb", ill("fab", ST[1], GB, 230))
    ORDER = f'<rect x="-20" y="-14" width="40" height="28" rx="3" fill="#f5efe1" stroke="#7a6a50" stroke-width="2"/><text y="6" text-anchor="middle" font-family="Inter" font-weight="800" font-size="11" fill="#2a3a5a">PO</text>'
    o1, oj1 = stream(f"{sid}-o1", f"M{ST[1] + 480},{GB - 160} Q{ST[1] + 300},{GB - 260} {ST[1] + 80},{GB - 150}", ORDER, t_sem - .3, t_few + .3, a, b, 7, 1.6)
    o2, oj2 = stream(f"{sid}-o2", f"M{ST[1] + 480},{GB - 160} Q{ST[1] + 300},{GB - 260} {ST[1] + 80},{GB - 150}", ORDER, t_few + .3, b, a, b, 2, 3.0)
    dc = floor_shadow(ST[2], GB, 220) + wrap(f"{sid}-dc", ill("dchall_s", ST[2], GB, 230, "", "dchall", w=120, d=110, h=56))
    sign = (f'<g id="{sid}-sg" opacity="0"><g id="{sid}-sw"><line x1="{ST[2] + 200}" x2="{ST[2] + 200}" y1="{GB - 230}" y2="{GB}" stroke="#8a7a5a" stroke-width="6"/>'
            f'<rect x="{ST[2] + 110}" y="{GB - 236}" width="180" height="70" rx="6" fill="#f2e2b0" stroke="#5a4a30" stroke-width="3"/>'
            f'<text x="{ST[2] + 200}" y="{GB - 190}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="32" fill="#8a2a1a">TO LET</text></g></g>')
    of = floor_shadow(ST[3], GB, 200) + wrap(f"{sid}-of", ill("office1", ST[3], GB, 220, "", "office2000", **OFFICE))
    cp, cpj = stream(f"{sid}-cp", f"M{ST[3] + 90},{GB - 120} Q{ST[3] + 260},{GB - 260} {ST[3] + 520},{GB - 200}", COUPON, t_obl - .3, b, a, b, 5, 1.6)
    gauge = (f'<g id="{sid}-ga" opacity="0" transform="translate({ST[3] - 250},{GB - 330})"><path d="M-90,0 A90,90 0 0 1 90,0" fill="none" stroke="#3a4a3a" stroke-width="20"/>'
             f'<path d="M30,-85 A90,90 0 0 1 90,0" fill="none" stroke="{CORAL}" stroke-width="20"/>'
             f'<g id="{sid}-nd"><line x1="0" y1="0" x2="0" y2="-78" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/></g><circle r="10" fill="{CREAM}"/>'
             f'<text y="40" text-anchor="middle" font-family="Inter" font-weight="800" font-size="20" fill="{MUTED}">PRESSURE</text></g>')
    pano = (f'<div id="{sid}-pano" style="position:absolute;left:0;top:0;width:4200px;height:1080px">'
            + svg(f'<rect x="0" y="{GB}" width="4200" height="360" fill="#120e1a"/>' + cl + plans + fab + o1 + o2 + dc + sign + of + cp + gauge).replace('viewBox="0 0 1920 1080"', 'viewBox="0 0 4200 1080" style="width:4200px"')
            + label(f"{sid}-n0", ST[0], GB + 30, "cloud companies", 28, CREAM, 800, "", "center")
            + label(f"{sid}-n1", ST[1], GB + 30, "chip makers", 28, CREAM, 800, "", "center")
            + label(f"{sid}-n2", ST[2], GB + 30, "data-centre developers", 28, CREAM, 800, "", "center")
            + label(f"{sid}-n3", ST[3], GB + 30, "heavily borrowed businesses", 28, CREAM, 800, "", "center")
            + label(f"{sid}-r0", ST[0] + 380, GB - 330, "expansion plans cut", 26, CORAL, 800, "opacity:0", "center")
            + label(f"{sid}-r1", ST[1] + 300, GB - 330, "fewer orders", 26, CORAL, 800, "opacity:0", "center") + "</div>")
    sun = f'<div id="{sid}-sun" style="position:absolute;left:1500px;top:380px;width:260px;height:260px;border-radius:50%;background:radial-gradient(circle,#ffb070,#e06040 50%,rgba(224,96,64,0) 70%);opacity:.8"></div>'
    html = (bg(DUSK) + sun + pano + head(K9, "Station by station, the lights go down", 110, 96, 1500, 52)
            + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · a hypothetical scenario, not a forecast", 56, 30))
    js_ = [rev(f"#{sid}-pano", {"x": 0}, {"x": -180}, a, a, t_sem - .4 - a, "power1.inOut"),
           mv(f"#{sid}-pano", {"x": -700}, t_sem - .4, 1.4, "power2.inOut"), mv(f"#{sid}-pano", {"x": -960}, t_sem + 1.0, t_dat - t_sem - 1.4, "none"),
           mv(f"#{sid}-pano", {"x": -1480}, t_dat - .4, 1.4, "power2.inOut"), mv(f"#{sid}-pano", {"x": -1260 - 500}, t_dat + 1.0, t_bus - t_dat - 1.4, "none"),
           mv(f"#{sid}-pano", {"x": -1920 - 30}, t_bus - .4, 1.4, "power2.inOut"), mv(f"#{sid}-pano", {"x": -2030}, t_bus + 1.0, b - t_bus - 1.0, "none"),
           rev(f"#{sid}-sun", {"y": 0}, {"y": 220}, a, a, b - a, "none"),
           *[rev(f"#{sid}-pn{k}", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, a + .2 + .3 * k, a, .5) for k in range(3)],
           *[mv(f"#{sid}-pn{k}", {"opacity": .12}, t_red + .2 * k, .6) for k in (1, 2)],
           mv(f"#{sid}-cl", {"filter": "brightness(.55)"}, t_red + .4, .8), fade_up(f"#{sid}-r0", t_red, a),
           oj1, oj2, mv(f"#{sid}-fb", {"filter": "brightness(.55)"}, t_few, .8), fade_up(f"#{sid}-r1", t_few, a),
           f"tl.set('#{sid}-dc', {{ filter: 'brightness(.5) saturate(.6)' }}, {a:.3f});",
           rev(f"#{sid}-sg", {"opacity": 0}, {"opacity": 1}, t_str - .2, a, .4),
           loop(f"#{sid}-sw", {"rotation": -3, "svgOrigin": f"{ST[2] + 200} {GB - 236}"}, {"rotation": 3, "svgOrigin": f"{ST[2] + 200} {GB - 236}"}, t_str, b, 1.2, True),
           cpj, rev(f"#{sid}-ga", {"opacity": 0}, {"opacity": 1}, t_obl - .4, a, .4),
           rev(f"#{sid}-nd", {"rotation": -70, "svgOrigin": "0 0"}, {"rotation": 62, "svgOrigin": "0 0"}, t_obl - .2, a, t_pre - t_obl + .6, "power1.in"),
           mv(f"#{sid}-of", {"filter": "brightness(.7)"}, t_pre, .6)]
    _ = t_clo, t_ten
    return html, "\n".join(js_)


def s20c(sid, a, b):
    """a trading screen: expectations are revised; prices fall first; the economy's damage shows later"""
    t_inv, t_rev, t_mar, t_ant, t_val, t_fal, t_bef, t_vis = (W("investors", 1242.8), W("revising", 1244.4), W("markets", 1248.2), W("anticipate", 1249.0),
                                                              W("valuations", 1251.8), W("fall", 1253.0), W("before", 1253.4), W("visible.", 1256.7))
    L, R, T, B = 300, 1560, 300, 720
    N = 60
    tx = lambda i: L + (R - L) * i / N
    def price(tt):
        if tt < t_fal - .3:
            return 560 - 60 * (tt - a) / (t_fal - a)
        return 500 + 170 * min(1, (tt - t_fal + .3) / 1.6) ** 1.4
    def econ(tt):
        if tt < t_vis - .6:
            return 600 - 14 * (tt - a) / (t_vis - a)
        return 588 + 90 * min(1, (tt - t_vis + .6) / 1.4)
    times = [a + (b - a) * i / N for i in range(N + 1)]
    PP = [[round(tx(i), 1), round(price(tt), 1), 0] for i, tt in enumerate(times)]
    EE = [[round(tx(i), 1), round(econ(tt), 1), 0] for i, tt in enumerate(times)]
    grid = "".join(f'<line x1="{L}" x2="{R}" y1="{y}" y2="{y}" stroke="#1c2a3a" stroke-width="2"/>' for y in range(T, B + 1, 70))
    exp0 = f"M{L},560 C{L + 500},520 {R - 400},430 {R},360"
    exp1 = f"M{L},560 C{L + 500},540 {R - 400},560 {R},590"
    s_ = (grid + f'<path d="{exp0}" fill="none" stroke="{TEAL}" stroke-width="4" stroke-dasharray="12 10" id="{sid}-e0" opacity="0"/>'
          + f'<path d="{exp1}" fill="none" stroke="{TEAL}" stroke-width="5" stroke-dasharray="12 10" id="{sid}-e1" opacity="0"/>'
          + f'<path id="{sid}-pp" d="M{PP[0][0]},{PP[0][1]}" fill="none" stroke="{GOLD}" stroke-width="7" stroke-linejoin="round"/>'
          + f'<path id="{sid}-ee" d="M{EE[0][0]},{EE[0][1]}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linejoin="round"/>')
    ph_svg, ph_js = A3.playhead(f"{sid}-ph", L, R, T - 10, B, a + .05, b - .05, a, b, "#8aa0c0")
    mon = (f'<div style="position:absolute;left:180px;top:200px;width:1560px;height:640px;border-radius:22px;background:#05080e;border:16px solid #1a1f28;'
           f'box-shadow:0 40px 90px rgba(0,0,0,.7),inset 0 0 120px rgba(40,80,140,.15)"></div>'
           f'<div style="position:absolute;left:196px;top:216px;width:1528px;height:608px;border-radius:8px;background:linear-gradient(120deg,rgba(255,255,255,.05),rgba(255,255,255,0) 40%)"></div>')
    html = (bg(DUSK) + mon + svg(s_ + ph_svg)
            + head(K9, "Markets move before the economy does", 110, 96, 1500, 52)
            + label(f"{sid}-lp", 1580, 440, "share prices", 26, GOLD, 800, "")
            + label(f"{sid}-le", 1580, 600, "the wider economy", 26, BLUE, 800, "")
            + label(f"{sid}-lx", 1580, 340, "expected earnings", 24, TEAL, 700, "opacity:0")
            + label(f"{sid}-l1", 0, 0, "prices fall first", 28, GOLD, 800, f"opacity:0;left:{tx(N * (t_fal - a) / (b - a)) + 20:.0f}px;top:690px")
            + label(f"{sid}-l2", 0, 0, "the damage shows later", 28, BLUE, 800, f"opacity:0;left:{R - 360}px;top:735px")
            + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · a hypothetical scenario, not a forecast", 56, 30))
    js_ = [ph_js, X.trace(f"{sid}-pp", PP, a + .05, b - a - .1, "none"), X.trace(f"{sid}-ee", EE, a + .05, b - a - .1, "none"),
           rev(f"#{sid}-e0, #{sid}-lx", {"opacity": 0}, {"opacity": .9}, t_inv - .1, a, .5),
           rev(f"#{sid}-e1", {"opacity": 0}, {"opacity": 1}, t_rev, a, .8), mv(f"#{sid}-e0", {"opacity": .15}, t_rev + .4, .8),
           mv(f"#{sid}-lx", {"y": 200}, t_rev + .2, 1.2, "power2.inOut"),
           fade_up(f"#{sid}-l1", t_bef, a), fade_up(f"#{sid}-l2", t_vis - .2, a)]
    _ = t_mar, t_ant, t_val
    return html, "\n".join(js_)


def s20d(sid, a, b):
    """dark water at dusk: a stone (technology companies) breaks the surface; ripples reach three floats"""
    t_eff, t_ext, t_bey, t_ret, t_inv, t_fin, t_exp = (W("effects", 1257.9), W("extend", 1258.6), W("beyond", 1259.2), W("Retirement", 1261.8),
                                                       W("investment", 1263.5), W("institutions", 1265.8), W("exposure", 1267.4))
    CX, CY = 960, 560
    rings = "".join(f'<ellipse id="{sid}-r{k}" cx="{CX}" cy="{CY}" rx="0" ry="0" fill="none" stroke="#c8d8ff" stroke-width="4" opacity="0"/>' for k in range(5))
    body = (f"for (let k = 0; k < 5; k++) {{ const u = (t - {t_ext:.3f}) / 1.1 - k * .9; const e = R[k];"
            f" if (u < 0) {{ e.setAttribute('opacity', 0); continue; }} const v = (u % 4.5) / 4.5, r = 40 + 900 * v;"
            f" e.setAttribute('rx', r.toFixed(1)); e.setAttribute('ry', (r * .36).toFixed(1)); e.setAttribute('opacity', (.75 * (1 - v)).toFixed(3)); }}")
    stone = (f'<g id="{sid}-st"><ellipse cx="{CX}" cy="{CY}" rx="120" ry="40" fill="#0a0e18" opacity=".6"/>'
             + put(fig("processor", None, 110), CX, CY + 10, 110) + "</g>")
    FL = [("retirement funds", 420, 700, t_ret), ("investment portfolios", 1500, 420, t_inv), ("financial institutions", 1470, 760, t_fin)]
    floats, ths = "", ""
    for k, (n, x, y, tt) in enumerate(FL):
        icon = (put(fig("bank", None, 100), x, y - 10, 100) if k == 2 else
                (f'<g transform="translate({x},{y - 50})"><rect x="-60" y="-34" width="120" height="74" rx="8" fill="#3a5a8a" stroke="#0a1020" stroke-width="3"/>'
                 f'<rect x="-26" y="-46" width="52" height="16" rx="4" fill="none" stroke="#3a5a8a" stroke-width="6"/>'
                 f'<path d="M-40,20 L-14,-4 L8,10 L40,-18" fill="none" stroke="{GOLD}" stroke-width="5"/></g>' if k == 1 else
                 f'<g transform="translate({x},{y - 50})"><ellipse cx="0" cy="0" rx="62" ry="46" fill="#d88aa0" stroke="#5a2030" stroke-width="3"/>'
                 f'<circle cx="38" cy="-8" r="6" fill="#5a2030"/><rect x="-10" y="-50" width="26" height="8" rx="3" fill="#5a2030"/>'
                 f'<rect x="-40" y="36" width="14" height="22" fill="#d88aa0" stroke="#5a2030" stroke-width="3"/><rect x="24" y="36" width="14" height="22" fill="#d88aa0" stroke="#5a2030" stroke-width="3"/></g>'))
        floats += (f'<g id="{sid}-f{k}" opacity="0"><g id="{sid}-fb{k}"><ellipse cx="{x}" cy="{y}" rx="130" ry="34" fill="#2a3448" stroke="#8a98b4" stroke-width="3"/>{icon}'
                   f'<text x="{x}" y="{y + 70}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="28" fill="{CREAM}">{n}</text></g></g>')
        ths += X.path(f"{sid}-t{k}", f"M{CX},{CY} L{x},{y}", GOLD, 3, 'stroke-dasharray="1 1" stroke-opacity=".7"')
    defs = f'<radialGradient id="{sid}-wat" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#2a2a44"/><stop offset=".7" stop-color="#121226"/><stop offset="1" stop-color="#07070f"/></radialGradient>'
    refl = f'<ellipse cx="1500" cy="330" rx="260" ry="40" fill="#e08060" opacity=".18" filter="url(#soft)" id="{sid}-rf"/>'
    html = (bg(DUSK) + svg(f'<rect width="1920" height="1080" fill="url(#{sid}-wat)"/>' + rings + ths + stone + floats, defs)
            + head(K9, "Beyond technology companies", 110, 96, 1500, 52)
            + label(f"{sid}-ls", CX, CY + 70, "technology companies", 26, CREAM, 800, "opacity:0", "center")
            + label(f"{sid}-lx", 960, 860 - 40, "holding technology-related assets", 28, GOLD, 800, "opacity:0", "center")
            + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · a hypothetical scenario, not a forecast", 56, 30))
    js_ = [rev(f"#{sid}-st", {"y": -260, "opacity": 0}, {"y": 0, "opacity": 1}, a + .05, a, t_ext - a - .1, "power2.in"), fade_up(f"#{sid}-ls", t_ext, a),
           driver(a, b, body, f"const R = [0,1,2,3,4].map(k => document.getElementById('{sid}-r' + k));"),
           *[rev(f"#{sid}-f{k}", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, tt - .3, a, .5) for k, (n, x, y, tt) in enumerate(FL)],
           *[loop(f"#{sid}-fb{k}", {"y": 0, "rotation": -1.5, "svgOrigin": f"{x} {y}"}, {"y": -10, "rotation": 1.5, "svgOrigin": f"{x} {y}"}, tt + .2, b, 1.1 + .2 * k, True) for k, (n, x, y, tt) in enumerate(FL)],
           *[X.draw(f"#{sid}-t{k}", t_exp - .2 + .2 * k, a, .7) for k in range(3)], fade_up(f"#{sid}-lx", t_exp + .3, a)]
    _ = t_eff, t_bey
    return html, "\n".join(js_)


def s20e(sid, a, b):
    """suppliers along one road into a build site: builders send cranes, the grid sends power, factories send equipment"""
    t_con, t_ele, t_equ, t_dep, t_con2, t_exp = (W("Construction", 1270.9), W("electricity", 1272.7), W("equipment", 1274.3), W("depend", 1276.8),
                                                 W("continued", 1277.6), W("expansion.", 1278.9))
    RY = 760
    road = (f'<path d="M0,{RY} C600,{RY - 20} 1200,{RY + 10} 1920,{RY - 40}" fill="none" stroke="#2a2434" stroke-width="80"/>'
            f'<path d="M0,{RY} C600,{RY - 20} 1200,{RY + 10} 1920,{RY - 40}" fill="none" stroke="#e8c890" stroke-width="4" stroke-dasharray="40 30" opacity=".5" id="{sid}-rl"/>')
    site = floor_shadow(1600, 700, 220) + wrap(f"{sid}-si", ill("dcframe_l", 1600, 700, 260, "", "dchall", w=170, d=150, h=70, frame=.35))
    SUP = [("construction companies", "crane", None, {}, 340, 690, 300, t_con), ("electricity providers", "pylon", "pylon", dict(h=120), 700, 690, 260, t_ele),
           ("equipment manufacturers", "rack", None, {}, 1120, 690, 220, t_equ)]
    sup, sj = "", []
    TRUCK = ('<g><rect x="-34" y="-22" width="48" height="26" rx="3" fill="#c89a3a" stroke="#1a1408" stroke-width="2"/><rect x="14" y="-16" width="20" height="20" rx="3" fill="#d8b050" stroke="#1a1408" stroke-width="2"/>'
             '<circle cx="-20" cy="6" r="7" fill="#1a1408"/><circle cx="22" cy="6" r="7" fill="#1a1408"/></g>')
    for k, (n, key, model, o, x, by, hp, tt) in enumerate(SUP):
        sup += (f'<g id="{sid}-s{k}" opacity="0">' + floor_shadow(x, by, hp * .5) + put(fig(key, model, hp, **o), x, by, hp)
                + f'<text x="{x}" y="{by + 130}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" fill="{CREAM}">{n}</text></g>')
        if k == 1:
            d = f"M{x + 30},{by - hp + 30} Q{(x + 1600) / 2:.0f},{by - hp - 40} 1560,{560}"
            sup += f'<path id="{sid}-w" d="{d}" fill="none" stroke="#8a98b4" stroke-width="3" opacity="0"/>'
            s_, j_ = stream(f"{sid}-k{k}", d, BOLT, tt + .2, b, a, b, 6, 1.4)
        else:
            d = f"M{x + 60},{RY + 4} C{x + 400},{RY - 10} 1300,{RY + 6} 1500,{RY - 20}"
            s_, j_ = stream(f"{sid}-k{k}", d, TRUCK, tt + .2, b, a, b, 3, 3.2)
        sup += s_
        sj.append(j_)
    bar = (f'<div id="{sid}-pb" style="position:absolute;left:1440px;top:260px;width:320px;opacity:0"><div style="font:800 22px Inter;letter-spacing:.08em;color:{CREAM}">THE BUILD-OUT CONTINUES?</div>'
           f'<div style="margin-top:10px;height:30px;border-radius:8px;border:3px solid #8a98b4;overflow:hidden"><div id="{sid}-pf" style="height:100%;width:30%;background:linear-gradient(90deg,#8a6418,{GOLD})"></div></div></div>')
    html = (bg(DUSK) + svg(road + site + sup) + bar + head(K9, "And the businesses that build it", 110, 96, 1500, 52)
            + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · a hypothetical scenario, not a forecast", 56, 30))
    js_ = [rev(f"#{sid}-si", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .05, a, .6),
           rev(f"#{sid}-rl", {"attr": {"stroke-dashoffset": 0}}, {"attr": {"stroke-dashoffset": -300}}, a, a, b - a, "none"),
           *[rev(f"#{sid}-s{k}", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, tt - .3, a, .5) for k, (*_r, tt) in enumerate(SUP)],
           rev(f"#{sid}-w", {"opacity": 0}, {"opacity": .8}, t_ele, a, .4), *sj,
           rev(f"#{sid}-pb", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_dep - .2, a, .5),
           rev(f"#{sid}-pf", {"width": "30%"}, {"width": "62%"}, t_dep, a, b - t_dep - .2, "power1.inOut"),
           mv(f"#{sid}-pb", {"scale": 1.06}, t_exp - .1, .3), mv(f"#{sid}-pb", {"scale": 1}, t_exp + .3, .4)]
    _ = t_con2
    return html, "\n".join(js_)


def s20f(sid, a, b):
    """dawn breaks; the returns meter of Act 3 fills from three streams: demand, lower costs, new applications"""
    t_col, t_ine, t_dem, t_jus, t_tec, t_red, t_cos, t_new, t_cre, t_ant = (
        W("collapse", 1280.6), W("inevitable.", 1281.9), W("Demand", 1283.4), W("justify", 1285.9), W("technological", 1288.1), W("reduce", 1290.1),
        W("costs.", 1291.2), W("New", 1292.7), W("create", 1294.2), W("anticipate", 1297.2))
    defs = sky(f"{sid}-sk", [(0, "#1a1a34"), (.55, "#5a4a6a"), (.8, "#e8906a"), (1, "#ffd08a")])
    sun = (f'<g id="{sid}-sun"><circle cx="960" cy="1020" r="240" fill="#ffd890" opacity=".35" filter="url(#soft)"/><circle cx="960" cy="1020" r="110" fill="#ffe8b0"/></g>')
    land = '<path d="M0,900 C400,860 800,890 1100,870 S1700,880 1920,860 V1080 H0 Z" fill="#141018"/>'
    MX, MY, MW = 560, 380, 800
    sources = [("demand grows", 260, t_dem), ("costs fall", 960, t_tec), ("new applications", 1660, t_new)]
    st, sj = "", []
    for k, (n, x, tt) in enumerate(sources):
        d = f"M{x},{720} C{x},{560} {MX + 140 + 260 * k},{620} {MX + 140 + 260 * k},{MY + 70}"
        st += X.path(f"{sid}-p{k}", d, GREEN, 6, 'stroke-opacity=".5"')
        s_, j_ = stream(f"{sid}-s{k}", d, COIN_G, tt + .3, b, a, b, 5, 1.6)
        st += s_
        sj += [X.draw(f"#{sid}-p{k}", tt - .1, a, .8), j_]
    sky_div = f'<div id="{sid}-dk" style="position:absolute;inset:0;background:{DUSK}"></div>'
    meter = (f'<div id="{sid}-mt" style="position:absolute;left:{MX}px;top:{MY - 60}px;width:{MW}px"><div style="font:800 26px Inter;color:{GREEN};letter-spacing:.1em;text-align:center">RETURNS</div>'
             f'<div style="margin-top:8px;height:60px;border-radius:12px;border:3px dashed {GREEN};background:rgba(10,26,18,.75);position:relative;overflow:hidden">'
             f'<div id="{sid}-mf" style="position:absolute;left:0;top:0;bottom:0;width:0;background:linear-gradient(90deg,#1f6a44,{GREEN})"></div>'
             f'<div style="position:absolute;inset:0;text-align:center;font:900 36px/56px Fraunces;color:#d8f6e4">?</div></div></div>')
    cost = (f'<div id="{sid}-cb" style="position:absolute;left:1010px;top:560px;width:160px;opacity:0"><div id="{sid}-cf" style="margin:0 auto;width:90px;height:90px;background:{CORAL};border-radius:6px"></div>'
            f'<div style="text-align:center;font:700 20px Inter;color:{CREAM};margin-top:6px">operating costs</div></div>')
    qs = "".join(f'<div class="{sid}-q" style="position:absolute;left:{1560 + k * 70}px;top:{700 - (k % 2) * 40}px;font:900 40px Fraunces;color:#d8f6e4;opacity:0">?</div>' for k in range(3))
    html = (f'<div class="full" style="background:linear-gradient(180deg,#1a1a34,#5a4a6a 55%,#e8906a 80%,#ffd08a)"></div>' + sky_div
            + svg(sun + land + st, defs) + meter + cost + qs
            + f'<div class="kick" style="position:absolute;left:110px;top:80px">BUT</div>' + typed(f"{sid}-t", 110, 116, 1500, 56)
            + "".join(label(f"{sid}-n{k}", x, 760 if k != 1 else 840, n, 28, CREAM, 800, "opacity:0", "center") for k, (n, x, tt) in enumerate(sources) if k != 1)
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · possibilities, not forecasts", 56, 30))
    js_ = [X.type_on(f"{sid}-t", "A collapse is not inevitable", t_col - .3, t_ine + .5 - t_col),
           rev(f"#{sid}-dk", {"opacity": 1}, {"opacity": 0}, a + .1, a, t_dem - a + 1.5, "power1.inOut"),
           rev(f"#{sid}-sun", {"y": 0}, {"y": -260}, a, a, b - a, "power1.out"),
           *sj, *[fade_up(f"#{sid}-n{k}", tt, a) for k, (n, x, tt) in enumerate(sources) if k != 1],
           rev(f"#{sid}-mf", {"width": 0}, {"width": MW * .3}, t_dem + .4, a, 2.2, "power1.inOut"),
           rev(f"#{sid}-cb", {"opacity": 0}, {"opacity": 1}, t_tec - .1, a, .4),
           rev(f"#{sid}-cf", {"height": 90, "width": 90}, {"height": 40, "width": 40}, t_red, a, 1.4, "power2.inOut"),
           mv(f"#{sid}-mf", {"width": MW * .5}, t_cos - .2, 1.6, "power1.inOut"),
           rev(f".{sid}-q", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0, "stagger": .25}, t_new + .2, a, .5),
           loop(f".{sid}-q", {"y": 0}, {"y": -12}, t_new + 1.2, b, .9, True),
           mv(f"#{sid}-mf", {"width": MW * .7}, t_cre, 2.0, "power1.inOut")]
    _ = t_jus, t_ant
    return html, "\n".join(js_)


def s20g(sid, a, b):
    """morning terrain: from a plateau, a gentle slope and a cliff; the train takes the slope"""
    t_inv, t_exp, t_gra, t_adj, t_rat, t_dra = W("investment", 1299.1), W("experience", 1300.9), W("gradual", 1302.0), W("adjustment", 1302.4), W("rather", 1303.1), W("dramatic", 1304.3)
    defs = sky(f"{sid}-sk", [(0, "#4a5a8a"), (.6, "#e8b48a"), (1, "#ffd8a0")])
    P0, P1 = (560, 340), (1560, 340 + 1000 * .5)            # the slope runs along the plate's iso axis (dx .866, dy .5)
    terr = (f'<rect width="1920" height="1080" fill="url(#{sid}-sk)"/>'
            f'<path d="M0,{P0[1]} H{P0[0]} L{P1[0]},{P1[1]} L1920,{P1[1] + 10} V1080 H0 Z" fill="#3a3a48"/>'
            f'<path d="M0,{P0[1]} H{P0[0]} L{P1[0]},{P1[1]} L1920,{P1[1] + 10}" fill="none" stroke="#8a8aa0" stroke-width="4"/>')
    slope = X.path(f"{sid}-sl", f"M{P0[0]},{P0[1] - 6} L{P1[0]},{P1[1] - 6}", GOLD, 9)
    cliff = (f'<g id="{sid}-cl" opacity="0"><path d="M{P0[0] - 10},{P0[1]} L{P0[0] - 10},{860}" fill="none" stroke="{CORAL}" stroke-width="6" stroke-dasharray="14 12"/>'
             f'<path d="M{P0[0] - 40},{P0[1] + 30} q-30,120 0,240 t0,200" fill="none" stroke="{CORAL}" stroke-width="3" opacity=".5"/></g>')
    tr = fig("train_go", "train", 170, n=3, full=.95, notrack=True)
    train = f'<g id="{sid}-tr">' + put(tr, 0, 30, 170) + "</g>"
    body = (f"const u = I(K, t), x = {P0[0] + 120} + u * {P1[0] - P0[0] - 330}, y = {P0[1]} + (x - {P0[0]}) * .5774;"
            f" g.setAttribute('transform', 'translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ')');")
    pre = INTERP + f" const K = [[{a:.3f}, 0], [{b:.3f}, 1, 's']], g = document.getElementById('{sid}-tr');"
    cl, cj = motes(f"{sid}-cd", 10, (0, 150, 1920, 330), a, b, "#ffffff", 5, 0, (20, 40), .12)
    html = (bg(LIT) + svg(terr + cl + slope + cliff + train, defs)
            + head(K9, "A gradual adjustment, or a crash", 110, 96, 1500, 52)
            + label(f"{sid}-lg", 1180, 420, "gradual adjustment", 32, CREAM, 900, "opacity:0;text-shadow:0 2px 10px rgba(0,0,0,.6)")
            + label(f"{sid}-lc", 180, 640, "dramatic crash", 32, CORAL, 900, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · two possible paths", 56, 30))
    js_ = [driver(a, b, body, pre), cj, X.draw(f"#{sid}-sl", t_gra - .3, a, 1.4, "power1.inOut"), fade_up(f"#{sid}-lg", t_adj, a),
           rev(f"#{sid}-cl", {"opacity": 0}, {"opacity": .75}, t_dra - .2, a, .6), fade_up(f"#{sid}-lc", t_dra, a)]
    _ = t_inv, t_exp, t_rat
    return html, "\n".join(js_)


def s20h(sid, a, b):
    """a balance in drifting fog: weights for and against; it never settles"""
    t_fut, t_dep, t_com, t_dev = W("future", 1306.0), W("depends", 1306.4), W("competing", 1308.0), W("develop.", 1309.1)
    PX, PY, L = 960, 400, 520
    beam = (f'<g id="{sid}-bm"><rect x="{PX - L}" y="{PY - 8}" width="{2 * L}" height="16" rx="6" fill="#c8a860" stroke="#3a2a10" stroke-width="2"/>'
            f'<circle cx="{PX}" cy="{PY}" r="16" fill="#e8c890" stroke="#3a2a10" stroke-width="3"/></g>')
    stand = f'<path d="M{PX},{PY} L{PX - 90},{780} H{PX + 90} Z" fill="#3a3448" stroke="#14101a" stroke-width="3"/>'
    LW = [("weak demand", CORAL), ("heavy debt", CORAL), ("fast-ageing chips", CORAL)]
    RW = [("demand growth", GREEN), ("lower costs", GREEN), ("new uses", GREEN)]
    def pan(idd, items):
        out = f'<g id="{idd}"><line x1="0" y1="0" x2="-110" y2="170" stroke="#c8a860" stroke-width="3"/><line x1="0" y1="0" x2="110" y2="170" stroke="#c8a860" stroke-width="3"/>'
        out += '<path d="M-130,170 H130 Q110,200 0,204 Q-110,200 -130,170 Z" fill="#c8a860" stroke="#3a2a10" stroke-width="2"/>'
        for k, (n, c) in enumerate(items):
            out += (f'<g class="{idd}-w" opacity="0"><rect x="-110" y="{132 - k * 44}" width="220" height="40" rx="6" fill="{c}" stroke="#0a0e16" stroke-width="2"/>'
                    f'<text x="0" y="{159 - k * 44}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="20" fill="#0a0e16">{n}</text></g>')
        return out + "</g>"
    fog = "".join(f'<ellipse class="{sid}-fg" cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .3:.0f}" fill="#c8c8e0" opacity=".1" filter="url(#soft)"/>'
                  for x, y, rx in ((300, 700, 500), (1500, 640, 600), (900, 860, 700), (200, 300, 400), (1700, 320, 420)))
    body = (f"const th = (3.5 * Math.sin((t - {a:.3f}) * 1.25) + 1.5 * Math.sin((t - {a:.3f}) * 2.9 + 1)) * Math.min(1, (t - {a:.3f}) / 1.2) * Math.PI / 180;"
            f" B.setAttribute('transform', 'rotate(' + (th * 180 / Math.PI).toFixed(3) + ' {PX} {PY})');"
            f" const lx = {PX} - {L - 30} * Math.cos(th), ly = {PY} - {L - 30} * Math.sin(th), rx = {PX} + {L - 30} * Math.cos(th), ry = {PY} + {L - 30} * Math.sin(th);"
            f" PL.setAttribute('transform', 'translate(' + lx.toFixed(1) + ',' + ly.toFixed(1) + ')'); PR.setAttribute('transform', 'translate(' + rx.toFixed(1) + ',' + ry.toFixed(1) + ')');"
            f" F.forEach((f, k) => f.setAttribute('transform', 'translate(' + (60 * Math.sin((t - {a:.3f}) * .3 + k * 1.7)).toFixed(1) + ',0)'));")
    pre = f"const B = document.getElementById('{sid}-bm'), PL = document.getElementById('{sid}-pl'), PR = document.getElementById('{sid}-pr'), F = [...document.querySelectorAll('#{sid} .{sid}-fg')];"
    html = (bg(DUSK) + svg(fog + stand + beam + pan(f"{sid}-pl", LW) + pan(f"{sid}-pr", RW))
            + head(K9, "Competing forces", 110, 96, 1500, 52)
            + label(f"{sid}-lf", 960, 860 - 50, "the balance is not yet known", 28, CREAM, 700, "opacity:0", "center")
            + grain(sid, .14) + EF.badge("EXPLAINER", "Illustration", 56, 30))
    js_ = [driver(a, b, body, pre),
           rev(f".{sid}-pl-w", {"opacity": 0, "y": -30}, {"opacity": 1, "y": 0, "stagger": .2}, a + .1, a, .4),
           rev(f".{sid}-pr-w", {"opacity": 0, "y": -30}, {"opacity": 1, "y": 0, "stagger": .2}, t_com - .3, a, .4),
           fade_up(f"#{sid}-lf", t_dev - .2, a)]
    _ = t_fut, t_dep
    return html, "\n".join(js_)


# ═══ q21 · the lesson ═════════════════════════════════════════════════════════════════════════════════════════
def s21a(sid, a, b):
    """the Nasdaq, printed in a (fictional) newspaper of October 2002, annotated in red ink: right about the
    technology, wrong about the value"""
    t_dem, t_inv, t_cor, t_rev, t_mis, t_val = W("demonstrated", 1312.7), W("investors", 1314.2), W("correctly", 1315.2), W("revolutionary", 1316.9), W("misunderstand", 1319.3), W("value.", 1321.4)
    S = [(t, v) for t, v in EF.nasdaq_daily() if date(1995, 1, 1) <= t <= date(2002, 10, 31)]
    L, T, Wd, Hd = 90, 150, 1000, 360
    X0, X1 = date(1995, 1, 1).toordinal(), date(2002, 11, 1).toordinal()
    sx = lambda d: L + (d.toordinal() - X0) / (X1 - X0) * Wd
    sy = lambda v: T + Hd - v / 5200 * Hd
    pts = [[round(sx(t), 1), round(sy(v), 1), 0] for t, v in S[::4] + [S[-1]]]
    pk = (sx(date(2000, 3, 10)), sy(O.NQ["2000-03-10"]))
    lo = (sx(date(2002, 10, 9)), sy(O.NQ["2002-10-09"]))
    grid = "".join(f'<line x1="{L}" x2="{L + Wd}" y1="{sy(v):.0f}" y2="{sy(v):.0f}" stroke="#c8b898" stroke-width="1.5"/>'
                   f'<text x="{L - 8}" y="{sy(v) + 6:.0f}" text-anchor="end" font-family="Liberation Serif" font-size="17" fill="#5a4a30">{v:,}</text>' for v in range(0, 5001, 1000))
    yrs = "".join(f'<text x="{sx(date(y, 7, 1)):.0f}" y="{T + Hd + 26}" text-anchor="middle" font-family="Liberation Serif" font-size="18" fill="#5a4a30">{y}</text>' for y in range(1995, 2003))
    chart = (f'<svg width="1160" height="620" viewBox="0 0 1160 620" style="position:absolute;left:0;top:0">{grid}{yrs}'
             f'<path id="{sid}-nq" d="M{pts[0][0]},{pts[0][1]}" fill="none" stroke="#1a1410" stroke-width="3.5" stroke-linejoin="round"/>'
             f'<path id="{sid}-ck" pathLength="1" d="M{L + 80},{T + 40} C{L + 180},{T - 30} {pk[0] - 120:.0f},{T - 40} {pk[0] - 40:.0f},{pk[1] + 10:.0f}" fill="none" stroke="#c0281a" stroke-width="5" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
             f'<path id="{sid}-ax" pathLength="1" d="M{pk[0] + 20:.0f},{pk[1] + 10:.0f} Q{lo[0] - 40:.0f},{pk[1] + 40:.0f} {lo[0] - 6:.0f},{lo[1] - 20:.0f}" fill="none" stroke="#c0281a" stroke-width="5" stroke-dasharray="1 1" stroke-dashoffset="1"/></svg>')
    paper = (f'<div id="{sid}-pp" style="position:absolute;left:300px;top:150px;width:1300px;height:700px;transform:rotate(-1.5deg);background:linear-gradient(170deg,#efe4c8,#ddd0ae);'
             f'box-shadow:0 40px 80px rgba(0,0,0,.65);overflow:hidden">'
             f'<div style="position:absolute;left:40px;right:40px;top:20px;border-bottom:3px double #2a2218;padding-bottom:6px;font:900 44px \'Liberation Serif\';color:#1a1410;letter-spacing:.04em">THE DAILY LEDGER'
             f'<span style="float:right;font:400 18px \'Liberation Serif\';margin-top:22px">Thursday, October 10, 2002</span></div>'
             f'<div style="position:absolute;left:40px;top:92px;font:700 34px \'Liberation Serif\';color:#1a1410">Nasdaq closes at {O.NQ["2002-10-09"]:,.2f}, {abs(O.FALL):.1f}% below its 2000 peak</div>'
             f'<div style="position:absolute;left:60px;top:130px;width:1160px;height:620px">{chart}</div>'
             f'<div id="{sid}-n1" style="position:absolute;left:150px;top:180px;font:italic 700 34px \'Liberation Serif\';color:#c0281a;transform:rotate(-4deg);opacity:0">✓ right about the technology</div>'
             f'<div id="{sid}-n2" style="position:absolute;left:780px;top:588px;font:italic 700 34px \'Liberation Serif\';color:#c0281a;transform:rotate(-3deg);opacity:0">✗ wrong about the value</div></div>')
    html = (f'<div class="full" style="background:radial-gradient(ellipse 70% 70% at 50% 45%,#3a2c1e,#140e08 70%)"></div>' + paper
            + f'<div class="kick" style="position:absolute;left:110px;top:60px">{K10}</div>'
            + grain(sid, .16) + EF.badge("RECREATION", "Fictional newspaper · Nasdaq Composite daily closes are real", 56, 30))
    js_ = [push(f"#{sid}-pp", a, b, 1.06, "60% 50%"),
           X.trace(f"{sid}-nq", pts, a + .2, t_mis + .6 - a, "power1.in"),
           rev(f"#{sid}-ck", {"attr": {"stroke-dashoffset": 1}}, {"attr": {"stroke-dashoffset": 0}}, t_cor, a, 1.0, "power1.inOut"),
           rev(f"#{sid}-n1", {"opacity": 0, "x": -20}, {"opacity": 1, "x": 0}, t_cor + .4, a, .5),
           rev(f"#{sid}-ax", {"attr": {"stroke-dashoffset": 1}}, {"attr": {"stroke-dashoffset": 0}}, t_mis + .1, a, 1.0, "power1.inOut"),
           rev(f"#{sid}-n2", {"opacity": 0, "x": -20}, {"opacity": 1, "x": 0}, t_mis + .6, a, .5)]
    _ = t_dem, t_inv, t_rev, t_val
    return html, "\n".join(js_)


def s21b(sid, a, b):
    """US internet use fills with light, 1990–2015 (DATA, World Bank)"""
    yrs = [y for y in sorted(O.WB) if 1990 <= y <= 2015]
    L, R, T, B = 260, 1660, 300, 780
    sx = lambda y: L + (y - 1990) / 25 * (R - L)
    sy = lambda v: B - v / 100 * (B - T)
    pts = [[round(sx(y), 1), round(sy(O.WB[y]), 1), O.WB[y]] for y in yrs]
    area = "M" + " L".join(f"{x},{y}" for x, y, _v in pts) + f" L{R},{B} L{L},{B} Z"
    defs = (f'<linearGradient id="{sid}-ag" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#7fe8ff" stop-opacity=".75"/><stop offset="1" stop-color="#1a4a8a" stop-opacity=".05"/></linearGradient>'
            f'<clipPath id="{sid}-cp"><rect id="{sid}-cr" x="{L}" y="0" width="0" height="1080"/></clipPath>')
    s_ = (f'<line x1="{L}" x2="{R}" y1="{B}" y2="{B}" stroke="#55607a" stroke-width="3"/>'
          + "".join(f'<text x="{sx(y):.0f}" y="{B + 40}" text-anchor="middle" class="ax">{y}</text>' for y in (1990, 2000, 2010, 2015))
          + f'<g clip-path="url(#{sid}-cp)"><path d="{area}" fill="url(#{sid}-ag)"/><path d="{area.split(" L" + str(R) + "," + str(B))[0]}" fill="none" stroke="#bff4ff" stroke-width="6" stroke-linejoin="round"/></g>')
    html = (f'<div class="full" style="background:radial-gradient(ellipse 80% 70% at 50% 70%,#0e2440,#050a14 70%)"></div>' + svg(s_, defs)
            + f'<div id="{sid}-n" style="position:absolute;left:1240px;top:220px;width:520px;text-align:right;font:800 130px/1 Fraunces;color:#bff4ff">0%</div>'
            + label(f"{sid}-l", 1760, 360, "of Americans online", 30, CREAM, 700, "transform:translateX(-100%)")
            + head("THE INTERNET CHANGED THE WORLD", "US internet use, 1990–2015", 110, 96, 1100, 44)
            + grain(sid, .1) + EF.badge("DATA", "World Bank WDI, IT.NET.USER.ZS (ITU), share of US population", 56, 30))
    js_ = [rev(f"#{sid}-cr", {"attr": {"width": 0}}, {"attr": {"width": R - L + 10}}, a + .05, a, b - a - .4, "power1.inOut"),
           count(f"{sid}-n", O.WB[1990], O.WB[2015], a + .05, b - a - .4, "Math.round(v) + '%'", "power1.inOut")]
    return html, "\n".join(js_)


def s21c(sid, a, b):
    """the opening's fictional 1999 holdings: most fall away; the survivors are worth far less"""
    t_not, t_eve, t_com, t_des, t_val = W("not", 1325.3), W("every", 1325.6), W("company", 1326.5), W("deserved", 1327.0), W("valuation.", 1328.2)
    cards = ""
    for k, (tk, name, *_r) in enumerate(EF.HOLDINGS):
        x = 110 + k * 346
        p0, p2 = O.PX_00[tk], O.PX_02[tk]
        st = O.STATUS_02.get(tk, f"${p2:,.2f}")
        cards += (f'<div id="{sid}-c{k}" style="position:absolute;left:{x}px;top:360px;width:320px;height:300px;border-radius:10px;background:linear-gradient(170deg,#efe4c8,#d8caa4);'
                  f'box-shadow:0 30px 60px rgba(0,0,0,.6);color:{INK};font-family:\'Liberation Serif\'">'
                  f'<div style="padding:18px 20px 0;font:700 40px \'DejaVu Sans Mono\'">{tk}</div><div style="padding:0 20px;font:700 24px \'Liberation Serif\'">{name}</div>'
                  f'<div style="padding:18px 20px 0;font:600 20px Inter;color:#6a5a40">31 MAR 2000</div><div style="padding:0 20px;font:800 34px Fraunces">${p0:,.2f}</div>'
                  f'<div style="padding:10px 20px 0;font:600 20px Inter;color:#6a5a40">30 SEP 2002</div><div id="{sid}-p{k}" style="padding:0 20px;font:800 30px Fraunces;color:#a0281a">{st}</div></div>')
    gone = [k for k, h in enumerate(EF.HOLDINGS) if h[0] in O.STATUS_02]
    m, mj = motes(f"{sid}-d", 24, (0, 200, 1920, 900), a, b, "#d8c8a0", 11, 30, (2, 4), .5)
    html = (bg(SEPIA) + svg(m) + cards + head("THE OPENING'S 1999 PORTFOLIO", "Not every company deserved its price", 110, 96, 1500, 50)
            + grain(sid, .16) + EF.badge("RECREATION", "Fictional companies and prices, from the opening", 56, 30))
    js_ = [mj, *[rev(f"#{sid}-c{k}", {"opacity": 0, "y": -30}, {"opacity": 1, "y": 0}, a + .05 + .08 * k, a, .4) for k in range(5)],
           *[rev(f"#{sid}-c{k}", {"y": 0, "rotation": 0}, {"y": 900, "rotation": (-1) ** k * 18, "opacity": .2}, t_eve + .25 * i, a, 1.4, "power2.in") for i, k in enumerate(gone)],
           *[mv(f"#{sid}-c{k}", {"y": 80, "filter": "brightness(.75)"}, t_des - .2, .8, "power2.inOut") for k in range(5) if k not in gone]]
    _ = t_not, t_com, t_val
    return html, "\n".join(js_)


def globe(sid, CX, CY, R):
    """the top of a turning night-side world: meridians drift; city lights"""
    mer = "".join(f'<ellipse class="{sid}-me" cx="{CX}" cy="{CY}" rx="{R}" ry="{R}" fill="none" stroke="#3a5a8a" stroke-width="2" opacity=".5"/>' for _ in range(8))
    par = "".join(f'<ellipse cx="{CX}" cy="{CY - R * math.sin(math.radians(p)):.0f}" rx="{R * math.cos(math.radians(p)):.0f}" ry="{R * math.cos(math.radians(p)) * .18:.0f}" '
                  f'fill="none" stroke="#3a5a8a" stroke-width="2" opacity=".35"/>' for p in (20, 40, 60))
    rng = random.Random(4)
    lights = "".join(f'<circle class="{sid}-cy" cx="{CX + rng.uniform(-.9, .9) * R:.0f}" cy="{CY - R * rng.uniform(.55, .98):.0f}" r="{rng.uniform(2.5, 5):.1f}" fill="#ffd890" opacity=".25"/>' for _ in range(60))
    body = (f"M.forEach((m, k) => {{ const ph = ((t - {0:.3f}) * .08 + k / 8) % 1, c = Math.cos(ph * Math.PI); m.setAttribute('rx', Math.abs({R} * c).toFixed(1)); m.setAttribute('opacity', (.5 * Math.sin(ph * Math.PI)).toFixed(3)); }});")
    return (f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#{sid}-gg)"/>' + par + mer + lights,
            f'<radialGradient id="{sid}-gg" cx=".5" cy=".2" r=".8"><stop offset="0" stop-color="#16305a"/><stop offset="1" stop-color="#050a18"/></radialGradient>', body)


def s21d(sid, a, b):
    """the campus on the curve of a turning world; light arcs run out to its cities"""
    t_ai, t_may, t_tra, t_glo = W("artificial", 1329.6), W("may", 1330.9), W("transform", 1331.9), W("global", 1333.0)
    CX, CY, R = 960, 1600, 1150
    g_svg, g_defs, g_body = globe(sid, CX, CY, R)
    top = CY - R
    camp = floor_shadow(CX, top + 30, 260) + ill("dchall_l", CX - 60, top + 30, 210, "", "dchall", w=170, d=150, h=70) + ill("cloud", CX + 200, top + 20, 150)
    arcs, aj = "", []
    rng = random.Random(9)
    for k in range(9):
        side = -1 if k % 2 else 1
        ex = CX + side * rng.uniform(.25, .9) * R * .85
        ey = CY - math.sqrt(max(0, R * R - (ex - CX) ** 2)) + 6
        d = f"M{CX},{top - 60} Q{(CX + ex) / 2:.0f},{top - 260 - rng.uniform(0, 120):.0f} {ex:.0f},{ey:.0f}"
        arcs += X.path(f"{sid}-a{k}", d, "#ffd890", 3, 'stroke-opacity=".75"')
        s_, j_ = stream(f"{sid}-s{k}", d, A2.PULSE, t_tra + .1 * k, b, a, b, 3, 1.6)
        arcs += s_
        aj += [X.draw(f"#{sid}-a{k}", t_tra - .3 + .1 * k, a, .9, "power1.out"), j_]
    html = (f'<div class="full" style="background:radial-gradient(ellipse 90% 70% at 50% 100%,#0e1a34,#03050c 70%)"></div>'
            + svg(g_svg + f'<g id="{sid}-cp">{camp}</g>' + arcs, g_defs)
            + head("AND NOW", "A technology that may transform the world economy", 110, 96, 1500, 48)
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration", 56, 30))
    js_ = [driver(a, b, g_body, f"const M = [...document.querySelectorAll('#{sid} .{sid}-me')];"),
           rev(f"#{sid}-cp", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .1, a, .8), *aj,
           rev(f".{sid}-cy", {"opacity": .25}, {"opacity": 1, "stagger": .02}, t_tra, a, .6),
           push(f"#{sid} svg", a, b, 1.06, "50% 40%")]
    _ = t_ai, t_may, t_glo
    return html, "\n".join(js_)


def s21e(sid, a, b):
    """a storm gathers over the lit hall: three possibilities flicker in coral"""
    t_yet, t_eli, t_exc, t_ove, t_dis = W("Yet", 1334.6), W("eliminates", 1335.5), W("excessive", 1337.5), W("over", 1338.9), W("disappointing", 1340.9)
    defs = sky(f"{sid}-sk", [(0, "#06070c"), (1, "#1a2034")])
    clouds = "".join(f'<ellipse class="{sid}-cl" cx="{x}" cy="{y}" rx="{rx}" ry="{rx * .32:.0f}" fill="#2a2e3e" opacity="0" filter="url(#soft)"/>'
                     for x, y, rx in ((300, 260, 420), (900, 220, 520), (1500, 280, 460), (600, 380, 380), (1300, 400, 400)))
    hall = floor_shadow(960, 850, 420) + wrap(f"{sid}-h", ill("dchall_l", 960, 850, 360, "", "dchall", w=170, d=150, h=70))
    WD = [("excessive speculation", 320, 330, t_exc), ("overinvestment", 960, 260, t_ove), ("disappointing returns", 1520, 330, t_dis)]
    words = "".join(f'<div id="{sid}-w{k}" style="position:absolute;left:{x}px;top:{y}px;transform:translateX(-50%);font:800 50px Fraunces;color:{CORAL};'
                    f'text-shadow:0 0 30px rgba(232,104,80,.6);opacity:0;white-space:nowrap">{n}</div>' for k, (n, x, y, tt) in enumerate(WD))
    rain, rj = motes(f"{sid}-rn", 40, (0, 0, 1920, 860), a, b, "#8a98b4", 13, 420, (1.5, 2.5), .35)
    html = (svg(f'<rect width="1920" height="1080" fill="url(#{sid}-sk)"/>' + clouds + rain + hall, defs) + words
            + head(K10, "None of that rules out a bust", 110, 96, 1500, 48)
            + grain(sid, .14) + EF.badge("EXPLAINER", "Illustration · possibilities, not forecasts", 56, 30))
    js_ = [rev(f"#{sid}-h", {"opacity": 0}, {"opacity": 1}, a + .02, a, .6),
           rev(f".{sid}-cl", {"opacity": 0, "x": -120}, {"opacity": .9, "x": 80, "stagger": .3}, t_yet - .1, a, b - t_yet - 1.4, "power1.out"),
           rj, *[rev(f"#{sid}-w{k}", {"opacity": 0, "scale": 1.3}, {"opacity": 1, "scale": 1}, tt - .1, a, .4, "power2.out") for k, (n, x, y, tt) in enumerate(WD)],
           *[mv(f"#{sid}-h", {"filter": f"brightness({.55 - .1 * k})"}, tt - .1, .15) for k, (n, x, y, tt) in enumerate(WD)],
           *[mv(f"#{sid}-h", {"filter": f"brightness({.85 - .15 * k})"}, tt + .1, .35) for k, (n, x, y, tt) in enumerate(WD)]]
    _ = t_eli
    return html, "\n".join(js_)


DESK = "radial-gradient(ellipse 46% 52% at 46% 46%,#5a4228,#2a1e12 60%,#0c0806)"


def card(idd, x, y, w, h, rot, extra=""):
    return (f'<div id="{idd}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);background:linear-gradient(170deg,#fbf6e8,#ece2c8);'
            f'box-shadow:0 30px 60px rgba(0,0,0,.6);{extra}"><div style="position:absolute;left:0;right:0;top:64px;border-top:2px solid #d88a8a"></div>'
            + "".join(f'<div style="position:absolute;left:0;right:0;top:{100 + 36 * k}px;border-top:1px solid #a8c0d8"></div>' for k in range(6))
            + f'<div id="{idd}-t" style="position:absolute;left:40px;right:40px;top:96px;font:700 50px/1.3 \'DejaVu Sans Mono\';color:#1a1a2a"></div></div>')


def s21f(sid, a, b):
    """lamplight on a desk: a card is typed, then set aside"""
    t_mos, t_que, t_not, t_use = W("most", 1343.0), W("question", 1343.8), W("not", 1345.0), W("useful.", 1347.5)
    m, mj = motes(f"{sid}-m", 22, (500, 100, 1400, 860), a, b, "#ffe6b8", 21, -10, (2, 4), .6)
    html = (f'<div class="full" style="background:{DESK}"></div>' + svg(m)
            + card(f"{sid}-c", 560, 280, 800, 420, -2)
            + f'<div id="{sid}-x" style="position:absolute;left:600px;top:440px;width:0;height:8px;background:#c0281a;transform:rotate(-4deg);opacity:.85"></div>'
            + f'<div class="kick" style="position:absolute;left:110px;top:80px">{K10}</div>'
            + label(f"{sid}-l", 960, 760, "not the most important question", 30, CREAM, 700, "opacity:0", "center")
            + grain(sid, .16) + EF.badge("EXPLAINER", "Illustration", 56, 30))
    js_ = [mj, rev(f"#{sid}-c", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, a + .05, a, .6),
           X.type_on(f"{sid}-c-t", "Is AI useful?", t_mos, t_que + .5 - t_mos),
           rev(f"#{sid}-x", {"width": 0}, {"width": 560}, t_not + .2, a, .6, "power1.inOut"),
           fade_up(f"#{sid}-l", t_not + .5, a),
           rev(f"#{sid}-c, #{sid}-x", {"x": 0, "rotation": -2, "filter": "blur(0px) brightness(1)"}, {"x": -420, "rotation": -9, "filter": "blur(3px) brightness(.6)"}, t_not + .8, a, t_use + .2 - t_not - .8, "power1.inOut"),
           push(f"#{sid}-m", a, b, 1.04)]
    return html, "\n".join(js_)


def s21g(sid, a, b):
    """the second card: will the profits justify the commitments? a commitments tower outline against a slowly
    filling profits column"""
    t_whe, t_pro, t_gen, t_ult, t_jus, t_ext, t_com, t_tod = (W("whether", 1348.8), W("profits", 1349.3), W("generated", 1349.7), W("ultimately", 1352.9),
                                                              W("justify", 1353.4), W("extraordinary", 1354.7), W("commitments", 1355.9), W("today.", 1357.7))
    TX, TB = 1500, 780
    defs = hatch(f"{sid}-h", GOLD, .5)
    tower = (X.path(f"{sid}-tw", f"M{TX - 90},{TB} V{230} H{TX + 90} V{TB}", GOLD, 5, f'class="{sid}-mar"')
             + f'<rect id="{sid}-tf" x="{TX - 90}" y="230" width="180" height="{TB - 230}" fill="url(#{sid}-h)" opacity="0"/>')
    col = (f'<rect x="{TX + 130}" y="230" width="120" height="{TB - 230}" fill="none" stroke="#3a6a4a" stroke-width="3" stroke-dasharray="8 8"/>'
           f'<rect id="{sid}-pf" x="{TX + 136}" y="{TB}" width="108" height="0" fill="{GREEN}"/>')
    pr_svg, pr_js = stream(f"{sid}-pr", f"M{TX + 190},{150} L{TX + 190},{TB - 20}", COIN_G, t_pro + .3, b, a, b, 4, 1.6)
    q = f'<text id="{sid}-q" x="{TX + 190}" y="{215}" text-anchor="middle" font-family="Fraunces" font-weight="900" font-size="60" fill="#d8f6e4" opacity="0">?</text>'
    html = (f'<div class="full" style="background:{DESK}"></div>'
            + card(f"{sid}-c0", 140, 330, 800, 420, -9, "filter:blur(3px) brightness(.55)")
            + card(f"{sid}-c", 230, 260, 900, 470, 1.5)
            + svg(tower + col + pr_svg + q, defs)
            + label(f"{sid}-l0", TX, TB + 20, "commitments", 26, GOLD, 800, "opacity:0", "center")
            + label(f"{sid}-l1", TX + 190, TB + 20, "profits", 26, GREEN, 800, "opacity:0", "center")
            + f'<div class="kick" style="position:absolute;left:110px;top:80px">{K10} · THE QUESTION</div>'
            + grain(sid, .16) + EF.badge("EXPLAINER", "Illustration · not to scale", 56, 30))
    js_ = [rev(f"#{sid}-c", {"opacity": 0, "y": 60, "rotation": 6}, {"opacity": 1, "y": 0, "rotation": 1.5}, a + .05, a, .7, "power2.out"),
           X.type_on(f"{sid}-c-t", "Will the profits justify the commitments?", t_whe, t_jus + .4 - t_whe),
           rev(f"#{sid}-pf", {"attr": {"y": TB, "height": 0}}, {"attr": {"y": TB - 220, "height": 220}}, t_pro + .5, a, b - t_pro - .8, "power1.inOut"),
           pr_js, fade_up(f"#{sid}-l1", t_pro + .3, a), rev(f"#{sid}-q", {"opacity": 0}, {"opacity": 1}, t_ult, a, .5),
           loop(f"#{sid}-q", {"opacity": 1}, {"opacity": .5}, t_ult + .6, b, .7, True),
           X.draw(f"#{sid}-tw", t_ext - .3, a, 1.3, "power1.inOut"),
           rev(f"#{sid}-tf", {"opacity": 0}, {"opacity": 1}, t_com - .1, a, .6), fade_up(f"#{sid}-l0", t_com, a),
           mv(f"#{sid}-tw", {"strokeWidth": 9}, t_tod - .2, .4)]
    _ = t_gen
    return html, "\n".join(js_)


def s21h(sid, a, b):
    """the calendar runs again: past 2026 to a year no one can read yet"""
    t_his, t_tel, t_exa, t_nex = W("History", 1358.7), W("tell", 1359.8), W("exactly", 1360.3), W("next.", 1361.9)
    years = list(range(2000, 2027)) + ["20??"]
    size = 240
    col_ = "".join(f'<div style="height:{size}px;line-height:{size}px;{"color:" + GOLD if v == "20??" else ""}">{v}</div>' for v in years)
    od = (f'<div style="position:absolute;left:0;width:1920px;top:340px;height:{size}px;overflow:hidden;text-align:center;font:800 {size * .86:.0f}px Fraunces;color:{CREAM};'
          f'font-variant-numeric:tabular-nums"><div id="{sid}-od">{col_}</div></div>')
    ticks = "".join(f'<div style="position:absolute;left:{(v - 1995) * 90}px;top:0;width:2px;height:{40 if v % 5 == 0 else 20}px;background:{"#c9b88a" if v % 5 == 0 else "#55607a"};opacity:{1 if v <= 2026 else .25}"></div>'
                    + (f'<div style="position:absolute;left:{(v - 1995) * 90 - 40}px;top:50px;width:80px;text-align:center;font:600 26px Inter;color:{MUTED}">{v if v <= 2026 else "?"}</div>' if v % 5 == 0 else "")
                    for v in range(1995, 2046))
    ru = f'<div id="{sid}-ru" style="position:absolute;left:960px;top:660px;width:{50 * 90}px">{ticks}</div>'
    fog = f'<div style="position:absolute;left:1200px;top:600px;width:720px;height:180px;background:linear-gradient(90deg,rgba(11,16,25,0),rgba(11,16,25,.95))"></div>'
    html = (bg("radial-gradient(ellipse 80% 70% at 50% 45%,#1a2236 0%,#0b1019 70%,#06080d 100%)")
            + f'<div style="position:absolute;left:0;top:260px;width:1920px;text-align:center" class="kick">AND NEXT?</div>'
            + od + ru + fog + f'<div style="position:absolute;left:958px;top:640px;width:4px;height:84px;background:{GOLD}"></div>'
            + grain(sid, .14) + EF.badge("EXPLAINER", "Illustration", 56, 30))
    n = len(years)
    js_ = [rev(f"#{sid}-od", {"y": 0}, {"y": -(n - 2) * size}, a + .1, a, t_exa - a, "power2.inOut"),
           rev(f"#{sid}-ru", {"x": -(2000 - 1995) * 90}, {"x": -(2026 - 1995) * 90}, a + .1, a, t_exa - a, "power2.inOut"),
           mv(f"#{sid}-od", {"y": -(n - 1) * size}, t_nex - .5, .8, "power2.inOut"),
           mv(f"#{sid}-ru", {"x": -(2034 - 1995) * 90}, t_nex - .5, b - t_nex + .4, "power1.inOut")]
    _ = t_his, t_tel
    return html, "\n".join(js_)


def s21i(sid, a, b):
    """dusk field: a kite (financial expectations) climbs away from its stake (economic reality); the line strains"""
    t_rem, t_con, t_vis, t_dan, t_exp, t_far, t_ahe, t_rea = (W("reminds", 1363.1), W("convincing", 1365.1), W("vision", 1365.7), W("dangerous", 1367.8),
                                                              W("expectations", 1369.8), W("far", 1371.8), W("ahead", 1372.1), W("reality.", 1373.5))
    defs = sky(f"{sid}-sk", [(0, "#1c1a36"), (.6, "#6a4a6a"), (1, "#e8906a")])
    SX, SY = 460, 800
    grass = (f'<path d="M0,800 C500,780 1200,810 1920,790 V1080 H0 Z" fill="#141018"/>'
             + "".join(f'<path class="{sid}-gr" d="M{x},{800 + (x % 17) - 8} q4,-30 {(x % 7) - 3},-{36 + x % 20}" fill="none" stroke="#2a2434" stroke-width="3"/>' for x in range(20, 1920, 26)))
    stake = (f'<g id="{sid}-sk2"><rect x="{SX - 8}" y="{SY - 70}" width="16" height="90" fill="#8a6a40" stroke="#2a1a08" stroke-width="2"/>'
             f'<ellipse cx="{SX}" cy="{SY + 18}" rx="50" ry="10" fill="#000" opacity=".5"/></g>')
    kite = (f'<g id="{sid}-k"><path d="M0,-60 L44,0 L0,80 L-44,0 Z" fill="{GOLD}" stroke="#5a3a08" stroke-width="3"/><path d="M0,-60 V80 M-44,0 H44" stroke="#5a3a08" stroke-width="2"/>'
            f'<path id="{sid}-tl" d="M0,80 q-20,30 0,60 t0,60" fill="none" stroke="#e8c890" stroke-width="3"/></g>')
    line_ = f'<path id="{sid}-ln" d="" fill="none" stroke="#e8e0d0" stroke-width="3"/>'
    body = (f"const u = I(K, t), kx = {SX + 180} + u * 880 + 18 * Math.sin(t * 1.7), ky = 640 - u * 420 + 14 * Math.sin(t * 2.3 + 1);"
            f" k.setAttribute('transform', 'translate(' + kx.toFixed(1) + ',' + ky.toFixed(1) + ') rotate(' + (12 * Math.sin(t * 1.3) - 10 * u).toFixed(2) + ')');"
            f" const sag = 140 * (1 - Math.min(1, u * 1.25)) + 6, mx = ({SX} + kx) / 2, my = ({SY - 70} + ky) / 2 + sag;"
            f" ln.setAttribute('d', 'M{SX},{SY - 70} Q' + mx.toFixed(1) + ',' + my.toFixed(1) + ' ' + kx.toFixed(1) + ',' + (ky + 80).toFixed(1));"
            f" ln.setAttribute('stroke', u > .55 ? '{CORAL}' : '#e8e0d0'); ln.setAttribute('stroke-width', (3 + 2 * Math.max(0, u - .55) * 4).toFixed(2));"
            f" st.setAttribute('transform', 'rotate(' + (Math.max(0, u - .6) * 30 + (u > .8 ? Math.sin(t * 20) * 1.2 : 0)).toFixed(2) + ' {SX} {SY + 18})');"
            f" lb.style.left = (kx - 340).toFixed(1) + 'px'; lb.style.top = (ky - 70).toFixed(1) + 'px';")
    pre = (INTERP + f" const K = [[{a:.3f}, 0], [{t_vis:.3f}, .15, 's'], [{t_dan:.3f}, .35, 's'], [{t_ahe + .3:.3f}, .92, 's'], [{b:.3f}, 1, 's']],"
           f" k = document.getElementById('{sid}-k'), ln = document.getElementById('{sid}-ln'), st = document.getElementById('{sid}-sk2'), lb = document.getElementById('{sid}-lk');")
    cl, cj = motes(f"{sid}-cd", 8, (0, 120, 1920, 420), a, b, "#ffffff", 15, 0, (24, 50), .08)
    html = (svg(f'<rect width="1920" height="1080" fill="url(#{sid}-sk)"/>' + cl + grass + stake + line_ + kite, defs)
            + label(f"{sid}-lk", 0, 0, "financial expectations", 28, GOLD, 800, "")
            + label(f"{sid}-ls", SX, SY + 36, "economic reality", 28, CREAM, 800, "opacity:0", "center")
            + label(f"{sid}-ld", 960, 860 - 40, "too far ahead", 30, CORAL, 800, "opacity:0", "center")
            + head(K10, "When expectations run ahead of reality", 110, 96, 1500, 48)
            + grain(sid, .14) + EF.badge("EXPLAINER", "Illustration", 56, 30))
    js_ = [driver(a, b, body, pre), cj, fade_up(f"#{sid}-ls", t_rem, a), fade_up(f"#{sid}-ld", t_far, a),
           loop(f".{sid}-gr", {"rotation": -4, "transformOrigin": "50% 100%"}, {"rotation": 4, "transformOrigin": "50% 100%"}, a, b, 1.3, True)]
    _ = t_con, t_exp, t_rea
    return html, "\n".join(js_)


def s21j(sid, a, b):
    """the 1999 brokerage page, printed and kept, yellows; −77.9 % is stamped on it"""
    t_dot, t_gen, t_lea, t_les, t_har = W("dot", 1374.9), W("generation", 1375.4), W("learned", 1376.1), W("lesson", 1377.2), W("hard", 1377.9)
    page = (f'<div id="{sid}-pg" style="position:absolute;left:250px;top:200px;width:1096px;transform:scale(1.32) rotate(-2deg);transform-origin:0 0;'
            f'box-shadow:0 40px 90px rgba(0,0,0,.7);background:#fff;filter:sepia(.2) brightness(1)">{EF._page()}</div>')
    m, mj = motes(f"{sid}-m", 20, (300, 120, 1700, 860), a, b, "#ffe6b8", 31, -8, (2, 4), .5)
    st = (f'<div id="{sid}-st" style="position:absolute;left:820px;top:470px;transform:rotate(-8deg);padding:14px 28px;border:8px solid #c0281a;border-radius:10px;'
          f'color:#c0281a;background:rgba(250,240,220,.55);text-align:center;opacity:0"><div style="font:900 120px/1 Fraunces">{O.FALL:.1f}%</div>'
          f'<div style="font:800 28px Inter;letter-spacing:.06em">NASDAQ · 10 MAR 2000 → 9 OCT 2002</div></div>')
    html = (f'<div class="full" style="background:{DESK}"></div>' + page + svg(m) + st
            + f'<div class="kick" style="position:absolute;left:110px;top:80px">THE DOT-COM GENERATION</div>'
            + grain(sid, .18) + EF.badge("RECREATION", "Fictional 1999 brokerage page from the opening · Nasdaq fall from daily closes (DATA)", 56, 30))
    js_ = [mj, rev(f"#{sid}-pg", {"filter": "sepia(.2) brightness(1)", "scale": 1.32}, {"filter": "sepia(.95) brightness(.72)", "scale": 1.24}, a + .02, a, b - a - .1, "none"),
           stamp_in(f"#{sid}-st", t_har - .1, a, -8)]
    _ = t_dot, t_gen, t_lea, t_les
    return html, "\n".join(js_)


def dawn(sid, a, b, sun0, sun1, light0, light1, birds=True):
    """the campus at dawn: sky, rising sun, silhouettes that take the light; returns (html, js)"""
    defs = (sky(f"{sid}-sk", [(0, "#101830"), (.45, "#3a3a5a"), (.72, "#d8806a"), (.86, "#ffc890"), (1, "#ffe0a8")])
            + f'<radialGradient id="{sid}-sg"><stop offset="0" stop-color="#fff4d0"/><stop offset=".3" stop-color="#ffd890" stop-opacity=".8"/><stop offset="1" stop-color="#ffb070" stop-opacity="0"/></radialGradient>')
    sun = f'<g id="{sid}-sun"><circle cx="1260" cy="760" r="320" fill="url(#{sid}-sg)"/><circle cx="1260" cy="760" r="70" fill="#fff4d8"/></g>'
    land = '<path d="M0,790 C500,770 1300,800 1920,775 V1080 H0 Z" fill="#0c0a12"/>'
    camp = (f'<g id="{sid}-cp">' + floor_shadow(820, 800, 520) + ill("dchall_l", 700, 800, 260, "", "dchall", w=170, d=150, h=70)
            + ill("cloud", 1060, 790, 200) + ill("pylon", 1500, 790, 230, "", "pylon", h=120) + ill("hq", 330, 800, 210) + "</g>")
    bs = ""
    if birds:
        bs = f'<g id="{sid}-fl">' + "".join(f'<path d="M-26,0 q13,-15 26,0 q13,-15 26,0" fill="none" stroke="#120e18" stroke-width="5" stroke-linecap="round"/>' for _ in range(9)) + "</g>"
    html = svg(f'<rect width="1920" height="1080" fill="url(#{sid}-sk)"/>' + sun + land + camp + bs, defs)
    js_ = [rev(f"#{sid}-sun", {"y": sun0}, {"y": sun1}, a, a, b - a, "none"),
           rev(f"#{sid}-cp", {"filter": f"brightness({light0})"}, {"filter": f"brightness({light1})"}, a, a, b - a, "none")]
    if birds:
        body = ("B.forEach((g, k) => { const u = ((t - %.3f) * .09 + k * .11) %% 1.25, x = -80 + u * 2000, y = 330 - u * 160 + 40 * Math.sin(k * 2.1) + 6 * Math.sin(t * 4 + k);"
                " g.setAttribute('transform', 'translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ') scale(1,' + (0.6 + 0.4 * Math.abs(Math.sin(t * 6 + k))).toFixed(2) + ')'); });" % 1375.0)
        js_.append(driver(a, b, body, f"const B = [...document.getElementById('{sid}-fl').children];"))
    return html, js_


def s21k(sid, a, b):
    """dawn over the campus: the sun rises behind it; the camera eases in"""
    t_whe, t_gen, t_dif, t_que, t_tim = W("Whether", 1379.1), W("generation", 1380.8), W("differently", 1382.5), W("questions", 1386.0), W("time.", 1387.4)
    h, j = dawn(sid, a, b, 120, -90, .45, .8)
    html = (f'<div id="{sid}-sc" style="position:absolute;inset:0">{h}</div>'
            + label(f"{sid}-l", 960, 260, "the AI generation", 34, "#ffe8c0", 700, "opacity:0;letter-spacing:.08em", "center")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration", 56, 30))
    js_ = [*j, push(f"#{sid}-sc", a, b, 1.06, "45% 70%"), fade_up(f"#{sid}-l", t_gen - .2, a, .8), mv(f"#{sid}-l", {"opacity": 0}, t_que, 1.0)]
    _ = t_whe, t_dif, t_tim
    return html, "\n".join(js_)


def s21l(sid, a, b):
    """the title over the dawn, then black"""
    t_thi, t_epo, t_und, t_dec = W("This", 1388.4), W("Epoch", 1389.2), W("understanding", 1391.1), W("decoding", 1392.8)
    h, j = dawn(sid, a, b, -90, -150, .8, .95)
    html = (f'<div id="{sid}-sc" style="position:absolute;inset:0;transform:scale(1.06);transform-origin:45% 70%">{h}</div>'
            + f'<div id="{sid}-dk" style="position:absolute;inset:0;background:rgba(5,6,10,.55);opacity:0"></div>'
            + f'<div id="{sid}-t" style="position:absolute;left:0;top:330px;width:1920px;text-align:center;font:800 110px Fraunces;color:#f6ecd6;letter-spacing:.02em;opacity:0">The Epoch Ledger</div>'
            + f'<div id="{sid}-r" style="position:absolute;left:760px;top:480px;width:400px;height:3px;background:{GOLD}"></div>'
            + f'<div id="{sid}-u0" style="position:absolute;left:0;top:520px;width:1920px;text-align:center;font:600 40px Inter;color:#e8dcc0;letter-spacing:.06em;opacity:0">'
              f'Understanding the past. <span id="{sid}-u1" style="opacity:0">Decoding the present.</span></div>'
            + f'<div id="{sid}-bk" style="position:absolute;inset:0;background:#000;opacity:0"></div>')
    js_ = [*j, rev(f"#{sid}-dk", {"opacity": 0}, {"opacity": 1}, a + .05, a, 1.2),
           rev(f"#{sid}-t", {"opacity": 0, "letterSpacing": "40px"}, {"opacity": 1, "letterSpacing": "2px"}, t_epo - .5, a, 1.4, "power2.out"),
           rev(f"#{sid}-r", {"scaleX": 0}, {"scaleX": 1}, t_epo, a, 1.0, "power2.inOut"),
           rev(f"#{sid}-u0", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_und - .1, a, .6),
           rev(f"#{sid}-u1", {"opacity": 0}, {"opacity": 1}, t_dec - .1, a, .6),
           rev(f"#{sid}-bk", {"opacity": 0}, {"opacity": 1}, b - .9, a, .85, "power1.in")]
    _ = t_thi
    return html, "\n".join(js_)


# ── assembly ───────────────────────────────────────────────────────────────────────────────────────────────────
CUTS = {"s19a": A3.END, "s19b": cut("c08_02"), "s19c": cut("c08_03"), "s19d": cut("c08_05"), "s19e": cut("c08_06"), "s19f": cut("c08_09"),
        "s19g": cut("c08_11"), "s19h": cut("c08_13"), "s19i": cut("c08_14"), "s19j": cut("c08_16"),
        "s20a": cut("c09_01"), "s20b": cut("c09_02"), "s20c": cut("c09_06"), "s20d": cut("c09_08"), "s20e": cut("c09_10"), "s20f": cut("c09_11"),
        "s20g": cut("c09_15"), "s20h": cut("c09_16"),
        "s21a": cut("c10_01"), "s21b": cut("c10_02"), "s21c": cut("c10_03"), "s21d": cut("c10_04"), "s21e": cut("c10_06"), "s21f": cut("c10_07"),
        "s21g": cut("c10_08"), "s21h": cut("c10_09"), "s21i": cut("c10_10"), "s21j": cut("c10_11"), "s21k": cut("c10_12"), "s21l": cut("c10_13")}
END = round(C.D, 3)
FNS = {k: globals()[k] for k in CUTS}
_ids = list(CUTS)
SHOTS = [(sid, FNS[sid], CUTS[sid], CUTS[_ids[k + 1]] if k + 1 < len(_ids) else END) for k, sid in enumerate(_ids)]


def build():
    out = []
    for sid, fn, a, b in SHOTS:
        html, js_ = fn(sid, a, b)
        out.append((sid, a, b, f'<div class="shot" id="{sid}">{html}</div>', js_))
    return out


if __name__ == "__main__":
    for sid, a, b, h, j in build():
        print(f"{sid} {a:8.3f} {b:8.3f} {b - a:6.2f}s html {len(h):6d} js {len(j):6d}")
