"""Act 2: q08–q13 (≈ 338 s → 695 s), the AI build-out and following the money, in the editorial direction of Act 1
(no characters). Standard: art-direction.md "Documentary-wide creative and motion standard" (items 1–15).

  q08 · AI is a physical industry
    s08a  "The modern AI boom accelerated…widely accessible."                 one prompt; lights spreading over a plane
    s08b  "…write, code, draw or help…cut costs and create new services."     four outputs made on their verbs; a business
    s08c  "…requires more than software…vast physical infrastructure."         the request's cable runs underground to halls
    s08d  "Specialized processors perform enormous numbers of calculations."   a chip and the numbers streaming through it
    s08e  "Servers…data centres. Cooling…Electricity networks…running."         a hall: racks, cooling loop, power line
  q09 · the forecast scale ($5.5T, ECB)
    s09a  "Building this infrastructure requires substantial investment."      money flows into cranes and new halls
    s09b  "…ECB…seven…companies…approximately $5.5 trillion by 2030."          the source; seven names; an outline tower
    s09c  "That is a forecast…not money already spent…not only…on AI."         outline = not spent; range; the split unknown
    s09d  "Even so, it shows the sheer scale of the expansion."                the tower over the campus
    s09e  "…spending today…value tomorrow."                                    today's solid spending, tomorrow's outline
    s09f  "…spending money and earning profitable returns…different things."   two meters that do not move together
  q10 · the simplified AI economy (one persistent chain, built shot by shot)
    s10a–s10d                                                                 fab → cloud → developer → customers; money back
  q11 · when the chain finances itself (the marked billion)
    s11a–s11f                                                                 $1B for shares, around the loop, back as revenue
  q12 · the real scale (ECB, IMF)
    s12a  "…Nvidia has taken stakes in…CoreWeave, OpenAI and Anthropic."      three stake lines, equal treatment (SOURCE)
    s12b  "…IMF counted 14…$300B…$650B…$1.4T…"                                 14 deals dealt; three proportional columns (DATA)
    s12c  "Those promises are not revenue yet…"                                the outline fills only on delivery; cash on payment
  q13 · it has gone wrong before (Lucent)
    s13a  "…not automatically…fraud…partnerships can help…"                    the loop examined; a partnership builds something
    s13b  "…a supplier financing its own customers has gone badly wrong before." the calendar runs back to 2000
    s13c  "…Lucent financed its own customers…$8.1 billion…"                    loans out, gear out, the commitments counter
    s13d  "…Winstar went bankrupt…about $2.6 billion of charges…"              customers go dark; charges stamped
    s13e  "…the entire investment chain must generate enough external value…"  the chain on a balance
    s13f  "Otherwise…expectations…can change frighteningly quickly."            solid supports become outlines; one gives
Companies are named only where the narration names them, from the cited source, all in the same neutral style
(names as text, no logos). Original implementation.
"""
from __future__ import annotations

import math
import random

import act1 as A1
import editorial_frames as EF
import explain as X
from common import line

W, rev, mv, count, bg, head, grain, js = A1.W, A1.rev, A1.mv, A1.count, A1.bg, A1.head, A1.grain, A1.js
GOLD, CREAM, NAVY, CORAL, MUTED, BLUE, GREEN, TEAL = A1.GOLD, A1.CREAM, A1.NAVY, A1.CORAL, A1.MUTED, A1.BLUE, A1.GREEN, A1.TEAL
loop = A1.loop
LIT = "radial-gradient(ellipse 58% 64% at 50% 52%,#1c2a46,#0b111e 64%,#05070d)"     # local light, same palette (item 14)
COOL = "#5ab8ff"


def cut(lid, d=.25):
    return round(line(lid)[0] - d, 3)


# ── isometric drawing (dimensional, lit from the upper left) ──────────────────────────────────────────────────────
def shade(hexc: str, f: float) -> str:
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    c = lambda v: max(0, min(255, int(v * f if f < 1 else v + (255 - v) * (f - 1))))
    return f"#{c(r):02x}{c(g):02x}{c(b):02x}"


class Iso:
    def __init__(self, ox, oy, s=1.0):
        self.ox, self.oy, self.s = ox, oy, s

    def p(self, x, y, z=0):
        return self.ox + (x - y) * .866 * self.s, self.oy + (x + y) * .5 * self.s - z * self.s

    def poly(self, pts, fill, extra=""):
        return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in (self.p(*q) for q in pts))}" fill="{fill}" {extra}/>'

    def box(self, x, y, z, w, d, h, col, edge="#0a0e16", idd="", extra=""):
        top = [(x, y, z + h), (x + w, y, z + h), (x + w, y + d, z + h), (x, y + d, z + h)]
        lf = [(x, y + d, z), (x + w, y + d, z), (x + w, y + d, z + h), (x, y + d, z + h)]
        rt = [(x + w, y, z), (x + w, y + d, z), (x + w, y + d, z + h), (x + w, y, z + h)]
        e = f'stroke="{edge}" stroke-width="1.5" stroke-linejoin="round"'
        g = f'<g {f"id={chr(34)}{idd}{chr(34)}" if idd else ""} {extra}>'
        return g + self.poly(lf, shade(col, .72), e) + self.poly(rt, shade(col, .5), e) + self.poly(top, shade(col, 1.18), e) + "</g>"

    def base(self, x, y, z=0):
        """the screen point of a box's front-bottom corner (its growth origin)"""
        return self.p(x, y, z)


def grow(sel, ox, oy, at, a, dur=.6, ease="back.out(1.4)"):
    """an SVG group rises from its base point"""
    o = f"{ox:.1f} {oy:.1f}"
    return rev(sel, {"scaleY": 0, "opacity": 0, "svgOrigin": o}, {"scaleY": 1, "opacity": 1, "svgOrigin": o}, at, a, dur, ease)


def label(idd, x, y, text, size=28, col=CREAM, weight=700, extra="", anchor="left"):
    tr = "transform:translateX(-50%);" if anchor == "center" else ""
    return (f'<div id="{idd}" style="position:absolute;left:{x}px;top:{y}px;{tr}font:{weight} {size}px Inter;color:{col};white-space:nowrap;{extra}">{text}</div>')


def driver(a, b, body, pre=""):
    """one clock over [a, b]: `body` is JS run with t on every update (deterministic seeking)"""
    return (f"(() => {{ {pre} const o = {{ t: {a} }}, f = () => {{ const t = o.t; {body} }}; f(); tl.set(o, {{ t: {a}, onUpdate: f }}, {a:.3f});"
            f" tl.fromTo(o, {{ t: {a} }}, {{ t: {b}, duration: {b - a:.3f}, ease: 'none', immediateRender: false, onUpdate: f }}, {a:.3f}); }})();")


COIN = '<circle r="11" fill="#e8b64c" stroke="#6a4c10" stroke-width="2.5"/><circle r="4.5" fill="none" stroke="#6a4c10" stroke-width="1.5"/>'
COIN_G = f'<circle r="11" fill="{GREEN}" stroke="#d8f6e4" stroke-width="2.5"/><text y="5" text-anchor="middle" font-family="Inter" font-weight="800" font-size="13" fill="#0b2a18">$</text>'
CHIP = '<rect x="-12" y="-12" width="24" height="24" rx="3" fill="#2a3a52" stroke="#7fc8f0" stroke-width="2"/><rect x="-6" y="-6" width="12" height="12" fill="#7fc8f0"/>'
PULSE = f'<circle r="7" fill="{TEAL}"/><circle r="14" fill="{TEAL}" opacity=".25"/>'
BOLT = '<path d="M3,-13 L-7,2 L0,2 L-3,13 L7,-2 L0,-2 Z" fill="#ffd84a" stroke="#6a5210" stroke-width="1.5"/>'
DROP = f'<circle r="8" fill="{COOL}" stroke="#d8f0ff" stroke-width="2"/>'


# ═══ q08 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
def s08a(sid, a, b):
    """one prompt above a plane of devices; as generative AI becomes widely accessible the lights spread, faster
    and faster, from where it appeared (ILLUSTRATION, no real product)"""
    rnd = random.Random(3)
    t_boo, t_acc, t_gen, t_wid = W("boom", 339.3), W("accelerated", 339.7), W("generative", 342.0), W("widely", 344.4)
    pts = []
    for r in range(15):
        yy = 470 + 350 * (r / 14) ** 1.35
        sc = .45 + .55 * r / 14
        for c in range(-24, 25):
            xx = 960 + c * 38 * sc + rnd.uniform(-6, 6) * sc
            if 120 < xx < 1800:
                pts.append((xx, yy, sc))
    on = []
    for x, y, sc in pts:
        dist = math.hypot((x - 960) / 1.6, (y - 520) * 1.4) / 900
        u = rnd.random()
        if u < .03:
            ton = a + .3 + rnd.uniform(0, 1.2)                                          # the boom: a few early lights
        elif u < .14:
            ton = t_acc + dist * 2.4 + rnd.uniform(0, 1.2)                              # accelerating
        else:
            ton = t_wid - .1 + 2.8 * dist ** .8 + rnd.uniform(0, .5)                    # widely accessible: a cascade
        on.append(round(min(ton, b - .2), 3))
    dots = "".join(f'<circle class="{sid}-d" cx="{x:.1f}" cy="{y:.1f}" r="{2.2 + 2.4 * sc:.1f}" fill="#ffe2a0" opacity="0"/>' for x, y, sc in pts)
    grid = "".join(f'<line x1="{960 - 980 * (.45 + .55 * r / 14):.0f}" x2="{960 + 980 * (.45 + .55 * r / 14):.0f}" y1="{470 + 350 * (r / 14) ** 1.35:.0f}" '
                   f'y2="{470 + 350 * (r / 14) ** 1.35:.0f}" stroke="#1d2a42" stroke-width="1.5"/>' for r in range(0, 15, 2))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs><radialGradient id="{sid}-rg"><stop offset=".7" stop-color="{GOLD}" stop-opacity="0"/>'
           f'<stop offset=".9" stop-color="{GOLD}" stop-opacity=".5"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>'
           f'<g id="{sid}-gr" opacity="0">{grid}</g><ellipse id="{sid}-ring" cx="960" cy="520" rx="200" ry="70" fill="url(#{sid}-rg)" opacity="0"/>{dots}</svg>')
    box = (f'<div id="{sid}-bx" style="position:absolute;left:560px;top:300px;width:800px;height:96px;border-radius:48px;background:linear-gradient(180deg,#1b2740,#111a2c);'
           f'border:2px solid #3a4c70;box-shadow:0 0 60px rgba(232,182,76,.25),0 18px 40px rgba(0,0,0,.5);opacity:0">'
           f'<div style="position:absolute;left:40px;top:26px;font:500 36px Inter;color:{CREAM};white-space:nowrap"><span id="{sid}-q"></span>'
           f'<span id="{sid}-cur" style="color:{GOLD}">▍</span></div>'
           f'<div style="position:absolute;right:16px;top:14px;width:64px;height:64px;border-radius:32px;background:{GOLD};color:#1a1204;font:800 34px/64px Inter;text-align:center">↑</div></div>')
    html = (bg(LIT) + head("THE 2020s", "A machine anyone could ask", 110, 96, 1100, 52) + svg + box
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a generic AI assistant, not a real product; lights are illustrative", 56, 30))
    body = (f"for (let k = 0; k < D.length; k++) {{ const u = Math.max(0, Math.min(1, (t - ON[k]) / .3)); if (D[k]._u !== u) {{ D[k].setAttribute('opacity', u); D[k]._u = u; }} }}")
    js_ = [driver(a, b, body, f"const ON = {js(on)}, D = [...document.querySelectorAll('#{sid} .{sid}-d')];"),
           rev(f"#{sid}-gr", {"opacity": 0}, {"opacity": 1}, a + .1, a, 1.0, "power1.out"),
           rev(f"#{sid}-bx", {"opacity": 0, "y": 30, "scale": .92}, {"opacity": 1, "y": 0, "scale": 1}, t_gen - .2, a, .5, "back.out(1.6)"),
           X.type_on(f"{sid}-q", "Write a thank-you note to my neighbour", t_gen + .4, 1.8),
           loop(f"#{sid}-cur", {"opacity": 1}, {"opacity": 0}, a, b, .5, True),
           rev(f"#{sid}-ring", {"opacity": 0, "scale": .4, "svgOrigin": "960 520"}, {"opacity": 1, "scale": 6, "svgOrigin": "960 520"}, t_wid - .1, a, 2.4, "power2.out"),
           mv(f"#{sid}-ring", {"opacity": 0}, t_wid + 1.6, .8),
           rev(f"#{sid}-bx", {"boxShadow": "0 0 60px rgba(232,182,76,.25),0 18px 40px rgba(0,0,0,.5)"},
               {"boxShadow": "0 0 120px rgba(232,182,76,.6),0 18px 40px rgba(0,0,0,.5)"}, t_wid - .2, a, .6)]
    _ = t_boo
    return html, "\n".join(js_)


def s08b(sid, a, b):
    """the four verbs, each made on its word (text writes, code types, a drawing draws, a checklist ticks); then a
    business finds a cheaper process and a new service (ILLUSTRATION)"""
    t_ask, t_wri, t_cod, t_dra, t_hel = W("ask", 347.9), W("write,", 348.9), W("code,", 349.6), W("draw", 350.4), W("help", 351.0)
    t_bus, t_exp, t_cut, t_cos, t_cre, t_ser = W("businesses", 353.3), W("exploring", 354.2), W("cut", 355.3), W("costs", 355.6), W("create", 356.6), W("services.", 357.2)
    cx = [130, 548, 966, 1384]
    card = lambda i, ttl, inner: (f'<div id="{sid}-c{i}" style="position:absolute;left:{cx[i]}px;top:250px;width:400px;height:270px;border-radius:14px;'
                                  f'background:linear-gradient(180deg,#16213a,#0d1424);border:2px solid #2c3c5c;box-shadow:0 18px 40px rgba(0,0,0,.45);overflow:hidden">'
                                  f'<div style="padding:14px 18px;font:700 22px Inter;letter-spacing:.14em;color:{GOLD}">{ttl}</div>{inner}</div>')
    c0 = card(0, "WRITE", f'<div id="{sid}-w" style="padding:0 18px;font:500 24px/1.4 \'Liberation Serif\';color:{CREAM};white-space:pre-wrap"></div>')
    c1 = card(1, "CODE", f'<div id="{sid}-k" style="padding:0 18px;font:500 22px/1.45 \'Liberation Mono\',monospace;color:#9fe0b8;white-space:pre"></div>')
    draw_d = "M40,170 L120,110 L200,170 Z M60,170 L60,210 L180,210 L180,170 M108,210 L108,180 L132,180 L132,210 M230,210 Q280,140 330,210 M300,80 m-26,0 a26,26 0 1,0 52,0 a26,26 0 1,0 -52,0"
    c2 = card(2, "DRAW", f'<svg width="400" height="220" viewBox="0 0 400 220" style="position:absolute;left:0;top:44px">'
              + X.path(f"{sid}-dr", draw_d, CREAM, 4) + '</svg>')
    steps = ["compare three quotes", "check the contract", "draft a reply", "set a reminder"]
    c3 = card(3, "HELP WITH A TASK", "".join(
        f'<div style="position:absolute;left:18px;top:{58 + k * 48}px;display:flex;gap:14px;align-items:center;font:500 24px Inter;color:{CREAM}">'
        f'<svg width="30" height="30" viewBox="0 0 30 30"><rect x="2" y="2" width="26" height="26" rx="5" fill="none" stroke="#5a6a8a" stroke-width="2.5"/>'
        + X.path(f"{sid}-tk{k}", "M7,15 L13,21 L23,8", GREEN, 4) + f'</svg>{s}</div>' for k, s in enumerate(steps)))
    biz = (f'<div id="{sid}-bz" style="position:absolute;left:130px;top:580px;width:1660px;height:230px;opacity:0">'
           f'<div style="font:700 22px Inter;letter-spacing:.14em;color:{MUTED}">A BUSINESS EXPLORES IT</div>'
           f'<div style="position:absolute;left:0;top:50px;width:780px;height:160px;border-radius:12px;background:#111a2c;border:2px solid #2a3a56">'
           f'<div style="position:absolute;left:22px;top:18px;font:600 24px Inter;color:{CREAM}">time to answer a customer email</div>'
           f'<div style="position:absolute;left:22px;top:66px;width:700px;height:40px;border-radius:6px;background:#1c2840"></div>'
           f'<div id="{sid}-cb" style="position:absolute;left:22px;top:66px;width:700px;height:40px;border-radius:6px;background:linear-gradient(90deg,{CORAL},#b8483a)"></div>'
           f'<div id="{sid}-cl" style="position:absolute;left:22px;top:116px;font:700 24px Inter;color:{CORAL}">20 min</div></div>'
           f'<div id="{sid}-ns" style="position:absolute;left:840px;top:50px;width:820px;height:160px;border-radius:12px;background:linear-gradient(180deg,#183026,#0f1c18);'
           f'border:2px solid {GREEN};transform-origin:0 50%">'
           f'<div style="position:absolute;left:22px;top:18px;font:700 22px Inter;letter-spacing:.14em;color:{GREEN}">NEW SERVICE</div>'
           f'<div style="position:absolute;left:22px;top:60px;font:600 30px Inter;color:{CREAM}"><span id="{sid}-nst"></span></div></div></div>')
    html = (bg(LIT) + head("WHAT PEOPLE COULD ASK", "Write, code, draw, help", 110, 96, 1200, 46) + c0 + c1 + c2 + c3 + biz
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic examples; figures illustrative", 56, 30))
    js_ = []
    for i, t in enumerate((t_wri, t_cod, t_dra, t_hel)):
        js_.append(rev(f"#{sid}-c{i}", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t - .35, a, .4, "back.out(1.5)"))
    js_ += [X.type_on(f"{sid}-w", "Dear Sam,\nThank you for looking\nafter the garden while\nwe were away…", t_wri - .05, 2.2),
            X.type_on(f"{sid}-k", "def total(items):\n    return sum(\n        i.price for i in items\n    )", t_cod - .05, 2.0),
            X.draw(f"#{sid}-dr", t_dra - .1, a, 1.6, "power1.inOut")]
    for k in range(4):
        js_.append(X.draw(f"#{sid}-tk{k}", t_hel + .1 + k * .35, a, .3, "power1.out"))
    js_ += [mv(f"#{sid}-c0, #{sid}-c1, #{sid}-c2, #{sid}-c3", {"y": -20, "opacity": .55}, t_bus - .2, .5),
            rev(f"#{sid}-bz", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_bus - .1, a, .45),
            rev(f"#{sid}-cb", {"width": 700}, {"width": 70}, t_cut - .1, a, 1.2, "power2.inOut"),
            count(f"{sid}-cl", 20, 2, t_cut - .1, 1.2, "Math.round(v) + ' min'"),
            rev(f"#{sid}-ns", {"scaleX": 0, "opacity": 0}, {"scaleX": 1, "opacity": 1}, t_cre - .2, a, .5, "power2.out"),
            X.type_on(f"{sid}-nst", "24-hour help desk in 30 languages", t_cre + .2, 1.1)]
    _ = (t_ask, t_exp, t_cos, t_ser)
    return html, "\n".join(js_)


def s08c(sid, a, b):
    """from the prompt, a cable drops through the ground and runs to a campus of halls that keeps extending"""
    t_req, t_sof, t_beh, t_adv, t_lie, t_vas, t_phy = (W("requires", 360.0), W("software.", 361.6), W("Behind", 362.7), W("advanced", 363.6),
                                                      W("lies", 365.5), W("vast", 366.0), W("physical", 366.4))
    G = 430                                                                       # the ground line
    iso = Iso(860, 500, 1.0)
    halls = ""
    hall_js = []
    for k in range(7):
        x0 = k * 150
        bx, by = iso.base(x0 + 130, 120)
        halls += iso.box(x0, 0, 0, 130, 120, 60, "#3a4a68", idd=f"{sid}-h{k}")
        halls += "".join(f'<circle class="{sid}-led" cx="{iso.p(x0 + 30 + j * 30, 120, 34)[0]:.1f}" cy="{iso.p(x0 + 30 + j * 30, 120, 34)[1]:.1f}" r="3" fill="{TEAL}" opacity="0"/>' for j in range(3))
        at = (t_adv - .1) if k < 2 else (t_vas - .15 + (k - 2) * .28)
        hall_js.append(grow(f"#{sid}-h{k}", bx, by, at, a, .5))
    cable = f"M960,250 L960,{G + 60} Q960,{G + 110} 1010,{G + 110} L{iso.p(0, 60)[0] - 40:.0f},{G + 110} L{iso.p(0, 60)[0]:.0f},{iso.p(0, 60)[1]:.0f}"
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs><linearGradient id="{sid}-soil" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2a2218"/>'
           f'<stop offset="1" stop-color="#120f0a"/></linearGradient></defs>'
           f'<rect id="{sid}-soil" x="0" y="{G}" width="1920" height="{820 - G}" fill="url(#{sid}-soil)" opacity="0"/>'
           f'<line id="{sid}-gl" x1="0" x2="1920" y1="{G}" y2="{G}" stroke="#6a5a40" stroke-width="3" opacity="0"/>'
           + X.path(f"{sid}-cab", cable, TEAL, 6) + f'<g id="{sid}-pk" opacity="0">{PULSE}</g>{halls}</svg>')
    box = (f'<div id="{sid}-bx" style="position:absolute;left:760px;top:170px;width:400px;height:72px;border-radius:36px;background:#16213a;border:2px solid #3a4c70;'
           f'font:500 26px/72px Inter;color:{CREAM};text-align:center">Write a thank-you note…</div>'
           f'<div id="{sid}-sw" style="position:absolute;left:1190px;top:186px;font:700 26px Inter;color:{MUTED};opacity:0">← the software you see</div>')
    labs = (label(f"{sid}-l1", 260, 760, "the physical infrastructure behind it", 30, GOLD)
            + label(f"{sid}-l2", 260, 800, "processors · servers · cooling · electricity", 24, MUTED, 600))
    html = (bg(LIT) + head("MORE THAN SOFTWARE", "Behind the screen", 110, 96, 600, 46) + svg + box + labs
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · schematic, not to scale", 56, 30))
    ride = X.ride(f"{sid}-cab", f"{sid}-pk-dot", 0, 0, 0)          # placeholder (replaced below by a flow along the cable)
    _ = ride
    pk_svg, pk_js = X.flow(sid, f"{sid}-pf", cable, 4, PULSE, t_beh, t_beh, .45, 1.6, "power1.inOut")
    html = html.replace(f'<g id="{sid}-pk" opacity="0">{PULSE}</g>', pk_svg)
    js_ = [rev(f"#{sid}-sw", {"opacity": 0, "x": -12}, {"opacity": 1, "x": 0}, t_sof - .2, a, .4),
           rev(f"#{sid}-gl", {"opacity": 0}, {"opacity": 1}, t_req - .1, a, .4),
           rev(f"#{sid}-soil", {"opacity": 0}, {"opacity": 1}, t_beh - .3, a, .5),
           X.draw(f"#{sid}-cab", t_req, a, t_beh + .6 - t_req, "power1.inOut"), pk_js, *hall_js,
           f"tl.set('#{sid} .{sid}-led', {{ opacity: 0 }}, {a:.3f});",
           loop(f"#{sid} .{sid}-led", {"opacity": .25}, {"opacity": 1}, t_lie, b, .4, True),
           rev(f"#{sid}-l1", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0}, t_phy - .1, a, .45),
           rev(f"#{sid}-l2", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0}, t_phy + .5, a, .45)]
    return html, "\n".join(js_)


def s08d(sid, a, b):
    """a processor, lit; numbers stream through its grid of cores and out as results (ILLUSTRATION)"""
    t_spe, t_pro, t_per, t_eno, t_cal = W("Specialized", 368.3), W("processors", 369.0), W("perform", 369.6), W("enormous", 370.5), W("calculations.", 371.9)
    iso = Iso(620, 560, 1.0)
    chip = (iso.box(-40, -40, 0, 420, 420, 18, "#1f6a50", idd=f"{sid}-pcb")
            + iso.box(60, 60, 18, 220, 220, 22, "#3a4256", idd=f"{sid}-pkg")
            + "".join(iso.box(80 + i * 50, 80 + j * 50, 40, 40, 40, 6, "#5a6a8a", idd=f"{sid}-core{i}{j}") for j in range(4) for i in range(4)))
    rnd = random.Random(5)
    grid = "".join(f'<text class="{sid}-n" x="{1130 + c * 82}" y="{330 + r * 62}" font-family="Liberation Mono" font-size="34" fill="{CREAM}" opacity="0">'
                   f'{rnd.randint(0, 9)}.{rnd.randint(0, 9)}</text>' for r in range(7) for c in range(8))
    svg = f'<svg class="full" viewBox="0 0 1920 1080">{chip}{grid}</svg>'
    fl_svg, fl_js = X.flow(sid, f"{sid}-f", f"M{iso.p(340, 170, 40)[0]:.0f},{iso.p(340, 170, 40)[1]:.0f} C1000,420 1060,420 1120,420", 14, PULSE, t_per, t_per, .2, .7, "power1.in")
    svg = svg.replace("</svg>", fl_svg + "</svg>")
    lab = (label(f"{sid}-l1", 260, 760, "specialized processor", 30, GOLD) + label(f"{sid}-l2", 1130, 770, "numbers multiplied, added, passed on", 26, MUTED, 600)
           + f'<div id="{sid}-ct" style="position:absolute;left:1130px;top:200px;font:700 24px Inter;letter-spacing:.12em;color:{MUTED}">'
           f'CALCULATIONS <span id="{sid}-cv" style="color:{TEAL}">0</span></div>')
    html = (bg(LIT) + head("1 · PROCESSORS", "Calculation at scale", 110, 96, 900, 46) + svg + lab
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · schematic chip; the counter is illustrative", 56, 30))
    cores = [f"#{sid}-core{i}{j}" for j in range(4) for i in range(4)]
    js_ = [rev(f"#{sid}-pcb, #{sid}-pkg", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .05, a, .5),
           rev(", ".join(cores), {"opacity": 0}, {"opacity": 1, "stagger": .05}, t_spe - .1, a, .3),
           rev(", ".join(cores), {"filter": "brightness(1)"}, {"filter": "brightness(1.9)", "stagger": .04}, t_pro - .1, a, .25),
           rev(f"#{sid}-l1", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0}, t_pro, a, .4),
           fl_js,
           driver(a, b, f"const n = Math.max(0, t - {t_per:.3f}); cv.textContent = n <= 0 ? '0' : Math.round(Math.pow(10, Math.min(15, 3 + n * 3.4))).toLocaleString('en-US');"
                        f" for (let k = 0; k < N.length; k++) {{ const on = t > {t_per:.3f} + (k % 8) * .07 + Math.floor(k / 8) * .05; N[k].setAttribute('opacity', on ? .9 : 0);"
                        f" if (on) N[k].textContent = (((k * 7 + Math.floor(t * 12)) * 37) % 97 / 10).toFixed(1); }}",
                  f"const N = [...document.querySelectorAll('#{sid} .{sid}-n')], cv = document.getElementById('{sid}-cv');"),
           rev(f"#{sid}-ct", {"opacity": 0}, {"opacity": 1}, t_per - .1, a, .3),
           rev(f"#{sid}-l2", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0}, t_cal - .2, a, .4)]
    _ = t_eno
    return html, "\n".join(js_)


def s08e(sid, a, b):
    """a hall in cutaway: racks rise in rows (servers); a chiller's loop draws and cold water travels, the heat gauge
    falls (cooling); pylons carry power in, pulses travel, the meter runs (electricity)"""
    t_ser, t_ins, t_dat, t_coo, t_pre, t_ove = W("Servers", 373.4), W("inside", 374.4), W("data", 376.1), W("Cooling", 377.9), W("prevent", 378.7), W("overheating.", 380.4)
    t_ele, t_net, t_sup, t_ene, t_kee, t_run = W("Electricity", 381.9), W("networks", 382.4), W("supply", 383.2), W("energy", 384.1), W("keep", 385.7), W("running.", 386.8)
    iso = Iso(700, 470, 1.0)
    floor = iso.box(0, 0, -10, 620, 420, 10, "#283248", idd=f"{sid}-fl")
    wall = iso.poly([(0, 0, 0), (620, 0, 0), (620, 0, 160), (0, 0, 160)], "#1c2438", f'id="{sid}-wl" stroke="#0a0e16" stroke-width="1.5"')
    racks, rjs = "", []
    order = 0
    for row in range(3):
        for k in range(6):
            x, y = 40 + k * 95, 60 + row * 120
            bx, by = iso.base(x + 60, y + 50)
            racks += iso.box(x, y, 0, 60, 50, 110, "#3c4a66", idd=f"{sid}-r{row}{k}")
            racks += "".join(f'<circle class="{sid}-led" cx="{iso.p(x + 12 + j * 18, y + 50, 90 - 0)[0]:.1f}" cy="{iso.p(x + 12 + j * 18, y + 50, 90)[1]:.1f}" r="2.6" fill="{TEAL}" opacity="0"/>' for j in range(3))
            at = (t_ser - .1 + order * .08) if order < 6 else (t_dat - .3 + (order - 6) * .06)
            rjs.append(grow(f"#{sid}-r{row}{k}", bx, by, at, a, .4))
            order += 1
    heat = f'<ellipse id="{sid}-heat" cx="{iso.p(310, 210, 120)[0]:.0f}" cy="{iso.p(310, 210, 120)[1]:.0f}" rx="330" ry="150" fill="url(#{sid}-hg)" opacity="0"/>'
    chiller = iso.box(-260, 140, 0, 150, 130, 90, "#3a5a7a", idd=f"{sid}-ch")
    cx0, cy0 = iso.p(-110, 205, 60)
    loop_d = (f"M{cx0:.0f},{cy0:.0f} L{iso.p(20, 205, 120)[0]:.0f},{iso.p(20, 205, 120)[1]:.0f} L{iso.p(600, 205, 120)[0]:.0f},{iso.p(600, 205, 120)[1]:.0f} "
              f"L{iso.p(600, 330, 120)[0]:.0f},{iso.p(600, 330, 120)[1]:.0f} L{iso.p(20, 330, 120)[0]:.0f},{iso.p(20, 330, 120)[1]:.0f} L{iso.p(-110, 250, 60)[0]:.0f},{iso.p(-110, 250, 60)[1]:.0f}")
    dr_svg, dr_js = X.flow(sid, f"{sid}-cw", loop_d, 18, DROP, t_coo, t_coo, .2, 2.4, "none", keep=False)
    pyl = ""
    pts = [(1840, 330), (1640, 380), (1440, 430), (1260, 480)]
    for k, (px, py) in enumerate(pts):
        pyl += (f'<g id="{sid}-py{k}"><path d="M{px - 26},{py + 150} L{px},{py} L{px + 26},{py + 150} M{px - 40},{py + 30} L{px + 40},{py + 30} M{px - 18},{py + 80} L{px + 18},{py + 80}" '
                f'fill="none" stroke="#8a96b0" stroke-width="5" stroke-linejoin="round"/></g>')
    sx_, sy_ = iso.p(640, 120, 40)
    wire = "M" + " L".join(f"{px},{py + 30}" for px, py in pts) + f" L{sx_ + 60:.0f},{sy_:.0f}"
    sub = f'<g id="{sid}-sub">{iso.box(650, 60, 0, 90, 90, 50, "#5a5030")}</g>'
    bo_svg, bo_js = X.flow(sid, f"{sid}-pw", wire, 12, BOLT, t_sup - .1, t_sup - .1, .3, 1.4, "none")
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs><radialGradient id="{sid}-hg"><stop offset="0" stop-color="{CORAL}" stop-opacity=".55"/>'
           f'<stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></radialGradient></defs>{floor}{wall}{chiller}{racks}{heat}'
           + X.path(f"{sid}-lp", loop_d, COOL, 7, 'opacity="0"') + dr_svg + pyl + sub + X.path(f"{sid}-wire", wire, "#ffd84a", 4) + bo_svg + '</svg>')
    gauge = (f'<div id="{sid}-g" style="position:absolute;left:150px;top:560px;width:250px;padding:14px 18px;border-radius:12px;background:#0e1626;border:2px solid #2a3a56">'
             f'<div style="font:700 20px Inter;letter-spacing:.12em;color:{MUTED}">CHIP TEMPERATURE</div>'
             f'<div style="position:relative;margin-top:12px;height:18px;border-radius:9px;background:linear-gradient(90deg,{COOL},{GOLD},{CORAL})">'
             f'<div id="{sid}-gn" style="position:absolute;top:-6px;left:0;width:6px;height:30px;background:{CREAM};border-radius:3px"></div></div>'
             f'<div id="{sid}-gt" style="margin-top:10px;font:800 30px Inter;color:{CREAM}">safe</div></div>')
    meter = (f'<div id="{sid}-m" style="position:absolute;left:1440px;top:640px;width:340px;padding:14px 18px;border-radius:12px;background:#0e1626;border:2px solid #3a3420">'
             f'<div style="font:700 20px Inter;letter-spacing:.12em;color:{MUTED}">POWER DRAWN</div>'
             f'<div id="{sid}-mv" style="font:800 40px Fraunces;color:#ffd84a">0 MWh</div></div>')
    labs = (label(f"{sid}-l1", 820, 790, "2 · servers in a data centre", 28, GOLD) + label(f"{sid}-l2", 150, 500, "3 · cooling", 28, COOL)
            + label(f"{sid}-l3", 1440, 270, "4 · electricity", 28, "#ffd84a"))
    html = (bg(LIT) + head("THE PHYSICAL STACK", "Halls, cold water and power", 110, 96, 900, 46) + svg + gauge + meter + labs
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · schematic data centre; gauge and meter illustrative", 56, 30))
    ncool = .5
    js_ = [rev(f"#{sid}-fl, #{sid}-wl", {"opacity": 0}, {"opacity": 1}, a + .05, a, .4), *rjs,
           rev(f"#{sid}-l1", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0}, t_ins, a, .4),
           f"tl.set('#{sid} .{sid}-led', {{ opacity: 0 }}, {a:.3f});",
           loop(f"#{sid} .{sid}-led", {"opacity": .2}, {"opacity": 1}, t_dat, b, .35, True),
           # cooling: the heat is there before the water; the loop draws; drops travel; the gauge falls to safe
           rev(f"#{sid}-heat", {"opacity": 0}, {"opacity": 1}, t_dat + .2, a, 1.2),
           rev(f"#{sid}-g", {"opacity": 0}, {"opacity": 1}, t_dat + .2, a, .4),
           rev(f"#{sid}-gn", {"left": 6}, {"left": 214}, t_dat + .2, a, 1.3, "power1.in"),
           f"tl.set('#{sid}-gt', {{ color: '{CREAM}' }}, {a:.3f});",
           grow(f"#{sid}-ch", *iso.base(-110, 270), t_coo - .2, a, .5),
           rev(f"#{sid}-l2", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0}, t_coo - .1, a, .4),
           X.draw(f"#{sid}-lp", t_coo, a, 1.0, "power1.inOut"), dr_js,
           mv(f"#{sid}-heat", {"opacity": .1}, t_pre, 2.2, "power1.inOut"),
           mv(f"#{sid}-gn", {"left": 40}, t_pre, 2.2, "power1.inOut"),
           driver(a, b, f"gt.textContent = t < {t_dat + .6:.3f} ? 'safe' : (t < {t_pre + 1.6:.3f} ? 'too hot' : 'safe'); gt.style.color = (t >= {t_dat + .6:.3f} && t < {t_pre + 1.6:.3f}) ? '{CORAL}' : '{CREAM}';",
                  f"const gt = document.getElementById('{sid}-gt');"),
           # electricity: pylons rise in from the right, the wire draws, power pulses travel, the meter runs
           *[grow(f"#{sid}-py{k}", pts[k][0], pts[k][1] + 150, t_ele - .2 + k * .15, a, .45) for k in range(4)],
           rev(f"#{sid}-sub", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_net - .1, a, .4),
           rev(f"#{sid}-l3", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0}, t_ele, a, .4),
           X.draw(f"#{sid}-wire", t_net, a, .9, "power1.inOut"), bo_js,
           rev(f"#{sid}-m", {"opacity": 0}, {"opacity": 1}, t_ene - .3, a, .4),
           count(f"{sid}-mv", 0, 2400, t_ene - .2, b - t_ene, "Math.round(v).toLocaleString('en-US') + ' MWh'", "none")]
    _ = (t_ove, t_kee, t_run, ncool)
    return html, "\n".join(js_)
