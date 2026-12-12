"""Director's cut V2 storyboard stills (A, E, B, D). Planning artefact: writes pages and PNGs, touches no production
code or V1 file.

  python3 board.py OUT_DIR [shot ...]       # pages → OUT_DIR/pages, stills → OUT_DIR/*.png (2560×1440)

3D shots render the plate studio's models (production/studio3d.js) in live perspective worlds (sb3d.js); the ledger
and desk shots are HTML/CSS, as they would be built. Every still carries the caption the narration speaks at that
moment and the film's labelling badge, so the sync can be judged.
"""
from __future__ import annotations

import base64
import io
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageOps

HERE = Path(__file__).resolve().parent
EP = HERE.parents[1]
sys.path.insert(0, str(EP / "production"))
import common as C  # noqa: E402

WS = EP.parents[2] / "projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/hyperframes"
GOLD = "#f2c66d"

# id: (time s, caption with *highlight*, badge kind, badge text)
SHOTS = {
    "E": (430.2, "it shows the sheer *scale* of", "FORECAST", "ECB FSR Nov 2026 · analysts' estimates to 2030 · illustration, not to scale"),
    "A1": (450.6, "imagine a *simplified* AI economy.", "EXPLAINER", "A simplified model · fictional companies"),
    "A2": (457.0, "A semiconductor manufacturer produces advanced computing *chips.*", "EXPLAINER", "A simplified model · fictional companies"),
    "A3": (461.0, "A cloud computing company *purchases* those", "EXPLAINER", "A simplified model · fictional companies"),
    "A3b": (463.6, "chips and *installs* them inside a", "EXPLAINER", "A simplified model · fictional companies"),
    "A4": (477.2, "businesses and individual customers *pay*", "EXPLAINER", "A simplified model · fictional companies"),
    "A5": (489.4, "only the final customers bring in new revenue from *outside.*", "EXPLAINER", "A simplified model · fictional companies"),
    "A6": (512.1, "AI developers attract more *customers.*", "EXPLAINER", "A simplified model · fictional companies · levels illustrative"),
    "A7": (526.5, "Imagine a chip manufacturer investing *$1 billion*", "EXPLAINER", "The marked billion · the stripe marks the chip maker's own money"),
    "A8": (543.0, "purchases more chips from the *original* manufacturer.", "EXPLAINER", "The marked billion · the stripe marks the chip maker's own money"),
    "A9": (576.0, "and on the *orders* it expected.", "EXPLAINER", "A simplified model · fictional companies"),
    "A10": (692.0, "And expectations can change *frighteningly* quickly.", "EXPLAINER", "A simplified model · metaphor, not to scale"),
    "B1": (1047.5, "A railway connecting *productive* cities may", "EXPLAINER", "Generic railways · an analogy"),
    "B2": (1059.6, "insufficient *demand* may become a financial disaster.", "EXPLAINER", "Generic railways · an analogy"),
    "B3": (1064.6, "So, is the AI bubble *bigger* than the dot-com bubble?", "EXPLAINER", "The evidence in this film · ECB FSR Nov 2026 · IMF GFSR Oct 2026"),
    "B4": (1070.6, "it is *probably bigger*,", "ESTIMATE", "ECB FSR Nov 2026 (research cited: NBER WP 35865) · internet boom 1.1 %, same source"),
    "B5": (1096.6, "And whether it is a bubble at all depends on the *returns.*", "EXPLAINER", "The evidence in this film · ECB FSR Nov 2026 · IMF GFSR Oct 2026"),
    "D1": (1378.9, "The dot-com generation learned that lesson the *hard way.*", "RECREATION", "Fictional 1999 brokerage page · Nasdaq fall from daily closes (DATA)"),
    "D2": (1383.4, "learn it *differently* remains one of", "RECREATION", "Fictional 1999 brokerage page · Nasdaq fall from daily closes (DATA)"),
    "D3": (1393.2, "*Decoding* the present.", "", ""),
}
THREE_D = ["E", "A1", "A2", "A3", "A3b", "A4", "A5", "A6", "A7", "A8", "A9", "A10", "B1", "B2", "D2", "D3"]
BADGE = {"FORECAST": C.BRASS, "ESTIMATE": C.TEAL, "EXPLAINER": "#1f7a78", "RECREATION": C.ILLUS, "DATA": "#1f7a78"}

CAP_CSS = """.cap{position:absolute;left:0;right:0;bottom:60px;display:flex;justify-content:center}
.cap div{max-width:80%;text-align:center;background:rgba(20,33,61,.82);border-radius:12px;padding:14px 28px;font:700 46px Inter;line-height:1.4;color:#F8FAFC}
.cap b{color:#f2c66d}"""


def chrome(sid: str) -> str:
    t, cap, kind, text = SHOTS[sid]
    cap = cap.replace("*", "<b>", 1).replace("*", "</b>", 1)
    b = (f'<div class="etag" style="left:56px;top:44px"><b style="background:{BADGE[kind]}">{kind}</b><span>{text}</span></div>' if kind else "")
    return b + f'<div class="cap"><div>{cap}</div></div>'


def data_url(p: Path) -> str:
    buf = io.BytesIO(); Image.open(p).convert("RGB").save(buf, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def page(sid: str, body: str, extra_css: str = "", data_page: str = "") -> str:
    return f"""<!doctype html><html><head><meta charset="utf-8"><base href="{WS.as_uri()}/">
<style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#05060a}}{C.CSS}{CAP_CSS}
canvas{{position:absolute;left:0;top:0}}#labels{{position:absolute;inset:0}}{extra_css}</style></head>
<body data-page="{data_page}">{body}</body></html>"""


def three_page(sid: str, tex: str) -> str:
    js = (EP / "production/studio3d.js").as_uri()
    body = (f'<canvas id="c"></canvas><canvas id="o" style="display:none"></canvas><div id="labels"></div>{chrome(sid)}'
            f'<div style="position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 75% 70% at 50% 50%,rgba(0,0,0,0) 60%,rgba(0,0,0,.45) 100%)"></div>'
            f'<script src="vendor/three.min.js"></script><script src="{js}"></script><script src="{(HERE / "sb3d.js").as_uri()}"></script><script src="{(HERE / "sb3d_r2.js").as_uri()}"></script>'
            f'<script>renderShot({sid!r}).catch(e => {{ document.title = "ERR " + e; console.error(e); window.__done = true; }});</script>')
    return page(sid, body, data_page=tex if sid in ("D2", "D3") else "")


# ── the ledger (B3–B5): an open book on a lamp-lit desk, CSS 3D ─────────────────────────────────────────────────
INK = "#1b2a4a"
LEDGER_CSS = f"""
.desk{{position:absolute;inset:0;background:radial-gradient(ellipse 60% 55% at 46% 40%,#5a3a22 0%,#2a1a10 55%,#0c0806 100%)}}
.grain{{position:absolute;inset:0;opacity:.35;background:repeating-linear-gradient(93deg,rgba(0,0,0,.18) 0 2px,rgba(0,0,0,0) 2px 9px),repeating-linear-gradient(91deg,rgba(255,220,170,.05) 0 1px,rgba(0,0,0,0) 1px 23px)}}
.stage{{position:absolute;left:0;top:0;width:1920px;height:1080px;perspective:2200px;perspective-origin:50% 0%}}
.book{{position:absolute;transform-style:preserve-3d}}
.cover{{position:absolute;inset:-26px -30px;border-radius:10px;background:linear-gradient(160deg,#4a2418,#2a120c 60%,#1a0a06);box-shadow:0 60px 120px rgba(0,0,0,.75)}}
.pg{{position:absolute;top:0;height:100%;background:linear-gradient(90deg,#efe3c6,#f6ecd4 30%,#f3e7cb 85%,#ddcca8);overflow:hidden}}
.pg.l{{left:0;width:50%;border-radius:4px 0 0 4px;box-shadow:inset -40px 0 50px -30px rgba(70,40,10,.55)}}
.pg.r{{right:0;width:50%;border-radius:0 4px 4px 0;box-shadow:inset 40px 0 50px -30px rgba(70,40,10,.55)}}
.rule{{position:absolute;left:0;right:0;top:0;bottom:0;background:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0 63px,rgba(90,120,170,.28) 63px 65px)}}
.margin{{position:absolute;top:0;bottom:0;width:3px;background:rgba(180,60,50,.45)}}
.emb{{font:800 30px Fraunces;letter-spacing:.32em;color:#e8dcc0;text-shadow:-1px -1px 0 rgba(255,255,255,.7),1px 1px 1px rgba(80,50,20,.45)}}
.gilt{{font:800 28px Fraunces;letter-spacing:.3em;background:linear-gradient(180deg,#ffe8a8,#c8902a 55%,#8a5a10);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 1px 0 rgba(0,0,0,.6))}}
.ink{{font-family:'Liberation Serif';font-style:italic;color:{INK};text-shadow:0 0 .6px {INK}}}
.type{{font:600 40px Fraunces;color:#2a2018}}
.lamp{{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 55% 50% at 38% 30%,rgba(255,210,140,.28),rgba(255,180,90,0) 70%),radial-gradient(ellipse 120% 90% at 50% 50%,rgba(0,0,0,0) 45%,rgba(0,0,0,.6) 100%)}}
"""


def nib(x, y, rot=-38, s=1.0) -> str:
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;overflow:visible" width="10" height="10"><g transform="rotate({rot}) scale({s})">'
            f'<path d="M0,0 L-10,-40 Q0,-56 10,-40 Z" fill="#c8a050" stroke="#3a2a10" stroke-width="2"/><path d="M0,0 L0,-34" stroke="#3a2a10" stroke-width="1.5"/>'
            f'<circle cx="0" cy="-30" r="3" fill="#3a2a10"/><rect x="-14" y="-260" width="28" height="210" rx="12" fill="#14100c"/>'
            f'<rect x="-14" y="-110" width="28" height="12" fill="#c8a050"/></g></svg>')


def chart1(x, y, w=380) -> str:   # >3 % vs 1.1 % of US output a year, in ink
    h3, h1 = 3.0 * 52, 1.1 * 52
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px" width="{w}" height="260"><defs><pattern id="ht" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            f'<line x1="0" y1="0" x2="0" y2="8" stroke="{INK}" stroke-width="2"/></pattern></defs>'
            f'<line x1="10" y1="200" x2="{w - 20}" y2="200" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="50" y="{200 - h3}" width="90" height="{h3}" fill="url(#ht)" stroke="{INK}" stroke-width="2.5" stroke-dasharray="6 4"/>'
            f'<rect x="210" y="{200 - h1}" width="90" height="{h1}" fill="{INK}" fill-opacity=".18" stroke="{INK}" stroke-width="2.5"/>'
            f'<text x="95" y="{190 - h3}" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="30" fill="{INK}">&gt;3%</text>'
            f'<text x="255" y="{190 - h1}" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="30" fill="{INK}">1.1%</text>'
            f'<text x="95" y="228" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="18" fill="{INK}">AI, 2025–32 (est.)</text>'
            f'<text x="255" y="228" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="18" fill="{INK}">internet, 1996–2003</text>'
            f'<text x="10" y="254" font-family="Inter" font-size="16" fill="{INK}" fill-opacity=".75">investment, % of US output a year · ESTIMATE</text></svg>')


def chart2(x, y) -> str:      # earnings rising with prices (illustrative)
    bars = "".join(f'<rect x="{30 + i * 58}" y="{170 - p}" width="20" height="{p}" fill="none" stroke="{INK}" stroke-width="2.5"/>'
                   f'<rect x="{52 + i * 58}" y="{170 - e}" width="20" height="{e}" fill="{INK}" fill-opacity=".35" stroke="{INK}" stroke-width="2"/>'
                   for i, (p, e) in enumerate([(60, 44), (84, 66), (104, 88), (130, 116)]))
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px" width="330" height="220"><line x1="20" y1="170" x2="280" y2="170" stroke="{INK}" stroke-width="2"/>{bars}'
            f'<text x="20" y="198" font-family="Liberation Serif" font-style="italic" font-size="22" fill="{INK}">prices ▯ · earnings ▮ · illustrative</text></svg>')


def chart3(x, y) -> str:
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px" width="360" height="220"><defs><pattern id="h3" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
            f'<line x1="0" y1="0" x2="0" y2="10" stroke="#8a2a20" stroke-width="2"/></pattern></defs>'
            f'<rect x="20" y="20" width="150" height="70" fill="none" stroke="{INK}" stroke-width="2.5"/><text x="95" y="62" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="24" fill="{INK}">on the books</text>'
            f'<rect x="20" y="104" width="150" height="70" fill="url(#h3)" stroke="#8a2a20" stroke-width="2.5" stroke-dasharray="7 5"/><text x="95" y="196" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="22" fill="#8a2a20">some hard to see</text>'
            f'<path d="M210,60 q30,0 34,40 q4,40 40,44" fill="none" stroke="{INK}" stroke-width="2"/><text x="190" y="30" font-family="Liberation Serif" font-style="italic" font-size="22" fill="{INK}">borrowing</text></svg>')


ENTRIES = [("As an investment boom", "probably bigger", "measured against the economy, if current plans go ahead"),
           ("As a bubble in share prices", "the evidence is weaker", "today's leaders earn real profits"),
           ("As a risk to the financial system", "different", "more borrowing, some hard to see · IMF: banks expected to remain broadly resilient")]


def ledger_book(n_entries: int, engraving: str, pen: tuple | None, blank: bool) -> str:
    W, H = 1560, 1000
    rows = ""
    for i, (a, v, note) in enumerate(ENTRIES[:n_entries]):
        top = 200 + i * 205
        rows += (f'<div class="ink" style="position:absolute;left:70px;top:{top}px;font-size:34px;width:440px">{a} —</div>'
                 f'<div class="ink" style="position:absolute;left:110px;top:{top + 54}px;font-size:52px;font-weight:700">{v}</div>'
                 f'<div class="ink" style="position:absolute;left:112px;top:{top + 120}px;font-size:22px;width:400px;opacity:.85">{note}</div>')
    if blank:
        rows += (f'<div class="type" style="position:absolute;left:70px;top:820px;font-size:40px">Returns:</div>'
                 f'<div style="position:absolute;left:250px;top:858px;width:480px;border-bottom:3px solid {INK};opacity:.7"></div>')
    left = (f'<div class="pg l"><div class="rule"></div><div class="margin" style="left:96px"></div>'
            f'<div class="emb" style="position:absolute;left:0;right:0;top:46px;text-align:center">THE EPOCH LEDGER</div>'
            f'<img src="{engraving}" style="position:absolute;left:70px;top:150px;width:640px;height:400px;object-fit:cover;mix-blend-mode:multiply;opacity:.9;border:2px solid #5a4a30"/>'
            f'<div class="ink" style="position:absolute;left:70px;top:566px;font-size:24px;width:640px">Two railways. One pays its way; one does not. (an analogy)</div>'
            + ((chart1(150, 650) if n_entries >= 1 else "") if n_entries < 3 else   # B5: all three charts in one row under the engraving
               (f'<div style="position:absolute;left:10px;top:640px;transform:scale(.8);transform-origin:0 0">{chart1(0, 0)}</div>'
                f'<div style="position:absolute;left:330px;top:650px;transform:scale(.7);transform-origin:0 0">{chart2(0, 0)}</div>'
                f'<div style="position:absolute;left:540px;top:650px;transform:scale(.7);transform-origin:0 0">{chart3(0, 0)}</div>')) + '</div>')
    right = (f'<div class="pg r"><div class="rule"></div><div class="margin" style="left:46px"></div>'
             f'<div class="type" style="position:absolute;left:70px;top:70px;width:640px;line-height:1.2">Is the AI bubble bigger than the dot-com bubble?</div>'
             + rows + (chart2(480, 395) if n_entries == 2 else "") + '</div>')
    pen_html = nib(*pen) if pen else ""
    return (f'<div class="book" style="left:180px;top:60px;width:{W}px;height:{H}px">'
            f'<div class="cover"><div class="gilt" style="position:absolute;left:0;right:0;top:-2px;text-align:center;font-size:20px;line-height:26px">THE EPOCH LEDGER</div></div>'
            f'{left}{right}<div style="position:absolute;left:{W / 2 - 3}px;top:0;bottom:0;width:6px;background:linear-gradient(90deg,rgba(60,30,10,.5),rgba(255,255,255,.15),rgba(60,30,10,.5))"></div>{pen_html}</div>')


def ledger_shot(sid: str, engraving: str) -> str:
    if sid == "B3":   # just after the crane-back: the engraving on the page, the question typeset; the book tilted away
        book, tf = ledger_book(0, engraving, None, False), "rotateX(34deg) translateY(40px) scale(.92)"
    elif sid == "B4":  # close on entry 1 and its margin chart, the nib finishing the stroke
        book, tf = ledger_book(1, engraving, (1270, 330, 34, 1.1), False), "rotateX(26deg) scale(1.55) translate(-240px,40px)"
    else:              # wide: three entries, the blank "Returns:" line, the nib hovering
        book, tf = ledger_book(3, engraving, (1330, 860, 40, 1.0), True), "rotateX(30deg) translateY(-10px) scale(.86)"
    body = (f'<div class="desk"></div><div class="grain"></div><div class="stage"><div style="position:absolute;inset:0;transform:{tf};transform-origin:50% 0%;transform-style:preserve-3d">{book}</div></div>'
            f'<div class="lamp"></div>{chrome(sid)}<script>document.fonts.ready.then(() => window.__done = true)</script>')
    return page(sid, body, LEDGER_CSS)


def engraving_from(png: Path) -> str:
    """the B1 railway still as an engraving: luminance against a diagonal line screen, ink on paper"""
    im = ImageOps.autocontrast(Image.open(png).convert("L").resize((1280, 720)), cutoff=2)
    W, H = im.size; out = Image.new("RGB", (W, H)); px, op = im.load(), out.load()
    for y in range(H):
        for x in range(W):
            v = px[x, y] / 255
            s = .5 + .5 * math.sin((x + y) * .9) * (1 if (x // 3 + y // 3) % 2 else .8)
            op[x, y] = (27, 42, 74) if v < s * .85 + .05 else (244, 234, 213)
    buf = io.BytesIO(); out.save(buf, "PNG"); return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def desk_shot(sid: str, page_png: str, paper_png: str) -> str:   # D1: the page on the 2002 newspaper, a corner lifting
    body = (f'<div class="desk" style="background:radial-gradient(ellipse 70% 60% at 60% 40%,#4a3426,#1a120c 70%,#080504)"></div><div class="grain"></div>'
            f'<div class="stage" style="perspective:1800px"><div style="position:absolute;left:180px;top:90px;width:1580px;transform:rotateX(38deg) rotateZ(-4deg);transform-style:preserve-3d">'
            f'<img src="{paper_png}" style="position:absolute;left:0;top:0;width:1500px;filter:sepia(.25) brightness(.85);box-shadow:0 40px 90px rgba(0,0,0,.7)"/>'
            f'<div style="position:absolute;left:180px;top:250px;width:1240px;transform-style:preserve-3d">'
            f'<img src="{page_png}" style="position:absolute;left:0;top:0;width:1240px;filter:sepia(.35) brightness(.95)"/>'
            f'<div style="position:absolute;left:880px;top:0;width:360px;height:488px;transform-origin:0 50%;transform:rotateY(-38deg) rotateX(-6deg);'
            f'background:url({page_png}) -880px 0/1240px auto;filter:sepia(.35) brightness(1.08);box-shadow:-30px 30px 60px rgba(0,0,0,.45)"></div></div></div></div>'
            f'<div style="position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,214,150,.0) 30%,rgba(255,214,150,.22) 45%,rgba(255,214,150,0) 60%)"></div>'
            f'<div class="lamp" style="background:radial-gradient(ellipse 120% 90% at 50% 50%,rgba(0,0,0,0) 45%,rgba(0,0,0,.65) 100%)"></div>{chrome(sid)}'
            f'<script>document.fonts.ready.then(() => window.__done = true)</script>')
    return page(sid, body, LEDGER_CSS)


def main():
    out = Path(sys.argv[1]); want = sys.argv[2:] or list(SHOTS)
    pages = out / "pages"; pages.mkdir(parents=True, exist_ok=True)
    tex = Path(__file__).resolve()  # placeholder for type checkers
    src = out / "src"
    page_png, paper_png = data_url(src / "page1999.png"), data_url(src / "paper2002.png")
    first = [s for s in want if s in THREE_D]
    for s in first:
        (pages / f"{s}.html").write_text(three_page(s, page_png))
    if "B3" in want or "B4" in want or "B5" in want:   # the engraving's source: B1 without labels, badge or caption
        (pages / "B1clean.html").write_text(three_page("B1", page_png).replace("</style>", ".etag,.cap,#labels{display:none}</style>"))
        first = first + ["B1clean"]
    if first:
        subprocess.run(["node", str(HERE / "shoot.mjs"), str(out), *[str(pages / f"{s}.html") for s in first]], check=True)
    later = [s for s in want if s not in THREE_D]
    if later:
        eng = engraving_from(out / "B1clean.png")
        for s in later:
            (pages / f"{s}.html").write_text(desk_shot(s, page_png, paper_png) if s == "D1" else ledger_shot(s, eng))
        subprocess.run(["node", str(HERE / "shoot.mjs"), str(out), *[str(pages / f"{s}.html") for s in later]], check=True)
    _ = tex


if __name__ == "__main__":
    main()
