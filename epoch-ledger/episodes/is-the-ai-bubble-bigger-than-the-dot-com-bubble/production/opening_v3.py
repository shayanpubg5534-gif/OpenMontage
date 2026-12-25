"""q01–q02 · the opening (74 s), rebuilt in the approved mixed-media editorial direction (2026-12-03).

Period interface recreations, editorial motion graphics, sourced charts, documentary evidence and procedural 3D, each
shot answering the words spoken over it. Every cut and reveal time comes from the locked narration (Whisper word starts),
never typed seconds. One top-level clip per shot, so a render chunk loads only the shot it draws.

  A  s01a  "In 1999, investors believed the internet was going to change the world."  1999 brokerage page (RECREATION)
  B  s01b  "They were right."                                   US internet use, 1999 → 2015 (DATA, World Bank)
  C  s01c  "…trillions of dollars in market value…disappearing." $16.26T → $8.67T (DATA, Federal Reserve Z.1)
  D  s01d  "Companies collapsed, investors lost fortunes,"       newspaper + statement (RECREATION, real event)
  F  s01f  "…greatest technological revolutions…disasters."      Nasdaq rise, peak and collapse (DATA, Nasdaq)
  G  s02a  "More than two decades later,"                        the calendar runs 2002 → 2026
  H  s02b  "another technological revolution…money. AI. Technology giants are constructing enormous data centres."
                an AI data hall (EXPLAINER, 3D) + $5.5T (FORECAST); on "constructing" the camera cranes up over the hall
  J  s02d  "Semiconductor companies…advanced processors."        the accelerator, exploded (EXPLAINER, 3D)
  K  s02e  "Investors are betting…every industry."               a fictional app order; the industries (EXPECTATION)
  L  s02f  "But beneath this historic investment boom…question."  under the $5.5T: chip life vs accounting life (DATA, ECB)
  M  s02g  "Is humanity building…or repeating…mistakes?"          the build-out beside the 2000–02 collapse
  N  s02h  "To understand the answer…the internet was still new." the calendar runs back; a 1995 dial-up connection
Original implementation.
"""
from __future__ import annotations

import json
from datetime import date

import common as C
import editorial as E
import editorial_frames as EF
import opening_v3_motion as MO
import styleframes as SF
from common import W, line

GOLD, CREAM, NAVY, CORAL, TEAL, ILLUS, SRC = "#e8b64c", "#f3ead8", "#0e1626", "#ff7a5c", "#1f7a78", C.ILLUS, "#2f7a4a"
MUTED = "#9aa4b8"

# ── cuts (locked narration) ──────────────────────────────────────────────────────────────────────────────────────
A0 = 0.0
B0 = round(W("they", 6.5) - .25, 3)                 # "They were right."
C0 = round(W("trillions", 8.5) - .3, 3)             # "…trillions of dollars in market value from disappearing."
D0 = round(W("companies", 13) - .25, 3)             # "Companies collapsed, investors lost fortunes,"
F0 = round(W("and", 17.5) - .1, 3)                  # "and one of the greatest technological revolutions in history…"
G0 = round(line("c01_05")[0] - .25, 3)              # "More than two decades later,"
H0 = round(W("another", 28) - .25, 3)               # "another technological revolution is attracting…money. Artificial intelligence."
J0 = round(W("semiconductor", 40) - .3, 3)          # "Semiconductor companies are selling advanced processors."
K0 = round(W("investors", 45) - .3, 3)              # "Investors are betting on a future…"
L0 = round(line("c01_08")[0] - .25, 3)              # "But beneath this historic investment boom…"
M0 = round(line("c01_09")[0] - .25, 3)              # "Is humanity building…or repeating…?"
N0 = round(line("c01_10")[0] - .25, 3)              # "To understand the answer…"
END = round(line("c02_01")[0] - .15, 3)
Q01_END = G0
CUTS = {"s01a": A0, "s01b": B0, "s01c": C0, "s01d": D0, "s01f": F0, "s02a": G0, "s02b": H0, "s02d": J0,
        "s02e": K0, "s02f": L0, "s02g": M0, "s02h": N0}

# ── verified figures (data/ and fact_check.md); asserted where a dataset holds them ───────────────────────────────
NQ = {d: EF.close_on(d) for d in ("1998-12-31", "1999-12-30", "1999-12-31", "2000-03-10", "2002-10-09", "2001-04-18")}
assert NQ["2000-03-10"] == 5048.62 and NQ["2002-10-09"] == 1114.11 and NQ["1998-12-31"] == 2192.69 and NQ["1999-12-31"] == 4069.31
FALL = (NQ["2002-10-09"] / NQ["2000-03-10"] - 1) * 100            # −77.9 %
GAIN99 = (NQ["1999-12-31"] / NQ["1998-12-31"] - 1) * 100          # +85.6 %
WB = {int(r["date"]): r["value"] for r in json.loads((EF.DATA / "worldbank_internet_users_pct_usa.json").read_text())[1] if r["value"] is not None}
Z1 = {}
for ln in (EF.DATA / "fed_z1_nonfin_corp_equities_1999_2003.csv").read_text().split()[1:]:
    d, v = ln.split(","); Z1[d] = float(v) / 1e6                      # $ millions → $ trillions
Z1_PEAK, Z1_LOW = Z1["2000-01-01"], Z1["2002-07-01"]               # Q1 2000, Q3 2002
assert f"{Z1_PEAK:.2f}" == "16.26" and f"{Z1_LOW:.2f}" == "8.67"
Z1_FALL = Z1_PEAK - Z1_LOW                                          # 7.6 ($ trillions)

# fictional investor (the LedgerLine account of shot A and the statement of shot D): the arithmetic is checked here
ORDER = ("CLKW", 100, 112.50, 8.95)                                 # shot A: buy 100 ClickWave at market, $8.95 commission
CASH_99 = 14_212.50
CASH_00 = round(CASH_99 - ORDER[1] * ORDER[2] - ORDER[3], 2)        # 2,953.55 after the order
QTY = {t: q for t, _n, q, *_ in EF.HOLDINGS}; QTY["CLKW"] += ORDER[1]
PX_00 = {"NVTG": 131.25, "FSPN": 98.50, "EGRO": 30.75, "PTPL": 12.25, "CLKW": 141.00}      # 31 Mar 2000 (fictional)
PX_02 = {"NVTG": 38.40, "FSPN": 0.06, "EGRO": 0.0, "PTPL": 0.0, "CLKW": 9.85}              # 30 Sep 2002 (fictional)
STATUS_02 = {"FSPN": "CH. 11", "EGRO": "CEASED OPERATIONS", "PTPL": "LIQUIDATED"}
VAL_00 = round(sum(QTY[t] * PX_00[t] for t in QTY) + CASH_00, 2)
VAL_02 = round(sum(QTY[t] * PX_02[t] for t in QTY) + CASH_00, 2)
LOSS = (VAL_02 / VAL_00 - 1) * 100
assert (VAL_00, VAL_02) == (410_178.55, 37_867.55) and f"{LOSS:.1f}" == "-90.8"

ECB = "ECB Financial Stability Review, Nov 2026"
CAPEX_FIRMS = "Alphabet, Amazon, Broadcom, Meta, Microsoft, Nvidia and Oracle"          # the ECB footnote's seven, as listed


# ── small helpers ────────────────────────────────────────────────────────────────────────────────────────────────
def js(o) -> str:
    return json.dumps(o)


def rev(sel: str, frm: dict, to: dict, at: float, a: float, dur: float = .5, ease: str = "power2.out") -> str:
    """a reveal: the start state from the shot's first frame, the move on its word (no immediateRender surprises)"""
    to = dict(to, duration=dur, ease=ease, immediateRender=False)
    return f"tl.set('{sel}', {js(frm)}, {a:.3f}); tl.fromTo('{sel}', {js(frm)}, {js(to)}, {at:.3f});"


def count(el: str, v0: float, v1: float, at: float, dur: float, fmt: str) -> str:
    """a number that counts on its word; fmt is a JS expression of v"""
    return (f"(() => {{ const el = document.getElementById('{el}'), o = {{ v: {v0} }}, f = v => {fmt};"
            f" tl.fromTo(o, {{ v: {v0} }}, {{ v: {v1}, duration: {dur}, ease: 'power2.inOut', immediateRender: false, onUpdate: () => el.textContent = f(o.v) }}, {at:.3f}); }})();")


def bg(css: str) -> str:
    return f'<div class="full" style="background:{css}"></div>'


def head(kicker: str, title: str, x=110, y=110, w=1300, size=64) -> str:
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px"><div class="kick">{kicker}</div>'
            f'<div class="ttl" style="font-size:{size}px">{title}</div></div>')


def grain(sid: str, op=.16) -> str:
    return EF.grain(sid, op)


# ═══ A · 1999: the investor's brokerage page (RECREATION) ════════════════════════════════════════════════════════════
def shot_a(sid: str, a: float, b: float):
    """The approved style-frame page, now loading, updating and trading on the narration's words."""
    page = EF._page().replace('<div class="inp">200</div>', f'<div class="inp">{ORDER[1]}</div>')
    page = page.replace('<tr><td><a>SkyLattice.com</a>', f'<tr id="{sid}-sky"><td><a>SkyLattice.com</a>', 1)
    ui, _ = EF.frame_ui(sid, a)
    ui = ui.replace(EF._page(), page, 1)
    ui = ui.replace('Document: Done', f'<span id="{sid}-stat">Document: Done</span>', 1)
    js_ = [
        # the page paints top to bottom as it arrives (dial-up era), the status bar reports it
        rev(f"#{sid}-ui .vp > .pg", {"clipPath": "inset(0 0 100% 0)"}, {"clipPath": "inset(0 0 0% 0)"}, a + .25, a, 1.2, "steps(9)"),
        # "the internet": the camera moves to the IPO calendar, where the .com companies queue to list
        rev(f"#{sid}-scr", {"scale": 1, "x": 0, "y": 0}, {"scale": 1.42, "x": -560, "y": -60}, W("internet") - .2, a, 1.1, "power2.inOut"),
        rev(f"#{sid}-sky", {"backgroundColor": "rgba(255,226,90,0)"}, {"backgroundColor": "rgba(255,226,90,.9)"}, W("internet") + .35, a, .3),
        # "change the world": the order goes in
        f"tl.set('#{sid}-cur', {{ left: 560, top: 470 }}, {a:.3f});",
        f"tl.fromTo('#{sid}-cur', {{ left: 560, top: 470 }}, {{ left: 1000, top: 334, duration: 1.0, ease: 'power2.inOut', immediateRender: false }}, {W('going') - .2:.3f});",
        f"tl.set('#{sid}-ui #GO', {{ className: 'go dn' }}, {W('change') - .05:.3f}); tl.set('#{sid}-ui #GO', {{ className: 'go' }}, {W('change') + .25:.3f});",
        f"tl.set('#{sid}-ui #GO', {{ innerHTML: 'Order Sent &#10003;' }}, {W('change') + .25:.3f});",
        f"tl.set('#{sid}-stat', {{ textContent: 'Contacting host: trade.ledgerline.example...' }}, {a:.3f}); tl.set('#{sid}-stat', {{ textContent: 'Document: Done' }}, {a + 1.5:.3f});",
        f"tl.set('#{sid}-stat', {{ textContent: 'Order confirmed: BUY {ORDER[1]} CLKW @ MKT' }}, {W('change') + .3:.3f});",
    ]
    return ui, "\n".join(js_)


# ═══ B · "They were right." US internet use (DATA, World Bank) ═══════════════════════════════════════════════════════
def shot_b(sid: str, a: float, b: float):
    yrs = [y for y in sorted(WB) if 1990 <= y <= 2015]
    X0, X1, Y0, Y1 = 620, 1780, 760, 300
    sx = lambda y: X0 + (y - 1990) / 25 * (X1 - X0)
    sy = lambda v: Y0 - v / 100 * (Y0 - Y1)
    d = "M" + " L".join(f"{sx(y):.1f},{sy(WB[y]):.1f}" for y in yrs)
    grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{sy(v):.0f}" y2="{sy(v):.0f}" stroke="#25304a" stroke-width="2"/>'
                   f'<text x="{X0 - 16}" y="{sy(v) + 9:.0f}" text-anchor="end" class="ax">{v}%</text>' for v in (0, 25, 50, 75, 100))
    yl = "".join(f'<text x="{sx(y):.0f}" y="{Y0 + 42}" text-anchor="middle" class="ax">{y}</text>' for y in (1990, 1995, 2000, 2005, 2010, 2015))
    p99, p15 = (sx(1999), sy(WB[1999])), (sx(2015), sy(WB[2015]))
    svg = (f'<svg class="full" viewBox="0 0 1920 1080">{grid}{yl}<line x1="{X0}" x2="{X1}" y1="{Y0}" y2="{Y0}" stroke="#55607a" stroke-width="3"/>'
           f'<path id="{sid}-ln" d="{d}" pathLength="1" fill="none" stroke="#7fc8f0" stroke-width="6" stroke-linejoin="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>'
           f'<g id="{sid}-d99"><circle cx="{p99[0]:.0f}" cy="{p99[1]:.0f}" r="11" fill="{NAVY}" stroke="{CREAM}" stroke-width="5"/></g>'
           f'<g id="{sid}-d15"><circle cx="{p15[0]:.0f}" cy="{p15[1]:.0f}" r="13" fill="{NAVY}" stroke="#7fc8f0" stroke-width="6"/></g></svg>')
    big = (f'<div id="{sid}-n99" class="num" style="left:{p99[0] - 250:.0f}px;top:{p99[1] - 190:.0f}px;text-align:right;width:240px">'
           f'<b style="color:{CREAM}">{WB[1999]:.0f}%</b><span>in 1999</span></div>'
           f'<div id="{sid}-n15" class="num" style="left:{p15[0] - 330:.0f}px;top:{p15[1] - 40:.0f}px;width:300px;text-align:right">'
           f'<b style="color:#7fc8f0">{WB[2015]:.0f}%</b><span>by 2015</span></div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 55% 45%,#16203a 0%,#0c1220 65%,#070a12 100%)")
            + head("THE INTERNET DID CHANGE THE WORLD", "Americans using the internet", 110, 96, 1400, 60)
            + f'<div class="srcl" style="left:110px;top:238px">Share of the US population · World Bank WDI, IT.NET.USER.ZS (ITU) · latest year in our dataset: 2015</div>'
            + svg + big + grain(sid) + EF.badge("DATA", "US internet use · World Bank", 56, 30))
    t = W("right") - .45
    js_ = [rev(f"#{sid}-ln", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, a + .1, a, 1.3, "power1.inOut"),
           rev(f"#{sid}-d99, #{sid}-n99", {"opacity": 0}, {"opacity": 1}, a + .55, a, .3),
           rev(f"#{sid}-d15, #{sid}-n15", {"opacity": 0, "scale": .85}, {"opacity": 1, "scale": 1}, t + .7, a, .4)]
    return html, "\n".join(js_)


# ═══ C · trillions of market value disappearing (DATA, Federal Reserve Z.1) ══════════════════════════════════════════
def shot_c(sid: str, a: float, b: float):
    H, base, x = 560, 820, 560
    h1, h2 = Z1_PEAK / 17 * H, Z1_LOW / 17 * H
    col = (f'<div id="{sid}-ghost" style="position:absolute;left:{x}px;top:{base - h1:.0f}px;width:260px;height:{h1 - h2:.0f}px;'
           f'border:4px dashed {CORAL};border-bottom:none;box-sizing:border-box"></div>'
           f'<div id="{sid}-col" style="position:absolute;left:{x}px;top:{base - h1:.0f}px;width:260px;height:{h1:.0f}px;'
           f'background:linear-gradient(180deg,#f0c464,#b98a2a);transform-origin:50% 100%"></div>'
           f'<div style="position:absolute;left:{x - 60}px;top:{base}px;width:380px;border-top:4px solid #55607a"></div>')
    lab = (f'<div id="{sid}-v" class="num" style="left:{x + 300}px;top:{base - h1 - 8:.0f}px"><b id="{sid}-vn" style="color:{GOLD}">${Z1_PEAK:.2f} trillion</b>'
           f'<span id="{sid}-vd">Q1 2000 · the peak</span></div>'
           f'<div id="{sid}-loss" class="num" style="left:{x + 300}px;top:{base - h1 + 6:.0f}px"><b style="color:{CORAL};font-size:84px">−${Z1_FALL:.1f} trillion</b>'
           f'<span>gone by Q3 2002</span></div>')
    html = (bg("radial-gradient(ellipse 80% 80% at 45% 50%,#18213a 0%,#0b111e 70%,#06090f 100%)")
            + f'<div id="{sid}-hd">' + head("THE DOT-COM CRASH", "Market value of US companies' shares", 110, 96, 1600, 60)
            + f'<div class="srcl" style="left:110px;top:238px">US nonfinancial corporations · Federal Reserve, Financial Accounts (Z.1), series NCBEILQ027S via FRED · quarterly</div></div>'
            + col + lab + grain(sid) + EF.badge("DATA", "Federal Reserve Z.1 · market value, quarterly", 56, 30))
    t_tr, t_mv, t_dis = W("trillions", 8.5), W("market", 10), W("disappearing", 11)
    js_ = [rev(f"#{sid}-col", {"scaleY": 0}, {"scaleY": 1}, t_tr - .15, a, .8, "power3.out"),
           rev(f"#{sid}-v", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, t_tr + .25, a, .4),
           rev(f"#{sid}-col", {"height": h1, "top": base - h1}, {"height": h2, "top": base - h2}, t_dis - .2, a, 1.1, "power2.in"),
           rev(f"#{sid}-v", {"top": base - h1 - 8}, {"top": base - h2 - 8}, t_dis - .2, a, 1.1, "power2.in"),
           count(f"{sid}-vn", Z1_PEAK, Z1_LOW, t_dis - .2, 1.1, "'$' + v.toFixed(2) + ' trillion'"),
           f"tl.set('#{sid}-vd', {{ textContent: 'Q3 2002 · the low' }}, {t_dis + .9:.3f}); tl.set('#{sid}-vn', {{ color: '{CREAM}' }}, {t_dis + .9:.3f});",
           rev(f"#{sid}-ghost", {"opacity": 0}, {"opacity": 1}, t_dis + .3, a, .4),
           rev(f"#{sid}-loss", {"opacity": 0, "x": -20}, {"opacity": 1, "x": 0}, t_dis + .75, a, .4)]
    return html, "\n".join(js_)


# ═══ D · companies collapsed, investors lost fortunes (RECREATION of documents; the event is real) ══════════════════
def shot_d(sid: str, a: float, b: float):
    nq = NQ["2001-04-18"]
    paper = (f'<div style="padding:30px 40px;color:#141414;font-family:\'Liberation Serif\',serif">'
             f'<div style="display:flex;justify-content:space-between;font:17px \'Liberation Serif\';border-bottom:1px solid #333;padding-bottom:6px"><span>Thursday, April 19, 2001</span><span>Late Edition</span><span>50 cents</span></div>'
             f'<div style="font:800 76px/1.1 \'Liberation Serif\';text-align:center;margin:10px 0 6px">The Evening Ledger</div>'
             f'<div style="border-top:4px double #222;border-bottom:1px solid #222;height:6px"></div>'
             f'<div style="font:700 76px/1.0 \'Liberation Serif\';margin-top:24px">Winstar Files for Chapter 11</div>'
             f'<div style="font:italic 34px/1.25 \'Liberation Serif\';margin-top:14px;color:#333">Broadband carrier seeks bankruptcy protection; equipment makers that lent to it face losses</div>'
             f'<div style="display:flex;gap:28px;margin-top:20px;font:22px/1.5 \'Liberation Serif\';color:#2a2a2a;text-align:justify">'
             f'<div style="flex:1">Winstar Communications filed for Chapter 11 bankruptcy protection on Wednesday. The company had built a fixed-wireless broadband network with equipment bought on credit from its suppliers.</div>'
             f'<div style="flex:1">The Nasdaq Composite closed Wednesday at {nq:,.2f}, down from 5,048.62 at its peak on March 10 of last year.</div></div></div>'
             + EF.stamp("RECREATION", 760, 18, -2, 18))
    rows = "".join(
        f'<tr><td>{t}</td><td>{n}</td><td align="right">{QTY[t]:,}</td>'
        f'<td align="right" style="color:{"#a8261a" if t in STATUS_02 else "#222"}">{(STATUS_02[t] + " · ") if t in STATUS_02 else ""}${QTY[t] * PX_02[t]:,.2f}</td></tr>'
        for t, n, *_ in EF.HOLDINGS)
    stmt = (f'<div style="padding:28px 34px;font:20px \'Liberation Sans\';color:#222">'
            f'<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #0a2350;padding-bottom:10px">'
            f'<div><div style="font:bold italic 36px \'Liberation Serif\';color:#0a2350">LedgerLine</div><div style="font:bold 14px \'Liberation Sans\';letter-spacing:.3em;color:#9a7a20">ONLINE TRADING</div></div>'
            f'<div style="text-align:right;font:19px \'Liberation Sans\'">Quarterly Statement<br><b>Jul 1 – Sep 30, 2002</b></div></div>'
            f'<div style="font:17px \'Liberation Sans\';color:#555;margin-top:8px">Account 4471-2290</div>'
            f'<table style="width:100%;margin-top:12px;border-collapse:collapse;font:27px/1.35 \'Liberation Sans\'">'
            f'<tr><td>Account value, Mar 31, 2000</td><td align="right">${VAL_00:,.2f}</td></tr>'
            f'<tr><td><b>Account value, Sep 30, 2002</b></td><td align="right"><b id="{sid}-sv">${VAL_00:,.2f}</b></td></tr></table>'
            f'<div id="{sid}-pct" style="display:flex;align-items:baseline;gap:16px;margin:14px 0 8px"><div style="font:800 92px/1 Fraunces;color:#b8261a">{LOSS:.1f}%</div>'
            f'<div style="font:18px \'Liberation Sans\';color:#555">change since<br>March 2000</div></div>'
            f'<table style="width:100%;border-collapse:collapse;font:20px \'Liberation Sans\'"><tr style="background:#0a2350;color:#fff"><th align="left">Sym</th><th align="left">Description</th><th align="right">Qty</th><th align="right">Value</th></tr>{rows}'
            f'<tr><td></td><td>Cash</td><td></td><td align="right">${CASH_00:,.2f}</td></tr></table></div>'
            + EF.stamp("RECREATION", 420, 22, 0, 16))
    desk = (bg("radial-gradient(ellipse 70% 60% at 42% 40%,#3a3026 0%,#221b15 55%,#120e0b 100%)")
            + '<div class="full" style="background:repeating-linear-gradient(92deg,rgba(255,220,170,.025) 0 3px,transparent 3px 11px)"></div>')
    html = (desk
            + f'<div id="{sid}-np" class="layer">' + EF._paper(1140, 760, paper, "#efe8d6", -2.5, 70, 120, .6) + '</div>'
            + f'<div id="{sid}-st" class="layer">' + EF._paper(700, 770, stmt, "#fbfaf6", 3.5, 1150, 70, .65) + '</div>'
            + '<div class="full" style="background:radial-gradient(ellipse 60% 55% at 45% 42%,transparent 50%,rgba(0,0,0,.5) 100%)"></div>'
            + grain(sid, .18)
            + EF.badge("RECREATION", "Recreated documents · fictional paper, investor and companies · Winstar's filing (18 Apr 2001) is real", 56, 30))
    tc, ti, tf = W("companies", 13), W("investors", 15), W("fortunes", 15)
    js_ = [rev(f"#{sid}-np", {"y": -900, "rotation": -6}, {"y": 0, "rotation": 0}, tc - .2, a, .55, "power3.out"),
           rev(f"#{sid}-np", {"scale": 1.0}, {"scale": .96}, tc + .4, a, 3.2, "none"),
           rev(f"#{sid}-st", {"x": 900, "rotation": 8}, {"x": 0, "rotation": 0}, ti - .35, a, .6, "power3.out"),
           count(f"{sid}-sv", VAL_00, VAL_02, ti + .3, 1.0, "'$' + v.toLocaleString('en-US', {minimumFractionDigits: 2, maximumFractionDigits: 2})"),
           rev(f"#{sid}-pct", {"opacity": 0, "scale": 1.3}, {"opacity": 1, "scale": 1}, tf + .7, a, .35, "back.out(2)")]
    return html, "\n".join(js_)


# ═══ F · the greatest revolution, the spectacular disaster: the Nasdaq (DATA) ═══════════════════════════════════════
def shot_f(sid: str, a: float, b: float):
    S = [(t, v) for t, v in EF.nasdaq_daily() if date(1995, 1, 1) <= t <= date(2003, 12, 31)]
    X0, X1, Wd, Hd, L, T = date(1995, 1, 1).toordinal(), date(2004, 1, 1).toordinal(), 1460, 520, 250, 250
    sx = lambda d: L + (d.toordinal() - X0) / (X1 - X0) * Wd
    sy = lambda v: T + Hd - v / 5500 * Hd
    path = "M" + " L".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v in S[::2] + [S[-1]])
    pk, lo, d98 = (date(2000, 3, 10), NQ["2000-03-10"]), (date(2002, 10, 9), NQ["2002-10-09"]), (date(1998, 12, 31), NQ["1998-12-31"])
    grid = "".join(f'<line x1="{L}" x2="{L + Wd}" y1="{sy(v):.0f}" y2="{sy(v):.0f}" stroke="#2a3448" stroke-width="2"/>'
                   f'<text x="{L - 18}" y="{sy(v) + 9:.0f}" text-anchor="end" class="ax">{v:,}</text>' for v in range(0, 5001, 1000))
    years = "".join(f'<text x="{sx(date(y, 7, 1)):.0f}" y="{T + Hd + 40}" text-anchor="middle" class="ax" style="fill:{"#e8dcc0" if y in (1999, 2000, 2002) else MUTED}">{y}</text>'
                    f'<line x1="{sx(date(y, 1, 1)):.0f}" x2="{sx(date(y, 1, 1)):.0f}" y1="{T + Hd}" y2="{T + Hd + 10}" stroke="#55607a" stroke-width="2"/>' for y in range(1995, 2004))
    xp, xl, yp, yl = sx(pk[0]), sx(lo[0]), sy(pk[1]), sy(lo[1])
    y99a, y99b = sx(date(1999, 1, 1)), sx(date(2000, 1, 1))
    dot = lambda x, y, c, r=13: f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{NAVY}" stroke="{c}" stroke-width="5"/>'
    ann = (f'<g id="{sid}-a1"><rect x="{y99a:.0f}" y="{T}" width="{y99b - y99a:.0f}" height="{Hd}" fill="{GOLD}" opacity=".08"/>'
           f'<text x="{(y99a + y99b) / 2:.0f}" y="{T + Hd - 22}" text-anchor="middle" style="font:700 28px Inter;fill:{GOLD}">1999: +{GAIN99:.1f}%</text></g>'
           f'<g id="{sid}-a2">{dot(xp, yp, GOLD, 14)}<text x="{xp - 30:.0f}" y="{yp - 24:.0f}" text-anchor="end" style="font:600 28px Inter;fill:{CREAM}">Peak · 10 March 2000</text>'
           f'<text x="{xp - 30:.0f}" y="{yp + 36:.0f}" text-anchor="end" style="font:800 62px Fraunces;fill:{GOLD}">{pk[1]:,.2f}</text></g>'
           f'<g id="{sid}-a3"><path d="M{xp + 18:.0f},{yp:.0f} H{xl:.0f} V{yl - 22:.0f}" fill="none" stroke="{CORAL}" stroke-width="3.5" stroke-dasharray="10 9" marker-end="url(#{sid}-ah)"/>'
           f'{dot(xl, yl, "#ff5a3a", 14)}<text x="{xl + 30:.0f}" y="{yl + 18:.0f}" style="font:800 56px Fraunces;fill:{CORAL}">{lo[1]:,.2f}</text>'
           f'<text x="{xl + 32:.0f}" y="{yl + 56:.0f}" style="font:600 26px Inter;fill:{CREAM}">Low · 9 Oct 2002</text>'
           f'<text x="{xl + 28:.0f}" y="{sy(3300):.0f}" style="font:800 84px Fraunces;fill:{CORAL}">{FALL:.1f}%</text>'
           f'<text x="{xl + 30:.0f}" y="{sy(3300) + 42:.0f}" style="font:600 28px Inter;fill:#e8dcc0">in 31 months</text></g>')
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs>'
           f'<linearGradient id="{sid}-ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".38"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>'
           f'<marker id="{sid}-ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="{CORAL}"/></marker>'
           f'<clipPath id="{sid}-cp"><rect id="{sid}-cpr" x="{L - 20}" y="0" width="0" height="1080"/></clipPath></defs>{grid}{years}'
           f'<line x1="{L}" x2="{L + Wd}" y1="{T + Hd}" y2="{T + Hd}" stroke="#55607a" stroke-width="3"/>'
           f'<g clip-path="url(#{sid}-cp)"><path d="{path} L{L + Wd},{T + Hd} L{L},{T + Hd} Z" fill="url(#{sid}-ar)"/>'
           f'<path d="{path}" fill="none" stroke="{GOLD}" stroke-width="4.5" stroke-linejoin="round"/></g>{ann}</svg>')
    hd = (head("BOOM AND BUST", "The Nasdaq Composite, 1995–2003", L, 70, 1500, 58)
          + f'<div class="srcl" style="left:{L}px;top:204px">Daily closing values · Source: Nasdaq (COMP) · fall measured close to close, 10 Mar 2000 → 9 Oct 2002</div>')
    html = (bg("radial-gradient(ellipse 85% 80% at 55% 45%,#16203a 0%,#0c1220 65%,#070a12 100%)") + svg + hd + grain(sid, .14)
            + EF.badge("DATA", "Nasdaq Composite, daily closes", 56, 22))
    w_peak, w_low = xp - (L - 20) + 6, xl - (L - 20) + 6
    t_ass, t_spec, t_dis = W("associated", 21), W("spectacular", 23), W("disasters", 24)
    js_ = [f"tl.set('#{sid}-cpr', {{ attr: {{ width: 0 }} }}, {a:.3f});",
           f"tl.fromTo('#{sid}-cpr', {{ attr: {{ width: 0 }} }}, {{ attr: {{ width: {w_peak:.0f} }}, duration: {t_ass - a - .35:.2f}, ease: 'power1.in', immediateRender: false }}, {a + .15:.3f});",
           rev(f"#{sid}-a1", {"opacity": 0}, {"opacity": 1}, a + .3, a, .4),
           rev(f"#{sid}-a2", {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0}, t_ass - .15, a, .4),
           f"tl.fromTo('#{sid}-cpr', {{ attr: {{ width: {w_peak:.0f} }} }}, {{ attr: {{ width: {w_low:.0f} }}, duration: {t_dis - t_spec + .2:.2f}, ease: 'power2.in', immediateRender: false }}, {t_spec - .1:.3f});",
           rev(f"#{sid}-a3", {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0}, t_dis - .05, a, .45)]
    return html, "\n".join(js_)


# ═══ G · more than two decades later: the calendar runs forward ═════════════════════════════════════════════════════
def odometer(sid: str, k: str, y0: int, y1: int, x: int, y: int, size: int = 260, col: str = CREAM) -> str:
    years = list(range(y0, y1 + (1 if y1 > y0 else -1), 1 if y1 > y0 else -1))
    col_ = "".join(f'<div style="height:{size}px;line-height:{size}px">{v}</div>' for v in years)
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;height:{size}px;overflow:hidden;font:800 {size * .86:.0f}px Fraunces;color:{col};'
            f'font-variant-numeric:tabular-nums"><div id="{sid}-{k}">{col_}</div></div>'), len(years)


def ruler(sid: str, y0: int, y1: int, top: int) -> str:
    ticks = "".join(f'<div style="position:absolute;left:{(v - y0) * 90}px;top:0;width:2px;height:{40 if v % 5 == 0 else 20}px;background:{"#c9b88a" if v % 5 == 0 else "#55607a"}"></div>'
                    + (f'<div style="position:absolute;left:{(v - y0) * 90 - 40}px;top:50px;width:80px;text-align:center;font:600 26px Inter;color:{MUTED}">{v}</div>' if v % 5 == 0 else "")
                    for v in range(y0, y1 + 1))
    return f'<div id="{sid}-ru" style="position:absolute;left:960px;top:{top}px;width:{(y1 - y0) * 90}px">{ticks}</div>'


def shot_g(sid: str, a: float, b: float):
    od, n = odometer(sid, "od", 2002, 2026, 700, 300)
    html = (bg("radial-gradient(ellipse 80% 70% at 50% 45%,#1a2236 0%,#0b1019 70%,#06080d 100%)")
            + f'<div style="position:absolute;left:0;top:250px;width:1920px;text-align:center" class="kick">THE CALENDAR RUNS FORWARD</div>'
            + od + ruler(sid, 1995, 2030, 640)
            + f'<div style="position:absolute;left:958px;top:620px;width:4px;height:84px;background:{GOLD}"></div>' + grain(sid, .14))
    t = W("two", 27) - .1
    js_ = [rev(f"#{sid}-od", {"y": 0}, {"y": -(n - 1) * 260}, t, a, 1.5, "power2.inOut"),
           rev(f"#{sid}-ru", {"x": -(2002 - 1995) * 90}, {"x": -(2026 - 1995) * 90}, t, a, 1.5, "power2.inOut")]
    return html, "\n".join(js_)


# distant racks: one textured box each (a full 42U face drawn once), so an enormous hall stays affordable on a CPU
LITE_RACKS = r"""
  const faceT = tex(256, 1024, (g, w, h) => { g.fillStyle = '#15171c'; g.fillRect(0, 0, w, h);
    for (let y = 30; y < h - 40; y += 22) { g.fillStyle = (y / 22) % 7 < 1 ? '#2b2e34' : '#23262c'; g.fillRect(14, y, w - 28, 19); g.fillStyle = '#0b0c0f'; g.fillRect(40, y + 5, w - 80, 9); } });
  const faceE = tex(256, 1024, (g, w, h) => { g.fillStyle = '#000'; g.fillRect(0, 0, w, h);
    for (let y = 30; y < h - 40; y += 22) { g.fillStyle = rnd() < .85 ? '#3cff8a' : '#4aa8ff'; g.fillRect(w - 40, y + 7, 7, 5); } });
  const liteF = new THREE.MeshStandardMaterial({ map: faceT, emissiveMap: faceE, emissive: 0xffffff, emissiveIntensity: 2.0, roughness: .55, metalness: .5 });
  const liteGeo = new THREE.BoxGeometry(W + .7, 42 * U + .6, D);
  const lite = (x, z, back) => { const m = new THREE.Mesh(liteGeo, [M.panel, M.panel, M.panel, M.panel, liteF, M.panel]); m.position.set(x, H0 + 21 * U, z);
    if (back) m.rotation.y = Math.PI; m.castShadow = m.receiveShadow = true; S.add(m); };
  for (let k = 5; k <= 10; k++) { lite(-k * 6.6, 0, false); lite(-k * 6.6 - 2, -22, true); }
  for (let k = -3; k <= -1; k++) { lite(-k * 6.6, 0, false); lite(-k * 6.6 - 2, -22, true); }
  for (const [z, back] of [[-44, false], [-66, true], [-88, false], [-110, true]]) for (let k = -3; k <= 10; k++) lite(-k * 6.6 - (back ? 2 : 0), z, back);
  for (const z of [-33, -55, -77, -99]) for (let k = 0; k < 12; k++) box(S, .5, .08, 9, M.light, -k * 6.6 + 14, 26, z);
  const over = new THREE.DirectionalLight(0xd6e4ff, 0); over.position.set(-10, 70, -20); over.target.position.set(-24, 0, -60); S.add(over, over.target);
  box(S, 120, .25, 1.6, M.tray_y, -20, 22.5, -32); box(S, 120, .25, 1.6, M.tray_y, -20, 22.5, -54); box(S, 120, .25, 1.6, M.tray_y, -20, 22.5, -76);
"""


# ═══ H · another revolution, extraordinary money, AI: a data hall (EXPLAINER, 3D) + the capex forecast ══════════════
def shot_h(sid: str, a: float, b: float):
    _h, rack_js = EF.frame_ai_infra(sid, a)
    t_money, t_ai, t_con = W("extraordinary", 31), W("artificial", 34), W("constructing", 37)
    LEN = round(b - a, 3)
    rep = {
        f"const T0 = {a}, LEN = {SF.FRAME_LEN}, LBL = {json.dumps(EF.RACK_LABELS)}, U = .44;": f"const T0 = {a}, LEN = {LEN}, LBL = [], U = .44, TAI = {t_ai}, TCON = {t_con - .35:.3f};",
        "function draw(t) { const u = Math.max(0, Math.min(1, (t - T0) / LEN)), e = u * u * (3 - 2 * u);":
            "function draw(t) { const u = Math.max(0, Math.min(1, (t - T0) / (TCON - T0))), e = u * (2 - u);\n"
            "    const v = Math.max(0, Math.min(1, (t - TCON) / 2.6)), c = v * v * (3 - 2 * v);\n"
            "    const lit = Math.max(0, Math.min(1, (t - TAI + .15) / .7)), l = lit * lit * (3 - 2 * lit);\n"
            "    R.toneMappingExposure = .42 + 1.13 * l; key.intensity = 900 + 1700 * l; M.light.color.setScalar(.25 + .75 * l);",
        "T.position.z = 4.6 * Math.min(1, e * 1.25);": "T.position.z = 0;",
        "cam.position.set(13 - 1.0 * e, 17 - .4 * e, 38 - 1.8 * e); cam.lookAt(-1.2 + .2 * e, 8.7, 0);":
            "cam.position.set(22 - 9 * e + 26 * c, 11.5 + 1.5 * e + 34 * c, 40 - 9 * e + 30 * c); cam.lookAt(-14 + 5 * e - 20 * c, 8.2 - 6 * c, -4 - 38 * c); S.fog.density = .013 - .008 * c; over.intensity = 2.4 * c;",
        "  // the hero compute tray, lid off, sliding out": LITE_RACKS + "\n  // the hero compute tray, lid off, sliding out",
    }
    for k, v in rep.items():
        assert k in rack_js, k[:60]
        rack_js = rack_js.replace(k, v)
    stat = (f'<div id="{sid}-stat" style="position:absolute;left:1240px;top:220px;width:600px;padding:34px 38px;background:rgba(6,9,15,.86);border-left:6px solid {GOLD};border-radius:8px">'
            f'<div class="kick" style="font-size:22px">FORECAST · CAPITAL SPENDING</div>'
            f'<div id="{sid}-n" style="font:800 110px/1.05 Fraunces;color:{GOLD};margin-top:10px">$0.0 trillion</div>'
            f'<div style="font:600 30px/1.32 Inter;color:{CREAM};margin-top:8px">cumulative to 2030 by seven large US tech firms</div>'
            f'<div style="font:500 22px/1.4 Inter;color:#b9c2d2;margin-top:14px">{CAPEX_FIRMS} · all capital spending, not only AI · broker estimates via {ECB}</div></div>')
    title = (f'<div id="{sid}-ai" style="position:absolute;left:110px;top:640px;width:1100px">'
             f'<div style="font:800 112px/1.0 Fraunces;color:{CREAM};text-shadow:0 6px 30px rgba(0,0,0,.6)">Artificial intelligence</div></div>')
    html = (bg("#05070c") + f'<canvas id="{sid}-gl" class="full" width="1920" height="1080"></canvas>'
            + f'<svg class="full" id="{sid}-ln" viewBox="0 0 1920 1080"></svg>'
            + '<div class="full" style="background:linear-gradient(90deg,rgba(5,7,12,.35) 0%,rgba(5,7,12,0) 30%,rgba(5,7,12,0) 58%,rgba(5,7,12,.7) 100%)"></div>'
            + stat + title + grain(sid, .14)
            + EF.badge("EXPLAINER", "A generic AI data hall, not a specific site · the figure is a sourced forecast", 56, 30))
    js_ = [rack_js,
           rev(f"#{sid}-stat", {"opacity": 0, "x": 40}, {"opacity": 1, "x": 0}, t_money - .25, a, .5),
           f"tl.to('#{sid}-stat, #{sid}-ai', {{ opacity: 0, duration: .5, immediateRender: false }}, {t_con - .45:.3f});",
           count(f"{sid}-n", 0, 5.5, t_money - .1, 1.2, "'$' + v.toFixed(1) + ' trillion'"),
           rev(f"#{sid}-ai", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, t_ai - .05, a, .6)]
    return html, "\n".join(js_)


# ═══ J · semiconductor companies selling advanced processors: the accelerator (EXPLAINER, 3D) ═══════════════════════
def shot_j(sid: str, a: float, b: float):
    keep = [L for L in SF.CHIP_LABELS if L[0] in ("die", "hbm")]
    _h, chip_js = SF.frame_chip(sid, a)
    t_adv, t_proc = W("advanced", 42), W("processors", 43)
    rep = {f"const T0 = {a}, LEN = {SF.FRAME_LEN}, LBL = {json.dumps(SF.CHIP_LABELS)};":
           f"const T0 = {a}, LEN = {round(b - a, 3)}, LBL = {json.dumps(keep)}, SHOW = [{t_adv - .1:.3f}, {t_proc + .2:.3f}];",
           "const show = Math.max(0, Math.min(1, (t - T0 - .25 - i * .22) / .45));": "const show = Math.max(0, Math.min(1, (t - SHOW[i]) / .45));",
           "const lift = .35 * Math.min(1, u * 1.6);": "const lift = 1.1 * Math.min(1, Math.max(0, (t - T0 - .6) / 1.6));"}
    for k, v in rep.items():
        assert k in chip_js, k[:60]
        chip_js = chip_js.replace(k, v)
    labels = "".join(f'<div class="cl" id="{sid}-l-{i}" style="{"right" if side == "R" else "left"}:0;opacity:0"><b>{t}</b><span>{s}</span></div>'
                     for i, (_, _a, t, s, side) in enumerate(keep))
    html = (bg("radial-gradient(ellipse 80% 70% at 50% 45%,#1d2433 0%,#0b0e15 70%,#06070b 100%)")
            + f'<canvas id="{sid}-gl" class="full" width="1920" height="1080"></canvas><svg class="full" id="{sid}-ln" viewBox="0 0 1920 1080"></svg>{labels}'
            + grain(sid, .2) + EF.badge("EXPLAINER", "Inside an AI accelerator · generic design, not a specific product", 56, 30))
    return html, chip_js


# ═══ K · investors betting on a future where AI transforms nearly every industry (RECREATION + EXPECTATION) ═════════
INDUSTRIES = ["Health care", "Finance", "Manufacturing", "Transport", "Retail", "Energy", "Media", "Education", "Law", "Farming"]


def shot_k(sid: str, a: float, b: float):
    phone = (f'<div id="{sid}-ph" style="position:absolute;left:150px;top:150px;width:430px;height:860px;border-radius:58px;background:#0b0d12;transform:scale(.84);transform-origin:50% 0;'
             f'box-shadow:0 0 0 3px #3a3f4a,0 40px 80px rgba(0,0,0,.6);padding:22px">'
             f'<div style="width:100%;height:100%;border-radius:40px;background:#f6f7f9;overflow:hidden;font-family:Inter;color:#14171f;position:relative">'
             f'<div style="display:flex;justify-content:space-between;padding:18px 26px 6px;font:600 18px Inter"><span>9:41</span><span>5G ▮▮▮</span></div>'
             f'<div style="padding:10px 26px;font:700 18px Inter;letter-spacing:.14em;color:#6a7080">NORTHPINE INVEST</div>'
             f'<div style="padding:6px 26px;font:800 34px/1.15 Inter">Horizon AI<br>Leaders Fund</div>'
             f'<div style="padding:2px 26px;font:500 18px Inter;color:#6a7080">fictional fund · illustrative app</div>'
             f'<svg width="386" height="170" viewBox="0 0 386 170" style="margin:16px 0 0"><path d="M0,150 C60,140 90,120 130,118 S200,90 240,70 S320,30 386,14" fill="none" stroke="#1e9e62" stroke-width="5"/></svg>'
             f'<div style="margin:16px 26px;padding:16px 18px;border-radius:16px;background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.08);font:500 20px/1.7 Inter">'
             f'<div style="display:flex;justify-content:space-between"><span>Order</span><b>Buy</b></div>'
             f'<div style="display:flex;justify-content:space-between"><span>Amount</span><b>$5,000.00</b></div>'
             f'<div style="display:flex;justify-content:space-between"><span>Type</span><b>Market</b></div></div>'
             f'<div id="{sid}-btn" style="margin:12px 26px;height:74px;border-radius:37px;background:#1e9e62;color:#fff;font:700 26px/74px Inter;text-align:center">Confirm order</div>'
             f'<div id="{sid}-ok" style="position:absolute;left:0;right:0;bottom:0;height:300px;background:#14171f;color:#fff;text-align:center;padding-top:60px;font:700 30px Inter;transform:translateY(300px)">'
             f'<div style="font:800 64px Inter;color:#3fe08a">&#10003;</div>Order placed</div></div></div>')
    right = (f'<div style="position:absolute;left:700px;top:150px;width:1120px">'
             f'<div id="{sid}-hd"><div class="kick">THE BET</div><div class="ttl" style="font-size:60px">AI transforms nearly every industry</div>'
             f'<div style="margin-top:14px;display:inline-block;font:700 22px Inter;letter-spacing:.12em;color:#0b0e15;background:{GOLD};padding:6px 14px;border-radius:5px">AN EXPECTATION, NOT A RESULT</div></div></div>')
    t_bet, t_fut, t_int, t_every = W("betting", 46), W("future", 46), W("transform", 48), W("every", 50)
    ind_html, ind_js = MO.industries(sid, a, b, t_fut + .3, t_int - .15, t_every + .1, left=700, top=410)
    html = (bg("radial-gradient(ellipse 80% 80% at 60% 40%,#1a2338 0%,#0b1019 70%,#06080d 100%)") + phone + right + ind_html + grain(sid, .12)
            + EF.badge("RECREATION", "Fictional app and fund · illustrations of what investors expect, not results", 56, 30))
    js_ = [rev(f"#{sid}-ph", {"y": 60, "opacity": 0}, {"y": 0, "opacity": 1}, a + .1, a, .5),
           rev(f"#{sid}-btn", {"scale": 1}, {"scale": .94}, t_bet - .1, a, .12),
           rev(f"#{sid}-ok", {"y": 0}, {"y": -300}, t_bet + .1, a, .4, "power3.out"),
           rev(f"#{sid}-hd", {"opacity": 0, "x": 30}, {"opacity": 1, "x": 0}, t_fut - .1, a, .45)] + ind_js
    return html, "\n".join(js_)


# ═══ L · beneath the boom, an uncomfortable question: chips' life vs the accounting life (DATA, ECB) ═════════════════
def shot_l(sid: str, a: float, b: float):
    top = (f'<div style="position:absolute;left:0;top:250px;width:1920px;text-align:center">'
           f'<div class="kick">THE BOOM · FORECAST CAPITAL SPENDING TO 2030</div>'
           f'<div style="font:800 170px/1.05 Fraunces;color:{GOLD}">$5.5 trillion</div>'
           f'<div style="font:500 26px Inter;color:#b9c2d2">all capital spending by seven large US tech firms, not only AI · {ECB}</div></div>'
           f'<div style="position:absolute;left:160px;top:680px;width:1600px;height:3px;background:linear-gradient(90deg,transparent,#c9b88a,transparent)"></div>'
           f'<div style="position:absolute;left:0;top:700px;width:1920px;text-align:center;font:700 24px Inter;letter-spacing:.3em;color:#8d97ab">BENEATH IT</div>')
    yr, X0 = 170, 260   # px per year; the timeline's year 0
    t_ben, t_unc = W("beneath", 52), W("uncomfortable", 55)
    T0, DUR = W("investment", 53) + .2, 2.7      # the six-year accounting clock: year 0 → 6
    ty = lambda y: T0 + y / 6 * DUR

    def chip(k, x, label):
        dots = "".join(f'<circle id="{sid}-d{k}{m}" cx="80" cy="66" r="6" fill="{GOLD}" opacity="0"/>' for m in range(3))
        return (f'<div id="{sid}-c{k}" style="position:absolute;left:{x}px;top:830px;width:320px;text-align:center">'
                f'<svg width="220" height="234" viewBox="0 0 160 170" style="display:block;width:220px;height:234px;margin:0 auto;overflow:visible">'
                f'<g id="{sid}-dt{k}">{dots}</g>'
                f'<rect x="10" y="60" width="140" height="100" rx="8" fill="#1d5a3a" stroke="#2e7a52" stroke-width="3"/>'
                f'<rect x="30" y="76" width="100" height="68" rx="4" fill="#2a2f3a"/>'
                f'<rect id="{sid}-g{k}" x="44" y="88" width="72" height="44" rx="3" fill="{GOLD}"/>'
                + (f'<circle id="{sid}-led" cx="140" cy="70" r="6" fill="#3fe08a"/>' if k == 0 else "")
                + f'</svg><div style="font:700 28px Inter;color:{CREAM};margin-top:6px;white-space:nowrap">{label}</div></div>')

    lower = (chip(0, 220, "a chip bought today") + chip(1, 600, "a newer chip") + chip(2, 980, "newer still")
             + f'<div id="{sid}-s0" style="position:absolute;left:180px;top:1114px;width:400px;text-align:center;font:700 24px Inter;color:{GOLD}">state of the art</div>'
             + f'<div id="{sid}-s1" style="position:absolute;left:180px;top:1114px;width:400px;text-align:center;font:700 24px Inter;color:{CORAL};opacity:0">outpaced, but still running</div>'
             + f'<div id="{sid}-yr" style="position:absolute;left:{X0 - 60}px;top:1188px;width:120px;text-align:center;font:800 28px Inter;color:{CREAM}">Year 0</div>'
             + f'<div style="position:absolute;left:{X0}px;top:1230px;font:700 26px Inter;color:{CORAL}">Economic usefulness: about 1–3 years '
               f'<span style="font:500 22px Inter;color:#c9a99f">· market estimate cited by the ECB</span></div>'
             + f'<div id="{sid}-eb" style="position:absolute;left:{X0}px;top:1274px;width:0;height:54px;overflow:hidden;border-radius:4px"><div style="width:{6 * yr}px;height:54px;'
               f'background:linear-gradient(90deg,{CORAL} 0px,{CORAL} {yr}px,rgba(255,122,92,.22) {3 * yr}px,rgba(255,122,92,.07) {6 * yr}px)"></div></div>'
             + f'<div id="{sid}-gap" style="position:absolute;left:{X0 + 3 * yr}px;top:1274px;width:{3 * yr}px;height:54px;border:3px dashed {CORAL};border-radius:4px;'
               f'box-sizing:border-box;font:700 23px/48px Inter;color:#ffd2c6;text-align:center">its edge is gone · its cost is still on the books</div>'
             + f'<div style="position:absolute;left:{X0}px;top:1346px;font:700 26px Inter;color:#9fd8f8">Accounting life: 6 years '
               f'<span style="font:500 22px Inter;color:#9aa4b8">· servers\' depreciation at most hyperscalers, up from 3 in 2020</span></div>'
             + f'<div id="{sid}-ab" style="position:absolute;left:{X0}px;top:1390px;width:0;height:54px;border-radius:4px;background:#7fc8f0"></div>'
             + "".join(f'<div style="position:absolute;left:{X0 + i * yr}px;top:1452px;width:2px;height:14px;background:#55607a"></div>'
                       f'<div style="position:absolute;left:{X0 + i * yr - 20}px;top:1470px;width:40px;text-align:center;font:600 24px Inter;color:{MUTED}">{i}</div>' for i in range(7))
             + f'<div style="position:absolute;left:{X0 + 6 * yr + 30}px;top:1470px;font:500 22px Inter;color:{MUTED}">years</div>'
             + f'<div id="{sid}-ph" style="position:absolute;left:{X0 - 1}px;top:1226px;width:3px;height:236px;background:{CREAM}"></div>'
             + f'<div id="{sid}-pl" style="position:absolute;left:180px;top:1148px;width:400px;text-align:center;font:600 22px Inter;color:#8fe8b0;opacity:0">● powered on: physically still works</div>')
    html = (bg("linear-gradient(180deg,#0b1220 0%,#0a0f19 50%,#06080d 100%)")
            + f'<div id="{sid}-cam" class="full" style="height:2200px">{top}{lower}</div>' + grain(sid, .12)
            + EF.badge("DATA", f"{ECB} · the $5.5T is a forecast · the chips are illustrative", 56, 30))
    js_ = [rev(f"#{sid}-cam", {"y": 0}, {"y": -760}, t_ben - .05, a, 1.6, "power2.inOut"),
           # the clock: playhead, year counter, both lives filling as the years pass
           rev(f"#{sid}-ph, #{sid}-yr", {"x": 0}, {"x": 6 * yr}, T0, a, DUR, "none"),
           count(f"{sid}-yr", 0, 6.0, T0, DUR, "'Year ' + Math.min(6, Math.floor(v + .001))").replace("ease: 'power2.inOut'", "ease: 'none'"),
           rev(f"#{sid}-eb, #{sid}-ab", {"width": 0}, {"width": 6 * yr}, T0, a, DUR, "none"),
           # the chip at work: output rising from its die, fading as newer chips arrive
           *[MO.loop(f"#{sid}-d0{m}", {"y": 0, "opacity": .95}, {"y": -64, "opacity": 0}, T0 - .9 + m * .23, b, .7, ease="power1.out") for m in range(3)],
           rev(f"#{sid}-dt0", {"opacity": 1}, {"opacity": .15}, ty(1), a, ty(3.2) - ty(1), "power1.in"),
           rev(f"#{sid}-g0", {"fill": GOLD, "opacity": 1}, {"fill": "#6a6250", "opacity": .55}, ty(1), a, ty(3.2) - ty(1), "power1.in"),
           rev(f"#{sid}-c1", {"opacity": 0, "x": 160}, {"opacity": 1, "x": 0}, ty(1.4), a, .45, "power3.out"),
           rev(f"#{sid}-c2", {"opacity": 0, "x": 160}, {"opacity": 1, "x": 0}, ty(2.8), a, .45, "power3.out"),
           *[MO.loop(f"#{sid}-d1{m}", {"y": 0, "opacity": .95}, {"y": -64, "opacity": 0}, ty(1.4) + .2 + m * .2, b, .6, ease="power1.out") for m in range(3)],
           *[MO.loop(f"#{sid}-d2{m}", {"y": 0, "opacity": .95}, {"y": -64, "opacity": 0}, ty(2.8) + .2 + m * .17, b, .5, ease="power1.out") for m in range(3)],
           rev(f"#{sid}-s0", {"opacity": 1}, {"opacity": 0}, ty(2.6), a, .3),
           rev(f"#{sid}-s1", {"opacity": 0}, {"opacity": 1}, ty(2.6) + .2, a, .3),
           # past year 3: the gap between the two lives, and the chip still powered on
           rev(f"#{sid}-gap", {"opacity": 0}, {"opacity": 1}, max(ty(3.3), t_unc - .1), a, .35),
           rev(f"#{sid}-pl", {"opacity": 0}, {"opacity": 1}, t_unc + .3, a, .3),
           MO.loop(f"#{sid}-led", {"opacity": 1}, {"opacity": .35}, T0, b, .5, True, "sine.inOut")]
    return html, "\n".join(js_)


# ═══ M · building the next revolution, or repeating the most expensive mistake? ═════════════════════════════════════
def shot_m(sid: str, a: float, b: float):
    S = [(t, v) for t, v in EF.nasdaq_daily() if date(1998, 1, 1) <= t <= date(2002, 10, 9)]
    x0, x1 = S[0][0].toordinal(), S[-1][0].toordinal()
    d = "M" + " L".join(f"{(t.toordinal() - x0) / (x1 - x0) * 700:.1f},{380 - v / 5500 * 380:.1f}" for t, v in S[::3] + [S[-1]])
    t_bld, t_rep, t_exp = W("building", 58), W("repeating", 62), W("expensive", 63)
    camp_svg, camp_js = MO.campus(sid, a, b, t_bld)
    left = (f'<div id="{sid}-L" style="position:absolute;left:0;top:0;width:960px;height:1080px;background:linear-gradient(160deg,#10243a,#081321);overflow:hidden">'
            f'<div id="{sid}-sc" style="position:absolute;left:480px;top:0;width:960px;height:1080px"><div id="{sid}-cw" style="position:absolute;left:0;top:0;width:960px;height:700px">{camp_svg}</div>'
            f'<div style="position:absolute;left:110px;top:700px;width:760px"><div class="kick" style="color:#9fd0ff">2026 · AN AI CAMPUS (ILLUSTRATIVE)</div>'
            f'<div class="ttl" style="font-size:56px">Building the next great economic revolution?</div></div></div></div>')
    right = (f'<div id="{sid}-R" style="position:absolute;left:960px;top:0;width:960px;height:1080px;background:linear-gradient(200deg,#2a1414,#120909);overflow:hidden">'
             f'<svg width="760" height="420" viewBox="0 0 700 380" style="position:absolute;left:110px;top:220px;overflow:visible">'
             f'<path id="{sid}-nl" d="{d}" pathLength="1" fill="none" stroke="{CORAL}" stroke-width="5" stroke-dasharray="1 1" stroke-dashoffset="1"/></svg>'
             f'<div id="{sid}-pct" style="position:absolute;left:560px;top:180px;font:800 92px Fraunces;color:{CORAL}">{FALL:.1f}%</div>'
             f'<div style="position:absolute;left:560px;top:290px;font:500 22px Inter;color:#d8c0b8">Nasdaq, 10 Mar 2000 → 9 Oct 2002</div>'
             f'<div style="position:absolute;left:110px;top:700px;width:760px"><div class="kick" style="color:{CORAL}">2000</div>'
             f'<div class="ttl" style="font-size:56px">…or repeating one of the most expensive financial mistakes?</div></div></div>')
    html = (bg("#06080d") + left + right + f'<div id="{sid}-bar" style="position:absolute;left:958px;top:0;width:4px;height:1080px;background:{CREAM}"></div>'
            + grain(sid, .12) + EF.badge("DATA", "Nasdaq daily closes · the campus is illustrative", 56, 30))
    js_ = camp_js + [rev(f"#{sid}-L", {"width": 1920}, {"width": 1920}, a, a, .01),
           rev(f"#{sid}-R, #{sid}-bar", {"opacity": 0, "x": 300}, {"opacity": 0, "x": 300}, a, a, .01),
           f"tl.fromTo('#{sid}-sc', {{ x: 0 }}, {{ x: -480, duration: .6, ease: 'power3.inOut', immediateRender: false }}, {t_rep - .35:.3f});",
           f"tl.set('#{sid}-cw', {{ scale: 1.25, y: -95, transformOrigin: '52% 10%' }}, {a:.3f});",
           f"tl.fromTo('#{sid}-cw', {{ scale: 1.25, y: -95, transformOrigin: '52% 10%' }}, {{ scale: .96, y: 10, transformOrigin: '52% 10%', duration: .6, ease: 'power3.inOut', immediateRender: false }}, {t_rep - .35:.3f});",
           f"tl.fromTo('#{sid}-L', {{ width: 1920 }}, {{ width: 960, duration: .6, ease: 'power3.inOut', immediateRender: false }}, {t_rep - .35:.3f});",
           f"tl.fromTo('#{sid}-R, #{sid}-bar', {{ opacity: 0, x: 300 }}, {{ opacity: 1, x: 0, duration: .6, ease: 'power3.out', immediateRender: false }}, {t_rep - .35:.3f});",
           rev(f"#{sid}-nl", {"strokeDashoffset": 1}, {"strokeDashoffset": 0}, t_rep + .1, a, 1.2, "power1.in"),
           rev(f"#{sid}-pct", {"opacity": 0, "scale": .8}, {"opacity": 1, "scale": 1}, t_exp, a, .4, "back.out(2)")]
    return html, "\n".join(js_)


# ═══ N · back to a time when the internet was still new: the calendar runs back; a 1995 dial-up (RECREATION) ═══════
def shot_n(sid: str, a: float, b: float):
    od, n = odometer(sid, "od", 2026, 1995, 700, 260, 230)
    dlg = (f'<div id="{sid}-dlg" style="position:absolute;left:510px;top:300px;width:900px;zoom:1.0;background:#c0c0c0;border:3px outset #f0f0f0;'
           f'box-shadow:4px 4px 0 #000;font-family:\'Liberation Sans\',Arial,sans-serif;color:#000">'
           f'<div style="height:34px;background:linear-gradient(90deg,#000080,#1084d0);color:#fff;font:bold 20px/34px \'Liberation Sans\';padding:0 10px">Connecting to LedgerNet</div>'
           f'<div style="display:flex;gap:28px;padding:30px 34px">'
           f'<svg width="120" height="110" viewBox="0 0 120 110"><rect x="8" y="10" width="78" height="58" fill="#d0d0d0" stroke="#000" stroke-width="3"/><rect x="16" y="18" width="62" height="42" fill="#0a5a8a"/>'
           f'<rect x="30" y="72" width="34" height="10" fill="#a0a0a0" stroke="#000" stroke-width="2"/><path d="M88 40 Q104 40 104 60 V96" stroke="#000" stroke-width="3" fill="none"/><rect x="92" y="94" width="24" height="12" fill="#e0c040" stroke="#000" stroke-width="2"/></svg>'
           f'<div style="font:24px/1.6 \'Liberation Sans\'"><div>Status: <b id="{sid}-st">Dialing...</b></div><div>Number: 555-0142</div>'
           f'<div style="margin-top:12px;height:26px;width:520px;border:2px inset #fff;background:#fff;position:relative"><div id="{sid}-pg" style="position:absolute;left:2px;top:2px;bottom:2px;width:0;background:#000080"></div></div></div></div>'
           f'<div style="text-align:right;padding:0 34px 24px"><span style="display:inline-block;border:2px outset #fff;padding:6px 26px;font:20px \'Liberation Sans\'">Cancel</span></div>'
           + EF.stamp("RECREATION", 700, 44, 0, 16) + '</div>')
    note = (f'<div id="{sid}-wb" style="position:absolute;left:360px;top:740px;width:1200px;text-align:center;font:600 40px Inter;color:{CREAM}">'
            f'1995: <b style="color:{GOLD}">{WB[1995]:.0f}%</b> of Americans used the internet <span style="font:500 22px Inter;color:#9aa4b8">· World Bank</span></div>')
    html = (bg("radial-gradient(ellipse 80% 70% at 50% 45%,#1a2236 0%,#0b1019 70%,#06080d 100%)")
            + f'<div id="{sid}-cal">' + f'<div style="position:absolute;left:0;top:200px;width:1920px;text-align:center" class="kick">BACK TO THE BEGINNING</div>'
            + od + ruler(sid, 1990, 2030, 560) + f'<div style="position:absolute;left:958px;top:540px;width:4px;height:84px;background:{GOLD}"></div></div>'
            + '<div id="' + sid + '-win" class="full" style="background:#008080">' + dlg + note + '</div>'
            + grain(sid, .12) + EF.badge("RECREATION", "A recreated 1990s dial-up connection · fictional provider", 56, 30))
    t_tr, t_time, t_new = W("travel", 68), W("time", 69), W("new", 71)
    js_ = [rev(f"#{sid}-od", {"y": 0}, {"y": -(n - 1) * 230}, t_tr - .3, a, 1.0, "power2.inOut"),
           rev(f"#{sid}-ru", {"x": -(2026 - 1990) * 90}, {"x": -(1995 - 1990) * 90}, t_tr - .3, a, 1.0, "power2.inOut"),
           rev(f"#{sid}-win", {"opacity": 0}, {"opacity": 1}, t_time + .25, a, .35),
           rev(f"#{sid}-pg", {"width": 0}, {"width": 512}, t_time, a, 2.2, "steps(12)"),
           f"tl.set('#{sid}-st', {{ textContent: 'Dialing...' }}, {a:.3f}); tl.set('#{sid}-st', {{ textContent: 'Verifying user name and password...' }}, {t_time + .8:.3f});",
           f"tl.set('#{sid}-st', {{ textContent: 'Connected at 28,800 bps' }}, {t_new - .1:.3f});",
           rev(f"#{sid}-wb", {"opacity": 0}, {"opacity": 1}, t_new - .1, a, .4)]
    return html, "\n".join(js_)


SHOTS = [("s01a", shot_a, A0, B0), ("s01b", shot_b, B0, C0), ("s01c", shot_c, C0, D0), ("s01d", shot_d, D0, F0), ("s01f", shot_f, F0, G0),
         ("s02a", shot_g, G0, H0), ("s02b", shot_h, H0, J0), ("s02d", shot_j, J0, K0), ("s02e", shot_k, K0, L0),
         ("s02f", shot_l, L0, M0), ("s02g", shot_m, M0, N0), ("s02h", shot_n, N0, END)]
GATES = {"s02b": "rack", "s02d": "chip"}

CSS = EF.CSS + """
.kick{font:700 24px Inter;letter-spacing:.24em;color:#e8b64c}
.ttl{font:800 64px/1.06 Fraunces;color:#f3ead8;margin-top:10px}
.srcl{position:absolute;font:500 22px Inter;color:#8d97ab}
.ax{font:500 26px Inter;fill:#8d97ab}
.num{position:absolute}.num b{display:block;font:800 104px/1 Fraunces}.num span{display:block;font:600 28px Inter;color:#b9c2d2;margin-top:6px}
.bpl{font:700 20px Inter;letter-spacing:.14em;fill:#bfe0ff}
.ind{height:118px;border:3px solid #2a3346;border-radius:10px;background:rgba(232,182,76,.06);display:flex;align-items:center;justify-content:center;text-align:center}
.ind span{font:700 26px/1.2 Inter;color:#f3ead8}
.cl{position:absolute;width:400px;padding:16px 22px;background:rgba(10,13,20,.82);border-left:5px solid #f3c96a;border-radius:6px;color:#f6efe0;box-shadow:0 8px 24px rgba(0,0,0,.45)}
.cl b{display:block;font:800 34px Fraunces;line-height:1.1}.cl span{display:block;font:500 22px Inter;color:#cfc8b8;margin-top:6px;line-height:1.3}
"""


def build():
    """[(id, start, end, html, js)] — one top-level clip per shot."""
    out = []
    for sid, fn, a, b in SHOTS:
        html, js_ = fn(sid, a, b)
        out.append((sid, a, b, f'<div class="shot" id="{sid}">{html}</div>', js_))
    return out
