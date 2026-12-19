"""Hero 4 · Debt and chip lifespan (q14–q16): the cash ledger crosses zero, twin streets, installation day, four lives."""
from sb import frame, tag, caption, frame_label, LF, BRASS, CORAL, GREEN, INK, PAPER, EARNED, TEAL
from frames_h3 import ledger_bg

PURPLE = "#8a6fb0"


@frame
def h4_a_cash_ledger():
    # hypothetical company: operating cash flow 10, investment 6 → +4; investment 14 → −4 (STANDARD: ILLUSTRATION)
    Z, U = 500, 24          # zero line y, px per $1B
    bar = lambda x, v, col, lab, sub: (f'<rect x="{x}" y="{min(Z, Z - v * U)}" width="150" height="{abs(v) * U}" fill="{col}" stroke="{INK}" stroke-width="2"/>'
                                       f'<text x="{x + 75}" y="{(Z - v * U - 18) if v > 0 else (Z - v * U + 44)}" text-anchor="middle" class="fr" font-size="40" font-weight="800" fill="{INK}">{lab}</text>'
                                       f'<text x="{x + 75}" y="{Z + (34 if v > 0 else -16)}" text-anchor="middle" class="in" font-size="19" font-weight="700" fill="#5a4a36">{sub}</text>')
    svg = f'''<svg class="full" viewBox="0 0 1920 1080">
  <path d="M230 {Z} H1430" stroke="{INK}" stroke-width="3"/><text x="1440" y="{Z + 8}" class="in" font-size="22" font-weight="700" fill="{INK}">0</text>
  <g opacity=".42">{bar(260, 10, EARNED, "$10B", "operating cash")}{bar(440, -6, "#7a7262", "−$6B", "investment")}{bar(620, 4, EARNED, "+$4B", "free cash flow")}</g>
  {bar(900, 10, EARNED, "$10B", "operating cash")}{bar(1080, -14, "#7a7262", "−$14B", "investment")}
  <rect x="1260" y="{Z}" width="150" height="{4 * U}" fill="{CORAL}" stroke="{INK}" stroke-width="2"/>
  <text x="1335" y="{Z + 4 * U + 44}" text-anchor="middle" class="fr" font-size="40" font-weight="800" fill="#8a2a1a">−$4B</text>
  <text x="1335" y="{Z - 16}" text-anchor="middle" class="in" font-size="19" font-weight="700" fill="#8a2a1a">free cash flow</text>
  <path d="M760 220 H1600" stroke="none"/>
  <text x="410" y="230" class="in" font-size="26" font-weight="700" fill="#6a604e">Before</text><text x="1060" y="230" class="in" font-size="26" font-weight="700" fill="{INK}">After investment rises</text>
  <!-- the drawer: four ways to cover the gap -->
  <g transform="translate(1480 380)">
    <rect width="400" height="300" rx="8" fill="#5a4430" stroke="{INK}" stroke-width="3"/>
    <rect x="16" y="16" width="368" height="268" fill="#f4ead5"/>
    <text x="34" y="58" class="in" font-size="22" font-weight="700" fill="{INK}">COVER THE GAP</text>
    <text x="34" y="106" class="in" font-size="24" fill="{INK}">· use cash reserves</text>
    <text x="34" y="150" class="in" font-size="24" fill="{INK}">· sell assets</text>
    <text x="34" y="194" class="in" font-size="24" fill="{INK}">· raise equity</text>
    <rect x="24" y="214" width="352" height="50" rx="6" fill="{CORAL}"/><text x="34" y="248" class="in" font-size="26" font-weight="700" fill="#fff">· borrow money</text>
  </g>
</svg>'''
    body = (ledger_bg() + svg
            + tag("ILLUSTRATION", "Hypothetical company · $ billions a year")
            + caption("Its free cash flow becomes negative.")
            + frame_label("H4·a", "c06_04–06 · the cash level crosses zero; the borrow drawer opens"))
    return body, "", {"vignette": .3, "grain": .04}


def shop(x: int, lit: float, sign: str) -> str:
    """One of the twin streets' identical companies: a shopfront whose window brightness is household spending."""
    return f'''<g transform="translate({x} 0)">
  <rect x="60" y="300" width="700" height="420" fill="#c9b48c" stroke="#3a3028" stroke-width="3"/>
  <rect x="40" y="270" width="740" height="44" fill="#5a4430"/><text x="410" y="300" text-anchor="middle" class="in" font-size="24" font-weight="700" fill="#f4ead5">{sign}</text>
  <rect x="110" y="380" width="260" height="220" fill="#ffd892" opacity="{lit}" stroke="#3a3028" stroke-width="3"/>
  <rect x="450" y="380" width="260" height="220" fill="#ffd892" opacity="{lit}" stroke="#3a3028" stroke-width="3"/>
  <rect x="380" y="430" width="60" height="290" fill="#5a4430"/>
  <rect x="0" y="720" width="820" height="40" fill="#8a8680"/>
</g>'''


@frame
def h4_b_twin_streets():
    svg = f'''<svg class="full" viewBox="0 0 1920 1080">
  <rect width="1920" height="1080" fill="#26304a"/><rect x="0" y="760" width="1920" height="320" fill="#3a3a40"/>
  <rect x="958" y="0" width="4" height="1080" fill="#f4ead5" opacity=".6"/>
  <g transform="translate(0 50)">{shop(60, .35, "COMPANY A")}{shop(1040, .85, "COMPANY B")}</g>
  <text x="470" y="150" text-anchor="middle" class="fr" font-size="44" font-weight="800" fill="#f4ead5">Financed with shares</text>
  <text x="1450" y="150" text-anchor="middle" class="fr" font-size="44" font-weight="800" fill="#f4ead5">Financed with debt</text>
  <!-- left: the loss stops at the owners; the dimmer window is lower spending -->
  <g class="in" font-size="22" font-weight="700"><g transform="translate(0 40)">
    <rect x="110" y="140" width="200" height="90" rx="8" fill="#14213d" stroke="{BRASS}" stroke-width="3"/><text x="210" y="178" text-anchor="middle" fill="{BRASS}">share price</text>
    <path d="M150 200 L200 190 L240 214 L280 222" stroke="{CORAL}" stroke-width="5" fill="none"/>
    <rect x="360" y="140" width="210" height="90" rx="8" fill="#14213d" stroke="#f4ead5" stroke-width="2"/><text x="465" y="178" text-anchor="middle" fill="#f4ead5">pension fund</text><text x="465" y="208" text-anchor="middle" fill="{CORAL}" font-size="20">savings fall</text>
    <rect x="610" y="140" width="210" height="90" rx="8" fill="#14213d" stroke="#f4ead5" stroke-width="2"/><text x="715" y="178" text-anchor="middle" fill="#f4ead5">household</text><text x="715" y="208" text-anchor="middle" fill="{CORAL}" font-size="20">spends less</text></g>
    <text x="470" y="812" text-anchor="middle" fill="#f4ead5" font-size="26">No one can demand repayment.</text>
    <text x="470" y="846" text-anchor="middle" fill="#c9c2b0" font-size="22" font-weight="500">The company keeps operating.</text>
  </g>
  <!-- right: a fixed payment, a default, the loss passes to the lender, and the lender's other borrowers -->
  <g class="in" font-size="22" font-weight="700"><g transform="translate(0 40)">
    <rect x="1090" y="140" width="220" height="90" rx="8" fill="#14213d" stroke="{CORAL}" stroke-width="3"/><text x="1200" y="178" text-anchor="middle" fill="{CORAL}">payment due</text><text x="1200" y="208" text-anchor="middle" fill="#f4ead5" font-size="20">DEFAULT</text>
    <path d="M1310 185 H1390" stroke="{CORAL}" stroke-width="6" marker-end="url(#co)"/>
    <rect x="1400" y="130" width="220" height="110" rx="8" fill="#14213d" stroke="{CORAL}" stroke-width="3"/><text x="1510" y="178" text-anchor="middle" fill="#f4ead5">lender</text><text x="1510" y="210" text-anchor="middle" fill="{CORAL}" font-size="20">takes the loss</text>
    <path d="M1620 185 C1700 185 1720 300 1780 330" stroke="{CORAL}" stroke-width="5" fill="none" stroke-dasharray="6 8"/>
    <rect x="1680" y="330" width="200" height="70" rx="8" fill="#14213d" stroke="#f4ead5" stroke-width="2"/><text x="1780" y="364" text-anchor="middle" fill="#f4ead5" font-size="19">other borrowers</text><text x="1780" y="388" text-anchor="middle" fill="{CORAL}" font-size="17">credit tightens</text></g>
    <text x="1450" y="812" text-anchor="middle" fill="#f4ead5" font-size="26">The loss spreads to lenders.</text>
    <text x="1450" y="846" text-anchor="middle" fill="#c9c2b0" font-size="22" font-weight="500">…who may cut lending to everyone else.</text>
  </g>
  <defs><marker id="co" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{CORAL}"/></marker></defs>
</svg>'''
    body = (svg + tag("ILLUSTRATION", "Two identical hypothetical companies, one loss")
            + caption("With debt, a borrower that cannot pay defaults…")
            + frame_label("H4·b", "c06_10a–c · one loss, two financings; follow where it travels"))
    return body, "", {"vignette": .45, "grain": .05}


@frame
def h4_c_install_day():
    rack = "".join(f'<rect x="560" y="{y}" width="760" height="58" fill="#2a2e36" stroke="#111" stroke-width="2"/>'
                   + "".join(f'<circle cx="{600 + i * 16}" cy="{y + 29}" r="4" fill="{["#3fe07a", "#3fa0e0"][i % 2]}"/>' for i in range(4))
                   + f'<rect x="700" y="{y + 14}" width="560" height="30" fill="#1a1d22"/>' for y in range(120, 900, 66) if y != 450)
    svg = f'''<svg class="full" viewBox="0 0 1920 1080">
  <rect width="1920" height="1080" fill="#151a24"/>
  <rect x="520" y="80" width="840" height="1000" fill="#0e1118" stroke="#3a404c" stroke-width="6"/>
  {rack}
  <!-- the new tray, half in -->
  <g transform="translate(180 0)"><rect x="560" y="450" width="900" height="58" fill="#4a5262" stroke="#111" stroke-width="2"/>
    <rect x="600" y="462" width="200" height="34" fill="#1a1d22"/><circle cx="830" cy="479" r="5" fill="#3fe07a"/>
    <rect x="880" y="430" width="250" height="36" fill="#f4ead5" transform="rotate(-2 880 430)"/>
    <text x="892" y="456" class="in" font-size="20" font-weight="700" fill="{INK}" transform="rotate(-2 880 430)">INSTALLED 14 MAR 2026</text></g>
  <!-- gloved hands -->
  <g fill="#e07a2a" stroke="#3a1a0a" stroke-width="3">
    <path d="M1580 520 C1540 520 1500 500 1480 470 L1470 450 C1470 430 1500 425 1520 440 L1600 470 Z"/>
    <path d="M1580 560 C1530 560 1490 540 1470 510 L1462 494 C1462 478 1490 474 1510 486 L1620 520 Z"/>
    <rect x="1590" y="440" width="330" height="140" rx="30" fill="{"#d9c43a"}"/>
  </g>
  <path d="M1590 460 H1920 M1590 560 H1920" stroke="#e8e6dc" stroke-width="12" opacity=".8"/>
</svg>'''
    body = (svg + LF.glow([(960, 470, 500, "#9fd0ff")], opacity=.25)
            + tag("ILLUSTRATION", "Illustrative character · installation day")
            + caption("In the AI boom, a data centre's building and power connections can serve for decades.")
            + frame_label("H4·c", "c06_16 · insert: one tray, one day; four clocks start here"))
    return body, "", {"vignette": .6, "grain": .06}


@frame
def h4_d_four_lives():
    X0, PX = 300, 125                  # installation day at x=300; 125 px per year; axis to 12 years
    x = lambda yr: X0 + yr * PX
    ticks = "".join(f'<path d="M{x(y)} 860 V876" stroke="#c9c2b0" stroke-width="2"/><text x="{x(y)}" y="904" text-anchor="middle" class="in" font-size="20" fill="#c9c2b0">{y}</text>' for y in range(0, 13))
    svg = f'''<svg class="full" viewBox="0 0 1920 1080">
  <defs><linearGradient id="dim" x1="0" x2="1"><stop offset="0" stop-color="#7ad0e8"/><stop offset="1" stop-color="#7ad0e8" stop-opacity=".12"/></linearGradient>
  <linearGradient id="loan" x1="0" x2="1"><stop offset="0" stop-color="{CORAL}"/><stop offset=".8" stop-color="{CORAL}"/><stop offset="1" stop-color="{CORAL}" stop-opacity="0"/></linearGradient></defs>
  <rect width="1920" height="1080" fill="#151c2c"/>
  <path d="M{X0} 860 H1880" stroke="#c9c2b0" stroke-width="2"/>{ticks}<text x="{x(12) + 20}" y="904" class="in" font-size="20" fill="#c9c2b0">years</text>
  <path d="M{X0} 215 V870" stroke="#f4ead5" stroke-width="3" stroke-dasharray="4 6"/>
  <text x="{X0}" y="204" text-anchor="middle" class="in" font-size="22" font-weight="700" fill="#f4ead5">installation day</text>
  <!-- 1 building and power: decades -->
  <rect x="{X0}" y="760" width="{x(12) - X0 + 120}" height="40" fill="#8a8f98"/><text x="{X0 + 16}" y="788" class="in" font-size="22" font-weight="700" fill="#14213d">Building and power connections: decades →</text>
  <!-- 2 economic life: ESTIMATE band 1–3 years; beyond it the chip dims but keeps running -->
  <rect x="{x(1)}" y="250" width="{2 * PX}" height="470" fill="{TEAL}" opacity=".22"/>
  <path d="M{x(1)} 250 V720 M{x(3)} 250 V720" stroke="{TEAL}" stroke-width="3" stroke-dasharray="8 6"/>
  <rect x="{X0}" y="290" width="{x(3) - X0}" height="40" fill="#7ad0e8"/><rect x="{x(3)}" y="290" width="{x(9) - x(3)}" height="40" fill="url(#dim)"/>
  <text x="{X0 + 12}" y="276" class="in" font-size="22" font-weight="700" fill="#bfe8f4">Economic life of the chips: about 1–3 years</text>
  <text x="{x(3) + 20}" y="318" class="in" font-size="20" font-weight="700" fill="#0b2a36">still running, on less demanding work</text>
  <!-- 3 accounting: 6 years (3 in 2020) -->
  <rect x="{X0}" y="420" width="{6 * PX}" height="40" fill="#f4ead5"/>
  {"".join(f'<path d="M{x(y)} 420 V436" stroke="#14213d" stroke-width="2"/>' for y in range(0, 7))}
  <text x="{X0 + 12}" y="408" class="in" font-size="22" font-weight="700" fill="#f4ead5">In the accounts: cost spread over 6 years</text>
  <rect x="{X0}" y="468" width="{3 * PX}" height="12" fill="#f4ead5" opacity=".45"/><text x="{x(3) + 12}" y="480" class="in" font-size="18" fill="#c9c2b0">3 years in 2020</text>
  <!-- 4 the loan: often longer than the chips stay useful -->
  <rect x="{X0}" y="580" width="{x(6.5) - X0}" height="40" fill="url(#loan)"/>
  <text x="{X0 + 12}" y="568" class="in" font-size="22" font-weight="700" fill="#ffc0a8">The debt that paid for them: often outlasts the chips</text>
  <!-- the conditional write-down -->
  <path d="M{x(3.4)} 400 V640" stroke="{CORAL}" stroke-width="3" stroke-dasharray="3 7"/>
  <text x="{x(3.4) + 12}" y="660" class="in" font-size="20" font-weight="700" fill="{CORAL}">if obsolete sooner: write-down</text>
  <text x="64" y="1062" class="in" font-size="16" fill="#8a92a6">Loan term: no single figure; the ECB finds debt maturities exceed the chips' economic life. Bar lengths are schematic except the 1–3, 3 and 6-year marks.</text>
</svg>'''
    body = (svg + tag("ESTIMATE", "Chip economic life · market intelligence cited by ECB FSR Nov 2026")
            + tag("ACTUAL", "Server accounting lives 3 → 6 years, 2020–2026 · ECB, from SEC filings", y=110)
            + caption("…while the debt that paid for it, which often outlasts the chips, still has to be repaid.")
            + frame_label("H4·d", "c06_16a–c · four lives from one day, never blurred"))
    return body, "", {"vignette": .35, "grain": .04}
