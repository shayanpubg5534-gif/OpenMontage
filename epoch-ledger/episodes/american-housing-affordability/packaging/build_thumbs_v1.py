#!/usr/bin/env python3
"""Episode 006 (American housing affordability): Phase 3 thumbnail previews.

    python3 build_thumbs.py            # -> previews/thumb_{A,B,C}_1920.png, _1280.jpg, mobile sheets

Every visual element is drawn here as original vector art, except the people: Open Peeps (CC0, Pablo Stanley) via the
production character layer (peeps_thumb.py → work/peeps). Fonts: Inter Display (OFL), Fraunces (OFL), in fonts/.
No numbers appear on the thumbnails except the two years on concept B (context labels, not claims).
Original implementation.
"""
from __future__ import annotations

import random
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORK, OUT = HERE / "work", HERE / "previews" / "v1"
STILL = HERE.parents[2] / "scripts" / "still.mjs"
W, H = 1920, 1080

INK, NAVY, GOLD, CREAM, WARM = "#14213d", "#0d1830", "#f0b545", "#f4ead5", "#ffc56b"

HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'ID';font-weight:900;src:url(../fonts/InterDisplay-Black.otf)}}
@font-face{{font-family:'ID';font-weight:800;src:url(../fonts/InterDisplay-ExtraBold.otf)}}
@font-face{{font-family:Fraunces;font-weight:800;src:url(../fonts/fraunces-latin-800-normal.woff2)}}
@font-face{{font-family:Fraunces;font-weight:600;src:url(../fonts/fraunces-latin-600-normal.woff2)}}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#000}}
svg{{display:block}}
.h{{font-family:'ID';font-weight:900;letter-spacing:-4px}}
.s{{font-family:Fraunces;font-weight:800}}
</style></head><body>"""

FILTERS = """
<radialGradient id="halo"><stop offset="0" stop-color="#ffcf7a" stop-opacity=".55"/><stop offset=".45" stop-color="#ffb24d" stop-opacity=".22"/>
  <stop offset="1" stop-color="#ff9a3d" stop-opacity="0"/></radialGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="7"/>
  <feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .07 0"/>
</filter>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="tshadow" x="-10%" y="-10%" width="130%" height="140%">
  <feDropShadow dx="0" dy="8" stdDeviation="10" flood-color="#000" flood-opacity=".55"/></filter>
<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="60%" stop-color="#000" stop-opacity="0"/>
  <stop offset="100%" stop-color="#000" stop-opacity=".55"/></radialGradient>
"""

FINISH = f'<rect width="{W}" height="{H}" fill="url(#vig)"/><rect width="{W}" height="{H}" filter="url(#grain)"/>'


def peep(name: str, x: float, y_feet: float, h: float, flip: bool = False) -> str:
    """Open Peeps figure placed by its feet line; standing canvases are 1203x3315, sitting 1671x2524."""
    sitting = "mid-2" in name
    vw, vh = (1671, 2524) if sitting else (1203, 3315)
    w = h * vw / vh
    tr = f' transform="translate({2 * x + w} 0) scale(-1 1)"' if flip else ""
    return f'<g{tr}><image href="../work/peeps/{name}.svg" x="{x}" y="{y_feet - h}" width="{w}" height="{h}"/></g>'


def house(x: float, y: float, s: float, wall: str, roof: str, lit: bool, trim: str = "#2a2320") -> str:
    """A simple gabled family house, base-left at (x, y), width 400*s. Windows glow when lit."""
    win = WARM if lit else "#3b4a60"
    g = [f'<g transform="translate({x} {y}) scale({s})">']
    if lit:
        g.append('<ellipse cx="200" cy="-140" rx="420" ry="330" fill="url(#halo)"/>')
    g += [f'<rect x="282" y="-330" width="44" height="110" fill="{trim}"/>',                       # chimney
          f'<rect x="20" y="-200" width="360" height="200" fill="{wall}"/>',
          f'<rect x="20" y="-200" width="120" height="200" fill="#000" opacity=".10"/>',
          f'<polygon points="-12,-196 200,-352 412,-196" fill="{roof}"/>',
          f'<polygon points="-12,-196 200,-352 200,-330 14,-196" fill="#fff" opacity=".08"/>',
          f'<rect x="168" y="-120" width="64" height="120" fill="{trim}"/>',                         # door
          f'<circle cx="220" cy="-58" r="4" fill="{GOLD}"/>']
    for wx in (60, 262):
        g.append(f'<rect x="{wx}" y="-150" width="78" height="64" fill="{win}"/>')
        g.append(f'<path d="M{wx + 39} -150 v64 M{wx} -118 h78" stroke="{trim}" stroke-width="6"/>')
        g.append(f'<rect x="{wx}" y="-150" width="78" height="64" fill="none" stroke="{trim}" stroke-width="8"/>')
        if lit:
            g.append(f'<rect x="{wx - 10}" y="-160" width="98" height="84" fill="{WARM}" opacity=".45" filter="url(#soft)"/>')
    g.append('</g>')
    return "".join(g)


# ── A · OUT OF REACH ──────────────────────────────────────────────────────────────────────────────────────────────
def concept_a() -> str:
    r = random.Random(6)
    cx, base, top = 1390, 1000, 470
    bundles, y, n = [], base, 0
    while y > top + 6:
        bw = 440 + r.uniform(-14, 14)
        dx = r.uniform(-16, 16)
        x0 = cx - bw / 2 + dx
        bundles.append(
            f'<g><rect x="{x0}" y="{y - 46}" width="{bw}" height="46" rx="4" fill="#5d7f5a"/>'
            f'<rect x="{x0}" y="{y - 46}" width="{bw}" height="9" rx="3" fill="#8fb183"/>'
            f'<rect x="{x0}" y="{y - 46}" width="{bw * .22}" height="46" fill="#000" opacity=".16"/>'
            f'<rect x="{x0 + bw * .5 - 34}" y="{y - 46}" width="68" height="46" fill="#e8d9ad"/>'
            f'<rect x="{x0 + bw * .5 - 34}" y="{y - 46}" width="68" height="9" fill="#f6ecca"/>'
            f'<path d="M{x0 + 10} {y - 23} H{x0 + bw - 10}" stroke="#3f5a3d" stroke-width="2" opacity=".5"/></g>')
        y -= 46
        n += 1
    tower_top = y
    ladder_top = 640
    lx0, lx1 = 1060, 1150
    rungs = "".join(f'<path d="M{lx0 + (lx1 - lx0) * (1 - (yy - ladder_top) / (base - ladder_top)) * 0 + 0} 0"/>' for yy in [])
    # ladder leaning on the tower, ending far below the house
    lad = [f'<g stroke="#c08a4a" stroke-width="16" stroke-linecap="round">',
           f'<line x1="990" y1="{base}" x2="1150" y2="{ladder_top}"/>', f'<line x1="1080" y1="{base + 6}" x2="1218" y2="{ladder_top + 20}"/>']
    for k in range(1, 8):
        t = k / 8
        ya, yb = base + (ladder_top - base) * t, base + 6 + (ladder_top + 20 - base - 6) * t
        xa, xb = 990 + 160 * t, 1080 + 138 * t
        lad.append(f'<line x1="{xa}" y1="{ya}" x2="{xb}" y2="{yb}" stroke-width="11"/>')
    lad.append('</g>')
    return f"""{HEAD}<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{FILTERS}
<linearGradient id="skyA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1428"/><stop offset=".55" stop-color="#1d3360"/>
<stop offset=".82" stop-color="#6e4f63"/><stop offset=".93" stop-color="#d98a45"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#skyA)"/>
<g fill="#fff" opacity=".55">{''.join(f'<circle cx="{r.uniform(900, 1900):.0f}" cy="{r.uniform(20, 420):.0f}" r="{r.uniform(1, 2.6):.1f}"/>' for _ in range(40))}</g>
<path d="M0 960 Q300 930 620 952 T1300 944 T1920 950 V1080 H0Z" fill="#162034"/>
<rect y="{base}" width="{W}" height="{H - base}" fill="#0c1322"/>
<ellipse cx="{cx}" cy="{base + 6}" rx="300" ry="22" fill="#000" opacity=".5"/>
{''.join(bundles)}
{house(cx - 210, tower_top + 2, 1.05, "#f1e2c2", "#8c3a28", True)}
{''.join(lad)}
{peep("buyer_resting-1_Concerned", 760, base + 8, 470)}
<g class="h" filter="url(#tshadow)"><text x="92" y="250" font-size="210" fill="#fff">OUT OF</text>
<text x="86" y="470" font-size="250" fill="{GOLD}">REACH</text></g>
{FINISH}</svg></body></html>"""


# ── B · THE PRICE OF HOME (then / now: two different houses) ───────────────────────────────────────────────────────
def concept_b() -> str:
    tear = "M960 0 " + " ".join(f"L{960 + (14 if k % 2 else -14) + (k * 7 % 9) - 4} {k * 45}" for k in range(1, 25)) + " L960 1080"
    left = f"""<g clip-path="url(#L)">
<rect width="980" height="1080" fill="url(#skyL)"/>
<circle cx="840" cy="560" r="80" fill="#fff3c9" opacity=".8"/>
<rect y="760" width="980" height="320" fill="#8f9a4b"/><rect y="760" width="980" height="14" fill="#a7b25e"/>
<path d="M0 1080 L380 760 H470 L320 1080Z" fill="#d8c9a3" opacity=".75"/>
<g transform="translate(130 790)">
  <rect x="0" y="-150" width="560" height="150" fill="#f2e6cc"/><rect x="0" y="-60" width="560" height="60" fill="#a5553a"/>
  <polygon points="-30,-146 280,-250 590,-146" fill="#6b4a3a"/>
  <rect x="70" y="-120" width="110" height="64" fill="#fff6dc"/><rect x="380" y="-120" width="110" height="64" fill="#fff6dc"/>
  <path d="M125 -120 v64 M435 -120 v64" stroke="#6b4a3a" stroke-width="6"/>
  <rect x="250" y="-110" width="58" height="110" fill="#3f6f63"/></g>
<g transform="translate(800 830)"><rect x="-6" y="-30" width="12" height="150" fill="#5a4030"/>
  <rect x="-110" y="-118" width="220" height="96" rx="6" fill="#fbf3dc" stroke="#5a4030" stroke-width="6"/>
  <text x="0" y="-48" text-anchor="middle" class="h" font-size="64" fill="#a5302a" style="letter-spacing:0">SOLD</text></g>
<rect width="980" height="1080" fill="#e2a24a" opacity=".16"/>
{peep("saver_walking-1_Calm", 470, 1050, 400)}
</g>"""
    right = f"""<g clip-path="url(#R)">
<rect x="940" width="980" height="1080" fill="url(#skyR)"/>
<rect x="940" y="800" width="980" height="280" fill="#2a3442"/>
<g transform="translate(1210 860) scale(.9)">
  <rect x="0" y="-330" width="600" height="330" fill="#8e9aab"/><rect x="0" y="-330" width="260" height="330" fill="#7b889a"/>
  <polygon points="-24,-326 130,-450 410,-450 624,-326" fill="#39424f"/>
  <rect x="300" y="-300" width="250" height="120" fill="#c9d4e2"/><rect x="40" y="-280" width="170" height="100" fill="#c9d4e2"/><path d="M300 -240 h250 M425 -300 v120" stroke="#39424f" stroke-width="6"/>
  <rect x="300" y="-150" width="250" height="150" fill="#5b6778"/><rect x="60" y="-140" width="120" height="140" fill="#2f3743"/></g>
<g transform="translate(1560 910)"><rect x="-7" y="-40" width="14" height="190" fill="#1d232c"/>
  <rect x="-150" y="-150" width="300" height="120" rx="6" fill="#f2f4f7" stroke="#1d232c" stroke-width="7"/>
  <text x="0" y="-68" text-anchor="middle" class="h" font-size="54" fill="#b0302a" style="letter-spacing:0">FOR SALE</text></g>
<rect x="940" width="980" height="1080" fill="#3a5e9a" opacity=".14"/>
{peep("buyer_crossed_arms-1_Concerned", 1030, 1050, 400)}
</g>"""
    return f"""{HEAD}<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{FILTERS}
<linearGradient id="skyL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d79a"/><stop offset="1" stop-color="#eab06a"/></linearGradient>
<linearGradient id="skyR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2640"/><stop offset="1" stop-color="#4a5b76"/></linearGradient>
<clipPath id="L"><path d="{tear} L0 1080 L0 0Z"/></clipPath><clipPath id="R"><path d="{tear} L1920 1080 L1920 0Z"/></clipPath></defs>
{left}{right}
<path d="{tear}" stroke="{CREAM}" stroke-width="10" fill="none"/>
<g class="h" filter="url(#tshadow)" text-anchor="middle">
<text x="480" y="210" font-size="168" fill="{INK}" style="filter:none">SAME</text><text x="480" y="370" font-size="168" fill="{INK}">DREAM.</text>
<text x="1440" y="210" font-size="168" fill="#fff">NEW</text><text x="1440" y="370" font-size="168" fill="{GOLD}">PRICE.</text></g>
<g class="s" font-size="78" text-anchor="middle"><text x="170" y="1035" fill="{INK}" opacity=".85">1970</text>
<text x="1730" y="1030" fill="#fff" opacity=".9">2025</text></g>
{FINISH}</svg></body></html>"""


# ── C · YEARS OF SAVING (modelled down-payment clock as a metaphor; no figures) ────────────────────────────────────
def concept_c() -> str:
    r = random.Random(3)
    cx, top, mid, bot = 1230, 110, 560, 1010
    glass = (f"M{cx - 300} {top} H{cx + 300} C{cx + 300} {top + 260} {cx + 40} {mid - 60} {cx + 26} {mid} "
             f"C{cx + 40} {mid + 60} {cx + 300} {bot - 260} {cx + 300} {bot} H{cx - 300} "
             f"C{cx - 300} {bot - 260} {cx - 40} {mid + 60} {cx - 26} {mid} C{cx - 40} {mid - 60} {cx - 300} {top + 260} {cx - 300} {top}Z")
    coins_top = "".join(
        f'<ellipse cx="{cx + r.uniform(-210, 210) * (1 - (yy - 250) / 330):.0f}" cy="{yy:.0f}" rx="22" ry="8" fill="{GOLD}" stroke="#a8721f" stroke-width="3"/>'
        for yy in [r.uniform(250, 500) for _ in range(70)])
    stream = "".join(f'<circle cx="{cx + r.uniform(-4, 4):.0f}" cy="{yy}" r="{r.uniform(5, 8):.0f}" fill="{GOLD}"/>' for yy in range(560, 860, 16))
    # the half-built golden house in the lower bulb: walls rising, no roof yet
    hb = f"""<g transform="translate({cx - 150} 992)">
<path d="M-40 0 Q150 -40 340 0Z" fill="#c98f2c"/>
<rect x="10" y="-130" width="280" height="130" fill="{GOLD}"/><rect x="10" y="-130" width="90" height="130" fill="#000" opacity=".12"/>
<rect x="120" y="-80" width="56" height="80" fill="#8a5a17"/>
<rect x="196" y="-110" width="60" height="44" fill="#8a5a17"/>
<path d="M0 -136 L150 -230 L300 -136" fill="none" stroke="{GOLD}" stroke-width="10" stroke-dasharray="22 18" opacity=".85"/></g>"""
    return f"""{HEAD}<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{FILTERS}
<radialGradient id="bgC" cx="66%" cy="55%" r="70%"><stop offset="0" stop-color="#3a3350"/><stop offset=".5" stop-color="#1a2240"/><stop offset="1" stop-color="#0a1024"/></radialGradient>
<linearGradient id="glassG" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".25" stop-color="#fff" stop-opacity=".04"/>
<stop offset=".8" stop-color="#fff" stop-opacity=".02"/><stop offset="1" stop-color="#fff" stop-opacity=".16"/></linearGradient>
<clipPath id="bulb"><path d="{glass}"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="url(#bgC)"/>
<ellipse cx="{cx}" cy="560" rx="520" ry="460" fill="{WARM}" opacity=".10" filter="url(#glow)"/>
<g clip-path="url(#bulb)">
  <path d="M{cx - 300} 240 Q{cx} 270 {cx + 300} 240 L{cx + 40} {mid - 40} L{cx - 40} {mid - 40}Z" fill="#e0a238"/>
  {coins_top}{stream}{hb}
</g>
<path d="{glass}" fill="url(#glassG)" stroke="#d9e2ef" stroke-opacity=".55" stroke-width="6"/>
<rect x="{cx - 360}" y="{top - 44}" width="720" height="48" rx="10" fill="#6b4426"/><rect x="{cx - 360}" y="{top - 44}" width="720" height="12" rx="6" fill="#8f5f36"/>
<rect x="{cx - 360}" y="{bot}" width="720" height="48" rx="10" fill="#6b4426"/><rect x="{cx - 360}" y="{bot}" width="720" height="12" rx="6" fill="#8f5f36"/>
<rect x="{cx - 344}" y="{top}" width="22" height="{bot - top}" fill="#5a381f"/><rect x="{cx + 322}" y="{top}" width="22" height="{bot - top}" fill="#5a381f"/>
{peep("saver_mid-2_Tired", 1585, 1064, 380)}
<g class="h" filter="url(#tshadow)"><text x="86" y="420" font-size="200" fill="#fff">HOW</text><text x="86" y="610" font-size="200" fill="#fff">MANY</text>
<text x="80" y="820" font-size="210" fill="{GOLD}">YEARS?</text></g>
{FINISH}</svg></body></html>"""


def render(name: str, html: str) -> Path:
    WORK.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    page = WORK / f"{name}.html"
    page.write_text(html)
    png = OUT / f"{name}_1920x1080.png"
    subprocess.run(["node", str(STILL), str(page), str(png), "--w", str(W), "--h", str(H), "--wait", "800"], check=True)
    from PIL import Image
    im = Image.open(png).convert("RGB")
    im.resize((1280, 720), Image.LANCZOS).save(OUT / f"{name}_1280x720.jpg", quality=92)
    return png


if __name__ == "__main__":
    for n, f in (("thumb_A_out_of_reach", concept_a), ("thumb_B_same_dream_new_price", concept_b), ("thumb_C_how_many_years", concept_c)):
        render(n, f())
