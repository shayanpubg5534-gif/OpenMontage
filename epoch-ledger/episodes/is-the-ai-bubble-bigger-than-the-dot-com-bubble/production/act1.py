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
import explain as X
import studio as SD
import opening_v3 as O
import opening_v3_motion as MO
from common import W as _W, line


def W(word, after=0.0):
    """common.W, tolerant of an approximate time given up to 0.6 s late"""
    return _W(word, max(0.0, after - .6))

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
    TERM = ["UNIVERSITY RESEARCH NETWORK", "login: guest", "Connected to node 14 (physics lab)", "% ftp archive.labnet.example",
            "230 Guest login ok, access restrictions apply.", "ftp> get paper_0391.ps"]
    term = "".join(f'<div class="tl" id="{sid}-t{i}"></div>' for i in range(len(TERM)))
    nodes = [(120, 140), (300, 90), (430, 200), (240, 260), (520, 110)]
    net = ("".join(X.path(f"{sid}-nk{k}", f"M{x1},{y1} L{x2},{y2}", "#3f9f6f", 3)
                   for k, ((x1, y1), (x2, y2)) in enumerate(zip(nodes, nodes[1:] + nodes[:1])))
           + "".join(f'<circle class="nn" cx="{x}" cy="{y}" r="11" fill="#0d2a1c" stroke="#4fe08a" stroke-width="3"/>' for x, y in nodes)
           + '<circle id="' + sid + '-pk" r="7" fill="#e8fffa" opacity="0"/>' 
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
               f'<div id="{sid}-lk" style="color:#0000ee;text-decoration:underline;display:inline-block">Shopping</div><div style="color:#0000ee;text-decoration:underline">Recipes</div></div>'
               f'<svg id="{sid}-cur" width="26" height="36" viewBox="0 0 26 36" style="position:absolute;left:400px;top:250px;opacity:0"><path d="M2 2 L2 30 L9 23 L14 34 L19 32 L14 21 L23 21 Z" fill="#fff" stroke="#000" stroke-width="2"/></svg></div>')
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
    tt, js_ = a + .25, []
    for i, t in enumerate(TERM):                 # typed, line after line, until "specialized network"
        d_ = len(t) * .024
        js_.append(X.type_on(f"{sid}-t{i}", t, tt, d_))
        tt += d_ + .12
    nk = [X.draw(f"#{sid}-nk{k}", t_spec + .05 + k * .3, a, .35, "power1.inOut") for k in range(5)]
    js_ += nk + [f"tl.set('#{sid} .nn', {{ scale: 0, transformOrigin: '50% 50%' }}, {a:.3f}); tl.to('#{sid} .nn', {{ scale: 1, duration: .25, stagger: .3, ease: 'back.out(3)' }}, {t_spec - .05:.3f});",
           X.ride(f"{sid}-nk0", f"{sid}-pk", t_spec + 1.6, a, .5).replace("tl.fromTo(o,", f"tl.set(d, {{ opacity: 1 }}, {t_spec + 1.6:.3f}); tl.set(d, {{ opacity: 0 }}, {a:.3f}); tl.fromTo(o,"),
           # "could use": the pointer moves to a link and clicks it
           rev(f"#{sid}-cur", {"opacity": 0, "x": 0, "y": 0}, {"opacity": 1, "x": -350, "y": -100}, W("could", 82.0) - .3, a, .6, "power2.inOut"),
           rev(f"#{sid}-lk", {"backgroundColor": "rgba(255,255,0,0)"}, {"backgroundColor": "rgba(255,255,0,.6)"}, W("use.", 82.3), a, .15),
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
            f'<text id="{sid}-w3" x="90" y="110" font-family="Liberation Serif" font-style="italic" font-weight="700" font-size="64" fill="#1a2a5a"></text>'
            + X.path(f"{sid}-ul", "M86 134 C 260 128 480 140 640 130", "#c0261a", 6)
            + f'<text id="{sid}-w4" x="110" y="470" font-family="Liberation Serif" font-style="italic" font-size="34" fill="#444">sell to everyone, everywhere</text></svg>')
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
           X.type_on(f"{sid}-w3", "www.yourstore.com", t_ent + .1, 1.1),
           X.draw(f"#{sid}-ul", W("recognised", 99.15) + .05, a, .6, "power1.inOut"),
           X.draw(f"#{sid}-w1", t_enor - .8, a, 1.15, "power1.inOut"),
           X.draw(f"#{sid}-w2", t_enor + .3, a, .3),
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
    HUB, CORN = (960, 475), [(854, 427), (1066, 427), (854, 523), (1066, 523)]
    pkt = '<rect x="-9" y="-9" width="18" height="18" rx="3" fill="#ffd86a" stroke="#8a6a10" stroke-width="2"/>'
    links = "".join(X.path(f"{sid}-lk{i}", f"M{HUB[0]},{HUB[1]} L{x},{y}", GOLD, 5) for i, (x, y) in enumerate(CORN))
    fl = [X.flow(sid, f"{sid}-pf{i}", f"M{CORN[i][0]},{CORN[i][1]} L{HUB[0]},{HUB[1]} L{CORN[3 - i][0]},{CORN[3 - i][1]}", 3, pkt,
                 W("economies", 110.4) + .1 + i * .15, a, .45, .9) for i in range(4)]
    hub = (f'<svg class="full" viewBox="0 0 1920 1080">{links}<circle id="{sid}-hub" cx="{HUB[0]}" cy="{HUB[1]}" r="30" fill="#0b1a2e" stroke="{GOLD}" stroke-width="5"/>'
           f'<text id="{sid}-hubt" x="{HUB[0]}" y="{HUB[1] + 10}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="28" fill="{GOLD}">@</text>{"".join(f[0] for f in fl)}</svg>')
    html = bg("radial-gradient(ellipse 85% 85% at 50% 45%,#16203a,#080c14)") + wins + labs + hub + grain(sid, .12) \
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
            rev(f"#{sid}-w0, #{sid}-w1, #{sid}-w2, #{sid}-w3", {"scale": 1}, {"scale": .86}, W("change", 109.6) - .25, a, .6, "power2.inOut"),
            rev(f"#{sid}-hub, #{sid}-hubt", {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "transformOrigin": "50% 50%"}, W("change", 109.6) + .2, a, .35, "back.out(2.5)"),
            *[X.draw(f"#{sid}-lk{i}", W("way", 110.28) - .1 + i * .08, a, .35) for i in range(4)],
            *[f[1] for f in fl]]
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
    t, k = t_inv + .25, 0
    while t < b - .5 and k < 40:
        i = k % 5
        js_.append(f"tl.set('#{sid}-c{k}', {{ attr: {{ cx: 360, cy: {470 + (k * 37) % 160} }}, opacity: 1 }}, {t:.3f});"
                   f" tl.to('#{sid}-c{k}', {{ attr: {{ cx: {xs[i]}, cy: 360 }}, duration: .9, ease: 'power1.in' }}, {t:.3f}); tl.set('#{sid}-c{k}', {{ opacity: 0 }}, {t + .9:.3f});")
        js_.append(f"tl.set('#{sid}-c{k}', {{ opacity: 0 }}, {a:.3f});")
        t += .55 if t < t_mon - .2 else (.32 if t < t_rem - .5 else .1)
        k += 1
    return html, "\n".join(js_)


# ═══ q04 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
def s04a(sid, a, b):
    """an analyst's 1999 report prints line by line; the earnings yardstick is marked, struck out, and a 'potential'
    yardstick is written in by hand (RECREATION)"""
    PAPER = "#f6f2e6"
    def row(i, k, v, bold=False, extra=""):
        w = "font-weight:bold;" if bold else ""
        return (f'<div id="{sid}-r{i}" style="position:relative;display:flex;justify-content:space-between;padding:6px 0;{w}">'
                f'<div id="{sid}-hl{i}" style="position:absolute;left:-10px;right:-10px;top:4px;bottom:4px;background:rgba(255,222,70,.75);transform:scaleX(0);transform-origin:0 50%"></div>'
                f'<span style="position:relative">{k}</span><span id="{sid}-rv{i}" style="position:relative">{v}</span>{extra}'
                f'<div id="{sid}-m{i}" style="position:absolute;left:-12px;right:-12px;top:0;bottom:0;background:{PAPER};transform-origin:100% 50%"></div></div>')
    rows = [("Revenue (1999E)", "$41 million"), ("Net loss (1999E)", "−$58 million"), ("Earnings per share", "−$1.12")]
    strike = (f'<svg style="position:absolute;left:-10px;top:4px;overflow:visible" width="900" height="40">'
              f'<path id="{sid}-xl" pathLength="1" d="M0 22 C 300 12 600 34 890 16" stroke="#c0261a" stroke-width="7" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1"/></svg>')
    ring = (f'<svg style="position:absolute;right:-26px;top:-10px;overflow:visible" width="250" height="64">'
            f'<path id="{sid}-ring" pathLength="1" d="M 125 4 C 230 2 252 30 236 48 C 214 66 40 66 12 48 C -8 30 30 6 140 8" stroke="#c0261a" stroke-width="5" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1"/></svg>')
    body = "".join(row(i, k, v, extra=ring if i == 1 else "") for i, (k, v) in enumerate(rows)) + row(3, "Valuation: price ÷ earnings", "not meaningful (no earnings)", True, strike)
    hand = "font:italic 700 34px/1.35 'Liberation Serif';color:#1a3aa0;white-space:nowrap"
    pot = (f'<div style="margin-top:26px;{hand};height:46px"><span id="{sid}-h0"></span></div>'
           f'<div style="{hand};height:46px"><span id="{sid}-h1"></span></div>'
           f'<div style="{hand};font-size:42px;height:56px"><span id="{sid}-h2"></span></div>')
    inner = (f'<div style="padding:44px 56px;color:#1a1a1a;font:26px/1.4 \'Liberation Serif\'">'
             f'<div style="font:bold 18px \'Liberation Sans\';letter-spacing:.2em;color:#555">EQUITY RESEARCH · NOVEMBER 1999 · INITIATING COVERAGE</div>'
             f'<div style="font:bold 52px \'Liberation Serif\';margin-top:10px">e-Grocer Direct (EGRO)</div>'
             f'<div style="font:italic 26px \'Liberation Serif\';color:#444">Groceries to your door, ordered online</div><hr style="border:0;border-top:2px solid #333;margin:18px 0">'
             f'{body}{pot}</div>')
    doc = EF._paper(1100, 820, inner, PAPER, -1.5, 420, 120, .55)
    note = (f'<div id="{sid}-nt" style="position:absolute;left:110px;top:300px;width:280px;opacity:0"><div class="kick">THE NEW YARDSTICK</div>'
            f'<div style="font:600 28px/1.4 Inter;color:{CREAM};margin-top:10px">not today\'s profit,<br>but tomorrow\'s customers</div></div>')
    html = bg("radial-gradient(ellipse 70% 60% at 50% 40%,#3a3026,#120e0b)") + f'<div id="{sid}-doc" class="layer">{doc}</div>' + note + grain(sid, .16) \
        + EF.badge("RECREATION", "A fictional company and analyst report · illustrative numbers", 56, 30)
    t_unu, t_ins, t_pri, t_pro, t_inv, t_inc, t_val, t_pot = (W("unusual", 121.6), W("Instead", 123.8), W("primarily", 125.3), W("profits", 126.5),
                                                              W("investors", 127.8), W("increasingly", 128.2), W("valued", 129.1), W("potential", 130.5))
    print_ = lambda i, t, d=.55: f"tl.set('#{sid}-m{i}', {{ scaleX: 1 }}, {a:.3f}); tl.fromTo('#{sid}-m{i}', {{ scaleX: 1 }}, {{ scaleX: 0, duration: {d}, ease: 'none', immediateRender: false }}, {t:.3f});"
    js_ = [rev(f"#{sid}-doc", {"y": 60, "opacity": 0, "rotation": 2}, {"y": 0, "opacity": 1, "rotation": 0}, a + .1, a, .6, "power3.out"),
           # "something unusual happened": the report's figures print, line by line
           print_(0, t_unu - .1), print_(1, t_unu + .5), print_(2, t_unu + 1.1),
           # "instead of valuing businesses primarily on their profits": the old yardstick prints, then is marked
           print_(3, t_ins - .1, .8),
           X.sweep(f"#{sid}-hl3", t_pri - .1, a, .7),
           X.draw(f"#{sid}-ring", t_pro - .15, a, 1.0, "power1.inOut"),
           # "investors": struck out
           X.draw(f"#{sid}-xl", t_inv - .35, a, .7, "power1.inOut"),
           # "increasingly valued them on their potential": the new yardstick is written in by hand
           X.type_on(f"{sid}-h0", "Value per customer: $1,800", t_inc, .85),
           X.type_on(f"{sid}-h1", "× 1.2 million customers by 2001", t_val - .05, .95),
           X.type_on(f"{sid}-h2", "= $2.2 billion. Target ↑", t_pot - .25, .8),
           rev(f"#{sid}-nt", {"opacity": 0, "x": -20}, {"opacity": 1, "x": 0}, t_pot + .3, a, .4)]
    return html, "\n".join(js_)


def s04b(sid, a, b):
    """what investors watched (RECREATION): visitors stream into the site, registered users fill a crowd, the market
    share wedge grows, while the company's cash drains out as net income sinks"""
    T = lambda i, x, w, ttl, idd, val, col, vis: (
        f'<div id="{sid}-k{i}" style="position:absolute;left:{x}px;top:250px;width:{w}px;height:480px;background:#101826;border:2px solid #2a3a56;border-radius:14px;padding:24px;box-sizing:border-box">'
        f'<div style="font:700 22px Inter;color:{MUTED};letter-spacing:.08em">{ttl}</div>'
        f'<div id="{sid}-{idd}" style="font:800 64px Fraunces;color:{col};margin-top:8px">{val}</div>'
        f'<div style="position:relative;margin-top:10px;height:300px">{vis}</div></div>')
    # visitors: dots stream through the web into a browser window
    dot = f'<circle r="7" fill="{GREEN}"/>'
    fv_svg, fv_js = X.flow(sid, f"{sid}-fv", "M10,30 C120,10 160,140 250,170", 18, dot, W("Website", 131.66) - .1, a, .38, 1.0, "power1.inOut")
    vis0 = (f'<svg width="350" height="300" viewBox="0 0 350 300"><rect x="200" y="120" width="140" height="110" rx="6" fill="#c0c0c0" stroke="#e8e8e8" stroke-width="3"/>'
            f'<rect x="206" y="146" width="128" height="78" fill="#fff"/><rect x="200" y="120" width="140" height="22" fill="#1084d0"/>{fv_svg}</svg>')
    # users: a crowd of 40 fills, one person per ~20,000
    ppl = "".join(f'<svg class="us" style="position:absolute;left:{(k % 8) * 42}px;top:{(k // 8) * 58}px" width="34" height="50" viewBox="0 0 34 50">'
                  f'<circle cx="17" cy="10" r="9" fill="{GREEN}"/><path d="M2 50 C2 22 32 22 32 50Z" fill="{GREEN}"/></svg>' for k in range(40))
    vis1 = f'<div style="position:absolute;left:0;top:0;width:340px;height:300px">{ppl}</div>'
    # market share: the wedge grows
    vis2 = (f'<svg width="300" height="300" viewBox="0 0 300 300"><circle cx="150" cy="140" r="120" fill="#1c2638"/>'
            f'<circle id="{sid}-pie" cx="150" cy="140" r="60" fill="none" stroke="{GREEN}" stroke-width="120" pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="92" transform="rotate(-90 150 140)"/></svg>')
    # net income: cash drains out of the safe
    coin = f'<circle r="13" fill="{GOLD}" stroke="#7a5a10" stroke-width="3"/>'
    t_los = W("losing", 139.36)
    fc_svg, fc_js = X.flow(sid, f"{sid}-fc", "M120,120 C120,200 140,250 160,320", 9, coin, t_los - .9, a, .16, .55, "power1.in")
    vis3 = (f'<svg width="320" height="300" viewBox="0 0 320 300" style="overflow:visible"><rect x="40" y="10" width="160" height="110" rx="10" fill="#3a4660" stroke="#6a7690" stroke-width="4"/>'
            f'<rect id="{sid}-cash" x="52" y="22" width="136" height="86" fill="{GOLD}" style="transform-origin:120px 108px"/>'
            f'<text x="120" y="78" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" fill="rgba(20,14,4,.7)">CASH</text>{fc_svg}</svg>')
    tiles = (T(0, 110, 410, "WEBSITE VISITORS / MONTH", "vis", "0.4M", GREEN, vis0) + T(1, 545, 410, "REGISTERED USERS", "usr", "120,000", GREEN, vis1)
             + T(2, 980, 380, "SHARE OF ONLINE GROCERY", "shr", "8%", GREEN, vis2))
    ni = (f'<div id="{sid}-ni" style="position:absolute;left:1385px;top:250px;width:430px;height:480px;background:#1c1012;border:3px solid {CORAL};border-radius:14px;padding:24px;box-sizing:border-box">'
          f'<div style="font:700 22px Inter;color:#e0a090;letter-spacing:.08em">NET INCOME, YEAR TO DATE</div>'
          f'<div id="{sid}-niv" style="font:800 64px Fraunces;color:{CORAL};margin-top:8px">−$4M</div><div style="position:relative;margin-top:10px">{vis3}</div></div>')
    title = head("WHAT INVESTORS WATCHED", "e-Grocer Direct · investor dashboard, 1999", 110, 96, 1600, 52)
    html = bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + title + tiles + ni + grain(sid, .12) \
        + EF.badge("RECREATION", "Fictional company · illustrative figures", 56, 30)
    t_vis, t_usr, t_shr, t_suc, t_eve = W("Website", 131.66), W("user", 133.24), W("market", 134.06), W("success,", 136.88), W("even", 137.98)
    js_ = [rev(f"#{sid}-k0", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_vis - .3, a, .35), fv_js,
           count(f"{sid}-vis", .4, 3.1, t_vis, b - t_vis - .4, "v.toFixed(1) + 'M'", "power1.in"),
           rev(f"#{sid}-k1", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_usr - .3, a, .35),
           count(f"{sid}-usr", 120000, 870000, t_usr, b - t_usr - .4, "Math.round(v).toLocaleString('en-US')", "power1.in"),
           f"tl.set('#{sid} .us', {{ opacity: .12 }}, {a:.3f}); tl.to('#{sid} .us', {{ opacity: 1, duration: .15, stagger: {(b - t_usr - .6) / 40:.3f}, ease: 'none' }}, {t_usr:.3f});",
           rev(f"#{sid}-k2", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_shr - .3, a, .35),
           count(f"{sid}-shr", 8, 31, t_shr, b - t_shr - .4, "Math.round(v) + '%'", "power1.in"),
           X.draw(f"#{sid}-pie", t_shr, a, b - t_shr - .4, "power1.in", 69).replace("'stroke-dashoffset': 1 ", "'stroke-dashoffset': 92 "),
           # "important indicators of success": the three green figures glow
           f"tl.to('#{sid}-vis, #{sid}-usr, #{sid}-shr', {{ textShadow: '0 0 22px rgba(63,191,122,.9)', duration: .3, stagger: .12 }}, {t_suc - .3:.3f});",
           f"tl.set('#{sid}-vis, #{sid}-usr, #{sid}-shr', {{ textShadow: '0 0 0px rgba(63,191,122,0)' }}, {a:.3f});",
           # "even when companies were losing money": the net income card, its cash draining
           rev(f"#{sid}-ni", {"opacity": 0, "x": 30}, {"opacity": 1, "x": 0}, t_eve - .2, a, .4),
           count(f"{sid}-niv", -4, -58, t_los - .9, b - t_los + .7, "'−$' + Math.round(-v) + 'M'", "power1.in"), fc_js,
           rev(f"#{sid}-cash", {"scaleY": 1}, {"scaleY": .15}, t_los - .9, a, b - t_los + .7, "power1.in")]
    return html, "\n".join(js_)


def s04c(sid, a, b):
    """the plan board: PROFIT is pinned, then peeled off and moved right along a dotted path, again and again;
    EXPAND notes pile up (illustrative)"""
    yrs = [1999, 2000, 2001, 2002, 2003]
    X0, DX = 160, 380
    axis = "".join(f'<div style="position:absolute;left:{X0 + i * DX}px;top:330px;width:2px;height:440px;background:#b8b0a0"></div>'
                   f'<div style="position:absolute;left:{X0 + i * DX - 60}px;top:780px;width:120px;text-align:center;font:700 30px Inter;color:#4a4438">{y}</div>' for i, y in enumerate(yrs))
    note = lambda idd, x, y, txt, col, rot: (f'<div id="{sid}-{idd}" style="position:absolute;left:{x}px;top:{y}px;width:220px;height:130px;background:{col};'
                                             f'box-shadow:0 8px 16px rgba(0,0,0,.25);transform:rotate({rot}deg);display:flex;align-items:center;justify-content:center;font:800 28px/1.1 \'Liberation Sans\';text-align:center;color:#2a2418">{txt}</div>')
    pfx = [X0 + 1 * DX + 40, X0 + 2 * DX + 40, X0 + 3 * DX + 40, X0 + 4 * DX + 240]
    profit = note("pf", pfx[0], 360, "PROFIT", "#9fe0a8", -2)
    pin = f'<div id="{sid}-pin" style="position:absolute;left:{pfx[0] + 100}px;top:350px;width:22px;height:22px;border-radius:50%;background:#c0261a;box-shadow:0 3px 4px rgba(0,0,0,.4)"></div>'
    # the dotted path PROFIT travels: drawn ahead of each move
    trail = (f'<svg style="position:absolute;left:0;top:0;overflow:visible" width="1920" height="1080">'
             + "".join(f'<path id="{sid}-tr{i}" d="M{pfx[i] + 110},{350} C{pfx[i] + 200},{290} {pfx[i + 1] + 20},{290} {pfx[i + 1] + 110},{350}" fill="none" stroke="#5a8a5a" '
                       f'stroke-width="5" stroke-dasharray="2 12" stroke-linecap="round" mask="url(#{sid}-tm{i})"/>'
                       f'<mask id="{sid}-tm{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080">'
                       + X.path(f"{sid}-tmp{i}", f"M{pfx[i] + 110},{350} C{pfx[i] + 200},{290} {pfx[i + 1] + 20},{290} {pfx[i + 1] + 110},{350}", "#fff", 14) + '</mask>'
                       for i in range(3)) + '</svg>')
    exp = [("NEW CITIES", 60, 520, 2), ("TV ADS", 300, 610, -3), ("WAREHOUSES", 110, 660, 1), ("HIRE 400", 420, 470, 3), ("FREE DELIVERY", 640, 560, -2), ("NEW CITIES", 820, 650, 2)]
    expn = "".join(note(f"e{i}", x + X0 - 80, y, t, "#ffd86a", r) for i, (t, x, y, r) in enumerate(exp))
    board = (f'<div id="{sid}-bd" style="position:absolute;left:60px;top:200px;width:1800px;height:640px;background:#f3f1ea;border:14px solid #8a7a60;border-radius:8px;overflow:hidden">'
             f'<div style="position:absolute;inset:0;transform:translate(-60px,-200px)">{axis}{trail}{expn}{profit}{pin}</div></div>')
    title = f'<div style="position:absolute;left:110px;top:80px"><div class="kick">THE PLAN</div><div class="ttl" style="font-size:52px">Grow first. Profit… later.</div></div>'
    html = bg("radial-gradient(ellipse 70% 60% at 50% 40%,#2e2a22,#100e0a)") + title + board + grain(sid, .14) \
        + EF.badge("EXPLAINER", "Illustration · a fictional company's plan", 56, 30)
    t_man, t_bel, t_pro, t_lat, t_imm, t_exp = W("Many", 140.64), W("believed", 141.52), W("profitability", 142.7), W("later.", 144.22), W("immediate", 145.31), W("expansion.", 147.05)
    mvp = lambda k, t, rot: f"tl.to('#{sid}-pf', {{ x: {pfx[k] - pfx[0]}, rotation: {rot}, duration: .55, ease: 'back.inOut(1.4)' }}, {t:.3f});"
    js_ = [# "many businesses": PROFIT is pinned on 2000
           rev(f"#{sid}-pf", {"y": -60, "opacity": 0}, {"y": 0, "opacity": 1}, t_man - .1, a, .4, "power2.out"),
           rev(f"#{sid}-pin", {"scale": 2.2, "opacity": 0}, {"scale": 1, "opacity": 1}, t_man + .3, a, .25, "power3.in"),
           # "believed that profitability could come later": the pin comes out, a dotted path is drawn ahead, the note moves
           mv(f"#{sid}-pin", {"y": -40, "opacity": 0}, t_bel + .1, .3),
           X.draw(f"#{sid}-tmp0", t_bel + .2, a, .7, "power1.inOut"), mvp(1, t_pro - .1, 3),
           X.draw(f"#{sid}-tmp1", t_pro + .7, a, .6, "power1.inOut"), mvp(2, t_lat - .1, -3),
           # "the immediate priority was expansion": EXPAND notes are slapped on, one after another, and push PROFIT off the board
           f"tl.set('#{sid} [id^={sid}-e]', {{ scale: 1.6, opacity: 0 }}, {a:.3f});",
           f"tl.to('#{sid} [id^={sid}-e]', {{ scale: 1, opacity: 1, duration: .3, stagger: .3, ease: 'power3.in' }}, {t_imm - .3:.3f});",
           X.draw(f"#{sid}-tmp2", t_exp - .3, a, .5, "power1.inOut"), mvp(3, t_exp + .3, 4)]
    return html, "\n".join(js_)


def coin_svg(c, r=26):
    return (f'<svg width="{2 * r}" height="{2 * r}" viewBox="0 0 52 52"><circle cx="26" cy="26" r="23" fill="{c}" stroke="rgba(0,0,0,.35)" stroke-width="3"/>'
            f'<text x="26" y="34" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="rgba(0,0,0,.45)">$</text></svg>')


def s04d(sid, a, b):
    """one order followed through, as a physical process: the store opens; the customer's $20 travels to the till;
    coins leave the till for the goods, the warehouse and the delivery while the ledger counts; the till ends at −$5"""
    SC = [1010, 1310, 1610]                                  # cost stations (centres)
    store = win98("your online store (fictional)",
                  f'<div style="padding:12px 16px;font:17px \'Liberation Sans\'"><div style="display:flex;justify-content:space-between;align-items:center">'
                  f'<b style="font-size:24px;color:#2a6a4a">e-Grocer Direct</b><span id="{sid}-open" style="padding:3px 10px;background:#888;color:#fff;font:bold 15px \'Liberation Sans\'">CLOSED</span></div>'
                  + "".join(f'<div class="it" style="display:inline-block;width:96px;margin:10px 8px 0 0;text-align:center;font:14px \'Liberation Sans\'">'
                            f'<div style="height:64px;background:{c};border:1px solid #999"></div>{n}</div>' for n, c in (("Apples", "#d8a0a0"), ("Bread", "#e0c890"), ("Milk", "#e8e8f0"), ("Coffee", "#a08070")))
                  + f'<div id="{sid}-buy" style="margin-top:12px;display:inline-block;padding:6px 16px;border:2px outset #ddd;background:#e0e0e0;font-weight:bold">Order · $20</div></div>',
                  470, 300, 110, 210, f"{sid}-st")
    cust = (f'<div id="{sid}-cu" style="position:absolute;left:150px;top:560px;width:120px;text-align:center">'
            f'<svg width="90" height="150" viewBox="0 0 96 160"><circle cx="48" cy="30" r="24" fill="#9aa4b8"/><path d="M8 158 C8 70 88 70 88 158Z" fill="#9aa4b8"/></svg>'
            f'<div style="font:700 24px Inter;color:{CREAM}">customer</div></div>')
    till = (f'<div id="{sid}-ti" style="position:absolute;left:640px;top:600px;width:180px;height:120px">'
            f'<div style="position:absolute;left:20px;top:0;width:140px;height:46px;background:#0a1a10;border:4px solid #55607a;border-radius:6px;'
            f'font:800 30px/40px \'Liberation Mono\',monospace;color:{GREEN};text-align:center"><span id="{sid}-tv">$0</span></div>'
            f'<div style="position:absolute;left:0;top:52px;width:180px;height:68px;background:linear-gradient(#5a6680,#3a4660);border-radius:8px"></div>'
            f'<div style="position:absolute;left:0;top:126px;width:180px;text-align:center;font:700 24px Inter;color:{CREAM}">the till</div></div>')
    box = (f'<div id="{sid}-box" style="position:absolute;left:850px;top:650px;width:120px;height:100px;background:#c9a35a;border:4px solid #7a5a20;border-radius:6px;opacity:0">'
           f'<div style="position:absolute;left:52px;top:0;width:14px;height:100%;background:#e0c080"></div></div>')
    belt = f'<div style="position:absolute;left:840px;top:752px;width:940px;height:8px;background:#2a3446;border-radius:4px"></div>'
    st = "".join(f'<div id="{sid}-s{i}" style="position:absolute;left:{x - 140}px;top:470px;width:280px;text-align:center;opacity:.35">'
                 f'<div style="font:700 26px Inter;color:{CREAM}">{n}</div>'
                 f'<div id="{sid}-sv{i}" style="font:800 50px Fraunces;color:{CORAL};margin-top:4px">$0</div></div>' for i, ((n, v), x) in enumerate(zip(COST_PARTS, SC)))
    led = (f'<div id="{sid}-led" style="position:absolute;left:1220px;top:130px;width:560px;padding:22px 30px;background:#101826;border:2px solid #2a3a56;border-radius:14px;opacity:0">'
           f'<div style="font:700 24px Inter;color:{MUTED};letter-spacing:.1em">EACH ORDER</div>'
           f'<div style="display:flex;justify-content:space-between;font:700 34px Inter;color:{CREAM};margin-top:8px"><span>price</span><span id="{sid}-pr" style="color:{GREEN}">$0</span></div>'
           f'<div style="display:flex;justify-content:space-between;font:700 34px Inter;color:{CREAM}"><span>cost to deliver</span><span id="{sid}-cst" style="color:{CORAL}">$0</span></div>'
           f'<div style="border-top:3px solid #55607a;margin:8px 0"></div>'
           f'<div style="display:flex;justify-content:space-between;font:800 44px Fraunces;color:{CREAM}"><span>per order</span><span id="{sid}-net" style="color:{GREEN}">$0</span></div></div>')
    note = '<rect x="-34" y="-17" width="68" height="34" rx="3" fill="#a8d08c" stroke="#3a6a2a" stroke-width="3"/><text x="0" y="8" text-anchor="middle" font-family="Inter" font-weight="800" font-size="20" fill="#24481a">$20</text>'
    coin = f'<circle r="15" fill="{GOLD}" stroke="#7a5a10" stroke-width="3"/><text x="0" y="6" text-anchor="middle" font-family="Inter" font-weight="800" font-size="15" fill="#6a4a10">$</text>'
    flows_svg, flows_js = [], []
    t_lau, t_onl, t_sto, t_los, t_ord, t_20, t_cos, t_25, t_del = (W("launching", 149), W("online", 149.8), W("store", 150.2), W("loses", 151.3), W("order.", 152.8),
                                                                   W("$20", 154), W("costs", 155.1), W("$25", 155.6), W("deliver.", 157.3))
    # "loses money": a preview, three coins leak out of the till
    s_, j_ = X.flow(sid, f"{sid}-lk", "M730,700 C730,760 735,800 740,850", 3, coin, t_los - .1, a, .3, .6, "power1.in"); flows_svg.append(s_); flows_js.append(j_)
    # "each $20 sale": the note travels from the customer to the till
    s_, j_ = X.flow(sid, f"{sid}-nt", "M260,600 C380,470 560,500 720,610", 1, note, t_20 - .25, a, .1, .8, "power1.inOut"); flows_svg.append(s_); flows_js.append(j_)
    # "costs $25": coins leave the till for each station in turn, as the box passes it
    T = [t_cos - .2 + i * .7 for i in range(3)]
    for i, (x, t) in enumerate(zip(SC, T)):
        s_, j_ = X.flow(sid, f"{sid}-c{i}", f"M730,600 C{(730 + x) / 2:.0f},{380 - i * 20} {x - 40},{420} {x},{560}", 3, coin, t, a, .1, .55, "power1.inOut")
        flows_svg.append(s_); flows_js.append(j_)
    fsvg = f'<svg class="full" viewBox="0 0 1920 1080" style="pointer-events:none">{"".join(flows_svg)}</svg>'
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#16203a,#070a12)") + belt + store + cust + till + st + box + led + fsvg + grain(sid, .12)
            + EF.badge("EXPLAINER", "The narration's example · the cost breakdown is illustrative", 56, 30))
    money = "(v < 0 ? '−$' : v > 0 ? '+$' : '$') + Math.abs(Math.round(v))"
    js_ = [rev(f"#{sid}-st", {"scaleY": 0, "opacity": 0, "transformOrigin": "50% 0%"}, {"scaleY": 1, "opacity": 1, "transformOrigin": "50% 0%"}, t_lau - .15, a, .55, "power3.out"),
           f"tl.set('#{sid}-open', {{ textContent: 'CLOSED', backgroundColor: '#888' }}, {a:.3f}); tl.set('#{sid}-open', {{ textContent: 'OPEN', backgroundColor: '#2a8a4a' }}, {t_onl:.3f});",
           rev(f"#{sid}-open", {"scale": 1}, {"scale": 1.25}, t_onl, a, .25, "back.out(3)"),
           f"tl.set('#{sid} .it', {{ opacity: 0, y: 12 }}, {a:.3f}); tl.to('#{sid} .it', {{ opacity: 1, y: 0, duration: .25, stagger: .12 }}, {t_sto - .1:.3f});",
           rev(f"#{sid}-ti, #{sid}-cu", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_sto + .2, a, .4),
           # "every order": the button is pressed and a carton is packed
           rev(f"#{sid}-buy", {"backgroundColor": "#e0e0e0"}, {"backgroundColor": "#ffe060"}, t_ord - .35, a, .15),
           rev(f"#{sid}-box", {"opacity": 0, "scale": .3, "y": -40}, {"opacity": 1, "scale": 1, "y": 0}, t_ord - .2, a, .45, "back.out(1.8)"),
           rev(f"#{sid}-led", {"opacity": 0, "y": -16}, {"opacity": 1, "y": 0}, t_20 - .45, a, .4),
           count(f"{sid}-tv", 0, PRICE, t_20 + .5, .35, money), count(f"{sid}-pr", 0, PRICE, t_20 + .5, .35, "'$' + Math.round(v)"),
           count(f"{sid}-net", 0, PRICE, t_20 + .5, .35, money),
           *flows_js]
    run = 0
    for i, ((n, v), x, t) in enumerate(zip(COST_PARTS, SC, T)):
        js_ += [f"tl.to('#{sid}-box', {{ x: {x - 60 - 850}, duration: .45, ease: 'power2.inOut' }}, {t:.3f});",
                mv(f"#{sid}-s{i}", {"opacity": 1}, t, .3),
                count(f"{sid}-sv{i}", 0, -v, t + .2, .5, "'−$' + Math.abs(Math.round(v))"),
                count(f"{sid}-cst", run, run + v, t + .2, .5, "'$' + Math.round(v)"),
                count(f"{sid}-net", PRICE - run, PRICE - run - v, t + .2, .5, money),
                count(f"{sid}-tv", PRICE - run, PRICE - run - v, t + .2, .5, money)]
        run += v
    js_ += [f"tl.set('#{sid}-tv, #{sid}-net', {{ color: '{GREEN}' }}, {a:.3f}); tl.to('#{sid}-tv, #{sid}-net', {{ color: '{CORAL}', duration: .3 }}, {T[2] + .45:.3f});",
            rev(f"#{sid}-net", {"scale": 1}, {"scale": 1.25}, t_del - .1, a, .3, "back.out(3)"),
            f"tl.to('#{sid}-box', {{ x: 1700 - 850, opacity: 0, duration: .5, ease: 'power2.in' }}, {t_del + .2:.3f});"]
    _ = t_25
    return html, "\n".join(js_)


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
    """the boom's loop, staged on its words: expansion → orders → bigger losses; investors' coins flow in; the
    valuation rises anyway"""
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
    coin = f'<circle r="16" fill="{GOLD}" stroke="#7a5a10" stroke-width="3"/><text x="0" y="6" text-anchor="middle" font-family="Inter" font-weight="800" font-size="16" fill="#6a4a10">$</text>'
    t_boo, t_exp, t_att, t_inv, t_val, t_hig, t_more, t_big, t_los, t_yet, t_pri = (
        W("boom,", 165.55), W("expansion", 166.77), W("attract", 167.7), W("investment", 168.9), W("valuation", 171.1), W("higher.", 172.3),
        W("More", 173.36), W("bigger", 174.4), W("losses", 174.8), W("yet", 175.9), W("price", 176.5))
    fsvg, fjs = X.flow(sid, f"{sid}-cn", f"M{cx[2] + 215},150 C{cx[2] + 200},260 {cx[2] + 60},300 {cx[2]},{BASE - 40}", 7, coin, t_inv - .5, a, .28, .8, "power1.in")
    inv = (f'<div id="{sid}-inv" style="position:absolute;left:1430px;top:96px;width:390px;text-align:right;font:700 28px Inter;color:{GOLD};opacity:0">'
           f'new money from investors</div>')
    loop_ = (f'<div style="position:absolute;left:110px;top:150px;width:1300px;font:700 34px Inter;color:{CREAM}">'
             f'<span id="{sid}-q0" style="display:inline-block;opacity:0">more orders</span> <span id="{sid}-q1" style="display:inline-block;opacity:0">→ bigger losses</span> '
             f'<span id="{sid}-q2" style="display:inline-block;opacity:0;color:{GOLD}">→ a higher price</span></div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + f'<div style="position:absolute;left:110px;top:96px" class="kick">THE BOOM\'S LOGIC</div>'
            + html_bars + inv + loop_ + f'<svg class="full" viewBox="0 0 1920 1080">{fsvg}</svg>' + grain(sid, .12)
            + EF.badge("EXPLAINER", "Illustration · fictional figures; losses = orders × $5 · bars not to scale", 56, 30))
    fmt_o, fmt_l, fmt_v = ("Math.round(v).toLocaleString('en-US')", "v < .5 ? '0' : v >= 1000 ? '−$' + (v / 1000).toFixed(1) + 'M' : '−$' + Math.round(v) + 'K'",
                           "v >= 1000 ? '$' + (v / 1000).toFixed(1) + 'B' : '$' + Math.round(v) + 'M'")
    def grow(col, cid, v0, v1, f, t, fmt, dur=.8):
        return [count(f"{sid}-{cid}", v0, v1, t, dur, fmt), f"tl.to('#{sid}-{col}', {{ scaleY: {f:.3f}, duration: {dur}, ease: 'power2.inOut' }}, {t:.3f});"]
    js_ = [f"tl.set('#{sid}-ob, #{sid}-lb, #{sid}-vb', {{ scaleY: 0 }}, {a:.3f});",
           # "during the dot-com boom": the starting company, small
           *grow("ob", "o", 0, 10_000, .12, t_boo - .45, fmt_o), *grow("lb", "l", 0, 50, .12, t_boo - .25, fmt_l), *grow("vb", "v", 0, 50, .1, t_boo - .05, fmt_v),
           # "rapid expansion": orders grow, and the losses with them
           *grow("ob", "o", 10_000, 100_000, .4, t_exp - .1, fmt_o), *grow("lb", "l", 50, 500, .4, t_att - .2, fmt_l),
           # "additional investment": investors' coins travel into the company
           rev(f"#{sid}-inv", {"opacity": 0, "y": -10}, {"opacity": 1, "y": 0}, t_inv - .6, a, .4), fjs,
           # "valuation … even higher"
           *grow("vb", "v", 50, 200, .3, t_val - .2, fmt_v), *grow("vb", "v", 200, 400, .55, t_hig - .3, fmt_v),
           mv(f"#{sid}-inv", {"opacity": .35}, t_hig + .4, .5),
           # "more orders meant bigger losses and yet a higher price": the loop, phrase by phrase, each with its bar
           rev(f"#{sid}-q0", {"opacity": 0, "x": -14}, {"opacity": 1, "x": 0}, t_more - .1, a, .35), *grow("ob", "o", 100_000, 1_000_000, 1, t_more - .1, fmt_o),
           rev(f"#{sid}-q1", {"opacity": 0, "x": -14}, {"opacity": 1, "x": 0}, t_big - .1, a, .35), *grow("lb", "l", 500, 5_000, 1, t_los - .3, fmt_l),
           rev(f"#{sid}-q2", {"opacity": 0, "x": -14}, {"opacity": 1, "x": 0}, t_yet + .1, a, .35), *grow("vb", "v", 400, 2_000, 1, t_pri - .45, fmt_v, 1.3),
           rev(f"#{sid}-v", {"scale": 1}, {"scale": 1.15}, W("company.", 177.3) - .05, a, .35, "back.out(3)")]
    return html, "\n".join(js_)


def s04g(sid, a, b):
    """cost per order vs the $20 price as the company grows: the expectation is drawn as the company grows, then the
    two futures are drawn, each with a marker riding its tip"""
    X0, X1, Y0, Y1 = 260, 1660, 760, 300
    sy = lambda v: Y0 - (v - 10) / 20 * (Y0 - Y1)
    sx = lambda u: X0 + u * (X1 - X0)
    base = f"M{sx(0):.0f},{sy(25):.0f} C{sx(.15):.0f},{sy(25):.0f} {sx(.25):.0f},{sy(24.5):.0f} {sx(.35):.0f},{sy(24):.0f}"
    good = f"M{sx(.35):.0f},{sy(24):.0f} C{sx(.5):.0f},{sy(23):.0f} {sx(.65):.0f},{sy(18):.0f} {sx(1):.0f},{sy(16):.0f}"
    bad = f"M{sx(.35):.0f},{sy(24):.0f} C{sx(.5):.0f},{sy(24.6):.0f} {sx(.7):.0f},{sy(25.2):.0f} {sx(1):.0f},{sy(25):.0f}"
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs><mask id="{sid}-mk" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080">'
           f'<path id="{sid}-pem" pathLength="1" d="{good}" fill="none" stroke="#fff" stroke-width="16" stroke-dasharray="1 1" stroke-dashoffset="1"/></mask></defs>'
           f'<rect id="{sid}-pz" x="{X0}" y="{sy(20):.0f}" width="{X1 - X0}" height="{sy(10) - sy(20):.0f}" fill="rgba(63,191,122,.13)"/>'
           f'<line x1="{X0}" x2="{X1}" y1="{sy(20):.0f}" y2="{sy(20):.0f}" stroke="{GREEN}" stroke-width="4" stroke-dasharray="14 10"/>'
           f'<text x="{X1 + 16}" y="{sy(20) + 9:.0f}" class="ax" style="fill:{GREEN}">price $20</text>'
           f'<line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/><line x1="{X0}" x2="{X0}" y1="{Y1 - 20}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
           + "".join(f'<text x="{X0 - 16}" y="{sy(v) + 9:.0f}" text-anchor="end" class="ax">${v}</text>' for v in (10, 15, 20, 25, 30))
           + f'<text x="{X0}" y="{Y0 + 44}" text-anchor="start" class="ax">company size (orders) →</text>'
           f'<path id="{sid}-p0" pathLength="1" d="{base}" fill="none" stroke="{CORAL}" stroke-width="7" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-pe" d="{good}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-dasharray="16 12" mask="url(#{sid}-mk)"/>'
           f'<path id="{sid}-pg" pathLength="1" d="{good}" fill="none" stroke="{GREEN}" stroke-width="7" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-pb" pathLength="1" d="{bad}" fill="none" stroke="{CORAL}" stroke-width="7" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<circle id="{sid}-d0" cx="{sx(0):.0f}" cy="{sy(25):.0f}" r="12" fill="{CORAL}" stroke="{CREAM}" stroke-width="3" opacity="0"/>'
           f'<circle id="{sid}-de" cx="{sx(.35):.0f}" cy="{sy(24):.0f}" r="11" fill="{GOLD}" opacity="0"/>'
           f'<circle id="{sid}-dg" cx="{sx(.35):.0f}" cy="{sy(24):.0f}" r="12" fill="{GREEN}" stroke="{CREAM}" stroke-width="3" opacity="0"/>'
           f'<circle id="{sid}-db" cx="{sx(.35):.0f}" cy="{sy(24):.0f}" r="12" fill="{CORAL}" stroke="{CREAM}" stroke-width="3" opacity="0"/>'
           f'<g id="{sid}-sz" opacity="0"><path d="M0,-18 L-14,6 L14,6 Z" fill="{CREAM}"/></g></svg>')
    labs = (f'<div id="{sid}-le" style="position:absolute;left:{sx(.62):.0f}px;top:{sy(24.4):.0f}px;font:700 28px Inter;color:{GOLD};opacity:0">the expectation: costs fall with scale</div>'
            f'<div id="{sid}-ord" style="position:absolute;left:{sx(.35) - 100:.0f}px;top:{Y0 + 14}px;width:200px;text-align:center;font:700 24px Inter;color:{CREAM};opacity:0">10,000 orders</div>'
            f'<div id="{sid}-pl" style="position:absolute;left:{X0 + 20}px;top:{sy(12):.0f}px;font:700 26px Inter;color:#5fbf8a;opacity:0">below the line: profit on each order</div>'
            f'<div id="{sid}-lg" style="position:absolute;left:{sx(.7):.0f}px;top:{sy(16) + 18:.0f}px;font:700 28px Inter;color:{GREEN};opacity:0">reasonable: it did</div>'
            f'<div id="{sid}-lb" style="position:absolute;left:{sx(.66):.0f}px;top:{sy(25.2) - 60:.0f}px;font:700 28px Inter;color:{CORAL};opacity:0">speculation: it never did</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("COST TO DELIVER ONE ORDER", "Would profits follow?", 110, 80, 1500, 52)
            + svg + labs + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · two hypothetical companies", 56, 30))
    t_exp, t_onc, t_lar, t_pro, t_fol = W("expectation", 178.4), W("once", 180), W("large", 181.3), W("profits", 182.6), W("follow", 183.8)
    t_som, t_exp2, t_rea, t_som2, t_spe = W("sometimes", 185.1), W("expectation", 186.2), W("reasonable", 187.3), W("Sometimes,", 188.7), W("speculation", 190.8)
    d_e = t_fol + .1 - (t_onc - .1)
    js_ = [rev(f"#{sid}-d0", {"opacity": 0}, {"opacity": 1}, a + .15, a, .2),
           X.draw(f"#{sid}-p0", a + .2, a, 1.5, "power1.inOut"), X.ride(f"{sid}-p0", f"{sid}-d0", a + .2, a, 1.5, "power1.inOut"),
           rev(f"#{sid}-le", {"opacity": 0, "x": -16}, {"opacity": 1, "x": 0}, t_exp + .1, a, .45),
           # "once the company became large enough … profits would eventually follow": the expectation is drawn as the
           # company grows (orders counting along the size axis), ending below the $20 line on "follow"
           rev(f"#{sid}-de, #{sid}-ord", {"opacity": 0}, {"opacity": 1}, t_onc - .2, a, .2),
           X.draw(f"#{sid}-pem", t_onc - .1, a, d_e, "power1.inOut"), X.ride(f"{sid}-pe", f"{sid}-de", t_onc - .1, a, d_e, "power1.inOut"),
           X.ride(f"{sid}-pe", f"{sid}-ord", t_onc - .1, a, d_e, "power1.inOut", attr=False, dx=-100, dy=0).replace("q.y + 0", f"0 + {Y0 + 14}"),
           count(f"{sid}-ord", 10000, 1000000, t_onc - .1, d_e, "Math.round(v).toLocaleString('en-US') + ' orders'", "power1.inOut"),
           f"tl.set('#{sid}-pz', {{ scaleY: 0, transformOrigin: '50% 0%' }}, {a:.3f}); tl.fromTo('#{sid}-pz', {{ scaleY: 0 }}, {{ scaleY: 1, duration: .7, ease: 'power2.out', immediateRender: false }}, {t_pro - .2:.3f});",
           rev(f"#{sid}-pl", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_pro + .2, a, .4),
           # "sometimes that expectation": the expectation fades to a guide; the fork point is marked
           mv(f"#{sid}-le, #{sid}-ord", {"opacity": 0}, t_som - .1, .4),
           mv(f"#{sid}-pe, #{sid}-de", {"opacity": .35}, t_exp2 - .2, .5),
           rev(f"#{sid}-sz", {"opacity": 0, "x": sx(.35), "y": sy(24) - 26, "scale": .4}, {"opacity": 1, "x": sx(.35), "y": sy(24) - 26, "scale": 1}, t_som, a, .35, "back.out(3)"),
           # "reasonable": the green future is drawn, its marker crossing below $20
           rev(f"#{sid}-dg", {"opacity": 0}, {"opacity": 1}, t_rea - .75, a, .15),
           X.draw(f"#{sid}-pg", t_rea - .7, a, 1.3, "power1.inOut"), X.ride(f"{sid}-pg", f"{sid}-dg", t_rea - .7, a, 1.3, "power1.inOut"),
           rev(f"#{sid}-lg", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_rea + .3, a, .4),
           # "sometimes … little more than speculation": the red future crawls along, never crossing
           rev(f"#{sid}-db", {"opacity": 0}, {"opacity": 1}, t_som2 - .05, a, .15),
           X.draw(f"#{sid}-pb", t_som2, a, t_spe - t_som2 + .1, "power1.inOut"), X.ride(f"{sid}-pb", f"{sid}-db", t_som2, a, t_spe - t_som2 + .1, "power1.inOut"),
           rev(f"#{sid}-lb", {"opacity": 0, "y": -10}, {"opacity": 1, "y": 0}, t_spe, a, .45)]
    return html, "\n".join(js_)


def s04h(sid, a, b):
    """two share prices (the company that did, the company that never did) rising together until they are one line:
    each traced with a leading marker and a live price"""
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
    PA = [[round(sx(k), 1), round(sy(v), 1), round(v, 2)] for k, v in enumerate(pts_a)]
    PB = [[round(sx(k), 1), round(sy(v), 1), round(v, 2)] for k, v in enumerate(pts_b)]
    pa = "M" + " L".join(f"{x},{y}" for x, y, _ in PA)
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
           f'<path id="{sid}-a" d="M{PA[0][0]},{PA[0][1]}" fill="none" stroke="{GREEN}" stroke-width="7" stroke-linejoin="round"/>'
           f'<path id="{sid}-b" d="M{PB[0][0]},{PB[0][1]}" fill="none" stroke="{CORAL}" stroke-width="7" stroke-linejoin="round"/>'
           f'<path id="{sid}-c" pathLength="1" d="{pa}" fill="none" stroke="{GOLD}" stroke-width="9" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<circle id="{sid}-ha" cx="{PA[0][0]}" cy="{PA[0][1]}" r="11" fill="{GREEN}" stroke="{CREAM}" stroke-width="3" opacity="0"/>'
           f'<circle id="{sid}-hb" cx="{PB[0][0]}" cy="{PB[0][1]}" r="11" fill="{CORAL}" stroke="{CREAM}" stroke-width="3" opacity="0"/></svg>')
    tick = lambda i, P, col: (f'<div id="{sid}-p{i}" style="position:absolute;left:{P[0][0] + 18}px;top:{P[0][1] - 20}px;font:800 30px Inter;color:{col};opacity:0;white-space:nowrap">'
                              f'${P[0][2]:.2f}</div>')
    la = (f'<div id="{sid}-la" style="position:absolute;left:{X0}px;top:236px;padding:8px 14px;border:2px solid {GREEN};border-radius:8px;font:700 26px Inter;color:{GREEN};opacity:0">company A · costs falling</div>'
          f'<div id="{sid}-lb" style="position:absolute;left:{X0}px;top:300px;padding:8px 14px;border:2px solid {CORAL};border-radius:8px;font:700 26px Inter;color:{CORAL};opacity:0">company B · costs never falling</div>'
          f'<div id="{sid}-lc" style="position:absolute;left:{sx(30):.0f}px;top:{sy(pts_a[44]) - 150:.0f}px;font:700 34px Inter;color:{GOLD};white-space:nowrap"><span id="{sid}-lct"></span></div>')
    html = (bg("radial-gradient(ellipse 58% 64% at 52% 54%,#1c2a46,#0b111e 64%,#05070d)") + head("TWO SHARE PRICES", "Rising prices hide the difference", 110, 80, 1500, 52)
            + svg + tick("a", PA, GREEN) + tick("b", PB, CORAL) + la + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration · two hypothetical companies", 56, 30))
    t_sto, t_ris, t_dis, t_two, t_dif = W("stock", 192.5), W("rising,", 193.97), W("distinguishing", 195.33), W("two", 196.45), W("difficult.", 198.15)
    on = lambda i: (f"const h = document.getElementById('{sid}-h{i}'), p = document.getElementById('{sid}-p{i}'); h.setAttribute('cx', x); h.setAttribute('cy', y);"
                    f" p.style.left = (x + 18) + 'px'; p.style.top = (y - {20 if i == 'a' else -2}) + 'px'; p.textContent = '$' + v.toFixed(2);")
    dur = t_dif - .1 - (a + .15)
    js_ = [rev(f"#{sid}-ha, #{sid}-hb, #{sid}-pa, #{sid}-pb", {"opacity": 0}, {"opacity": 1}, a + .05, a, .25),
           rev(f"#{sid}-la, #{sid}-lb", {"opacity": 0, "x": -12}, {"opacity": 1, "x": 0}, t_sto - .1, a, .4),
           X.trace(f"{sid}-a", PA, a + .15, dur, "power1.in", on("a")), X.trace(f"{sid}-b", PB, a + .15, dur, "power1.in", on("b")),
           # "distinguishing between the two": the labels slide together and blur into one
           mv(f"#{sid}-la", {"y": 32, "opacity": 0, "filter": "blur(6px)"}, t_dis - .1, 1.4, "power1.inOut"),
           mv(f"#{sid}-lb", {"y": -32, "opacity": 0, "filter": "blur(6px)"}, t_dis - .1, 1.4, "power1.inOut"),
           f"tl.set('#{sid}-la, #{sid}-lb', {{ filter: 'blur(0px)', y: 0 }}, {a:.3f});",
           mv(f"#{sid}-pb", {"opacity": 0}, t_two, .5),
           # "difficult": one gold line; which is which?
           X.draw(f"#{sid}-c", t_dif - .5, a, .8, "power1.inOut"),
           mv(f"#{sid}-ha, #{sid}-hb", {"fill": GOLD}, t_dif - .2, .4), mv(f"#{sid}-pa", {"color": GOLD}, t_dif - .2, .4),
           X.type_on(f"{sid}-lct", "which is which?", t_dif + .05, .6)]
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
    """1999 on the Nasdaq, day by day: 2,192.69 → 4,069.31 (DATA). The chart builds on "NASDAQ composite"; the line is
    traced day by day with the bracket and the percentage riding its tip"""
    X0, X1, Y0, Y1, VM = 260, 1330, 790, 320, 4500
    d, S, sx, sy = nq_path(date(1998, 12, 31), date(1999, 12, 31), X0, X1, Y0, Y1, VM)
    v0, v1 = S[0][1], S[-1][1]
    assert (round(v0, 2), round(v1, 2)) == (2192.69, 4069.31)
    PTS = [[round(sx(t), 1), round(sy(v), 1), round(v, 2)] for t, v in S]
    grid = "".join(f'<line class="gl" x1="{X0}" x2="{X1}" y1="{sy(v):.0f}" y2="{sy(v):.0f}" stroke="#1e2a3e" stroke-width="2"/>'
                   f'<text class="gt" x="{X0 - 16}" y="{sy(v) + 9:.0f}" text-anchor="end">{v:,}</text>' for v in (0, 1000, 2000, 3000, 4000))
    mon = "".join(f'<text class="gt" x="{sx(date(1999, m, 1)):.0f}" y="{Y0 + 40}" text-anchor="middle">{n}</text>'
                  for m, n in ((1, "Jan 1999"), (4, "Apr"), (7, "Jul"), (10, "Oct")))
    BX = X1 + 40
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><g class="ax">{grid}{mon}</g>'
           f'<path id="{sid}-ref" d="M{X0},{sy(v0):.0f} H{X1}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="10 10" mask="url(#{sid}-rm)"/>'
           f'<mask id="{sid}-rm" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080">' + X.path(f"{sid}-rmp", f"M{X0},{sy(v0):.0f} H{X1}", "#fff", 12) + '</mask>'
           f'<path id="{sid}-ln" d="M{PTS[0][0]},{PTS[0][1]}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round"/>'
           f'<circle id="{sid}-s0" cx="{PTS[0][0]}" cy="{PTS[0][1]}" r="11" fill="{CREAM}"/>'
           f'<g id="{sid}-br" opacity="0"><line id="{sid}-bs" x1="{BX}" x2="{BX}" y1="{sy(v0):.0f}" y2="{sy(v0):.0f}" stroke="{GREEN}" stroke-width="6"/>'
           f'<path id="{sid}-bh" d="M-14,18 L0,0 L14,18" transform="translate({BX},{sy(v0):.0f})" fill="none" stroke="{GREEN}" stroke-width="6"/>'
           f'<line id="{sid}-bt" x1="{PTS[0][0]}" x2="{BX}" y1="{PTS[0][1]}" y2="{PTS[0][1]}" stroke="{GREEN}" stroke-width="2" stroke-dasharray="4 8" opacity=".7"/></g>'
           f'<circle id="{sid}-hd" cx="{PTS[0][0]}" cy="{PTS[0][1]}" r="11" fill="{GOLD}" opacity="0"/></svg>')
    labs = (f'<div id="{sid}-sl" style="position:absolute;left:{sx(S[0][0]) + 20:.0f}px;top:{sy(v0) + 20:.0f}px;font:600 26px Inter;color:{CREAM}">31 Dec 1998<br><b style="font-size:34px">2,192.69</b></div>'
            f'<div id="{sid}-el" style="position:absolute;left:{X1 - 230}px;top:{sy(v1) - 110:.0f}px;font:600 26px Inter;color:{GOLD};text-align:right;width:220px;opacity:0">31 Dec 1999<br><b style="font-size:34px">4,069.31</b></div>'
            f'<div id="{sid}-dt" style="position:absolute;left:{PTS[0][0] - 60}px;top:{PTS[0][1] - 52}px;width:120px;text-align:center;font:700 22px Inter;color:{MUTED};opacity:0;white-space:nowrap"></div>'
            f'<div id="{sid}-pw" style="position:absolute;left:{BX + 40}px;top:{sy(v0) - 70:.0f}px;opacity:0"><div id="{sid}-pc" style="font:800 96px Fraunces;color:{GREEN}">+0.0%</div>'
            f'<div style="font:600 26px Inter;color:{CREAM}">in one year</div></div>'
            f'<div style="position:absolute;left:{X0 + 30}px;top:250px;width:900px;height:60px;overflow:hidden"><div id="{sid}-tw" style="width:0;height:60px;overflow:hidden">'
            f'<div id="{sid}-tg" style="width:max-content;padding:10px 18px;border:2px solid #3a4a66;border-radius:8px;font:600 26px Inter;color:{CREAM};white-space:nowrap">'
            f'an index heavily weighted toward <b id="{sid}-tk" style="color:{GOLD}">technology</b> stocks</div></div></div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("THE NASDAQ COMPOSITE", "1999, one trading day at a time", 110, 96, 1500, 48)
            + f'<div class="srcl" style="left:110px;top:196px">Daily closing values · Source: Nasdaq (COMP)</div>'
            + svg + labs + grain(sid, .12) + EF.badge("DATA", "Nasdaq Composite, daily closes", 56, 30))
    t_nq, t_hea, t_tec, t_cl, t_86, t_al = W("NASDAQ", 207.55), W("heavily", 209), W("technology", 210.3), W("climbed", 212.1), W("86%", 212.9), W("alone.", 216)
    dates = [t.strftime("%b %Y") for t, _ in S]
    on = (f"const h = document.getElementById('{sid}-hd'), bs = document.getElementById('{sid}-bs'), bh = document.getElementById('{sid}-bh'),"
          f" bt = document.getElementById('{sid}-bt'), pc = document.getElementById('{sid}-pc'), dt = document.getElementById('{sid}-dt'), pw = document.getElementById('{sid}-pw');"
          f" h.setAttribute('cx', x); h.setAttribute('cy', y); bs.setAttribute('y2', y); bh.setAttribute('transform', 'translate({BX},' + y + ')' + (y > {sy(v0):.1f} ? ' scale(1,-1)' : ''));"
          f" bt.setAttribute('x1', x + 14); bt.setAttribute('y1', y); bt.setAttribute('y2', y); pw.style.top = (Math.min(y, {sy(v0):.1f}) + ({sy(v0):.1f} - Math.min(y, {sy(v0):.1f})) / 2 - 70) + 'px';"
          f" const p = (v / {v0} - 1) * 100; pc.textContent = (p < 0 ? '−' : '+') + Math.abs(p).toFixed(1) + '%';"
          f" dt.textContent = {js(dates)}[Math.min({len(dates) - 1}, Math.round(u * {len(dates) - 1}))]; dt.style.left = (x - 60) + 'px'; dt.style.top = (y - 52) + 'px';")
    js_ = [# "The NASDAQ composite": the chart builds, gridline by gridline, and the start point is set down
           f"tl.set('#{sid} .gl', {{ scaleX: 0, transformOrigin: '0% 50%' }}, {a:.3f}); tl.to('#{sid} .gl', {{ scaleX: 1, duration: .5, stagger: .08, ease: 'power2.out' }}, {t_nq - .2:.3f});",
           f"tl.set('#{sid} .gt', {{ opacity: 0 }}, {a:.3f}); tl.to('#{sid} .gt', {{ opacity: 1, duration: .3, stagger: .05 }}, {t_nq:.3f});",
           X.draw(f"#{sid}-rmp", W("stocks,", 210.85) - .1, a, 1.1, "power1.inOut"),
           rev(f"#{sid}-s0", {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "transformOrigin": "50% 50%"}, t_nq + .5, a, .35, "back.out(3)"),
           rev(f"#{sid}-sl", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_nq + .7, a, .4),
           # "heavily influenced by technology stocks": the tag writes on; "technology" lights up
           X.write(f"#{sid}-tw", 900, t_hea - .05, a, 1.0, "power1.inOut"),
           rev(f"#{sid}-tk", {"textShadow": "0 0 0px rgba(232,182,76,0)"}, {"textShadow": "0 0 18px rgba(232,182,76,.9)"}, t_tec, a, .4),
           # "had climbed roughly 86% in 1999 alone": traced day by day; the bracket and the percentage ride the tip
           rev(f"#{sid}-hd, #{sid}-br, #{sid}-pw, #{sid}-dt", {"opacity": 0}, {"opacity": 1}, t_cl - .3, a, .25),
           X.trace(f"{sid}-ln", PTS, t_cl - .2, t_al - t_cl + .3, "none", on),
           mv(f"#{sid}-dt", {"opacity": 0}, t_al + .1, .3),
           rev(f"#{sid}-el", {"opacity": 0, "y": -10}, {"opacity": 1, "y": 0}, t_al + .05, a, .4),
           rev(f"#{sid}-pc", {"scale": 1}, {"scale": 1.12}, t_al + .1, a, .3, "back.out(3)")]
    _ = t_86
    return html, "\n".join(js_)


# ── the cash reservoir (s05c, s06b): one time-driven state for level, tag, charts and counters ───────────────────
TK = dict(x0=710, x1=1030, cx=870, rx=160, ry=30, yT=290, yB=700)       # glass cylinder; level l in 0..1 of $50M
TK_FULL_M = 50


def _interp_js():
    """K = [[t, v, mode], …]; mode 's' smoothstep, else linear (from the previous key)"""
    return ("const I = (K, t) => { if (t <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) { if (t <= K[i][0]) {"
            " let w = (t - K[i - 1][0]) / Math.max(1e-6, K[i][0] - K[i - 1][0]); if (K[i][2] === 's') w = w * w * (3 - 2 * w);"
            " return K[i - 1][1] + (K[i][1] - K[i - 1][1]) * w; } } return K[K.length - 1][1]; };")


def _interp(K, t):
    if t <= K[0][0]:
        return K[0][1]
    for i in range(1, len(K)):
        if t <= K[i][0]:
            w = (t - K[i - 1][0]) / max(1e-6, K[i][0] - K[i - 1][0])
            if K[i][2] == "s":
                w = w * w * (3 - 2 * w)
            return K[i - 1][1] + (K[i][1] - K[i - 1][1]) * w
    return K[-1][1]


def reservoir(sid, flows_svg, title_k, title):
    """a lit glass cylinder on a floor, its pipes joined to it with flanges, chevrons showing each pipe's direction"""
    x0, x1, cx, rx, ry, yT, yB = (TK[k] for k in ("x0", "x1", "cx", "rx", "ry", "yT", "yB"))
    body = f"M{x0},{yT} L{x0},{yB} A{rx},{ry} 0 0 0 {x1},{yB} L{x1},{yT} A{rx},{ry} 0 0 0 {x0},{yT} Z"
    defs = (f'<defs><linearGradient id="{sid}-glass" x1="0" x2="1"><stop offset="0" stop-color="#0c1220" stop-opacity=".9"/><stop offset=".45" stop-color="#1a2640" stop-opacity=".55"/>'
            f'<stop offset="1" stop-color="#070b14" stop-opacity=".95"/></linearGradient>'
            f'<linearGradient id="{sid}-liq" x1="0" x2="1"><stop offset="0" stop-color="#7a5410"/><stop offset=".38" stop-color="#e9b84e"/><stop offset=".55" stop-color="#f6d27a"/>'
            f'<stop offset="1" stop-color="#6a460c"/></linearGradient>'
            f'<radialGradient id="{sid}-surfg" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#fff0c0"/><stop offset=".6" stop-color="#f0c460"/><stop offset="1" stop-color="#b88420"/></radialGradient>'
            f'<linearGradient id="{sid}-hl" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="{sid}-ph" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2c3850"/><stop offset=".35" stop-color="#8090ac"/><stop offset=".55" stop-color="#55627c"/><stop offset="1" stop-color="#1c2436"/></linearGradient>'
            f'<linearGradient id="{sid}-pvg" x1="0" x2="1"><stop offset="0" stop-color="#2c3850"/><stop offset=".35" stop-color="#8090ac"/><stop offset=".55" stop-color="#55627c"/><stop offset="1" stop-color="#1c2436"/></linearGradient>'
            f'<radialGradient id="{sid}-glow"><stop offset="0" stop-color="#e8b64c" stop-opacity=".45"/><stop offset="1" stop-color="#e8b64c" stop-opacity="0"/></radialGradient>'
            f'<filter id="{sid}-blur"><feGaussianBlur stdDeviation="14"/></filter>'
            f'<clipPath id="{sid}-clip"><path d="{body}"/></clipPath></defs>')
    hpipe = lambda xa, xb, y, h, d: (f'<rect x="{xa}" y="{y - h / 2}" width="{xb - xa}" height="{h}" fill="url(#{sid}-ph)"/>'
                                     + "".join(f'<path d="M{x - 6},{y - 7} L{x + 3 * d},{y} L{x - 6},{y + 7}" fill="none" stroke="{CORAL if d > 0 else GREEN}" stroke-width="3" opacity=".75" transform="{"" if d > 0 else f"rotate(180 {x} {y})"}"/>'
                                               for x in range(int(xa) + 40, int(xb) - 20, 52)))
    flange = lambda x, y, w, h: f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="3" fill="#8a98b4" stroke="#2a3246" stroke-width="2"/>'
    outs = [("advertising", 470), ("employees", 570), ("infrastructure", 670)]
    pipes = (hpipe(430, x0, 440, 22, -1) + flange(x0, 440, 14, 36)                                             # revenue in (left)
             + "".join(hpipe(x1, 1180, y, 30, 1) + flange(x1, y, 14, 46) + flange(1180, y, 12, 44) for _, y in outs)
             + f'<rect x="912" y="128" width="36" height="{yT - 128 + 4}" fill="url(#{sid}-pvg)"/>'
             + "".join(f'<path d="M{930 - 8},{y - 6} L930,{y + 4} L{930 + 8},{y - 6}" fill="none" stroke="{GOLD}" stroke-width="3" opacity=".8"/>' for y in (240, 268))
             + flange(930, yT - 4, 54, 12) + flange(930, 128, 50, 12))
    labels = (f'<text x="430" y="418" font-family="Inter" font-weight="700" font-size="28" fill="{GREEN}">revenue</text>'
              + "".join(f'<text x="1198" y="{y + 10}" font-family="Inter" font-weight="700" font-size="29" fill="{CREAM}">{n}</text>' for n, y in outs)
              + f'<text x="972" y="166" font-family="Inter" font-weight="700" font-size="29" fill="{GOLD}">investors\' money</text>'
              + f'<text id="{sid}-vs" x="972" y="200" font-family="Inter" font-weight="700" font-size="22" fill="{MUTED}" letter-spacing="2">VALVE CLOSED</text>'
              + "".join(f'<line x1="{x0 - 16}" x2="{x0 - 2}" y1="{yB - f * (yB - yT)}" y2="{yB - f * (yB - yT)}" stroke="#6a7690" stroke-width="3"/>'
                        f'<text x="{x0 - 22}" y="{yB - f * (yB - yT) + 7}" text-anchor="end" font-family="Inter" font-weight="600" font-size="20" fill="{MUTED}">${int(f * TK_FULL_M)}M</text>'
                        for f in (0, .5, 1)))
    valve = (f'<g id="{sid}-vw" transform="translate(930,200)"><circle r="30" fill="none" stroke="#c8d2e6" stroke-width="6"/>'
             + "".join(f'<line x1="0" y1="0" x2="{27 * math.cos(k * math.pi / 2):.1f}" y2="{27 * math.sin(k * math.pi / 2):.1f}" stroke="#c8d2e6" stroke-width="5"/>' for k in range(4))
             + '<circle r="8" fill="#c8d2e6"/></g>')
    tank_svg = (f'<ellipse cx="{cx}" cy="{yB + 18}" rx="250" ry="40" fill="#000" opacity=".6" filter="url(#{sid}-blur)"/>'
                f'<ellipse id="{sid}-glo" cx="{cx}" cy="{yB - 120}" rx="300" ry="260" fill="url(#{sid}-glow)" opacity=".6"/>'
                f'<path d="{body}" fill="url(#{sid}-glass)"/>'
                f'<g clip-path="url(#{sid}-clip)"><rect id="{sid}-liqr" x="{x0}" y="{yB}" width="{x1 - x0}" height="{ry + 4}" fill="url(#{sid}-liq)"/>'
                + "".join(f'<line x1="{x0}" x2="{x1}" y1="{yB - f * (yB - yT)}" y2="{yB - f * (yB - yT)}" stroke="#000" stroke-opacity=".18" stroke-width="2"/>' for f in (.25, .5, .75))
                + f'</g><ellipse id="{sid}-surf" cx="{cx}" cy="{yB}" rx="{rx - 2}" ry="{ry - 2}" fill="url(#{sid}-surfg)" opacity="0"/>'
                f'<rect x="{x0 + 34}" y="{yT + 10}" width="34" height="{yB - yT}" fill="url(#{sid}-hl)"/>'
                f'<rect x="{x1 - 70}" y="{yT + 30}" width="14" height="{yB - yT - 40}" fill="url(#{sid}-hl)" opacity=".6"/>'
                f'<path d="M{x0},{yT} L{x0},{yB} A{rx},{ry} 0 0 0 {x1},{yB} L{x1},{yT}" fill="none" stroke="#9aa8c4" stroke-width="4"/>'
                f'<ellipse cx="{cx}" cy="{yT}" rx="{rx}" ry="{ry}" fill="#1a2234" fill-opacity=".85" stroke="#aab6ce" stroke-width="5"/>'
                f'<ellipse cx="{cx}" cy="{yB}" rx="{rx}" ry="{ry}" fill="none" stroke="#9aa8c4" stroke-width="2" stroke-dasharray="6 8" opacity=".5"/>')
    svg = f'<svg class="full" viewBox="0 0 1920 1080">{defs}{tank_svg}{pipes}{flows_svg}{valve}{labels}</svg>'
    tag = (f'<div id="{sid}-tag" style="position:absolute;left:{cx}px;top:{yB - 70}px;transform:translateX(-50%);padding:6px 16px;background:rgba(8,12,20,.86);'
           f'border:2px solid {GOLD};border-radius:8px;font:800 30px Inter;color:{CREAM};white-space:nowrap;letter-spacing:.04em">CASH · <span id="{sid}-tagv">$0M</span></div>'
           f'<div style="position:absolute;left:{x0}px;top:{yB + 46}px;width:{x1 - x0}px;text-align:center;font:700 27px Inter;color:{CREAM}">ClickWave.com <span style="color:{MUTED};font-weight:600">(fictional)</span></div>')
    spark = lambda k, top, lab, col: (f'<div style="position:absolute;left:1440px;top:{top}px;width:380px;height:190px;background:linear-gradient(180deg,#121c2e,#0b111d);'
                                      f'border:2px solid #2a3a56;border-radius:12px;box-shadow:0 18px 40px rgba(0,0,0,.45)">'
                                      f'<div style="position:absolute;left:20px;top:14px;font:700 20px Inter;color:{MUTED};letter-spacing:.12em">{lab}</div>'
                                      f'<div style="position:absolute;left:20px;top:40px;display:flex;align-items:baseline;gap:14px"><span id="{sid}-{k}v" style="font:800 50px Fraunces;color:{col}"></span>'
                                      f'<span id="{sid}-{k}c" style="font:800 26px Inter;color:{col}"></span></div>'
                                      f'<svg style="position:absolute;left:20px;top:110px" width="340" height="66" viewBox="0 0 340 66"><line x1="0" x2="340" y1="64" y2="64" stroke="#2a3650" stroke-width="2"/>'
                                      f'<path id="{sid}-{k}l" d="M0,0" fill="none" stroke="{col}" stroke-width="4" stroke-linejoin="round"/><circle id="{sid}-{k}d" r="6" fill="{CREAM}"/></svg></div>')
    panel = spark("p", 250, "CLKW SHARE PRICE", GREEN) + spark("c", 466, "CASH IN THE BANK", GOLD)
    html = (bg("radial-gradient(ellipse 52% 62% at 47% 50%,#1e2c48,#0b111e 62%,#05070d)") + head(title_k, title, 110, 96, 740, 48) + svg + tag + panel)
    return html


def reservoir_drive(sid, a, b, LV, PR, extra_js=""):
    """drive the level, tag, both charts and their counters from one tween over [a, b]; LV level keys (0..1 of $50M),
    PR price keys ($); extra_js runs each update with t and l"""
    x0, x1, cx, rx, ry, yT, yB = (TK[k] for k in ("x0", "x1", "cx", "rx", "ry", "yT", "yB"))
    pmax = max(v for _, v, _ in PR) * 1.1
    l0, p0 = LV[0][1], PR[0][1]
    return (f"(() => {{ {_interp_js()} const LV = {js(LV)}, PR = {js(PR)}, g = id => document.getElementById('{sid}-' + id), o = {{ t: {a} }};"
            f" const liq = g('liqr'), surf = g('surf'), tag = g('tag'), tv = g('tagv'), glo = g('glo');"
            f" const pl = g('pl'), cl = g('cl'), pd = g('pd'), cd = g('cd'), pv = g('pv'), pc = g('pc'), cv = g('cv'), cc = g('cc');"
            f" const sx = t => (t - {a}) / {b - a} * 340, syp = v => 62 - v / {pmax} * 56, syc = l => 62 - l * 56;"
            f" const f = () => {{ const t = o.t, l = Math.max(0, I(LV, t)), p = I(PR, t), y = {yB} - l * {yB - yT};"
            f" liq.setAttribute('y', y); liq.setAttribute('height', {yB + ry + 4} - y); surf.setAttribute('cy', y); surf.setAttribute('opacity', l > .004 ? 1 : 0); liq.setAttribute('opacity', l > .004 ? 1 : 0);"
            f" glo.setAttribute('opacity', (.15 + .55 * l).toFixed(3));"
            f" tag.style.top = Math.max({yT + 40}, Math.min({yB - 70}, y - 64)) + 'px';"
            f" const m = l * {TK_FULL_M}; tv.textContent = m < .05 ? '$0' : '$' + m.toFixed(1) + 'M'; tag.style.borderColor = m < .05 ? '{CORAL}' : (l < .25 ? '#e8884c' : '{GOLD}');"
            f" tag.style.color = m < .05 ? '{CORAL}' : '{CREAM}';"
            f" let dp = '', dc = ''; for (let s = {a}; s < t; s += .1) {{ dp += (dp ? 'L' : 'M') + sx(s).toFixed(1) + ',' + syp(I(PR, s)).toFixed(1); dc += (dc ? 'L' : 'M') + sx(s).toFixed(1) + ',' + syc(Math.max(0, I(LV, s))).toFixed(1); }}"
            f" dp += (dp ? 'L' : 'M') + sx(t).toFixed(1) + ',' + syp(p).toFixed(1); dc += (dc ? 'L' : 'M') + sx(t).toFixed(1) + ',' + syc(l).toFixed(1);"
            f" pl.setAttribute('d', dp); cl.setAttribute('d', dc); pd.setAttribute('cx', sx(t)); pd.setAttribute('cy', syp(p)); cd.setAttribute('cx', sx(t)); cd.setAttribute('cy', syc(l));"
            f" pv.textContent = '$' + Math.round(p); cv.textContent = m < .05 ? '$0' : '$' + m.toFixed(1) + 'M';"
            f" const rp = (p / {p0} - 1) * 100, rc = (l / {l0} - 1) * 100;"
            f" pc.textContent = Math.abs(rp) < .5 ? '' : (rp > 0 ? '▲ +' : '▼ −') + Math.abs(Math.round(rp)) + '%'; pc.style.color = rp >= 0 ? '{GREEN}' : '{CORAL}'; pv.style.color = rp >= -.5 ? '{GREEN}' : '{CORAL}';"
            f" cc.textContent = Math.abs(rc) < .5 ? '' : (rc > 0 ? '▲ +' : '▼ −') + Math.abs(Math.round(rc)) + '%'; cc.style.color = rc >= 0 ? '{GREEN}' : '{CORAL}';"
            f" cl.setAttribute('stroke', l < .25 ? '{CORAL}' : '{GOLD}'); cv.style.color = l < .25 ? '{CORAL}' : '{GOLD}'; {extra_js} }};"
            f" f(); tl.set(o, {{ t: {a}, onUpdate: f }}, {a:.3f});"
            f" tl.fromTo(o, {{ t: {a} }}, {{ t: {b}, duration: {b - a:.3f}, ease: 'none', immediateRender: false, onUpdate: f }}, {a:.3f}); }})();")


def valve_js(sid, t_switch, opens):
    a_, b_ = ("VALVE CLOSED", "VALVE OPEN") if opens else ("VALVE OPEN", "VALVE CLOSED")
    ca, cb = (MUTED, GOLD) if opens else (GOLD, CORAL)
    return (f"{{ const vs = document.getElementById('{sid}-vs'), on = t >= {t_switch:.3f}; vs.textContent = on ? '{b_}' : '{a_}';"
            f" vs.setAttribute('fill', on ? '{cb}' : '{ca}'); }}")


BUNDLE = '<rect x="-16" y="-10" width="32" height="20" rx="3" fill="#e8b64c" stroke="#6a4c10" stroke-width="2"/><rect x="-4" y="-10" width="8" height="20" fill="#f8e8b8"/>'
COIN_OUT = '<circle r="10" fill="#e8b64c" stroke="#6a4c10" stroke-width="2.5"/><circle r="4" fill="none" stroke="#6a4c10" stroke-width="1.5"/>'
COIN_REV = f'<circle r="8" fill="{GREEN}" stroke="#d8f6e4" stroke-width="2"/>'
OUT_Y = (470, 570, 670)


def tank_flows(sid, plan):
    """plan: list of (name, kind, at, every, until, dur) → svg, js. kind: inv / rev / out0..2. Tokens emitted from `at`
    every `every` s until `until` (the last emission)."""
    svg, jsx = "", []
    for name, kind, at, every, until, dur in plan:
        if kind == "inv":
            d = f"M930,118 L930,{TK['yT'] + 40}"
            tok = BUNDLE
        elif kind == "rev":
            d = f"M420,440 L{TK['x0'] + 30},440"
            tok = COIN_REV
        else:
            y = OUT_Y[int(kind[-1])]
            d = f"M{TK['x1'] - 20},{y} L1186,{y}"
            tok = COIN_OUT
        n = max(1, int((until - at) / every) + 1)
        s, j = X.flow(sid, f"{sid}-{name}", d, n, tok, at, at, every, dur, "none")
        svg += s
        jsx.append(j)
    return svg, "\n".join(jsx)


def s05c(sid, a, b):
    """beneath a rising share price: the company's cash drains through three open pipes while the price climbs;
    investors' money refills it. Level, tag, both contrast charts and counters run off one clock (EXPLAINER)"""
    t_ris, t_str, t_spe = W("rising", 218.27), W("struggling.", 221.25), W("spending", 222.56)
    t_ad, t_em, t_inf, t_rev, t_inv = W("advertising,", 223.84), W("employees", 225.18), W("infrastructure", 226.08), W("revenue", 228.26), W("investors", 232.65)
    fl_svg, fl_js = tank_flows(sid, [("o0", "out0", t_spe, .34, b, 1.1), ("o1", "out1", t_em - .1, .34, b, 1.1), ("o2", "out2", t_inf - .1, .34, b, 1.1),
                                     ("rv", "rev", t_rev - .1, 1.1, b, 1.8), ("iv", "inv", t_inv - .25, .2, b, .8)])
    LV = [[a, .62, "l"], [t_spe + .8, .62, "s"], [t_em, .53, "l"], [t_inf, .48, "l"], [t_rev + .9, .27, "l"], [t_inv + .55, .14, "l"],
          [t_inv + 2.7, .86, "s"], [b + 1, .86, "l"]]
    PR = [[a, 41, "l"], [t_ris, 41, "l"]]
    import random
    rnd, n = random.Random(11), 12
    for k in range(1, n + 1):
        PR.append([round(t_ris + k * (b + .5 - t_ris) / n, 3), round(41 + (118 - 41) * (k / n) ** 1.15 + (rnd.uniform(-3, 3) if k < n else 0), 1), "s"])
    html = reservoir(sid, fl_svg, "BENEATH THE RISING PRICES", "Price up, cash down") + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a fictional company", 56, 30)
    vs = valve_js(sid, t_inv - .3, True)
    js_ = [reservoir_drive(sid, a, b, LV, PR, vs), fl_js,
           # "investors continuing to provide capital": the valve turns open and the bundles drop in
           rev(f"#{sid}-vw", {"rotation": 0, "svgOrigin": "930 200"}, {"rotation": 180, "svgOrigin": "930 200"}, t_inv - .7, a, .6, "power2.inOut"),
           # "struggling": the cash card is singled out
           rev(f"#{sid}-cv", {"scale": 1}, {"scale": 1.08}, t_str, a, .35, "power2.out"), mv(f"#{sid}-cv", {"scale": 1}, t_str + .5, .4)]
    return html, "\n".join(js_)


def s06b(sid, a, b):
    """the valve closes on 'declining investor confidence': the last bundles fall, the price slides, the cash drains
    through the pipes, the months-left counter runs out with it; OUT OF CASH (EXPLAINER)"""
    t_ext, t_dec, t_exi, t_fre, t_ope = W("external", 249.54), W("declining", 251.5), W("existential", 254.24), W("fresh", 256.36), W("operations.", 259.56)
    t_close = t_dec + .1
    fl_svg, fl_js = tank_flows(sid, [("o0", "out0", a - 1.2, .34, t_ope - 1.1, 1.1), ("o1", "out1", a - 1.3, .34, t_ope - 1.0, 1.1),
                                     ("o2", "out2", a - 1.25, .34, t_ope - .95, 1.1), ("rv", "rev", a - 1.6, 1.1, b, 1.8),
                                     ("iv", "inv", a - .9, .2, t_close + .25, .8)])
    full = .86
    LV = [[a, full, "l"], [t_close + 1.05, full, "l"], [t_close + 1.6, full - .04, "s"], [t_ope - .05, 0, "l"], [b + 1, 0, "l"]]
    PR = [[a, 118, "l"], [t_dec - .1, 117, "l"], [t_dec + 1.2, 104, "s"], [t_exi + .6, 61, "l"], [t_fre + .5, 33, "l"], [b, 14, "s"]]
    rw = (f'<div style="position:absolute;left:110px;top:520px;width:300px"><div style="font:700 22px Inter;color:{MUTED};letter-spacing:.1em">MONTHS OF CASH LEFT</div>'
          f'<div id="{sid}-mo" style="font:800 120px Fraunces;color:{GOLD};line-height:1.1">18</div></div>')
    stop = (f'<div id="{sid}-st" style="position:absolute;left:{TK["cx"] - 210}px;top:470px;width:420px;text-align:center;padding:12px 0;white-space:nowrap;background:{CORAL};color:#140808;'
            f'font:900 46px Inter;letter-spacing:.08em;border-radius:8px;box-shadow:0 12px 30px rgba(0,0,0,.5);opacity:0">OUT OF CASH</div>')
    html = (reservoir(sid, fl_svg, "WHEN THE INVESTOR MONEY STOPS", "The valve closes") + rw + stop + grain(sid, .1)
            + EF.badge("EXPLAINER", "Illustration · a fictional company", 56, 30))
    months = (f"const mo = document.getElementById('{sid}-mo'), mm = Math.ceil(l / {full} * 18 - 1e-6); mo.textContent = Math.max(0, mm);"
              f" mo.style.color = mm <= 12 ? '{CORAL}' : '{GOLD}';")
    vs = valve_js(sid, t_close + .5, False)
    js_ = [reservoir_drive(sid, a, b, LV, PR, months + ' ' + vs), fl_js,
           # "external financing": the investor pipe is singled out; "declining investor confidence": the valve turns shut
           rev(f"#{sid}-vw", {"rotation": 180, "svgOrigin": "930 200"}, {"rotation": 0, "svgOrigin": "930 200"}, t_close, a, .6, "power2.inOut"),
           rev(f"#{sid}-vw", {"scale": 1, "svgOrigin": "930 200"}, {"scale": 1.18, "svgOrigin": "930 200"}, t_ext - .1, a, .35),
           mv(f"#{sid}-vw", {"scale": 1}, t_ext + .5, .4),
           rev(f"#{sid}-st", {"opacity": 0, "scale": 1.25}, {"opacity": 1, "scale": 1}, t_ope - .05, a, .35, "back.out(2)")]
    return html, "\n".join(js_)


# ═══ q06 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
def s06a(sid, a, b):
    """Nov 1999 → May 2000 on the Nasdaq: traced up to the 10 March peak with its value riding the tip; the confidence
    halo fades; investors' doubts are written; the fall is traced (DATA)"""
    X0, X1, Y0, Y1, VM = 260, 1660, 790, 330, 5500
    pk = date(2000, 3, 10)
    S = [(t, v) for t, v in DAILY if date(1999, 11, 1) <= t <= date(2000, 5, 31)]
    o0, o1 = S[0][0].toordinal(), S[-1][0].toordinal()
    sx = lambda t: X0 + (t.toordinal() - o0) / (o1 - o0) * (X1 - X0)
    sy = lambda v: Y0 - v / VM * (Y0 - Y1)
    UP = [[round(sx(t), 1), round(sy(v), 1), round(v, 2)] for t, v in S if t <= pk]
    DN = [[round(sx(t), 1), round(sy(v), 1), round(v, 2)] for t, v in S if t >= pk]
    vp = NQ["2000-03-10"]
    assert UP[-1][2] == 5048.62
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{sy(v):.0f}" y2="{sy(v):.0f}" stroke="#1e2a3e" stroke-width="2"/>'
                   f'<text x="{X0 - 16}" y="{sy(v) + 9:.0f}" text-anchor="end" class="ax">{v:,}</text>' for v in (0, 1000, 2000, 3000, 4000, 5000))
    mon = "".join(f'<text x="{sx(date(y, m, 1)):.0f}" y="{Y0 + 40}" text-anchor="middle" class="ax">{n}</text>'
                  for y, m, n in ((1999, 11, "Nov 1999"), (2000, 1, "Jan 2000"), (2000, 3, "Mar"), (2000, 5, "May")))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs><radialGradient id="{sid}-hg"><stop offset="0" stop-color="rgba(232,182,76,.55)"/>'
           f'<stop offset="1" stop-color="rgba(232,182,76,0)"/></radialGradient></defs>{grid}{mon}'
           f'<circle id="{sid}-halo" cx="{sx(pk):.0f}" cy="{sy(vp):.0f}" r="150" fill="url(#{sid}-hg)" opacity="0"/>'
           f'<path id="{sid}-up" d="M{UP[0][0]},{UP[0][1]}" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linejoin="round"/>'
           f'<path id="{sid}-dn" d="M{DN[0][0]},{DN[0][1]}" fill="none" stroke="{CORAL}" stroke-width="6" stroke-linejoin="round"/>'
           f'<circle id="{sid}-hd" cx="{UP[0][0]}" cy="{UP[0][1]}" r="10" fill="{CREAM}" opacity="0"/>'
           f'<circle id="{sid}-pk" cx="{sx(pk):.0f}" cy="{sy(vp):.0f}" r="12" fill="{GOLD}" opacity="0"/></svg>')
    lab = (f'<div id="{sid}-pl" style="position:absolute;left:{sx(pk) + 24:.0f}px;top:{sy(vp) - 76:.0f}px;font:600 26px Inter;color:{GOLD};opacity:0">10 Mar 2000 · peak<br><b style="font-size:34px">5,048.62</b></div>'
           f'<div id="{sid}-iv" style="position:absolute;left:{UP[0][0] + 16}px;top:{UP[0][1] - 46}px;font:700 28px Inter;color:{CREAM};opacity:0;white-space:nowrap">{UP[0][2]:,.0f}</div>')
    note = lambda i, x, y, r: (f'<div id="{sid}-w{i}" style="position:absolute;left:{x}px;top:{y}px;width:330px;min-height:84px;padding:16px 20px;background:#f3ead8;color:#1a1a1a;'
                               f'transform:rotate({r}deg);box-shadow:0 10px 24px rgba(0,0,0,.45);font:italic 30px/1.3 \'Liberation Serif\'"><span id="{sid}-wt{i}"></span></div>')
    notes = note(0, 330, 560, -3) + note(1, 760, 590, 2)
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("THE NASDAQ COMPOSITE", "Confidence turns", 110, 96, 1500, 48)
            + f'<div class="srcl" style="left:110px;top:196px">Daily closing values · Source: Nasdaq (COMP) · the notes are illustrative</div>'
            + svg + lab + notes + grain(sid, .12) + EF.badge("DATA", "Nasdaq Composite, daily closes", 56, 30))
    t_con, t_dis, t_inv, t_wor, t_val, t_pro, t_sto, t_fal = (W("confidence", 236.3), W("disappear.", 238), W("investors", 239.4), W("worry", 240.9),
                                                             W("valuations", 242), W("profitability.", 243.6), W("Stock", 245.05), W("falling.", 246.5))
    fmt = "Math.round(v).toLocaleString('en-US')"
    on = (f"const h = document.getElementById('{sid}-hd'), iv = document.getElementById('{sid}-iv'); h.setAttribute('cx', x); h.setAttribute('cy', y);"
          f" iv.style.left = (x + 16) + 'px'; iv.style.top = (y - 46) + 'px'; iv.textContent = {fmt};")
    t_up = t_dis - .3 - (a + .1)
    js_ = [rev(f"#{sid}-hd, #{sid}-iv", {"opacity": 0}, {"opacity": 1}, a + .05, a, .2),
           # "then confidence": the climb, traced day by day, the value riding the tip; the halo of confidence swells
           X.trace(f"{sid}-up", UP, a + .1, t_up, "power1.in", on),
           rev(f"#{sid}-halo", {"opacity": 0, "scale": .3, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "transformOrigin": "50% 50%"}, t_con, a, t_dis - .3 - t_con, "power1.in"),
           # the peak lands; "disappear": the halo shrinks away
           rev(f"#{sid}-pk", {"opacity": 0, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "transformOrigin": "50% 50%"}, t_dis - .3, a, .4, "back.out(2)"),
           mv(f"#{sid}-iv", {"opacity": 0}, t_dis - .3, .2),
           rev(f"#{sid}-pl", {"opacity": 0, "x": -12}, {"opacity": 1, "x": 0}, t_dis - .2, a, .4),
           mv(f"#{sid}-halo", {"opacity": 0, "scale": .2}, t_dis, 1.2, "power2.in"),
           # "investors began to worry": a note arrives and their doubts are written on it
           rev(f"#{sid}-w0", {"opacity": 0, "y": 40, "rotation": -8}, {"opacity": 1, "y": 0, "rotation": -3}, t_inv - .2, a, .45, "back.out(1.6)"),
           X.type_on(f"{sid}-wt0", "“Is it really worth 200 times sales?”", t_inv + .35, t_val + .3 - (t_inv + .35)),
           rev(f"#{sid}-w1", {"opacity": 0, "y": 40, "rotation": 8}, {"opacity": 1, "y": 0, "rotation": 2}, t_pro - .55, a, .45, "back.out(1.6)"),
           X.type_on(f"{sid}-wt1", "“When will it ever make a profit?”", t_pro - .2, 1.3),
           # "stock prices started falling": the fall is traced from the peak, its value riding the tip
           mv(f"#{sid}-iv", {"opacity": 1}, t_sto - .2, .2),
           X.trace(f"{sid}-dn", DN, t_sto - .2, b - .3 - (t_sto - .2), "power1.in", on)]
    return html, "\n".join(js_)


def driver(a, b, body, pre=""):
    """one clock over [a, b]: `body` is JS run with t on every update (deterministic seeking)"""
    return (f"(() => {{ {pre} const o = {{ t: {a} }}, f = () => {{ const t = o.t; {body} }}; f(); tl.set(o, {{ t: {a}, onUpdate: f }}, {a:.3f});"
            f" tl.fromTo(o, {{ t: {a} }}, {{ t: {b}, duration: {b - a:.3f}, ease: 'none', immediateRender: false, onUpdate: f }}, {a:.3f}); }})();")


OFFICE_LIT = (.85, .66, .48, .3, .14, 0)          # window-lighting states of the dot-com office (same windows, fewer lit)


def employee(sid: str) -> str:
    """an editorial illustration of an office worker carrying a cardboard box of belongings (side view, facing right).
    Origin at the feet; legs pivot at the hip (0,-150), driven by the shot's walk clock. Unnamed, a single beat."""
    sk, sks, hair, sh, shs, tr, trs, shoe = "#e2b48e", "#c8956e", "#3a2a20", "#8fb3d9", "#6f93bb", "#2f3846", "#232a36", "#2a1d16"
    bx, bxs, bxd = "#c79a5a", "#e0b878", "#9a6e38"
    leg = lambda idd, c, cs: (f'<g id="{sid}-{idd}"><path d="M-14,-152 C-16,-110 -12,-60 -10,-14 L10,-14 C11,-60 14,-110 16,-152 Z" fill="{c}"/>'
                              f'<path d="M4,-150 C6,-110 8,-60 8,-16" stroke="{cs}" stroke-width="3" fill="none" opacity=".6"/>'
                              f'<path d="M-12,-16 L12,-16 C24,-15 31,-10 31,-3 L31,0 L-13,0 Z" fill="{shoe}"/><path d="M-13,0 L31,0" stroke="#120c08" stroke-width="3"/></g>')
    return (f'<g id="{sid}-emp"><ellipse cx="8" cy="2" rx="62" ry="9" fill="#000" opacity=".35"/><g id="{sid}-bob">'
            + leg("lb", trs, "#1a2029")
            # back arm, behind the box
            + f'<path d="M2,-240 L16,-202 L52,-200" fill="none" stroke="{shs}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><circle cx="56" cy="-200" r="7" fill="{sks}"/>'
            + leg("lf", tr, trs)
            # torso, belt, collar, neck, head (tilted down: a heavy moment)
            + f'<path d="M-20,-148 C-25,-190 -24,-232 -14,-252 Q2,-262 16,-252 C26,-232 26,-190 22,-148 Z" fill="{sh}"/>'
            f'<path d="M-20,-148 C-25,-190 -24,-232 -14,-252 Q-6,-256 -2,-256 C-12,-230 -12,-190 -8,-148 Z" fill="{shs}" opacity=".7"/>'
            f'<rect x="-21" y="-158" width="44" height="9" rx="2" fill="#1c1712"/><rect x="12" y="-157" width="7" height="7" fill="#b8a070"/>'
            f'<rect x="-5" y="-270" width="13" height="18" fill="{sks}"/><path d="M-8,-256 L4,-246 L14,-257 L10,-262 L4,-252 L-3,-262 Z" fill="#e8eef6"/>'
            f'<g transform="rotate(9 2 -266)"><circle cx="3" cy="-287" r="21" fill="{sk}"/><ellipse cx="-5" cy="-285" rx="4.5" ry="6.5" fill="{sks}"/>'
            f'<path d="M22,-293 q7,5 1,10" fill="{sk}" stroke="{sks}" stroke-width="1.5"/>'
            f'<path d="M-19,-288 C-23,-312 8,-320 23,-302 C16,-306 4,-305 -3,-299 C-8,-294 -10,-284 -15,-277 Z" fill="{hair}"/>'
            f'<circle cx="14" cy="-290" r="2.2" fill="#2a1e16"/><path d="M9,-297 L18,-296" stroke="{hair}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M12,-276 q4,-2 8,0" stroke="#8a4a3a" stroke-width="2" fill="none"/></g>'
            # the box: front, top, side, open flaps, tape; belongings peeking out (a plant, a framed photo, a desk lamp)
            + f'<path d="M74,-252 C70,-272 60,-280 52,-286 M80,-252 C84,-276 96,-282 104,-290 M77,-252 L78,-292" stroke="#2f6a3c" stroke-width="3" fill="none"/>'
            f'<ellipse cx="54" cy="-286" rx="9" ry="5" fill="#3e8a4e" transform="rotate(-30 54 -286)"/><ellipse cx="103" cy="-290" rx="10" ry="5" fill="#3e8a4e" transform="rotate(25 103 -290)"/>'
            f'<ellipse cx="78" cy="-294" rx="5" ry="9" fill="#4a9a5a"/><ellipse cx="66" cy="-274" rx="8" ry="4.5" fill="#357a45" transform="rotate(-15 66 -274)"/>'
            f'<g transform="rotate(-12 104 -258)"><rect x="92" y="-276" width="26" height="32" fill="#3a2a1a"/><rect x="96" y="-272" width="18" height="24" fill="#a8c0d8"/>'
            f'<path d="M96,-252 L104,-262 L109,-256 L114,-262 L114,-248 L96,-248 Z" fill="#6a8a5a"/></g>'
            f'<path d="M50,-246 L58,-272 L66,-268" stroke="#2a2e36" stroke-width="3.5" fill="none" stroke-linecap="round"/><path d="M62,-272 L74,-262 L70,-258 Z" fill="#2a2e36"/>'
            f'<polygon points="40,-238 118,-238 130,-248 52,-248" fill="{bxs}"/><polygon points="118,-238 130,-248 130,-186 118,-176" fill="{bxd}"/>'
            f'<rect x="40" y="-238" width="78" height="62" fill="{bx}"/><rect x="74" y="-238" width="10" height="62" fill="#e8d2a0" opacity=".75"/>'
            f'<polygon points="40,-238 52,-248 40,-262 28,-252" fill="{bxs}" stroke="{bxd}" stroke-width="1.2"/><polygon points="118,-238 130,-248 140,-236 128,-226" fill="{bxd}" stroke="#7a5428" stroke-width="1.2"/>'
            f'<path d="M44,-200 L60,-200 M44,-194 L56,-194" stroke="{bxd}" stroke-width="2"/>'
            # front arm, hand under the box
            + f'<path d="M8,-240 L18,-200 L44,-182" fill="none" stroke="{sh}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M14,-214 L22,-206" stroke="#e8eef6" stroke-width="5" stroke-linecap="round"/><ellipse cx="47" cy="-182" rx="9" ry="7" fill="{sk}"/>'
            + '</g></g>')


def s06c(sid, a, b):
    """three consequences: an office goes dark window by window and closes; an employee walks out with a box of
    belongings; savings drain away (illustrative)"""
    ofp = [SD.get(f"office{k}", "office2000", zoom=2.2, lit=v) for k, v in enumerate(OFFICE_LIT)]
    S_ = 1.95
    c0 = SD.Iso(0, 0, S_).p(60, 40, 52)                                 # the building's centre → panel (215, 250)
    iso = SD.Iso(215 - c0[0], 250 - c0[1], S_)
    imgs = "".join(SD.image(p, iso, idd=f"{sid}-o{k}", extra=f'opacity="{1 if k == 0 else 0}"') for k, p in enumerate(ofp))
    office = (f'<svg width="440" height="520" viewBox="0 0 440 520">{imgs}'
              f'<g transform="translate(150,436) rotate(-4)"><g id="{sid}-cl"><rect width="150" height="52" rx="3" fill="#f3ead8" stroke="#8a2a1a" stroke-width="4"/>'
              f'<text x="75" y="36" text-anchor="middle" font-family="Inter" font-weight="800" font-size="30" fill="#8a2a1a">CLOSED</text>'
              f'<rect x="20" y="-8" width="30" height="12" fill="#e8dcb0" opacity=".8" transform="rotate(-8 35 -2)"/><rect x="100" y="-8" width="30" height="12" fill="#e8dcb0" opacity=".8" transform="rotate(6 115 -2)"/></g></g></svg>')
    door = ('<defs><linearGradient id="{0}-lob" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a6440"/><stop offset="1" stop-color="#3a2e1e"/></linearGradient>'
            '<radialGradient id="{0}-spill" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffd79a" stop-opacity=".28"/><stop offset="1" stop-color="#ffd79a" stop-opacity="0"/></radialGradient></defs>').format(sid)
    door += ('<rect x="0" y="40" width="190" height="452" fill="#4e5562"/>' + "".join(f'<line x1="0" x2="190" y1="{y}" y2="{y}" stroke="#3e444f" stroke-width="2"/>' for y in range(80, 490, 40))
             + '<rect x="0" y="40" width="190" height="12" fill="#6a717c"/><rect x="24" y="210" width="140" height="280" fill="#c4ccd4"/>'
             + f'<rect x="32" y="218" width="60" height="272" fill="url(#{sid}-lob)"/><rect x="96" y="218" width="60" height="272" fill="url(#{sid}-lob)"/>'
             + '<path d="M40,226 L80,226 L40,300 Z M104,226 L130,226 L104,270 Z" fill="#fff" opacity=".1"/>'
             + '<rect x="84" y="330" width="4" height="60" rx="2" fill="#e8eef6"/><rect x="100" y="330" width="4" height="60" rx="2" fill="#e8eef6"/>'
             + '<rect x="20" y="186" width="148" height="18" fill="#2a3040"/><line x1="0" x2="440" y1="492" y2="492" stroke="#6a717c" stroke-width="5"/>'
             + f'<rect x="0" y="494" width="440" height="26" fill="#2a2f38"/><ellipse cx="96" cy="494" rx="150" ry="22" fill="url(#{sid}-spill)"/>')
    staff = f'<svg width="440" height="520" viewBox="0 0 440 520">{door}<g transform="translate(0,492)">{employee(sid)}</g></svg>'
    stmt = (f'<div style="width:440px;height:520px;background:#f3ead8;color:#1a1a1a;padding:30px;box-sizing:border-box;font:24px \'Liberation Serif\'">'
            f'<div style="font:bold 18px \'Liberation Sans\';letter-spacing:.14em;color:#555">BROKERAGE STATEMENT</div>'
            f'<div style="margin-top:20px">NVTG · FSPN · EGRO · CLKW</div><div style="margin-top:30px;font:bold 20px \'Liberation Sans\';color:#555">ACCOUNT VALUE</div>'
            f'<div id="{sid}-sv" style="font:800 64px Fraunces">$48,200</div>'
            f'<div id="{sid}-sd" style="margin-top:20px;font:bold 30px \'Liberation Sans\';color:#a02010;opacity:0">▼ savings gone</div></div>')
    cols = [(office, "companies shut down", "shut"), (staff, "employees lose their jobs", "emp"), (stmt, "investors' savings evaporate", "sav")]
    panels = "".join(f'<div id="{sid}-c{i}" style="position:absolute;left:{110 + i * 590}px;top:180px;width:440px">{h}'
                     f'<div style="margin-top:18px;font:700 30px Inter;color:{CREAM};text-align:center">{t}</div></div>' for i, (h, t, _) in enumerate(cols))
    html = bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + panels + grain(sid, .12) \
        + EF.badge("EXPLAINER", "Illustration · fictional company, employee and account", 56, 30)
    t_sh, t_em, t_sa, t_ev = W("shutting", 261.6), W("employees", 263.2), W("savings", 266.3), W("evaporate", 266.8)
    w0, w1 = t_em - .3, t_em + 2.6                                    # the walk: out of the door, three steps, a stop
    js_ = [rev(f"#{sid}-c0", {"opacity": 0}, {"opacity": 1}, a + .1, a, .3),
           *[rev(f"#{sid}-o{k}", {"opacity": 0}, {"opacity": 1}, t_sh - .35 + (k - 1) * .24, a, .26, "power1.inOut") for k in range(1, len(ofp))],
           rev(f"#{sid}-cl", {"opacity": 0, "y": -24}, {"opacity": 1, "y": 0}, t_sh + .9, a, .35, "back.out(1.6)"),
           rev(f"#{sid}-c1", {"opacity": 0}, {"opacity": 1}, t_em - .6, a, .3),
           driver(a, b, f"const u = Math.max(0, Math.min(1, (t - {w0:.3f}) / {w1 - w0:.3f})), e = 1 - Math.pow(1 - u, 1.6), x = 70 + 240 * e,"
                        f" ph = (x - 70) / 240 * 3 * Math.PI, ang = 22 * Math.sin(ph);"
                        f" emp.setAttribute('transform', `translate(${{x}},0)`); bob.setAttribute('transform', `translate(0,${{-3 * Math.abs(Math.sin(ph))}})`);"
                        f" lf.setAttribute('transform', `rotate(${{ang}} 0 -150)`); lb.setAttribute('transform', `rotate(${{-ang}} 0 -150)`);",
                  f"const emp = document.getElementById('{sid}-emp'), bob = document.getElementById('{sid}-bob'), lf = document.getElementById('{sid}-lf'), lb = document.getElementById('{sid}-lb');"),
           rev(f"#{sid}-c2", {"opacity": 0}, {"opacity": 1}, t_sa - .9, a, .3),
           count(f"{sid}-sv", 48200, 6100, t_sa - .3, 1.3, "'$' + Math.round(v).toLocaleString('en-US')", "power2.in"),
           rev(f"#{sid}-sv", {"opacity": 1, "filter": "blur(0px)", "y": 0}, {"opacity": .35, "filter": "blur(3px)", "y": -12}, t_ev + .1, a, .7),
           rev(f"#{sid}-sd", {"opacity": 0}, {"opacity": 1}, t_ev + .2, a, .3)]
    return html, "\n".join(js_)


def s06d(sid, a, b):
    """the drawdown: how far the index stood below its 10 March 2000 close, every day to the October 2002 bottom (DATA).
    The drawdown is traced with a dated marker; on "the NASDAQ lost" an arrow grows down from the peak level with its
    percentage counting; on "value" the index level counts down to the low"""
    X0, X1, Y0, Y1 = 260, 1380, 300, 790          # Y0 = 0 %, Y1 = −100 %
    pk, lo = date(2000, 3, 10), date(2002, 10, 9)
    vp = NQ["2000-03-10"]
    S = [(t, v / vp - 1) for t, v in DAILY if pk <= t <= lo]
    o0, o1 = S[0][0].toordinal(), S[-1][0].toordinal()
    sx = lambda t: X0 + (t.toordinal() - o0) / (o1 - o0) * (X1 - X0)
    sy = lambda f: Y0 - f * (Y1 - Y0)
    ln = "M" + " L".join(f"{sx(t):.1f},{sy(f):.1f}" for t, f in S)
    area = ln + f" L{X1},{Y0} L{X0},{Y0} Z"
    assert round(S[-1][1] * 100, 1) == -77.9
    ylo = sy(S[-1][1])
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{sy(-p / 100):.0f}" y2="{sy(-p / 100):.0f}" stroke="#1e2a3e" stroke-width="2"/>'
                   f'<text x="{X0 - 16}" y="{sy(-p / 100) + 9:.0f}" text-anchor="end" class="ax">{"−" if p else ""}{p}%</text>' for p in (0, 25, 50, 75, 100))
    yrs = "".join(f'<text x="{sx(date(y, 1, 1)):.0f}" y="{Y1 + 44}" text-anchor="middle" class="ax">{y}</text>' for y in (2001, 2002))
    svg = (f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">{grid}{yrs}'
           f'<line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="{GOLD}" stroke-width="4"/></svg>'
           f'<div id="{sid}-clip" style="position:absolute;left:0;top:0;width:{X0}px;height:1080px;overflow:hidden">'
           f'<svg width="1920" height="1080" viewBox="0 0 1920 1080"><path d="{area}" fill="rgba(255,122,92,.28)"/>'
           f'<path d="{ln}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-linejoin="round"/></svg></div>'
           f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">'
           f'<line id="{sid}-lv" x1="{X1}" x2="{X1 + 30}" y1="{ylo:.0f}" y2="{ylo:.0f}" stroke="{CORAL}" stroke-width="2" stroke-dasharray="4 6" opacity="0"/>'
           + X.arrow(f"{sid}-bk", X1 + 30, Y0, X1 + 30, ylo, CORAL, 6, 20) + '</svg>')
    labs = (f'<div style="position:absolute;left:{X0 + 10}px;top:{Y0 - 50}px;font:600 26px Inter;color:{GOLD}">10 Mar 2000 · the peak (5,048.62)</div>'
            f'<div id="{sid}-dt" style="position:absolute;left:{X0}px;top:{Y1 + 70}px;font:700 30px \'Liberation Mono\',monospace;color:{CREAM}"></div>'
            f'<div id="{sid}-pc" style="position:absolute;left:{X1 + 60}px;top:{Y0 - 50}px;font:800 96px Fraunces;color:{CORAL};opacity:0;white-space:nowrap">−0.0%</div>'
            f'<div id="{sid}-lo" style="position:absolute;left:{X1 + 64}px;top:{ylo + 40:.0f}px;font:600 26px Inter;color:{CREAM};opacity:0">9 Oct 2002 · the low<br>'
            f'<b id="{sid}-ixw" style="font-size:34px;opacity:0">index <span id="{sid}-ix">5,048.62</span></b></div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("BELOW THE PEAK", "How far the Nasdaq stood below its March 2000 high", 110, 96, 1600, 46)
            + f'<div class="srcl" style="left:110px;top:196px">Daily closing values · Source: Nasdaq (COMP) · close to close, 10 Mar 2000 → 9 Oct 2002</div>'
            + svg + labs + grain(sid, .12) + EF.badge("DATA", "Nasdaq Composite, daily closes", 56, 30))
    t_pk, t_bot, t_02, t_nq, t_78, t_val = W("peak", 268.69), W("bottom", 272.1), W("2002,", 272.7), W("NASDAQ", 274.63), W("78%", 276.27), W("value.", 277.87)
    dates = [t.strftime("%-d %b %Y") for t, _ in S]
    dur = t_02 + .9 - (t_pk + .3)
    js_ = [f"tl.set('#{sid}-clip', {{ width: {X0} }}, {a:.3f});",
           f"tl.fromTo('#{sid}-clip', {{ width: {X0} }}, {{ width: {X1 + 6}, duration: {dur:.3f}, ease: 'none', immediateRender: false }}, {t_pk + .3:.3f});",
           f"(() => {{ const D = {js(dates)}, el = document.getElementById('{sid}-dt'), o = {{ i: 0 }}; el.textContent = D[0];"
           f" tl.fromTo(o, {{ i: 0 }}, {{ i: D.length - 1, duration: {dur:.3f}, ease: 'none', immediateRender: false, onUpdate: () => el.textContent = D[Math.round(o.i)] }}, {t_pk + .3:.3f}); }})();",
           rev(f"#{sid}-lo", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_02 + .9, a, .4),
           rev(f"#{sid}-lv", {"opacity": 0}, {"opacity": 1}, t_02 + .9, a, .3),
           # "the NASDAQ lost roughly 78%": the arrow grows down from the peak level, the percentage riding and counting
           rev(f"#{sid}-pc", {"opacity": 0}, {"opacity": 1}, t_nq - .1, a, .2),
           X.arrow_grow(f"{sid}-bk", X1 + 30, Y0, X1 + 30, ylo, t_nq - .1, a, t_78 + .3 - (t_nq - .1), "power1.inOut",
                        ride=f"{sid}-pc", ride_dx=30, ride_dy=-130, count=(f"{sid}-pc", 0, S[-1][1] * 100, "'−' + Math.abs(v).toFixed(1) + '%'")),
           # "of its value": the index level counts down to the low
           rev(f"#{sid}-ixw", {"opacity": 0}, {"opacity": 1}, t_val - .7, a, .2),
           count(f"{sid}-ix", vp, NQ["2002-10-09"], t_val - .5, 1.0, "v.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})", "power2.out")]
    return html, "\n".join(js_)


def s06e(sid, a, b):
    """$10,000 as 100 notes, put into a portfolio near the peak and carried along the index's real path, traced as it
    is spoken: about $2,200 is left (illustration)"""
    pk, lo = date(2000, 3, 10), date(2002, 10, 9)
    vp = NQ["2000-03-10"]
    S = [(t, v) for t, v in DAILY if pk <= t <= lo][::3]
    if S[-1][0] != lo:
        S.append((lo, NQ["2002-10-09"]))
    X0, X1, Y0, Y1 = 1180, 1800, 760, 330
    sx = lambda k: X0 + k / (len(S) - 1) * (X1 - X0)
    sy = lambda v: Y0 - v / 5500 * (Y0 - Y1)
    notes = "".join(f'<div class="nt" id="{sid}-n{i}" style="position:absolute;left:{130 + (i % 10) * 94}px;top:{250 + (i // 10) * 44}px;width:84px;height:36px;'
                    f'background:linear-gradient(135deg,#cfe3c0,#8fb07a);border:2px solid #4a6a3a;border-radius:3px;font:800 19px/34px Inter;color:#2a4a2a;text-align:center">$100</div>'
                    for i in range(100))
    PW, PH = 960, 470
    folder = (f'<svg class="full" viewBox="0 0 1920 1080"><path id="{sid}-pf" pathLength="1" d="M110,232 H{110 + PW} V{232 + PH} H110 Z" fill="none" stroke="{CREAM}" stroke-width="4" '
              f'stroke-dasharray="1 1" stroke-dashoffset="1"/>'
              f'<path id="{sid}-cn" pathLength="1" d="M{110 + PW},{232 + PH / 2} C{X0 - 60},{232 + PH / 2} {X0 - 80},{sy(vp)} {X0 - 14},{sy(vp)}" fill="none" stroke="{MUTED}" stroke-width="3" '
              f'stroke-dasharray="1 1" stroke-dashoffset="1"/></svg>')
    svg = (f'<svg class="full" viewBox="0 0 1920 1080">' + X.path(f"{sid}-ax", f"M{X0},{Y0} H{X1}", "#55607a", 3) + ''
           f'<path id="{sid}-pkl" d="M{X1},{sy(vp):.1f} H{X0}" stroke="{GOLD}" stroke-width="2" stroke-dasharray="8 8" mask="url(#{sid}-pkm)"/>'
           f'<mask id="{sid}-pkm" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080">' + X.path(f"{sid}-pkmp", f"M{X1},{sy(vp):.1f} H{X0}", "#fff", 10) + '</mask>'
           f'<path id="{sid}-ln" d="M{sx(0):.1f},{sy(S[0][1]):.1f}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-linejoin="round"/>'
           f'<circle id="{sid}-mk" cx="{sx(0):.1f}" cy="{sy(S[0][1]):.1f}" r="12" fill="{CREAM}" opacity="0"/></svg>')
    chip = lambda i, x, t: (f'<div id="{sid}-ch{i}" style="position:absolute;left:{x}px;top:240px;padding:8px 18px;border:2px solid #55607a;border-radius:24px;font:700 26px Inter;color:{MUTED};opacity:0">'
                            f'{t}<svg style="position:absolute;left:-6px;top:20px;overflow:visible" width="10" height="4"><path id="{sid}-cx{i}" pathLength="1" d="M0 2 H{len(t) * 14 + 24}" stroke="{CORAL}" stroke-width="4" '
                            f'fill="none" stroke-dasharray="1 1" stroke-dashoffset="1"/></svg></div>')
    labs = (f'<div style="position:absolute;left:{X0}px;top:{Y0 + 16}px;font:600 22px Inter;color:{MUTED}">Nasdaq Composite · 10 Mar 2000 → 9 Oct 2002</div>'
            f'<div id="{sid}-pkt" style="position:absolute;left:{X0}px;top:{sy(vp) - 44:.0f}px;font:700 24px Inter;color:{GOLD};opacity:0">10 Mar 2000 · the peak, 5,048.62</div>'
            f'<div id="{sid}-pfl" style="position:absolute;left:130px;top:196px;font:700 26px Inter;color:{CREAM};opacity:0">PORTFOLIO · tracks the index</div>'
            f'<div style="position:absolute;left:130px;top:730px;width:500px"><span id="{sid}-val" style="font:800 80px Fraunces;color:{GREEN}">$0</span></div>'
            f'<div id="{sid}-ab" style="position:absolute;left:560px;top:762px;font:700 34px Inter;color:{CREAM};opacity:0">≈ $2,207 · about $2,200</div>'
            + chip(0, 1180, "+ dividends") + chip(1, 1420, "− fees")
            + f'<div id="{sid}-ig" style="position:absolute;left:1180px;top:820px;width:640px;font:600 22px Inter;color:{MUTED};opacity:0">illustration: index level only</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("IMAGINE", "$10,000 near the peak", 110, 80, 1000, 52)
            + folder + notes + svg + labs + grain(sid, .12) + EF.badge("EXPLAINER", "Illustration from Nasdaq daily closes · price index only", 56, 30))
    t_10, t_pk, t_por, t_tr, t_ig, t_div, t_fee, t_inv, t_fa, t_22 = (W("$10,000", 280), W("peak", 282.16), W("portfolio", 282.94), W("tracked", 284.06),
                                                                     W("Ignoring", 285.6), W("dividends", 286.16), W("fees,", 287.14), W("investment", 288.3),
                                                                     W("fallen", 289.4), W("$2,200.", 290.3))
    PTS = [[round(sx(k), 1), round(sy(v), 1), round(10000 * v / vp, 1)] for k, (_, v) in enumerate(S)]
    on = (f"const mk = document.getElementById('{sid}-mk'), val = document.getElementById('{sid}-val'), nt = [...document.querySelectorAll('#{sid} .nt')];"
          f" mk.setAttribute('cx', x); mk.setAttribute('cy', y); val.textContent = '$' + Math.round(v).toLocaleString('en-US');"
          f" const keep = v / 100; nt.forEach((e, i) => {{ e.style.opacity = Math.max(.07, Math.min(1, keep - i)); }}); val.style.color = v < 5000 ? '{CORAL}' : '{GREEN}';")
    dur = t_22 + .1 - (t_inv - .1)
    js_ = [# "investing $10,000": the notes are dealt in as the sum counts up
           f"tl.set('#{sid} .nt', {{ opacity: 0, y: -30 }}, {a:.3f}); tl.to('#{sid} .nt', {{ opacity: 1, y: 0, duration: .15, stagger: .016 }}, {W("Imagine", 278.9) + .05:.3f});",
           count(f"{sid}-val", 0, 10000, W("Imagine", 278.9) + .05, 1.75, "'$' + Math.round(v).toLocaleString('en-US')", "none"),
           # "near the peak": the index's peak level is marked
           X.draw(f"#{sid}-pkmp", W("near", 281.16) - .1, a, 1.1, "power1.inOut"),
           rev(f"#{sid}-mk", {"opacity": 0, "scale": .3, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "transformOrigin": "50% 50%"}, t_pk - .2, a, .35, "back.out(3)"),
           rev(f"#{sid}-pkt", {"opacity": 0, "x": -10}, {"opacity": 1, "x": 0}, t_pk, a, .4),
           # "in a portfolio that tracked the index": the notes are bound into a portfolio, connected to the index
           X.draw(f"#{sid}-pf", t_por - .2, a, .8, "power1.inOut"),
           rev(f"#{sid}-pfl", {"opacity": 0}, {"opacity": 1}, t_por + .2, a, .4),
           X.draw(f"#{sid}-cn", t_tr - .1, a, .6, "power1.inOut"), X.draw(f"#{sid}-ax", W("index.", 284.58) - .2, a, 1.0, "power1.inOut"),
           # "ignoring dividends and fees": both are named, then struck out
           rev(f"#{sid}-ch0", {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0}, t_ig - .1, a, .35),
           rev(f"#{sid}-ch1", {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0}, t_ig + .25, a, .35),
           X.draw(f"#{sid}-cx0", t_div - .05, a, .45), X.draw(f"#{sid}-cx1", t_fee - .1, a, .35),
           rev(f"#{sid}-ig", {"opacity": 0}, {"opacity": 1}, t_fee + .3, a, .4),
           # "that investment would have fallen to about $2,200": traced along the index; notes fade as the value counts
           X.trace(f"{sid}-ln", PTS, t_inv - .1, dur, "none", on),
           rev(f"#{sid}-ab", {"opacity": 0, "x": -10}, {"opacity": 1, "x": 0}, t_22 + .3, a, .4)]
    return html, "\n".join(js_)


# ═══ q07 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
def person_svg(i, w=96):
    return (f'<div style="position:absolute;left:{(i % 5) * (w + 14)}px;top:{(i // 5) * 170}px;width:{w}px;height:160px">'
            f'<svg width="{w}" height="160" viewBox="0 0 96 160" style="position:absolute"><circle cx="48" cy="30" r="24" fill="#2a3446"/><path d="M8 158 C8 70 88 70 88 158Z" fill="#2a3446"/></svg>'
            f'<div class="pf" style="position:absolute;left:0;top:0;height:160px;width:0;overflow:hidden">'
            f'<svg width="{w}" height="160" viewBox="0 0 96 160"><circle cx="48" cy="30" r="24" fill="{GREEN}"/><path d="M8 158 C8 70 88 70 88 158Z" fill="{GREEN}"/></svg></div></div>')


def s07a(sid, a, b):
    """people online (World Bank) rising through the crash, beside the index falling to its low (DATA): the index is
    traced day by day with a dated marker; the pictogram fills person by person with its counter"""
    W0, W2 = WB00 / 10, WB02 / 10            # filled people out of ten: 4.31 → 5.88
    ppl = f'<div id="{sid}-pp" style="position:absolute;left:150px;top:340px;width:600px;height:340px">{"".join(person_svg(i) for i in range(10))}</div>'
    lft = (f'<div style="position:absolute;left:150px;top:220px"><div class="kick" style="color:{GREEN}">AMERICANS USING THE INTERNET</div>'
           f'<div style="font:600 24px Inter;color:{MUTED};margin-top:8px">out of every ten · World Bank (ITU)</div></div>'
           f'<div style="position:absolute;left:150px;top:720px"><span id="{sid}-yr" style="font:800 64px Fraunces;color:{CREAM}">2000</span>'
           f'<span id="{sid}-pc" style="font:800 64px Fraunces;color:{GREEN};margin-left:30px">0%</span></div>'
           f'<div id="{sid}-dl" style="position:absolute;left:150px;top:806px;font:600 26px Inter;color:{MUTED};white-space:nowrap"></div>')
    X0, X1, Y0, Y1 = 1060, 1800, 720, 330
    S = [(t, v) for t, v in DAILY if date(2000, 1, 3) <= t <= date(2002, 12, 31)]
    o0, o1 = S[0][0].toordinal(), S[-1][0].toordinal()
    sx = lambda t: X0 + (t.toordinal() - o0) / (o1 - o0) * (X1 - X0)
    sy = lambda v: Y0 - v / 5500 * (Y0 - Y1)
    lo = date(2002, 10, 9)
    P1 = [[round(sx(t), 1), round(sy(v), 1), round(v, 2)] for t, v in S if t <= date(2002, 1, 2)]
    P2 = [[round(sx(t), 1), round(sy(v), 1), round(v, 2)] for t, v in S if date(2002, 1, 2) <= t <= lo]
    P3 = [[round(sx(t), 1), round(sy(v), 1), round(v, 2)] for t, v in S if t >= lo]
    assert P2[-1][2] == 1114.11
    pth = lambda i, P: f'<path id="{sid}-l{i}" d="M{P[0][0]},{P[0][1]}" fill="none" stroke="{CORAL}" stroke-width="5" stroke-linejoin="round"/>'
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
           + "".join(f'<text x="{sx(date(y, 1, 1)) + 4:.0f}" y="{Y0 + 36}" class="ax">{y}</text>' for y in (2000, 2001, 2002))
           + pth(1, P1) + pth(2, P2) + pth(3, P3)
           + f'<circle id="{sid}-hd" cx="{P1[0][0]}" cy="{P1[0][1]}" r="10" fill="{CREAM}" opacity="0"/>'
           f'<circle id="{sid}-lo" cx="{sx(lo):.1f}" cy="{sy(NQ["2002-10-09"]):.1f}" r="13" fill="{CORAL}" stroke="{CREAM}" stroke-width="3" opacity="0"/>'
           + X.arrow(f"{sid}-ga", 790, 640, 790, 380, GREEN, 9, 24) + '</svg>')
    rgt = (f'<div style="position:absolute;left:{X0}px;top:220px"><div class="kick" style="color:{CORAL}">THE NASDAQ COMPOSITE</div>'
           f'<div style="font:600 24px Inter;color:{MUTED};margin-top:8px">daily closes · Source: Nasdaq (COMP)</div></div>'
           f'<div id="{sid}-iv" style="position:absolute;left:{P1[0][0] + 16}px;top:{P1[0][1] - 44}px;font:700 26px Inter;color:{CREAM};opacity:0;white-space:nowrap">{P1[0][2]:,.0f}</div>'
           f'<div id="{sid}-ll" style="position:absolute;left:{sx(lo) - 250:.0f}px;top:{sy(NQ["2002-10-09"]) + 30:.0f}px;width:300px;text-align:right;font:600 24px Inter;color:{CREAM};opacity:0">'
           f'lowest close: 9 Oct 2002<br><b style="font-size:30px">1,114.11</b></div>'
           f'<div id="{sid}-gl" style="position:absolute;left:820px;top:470px;font:700 26px/1.25 Inter;color:{GREEN};opacity:0">still<br>growing</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)")
            + f'<div style="position:absolute;left:110px;top:90px;width:520px;height:40px;overflow:hidden"><div id="{sid}-kk" class="kick" style="white-space:nowrap;overflow:hidden;width:0">AFTER THE CRASH</div></div>'
            + ppl + lft + svg + rgt + grain(sid, .12) + EF.badge("DATA", "World Bank WDI IT.NET.USER.ZS (ITU) · Nasdaq daily closes", 56, 30))
    t_yet, t_cr, t_int, t_gr, t_in, t_four, t_us, t_by, t_nq, t_low, t_six = (W("Yet", 292.6), W("crash", 295.1), W("internet", 296.2), W("growing", 297.6),
                                                                             W("2000,", 299.1), W("four", 300.5), W("used", 301.9), W("2002,", 303.85),
                                                                             W("NASDAQ", 305.9), W("lowest", 307), W("six", 308.4))
    fmt_iv = "Math.round(v).toLocaleString('en-US')"
    on = lambda: (f"const h = document.getElementById('{sid}-hd'), iv = document.getElementById('{sid}-iv'); h.setAttribute('cx', x); h.setAttribute('cy', y);"
                  f" iv.style.left = (x + 16) + 'px'; iv.style.top = (y - 44) + 'px'; iv.textContent = {fmt_iv};")
    # the pictogram fills one person after another; the counter is the same number
    fill = lambda n0, n1, t, dur, ease: (
        f"(() => {{ const F = [...document.querySelectorAll('#{sid}-pp .pf')], pc = document.getElementById('{sid}-pc'), o = {{ n: {n0} }};"
        f" const f = () => {{ F.forEach((e, i) => {{ e.style.width = (Math.max(0, Math.min(1, o.n - i)) * 96) + 'px'; }}); pc.textContent = Math.round(o.n * 10) + '%'; }};"
        f" tl.fromTo(o, {{ n: {n0} }}, {{ n: {n1}, duration: {dur:.3f}, ease: '{ease}', immediateRender: false, onUpdate: f }}, {t:.3f}); }})();")
    js_ = [f"tl.set('#{sid} .pf', {{ width: 0 }}, {a:.3f});",
           X.write(f"#{sid}-kk", 520, t_cr, a, .8),
           # "after the crash": the index traced from January 2000, its value riding the tip, landing on "crash"
           rev(f"#{sid}-hd, #{sid}-iv", {"opacity": 0}, {"opacity": 1}, t_yet, a, .2),
           X.trace(f"{sid}-l1", P1, t_yet, t_cr - t_yet + .1, "power1.in", on()),
           # "the internet continued growing": the people, and an arrow that grows upward
           rev(f"#{sid}-pp", {"opacity": .25}, {"opacity": 1}, t_cr + .5, a, .9),
           X.arrow_grow(f"{sid}-ga", 790, 640, 790, 380, t_int - .1, a, t_gr + .1 - (t_int - .1), "power1.inOut"),
           rev(f"#{sid}-gl", {"opacity": 0, "x": -10}, {"opacity": 1, "x": 0}, t_gr - .1, a, .4),
           # "in 2000, about four in ten": the people fill one by one to 4.3, with the counter
           mv(f"#{sid}-yr", {"color": GOLD}, t_in - .1, .3), mv(f"#{sid}-yr", {"color": CREAM}, t_in + .6, .4),
           fill(0, W0, t_in + .1, t_four + .6 - t_in, "power1.inOut"),
           # "used the internet": the filled people light up
           f"tl.to('#{sid}-pp .pf', {{ filter: 'brightness(1.45)', duration: .3, stagger: .08 }}, {t_us:.3f});",
           f"tl.set('#{sid}-pp .pf', {{ filter: 'brightness(1)' }}, {a:.3f});",
           # "by 2002, as the NASDAQ reached its lowest point": the year rolls, the index falls to its low while the
           # pictogram keeps filling, landing on "six"
           count(f"{sid}-yr", 2000, 2002, t_by - 1.2, 1.4, "Math.floor(v + .02)", "none"),
           X.trace(f"{sid}-l2", P2, t_by, t_low - t_by + .2, "none", on()),
           rev(f"#{sid}-lo, #{sid}-ll", {"opacity": 0, "scale": .6}, {"opacity": 1, "scale": 1}, t_low + .15, a, .4, "back.out(2)"),
           mv(f"#{sid}-hd, #{sid}-iv", {"opacity": 0}, t_low + .2, .3),
           X.trace(f"{sid}-l3", P3, t_low + .4, .8),
           fill(W0, W2, t_by, t_six + .3 - t_by, "power1.inOut"),
           X.type_on(f"{sid}-dl", f"2000 → 2002: {WB00:.1f}% → {WB02:.1f}% of Americans online", t_six + .45, 1.1)]
    return html, "\n".join(js_)


def s07b(sid, a, b):
    """US retail e-commerce sales, 2000–2004 (DATA, Census): bars grow with their values counting; a growth arrow
    climbs from 2000 to 2004 counting ×1.0 → ×2.6; the crash band sweeps across with the real Nasdaq fall inside it"""
    yrs = [2000, 2001, 2002, 2003, 2004]
    X0, BW, GAP, Y0, H = 360, 190, 90, 790, 470
    vmax = 80
    sx = lambda i: X0 + i * (BW + GAP)
    top = lambda y: Y0 - ECOM[y] / vmax * H
    bars = "".join(f'<div class="bar" id="{sid}-b{i}" style="position:absolute;left:{sx(i)}px;top:{top(y):.0f}px;width:{BW}px;height:{ECOM[y] / vmax * H:.0f}px;'
                   f'background:linear-gradient(180deg,{TEAL},#1f7a78);transform-origin:50% 100%"></div>'
                   f'<div id="{sid}-v{i}" style="position:absolute;left:{sx(i) - 20}px;top:{top(y) - 56:.0f}px;width:{BW + 40}px;text-align:center;font:800 40px Fraunces;color:{CREAM};opacity:0">$0.0B</div>'
                   f'<div style="position:absolute;left:{sx(i)}px;top:{Y0 + 12}px;width:{BW}px;text-align:center;font:700 30px Inter;color:{MUTED}">{y}</div>'
                   for i, y in enumerate(yrs))
    # the Nasdaq's fall ran from 10 Mar 2000 to 9 Oct 2002: that stretch of the calendar axis, with the real index inside
    xa = sx(0) + (31 + 29 + 9) / 366 * (BW + GAP)
    xb = sx(2) + 282 / 365 * (BW + GAP)
    BY0, BY1 = 262, 340
    NS = [(t, v) for t, v in DAILY if date(2000, 3, 10) <= t <= date(2002, 10, 9)]
    q0, q1 = NS[0][0].toordinal(), NS[-1][0].toordinal()
    NP = [[round(xa + (t.toordinal() - q0) / (q1 - q0) * (xb - xa), 1), round(BY0 + (1 - v / 5100) * (BY1 - BY0), 1), v] for t, v in NS[::2]]
    shade = (f'<div id="{sid}-sh" style="position:absolute;left:{xa:.0f}px;top:250px;width:{xb - xa:.0f}px;height:{Y0 - 250}px;overflow:hidden">'
             f'<div style="position:absolute;left:0;top:0;width:{xb - xa:.0f}px;height:100%;background:rgba(255,122,92,.12);box-sizing:border-box;'
             f'border-left:3px dashed {CORAL};border-right:3px dashed {CORAL}"></div>'
             f'<div style="position:absolute;left:14px;top:102px;width:{xb - xa - 20:.0f}px;font:700 24px Inter;color:{CORAL};white-space:nowrap">the Nasdaq falls 78%<br>Mar 2000 – Oct 2002</div></div>'
             f'<svg class="full" viewBox="0 0 1920 1080"><path id="{sid}-nq" d="M{NP[0][0]},{NP[0][1]}" fill="none" stroke="{CORAL}" stroke-width="4" stroke-linejoin="round"/>'
             + X.arrow(f"{sid}-ga", sx(0) + BW / 2, top(2000) - 80, sx(4) - 28, top(2004) + 6, TEAL, 8, 24) + '</svg>')
    gro = (f'<div id="{sid}-gr" style="position:absolute;left:{sx(0) + BW / 2 - 200:.0f}px;top:{top(2000) - 170:.0f}px;font:800 64px Fraunces;color:{TEAL};opacity:0;white-space:nowrap"><span id="{sid}-grv">×1.0</span>'
           f'<div id="{sid}-g4" style="font:600 24px Inter;color:{CREAM};opacity:0">in four years</div></div>'
           '')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + head("ONLINE SHOPPING KEPT GROWING", "US retail e-commerce sales, per year", 110, 96, 1600, 46)
            + f'<div class="srcl" style="left:110px;top:196px">US Census Bureau, Quarterly Retail E-Commerce Sales (ECOMNSA), summed by year · digital advertising not shown</div>'
            + bars + shade + gro + f'<div style="position:absolute;left:{X0}px;top:{Y0}px;width:{sx(4) + BW - X0}px;height:3px;background:#55607a"></div>'
            + grain(sid, .12) + EF.badge("DATA", "US Census Bureau · retail e-commerce sales", 56, 30))
    t_on, t_kg, t_bui, t_mod, t_tec, t_onc, t_spe = W("Online", 310.36), W("growing", 313.54), W("built", 315.16), W("models", 316.1), W("technologies", 317.1), W("once", 318.7), W("speculation.", 320.3)
    js_ = [f"tl.set('#{sid} .bar', {{ scaleY: 0 }}, {a:.3f});"]
    for i, y in enumerate(yrs):
        t = t_on + i * ((t_kg + .3 - t_on) / 4)
        js_ += [f"tl.to('#{sid}-b{i}', {{ scaleY: 1, duration: .6, ease: 'power2.out' }}, {t:.3f});",
                rev(f"#{sid}-v{i}", {"opacity": 0, "y": ECOM[y] / vmax * H * .6}, {"opacity": 1, "y": 0}, t, a, .6, "power2.out"),
                count(f"{sid}-v{i}", 0, ECOM[y], t, .6, "'$' + v.toFixed(1) + 'B'", "power2.out")]
    g = ECOM[2004] / ECOM[2000]
    assert round(g, 1) == 2.6
    js_ += [rev(f"#{sid}-gr", {"opacity": 0}, {"opacity": 1}, t_bui - .1, a, .2),
            X.arrow_grow(f"{sid}-ga", sx(0) + BW / 2, top(2000) - 80, sx(4) - 28, top(2004) + 6, t_bui - .1, a, t_tec - t_bui + .1, "power1.inOut",
                         ride=f"{sid}-gr", ride_dx=-190, ride_dy=-120, count=(f"{sid}-grv", 1.0, g, "'×' + v.toFixed(1)")),
            rev(f"#{sid}-g4", {"opacity": 0, "y": 8}, {"opacity": 1, "y": 0}, t_tec + .1, a, .4),
            # "technologies that had once attracted excessive speculation": the crash years sweep in, the index falling inside
            X.write(f"#{sid}-sh", round(xb - xa), t_onc - .25, a, .9, "power1.inOut"),
            X.trace(f"{sid}-nq", NP, t_onc - .1, t_spe + .1 - (t_onc - .1), "power1.in")]
    return html, "\n".join(js_)


def s07c(sid, a, b):
    """the technology was real, the expectations were not; the same question for AI, asked not answered"""
    LX0, LX1, RX0, RX1, Y0, Y1 = 150, 820, 1010, 1700, 740, 330
    yrs = list(range(1995, 2004))
    lsx = lambda y: LX0 + (y - 1995) / 8 * (LX1 - LX0)
    lsy = lambda p: Y0 - p / 70 * (Y0 - Y1)
    wl = "M" + " L".join(f"{lsx(y):.1f},{lsy(WB[y]):.1f}" for y in yrs)
    S = [(t, v) for t, v in DAILY if date(1995, 1, 3) <= t <= date(2003, 12, 31)][::5]
    o0, o1 = S[0][0].toordinal(), S[-1][0].toordinal()
    rsx = lambda t: RX0 + (t.toordinal() - o0) / (o1 - o0) * (RX1 - RX0)
    rsy = lambda v: Y0 - v / 5500 * (Y0 - Y1)
    NP = [[round(rsx(t), 1), round(rsy(v), 1), v] for t, v in S]
    pkx, pky = rsx(date(2000, 3, 10)), rsy(NQ["2000-03-10"])
    bub = f'<ellipse id="{sid}-bb" cx="{pkx:.0f}" cy="{pky + 150:.0f}" rx="300" ry="230" fill="rgba(232,182,76,.06)" stroke="{GOLD}" stroke-width="5"/>'
    shards = "".join(f'<line class="sd" x1="{pkx + 300 * math.cos(k * .5236):.0f}" y1="{pky + 150 + 230 * math.sin(k * .5236):.0f}" '
                     f'x2="{pkx + 340 * math.cos(k * .5236):.0f}" y2="{pky + 150 + 262 * math.sin(k * .5236):.0f}" stroke="{GOLD}" stroke-width="5" opacity="0"/>' for k in range(12))
    axes = (f'<line x1="{LX0}" x2="{LX1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/><line x1="{RX0}" x2="{RX1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
            + "".join(f'<text x="{lsx(y):.0f}" y="{Y0 + 36}" text-anchor="middle" class="ax">{y}</text>' for y in (1995, 1999, 2003))
            + "".join(f'<text x="{rsx(date(y, 1, 1)):.0f}" y="{Y0 + 36}" text-anchor="middle" class="ax">{y}</text>' for y in (1995, 1999, 2003)))
    frame = lambda i, x0, x1, col: (f'<path id="{sid}-f{i}" pathLength="1" d="M{x0},{200} H{x1} V{800} H{x0} Z" fill="none" stroke="{col}" stroke-width="4" '
                                    f'stroke-dasharray="1 1" stroke-dashoffset="1" opacity=".9"/>')
    svg = (f'<svg class="full" viewBox="0 0 1920 1080">{axes}'
           f'<path id="{sid}-wl" pathLength="1" d="{wl}" fill="none" stroke="{GREEN}" stroke-width="6" stroke-linejoin="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<path id="{sid}-nl" d="M{NP[0][0]},{NP[0][1]}" fill="none" stroke="{CORAL}" stroke-width="4" stroke-linejoin="round"/>{bub}{shards}'
           f'<path id="{sid}-dv" pathLength="1" d="M915,230 V800" stroke="{CREAM}" stroke-width="3" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           + frame(0, 120, 870, GREEN) + frame(1, 965, 1760, GOLD) + '</svg>')
    coms = "".join(f'<div class="cm" style="position:absolute;left:{pkx - 170 + (k % 3) * 120:.0f}px;top:{pky + 70 + (k // 3) * 56 + (k % 2) * 14:.0f}px;'
                   f'font:700 24px Inter;color:{GOLD};white-space:nowrap;opacity:0">{n}.com</div>' for k, n in enumerate(DOTCOMS))
    labs = (f'<div id="{sid}-t1" style="position:absolute;left:{LX0}px;top:220px;width:680px"><div class="kick" style="color:{GREEN}">THE TECHNOLOGY</div>'
            f'<div style="font:600 24px Inter;color:{MUTED};margin-top:6px">US internet use, % of people · World Bank (ITU)</div></div>'
            f'<div id="{sid}-t2" style="position:absolute;left:{RX0}px;top:220px;width:700px"><div class="kick" style="color:{GOLD}">THE EXPECTATIONS</div>'
            f'<div style="font:600 24px Inter;color:{MUTED};margin-top:6px">Nasdaq Composite, daily closes</div></div>'
            f'<div id="{sid}-ok" style="position:absolute;left:{lsx(2003) - 280:.0f}px;top:{lsy(WB[2003]) - 80:.0f}px;font:700 30px Inter;color:{GREEN}">real, and still growing</div>'
            f'<div id="{sid}-q0" style="position:absolute;left:120px;top:150px;font:800 30px Inter;color:{GREEN};white-space:nowrap"></div>'
            f'<div id="{sid}-q1" style="position:absolute;left:965px;top:150px;font:800 30px Inter;color:{GOLD};white-space:nowrap"></div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 50% 45%,#141e32,#070a12)") + svg + coms + labs + grain(sid, .12)
            + EF.badge("DATA", "World Bank WDI (ITU) · Nasdaq daily closes · the bubble outline is a metaphor", 56, 30))
    t_int, t_ill, t_unr, t_exp, t_sur, t_com, t_were, t_dis, t_ess, t_und, t_ai, t_tod = (
        W("internet", 322.08), W("illusion.", 323.5), W("unrealistic", 324.94), W("expectations", 326.24), W("surrounding", 327.84), W("companies", 329.36),
        W("were.", 329.98), W("distinction", 331.25), W("essential", 332.57), W("understanding", 333.63), W("artificial", 334.41), W("today.", 335.87))
    js_ = [X.draw(f"#{sid}-wl", a + .1, a, t_ill - .1 - a, "power1.inOut"),
           rev(f"#{sid}-t1", {"opacity": 0}, {"opacity": 1}, a + .1, a, .4),
           rev(f"#{sid}-ok", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_ill - .1, a, .4),
           mv(f"#{sid}-wl", {"strokeWidth": 10}, t_ill - .1, .4),
           # "the unrealistic financial expectations": the index traced to its peak and down
           rev(f"#{sid}-t2", {"opacity": 0}, {"opacity": 1}, t_unr - .3, a, .4),
           X.trace(f"{sid}-nl", NP, t_unr - .2, t_exp + .4 - (t_unr - .2), "power1.inOut"),
           # "surrounding many internet companies": the bubble swells around the peak with the companies inside it
           rev(f"#{sid}-bb", {"scale": .3, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "transformOrigin": "50% 50%"}, t_exp, a, t_com - t_exp, "power1.out"),
           f"tl.set('#{sid} .cm', {{ opacity: 0, y: 20 }}, {a:.3f}); tl.to('#{sid} .cm', {{ opacity: 1, y: 0, duration: .4, stagger: .3 }}, {t_sur - .1:.3f});",
           # "were": it pops, the names fall away
           mv(f"#{sid}-bb", {"scale": 1.25, "opacity": 0}, t_were - .05, .25),
           f"tl.set('#{sid} .sd', {{ opacity: 0, scale: 1, transformOrigin: '50% 50%' }}, {a:.3f});"
           f" tl.fromTo('#{sid} .sd', {{ opacity: 1, scale: 1 }}, {{ opacity: 0, scale: 1.5, duration: .6, ease: 'power2.out', immediateRender: false }}, {t_were:.3f});",
           f"tl.to('#{sid} .cm', {{ opacity: 0, y: 90, duration: .7, stagger: .05, ease: 'power2.in' }}, {t_were + .05:.3f});",
           mv(f"#{sid}-nl", {"opacity": .45}, t_were + .2, .6),
           # "that distinction is essential": the dividing line draws; each side is framed
           X.draw(f"#{sid}-dv", t_dis - .2, a, .7, "power1.inOut"),
           X.draw(f"#{sid}-f0", t_ess - .2, a, .8, "power1.inOut"), X.draw(f"#{sid}-f1", t_und - .2, a, .8, "power1.inOut"),
           # "to understanding artificial intelligence today": the questions for AI are written over each side
           X.type_on(f"{sid}-q0", "AI today: how real is the technology?", t_ai - .1, 1.0),
           X.type_on(f"{sid}-q1", "AI today: how realistic are the expectations?", t_ai + 1.0, 1.0)]
    _ = (t_int, t_tod)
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
