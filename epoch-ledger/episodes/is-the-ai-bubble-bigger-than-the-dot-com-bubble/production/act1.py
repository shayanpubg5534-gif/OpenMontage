"""Act 1, after the opening: q03–q07 (≈ 74 s → 338 s), the dot-com story, in the approved editorial direction.

Motion standard (art-direction.md, 2026-12-03): action, consequence and transformation on the narration's words;
charts that explain a mechanism; recreations and illustrations labelled; figures from data/ asserted here.

  q03 · why the internet looked like an enormous opportunity
    s03a  "…specialized network into something ordinary people could use."   a lab terminal becomes a home computer
    s03b  "…customers around the world without…a single store…instantly."    a web shop and the world reaching it
    s03c  "Entire industries…vulnerable…Entrepreneurs…opportunity."          a high street disrupted; a garage plan
    s03d  "Online shopping, digital advertising, internet banking…"           four 1990s screens, each doing its job
    s03e  "Investors wanted to be part…Money began flowing…"                  capital pouring into .com companies
  q04 · a business that loses money per order, and its price rose
    s04a  "…valued them on their potential."                                  an analyst's report re-marked
    s04b  "Website visitors, user growth…even when…losing money."             a dashboard: metrics up, money out
    s04c  "…profitability could come later…expansion."                        the plan board: PROFIT moves right
    s04d  "…each twenty-dollar sale costs twenty-five dollars to deliver."    one order, followed: −$5
    s04e  "…investors would question whether…could survive."                  the cash pile shrinking order by order
    s04f  "…expansion could attract…investment…More orders…higher price."    orders, losses and valuation linked
    s04g  "…profits would eventually follow…reasonable…speculation."          cost per order: two possible futures
    s04h  "…distinguishing between the two became increasingly difficult."    two share prices rising as one
  q05 · prices rose fastest when businesses were weakest
    s05a  "By the beginning of 2000…fever pitch."                             the calendar turns; the tape races
    s05b  "The Nasdaq Composite…eighty-six percent in 1999 alone."            1999, day by day (DATA)
    s05c  "…many businesses were struggling…depended on investors…"          a company's cash tank
  q06 · without fresh capital, they died; the index fell 78%
    s06a  "Then confidence began to disappear…Stock prices started falling."  early 2000 on the Nasdaq (DATA)
    s06b  "…declining investor confidence…could no longer finance…"          the tank's inflow stops; it runs dry
    s06c  "Companies began shutting down…jobs…savings evaporate."             three consequences
    s06d  "…the Nasdaq lost roughly seventy-eight percent…"                   the drawdown from the peak (DATA)
    s06e  "Imagine investing ten thousand dollars…about two thousand two hundred."  100 notes, the index path
  q07 · use kept rising while prices collapsed
    s07a  "…four in ten…nearly six in ten did."                               the people online vs the index (DATA)
    s07b  "Online shopping…kept growing…"                                     US e-commerce sales (DATA, Census)
    s07c  "The internet was not the illusion…artificial intelligence today."  the bubble around the line pops
Original implementation.
"""
from __future__ import annotations

import math
from datetime import date

import editorial_frames as EF
import opening_v3 as O
import opening_v3_motion as MO
from common import W, line

GOLD, CREAM, NAVY, CORAL, MUTED = O.GOLD, O.CREAM, O.NAVY, O.CORAL, O.MUTED
BLUE, GREEN, TEAL = "#7fc8f0", "#3fbf7a", "#3fe0c0"
bg, head, grain, js = O.bg, O.head, O.grain, O.js


def rev(sel, frm, to, at, a, dur=.5, ease="power2.out"):
    """O.rev, never starting before the shot's first frame (a move that began in the previous shot would be lost)"""
    return O.rev(sel, frm, to, max(at, a + .02), a, dur, ease)
once, loop = MO.once, MO.loop
NQ, WB = O.NQ, O.WB


def mv(sel, to, at, dur=.5, ease="power2.out"):
    """a follow-up move on an element already revealed (no tl.set at the shot start, which would override the reveal's start state)"""
    return f"tl.to('{sel}', {js(dict(to, duration=dur, ease=ease))}, {at:.3f});"


def count(el, v0, v1, at, dur, fmt, ease="power2.inOut"):
    return O.count(el, v0, v1, at, dur, fmt).replace("ease: 'power2.inOut'", f"ease: '{ease}'")


def cut(lid, d=.25):
    return round(line(lid)[0] - d, 3)


def card(x, y, w, h, inner, fill="#121a28", border="#2a3650", extra=""):
    return (f'<div {extra} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{fill};border:2px solid {border};'
            f'border-radius:12px;overflow:hidden">{inner}</div>')


def win98(title, inner, w, h, x, y, idd=""):
    """a late-1990s window frame (recreation styling, no real product)"""
    return (f'<div {f"id={chr(34)}{idd}{chr(34)}" if idd else ""} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:#c0c0c0;'
            f'border:3px outset #f0f0f0;box-shadow:0 16px 40px rgba(0,0,0,.5);font-family:\'Liberation Sans\',sans-serif">'
            f'<div style="height:30px;background:linear-gradient(90deg,#000080,#1084d0);color:#fff;font:bold 18px/30px \'Liberation Sans\';padding:0 10px">{title}</div>'
            f'<div style="position:absolute;left:4px;top:34px;right:4px;bottom:4px;background:#fff;overflow:hidden">{inner}</div></div>')


# ── verified figures for this act ──────────────────────────────────────────────────────────────────────────────
assert round(O.GAIN99, 1) == 85.6 and round(O.FALL, 1) == -77.9
WB00, WB02 = WB[2000], WB[2002]
assert round(WB00, 1) == 43.1 and round(WB02, 1) == 58.8                 # "about four in ten" · "nearly six in ten"
TEN_K = 10_000 * NQ["2002-10-09"] / NQ["2000-03-10"]
assert round(TEN_K) == 2207                                              # "about $2,200" (price index only)
ECOM = {}
for ln_ in (EF.DATA / "census_ecommerce_retail_sales_quarterly_ECOMNSA.csv").read_text().split()[1:]:
    d_, v_ = ln_.split(","); ECOM[d_[:4]] = ECOM.get(d_[:4], 0) + int(v_)
ECOM = {int(k): v / 1000 for k, v in ECOM.items() if 2000 <= int(k) <= 2004}  # $ billions, calendar years
assert [round(ECOM[y], 1) for y in (2000, 2002, 2004)] == [27.2, 43.5, 70.3]
DAILY = EF.nasdaq_daily()
# the narration's own example (c02_14): a $20 sale that costs $25 to deliver; the parts are illustrative
PRICE, COST = 20, 25
COST_PARTS = [("the goods", 15), ("warehouse & packing", 4), ("delivery", 6)]
assert sum(v for _, v in COST_PARTS) == COST


def nq_path(d0, d1, X0, X1, Y0, Y1, vmax, every=1, vmin=0):
    S = [(t, v) for t, v in DAILY if d0 <= t <= d1]
    o0, o1 = S[0][0].toordinal(), S[-1][0].toordinal()
    sx = lambda t: X0 + (t.toordinal() - o0) / (o1 - o0) * (X1 - X0)
    sy = lambda v: Y0 - (v - vmin) / (vmax - vmin) * (Y0 - Y1)
    pts = S[::every] + ([S[-1]] if (len(S) - 1) % every else [])
    return "M" + " L".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v in pts), S, sx, sy


# ═══ q03 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
def s03a(sid, a, b):
    """a research terminal becomes a home computer (RECREATION, illustrative)"""
    term = "".join(f'<div class="tl" id="{sid}-t{i}">{t}</div>' for i, t in enumerate([
        "UNIVERSITY RESEARCH NETWORK", "login: guest", "Connected to node 14 (physics lab)", "% ftp archive.labnet.example",
        "230 Guest login ok, access restrictions apply.", "ftp> get paper_0391.ps"]))
    nodes = [(120, 140), (300, 90), (430, 200), (240, 260), (520, 110)]
    net = ("".join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#2f6f4f" stroke-width="3"/>'
                   for (x1, y1), (x2, y2) in zip(nodes, nodes[1:] + nodes[:1]))
           + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#0d2a1c" stroke="#4fe08a" stroke-width="3"/>' for x, y in nodes)
           + "".join(f'<text x="{x}" y="{y + 38}" text-anchor="middle" font-family="Inter" font-size="18" fill="#7fbf9a">{n}</text>'
                     for (x, y), n in zip(nodes, ["university", "lab", "agency", "university", "lab"])))
    icons = "".join(f'<div style="position:absolute;left:24px;top:{24 + i * 92}px;width:74px;text-align:center;font:13px \'Liberation Sans\';color:#fff">'
                    f'<div style="width:46px;height:42px;margin:0 auto 4px;background:{c};border:2px solid #fff;border-radius:4px"></div>{n}</div>'
                    for i, (n, c) in enumerate([("My Computer", "#5a8ac0"), ("Web Browser", "#2f9e6a"), ("Mail", "#d0a030"), ("Games", "#b04a6a")]))
    browser = (f'<div id="{sid}-br" style="position:absolute;left:130px;top:40px;width:470px;height:300px;background:#c0c0c0;border:2px outset #fff">'
               f'<div style="height:22px;background:linear-gradient(90deg,#000080,#1084d0);color:#fff;font:bold 13px/22px \'Liberation Sans\';padding:0 6px">Welcome - Web Browser</div>'
               f'<div style="position:absolute;left:3px;right:3px;top:26px;bottom:3px;background:#fff;padding:14px;font:15px/1.5 \'Liberation Serif\'">'
               f'<div style="font:bold 26px \'Liberation Serif\';color:#000080">Welcome to the Web!</div>'
               f'<div style="color:#0000ee;text-decoration:underline">News</div><div style="color:#0000ee;text-decoration:underline">Weather</div>'
               f'<div style="color:#0000ee;text-decoration:underline">Shopping</div><div style="color:#0000ee;text-decoration:underline">Recipes</div></div></div>')
    desk = (f'<div id="{sid}-desk" style="position:absolute;left:0;top:0;width:640px;height:420px;overflow:hidden;background:#008080">{icons}{browser}'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:30px;background:#c0c0c0;border-top:2px solid #fff">'
            f'<div style="margin:3px;width:70px;height:22px;border:2px outset #fff;font:bold 13px/20px \'Liberation Sans\';text-align:center">Start</div></div></div>')
    screen = (f'<div style="position:absolute;left:0;top:0;width:640px;height:420px;background:#020a05;overflow:hidden">'
              f'<div id="{sid}-term" style="position:absolute;inset:0;padding:22px 26px;font:22px/1.55 \'Liberation Mono\',monospace;color:#4fe08a">{term}</div>'
              f'<svg id="{sid}-net" width="640" height="420" style="position:absolute;left:0;top:0;opacity:0">{net}</svg>'
              f'{desk}</div>')
    mon = (f'<div id="{sid}-mon" style="position:absolute;left:560px;top:150px;width:800px;height:640px">'
           f'<div style="position:absolute;left:0;top:0;width:800px;height:560px;border-radius:30px;background:linear-gradient(160deg,#e9e2cf,#c9bfa6);box-shadow:0 30px 60px rgba(0,0,0,.55)"></div>'
           f'<div style="position:absolute;left:80px;top:60px;width:640px;height:420px;border-radius:14px;overflow:hidden;box-shadow:inset 0 0 40px rgba(0,0,0,.8)">{screen}</div>'
           f'<div id="{sid}-led" style="position:absolute;left:690px;top:510px;width:14px;height:14px;border-radius:50%;background:#3fe08a"></div>'
           f'<div style="position:absolute;left:300px;top:560px;width:200px;height:50px;background:#bdb39a"></div>'
           f'<div style="position:absolute;left:200px;top:606px;width:400px;height:24px;border-radius:8px;background:#d8d0b8"></div></div>')
    room_lab = f'<div id="{sid}-lab" class="full" style="background:radial-gradient(ellipse 70% 70% at 50% 45%,#1b2a3a 0%,#0b121c 70%,#05080d 100%)"></div>'
    room_home = (f'<div id="{sid}-home" class="full" style="opacity:0;background:radial-gradient(ellipse 60% 70% at 30% 30%,#5a4028 0%,#2a1e14 55%,#120c08 100%)">'
                 f'<div style="position:absolute;left:0;right:0;top:790px;bottom:0;background:#3a2a1a"></div>'
                 f'<div style="position:absolute;left:180px;top:200px;width:200px;height:150px;border:12px solid #6a4a2a;background:linear-gradient(#8fb0c8,#d8c090)"></div>'
                 f'<div style="position:absolute;left:1480px;top:600px;width:70px;height:90px;border-radius:0 0 14px 14px;background:#b85a3a"></div>'
                 f'<div style="position:absolute;left:1440px;top:250px;width:220px;height:300px;background:radial-gradient(circle at 50% 30%,rgba(255,210,140,.55),transparent 70%)"></div></div>')
    lab_tag = (f'<div id="{sid}-k1" style="position:absolute;left:110px;top:120px;width:420px"><div class="kick" style="color:#7fe0a8">EARLY 1990s</div>'
               f'<div style="font:700 40px/1.15 Fraunces;color:{CREAM};margin-top:10px">A network for specialists</div>'
               f'<div style="font:500 24px/1.4 Inter;color:#9fb5a8;margin-top:10px">text commands, research labs and universities</div></div>')
    home_tag = (f'<div id="{sid}-k2" style="position:absolute;left:1420px;top:150px;width:420px;opacity:0"><div class="kick">MID 1990s</div>'
                f'<div style="font:700 40px/1.15 Fraunces;color:{CREAM};margin-top:10px">A tool for ordinary people</div>'
                f'<div style="font:500 24px/1.4 Inter;color:#d8c8a8;margin-top:10px">a home computer, a browser, a modem</div></div>')
    html = (room_lab + room_home + mon + lab_tag + home_tag + grain(sid, .14)
            + EF.badge("RECREATION", "An illustrative computer and fictional screens", 56, 30))
    t_spec, t_ord = W("specialized", 78), W("ordinary", 80.5)
    js_ = [f"tl.set('#{sid} .tl', {{ opacity: 0 }}, {a:.3f});",
           f"tl.to('#{sid} .tl', {{ opacity: 1, duration: .05, stagger: .42 }}, {a + .3:.3f});",
           rev(f"#{sid}-mon", {"scale": .92, "y": 30}, {"scale": 1, "y": 0}, a, a, 2.2, "power1.out"),
           rev(f"#{sid}-net", {"opacity": 0}, {"opacity": 1}, t_spec - .15, a, .4),
           mv(f"#{sid}-term", {"opacity": .12}, t_spec - .15, .4),
           rev(f"#{sid}-k1", {"opacity": 0, "x": -20}, {"opacity": 1, "x": 0}, t_spec - .1, a, .4),
           # "ordinary people": the screen wipes to a desktop, the room warms into a home
           rev(f"#{sid}-desk", {"height": 0}, {"height": 420}, t_ord - .2, a, .6, "steps(12)"),
           rev(f"#{sid}-home", {"opacity": 0}, {"opacity": 1}, t_ord - .1, a, .9),
           mv(f"#{sid}-k1", {"opacity": 0}, t_ord - .1, .4),
           rev(f"#{sid}-k2", {"opacity": 0, "x": 20}, {"opacity": 1, "x": 0}, t_ord + .2, a, .45),
           rev(f"#{sid}-br", {"scale": .2, "opacity": 0, "transformOrigin": "0% 0%"}, {"scale": 1, "opacity": 1, "transformOrigin": "0% 0%"}, t_ord + .5, a, .4),
           mv(f"#{sid}-mon", {"x": -160}, t_ord - .1, 1.2, "power2.inOut")]
    return html, "\n".join(js_)


CITIES = [(40.7, -74), (51.5, 0), (35.7, 139.7), (-33.9, 151.2), (-23.5, -46.6), (6.5, 3.4), (19, 72.8), (43.7, -79.4),
          (52.5, 13.4), (19.4, -99.1), (1.3, 103.8), (-26.2, 28), (59.3, 18), (-34.6, -58.4), (30, 31.2), (37.6, 127)]


def s03b(sid, a, b):
    """a web shop with no storefront; orders arrive from around a turning globe; information crosses it at once"""
    R, CX, CY = 330, 1250, 480
    n = len(CITIES)
    shop = win98("PageTurner Books - a web shop (fictional)",
                 f'<div style="padding:16px 18px;font:17px/1.45 \'Liberation Serif\'"><div style="font:bold 30px \'Liberation Serif\';color:#800000">PageTurner Books</div>'
                 f'<div style="font:14px \'Liberation Sans\';color:#555">a million titles · we ship worldwide</div><hr>'
                 + "".join(f'<div style="display:flex;justify-content:space-between"><span style="color:#0000ee;text-decoration:underline">{t}</span><b>${p}</b></div>'
                           for t, p in [("The Long Voyage", "14.95"), ("Garden Year", "21.00"), ("Pocket Atlas", "9.50"), ("Night Kitchen", "17.25")])
                 + f'<div style="margin-top:10px;font:bold 15px \'Liberation Sans\'">Orders today: <span id="{sid}-ord" style="color:#008000">0</span></div></div>', 430, 330, 110, 250, f"{sid}-shop")
    shop = f'<div style="position:absolute;left:0;top:0;transform:scale(1.45);transform-origin:110px 250px">{shop}</div>'
    store = (f'<div id="{sid}-st" style="position:absolute;left:240px;top:740px;width:300px;opacity:0;text-align:center;font:600 22px Inter;color:{MUTED}">'
             f'<svg width="120" height="90" viewBox="0 0 120 90"><path d="M10 30 L20 6 H100 L110 30Z M14 30 V86 H106 V30" fill="none" stroke="#7a8498" stroke-width="4"/>'
             f'<rect x="46" y="52" width="28" height="34" fill="none" stroke="#7a8498" stroke-width="4"/><path d="M6 86 L114 4" stroke="{CORAL}" stroke-width="6"/></svg>'
             f'<div>no shop on any street</div></div>')
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><circle cx="{CX}" cy="{CY}" r="{R}" fill="#0d1a2c" stroke="#2e4a6e" stroke-width="3"/>'
           f'<g id="{sid}-grat" fill="none" stroke="#24405f" stroke-width="2"></g><g id="{sid}-arcs" fill="none" stroke="{GOLD}" stroke-width="3"></g>'
           f'<g id="{sid}-cty"></g><g id="{sid}-pls"></g></svg>')
    tags = (f'<div id="{sid}-l1" style="position:absolute;left:1500px;top:860px;font:700 26px Inter;color:{GOLD};opacity:0">orders from around the world</div>'
            f'<div id="{sid}-l2" style="position:absolute;left:1060px;top:90px;font:700 26px Inter;color:{TEAL};opacity:0">information: almost instantly</div>')
    html = bg("radial-gradient(ellipse 85% 80% at 60% 45%,#16203a 0%,#0b111e 70%,#06090f 100%)") + shop + store + svg + tags + grain(sid, .14) \
        + EF.badge("RECREATION", "Fictional shop · illustrative globe and orders", 56, 30)
    t_cus, t_sto, t_inf = W("customers", 85.5), W("store", 88.8), W("information", 90)
    jsd = f"""
const R = {R}, CX = {CX}, CY = {CY}, C = {js(CITIES)}, T0 = 22 * Math.PI / 180, SH = [550, 465];
const NS = 'http://www.w3.org/2000/svg', G = document.getElementById('{sid}-grat'), AR = document.getElementById('{sid}-arcs'),
      CT = document.getElementById('{sid}-cty'), PL = document.getElementById('{sid}-pls');
const mk = (p, tag, at) => {{ const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); p.appendChild(e); return e; }};
const lines = []; for (let lo = -180; lo < 180; lo += 30) lines.push({{ m: lo }}); for (let la = -60; la <= 60; la += 30) lines.push({{ p: la }});
const gl = lines.map(() => mk(G, 'path', {{}}));
const dots = C.map(() => mk(CT, 'circle', {{ r: 8, fill: '{GOLD}' }}));
const arcs = C.map(() => mk(AR, 'path', {{ pathLength: 1, 'stroke-dasharray': '1 1', 'stroke-dashoffset': 1 }}));
const pls = C.map(() => mk(PL, 'circle', {{ r: 7, fill: '#e8fffa', opacity: 0 }}));
const S = {{ rot: -80, arc: C.map(() => 0), pul: 0 }};
const P = (la, lo) => {{ la *= Math.PI / 180; lo = (lo - S.rot) * Math.PI / 180;
  const x = Math.cos(la) * Math.sin(lo), y = Math.cos(T0) * Math.sin(la) - Math.sin(T0) * Math.cos(la) * Math.cos(lo),
        z = Math.sin(T0) * Math.sin(la) + Math.cos(T0) * Math.cos(la) * Math.cos(lo); return [CX + R * x, CY - R * y, z]; }};
function draw() {{
  lines.forEach((l, i) => {{ let d = '', pen = false;
    for (let k = 0; k <= 72; k++) {{ const q = l.m !== undefined ? P(-90 + k * 2.5, l.m) : P(l.p, -180 + k * 5);
      if (q[2] > 0) {{ d += (pen ? 'L' : 'M') + q[0].toFixed(1) + ',' + q[1].toFixed(1); pen = true; }} else pen = false; }}
    gl[i].setAttribute('d', d); }});
  C.forEach((c, i) => {{ const q = P(c[0], c[1]), v = q[2] > 0.05;
    dots[i].setAttribute('cx', q[0]); dots[i].setAttribute('cy', q[1]); dots[i].setAttribute('opacity', v ? 1 : 0);
    const mx = (q[0] + SH[0]) / 2, my = Math.min(q[1], SH[1]) - 160;
    arcs[i].setAttribute('d', `M${{q[0].toFixed(1)}},${{q[1].toFixed(1)}} Q${{mx.toFixed(1)}},${{my.toFixed(1)}} ${{SH[0]}},${{SH[1]}}`);
    arcs[i].setAttribute('stroke-dashoffset', 1 - S.arc[i]); arcs[i].setAttribute('opacity', v ? .85 : 0);
    const u = S.pul, w = 1 - u, px = w * w * SH[0] + 2 * w * u * mx + u * u * q[0], py = w * w * SH[1] + 2 * w * u * my + u * u * q[1];
    pls[i].setAttribute('cx', px); pls[i].setAttribute('cy', py); pls[i].setAttribute('opacity', v && u > 0 && u < 1 ? 1 : 0); }});
}}
draw();
tl.fromTo(S, {{ rot: -80 }}, {{ rot: 10, duration: {b - a:.3f}, ease: 'none', immediateRender: false, onUpdate: draw }}, {a:.3f});
C.forEach((c, i) => tl.fromTo(S.arc, {{ [i]: 0 }}, {{ [i]: 1, duration: .5, ease: 'power1.out', immediateRender: false, onUpdate: draw }}, {t_cus - .1:.3f} + i * .14));
tl.fromTo(S, {{ pul: 0 }}, {{ pul: 1, duration: .45, ease: 'power1.in', immediateRender: false, onUpdate: draw, repeat: 2, repeatDelay: .25 }}, {t_inf + .1:.3f});
"""
    js_ = [rev(f"#{sid}-shop", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .15, a, .5),
           count(f"{sid}-ord", 0, 2417, t_cus, 2.6, "Math.round(v).toLocaleString('en-US')", "power1.in"),
           rev(f"#{sid}-l1", {"opacity": 0}, {"opacity": 1}, t_cus + .5, a, .4),
           rev(f"#{sid}-st", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_sto - .3, a, .4),
           rev(f"#{sid}-l2", {"opacity": 0}, {"opacity": 1}, t_inf + .1, a, .4), jsd]
    return html, "\n".join(js_)


def s03c(sid, a, b):
    """a high street, then a browser window sweeps over it; a garage desk where a plan is drawn"""
    shops = [("BOOKS", "#7a3b2e"), ("TRAVEL AGENT", "#2e5a7a"), ("RECORDS", "#5a2e7a"), ("BANK", "#2e6a4a"), ("CLASSIFIEDS", "#7a6a2e")]
    st = "".join(
        f'<div class="shp" id="{sid}-p{i}" style="position:absolute;left:{90 + i * 350}px;top:330px;width:320px;height:380px;transform-origin:50% 100%">'
        f'<div style="height:70px;background:{c};color:#f3ead8;font:800 26px/70px Inter;text-align:center;letter-spacing:.08em">{n}</div>'
        f'<div style="height:310px;background:#2a2620;border:4px solid {c};box-sizing:border-box;position:relative">'
        f'<div style="position:absolute;left:24px;top:30px;width:150px;height:170px;background:linear-gradient(#e8c98a,#b08850);opacity:.85"></div>'
        f'<div style="position:absolute;right:24px;top:80px;width:90px;height:226px;background:#1a1612;border:3px solid #5a5040"></div></div></div>'
        for i, (n, c) in enumerate(shops))
    sweep = (f'<div id="{sid}-sw" style="position:absolute;left:0;top:250px;width:520px;height:520px;background:rgba(160,200,255,.13);border:4px solid #9fc8f0;'
             f'border-radius:8px;box-shadow:0 0 80px rgba(120,180,255,.35)"><div style="height:34px;background:#1084d0;color:#fff;font:bold 18px/34px Liberation Sans;padding:0 12px">'
             f'www.____.com</div></div>')
    street = f'<div id="{sid}-street" class="full">{st}{sweep}<div style="position:absolute;left:0;right:0;top:710px;height:20px;background:#4a4438"></div></div>'
    plan = (f'<svg width="900" height="520" viewBox="0 0 900 520">'
            f'<rect x="0" y="0" width="900" height="520" rx="10" fill="#eef0ea"/>'
            f'<path id="{sid}-w1" pathLength="1" d="M90 400 C 250 380 420 300 560 180 S 760 70 820 60" fill="none" stroke="#1f7a4a" stroke-width="10" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
            f'<path id="{sid}-w2" pathLength="1" d="M790 40 L822 60 L796 92" fill="none" stroke="#1f7a4a" stroke-width="10" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
            f'<text id="{sid}-w3" x="90" y="110" font-family="Liberation Serif" font-style="italic" font-weight="700" font-size="64" fill="#1a2a5a">www.yourstore.com</text>'
            f'<text id="{sid}-w4" x="110" y="470" font-family="Liberation Serif" font-style="italic" font-size="34" fill="#444">sell to everyone, everywhere</text></svg>')
    garage = (f'<div id="{sid}-gar" class="full" style="opacity:0;background:radial-gradient(ellipse 60% 60% at 50% 40%,#3a3020,#14100a)">'
              f'<div style="position:absolute;left:510px;top:170px">{plan}</div>'
              f'<div style="position:absolute;left:0;right:0;top:760px;height:320px;background:#2a2016"></div>'
              f'<div style="position:absolute;left:110px;top:150px" class="kick">THE ENTREPRENEURS</div></div>')
    tag = f'<div id="{sid}-tg" style="position:absolute;left:110px;top:150px;opacity:0" class="kick">EVERY SHOP THAT SELLS INFORMATION OR GOODS</div>'
    html = bg("linear-gradient(180deg,#1a2030 0%,#141824 60%,#0c0f16 100%)") + street + tag + garage + grain(sid, .14) \
        + EF.badge("EXPLAINER", "Illustration · fictional shops and plan", 56, 30)
    t_ind, t_vul, t_ent, t_enor = W("industries", 93.5), W("vulnerable", 95.5), W("entrepreneurs", 98), W("enormous", 100)
    js_ = [f"tl.set('#{sid} .shp', {{ opacity: 0, y: 40 }}, {a:.3f});",
           f"tl.to('#{sid} .shp', {{ opacity: 1, y: 0, duration: .4, stagger: .12, ease: 'power2.out' }}, {t_ind - .2:.3f});",
           rev(f"#{sid}-tg", {"opacity": 0}, {"opacity": 1}, t_ind, a, .4),
           rev(f"#{sid}-sw", {"x": -560}, {"x": 1960}, t_vul - .6, a, 1.9, "power1.inOut"),
           *[rev(f"#{sid}-p{i}", {"rotation": 0, "filter": "saturate(1) brightness(1)"}, {"rotation": (-3, 2, -2, 3, -2)[i], "filter": "saturate(.25) brightness(.55)"},
                 t_vul - .4 + i * .32, a, .35) for i in range(5)],
           rev(f"#{sid}-gar", {"opacity": 0}, {"opacity": 1}, t_ent - .25, a, .5),
           rev(f"#{sid}-w3", {"opacity": 0}, {"opacity": 1}, t_ent + .3, a, .5, "steps(6)"),
           rev(f"#{sid}-w1", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_enor - .3, a, .8, "power1.inOut"),
           rev(f"#{sid}-w2", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_enor + .45, a, .25),
           rev(f"#{sid}-w4", {"opacity": 0}, {"opacity": 1}, t_enor + .6, a, .4)]
    return html, "\n".join(js_)


def s03d(sid, a, b):
    """four late-1990s screens, each doing its job on its word (RECREATION, fictional sites)"""
    W_, H_ = 800, 330
    shop = (f'<div style="padding:14px 18px;font:18px \'Liberation Sans\'"><b style="font-size:24px;color:#800000">ShopRight</b>'
            f'<div style="display:flex;gap:20px;margin-top:12px"><div style="width:120px;height:120px;background:#d8d0c0;border:1px solid #999"></div>'
            f'<div>Desk lamp<br><b>$24.99</b><div id="{sid}-add" style="margin-top:10px;display:inline-block;padding:6px 14px;border:2px outset #ddd;background:#e0e0e0">Add to cart</div></div></div>'
            f'<div style="position:absolute;right:20px;top:14px;font:bold 18px \'Liberation Sans\'">Cart: <span id="{sid}-cart">0</span> item(s)</div></div>')
    ad = (f'<div style="padding:14px 18px;font:16px \'Liberation Serif\'"><b style="font:bold 22px \'Liberation Sans\'">Daily News Online</b>'
          f'<div id="{sid}-ban" style="margin:10px 0;height:70px;background:linear-gradient(90deg,#ffd400,#ff7a00);font:bold 26px/70px \'Liberation Sans\';text-align:center;color:#600">'
          f'<span id="{sid}-ban1">FLY FOR LESS!</span></div>'
          f'<div style="height:10px;background:#ccc;margin:8px 0;width:90%"></div><div style="height:10px;background:#ccc;margin:8px 0;width:70%"></div>'
          f'<div style="font:bold 16px \'Liberation Sans\'">Ad views today: <span id="{sid}-imp">0</span></div></div>')
    bank = (f'<div style="padding:14px 18px;font:18px \'Liberation Sans\'"><b style="font-size:22px;color:#004000">HomeBank Online</b>'
            f'<table style="margin-top:10px;width:100%;font:18px \'Liberation Sans\'"><tr><td>Checking</td><td align="right" id="{sid}-chk">$1,240.00</td></tr>'
            f'<tr><td>Savings</td><td align="right" id="{sid}-sav">$3,100.00</td></tr></table>'
            f'<div style="margin-top:10px">Transfer <b>$200.00</b> to Savings <span id="{sid}-ok" style="color:#008000;font-weight:bold;opacity:0">✓ Done</span></div></div>')
    mail = (f'<div style="padding:14px 18px;font:18px \'Liberation Sans\'"><b style="font-size:22px">Mail</b>'
            f'<div style="margin-top:8px">To: aunt.may@example.net<br>Subject: Photos from the trip</div>'
            f'<div id="{sid}-env" style="position:absolute;left:300px;top:120px;width:90px;height:60px;background:#fff8e0;border:3px solid #806020">'
            f'<div style="width:0;height:0;border-left:42px solid transparent;border-right:42px solid transparent;border-top:32px solid #c0a050;margin:0 auto"></div></div>'
            f'<div id="{sid}-sent" style="margin-top:44px;color:#008000;font-weight:bold;opacity:0">Message sent · delivered in seconds</div></div>')
    pos = [(110, 120), (1010, 120), (110, 500), (1010, 500)]
    names = ["online shopping", "digital advertising", "internet banking", "electronic mail"]
    wins = "".join(win98(t, inner, W_, H_, x, y, f"{sid}-w{i}") for i, ((x, y), t, inner) in
                   enumerate(zip(pos, ["ShopRight - Browser", "Daily News Online - Browser", "HomeBank - Browser", "Mail"], [shop, ad, bank, mail])))
    labs = "".join(f'<div id="{sid}-n{i}" style="position:absolute;left:{x}px;top:{y + H_ + 6}px;font:800 26px Inter;color:{GOLD};letter-spacing:.06em">{n.upper()}</div>'
                   for i, ((x, y), n) in enumerate(zip(pos, names)))
    html = bg("radial-gradient(ellipse 85% 85% at 50% 45%,#16203a,#080c14)") + wins + labs + grain(sid, .12) \
        + EF.badge("RECREATION", "Fictional 1990s sites", 56, 30)
    ts = [W("shopping", 102.8), W("advertising", 104.2), W("banking", 105.9), W("communication", 107.5)]
    js_ = []
    for i, t in enumerate(ts):
        js_.append(rev(f"#{sid}-w{i}, #{sid}-n{i}", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t - .35, a, .35, "power3.out"))
    js_ += [rev(f"#{sid}-add", {"backgroundColor": "#e0e0e0"}, {"backgroundColor": "#ffe060"}, ts[0] + .4, a, .1),
            count(f"{sid}-cart", 0, 1, ts[0] + .55, .05, "Math.round(v)"),
            f"tl.set('#{sid}-ban1', {{ textContent: 'FLY FOR LESS!' }}, {a:.3f}); tl.set('#{sid}-ban1', {{ textContent: 'NEW CARS: CLICK HERE' }}, {ts[1] + 1.0:.3f}); tl.set('#{sid}-ban1', {{ textContent: 'BOOKS: 30% OFF' }}, {ts[1] + 2.0:.3f}); tl.set('#{sid}-ban1', {{ textContent: 'FLY FOR LESS!' }}, {ts[1] + 3.0:.3f});",
            count(f"{sid}-imp", 0, 48210, ts[1] + .2, 5.5, "Math.round(v).toLocaleString('en-US')", "none"),
            count(f"{sid}-chk", 1240, 1040, ts[2] + .5, .7, "'$' + v.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})"),
            count(f"{sid}-sav", 3100, 3300, ts[2] + .5, .7, "'$' + v.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})"),
            rev(f"#{sid}-ok", {"opacity": 0}, {"opacity": 1}, ts[2] + 1.25, a, .2),
            rev(f"#{sid}-env", {"x": 0, "y": 0, "scale": 1, "opacity": 1}, {"x": 420, "y": -110, "scale": .3, "opacity": 0}, ts[3] + .5, a, .7, "power2.in"),
            rev(f"#{sid}-sent", {"opacity": 0}, {"opacity": 1}, ts[3] + 1.2, a, .3),
            rev(f"#{sid}-w0, #{sid}-w1, #{sid}-w2, #{sid}-w3", {"scale": 1}, {"scale": .97}, W("economies", 110) - .2, a, .6, "power1.inOut")]
    return html, "\n".join(js_)


DOTCOMS = ["NetVantage", "FiberSpan", "e-Grocer", "PetPlanet", "ClickWave"]


def s03e(sid, a, b):
    """investors' money pours into five fictional .com companies; the flow accelerates (illustrative)"""
    xs = [520 + i * 270 for i in range(5)]
    towers = "".join(
        f'<div style="position:absolute;left:{x - 80}px;top:330px;width:160px;height:480px">'
        f'<div style="position:absolute;left:0;bottom:0;width:160px;height:480px;border:3px solid #3a4a66;border-radius:6px;background:rgba(255,255,255,.02)"></div>'
        f'<div id="{sid}-f{i}" style="position:absolute;left:3px;bottom:3px;width:154px;height:474px;background:linear-gradient(180deg,#f0c464,#b98a2a);border-radius:3px;transform-origin:50% 100%"></div>'
        f'<div style="position:absolute;left:-30px;top:494px;width:220px;text-align:center;font:700 26px Inter;color:{CREAM}">{n}.com</div></div>'
        for i, (x, n) in enumerate(zip(xs, DOTCOMS)))
    coins = "".join(f'<circle class="cn" id="{sid}-c{k}" cx="0" cy="0" r="12" fill="{GOLD}" stroke="#7a5a10" stroke-width="3" opacity="0"/>' for k in range(40))
    svg = f'<svg class="full" viewBox="0 0 1920 1080"><g>{coins}</g></svg>'
    inv = (f'<div style="position:absolute;left:110px;top:400px;width:260px;text-align:center">'
           + "".join(f'<svg width="60" height="80" viewBox="0 0 60 80" style="margin:6px"><circle cx="30" cy="18" r="14" fill="#8a96b0"/><path d="M6 78 C6 46 54 46 54 78Z" fill="#8a96b0"/></svg>' for _ in range(6))
           + f'<div style="font:700 26px Inter;color:{CREAM};margin-top:10px">investors</div></div>')
    meter = (f'<div style="position:absolute;left:520px;top:140px;width:1300px"><div class="kick">MONEY FLOWING IN</div>'
             f'<div style="font:500 24px Inter;color:{MUTED};margin-top:8px">illustrative: five fictional companies</div></div>')
    html = bg("radial-gradient(ellipse 85% 80% at 50% 45%,#17213a,#080c14)") + inv + towers + svg + meter + grain(sid, .12) \
        + EF.badge("EXPLAINER", "Illustration · fictional companies", 56, 30)
    t_inv, t_mon, t_rem = W("investors", 112.5), W("money", 115.9), W("remarkable", 119.3)
    js_ = [*[rev(f"#{sid}-f{i}", {"scaleY": .04}, {"scaleY": .18 + .1 * ((i * 3) % 5) / 4}, t_inv + .2, a, 1.2, "power1.out") for i in range(5)],
           *[mv(f"#{sid}-f{i}", {"scaleY": .7 + .25 * ((i * 2) % 5) / 4}, t_mon + .2, b - t_mon - .4, "power2.in") for i in range(5)]]
    # coins: each flies from the investors to a tower; spacing shrinks toward "remarkable pace"
    t, k = t_mon - .2, 0
    while t < b - .5 and k < 40:
        i = k % 5
        js_.append(f"tl.set('#{sid}-c{k}', {{ attr: {{ cx: 360, cy: {470 + (k * 37) % 160} }}, opacity: 1 }}, {t:.3f});"
                   f" tl.to('#{sid}-c{k}', {{ attr: {{ cx: {xs[i]}, cy: 360 }}, duration: .9, ease: 'power1.in' }}, {t:.3f}); tl.set('#{sid}-c{k}', {{ opacity: 0 }}, {t + .9:.3f});")
        js_.append(f"tl.set('#{sid}-c{k}', {{ opacity: 0 }}, {a:.3f});")
        t += .32 if t < t_rem - .5 else .1
        k += 1
    return html, "\n".join(js_)


# ═══ q04 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
def s04a(sid, a, b):
    """an analyst's 1999 report: the earnings method struck out, a 'potential' method written in (RECREATION)"""
    rows = [("Revenue (1999E)", "$41 million"), ("Net loss (1999E)", "−$58 million"), ("Earnings per share", "−$1.12")]
    tbl = "".join(f'<tr><td style="padding:6px 0">{k}</td><td align="right">{v}</td></tr>' for k, v in rows)
    inner = (f'<div style="padding:44px 56px;color:#1a1a1a;font:24px/1.4 \'Liberation Serif\'">'
             f'<div style="font:bold 18px \'Liberation Sans\';letter-spacing:.2em;color:#555">EQUITY RESEARCH · NOVEMBER 1999 · INITIATING COVERAGE</div>'
             f'<div style="font:bold 52px \'Liberation Serif\';margin-top:10px">e-Grocer Direct (EGRO)</div>'
             f'<div style="font:italic 26px \'Liberation Serif\';color:#444">Groceries to your door, ordered online</div><hr style="border:0;border-top:2px solid #333;margin:18px 0">'
             f'<table style="width:100%;font:26px \'Liberation Serif\'">{tbl}'
             f'<tr id="{sid}-pe"><td style="padding:6px 0"><b>Valuation: price ÷ earnings</b></td><td align="right"><b>not meaningful (no earnings)</b></td></tr></table>'
             f'<svg id="{sid}-x" width="900" height="80" style="position:absolute;left:40px;top:332px;overflow:visible">'
             f'<path id="{sid}-xl" pathLength="1" d="M10 40 C 300 30 600 52 880 34" stroke="#c0261a" stroke-width="7" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1"/></svg>'
             f'<div id="{sid}-pot" style="margin-top:30px;width:0;overflow:hidden;white-space:nowrap;font:italic 700 34px/1.35 \'Liberation Serif\';color:#1a3aa0">'
             f'Value per customer: $1,800<br>× 1.2 million customers by 2001<br><span style="font-size:42px">= $2.2 billion. Target ↑</span></div></div>')
    doc = EF._paper(1100, 820, inner, "#f6f2e6", -1.5, 420, 120, .55)
    note = (f'<div id="{sid}-nt" style="position:absolute;left:110px;top:300px;width:280px;opacity:0"><div class="kick">THE NEW YARDSTICK</div>'
            f'<div style="font:600 28px/1.4 Inter;color:{CREAM};margin-top:10px">not today\'s profit,<br>but tomorrow\'s customers</div></div>')
    html = bg("radial-gradient(ellipse 70% 60% at 50% 40%,#3a3026,#120e0b)") + f'<div id="{sid}-doc" class="layer">{doc}</div>' + note + grain(sid, .16) \
        + EF.badge("RECREATION", "A fictional company and analyst report · illustrative numbers", 56, 30)
    t_pro, t_pot = W("profits", 126.3), W("potential", 130.3)
    js_ = [rev(f"#{sid}-doc", {"y": 60, "opacity": 0, "rotation": 2}, {"y": 0, "opacity": 1, "rotation": 0}, a + .1, a, .6, "power3.out"),
           rev(f"#{sid}-pe", {"backgroundColor": "rgba(255,226,90,0)"}, {"backgroundColor": "rgba(255,226,90,.7)"}, t_pro - .2, a, .3),
           rev(f"#{sid}-xl", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, W("investors", 127.6), a, .5, "power1.in"),
           rev(f"#{sid}-pot", {"width": 0}, {"width": 900}, t_pot - .4, a, 1.0, "none"),
           rev(f"#{sid}-nt", {"opacity": 0, "x": -20}, {"opacity": 1, "x": 0}, t_pot + .2, a, .4)]
    return html, "\n".join(js_)


def s04b(sid, a, b):
    """the company's investor dashboard: visitors, users, share climbing while net income sinks (RECREATION)"""
    def tile(i, x, ttl, idd, val, col, foot):
        return (f'<div id="{sid}-k{i}" style="position:absolute;left:{x}px;top:250px;width:390px;height:330px;background:#101826;border:2px solid #2a3a56;border-radius:14px;padding:26px">'
                f'<div style="font:700 24px Inter;color:{MUTED};letter-spacing:.08em">{ttl}</div>'
                f'<div id="{sid}-{idd}" style="font:800 72px Fraunces;color:{col};margin-top:16px">{val}</div>'
                f'<svg width="330" height="100" viewBox="0 0 330 100" style="margin-top:12px"><path id="{sid}-{idd}s" pathLength="1" d="M0 90 C80 86 150 70 210 50 S300 14 330 6" fill="none" stroke="{col}" stroke-width="5" stroke-dasharray="1 1" stroke-dashoffset="1"/></svg>'
                f'<div style="font:500 22px Inter;color:#7d879c">{foot}</div></div>')
    tiles = (tile(0, 110, "WEBSITE VISITORS / MONTH", "vis", "0.4M", GREEN, "▲ every month")
             + tile(1, 530, "REGISTERED USERS", "usr", "120,000", GREEN, "▲ every month")
             + tile(2, 950, "SHARE OF ONLINE GROCERY", "shr", "8%", GREEN, "▲ the market leader?"))
    ni = (f'<div id="{sid}-ni" style="position:absolute;left:1370px;top:250px;width:440px;height:330px;background:#1c1012;border:3px solid {CORAL};border-radius:14px;padding:26px;opacity:0">'
          f'<div style="font:700 24px Inter;color:#e0a090;letter-spacing:.08em">NET INCOME, YEAR TO DATE</div>'
          f'<div id="{sid}-niv" style="font:800 72px Fraunces;color:{CORAL};margin-top:16px">−$4M</div>'
          f'<svg width="380" height="100" viewBox="0 0 380 100" style="margin-top:12px"><path id="{sid}-nis" pathLength="1" d="M0 10 C90 16 170 34 240 56 S340 88 380 96" fill="none" stroke="{CORAL}" stroke-width="5" stroke-dasharray="1 1" stroke-dashoffset="1"/></svg>'
          f'<div style="font:500 22px Inter;color:#c08070">▼ losing money</div></div>')
    title = head("WHAT INVESTORS WATCHED", "e-Grocer Direct · investor dashboard, 1999", 110, 96, 1600, 52)
    html = bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + title + tiles + ni + grain(sid, .12) \
        + EF.badge("RECREATION", "Fictional company · illustrative figures", 56, 30)
    t_vis, t_usr, t_shr, t_los = W("website", 131.5), W("user", 133.1), W("market", 133.9), W("losing", 139.2)
    js_ = []
    for i, (t, idd, v0, v1, fmt) in enumerate([(t_vis, "vis", .4, 3.1, "v.toFixed(1) + 'M'"), (t_usr, "usr", 120000, 870000, "Math.round(v).toLocaleString('en-US')"),
                                               (t_shr, "shr", 8, 31, "Math.round(v) + '%'")]):
        js_ += [rev(f"#{sid}-k{i}", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t - .3, a, .35),
                count(f"{sid}-{idd}", v0, v1, t, b - t - .5, fmt, "power1.in"),
                rev(f"#{sid}-{idd}s", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t, a, b - t - .5, "power1.in")]
    js_ += [rev(f"#{sid}-ni", {"opacity": 0, "x": 30}, {"opacity": 1, "x": 0}, t_los - .55, a, .4),
            count(f"{sid}-niv", -4, -58, t_los - .3, b - t_los, "'−$' + Math.round(-v) + 'M'", "power1.in"),
            rev(f"#{sid}-nis", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_los - .3, a, b - t_los, "power1.in")]
    return html, "\n".join(js_)


def s04c(sid, a, b):
    """the plan board: PROFIT is peeled off and moved right, again; EXPAND notes multiply (illustrative)"""
    yrs = [1999, 2000, 2001, 2002, 2003]
    X0, DX = 160, 380
    axis = "".join(f'<div style="position:absolute;left:{X0 + i * DX}px;top:330px;width:2px;height:440px;background:#b8b0a0"></div>'
                   f'<div style="position:absolute;left:{X0 + i * DX - 60}px;top:780px;width:120px;text-align:center;font:700 30px Inter;color:#4a4438">{y}</div>' for i, y in enumerate(yrs))
    note = lambda idd, x, y, txt, col, rot: (f'<div id="{sid}-{idd}" style="position:absolute;left:{x}px;top:{y}px;width:220px;height:130px;background:{col};'
                                             f'box-shadow:0 8px 16px rgba(0,0,0,.25);transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;font:800 28px/1.1 \'Liberation Sans\';text-align:center;color:#2a2418">{txt}</div>')
    profit = note("pf", X0 + 1 * DX + 40, 360, "PROFIT", "#9fe0a8", -2)
    exp = [("NEW CITIES", 60, 520, 2), ("TV ADS", 300, 610, -3), ("WAREHOUSES", 110, 660, 1), ("HIRE 400", 420, 470, 3), ("FREE DELIVERY", 640, 560, -2), ("NEW CITIES", 820, 650, 2)]
    expn = "".join(note(f"e{i}", x + X0 - 80, y, t, "#ffd86a", r) for i, (t, x, y, r) in enumerate(exp))
    board = (f'<div id="{sid}-bd" style="position:absolute;left:60px;top:200px;width:1800px;height:640px;background:#f3f1ea;border:14px solid #8a7a60;border-radius:8px;overflow:hidden">'
             f'<div style="position:absolute;inset:0;transform:translate(-60px,-200px)">{axis}{profit}{expn}</div></div>')
    title = f'<div style="position:absolute;left:110px;top:80px"><div class="kick">THE PLAN</div><div class="ttl" style="font-size:52px">Grow first. Profit… later.</div></div>'
    html = bg("radial-gradient(ellipse 70% 60% at 50% 40%,#2e2a22,#100e0a)") + title + board + grain(sid, .14) \
        + EF.badge("EXPLAINER", "Illustration · a fictional company's plan", 56, 30)
    t_lat, t_exp = W("later", 144), W("expansion", 146.8)
    pfx = [X0 + 1 * DX + 40, X0 + 2 * DX + 40, X0 + 3 * DX + 40, X0 + 4 * DX + 40]
    js_ = [rev(f"#{sid}-pf", {"x": 0, "rotation": -2}, {"x": pfx[1] - pfx[0], "rotation": 3}, W("profitability", 142.5) - .2, a, .5, "back.inOut(1.4)"),
           f"tl.fromTo('#{sid}-pf', {{ x: {pfx[1] - pfx[0]} }}, {{ x: {pfx[2] - pfx[0]}, rotation: -3, duration: .5, ease: 'back.inOut(1.4)', immediateRender: false }}, {t_lat - .15:.3f});",
           f"tl.fromTo('#{sid}-pf', {{ x: {pfx[2] - pfx[0]} }}, {{ x: {pfx[3] - pfx[0] + 200}, rotation: 4, duration: .6, ease: 'back.inOut(1.4)', immediateRender: false }}, {t_exp + .4:.3f});",
           f"tl.set('#{sid} [id^={sid}-e]', {{ scale: 0 }}, {a:.3f});",
           f"tl.to('#{sid} [id^={sid}-e]', {{ scale: 1, duration: .25, stagger: .16, ease: 'back.out(2.5)' }}, {t_exp - .6:.3f});"]
    return html, "\n".join(js_)


def coin_svg(c, r=26):
    return (f'<svg width="{2 * r}" height="{2 * r}" viewBox="0 0 52 52"><circle cx="26" cy="26" r="23" fill="{c}" stroke="rgba(0,0,0,.35)" stroke-width="3"/>'
            f'<text x="26" y="34" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="rgba(0,0,0,.45)">$</text></svg>')


def s04d(sid, a, b):
    """one order followed through: the customer pays $20; the goods, the warehouse and the delivery cost $25"""
    box = (f'<div id="{sid}-box" style="position:absolute;left:250px;top:630px;width:120px;height:100px;background:#c9a35a;border:4px solid #7a5a20;border-radius:6px">'
           f'<div style="position:absolute;left:52px;top:0;width:14px;height:100%;background:#e0c080"></div></div>')
    path = (f'<div style="position:absolute;left:180px;top:750px;width:1560px;height:8px;background:#2a3446;border-radius:4px"></div>'
            + "".join(f'<div id="{sid}-st{i}" style="position:absolute;left:{560 + i * 380}px;top:530px;width:300px;text-align:center">'
                      f'<div style="font:700 28px Inter;color:{CREAM}">{n}</div>'
                      f'<div style="font:800 54px Fraunces;color:{CORAL};margin-top:6px">−${v}</div></div>' for i, (n, v) in enumerate(COST_PARTS)))
    cust = (f'<div style="position:absolute;left:150px;top:300px;width:340px;text-align:center"><div style="font:700 28px Inter;color:{CREAM}">the customer pays</div>'
            f'<div id="{sid}-pay" style="font:800 84px Fraunces;color:{GREEN}">+${PRICE}</div></div>')
    led = (f'<div id="{sid}-led" style="position:absolute;left:1220px;top:130px;width:560px;padding:26px 30px;background:#101826;border:2px solid #2a3a56;border-radius:14px">'
           f'<div style="font:700 24px Inter;color:{MUTED};letter-spacing:.1em">EACH ORDER</div>'
           f'<div style="display:flex;justify-content:space-between;font:700 34px Inter;color:{CREAM};margin-top:10px"><span>price</span><span style="color:{GREEN}">${PRICE}</span></div>'
           f'<div style="display:flex;justify-content:space-between;font:700 34px Inter;color:{CREAM}"><span>cost to deliver</span><span id="{sid}-cst" style="color:{CORAL}">$0</span></div>'
           f'<div style="border-top:3px solid #55607a;margin:10px 0"></div>'
           f'<div style="display:flex;justify-content:space-between;font:800 44px Fraunces;color:{CREAM}"><span>per order</span><span id="{sid}-net" style="color:{GREEN}">+$20</span></div></div>')
    html = bg("radial-gradient(ellipse 85% 80% at 50% 45%,#16203a,#070a12)") + cust + path + box + led + grain(sid, .12) \
        + EF.badge("EXPLAINER", "The narration's example · the cost breakdown is illustrative", 56, 30)
    t_ord, t20, t25, t_del = W("order", 152.5), W("$20", 153.8), W("$25", 155.3), W("deliver", 157)
    stops = [560 + i * 380 + 150 - 60 for i in range(3)]
    js_ = [rev(f"#{sid}-box", {"opacity": 0, "scale": .5}, {"opacity": 1, "scale": 1}, t_ord - .3, a, .35, "back.out(2)"),
           rev(f"#{sid}-pay", {"opacity": 0, "y": -20}, {"opacity": 1, "y": 0}, t20 - .1, a, .35),
           rev(f"#{sid}-led", {"opacity": 0}, {"opacity": 1}, t20, a, .4)]
    t, run = t25 - .5, 0
    for i, x in enumerate(stops):
        js_.append(f"tl.set('#{sid}-box', {{ x: {0 if i == 0 else stops[i - 1] - 250} }}, {a:.3f});" if i == 0 else "")
        js_.append(f"tl.to('#{sid}-box', {{ x: {x - 250}, duration: .45, ease: 'power2.inOut' }}, {t:.3f});")
        js_.append(rev(f"#{sid}-st{i}", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t + .4, a, .3))
        js_.append(count(f"{sid}-cst", run, run + COST_PARTS[i][1], t + .4, .3, "'$' + Math.round(v)"))
        js_.append(count(f"{sid}-net", PRICE - run, PRICE - run - COST_PARTS[i][1], t + .4, .3, "(v < 0 ? '−$' : '+$') + Math.abs(Math.round(v))"))
        run += COST_PARTS[i][1]
        t += .62
    js_.append(f"tl.set('#{sid}-net', {{ color: '{CORAL}' }}, {t:.3f});")
    js_.append(rev(f"#{sid}-net", {"scale": 1}, {"scale": 1.25}, t_del, a, .25, "back.out(3)"))
    js_.append(f"tl.to('#{sid}-box', {{ x: 1600, opacity: 0, duration: .6, ease: 'power2.in' }}, {t_del + .3:.3f});")
    return html, "\n".join(x for x in js_ if x)


def s04e(sid, a, b):
    """the cash pile shrinks $5 with every order; the investor's question (illustrative)"""
    N = 30
    coins = "".join(f'<div class="cpc" id="{sid}-c{i}" style="position:absolute;left:{820 + (i % 6) * 58}px;top:{720 - (i // 6) * 22 - (i % 6) * 0}px">{coin_svg(GOLD, 28)}</div>' for i in range(N))
    orders = (f'<div style="position:absolute;left:150px;top:330px;width:500px"><div style="font:700 26px Inter;color:{MUTED};letter-spacing:.1em">ORDERS</div>'
              f'<div id="{sid}-n" style="font:800 110px Fraunces;color:{CREAM}">0</div>'
              f'<div style="font:600 28px Inter;color:{CORAL}">each one: −$5</div></div>')
    cash = (f'<div style="position:absolute;left:820px;top:330px;width:400px"><div style="font:700 26px Inter;color:{MUTED};letter-spacing:.1em">CASH IN THE BANK</div>'
            f'<div id="{sid}-cash" style="font:800 80px Fraunces;color:{GOLD}">$150,000</div></div>')
    q = (f'<div id="{sid}-q" style="position:absolute;left:1340px;top:420px;width:470px;padding:26px 30px;background:#f3ead8;color:#1a1a1a;border-radius:6px;'
         f'transform:rotate(2deg);box-shadow:0 12px 30px rgba(0,0,0,.4);font:italic 34px/1.35 \'Liberation Serif\';opacity:0">'
         f'"When does the money run out?"<div style="font:500 20px Inter;font-style:normal;color:#555;margin-top:10px">— any normal investor</div></div>')
    html = bg("radial-gradient(ellipse 85% 80% at 45% 45%,#16203a,#070a12)") + orders + cash + coins + q + grain(sid, .12) \
        + EF.badge("EXPLAINER", "Illustration · fictional figures", 56, 30)
    t_q, t_sur = W("question", 160.9), W("survive", 163)
    js_ = [count(f"{sid}-n", 0, 30000, a + .3, b - a - .6, "Math.round(v).toLocaleString('en-US')", "none"),
           count(f"{sid}-cash", 150000, 0, a + .3, b - a - .6, "'$' + Math.round(v).toLocaleString('en-US')", "none"),
           f"tl.set('#{sid} .cpc', {{ opacity: 1, y: 0 }}, {a:.3f});",
           f"tl.to('#{sid} .cpc', {{ opacity: 0, y: -40, duration: .2, stagger: {{ each: {(b - a - .6) / N:.3f}, from: 'end' }} }}, {a + .3:.3f});",
           rev(f"#{sid}-q", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_q - .3, a, .4),
           rev(f"#{sid}-cash", {"color": GOLD}, {"color": CORAL}, t_sur - .5, a, .3)]
    return html, "\n".join(js_)


def s04f(sid, a, b):
    """the boom's loop: expansion → orders → bigger losses; investors put in more; the valuation rises anyway"""
    stages = [(10_000, 50, 50), (100_000, 500, 400), (1_000_000, 5_000, 2_000)]   # orders, losses $k, valuation $M (illustrative)
    for o, l, _v in stages:
        assert o * (COST - PRICE) == l * 1000
    BASE, UP, DN = 560, 270, 240             # baseline; tallest up-bar; deepest down-bar
    cx = [395, 960, 1525]                    # column centres: orders, losses, valuation
    lab = lambda x, y, ttl, idd, col_: (f'<div style="position:absolute;left:{x - 260}px;top:{y}px;width:520px;text-align:center">'
                                        f'<div style="font:700 24px Inter;color:{MUTED};letter-spacing:.1em">{ttl}</div>'
                                        f'<div id="{sid}-{idd}" style="font:800 68px Fraunces;color:{col_};margin-top:2px">0</div></div>')
    bar = lambda x, idd, grad, up: (f'<div id="{sid}-{idd}" style="position:absolute;left:{x - 150}px;top:{BASE - UP if up else BASE + 3}px;width:300px;'
                                    f'height:{UP if up else DN}px;background:{grad};transform-origin:50% {"100%" if up else "0"}"></div>')
    html_bars = (f'<div style="position:absolute;left:160px;top:{BASE}px;width:1600px;height:3px;background:#55607a"></div>'
                 + bar(cx[0], "ob", f"linear-gradient(0deg,#3a6a9a,{BLUE})", True) + bar(cx[1], "lb", f"linear-gradient(180deg,{CORAL},#8a2a1a)", False)
                 + bar(cx[2], "vb", f"linear-gradient(0deg,#b98a2a,{GOLD})", True)
                 + lab(cx[0], BASE + 20, "ORDERS PER YEAR", "o", BLUE) + lab(cx[1], BASE - 130, "LOSSES PER YEAR", "l", CORAL)
                 + lab(cx[2], BASE + 20, "COMPANY VALUATION", "v", GOLD))
    inv = (f'<div id="{sid}-inv" style="position:absolute;left:{cx[2] - 260}px;top:{BASE + 150}px;width:520px;text-align:center;font:700 28px Inter;color:{GOLD};opacity:0">'
           f'+ new money from investors</div>')
    loop_ = (f'<div id="{sid}-lp" style="position:absolute;left:110px;top:150px;width:1700px;font:700 34px Inter;color:{CREAM};opacity:0">'
             f'more orders → bigger losses → <span style="color:{GOLD}">a higher price</span></div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + f'<div style="position:absolute;left:110px;top:96px" class="kick">THE BOOM\'S LOGIC</div>'
            + html_bars + inv + loop_ + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · fictional figures; losses = orders × $5 · bars not to scale", 56, 30))
    t_exp, t_inv, t_val, t_more, t_hp = W("expansion", 166.5), W("investment", 168.8), W("valuation", 171), W("more", 173.3), W("higher", 176.1)
    fmt_o, fmt_l, fmt_v = ("Math.round(v).toLocaleString('en-US')", "v >= 1000 ? '−$' + (v / 1000).toFixed(1) + 'M' : '−$' + Math.round(v) + 'K'",
                           "v >= 1000 ? '$' + (v / 1000).toFixed(1) + 'B' : '$' + Math.round(v) + 'M'")
    ts = [t_exp - .3, t_val - .3, t_hp - .35]
    js_ = [f"tl.set('#{sid}-ob, #{sid}-lb, #{sid}-vb', {{ scaleY: 0 }}, {a:.3f});"]
    prev = (0, 0, 0)
    for k, ((o, l, v), t) in enumerate(zip(stages, ts)):
        f = (k + 1) / 3
        js_ += [count(f"{sid}-o", prev[0], o, t, .9, fmt_o), count(f"{sid}-l", prev[1], l, t + .2, .9, fmt_l), count(f"{sid}-v", prev[2], v, t + .4, .9, fmt_v),
                f"tl.to('#{sid}-ob', {{ scaleY: {f:.3f}, duration: .9, ease: 'power2.out' }}, {t:.3f});",
                f"tl.to('#{sid}-lb', {{ scaleY: {f:.3f}, duration: .9, ease: 'power2.out' }}, {t + .2:.3f});",
                f"tl.to('#{sid}-vb', {{ scaleY: {f:.3f}, duration: .9, ease: 'power2.out' }}, {t + .4:.3f});"]
        prev = (o, l, v)
    js_ += [rev(f"#{sid}-inv", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_inv - .2, a, .4),
            rev(f"#{sid}-lp", {"opacity": 0}, {"opacity": 1}, t_more - .1, a, .5)]
    return html, "\n".join(js_)


def s04g(sid, a, b):
    """cost per order vs the $20 price as the company grows: two possible futures"""
    X0, X1, Y0, Y1 = 260, 1660, 760, 300
    sy = lambda v: Y0 - (v - 10) / 20 * (Y0 - Y1)
    sx = lambda u: X0 + u * (X1 - X0)
    base = f"M{sx(0):.0f},{sy(25):.0f} C{sx(.15):.0f},{sy(25):.0f} {sx(.25):.0f},{sy(24.5):.0f} {sx(.35):.0f},{sy(24):.0f}"
    good = f"M{sx(.35):.0f},{sy(24):.0f} C{sx(.5):.0f},{sy(23):.0f} {sx(.65):.0f},{sy(18):.0f} {sx(1):.0f},{sy(16):.0f}"
    bad = f"M{sx(.35):.0f},{sy(24):.0f} C{sx(.5):.0f},{sy(24.6):.0f} {sx(.7):.0f},{sy(25.2):.0f} {sx(1):.0f},{sy(25):.0f}"
    cross_u = .62
    svg = (f'<svg class="full" viewBox="0 0 1920 1080">'
           f'<rect id="{sid}-pz" x="{X0}" y="{sy(20):.0f}" width="{X1 - X0}" height="{sy(10) - sy(20):.0f}" fill="rgba(63,191,122,.10)"/>'
           f'<line x1="{X0}" x2="{X1}" y1="{sy(20):.0f}" y2="{sy(20):.0f}" stroke="{GREEN}" stroke-width="4" stroke-dasharray="14 10"/>'
           f'<text x="{X1 + 16}" y="{sy(20) + 9:.0f}" class="ax" style="fill:{GREEN}">price $20</text>'
           f'<text x="{X0 + 20}" y="{sy(12):.0f}" font-family="Inter" font-weight="700" font-size="26" fill="#5fbf8a">below the line: profit on each order</text>'
           f'<line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/><line x1="{X0}" x2="{X0}" y1="{Y1 - 20}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
           + "".join(f'<text x="{X0 - 16}" y="{sy(v) + 9:.0f}" text-anchor="end" class="ax">${v}</text>' for v in (10, 15, 20, 25, 30))
           + f'<text x="{X1}" y="{Y0 + 44}" text-anchor="end" class="ax">company size (orders) →</text>'
           f'<path id="{sid}-p0" pathLength="1" d="{base}" fill="none" stroke="{CORAL}" stroke-width="7" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-pe" pathLength="1" d="{good}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-dasharray=".02 .015" opacity=".9"/>'
           f'<path id="{sid}-pg" pathLength="1" d="{good}" fill="none" stroke="{GREEN}" stroke-width="7" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-pb" pathLength="1" d="{bad}" fill="none" stroke="{CORAL}" stroke-width="7" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<circle id="{sid}-x" cx="{sx(cross_u):.0f}" cy="{sy(20):.0f}" r="14" fill="{GREEN}"/></svg>')
    labs = (f'<div id="{sid}-le" style="position:absolute;left:{sx(.66):.0f}px;top:{sy(23.8):.0f}px;font:700 28px Inter;color:{GOLD};opacity:0">the expectation: costs fall with scale</div>'
            f'<div id="{sid}-lg" style="position:absolute;left:{sx(.7):.0f}px;top:{sy(16) + 18:.0f}px;font:700 28px Inter;color:{GREEN};opacity:0">reasonable: it did</div>'
            f'<div id="{sid}-lb" style="position:absolute;left:{sx(.66):.0f}px;top:{sy(25.2) - 60:.0f}px;font:700 28px Inter;color:{CORAL};opacity:0">speculation: it never did</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("COST TO DELIVER ONE ORDER", "Would profits follow?", 110, 80, 1500, 52)
            + svg + labs + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · two hypothetical companies", 56, 30))
    t_exp, t_fol, t_rea, t_spe = W("expectation", 178.3), W("follow", 183.6), W("reasonable", 187), W("speculation", 190.5)
    js_ = [rev(f"#{sid}-p0", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, a + .2, a, 1.2, "power1.inOut"),
           rev(f"#{sid}-pe", {"opacity": 0}, {"opacity": .9}, t_exp + .5, a, .5),
           rev(f"#{sid}-le", {"opacity": 0}, {"opacity": 1}, t_exp + .7, a, .4),
           rev(f"#{sid}-pz", {"opacity": 0}, {"opacity": 1}, t_fol - .3, a, .5),
           rev(f"#{sid}-pg", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_rea - .9, a, 1.2, "power1.inOut"),
           rev(f"#{sid}-x", {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "transformOrigin": "50% 50%"}, t_rea - .2, a, .3, "back.out(3)"),
           rev(f"#{sid}-lg", {"opacity": 0}, {"opacity": 1}, t_rea, a, .4),
           mv(f"#{sid}-le", {"opacity": 0}, t_rea - .3, .3),
           rev(f"#{sid}-pb", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_spe - 1.0, a, 1.2, "power1.inOut"),
           rev(f"#{sid}-lb", {"opacity": 0}, {"opacity": 1}, t_spe, a, .4)]
    return html, "\n".join(js_)


def s04h(sid, a, b):
    """two share prices (the company that did, the company that never did) rising together until they are one line"""
    X0, X1, Y0, Y1 = 260, 1660, 760, 260
    import random
    rnd = random.Random(7)
    pts_a, pts_b, va, vb = [], [], 14.0, 6.0
    for k in range(61):
        va *= 1.03 + rnd.uniform(-.025, .025)
        vb *= 1.03 + rnd.uniform(-.025, .025)
        vb += (va - vb) * (.02 + .16 * min(1, k / 45))   # the speculative one catches up until the two are one path
        pts_a.append(va); pts_b.append(vb)
    vmax = max(pts_a + pts_b) * 1.08
    sx = lambda k: X0 + k / 60 * (X1 - X0)
    sy = lambda v: Y0 - v / vmax * (Y0 - Y1)
    pa = "M" + " L".join(f"{sx(k):.1f},{sy(v):.1f}" for k, v in enumerate(pts_a))
    pb = "M" + " L".join(f"{sx(k):.1f},{sy(v):.1f}" for k, v in enumerate(pts_b))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
           f'<path id="{sid}-a" pathLength="1" d="{pa}" fill="none" stroke="{GREEN}" stroke-width="7" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-b" pathLength="1" d="{pb}" fill="none" stroke="{CORAL}" stroke-width="7" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-c" d="{pa}" fill="none" stroke="{GOLD}" stroke-width="9" opacity="0"/></svg>')
    la = (f'<div id="{sid}-la" style="position:absolute;left:{sx(8):.0f}px;top:{sy(pts_a[8]) - 60:.0f}px;font:700 28px Inter;color:{GREEN}">costs falling</div>'
          f'<div id="{sid}-lb" style="position:absolute;left:{sx(8):.0f}px;top:{sy(pts_b[8]) + 16:.0f}px;font:700 28px Inter;color:{CORAL}">costs never falling</div>'
          f'<div id="{sid}-lc" style="position:absolute;left:{sx(44):.0f}px;top:{sy(pts_a[44]) - 120:.0f}px;font:700 30px Inter;color:{GOLD};opacity:0">which is which?</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("TWO SHARE PRICES", "Rising prices hide the difference", 110, 80, 1500, 52)
            + svg + la + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · two hypothetical companies", 56, 30))
    t_ris, t_dis, t_dif = W("rising", 193.8), W("distinguishing", 195.2), W("difficult", 198)
    js_ = [rev(f"#{sid}-a, #{sid}-b", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, a + .1, a, t_dif - a - .2, "none"),
           rev(f"#{sid}-la, #{sid}-lb", {"opacity": 1, "filter": "blur(0px)"}, {"opacity": .0, "filter": "blur(6px)"}, t_dis, a, 1.4),
           rev(f"#{sid}-c", {"opacity": 0}, {"opacity": 1}, t_dif - .4, a, .5),
           rev(f"#{sid}-lc", {"opacity": 0}, {"opacity": 1}, t_dif - .2, a, .4)]
    _ = t_ris
    return html, "\n".join(js_)


# ═══ q05 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
TICKS = [("NVTG", "+14%"), ("FSPN", "+9%"), ("EGRO", "+22%"), ("PTPL", "+31%"), ("CLKW", "+18%"), ("NVTG", "+6%"), ("FSPN", "+12%"), ("EGRO", "+8%")]


def s05a(sid, a, b):
    """the calendar turns to 2000; the tape races; the enthusiasm gauge climbs to fever (illustrative)"""
    cal = (f'<div style="position:absolute;left:150px;top:220px;width:380px;height:440px;perspective:1400px">'
           f'<div style="position:absolute;inset:0;background:#f3ead8;border-radius:10px;box-shadow:0 20px 40px rgba(0,0,0,.5);text-align:center">'
           f'<div style="height:90px;background:#2a6a4a;color:#fff;font:800 40px/90px Inter;border-radius:10px 10px 0 0">JANUARY</div>'
           f'<div style="font:800 200px/1.1 Fraunces;color:#1a1a1a">1</div><div style="font:800 64px Fraunces;color:#2a6a4a">2000</div></div>'
           f'<div id="{sid}-pg" style="position:absolute;inset:0;background:#efe6d2;border-radius:10px;text-align:center;transform-origin:50% 0;backface-visibility:hidden">'
           f'<div style="height:90px;background:#8a2a1a;color:#fff;font:800 40px/90px Inter;border-radius:10px 10px 0 0">DECEMBER</div>'
           f'<div style="font:800 200px/1.1 Fraunces;color:#1a1a1a">31</div><div style="font:800 64px Fraunces;color:#8a2a1a">1999</div></div></div>')
    items = "".join(f'<span style="margin:0 34px"><b style="color:{CREAM}">{t}.com</b> <span style="color:{GREEN}">▲ {p}</span></span>' for t, p in TICKS * 6)
    tape = (f'<div style="position:absolute;left:0;top:760px;width:1920px;height:84px;background:#05080c;border-top:3px solid #2a3446;border-bottom:3px solid #2a3446;overflow:hidden">'
            f'<div id="{sid}-tp" style="position:absolute;left:0;top:0;white-space:nowrap;font:700 44px/84px \'Liberation Mono\',monospace">{items}</div></div>')
    gauge = (f'<div style="position:absolute;left:760px;top:200px;width:1000px"><div class="kick">INVESTOR ENTHUSIASM</div>'
             f'<div style="position:relative;margin-top:30px;width:1000px;height:90px;border:4px solid #55607a;border-radius:46px;overflow:hidden;background:#0c121c">'
             f'<div id="{sid}-gf" style="position:absolute;left:0;top:0;bottom:0;width:100%;transform-origin:0 50%;background:linear-gradient(90deg,#3a8a5a,#e8b64c 60%,#ff4a2a)"></div></div>'
             f'<div style="display:flex;justify-content:space-between;font:600 26px Inter;color:{MUTED};margin-top:12px"><span>calm</span><span>excited</span>'
             f'<span id="{sid}-fv" style="color:#ff6a4a">FEVER PITCH</span></div></div>')
    html = bg("radial-gradient(ellipse 85% 80% at 50% 45%,#1a1e30,#07090f)") + cal + gauge + tape + grain(sid, .12) \
        + EF.badge("EXPLAINER", "Illustration · fictional tickers; the gauge is a metaphor, not a measure", 56, 30)
    t_y, t_en, t_fev = W("2000", 201.5), W("enthusiasm", 203), W("fever", 206)
    js_ = [rev(f"#{sid}-pg", {"rotationX": 0, "opacity": 1}, {"rotationX": -100, "opacity": 0}, t_y - .25, a, .6, "power2.in"),
           f"tl.fromTo('#{sid}-tp', {{ x: 0 }}, {{ x: -5200, duration: {b - a:.3f}, ease: 'power3.in', immediateRender: false }}, {a:.3f});",
           rev(f"#{sid}-gf", {"scaleX": .12}, {"scaleX": .6}, t_en - .1, a, 1.6, "power1.inOut"),
           f"tl.to('#{sid}-gf', {{ scaleX: 1, duration: .9, ease: 'power2.in' }}, {t_fev - .7:.3f});",
           rev(f"#{sid}-fv", {"opacity": .25, "scale": 1}, {"opacity": 1, "scale": 1.2}, t_fev + .1, a, .3, "back.out(3)")]
    return html, "\n".join(js_)


def s05b(sid, a, b):
    """1999 on the Nasdaq, day by day: 2,192.69 → 4,069.31 (DATA)"""
    X0, X1, Y0, Y1, VM = 260, 1400, 790, 320, 4500
    d, S, sx, sy = nq_path(date(1998, 12, 31), date(1999, 12, 31), X0, X1, Y0, Y1, VM)
    v0, v1 = S[0][1], S[-1][1]
    assert (round(v0, 2), round(v1, 2)) == (2192.69, 4069.31)
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{sy(v):.0f}" y2="{sy(v):.0f}" stroke="#1e2a3e" stroke-width="2"/>'
                   f'<text x="{X0 - 16}" y="{sy(v) + 9:.0f}" text-anchor="end" class="ax">{v:,}</text>' for v in (0, 1000, 2000, 3000, 4000))
    mon = "".join(f'<text x="{sx(date(1999, m, 1)):.0f}" y="{Y0 + 40}" text-anchor="middle" class="ax">{n}</text>'
                  for m, n in ((1, "Jan 1999"), (4, "Apr"), (7, "Jul"), (10, "Oct")))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080">{grid}{mon}'
           f'<line x1="{X0}" x2="{X1}" y1="{sy(v0):.0f}" y2="{sy(v0):.0f}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 10"/>'
           f'<path id="{sid}-ln" pathLength="1" d="{d}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<circle cx="{sx(S[0][0]):.0f}" cy="{sy(v0):.0f}" r="11" fill="{CREAM}"/>'
           f'<g id="{sid}-br"><line x1="{X1 + 40}" x2="{X1 + 40}" y1="{sy(v0):.0f}" y2="{sy(v1):.0f}" stroke="{GREEN}" stroke-width="6"/>'
           f'<path d="M{X1 + 26},{sy(v1) + 18:.0f} L{X1 + 40},{sy(v1):.0f} L{X1 + 54},{sy(v1) + 18:.0f}" fill="none" stroke="{GREEN}" stroke-width="6"/></g>'
           f'<circle id="{sid}-end" cx="{sx(S[-1][0]):.0f}" cy="{sy(v1):.0f}" r="11" fill="{GOLD}"/></svg>')
    labs = (f'<div style="position:absolute;left:{sx(S[0][0]) + 20:.0f}px;top:{sy(v0) + 20:.0f}px;font:600 26px Inter;color:{CREAM}">31 Dec 1998<br><b style="font-size:34px">2,192.69</b></div>'
            f'<div id="{sid}-el" style="position:absolute;left:{X1 - 230}px;top:{sy(v1) - 110:.0f}px;font:600 26px Inter;color:{GOLD};text-align:right;width:220px">31 Dec 1999<br><b style="font-size:34px">4,069.31</b></div>'
            f'<div style="position:absolute;left:{X1 + 80}px;top:{(sy(v0) + sy(v1)) / 2 - 70:.0f}px"><div id="{sid}-pc" style="font:800 96px Fraunces;color:{GREEN}">+0%</div>'
            f'<div style="font:600 26px Inter;color:{CREAM}">in one year</div></div>'
            f'<div id="{sid}-tg" style="position:absolute;left:{X0 + 30}px;top:250px;padding:10px 18px;border:2px solid #3a4a66;border-radius:8px;font:600 26px Inter;color:{CREAM}">'
            f'an index heavily weighted toward <b style="color:{GOLD}">technology</b> stocks</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("THE NASDAQ COMPOSITE", "1999, one trading day at a time", 110, 96, 1500, 48)
            + f'<div class="srcl" style="left:110px;top:196px">Daily closing values · Source: Nasdaq (COMP)</div>'
            + svg + labs + grain(sid, .12) + EF.badge("DATA", "Nasdaq Composite, daily closes", 56, 30))
    t_tec, t_cl, t_86, t_al = W("technology", 210), W("climbed", 212), W("86%", 212.5), W("alone", 215.8)
    js_ = [rev(f"#{sid}-tg", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_tec - .2, a, .4),
           rev(f"#{sid}-ln", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_cl - .3, a, t_al - t_cl + .2, "none"),
           count(f"{sid}-pc", 0, O.GAIN99, t_cl - .3, t_al - t_cl + .2, "'+' + v.toFixed(1) + '%'", "none"),
           rev(f"#{sid}-br", {"opacity": 0}, {"opacity": 1}, t_86 - .1, a, .3),
           rev(f"#{sid}-end, #{sid}-el", {"opacity": 0}, {"opacity": 1}, t_al - .1, a, .3),
           rev(f"#{sid}-pc", {"scale": 1}, {"scale": 1.15}, t_al - .1, a, .3, "back.out(3)")]
    return html, "\n".join(js_)


def tank(sid, level_id, full=True):
    """a company's cash tank with three outflow pipes, a revenue trickle and the investor pipe (illustrative)"""
    X, Y, Wt, Ht = 760, 250, 400, 470
    pipes = ""
    for i, (n, yy) in enumerate([("advertising", 330), ("employees", 470), ("infrastructure", 610)]):
        pipes += (f'<line x1="{X + Wt}" y1="{Y + yy - 250 + 200}" x2="{X + Wt + 330}" y2="{Y + yy - 250 + 200}" stroke="#3a4660" stroke-width="26"/>'
                  f'<line id="{sid}-o{i}" class="flow" x1="{X + Wt}" y1="{Y + yy - 250 + 200}" x2="{X + Wt + 330}" y2="{Y + yy - 250 + 200}" stroke="{CORAL}" stroke-width="12" stroke-dasharray="18 16" opacity="0"/>'
                  f'<text x="{X + Wt + 350}" y="{Y + yy - 250 + 210}" font-family="Inter" font-weight="700" font-size="30" fill="{CREAM}">{n}</text>')
    svg = (f'<svg class="full" viewBox="0 0 1920 1080">'
           f'<line x1="{X + 120}" y1="120" x2="{X + 120}" y2="{Y}" stroke="#3a4660" stroke-width="44"/>'
           f'<line id="{sid}-iv" class="flow" x1="{X + 120}" y1="120" x2="{X + 120}" y2="{Y + 40}" stroke="{GOLD}" stroke-width="28" stroke-dasharray="22 14" opacity="0"/>'
           f'<rect id="{sid}-vl" x="{X + 86}" y="170" width="68" height="20" rx="4" fill="#8a96b0"/>'
           f'<text x="{X + 170}" y="150" font-family="Inter" font-weight="700" font-size="30" fill="{GOLD}">investors\' money</text>'
           f'<line x1="{X - 260}" y1="{Y + 60}" x2="{X}" y2="{Y + 60}" stroke="#3a4660" stroke-width="16"/>'
           f'<line id="{sid}-rv" class="flow" x1="{X - 260}" y1="{Y + 60}" x2="{X + 10}" y2="{Y + 60}" stroke="{GREEN}" stroke-width="6" stroke-dasharray="8 22" opacity="0"/>'
           f'<text x="{X - 260}" y="{Y + 30}" font-family="Inter" font-weight="700" font-size="28" fill="{GREEN}">revenue</text>'
           f'{pipes}</svg>')
    body = (f'<div style="position:absolute;left:{X}px;top:{Y}px;width:{Wt}px;height:{Ht}px;border:5px solid #6a7690;border-top:none;border-radius:0 0 18px 18px;overflow:hidden;background:rgba(255,255,255,.03)">'
            f'<div id="{level_id}" style="position:absolute;left:0;right:0;bottom:0;height:100%;transform-origin:50% 100%;transform:scaleY({1 if full else .6});'
            f'background:linear-gradient(180deg,#f0c464,#a8781e)"></div>'
            f'<div style="position:absolute;left:0;right:0;top:46%;text-align:center;font:800 40px Inter;color:rgba(20,14,4,.75)">CASH</div></div>'
            f'<div style="position:absolute;left:{X}px;top:{Y + Ht + 14}px;width:{Wt}px;text-align:center;font:700 28px Inter;color:{CREAM}">ClickWave.com (fictional)</div>')
    return svg + body


def s05c(sid, a, b):
    """beneath a rising share price: a company spending faster than it earns, kept alive by investors"""
    tk = (f'<div id="{sid}-sp" style="position:absolute;left:1420px;top:110px;width:400px;padding:14px 20px;background:#0c1420;border:2px solid #2a3a56;border-radius:10px">'
          f'<div style="font:700 22px Inter;color:{MUTED};letter-spacing:.1em">CLKW SHARE PRICE</div>'
          f'<div id="{sid}-spv" style="font:800 56px Fraunces;color:{GREEN}">$41</div></div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + tank(sid, f"{sid}-lv", full=False) + tk
            + f'<div id="{sid}-ttl" style="position:absolute;left:110px;top:110px" class="kick">BENEATH THE RISING PRICES</div>'
            + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · a fictional company", 56, 30))
    t_ris, t_str = W("rising", 218), W("struggling", 221)
    t_ad, t_em, t_inf, t_rev, t_inv = W("advertising", 223.5), W("employees", 225), W("infrastructure", 226), W("revenue", 228), W("investors", 232.5)
    js_ = [count(f"{sid}-spv", 41, 118, t_ris - .2, b - t_ris, "'$' + Math.round(v)", "power1.in"),
           rev(f"#{sid}-ttl", {"opacity": 0}, {"opacity": 1}, t_ris - .1, a, .4),
           rev(f"#{sid}-lv", {"scaleY": .6}, {"scaleY": .45}, t_str - .3, a, .6, "power1.inOut")]
    for i, t in enumerate((t_ad, t_em, t_inf)):
        js_ += [rev(f"#{sid}-o{i}", {"opacity": 0}, {"opacity": 1}, t - .2, a, .2),
                loop(f"#{sid}-o{i}", {"strokeDashoffset": 0}, {"strokeDashoffset": -34}, t - .2, b, .3)]
    js_ += [f"tl.to('#{sid}-lv', {{ scaleY: .12, duration: {t_inv - t_ad - .5:.3f}, ease: 'none' }}, {t_ad:.3f});",
            rev(f"#{sid}-rv", {"opacity": 0}, {"opacity": 1}, t_rev - .2, a, .2),
            loop(f"#{sid}-rv", {"strokeDashoffset": 0}, {"strokeDashoffset": 30}, t_rev - .2, b, .5),
            rev(f"#{sid}-vl", {"x": 0}, {"x": -80}, t_inv - .5, a, .3),
            rev(f"#{sid}-iv", {"opacity": 0}, {"opacity": 1}, t_inv - .3, a, .2),
            loop(f"#{sid}-iv", {"strokeDashoffset": 0}, {"strokeDashoffset": 36}, t_inv - .3, b, .25),
            f"tl.to('#{sid}-lv', {{ scaleY: .85, duration: 1.8, ease: 'power2.out' }}, {t_inv:.3f});"]
    return html, "\n".join(js_)


# ═══ q06 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
def s06a(sid, a, b):
    """Nov 1999 → May 2000 on the Nasdaq: up to the 10 March peak, then the turn (DATA)"""
    X0, X1, Y0, Y1, VM = 260, 1660, 790, 330, 5500
    pk = date(2000, 3, 10)
    d1, S1, sx, sy = nq_path(date(1999, 11, 1), pk, X0, X1, Y0, Y1, VM)
    S = [(t, v) for t, v in DAILY if date(1999, 11, 1) <= t <= date(2000, 5, 31)]
    o0, o1 = S[0][0].toordinal(), S[-1][0].toordinal()
    sx = lambda t: X0 + (t.toordinal() - o0) / (o1 - o0) * (X1 - X0)
    up = "M" + " L".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v in S if t <= pk)
    dn = "M" + " L".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v in S if t >= pk)
    vp = NQ["2000-03-10"]
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{sy(v):.0f}" y2="{sy(v):.0f}" stroke="#1e2a3e" stroke-width="2"/>'
                   f'<text x="{X0 - 16}" y="{sy(v) + 9:.0f}" text-anchor="end" class="ax">{v:,}</text>' for v in (0, 1000, 2000, 3000, 4000, 5000))
    mon = "".join(f'<text x="{sx(date(y, m, 1)):.0f}" y="{Y0 + 40}" text-anchor="middle" class="ax">{n}</text>'
                  for y, m, n in ((1999, 11, "Nov 1999"), (2000, 1, "Jan 2000"), (2000, 3, "Mar"), (2000, 5, "May")))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080">{grid}{mon}'
           f'<path id="{sid}-up" pathLength="1" d="{up}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-dn" pathLength="1" d="{dn}" fill="none" stroke="{CORAL}" stroke-width="6" stroke-linejoin="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<circle id="{sid}-pk" cx="{sx(pk):.0f}" cy="{sy(vp):.0f}" r="12" fill="{GOLD}"/></svg>')
    lab = (f'<div id="{sid}-pl" style="position:absolute;left:{sx(pk) + 24:.0f}px;top:{sy(vp) - 76:.0f}px;font:600 26px Inter;color:{GOLD}">10 Mar 2000 · peak<br><b style="font-size:34px">5,048.62</b></div>')
    note = lambda i, x, y, t, r: (f'<div id="{sid}-w{i}" style="position:absolute;left:{x}px;top:{y}px;width:330px;padding:16px 20px;background:#f3ead8;color:#1a1a1a;'
                                  f'transform:rotate({r}deg);box-shadow:0 10px 24px rgba(0,0,0,.45);font:italic 30px/1.3 \'Liberation Serif\'">{t}</div>')
    notes = note(0, 330, 590, "“Is it really worth 200 times sales?”", -3) + note(1, 760, 620, "“When will it ever make a profit?”", 2)
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("THE NASDAQ COMPOSITE", "Confidence turns", 110, 96, 1500, 48)
            + f'<div class="srcl" style="left:110px;top:196px">Daily closing values · Source: Nasdaq (COMP) · the notes are illustrative</div>'
            + svg + lab + notes + grain(sid, .12) + EF.badge("DATA", "Nasdaq Composite, daily closes", 56, 30))
    t_con, t_val, t_pro, t_fal = W("confidence", 236.2), W("valuations", 241.9), W("profitability", 243.4), W("falling", 246.3)
    js_ = [rev(f"#{sid}-up", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, a + .1, a, t_con - a + .6, "power1.in"),
           rev(f"#{sid}-pk, #{sid}-pl", {"opacity": 0, "scale": .6}, {"opacity": 1, "scale": 1}, t_con + .7, a, .3, "back.out(2)"),
           rev(f"#{sid}-w0", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_val - .3, a, .35, "back.out(1.6)"),
           rev(f"#{sid}-w1", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_pro - .3, a, .35, "back.out(1.6)"),
           rev(f"#{sid}-dn", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_fal - .9, a, 1.4, "power1.in")]
    return html, "\n".join(js_)


def s06b(sid, a, b):
    """the investor pipe closes; the cash runs out; the company stops (illustrative)"""
    rw = (f'<div style="position:absolute;left:110px;top:430px;width:400px"><div style="font:700 24px Inter;color:{MUTED};letter-spacing:.1em">MONTHS OF CASH LEFT</div>'
          f'<div id="{sid}-rw" style="font:800 120px Fraunces;color:{GOLD}">18</div></div>')
    stop = (f'<div id="{sid}-st" style="position:absolute;left:760px;top:520px;width:400px;text-align:center;font:800 54px Inter;color:{CORAL};opacity:0;letter-spacing:.1em">OUT OF CASH</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + tank(sid, f"{sid}-lv", full=True) + rw + stop
            + f'<div style="position:absolute;left:110px;top:110px" class="kick">WHEN THE INVESTOR MONEY STOPS</div>'
            + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · a fictional company", 56, 30))
    t_ext, t_dec, t_exi, t_fre, t_ope = W("external", 249.4), W("declining", 251.4), W("existential", 254), W("fresh", 256.2), W("operations", 259.4)
    js_ = [f"tl.set('#{sid} .flow', {{ opacity: 1 }}, {a:.3f}); tl.set('#{sid}-lv', {{ scaleY: .85 }}, {a:.3f});",
           loop(f"#{sid}-iv", {"strokeDashoffset": 0}, {"strokeDashoffset": 36}, a, t_dec + .5, .25),
           *[loop(f"#{sid}-o{i}", {"strokeDashoffset": 0}, {"strokeDashoffset": -34}, a, t_ope, .3) for i in range(3)],
           loop(f"#{sid}-rv", {"strokeDashoffset": 0}, {"strokeDashoffset": 30}, a, b, .5),
           rev(f"#{sid}-iv", {"opacity": 1}, {"opacity": 1}, t_ext - .2, a, .01),
           rev(f"#{sid}-vl", {"x": -80}, {"x": 0}, t_dec, a, .5, "power2.inOut"),
           rev(f"#{sid}-iv", {"opacity": 1}, {"opacity": 0}, t_dec + .4, a, .3),
           f"tl.to('#{sid}-lv', {{ scaleY: 0, duration: {t_ope - t_dec - .2:.3f}, ease: 'power1.in' }}, {t_dec + .2:.3f});",
           count(f"{sid}-rw", 18, 0, t_dec + .2, t_ope - t_dec - .2, "Math.ceil(v)", "power1.in"),
           rev(f"#{sid}-rw", {"color": GOLD}, {"color": CORAL}, t_exi - .2, a, .3),
           *[rev(f"#{sid}-o{i}", {"opacity": 1}, {"opacity": 0}, t_ope - .4 + i * .15, a, .25) for i in range(3)],
           rev(f"#{sid}-st", {"opacity": 0, "scale": .8}, {"opacity": 1, "scale": 1}, t_ope, a, .3, "back.out(2)")]
    _ = t_fre
    return html, "\n".join(js_)


def s06c(sid, a, b):
    """three consequences: an office goes dark; staff leave with their boxes; savings drain away (illustrative)"""
    win = "".join(f'<rect class="win" x="{40 + c * 62}" y="{60 + r * 70}" width="40" height="44" fill="#ffd27a"/>' for r in range(6) for c in range(6))
    office = (f'<svg width="440" height="520" viewBox="0 0 440 520"><rect x="20" y="30" width="400" height="490" fill="#1c2433" stroke="#3a4660" stroke-width="4"/>{win}'
              f'<g id="{sid}-cl" transform="translate(140,450)"><rect width="160" height="54" fill="#f3ead8" stroke="#8a2a1a" stroke-width="4"/>'
              f'<text x="80" y="38" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" fill="#8a2a1a">CLOSED</text></g></svg>')
    person = lambda i: (f'<g class="pp" id="{sid}-pp{i}" transform="translate({30 + i * 120},300)"><circle cx="30" cy="0" r="22" fill="#9aa4b8"/>'
                        f'<path d="M4 120 C4 50 56 50 56 120Z" fill="#9aa4b8"/><rect x="-6" y="56" width="72" height="46" fill="#c9a35a" stroke="#7a5a20" stroke-width="3"/>'
                        f'<rect x="56" y="120" width="10" height="70" fill="#9aa4b8"/><rect x="0" y="120" width="10" height="70" fill="#9aa4b8"/></g>')
    staff = (f'<svg width="440" height="520" viewBox="0 0 440 520"><rect x="0" y="80" width="120" height="420" fill="#2a3446"/>'
             f'<rect x="10" y="300" width="100" height="200" fill="#121a26"/>{"".join(person(i) for i in range(3))}'
             f'<line x1="0" y1="500" x2="440" y2="500" stroke="#55607a" stroke-width="4"/></svg>')
    stmt = (f'<div style="width:440px;height:520px;background:#f3ead8;color:#1a1a1a;padding:30px;box-sizing:border-box;font:24px \'Liberation Serif\'">'
            f'<div style="font:bold 18px \'Liberation Sans\';letter-spacing:.14em;color:#555">BROKERAGE STATEMENT</div>'
            f'<div style="margin-top:20px">NVTG · FSPN · EGRO · CLKW</div><div style="margin-top:30px;font:bold 20px \'Liberation Sans\';color:#555">ACCOUNT VALUE</div>'
            f'<div id="{sid}-sv" style="font:800 64px Fraunces">$48,200</div>'
            f'<div id="{sid}-sd" style="margin-top:20px;font:bold 30px \'Liberation Sans\';color:#a02010;opacity:0">▼ savings gone</div></div>')
    cols = [(office, "companies shut down", "shut"), (staff, "employees lose their jobs", "emp"), (stmt, "investors' savings evaporate", "sav")]
    panels = "".join(f'<div id="{sid}-c{i}" style="position:absolute;left:{110 + i * 590}px;top:180px;width:440px">{h}'
                     f'<div style="margin-top:18px;font:700 30px Inter;color:{CREAM};text-align:center">{t}</div></div>' for i, (h, t, _) in enumerate(cols))
    html = bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + panels + grain(sid, .12) \
        + EF.badge("EXPLAINER", "Illustration · fictional company, staff and account", 56, 30)
    t_sh, t_em, t_sa, t_ev = W("shutting", 261.6), W("employees", 263.2), W("savings", 266.3), W("evaporate", 266.8)
    js_ = [rev(f"#{sid}-c0", {"opacity": 0}, {"opacity": 1}, a + .1, a, .3),
           f"tl.set('#{sid} .win', {{ opacity: 1 }}, {a:.3f}); tl.to('#{sid} .win', {{ opacity: .08, duration: .05, stagger: {{ each: .035, from: 'random' }} }}, {t_sh - .3:.3f});",
           rev(f"#{sid}-cl", {"opacity": 0}, {"opacity": 1}, t_sh + .4, a, .2),
           rev(f"#{sid}-c1", {"opacity": 0}, {"opacity": 1}, t_em - .4, a, .3),
           f"tl.set('#{sid} .pp', {{ x: 0 }}, {a:.3f}); tl.to('#{sid} .pp', {{ x: 300, duration: 2.6, stagger: .35, ease: 'none' }}, {t_em - .2:.3f});",
           rev(f"#{sid}-c2", {"opacity": 0}, {"opacity": 1}, t_sa - .9, a, .3),
           count(f"{sid}-sv", 48200, 6100, t_sa - .3, 1.3, "'$' + Math.round(v).toLocaleString('en-US')", "power2.in"),
           rev(f"#{sid}-sv", {"opacity": 1, "filter": "blur(0px)", "y": 0}, {"opacity": .35, "filter": "blur(3px)", "y": -12}, t_ev + .1, a, .7),
           rev(f"#{sid}-sd", {"opacity": 0}, {"opacity": 1}, t_ev + .2, a, .3)]
    return html, "\n".join(js_)


def s06d(sid, a, b):
    """the drawdown: how far the index stood below its 10 March 2000 close, every day to the October 2002 bottom (DATA)"""
    X0, X1, Y0, Y1 = 260, 1460, 300, 790          # Y0 = 0 %, Y1 = −100 %
    pk, lo = date(2000, 3, 10), date(2002, 10, 9)
    vp = NQ["2000-03-10"]
    S = [(t, v / vp - 1) for t, v in DAILY if pk <= t <= lo]
    o0, o1 = S[0][0].toordinal(), S[-1][0].toordinal()
    sx = lambda t: X0 + (t.toordinal() - o0) / (o1 - o0) * (X1 - X0)
    sy = lambda f: Y0 - f * (Y1 - Y0)
    ln = "M" + " L".join(f"{sx(t):.1f},{sy(f):.1f}" for t, f in S)
    area = ln + f" L{X1},{Y0} L{X0},{Y0} Z"
    assert round(S[-1][1] * 100, 1) == -77.9
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{sy(-p / 100):.0f}" y2="{sy(-p / 100):.0f}" stroke="#1e2a3e" stroke-width="2"/>'
                   f'<text x="{X0 - 16}" y="{sy(-p / 100) + 9:.0f}" text-anchor="end" class="ax">{"−" if p else ""}{p}%</text>' for p in (0, 25, 50, 75, 100))
    yrs = "".join(f'<text x="{sx(date(y, 1, 1)):.0f}" y="{Y1 + 44}" text-anchor="middle" class="ax">{y}</text>' for y in (2001, 2002))
    svg = (f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">{grid}{yrs}'
           f'<line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="{GOLD}" stroke-width="4"/></svg>'
           f'<div id="{sid}-clip" style="position:absolute;left:0;top:0;width:{X0}px;height:1080px;overflow:hidden">'
           f'<svg width="1920" height="1080" viewBox="0 0 1920 1080"><path d="{area}" fill="rgba(255,122,92,.28)"/>'
           f'<path d="{ln}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-linejoin="round"/></svg></div>'
           f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">'
           f'<g id="{sid}-bk" opacity="0"><line x1="{X1 + 30}" x2="{X1 + 30}" y1="{Y0}" y2="{sy(S[-1][1]):.0f}" stroke="{CORAL}" stroke-width="6"/>'
           f'<path d="M{X1 + 16},{sy(S[-1][1]) - 18:.0f} L{X1 + 30},{sy(S[-1][1]):.0f} L{X1 + 44},{sy(S[-1][1]) - 18:.0f}" fill="none" stroke="{CORAL}" stroke-width="6"/></g></svg>')
    labs = (f'<div style="position:absolute;left:{X0 + 10}px;top:{Y0 - 50}px;font:600 26px Inter;color:{GOLD}">10 Mar 2000 · the peak (5,048.62)</div>'
            f'<div id="{sid}-dt" style="position:absolute;left:{X0}px;top:{Y1 + 70}px;font:700 30px \'Liberation Mono\',monospace;color:{CREAM}"></div>'
            f'<div id="{sid}-pc" style="position:absolute;left:{X1 + 60}px;top:{sy(S[-1][1]) - 70:.0f}px;font:800 96px Fraunces;color:{CORAL};opacity:0">−77.9%</div>'
            f'<div id="{sid}-lo" style="position:absolute;left:{X1 + 64}px;top:{sy(S[-1][1]) + 40:.0f}px;font:600 26px Inter;color:{CREAM};opacity:0">9 Oct 2002<br>1,114.11</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("BELOW THE PEAK", "How far the Nasdaq stood below its March 2000 high", 110, 96, 1600, 46)
            + f'<div class="srcl" style="left:110px;top:196px">Daily closing values · Source: Nasdaq (COMP) · close to close, 10 Mar 2000 → 9 Oct 2002</div>'
            + svg + labs + grain(sid, .12) + EF.badge("DATA", "Nasdaq Composite, daily closes", 56, 30))
    t_pk, t_bot, t_02, t_78 = W("peak", 268.5), W("bottom", 272), W("2002", 272.5), W("78%", 276)
    dates = [t.strftime("%-d %b %Y") for t, _ in S]
    dur = t_02 + .4 - (t_pk + .3)
    js_ = [f"tl.set('#{sid}-clip', {{ width: {X0} }}, {a:.3f});",
           f"tl.fromTo('#{sid}-clip', {{ width: {X0} }}, {{ width: {X1 + 6}, duration: {dur:.3f}, ease: 'none', immediateRender: false }}, {t_pk + .3:.3f});",
           f"(() => {{ const D = {js(dates)}, el = document.getElementById('{sid}-dt'), o = {{ i: 0 }}; el.textContent = D[0];"
           f" tl.fromTo(o, {{ i: 0 }}, {{ i: D.length - 1, duration: {dur:.3f}, ease: 'none', immediateRender: false, onUpdate: () => el.textContent = D[Math.round(o.i)] }}, {t_pk + .3:.3f}); }})();",
           rev(f"#{sid}-lo", {"opacity": 0}, {"opacity": 1}, t_bot + .2, a, .4),
           rev(f"#{sid}-bk", {"opacity": 0}, {"opacity": 1}, t_78 - .4, a, .3),
           rev(f"#{sid}-pc", {"opacity": 0, "scale": .7}, {"opacity": 1, "scale": 1}, t_78 - .1, a, .35, "back.out(2)")]
    return html, "\n".join(js_)


def s06e(sid, a, b):
    """$10,000 as 100 notes, carried along the index's real path: about $2,200 is left (illustration)"""
    pk, lo = date(2000, 3, 10), date(2002, 10, 9)
    vp = NQ["2000-03-10"]
    S = [(t, v) for t, v in DAILY if pk <= t <= lo][::3]
    if S[-1][0] != lo:
        S.append((lo, NQ["2002-10-09"]))
    X0, X1, Y0, Y1 = 1180, 1800, 760, 330
    sx = lambda k: X0 + k / (len(S) - 1) * (X1 - X0)
    sy = lambda v: Y0 - v / 5500 * (Y0 - Y1)
    ln = "M" + " L".join(f"{sx(k):.1f},{sy(v):.1f}" for k, (_, v) in enumerate(S))
    notes = "".join(f'<div class="nt" id="{sid}-n{i}" style="position:absolute;left:{110 + (i % 10) * 98}px;top:{230 + (i // 10) * 46}px;width:88px;height:38px;'
                    f'background:linear-gradient(135deg,#cfe3c0,#8fb07a);border:2px solid #4a6a3a;border-radius:3px;font:800 20px/36px Inter;color:#2a4a2a;text-align:center">$100</div>'
                    for i in range(100))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
           f'<path id="{sid}-ln" pathLength="1" d="{ln}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<circle id="{sid}-mk" cx="{sx(0):.1f}" cy="{sy(S[0][1]):.1f}" r="11" fill="{CREAM}"/></svg>')
    labs = (f'<div style="position:absolute;left:{X0}px;top:{Y0 + 16}px;font:600 22px Inter;color:{MUTED}">Nasdaq Composite · 10 Mar 2000 → 9 Oct 2002</div>'
            f'<div id="{sid}-ix" style="position:absolute;left:{X0}px;top:250px;font:700 28px Inter;color:{CORAL}">a portfolio that tracks the index</div>'
            f'<div style="position:absolute;left:110px;top:720px"><span id="{sid}-val" style="font:800 80px Fraunces;color:{GREEN}">$10,000</span>'
            f'<span id="{sid}-ab" style="font:700 34px Inter;color:{CREAM};margin-left:26px;opacity:0">≈ $2,207 · about $2,200</span></div>'
            f'<div id="{sid}-ig" style="position:absolute;left:1180px;top:800px;width:620px;font:600 24px/1.35 Inter;color:{MUTED};opacity:0">'
            f'Illustration: index level only, no dividends or fees</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("IMAGINE", "$10,000 near the peak", 110, 80, 1000, 52)
            + notes + svg + labs + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration from Nasdaq daily closes · price index only", 56, 30))
    t_10, t_tr, t_ig, t_fa, t_22 = W("$10,000", 279.8), W("tracked", 283.8), W("ignoring", 285.4), W("fallen", 289.2), W("$2,200", 290.1)
    pts = [[round(sx(k), 1), round(sy(v), 1), round(10000 * v / vp, 1)] for k, (_, v) in enumerate(S)]
    dur = t_22 - (t_fa - .9) + .1
    jsd = (f"(() => {{ const P = {js(pts)}, N = P.length - 1, mk = document.getElementById('{sid}-mk'), val = document.getElementById('{sid}-val'),"
           f" nt = [...document.querySelectorAll('#{sid} .nt')], o = {{ u: 0 }};"
           f" const f = () => {{ const k = Math.min(N, Math.round(o.u * N)), p = P[k]; mk.setAttribute('cx', p[0]); mk.setAttribute('cy', p[1]);"
           f" val.textContent = '$' + Math.round(p[2]).toLocaleString('en-US'); const keep = Math.round(p[2] / 100);"
           f" nt.forEach((e, i) => {{ e.style.opacity = i < keep ? 1 : .07; }}); val.style.color = p[2] < 5000 ? '{CORAL}' : '{GREEN}'; }};"
           f" tl.fromTo(o, {{ u: 0 }}, {{ u: 1, duration: {dur:.3f}, ease: 'none', immediateRender: false, onUpdate: f }}, {t_fa - .9:.3f}); }})();")
    js_ = [f"tl.set('#{sid} .nt', {{ opacity: 0, y: -30 }}, {a:.3f}); tl.to('#{sid} .nt', {{ opacity: 1, y: 0, duration: .15, stagger: .012 }}, {t_10 - .3:.3f});",
           rev(f"#{sid}-ix", {"opacity": 0}, {"opacity": 1}, t_tr - .2, a, .3),
           rev(f"#{sid}-ln", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_tr, a, 1.0, "power1.inOut"),
           rev(f"#{sid}-ig", {"opacity": 0}, {"opacity": 1}, t_ig - .1, a, .4),
           jsd,
           rev(f"#{sid}-ab", {"opacity": 0}, {"opacity": 1}, t_22 + .3, a, .4)]
    return html, "\n".join(js_)


# ═══ q07 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
def person_svg(i, w=96):
    return (f'<div style="position:absolute;left:{(i % 5) * (w + 14)}px;top:{(i // 5) * 170}px;width:{w}px;height:160px">'
            f'<svg width="{w}" height="160" viewBox="0 0 96 160" style="position:absolute"><circle cx="48" cy="30" r="24" fill="#2a3446"/><path d="M8 158 C8 70 88 70 88 158Z" fill="#2a3446"/></svg>'
            f'<div class="pf" style="position:absolute;left:0;top:0;height:160px;width:0;overflow:hidden">'
            f'<svg width="{w}" height="160" viewBox="0 0 96 160"><circle cx="48" cy="30" r="24" fill="{GREEN}"/><path d="M8 158 C8 70 88 70 88 158Z" fill="{GREEN}"/></svg></div></div>')


def s07a(sid, a, b):
    """people online (World Bank) rising through the crash, beside the index falling to its low (DATA)"""
    W0, W2 = WB00 / 10, WB02 / 10            # filled people out of ten: 4.31 → 5.88
    ppl = f'<div id="{sid}-pp" style="position:absolute;left:150px;top:340px;width:600px;height:340px">{"".join(person_svg(i) for i in range(10))}</div>'
    lft = (f'<div style="position:absolute;left:150px;top:220px"><div class="kick" style="color:{GREEN}">AMERICANS USING THE INTERNET</div>'
           f'<div style="font:600 24px Inter;color:{MUTED};margin-top:8px">out of every ten · World Bank (ITU)</div></div>'
           f'<div style="position:absolute;left:150px;top:720px"><span id="{sid}-yr" style="font:800 64px Fraunces;color:{CREAM}">2000</span>'
           f'<span id="{sid}-pc" style="font:800 64px Fraunces;color:{GREEN};margin-left:30px">—</span></div>')
    X0, X1, Y0, Y1 = 1060, 1800, 720, 330
    S = [(t, v) for t, v in DAILY if date(2000, 1, 3) <= t <= date(2002, 12, 31)]
    o0, o1 = S[0][0].toordinal(), S[-1][0].toordinal()
    sx = lambda t: X0 + (t.toordinal() - o0) / (o1 - o0) * (X1 - X0)
    sy = lambda v: Y0 - v / 5500 * (Y0 - Y1)
    lo = date(2002, 10, 9)
    seg1 = "M" + " L".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v in S[::2] if t <= date(2002, 1, 2))
    seg2 = "M" + " L".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v in S if date(2002, 1, 2) <= t <= lo)
    seg3 = "M" + " L".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v in S if t >= lo)
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
           + "".join(f'<text x="{sx(date(y, 1, 1)) + 4:.0f}" y="{Y0 + 36}" class="ax">{y}</text>' for y in (2000, 2001, 2002))
           + f'<path id="{sid}-l1" pathLength="1" d="{seg1}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-l2" pathLength="1" d="{seg2}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-l3" pathLength="1" d="{seg3}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<circle id="{sid}-lo" cx="{sx(lo):.1f}" cy="{sy(NQ["2002-10-09"]):.1f}" r="13" fill="{CORAL}" stroke="{CREAM}" stroke-width="3"/></svg>')
    rgt = (f'<div style="position:absolute;left:{X0}px;top:220px"><div class="kick" style="color:{CORAL}">THE NASDAQ COMPOSITE</div>'
           f'<div style="font:600 24px Inter;color:{MUTED};margin-top:8px">daily closes · Source: Nasdaq (COMP)</div></div>'
           f'<div id="{sid}-ll" style="position:absolute;left:{sx(lo) - 250:.0f}px;top:{sy(NQ["2002-10-09"]) + 30:.0f}px;width:300px;text-align:right;font:600 24px Inter;color:{CREAM}">'
           f'lowest close: 9 Oct 2002<br><b style="font-size:30px">1,114.11</b></div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)")
            + f'<div id="{sid}-hd" style="position:absolute;left:110px;top:90px" class="kick">AFTER THE CRASH</div>'
            + ppl + lft + svg + rgt + grain(sid, .12) + EF.badge("DATA", "World Bank WDI IT.NET.USER.ZS (ITU) · Nasdaq daily closes", 56, 30))
    t_cr, t_gr, t_four, t_02, t_low, t_six = W("crash", 295), W("growing", 297.4), W("four", 300.3), W("2002", 303.7), W("lowest", 306.8), W("six", 308.3)
    def fill(n, t, dur):
        out = []
        for i in range(10):
            f = max(0., min(1., n - i))
            out.append(f"tl.to('#{sid}-pp > div:nth-child({i + 1}) .pf', {{ width: {f * 96:.1f}, duration: {dur}, ease: 'power1.inOut' }}, {t + i * .04:.3f});")
        return out
    js_ = [f"tl.set('#{sid} .pf', {{ width: 0 }}, {a:.3f});",
           rev(f"#{sid}-l1", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_cr - .9, a, 1.2, "power1.in"),
           rev(f"#{sid}-pp", {"opacity": .3}, {"opacity": 1}, t_gr - .5, a, .4),
           *fill(W0, t_four - .3, .5),
           count(f"{sid}-pc", WB00 * .0, WB00, t_four - .3, .7, "Math.round(v) + '%'"),
           f"tl.set('#{sid}-yr', {{ textContent: '2000' }}, {a:.3f}); tl.set('#{sid}-yr', {{ textContent: '2002' }}, {t_02:.3f});",
           rev(f"#{sid}-l2", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_02, a, t_low - t_02 + .1, "none"),
           rev(f"#{sid}-lo, #{sid}-ll", {"opacity": 0, "scale": .5}, {"opacity": 1, "scale": 1}, t_low + .1, a, .3, "back.out(2)"),
           rev(f"#{sid}-l3", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_low + .3, a, .8, "none"),
           *fill(W2, t_six - .3, .6),
           count(f"{sid}-pc", WB00, WB02, t_six - .3, .7, "Math.round(v) + '%'")]
    return html, "\n".join(js_)


def s07b(sid, a, b):
    """US retail e-commerce sales, 2000–2004, with the crash years marked (DATA, Census)"""
    yrs = [2000, 2001, 2002, 2003, 2004]
    X0, BW, GAP, Y0, H = 360, 190, 90, 790, 470
    vmax = 80
    sx = lambda i: X0 + i * (BW + GAP)
    bars = "".join(f'<div class="bar" id="{sid}-b{i}" style="position:absolute;left:{sx(i)}px;top:{Y0 - ECOM[y] / vmax * H:.0f}px;width:{BW}px;height:{ECOM[y] / vmax * H:.0f}px;'
                   f'background:linear-gradient(180deg,{TEAL},#1f7a78);transform-origin:50% 100%"></div>'
                   f'<div id="{sid}-v{i}" style="position:absolute;left:{sx(i) - 20}px;top:{Y0 - ECOM[y] / vmax * H - 56:.0f}px;width:{BW + 40}px;text-align:center;font:800 40px Fraunces;color:{CREAM}">${ECOM[y]:.1f}B</div>'
                   f'<div style="position:absolute;left:{sx(i)}px;top:{Y0 + 12}px;width:{BW}px;text-align:center;font:700 30px Inter;color:{MUTED}">{y}</div>'
                   for i, y in enumerate(yrs))
    # the Nasdaq's fall ran from 10 Mar 2000 to 9 Oct 2002: shade that stretch of the calendar axis
    xa = sx(0) + (31 + 29 + 9) / 366 * (BW + GAP)
    xb = sx(2) + 282 / 365 * (BW + GAP)
    shade = (f'<div id="{sid}-sh" style="position:absolute;left:{xa:.0f}px;top:250px;width:{xb - xa:.0f}px;height:{Y0 - 250}px;background:rgba(255,122,92,.12);'
             f'border-left:3px dashed {CORAL};border-right:3px dashed {CORAL}">'
             f'<div style="position:absolute;left:14px;top:12px;font:700 24px Inter;color:{CORAL}">the Nasdaq falls 78%<br>Mar 2000 – Oct 2002</div></div>')
    gro = (f'<div id="{sid}-gr" style="position:absolute;left:1700px;top:300px;width:200px;font:800 76px Fraunces;color:{TEAL}">×{ECOM[2004] / ECOM[2000]:.1f}'
           f'<div style="font:600 24px Inter;color:{CREAM}">in four years</div></div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("ONLINE SHOPPING KEPT GROWING", "US retail e-commerce sales, per year", 110, 96, 1600, 46)
            + f'<div class="srcl" style="left:110px;top:196px">US Census Bureau, Quarterly Retail E-Commerce Sales (ECOMNSA), summed by year · digital advertising not shown</div>'
            + shade + bars + gro + f'<div style="position:absolute;left:{X0}px;top:{Y0}px;width:{sx(4) + BW - X0}px;height:3px;background:#55607a"></div>'
            + grain(sid, .12) + EF.badge("DATA", "US Census Bureau · retail e-commerce sales", 56, 30))
    t_on, t_kg, t_suc, t_spe = W("online", 310.2), W("growing", 313.4), W("successful", 315.5), W("speculation", 320.2)
    js_ = [f"tl.set('#{sid} .bar', {{ scaleY: 0 }}, {a:.3f});"]
    for i in range(5):
        t = t_on + i * ((t_kg + .3 - t_on) / 4)
        js_ += [f"tl.to('#{sid}-b{i}', {{ scaleY: 1, duration: .5, ease: 'power2.out' }}, {t:.3f});",
                rev(f"#{sid}-v{i}", {"opacity": 0}, {"opacity": 1}, t + .3, a, .3)]
    js_ += [rev(f"#{sid}-gr", {"opacity": 0, "x": -20}, {"opacity": 1, "x": 0}, t_suc - .2, a, .4),
            rev(f"#{sid}-sh", {"opacity": 0}, {"opacity": 1}, t_spe - 1.2, a, .6)]
    return html, "\n".join(js_)


def s07c(sid, a, b):
    """the technology was real, the expectations were not; the same question for AI, asked not answered"""
    # left: US internet use 1995–2003 (World Bank); right: the Nasdaq 1995–2003 (daily closes, every 5th)
    def panel(X0, X1, Y0, Y1):
        return X0, X1, Y0, Y1
    LX0, LX1, RX0, RX1, Y0, Y1 = 150, 820, 1010, 1700, 740, 330
    yrs = list(range(1995, 2004))
    lsx = lambda y: LX0 + (y - 1995) / 8 * (LX1 - LX0)
    lsy = lambda p: Y0 - p / 70 * (Y0 - Y1)
    wl = "M" + " L".join(f"{lsx(y):.1f},{lsy(WB[y]):.1f}" for y in yrs)
    S = [(t, v) for t, v in DAILY if date(1995, 1, 3) <= t <= date(2003, 12, 31)][::5]
    o0, o1 = S[0][0].toordinal(), S[-1][0].toordinal()
    rsx = lambda t: RX0 + (t.toordinal() - o0) / (o1 - o0) * (RX1 - RX0)
    rsy = lambda v: Y0 - v / 5500 * (Y0 - Y1)
    nl = "M" + " L".join(f"{rsx(t):.1f},{rsy(v):.1f}" for t, v in S)
    pkx, pky = rsx(date(2000, 3, 10)), rsy(NQ["2000-03-10"])
    bub = f'<ellipse id="{sid}-bb" cx="{pkx:.0f}" cy="{pky + 150:.0f}" rx="300" ry="230" fill="rgba(232,182,76,.06)" stroke="{GOLD}" stroke-width="5"/>'
    shards = "".join(f'<line class="sd" x1="{pkx + 300 * math.cos(k * .5236):.0f}" y1="{pky + 150 + 230 * math.sin(k * .5236):.0f}" '
                     f'x2="{pkx + 340 * math.cos(k * .5236):.0f}" y2="{pky + 150 + 262 * math.sin(k * .5236):.0f}" stroke="{GOLD}" stroke-width="5" opacity="0"/>' for k in range(12))
    axes = (f'<line x1="{LX0}" x2="{LX1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/><line x1="{RX0}" x2="{RX1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
            + "".join(f'<text x="{lsx(y):.0f}" y="{Y0 + 36}" text-anchor="middle" class="ax">{y}</text>' for y in (1995, 1999, 2003))
            + "".join(f'<text x="{rsx(date(y, 1, 1)):.0f}" y="{Y0 + 36}" text-anchor="middle" class="ax">{y}</text>' for y in (1995, 1999, 2003)))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080">{axes}'
           f'<path id="{sid}-wl" d="{wl}" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linejoin="round"/>'
           f'<path id="{sid}-nl" d="{nl}" fill="none" stroke="{CORAL}" stroke-width="4" stroke-linejoin="round"/>{bub}{shards}'
           f'<line id="{sid}-dv" x1="915" x2="915" y1="230" y2="800" stroke="{CREAM}" stroke-width="3" stroke-dasharray="10 10"/></svg>')
    labs = (f'<div id="{sid}-t1" style="position:absolute;left:{LX0}px;top:220px;width:680px"><div class="kick" style="color:{GREEN}">THE TECHNOLOGY</div>'
            f'<div style="font:600 24px Inter;color:{MUTED};margin-top:6px">US internet use, % of people · World Bank (ITU)</div></div>'
            f'<div id="{sid}-t2" style="position:absolute;left:{RX0}px;top:220px;width:700px"><div class="kick" style="color:{GOLD}">THE EXPECTATIONS</div>'
            f'<div style="font:600 24px Inter;color:{MUTED};margin-top:6px">Nasdaq Composite, daily closes</div></div>'
            f'<div id="{sid}-ok" style="position:absolute;left:{lsx(2003) - 220:.0f}px;top:{lsy(WB[2003]) - 80:.0f}px;font:700 30px Inter;color:{GREEN}">real, and still growing</div>'
            f'<div id="{sid}-ai" style="position:absolute;left:150px;top:810px;width:1620px;text-align:center;font:700 34px Inter;color:{CREAM}">'
            f'AI today: <span style="color:{GREEN}">the technology</span> and <span style="color:{GOLD}">the expectations</span> must be judged separately</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + svg + labs + grain(sid, .12)
            + EF.badge("DATA", "World Bank WDI (ITU) · Nasdaq daily closes · the bubble outline is a metaphor", 56, 30))
    t_ill, t_exp, t_were, t_dis, t_ai = W("illusion", 323.3), W("expectations", 326), W("were", 329.8), W("distinction", 331), W("artificial", 334.2)
    js_ = [rev(f"#{sid}-wl", {"strokeDasharray": "0 4000"}, {"strokeDasharray": "4000 0"}, a + .1, a, 1.4, "power1.inOut"),
           rev(f"#{sid}-t1", {"opacity": 0}, {"opacity": 1}, a + .1, a, .4),
           rev(f"#{sid}-ok", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_ill - .1, a, .4),
           mv(f"#{sid}-wl", {"strokeWidth": 10}, t_ill - .1, .4),
           rev(f"#{sid}-nl", {"strokeDasharray": "0 6000"}, {"strokeDasharray": "6000 0"}, t_exp - 1.3, a, 1.4, "power1.inOut"),
           rev(f"#{sid}-t2", {"opacity": 0}, {"opacity": 1}, t_exp - 1.3, a, .4),
           rev(f"#{sid}-bb", {"scale": .3, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "transformOrigin": "50% 50%"}, t_exp, a, 1.6, "power1.out"),
           mv(f"#{sid}-bb", {"scale": 1.25, "opacity": 0}, t_were - .05, .25),
           f"tl.set('#{sid} .sd', {{ opacity: 0, scale: 1, transformOrigin: '50% 50%' }}, {a:.3f});"
           f" tl.fromTo('#{sid} .sd', {{ opacity: 1, scale: 1 }}, {{ opacity: 0, scale: 1.5, duration: .6, ease: 'power2.out', immediateRender: false }}, {t_were:.3f});",
           mv(f"#{sid}-nl", {"opacity": .45}, t_were + .2, .6),
           rev(f"#{sid}-dv", {"strokeDashoffset": 600, "strokeDasharray": "10 10", "opacity": 0}, {"strokeDashoffset": 0, "opacity": 1}, t_dis - .2, a, .6),
           rev(f"#{sid}-ai", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_ai - .3, a, .5)]
    return html, "\n".join(js_)


# ═══ assembly ══════════════════════════════════════════════════════════════════════════════════════════════════
CUTS = {"s03a": O.END, "s03b": cut("c02_02"), "s03c": cut("c02_04"), "s03d": cut("c02_06"), "s03e": cut("c02_07"),
        "s04a": cut("c02_09"), "s04b": cut("c02_11"), "s04c": cut("c02_12"), "s04d": cut("c02_14"), "s04e": cut("c02_15"),
        "s04f": cut("c02_16"), "s04g": cut("c02_17"), "s04h": cut("c02_20"),
        "s05a": cut("c03_01"), "s05b": cut("c03_02"), "s05c": cut("c03_03"),
        "s06a": cut("c03_06"), "s06b": cut("c03_09"), "s06c": cut("c03_11"), "s06d": cut("c03_12"), "s06e": cut("c03_13"),
        "s07a": cut("c03_15"), "s07b": cut("c03_17"), "s07c": cut("c03_18")}
END = cut("c04_01")
FNS = {"s03a": s03a, "s03b": s03b, "s03c": s03c, "s03d": s03d, "s03e": s03e, "s04a": s04a, "s04b": s04b, "s04c": s04c, "s04d": s04d,
       "s04e": s04e, "s04f": s04f, "s04g": s04g, "s04h": s04h, "s05a": s05a, "s05b": s05b, "s05c": s05c, "s06a": s06a, "s06b": s06b,
       "s06c": s06c, "s06d": s06d, "s06e": s06e, "s07a": s07a, "s07b": s07b, "s07c": s07c}
_ids = list(CUTS)
SHOTS = [(sid, FNS[sid], CUTS[sid], CUTS[_ids[k + 1]] if k + 1 < len(_ids) else END) for k, sid in enumerate(_ids)]

CSS = """
.tl{white-space:pre}
.layer{position:absolute;inset:0}
"""


def build():
    out = []
    for sid, fn, a, b in SHOTS:
        html, js_ = fn(sid, a, b)
        out.append((sid, a, b, f'<div class="shot" id="{sid}">{html}</div>', js_))
    return out


if __name__ == "__main__":
    for sid, a, b, h, j in build():
        print(f"{sid} {a:8.3f} {b:8.3f} {b - a:6.2f}s html {len(h):6d} js {len(j):6d}")
