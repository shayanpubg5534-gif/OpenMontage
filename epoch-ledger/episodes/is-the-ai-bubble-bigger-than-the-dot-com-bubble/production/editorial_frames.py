"""Mixed-media editorial style frames (direction v2, 2026-12): period UI, editorial composition, data, documents, hardware.

Five validation frames in the language the user asked for: period-accurate interface recreations and editorial
compositions in HyperFrames HTML/CSS/SVG, a sourced financial chart, layered documents that separate recreated
material from authentic evidence, and detailed procedural Three.js hardware. The processor frame (styleframes.frame_chip)
is kept unchanged as frame 6.

Evidence labelling (on screen, every frame):
  DATA        a chart or figure drawn from a cited dataset (source line on screen)
  SOURCE      an authentic document, quoted verbatim, with its citation
  RECREATION  a recreated interface or document: fictional brokerage, account, newspaper masthead and companies
  EXPLAINER   a generic technical model, not a specific product

Every number shown comes from fact_check.md / data/: Nasdaq Composite daily closes (Nasdaq), World Bank internet use,
Federal Reserve Z.1 corporate equities, Lucent Annual Report 2002 (SEC EDGAR), ECB Financial Stability Review Nov 2026.
Original implementation.
"""
from __future__ import annotations

import csv
import json
from datetime import date
from pathlib import Path

import common as C
import editorial as E
from styleframes import FRAME_LEN, drift, layer

DATA = Path(__file__).resolve().parents[1] / "data"
NAVY, GOLD, CREAM, RED, GREEN = "#0e1626", "#e8b64c", "#f3ead8", "#d8432f", "#2f9a62"


def badge(kind: str, text: str, x=56, y=44, dark=True) -> str:
    col = {"DATA": "#1f7a78", "SOURCE": "#2f7a4a", "RECREATION": C.ILLUS, "EXPLAINER": "#1f7a78", "FORECAST": "#8a6418"}[kind]
    return (f'<div class="etag" style="left:{x}px;top:{y}px"><b style="background:{col}">{kind}</b><span>{text}</span></div>')


def stamp(kind: str, x, y, rot=0, size=22) -> str:
    """a small evidence label printed on a layer (moves with it)"""
    col = {"RECREATION": C.ILLUS, "SOURCE": "#2f7a4a", "DATA": "#1f7a78"}[kind]
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg);font:700 {size}px Inter;letter-spacing:.09em;'
            f'color:#fff;background:{col};padding:6px 12px;border-radius:5px;box-shadow:0 3px 10px rgba(0,0,0,.35)">{kind}</div>')


def nasdaq_daily():
    with open(DATA / "nasdaq_composite_daily_1994-12_2004-01.csv") as fh:
        return [(date.fromisoformat(r["date"]), float(r["close"])) for r in csv.DictReader(fh)]


def close_on(d: str) -> float:
    k = date.fromisoformat(d)
    return next(v for t, v in nasdaq_daily() if t == k)


def grain(sid, op=.25) -> str:
    return layer(sid, "grain", E.grain_overlay(sid, op)) + f'<svg width="0" height="0" style="position:absolute"><defs>{E.defs_common(sid)}</defs></svg>'


# ═══ 1 · a 1999 online brokerage, in a Navigator-style browser (RECREATION) ═══════════════════════════════════════════
# Built as the period page would have been: tables, bevelled buttons, Times/Arial/Verdana metrics (Liberation and
# DejaVu are metric-compatible), web-safe colours, a 800x600-era layout. Shown at 1.7x so it reads on a phone.
HOLDINGS = [  # fictional companies and tickers (no real security is shown with invented numbers)
    ("NVTG", "NetVantage Inc.", 600, 87.75, 4.50, 12.10),
    ("FSPN", "FiberSpan Networks", 900, 61.25, 3.875, 9.40),
    ("EGRO", "e-Grocer Direct", 1500, 24.625, 1.25, 11.00),
    ("PTPL", "PetPlanet.com", 2000, 14.375, -0.50, 11.00),
    ("CLKW", "ClickWave Media", 1100, 112.50, 7.25, 18.25),
]


def _frac(v: float) -> str:
    """1999 quotes were still in fractions (decimalisation finished in 2001)"""
    w, f = int(abs(v)), abs(v) - int(abs(v))
    n = round(f * 16)
    fr = {0: "", 2: " 1/8", 4: " 1/4", 6: " 3/8", 8: " 1/2", 10: " 5/8", 12: " 3/4", 14: " 7/8"}.get(n, f" {n}/16")
    return ("-" if v < 0 else "") + f"{w}{fr}"


def _btn(label, icon, w=58) -> str:
    return (f'<div class="nb" style="width:{w}px"><svg width="26" height="22" viewBox="0 0 26 22">{icon}</svg><span>{label}</span></div>')


ICONS = {
    "Back": '<path d="M3 11 L13 3 V8 H23 V14 H13 V19 Z" fill="#3a6ea5" stroke="#102a4a"/>',
    "Forward": '<path d="M23 11 L13 3 V8 H3 V14 H13 V19 Z" fill="#9aa8b8" stroke="#56606c"/>',
    "Reload": '<path d="M13 3 A8 8 0 1 0 21 11" fill="none" stroke="#3a7a3a" stroke-width="3"/><path d="M17 1 L23 5 L17 9 Z" fill="#3a7a3a"/>',
    "Home": '<path d="M3 12 L13 3 L23 12 H20 V20 H6 V12 Z" fill="#c8a040" stroke="#5a4010"/><rect x="11" y="14" width="4" height="6" fill="#5a4010"/>',
    "Search": '<circle cx="11" cy="9" r="6" fill="#bfe0ff" stroke="#1a3a6a" stroke-width="2"/><path d="M15 13 L22 20" stroke="#1a3a6a" stroke-width="3"/>',
    "Print": '<rect x="5" y="2" width="16" height="7" fill="#fff" stroke="#333"/><rect x="2" y="9" width="22" height="8" fill="#9a9a9a" stroke="#333"/><rect x="6" y="14" width="14" height="7" fill="#fff" stroke="#333"/>',
    "Security": '<rect x="6" y="10" width="14" height="10" fill="#d8b040" stroke="#5a4010"/><path d="M9 10 V7 A4 4 0 0 1 17 7 V10" fill="none" stroke="#5a4010" stroke-width="2"/>',
    "Stop": '<polygon points="8,1 18,1 25,8 25,15 18,21 8,21 1,15 1,8" fill="#c82020" stroke="#600"/><rect x="7" y="9" width="12" height="4" fill="#fff"/>',
}


def _page() -> str:
    rows, total, day = [], 0.0, 0.0
    for i, (tk, name, q, last, ch, cost) in enumerate(HOLDINGS):
        mv = q * last; total += mv; day += q * ch; g = (last / cost - 1) * 100
        col = "#007a00" if ch >= 0 else "#cc0000"
        rows.append(f'<tr style="background:{"#ffffff" if i % 2 else "#eef3fb"}"><td><a>{tk}</a></td><td>{name}</td><td align="right">{q:,}</td>'
                    f'<td align="right">{_frac(last)}</td><td align="right" style="color:{col}">{"+" if ch >= 0 else ""}{_frac(ch)}</td>'
                    f'<td align="right">${mv:,.2f}</td><td align="right" style="color:#007a00"><b>+{g:,.0f}%</b></td></tr>')
    cash = 14_212.50; total += cash
    nq, prev = close_on("1999-12-31"), close_on("1999-12-30"); y0 = close_on("1998-12-31")
    nav = "".join(f'<div class="nv{" on" if k == "Portfolio" else ""}">{k}</div>' for k in ("Portfolio", "Trade", "Quotes", "Research", "IPO Center", "Account", "Help"))
    ipos = "".join(f'<tr><td><a>{n}</a></td><td align="right">{d}</td><td align="right">{p}</td></tr>' for n, d, p in (
        ("SkyLattice.com", "01/06/00", "$14-16"), ("UrbanCart Inc.", "01/11/00", "$11-13"), ("Voxio Networks", "01/19/00", "$18-20")))
    return f"""
<div class="pg">
 <div class="bnr"><div class="logo"><i>LedgerLine</i><span>ONLINE TRADING</span></div>
  <div class="bnrr">Trades only <b>$8.95</b><br><small>Market orders up to 5,000 shares</small></div></div>
 <div class="mk"><b>MARKETS AT THE CLOSE</b> &nbsp; NASDAQ Composite <b>{nq:,.2f}</b> <span style="color:#7dff7d">&#9650; +{nq - prev:,.2f}</span>
  &nbsp;|&nbsp; 1999: <span style="color:#7dff7d"><b>+{(nq / y0 - 1) * 100:.1f}%</b></span> &nbsp;|&nbsp; Friday, December 31, 1999</div>
 <table class="lay" cellspacing="0"><tr>
  <td class="lnav">{nav}<div class="hits">Visitors since 1997<br><span>0 0 4 8 1 9 2 7</span></div></td>
  <td class="main">
   <div class="h1">Portfolio Summary</div>
   <div class="sub">Account 4471-2290 &nbsp;&middot;&nbsp; Cash &amp; Margin &nbsp;&middot;&nbsp; Prices as of 4:02 PM ET</div>
   <table class="tot"><tr><td>Total Account Value</td><td class="big">${total:,.2f}</td></tr>
    <tr><td>Today's Change</td><td style="color:#007a00"><b>+${day:,.2f}</b></td></tr></table>
   <table class="hd" cellspacing="0"><tr><th>Symbol</th><th>Description</th><th>Qty</th><th>Last</th><th>Change</th><th>Market Value</th><th>Gain</th></tr>{''.join(rows)}
    <tr style="background:#eef3fb"><td></td><td>Cash &amp; Money Market</td><td></td><td></td><td></td><td align="right">${cash:,.2f}</td><td></td></tr></table>
  </td>
  <td class="rcol">
   <div class="box"><div class="bh">QUICK TRADE</div>
    <div class="fr"><label>Action</label><div class="sel">Buy &#9660;</div></div>
    <div class="fr"><label>Quantity</label><div class="inp">200</div></div>
    <div class="fr"><label>Symbol</label><div class="inp" id="SYM">CLKW</div></div>
    <div class="fr"><label>Price</label><div class="sel">Market &#9660;</div></div>
    <div class="go" id="GO">Place Order</div></div>
   <div class="box"><div class="bh">IPO CENTER &middot; UPCOMING</div><table class="ipo">{ipos}</table></div>
  </td></tr></table>
 <div class="ft">Best viewed with Navigator 4.0 or higher at 800 x 600 &nbsp;|&nbsp; Member NASD/SIPC &nbsp;|&nbsp; &copy; 1999 LedgerLine</div>
</div>"""


UI_CSS = """
.ui{position:absolute;left:68px;top:66px;width:1130px;height:636px;zoom:1.5;box-shadow:0 0 0 2px #1a1a1a;background:#008080;font-family:'Liberation Sans',Arial,sans-serif;color:#000}
.win{position:absolute;left:4px;top:3px;width:1120px;height:600px;background:#c0c0c0;border:2px outset #e8e8e8;box-shadow:1px 1px 0 #000}
.tb{height:20px;background:linear-gradient(90deg,#000080,#1084d0);color:#fff;font:bold 12px 'Liberation Sans';display:flex;align-items:center;padding:0 4px;gap:6px}
.tb .wb{margin-left:auto;display:flex;gap:2px}.tb .wb i{width:16px;height:14px;background:#c0c0c0;border:1px outset #fff;color:#000;font:bold 10px/12px 'Liberation Sans';text-align:center;font-style:normal}
.mn{height:19px;font:12px 'Liberation Sans';display:flex;gap:14px;padding:2px 8px;border-bottom:1px solid #808080}
.nbar{height:46px;display:flex;gap:2px;padding:3px 6px;border-bottom:1px solid #808080;border-top:1px solid #fff;align-items:center}
.nb{height:40px;display:flex;flex-direction:column;align-items:center;justify-content:center;font:11px 'Liberation Sans';border:1px solid transparent}
.nb:first-child{border:1px outset #fff}
.thr{margin-left:auto;width:42px;height:40px;background:radial-gradient(circle at 40% 35%,#4a7ad8,#0a1a5a 70%);border:2px inset #fff;position:relative;overflow:hidden}
.thr:after{content:'';position:absolute;left:8px;top:24px;width:24px;height:3px;background:linear-gradient(90deg,transparent,#fff);transform:rotate(-30deg);box-shadow:0 0 6px #fff}
.loc{height:24px;display:flex;align-items:center;gap:6px;padding:0 6px;font:12px 'Liberation Sans';border-bottom:1px solid #808080}
.loc .bm{border:1px outset #fff;padding:1px 6px;display:flex;gap:4px;align-items:center}
.loc .url{flex:1;background:#fff;border:2px inset #d0d0d0;height:16px;font:12px 'Liberation Sans';padding:0 4px;line-height:16px}
.vp{position:absolute;left:2px;top:113px;right:18px;bottom:22px;background:#fff;border:2px inset #d0d0d0;overflow:hidden}
.sbv{position:absolute;right:2px;top:113px;width:16px;bottom:22px;background:repeating-conic-gradient(#c0c0c0 0 25%,#e0e0e0 0 50%) 0 0/2px 2px}
.sbv i{position:absolute;left:0;top:16px;width:14px;height:120px;background:#c0c0c0;border:1px outset #fff}
.st{position:absolute;left:2px;right:2px;bottom:1px;height:19px;display:flex;gap:4px;font:11px 'Liberation Sans';align-items:center}
.st div{border:1px inset #fff;height:15px;line-height:15px;padding:0 4px}
.task{position:absolute;left:0;bottom:0;width:1130px;height:28px;background:#c0c0c0;border-top:2px solid #fff;display:flex;align-items:center;gap:4px;padding:0 3px;font:bold 12px 'Liberation Sans'}
.task .stb{border:2px outset #fff;padding:1px 6px;display:flex;align-items:center;gap:4px}.task .tsk{border:2px inset #fff;padding:1px 8px;font-weight:normal;background:#e0e0e0;width:220px}
.task .clk{margin-left:auto;border:1px inset #fff;padding:2px 10px;font-weight:normal}
.pg{font:12px Verdana,'DejaVu Sans',sans-serif;width:1096px}
.bnr{height:58px;background:linear-gradient(#183c74,#0a2350);display:flex;align-items:center;padding:0 14px;border-bottom:3px solid #d8a020}
.logo i{font:bold italic 34px 'Liberation Serif',Times,serif;color:#fff;text-shadow:2px 2px 0 #000}.logo span{display:block;font:bold 10px Verdana,'DejaVu Sans';letter-spacing:.35em;color:#f0c040;margin-top:-4px}
.bnrr{margin-left:auto;color:#fff;font:13px Verdana,'DejaVu Sans';text-align:right;background:#b01818;padding:5px 12px;border:2px outset #e05050}.bnrr b{font-size:18px;color:#ffee70}
.mk{background:#000;color:#fff;font:12px 'DejaVu Sans Mono',monospace;padding:4px 10px;white-space:nowrap}
.lay{width:100%;border-collapse:collapse}.lay td{vertical-align:top}
.lnav{width:118px;background:#e4e8f0;padding:8px 6px;border-right:1px solid #9aa8c0}
.nv{background:#c0c8d8;border:2px outset #fff;margin-bottom:5px;padding:4px 6px;font:bold 12px Verdana,'DejaVu Sans';color:#0a2350}.nv.on{background:#0a2350;color:#fff;border-style:inset}
.hits{margin-top:14px;font:10px Verdana,'DejaVu Sans';text-align:center;color:#444}.hits span{display:inline-block;margin-top:3px;background:#000;color:#3f3;font:bold 12px 'DejaVu Sans Mono';padding:1px 4px;letter-spacing:.1em}
.main{padding:8px 12px}.h1{font:bold 22px 'Liberation Serif',Times,serif;color:#0a2350;border-bottom:2px solid #d8a020;padding-bottom:2px}
.sub{font:11px Verdana,'DejaVu Sans';color:#555;margin:3px 0 7px}
.tot{border:1px solid #9aa8c0;background:#fffbe8;margin-bottom:8px;border-collapse:collapse}.tot td{padding:3px 10px;font:12px Verdana,'DejaVu Sans'}.tot .big{font:bold 24px 'Liberation Serif',Times,serif;color:#0a2350}
.hd{width:100%;border:1px solid #6a7a9a;border-collapse:collapse}.hd th{background:#0a2350;color:#fff;font:bold 11px Verdana,'DejaVu Sans';padding:4px 5px;text-align:left}
.hd td{font:12px Verdana,'DejaVu Sans';padding:4px 5px;border-top:1px solid #c8d0e0}.hd a,.ipo a{color:#0000cc;text-decoration:underline;font-weight:bold}
.rcol{width:212px;padding:8px 8px 0 0}.box{border:1px solid #6a7a9a;margin-bottom:8px;background:#f4f6fa}
.bh{background:#d8a020;color:#000;font:bold 11px Verdana,'DejaVu Sans';padding:3px 6px}
.fr{display:flex;align-items:center;padding:3px 6px;font:11px Verdana,'DejaVu Sans'}.fr label{width:64px}
.inp,.sel{flex:1;background:#fff;border:2px inset #d0d0d0;height:16px;font:12px 'Liberation Sans';padding:0 4px;line-height:16px}
.go{margin:6px auto 8px;width:120px;text-align:center;background:#c0c0c0;border:2px outset #fff;font:bold 12px 'Liberation Sans';padding:3px 0}
.go.dn{border-style:inset;background:#b0b0b0}
.ipo{width:100%;font:11px Verdana,'DejaVu Sans';border-collapse:collapse}.ipo td{padding:3px 5px;border-top:1px solid #d0d8e8;white-space:nowrap}
.ft{font:10px Verdana,'DejaVu Sans';color:#555;text-align:center;padding:8px;border-top:1px solid #ccc;margin-top:6px}
.cur{position:absolute;width:22px;height:30px}
.crt{position:absolute;left:68px;top:66px;width:1695px;height:954px;pointer-events:none;
 background:repeating-linear-gradient(0deg,rgba(0,0,0,.05) 0 1px,transparent 1px 3px),radial-gradient(ellipse 75% 70% at 50% 45%,transparent 60%,rgba(0,0,0,.42) 100%)}
.glare{position:absolute;left:68px;top:66px;width:1695px;height:954px;background:linear-gradient(115deg,rgba(255,255,255,.07) 0%,rgba(255,255,255,0) 38%)}
"""


def frame_ui(sid: str, t0: float) -> tuple[str, str]:
    """1 · the boom as the investor saw it: a 1999 online-brokerage portfolio page in a Navigator-style browser.
    Development: the cursor travels to Place Order and presses it (a UI interaction), the camera eases in on the
    account total. Nasdaq figures are the real 30–31 Dec 1999 closes; account, brokerage and companies are fictional."""
    menu = "".join(f"<span>{m}</span>" for m in ("File", "Edit", "View", "Go", "Communicator", "Help"))
    btns = "".join(_btn(k, ICONS[k]) for k in ("Back", "Forward", "Reload", "Home", "Search", "Print", "Security", "Stop"))
    cursor = ('<svg class="cur" id="%s-cur" viewBox="0 0 22 30"><path d="M1 1 L1 23 L7 17 L11 27 L15 25 L11 16 L19 16 Z" fill="#fff" stroke="#000" stroke-width="1.4"/></svg>' % sid)
    ui = f"""<div class="ui" id="{sid}-ui"><div class="win">
 <div class="tb"><svg width="14" height="14"><circle cx="7" cy="7" r="6" fill="#2a5ab8"/><path d="M2 9 Q7 2 12 5" stroke="#fff" fill="none"/></svg>LedgerLine Online Trading - Portfolio - Navigator
  <div class="wb"><i>_</i><i>&#9633;</i><i>x</i></div></div>
 <div class="mn">{menu}</div>
 <div class="nbar">{btns}<div class="thr"></div></div>
 <div class="loc"><div class="bm">&#128278; Bookmarks</div>Location:<div class="url">https://trade.ledgerline.example/cgi-bin/portfolio?acct=44712290</div></div>
 <div class="vp">{_page()}</div><div class="sbv"><i></i></div>
 <div class="st"><div style="width:22px">&#128274;</div><div style="flex:1">Document: Done</div><div style="width:120px"></div></div>
</div>
<div class="task"><div class="stb"><svg width="16" height="14"><rect width="7" height="6" fill="#e03020"/><rect x="8" width="7" height="6" fill="#20a020"/><rect y="7" width="7" height="6" fill="#2040e0"/><rect x="8" y="7" width="7" height="6" fill="#f0c020"/></svg>Start</div>
 <div class="tsk">LedgerLine Online Trading...</div><div class="clk">4:02 PM</div></div>{cursor}</div>"""
    html = (f'<div class="full" style="background:radial-gradient(ellipse 70% 70% at 50% 50%,#15171c,#050608)"></div>'
            + layer(sid, "scr", ui) + '<div class="glare"></div><div class="crt"></div>'
            + badge("RECREATION", "A 1999 online brokerage · fictional broker, account and companies · Nasdaq closes are real", 68, 8))
    js = "\n".join([
        f"tl.fromTo('#{sid}-scr', {{ scale: 1.0, transformOrigin: '700px 560px' }}, {{ scale: 1.045, duration: {FRAME_LEN}, ease: 'none', immediateRender: true }}, {t0:.2f});",
        f"tl.fromTo('#{sid}-cur', {{ left: 640, top: 420 }}, {{ left: 1000, top: 334, duration: 1.5, ease: 'power2.inOut', immediateRender: true }}, {t0 + .3:.2f});",
        f"tl.set('#{sid}-ui #GO', {{ className: 'go dn' }}, {t0 + 1.95:.2f}); tl.set('#{sid}-ui #GO', {{ className: 'go' }}, {t0 + 2.25:.2f});",
        f"tl.set('#{sid}-ui #GO', {{ innerHTML: 'Order Sent &#10003;' }}, {t0 + 2.25:.2f});",
    ])
    return html, js


# ═══ 2 · the boom as an editorial composition (period-inspired graphics + DATA) ═══════════════════════════════════════
def _paper(w, h, inner, fill="#f5efe1", rot=0, x=0, y=0, shadow=.45, idd="") -> str:
    return (f'<div {idd} style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg);background:{fill};'
            f'box-shadow:0 30px 60px rgba(0,0,0,{shadow}),0 4px 10px rgba(0,0,0,.3);overflow:hidden">{inner}</div>')


def _spark(pts, w, h, col, sw=4, fill=None) -> str:
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    P = [((x - x0) / (x1 - x0) * w, h - (y - y0) / (y1 - y0) * h) for x, y in pts]
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in P)
    f = f'<path d="{d} L{w},{h} L0,{h} Z" fill="{fill}"/>' if fill else ""
    return f + f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>'


def frame_boom_editorial(sid: str, t0: float) -> tuple[str, str]:
    """2 · 1999, the year the internet went to market: an editorial spread. A display headline; the Nasdaq's 1999 run
    (DATA, Nasdaq) and the share of Americans online (DATA, World Bank) as the evidence; a recreated IPO prospectus and
    a market-page ticker as period texture (RECREATION, fictional companies). Archival photography of the period was
    searched (Library of Congress, Internet Archive, NASA) and none was both on-subject and cleared for commercial use."""
    d99 = [(t.toordinal(), v) for t, v in nasdaq_daily() if date(1998, 12, 31) <= t <= date(1999, 12, 31)]
    y0, y1 = close_on("1998-12-31"), close_on("1999-12-31")
    wb = {r["date"]: r["value"] for r in json.loads((DATA / "worldbank_internet_users_pct_usa.json").read_text())[1] if r["value"]}
    bars = "".join(
        f'<g transform="translate({i * 104},0)"><rect class="bar" x="0" y="{300 - wb[str(yr)] * 6.2:.0f}" width="72" height="{wb[str(yr)] * 6.2:.0f}" fill="{GOLD if yr == 1999 else "#c9b48a"}"/>'
        f'<text x="36" y="{288 - wb[str(yr)] * 6.2:.0f}" text-anchor="middle" font="" style="font:700 30px Inter;fill:{CREAM}">{wb[str(yr)]:.0f}%</text>'
        f'<text x="36" y="344" text-anchor="middle" style="font:500 26px Inter;fill:#b9ae96">{yr}</text></g>'
        for i, yr in enumerate(range(1995, 2000)))
    tape = " &nbsp;&nbsp; ".join(f'<b>{t}</b> {_frac(p)} <span style="color:{"#5fe08a" if c > 0 else "#ff6a50"}">{"&#9650;" if c > 0 else "&#9660;"}{_frac(abs(c))}</span>'
                                 for t, p, c in (("NVTG", 87.75, 4.5), ("SKYL", 41.25, 9.125), ("FSPN", 61.25, 3.875), ("CLKW", 112.5, 7.25),
                                                 ("VOXO", 33.5, 2.75), ("EGRO", 24.625, 1.25), ("URBC", 19.0, -0.375), ("PTPL", 14.375, -0.5)) * 2)
    prospectus = (f'<div style="padding:46px 44px;font-family:\'Liberation Serif\',serif;color:#1a1a1a">'
                  f'<div style="font:700 17px Inter;letter-spacing:.2em;color:#7a6a50">PROSPECTUS</div>'
                  f'<div style="font:700 44px \'Liberation Serif\';margin-top:22px;line-height:1.05">4,000,000 Shares</div>'
                  f'<div style="font:700 52px Fraunces;margin-top:16px;line-height:1">SkyLattice.com</div><div style="font:italic 26px \'Liberation Serif\';margin-top:8px">Common Stock</div>'
                  f'<div style="font:22px \'Liberation Serif\';margin-top:26px;line-height:1.45;color:#333">All of the shares offered hereby are being sold by the Company. Prior to this offering there has been no public market for the Common Stock.</div>'
                  f'<div style="margin-top:30px;border-top:2px solid #1a1a1a;padding-top:14px;font:24px \'Liberation Serif\'">Proposed Nasdaq symbol: <b>SKYL</b></div>'
                  f'<div style="font:20px \'Liberation Serif\';margin-top:10px;color:#555">Initial public offering price: $14.00 per share</div></div>'
                  + stamp("RECREATION", 300, 18, 0, 18))
    chart = (f'<svg width="700" height="250" viewBox="0 0 720 330" style="overflow:visible">'
             f'<defs><linearGradient id="{sid}-ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".45"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>'
             f'<clipPath id="{sid}-cp"><rect id="{sid}-cpr" x="0" y="-20" width="720" height="380"/></clipPath></defs>'
             f'<g clip-path="url(#{sid}-cp)">{_spark(d99, 720, 300, GOLD, 5, f"url(#{sid}-ar)")}</g>'
             f'<text x="0" y="326" style="font:500 24px Inter;fill:#b9ae96">Dec 31, 1998 · {y0:,.2f}</text>'
             f'<text x="720" y="326" text-anchor="end" style="font:700 24px Inter;fill:{CREAM}">Dec 31, 1999 · {y1:,.2f}</text></svg>')
    html = (f'<div class="full" style="background:radial-gradient(ellipse 90% 80% at 30% 30%,#1c2638 0%,#0d131f 60%,#080b12 100%)"></div>'
            + layer(sid, "bg", f'<div style="position:absolute;left:-40px;top:150px;font:800 520px/1 Fraunces;color:rgba(243,234,216,.045);letter-spacing:-.02em">1999</div>')
            + layer(sid, "doc", _paper(520, 720, prospectus, "#f3ecdc", 4, 1345, 120, .55)
                    + _paper(450, 280, f'<div style="padding:26px 30px;font:22px \'Liberation Serif\';color:#222;line-height:1.5"><div style="font:700 15px Inter;letter-spacing:.18em;color:#7a6a50">FIRST-DAY TRADE · TERMS</div>'
                             f'<table style="width:100%;margin-top:12px;font:22px \'Liberation Serif\';border-collapse:collapse">'
                             f'<tr><td>Offer price</td><td align="right">$14</td></tr><tr><td>Opening trade</td><td align="right">$41 1/4</td></tr>'
                             f'<tr style="border-top:1px solid #999"><td><b>First-day move</b></td><td align="right"><b>+195%</b></td></tr></table>'
                             f'<div style="font:italic 17px \'Liberation Serif\';color:#666;margin-top:12px">Illustrative figures for a fictional company</div></div>',
                             "#e9e1cf", -3, 1400, 690, .5))
            + layer(sid, "type", f'<div style="position:absolute;left:96px;top:136px;width:1180px">'
                    f'<div style="font:700 26px Inter;letter-spacing:.24em;color:{GOLD}">THE DOT-COM BOOM · 1999</div>'
                    f'<div style="font:800 92px/1.0 Fraunces;color:{CREAM};margin-top:18px;letter-spacing:-.01em">The internet<br>goes to market</div>'
                    f'<div style="font:500 32px/1.4 Inter;color:#cfc6b2;margin-top:26px;width:900px">Millions of Americans came online — and bought shares in the companies promising to serve them.</div></div>')
            + layer(sid, "data", f'<div style="position:absolute;left:96px;top:536px;width:760px">'
                    f'<div style="display:flex;align-items:baseline;gap:22px"><div style="font:800 96px/1 Fraunces;color:{GOLD}">+{(y1 / y0 - 1) * 100:.1f}%</div>'
                    f'<div style="font:600 28px/1.3 Inter;color:{CREAM}">Nasdaq Composite<br><span style="color:#b9ae96;font-weight:500">in 1999 · daily closes</span></div></div>'
                    f'<div style="margin-top:22px">{chart}</div></div>'
                    f'<div style="position:absolute;left:880px;top:560px"><div style="font:600 28px/1.3 Inter;color:{CREAM};margin-bottom:6px">Americans using the internet<br><span style="color:#b9ae96;font-weight:500">share of population</span></div>'
                    f'<svg width="440" height="308" viewBox="0 0 500 350" style="overflow:visible">{bars}</svg></div>')
            + f'<div style="position:absolute;left:0;top:1012px;width:1920px;height:68px;background:#05070b;border-top:2px solid #2a3346;overflow:hidden">'
              f'<div id="{sid}-tape" style="position:absolute;top:14px;white-space:nowrap;font:600 30px \'DejaVu Sans Mono\';color:#e8e2d0">{tape}</div></div>'
            + f'<div style="position:absolute;left:96px;top:978px;font:500 20px Inter;color:#8f8775">DATA: Nasdaq (COMP daily closes) · World Bank WDI, IT.NET.USER.ZS (ITU) &nbsp;·&nbsp; RECREATION: prospectus, first-day terms and ticker symbols are fictional</div>'
            + grain(sid, .22)
            + badge("DATA", "Nasdaq and internet use are real data · documents are recreations"))
    js = "\n".join([
        drift(f"#{sid}-bg", t0, -30, 0), drift(f"#{sid}-doc", t0, -70, -10, 1.0, 1.02), drift(f"#{sid}-type", t0, -20, 0), drift(f"#{sid}-data", t0, -30, 0),
        f"tl.fromTo('#{sid}-cpr', {{ attr: {{ width: 0 }} }}, {{ attr: {{ width: 720 }}, duration: 1.8, ease: 'power2.inOut', immediateRender: true }}, {t0 + .2:.2f});",
        f"tl.fromTo('#{sid} .bar', {{ scaleY: 0, transformOrigin: '50% 100%' }}, {{ scaleY: 1, duration: .6, stagger: .18, ease: 'power2.out', immediateRender: true }}, {t0 + .5:.2f});",
        f"tl.fromTo('#{sid}-tape', {{ x: 0 }}, {{ x: -900, duration: {FRAME_LEN}, ease: 'none', immediateRender: true }}, {t0:.2f});",
    ])
    return f'<div id="{sid}" class="full">{html}</div>', js


# ═══ 3 · the Nasdaq boom and collapse (DATA) ══════════════════════════════════════════════════════════════════════════
def frame_nasdaq(sid: str, t0: float) -> tuple[str, str]:
    """3 · a dedicated chart: Nasdaq Composite daily closes, Jan 1995 – Dec 2003, with the three figures the script
    uses (2,192.69 · 5,048.62 · 1,114.11), their dates, the 1999 gain and the 77.9 % fall. Daily values, labelled as
    such (fact_check.md: never shown as monthly)."""
    S = [(t, v) for t, v in nasdaq_daily() if date(1995, 1, 1) <= t <= date(2003, 12, 31)]
    X0, X1, W, H, L, T = date(1995, 1, 1).toordinal(), date(2004, 1, 1).toordinal(), 1500, 600, 230, 250
    sx = lambda d: L + (d.toordinal() - X0) / (X1 - X0) * W
    sy = lambda v: T + H - v / 5500 * H
    path = "M" + " L".join(f"{sx(t):.1f},{sy(v):.1f}" for t, v in S[::2] + [S[-1]])
    pk, lo, d98 = (date(2000, 3, 10), 5048.62), (date(2002, 10, 9), 1114.11), (date(1998, 12, 31), 2192.69)
    assert close_on("2000-03-10") == pk[1] and close_on("2002-10-09") == lo[1] and close_on("1998-12-31") == d98[1]
    grid = "".join(f'<line x1="{L}" x2="{L + W}" y1="{sy(v):.0f}" y2="{sy(v):.0f}" stroke="#2a3448" stroke-width="2"/>'
                   f'<text x="{L - 20}" y="{sy(v) + 9:.0f}" text-anchor="end" style="font:500 26px Inter;fill:#8d97ab">{v:,}</text>' for v in range(0, 5001, 1000))
    years = "".join(f'<text x="{sx(date(y, 7, 1)):.0f}" y="{T + H + 44}" text-anchor="middle" style="font:600 26px Inter;fill:{"#e8dcc0" if y in (1999, 2000, 2002) else "#8d97ab"}">{y}</text>'
                    f'<line x1="{sx(date(y, 1, 1)):.0f}" x2="{sx(date(y, 1, 1)):.0f}" y1="{T + H}" y2="{T + H + 12}" stroke="#55607a" stroke-width="2"/>' for y in range(1995, 2004))
    y99a, y99b = sx(date(1999, 1, 1)), sx(date(2000, 1, 1))

    def dot(d, v, col, r=12):
        return f'<circle cx="{sx(d):.1f}" cy="{sy(v):.1f}" r="{r}" fill="{NAVY}" stroke="{col}" stroke-width="5"/>'

    xp, xl, yp = sx(pk[0]), sx(lo[0]), sy(pk[1])
    ann = (f'<g class="an a1"><rect x="{y99a:.0f}" y="{T}" width="{y99b - y99a:.0f}" height="{H}" fill="#e8b64c" opacity=".07"/>'
           f'{dot(*d98, "#e8dcc0", 9)}<text x="{sx(d98[0]) - 16:.0f}" y="{sy(1260):.0f}" text-anchor="end" style="font:600 26px Inter;fill:#e8dcc0">31 Dec 1998</text>'
           f'<text x="{sx(d98[0]) - 16:.0f}" y="{sy(1260) + 36:.0f}" text-anchor="end" style="font:700 30px Inter;fill:#e8dcc0">2,192.69</text>'
           f'<line x1="{sx(d98[0]):.0f}" y1="{sy(d98[1]) + 12:.0f}" x2="{sx(d98[0]):.0f}" y2="{sy(1330):.0f}" stroke="#e8dcc0" stroke-width="2"/>'
           f'<text x="{(y99a + y99b) / 2:.0f}" y="{T + H - 24}" text-anchor="middle" style="font:700 28px Inter;fill:{GOLD}">1999: +85.6%</text></g>'
           f'<g class="an a2">{dot(*pk, GOLD, 14)}'
           f'<text x="{xp - 30:.0f}" y="{yp - 26:.0f}" text-anchor="end" style="font:600 28px Inter;fill:{CREAM}">Peak · 10 March 2000</text>'
           f'<text x="{xp - 30:.0f}" y="{yp + 34:.0f}" text-anchor="end" style="font:800 60px Fraunces;fill:{GOLD}">5,048.62</text></g>'
           f'<g class="an a3"><path d="M{xp + 18:.0f},{yp:.0f} H{xl:.0f} V{sy(lo[1]) - 20:.0f}" fill="none" stroke="#ff7a5c" stroke-width="3.5" stroke-dasharray="10 9" marker-end="url(#{sid}-ah)"/>'
           f'{dot(*lo, RED, 14)}<text x="{xl:.0f}" y="{sy(lo[1]) + 74:.0f}" text-anchor="middle" style="font:800 56px Fraunces;fill:#ff7a5c">1,114.11</text>'
           f'<text x="{xl:.0f}" y="{sy(lo[1]) + 112:.0f}" text-anchor="middle" style="font:600 26px Inter;fill:{CREAM}">Low · 9 October 2002</text>'
           f'<text x="{xl + 28:.0f}" y="{sy(3000):.0f}" text-anchor="start" style="font:800 80px Fraunces;fill:#ff7a5c">−77.9%</text>'
           f'<text x="{xl + 30:.0f}" y="{sy(3000) + 40:.0f}" text-anchor="start" style="font:600 28px Inter;fill:#e8dcc0">in 31 months</text></g>')
    svg = (f'<svg class="full" viewBox="0 0 1920 1080"><defs>'
           f'<linearGradient id="{sid}-ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".38"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></linearGradient>'
           f'<marker id="{sid}-ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#ff7a5c"/></marker>'
           f'<clipPath id="{sid}-cp"><rect id="{sid}-cpr" x="{L - 20}" y="0" width="{W + 40}" height="1080"/></clipPath></defs>{grid}{years}'
           f'<line x1="{L}" x2="{L + W}" y1="{T + H}" y2="{T + H}" stroke="#55607a" stroke-width="3"/>'
           f'<g clip-path="url(#{sid}-cp)"><path d="{path} L{L + W},{T + H} L{L},{T + H} Z" fill="url(#{sid}-ar)"/>'
           f'<path d="{path}" fill="none" stroke="{GOLD}" stroke-width="4.5" stroke-linejoin="round"/></g>{ann}</svg>')
    head = (f'<div style="position:absolute;left:{L}px;top:118px"><div style="font:800 62px/1.05 Fraunces;color:{CREAM}">The Nasdaq boom and collapse</div>'
            f'<div style="font:500 30px Inter;color:#aab3c5;margin-top:12px">Nasdaq Composite index · daily closing values, 1995–2003</div></div>')
    foot = (f'<div style="position:absolute;left:{L}px;top:{T + H + 78}px;font:500 22px Inter;color:#8d97ab">'
            f'Source: Nasdaq, Composite index (COMP) daily closes · fall measured from the 10 Mar 2000 close to the 9 Oct 2002 close</div>')
    html = (f'<div class="full" style="background:radial-gradient(ellipse 85% 80% at 55% 45%,#16203a 0%,#0c1220 65%,#070a12 100%)"></div>'
            + layer(sid, "ch", svg + head + foot) + grain(sid, .14) + badge("DATA", "Nasdaq Composite, daily closes · source on screen", 56, 30))
    js = "\n".join([
        drift(f"#{sid}-ch", t0, -16, 0, 1.0, 1.012),
        f"tl.fromTo('#{sid}-cpr', {{ attr: {{ width: 0 }} }}, {{ attr: {{ width: {W + 40} }}, duration: 1.9, ease: 'power1.inOut', immediateRender: true }}, {t0 + .1:.2f});",
        f"tl.fromTo('#{sid} .a1', {{ opacity: 0 }}, {{ opacity: 1, duration: .4, immediateRender: true }}, {t0 + .7:.2f});",
        f"tl.fromTo('#{sid} .a2', {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: .45, immediateRender: true }}, {t0 + 1.15:.2f});",
        f"tl.fromTo('#{sid} .a3', {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: .45, immediateRender: true }}, {t0 + 1.9:.2f});",
    ])
    return f'<div id="{sid}" class="full">{html}</div>', js


# ═══ 4 · failures and losses: newspaper, statement and source documents ══════════════════════════════════════════════
def frame_documents(sid: str, t0: float) -> tuple[str, str]:
    """4 · company failures and investor losses as layered documents on a desk. RECREATION: a newspaper with a
    fictional masthead reporting a real event (Winstar's Chapter 11 filing, 18 Apr 2001, and the Nasdaq close that
    day) and a fictional investor's statement whose holdings are the fictional companies of frame 1. SOURCE: Lucent's
    own words from its 2002 annual report (SEC EDGAR) and the Federal Reserve's Z.1 equity figures."""
    nq = close_on("2001-04-18")
    paper = (f'<div style="padding:30px 40px;color:#141414;font-family:\'Liberation Serif\',serif">'
             f'<div style="display:flex;justify-content:space-between;font:16px \'Liberation Serif\';border-bottom:1px solid #333;padding-bottom:6px"><span>Thursday, April 19, 2001</span><span>Late Edition</span><span>50 cents</span></div>'
             f'<div style="font:800 76px/1.1 \'Liberation Serif\';text-align:center;margin:10px 0 6px;letter-spacing:.01em">The Evening Ledger</div>'
             f'<div style="border-top:4px double #222;border-bottom:1px solid #222;height:6px"></div>'
             f'<div style="font:700 72px/1.0 \'Liberation Serif\';margin-top:22px">Winstar Files for Chapter 11</div>'
             f'<div style="font:italic 32px/1.25 \'Liberation Serif\';margin-top:14px;color:#333">Broadband carrier seeks bankruptcy protection; telecom equipment lenders face losses</div>'
             f'<div style="display:flex;gap:28px;margin-top:20px;font:21px/1.5 \'Liberation Serif\';color:#2a2a2a;text-align:justify">'
             f'<div style="flex:1">Winstar Communications filed for Chapter 11 bankruptcy protection on Wednesday. The company had built a fixed-wireless broadband network with equipment bought on credit from its suppliers.</div>'
             f'<div style="flex:1">Telecom equipment makers had lent heavily to customers that used the loans to buy their gear. The Nasdaq Composite closed Wednesday at {nq:,.2f}.</div></div></div>'
             + stamp("RECREATION", 880, 640, -2, 20))
    stmt_rows = "".join(f'<tr><td>{t}</td><td>{n}</td><td align="right">{q:,}</td><td align="right" style="color:{"#a8261a" if s else "#222"}">{s or f"${v:,.2f}"}</td></tr>'
                        for t, n, q, v, s in (("NVTG", "NetVantage Inc.", 600, 3_195.00, ""), ("FSPN", "FiberSpan Networks", 900, 0, "CH. 11 · $0.00"),
                                              ("EGRO", "e-Grocer Direct", 1500, 0, "CEASED OPS · $0.00"), ("PTPL", "PetPlanet.com", 2000, 0, "DELISTED · $0.00"),
                                              ("CLKW", "ClickWave Media", 1300, 9_847.50, "")))
    stmt = (f'<div style="padding:30px 36px;font:20px \'Liberation Sans\';color:#222">'
            f'<div style="display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #0a2350;padding-bottom:10px">'
            f'<div><div style="font:bold italic 34px \'Liberation Serif\';color:#0a2350">LedgerLine</div><div style="font:bold 14px \'Liberation Sans\';letter-spacing:.3em;color:#9a7a20">ONLINE TRADING</div></div>'
            f'<div style="text-align:right;font:18px \'Liberation Sans\'">Quarterly Statement<br><b>Jul 1 – Sep 30, 2002</b></div></div>'
            f'<div style="font:17px \'Liberation Sans\';color:#555;margin-top:8px">Account 4471-2290</div>'
            f'<table style="width:100%;margin-top:14px;border-collapse:collapse;font:20px \'Liberation Sans\'">'
            f'<tr><td>Account value, March 31, 2000</td><td align="right">$412,380.00</td></tr>'
            f'<tr><td><b>Account value, September 30, 2002</b></td><td align="right"><b>$96,140.00</b></td></tr></table>'
            f'<div style="display:flex;align-items:baseline;gap:16px;margin:16px 0 10px"><div style="font:800 84px/1 Fraunces;color:#b8261a">−77%</div><div style="font:18px \'Liberation Sans\';color:#555">change since<br>March 2000</div></div>'
            f'<table style="width:100%;border-collapse:collapse;font:18px \'Liberation Sans\'"><tr style="background:#0a2350;color:#fff"><th align="left">Sym</th><th align="left">Description</th><th align="right">Qty</th><th align="right">Value</th></tr>{stmt_rows}</table>'
            f'<div style="margin-top:14px;padding:10px 12px;background:#fdf1ee;border:1px solid #e0b8b0;font:17px \'Liberation Sans\';color:#7a2018">Margin call issued Aug 6, 2002 · deposit required to meet maintenance requirement</div></div>'
            + stamp("RECREATION", 420, 600, 0, 20))
    lucent = (f'<div style="padding:28px 32px;color:#1a1a1a">'
              f'<div style="font:700 15px Inter;letter-spacing:.16em;color:#2f7a4a">LUCENT TECHNOLOGIES · ANNUAL REPORT 2002</div>'
              f'<div style="font:italic 30px/1.4 \'Liberation Serif\';margin-top:16px">“…charges for customer financings of approximately <b style="font-style:normal">$1.8 billion</b> and <b style="font-style:normal">$765 million</b> during fiscal 2001 and 2002…”</div>'
              f'<div style="font:500 16px Inter;color:#555;margin-top:16px;line-height:1.4">Exhibit 13 to Form 10-K, fiscal year ended 30 Sep 2002 · SEC EDGAR · quoted verbatim</div></div>'
              + stamp("SOURCE", 470, 250, 0, 18))
    fed = (f'<div style="padding:26px 30px;color:#eef2f7">'
           f'<div style="font:700 15px Inter;letter-spacing:.16em;color:#7fd0b0">FEDERAL RESERVE · FINANCIAL ACCOUNTS (Z.1)</div>'
           f'<div style="font:600 24px Inter;margin-top:12px">Market value of US nonfinancial companies\' shares</div>'
           f'<div style="display:flex;gap:30px;margin-top:14px;align-items:flex-end">'
           f'<div><div style="font:800 58px/1 Fraunces">$16.26T</div><div style="font:500 20px Inter;color:#b8c2d2;margin-top:6px">Q1 2000</div></div>'
           f'<div style="font:800 44px Inter;color:#7c8aa0;padding-bottom:26px">→</div>'
           f'<div><div style="font:800 58px/1 Fraunces;color:#ff8a6a">$8.67T</div><div style="font:500 20px Inter;color:#b8c2d2;margin-top:6px">Q3 2002</div></div></div>'
           f'<div style="font:500 16px Inter;color:#93a0b4;margin-top:14px">Series NCBEILQ027S via FRED</div></div>'
           + stamp("SOURCE", 480, 240, 0, 18))
    desk = ('<div class="full" style="background:radial-gradient(ellipse 70% 60% at 42% 40%,#3a3026 0%,#221b15 55%,#120e0b 100%)"></div>'
            '<div class="full" style="background:repeating-linear-gradient(92deg,rgba(255,220,170,.025) 0 3px,transparent 3px 11px);mix-blend-mode:screen"></div>')
    html = (desk
            + layer(sid, "news", _paper(1120, 860, paper, "#efe8d6", -3, 60, 130, .6))
            + layer(sid, "stmt", _paper(640, 800, stmt, "#fbfaf6", 4, 1150, 110, .6, f'id="{sid}-st"'))
            + layer(sid, "src", _paper(600, 296, lucent, "#f7f3e8", -2, 1230, 760, .6)
                    + _paper(610, 300, fed, "#132036", 2, 130, 740, .6))
            + f'<div class="full" style="background:radial-gradient(ellipse 60% 55% at 45% 42%,transparent 50%,rgba(0,0,0,.5) 100%)"></div>'
            + grain(sid, .2)
            + badge("RECREATION", "Newspaper, statement and companies are recreations · green-tabbed items are authentic sources", 56, 30))
    js = "\n".join([
        drift(f"#{sid}-news", t0, -40, -10, 1.0, 1.015), drift(f"#{sid}-stmt", t0, -90, -20, 1.0, 1.03), drift(f"#{sid}-src", t0, -130, -16, 1.0, 1.04),
        f"tl.fromTo('#{sid}-st', {{ y: 140, rotation: 9, opacity: 0 }}, {{ y: 0, rotation: 5, opacity: 1, duration: 1.0, ease: 'power3.out', immediateRender: true }}, {t0 + .3:.2f});",
    ])
    return f'<div id="{sid}" class="full">{html}</div>', js


# ═══ 5 · AI infrastructure: a liquid-cooled accelerator rack in a data hall (EXPLAINER, Three.js) + DATA ══════════════
RACK_LABELS = [  # (key, world anchor, title, sub)
    ("tray", [-.2, 0, 0], "Compute tray", "accelerators under liquid-cooled plates"),
    ("man", [-2.62, 12.0, 6.55], "Coolant manifold", "cold supply in, warm return out"),
    ("sw", [1.2, 0, 6.05], "Network switch trays", "link the accelerators into one machine"),
    ("pwr", [1.0, 1.4, 6.05], "Power shelves", "feed the rack from the hall's supply"),
]


def frame_ai_infra(sid: str, t0: float) -> tuple[str, str]:
    """5 · the scale of the AI build-out, shown through its hardware and its money. A generic liquid-cooled accelerator
    rack (procedural Three.js: power shelves, compute trays with cold plates and memory, switch trays with cabled
    ports, coolant manifolds) at the end of a row in a data hall; one compute tray slides out with its lid off.
    DATA panel: the ECB's figures on capital spending and on the short economic life of the chips it buys."""
    labels = "".join(f'<div class="cl" id="{sid}-l-{i}" style="left:0"><b>{t}</b><span>{s}</span></div>' for i, (_, _a, t, s) in enumerate(RACK_LABELS))

    def stat(big, txt, src, col=GOLD):
        return (f'<div style="margin-top:34px;padding-left:22px;border-left:4px solid {col}"><div style="font:800 76px/1 Fraunces;color:{col}">{big}</div>'
                f'<div style="font:600 27px/1.32 Inter;color:{CREAM};margin-top:10px">{txt}</div><div style="font:500 19px/1.35 Inter;color:#8f9bb0;margin-top:8px">{src}</div></div>')
    panel = (f'<div style="position:absolute;left:1330px;top:150px;width:540px">'
             f'<div style="font:700 24px Inter;letter-spacing:.22em;color:{GOLD}">THE AI BUILD-OUT</div>'
             f'<div style="font:800 52px/1.08 Fraunces;color:{CREAM};margin-top:14px">Trillions for machines that age fast</div>'
             + stat("$5.5 trillion", "Forecast capital spending by seven big US tech firms, cumulative to 2030",
                    '<b style="color:#e8b64c">FORECAST</b> · broker estimates via ECB Financial Stability Review, Nov 2026')
             + stat("1–3 years", "Estimated economic life of AI chips", "ECB Financial Stability Review, Nov 2026", "#7fc8f0")
             + stat("3 → 6 years", "Accounting life most hyperscalers now give servers (2020 → 2026)", "ECB Financial Stability Review, Nov 2026", "#7fc8f0")
             + '</div>')
    html = (f'<div class="full" style="background:#05070c"></div>'
            f'<canvas id="{sid}-gl" class="full" width="1920" height="1080"></canvas>'
            f'<div class="full" style="background:linear-gradient(90deg,rgba(5,7,12,0) 55%,rgba(5,7,12,.88) 68%,rgba(5,7,12,.96) 100%)"></div>'
            f'<svg class="full" id="{sid}-ln" viewBox="0 0 1920 1080"></svg>{labels}{panel}'
            + grain(sid, .18)
            + badge("EXPLAINER", "A generic liquid-cooled AI server rack, not a specific product · figures are sourced data"))
    js = f"""(() => {{
  const T0 = {t0}, LEN = {FRAME_LEN}, LBL = {json.dumps(RACK_LABELS)}, U = .44;
  const cv = document.getElementById('{sid}-gl'), zoom = (document.documentElement.clientWidth || 1920) / 1920;
  const R = new THREE.WebGLRenderer({{ canvas: cv, antialias: true, preserveDrawingBuffer: true }});
  R.setPixelRatio(1); R.setSize(1920 * zoom, 1080 * zoom, false); cv.style.width = '1920px'; cv.style.height = '1080px';
  R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.55;
  R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  const S = new THREE.Scene(); S.background = new THREE.Color(0x05070c); S.fog = new THREE.FogExp2(0x070a12, .013);
  const pm = new THREE.PMREMGenerator(R), es = new THREE.Scene();
  es.add(new THREE.Mesh(new THREE.BoxGeometry(60, 60, 60), new THREE.MeshBasicMaterial({{ color: 0x080a10, side: THREE.BackSide }})));
  [[0xdde8ff, 0, 24, 0, 30, 4], [0xdde8ff, 0, 24, -14, 30, 4], [0x9ab8ff, 22, 8, 6, 10, 14], [0xffe2b8, -18, 10, 14, 14, 10]].forEach(([c, x, y, z, w, h]) => {{
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({{ color: c, side: THREE.DoubleSide }})); m.position.set(x, y, z); m.lookAt(0, 8, 0); es.add(m); }});
  S.environment = pm.fromScene(es, .04).texture;
  const tex = (w, h, draw, srgb = true) => {{ const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
    const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }};
  let sd = 11; const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
  const holes = (g, x0, y0, w, h, p, r) => {{ for (let y = y0 + p / 2, k = 0; y < y0 + h; y += p * .866, k++) for (let x = x0 + (k % 2 ? p / 2 : 0) + p / 2; x < x0 + w; x += p) {{
      g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }} }};
  // compute tray face: perforated bezel, pull handles, status LEDs (emissive twin)
  const trayF = tex(1024, 160, (g, w, h) => {{ g.fillStyle = '#2a2d33'; g.fillRect(0, 0, w, h); g.fillStyle = '#0b0c0f'; holes(g, 90, 14, 840, 132, 13, 4.4);
    g.fillStyle = '#4a4e57'; g.fillRect(0, 0, 70, h); g.fillRect(w - 70, 0, 70, h); g.fillStyle = '#16181c'; g.fillRect(18, 40, 34, 80); g.fillRect(w - 52, 40, 34, 80);
    g.fillStyle = '#c9ccd2'; g.fillRect(940, 20, 60, 14); }});
  const trayE = tex(1024, 160, (g, w, h) => {{ g.fillStyle = '#000'; g.fillRect(0, 0, w, h); g.fillStyle = '#3cff8a'; g.fillRect(948, 52, 10, 8); g.fillStyle = '#4aa8ff'; g.fillRect(966, 52, 10, 8); }});
  const swF = tex(1024, 80, (g, w, h) => {{ g.fillStyle = '#23262c'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 18; i++) for (let r = 0; r < 2; r++) {{ const x = 80 + i * 48, y = 10 + r * 32; g.fillStyle = '#8d939c'; g.fillRect(x, y, 40, 26); g.fillStyle = '#050607'; g.fillRect(x + 4, y + 4, 32, 18); }}
    g.fillStyle = '#4a4e57'; g.fillRect(0, 0, 60, h); g.fillRect(w - 60, 0, 60, h); }});
  const swE = tex(1024, 80, (g, w, h) => {{ g.fillStyle = '#000'; g.fillRect(0, 0, w, h); for (let i = 0; i < 18; i++) {{ g.fillStyle = rnd() < .8 ? '#3cff8a' : '#ffb030'; g.fillRect(84 + i * 48, 4, 6, 4); }} }});
  const pwF = tex(1024, 160, (g, w, h) => {{ g.fillStyle = '#2b2e34'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 6; i++) {{ const x = 40 + i * 160; g.fillStyle = '#3a3e46'; g.fillRect(x, 12, 148, 136); g.fillStyle = '#0b0c0f'; holes(g, x + 8, 20, 100, 120, 11, 3.6);
      g.fillStyle = '#9aa0a8'; g.fillRect(x + 118, 30, 18, 100); }} }});
  const pwE = tex(1024, 160, (g, w, h) => {{ g.fillStyle = '#000'; g.fillRect(0, 0, w, h); for (let i = 0; i < 6; i++) {{ g.fillStyle = '#3cff8a'; g.fillRect(40 + i * 160 + 122, 18, 10, 7); }} }});
  const pcb = tex(1024, 1024, (g, w, h) => {{ g.fillStyle = '#0f2a1e'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(200,170,90,.35)'; g.lineWidth = 2;
    for (let i = 0; i < 260; i++) {{ const x = Math.round(rnd() * 64) * 16, y = Math.round(rnd() * 64) * 16, L = 30 + rnd() * 160; g.beginPath(); g.moveTo(x, y);
      if (rnd() < .5) g.lineTo(x + L, y); else g.lineTo(x, y + L); g.stroke(); }} }});
  const floorT = tex(512, 512, (g, w, h) => {{ g.fillStyle = '#20242c'; g.fillRect(0, 0, w, h); g.strokeStyle = '#0c0e12'; g.lineWidth = 6; g.strokeRect(0, 0, w, h);
    g.fillStyle = '#14171d'; holes(g, 40, 40, 432, 432, 22, 6); }});
  floorT.wrapS = floorT.wrapT = THREE.RepeatWrapping; floorT.repeat.set(16, 16);
  const M = {{
    steel: new THREE.MeshStandardMaterial({{ color: 0x1c1f25, roughness: .45, metalness: .7 }}),
    panel: new THREE.MeshStandardMaterial({{ color: 0x15171c, roughness: .6, metalness: .5 }}),
    tray: new THREE.MeshStandardMaterial({{ map: trayF, emissiveMap: trayE, emissive: 0xffffff, emissiveIntensity: 2.2, roughness: .5, metalness: .6 }}),
    sw: new THREE.MeshStandardMaterial({{ map: swF, emissiveMap: swE, emissive: 0xffffff, emissiveIntensity: 2.2, roughness: .5, metalness: .6 }}),
    pw: new THREE.MeshStandardMaterial({{ map: pwF, emissiveMap: pwE, emissive: 0xffffff, emissiveIntensity: 2.2, roughness: .5, metalness: .6 }}),
    pan: new THREE.MeshStandardMaterial({{ color: 0x8a8f98, roughness: .35, metalness: .85 }}),
    pcb: new THREE.MeshStandardMaterial({{ map: pcb, roughness: .55, metalness: .2 }}),
    cu: new THREE.MeshPhysicalMaterial({{ color: 0xd08a5a, roughness: .22, metalness: 1, clearcoat: .3 }}),
    al: new THREE.MeshStandardMaterial({{ color: 0xc4c8cf, roughness: .3, metalness: .9 }}),
    dimm: new THREE.MeshStandardMaterial({{ color: 0x1a3a2a, roughness: .5, metalness: .3 }}),
    blue: new THREE.MeshPhysicalMaterial({{ color: 0x1d6fd8, roughness: .3, metalness: .1, clearcoat: .8 }}),
    red: new THREE.MeshPhysicalMaterial({{ color: 0xd8402a, roughness: .3, metalness: .1, clearcoat: .8 }}),
    hose: new THREE.MeshStandardMaterial({{ color: 0x121316, roughness: .7 }}),
    cab: new THREE.MeshStandardMaterial({{ color: 0x24262b, roughness: .55, metalness: .2 }}),
    fib: new THREE.MeshStandardMaterial({{ color: 0x2a8ad8, roughness: .5 }}),
    floor: new THREE.MeshStandardMaterial({{ map: floorT, roughness: .7, metalness: .4 }}),
    tray_y: new THREE.MeshStandardMaterial({{ color: 0xe0b020, roughness: .5, metalness: .2 }}),
    light: new THREE.MeshBasicMaterial({{ color: 0xeef4ff }}),
  }};
  const box = (par, w, h, d, mat, x, y, z) => {{ const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; par.add(m); return m; }};
  const faced = (par, w, h, d, face, x, y, z) => box(par, w, h, d, [M.panel, M.panel, M.panel, M.panel, face, M.panel], x, y, z);
  const tube = (par, pts, r, mat) => {{ const c = new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p))); const m = new THREE.Mesh(new THREE.TubeGeometry(c, 48, r, 10), mat); m.castShadow = true; par.add(m); return m; }};
  // ── one rack: 42U; bottom→top: 2×2U power, 7×2U compute, 6×1U switch, 7×2U compute, 1×2U power, 2U cable management
  const D = 11, W = 5.6, H0 = .5;
  function rack(hero) {{
    const g = new THREE.Group();
    for (const x of [-W / 2 - .2, W / 2 + .2]) for (const z of [D / 2, -D / 2]) box(g, .3, 42 * U + .6, .3, M.steel, x, H0 + 21 * U, z);
    box(g, W + .7, .3, D + .3, M.steel, 0, H0 + 42 * U + .45, 0); box(g, W + .7, .3, D + .3, M.steel, 0, H0 - .15, 0);
    for (const x of [-W / 2 - .38, W / 2 + .38]) box(g, .06, 42 * U + .6, D, M.panel, x, H0 + 21 * U, 0);
    box(g, W + .7, 42 * U + .6, .06, M.panel, 0, H0 + 21 * U, -D / 2 - .1);
    let u = 0; const slots = [];
    const put = (kind, n, h) => {{ for (let i = 0; i < n; i++) {{ slots.push({{ kind, y: H0 + (u + h / 2) * U, h: h * U }}); u += h; }} }};
    put('pw', 2, 2); put('cmp', 7, 2); put('sw', 6, 1); put('cmp', 7, 2); put('pw', 1, 2); u += 2;
    const heroI = 5;   // a low compute tray, so the camera looks down into it
    slots.forEach((s, i) => {{
      if (hero && i === heroI) {{ g.userData.hero = s; return; }}
      const mat = s.kind === 'pw' ? M.pw : s.kind === 'sw' ? M.sw : M.tray;
      faced(g, W, s.h - .03, D - .4, mat, 0, s.y, 0);
      if (s.kind === 'cmp') for (const [x, m] of [[-2.25, M.blue], [-1.95, M.red]]) {{ const f = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, .3, 12), m); f.rotation.x = Math.PI / 2; f.position.set(x, s.y, D / 2 - .05); g.add(f); }}
    }});
    g.userData.slots = slots;
    // coolant manifolds: blue supply and red return, full height at the front left, hoses to every compute tray
    for (const [x, m] of [[-W / 2 - .05, M.blue], [-W / 2 + .3, M.red]]) {{
      const p = new THREE.Mesh(new THREE.CylinderGeometry(.13, .13, 40 * U, 16), m); p.position.set(x, H0 + 20.5 * U, D / 2 + .35); p.castShadow = true; g.add(p); }}
    slots.forEach((s, i) => {{ if (s.kind !== 'cmp' || (hero && i === heroI)) return;
      tube(g, [[-2.25, s.y, D / 2 + .1], [-2.4, s.y - .05, D / 2 + .32], [-W / 2 - .05, s.y + .12, D / 2 + .38]], .045, M.hose);
      tube(g, [[-1.95, s.y, D / 2 + .1], [-1.85, s.y - .1, D / 2 + .42], [-W / 2 + .3, s.y + .12, D / 2 + .42]], .045, M.hose); }});
    // switch cabling: bundles from the ports sweep to the right-hand cable channel
    slots.forEach((s, i) => {{ if (s.kind !== 'sw') return;
      for (let k = 0; k < 9; k++) {{ const x0 = -1.6 + k * .45; tube(g, [[x0, s.y - .03, D / 2 + .05], [x0 + .3, s.y - .4, D / 2 + .5], [W / 2 - .1, s.y - .2 - k * .05, D / 2 + .55], [W / 2 + .1, s.y + 1.5 + k * .1, D / 2 + .4]], .028, k % 3 ? M.cab : M.fib); }} }});
    return g;
  }}
  const hero = rack(true); hero.position.set(0, 0, 0); S.add(hero);
  for (let k = 1; k <= 4; k++) {{ const r = rack(false); r.position.set(-k * 6.6, 0, 0); S.add(r); }}
  for (let k = 0; k <= 4; k++) {{ const r = rack(false); r.position.set(-k * 6.6 - 2, 0, -22); r.rotation.y = Math.PI; S.add(r); }}
  // the hero compute tray, lid off, sliding out: board, 4 accelerators under copper cold plates, 2 CPUs, memory, coolant loop
  const hs = hero.userData.hero, T = new THREE.Group(); hero.add(T); T.position.set(0, hs.y, 0);
  box(T, W, .05, D - .4, M.pan, 0, -hs.h / 2 + .03, 0); box(T, .05, hs.h - .05, D - .4, M.pan, -W / 2 + .03, 0, 0); box(T, .05, hs.h - .05, D - .4, M.pan, W / 2 - .03, 0, 0);
  faced(T, W, hs.h - .03, .12, M.tray, 0, 0, D / 2 - .26);
  box(T, W - .3, .04, D - .8, M.pcb, 0, -hs.h / 2 + .08, -.1);
  const plates = [];
  for (const [x, z] of [[-1.25, 3.2], [1.25, 3.2], [-1.25, .6], [1.25, .6]]) {{
    box(T, 1.9, .05, 2.1, M.pcb, x, -hs.h / 2 + .13, z);
    const cp = box(T, 1.5, .22, 1.7, M.cu, x, -hs.h / 2 + .27, z); plates.push(cp);
    for (let f = 0; f < 6; f++) box(T, 1.3, .03, .05, M.al, x, -hs.h / 2 + .39, z - .6 + f * .24);
    for (const [dx, m] of [[-.4, M.blue], [.4, M.red]]) {{ const n = new THREE.Mesh(new THREE.CylinderGeometry(.06, .06, .18, 10), m); n.position.set(x + dx, -hs.h / 2 + .45, z - .95); T.add(n); }} }}
  for (const x of [-1.25, 1.25]) {{ box(T, 1.0, .18, 1.0, M.al, x, -hs.h / 2 + .2, -2.2);
    for (let k = 0; k < 8; k++) box(T, .05, .3, 1.3, M.dimm, x - .7 + (k > 3 ? 1.4 : 0) + (k % 4) * .1 - .15, -hs.h / 2 + .25, -2.2); }}
  tube(T, [[-2.25, 0, D / 2 - .3], [-2.3, .05, 3.9], [-1.65, .1, 2.25], [-.85, .1, 2.25], [-.85, .1, -.35], [-1.65, .1, -.35], [-2.3, .05, -1.5], [-2.3, .05, -2.6]], .06, M.blue);
  tube(T, [[-1.95, 0, D / 2 - .3], [-1.9, .08, 4.3], [.85, .1, 2.25], [1.65, .1, 2.25], [1.65, .1, -.35], [.85, .1, -.35], [2.2, .08, -1.6], [2.2, .05, -2.6]], .06, M.red);
  for (const [x, m] of [[-2.25, M.blue], [-1.95, M.red]]) {{ const f = new THREE.Mesh(new THREE.CylinderGeometry(.07, .07, .3, 12), m); f.rotation.x = Math.PI / 2; f.position.set(x, 0, D / 2 - .1); T.add(f); }}
  // hall: perforated floor, overhead cable tray and light rows
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(160, 160), M.floor); fl.rotation.x = -Math.PI / 2; fl.receiveShadow = true; S.add(fl);
  box(S, 60, .25, 1.6, M.tray_y, -18, 22.5, 3.5); box(S, 60, .25, 1.6, M.tray_y, -18, 22.5, -10);
  for (let k = 0; k < 7; k++) {{ box(S, .5, .08, 9, M.light, -k * 6.6 + 2, 26, -5); }}
  const key = new THREE.SpotLight(0xfff1de, 2600, 90, .6, .5, 1.6); key.position.set(14, 30, 30); key.target.position.set(-1, 8, 2); key.castShadow = true; key.shadow.mapSize.set(2048, 2048); S.add(key, key.target);
  const rim = new THREE.DirectionalLight(0x7fa8ff, 1.6); rim.position.set(-20, 18, -16); S.add(rim);
  const fill = new THREE.PointLight(0x9fc4ff, 420, 40, 1.8); fill.position.set(-4, 12, 16); S.add(fill);
  S.add(new THREE.HemisphereLight(0x9ab0d8, 0x0c0e14, .35));
  const cam = new THREE.PerspectiveCamera(30, 16 / 9, .1, 400);
  const lines = document.getElementById('{sid}-ln'), els = LBL.map((_, i) => document.getElementById('{sid}-l-' + i));
  const swY = hero.userData.slots.find(s => s.kind === 'sw').y;
  function draw(t) {{ const u = Math.max(0, Math.min(1, (t - T0) / LEN)), e = u * u * (3 - 2 * u);
    T.position.z = 4.6 * Math.min(1, e * 1.25);
    cam.position.set(13 - 1.0 * e, 17 - .4 * e, 38 - 1.8 * e); cam.lookAt(-1.2 + .2 * e, 8.7, 0); cam.updateMatrixWorld();
    R.render(S, cam);
    let svgs = ''; const ys = [250, 470, 690, 880];
    const pr = LBL.map(L => {{ const p = new THREE.Vector3(...L[1]); if (L[0] === 'tray') p.set(-.2, hs.y + .35, T.position.z + 2.2); if (L[0] === 'sw') p.y = swY; p.project(cam); return [(p.x + 1) / 2 * 1920, (1 - p.y) / 2 * 1080]; }});
    const order = pr.map((p, i) => [p[1], i]).sort((a, b) => a[0] - b[0]).map(a => a[1]);   // label column follows the parts top to bottom
    LBL.forEach((L, i) => {{ const [x, y] = pr[i], ly = ys[order.indexOf(i)], lx = 470;
      const el = els[i]; el.style.top = (ly - 44) + 'px'; el.style.left = '70px';
      const show = Math.max(0, Math.min(1, (t - T0 - .3 - i * .25) / .45)); el.style.opacity = show;
      svgs += `<g opacity="${{show}}"><polyline points="${{lx}},${{ly}} ${{lx + 40}},${{ly}} ${{x}},${{y}}" fill="none" stroke="#f3e6c8" stroke-width="2.4"/>` +
              `<circle cx="${{x}}" cy="${{y}}" r="9" fill="#0b0e15" stroke="#f3c96a" stroke-width="3.5"/><circle cx="${{x}}" cy="${{y}}" r="3.5" fill="#f3c96a"/></g>`; }});
    lines.innerHTML = svgs; }}
  const P = {{ t: T0 }}; tl.fromTo(P, {{ t: T0 }}, {{ t: T0 + LEN, duration: LEN, ease: 'none', immediateRender: true, onUpdate: () => draw(P.t) }}, T0);
  draw(T0);
  if (window.__elReady) window.__elReady('rack'); else (window.__elPending = window.__elPending || []).push('rack');
}})();"""
    return html, js


GATES = ["rack"]
CSS = UI_CSS
