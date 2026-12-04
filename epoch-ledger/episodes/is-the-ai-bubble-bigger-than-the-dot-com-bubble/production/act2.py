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
import studio as SD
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
            rev(f"#{sid}-cb", {"width": 700}, {"width": 70}, W("exploring", 354.2) - .1, a, t_cut + 1.1 - W("exploring", 354.2), "power1.inOut"),
            count(f"{sid}-cl", 20, 2, W("exploring", 354.2) - .1, t_cut + 1.1 - W("exploring", 354.2), "Math.round(v) + ' min'", "power1.inOut"),
            rev(f"#{sid}-ns", {"scaleX": 0, "opacity": 0}, {"scaleX": 1, "opacity": 1}, t_cre - .2, a, .5, "power2.out"),
            X.type_on(f"{sid}-nst", "24-hour help desk in 30 languages", t_cre + .2, 1.1)]
    _ = (t_ask, t_exp, t_cos, t_ser)
    # motion audit: the request is typed before the four answers arrive; the cost falls as the business explores
    html += (f'<div id="{sid}-pp" style="position:absolute;left:560px;top:330px;width:800px;height:64px;border-radius:32px;background:#16213a;border:2px solid #3a4c70;'
             f'font:500 28px/64px Inter;color:{CREAM};padding-left:32px;box-sizing:border-box;opacity:0"><span id="{sid}-ppt"></span><span style="color:{GOLD}">|</span></div>')
    js_ += [rev(f"#{sid}-pp", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, a + .05, a, .4),
            X.type_on(f"{sid}-ppt", "Could you help me with something?", a + .35, 1.9),
            mv(f"#{sid}-pp", {"opacity": 0, "y": -40}, W("write,", 348.9) - .55, .3)]
    return html, "\n".join(js_)


def s08c(sid, a, b):
    """from the prompt, a cable drops through the ground and runs to a campus of halls that keeps extending"""
    t_req, t_sof, t_beh, t_adv, t_lie, t_vas, t_phy = (W("requires", 360.0), W("software.", 361.6), W("Behind", 362.7), W("advanced", 363.6),
                                                      W("lies", 365.5), W("vast", 366.0), W("physical", 366.4))
    G = 430                                                                       # the ground line
    iso = Iso(700, 470, .62)
    halls = ""
    hall_js = []
    hp = SD.get("dchall")
    for k in range(7):
        x0 = k * 150
        bx, by = iso.base(x0 + 130, 120)
        halls += SD.image(hp, iso, x0, 0, 0, idd=f"{sid}-h{k}")
        halls += "".join(f'<circle class="{sid}-led" cx="{iso.p(x0 + 30 + j * 30, 120, 34)[0]:.1f}" cy="{iso.p(x0 + 30 + j * 30, 120, 34)[1]:.1f}" r="3" fill="{TEAL}" opacity="0"/>' for j in range(3))
        at = (t_adv - .1) if k < 2 else (t_vas - .15 + (k - 2) * .28)
        hall_js.append(grow(f"#{sid}-h{k}", bx, by, at, a, .5))
    liso = Iso(1460, 352, 2.9)                                                   # the laptop on the surface
    # a compact page: an oversized zoomed page (beyond the WebGL drawing buffer) bakes the model off its origin
    lap = SD.image(SD.render("devices_z3", "devices", {}, 3.0, (1500, 1000)), liso, idd=f"{sid}-lap")
    lx, ly = liso.p(-14, -14, 3)
    cable = f"M{lx:.0f},{ly:.0f} L{lx:.0f},{G + 60} Q{lx:.0f},{G + 110} {lx - 50:.0f},{G + 110} L{iso.p(0, 60)[0] - 40:.0f},{G + 110} L{iso.p(0, 60)[0]:.0f},{iso.p(0, 60)[1]:.0f}"
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs><linearGradient id="{sid}-soil" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2a2218"/>'
           f'<stop offset="1" stop-color="#120f0a"/></linearGradient></defs>'
           f'<rect id="{sid}-soil" x="0" y="{G}" width="1920" height="{820 - G}" fill="url(#{sid}-soil)" opacity="0"/>'
           f'<line id="{sid}-gl" x1="0" x2="1920" y1="{G}" y2="{G}" stroke="#6a5a40" stroke-width="3" opacity="0"/>'
           + X.path(f"{sid}-cab", cable, TEAL, 6) + lap + f'<g id="{sid}-pk" opacity="0">{PULSE}</g>{halls}</svg>')
    box = (f'<div id="{sid}-bx" style="position:absolute;left:600px;top:150px;width:400px;height:72px;border-radius:36px;background:#16213a;border:2px solid #3a4c70;'
           f'font:500 26px/72px Inter;color:{CREAM};text-align:center">Write a thank-you note…</div>'
           f'<div id="{sid}-sw" style="position:absolute;left:1030px;top:166px;font:700 26px Inter;color:{MUTED};opacity:0">← the software you see</div>')
    labs = (label(f"{sid}-l1", 260, 760, "the physical infrastructure behind it", 30, GOLD)
            + label(f"{sid}-l2", 260, 800, "processors · servers · cooling · electricity", 24, MUTED, 600))
    html = (bg(LIT) + head("MORE THAN SOFTWARE", "Behind the screen", 110, 96, 600, 46) + svg + box + labs
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic laptop and data-centre halls, not to scale", 56, 30))
    pk_svg, pk_js = X.flow(sid, f"{sid}-pf", cable, 4, PULSE, t_beh, t_beh, .45, 1.6, "power1.inOut")
    html = html.replace(f'<g id="{sid}-pk" opacity="0">{PULSE}</g>', pk_svg)
    js_ = [rev(f"#{sid}-lap", {"opacity": 0, "y": 18}, {"opacity": 1, "y": 0}, a + .05, a, .5),
           rev(f"#{sid}-sw", {"opacity": 0, "x": -12}, {"opacity": 1, "x": 0}, t_sof - .2, a, .4),
           rev(f"#{sid}-gl", {"opacity": 0}, {"opacity": 1}, t_req - .1, a, .4),
           rev(f"#{sid}-soil", {"opacity": 1, "attr": {"y": 820, "height": 0}}, {"opacity": 1, "attr": {"y": G, "height": 820 - G}}, a + .1, a, t_req - a - .05, "power1.inOut"),
           X.draw(f"#{sid}-cab", t_req, a, t_beh + .6 - t_req, "power1.inOut"), pk_js, *hall_js,
           f"tl.set('#{sid} .{sid}-led', {{ opacity: 0 }}, {a:.3f});",
           loop(f"#{sid} .{sid}-led", {"opacity": .25}, {"opacity": 1}, t_lie, b, .4, True),
           rev(f"#{sid}-l1", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0}, t_phy - .1, a, .45),
           rev(f"#{sid}-l2", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0}, t_phy + .5, a, .45)]
    return html, "\n".join(js_)


def s08d(sid, a, b):
    """a processor, lit; numbers stream through its grid of cores and out as results (ILLUSTRATION)"""
    t_spe, t_pro, t_per, t_eno, t_cal = W("Specialized", 368.3), W("processors", 369.0), W("perform", 369.6), W("enormous", 370.5), W("calculations.", 371.9)
    iso = Iso(650, 410, 1.0)
    chip = SD.image(SD.get("processor", zoom=1.3), iso, idd=f"{sid}-pcb")
    tile = lambda i, j: [iso.p(90 + i * 40 + u, 90 + j * 40 + v, 15) for u, v in ((1, 1), (38, 1), (38, 38), (1, 38))]
    chip += "".join(f'<polygon id="{sid}-core{i}{j}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in tile(i, j))}" fill="#6ad8ff" opacity="0" style="mix-blend-mode:screen"/>'
                    for j in range(4) for i in range(4))
    rnd = random.Random(5)
    grid = "".join(f'<text class="{sid}-n" x="{1130 + c * 82}" y="{330 + r * 62}" font-family="Liberation Mono" font-size="34" fill="{CREAM}" opacity="0">'
                   f'{rnd.randint(0, 9)}.{rnd.randint(0, 9)}</text>' for r in range(7) for c in range(8))
    svg = f'<svg class="full" viewBox="0 0 1920 1080">{chip}{grid}</svg>'
    fl_svg, fl_js = X.flow(sid, f"{sid}-f", f"M{iso.p(252, 170, 15)[0]:.0f},{iso.p(252, 170, 15)[1]:.0f} C1000,420 1060,420 1120,420", 14, PULSE, t_per, t_per, .2, .7, "power1.in")
    svg = svg.replace("</svg>", fl_svg + "</svg>")
    lab = (label(f"{sid}-l1", 170, 380, "specialized processor", 30, GOLD) + label(f"{sid}-l2", 1130, 770, "numbers multiplied, added, passed on", 26, MUTED, 600)
           + f'<div id="{sid}-ct" style="position:absolute;left:1130px;top:200px;font:700 24px Inter;letter-spacing:.12em;color:{MUTED}">'
           f'CALCULATIONS <span id="{sid}-cv" style="color:{TEAL}">0</span></div>')
    html = (bg(LIT) + head("1 · PROCESSORS", "Calculation at scale", 110, 96, 900, 46) + svg + lab
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · a generic processor on its board; the counter is illustrative", 56, 30))
    cores = [f"#{sid}-core{i}{j}" for j in range(4) for i in range(4)]
    js_ = [rev(f"#{sid}-pcb", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, a + .05, a, .5),
           rev(", ".join(cores), {"opacity": 0}, {"opacity": .28, "stagger": .05}, t_spe - .1, a, .3),
           rev(", ".join(cores), {"opacity": .28}, {"opacity": .8, "stagger": .04}, t_pro - .1, a, .25),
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


def pipe_svg(idd, d, col, w=12, extra=""):
    """a pipe drawn as a lit cylinder: dark casing, body colour, specular line (all three draw together)"""
    return (f'<g {extra}>' + X.path(f"{idd}-o", d, "#0a0e16", w + 5) + X.path(f"{idd}", d, col, w)
            + X.path(f"{idd}-h", d, shade(col, 1.55), max(2, w * .22), 'transform="translate(0,-2.5)" stroke-opacity=".8"') + '</g>')


def s08e(sid, a, b):
    """a data hall in cutaway: detailed racks rise in rows (servers); an air-cooled chiller's supply and return pipes
    draw over the aisles and coolant circulates, the heat gauge falls (cooling); lattice pylons carry a line to a
    substation and a feeder into the hall, current flows, the demand meter climbs in MW (electricity)"""
    t_ser, t_ins, t_dat, t_coo, t_pre, t_ove = W("Servers", 373.4), W("inside", 374.4), W("data", 376.1), W("Cooling", 377.9), W("prevent", 378.7), W("overheating.", 380.4)
    t_ele, t_net, t_sup, t_ene, t_kee, t_run = W("Electricity", 381.9), W("networks", 382.4), W("supply", 383.2), W("energy", 384.1), W("keep", 385.7), W("running.", 386.8)
    iso = Iso(560, 440, .92)
    hall = SD.image(SD.get("hall", w=620, d=420), iso, idd=f"{sid}-fl")
    racks, rjs = "", []
    rp = [SD.get(f"rack{v}", "rack", seed=3 + v) for v in range(3)]
    order = 0
    for row in range(3):
        for k in range(6):
            x, y = 40 + k * 95, 60 + row * 120
            bx, by = iso.base(x + 60, y + 50)
            racks += f'<g id="{sid}-r{row}{k}">' + SD.image(rp[(row + k) % 3], iso, x, y) + '</g>'
            racks += "".join(f'<circle class="{sid}-led" cx="{iso.p(x + 49 - j * 3, y + 50, 20 + j * 31)[0]:.1f}" cy="{iso.p(x + 49 - j * 3, y + 50, 20 + j * 31)[1]:.1f}" r="2.2" fill="#3cff8a" opacity="0"/>' for j in range(3))
            at = (t_ser - .1 + order * .4) if order < 6 else (t_dat - .3 + (order - 6) * .06)
            rjs.append(grow(f"#{sid}-r{row}{k}", bx, by, at, a, .4))
            order += 1
    heat = f'<ellipse id="{sid}-heat" cx="{iso.p(310, 210, 120)[0]:.0f}" cy="{iso.p(310, 210, 120)[1]:.0f}" rx="300" ry="140" fill="url(#{sid}-hg)" opacity="0"/>'
    CX, CY = -250, 150                                                     # the chiller, outside the hall's left wall
    chiller = f'<g id="{sid}-ch">' + SD.image(SD.get("chiller"), iso, CX, CY) + '</g>'
    sx, sy, sz = CX - 30, CY + 40, 60                                      # supply header (anchor), return header below
    rx_, ry_, rz = CX - 18, CY + 90, 64
    Z = 128                                                                # pipe run height, above the racks
    pts = lambda L: "M" + " L".join(f"{iso.p(*q)[0]:.1f},{iso.p(*q)[1]:.1f}" for q in L)
    sup = pts([(sx, sy, sz), (sx, sy, Z), (sx, 145, Z), (620, 145, Z), (620, 265, Z)])
    ret = pts([(620, 265, Z), (rx_, 265, Z), (rx_, ry_, Z), (rx_, ry_, rz)])
    d1, j1 = X.flow(sid, f"{sid}-cw", sup, 16, DROP, t_coo + .4, t_coo + .4, .22, 2.2, "none", keep=False)
    d2, j2 = X.flow(sid, f"{sid}-hw", ret, 16, DROP.replace(COOL, "#ff8a5c").replace("#d8f0ff", "#ffe0d0"), t_coo + 1.4, t_coo + 1.4, .22, 2.2, "none", keep=False)
    # power: three lattice pylons recede to the upper right; the line lands on a substation; a feeder enters the hall
    py = SD.get("pylon", h=120)
    PYL = [(560, -330), (470, -560), (380, -790)]
    pyl = "".join(f'<g id="{sid}-py{k}">' + SD.image(py, iso, x, y) + '</g>' for k, (x, y) in enumerate(PYL))
    tips = [iso.p(x + 18 - (18 - 4) * (.72 ** .75) + 23, y, 120 * .72 - 11) for x, y in PYL]
    SX, SY_ = 600, -130
    sub = f'<g id="{sid}-sub">' + SD.image(SD.get("substation"), iso, SX, SY_) + '</g>'
    sin = iso.p(SX, SY_ - 32, 44)
    feed = iso.p(SX - 40, SY_ + 40, 30), iso.p(560, -6, 30)
    far = (tips[2][0] + 160, tips[2][1] - 70)
    sag = lambda p, q: f"Q{(p[0] + q[0]) / 2:.0f},{(p[1] + q[1]) / 2 + 22:.0f} {q[0]:.0f},{q[1]:.0f}"
    wire = (f"M{far[0]:.0f},{far[1]:.0f} " + sag(far, tips[2]) + " " + sag(tips[2], tips[1]) + " " + sag(tips[1], tips[0]) + " " + sag(tips[0], sin)
            + f" L{feed[0][0]:.0f},{feed[0][1]:.0f} L{feed[1][0]:.0f},{feed[1][1]:.0f}")
    bo_svg, bo_js = X.flow(sid, f"{sid}-pw", wire, 12, BOLT, t_sup - .1, t_sup - .1, .3, 1.6, "none")
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs><radialGradient id="{sid}-hg"><stop offset="0" stop-color="{CORAL}" stop-opacity=".5"/>'
           f'<stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></radialGradient></defs>{hall}{chiller}{racks}{heat}'
           + pipe_svg(f"{sid}-lp", sup, "#2f7fd8", 11, 'opacity="1"') + pipe_svg(f"{sid}-rp", ret, "#d8503a", 11) + d1 + d2
           + pyl + sub + X.path(f"{sid}-wire", wire, "#ffd84a", 3.5) + bo_svg + '</svg>')
    gauge = (f'<div id="{sid}-g" style="position:absolute;left:110px;top:640px;width:250px;padding:14px 18px;border-radius:12px;background:#0e1626;border:2px solid #2a3a56">'
             f'<div style="font:700 20px Inter;letter-spacing:.12em;color:{MUTED}">CHIP TEMPERATURE</div>'
             f'<div style="position:relative;margin-top:12px;height:18px;border-radius:9px;background:linear-gradient(90deg,{COOL},{GOLD},{CORAL})">'
             f'<div id="{sid}-gn" style="position:absolute;top:-6px;left:0;width:6px;height:30px;background:{CREAM};border-radius:3px"></div></div>'
             f'<div id="{sid}-gt" style="margin-top:10px;font:800 30px Inter;color:{CREAM}">safe</div></div>')
    meter = (f'<div id="{sid}-m" style="position:absolute;left:1500px;top:640px;width:330px;padding:14px 18px;border-radius:12px;background:#0e1626;border:2px solid #3a3420">'
             f'<div style="font:700 20px Inter;letter-spacing:.12em;color:{MUTED}">POWER DEMAND</div>'
             f'<div id="{sid}-mv" style="font:800 40px Fraunces;color:#ffd84a">0 MW</div>'
             f'<div style="font:600 17px Inter;color:{MUTED};margin-top:2px">illustrative · rounded</div></div>')
    labs = (label(f"{sid}-l1", 640, 800, "2 · servers in a data centre", 28, GOLD) + label(f"{sid}-l2", 110, 590, "3 · cooling", 28, COOL)
            + label(f"{sid}-l3", 1500, 590, "4 · electricity", 28, "#ffd84a"))
    html = (bg(LIT) + head("THE PHYSICAL STACK", "Halls, cold water and power", 110, 96, 900, 46) + svg + gauge + meter + labs
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic data hall, chiller and grid; gauge and meter illustrative", 56, 30))
    pdraw = lambda p: f"#{p}, #{p}-o, #{p}-h"
    js_ = [rev(f"#{sid}-fl", {"opacity": 0}, {"opacity": 1}, a + .05, a, .4), *rjs,
           rev(f"#{sid}-l1", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0}, t_ins, a, .4),
           f"tl.set('#{sid} .{sid}-led', {{ opacity: 0 }}, {a:.3f});",
           loop(f"#{sid} .{sid}-led", {"opacity": .2}, {"opacity": 1}, t_dat, b, .35, True),
           rev(f"#{sid}-heat", {"opacity": 0}, {"opacity": 1}, t_dat + .2, a, 1.2),
           rev(f"#{sid}-g", {"opacity": 0}, {"opacity": 1}, t_dat + .2, a, .4),
           rev(f"#{sid}-gn", {"left": 6}, {"left": 214}, t_dat + .2, a, 1.3, "power1.in"),
           f"tl.set('#{sid}-gt', {{ color: '{CREAM}' }}, {a:.3f});",
           grow(f"#{sid}-ch", *iso.base(CX + 150, CY + 130), t_coo - .3, a, .5),
           rev(f"#{sid}-l2", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0}, t_coo - .1, a, .4),
           X.draw(pdraw(f"{sid}-lp"), t_coo, a, 1.0, "power1.inOut"), X.draw(pdraw(f"{sid}-rp"), t_coo + .8, a, 1.0, "power1.inOut"), j1, j2,
           mv(f"#{sid}-heat", {"opacity": .1}, t_pre, 2.2, "power1.inOut"),
           mv(f"#{sid}-gn", {"left": 40}, t_pre, 2.2, "power1.inOut"),
           driver(a, b, f"gt.textContent = t < {t_dat + .6:.3f} ? 'safe' : (t < {t_pre + 1.6:.3f} ? 'too hot' : 'safe'); gt.style.color = (t >= {t_dat + .6:.3f} && t < {t_pre + 1.6:.3f}) ? '{CORAL}' : '{CREAM}';",
                  f"const gt = document.getElementById('{sid}-gt');"),
           *[grow(f"#{sid}-py{k}", *iso.p(x, y), t_ele - .2 + (2 - k) * .18, a, .5) for k, (x, y) in enumerate(PYL)],
           rev(f"#{sid}-sub", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_net - .1, a, .4),
           rev(f"#{sid}-l3", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0}, t_ele, a, .4),
           X.draw(f"#{sid}-wire", t_net, a, 1.0, "power1.inOut"), bo_js,
           rev(f"#{sid}-m", {"opacity": 0}, {"opacity": 1}, t_ene - .3, a, .4),
           count(f"{sid}-mv", 0, 100, t_ene - .2, t_kee - t_ene + .6, "'≈ ' + Math.round(v / 10) * 10 + ' MW'", "power1.out")]
    _ = (t_ove, t_run)
    return html, "\n".join(js_)


# ═══ q09 ═══════════════════════════════════════════════════════════════════════════════════════════════════════
BUNDLE = ('<rect x="-17" y="-11" width="34" height="22" rx="3" fill="#e8b64c" stroke="#6a4c10" stroke-width="2"/>'
          '<rect x="-4" y="-11" width="8" height="22" fill="#f8e8b8"/>')
CAPEX_T = 5.5                                                   # ECB FSR Nov 2026 (fact_check c04_12)
SEVEN = ["Alphabet", "Amazon", "Broadcom", "Meta", "Microsoft", "Nvidia", "Oracle"]


def s09a(sid, a, b):
    """capital flows in from the left; cranes rise; new halls grow as the money arrives (ILLUSTRATION)"""
    t_bui, t_inf, t_req, t_sub, t_inv = W("Building", 388.0), W("infrastructure", 388.7), W("requires", 389.3), W("substantial", 390.4), W("investment.", 391.1)
    iso = Iso(700, 370, 1.0)
    halls, hj = "", []
    fin, frm = SD.get("dchall_s", "dchall", w=120, d=110, h=56), SD.get("dcframe_s", "dchall", w=120, d=110, h=56, frame=.45)
    for k in range(6):
        x0 = k * 140
        bx, by = iso.base(x0 + 120, 110)
        if k < 2:
            halls += SD.image(fin, iso, x0, 0, idd=f"{sid}-h{k}")
        else:
            at = t_req + .5 + (k - 2) * .55
            halls += f'<g id="{sid}-f{k}">' + SD.image(frm, iso, x0, 0) + '</g>' + SD.image(fin, iso, x0, 0, idd=f"{sid}-h{k}")
            hj += [rev(f"#{sid}-f{k}", {"opacity": 1}, {"opacity": 1}, a, a, .01),
                   grow(f"#{sid}-h{k}", bx, by, at, a, .5, "power2.out"), mv(f"#{sid}-f{k}", {"opacity": 0}, at + .35, .2)]
    c0, c1 = SD.get("crane"), SD.get("crane2", "crane", h=230, jib=170)
    cr = (f'<g id="{sid}-cr0">' + SD.image(c0, iso, 330, -40) + '</g>' + f'<g id="{sid}-cr1">' + SD.image(c1, iso, 620, -40) + '</g>')
    hk = iso.p(620 + 170 * .8, -40, 230 - 76)                                     # crane 2's hook
    load = (f'<line id="{sid}-ld" x1="{hk[0]:.0f}" y1="{hk[1]:.0f}" x2="{hk[0]:.0f}" y2="{hk[1] + 150:.0f}" stroke="#1a1d22" stroke-width="1.5"/>'
            f'<g id="{sid}-lb"><rect x="{hk[0] - 26:.0f}" y="{hk[1] + 150:.0f}" width="52" height="10" fill="#c3c9d1" stroke="#55607a" stroke-width="1.5"/>'
            f'<rect x="{hk[0] - 26:.0f}" y="{hk[1] + 141:.0f}" width="52" height="9" fill="#aeb6c0" stroke="#55607a" stroke-width="1.5"/></g>')
    cr += load
    path = f"M60,620 C300,620 420,{iso.p(280, 55)[1] + 40:.0f} {iso.p(280, 55)[0]:.0f},{iso.p(280, 55)[1]:.0f}"
    fl_svg, fl_js = X.flow(sid, f"{sid}-m", path, 16, BUNDLE, t_req - .2, t_req - .2, .2, 1.1, "power1.inOut")
    svg = f'<svg class="full" viewBox="0 0 1920 1080">{halls}{cr}' + X.path(f"{sid}-pth", path, "#3a4660", 18, 'stroke-opacity=".7"') + fl_svg + '</svg>'
    labs = label(f"{sid}-l0", 110, 560, "capital", 30, GOLD) + label(f"{sid}-l1", 1440, 760, "new halls, under construction", 28, CREAM)
    html = (bg(LIT) + head("THE BUILD-OUT", "Building it takes money", 110, 96, 900, 46) + svg + labs
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic data-centre halls under construction, not to scale", 56, 30))
    js_ = [rev(f"#{sid}-h0, #{sid}-h1", {"opacity": 0}, {"opacity": 1}, a + .05, a, .4),
           grow(f"#{sid}-cr0", iso.p(330, -40)[0], iso.p(330, -40)[1], t_bui - .1, a, .7, "power2.out"),
           grow(f"#{sid}-cr1", iso.p(620, -40)[0], iso.p(620, -40)[1], t_inf - .1, a, .7, "power2.out"),
           X.draw(f"#{sid}-pth", t_req - .4, a, .6, "power1.out"), fl_js, *hj,
           rev(f"#{sid}-l0", {"opacity": 0, "x": -12}, {"opacity": 1, "x": 0}, t_req - .3, a, .4),
           rev(f"#{sid}-l1", {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0}, t_sub, a, .4),
           rev(f"#{sid}-lb", {"y": 0}, {"y": -138}, t_sub - .2, a, t_inv + 1.0 - t_sub, "power1.inOut"),
           rev(f"#{sid}-ld", {"attr": {"y2": hk[1] + 150}}, {"attr": {"y2": hk[1] + 12}}, t_sub - .2, a, t_inv + 1.0 - t_sub, "power1.inOut")]
    return html, "\n".join(js_)


def tower(sid, x, ybase, w, htop, tid="tw"):
    """an outline (dashed) tower: the forecast, drawn from its base; a counter rides its top"""
    return (f'<rect id="{sid}-{tid}f" x="{x}" y="{ybase}" width="{w}" height="0" fill="url(#{sid}-hatch)" opacity=".9"/>'
            f'<rect id="{sid}-{tid}" x="{x}" y="{ybase}" width="{w}" height="0" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="14 10"/>')


HATCH = lambda sid: (f'<pattern id="{sid}-hatch" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                     f'<rect width="16" height="16" fill="rgba(232,182,76,.05)"/><line x1="0" y1="0" x2="0" y2="16" stroke="rgba(232,182,76,.22)" stroke-width="4"/></pattern>')


def s09b(sid, a, b):
    """the source (ECB, Nov 2026) and its sentence, highlighted; the seven names, each on its word, all alike; a
    bracket gathers them into one outline tower that rises to $5.5T by 2030 with its counter (FORECAST)"""
    t_nov, t_eur, t_hig, t_est, t_cum, t_cap, t_sev = (W("November,", 392.8), W("European", 394.8), W("highlighted", 396.0), W("estimates", 396.6),
                                                       W("cumulative", 398.2), W("capital", 398.7), W("seven", 400.7))
    t_names = [W(n + ("," if n != "Oracle" else ","), t) for n, t in zip(SEVEN, (404.0, 404.8, 406.0, 406.8, 407.4, 408.5, 409.1))]
    t_cou, t_app, t_tri, t_by, t_30 = W("could", 410.0), W("approximately", 410.5), W("trillion", 412.5), W("by", 412.9), W("2030.", 413.9)
    src = (f'<div id="{sid}-src" style="position:absolute;left:110px;top:240px;width:640px;padding:26px 30px;background:#f3ead8;color:#1a1a1a;border-radius:6px;'
           f'box-shadow:0 22px 50px rgba(0,0,0,.55);transform:rotate(-1.2deg)">'
           f'<div style="font:700 20px Inter;letter-spacing:.14em;color:#6a5a40">EUROPEAN CENTRAL BANK</div>'
           f'<div style="font:700 30px \'Liberation Serif\';margin-top:6px">Financial Stability Review</div>'
           f'<div style="font:500 22px Inter;color:#6a5a40;margin-top:2px">November 2026 · box: the debt financing of AI</div>'
           f'<div style="position:relative;margin-top:22px;font:italic 27px/1.42 \'Liberation Serif\'">'
           f'<span id="{sid}-hl" style="position:absolute;left:-6px;top:2px;width:584px;height:118px;background:rgba(232,182,76,.45);border-radius:4px"></span>'
           f'<span style="position:relative">“Cumulative capital expenditure by US big tech firms alone is forecast to reach about USD 5.5 trillion by 2030, although estimates vary widely.”</span></div>'
           f'<div style="font:500 18px Inter;color:#6a5a40;margin-top:14px">quoted from the review; layout is ours</div></div>')
    defn = (f'<div id="{sid}-def" style="position:absolute;left:110px;top:700px;width:680px;font:600 24px/1.35 Inter;color:{MUTED}">'
            f'<b style="color:{CREAM}">capital expenditure</b> · <span id="{sid}-dft"></span></div>')
    names = "".join(f'<div id="{sid}-n{k}" style="position:absolute;left:880px;top:{236 + k * 72}px;width:260px;padding:10px 18px;border-radius:8px;background:#111a2c;'
                    f'border:2px solid #34466a;font:700 30px Inter;color:{CREAM}">{n}</div>' for k, n in enumerate(SEVEN))
    X0, X1, YB, YT = 1440, 1720, 760, 250
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs>{HATCH(sid)}</defs>'
           + X.path(f"{sid}-br", f"M1168,250 Q1200,250 1200,290 L1200,{(236 + 6 * 72 + 30 + 250) / 2 - 20:.0f} Q1200,{(236 + 6 * 72 + 30 + 250) / 2:.0f} 1230,{(236 + 6 * 72 + 30 + 250) / 2:.0f} "
                    f"M1200,{(236 + 6 * 72 + 30 + 250) / 2 + 20:.0f} L1200,{236 + 6 * 72 + 6} Q1200,{236 + 6 * 72 + 46} 1168,{236 + 6 * 72 + 46}", MUTED, 4)
           + X.arrow(f"{sid}-ar", 1236, 509, 1420, 509, GOLD, 6, 18)
           + f'<line x1="{X0 - 30}" x2="{X1 + 30}" y1="{YB}" y2="{YB}" stroke="#55607a" stroke-width="3"/>' + tower(sid, X0, YB, X1 - X0, YT) + '</svg>')
    tv = (f'<div id="{sid}-tv" style="position:absolute;left:{X0 - 20}px;top:{YB - 70}px;width:{X1 - X0 + 40}px;text-align:center;font:800 56px Fraunces;color:{GOLD};opacity:0">$0</div>'
          + label(f"{sid}-yr", (X0 + X1) // 2, YB + 14, "cumulative, to 2030", 26, CREAM, 700, "opacity:0", "center")
          + label(f"{sid}-gp", 880, 214 - 40, "seven US tech companies, as the ECB lists them", 22, MUTED, 600, "opacity:0"))
    html = (bg(LIT) + head("THE FORECAST", "A $5.5 trillion build-out?", 110, 96, 1100, 46) + src + defn + names + svg + tv
            + grain(sid, .1) + EF.badge("FORECAST", "Broker estimates (LSEG, 26 Oct 2026) via ECB Financial Stability Review, Nov 2026 · all capital spending", 56, 30))
    h = YB - YT
    js_ = [rev(f"#{sid}-src", {"opacity": 0, "y": 40, "rotation": -4}, {"opacity": 1, "y": 0, "rotation": -1.2}, t_nov - .1, a, 1.5, "power1.inOut"),
           X.sweep(f"#{sid}-hl", t_hig - .1, a, 2.6),
           rev(f"#{sid}-def", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0}, t_cap - .1, a, .45),
           rev(f"#{sid}-gp", {"opacity": 0}, {"opacity": 1}, t_sev - .1, a, .4)]
    for k, t in enumerate(t_names):
        js_.append(rev(f"#{sid}-n{k}", {"opacity": 0, "x": -60, "scale": 1.12}, {"opacity": 1, "x": 0, "scale": 1}, t - .15, a, .5, "power2.out"))
        js_.append(mv(f"#{sid}-sl{k}", {"opacity": 0, "x": 40}, t - .3, .25))
    js_ += [X.draw(f"#{sid}-br", t_cou - .3, a, .6, "power1.inOut"),
            X.arrow_grow(f"{sid}-ar", 1236, 509, 1420, 509, t_cou, a, .5, "power2.out"),
            rev(f"#{sid}-tv", {"opacity": 0}, {"opacity": 1}, t_app - .2, a, .3),
            rev(f"#{sid}-tw, #{sid}-twf", {"attr": {"y": YB, "height": 0}}, {"attr": {"y": YT, "height": h}}, t_app - .1, a, t_tri + .3 - t_app, "power1.inOut"),
            rev(f"#{sid}-tv", {"top": YB - 70}, {"top": YT - 74}, t_app - .1, a, t_tri + .3 - t_app, "power1.inOut"),
            count(f"{sid}-tv", 0, CAPEX_T, t_app - .1, t_tri + .3 - t_app, "'$' + v.toFixed(1) + 'T'", "power1.inOut"),
            rev(f"#{sid}-yr", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_by - .1, a, .4),
            mv(f"#{sid}-n0, #{sid}-n1, #{sid}-n2, #{sid}-n3, #{sid}-n4, #{sid}-n5, #{sid}-n6", {"borderColor": GOLD, "backgroundColor": "#3a2e12", "stagger": .2}, t_30 - .3, .4)]
    _ = (t_eur, t_est, t_cum)
    html += (f'<div id="{sid}-ul" style="position:absolute;left:140px;top:322px;width:0;height:5px;border-radius:3px;background:{GOLD};transform:rotate(-1.2deg)"></div>'
             + "".join(f'<div class="{sid}-slot" id="{sid}-sl{k}" style="position:absolute;left:880px;top:{236 + k * 72}px;width:260px;height:50px;border-radius:8px;'
                       f'border:3px dashed #6a7fa8;background:#0f1828;box-sizing:border-box;opacity:0"></div>' for k in range(7)))
    js_ += [rev(f"#{sid}-ul", {"width": 0}, {"width": 470}, t_eur - .2, a, 1.2, "power1.inOut"),
            X.type_on(f"{sid}-dft", "money spent on long-lived assets: data centres, chips, servers, networks, buildings", t_cap - .1, 2.1),
            rev(f"#{sid} .{sid}-slot", {"opacity": 0, "x": -70}, {"opacity": 1, "x": 0, "stagger": .42}, t_sev + .15, a, .9, "power2.out")]
    return html, "\n".join(js_)


def s09c(sid, a, b):
    """the tower is an outline because it is a forecast; a receipt for it is stamped NOT YET SPENT; its top blurs into
    a range (estimates vary); inside, AI and everything else, the split not separated in the estimate"""
    t_for, t_ana, t_not, t_spe, t_var, t_inc, t_all, t_onl, t_ai = (W("forecast", 415.6), W("analysts'", 416.9), W("not", 418.5), W("spent.", 419.3),
                                                                  W("vary", 421.0), W("include", 422.7), W("all", 423.0), W("only", 425.9), W("AI.", 426.9))
    X0, X1, YB, YT = 700, 1020, 780, 250
    tiles, tj = "", []
    kinds = [("AI data centres", TEAL), ("warehouses", "#8a96b0"), ("offices", "#8a96b0"), ("networks", "#8a96b0"), ("devices", "#8a96b0")]
    rnd = random.Random(9)
    k = 0
    for row in range(10):
        for col in range(5):
            if rnd.random() < .12:
                continue
            kind = 0 if rnd.random() < .55 else rnd.randint(1, 4)
            x, y = X0 + 14 + col * 60, YB - 52 - row * 52
            tiles += f'<rect class="{sid}-t" x="{x}" y="{y}" width="50" height="42" rx="5" fill="{kinds[kind][1]}" opacity="0"/>'
            k += 1
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs>{HATCH(sid)}<linearGradient id="{sid}-fz" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity="0"/>'
           f'<stop offset=".5" stop-color="{GOLD}" stop-opacity=".35"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient></defs>'
           f'<line x1="{X0 - 40}" x2="{X1 + 40}" y1="{YB}" y2="{YB}" stroke="#55607a" stroke-width="3"/>'
           f'<rect x="{X0}" y="{YT}" width="{X1 - X0}" height="{YB - YT}" fill="url(#{sid}-hatch)"/>{tiles}'
           f'<rect id="{sid}-tw" x="{X0}" y="{YT}" width="{X1 - X0}" height="{YB - YT}" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="14 10"/>'
           f'<rect id="{sid}-fz" x="{X0 - 30}" y="{YT - 90}" width="{X1 - X0 + 60}" height="180" fill="url(#{sid}-fz)" opacity="0"/>'
           + "".join(f'<line class="{sid}-rg" x1="{X0 - 20}" x2="{X1 + 20}" y1="{YT + d}" y2="{YT + d}" stroke="{GOLD}" stroke-width="2" stroke-dasharray="6 8" opacity="0"/>' for d in (-80, -40, 40, 80))
           + X.path(f"{sid}-dv", f"M{X0 - 10},520 C{X0 + 80},470 {X1 - 80},590 {X1 + 10},540", CREAM, 3, 'stroke-dasharray="1 1"') + '</svg>')
    tv = (label(f"{sid}-tv", (X0 + X1) // 2, YT - 74, "$5.5T", 56, GOLD, 800, "font-family:Fraunces", "center")
          + label(f"{sid}-st", (X0 + X1) // 2, 470, "FORECAST", 44, "#1a1204", 900, f"background:{GOLD};padding:6px 18px;border-radius:6px;letter-spacing:.12em;opacity:0", "center"))
    notes = "".join(f'<div id="{sid}-an{k}" style="position:absolute;left:{x}px;top:{y}px;width:220px;padding:12px 14px;background:#f3ead8;color:#1a1a1a;'
                    f'transform:rotate({r}deg);box-shadow:0 8px 20px rgba(0,0,0,.45);font:italic 22px/1.3 \'Liberation Serif\'">{t}</div>'
                    for k, (x, y, r, t) in enumerate([(300, 300, -3, "analyst A:<br>capex to 2030 ≈ …"), (330, 450, 2, "analyst B:<br>a different total"),
                                                     (290, 600, -2, "analyst C:<br>another estimate")]))
    rec = (f'<div id="{sid}-rc" style="position:absolute;left:1180px;top:280px;width:330px;padding:22px 24px;background:#f6f1e6;color:#1a1a1a;font:600 24px/1.5 \'Liberation Mono\';'
           f'box-shadow:0 14px 30px rgba(0,0,0,.5)">RECEIPT<br>─────────────<br>capital spending<br>to 2030 ... $5.5T<br>─────────────<br>paid ......... ?'
           f'<div id="{sid}-rs" style="position:absolute;left:40px;top:120px;transform:rotate(-14deg);padding:6px 14px;border:5px solid {CORAL};color:{CORAL};font:900 34px Inter;letter-spacing:.06em;opacity:0">NOT YET SPENT</div></div>')
    leg = (label(f"{sid}-lg1", 1180, 640, "■ AI data centres", 26, TEAL) + label(f"{sid}-lg2", 1180, 680, "■ everything else: warehouses, offices, networks, devices", 26, "#aab4c8", 600)
           + label(f"{sid}-lg3", 1180, 724, "the estimate does not separate the two", 24, MUTED, 600)
           + label(f"{sid}-vr", X1 + 50, YT - 16, "estimates vary widely", 26, GOLD, 700))
    html = (bg(LIT) + head("READ THE LABEL", "A forecast, not a receipt", 110, 96, 900, 46) + svg + tv + notes + rec + leg
            + grain(sid, .1) + EF.badge("FORECAST", "ECB FSR Nov 2026 · broker estimates · range and tile mix illustrative", 56, 30))
    js_ = [rev(f"#{sid}-st", {"opacity": 0, "scale": 1.4}, {"opacity": 1, "scale": 1}, t_for - .1, a, .3, "back.out(2)"),
           *[rev(f"#{sid}-an{k}", {"opacity": 0, "x": -30}, {"opacity": 1, "x": 0}, t_ana - .2 + k * .3, a, .35, "back.out(1.5)") for k in range(3)],
           rev(f"#{sid}-rc", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_not - .3, a, .4),
           rev(f"#{sid}-rs", {"opacity": 0, "scale": 1.6}, {"opacity": 1, "scale": 1}, t_spe - .2, a, .25, "back.out(2)"),
           mv(f"#{sid}-st", {"opacity": 0}, t_var - .3, .3),
           rev(f"#{sid}-fz", {"opacity": 0}, {"opacity": 1}, t_var - .1, a, .6),
           rev(f"#{sid} .{sid}-rg", {"opacity": 0}, {"opacity": .9, "stagger": .12}, t_var, a, .3),
           rev(f"#{sid}-vr", {"opacity": 0, "x": -10}, {"opacity": 1, "x": 0}, t_var + .1, a, .4),
           mv(f"#{sid}-rc", {"opacity": 0, "y": -20}, t_inc - .4, .4),
           rev(f"#{sid} .{sid}-t", {"opacity": 0}, {"opacity": .92, "stagger": .055}, t_all - .2, a, .2),
           rev(f"#{sid}-lg1, #{sid}-lg2", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_all, a, .4),
           X.draw(f"#{sid}-dv", t_onl - .2, a, .8, "power1.inOut"),
           rev(f"#{sid}-lg3", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_ai - .2, a, .4)]
    return html, "\n".join(js_)


def s09d(sid, a, b):
    """even so: a ruler climbs the tower, $1T … $5T, each mark on the way up"""
    t_eve, t_sho, t_she, t_sca, t_exp = W("Even", 428.2), W("shows", 429.3), W("sheer", 429.9), W("scale", 430.1), W("expansion.", 430.9)
    X0, X1, YB, YT = 860, 1180, 800, 200
    per = (YB - YT) / CAPEX_T
    marks = "".join(f'<g class="{sid}-mk" opacity="0"><line x1="{X0 - 30}" x2="{X0}" y1="{YB - k * per:.0f}" y2="{YB - k * per:.0f}" stroke="{CREAM}" stroke-width="3"/>'
                    f'<text x="{X0 - 40}" y="{YB - k * per + 9:.0f}" text-anchor="end" font-family="Inter" font-weight="700" font-size="28" fill="{CREAM}">${k}T</text></g>' for k in range(1, 6))
    iso = Iso(1330, 690, .55)
    campus = "".join(SD.image(SD.get("dchall_s", "dchall", w=120, d=110, h=56), iso, k * 140, 0) for k in range(4))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs>{HATCH(sid)}</defs><line x1="300" x2="1800" y1="{YB}" y2="{YB}" stroke="#55607a" stroke-width="3"/>'
           f'<rect x="{X0}" y="{YT}" width="{X1 - X0}" height="{YB - YT}" fill="url(#{sid}-hatch)"/>'
           f'<rect x="{X0}" y="{YT}" width="{X1 - X0}" height="{YB - YT}" fill="none" stroke="{GOLD}" stroke-width="4" stroke-dasharray="14 10"/>{marks}'
           f'<g id="{sid}-cp">{campus}</g><line id="{sid}-rl" x1="{X0 - 8}" x2="{X0 - 8}" y1="{YB}" y2="{YB}" stroke="{CREAM}" stroke-width="4"/></svg>')
    labs = (label(f"{sid}-tv", (X0 + X1) // 2, YT - 70, "$5.5T", 54, GOLD, 800, "font-family:Fraunces", "center")
            + label(f"{sid}-cl", 1290, 676, "one campus, for scale of the idea", 22, MUTED, 600, "opacity:0"))
    html = (bg(LIT) + head("EVEN SO", "The sheer scale", 110, 96, 700, 46) + svg + labs
            + grain(sid, .1) + EF.badge("FORECAST", "ECB FSR Nov 2026 · broker estimates, all capital spending", 56, 30))
    dur = t_exp + .3 - (t_sho - .1)
    js_ = [rev(f"#{sid}-rl", {"attr": {"y2": YB}}, {"attr": {"y2": YT}}, t_sho - .1, a, dur, "power1.inOut"),
           *[rev(f"#{sid} .{sid}-mk:nth-of-type({k + 1})", {"opacity": 0}, {"opacity": 1}, t_sho - .1 + dur * (k + 1) / CAPEX_T, a, .2) for k in range(5)],
           rev(f"#{sid}-cp", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_eve, a, .5),
           rev(f"#{sid}-cl", {"opacity": 0}, {"opacity": 1}, t_eve + .3, a, .4)]
    _ = (t_she, t_sca)
    return html, "\n".join(js_)


def s09e(sid, a, b):
    """today: solid money leaves the company into building; an arrow grows to tomorrow, where an outline of the
    value they expect rises, still empty"""
    t_com, t_spe, t_tod, t_bec, t_exp, t_ser, t_gen, t_sub, t_val, t_tom = (W("Companies", 432.2), W("spending", 432.9), W("today", 433.2), W("because", 433.8),
                                                                          W("expect", 434.8), W("services", 435.7), W("generate", 437.1), W("substantial", 437.5),
                                                                          W("value", 439.0), W("tomorrow.", 439.5))
    iso = Iso(330, 560, .8)
    co = SD.image(SD.get("hq"), iso, 0, 0, idd=f"{sid}-co")
    site = (f'<g id="{sid}-si">' + SD.image(SD.get("dcframe_l", "dchall", w=170, d=150, h=70, frame=.35), iso, 380, -40) + '</g>'
            + SD.image(SD.get("dchall_l", "dchall", w=170, d=150, h=70), iso, 380, -40, idd=f"{sid}-sd"))
    p0, p1 = iso.p(160, 70, 120), iso.p(380, 40, 70)
    path = f"M{p0[0]:.0f},{p0[1]:.0f} Q{(p0[0] + p1[0]) / 2:.0f},{min(p0[1], p1[1]) - 120:.0f} {p1[0]:.0f},{p1[1]:.0f}"
    fl_svg, fl_js = X.flow(sid, f"{sid}-m", path, 18, COIN, t_spe - .1, t_spe - .1, .3, 1.0, "power1.inOut")
    VX0, VX1, VB, VT = 1360, 1640, 760, 300
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs>{HATCH(sid)}</defs>{co}{site}{fl_svg}'
           f'<line x1="200" x2="1760" y1="840" y2="840" stroke="#3a4660" stroke-width="3"/>'
           + X.arrow(f"{sid}-ar", 820, 600, 1320, 600, CREAM, 6, 20)
           + f'<rect id="{sid}-vf" x="{VX0}" y="{VB}" width="{VX1 - VX0}" height="0" fill="url(#{sid}-hatch)"/>'
           f'<rect id="{sid}-vo" x="{VX0}" y="{VB}" width="{VX1 - VX0}" height="0" fill="none" stroke="{GREEN}" stroke-width="4" stroke-dasharray="14 10"/></svg>')
    labs = (label(f"{sid}-td", 330, 860, "TODAY · spending", 28, GOLD, 800, "", "center") + label(f"{sid}-tm", (VX0 + VX1) // 2, 860, "TOMORROW · expected value", 28, GREEN, 800, "opacity:0", "center")
            + label(f"{sid}-sv", (VX0 + VX1) // 2, 252, "AI services, earning…?", 28, CREAM, 700, "opacity:0", "center"))
    html = (bg(LIT) + head("THE BET", "Spend today, earn tomorrow", 110, 96, 900, 46) + svg + labs
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · not to scale", 56, 30))
    js_ = [rev(f"#{sid}-co, #{sid}-si", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_com - .1, a, .45), fl_js,
           grow(f"#{sid}-sd", *iso.p(550, 110), t_tod, a, t_exp - t_tod + 1.5, "power1.inOut"),
           X.arrow_grow(f"{sid}-ar", 820, 600, 1320, 600, t_bec, a, t_exp + .3 - t_bec, "power2.inOut"),
           rev(f"#{sid}-tm", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_exp, a, .4),
           rev(f"#{sid}-sv", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_ser - .2, a, .4),
           rev(f"#{sid}-vo, #{sid}-vf", {"attr": {"y": VB, "height": 0}}, {"attr": {"y": VT, "height": VB - VT}}, t_gen - .1, a, b - .1 - (t_gen - .1), "power1.inOut")]
    _ = (t_sub, t_tom)
    return html, "\n".join(js_)


def meter3d(sid, mid, x, top, w, h, col, label_txt):
    """a lit glass gauge (like the reservoir): an element whose height is tweened; label under"""
    return (f'<div style="position:absolute;left:{x}px;top:{top}px;width:{w}px;height:{h}px;border-radius:14px;background:linear-gradient(90deg,#0a101c,#1a2640 45%,#070b14);'
            f'border:3px solid #8a98b4;overflow:hidden;box-shadow:0 26px 40px rgba(0,0,0,.55)">'
            f'<div id="{sid}-{mid}" style="position:absolute;left:0;right:0;bottom:0;height:0;background:linear-gradient(90deg,{shade(col, .55)},{col} 45%,{shade(col, 1.3)} 55%,{shade(col, .5)})"></div>'
            f'<div style="position:absolute;left:18px;top:8px;bottom:8px;width:16px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.2),rgba(255,255,255,0))"></div></div>'
            f'<div style="position:absolute;left:{x - 40}px;top:{top + h + 16}px;width:{w + 80}px;text-align:center;font:700 28px Inter;color:{CREAM}">{label_txt}</div>')


def s09f(sid, a, b):
    """two gauges side by side: money spent rises steadily; profitable returns barely move; a gap bracket and ≠"""
    t_spe, t_mon, t_ear, t_pro, t_ret, t_two, t_dif = W("spending", 440.7), W("money", 441.0), W("earning", 442.0), W("profitable", 442.3), W("returns", 442.9), W("two", 444.8), W("different", 445.3)
    H, TOP = 460, 260
    html = (bg(LIT) + head("TWO DIFFERENT THINGS", "Spending is not earning", 110, 96, 900, 46)
            + meter3d(sid, "ms", 560, TOP, 240, H, GOLD, "money spent") + meter3d(sid, "mr", 1120, TOP, 240, H, GREEN, "profitable returns")
            + f'<div id="{sid}-tg" style="position:absolute;left:1112px;top:{TOP + 70}px;width:256px;border-top:3px dashed {GREEN};opacity:0"></div>'
            + label(f"{sid}-tgl", 1384, TOP + 54, "what the spending needs", 24, GREEN, 600, "opacity:0")
            + f'<div id="{sid}-ne" style="position:absolute;left:880px;top:{TOP + 150}px;width:160px;text-align:center;font:800 120px Fraunces;color:{CREAM};opacity:0">≠</div>'
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · levels illustrative", 56, 30))
    js_ = [rev(f"#{sid}-ms", {"height": 0}, {"height": H - 50}, t_spe - .1, a, t_two - t_spe, "power1.inOut"),
           rev(f"#{sid}-mr", {"height": 0}, {"height": 70}, t_ear - .1, a, 2.6, "power1.inOut"),
           rev(f"#{sid}-tg, #{sid}-tgl", {"opacity": 0}, {"opacity": 1}, t_ret - .1, a, .4),
           rev(f"#{sid}-ne", {"opacity": 0, "scale": .6}, {"opacity": 1, "scale": 1}, t_dif - .2, a, .45, "back.out(2)")]
    _ = (t_mon, t_pro)
    return html, "\n".join(js_)


# ═══ q10 · the simplified AI economy: one chain, carried through the shots ═════════════════════════════════════
ST = [("fab", "chip maker", 290), ("cloud", "cloud company", 740), ("dev", "AI developer", 1190), ("town", "businesses & customers", 1630)]
SY = 470                                    # the stations' base line
GOODS_Y, MONEY_Y = 300, 560                 # lanes: goods/services flow right above, money flows left below
STAGES = {"fab": 1, "cloud": 2, "dev": 3, "town": 4}


def station(sid, key, cx, cy=SY, s=.62):
    """a station: the entity's detailed illustration (plate studio, studio3d.js), centred on cx; returns svg.
    One design per entity everywhere (art direction 18): fab = chip maker, cloud = cloud company, dev = AI developer,
    town = businesses & customers (high street; consumer devices ride the service flows)."""
    s *= 1.25                                  # detailed plates need more room than the old blocks to read
    iso = Iso(cx, cy - 60, s)
    body = SD.image(SD.get(key), iso)
    if key == "dev":     # the model at work: a network glowing on the tower's glass (animated by the shots)
        gx, gy = iso.p(-14, 70, 92)
        body += (f'<g id="{sid}-nn" opacity="0">' + "".join(f'<circle cx="{gx - 34 * s / .62 + i * 34 * s / .62:.0f}" cy="{gy - 30 * s / .62 + j * 30 * s / .62 + i * 17 * s / .62:.0f}" r="{6 * s / .62:.1f}" fill="{TEAL}"/>'
                                                       for i in range(3) for j in range(3))
                 + "".join(f'<line x1="{gx - 34 * s / .62 + i * 34 * s / .62:.0f}" y1="{gy - 30 * s / .62 + j * 30 * s / .62 + i * 17 * s / .62:.0f}" x2="{gx + i * 34 * s / .62:.0f}" '
                           f'y2="{gy - 30 * s / .62 + k * 30 * s / .62 + (i + 1) * 17 * s / .62:.0f}" stroke="{TEAL}" stroke-width="1.5" opacity=".7"/>'
                           for i in range(2) for j in range(3) for k in range(3)) + '</g>')
    return f'<g id="{sid}-{key}">{body}</g>'


def chain_parts(sid, stage=4, meters=True, funding=False):
    """the four stations, lanes and revenue meters; stage = how many stations exist at the shot start"""
    svg = ""
    for k, (key, name, cx) in enumerate(ST):
        svg += station(sid, key, cx)
    lanes = (f'<line id="{sid}-gl" x1="{ST[0][2] + 90}" x2="{ST[3][2] - 90}" y1="{GOODS_Y}" y2="{GOODS_Y}" stroke="{TEAL}" stroke-width="3" stroke-dasharray="4 10" opacity=".55"/>'
             f'<line id="{sid}-ml" x1="{ST[0][2] + 90}" x2="{ST[3][2] - 90}" y1="{MONEY_Y}" y2="{MONEY_Y}" stroke="{GOLD}" stroke-width="3" stroke-dasharray="4 10" opacity=".55"/>')
    names = "".join(label(f"{sid}-nm{k}", cx, SY + 110, name, 26, CREAM, 700, "", "center") for k, (key, name, cx) in enumerate(ST))
    mt = ""
    if meters:
        for k, (key, name, cx) in enumerate(ST[:3]):
            mt += (f'<div id="{sid}-mb{k}" style="position:absolute;left:{cx - 70}px;top:640px;width:140px;height:150px;border-radius:10px;'
                   f'background:linear-gradient(90deg,#0a101c,#1a2640 45%,#070b14);border:2px solid #8a98b4;overflow:hidden">'
                   f'<div id="{sid}-mr{k}" style="position:absolute;left:0;right:0;bottom:0;height:0;background:linear-gradient(90deg,#7a5410,#e9b84e 45%,#f6d27a 55%,#6a460c)"></div>'
                   + (f'<div id="{sid}-mf{k}" style="position:absolute;right:0;width:36px;bottom:0;height:0;background:linear-gradient(90deg,#24508a,{BLUE},#1a3a68)"></div>' if funding else "")
                   + f'</div><div id="{sid}-ml{k}" style="position:absolute;left:{cx - 100}px;top:798px;width:200px;text-align:center;font:700 20px Inter;color:{MUTED};letter-spacing:.1em">REVENUE</div>')
    return svg, lanes, names, mt


def lane_path(i, j, lane):
    """from station i to station j along a lane (goods: rightward above; money: leftward below)"""
    xi, xj = ST[i][2], ST[j][2]
    y = GOODS_Y if lane == "g" else MONEY_Y
    yi = SY - 120 if lane == "g" else SY + 40
    return f"M{xi + (70 if xj > xi else -70)},{yi} Q{xi + (110 if xj > xi else -110)},{y} {(xi + xj) / 2:.0f},{y} T{xj + (-70 if xj > xi else 70)},{yi}"


def chain_flows(sid, spec):
    """spec: list of (name, i, j, lane, token, at, every, until, dur) → svg, js"""
    svg, jsx = "", []
    for name, i, j, lane, tok, at, every, until, dur in spec:
        n = max(1, int((until - at) / every) + 1)
        s, jj = X.flow(sid, f"{sid}-{name}", lane_path(i, j, lane), n, tok, at, at, every, dur, "power1.inOut")
        svg += s
        jsx.append(jj)
    return svg, "\n".join(jsx)


SERVICE = f'<rect x="-14" y="-10" width="28" height="20" rx="4" fill="#2a2a50" stroke="{TEAL}" stroke-width="2"/><circle r="4" fill="{TEAL}"/>'


def running(a, b, pre=1.6):
    """flows already running when a shot opens (so the cut does not empty the lanes)"""
    return a - pre


def s10a(sid, a, b):
    """a blueprint: the ground line draws, four empty plots appear on 'simplified', the title writes"""
    t_und, t_fin, t_ris, t_ima, t_sim, t_eco = W("understand", 448.4), W("financial", 449.5), W("risks,", 450.0), W("imagine", 451.4), W("simplified", 451.8), W("economy.", 453.9)
    grid = "".join(f'<line x1="{x}" x2="{x}" y1="160" y2="840" stroke="#1a2a48" stroke-width="1"/>' for x in range(120, 1820, 80)) + \
           "".join(f'<line x1="120" x2="1800" y1="{y}" y2="{y}" stroke="#1a2a48" stroke-width="1"/>' for y in range(160, 850, 80))
    plots = "".join(f'<g id="{sid}-pl{k}" opacity="0">' + Iso(cx, SY - 60, .775).poly([(-150, -90, 0), (150, -90, 0), (150, 90, 0), (-150, 90, 0)], "none",
                    f'stroke="{BLUE}" stroke-width="3" stroke-dasharray="10 8"') + '</g>' for k, (_, _, cx) in enumerate(ST))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><g id="{sid}-grid" opacity="0">{grid}</g>{plots}'
           + X.path(f"{sid}-gr", "M120,560 L1800,560", "#3a5070", 3) + '</svg>')
    qs = "".join(label(f"{sid}-q{k}", cx, SY + 110, "?", 34, BLUE, 800, "opacity:0", "center") for k, (_, _, cx) in enumerate(ST))
    html = (bg("radial-gradient(ellipse 60% 64% at 50% 52%,#18284a,#0a1020 64%,#05070d)") + head("A SIMPLIFIED AI ECONOMY", "Follow the money", 110, 96, 900, 46)
            + svg + qs + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies", 56, 30))
    js_ = [X.draw(f"#{sid}-gr", a + .1, a, t_fin - a - .1, "power1.inOut"),
           rev(f"#{sid}-grid", {"opacity": 0}, {"opacity": 1}, t_fin - .3, a, 1.2),
           *[rev(f"#{sid}-pl{k}", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, t_fin - .15 + k * .6, a, .6) for k in range(4)],
           *[rev(f"#{sid}-q{k}", {"opacity": 0, "y": -30, "scale": .6}, {"opacity": 1, "y": 0, "scale": 1}, t_sim + .3 + k * .6, a, .4, "back.out(2)") for k in range(4)]]
    _ = (t_und, t_ris, t_ima, t_eco)
    return html, "\n".join(js_)


def s10b(sid, a, b):
    """the chain is built station by station; goods move right, money moves left, each on its verb"""
    t_sem, t_pro, t_chi = W("semiconductor", 455.2), W("produces", 457.0), W("chips.", 459.0)
    t_clo, t_pur, t_ins, t_dat = W("cloud", 460.4), W("purchases", 461.7), W("installs", 463.7), W("data", 465.5)
    t_dev, t_ren, t_tra, t_ope = W("developer", 467.4), W("rents", 468.1), W("train", 472.2), W("operate", 473.1)
    t_bus, t_cus, t_pay, t_use = W("businesses", 475.6), W("customers", 476.8), W("pay", 477.5), W("use", 478.3)
    svg, lanes, names, _ = chain_parts(sid, meters=False)
    fl_svg, fl_js = chain_flows(sid, [("c01", 0, 1, "g", CHIP, t_pur - .2, .55, b, 1.6), ("m10", 1, 0, "m", COIN, t_pur + .3, .55, b, 1.6),
                                      ("c12", 1, 2, "g", PULSE, t_ren - .1, .5, b, 1.5), ("m21", 2, 1, "m", COIN, t_ren + .3, .5, b, 1.5),
                                      ("c23", 2, 3, "g", SERVICE, t_pay - .4, .45, b, 1.4), ("m32", 3, 2, "m", COIN, t_pay - .1, .45, b, 1.4)])
    pile = "".join(f'<g transform="translate({ST[0][2] - 150 + (k % 4) * 30},{SY + 40 - (k // 4) * 26})"><g class="{sid}-cp" opacity="0">{CHIP}</g></g>' for k in range(8))
    html = (bg("radial-gradient(ellipse 60% 64% at 50% 52%,#18284a,#0a1020 64%,#05070d)") + head("A SIMPLIFIED AI ECONOMY", "Who pays whom", 110, 96, 900, 46)
            + f'<svg class="full" viewBox="0 0 1920 1080">{lanes}{svg}{pile}{fl_svg}</svg>' + names
            + label(f"{sid}-lg", 1500, 180, "▶ chips, computing, services", 24, TEAL, 700, "opacity:0") + label(f"{sid}-lm", 1500, 214, "◀ money", 24, GOLD, 700, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies", 56, 30))
    js_ = []
    for k, (key, name, cx) in enumerate(ST):
        t = (t_sem, t_clo, t_dev, t_bus)[k]
        js_ += [grow(f"#{sid}-{key}", cx, SY, t - .2, a, 1.8 if k == 0 else .6), rev(f"#{sid}-nm{k}", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t, a, .4)]
    js_ += [rev(f"#{sid} .{sid}-cp", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0, "stagger": .4}, t_pro - .1, a, .25),
            rev(f"#{sid}-gl", {"opacity": 0}, {"opacity": .55}, t_pur - .3, a, .4), rev(f"#{sid}-ml", {"opacity": 0}, {"opacity": .55}, t_pur, a, .4),
            rev(f"#{sid}-lg", {"opacity": 0}, {"opacity": 1}, t_pur - .1, a, .4), rev(f"#{sid}-lm", {"opacity": 0}, {"opacity": 1}, t_pur + .4, a, .4),
            mv(f"#{sid} .{sid}-cp", {"opacity": 0, "stagger": .15}, t_pur, .3),
            rev(f"#{sid}-nn", {"opacity": 0}, {"opacity": 1}, t_tra - .1, a, .8),
            loop(f"#{sid}-nn", {"opacity": 1}, {"opacity": .55}, t_ope, b, .5, True), fl_js]
    _ = (t_chi, t_ins, t_dat, t_cus, t_use)
    return html, "\n".join(js_)


def s10c(sid, a, b):
    """money moves; the revenue meters rise at every stage; only the customers' money is new (green, from outside),
    followed coin by coin; investors and lenders add funding into separate blue gauges"""
    t_mon, t_sup, t_rev, t_eve = W("Money", 481.3), W("supporting", 483.4), W("revenue", 483.8), W("every", 484.7)
    t_onl, t_fin, t_cus, t_bri, t_new, t_out = W("only", 488.1), W("final", 488.5), W("customers", 488.8), W("bring", 489.4), W("new", 490.1), W("outside.", 491.0)
    t_inv, t_len, t_put, t_fun, t_not, t_sal = W("Investors", 492.9), W("lenders", 493.3), W("put", 494.3), W("funding,", 496.2), W("not", 496.9), W("sales.", 497.1)
    svg, lanes, names, mt = chain_parts(sid, funding=True)
    r0 = running(a, b)
    fl_svg, fl_js = chain_flows(sid, [("c01", 0, 1, "g", CHIP, r0, .55, b, 1.6), ("m10", 1, 0, "m", COIN, r0, .55, b, 1.6),
                                      ("c12", 1, 2, "g", PULSE, r0, .5, b, 1.5), ("m21", 2, 1, "m", COIN, r0, .5, b, 1.5),
                                      ("c23", 2, 3, "g", SERVICE, r0, .45, b, 1.4), ("m32", 3, 2, "m", COIN, r0, .45, t_onl - .3, 1.4),
                                      ("g32", 3, 2, "m", COIN_G, t_onl - .3, .45, b, 1.4)])
    # one green coin followed from outside, through every station
    trail = (f"M1900,{MONEY_Y + 60} L{ST[3][2] + 80},{MONEY_Y + 60} " + "L" + lane_path(3, 2, "m")[1:]
             + " " + lane_path(2, 1, "m").replace("M", "L", 1) + " " + lane_path(1, 0, "m").replace("M", "L", 1))
    one_svg, one_js = X.flow(sid, f"{sid}-one", trail, 1, f'<circle r="22" fill="{GREEN}" opacity=".35"/>{COIN_G}', t_bri - .2, t_bri - .2, 1, t_sal - t_bri - .2, "power1.inOut", keep=True)
    out = X.arrow(f"{sid}-oa", 1900, MONEY_Y + 60, ST[3][2] + 90, MONEY_Y + 60, GREEN, 6, 18)
    drops = ""
    djs = []
    for k in (1, 2):
        cx = ST[k][2]
        fsvg, fjs = X.flow(sid, f"{sid}-iv{k}", f"M{cx + 50},120 L{cx + 50},{SY - 150}", 8, BUNDLE.replace("#e8b64c", BLUE).replace("#6a4c10", "#1a3a68").replace("#f8e8b8", "#d8ecff"),
                           t_put - .4 + k * .2, t_put - .4 + k * .2, .35, .8, "power1.in")
        drops += fsvg
        djs.append(fjs)
    html = (bg("radial-gradient(ellipse 60% 64% at 50% 52%,#18284a,#0a1020 64%,#05070d)") + head("A SIMPLIFIED AI ECONOMY", "Only customers bring new money", 110, 96, 1000, 46)
            + f'<svg class="full" viewBox="0 0 1920 1080">{lanes}{svg}{fl_svg}{out}{drops}{one_svg}</svg>' + names + mt
            + label(f"{sid}-ol", 1640, MONEY_Y + 84, "new money, from outside", 24, GREEN, 800, "opacity:0")
            + label(f"{sid}-pa", 960, MONEY_Y + 6, "passed along", 22, GOLD, 700, "opacity:0", "center")
            + label(f"{sid}-il", 1000, 130, "investors & lenders: funding, not sales", 26, BLUE, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies · levels illustrative", 56, 30))
    js_ = [fl_js,
           *[rev(f"#{sid}-mr{k}", {"height": 0}, {"height": 70 + k * 6}, t_sup - .1 + k * .35, a, 1.2, "power1.inOut") for k in range(3)],
           X.arrow_grow(f"{sid}-oa", 1900, MONEY_Y + 60, ST[3][2] + 90, MONEY_Y + 60, t_out - 1.0, a, .7, "power2.out"),
           rev(f"#{sid}-ol", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_new - .1, a, .4),
           one_js, rev(f"#{sid}-pa", {"opacity": 0}, {"opacity": 1}, t_out + .3, a, .4),
           rev(f"#{sid}-il", {"opacity": 0, "y": -10}, {"opacity": 1, "y": 0}, t_inv - .1, a, .4), *djs,
           *[rev(f"#{sid}-mf{k}", {"height": 0}, {"height": 60}, t_put + .4 + k * .2, a, 1.4, "power1.inOut") for k in (1, 2)],
           mv(f"#{sid}-il", {"color": CREAM}, t_not - .1, .3), mv(f"#{sid}-il", {"color": BLUE}, t_sal + .4, .3)]
    _ = (t_mon, t_rev, t_eve, t_onl, t_fin, t_cus, t_len, t_fun)
    return html, "\n".join(js_)


def s10d(sid, a, b):
    """demand expands: more customers, faster flows, each station's meter rises on its line; an outline arrow of
    expected profits climbs above the chain"""
    t_whe, t_dem, t_exp, t_ent, t_ben = W("When", 498.4), W("demand", 499.0), W("expands,", 499.5), W("entire", 500.9), W("benefit.", 502.1)
    t_chi, t_sel, t_clo, t_ren, t_ai, t_att = W("Chip", 503.3), W("sell", 504.4), W("Cloud", 506.9), W("rent", 507.8), W("AI", 510.9), W("attract", 512.1)
    t_inv, t_ant, t_hig, t_fut = W("investors", 514.6), W("anticipate", 515.3), W("higher", 516.4), W("future", 516.8)
    svg, lanes, names, mt = chain_parts(sid, funding=True)
    r0 = running(a, b)
    spec = [("c01", 0, 1, "g", CHIP, r0, .55, b, 1.6), ("m10", 1, 0, "m", COIN, r0, .55, b, 1.6), ("c12", 1, 2, "g", PULSE, r0, .5, b, 1.5),
            ("m21", 2, 1, "m", COIN, r0, .5, b, 1.5), ("c23", 2, 3, "g", SERVICE, r0, .45, b, 1.4), ("g32", 3, 2, "m", COIN_G, r0, .45, b, 1.4),
            ("g32b", 3, 2, "m", COIN_G, t_dem, .3, b, 1.4), ("c01b", 0, 1, "g", CHIP, t_sel - .2, .3, b, 1.6), ("m10b", 1, 0, "m", COIN, t_sel + .2, .3, b, 1.6),
            ("c12b", 1, 2, "g", PULSE, t_ren - .2, .28, b, 1.5), ("m21b", 2, 1, "m", COIN, t_ren + .2, .28, b, 1.5), ("c23b", 2, 3, "g", SERVICE, t_att - .2, .28, b, 1.4)]
    fl_svg, fl_js = chain_flows(sid, spec)
    rnd = random.Random(4)
    phone = (f'<rect x="-6" y="-11" width="12" height="22" rx="2.5" fill="#1b1e24" stroke="#8a96b0" stroke-width="1.2"/>'
             f'<rect x="-4.5" y="-8.5" width="9" height="15" rx="1" fill="{TEAL}" opacity=".85"/>')
    people = "".join(f'<g transform="translate({ST[3][2] - 200 + rnd.uniform(0, 400):.0f},{SY + 46 + rnd.uniform(0, 40):.0f})"><g class="{sid}-pp" opacity="0">{phone}</g></g>' for _ in range(32))
    tiso = Iso(ST[3][2], SY - 60, .775)
    town_more = "".join(f'<g id="{sid}-nx{k}">' + SD.image(SD.get(f"house{k}", "house", shop=k % 2 == 1, seed=300 + k, col=["#cdb89a", "#c9d4dc", "#b8c4a8", "#d9cdb4"][k],
                                                                  roof=[0x5a3a32, 0x3a4452, 0x4a3a2a, 0x5a3a32][k]), tiso, -150 + k * 82, 64) + '</g>' for k in range(4))
    arrow_up = X.path(f"{sid}-ex", f"M240,250 C700,250 1200,220 1700,140", GOLD, 5, 'stroke-dasharray="1 1"')
    html = (bg("radial-gradient(ellipse 60% 64% at 50% 52%,#18284a,#0a1020 64%,#05070d)") + head("WHEN DEMAND EXPANDS", "Everyone in the chain benefits", 110, 96, 1000, 46)
            + f'<svg class="full" viewBox="0 0 1920 1080">{lanes}{svg}{town_more}{people}{fl_svg}'
            + f'<g id="{sid}-exg">{arrow_up}</g></svg>' + names + mt
            + label(f"{sid}-exl", 1440, 92, "expected future profits", 28, GOLD, 800, "opacity:0;border:2px dashed #e8b64c;padding:4px 12px;border-radius:6px")
            + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies · levels illustrative", 56, 30))
    js_ = [fl_js, f"tl.set('#{sid}-mr0', {{ height: 70 }}, {a:.3f}); tl.set('#{sid}-mr1', {{ height: 76 }}, {a:.3f}); tl.set('#{sid}-mr2', {{ height: 82 }}, {a:.3f});"
           f" tl.set('#{sid}-mf1, #{sid}-mf2', {{ height: 60 }}, {a:.3f});",
           *[grow(f"#{sid}-nx{k}", *tiso.p(-150 + k * 82 + 60, 64 + 70), t_dem - .1 + k * .2, a, .45) for k in range(4)],
           rev(f"#{sid} .{sid}-pp", {"opacity": 0}, {"opacity": .9, "stagger": .04}, t_exp, a, .2),
           *[mv(f"#{sid}-mr{k}", {"height": 96 + k * 4}, t_ben - .2, .8) for k in range(3)],
           mv(f"#{sid}-mr0", {"height": 132}, t_sel, 1.4), mv(f"#{sid}-mr1", {"height": 136}, t_ren, 1.4), mv(f"#{sid}-mr2", {"height": 140}, t_att, 1.4),
           X.draw(f"#{sid}-ex", t_ant - .2, a, 1.6, "power1.inOut"),
           rev(f"#{sid}-exl", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_hig, a, .4)]
    _ = (t_whe, t_ent, t_chi, t_clo, t_ai, t_inv, t_fut)
    return html, "\n".join(js_)


# ═══ q11 · when the chain finances itself: the marked billion ══════════════════════════════════════════════════
TRI = {"fab": (420, 620), "dev": (960, 390), "cloud": (1500, 620)}
ROW = {"fab": (ST[0][2], SY), "cloud": (ST[1][2], SY), "dev": (ST[2][2], SY)}
P_FD = "M520,520 Q640,360 860,350"            # chip maker → developer (the investment)
P_DC = "M1060,350 Q1290,360 1410,520"         # developer → cloud (buying computing)
P_CF = "M1400,690 Q960,800 520,690"           # cloud → chip maker (buying chips)
P_DF_IN = "M870,420 Q700,450 560,560"         # shares, developer → chip maker
P_CD_IN = "M1380,560 Q1250,460 1060,430"      # computing, cloud → developer
P_FC_IN = "M540,640 Q960,720 1380,640"        # chips, chip maker → cloud
MARK = ('<rect x="-30" y="-19" width="60" height="38" rx="4" fill="#e8b64c" stroke="#6a4c10" stroke-width="2.5"/>'
        '<rect x="-30" y="-5" width="60" height="10" fill="#1f7a78"/><text y="-7" text-anchor="middle" font-family="Inter" font-weight="900" font-size="13" fill="#3a2a08">$1B</text>')
MARK_PART = ('<rect x="-20" y="-14" width="40" height="28" rx="4" fill="#e8b64c" stroke="#6a4c10" stroke-width="2.5"/>'
             '<rect x="-20" y="-4" width="40" height="8" fill="#1f7a78"/>')
CERT = (f'<rect x="-22" y="-16" width="44" height="32" rx="3" fill="#f3ead8" stroke="#8a7a5a" stroke-width="2"/>'
        f'<line x1="-14" x2="14" y1="-6" y2="-6" stroke="#8a7a5a" stroke-width="2"/><line x1="-14" x2="8" y1="2" y2="2" stroke="#8a7a5a" stroke-width="2"/>'
        f'<circle cx="12" cy="8" r="5" fill="{CORAL}"/>')
LEDGERS = {"fab": (70, 738, ["investment in shares", "revenue from chip sales"]),
           "dev": (1110, 150, ["cash from investor", "spent on computing"]),
           "cloud": (1430, 738, ["revenue from computing", "spent on chips"])}
LEDGER_NAMES = {"fab": "CHIP MAKER · BOOKS", "dev": "AI DEVELOPER · BOOKS", "cloud": "CLOUD COMPANY · BOOKS"}


def tri_station(sid, key, at_row=False):
    cx, cy = (ROW if at_row else TRI)[key]
    return station(sid, key, cx, cy, .62 if at_row else .58)


def ledger(sid, key, vals, shown=2):
    """a small book card: two rows, each a label and a value span ({sid}-{key}v{i}); rows beyond `shown` start hidden"""
    x, y, rows = LEDGERS[key]
    html = (f'<div id="{sid}-lg{key}" style="position:absolute;left:{x}px;top:{y}px;width:430px;padding:12px 18px;background:#f3ead8;color:#1a1a1a;border-radius:4px;'
            f'box-shadow:0 12px 28px rgba(0,0,0,.5)"><div style="font:700 17px Inter;letter-spacing:.14em;color:#6a5a40">{LEDGER_NAMES[key]}</div>')
    for i, r in enumerate(rows):
        html += (f'<div id="{sid}-{key}r{i}" style="position:relative;display:flex;justify-content:space-between;margin-top:8px;font:600 25px \'Liberation Serif\';'
                 f'border-bottom:1px solid #cfc2a6;padding-bottom:4px;opacity:{1 if i < shown else 0}"><span>{r}</span><b id="{sid}-{key}v{i}">{vals[i]}</b></div>')
    return html + '</div>'


def tri_names(sid):
    return "".join(label(f"{sid}-tn{key}", TRI[key][0], TRI[key][1] + 70, n, 26, CREAM, 700, "", "center") for key, n in (("fab", "chip maker"), ("cloud", "cloud company"))) \
        + label(f"{sid}-tndev", TRI["dev"][0] - 110, TRI["dev"][1] - 120, "AI developer", 26, CREAM, 700, "transform:translateX(-100%)")


def loop_arrows(sid, op=1):
    return "".join(f'<path id="{sid}-la{k}" d="{d}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="8 10" opacity="{op}"/>' for k, d in enumerate((P_FD, P_DC, P_CF)))


def s11a(sid, a, b):
    """the row of stations closes into a triangle; the customers fade back; a dashed loop draws between them"""
    t_but, t_bus, t_wit, t_eco, t_fin, t_one = W("But", 518.6), W("businesses", 519.9), W("within", 520.3), W("ecosystem", 521.1), W("finance", 522.7), W("another?", 523.8)
    svg = "".join(f'<g id="{sid}-g{key}">{station(sid, key, *ROW[key])}</g>' for key in ("fab", "cloud", "dev"))
    town = f'<g id="{sid}-gtown">{station(sid, "town", ST[3][2])}</g>'
    arrows = "".join(X.path(f"{sid}-la{k}", d, GOLD, 3) for k, d in enumerate((P_FD, P_DC, P_CF)))
    html = (bg("radial-gradient(ellipse 60% 64% at 50% 55%,#1a2a4a,#0a1020 64%,#05070d)") + head("WHEN THE CHAIN FINANCES ITSELF", "Money that goes round", 110, 96, 1000, 46)
            + f'<svg class="full" viewBox="0 0 1920 1080">{town}{svg}{arrows}</svg>' + tri_names(sid)
            + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies", 56, 30))
    js_ = [rev(f"#{sid}-gtown", {"opacity": 1}, {"opacity": 0, "x": 120}, t_but - .1, a, 1.5, "power1.in")]
    for key in ("fab", "cloud", "dev"):
        dx, dy = TRI[key][0] - ROW[key][0], TRI[key][1] - ROW[key][1]
        js_.append(rev(f"#{sid}-g{key}", {"x": 0, "y": 0}, {"x": dx, "y": dy}, t_but, a, t_bus + 1.3 - t_but, "power1.inOut"))
    js_ += [rev(f"#{sid}-tnfab, #{sid}-tndev, #{sid}-tncloud", {"opacity": 0}, {"opacity": 1, "stagger": .15}, t_eco, a, .4),
            *[X.draw(f"#{sid}-la{k}", t_fin - .2 + k * .35, a, .7, "power1.inOut") for k in range(3)]]
    _ = (t_but, t_wit, t_one)
    return html, "\n".join(js_)


def tri_base(sid, title, kicker, ledgers_html, extra_svg="", op_arrows=.55):
    svg = "".join(f'<g id="{sid}-g{key}">{tri_station(sid, key)}</g>' for key in ("fab", "cloud", "dev"))
    return (bg("radial-gradient(ellipse 60% 64% at 50% 55%,#1a2a4a,#0a1020 64%,#05070d)") + head(kicker, title, 110, 96, 1000, 46)
            + f'<svg class="full" viewBox="0 0 1920 1080">{svg}{loop_arrows(sid, op_arrows)}{extra_svg}</svg>' + tri_names(sid) + ledgers_html)


def s11b(sid, a, b):
    """the marked $1B travels to the developer as its books count it in; a share certificate travels back; the chip
    maker's books: an investment of $1B, and revenue still $0, circled: not a sale"""
    t_ima, t_chi, t_inv, t_one, t_bil, t_dev, t_exc, t_sha = (W("Imagine", 524.8), W("chip", 525.4), W("investing", 526.4), W("$1", 527.1), W("billion", 527.6),
                                                             W("developer", 529.4), W("exchange", 530.5), W("shares.", 531.4))
    t_ivt, t_not, t_sal = W("investment,", 533.1), W("not", 534.0), W("sale.", 534.4)
    m_svg, m_js = X.flow(sid, f"{sid}-mk", P_FD, 1, MARK, t_inv - .1, t_inv - .1, 1, 3.2, "power1.inOut", keep=True)
    c_svg, c_js = X.flow(sid, f"{sid}-ct", P_DF_IN, 1, CERT, t_exc - .2, t_exc - .2, 1, 1.9, "power1.inOut", keep=True)
    ring = X.path(f"{sid}-rg", "M318,794 a78,22 0 1,0 156,0 a78,22 0 1,0 -156,0", CORAL, 4)
    leds = ledger(sid, "fab", ["—", "$0"], 2) + ledger(sid, "dev", ["$0", "—"], 1)
    html = (tri_base(sid, "An investment, not a sale", "THE MARKED BILLION", leds, m_svg + c_svg + ring)
            + label(f"{sid}-nsl", 490, 784, "not a sale", 26, CORAL, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies · the stripe marks the chip maker's own money", 56, 30))
    js_ = [rev(f"#{sid}-gfab", {"filter": "brightness(1)"}, {"filter": "brightness(1.5)"}, t_chi - .1, a, .4),
           m_js, count(f"{sid}-devv0", 0, 1, t_dev - .1, 1.4, "v < .01 ? '$0' : '$' + v.toFixed(2).replace(/0$/, '').replace(/\\.$/, '') + 'B'", "power1.out"),
           c_js, f"tl.set('#{sid}-fabv0', {{ opacity: 1 }}, {a:.3f});",
           count(f"{sid}-fabv0", 0, 1, t_sha + .9, t_not - .2 - (t_sha + .9), "v < .01 ? '—' : '$' + v.toFixed(1).replace(/\\.0$/, '') + 'B'", "power1.out"),
           mv(f"#{sid}-gfab", {"filter": "brightness(1)"}, t_sha, .4),
           X.draw(f"#{sid}-rg", t_not - .2, a, .6, "power1.inOut"),
           rev(f"#{sid}-nsl", {"opacity": 0, "x": -10}, {"opacity": 1, "x": 0}, t_sal - .1, a, .35)]
    _ = (t_ima, t_one, t_bil, t_dev, t_ivt)
    html += f'<div id="{sid}-sw0" style="position:absolute;left:88px;top:776px;width:0;height:34px;background:rgba(232,182,76,.45)"></div>'
    js_ += [rev(f"#{sid}-sw0", {"width": 0}, {"width": 394}, t_sha + .9, a, t_not - .2 - (t_sha + .9), "power1.inOut")]
    return html, "\n".join(js_)


def s11c(sid, a, b):
    """part of the marked money pays the cloud for computing (computing flows back); the cloud then pays the chip
    maker for chips (chips flow across); each books a sale as it lands"""
    t_dev, t_use, t_par, t_fun, t_pur, t_com, t_ser = (W("developer", 535.5), W("uses", 536.1), W("part", 536.7), W("funding", 537.4), W("purchase", 538.4),
                                                      W("computing", 538.8), W("services.", 539.3))
    t_pro, t_pu2, t_chi, t_ori, t_man = W("provider", 541.3), W("purchases", 542.5), W("chips", 543.4), W("original", 544.5), W("manufacturer.", 545.0)
    ax, ay = 860, 350                                               # the $1B sits at the developer
    p_svg, p_js = X.flow(sid, f"{sid}-p1", P_DC, 1, MARK_PART, t_fun - .1, t_fun - .1, 1, t_pur + 1.3 - t_fun, "power1.inOut", keep=False)
    p2_svg, p2_js = X.flow(sid, f"{sid}-p2", P_CF, 1, MARK_PART, t_pu2 - .2, t_pu2 - .2, 1, 2.0, "power1.inOut", keep=True)
    cd_svg, cd_js = X.flow(sid, f"{sid}-cd", P_CD_IN, 8, PULSE, t_ser - .3, t_ser - .3, .3, 1.0, "power1.inOut")
    fc_svg, fc_js = X.flow(sid, f"{sid}-fc", P_FC_IN, 8, CHIP, t_chi - .2, t_chi - .2, .3, 1.4, "power1.inOut")
    big = f'<g id="{sid}-big" transform="translate({ax},{ay})">{MARK}</g><g id="{sid}-crt" transform="translate(560,560)">{CERT}</g>'
    leds = ledger(sid, "fab", ["$1B", "$0"], 2) + ledger(sid, "dev", ["$1B", "—"], 2) + ledger(sid, "cloud", ["—", "—"], 2)
    html = (tri_base(sid, "The money goes round", "THE MARKED BILLION", leds, big + p_svg + p2_svg + cd_svg + fc_svg)
            + label(f"{sid}-pl", ax - 175, ay - 14, "part of it", 24, GOLD, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies · the stripe marks the chip maker's own money", 56, 30))
    sale = "'sale ✓'"
    js_ = [rev(f"#{sid}-pl", {"opacity": 0, "y": 8}, {"opacity": 1, "y": 0}, t_par - .1, a, .35),
           rev(f"#{sid}-big", {"scale": 1, "svgOrigin": f"{ax} {ay}"}, {"scale": .78, "svgOrigin": f"{ax} {ay}"}, t_use, a, t_fun - t_use, "power1.inOut"),
           p_js, cd_js,
           driver(a, b, f"dv.textContent = t < {t_pur + .3:.3f} ? '—' : '− part'; cv.textContent = t < {t_pur + 1.3:.3f} ? '—' : {sale};"
                        f" cs.textContent = t < {t_pu2:.3f} ? '—' : '− part'; fv.textContent = t < {t_pu2 + 1.9:.3f} ? '$0' : {sale};"
                        f" fv.style.color = t < {t_pu2 + 1.9:.3f} ? '#1a1a1a' : '#1f7a4a'; cv.style.color = t < {t_pur + 1.3:.3f} ? '#1a1a1a' : '#1f7a4a';",
                  f"const dv = document.getElementById('{sid}-devv1'), cv = document.getElementById('{sid}-cloudv0'), cs = document.getElementById('{sid}-cloudv1'), fv = document.getElementById('{sid}-fabv1');"),
           p2_js, fc_js,
           rev(f"#{sid}-gcloud", {"filter": "brightness(1)"}, {"filter": "brightness(1.4)"}, t_pro - .1, a, .4), mv(f"#{sid}-gcloud", {"filter": "brightness(1)"}, t_pu2 + .6, .4),
           rev(f"#{sid}-gfab", {"filter": "brightness(1)"}, {"filter": "brightness(1.4)"}, t_ori - .1, a, .4)]
    _ = (t_dev, t_use, t_fun, t_com, t_man)
    js_ += [rev(f"#{sid}-gdev", {"filter": "brightness(1)"}, {"filter": "brightness(1.5)"}, t_dev - .2, a, .5), mv(f"#{sid}-gdev", {"filter": "brightness(1)"}, t_use, .6)]
    return html, "\n".join(js_)


def s11d(sid, a, b):
    """both sales are ticked as genuine revenue; then the stripe on the money at the chip maker lights and a tracer
    runs back round the loop to where it began: the chip maker's own $1B; every station glows: activity"""
    t_eac, t_sal, t_gen, t_rev = W("Each", 546.4), W("sales", 547.0), W("genuine", 547.9), W("revenue,", 548.4)
    t_par, t_pay, t_beg, t_own, t_inv = W("part", 549.8), W("paying", 550.5), W("began", 551.6), W("own", 553.9), W("investment.", 554.2)
    t_ea2, t_ben, t_act = W("Each", 555.5), W("benefit", 556.6), W("activity.", 558.1)
    at_fab = f'<g id="{sid}-pt" transform="translate(560,690)">{MARK_PART}</g><g id="{sid}-big" transform="translate(860,350) scale(.78)">{MARK}</g>'
    tracer = X.path(f"{sid}-tr", P_CF.replace("M1400,690", "M1400,690") + " " + P_FD.replace("M", "L", 1) + " " + P_DC.replace("M", "L", 1), TEAL, 6)
    glow = "".join(f'<circle id="{sid}-hl{key}" cx="{TRI[key][0]}" cy="{TRI[key][1] - 60}" r="150" fill="url(#{sid}-gg)" opacity="0"/>' for key in TRI)
    defs = f'<defs><radialGradient id="{sid}-gg"><stop offset="0" stop-color="{GOLD}" stop-opacity=".45"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient></defs>'
    leds = ledger(sid, "fab", ["$1B", "sale ✓"], 2) + ledger(sid, "dev", ["$1B", "− part"], 2) + ledger(sid, "cloud", ["sale ✓", "− part"], 2)
    html = (tri_base(sid, "Real sales, recycled money", "THE MARKED BILLION", leds, defs + glow + at_fab + tracer)
            + label(f"{sid}-gr", 960, 560, "GENUINE REVENUE", 40, "#0b2a18", 900, f"background:{GREEN};padding:6px 18px;border-radius:6px;letter-spacing:.08em;opacity:0", "center")
            + label(f"{sid}-bg", 600, 600, "began as the chip maker's own $1B investment", 28, TEAL, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies", 56, 30))
    js_ = [f"tl.set('#{sid}-fabv1, #{sid}-cloudv0', {{ color: '#1f7a4a' }}, {a:.3f});",
           rev(f"#{sid}-fabr1, #{sid}-cloudr0", {"backgroundColor": "rgba(63,191,122,0)"}, {"backgroundColor": "rgba(63,191,122,.35)"}, t_sal, a, .4),
           rev(f"#{sid}-gr", {"opacity": 0, "scale": 1.3}, {"opacity": 1, "scale": 1}, t_gen - .1, a, .35, "back.out(2)"),
           mv(f"#{sid}-gr", {"opacity": 0}, t_par - .3, .3),
           rev(f"#{sid}-pt", {"scale": 1, "svgOrigin": "560 690"}, {"scale": 1.6, "svgOrigin": "560 690"}, t_pay - .1, a, .45, "back.out(2)"),
           X.draw(f"#{sid}-tr", t_beg - .1, a, t_own - t_beg + .2, "power1.inOut"),
           rev(f"#{sid}-bg", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_own - .2, a, .4),
           mv(f"#{sid}-tr", {"opacity": .35}, t_ea2 - .2, .4),
           *[rev(f"#{sid}-hl{key}", {"opacity": 0, "scale": .5, "svgOrigin": f"{TRI[key][0]} {TRI[key][1] - 60}"}, {"opacity": 1, "scale": 1, "svgOrigin": f"{TRI[key][0]} {TRI[key][1] - 60}"},
                 t_ben - .3 + k * .2, a, .6) for k, key in enumerate(TRI)]]
    _ = (t_eac, t_rev, t_inv, t_act)
    html += (f'<div id="{sid}-sw0" style="position:absolute;left:88px;top:817px;width:0;height:34px;background:rgba(63,191,122,.5)"></div>'
             f'<div id="{sid}-sw1" style="position:absolute;left:1448px;top:776px;width:0;height:34px;background:rgba(63,191,122,.5)"></div>'
             f'<div id="{sid}-sw2" style="position:absolute;left:88px;top:776px;width:0;height:34px;background:rgba(232,182,76,.5)"></div>')
    js_ += [rev(f"#{sid}-sw0", {"width": 0}, {"width": 394}, t_rev - .1, a, 1.2, "power1.inOut"),
            rev(f"#{sid}-sw1", {"width": 0}, {"width": 394}, t_rev + .1, a, 1.2, "power1.inOut"),
            rev(f"#{sid}-sw2", {"width": 0}, {"width": 394}, t_inv - .1, a, 1.2, "power1.inOut"),
            loop(f"#{sid}-hlfab, #{sid}-hldev, #{sid}-hlcloud", {"opacity": 1}, {"opacity": .5}, t_ben + .4, b - .1, .6, True, "sine.inOut")]
    a1_svg, a1_js = X.flow(sid, f"{sid}-ac1", P_CD_IN, 5, PULSE, t_ben + .3, t_ben + .3, .45, 1.0, "power1.inOut")
    a2_svg, a2_js = X.flow(sid, f"{sid}-ac2", P_FC_IN, 5, CHIP, t_ben + .5, t_ben + .5, .45, 1.2, "power1.inOut")
    html += f'<svg class="full" viewBox="0 0 1920 1080">{a1_svg}{a2_svg}</svg>'
    js_ += [a1_js, a2_js]
    return html, "\n".join(js_)


def s11e(sid, a, b):
    """the analyst's question as a balance: paying customers' money on one pan, financing from inside the industry
    on the other; the beam swings as each arrives, and settles on a question mark"""
    t_ana, t_ask, t_how, t_dem, t_ult, t_pay, t_cus, t_rat, t_con, t_fin, t_wit, t_ind = (
        W("analysts", 559.7), W("ask", 560.5), W("how", 560.9), W("demand", 561.4), W("ultimately", 562.5), W("paying", 564.2), W("customers", 564.6),
        W("rather", 565.7), W("continued", 566.4), W("financing", 567.0), W("within", 568.4), W("industry", 568.8))
    PX, PY, L = 960, 430, 330
    K = [[a, 0, "s"], [t_ask, 3, "s"], [t_dem, -3, "s"], [t_ult, 3, "s"], [t_pay, -2, "s"], [t_cus + .2, 0, "l"], [t_cus + 1.0, -10, "s"], [t_fin + .2, -10, "l"], [t_fin + 1.0, 6, "s"], [t_ind, -4, "s"], [t_ind + .8, 2, "s"], [b + 1, 0, "s"]]
    beam = (f'<path d="M{PX - 40},{PY + 330} L{PX},{PY} L{PX + 40},{PY + 330} Z" fill="#3a4660" stroke="#8a98b4" stroke-width="3"/>'
            f'<g id="{sid}-bm"><rect x="{PX - L}" y="{PY - 8}" width="{2 * L}" height="16" rx="8" fill="#b8c4dc"/><circle cx="{PX}" cy="{PY}" r="14" fill="{GOLD}"/></g>')
    pan = lambda k, col, txt: (f'<g id="{sid}-pn{k}"><line x1="0" y1="0" x2="-80" y2="150" stroke="#b8c4dc" stroke-width="3"/><line x1="0" y1="0" x2="80" y2="150" stroke="#b8c4dc" stroke-width="3"/>'
                               f'<path d="M-110,150 L110,150 Q100,196 0,196 Q-100,196 -110,150 Z" fill="#2a3450" stroke="#b8c4dc" stroke-width="3"/>'
                               + "".join(f'<g transform="translate({-60 + (j % 5) * 30},{138 - (j // 5) * 22})"><g class="{sid}-pc{k}" opacity="0">{COIN_G if k == 0 else MARK_PART}</g></g>' for j in range(10))
                               + f'<text y="232" text-anchor="middle" font-family="Inter" font-weight="800" font-size="26" fill="{col}">{txt}</text></g>')
    svg = (f'<svg class="full" viewBox="0 0 1920 1080">{beam}{pan(0, GREEN, "paying customers")}{pan(1, GOLD, "financing from within the industry")}'
           f'<text id="{sid}-qm" x="{PX}" y="{PY - 40}" text-anchor="middle" font-family="Fraunces" font-weight="800" font-size="96" fill="{CREAM}" opacity="0">?</text></svg>')
    body = (f"const ang = I(K, t) * Math.PI / 180, c = Math.cos(ang), s = Math.sin(ang);"
            f" bm.setAttribute('transform', 'rotate(' + (ang * 180 / Math.PI).toFixed(2) + ' {PX} {PY})');"
            f" p0.setAttribute('transform', 'translate(' + ({PX} - {L} * c).toFixed(1) + ',' + ({PY} - {L} * s).toFixed(1) + ')');"
            f" p1.setAttribute('transform', 'translate(' + ({PX} + {L} * c).toFixed(1) + ',' + ({PY} + {L} * s).toFixed(1) + ')');")
    from act1 import _interp_js
    html = (bg(LIT) + head("THE ANALYST'S QUESTION", "Paid for by whom?", 110, 96, 900, 46) + svg
            + label(f"{sid}-q1", 960, 236, "how much demand is supported by paying customers?", 32, CREAM, 700, "opacity:0", "center")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · the balance shows a question, not a measurement", 56, 30))
    js_ = [driver(a, b, body, _interp_js() + f" const K = {js(K)}, bm = document.getElementById('{sid}-bm'), p0 = document.getElementById('{sid}-pn0'), p1 = document.getElementById('{sid}-pn1');"),
           rev(f"#{sid}-q1", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_ask - .1, a, .45),
           rev(f"#{sid} .{sid}-pc0", {"opacity": 0, "y": -60}, {"opacity": 1, "y": 0, "stagger": .07}, t_pay - .1, a, .3, "power2.in"),
           rev(f"#{sid} .{sid}-pc1", {"opacity": 0, "y": -60}, {"opacity": 1, "y": 0, "stagger": .07}, t_con, a, .3, "power2.in"),
           rev(f"#{sid}-qm", {"opacity": 0, "scale": .5, "svgOrigin": f"{PX} {PY - 90}"}, {"opacity": 1, "scale": 1, "svgOrigin": f"{PX} {PY - 90}"}, t_ind - .1, a, .5, "back.out(2)")]
    _ = (t_ana, t_how, t_dem, t_ult, t_rat, t_wit)
    return html, "\n".join(js_)


def s11f(sid, a, b):
    """the developer struggles (its station dims, its books go red); the chip maker loses twice: its $1B of shares
    falls in value (1), and the orders it expected fade from its books (2)"""
    t_dev, t_str, t_chi, t_los, t_twi, t_inv, t_ord, t_exp = (W("developer", 571.0), W("struggles,", 571.4), W("chip", 572.5), W("lose", 573.3), W("twice", 573.6),
                                                             W("investment", 575.0), W("orders", 576.5), W("expected.", 577.0))
    crack = X.path(f"{sid}-ck", f"M{TRI['dev'][0] - 10},{TRI['dev'][1] - 200} L{TRI['dev'][0] + 14},{TRI['dev'][1] - 140} L{TRI['dev'][0] - 6},{TRI['dev'][1] - 90} L{TRI['dev'][0] + 20},{TRI['dev'][1] - 30}", CORAL, 5)
    orders = "".join(f'<rect class="{sid}-or" x="{560 + k * 34}" y="640" width="26" height="26" rx="3" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-dasharray="5 4"/>' for k in range(6))
    leds = ledger(sid, "fab", ["$1B", "sale ✓"], 2) + ledger(sid, "dev", ["$1B", "− part"], 2) + ledger(sid, "cloud", ["sale ✓", "− part"], 2)
    badge_ = lambda k, x, y: (f'<div id="{sid}-b{k}" style="position:absolute;left:{x}px;top:{y}px;width:46px;height:46px;border-radius:23px;background:{CORAL};color:#140808;'
                              f'font:900 28px/46px Inter;text-align:center;opacity:0">{k}</div>')
    html = (tri_base(sid, "Losing twice", "IF THE DEVELOPER STRUGGLES", leds, crack + orders)
            + badge_(1, 16, 774) + badge_(2, 16, 818)
            + label(f"{sid}-ol", 560, 600, "orders it expected", 22, TEAL, 700, "opacity:0")
            + label(f"{sid}-lt", 1250, 560, "losses: <span id=\"" + sid + "-lc\">0</span>", 34, CORAL, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies · values illustrative", 56, 30))
    js_ = [rev(f"#{sid} .{sid}-or", {"opacity": 0}, {"opacity": 1}, a + .05, a, .4), rev(f"#{sid}-ol", {"opacity": 0}, {"opacity": 1}, a + .1, a, .4),
           rev(f"#{sid}-gdev", {"filter": "grayscale(0) brightness(1)"}, {"filter": "grayscale(.9) brightness(.55)"}, t_str - .2, a, 1.8, "power1.inOut"),
           X.draw(f"#{sid}-ck", t_str - .1, a, 1.6, "power1.inOut"),
           rev(f"#{sid}-lgdev", {"backgroundColor": "#f3ead8"}, {"backgroundColor": "#f0c8c0"}, t_str, a, .5),
           rev(f"#{sid}-lt", {"opacity": 0}, {"opacity": 1}, t_los - .2, a, .3),
           rev(f"#{sid}-b1", {"opacity": 0, "scale": 1.5}, {"opacity": 1, "scale": 1}, t_inv - .2, a, .3, "back.out(2)"),
           count(f"{sid}-fabv0", 1, .2, t_inv - .1, 1.2, "'$' + v.toFixed(1) + 'B'", "power1.inOut"),
           rev(f"#{sid}-fabv0", {"color": "#1a1a1a"}, {"color": CORAL}, t_inv - .1, a, .4),
           count(f"{sid}-lc", 0, 1, t_inv - .1, .3, "Math.round(v)", "none"),
           rev(f"#{sid}-b2", {"opacity": 0, "scale": 1.5}, {"opacity": 1, "scale": 1}, t_ord - .2, a, .3, "back.out(2)"),
           rev(f"#{sid} .{sid}-or", {"opacity": 1}, {"opacity": 0, "y": 20, "stagger": .08}, t_ord, a, .3, "power1.in"),
           mv(f"#{sid}-ol", {"opacity": .35, "textDecoration": "line-through"}, t_ord + .3, .3),
           count(f"{sid}-lc", 1, 2, t_ord - .1, .3, "Math.round(v)", "none")]
    _ = (t_dev, t_chi, t_twi, t_exp)
    js_ += [rev(f"#{sid}-gfab", {"filter": "brightness(1)"}, {"filter": "brightness(.6)"}, t_los, a, t_inv - t_los, "power1.inOut")]
    html += f'<svg class="full" viewBox="0 0 1920 1080">' + X.path(f"{sid}-hit", "M905,420 Q620,520 330,732", CORAL, 5) + '</svg>'
    js_ += [X.draw(f"#{sid}-hit", t_los + .05, a, t_inv - t_los - .15, "power1.inOut")]
    return html, "\n".join(js_)


# ═══ q12 · the real scale (ECB, IMF) ═══════════════════════════════════════════════════════════════════════════
IMF_EQ, IMF_DEBT, IMF_PROM, IMF_DEALS = 300, 650, 1400, 14     # IMF GFSR Oct 2026 ch. 1 (fact_check §B)


def source_card(idd, x, y, org, title, sub, w=560):
    return (f'<div id="{idd}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;padding:16px 20px;background:#f3ead8;color:#1a1a1a;border-radius:5px;'
            f'box-shadow:0 16px 36px rgba(0,0,0,.5)"><div style="font:700 17px Inter;letter-spacing:.14em;color:#6a5a40">{org}</div>'
            f'<div style="font:700 26px \'Liberation Serif\';margin-top:4px">{title}</div><div style="font:500 19px Inter;color:#6a5a40;margin-top:2px">{sub}</div></div>')


def s12a(sid, a, b):
    """the source; one chip maker; a stake line grows to each company on its name, all three drawn the same way;
    a share certificate travels back along each line to the chip maker (SOURCE: ECB)"""
    t_rea, t_eur, t_not, t_nvi, t_tak, t_sta, t_inc = (W("real", 578.6), W("European", 580.7), W("notes", 582.0), W("Nvidia", 583.6), W("taken", 584.7),
                                                      W("stakes", 585.0), W("including", 586.8))
    t_co = [W("CoreWeave,", 587.7), W("OpenAI", 589.0), W("Anthropic.", 590.5)]
    names = ["CoreWeave", "OpenAI", "Anthropic"]
    NX, NY = 560, 560
    ys = [360, 540, 720]
    svg, jsx = "", []
    for k, y in enumerate(ys):
        svg += X.arrow(f"{sid}-ar{k}", NX + 150, NY, 1300, y, GOLD, 5, 18)
        c_svg, c_js = X.flow(sid, f"{sid}-ce{k}", f"M1290,{y} L{NX + 170},{NY + (y - NY) * .1:.0f}", 1, CERT, t_co[k] + .55, t_co[k] + .55, 1, .9, "power1.inOut", keep=True)
        svg += c_svg
        jsx += [X.arrow_grow(f"{sid}-ar{k}", NX + 150, NY, 1300, y, t_co[k] - .35, a, .6, "power2.out"), c_js]
    st = station(sid, "fab", NX, NY + 80, .62)
    plates = "".join(f'<div id="{sid}-c{k}" style="position:absolute;left:1320px;top:{y - 32}px;width:300px;padding:12px 20px;border-radius:10px;background:#111a2c;'
                     f'border:2px solid #34466a;font:700 32px Inter;color:{CREAM};opacity:0">{n}</div>' for k, (n, y) in enumerate(zip(names, ys)))
    html = (bg(LIT) + head("IN THE REAL AI INDUSTRY", "Stakes in its customers' world", 110, 96, 1000, 46)
            + source_card(f"{sid}-src", 1240, 150, "EUROPEAN CENTRAL BANK", "Financial Stability Review", "November 2026", 470)
            + f'<svg class="full" viewBox="0 0 1920 1080"><g id="{sid}-nv">{st}</g>{svg}</svg>'
            + label(f"{sid}-nvl", NX, NY + 130, "Nvidia · chip maker", 30, CREAM, 800, "opacity:0", "center")
            + label(f"{sid}-stl", 1000, 578, "stakes (shares owned)", 24, GOLD, 700, "opacity:0") + plates
            + label(f"{sid}-fn", 110, 800, "Source: ECB FSR, Nov 2026. The film claims nothing further about these companies.", 22, MUTED, 600, "opacity:0")
            + grain(sid, .1) + EF.badge("SOURCE", "European Central Bank, Financial Stability Review, Nov 2026", 56, 30))
    js_ = [rev(f"#{sid}-src", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_eur - .2, a, 1.3, "power1.inOut"),
           rev(f"#{sid}-nv", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, t_nvi - .4, a, t_tak + .2 - (t_nvi - .4), "power1.inOut"),
           rev(f"#{sid}-nvl", {"opacity": 0}, {"opacity": 1}, t_nvi - .1, a, .4),
           rev(f"#{sid}-stl", {"opacity": 0}, {"opacity": 1}, t_sta - .1, a, .4),
           *[rev(f"#{sid}-c{k}", {"opacity": 0, "x": 20}, {"opacity": 1, "x": 0}, t_co[k] - .1, a, .35) for k in range(3)], *jsx,
           rev(f"#{sid}-fn", {"opacity": 0}, {"opacity": 1}, t_inc, a, .5)]
    _ = (t_rea, t_not, t_tak)
    html += (f'<div id="{sid}-mdl" style="position:absolute;left:660px;top:420px;width:600px;height:240px;border:3px dashed #3a5070;border-radius:14px;'
             f'font:700 28px/240px Inter;color:#6a7a9a;text-align:center">the simplified model</div>'
             f'<div id="{sid}-ul" style="position:absolute;left:1262px;top:236px;width:0;height:5px;border-radius:3px;background:{GOLD}"></div>'
             + "".join(f'<div class="{sid}-slot" style="position:absolute;left:1320px;top:{y - 32}px;width:300px;height:62px;border-radius:10px;border:3px dashed #6a7fa8;background:#0f1828;'
                       f'box-sizing:border-box;opacity:0"></div>' for y in ys))
    js_ += [rev(f"#{sid}-mdl", {"opacity": 1, "x": 0, "scale": 1}, {"opacity": 0, "x": -420, "scale": .7}, a + .05, a, t_eur - .3 - a, "power1.in"),
            rev(f"#{sid}-ul", {"width": 0}, {"width": 420}, t_not - .1, a, 1.3, "power1.inOut"),
            rev(f"#{sid} .{sid}-slot", {"opacity": 0, "x": 90}, {"opacity": 1, "x": 0, "stagger": .55}, t_sta + .1, a, .9, "power2.out")]
    return html, "\n".join(js_)


def s12b(sid, a, b):
    """the IMF's count: 14 deal cards dealt with the counter; then three columns to scale: $300B of shares (solid
    brass), $650B of borrowing entering from a neutral lenders edge (solid coral), and $1.4T of promised purchases
    (an outline), each counting as it grows (DATA)"""
    t_oct, t_int, t_cou, t_14, t_dea, t_sin, t_23 = W("October,", 591.9), W("International", 593.9), W("counted", 595.5), W("14", 596.2), W("deals", 597.6), W("since", 598.8), W("2023,", 599.3)
    t_300, t_inv, t_sha, t_650, t_bor, t_exc, t_14t, t_tri, t_pro, t_pur, t_chi = (W("$300", 601.3), W("investment", 603.0), W("shares", 603.8), W("$650", 604.9), W("borrowing", 607.0),
                                                                                  W("exchange", 608.3), W("$1.4", 609.2), W("trillion", 610.2), W("promised", 611.5), W("purchases", 612.4), W("chips.", 615.2))
    BASE, SC = 800, 470 / IMF_PROM
    cols = [(760, 230, IMF_EQ, GOLD, "investment in shares", "solid"), (1050, 230, IMF_DEBT, CORAL, "borrowing", "solid"),
            (1450, 300, IMF_PROM, TEAL, "promised future purchases", "outline")]
    svg = f'<svg class="full" viewBox="0 0 1920 1080"><defs>{HATCH(sid)}</defs><line x1="720" x2="1780" y1="{BASE}" y2="{BASE}" stroke="#55607a" stroke-width="3"/>'
    for k, (x, w, v, col, _, kind) in enumerate(cols):
        if kind == "solid":
            svg += (f'<rect id="{sid}-k{k}" x="{x}" y="{BASE}" width="{w}" height="0" fill="{col}"/>'
                    f'<rect id="{sid}-k{k}h" x="{x}" y="{BASE}" width="{w * .22:.0f}" height="0" fill="#fff" opacity=".18"/>')
        else:
            svg += f'<rect id="{sid}-k{k}" x="{x}" y="{BASE}" width="{w}" height="0" fill="rgba(63,224,192,.06)" stroke="{col}" stroke-width="4" stroke-dasharray="14 10"/>'
    svg += X.arrow(f"{sid}-ln", 1252, 170, 1252, 574, CORAL, 4, 16) + X.arrow(f"{sid}-ex", 1292, 700, 1440, 700, CREAM, 4, 16) + '</svg>'
    cards = "".join(f'<div class="{sid}-d" style="position:absolute;left:{110 + (k % 7) * 74}px;top:{360 + (k // 7) * 96}px;width:62px;height:82px;border-radius:6px;'
                    f'background:linear-gradient(180deg,#f3ead8,#d8ccb0);box-shadow:0 6px 14px rgba(0,0,0,.4);opacity:0"><div style="margin:12px 10px;height:4px;background:#8a7a5a"></div>'
                    f'<div style="margin:6px 10px;height:4px;background:#8a7a5a;width:30px"></div><div style="margin:18px 10px 0;width:18px;height:18px;border-radius:9px;background:{CORAL}"></div></div>' for k in range(IMF_DEALS))
    vals = "".join(f'<div id="{sid}-v{k}" style="position:absolute;left:{x - 20}px;top:{BASE - 60}px;width:{w + 40}px;text-align:center;font:800 44px Fraunces;color:{col};opacity:0">$0</div>'
                   f'<div id="{sid}-n{k}" style="position:absolute;left:{x - 30}px;top:{BASE + 14}px;width:{w + 60}px;text-align:center;font:700 23px Inter;color:{CREAM};opacity:0">{n}</div>'
                   for k, (x, w, v, col, n, _) in enumerate(cols))
    html = (bg(LIT) + head("THE IMF'S COUNT", "Fourteen deals, three kinds of money", 110, 96, 1100, 46)
            + source_card(f"{sid}-src", 110, 180, "INTERNATIONAL MONETARY FUND", "Global Financial Stability Report", "October 2026 · chapter 1", 560)
            + svg + cards + vals
            + label(f"{sid}-dc", 110, 570, '<span id="' + sid + '-dn">0</span> publicly disclosed deals', 32, CREAM, 800, "opacity:0")
            + label(f"{sid}-yr", 110, 614, "since 2023", 26, MUTED, 700, "opacity:0")
            + label(f"{sid}-lnl", 1270, 150, "lenders (not specified)", 22, CORAL, 700, "opacity:0")
            + label(f"{sid}-exl", 1296, 662, "in exchange for", 19, CREAM, 700, "opacity:0")
            + grain(sid, .1) + EF.badge("DATA", "IMF Global Financial Stability Report, Oct 2026, ch. 1 · columns to scale", 56, 30))
    js_ = [rev(f"#{sid}-src", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_oct - .1, a, t_int - t_oct - .1, "power1.inOut"),
           rev(f"#{sid}-dc", {"opacity": 0}, {"opacity": 1}, t_cou - .1, a, .3),
           rev(f"#{sid} .{sid}-d", {"opacity": 0, "y": -40, "rotation": -8}, {"opacity": 1, "y": 0, "rotation": 0, "stagger": .16}, t_14 - .2, a, .3, "power2.out"),
           count(f"{sid}-dn", 0, IMF_DEALS, t_14 - .1, .16 * 13 + .3, "Math.round(v)", "none"),
           rev(f"#{sid}-yr", {"opacity": 0}, {"opacity": 1}, t_sin - .1, a, .4)]
    for k, (x, w, v, col, n, kind) in enumerate(cols):
        t = (t_300, t_650, t_14t)[k]
        dur = (t_sha - t_300 + .3, t_exc - t_650 + .1, t_tri - t_14t + 1.2)[k]
        h = v * SC
        sel = f"#{sid}-k{k}" + (f", #{sid}-k{k}h" if kind == "solid" else "")
        fmt = "'$' + Math.round(v) + 'B'" if v < 1000 else "v < 1000 ? '$' + Math.round(v) + 'B' : '$' + (v / 1000).toFixed(1) + 'T'"
        js_ += [rev(sel, {"attr": {"y": BASE, "height": 0}}, {"attr": {"y": BASE - h, "height": h}}, t - .2, a, dur, "power1.inOut"),
                rev(f"#{sid}-v{k}", {"opacity": 0, "top": BASE - 60}, {"opacity": 1, "top": BASE - h - 62}, t - .2, a, dur, "power1.inOut"),
                count(f"{sid}-v{k}", 0, v, t - .2, dur, fmt, "power1.inOut"),
                rev(f"#{sid}-n{k}", {"opacity": 0}, {"opacity": 1}, t, a, .4)]
    js_ += [X.arrow_grow(f"{sid}-ln", 1252, 170, 1252, 574, t_650 - .5, a, .6, "power2.out"),
            rev(f"#{sid}-lnl", {"opacity": 0}, {"opacity": 1}, t_650 - .4, a, .4),
            X.arrow_grow(f"{sid}-ex", 1292, 700, 1440, 700, t_exc - .2, a, .5, "power2.out"),
            rev(f"#{sid}-exl", {"opacity": 0}, {"opacity": 1}, t_exc, a, .4)]
    _ = (t_int, t_dea, t_23, t_inv, t_pro, t_pur, t_chi)
    html += (f'<div id="{sid}-ul" style="position:absolute;left:132px;top:238px;width:0;height:5px;border-radius:3px;background:{GOLD}"></div>'
             f'<div style="position:absolute;left:110px;top:664px;width:520px;height:8px;border-radius:4px;background:#1c2840"></div>'
             f'<div id="{sid}-span" style="position:absolute;left:110px;top:664px;width:0;height:8px;border-radius:4px;background:{BLUE}"></div>'
             f'<div id="{sid}-spy" style="position:absolute;left:110px;top:680px;font:700 24px Inter;color:{BLUE};opacity:0">2023</div>')
    pi = ""
    for k in range(12):
        x, y = 1490 + (k % 3) * 80, BASE - 420 + (k // 3) * 100
        pi += (f'<g class="{sid}-pi" opacity="0"><rect x="{x}" y="{y}" width="50" height="50" rx="6" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="7 5"/></g>' if k % 2 == 0
               else f'<g class="{sid}-pi" opacity="0"><circle cx="{x + 25}" cy="{y + 25}" r="22" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 5"/></g>')
    html += f'<svg class="full" viewBox="0 0 1920 1080">{pi}</svg>'
    js_ += [rev(f"#{sid}-ul", {"width": 0}, {"width": 470}, t_int - .1, a, t_cou - t_int - .1, "power1.inOut"),
            rev(f"#{sid}-span", {"width": 0}, {"width": 520}, t_23 - .3, a, t_300 - t_23 + .1, "power1.inOut"),
            rev(f"#{sid}-spy", {"opacity": 0}, {"opacity": 1}, t_23 - .3, a, .3),
            count(f"{sid}-spy", 2023, 2026, t_23 - .3, t_300 - t_23 + .1, "'2023 → ' + Math.round(v)", "power1.inOut"),
            rev(f"#{sid} .{sid}-pi", {"opacity": 0, "scale": .4, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1, "stagger": .36}, t_pro - .2, a, .4, "back.out(1.6)")]
    return html, "\n".join(js_)


def s12c(sid, a, b):
    """the $1.4T outline is stamped NOT REVENUE YET; deliveries leave it one by one and only then does revenue rise;
    cash rises later still, only when coins arrive from the buyers (ILLUSTRATION of the accounting)"""
    t_tho, t_pro, t_not, t_rev, t_yet = W("Those", 616.2), W("promises", 616.4), W("not", 617.3), W("revenue", 617.5), W("yet.", 617.9)
    t_re2, t_ear, t_chi, t_del, t_com, t_prv, t_cas, t_arr, t_buy, t_pay = (W("Revenue", 619.3), W("earned", 619.6), W("chips", 620.8), W("delivered", 621.3), W("computing", 622.4),
                                                                           W("provided", 623.2), W("cash", 624.3), W("arrives", 624.7), W("buyers", 626.2), W("pay.", 626.5))
    BASE = 790
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><line x1="200" x2="1760" y1="{BASE}" y2="{BASE}" stroke="#55607a" stroke-width="3"/>'
           f'<rect id="{sid}-dl" x="300" y="{BASE}" width="300" height="0" fill="{TEAL}" opacity=".85"/>'
           f'<rect id="{sid}-ol" x="300" y="{BASE - 470}" width="300" height="470" fill="rgba(63,224,192,.06)" stroke="{TEAL}" stroke-width="4" stroke-dasharray="14 10"/>')
    d_svg, d_js = X.flow(sid, f"{sid}-dv", f"M610,{BASE - 60} C760,{BASE - 200} 900,{BASE - 200} 1020,{BASE - 80}", 9, CHIP, t_ear - .1, t_ear - .1, .5, 1.0, "power1.inOut")
    c_svg, c_js = X.flow(sid, f"{sid}-cs", f"M1760,{BASE - 300} C1700,{BASE - 300} 1600,{BASE - 260} 1500,{BASE - 120}", 7, COIN, t_cas - .1, t_cas - .1, .35, 1.5, "power1.inOut")
    svg += d_svg + c_svg + '</svg>'
    m1 = meter3d(sid, "rv", 980, 330, 170, 420, GREEN, "revenue earned")
    m2 = meter3d(sid, "ca", 1420, 330, 170, 420, GOLD, "cash received")
    html = (bg(LIT) + head("PROMISES ARE NOT REVENUE", "Earned on delivery, paid on payment", 110, 96, 1100, 46) + svg + m1 + m2
            + label(f"{sid}-pl", 450, BASE + 14, "$1.4T promised", 28, TEAL, 800, "", "center")
            + label(f"{sid}-st", 450, 470, "NOT REVENUE YET", 34, "#06261f", 900, f"background:{TEAL};padding:6px 14px;border-radius:6px;letter-spacing:.06em;opacity:0", "center")
            + label(f"{sid}-by", 1640, BASE - 350, "buyers pay", 24, GOLD, 700, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration of the accounting · delivery and payment amounts illustrative", 56, 30))
    js_ = [rev(f"#{sid}-st", {"opacity": 0, "scale": 1.4}, {"opacity": 1, "scale": 1}, t_not - .1, a, .3, "back.out(2)"),
           d_js, rev(f"#{sid}-dl", {"attr": {"y": BASE, "height": 0}}, {"attr": {"y": BASE - 90, "height": 90}}, t_ear + .9, a, 4.0, "none"),
           rev(f"#{sid}-rv", {"height": 0}, {"height": 150}, t_ear + .9, a, 4.0, "none"),
           mv(f"#{sid}-st", {"opacity": .5}, t_del, .4),
           rev(f"#{sid}-by", {"opacity": 0}, {"opacity": 1}, t_cas - .3, a, .3), c_js,
           rev(f"#{sid}-ca", {"height": 0}, {"height": 90}, t_cas + 1.3, a, b - .2 - (t_cas + 1.3), "power1.inOut")]
    _ = (t_tho, t_pro, t_rev, t_yet, t_re2, t_ear, t_chi, t_com, t_prv, t_cas, t_arr)
    html += f'<div id="{sid}-rule" style="position:absolute;left:980px;top:250px;font:600 26px Inter;color:{MUTED}"></div>'
    js_ += [rev(f"#{sid}-ol", {"attr": {"y": BASE, "height": 0}}, {"attr": {"y": BASE - 470, "height": 470}}, a + .05, a, t_not - .2 - a, "power1.inOut"),
            X.type_on(f"{sid}-rule", "revenue counts on delivery · cash on payment", t_yet, t_ear - t_yet - .2)]
    return html, "\n".join(js_)


# ═══ q13 · it has gone wrong before ════════════════════════════════════════════════════════════════════════════
SEPIA = "radial-gradient(ellipse 58% 64% at 50% 52%,#2e2618,#140f08 64%,#070503)"


def s13a(sid, a, b):
    """the loop, examined: a card answers 'not by itself'; then the chip maker and developer build something
    together: a partnership producing a new technology"""
    t_suc, t_arr, t_not, t_aut, t_ind, t_fra, t_man = W("Such", 627.7), W("arrangements", 627.9), W("not", 629.2), W("automatically", 629.5), W("indicate", 630.1), W("fraud", 630.7), W("manipulation.", 632.5)
    t_str, t_par, t_hel, t_dev, t_use, t_tec = W("Strategic", 633.9), W("partnerships", 634.5), W("help", 635.9), W("develop", 636.6), W("useful", 637.3), W("technologies.", 637.9)
    svg = "".join(f'<g id="{sid}-g{key}">{tri_station(sid, key)}</g>' for key in ("fab", "cloud", "dev")) + loop_arrows(sid, .6)
    link = X.path(f"{sid}-lk", "M520,520 Q640,420 860,400", GREEN, 8)
    prod = (f'<g id="{sid}-pr" opacity="0"><circle cx="640" cy="330" r="56" fill="#132a22" stroke="{GREEN}" stroke-width="4"/>'
            f'<rect x="616" y="306" width="48" height="48" rx="6" fill="#2a3a52" stroke="{BLUE}" stroke-width="3"/>'
            + "".join(f'<circle cx="{626 + i * 14}" cy="{318 + j * 14}" r="3" fill="{TEAL}"/>' for i in range(3) for j in range(3)) + '</g>')
    card = (f'<div id="{sid}-cd" style="position:absolute;left:1180px;top:160px;width:600px;padding:18px 22px;border-radius:10px;background:#0e1626;border:2px solid #2a3a56;opacity:0">'
            f'<div style="font:700 20px Inter;letter-spacing:.14em;color:{MUTED}">WHAT THE STRUCTURE ALONE SHOWS</div>'
            f'<div style="display:flex;justify-content:space-between;margin-top:14px;font:600 28px Inter;color:{CREAM}"><span>fraud or manipulation?</span>'
            f'<b id="{sid}-ans" style="color:{GOLD}"></b></div></div>')
    mag = (f'<g id="{sid}-mg" opacity="0"><circle cx="0" cy="0" r="62" fill="rgba(127,200,240,.08)" stroke="{CREAM}" stroke-width="6"/>'
           f'<line x1="44" y1="44" x2="100" y2="100" stroke="{CREAM}" stroke-width="12" stroke-linecap="round"/></g>')
    html = (bg(LIT) + head("NOT BY ITSELF", "Not automatically fraud", 110, 96, 640, 46)
            + f'<svg class="full" viewBox="0 0 1920 1080">{svg}{link}{prod}{mag}</svg>' + tri_names(sid) + card
            + label(f"{sid}-pl", 566, 314, "partnership: a new technology", 26, GREEN, 800, "opacity:0;transform:translateX(-100%)")
            + grain(sid, .1) + EF.badge("EXPLAINER", "A simplified model · fictional companies", 56, 30))
    js_ = [rev(f"#{sid}-mg", {"opacity": 0, "x": 520, "y": 640}, {"opacity": 1, "x": 760, "y": 520}, t_arr - .2, a, .8, "power1.inOut"),
           mv(f"#{sid}-mg", {"x": 1420, "y": 560}, t_aut, 1.6, "power1.inOut"), mv(f"#{sid}-mg", {"opacity": 0}, t_man, .4),
           rev(f"#{sid}-cd", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_not - .3, a, .4),
           X.type_on(f"{sid}-ans", "not by itself", t_fra + .1, .9),
           mv(f"#{sid}-cd", {"opacity": .45}, t_str - .1, .4),
           X.draw(f"#{sid}-lk", t_par - .2, a, t_dev - t_par, "power1.inOut"),
           rev(f"#{sid}-pr", {"opacity": 0, "scale": .3, "svgOrigin": "640 330"}, {"opacity": 1, "scale": 1, "svgOrigin": "640 330"}, t_dev - .2, a, .6, "back.out(1.8)"),
           rev(f"#{sid}-pl", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_use - .2, a, .4)]
    _ = (t_suc, t_ind, t_hel, t_tec)
    u_svg, u_js = X.flow(sid, f"{sid}-us", "M700,330 Q1150,300 1420,520", 6, PULSE, t_use, t_use, .3, 1.0, "power1.inOut")
    html += f'<svg class="full" viewBox="0 0 1920 1080">{u_svg}</svg>'
    js_ += [u_js]
    return html, "\n".join(js_)


def s13b(sid, a, b):
    """a supplier lending to its own customer (money and equipment both flow out); the year runs back 2026 → 2000
    and the frame warms to the archive tone"""
    t_sup, t_fin, t_cus, t_gon, t_bad, t_wro, t_bef = W("supplier", 639.5), W("financing", 640.0), W("customers", 641.5), W("gone", 642.7), W("badly", 643.0), W("wrong", 643.5), W("before.", 643.9)
    s1 = station(sid, "fab", 560, 600, .62)
    s2 = station(sid, "town", 1360, 600, .62)
    l_svg, l_js = X.flow(sid, f"{sid}-ln", "M700,520 Q960,420 1220,520", 9, COIN.replace("#e8b64c", CORAL).replace("#6a4c10", "#5a1a10"), t_fin - .1, t_fin - .1, .3, 1.2, "power1.inOut")
    e_svg, e_js = X.flow(sid, f"{sid}-eq", "M700,640 Q960,700 1220,640", 7, CHIP, t_cus - .3, t_cus - .3, .35, 1.2, "power1.inOut")
    html = (f'<div class="full" id="{sid}-bg0" style="background:{LIT}"></div><div class="full" id="{sid}-bg1" style="background:{SEPIA};opacity:0"></div>'
            + head("A FAMILIAR PATTERN", "A supplier lending to its customers", 110, 96, 1100, 46)
            + f'<svg class="full" viewBox="0 0 1920 1080"><g id="{sid}-s1">{s1}</g><g id="{sid}-s2">{s2}</g>{l_svg}{e_svg}</svg>'
            + label(f"{sid}-l1", 560, 700, "supplier", 28, CREAM, 800, "opacity:0", "center") + label(f"{sid}-l2", 1360, 700, "its customers", 28, CREAM, 800, "opacity:0", "center")
            + label(f"{sid}-l3", 960, 380, "loans", 24, CORAL, 800, "opacity:0", "center") + label(f"{sid}-l4", 960, 720, "equipment", 24, BLUE, 800, "opacity:0", "center")
            + f'<div id="{sid}-yr" style="position:absolute;left:1450px;top:150px;font:800 110px Fraunces;color:{GOLD};opacity:0">2026</div>'
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · generic supplier and customers", 56, 30))
    js_ = [rev(f"#{sid}-s1, #{sid}-l1", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0}, t_sup - .3, a, .4),
           rev(f"#{sid}-s2, #{sid}-l2", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0}, t_fin - .2, a, .4),
           l_js, rev(f"#{sid}-l3", {"opacity": 0}, {"opacity": 1}, t_fin + .2, a, .3), e_js, rev(f"#{sid}-l4", {"opacity": 0}, {"opacity": 1}, t_cus, a, .3),
           rev(f"#{sid}-yr", {"opacity": 0}, {"opacity": 1}, t_gon - .3, a, .3),
           count(f"{sid}-yr", 2026, 2000, t_bad - .2, b - t_bad - .1, "Math.round(v)", "power2.inOut"),
           rev(f"#{sid}-bg1", {"opacity": 0}, {"opacity": 1}, t_wro - .2, a, b - t_wro, "power1.inOut")]
    _ = (t_bef,)
    return html, "\n".join(js_)


LUCENT_COMMIT = 8.1                # $bn at 30 Sep 2000: Lucent Annual Report 2002, Form 10-K Exhibit 13 (fact_check c05_20a)
LUCENT_CH = (1.8, .765)            # charges on customer financings, FY2001 and FY2002 (same filing)
CUSTS = [("start-up", 1380, 300), ("Winstar", 1560, 450), ("start-up", 1380, 600), ("start-up", 1560, 750)]


def lucent_scene(sid, dark=0):
    """the equipment maker and four customers (three generic start-ups; Winstar, named by the narration)"""
    st = SD.image(SD.get("telecom"), Iso(520, 560, .85))
    cs = ""
    for k, (_, x, y) in enumerate(CUSTS):
        o = dict(floors=[2, 4, 3, 2][k], seed=201 + k, col=["#9a7a5a", "#8a6a58", "#a08a6a", "#7a6a5a"][k], glass=k == 1)
        ci = Iso(x, y - 20, .95)
        cs += (f'<g id="{sid}-cu{k}" style="filter:grayscale({.5 if k < dark else 0}) brightness({.92 if k < dark else 1})">' + SD.image(SD.get(f"clec{k}", "clec", **o), ci, -45, -35)
               + SD.image(SD.get(f"clec{k}d", "clec", lit=0, **o), ci, -45, -35, idd=f"{sid}-cd{k}", extra=f'opacity="{1 if k < dark else 0}"') + '</g>')
    names = "".join(label(f"{sid}-cn{k}", x + 90, y - 50, n, 24, CREAM, 700, "", "left") for k, (n, x, y) in enumerate(CUSTS))
    return st, cs, names


def s13c(sid, a, b):
    """Lucent (named, as text) finances its own customers: loans and equipment travel out to them; a contract card
    ticks 'financing included'; the commitments bar grows with its counter to $8.1B by Sep 2000 (SOURCE)"""
    t_dur, t_boo, t_equ, t_luc, t_fin, t_cus, t_inc, t_sta, t_som, t_con, t_win = (W("During", 645.0), W("boom,", 645.7), W("equipment", 646.6), W("Lucent", 647.4), W("financed", 647.8),
                                                                                   W("customers,", 649.0), W("including", 650.1), W("startups,", 650.6), W("sometimes", 651.7),
                                                                                   W("condition", 652.8), W("winning", 653.5))
    t_by, t_sep, t_com, t_81, t_bil, t_loa, t_gua, t_deb = (W("By", 655.3), W("September", 655.5), W("committed", 657.4), W("$8.1", 657.7), W("billion", 658.8),
                                                            W("loans", 660.0), W("guarantees", 661.1), W("debts.", 662.1))
    st, cs, names = lucent_scene(sid)
    flows, fj = "", []
    for k, (_, x, y) in enumerate(CUSTS):
        s1, j1 = X.flow(sid, f"{sid}-l{k}", f"M640,540 Q{(640 + x) / 2:.0f},{min(540, y) - 60:.0f} {x - 60},{y - 40}", 5, COIN.replace("#e8b64c", CORAL).replace("#6a4c10", "#5a1a10"),
                        t_fin - .1 + k * .25, t_fin - .1 + k * .25, .4, 1.1, "power1.inOut")
        s2, j2 = X.flow(sid, f"{sid}-e{k}", f"M640,600 Q{(640 + x) / 2:.0f},{max(600, y) + 40:.0f} {x - 60},{y - 10}", 4, CHIP, t_cus + k * .25, t_cus + k * .25, .45, 1.2, "power1.inOut")
        flows += s1 + s2
        fj += [j1, j2]
    bar = (f'<div id="{sid}-trk" style="position:absolute;left:300px;top:808px;width:900px;height:34px;border-radius:6px;background:#2a2418;border:2px solid #6a5a40"></div>'
           f'<div id="{sid}-br" style="position:absolute;left:300px;top:808px;width:0;height:34px;border-radius:6px;background:linear-gradient(90deg,#8a2a1a,{CORAL})"></div>'
           f'<div id="{sid}-bv" style="position:absolute;left:1220px;top:794px;font:800 48px Fraunces;color:{CORAL};opacity:0">$0</div>'
           f'<div id="{sid}-bl" style="position:absolute;left:300px;top:768px;font:700 22px Inter;color:{CREAM};opacity:0">customer-financing commitments · loans and guarantees · 30 Sep 2000</div>')
    contract = (f'<div id="{sid}-ct" style="position:absolute;left:760px;top:170px;width:440px;padding:16px 20px;background:#f3ead8;color:#1a1a1a;border-radius:4px;'
                f'box-shadow:0 14px 30px rgba(0,0,0,.5);opacity:0"><div style="font:700 17px Inter;letter-spacing:.14em;color:#6a5a40">EQUIPMENT CONTRACT · RECREATION</div>'
                f'<div style="display:flex;align-items:center;gap:12px;margin-top:10px;font:600 24px \'Liberation Serif\'">'
                f'<svg width="30" height="30" viewBox="0 0 30 30"><rect x="2" y="2" width="26" height="26" rx="4" fill="none" stroke="#6a5a40" stroke-width="2.5"/>'
                + X.path(f"{sid}-tk", "M7,15 L13,21 L23,8", "#1f7a4a", 4) + '</svg>financing included</div>'
                f'<div id="{sid}-ct2" style="font:600 20px Inter;color:#1f7a4a;margin-top:8px;min-height:24px"></div></div>')
    html = (f'<div class="full" style="background:{SEPIA}"></div>' + head("2000 · LUCENT TECHNOLOGIES", "Lending to its own customers", 110, 96, 640, 46)
            + f'<svg class="full" viewBox="0 0 1920 1080"><g id="{sid}-lu">{st}</g>{cs}{flows}</svg>' + names
            + label(f"{sid}-lul", 520, 720, "Lucent · equipment maker", 28, CREAM, 800, "opacity:0", "center") + contract + bar
            + grain(sid, .12) + EF.badge("SOURCE", "Lucent Technologies Annual Report 2002 (Form 10-K, Exhibit 13) · customers schematic", 56, 30))
    js_ = [rev(f"#{sid}-lu", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, a + .1, a, t_equ - a - .1, "power1.inOut"),
           rev(f"#{sid}-lul", {"opacity": 0}, {"opacity": 1}, t_luc - .1, a, .4),
           *[rev(f"#{sid}-cu{k}, #{sid}-cn{k}", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0}, t_fin - .3 + k * .2, a, .35) for k in range(4)], *fj,
           mv(f"#{sid}-cn0, #{sid}-cn2, #{sid}-cn3", {"color": GOLD}, t_sta - .1, .3), mv(f"#{sid}-cn0, #{sid}-cn2, #{sid}-cn3", {"color": CREAM}, t_sta + .8, .3),
           rev(f"#{sid}-ct", {"opacity": 0, "y": -20}, {"opacity": 1, "y": 0}, t_som - .2, a, .4),
           X.draw(f"#{sid}-tk", t_con, a, .35, "power1.out"),
           rev(f"#{sid}-bl", {"opacity": 0}, {"opacity": 1}, t_sep - .1, a, .4),
           rev(f"#{sid}-bv", {"opacity": 0}, {"opacity": 1}, t_com - .2, a, .3),
           rev(f"#{sid}-br", {"width": 0}, {"width": 900}, t_com - .1, a, t_bil + .3 - t_com, "power1.inOut"),
           count(f"{sid}-bv", 0, LUCENT_COMMIT, t_com - .1, t_bil + .3 - t_com, "'$' + v.toFixed(1) + 'B'", "power1.inOut")]
    _ = (t_dur, t_boo, t_inc, t_win, t_by, t_81, t_loa, t_gua, t_deb)
    html += (f'<div style="position:absolute;left:300px;top:848px;font:600 21px Inter;color:{CREAM}"><span id="{sid}-lo"></span>'
             f'<span id="{sid}-gu" style="color:{MUTED}"></span></div>')
    js_ += [X.type_on(f"{sid}-ct2", "→ the equipment order is won", t_win - .3, t_by - t_win),
            rev(f"#{sid}-trk", {"width": 0}, {"width": 900}, t_sep - .1, a, t_com - t_sep - .1, "power1.inOut"),
            X.type_on(f"{sid}-lo", "loans to customers", t_loa - .1, .9),
            X.type_on(f"{sid}-gu", "  +  guarantees of customers' debts", t_gua - .1, t_deb + .5 - t_gua)]
    lg_svg, lg_js = "", []
    for k, (_, x, y) in enumerate(CUSTS):
        s1, j1 = X.flow(sid, f"{sid}-lx{k}", f"M640,540 Q{(640 + x) / 2:.0f},{min(540, y) - 60:.0f} {x - 60},{y - 40}", 1, COIN.replace("#e8b64c", CORAL).replace("#6a4c10", "#5a1a10"),
                        t_loa - .2 + k * .15, t_loa - .2 + k * .15, 1, .9, "power1.inOut")
        s2, j2 = X.flow(sid, f"{sid}-gx{k}", f"M640,560 Q{(640 + x) / 2:.0f},{min(560, y) - 20:.0f} {x - 60},{y - 20}", 1, CERT, t_gua - .2 + k * .2, t_gua - .2 + k * .2, 1, 1.0, "power1.inOut")
        lg_svg += s1 + s2
        lg_js += [j1, j2]
    html += f'<svg class="full" viewBox="0 0 1920 1080">{lg_svg}</svg>'
    js_ += lg_js
    return html, "\n".join(js_)


def s13d(sid, a, b):
    """the market collapses: customers go dark one by one; Winstar is stamped bankrupt; Lucent's charges are
    stamped by year and added up to about $2.6B (SOURCE)"""
    t_tel, t_col, t_cus, t_win, t_ban, t_luc, t_too, t_abo, t_26, t_bil, t_cha, t_fin = (W("telecom", 663.3), W("collapsed,", 664.1), W("customers", 665.7), W("Winstar", 666.2),
                                                                                         W("bankrupt", 667.0), W("Lucent", 668.2), W("took", 668.6), W("about", 669.1), W("$2.6", 669.3),
                                                                                         W("billion", 670.5), W("charges", 671.5), W("financing.", 672.8))
    st, cs, names = lucent_scene(sid)
    html = (f'<div class="full" style="background:{SEPIA}"></div>' + head("2001 · THE TELECOM BUST", "Customers fail, the lender pays", 110, 96, 900, 46)
            + f'<svg class="full" viewBox="0 0 1920 1080"><g id="{sid}-lu">{st}</g>{cs}</svg>' + names
            + label(f"{sid}-lul", 520, 720, "Lucent · equipment maker", 28, CREAM, 800, "", "center")
            + label(f"{sid}-bk", 1640, 462, "BANKRUPT<br><span style='font-size:18px;font-weight:700'>Chapter 11 · Apr 2001</span>", 24, CREAM, 900, f"background:{CORAL};padding:6px 12px;border-radius:5px;transform:rotate(-6deg);line-height:1.2;opacity:0")
            + "".join(f'<div id="{sid}-c{k}" style="position:absolute;left:{300 + k * 270}px;top:770px;padding:8px 14px;border:4px solid {CORAL};color:{CORAL};font:900 30px Inter;'
                      f'transform:rotate({-4 + 6 * k}deg);opacity:0">{t}</div>' for k, t in enumerate(("$1.8B · FY2001", "$765M · FY2002")))
            + f'<div id="{sid}-tt" style="position:absolute;left:880px;top:764px;font:800 52px Fraunces;color:{CORAL};opacity:0">= $0B</div>'
            + label(f"{sid}-ttl", 880, 830, "charges on customer financing", 22, CREAM, 700, "opacity:0")
            + grain(sid, .12) + EF.badge("SOURCE", "Lucent Technologies Annual Report 2002 (Form 10-K, Exhibit 13) · customers schematic", 56, 30))
    dk = lambda k, t: [rev(f"#{sid}-cd{k}", {"opacity": 0}, {"opacity": 1}, t, a, .7, "power1.inOut"),
                       rev(f"#{sid}-cu{k}", {"filter": "grayscale(0) brightness(1)"}, {"filter": "grayscale(.5) brightness(.92)"}, t, a, .7)]
    js_ = [*[j for k in (0, 2, 3) for j in dk(k, t_col - .2 + k * .4)], *dk(1, t_ban - .2),
           rev(f"#{sid}-cn1", {"color": CREAM}, {"color": GOLD}, t_win - .1, a, .3),
           rev(f"#{sid}-bk", {"opacity": 0, "scale": 1.5}, {"opacity": 1, "scale": 1}, t_ban, a, .3, "back.out(2)"),
           rev(f"#{sid}-c0", {"opacity": 0, "scale": 1.5}, {"opacity": 1, "scale": 1}, t_too - .1, a, .3, "back.out(2)"),
           rev(f"#{sid}-c1", {"opacity": 0, "scale": 1.5}, {"opacity": 1, "scale": 1}, t_abo, a, .3, "back.out(2)"),
           rev(f"#{sid}-tt, #{sid}-ttl", {"opacity": 0}, {"opacity": 1}, t_26 - .2, a, .3),
           count(f"{sid}-tt", 0, sum(LUCENT_CH), t_26 - .2, t_bil + .3 - t_26, "'= $' + v.toFixed(1) + 'B'", "power1.inOut"),
           rev(f"#{sid}-lu", {"filter": "brightness(1)"}, {"filter": "brightness(.55)"}, t_cha - .9, a, b - t_cha + .6, "power1.inOut")]
    _ = (t_tel, t_cus, t_luc, t_fin)
    fsvg, fjs = "", []
    for k, (_, x, y) in enumerate(CUSTS):
        s1, j1 = X.flow(sid, f"{sid}-l{k}", f"M640,540 Q{(640 + x) / 2:.0f},{min(540, y) - 60:.0f} {x - 60},{y - 40}", 2, COIN.replace("#e8b64c", CORAL).replace("#6a4c10", "#5a1a10"),
                        a + .05 + k * .15, a + .05 + k * .15, .35, .8, "power1.inOut")
        fsvg += s1
        fjs.append(j1)
    ch_svg, ch_js = X.flow(sid, f"{sid}-chg", "M560,600 Q700,760 900,790", 8, COIN.replace("#e8b64c", CORAL).replace("#6a4c10", "#5a1a10"), t_bil, t_bil, .38, 1.0, "power1.in")
    html += f'<svg class="full" viewBox="0 0 1920 1080">{fsvg}{ch_svg}</svg>'
    js_ += fjs + [ch_js, rev(f"#{sid}-lul", {"color": CREAM}, {"color": CORAL}, t_luc - .1, a, .4),
                  rev(f"#{sid}-lu", {"y": 0}, {"y": 14}, t_luc - .1, a, t_too - t_luc + .4, "power1.inOut")]
    return html, "\n".join(js_)


def chain_deck(sid):
    """the four stations, small, on one deck; brass blocks of invested money stacked above"""
    deck = f'<g id="{sid}-dk"><rect x="300" y="520" width="1320" height="22" rx="6" fill="#55607a"/>'
    for k, (key, _, cx) in enumerate(ST):
        deck += station(sid, key, 300 + (cx - 290) * (1320 / 1340) + 40, 520, .42)
    deck += "".join(f'<rect class="{sid}-bk" x="{620 + (k % 6) * 110}" y="{236 - (k // 6) * 50}" width="100" height="44" rx="4" fill="{GOLD}" stroke="#6a4c10" stroke-width="2"/>'
                    for k in range(12)) + '</g>'
    return deck


def s13e(sid, a, b):
    """the whole chain on a deck with the money invested stacked on it; from the ground, a green pillar of external
    economic value (what paying customers bring) rises to hold it up"""
    t_end, t_ent, t_inv, t_cha, t_mus, t_gen, t_eno, t_ext, t_eco, t_val, t_sup, t_mon = (W("end,", 674.6), W("entire", 675.3), W("investment", 675.7), W("chain", 676.3), W("must", 676.8),
                                                                                         W("generate", 677.3), W("enough", 677.9), W("external", 678.3), W("economic", 679.0), W("value", 679.6),
                                                                                         W("support", 680.8), W("money", 681.4))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><line x1="200" x2="1720" y1="800" y2="800" stroke="#55607a" stroke-width="3"/>{chain_deck(sid)}'
           f'<rect id="{sid}-gp" x="860" y="800" width="200" height="0" rx="6" fill="url(#{sid}-gg)"/>'
           f'<defs><linearGradient id="{sid}-gg" x1="0" x2="1"><stop offset="0" stop-color="#1e6a40"/><stop offset=".45" stop-color="{GREEN}"/><stop offset="1" stop-color="#16502e"/></linearGradient></defs></svg>')
    html = (bg(LIT) + head("IN THE END", "Outside value has to hold it up", 110, 96, 1000, 46) + svg
            + label(f"{sid}-gl", 1080, 640, "external economic value: what paying customers bring", 26, GREEN, 800, "opacity:0")
            + label(f"{sid}-ml", 1400, 230, "money invested", 26, GOLD, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · not to scale", 56, 30))
    js_ = [rev(f"#{sid}-dk", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, a + .05, a, t_inv - .2 - a, "power1.out"),
           rev(f"#{sid} .{sid}-bk", {"opacity": 0, "y": -40}, {"opacity": 1, "y": 0, "stagger": .1}, t_inv - .2, a, .3, "power2.in"),
           rev(f"#{sid}-ml", {"opacity": 0}, {"opacity": 1}, t_cha, a, .4),
           rev(f"#{sid}-gp", {"attr": {"y": 800, "height": 0}}, {"attr": {"y": 542, "height": 258}}, t_gen - .1, a, t_sup - t_gen + .2, "power1.inOut"),
           rev(f"#{sid}-gl", {"opacity": 0, "x": -10}, {"opacity": 1, "x": 0}, t_ext - .1, a, .4)]
    _ = (t_end, t_ent, t_mus, t_eno, t_eco, t_val, t_mon)
    v_svg, v_js = X.flow(sid, f"{sid}-vu", "M960,790 L960,556", 8, f'<circle r="11" fill="{GREEN}" stroke="#0e3a22" stroke-width="3"/>', t_sup - .1, t_sup - .1, .3, .9, "none")
    html += f'<svg class="full" viewBox="0 0 1920 1080">{v_svg}</svg>'
    js_ += [v_js]
    return html, "\n".join(js_)


def s13f(sid, a, b):
    """otherwise: the green pillar shrinks and dashed pillars of expectation take the weight; on 'change quickly'
    one gives way and the deck tips"""
    t_oth, t_sys, t_inc, t_dep, t_exp, t_fut, t_ex2, t_cha, t_fri, t_qui = (W("Otherwise,", 683.2), W("system", 684.2), W("increasingly", 685.1), W("dependent", 685.8),
                                                                          W("expectations", 686.9), W("future.", 688.7), W("expectations", 689.8), W("change", 691.3),
                                                                          W("frighteningly", 691.7), W("quickly.", 692.6))
    pillars = "".join(f'<rect id="{sid}-ep{k}" x="{x}" y="800" width="120" height="0" fill="rgba(232,182,76,.06)" stroke="{GOLD}" stroke-width="4" stroke-dasharray="12 9"/>'
                      for k, x in enumerate((440, 1320)))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs><linearGradient id="{sid}-gg" x1="0" x2="1"><stop offset="0" stop-color="#1e6a40"/><stop offset=".45" stop-color="{GREEN}"/>'
           f'<stop offset="1" stop-color="#16502e"/></linearGradient></defs><line x1="200" x2="1720" y1="800" y2="800" stroke="#55607a" stroke-width="3"/>'
           f'<rect id="{sid}-gp" x="860" y="542" width="200" height="258" rx="6" fill="url(#{sid}-gg)"/>{pillars}{chain_deck(sid)}</svg>')
    html = (bg(LIT) + head("OTHERWISE", "Held up by expectations", 110, 96, 1000, 46) + svg
            + label(f"{sid}-el", 1320, 840 - 10, "expectations about the future", 26, GOLD, 800, "opacity:0")
            + grain(sid, .1) + EF.badge("EXPLAINER", "Illustration · not to scale", 56, 30))
    js_ = [rev(f"#{sid}-gp", {"attr": {"y": 542, "height": 258}}, {"attr": {"y": 700, "height": 100}}, t_sys - .2, a, 2.4, "power1.inOut"),
           f"tl.set('#{sid}-dk', {{ rotation: 0, svgOrigin: '960 542' }}, {a:.3f});",
           *[rev(f"#{sid}-ep{k}", {"attr": {"y": 800, "height": 0}}, {"attr": {"y": 542, "height": 258}}, t_dep - .3 + k * .3, a, 1.2, "power1.inOut") for k in range(2)],
           rev(f"#{sid}-el", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0}, t_exp - .1, a, .4),
           loop(f"#{sid}-ep1", {"opacity": 1}, {"opacity": .35}, t_cha - .3, t_fri + .25, .15, True),
           mv(f"#{sid}-ep1", {"attr": {"y": 800, "height": 0}, "opacity": 1}, t_fri + .3, .35, "power3.in"),
           mv(f"#{sid}-dk", {"rotation": 4, "svgOrigin": "960 542"}, t_fri + .55, .5, "power2.in"),
           mv(f"#{sid} .{sid}-bk", {"x": 60, "y": 30, "stagger": .03}, t_qui - .1, .5, "power2.in")]
    _ = (t_oth, t_inc, t_fut, t_ex2)
    v_svg, v_js = X.flow(sid, f"{sid}-vu", "M960,790 L960,556", 4, f'<circle r="11" fill="{GREEN}" stroke="#0e3a22" stroke-width="3"/>', a + .02, a + .02, .3, .9, "none")
    html += (f'<svg class="full" viewBox="0 0 1920 1080">{v_svg}</svg>'
             + "".join(label(f"{sid}-qm{k}", x + 60, 600, "?", 64, GOLD, 800, "opacity:0;font-family:Fraunces", "center") for k, x in enumerate((440, 1320))))
    js_ += [v_js, *[rev(f"#{sid}-qm{k}", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, t_exp + .3 + k * .7, a, 1.2, "power1.out") for k in range(2)],
            rev(f"#{sid}-ep0, #{sid}-ep1", {"attr": {"stroke-dashoffset": 0}}, {"attr": {"stroke-dashoffset": -105}}, t_ex2 - .2, a, t_fri + .3 - t_ex2, "none")]
    return html, "\n".join(js_)


# ── assembly ───────────────────────────────────────────────────────────────────────────────────────────────────
CUTS = {"s08a": A1.END, "s08b": cut("c04_02"), "s08c": cut("c04_05"), "s08d": cut("c04_07"), "s08e": cut("c04_08"),
        "s09a": cut("c04_11"), "s09b": cut("c04_12"), "s09c": cut("c04_13"), "s09d": cut("c04_14"), "s09e": cut("c04_15"), "s09f": cut("c04_16"),
        "s10a": cut("c05_01"), "s10b": cut("c05_02"), "s10c": cut("c05_06"), "s10d": cut("c05_07"),
        "s11a": cut("c05_12"), "s11b": cut("c05_13"), "s11c": cut("c05_14"), "s11d": cut("c05_15a"), "s11e": cut("c05_17"), "s11f": cut("c05_17e"),
        "s12a": cut("c05_17a"), "s12b": cut("c05_17b"), "s12c": cut("c05_17d"),
        "s13a": cut("c05_18"), "s13b": cut("c05_20"), "s13c": cut("c05_20a"), "s13d": cut("c05_20b"), "s13e": cut("c05_21"), "s13f": cut("c05_22")}
END = cut("c06_01")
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
