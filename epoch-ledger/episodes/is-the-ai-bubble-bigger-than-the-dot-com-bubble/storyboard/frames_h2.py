"""Hero 2 · Dot-com collapse (q05–q07): the statement on the fridge, the dark packing floor, $2,207, two real lines."""
import json
from sb import (frame, tag, caption, frame_label, LF, BRASS, CORAL, GREEN, INK, PAPER, EARNED, csv_series, path, yearfrac, DATA)

FRIDGE = (760, 150, 420, 900)          # x, y, w, h of the fridge front (2000-era almond, two doors)


def kitchen(year: int, light: str = "morning") -> str:
    """World w2: the family kitchen, 2000–02 (flat, layered SVG). Same room in both years; what changes is the paper."""
    wall = "#e6d3ad" if light == "morning" else "#b9a585"
    sun = '<polygon points="160,120 520,120 760,1080 0,1080" fill="#fff1c8" opacity=".16"/>' if light == "morning" else ""
    fx, fy, fw, fh = FRIDGE
    mx = 1760 if year == 2000 else 1250
    stripes = "".join(f'<rect x="{x}" y="0" width="18" height="760" fill="#d8c398" opacity=".5"/>' for x in range(0, 1920, 64))
    drawing = (f'<g transform="translate({fx + 250} {fy + 140}) rotate(4)"><rect width="130" height="100" fill="#fbf7ee" stroke="#b8ab92"/>'
               '<path d="M10 80 L120 80" stroke="#5a8a4a" stroke-width="5"/><circle cx="96" cy="26" r="14" fill="#f2c040"/>'
               '<path d="M20 80 L20 50 L45 30 L70 50 L70 80" fill="none" stroke="#c0503a" stroke-width="4"/>'
               '<path d="M78 80 L78 58 M78 58 L86 50" stroke="#2f5a8a" stroke-width="3"/><text x="10" y="96" font-size="11" fill="#2f5a8a" class="in">INES</text></g>'
               f'<circle cx="{fx + 315}" cy="{fy + 140}" r="9" fill="#d04a3a"/>')
    return f'''<svg class="full" viewBox="0 0 1920 1080">
  <rect width="1920" height="1080" fill="{wall}"/>{stripes}
  <rect x="0" y="760" width="1920" height="320" fill="#8a6a4a"/><rect x="0" y="752" width="1920" height="12" fill="#5a4430"/>
  <!-- window, left: morning light -->
  <rect x="150" y="150" width="400" height="330" fill="#a9cfe6" stroke="#f4ead5" stroke-width="18"/>
  <path d="M350 150 V480 M150 315 H550" stroke="#f4ead5" stroke-width="10"/>
  <rect x="130" y="480" width="440" height="22" fill="#f4ead5"/>{sun}
  <!-- counter right of the fridge, wall calendar -->
  <rect x="1220" y="560" width="700" height="210" fill="#c9b48c" stroke="#5a4430" stroke-width="3"/><rect x="1210" y="545" width="720" height="22" fill="#e8dcc4" stroke="#5a4430" stroke-width="3"/>
  <rect x="1300" y="610" width="140" height="130" fill="#b7a07a" stroke="#5a4430" stroke-width="2"/><rect x="1470" y="610" width="140" height="130" fill="#b7a07a" stroke="#5a4430" stroke-width="2"/>
  <rect x="{mx}" y="440" width="100" height="105" rx="8" fill="#e8e2d2" stroke="#3a3028" stroke-width="3"/><rect x="{mx + 15}" y="455" width="70" height="40" fill="#2a3448"/>
  <!-- the fridge -->
  <rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="22" fill="#efe6d0" stroke="#3a3028" stroke-width="4"/>
  <path d="M{fx} {fy + 300} H{fx + fw}" stroke="#3a3028" stroke-width="4"/>
  <rect x="{fx + 30}" y="{fy + 60}" width="16" height="190" rx="8" fill="#c8bea6" stroke="#3a3028" stroke-width="2"/>
  <rect x="{fx + 30}" y="{fy + 350}" width="16" height="240" rx="8" fill="#c8bea6" stroke="#3a3028" stroke-width="2"/>
  {drawing}
</svg>'''


def statement(value: str, sub: str, x: int = 830, y: int = 500, rot: float = -3, line: str = "", shade: str = "#fffdf6") -> str:
    """The brokerage statement pinned to the fridge: an illustrative $10,000 holding that tracks the index."""
    return f'''<svg class="full" viewBox="0 0 1920 1080"><g transform="translate({x} {y}) rotate({rot})">
  <rect x="6" y="8" width="300" height="380" fill="#000" opacity=".18"/>
  <rect width="300" height="380" fill="{shade}" stroke="#9a8e76" stroke-width="2"/>
  <rect width="300" height="54" fill="{INK}"/><text x="18" y="35" class="in" font-size="19" font-weight="700" fill="#f4ead5">ACCOUNT STATEMENT</text>
  <text x="18" y="88" class="in" font-size="15" fill="#6a604e">Tech index fund · tracks the Nasdaq</text>
  <text x="18" y="114" class="in" font-size="15" fill="#6a604e">{sub}</text>
  <text x="18" y="176" class="fr" font-size="54" font-weight="800" fill="{INK}">{value}</text>
  <path d="M18 200 H282" stroke="#c8bca4"/>
  <g transform="translate(18 214)"><rect width="264" height="140" fill="#f6f0e2"/>{line}</g>
  <circle cx="150" cy="-4" r="14" fill="#2f5a8a" stroke="#1b2a40" stroke-width="2"/>
</g></svg>'''


def person_div(id_: str, left: int, top: int, h: int) -> str:
    w = int(h * .4)
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<svg viewBox="0 0 400 1000" width="{w}" height="{h}" overflow="visible"><g id="{id_}"></g></svg></div>')


def nasdaq(start: str, end: str) -> list[tuple[float, float]]:
    rows = [(yearfrac(d), v) for d, v in csv_series("nasdaq_composite_daily_1994-12_2004-01.csv") if start <= d <= end]
    return rows[::3]


@frame
def h2_a_statement_fridge():
    nd = nasdaq("1999-01-01", "2000-03-10")
    # the statement's tiny rule line, then the real 1999 line climbing off the paper up the wall
    small = f'<path d="{path(nd, 6, 6, 252, 128, 1999.0, 2000.2, 2000, 5200)}" fill="none" stroke="{BRASS}" stroke-width="3"/>'
    big = path(nd, 1240, 150, 620, 300, 1999.0, 2000.2, 2000, 5200)
    wall_line = f'''<svg class="full" viewBox="0 0 1920 1080"><defs><filter id="gl"><feGaussianBlur stdDeviation="6"/></filter></defs>
  <path d="M1110 740 C1190 700 1230 520 1240 {150 + 300 - (2192 - 2000) / 3200 * 300:.0f}" fill="none" stroke="{BRASS}" stroke-width="4" stroke-dasharray="2 10" stroke-linecap="round"/>
  <path d="{big}" fill="none" stroke="#ffe2a0" stroke-width="14" opacity=".5" filter="url(#gl)"/>
  <path d="{big}" fill="none" stroke="{BRASS}" stroke-width="6" stroke-linejoin="round"/>
  <text x="1250" y="{150 + 300 - (2192 - 2000) / 3200 * 300 + 40:.0f}" class="fr" font-size="30" font-weight="800" fill="{INK}">2,193 <tspan class="in" font-size="17" font-weight="500" fill="#5a4a36">end of 1998</tspan></text>
  <text x="1850" y="128" text-anchor="end" class="fr" font-size="36" font-weight="800" fill="{INK}">5,049 <tspan class="in" font-size="17" font-weight="500" fill="#5a4a36">10 Mar 2000 · peak</tspan></text>
  <text x="1260" y="250" class="fr" font-size="42" font-weight="800" fill="#8a5a10">+86% in 1999</text>
</svg>'''
    body = (kitchen(2000) + statement("$10,000", "Invested March 2000", line=small) + wall_line
            + person_div("dale", 470, 210, 860)
            + tag("ILLUSTRATION", "The $10,000 holding and the family are illustrative")
            + tag("ACTUAL", "Nasdaq Composite, daily close · 1999 – Mar 2000 · Nasdaq", y=110)
            + caption("The Nasdaq Composite, heavily influenced by technology stocks, had climbed roughly eighty-six percent in 1999 alone.")
            + frame_label("H2·a", "c03_01–02 · the statement's line climbs off the paper as the real Nasdaq"))
    js = r"""
SB.person('dale', 'dale00', { x: 200, yaw: 62 });
R4.reach('dale', 'R', 0, [470, 360, 60], .01, { shape: 1, look: false });
R4.key('dale', 'headPitch', 0, -4); R4.key('dale', 'gaze', 0, [.9, -.1]); R4.express('dale', 0, { smile: .6, brow: [.35, .35] }, .01);
R4.draw(1);
"""
    return body, js, {"vignette": .45, "grain": .05, "warmth": .06}


@frame
def h2_c_statement_2207():
    nd = nasdaq("2000-03-01", "2002-10-31")
    small = f'<path d="{path(nd, 6, 6, 252, 128, 2000.15, 2002.85, 1000, 5200)}" fill="none" stroke="{BRASS}" stroke-width="3"/>'
    big = path(nd, 1240, 150, 620, 330, 2000.15, 2002.85, 1000, 5200)
    lo_y = 150 + 330 - (1114.11 - 1000) / 4200 * 330
    hi_y = 150 + 330 - (5048.62 - 1000) / 4200 * 330
    wall = f'''<svg class="full" viewBox="0 0 1920 1080"><defs><filter id="gl"><feGaussianBlur stdDeviation="6"/></filter></defs>
  <path d="{big}" fill="none" stroke="#ffe2a0" stroke-width="12" opacity=".35" filter="url(#gl)"/>
  <path d="{big}" fill="none" stroke="{BRASS}" stroke-width="6" stroke-linejoin="round"/>
  <text x="1270" y="{hi_y - 16:.0f}" class="fr" font-size="36" font-weight="800" fill="{INK}">5,049 <tspan class="in" font-size="18" font-weight="500" fill="#5a4a36">10 Mar 2000</tspan></text>
  <text x="1860" y="{lo_y + 48:.0f}" text-anchor="end" class="fr" font-size="36" font-weight="800" fill="{INK}">1,114 <tspan class="in" font-size="18" font-weight="500" fill="#5a4a36">9 Oct 2002</tspan></text>
  <text x="1560" y="300" class="fr" font-size="54" font-weight="800" fill="{CORAL}">−78%</text>
</svg>'''
    body = (kitchen(2002, "evening") + statement("$2,207", "Was $10,000 · March 2000", line=small, shade="#f4efe2") + wall
            + person_div("dale", 380, 250, 820) + person_div("ines", 120, 380, 660)
            + tag("ILLUSTRATION", "$10,000 tracking the index · price only, no dividends or fees")
            + tag("ACTUAL", "Nasdaq Composite, daily close · Mar 2000 – Oct 2002 · Nasdaq", y=110)
            + caption("Ignoring dividends and fees, that investment would have fallen to about two thousand two hundred dollars.")
            + frame_label("H2·c", "c03_12–14 · kitchen, 2002: the same paper, a different number"))
    js = r"""
SB.person('dale', 'dale02', { x: 200, yaw: 70 });
R4.key('dale', 'headPitch', 0, 10); R4.key('dale', 'gaze', 0, [.7, .3]); R4.express('dale', 0, { smile: -.4, brow: [-.2, -.2] }, .01);
SB.person('ines', 'ines09', { x: 200, yaw: 40 });
R4.key('ines', 'headPitch', 0, -12); R4.key('ines', 'gaze', 0, [.6, -.7]); R4.express('ines', 0, { smile: 0, brow: [.2, .2] }, .01);
R4.draw(1);
"""
    return body, js, {"vignette": .6, "grain": .06, "warmth": -.02}


@frame
def h2_d_two_lines():
    nd = [(yearfrac(d), v) for d, v in csv_series("nasdaq_composite_monthly_close_1995_2003.csv") if "1999-12-01" <= d <= "2002-12-31"]
    wb = json.loads((DATA / "worldbank_internet_users_pct_usa.json").read_text())[1]
    iu = sorted((int(r["date"]) + .5, r["value"]) for r in wb if 2000 <= int(r["date"]) <= 2002)
    X0, Y0, W, H = 240, 230, 1440, 520
    nq = path(nd, X0, Y0, W, H, 2000.0, 2003.0, 0, 5500)
    us = path(iu, X0, Y0, W, H, 2000.0, 2003.0, 0, 100)
    xs = lambda yr: X0 + (yr - 2000) / 3 * W
    ticks = "".join(f'<text x="{xs(y + .5):.0f}" y="{Y0 + H + 44}" text-anchor="middle" class="in" font-size="24" fill="#c9c2b0">{y}</text>' for y in (2000, 2001, 2002))
    lgrid = "".join(f'<path d="M{X0} {Y0 + H - v / 5500 * H:.0f} H{X0 + W}" stroke="#ffffff" opacity=".07"/><text x="{X0 - 16}" y="{Y0 + H - v / 5500 * H + 8:.0f}" text-anchor="end" class="in" font-size="20" fill="{BRASS}">{v:,}</text>' for v in (0, 1000, 2000, 3000, 4000, 5000))
    rgrid = "".join(f'<text x="{X0 + W + 16}" y="{Y0 + H - v / 100 * H + 8:.0f}" class="in" font-size="20" fill="{EARNED}">{v}%</text>' for v in (0, 20, 40, 60, 80, 100))
    pts = "".join(f'<circle cx="{xs(x):.0f}" cy="{Y0 + H - v / 100 * H:.0f}" r="9" fill="{EARNED}" stroke="#e8ffe8" stroke-width="2"/>'
                  f'<text x="{xs(x):.0f}" y="{Y0 + H - v / 100 * H - 22:.0f}" text-anchor="middle" class="fr" font-size="34" font-weight="800" fill="#bff0cf">{v:.0f}%</text>' for x, v in iu)
    chart = f'''<svg class="full" viewBox="0 0 1920 1080">
  <rect width="1920" height="1080" fill="#101a30"/>
  <rect x="120" y="120" width="1680" height="760" rx="10" fill="#15213b" stroke="#2a3a5c" stroke-width="2"/>
  {lgrid}{rgrid}{ticks}
  <text x="{X0 - 16}" y="{Y0 - 34}" text-anchor="end" class="in" font-size="22" font-weight="700" fill="{BRASS}">Nasdaq Composite</text>
  <text x="{X0 + W + 16}" y="{Y0 - 34}" class="in" font-size="22" font-weight="700" fill="{EARNED}">Americans online</text>
  <path d="{nq}" fill="none" stroke="{BRASS}" stroke-width="6" stroke-linejoin="round"/>
  <path d="{us}" fill="none" stroke="{EARNED}" stroke-width="7" stroke-linejoin="round"/>{pts}
  <text x="{xs(2002.78):.0f}" y="{Y0 + H - 1114 / 5500 * H + 50:.0f}" text-anchor="middle" class="fr" font-size="30" font-weight="800" fill="#ffd98a">1,114 · Oct 2002</text>
  <text x="960" y="196" text-anchor="middle" class="in" font-size="22" fill="#9aa6c0">Two separate scales: index points (left) · share of the population (right)</text>
</svg>'''
    body = (chart
            + tag("ACTUAL", "Nasdaq Composite, monthly close · Nasdaq", y=24)
            + tag("ACTUAL", "Individuals using the internet, % of US population · World Bank (ITU)", x=64, y=24, anchor="right")
            + caption("By 2002, as the Nasdaq reached its lowest point, nearly six in ten did.")
            + frame_label("H2·d", "c03_16a · two real lines, two axes: the use kept rising while the price fell"))
    return body, "", {"vignette": .35, "grain": .04}


# ── world w3: the packing floor (scene3d interior) ─────────────────────────────────────────────────────────────
@frame
def h2_b_floor_dark():
    body = ('<svg id="set" class="full" viewBox="0 0 1920 1080"></svg><svg id="fx" class="full" viewBox="0 0 1920 1080"></svg>'
            + tag("ILLUSTRATION", "A hypothetical online store's warehouse · 2001")
            + caption("Companies began shutting down. Employees lost their jobs.")
            + frame_label("H2·b", "c03_10–11 · the floor goes dark bay by bay; the van left at the dock"))
    js = r"""
const cam = S3.camera({ pos: [0, 3.2, 14], look: [0, 2.2, -40], fov: 56 });
const sc = S3.scene();
sc.ground(-14, -60, 14, 16, 0, 4, { color: '#8a8a86', receiver: true, outline: false });
sc.quad([-14, 0, -60], [14, 0, -60], [14, 9, -60], [-14, 9, -60], { color: '#7a7e86' });
sc.quad([-14, 0, 16], [-14, 0, -60], [-14, 9, -60], [-14, 9, 16], { color: '#6e727a' }, { allowBack: true });
sc.quad([14, 0, -60], [14, 0, 16], [14, 9, 16], [14, 9, -60], { color: '#6e727a' }, { allowBack: true });
sc.quad([-14, 9, 16], [14, 9, 16], [14, 9, -60], [-14, 9, -60], { color: '#3a3e46' }, { allowBack: true });
// dock door open at the far end, a delivery van backed in, daylight beyond
sc.quad([-3, 0, -59.9], [3, 0, -59.9], [3, 4.2, -59.9], [-3, 4.2, -59.9], { color: '#f2e6c8', emissive: 1.1 }, { bias: .05 });
sc.box([-1.6, .3, -58], [1.6, 3.2, -52], { color: '#e8e4dc' }); [[-1.6, -53.5], [1.6, -53.5]].forEach(p => sc.wheel([p[0], .4, p[1]], .4, .3, 'x', { color: '#1c1c1e' }));
sc.box([-1.62, 1.6, -52.02], [1.62, 2.1, -51.98], { color: '#2f7d5b' }, { shadow: false, bias: .05 });
// shelving bays left and right, stacked boxes; lamps overhead: near bays already dark, far ones still lit
const lit = z => z < -30;
for (let z = 8; z > -50; z -= 8) for (const s of [-1, 1]) {
  const x0 = s < 0 ? -12.5 : 7.5, x1 = s < 0 ? -7.5 : 12.5;
  for (const y of [0, 2, 4]) sc.box([x0, y + 1.9, z - 6], [x1, y + 2, z], { color: '#c0602a' }, { shadow: false });
  [x0, x1].forEach(x => sc.box([x - .06, 0, z - .06], [x + .06, 6, z + .06], { color: '#2f5a8a' }, { shadow: false }));
  for (const y of [0, 2, 4]) for (let k = 0; k < 3; k++) if ((z * 7 + k * 3 + y + s) % 5 !== 0)
    sc.box([x0 + .3 + k * 1.6, y + (y ? 2 : 0), z - 5], [x0 + 1.5 + k * 1.6, y + (y ? 2 : 0) + 1.3, z - 1.4], { color: '#b88e5a' });
  sc.box([s * 4 - 1.2, 8.2, z - 4.4], [s * 4 + 1.2, 8.4, z - 3.6], { color: lit(z) ? '#fff6d8' : '#3a3c42', emissive: lit(z) ? 1.3 : 0 }, { shadow: false });
}
// abandoned: a pallet jack, a few boxes on the floor
sc.box([-1.4, 0, 2], [.2, .9, 3.4], { color: '#b88e5a' }); sc.box([-.9, .9, 2.3], [-.1, 1.5, 3.1], { color: '#a88050' });
sc.box([2, 0, -6], [3.2, .2, -4], { color: '#c0602a' }); sc.box([2.5, .2, -3.8], [2.7, 1.3, -3.6], { color: '#2a2a2a' });
const pts = []; for (let z = -36; z > -50; z -= 8) for (const s of [-1, 1]) pts.push({ pos: [s * 4, 7.8, z - 4], color: '#fff0cc', intensity: 1.6, range: 14 });
pts.push({ pos: [0, 3, -57], color: '#fff2d8', intensity: 2, range: 18 });
const L = { sky: '#8a90a0', ground: '#3a3a3e', ambient: .72, points: pts, fog: { color: '#2a2e38', near: 40, far: 110, max: .4 }, shadowOpacity: .3 };
document.getElementById('set').innerHTML = S3.render(sc, cam, L, { ow: 1.5, shadowBlur: 5, uid: 'wh' });
const d = cam.project([0, 2.1, -59.9]);
document.getElementById('fx').innerHTML = `<defs><filter id="b"><feGaussianBlur stdDeviation="30"/></filter></defs><ellipse cx="${d[0]}" cy="${d[1]}" rx="220" ry="140" fill="#fff2d0" opacity=".35" filter="url(#b)"/>` +
  `<polygon points="${d[0] - 60},${d[1] + 40} ${d[0] + 60},${d[1] + 40} ${d[0] + 420},1080 ${d[0] - 420},1080" fill="#fff2d0" opacity=".06"/>`;
"""
    return body, js, {"vignette": .7, "grain": .08, "warmth": -.05}
