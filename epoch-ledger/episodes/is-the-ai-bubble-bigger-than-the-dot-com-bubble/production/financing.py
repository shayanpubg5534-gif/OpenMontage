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
    r_dch = road_pts("chip_dev", reverse=True)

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
    labels = (place_label("lb-chip", "chip", 4, "Chip maker").replace("opacity:0;", "opacity:0;transform:translate(-20%,-100%);") + place_label("lb-cloud", "cloud", 8, "Cloud company")
              + place_label("lb-dev", "dev", 15, "AI developer") + place_label("lb-town", "town", 6, "Paying customers", "businesses and people", EARNED).replace("opacity:0;", "opacity:0;transform:translate(-96%,-100%);"))
    glows = (glow_at("g-dev", [P(ST["dev"], h) for h in (4, 8, 12)], "#ffe6b0", 70)
             + glow_at("g-cloud", [P([ST["cloud"][0] + dx, 0, ST["cloud"][2]], 3) for dx in (-8, 0, 8)], "#bfe8ff", 80)
             + glow_at("g-chip", [P([ST["chip"][0] + dx, 0, ST["chip"][2] + 4], 2) for dx in (-6, 0, 6)], "#ffe2a0", 80))
    tokens = (token("tk-1b", "$1B", 170, 84) + token("tk-shares", '<span style="font:800 26px Inter;letter-spacing:.04em">SHARES</span>', 150, 70, "paper")
              + token("tk-pay1", "", 110, 58) + token("tk-pay2", "", 96, 52) + token("tk-chips", '<span style="font:700 22px Inter">CHIPS</span>', 118, 62, "crate")
              + token("tk-compute", '<span style="font:700 22px Inter;color:#14213d">COMPUTING</span>', 170, 56, "green"))
    tok_notes = (f'<div class="note" id="n-forshares" style="left:{(chip[0] + dev[0]) / 2 - 120}px;top:{(chip[1] + dev[1]) / 2 + 70}px;opacity:0">for shares</div>')
    board = layer(sid, "board", DEPTH, f'<img class="plate" src="{lit}"/><img class="plate" id="q11-dim" src="{dim}" style="opacity:0"/>'
                  + glows + flows + labels + tokens + tok_notes)

    # ── screen-space: the two sets of books (top corners, clear of the caption band) and the comparison key ───────
    chip_books = ledger("ld-chip", 56, 120, "CHIP MAKER’S BOOKS", [
        ("lr-stake", "Stake in AI developer", "asset · an investment, not a sale", "+$1B", "#8a5a10", "background:#fbe9c0", SIDE("tw1", "1 · its investment", "#ffd2b8")),
        ("lr-rev0", "Revenue from the deal", "", "—", "#9a9080", ""),
        ("lr-chiprev", "Revenue: chips sold", "", "earned", EARNED, ""),
        ("lr-origin", "↳ partly funded by its own $1B", "", "", BRASS, "background:#f6dfa6;font-size:24px;font-weight:700;padding:8px 22px"),
        ("lr-orders", "Orders it expected", "not yet booked", "expected", "#8a5a10", "border:3px dashed #c4963e;margin:6px 10px;border-radius:8px;background:transparent", SIDE("tw2", "2 · the orders it expected", "#ffd2b8"))], w=520)
    cloud_books = ledger("ld-cloud", 1224, 120, "CLOUD COMPANY’S BOOKS", [
        ("lr-cloudrev", "Revenue: computing provided", "", "earned", EARNED, "")])
    key = (f'<div id="cmp" style="position:absolute;right:56px;top:120px;display:flex;flex-direction:column;align-items:flex-end;gap:18px;opacity:0">'
           f'<div id="cmp-g" class="note" style="position:static;padding:14px 26px;border-radius:12px;background:rgba(12,16,28,.84);border:4px solid {EARNED};color:#d8ffe6">'
           f'Paying customers</div>'
           f'<div id="cmp-b" class="note" style="position:static;padding:14px 26px;border-radius:12px;background:rgba(12,16,28,.84);border:4px solid {BRASS};color:#ffe9b8">'
           f'Financing from within the industry</div></div>')
    over = chip_books + cloud_books + key + tag("q11-tag", "ILLUSTRATION", "A simplified, hypothetical chain · $1B example", top=44, left=56)

    js = []
    ap = js.append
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
    ap(mv(T["analysts"], T["customers"] - T["analysts"] + .5, 4, 2, 3))          # take in the town
    ap(mv(T["struggles"] - .3, 1.8, 0, 3, 7))                                     # settle on the developer
    return sid, t0, t1, board, over, "\n".join(js)
