"""Hero 5 · Final comparison and payoff (q17–q19): four columns, three scales, the strand lit."""
from sb import frame, tag, caption, frame_label, LF, BRASS, CORAL, GREEN, INK, PAPER, EARNED, TEAL
from frames_h3 import ledger_bg
from frames_h1 import TRENCH_JS


def col(x: int, n: str, title: str) -> str:
    return (f'<text x="{x}" y="200" class="in" font-size="20" font-weight="700" fill="#8a7a62">{n}</text>'
            f'<text x="{x}" y="236" class="fr" font-size="34" font-weight="800" fill="{INK}">{title}</text>'
            f'<path d="M{x} 256 H{x + 380}" stroke="{INK}" stroke-width="2"/>')


@frame
def h5_a_four_columns():
    hatch = ('<pattern id="ht" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             f'<rect width="16" height="16" fill="#f4ead5"/><path d="M0 0 V16" stroke="#6a5a8a" stroke-width="5"/></pattern>'
             '<pattern id="ht2" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)">'
             f'<rect width="16" height="16" fill="#f4ead5"/><path d="M0 0 V16" stroke="#6a5a8a" stroke-width="3" stroke-dasharray="4 4"/></pattern>')
    B, U = 720, 105          # bar baseline; px per 1% of GDP
    svg = f'''<svg class="full" viewBox="0 0 1920 1080"><defs>{hatch}</defs>
  {col(120, "1", "Infrastructure")}{col(560, "2", "Market value")}{col(1000, "3", "Debt")}{col(1440, "4", "The gap")}
  <!-- 1: two bars, % of US GDP a year -->
  <rect x="150" y="{B - 3 * U}" width="130" height="{3 * U}" fill="{BRASS}" opacity=".85" stroke="{INK}" stroke-width="2"/>
  <path d="M215 {B - 3 * U - 8} V{B - 3 * U - 60}" stroke="{INK}" stroke-width="4" marker-end="url(#up)"/>
  <text x="215" y="{B - 3 * U - 74}" text-anchor="middle" class="fr" font-size="40" font-weight="800" fill="{INK}">&gt; 3%</text>
  <rect x="320" y="{B - 1.10 * U}" width="130" height="{1.10 * U}" fill="#7a7262" stroke="{INK}" stroke-width="2"/>
  <text x="385" y="{B - 1.10 * U - 16}" text-anchor="middle" class="fr" font-size="40" font-weight="800" fill="{INK}">1.1%</text>
  <path d="M130 {B} H480" stroke="{INK}" stroke-width="3"/>
  <text x="215" y="{B + 32}" text-anchor="middle" class="in" font-size="19" font-weight="700" fill="{INK}">AI, 2025–32</text><text x="215" y="{B + 56}" text-anchor="middle" class="in" font-size="17" fill="#6a604e">projection</text>
  <text x="385" y="{B + 32}" text-anchor="middle" class="in" font-size="19" font-weight="700" fill="{INK}">Internet, 1996–2003</text><text x="385" y="{B + 56}" text-anchor="middle" class="in" font-size="17" fill="#6a604e">historical estimate</text>
  <text x="130" y="{B + 96}" class="in" font-size="16" fill="#6a604e">% of US GDP a year · not perfectly comparable</text>
  <!-- 2: valuation pressure eased (IMF) -->
  <g transform="translate(760 560)"><path d="M-170 0 A170 170 0 0 1 170 0" fill="none" stroke="#c9b892" stroke-width="30"/>
    <path d="M-170 0 A170 170 0 0 1 120 -120" fill="none" stroke="{BRASS}" stroke-width="30" opacity=".35"/>
    <path d="M0 0 L-60 -140" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><circle r="16" fill="{INK}"/>
    <path d="M70 -150 A170 170 0 0 0 -40 -165" fill="none" stroke="{GREEN}" stroke-width="4" marker-end="url(#gr)" transform="scale(1.25)"/>
    <text y="70" text-anchor="middle" class="in" font-size="22" font-weight="700" fill="{INK}">valuation pressure has eased</text>
    <text y="100" text-anchor="middle" class="in" font-size="18" fill="#6a604e">IMF, Oct 2026 · leaders earn large profits</text></g>
  <!-- 3: borrowing rising + > $4T commitments (not liabilities; fixed + contingent; schematic split) -->
  <g transform="translate(1010 300)">
    <rect width="150" height="120" fill="{CORAL}" stroke="{INK}" stroke-width="2"/><text x="75" y="54" text-anchor="middle" class="in" font-size="20" font-weight="700" fill="#fff">borrowing</text><text x="75" y="84" text-anchor="middle" class="in" font-size="20" font-weight="700" fill="#fff">rising ↑</text>
    <rect x="0" y="160" width="370" height="150" fill="url(#ht)" stroke="#4a3a6a" stroke-width="3"/>
    <rect x="0" y="310" width="370" height="110" fill="url(#ht2)" stroke="#4a3a6a" stroke-width="3" stroke-dasharray="10 6"/>
    <text x="16" y="200" class="in" font-size="21" font-weight="700" fill="{INK}" stroke="#f4ead5" stroke-width="7" style="paint-order:stroke">fixed: future leases, purchases</text>
    <text x="16" y="350" class="in" font-size="19" font-weight="700" fill="{INK}" stroke="#f4ead5" stroke-width="7" style="paint-order:stroke">contingent: only if conditions arise</text>
    <text x="0" y="466" class="fr" font-size="40" font-weight="800" fill="{INK}">&gt; $4T commitments</text>
    <text x="0" y="496" class="in" font-size="18" fill="#6a604e">not liabilities under US accounting · not debt</text>
    <text x="0" y="520" class="in" font-size="16" fill="#6a604e">Q2 2026 · ECB calculation · split schematic</text></g>
  <!-- 4: the gap: price rests on profits not yet earned -->
  <g transform="translate(1460 330)"><rect width="150" height="380" fill="{BRASS}" opacity=".85" stroke="{INK}" stroke-width="2"/><text x="75" y="-14" text-anchor="middle" class="in" font-size="20" font-weight="700" fill="{INK}">price</text>
    <rect x="200" y="250" width="150" height="130" fill="{EARNED}" stroke="{INK}" stroke-width="2"/><text x="275" y="236" text-anchor="middle" class="in" font-size="20" font-weight="700" fill="{INK}">profits today</text>
    <rect x="200" y="0" width="150" height="250" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="12 8"/><text x="275" y="118" text-anchor="middle" class="in" font-size="19" font-weight="700" fill="{INK}">not yet</text><text x="275" y="144" text-anchor="middle" class="in" font-size="19" font-weight="700" fill="{INK}">earned</text>
    <text x="0" y="420" class="in" font-size="16" fill="#6a604e">schematic</text></g>
  <defs><marker id="up" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker>
  <marker id="gr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{GREEN}"/></marker></defs>
</svg>'''
    body = (ledger_bg() + svg
            + tag("ESTIMATE", "AI investment needs, % of GDP, 2025–32 · ECB FSR Nov 2026 (NBER WP 35865)")
            + tag("ACTUAL", "Off-balance-sheet commitments, Q2 2026 · ECB FSR Nov 2026, Box Chart A", y=110)
            + caption("Some are fixed payments… Others fall due only if certain conditions arise.")
            + frame_label("H5·a", "c07_07–11c · four questions, four columns; the $4T hatched, never drawn as debt"))
    return body, "", {"vignette": .3, "grain": .04}


def scale(cx: int, tilt: float, title: str, verdict: str, left: str, right: str, lcol: str, rcol: str, empty_right: bool = False) -> str:
    import math
    a = math.radians(tilt); dx, dy = 170 * math.cos(a), 170 * math.sin(a)
    L, R = (cx - dx, 380 - dy), (cx + dx, 380 + dy)
    pan = lambda p, fill, lab, empty: (f'<path d="M{p[0]} {p[1]} L{p[0] - 70} {p[1] + 120} M{p[0]} {p[1]} L{p[0] + 70} {p[1] + 120}" stroke="#8a6a2a" stroke-width="3"/>'
                                     f'<path d="M{p[0] - 95} {p[1] + 120} Q{p[0]} {p[1] + 175} {p[0] + 95} {p[1] + 120} Z" fill="{BRASS}" stroke="#6a4a10" stroke-width="3"/>'
                                     + ("" if empty else f'<rect x="{p[0] - 50}" y="{p[1] + 60}" width="100" height="60" rx="6" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
                                     + f'<text x="{p[0]}" y="{p[1] + 210}" text-anchor="middle" class="in" font-size="19" font-weight="700" fill="{INK}">{lab}</text>')
    return (f'<g><path d="M{cx} 380 V720" stroke="#6a4a10" stroke-width="10"/><path d="M{cx - 90} 730 H{cx + 90}" stroke="#6a4a10" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M{L[0]} {L[1]} L{R[0]} {R[1]}" stroke="#8a6a2a" stroke-width="10" stroke-linecap="round"/><circle cx="{cx}" cy="380" r="14" fill="{BRASS}" stroke="#6a4a10" stroke-width="3"/>'
            + pan(L, lcol, left, False) + pan(R, rcol, right, empty_right)
            + f'<text x="{cx}" y="230" text-anchor="middle" class="fr" font-size="36" font-weight="800" fill="{INK}">{title}</text>'
            + f'<text x="{cx}" y="272" text-anchor="middle" class="in" font-size="24" font-weight="700" fill="#8a5a10">{verdict}</text></g>')


@frame
def h5_b_three_answers():
    svg = f'''<svg class="full" viewBox="0 0 1920 1080">
  {scale(380, -16, "Investment boom", "probably bigger, if plans go ahead", "AI, > 3% of GDP", "internet, 1.1%", BRASS, "#7a7262")}
  {scale(960, -3, "Share-price bubble", "weaker evidence: real profits", "prices", "profits", BRASS, EARNED)}
  {scale(1540, 6, "Financial risk", "different", "borrowing, some hard to see", "returns", CORAL, "#fff", empty_right=True)}
  <text x="1540" y="820" text-anchor="middle" class="in" font-size="18" fill="#6a604e">IMF: banks broadly resilient in an AI-led correction</text>
</svg>'''
    body = (ledger_bg() + svg
            + tag("ILLUSTRATION", "Verdict, schematic: no scale is to measure")
            + caption("And whether it is a bubble at all depends on the returns.")
            + frame_label("H5·b", "c07_16–20 · three answers, three scales; the returns pan is empty"))
    return body, "", {"vignette": .3, "grain": .04}


@frame
def h5_c_strand_lit():
    sky = LF.sky("night", sun=None, clouds=5, seed=31)
    body = (f'{sky}<svg id="set" class="full" viewBox="0 0 1920 1080"></svg>'
            + LF.glow([(960, 520, 420, "#bfe8ff")], opacity=.55)
            + '<svg id="fx" class="full" viewBox="0 0 1920 1080"></svg>'
            + tag("ILLUSTRATION", "Illustrative · the 1999 fibre route, in use")
            + caption("Yet those networks eventually helped support the expansion of the digital economy.")
            + frame_label("H5·c", "c08_13 · the strand from the cold open, lit: the old trench line runs to her campus"))
    js = TRENCH_JS + r"""
const cam = S3.camera({ pos: [-0.2, 2.1, 7.5], look: [-0.6, 1.4, -60], fov: 48 });
const L = { sky: '#5a6a9a', ground: '#2a2a34', ambient: .7, sun: { dir: [.3, .6, .5], intensity: .35, color: '#9fb4e0' },
            fog: { color: '#2a3454', near: 60, far: 360, max: .6 }, shadowOpacity: .3, shadowColor: '#05060c' };
const sc = trench(S3.scene(), { kit: false });
// on the horizon: the campus glow (halls as low blocks)
[-30, -10, 14, 34].forEach((x, i) => sc.box([x - 8, 0, -380 - i * 6], [x + 8, 10, -360 - i * 6], { color: '#8a93a4', emissive: .15 }));
sc.sprite([1.6, 0, -1.5], 1.74, SB.holder('ines'), .4, { viewBox: '0 0 400 1000' });
document.getElementById('set').innerHTML = S3.render(sc, cam, L, { ow: 1.6, shadowBlur: 6, uid: 'sl' });
SB.person('ines', 'ines26', { x: 200, yaw: 150 });
R4.key('ines', 'headPitch', 0, 4); R4.draw(1); SB.stripes('ines', 1); SB.hat('ines', CAST.ines26.hat, 1);
// the strand, lit: a line of light along the old trench to the horizon
let d = '', d2 = '';
for (let z = 7; z > -370; z -= 3) { const p = cam.project([-0.7, -0.3, z]); d += (d ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1); }
document.getElementById('fx').innerHTML = `<defs><filter id="g1"><feGaussianBlur stdDeviation="10"/></filter><filter id="g2"><feGaussianBlur stdDeviation="3"/></filter></defs>
  <path d="${d}" fill="none" stroke="#7fd4ff" stroke-width="26" opacity=".45" filter="url(#g1)"/>
  <path d="${d}" fill="none" stroke="#dff4ff" stroke-width="6" filter="url(#g2)"/><path d="${d}" fill="none" stroke="#ffffff" stroke-width="2"/>`;
"""
    return body, js, {"vignette": .6, "grain": .06, "warmth": -.04}
