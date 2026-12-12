"""Hero 3 · Circular financing (q10–q13): the Chain, the marked billion, the loop booked, the IMF's three objects, Lucent."""
from sb import frame, tag, caption, frame_label, LF, BRASS, CORAL, GREEN, INK, PAPER, EARNED, TEAL

# ── world w5: The Chain (a night-time model landscape; four places, one road) ─────────────────────────────────────
CHAIN_JS = r"""
const ST = { chip: [-30, 0, -14], cloud: [-10, 0, -50], dev: [10, 0, -26], town: [34, 0, -8] };
function road(sc, a, b, w) {
  const dx = b[0] - a[0], dz = b[2] - a[2], l = Math.hypot(dx, dz), nx = -dz / l * w / 2, nz = dx / l * w / 2;
  sc.quad([a[0] - nx, .03, a[2] - nz], [b[0] - nx, .03, b[2] - nz], [b[0] + nx, .03, b[2] + nz], [a[0] + nx, .03, a[2] + nz], { color: '#3a3a42', outline: false }, { allowBack: true });
}
function chain(sc) {
  sc.ground(-120, -160, 130, 60, 0, 30, { color: '#3a4a3a', receiver: true, outline: false });
  road(sc, ST.chip, ST.cloud, 3); road(sc, ST.cloud, ST.dev, 3); road(sc, ST.dev, ST.chip, 3); road(sc, ST.dev, ST.town, 3);
  // chip plant: long white fab, brass trim, two stacks
  const c = ST.chip; sc.box([c[0] - 9, 0, c[2] - 5], [c[0] + 9, 5, c[2] + 5], { color: '#d8d4cc' }); sc.box([c[0] - 9.05, 4.4, c[2] - 5.05], [c[0] + 9.05, 4.8, c[2] + 5.05], { color: BR, emissive: .3 }, { shadow: false });
  [-5, -2].forEach(dx => sc.cyl([c[0] + dx, 5, c[2] - 2], .6, .5, 5, { color: '#b8b4ac' }, { seg: 10 }));
  for (let x = -8; x < 8; x += 2.2) sc.box([x + c[0], 1.6, c[2] + 5.01], [x + c[0] + 1.2, 2.4, c[2] + 5.05], { color: '#ffe2a0', emissive: 1 }, { shadow: false, bias: .05 });
  // cloud campus: three halls with lit louvres
  const d = ST.cloud; [-8, 0, 8].forEach(dx => { sc.box([d[0] + dx - 3.2, 0, d[2] - 9], [d[0] + dx + 3.2, 4.2, d[2] + 9], { color: '#7c8494' });
    for (let z = -7; z < 8; z += 3) sc.box([d[0] + dx + 3.21, 2.6, d[2] + z], [d[0] + dx + 3.25, 3.1, d[2] + z + 1.6], { color: '#bfe8ff', emissive: 1 }, { shadow: false, bias: .05 }); });
  // the AI developer: an office tower with lit floors
  const e = ST.dev; sc.box([e[0] - 4, 0, e[2] - 4], [e[0] + 4, 16, e[2] + 4], { color: '#3a4a62' });
  for (let y = 1.5; y < 15.5; y += 1.6) { sc.box([e[0] - 3.6, y, e[2] + 4.01], [e[0] + 3.6, y + .7, e[2] + 4.05], { color: '#ffe6b0', emissive: .9 }, { shadow: false, bias: .05 });
    sc.box([e[0] + 4.01, y, e[2] - 3.6], [e[0] + 4.05, y + .7, e[2] + 3.6], { color: '#ffe6b0', emissive: .7 }, { shadow: false, bias: .05 }); }
  // the town: houses with lit windows (customers: the only outside revenue)
  const t = ST.town; let k = 0;
  for (let i = -3; i <= 3; i++) for (let j = -2; j <= 2; j++) { if ((i + j * 3 + 9) % 4 === 0) continue; k++;
    const x = t[0] + i * 4.4, z = t[2] + j * 4.4; sc.box([x - 1.3, 0, z - 1.1], [x + 1.3, 1.8, z + 1.1], { color: ['#c9b48c', '#b9a07a', '#d6c6a0'][k % 3] });
    sc.extrude([[z - 1.25, 1.8], [z + 1.25, 1.8], [z, 2.9]], 'x', x - 1.35, x + 1.35, { color: '#7a3a2a' }, { shadow: false });
    sc.box([x - .5, .6, z + 1.11], [x + .2, 1.2, z + 1.14], { color: '#ffd892', emissive: 1 }, { shadow: false, bias: .05 }); }
  return sc;
}
const NIGHT = { sky: '#4a5a8a', ground: '#1e2a22', ambient: .7, sun: { dir: [-.4, .8, .5], intensity: .5, color: '#a8bce8' },
  fog: { color: '#1c2640', near: 80, far: 240, max: .45 }, shadowOpacity: .35, shadowColor: '#05060c' };
function label(p, text, sub, col) {
  return `<div style="position:absolute;left:${p[0]}px;top:${p[1]}px;transform:translate(-50%,-100%);text-align:center;font:700 26px Inter;color:#f6efe0;text-shadow:0 2px 8px #000">
    <div style="display:inline-block;padding:6px 14px;border-radius:8px;background:rgba(14,18,32,.78);border:2px solid ${col || '#f6efe0'}">${text}${sub ? `<div style="font:500 17px Inter;color:#c9c2b0">${sub}</div>` : ''}</div></div>`;
}
function ledger(x, y, title, rows) {   // a small ledger card (the chip maker's / the cloud's books)
  return `<div style="position:absolute;left:${x}px;top:${y}px;width:400px;background:#f4ead5;border-radius:6px;box-shadow:0 8px 24px rgba(0,0,0,.5);font:500 20px Inter;color:#14213d;overflow:hidden">
    <div style="background:#14213d;color:#f4ead5;font:700 18px Inter;letter-spacing:.06em;padding:8px 14px">${title}</div>` +
    rows.map(r => `<div style="display:flex;justify-content:space-between;align-items:center;padding:9px 14px;border-top:1px solid #d8ccb0;${r[3] || ''}"><span>${r[0]}</span><b style="color:${r[2] || '#14213d'};font:800 24px Fraunces">${r[1]}</b></div>`).join('') + `</div>`;
}
function arrow(a, b, col, w, bend, dash) {
  const mx = (a[0] + b[0]) / 2 + (bend || 0), my = (a[1] + b[1]) / 2 - Math.abs(bend || 0) * .5;
  return `<path d="M${a[0]} ${a[1]} Q${mx} ${my} ${b[0]} ${b[1]}" fill="none" stroke="${col}" stroke-width="${w || 8}" stroke-linecap="round" ${dash ? `stroke-dasharray="${dash}"` : ''} marker-end="url(#ah-${col.slice(1)})"/>`;
}
function markers(cols) { return '<defs>' + cols.map(c => `<marker id="ah-${c.slice(1)}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="${c}"/></marker>`).join('') + '<filter id="bl"><feGaussianBlur stdDeviation="14"/></filter></defs>'; }
"""

BR_JS = f"const BR = '{BRASS}', GR = '{EARNED}', CO = '{CORAL}';"


def chain_frame(code, note, cap, cam, overlay_js, tags):
    body = (LF.sky("night", sun=None, clouds=4, seed=21) + '<svg id="set" class="full" viewBox="0 0 1920 1080"></svg>'
            + '<svg id="fx" class="full" viewBox="0 0 1920 1080"></svg><div id="ov" class="full"></div>'
            + "".join(tags) + caption(cap) + frame_label(code, note))
    js = BR_JS + CHAIN_JS + f"""
const cam = S3.camera({cam});
const sc = chain(S3.scene());
document.getElementById('set').innerHTML = S3.render(sc, cam, NIGHT, {{ ow: 1.3, shadowBlur: 5, uid: 'ch' }});
const P = k => cam.project([ST[k][0], ST[k][1], ST[k][2]]), PU = (k, h) => cam.project([ST[k][0], (h || 0), ST[k][2]]);
let FX = markers([BR, GR, CO, '#f6efe0']), OV = '';
""" + overlay_js + """
document.getElementById('fx').innerHTML = FX; document.getElementById('ov').innerHTML = OV;
"""
    return body, js, {"vignette": .55, "grain": .05}


WIDE = "{ pos: [0, 36, 40], look: [2, 0, -22], fov: 50 }"


@frame
def h3_a_chain_wide():
    ov = r"""
OV += label(PU('chip', 9), 'Chip maker') + label(PU('cloud', 7), 'Cloud company') + label(PU('dev', 19), 'AI developer') + label(PU('town', 6), 'Customers', 'businesses and people', GR);
// green customer money: the only revenue that enters from outside
const t = PU('town', 1), e = PU('dev', 1);
FX += `<path d="M${t[0] + 300} ${t[1] - 40} Q${t[0] + 120} ${t[1] - 60} ${t[0] + 30} ${t[1] - 10}" fill="none" stroke="${GR}" stroke-width="6" stroke-dasharray="3 14" stroke-linecap="round" opacity=".8"/>`;
FX += arrow([t[0] - 40, t[1] + 10], [e[0] + 70, e[1] + 30], GR, 10, 40);
OV += `<div style="position:absolute;left:${(t[0] + e[0]) / 2 + 40}px;top:${(t[1] + e[1]) / 2 + 30}px;font:700 24px Inter;color:#bff0cf;text-shadow:0 2px 6px #000">outside revenue</div>`;
// funding from investors and lenders: a different thing, drawn as a pale dashed line from the frame edge
FX += arrow([1900, 300], [e[0] + 80, e[1] - 260], '#f6efe0', 4, -60, '10 12');
OV += `<div style="position:absolute;left:1480px;top:310px;font:600 21px Inter;color:#e8e2d4;text-shadow:0 2px 6px #000">investors and lenders: funding, not sales</div>`;
"""
    return chain_frame("H3·a", "c05_01–06a · the Chain: four places, one road; only the town brings outside revenue",
                       "In this simplified chain, only the final customers bring in new revenue from outside.", WIDE, ov,
                       [tag("ILLUSTRATION", "A simplified, hypothetical chain")])


@frame
def h3_b_marked_billion():
    ov = r"""
OV += label(PU('chip', 9), 'Chip maker') + label(PU('dev', 19), 'AI developer') + label(PU('cloud', 7), 'Cloud company');
const a = PU('chip', 6), b = PU('dev', 8);
FX += arrow([a[0] + 60, a[1]], [b[0] - 80, b[1]], BR, 12, -80);
const m = [(a[0] + b[0]) / 2 - 40, (a[1] + b[1]) / 2 - 70];
FX += `<ellipse cx="${m[0]}" cy="${m[1]}" rx="120" ry="60" fill="${BR}" opacity=".35" filter="url(#bl)"/>`;
OV += `<div style="position:absolute;left:${m[0] - 85}px;top:${m[1] - 38}px;width:170px;height:76px;border-radius:10px;background:linear-gradient(#e8bc64,#b8862e);border:3px solid #fff1c8;font:800 40px Fraunces;color:#14213d;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(0,0,0,.5)">$1B</div>`;
OV += `<div style="position:absolute;left:${m[0] - 110}px;top:${m[1] + 46}px;width:220px;text-align:center;font:700 22px Inter;color:#ffe2a0;text-shadow:0 2px 6px #000">for shares</div>`;
OV += ledger(70, 610, "CHIP MAKER'S BOOKS", [['Stake in AI developer <i style="color:#6a604e;font-size:16px">(asset)</i>', '+$1B', '#8a5a10', 'background:#fbe9c0'], ['Revenue', '—', '#9a9080']]);
OV += ledger(1450, 610, "AI DEVELOPER'S BOOKS", [['Cash', '+$1B', '#14213d'], ['New shareholder', 'chip maker', '#8a5a10']]);
"""
    return chain_frame("H3·b", "c05_13 · the marked billion: an investment, booked as an asset, never revenue",
                       "Imagine a chip manufacturer investing one billion dollars in an AI developer, in exchange for shares. That is an investment, not a sale.",
                       "{ pos: [-8, 34, 30], look: [-4, 2, -20], fov: 46 }", ov,
                       [tag("ILLUSTRATION", "Hypothetical $1B investment")])


@frame
def h3_c_loop_booked():
    ov = r"""
OV += label(PU('chip', 9), 'Chip maker') + label(PU('cloud', 7), 'Cloud company') + label(PU('dev', 19), 'AI developer') + label(PU('town', 6), 'Customers', '', GR);
const c = PU('chip', 3), d = PU('cloud', 3), e = PU('dev', 4), t = PU('town', 1);
FX += arrow([c[0] + 90, c[1] + 20], [e[0] - 90, e[1] + 30], BR, 9, 60);                  // 1 investment (brass)
FX += arrow([e[0] - 40, e[1] - 60], [d[0] + 90, d[1] + 10], GR, 9, -40);                 // 2 developer pays cloud: revenue
FX += arrow([d[0] - 90, d[1] + 20], [c[0] + 40, c[1] - 60], GR, 9, -40);                 // 3 cloud pays chip maker: revenue
FX += `<path d="M${d[0] - 90} ${d[1] + 20} Q${(d[0] + c[0]) / 2 - 20} ${(d[1] + c[1]) / 2 - 40} ${c[0] + 40} ${c[1] - 60}" fill="none" stroke="${BR}" stroke-width="3" stroke-dasharray="2 8" transform="translate(0 -12)"/>`;
FX += arrow([t[0] - 30, t[1] + 10], [e[0] + 70, e[1] + 30], GR, 9, 40);
const tl = (p, txt, col) => `<div style="position:absolute;left:${p[0]}px;top:${p[1]}px;transform:translate(-50%,-50%);font:700 21px Inter;color:${col};text-shadow:0 2px 6px #000;white-space:nowrap">${txt}</div>`;
OV += tl([(c[0] + e[0]) / 2, (c[1] + e[1]) / 2 + 50], 'investment (for shares)', '#ffe2a0');
OV += tl([(e[0] + d[0]) / 2 + 20, (e[1] + d[1]) / 2 - 50], 'pays for computing', '#bff0cf');
OV += tl([(d[0] + c[0]) / 2 - 150, (d[1] + c[1]) / 2 - 40], 'pays for chips', '#bff0cf');
OV += `<div style="position:absolute;left:${(d[0] + c[0]) / 2 - 60}px;top:${(d[1] + c[1]) / 2 - 10}px;font:700 16px Inter;background:#fbe9c0;color:#8a5a10;border:2px solid #d4a24c;border-radius:5px;padding:2px 8px">origin: chip maker's $1B</div>`;
OV += ledger(60, 640, "CHIP MAKER · REVENUE", [['Chip sales <span style="font:700 14px Inter;background:#fbe9c0;color:#8a5a10;border:1px solid #d4a24c;border-radius:4px;padding:1px 6px;margin-left:6px">part began as its own investment</span>', 'genuine', '#2f7d5b']]);
OV += ledger(1460, 640, "CLOUD COMPANY · REVENUE", [['Computing, as provided', 'genuine', '#2f7d5b']]);
"""
    return chain_frame("H3·c", "c05_15a · the loop: every sale is genuine revenue; the chip maker's carries a brass origin tag",
                       "Each of these sales is genuine revenue. But part of the money paying for those chips began as the chip maker's own investment.",
                       WIDE, ov, [tag("ILLUSTRATION", "A simplified, hypothetical chain")])


# ── world w6: the ledger table (charts grow out of the rule lines) ──────────────────────────────────────────────
def ledger_bg(rules: bool = True) -> str:
    r = "".join(f'<path d="M0 {y} H1920" stroke="#c9b892" stroke-width="1.4"/>' for y in range(140, 1080, 46)) if rules else ""
    return (f'<svg class="full" viewBox="0 0 1920 1080"><rect width="1920" height="1080" fill="#efe3c6"/>{r}'
            '<path d="M170 0 V1080" stroke="#c0503a" stroke-width="2" opacity=".6"/><path d="M178 0 V1080" stroke="#c0503a" stroke-width="1" opacity=".5"/></svg>')


@frame
def h3_d_imf_three():
    # areas proportional to value: side = sqrt(value) scaled ($1.4T → 520 px square)
    import math
    k = 420 / math.sqrt(1400)
    s300, s650, s1400 = (k * math.sqrt(v) for v in (300, 650, 1400))
    base = 660
    x1, x2, x3 = 300, 300 + s300 + 110, 300 + s300 + 110 + s650 + 150
    svg = f'''<svg class="full" viewBox="0 0 1920 1080">
  <defs><pattern id="h" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0 V14" stroke="{CORAL}" stroke-width="5" opacity=".0"/></pattern></defs>
  <rect x="{x1}" y="{base - s300}" width="{s300}" height="{s300}" fill="{BRASS}" stroke="#7a5a1a" stroke-width="3"/>
  <rect x="{x2}" y="{base - s650}" width="{s650}" height="{s650}" fill="{CORAL}" stroke="#8a2a1a" stroke-width="3"/>
  <rect x="{x3}" y="{base - s1400}" width="{s1400}" height="{s1400}" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="18 12"/>
  <text x="{x1 + s300 / 2}" y="{base + 56}" text-anchor="middle" class="fr" font-size="50" font-weight="800" fill="{INK}">$300B</text>
  <text x="{x1 + s300 / 2}" y="{base + 92}" text-anchor="middle" class="in" font-size="23" font-weight="700" fill="#6a4a10">investment in shares</text>
  <text x="{x2 + s650 / 2}" y="{base + 56}" text-anchor="middle" class="fr" font-size="50" font-weight="800" fill="{INK}">$650B</text>
  <text x="{x2 + s650 / 2}" y="{base + 92}" text-anchor="middle" class="in" font-size="23" font-weight="700" fill="#8a2a1a">borrowing</text>
  <text x="{x3 + s1400 / 2}" y="{base + 56}" text-anchor="middle" class="fr" font-size="50" font-weight="800" fill="{INK}">$1.4T</text>
  <text x="{x3 + s1400 / 2}" y="{base + 92}" text-anchor="middle" class="in" font-size="23" font-weight="700" fill="{INK}">promised future purchases</text>
  <text x="{x3 + s1400 / 2}" y="{base - s1400 / 2 - 10}" text-anchor="middle" class="in" font-size="30" font-weight="700" fill="{INK}">promised,</text>
  <text x="{x3 + s1400 / 2}" y="{base - s1400 / 2 + 30}" text-anchor="middle" class="in" font-size="30" font-weight="700" fill="{INK}">not yet revenue</text>
  <!-- lenders: debt enters from its own edge, not from the share investors -->
  <path d="M{x2 + s650 / 2} 150 V{base - s650 - 24}" stroke="{CORAL}" stroke-width="6" stroke-dasharray="4 12" stroke-linecap="round"/>
  <text x="{x2 + s650 / 2}" y="128" text-anchor="middle" class="in" font-size="22" font-weight="700" fill="#8a2a1a">from lenders</text>
  <!-- three states, never merged -->
  <g transform="translate(1500 330)" class="in" font-size="22" fill="{INK}">
    <rect width="22" height="22" fill="none" stroke="{INK}" stroke-width="3" stroke-dasharray="5 3"/><text x="34" y="18">commitment: promised</text>
    <rect y="36" width="22" height="22" fill="{EARNED}"/><text x="34" y="54">revenue: only on delivery</text>
    <rect y="72" width="22" height="22" fill="#14213d"/><text x="34" y="90">cash: only when the buyer pays</text>
  </g>
  <text x="240" y="820" class="in" font-size="19" fill="#6a604e">Area proportional to value. 14 publicly disclosed deals since 2023; the IMF does not name the deals or the lenders.</text>
</svg>'''
    body = (ledger_bg() + svg
            + tag("ACTUAL", "14 disclosed deals, 2023–2026 · IMF GFSR Oct 2026, ch. 1, Fig. 1.2")
            + caption("Those promises are not revenue yet. Revenue is earned only as the chips are delivered and the computing is provided…")
            + frame_label("H3·d", "c05_17b–d · three objects, never merged; the outline is never filled"))
    return body, "", {"vignette": .3, "grain": .04}


# ── world w8: the evidence desk ──────────────────────────────────────────────────────────────────────────────────
@frame
def h3_e_lucent():
    page = f'''<div style="position:absolute;left:520px;top:90px;width:860px;height:900px;background:#fbf8f0;transform:rotate(-1.5deg);box-shadow:0 30px 60px rgba(0,0,0,.6);
      font:400 21px 'Times New Roman',serif;color:#222;padding:50px 64px;box-sizing:border-box;line-height:1.5">
  <div style="font:700 15px Inter;letter-spacing:.12em;color:#666">LUCENT TECHNOLOGIES · ANNUAL REPORT 2002 · MD&amp;A · excerpts retyped, layout simplified</div>
  <div style="font-weight:700;margin:18px 0 8px">Customer financing commitments</div>
  <p style="margin:0 0 12px">…as a condition of obtaining or bidding on infrastructure projects… to established companies as well as start up companies…</p>
  <div style="border-top:2px solid #222;border-bottom:2px solid #222;margin:16px 0;padding:8px 0">
    <div style="display:flex;justify-content:space-between;padding:6px 0;background:#fff1c8"><span>Commitments to extend credit (loans)</span><span>┐</span></div>
    <div style="display:flex;justify-content:space-between;padding:6px 0;background:#fff1c8"><span>Third-party financial guarantees</span><span>┘</span></div>
    <div style="display:flex;justify-content:space-between;padding:8px 0;font-weight:700;border-top:1px solid #222"><span>…increased to $8.1 billion at September 30, 2000</span><span></span></div>
  </div>
  <p style="margin:12px 0;font:500 19px Inter;color:#6a604e">[Customer Winstar: Chapter 11, 18 April 2001]</p>
  <p style="margin:12px 0">…charges for customer financings of approximately <span style="background:#ffd2c0;padding:0 4px">$1.8 billion</span> and <span style="background:#ffd2c0;padding:0 4px">$765 million</span> during fiscal 2001 and 2002…</p>
</div>
<div style="position:absolute;left:70px;top:330px;width:420px;font:700 30px Inter;color:#f6efe0;text-shadow:0 2px 8px #000">
  <div style="font:800 64px Fraunces;color:{BRASS}">$8.1B</div>financing commitments<div style="font:500 21px Inter;color:#d8d0c0;margin-top:8px">loans + guarantees of customers' debts · 30 Sep 2000</div></div>
<div style="position:absolute;left:1420px;top:520px;width:420px;font:700 30px Inter;color:#f6efe0;text-shadow:0 2px 8px #000">
  <div style="font:800 64px Fraunces;color:{CORAL}">≈ $2.6B</div>charges on that financing<div style="font:500 21px Inter;color:#d8d0c0;margin-top:8px">$1.8B (FY2001) + $765M (FY2002)</div></div>'''
    lamp = LF.glow([(900, 300, 700, "#ffe6b0")], opacity=.45)
    body = ('<div class="full" style="background:radial-gradient(ellipse at 45% 35%,#5a4430 0%,#2a1e16 55%,#120c08 100%)"></div>' + lamp + page
            + tag("ACTUAL", "Lucent Technologies, Annual Report 2002 (Form 10-K, Ex. 13) · SEC EDGAR")
            + caption("…and Lucent took about two point six billion dollars of charges on that financing.")
            + frame_label("H3·e", "c05_20a–b · the evidence desk: the filing, loans and guarantees shown apart"))
    return body, "", {"vignette": .6, "grain": .05}
