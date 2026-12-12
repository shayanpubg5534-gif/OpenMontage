"""q11 · circular financing, the lead (H3, c05_12–c05_17e): the marked billion travels the Chain and is booked correctly.

One camera on the Chain (the approved h3 framing) so the geography never changes; the camera moves to follow the money.
Every step is booked the way the narration says: the $1B is an investment for shares (an asset on the chip maker's
books, revenue stays "—"); the cloud's revenue is recognised as computing is provided; the chip maker's revenue is
genuine (green) and carries a brass origin tag; the orders it expected are an outline (not booked). No step implies
fraud or double counting. Colour grammar: brass = invested / expected, green = earned revenue. Original implementation.
"""
from __future__ import annotations

import json

from common import BRASS, EARNED, PLATES, W, WE, fade_in, fade_out, layer, line, tag
from plates import Camera, Shot, LF, render as plate
import worlds as Wd
from figures import BILLION, CHAIN_OUTSIDE_MONEY, CHAIN_REVENUE_BOOKED
from plan import Q11_CUTS

C_CHAIN = Camera([0, 38, 46], [2, 0, -22], 50)
FOCAL = 1158.2
DEPTH = 60            # representative depth of the board for the camera moves

Q11_START = round((line("c05_11")[1] + line("c05_12")[0]) / 2, 3)
Q11_END = round(line("c05_17a")[0] - .1, 3)
ST = Wd.CHAIN_STATIONS
ROADS = Wd.CHAIN_ROADS


def P(p, h=0.0):
    q = C_CHAIN.project([p[0], p[1] + h, p[2]])
    return [round(q[0], 1), round(q[1], 1)]


def road_pts(name, reverse=False):
    pts = [P([x, 0.6, z]) for x, z in ROADS[name]]
    return pts[::-1] if reverse else pts


def place_label(lid, key, h, text, sub="", col=None):
    x, y = P(ST[key], h)
    border = f"border-color:{col}" if col else ""
    return (f'<div class="plabel" id="{lid}" style="left:{x}px;top:{y}px;opacity:0;{border}">{text}'
            + (f"<small>{sub}</small>" if sub else "") + "</div>")


def ledger(lid, x, y, title, rows, w=590):
    """rows: (row id, label, sublabel, value, colour, extra style)"""
    r = "".join(f'<div class="lr" id="{row[0]}" style="opacity:0;display:none;{row[5]}"><span>{row[1]}{f"<i>{row[2]}</i>" if row[2] else ""}</span>'
                f'<b style="color:{row[4]}">{row[3]}</b>{row[6] if len(row) > 6 else ""}</div>' for row in rows)
    return f'<div class="ledger" id="{lid}" style="left:{x}px;top:{y}px;width:{w}px;opacity:0"><div class="lh">{title}</div>{r}</div>'


def SIDE(sid, text, col, bg="rgba(12,16,28,.86)"):
    """A note pinned beside a ledger row (outside the card, so the row itself stays uncluttered)."""
    return (f'<div id="{sid}" style="position:absolute;left:calc(100% + 14px);top:50%;transform:translateY(-50%);opacity:0;padding:8px 18px;border-radius:10px;'
            f'background:{bg};color:{col};font:700 30px Inter;white-space:nowrap;box-shadow:0 6px 16px rgba(0,0,0,.45)">{text}</div>')


def token(tid, text, w, h, kind="brass"):
    bg = {"brass": "linear-gradient(#f0c873,#b8862e)", "green": "linear-gradient(#6fd39a,#2f8a5a)",
          "paper": "linear-gradient(#fffdf4,#e9dfc6)", "crate": "linear-gradient(#5a6070,#2c303a)"}[kind]
    border = {"brass": "#fff1c8", "green": "#d8ffe6", "paper": "#14213d", "crate": "#9fd8ff"}[kind]
    col = "#14213d" if kind != "crate" else "#bfe8ff"
    return (f'<div class="token" id="{tid}" style="width:{w}px;height:{h}px;background:{bg};border:4px solid {border};color:{col};opacity:0">'
            f'{text}</div>')


def glow_at(gid, pts, col, r=90):
    g = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{gid}-g)"/>' for x, y in pts)
    return (f'<svg class="full" viewBox="0 0 1920 1080" id="{gid}" style="opacity:0;mix-blend-mode:screen"><defs><radialGradient id="{gid}-g">'
            f'<stop offset="0" stop-color="{col}" stop-opacity=".9"/><stop offset=".35" stop-color="{col}" stop-opacity=".35"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>{g}</svg>')


def path_d(pts):
    return "M" + " L".join(f"{x} {y}" for x, y in pts)


# ── q11a's push-in: the chip maker's ledger, close (a hand-only insert: the decisive act is a pen choosing a column) ──
INK_C, SKIN, CUFF = "#1e1b19", "#c98d66", "#3b4a5e"
HAND = (f'<g id="ins-hand">'                                              # pen tip at (0, 0); a right hand writing from below-right
        f'<path d="M0 0 L-5 -16 L164 -214 L184 -198 L14 -3 Z" fill="#20242c" stroke="{INK_C}" stroke-width="4"/>'
        f'<path d="M150 -198 L172 -224 L192 -208 L170 -182 Z" fill="#c8a04a" stroke="{INK_C}" stroke-width="4"/>'
        f'<path d="M262 40 C 230 -20, 190 -60, 140 -78 C 104 -92, 70 -80, 58 -58 C 46 -38, 52 -20, 78 -14 C 60 -4, 40 6, 36 22 '
        f'C 32 40, 56 50, 84 40 C 120 70, 180 92, 262 96 Z" fill="{SKIN}" stroke="{INK_C}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M78 -14 C 96 -22, 112 -30, 124 -44" fill="none" stroke="{INK_C}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M84 40 C 100 30, 116 22, 128 8" fill="none" stroke="{INK_C}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M248 30 L 420 -10 L 470 170 L 262 200 Z" fill="{CUFF}" stroke="{INK_C}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M248 30 L 262 200" stroke="#e9e2d2" stroke-width="16"/></g>')


def ledger_insert(t_in, t_out, T):
    """The chip maker's ledger: 'Stake in AI developer +$1B' written under ASSETS; the pen hovers over REVENUE and writes a dash."""
    rows = "".join(f'<line x1="250" x2="1620" y1="{y}" y2="{y}" stroke="#b9c7d6" stroke-width="2"/>' for y in range(300, 760, 70))
    hand_font = "font-family:Fraunces;font-weight:600;font-style:italic"
    w1, w2 = 640, 200
    page = (f'<svg class="full" viewBox="0 0 1920 1080"><defs>'
            f'<clipPath id="ins-c1"><rect id="ins-r1" x="330" y="300" width="0" height="100"/></clipPath>'
            f'<clipPath id="ins-c2"><rect id="ins-r2" x="1330" y="300" width="0" height="100"/></clipPath>'
            f'<clipPath id="ins-c3"><rect id="ins-r3" x="1340" y="520" width="0" height="100"/></clipPath>'
            f'<filter id="ins-sh"><feGaussianBlur stdDeviation="14"/></filter></defs>'
            f'<rect width="1920" height="1080" fill="#4a3424"/>'
            + "".join(f'<path d="M0 {y} C 640 {y + 30}, 1280 {y - 30}, 1920 {y + 10}" stroke="#3e2b1d" stroke-width="5" fill="none" opacity=".7"/>' for y in range(60, 1080, 110))
            + f'<g transform="rotate(-2 960 470)"><rect x="210" y="120" width="1500" height="800" rx="10" fill="#000" opacity=".45" filter="url(#ins-sh)" transform="translate(16 22)"/>'
            f'<rect x="210" y="120" width="1500" height="800" rx="10" fill="#f6f0df" stroke="{INK_C}" stroke-width="5"/>'
            f'<line x1="1300" x2="1300" y1="150" y2="890" stroke="#d98c7a" stroke-width="3"/>{rows}'
            f'<text x="250" y="200" style="font:800 46px Fraunces" fill="#14213d">CHIP MAKER · BOOKS</text>'
            f'<text x="1660" y="200" text-anchor="end" style="font:700 26px Inter;letter-spacing:.12em" fill="#6a604e">HYPOTHETICAL</text>'
            f'<text x="250" y="282" style="font:700 30px Inter;letter-spacing:.14em" fill="#8a5a10">ASSETS</text>'
            f'<text x="250" y="502" style="font:700 30px Inter;letter-spacing:.14em" fill="{EARNED}">REVENUE</text>'
            f'<text x="330" y="572" style="font:700 30px Inter" fill="#6a604e">from this deal</text>'
            f'<text x="330" y="362" clip-path="url(#ins-c1)" style="{hand_font};font-size:58px" fill="#1d2b4a">Stake in AI developer</text>'
            f'<text x="1340" y="362" clip-path="url(#ins-c2)" style="{hand_font};font-size:62px" fill="#8a5a10">+$1B</text>'
            f'<path d="M1350 572 L1450 566" clip-path="url(#ins-c3)" stroke="#1d2b4a" stroke-width="9" stroke-linecap="round"/>'
            f'<g id="ins-hand-at" transform="translate(330 362)">{HAND}</g></g></svg>')
    html = (f'<div id="q11-ins" class="full" style="visibility:hidden;opacity:0">{page}'
            + tag("q11-ins-tag", "ILLUSTRATION", "The chip maker’s books · hypothetical $1B example", top=44, left=56) + '</div>')
    w = lambda a, b: f"duration: {b - a:.3f}"
    t1, t2 = T["investment"] - .35, T["investment"] + .75
    js = [f"tl.set('#q11-ins', {{ visibility: 'visible' }}, {t_in - .35:.3f}); tl.set('#q11-ins', {{ visibility: 'hidden' }}, {t_out + .3:.3f});",
          f"tl.fromTo('#q11-ins', {{ opacity: 0, scale: 1.18 }}, {{ opacity: 1, scale: 1.0, duration: .45, ease: 'power2.out' }}, {t_in - .35:.3f});",
          f"tl.to('#q11-ins', {{ scale: 1.05, duration: {t_out - t_in:.3f}, ease: 'none' }}, {t_in + .1:.3f});",
          f"tl.to('#q11-ins', {{ opacity: 0, duration: .3, ease: 'power1.in' }}, {t_out:.3f});",
          # 'That is an investment' — the stake written under ASSETS, the hand travelling with the words
          f"tl.to('#ins-r1', {{ attr: {{ width: {w1} }}, {w(t1, t2)}, ease: 'none' }}, {t1:.3f});",
          f"tl.fromTo('#ins-hand-at', {{ attr: {{ transform: 'translate(330 362)' }} }}, {{ attr: {{ transform: 'translate({330 + w1} 362)' }}, {w(t1, t2)}, ease: 'none' }}, {t1:.3f});",
          f"tl.fromTo('#ins-hand', {{ y: 0 }}, {{ y: -9, duration: .09, yoyo: true, repeat: {int((t2 - t1) / .09) | 1}, ease: 'sine.inOut' }}, {t1:.3f});",
          f"tl.to('#ins-hand-at', {{ attr: {{ transform: 'translate(1340 352)' }}, duration: .22, ease: 'power2.inOut' }}, {t2:.3f});",
          f"tl.to('#ins-r2', {{ attr: {{ width: {w2} }}, duration: .3, ease: 'none' }}, {t2 + .22:.3f});",
          f"tl.to('#ins-hand-at', {{ attr: {{ transform: 'translate({1340 + w2} 362)' }}, duration: .3, ease: 'none' }}, {t2 + .22:.3f});",
          # 'not a sale' — the pen moves down to REVENUE, hovers, and writes a dash
          f"tl.to('#ins-hand-at', {{ attr: {{ transform: 'translate(1350 548)' }}, duration: .32, ease: 'power2.inOut' }}, {T['notasale'] - .45:.3f});",
          f"tl.to('#ins-hand', {{ x: 10, y: -14, duration: .18, yoyo: true, repeat: 1, ease: 'sine.inOut' }}, {T['notasale'] - .1:.3f});",
          f"tl.to('#ins-hand-at', {{ attr: {{ transform: 'translate(1350 572)' }}, duration: .1 }}, {T['notasale'] + .3:.3f});",
          f"tl.to('#ins-r3', {{ attr: {{ width: 120 }}, duration: .25, ease: 'none' }}, {T['notasale'] + .4:.3f});",
          f"tl.to('#ins-hand-at', {{ attr: {{ transform: 'translate(1450 566)' }}, duration: .25, ease: 'none' }}, {T['notasale'] + .4:.3f});",
          f"tl.to('#ins-hand-at', {{ attr: {{ transform: 'translate(1520 640)' }}, duration: .3, ease: 'power2.out' }}, {T['notasale'] + .7:.3f});",
          fade_in("#q11-ins-tag", t_in, .3)]
    return html, "\n".join(js)


# ── q11d: the purchase arrives as something physical at Ines's site (a different place, the same money) ───────────
def delivery(t_in, t_out, T):
    from opening import C_CLOSE, NIGHT_SKY, TRUCK_JS
    from common import person
    lit = plate(PLATES, "p_campus_close", Shot("p_campus_close", "campus", C_CLOSE, {}, NIGHT_SKY()))
    a, b = C_CLOSE.project([0.2, 0, -5]), C_CLOSE.project([1.35, 0, -5])
    t_stop = T["chips"] + .2
    tagp = C_CLOSE.project([3.4, 3.5, -16])
    html = (f'<div id="q11d" class="full" style="visibility:hidden;overflow:hidden"><div id="q11d-cam" class="full">'
            f'<img class="plate" src="{lit}"/><svg class="full" id="q11d-live" viewBox="0 0 1920 1080"></svg><div id="q11d-ppl" class="full"></div>'
            f'<div id="q11d-sold" class="note" style="left:{tagp[0] - 40:.0f}px;top:{tagp[1] - 70:.0f}px;opacity:0;padding:10px 22px;border-radius:10px;'
            f'background:rgba(12,16,28,.86);border:4px solid {EARNED};color:#d8ffe6;font:700 30px Inter">Chip maker: chips sold</div></div>'
            + tag("q11d-tag", "ILLUSTRATION", "Illustrative character · 2026 · a data-centre campus", top=44, left=56) + '</div>')
    js = [TRUCK_JS,
          f"tl.set('#q11d', {{ visibility: 'visible' }}, {t_in:.3f}); tl.set('#q11d', {{ visibility: 'hidden' }}, {t_out:.3f});",
          f"tl.fromTo('#q11d-cam', {{ scale: 1.0 }}, {{ scale: 1.12, transformOrigin: '1250px 640px', duration: {t_out - t_in:.3f}, ease: 'sine.inOut' }}, {t_in:.3f});",
          f"{{ const cam = {C_CLOSE.js()}; {Wd.CAMPUS_LIGHT}",
          f"  const tz = t => {{ const p = Math.min(1, Math.max(0, (t - {t_in - 1.5:.3f}) / {t_stop - t_in + 1.5:.3f})); return -72 + 50 * (1 - Math.pow(1 - p, 2.2)); }};",
          f"  Peeps.onFrame(t => {{ if (t < {t_in - .1:.3f} || t > {t_out + .1:.3f}) return; const sc = S3.scene(); rackTruck(sc, tz(t));",
          f"    document.getElementById('q11d-live').innerHTML = S3.render(sc, cam, L, {{ ow: 1.4, shadowBlur: 3, uid: 'q11d' }}); }}); }}",
          person("ines3", "ines26", "pose/standing/walking-1", C_CLOSE, [0.2, 0, -5], "#q11d-ppl", t0=t_in, t1=t_out, seed=23, facing="right",
                 path=[[t_in, round(a[0], 1), round(a[1], 1)], [T["purchases"] + .2, round(a[0], 1), round(a[1], 1)], [t_stop, round(b[0], 1), round(b[1], 1)]],
                 walk={"stride": 1.0},
                 faces=[[t_in, "Serious"], [t_stop + .1, "Calm"], [T["manufacturer"] - .3, "Smile"]],
                 tilts=[[t_stop, t_out + 1, -9]], nods=[[T["manufacturer"] - .2, .6, 5]],
                 light={"side": -1, "tint": "#9fc4ff", "tintA": .1, "rim": .4}),
          fade_in("#q11d-sold", T["manufacturer"] - .5, .4),
          fade_in("#q11d-tag", t_in + .3, .4)]
    return html, "\n".join(js)


def build():
    sid = "q11"
    t0, t1 = Q11_START, Q11_END
    lit = plate(PLATES, "p_chain", Shot("p_chain", "chain", C_CHAIN, {}, LF.sky("night", sun=None, clouds=4, seed=21)))
    dim = plate(PLATES, "p_chain_devdim", Shot("p_chain_devdim", "chain", C_CHAIN, {"devDark": True}, LF.sky("night", sun=None, clouds=4, seed=21)))

    # ── narration anchors ──────────────────────────────────────────────────────────────────────────────────────
    a = line("c05_12")[0]
    T = dict(finance=W("finance", a), imagine=W("imagine", a), invest=W("investing", a), billion=W("billion", a), shares=W("shares", a),
             investment=W("investment", a + 6), notasale=W("not", a + 14), dev2=W("developer", a + 16), part=W("part", a + 17),
             computing=W("computing", a + 19), services=WE("services", a + 19), provider=W("provider", a + 21), purchases=W("purchases", a + 22),
             chips=W("chips", a + 23), manufacturer=WE("manufacturer", a + 24), genuine=W("genuine", a + 27), revenue=WE("revenue", a + 28),
             money=W("money", a + 30), began=W("began", a + 31), own=W("own", a + 33), inv2=WE("investment", a + 34),
             each2=W("each", a + 36), benefit=W("benefit", a + 37), activity=WE("activity", a + 38), analysts=W("analysts", a + 40),
             paying=W("paying", a + 44), customers=WE("customers", a + 44), continued=W("continued", a + 46), within=W("within", a + 48),
             itself=WE("itself", a + 49), struggles=W("struggles", a + 51), twice=W("twice", a + 54), inv3=W("investment", a + 55),
             orders=W("orders", a + 56), expected=WE("expected", a + 57))

    chip, cloud, dev, town = (P(ST[k], 2) for k in ("chip", "cloud", "dev", "town"))
    r_cd, r_dc, r_cc, r_td = road_pts("chip_dev"), road_pts("dev_cloud"), road_pts("cloud_chip"), road_pts("town_dev")
    r_dch = [[x, y + 58] for x, y in road_pts("chip_dev", reverse=True)]   # shares return in the opposite lane, so the two tokens pass, not collide

    # ── board: plate, road highlights, places, tokens (all on the board, so they move with the camera) ───────────
    loop = r_cd + r_dc[1:] + r_cc[1:]
    flows = (f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible">'
             f'<defs><filter id="fb" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6"/></filter></defs>'
             f'<path id="f-pre" d="{path_d(loop)}" fill="none" stroke="{BRASS}" stroke-width="5" stroke-dasharray="4 16" stroke-linecap="round" opacity="0"/>'
             f'<path id="f-cd" d="{path_d(r_cd)}" pathLength="1" fill="none" stroke="{BRASS}" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
             f'<path id="f-dc" d="{path_d(r_dc)}" pathLength="1" fill="none" stroke="{EARNED}" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
             f'<path id="f-cc" d="{path_d(r_cc)}" pathLength="1" fill="none" stroke="{EARNED}" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
             f'<path id="f-origin" d="{path_d(loop)}" pathLength="1" fill="none" stroke="{BRASS}" stroke-width="16" stroke-linecap="round" filter="url(#fb)" stroke-dasharray="1 1" stroke-dashoffset="1" opacity=".9"/>'
             f'<path id="f-td" d="{path_d(r_td)}" pathLength="1" fill="none" stroke="{EARNED}" stroke-width="12" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
             f'</svg>')
    labels = (place_label("lb-chip", "chip", 4, "Chip maker").replace("opacity:0;", "opacity:0;transform:translate(-78%,-112%);") + place_label("lb-cloud", "cloud", 8, "Cloud company")
              + place_label("lb-dev", "dev", 15, "AI developer") + place_label("lb-town", "town", 6, "Paying customers", "businesses and people", EARNED).replace("opacity:0;", "opacity:0;transform:translate(-96%,-100%);"))
    glows = (glow_at("g-dev", [P(ST["dev"], h) for h in (4, 8, 12)], "#ffe6b0", 70)
             + glow_at("g-cloud", [P([ST["cloud"][0] + dx, 0, ST["cloud"][2]], 3) for dx in (-8, 0, 8)], "#bfe8ff", 80)
             + glow_at("g-chip", [P([ST["chip"][0] + dx, 0, ST["chip"][2] + 4], 2) for dx in (-6, 0, 6)], "#ffe2a0", 80))
    tokens = (token("tk-1b", "$1B", 170, 84) + token("tk-shares", '<span style="font:800 26px Inter;letter-spacing:.04em">SHARES</span>', 150, 70, "paper")
              + token("tk-pay1", "", 110, 58) + token("tk-pay2", "", 96, 52) + token("tk-chips", '<span style="font:700 22px Inter">CHIPS</span>', 118, 62, "crate")
              + token("tk-compute", '<span style="font:700 22px Inter;color:#14213d">COMPUTING</span>', 170, 56, "green"))
    tok_notes = (f'<div class="note" id="n-forshares" style="left:{(chip[0] + dev[0]) / 2 - 120}px;top:{(chip[1] + dev[1]) / 2 + 70}px;opacity:0">for shares</div>')
    # the developer's building goes dark when it struggles (its windows and facade, not only the lower block)
    dx, dy = P(ST["dev"], 10)
    dev_dark = (f'<svg class="full" viewBox="0 0 1920 1080" id="dev-dark" style="opacity:0;mix-blend-mode:multiply"><defs><filter id="ddb">'
                f'<feGaussianBlur stdDeviation="18"/></filter></defs><ellipse cx="{dx + 6}" cy="{dy + 10}" rx="92" ry="190" fill="#141a2c" filter="url(#ddb)"/></svg>')
    board = '<div id="q11-cam" class="full">' + layer(sid, "board", DEPTH, f'<img class="plate" src="{lit}"/><img class="plate" id="q11-dim" src="{dim}" style="opacity:0"/>'
                  + glows + dev_dark + flows + f'<div id="q11-txt" class="full">{labels + tokens + tok_notes}</div>') + '</div>'

    # ── screen-space: the two sets of books (top corners, clear of the caption band) and the comparison key ───────
    chip_books = ledger("ld-chip", 56, 120, "CHIP MAKER’S BOOKS", [
        ("lr-stake", "Stake in AI developer", "asset · an investment, not a sale", "+$1B", "#8a5a10", "background:#fbe9c0", SIDE("tw1", "1 · its investment", "#ffd2b8")),
        ("lr-rev0", "Revenue from the deal", "", "—", "#9a9080", ""),
        ("lr-chiprev", "Revenue: chips sold", "", "earned", EARNED, ""),
        ("lr-origin", "↳ partly funded by its own $1B", "", "", BRASS, "background:#f6dfa6;font-size:24px;font-weight:700;padding:8px 22px"),
        ("lr-orders", "Orders it expected", "not yet booked", "expected", "#8a5a10", "border:3px dashed #c4963e;margin:6px 10px;border-radius:8px;background:transparent", SIDE("tw2", "2 · the orders it expected", "#ffd2b8"))], w=470)
    cloud_books = ledger("ld-cloud", 1224, 120, "CLOUD COMPANY’S BOOKS", [
        ("lr-cloudrev", "Revenue: computing provided", "", "earned", EARNED, "")])
    key = (f'<div id="cmp" style="position:absolute;right:56px;top:120px;display:flex;flex-direction:column;align-items:flex-end;gap:18px;opacity:0">'
           f'<div id="cmp-g" class="note" style="position:static;padding:14px 26px;border-radius:12px;background:rgba(12,16,28,.84);border:4px solid {EARNED};color:#d8ffe6">'
           f'Paying customers</div>'
           f'<div id="cmp-b" class="note" style="position:static;padding:14px 26px;border-radius:12px;background:rgba(12,16,28,.84);border:4px solid {BRASS};color:#ffe9b8">'
           f'Financing from within the industry</div></div>')
    over = f'<div id="q11-cards" class="full">{chip_books + cloud_books + key}</div>' + tag("q11-tag", "ILLUSTRATION", "A simplified, hypothetical chain · $1B example", top=44, left=56)
    ins_t, del_t = Q11_CUTS["q11a"], Q11_CUTS["q11d"]
    ins_html, ins_js = ledger_insert(T["investment"] - .6, Q11_CUTS["q11c"] + .05, T)
    del_html, del_js = delivery(Q11_CUTS["q11d"], Q11_CUTS["q11e"], T)
    over += ins_html + del_html

    js = [ins_js, del_js]
    # the cut-aways cover the board: its text and cards leave before the zoom-through and the board is not drawn under
    # them (nothing painted beneath a full-frame insert); they return as the insert dissolves back
    ti, to_, td0, td1 = T["investment"] - .6, Q11_CUTS["q11c"] + .05, Q11_CUTS["q11d"], Q11_CUTS["q11e"]
    js.append(f"tl.to(['#q11-txt', '#q11-cards', '#q11-tag'], {{ opacity: 0, duration: .2 }}, {ti - .6:.3f});"
              f"tl.set(['#q11-Lboard', '#q11-cards'], {{ visibility: 'hidden' }}, {ti + .12:.3f}); tl.set(['#q11-Lboard', '#q11-cards'], {{ visibility: 'visible' }}, {to_:.3f});"
              f"tl.to(['#q11-txt', '#q11-cards', '#q11-tag'], {{ opacity: 1, duration: .3 }}, {to_ + .3:.3f});"
              f"tl.set(['#q11-Lboard', '#q11-cards', '#q11-tag'], {{ visibility: 'hidden' }}, {td0:.3f}); tl.set(['#q11-Lboard', '#q11-cards', '#q11-tag'], {{ visibility: 'visible' }}, {td1:.3f});")
    ap = js.append
    assert CHAIN_REVENUE_BOOKED == 2 and CHAIN_OUTSIDE_MONEY == 0 and BILLION.start == 1   # the figures this sequence shows (figures.BILLION)
    # establishing: the four places named; a faint brass thread previews the loop on 'finance one another'
    ap(f"tl.fromTo('#{sid}', {{ opacity: 0 }}, {{ opacity: 1, duration: .6 }}, {t0:.3f});")
    for i, k in enumerate(("lb-chip", "lb-cloud", "lb-dev", "lb-town")):
        ap(fade_in(f"#{k}", t0 + .4 + i * .35, .5))
    ap(f"tl.to('#f-pre', {{ opacity: .75, duration: .8 }}, {T['finance']:.3f}); tl.to('#f-pre', {{ opacity: 0, duration: .6 }}, {T['imagine'] - .1:.3f});")
    ap(fade_in("#q11-tag", T["imagine"]))
    ap(fade_out("#lb-town", T["imagine"] + .2))
    ap(fade_in("#lb-town", T["analysts"] + .4))
    # c05_13 · the $1B leaves the chip maker for the developer; shares come back; booked as an asset, revenue "—"
    ap(f"tl.to('#tk-1b', {{ opacity: 1, duration: .35 }}, {T['invest']:.3f});")
    ap(f"along('#tk-1b', {json.dumps(r_cd)}, {T['invest']:.3f}, {T['shares'] - .2:.3f}, {{ ease: 'power1.inOut', scale: [1.15, .95] }});")
    ap(f"tl.to('#f-cd', {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: {T['shares'] - .2 - T['invest']:.3f}, ease: 'power1.inOut' }}, {T['invest']:.3f});")
    ap(fade_in("#n-forshares", T["shares"] - .3))
    ap(f"tl.to('#tk-shares', {{ opacity: 1, duration: .3 }}, {T['shares']:.3f});")
    ap(f"along('#tk-shares', {json.dumps(r_dch)}, {T['shares']:.3f}, {T['shares'] + 2.3:.3f}, {{ ease: 'power1.inOut', scale: [.95, 1.1] }});")
    ap(f"tl.to('#tk-shares', {{ opacity: 0, duration: .3 }}, {T['shares'] + 2.3:.3f});")
    ap(fade_in("#ld-chip", T["shares"] + .3))
    ap(f"tl.set('#lr-stake', {{ display: 'flex' }}, {T['investment'] - .2:.3f}); tl.fromTo('#lr-stake', {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: .5 }}, {T['investment'] - .2:.3f});")
    ap(f"tl.set('#lr-rev0', {{ display: 'flex' }}, {T['notasale']:.3f}); tl.fromTo('#lr-rev0', {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: .5 }}, {T['notasale']:.3f});")
    ap(fade_out("#n-forshares", T["dev2"] - .3))
    ap(f"tl.to('#lb-cloud', {{ opacity: .45, duration: .4 }}, {T['invest']:.3f}); tl.to('#lb-cloud', {{ opacity: 1, duration: .4 }}, {T['part']:.3f});")
    # c05_14 · the developer pays the cloud for computing: revenue on the cloud's books as computing is provided
    ap(f"tl.to('#tk-1b', {{ scale: .7, opacity: .55, duration: .5 }}, {T['part']:.3f});")
    ap(f"tl.to('#tk-pay1', {{ opacity: 1, duration: .3 }}, {T['part']:.3f});")
    ap(f"along('#tk-pay1', {json.dumps(r_dc)}, {T['part'] + .1:.3f}, {T['computing'] + .2:.3f}, {{ ease: 'power1.inOut' }});")
    ap(f"tl.to('#tk-pay1', {{ opacity: 0, duration: .3 }}, {T['computing'] + .2:.3f});")
    ap(f"tl.to('#tk-compute', {{ opacity: 1, duration: .3 }}, {T['computing'] + .2:.3f});")
    ap(f"along('#tk-compute', {json.dumps(r_dc[::-1])}, {T['computing'] + .2:.3f}, {T['services'] + 1.2:.3f}, {{ ease: 'sine.inOut' }});")
    ap(f"tl.to('#tk-compute', {{ opacity: 0, duration: .3 }}, {T['services'] + 1.2:.3f});")
    ap(f"tl.to('#g-cloud', {{ opacity: .9, duration: .5, yoyo: true, repeat: 1 }}, {T['computing']:.3f});")
    ap(f"tl.to('#f-dc', {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: 1.2, ease: 'power1.inOut' }}, {T['computing']:.3f});")
    ap(fade_in("#ld-cloud", T["services"] - .4))
    ap(f"tl.set('#lr-cloudrev', {{ display: 'flex' }}, {T['services'] + .1:.3f}); tl.fromTo('#lr-cloudrev', {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: .5 }}, {T['services'] + .1:.3f});")
    # c05_15 · the cloud buys chips from the original manufacturer: genuine revenue, with a brass origin tag
    ap(f"tl.to('#tk-pay2', {{ opacity: 1, duration: .3 }}, {T['purchases']:.3f});")
    ap(f"along('#tk-pay2', {json.dumps(r_cc)}, {T['purchases']:.3f}, {T['manufacturer'] - .1:.3f}, {{ ease: 'power1.inOut' }});")
    ap(f"tl.to('#f-cc', {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: {T['manufacturer'] - .1 - T['purchases']:.3f}, ease: 'power1.inOut' }}, {T['purchases']:.3f});")
    ap(f"tl.to('#tk-pay2', {{ opacity: 0, duration: .3 }}, {T['manufacturer']:.3f});")
    ap(f"tl.to('#tk-chips', {{ opacity: 1, duration: .3 }}, {T['chips']:.3f});")
    ap(f"along('#tk-chips', {json.dumps(r_cc[::-1])}, {T['chips']:.3f}, {T['manufacturer'] + .6:.3f}, {{ ease: 'sine.inOut' }});")
    ap(f"tl.to('#tk-chips', {{ opacity: 0, duration: .3 }}, {T['manufacturer'] + .6:.3f});")
    ap(f"tl.set('#lr-chiprev', {{ display: 'flex' }}, {T['manufacturer'] - .2:.3f}); tl.fromTo('#lr-chiprev', {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: .5 }}, {T['manufacturer'] - .2:.3f});")
    # c05_15a · both sales are genuine (the green entries pulse); part of the money began as the chip maker's investment
    ap(f"tl.to(['#lr-cloudrev', '#lr-chiprev'], {{ backgroundColor: '#d6f3e0', duration: .4, yoyo: true, repeat: 1 }}, {T['genuine']:.3f});")
    ap(f"tl.to('#f-origin', {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: {T['own'] - T['money']:.3f}, ease: 'none' }}, {T['money']:.3f});")
    ap(f"tl.set('#lr-origin', {{ display: 'flex' }}, {T['own']:.3f}); tl.fromTo('#lr-origin', {{ opacity: 0, x: -10 }}, {{ opacity: 1, x: 0, duration: .45 }}, {T['own']:.3f});")
    ap(f"tl.to('#f-origin', {{ opacity: .35, duration: .8 }}, {T['each2'] - .2:.3f});")
    # c05_16 · each company may benefit: the windows brighten across the three
    ap(f"tl.to(['#g-dev', '#g-cloud', '#g-chip'], {{ opacity: .8, duration: .9, stagger: .25 }}, {T['benefit'] - .3:.3f});")
    ap(f"tl.to(['#g-dev', '#g-cloud', '#g-chip'], {{ opacity: .35, duration: .8 }}, {T['activity'] + .6:.3f});")
    # c05_17 · paying customers (green, from the town) versus financing from within the industry (brass loop)
    ap(f"tl.to(['#ld-cloud'], {{ opacity: 0, duration: .5 }}, {T['analysts'] - .2:.3f});")
    ap(fade_in("#cmp", T["analysts"] + .2))
    ap(f"tl.set('#cmp-b', {{ opacity: .25 }}, {T['analysts'] + .2:.3f}); tl.set('#cmp-g', {{ opacity: .25 }}, {T['analysts'] + .2:.3f});")
    ap(f"tl.to('#cmp-g', {{ opacity: 1, duration: .4 }}, {T['paying']:.3f});")
    ap(f"tl.to('#f-td', {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: 1.3, ease: 'power1.inOut' }}, {T['paying']:.3f});")
    ap(f"tl.to('#cmp-b', {{ opacity: 1, duration: .4 }}, {T['continued']:.3f});")
    ap(f"tl.to('#f-origin', {{ opacity: 1, duration: .5, yoyo: true, repeat: 3 }}, {T['continued']:.3f});")
    ap(fade_out("#cmp", T["itself"] + .5))
    # c05_17e · if the developer struggles: its lights dim; two chip-maker lines dim together (lose twice)
    ap(f"tl.to('#tk-1b', {{ opacity: 0, duration: .5 }}, {T['struggles']:.3f}); tl.to('#q11-dim', {{ opacity: 1, duration: 1.0 }}, {T['struggles']:.3f}); tl.to('#g-dev', {{ opacity: 0, duration: .6 }}, {T['struggles']:.3f});")
    ap(f"tl.to('#dev-dark', {{ opacity: .85, duration: 1.2, ease: 'power2.in' }}, {T['struggles'] + .1:.3f});")
    ap(f"tl.to(['#f-cd', '#f-dc', '#f-cc', '#f-origin', '#f-td'], {{ opacity: .25, duration: .8 }}, {T['struggles']:.3f});")
    ap(f"tl.set('#lr-orders', {{ display: 'flex' }}, {T['struggles'] + .2:.3f}); tl.fromTo('#lr-orders', {{ opacity: 0 }}, {{ opacity: 1, duration: .4 }}, {T['struggles'] + .2:.3f});")
    ap(f"tl.to(['#lr-stake > span', '#lr-stake > b', '#lr-orders > span', '#lr-orders > b'], {{ opacity: .3, duration: .8 }}, {T['twice']:.3f}); tl.to('#lr-stake', {{ backgroundColor: '#e8e0cc', duration: .8 }}, {T['twice']:.3f});")
    ap(fade_in("#tw1", T["inv3"] - .1))
    ap(fade_in("#tw2", T["orders"] - .1))
    # the camera follows the money across the board (one geography throughout)
    mv = lambda t, d, tr, ri, do, e="sine.inOut": (f"DL.move('{sid}', {t:.3f}, {d:.3f}, {{ truck: {tr}, rise: {ri}, dolly: {do}, focal: {FOCAL}, ease: '{e}' }});")
    ap(f"DL.set('{sid}', {t0:.3f}, {{ dolly: 0, focal: {FOCAL} }});")
    ap(mv(t0, T["imagine"] - t0, 0, 1, 3))
    ap(mv(T["imagine"], T["shares"] - T["imagine"], -1.5, 4, 7))                    # toward the chip maker and the developer
    ap(mv(T["dev2"] - .4, T["services"] - T["dev2"] + .4, 0, 7, 6))             # follow the payment to the cloud
    ap(mv(T["provider"], T["manufacturer"] - T["provider"], -1.5, 5, 6))          # back to the chip maker
    ap(mv(T["genuine"] - .3, 2.2, -1, 2, 3))                                      # pull back to see the whole loop
    # two real reframings on the same board (a camera group around the board, origin 0 0, so each push is exact):
    # 'analysts … paying customers' pushes in on the town; 'continued financing from within' pulls back to the whole
    # loop; 'if the developer struggles' pushes in hard on the developer as its lights go out (lose twice)
    town, devc = P(ST["town"], 6), P(ST["dev"], 8)
    cam = lambda t, d, S, c, e="sine.inOut": (f"tl.to('#q11-cam', {{ scale: {S}, x: {c[0] - S * 0:.1f}, y: {c[1]:.1f}, duration: {d:.3f}, ease: '{e}' }}, {t:.3f});")
    push = lambda S, tgt, at: (round(at[0] - tgt[0] * S, 1), round(at[1] - tgt[1] * S, 1))
    ap(f"tl.set('#q11-cam', {{ scale: 1, x: 0, y: 0, transformOrigin: '0px 0px' }}, {t0:.3f});")
    ap(cam(T["analysts"], T["customers"] - T["analysts"] + .5, 1.45, push(1.45, town, (1500, 600))))
    ap(f"tl.to(['#lb-cloud', '#lb-chip'], {{ opacity: 0, duration: .4 }}, {T['analysts']:.3f}); tl.to(['#lb-cloud', '#lb-chip'], {{ opacity: 1, duration: .4 }}, {T['continued'] + 1.45:.3f});")
    ap(cam(T["continued"] - .2, 1.6, 1.0, (0, 0)))
    ap(cam(T["struggles"] - .3, 2.0, 1.8, push(1.8, devc, (960, 470)), "power2.inOut"))
    ap(f"tl.to(['#lb-cloud', '#lb-town', '#lb-chip'], {{ opacity: 0, duration: .5 }}, {T['struggles'] - .3:.3f});")   # only the developer stays named
    return sid, t0, t1, board, over, "\n".join(js)
