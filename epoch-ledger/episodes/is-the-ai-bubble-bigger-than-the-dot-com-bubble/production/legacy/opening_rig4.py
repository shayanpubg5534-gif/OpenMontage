"""q01–q02 · the opening (H1), rebuilt so every narration beat shows its own subject; the fibre strand connects them.

  c01_01  the online store's packing floor, 1999: belief made physical (busy floor, the share price climbing)
  c01_02  "They were right." — the strand catches the sun at the 1999 trench (the connecting thread)
  c01_03  the ledger table: the real Fed Z.1 series drawn out of the ledger's rule lines (ACTUAL)
  c01_04  "Companies collapsed" — the same floor goes dark · "Investors lost fortunes" — the kitchen, the statement
          · "…revolutions in history…" — the build-out at the trench (wide) · "…disasters" — the strand goes in, dark
  c01_05–06  match cut: 2026, her trench; the halls light on "artificial intelligence"
  c01_07  data centres (the build, aerial) · processors (a tray slides into a rack) · investors' bets (industries, brass)
  c01_08  "beneath" — the ground opens: her new cable above, the old dark strand below (illustration)
  c01_09  the question: the lit campus beside the dark floor, split by the strand
  c01_10  back down the old strand to 1999
Original implementation.
"""
from __future__ import annotations

import json
import math

from common import (BRASS, CORAL, CSS, EARNED, INK, PAPER, PLATES, W, WE, Sprite, fade_in, fade_out, layer, line, person_js, tag, EP)
from plates import Camera, Shot, LF, render as plate, trench_sky
import worlds as WD

C_CLOSE = Camera([-0.75, 1.55, 3.2], [-0.75, 0.9, -40], 50)        # the trench framing, 1999 and 2026 (match cut)
C_WIDE = Camera([-0.2, 2.1, 7.5], [-0.6, 1.4, -60], 48)             # the trench to the horizon
C_BUILD = Camera([6, 30, -60], [0, 6, -420], 44)                     # over the halls' roofs to the frame and crane
C_CAMPUS = Camera([-7, 9, 14], [1, 2, -90], 55)                       # the campus wide
C_FLOOR = Camera([3.5, 3.0, 12], [-1.0, 2.4, -40], 54)               # the packing floor, 1999
C_FLOOR_LOW = Camera([-2.4, 1.2, 6.5], [0.8, 3.2, -40], 50)          # low along the line, 2001
NIGHT_SKY = lambda seed=11: LF.sky("night", sun=None, clouds=5, seed=seed)

# ── timing (locked narration) ────────────────────────────────────────────────────────────────────────────────────
T0 = 0.0
CUT_RIGHT = round(W("they", 6.5) - .25, 3)              # "They were right."
CUT_LEDGER = round(W("but", 7.5) - .2, 3)               # "…trillions of dollars in market value…"
CUT_DARK = round(W("companies", 13) - .25, 3)           # "Companies collapsed,"
CUT_KITCHEN = round(W("investors", 15) - .3, 3)         # "investors lost fortunes,"
CUT_WIDE = round(W("and", 17.5) - .25, 3)               # "and one of the greatest technological revolutions in history"
CUT_LOWER = round(W("associated", 21.5) - .3, 3)        # "…associated with … spectacular financial disasters."
CUT_HER = round(line("c01_05")[0] - .25, 3)             # match cut → 2026
Q01_END = CUT_HER
CUT_BUILD = round(W("technology", 35) - .3, 3)          # "Technology giants are constructing…"
CUT_CHIPS = round(W("semiconductor", 40) - .3, 3)       # "Semiconductor companies are selling advanced processors."
CUT_BETS = round(W("investors", 45) - .3, 3)            # "Investors are betting on a future…"
CUT_BENEATH = round(line("c01_08")[0] - .25, 3)         # "But beneath this historic investment boom…"
CUT_SPLIT = round(line("c01_09")[0] - .25, 3)           # the question
CUT_BACK = round(line("c01_10")[0] - .25, 3)            # "…travel back…"
Q02_END = round(line("c02_01")[0] - .15, 3)


def grass(seed: int, n: int = 150, y0: int = 780, skip=None) -> str:
    """Hand-drawn prairie tufts for the near verge (deterministic), drawn in a foreground parallax layer."""
    a = seed
    def rnd():
        nonlocal a
        a = (a * 16807) % 2147483647
        return a / 2147483647
    out = []
    for _ in range(n):
        x, y = rnd() * 2000 - 40, y0 + rnd() * (1120 - y0)
        if skip and skip[0] < x < skip[1] and y < skip[2]:
            continue
        h = 20 + rnd() * 46 * (y - y0 + 80) / (1120 - y0 + 80)
        c1 = "#4e4a24" if rnd() < .5 else "#7d7840"
        out.append(f'<path d="M{x:.0f} {y:.0f} q{-4 + rnd() * 8:.1f} {-h * .6:.1f} {-8 + rnd() * 16:.1f} {-h:.1f} M{x + 3:.0f} {y:.0f} '
                   f'q2 {-h * .5:.1f} {6 + rnd() * 10:.1f} {-h * .8:.1f} M{x - 3:.0f} {y:.0f} q-3 {-h * .4:.1f} {-9 - rnd() * 6:.1f} {-h * .7:.1f}" '
                   f'stroke="{c1}" stroke-width="{2.5 + rnd() * 2.5:.1f}" fill="none" stroke-linecap="round"/>')
    return f'<svg class="full" viewBox="0 0 1920 1080">{"".join(out)}</svg>'


def wires(cam, x=11.8, h=8.6, z0=-14, z1=-560, step=38) -> str:
    """Telephone wires sagging between the pole crossarms (catenary-ish, projected)."""
    paths = []
    for dx in (-.95, -.35, .35, .95):
        for z in range(z0, z1, -step):
            a, b = [x + dx, h - .58, z], [x + dx, h - .58, z - step]
            pts = []
            for i in range(13):
                u = i / 12
                p = cam.project([a[0], a[1] - .55 * 4 * u * (1 - u), a[2] + (b[2] - a[2]) * u])
                if p:
                    pts.append(f"{p[0]:.1f} {p[1]:.1f}")
            if len(pts) > 2:
                paths.append("M" + " L".join(pts))
    return f'<svg class="full" viewBox="0 0 1920 1080"><path d="{" ".join(paths)}" fill="none" stroke="#2a1c22" stroke-width="1.6" opacity=".8"/></svg>'


# ── data: Fed Z.1, US nonfinancial corporate equities (FRED NCBEILQ027S), $ millions, quarterly ─────────────────────
def z1_series():
    rows = (EP / "data/fed_z1_nonfin_corp_equities_1999_2003.csv").read_text().split("\n")[1:]
    out = []
    for r in rows:
        if r.strip():
            d, v = r.split(",")
            y, m, _ = (int(k) for k in d.split("-"))
            if y < 2003 or (y == 2003 and m == 1):
                out.append((y + (m - 1) / 12, float(v) / 1e6, d))
    return out


def sky_chart(t_draw0: float, t_peak: float, t_fall0: float, t_fall1: float, t_gap: float, t_end: float):
    """The real fall drawn across the dawn sky: rises to the 2000 Q1 peak, falls to the 2002 Q3 low with the words."""
    z = z1_series()
    X0, Wd, Y0, Hh = 150, 1150, 175, 230
    px = lambda yr: X0 + (yr - 1999) / 4 * Wd
    py = lambda v: Y0 + Hh - (v - 7) / 10 * Hh
    pts = [(px(x), py(v)) for x, v, _ in z]
    seg = [0.0]
    for i in range(1, len(pts)):
        seg.append(seg[-1] + math.dist(pts[i - 1], pts[i]))
    tot = seg[-1]
    i_peak = next(i for i, (_, _, d) in enumerate(z) if d == "2000-01-01")
    i_low = next(i for i, (_, _, d) in enumerate(z) if d == "2002-07-01")
    f_peak, f_low = seg[i_peak] / tot, seg[i_low] / tot
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    (hx, hy), (lx, ly) = pts[i_peak], pts[i_low]
    ticks = "".join(f'<text x="{px(y):.0f}" y="{Y0 + Hh + 52}" text-anchor="middle" class="in" font-size="26" font-weight="500" fill="#f6dcc4" opacity=".85">{y}</text>'
                    f'<path d="M{px(y):.0f} {Y0 + Hh + 14} v12" stroke="#f6dcc4" stroke-width="2" opacity=".6"/>' for y in (1999, 2000, 2001, 2002, 2003))
    svg = f'''<svg class="full" viewBox="0 0 1920 1080" id="zc">
  <defs><filter id="zbl" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="8"/></filter></defs>
  <g id="zc-axis" opacity="0"><text x="{pts[0][0] - 14:.0f}" y="{pts[0][1] + 8:.0f}" text-anchor="end" class="in" font-size="28" font-weight="500" fill="#f6dcc4">1999</text></g>
  <g id="zc-end" opacity="0"><text x="{pts[-1][0] + 14:.0f}" y="{pts[-1][1] - 14:.0f}" class="in" font-size="28" font-weight="500" fill="#f6dcc4">2003</text></g>
  <path id="zc-glow" d="{d}" pathLength="1" fill="none" stroke="#ffd98a" stroke-width="18" opacity=".45" filter="url(#zbl)" stroke-dasharray="1 1" stroke-dashoffset="1"/>
  <path id="zc-line" d="{d}" pathLength="1" fill="none" stroke="{BRASS}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1"/>
  <g id="zc-hi" opacity="0"><circle cx="{hx:.1f}" cy="{hy:.1f}" r="11" fill="{BRASS}" stroke="#fff3d0" stroke-width="3"/>
    <text x="{hx:.1f}" y="{hy - 34:.1f}" text-anchor="middle" class="fr" font-size="60" font-weight="800" fill="#fff3d6">$16.3T</text>
    <text x="{hx + 120:.1f}" y="{hy - 40:.1f}" class="in" font-size="28" font-weight="500" fill="#f6dcc4">2000 Q1</text></g>
  <g id="zc-lo" opacity="0"><circle cx="{lx:.1f}" cy="{ly:.1f}" r="11" fill="{BRASS}" stroke="#fff3d0" stroke-width="3"/>
    <text x="{lx:.1f}" y="{ly + 72:.1f}" text-anchor="middle" class="fr" font-size="60" font-weight="800" fill="#fff3d6">$8.7T</text>
    <text x="{lx + 110:.1f}" y="{ly + 66:.1f}" class="in" font-size="28" font-weight="500" fill="#f6dcc4">2002 Q3</text></g>
  <g id="zc-gap" opacity="0"><path d="M{hx + 40:.1f} {hy:.1f} H{lx + 190:.1f} M{lx + 30:.1f} {ly:.1f} H{lx + 190:.1f} M{lx + 175:.1f} {hy + 6:.1f} V{ly - 6:.1f}" stroke="#ffd2b8" stroke-width="3" stroke-dasharray="8 8" fill="none"/>
    <text x="{lx + 205:.1f}" y="{(hy + ly) / 2 + 18:.1f}" class="fr" font-size="50" font-weight="800" fill="#ffd2b8">−$7.6 trillion</text></g>
</svg>'''
    js = [f"tl.to('#zc-axis', {{ opacity: 1, duration: .6 }}, {t_draw0 - .3:.3f});",
          f"tl.to(['#zc-line', '#zc-glow'], {{ attr: {{ 'stroke-dashoffset': {1 - f_peak:.4f} }}, duration: {t_peak - t_draw0:.3f}, ease: 'power1.inOut' }}, {t_draw0:.3f});",
          f"tl.fromTo('#zc-hi', {{ opacity: 0, scale: .8, transformOrigin: '{hx:.0f}px {hy:.0f}px' }}, {{ opacity: 1, scale: 1, duration: .45, ease: 'back.out(2)' }}, {t_peak:.3f});",
          f"tl.to(['#zc-line', '#zc-glow'], {{ attr: {{ 'stroke-dashoffset': {1 - f_low:.4f} }}, duration: {t_fall1 - t_fall0:.3f}, ease: 'power2.in' }}, {t_fall0:.3f});",
          f"tl.fromTo('#zc-lo', {{ opacity: 0, scale: .8, transformOrigin: '{lx:.0f}px {ly:.0f}px' }}, {{ opacity: 1, scale: 1, duration: .45, ease: 'back.out(2)' }}, {t_fall1:.3f});",
          f"tl.to(['#zc-line', '#zc-glow'], {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: 1.2, ease: 'power1.out' }}, {t_fall1 + .5:.3f});",
          f"tl.to('#zc-gap', {{ opacity: 1, duration: .5 }}, {t_gap:.3f}); tl.to('#zc-end', {{ opacity: 1, duration: .4 }}, {t_fall1 + 1.5:.3f});",
          f"tl.to('#zc', {{ opacity: .35, duration: 1.2 }}, {t_end - 1.5:.3f});"]
    return svg, "\n".join(js)


def strand_fx(pid: str, reel_xy, bundle_col: str, glint_t: float | None = None, into=None) -> str:
    """The bundle runs from the reel to the right grip; one glass strand from the right grip to the raised left grip."""
    g = f"{pid}-fx"
    into_js = f"const q = {json.dumps(into)};" if into else "const q = null;"
    glint = f"const gl = t >= {glint_t} ? Math.max(0, 1 - Math.abs(t - {glint_t + .35}) / .9) : 0;" if glint_t else "const gl = 0;"
    return f"""
DECO.onFrame(t => {{ const el = document.getElementById('{g}'); if (!el) return; {into_js} {glint}
  const r = {json.dumps(reel_xy)}, R = DECO.grip('{pid}', 'R', 26), L = DECO.grip('{pid}', 'L', 22);
  const sag = (a, b, s) => `M${{a[0]}} ${{a[1]}} Q${{(a[0] + b[0]) / 2}} ${{Math.max(a[1], b[1]) + s}} ${{b[0]}} ${{b[1]}}`;
  let h = `<path d="${{sag(r, R, 90)}}" stroke="#141820" stroke-width="10" fill="none" stroke-linecap="round"/><path d="${{sag(r, R, 90)}}" stroke="{bundle_col}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
  if (q) h += `<path d="M${{R[0]}} ${{R[1]}} Q${{R[0] - 40}} ${{R[1] + 120}} ${{q[0]}} ${{q[1]}}" stroke="#141820" stroke-width="9" fill="none"/><path d="M${{R[0]}} ${{R[1]}} Q${{R[0] - 40}} ${{R[1] + 120}} ${{q[0]}} ${{q[1]}}" stroke="{bundle_col}" stroke-width="6" fill="none"/>`;
  const dx = L[0] - R[0], dy = L[1] - R[1], far = Math.hypot(dx, dy) > 30;
  if (far) {{ const tip = [L[0] - 18, L[1] - 26];
    h += `<path d="M${{R[0]}} ${{R[1]}} C${{R[0] + 20}} ${{R[1] - 60}} ${{L[0] - 10}} ${{L[1] + 50}} ${{L[0]}} ${{L[1]}} L${{tip[0]}} ${{tip[1]}}" stroke="#e8dcc0" stroke-width="2.4" fill="none" stroke-linecap="round"/>`;
    if (gl > 0) h += `<circle cx="${{tip[0]}}" cy="${{tip[1]}}" r="${{40 + 70 * gl}}" fill="url(#glint)" opacity="${{gl}}"/><path d="M${{tip[0] - 90 * gl}} ${{tip[1]}} H${{tip[0] + 90 * gl}} M${{tip[0]}} ${{tip[1] - 60 * gl}} V${{tip[1] + 60 * gl}}" stroke="#fffbe8" stroke-width="2.5" opacity="${{gl}}"/>`;
    else h += `<circle cx="${{tip[0]}}" cy="${{tip[1]}}" r="4" fill="#fffbe8" opacity=".8"/>`; }}
  el.innerHTML = h; }});"""


GLINT_DEFS = ('<defs><radialGradient id="glint"><stop offset="0" stop-color="#fffef4" stop-opacity="1"/><stop offset=".25" stop-color="#fff1c0" '
              'stop-opacity=".6"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient></defs>')


def cable_fx(pid: str, reel_xy, into_xy, col: str = "#e0782a", speed_from: float = 0, speed_to: float = 0) -> str:
    """Her orange cable: reel → both hands → down into the duct, its jacket markings sliding as she pulls."""
    g = f"{pid}-fx"
    return f"""
DECO.onFrame(t => {{ const el = document.getElementById('{g}'); if (!el) return;
  const r = {json.dumps(reel_xy)}, q = {json.dumps(into_xy)}, A = DECO.grip('{pid}', 'L', 24), B = DECO.grip('{pid}', 'R', 24);
  const a = A[0] < B[0] ? A : B, b = A[0] < B[0] ? B : A;
  const d = `M${{r[0]}} ${{r[1]}} Q${{(r[0] + a[0]) / 2}} ${{Math.max(r[1], a[1]) + 70}} ${{a[0]}} ${{a[1]}} L${{b[0]}} ${{b[1]}} Q${{b[0] + 30}} ${{b[1] + 140}} ${{q[0]}} ${{q[1]}}`;
  const pull = Math.min(t, {speed_to}) - {speed_from} > 0 ? (Math.min(t, {speed_to}) - {speed_from}) * 110 : 0;
  el.innerHTML = `<path d="${{d}}" stroke="#1b1410" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/>` +
    `<path d="${{d}}" stroke="{col}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/>` +
    `<path d="${{d}}" stroke="#fff3e0" stroke-width="3" fill="none" stroke-dasharray="4 46" stroke-dashoffset="${{-pull}}" opacity=".7"/>`; }});"""


def hand_over_hand(pid: str, t0: float, t1: float, front, back, period: float = 1.25, lean=(10, 16)) -> str:
    """Alternate grips along a line (front ↔ back), the body leaning into each pull."""
    js, t, k = [], t0, 0
    sides = ("R", "L")
    while t < t1 - period * .5:
        s, o = sides[k % 2], sides[(k + 1) % 2]
        js.append(f"R4.key('{pid}', 'handW{s}', {t:.2f}, {json.dumps(back)}, {period * .55:.2f}, 'inOut');")
        js.append(f"R4.key('{pid}', 'handW{o}', {t:.2f}, {json.dumps(front)}, {period * .5:.2f}, 'inOut');")
        js.append(f"R4.key('{pid}', 'lean', {t:.2f}, {lean[1] if k % 2 else lean[0]}, {period * .5:.2f}, 'inOut');")
        t += period * .55
        k += 1
    return "\n".join(js)


def crouch(pid: str, t: float, depth: float, d: float = .8) -> str:
    return f"{{ const r = R4.val('{pid}', 'root', {t:.2f}); R4.key('{pid}', 'root', {t:.2f}, [r[0], r[1] + {depth}, r[2]], {d}, 'inOut'); }}"


def stand_up(pid: str, t: float, d: float = 1.0) -> str:
    return f"{{ const c = R4.chars['{pid}'], b = c.b, r = R4.val('{pid}', 'root', {t:.2f}); R4.key('{pid}', 'root', {t:.2f}, [r[0], c.ground - b.ankle - b.shin - b.thigh + 2.5, r[2]], {d}, 'inOut'); }}"



# ── shots ─────────────────────────────────────────────────────────────────────────────────────────────────────────
TRUCK_JS = r"""
// a flatbed carrying wrapped server racks, drawn live in 3D over the plate (a handful of boxes per frame)
function rackTruck(sc, z, o) { o = o || {}; const x = 3.4, dark = { color: '#26282e' }, cab = { color: '#c2412e', gloss: .3 }, c0 = z + 9.5;
  sc.box([x - 1.25, .55, c0], [x + 1.25, 3.0, c0 + 2.6], cab); sc.box([x - 1.1, 1.9, c0 + 2.58], [x + 1.1, 2.8, c0 + 2.62], { color: '#2c3646', gloss: .6 }, { shadow: false, bias: .05 });
  [x - .8, x + .8].forEach(px => sc.box([px - .25, .9, c0 + 2.6], [px + .25, 1.15, c0 + 2.63], { color: '#fff6d8', emissive: 1.3 }, { shadow: false, bias: .06 }));
  sc.box([x - 1.3, .55, z], [x + 1.3, 1.0, c0], dark);
  for (let k = 0; k < 4; k++) { const z0 = z + .3 + k * 2.3; sc.box([x - 1.05, 1.0, z0], [x + 1.05, 3.1, z0 + 1.7], { color: '#1c1f26', gloss: .35 });
    for (let j = 0; j < 6; j++) sc.box([x - .9, 1.3 + j * .28, z0 + 1.7], [x - .1, 1.36 + j * .28, z0 + 1.72], { color: '#7fd0ff', emissive: 1.0 }, { shadow: false, bias: .05 });
    sc.box([x - 1.07, 2.4, z0 - .02], [x + 1.07, 2.5, z0 + 1.72], { color: '#d9a23a' }, { shadow: false, bias: .03 }); }
  [z + 1.2, z + 3.4, c0 + 1.6].forEach(zz => [-1, 1].forEach(s => sc.wheel([x + s * 1.2, .5, zz], .5, .3, 'x', { color: '#151517' }, { seg: 14 })));
  return sc; }
"""

CRANE_JS = r"""
// the crane's hook block and a roof truss going up on the frame (live, projected with the plate's camera)
function trussAt(sc, y) { const s = { color: '#c9ccd2' }, z = -420;
  sc.box([-13.8, y, z - .25], [11.8, y + .3, z + .25], s, { shadow: false }); sc.box([-13.8, y + 1.6, z - .25], [11.8, y + 1.9, z + .25], s, { shadow: false });
  for (let x = -13.8; x < 11.8; x += 2.2) sc.box([x, y, z - .12], [x + .18, y + 1.9, z + .12], s, { shadow: false });
  sc.box([-.08, y + 1.9, z - .05], [.08, 63, z + .05], { color: '#2a2a2e' }, { shadow: false });
  sc.box([-.6, y + 2.2, z - .4], [.6, y + 3.0, z + .4], { color: '#e0a83a' }, { shadow: false });
  return sc; }
"""




# ── the packing floor: share-price board and the line's cartons (live over the plate) ────────────────────────────
def board_svg(cam: Camera, bid: str) -> tuple[str, dict]:
    """The share-price board's face, projected; returns the svg and its screen box for the animated line."""
    (a, b) = WD.FLOOR_BOARD
    p, q = cam.project(a), cam.project(b)
    x0, y0, x1, y1 = p[0], p[1], q[0], q[1]
    w, h = x1 - x0, y1 - y0
    box = dict(x0=x0 + w * .06, x1=x0 + w * .94, y0=y0 + h * .34, y1=y0 + h * .86)
    # a jagged rise (1999), then the fall (2001): illustrative shape only, no numbers (ILLUSTRATION)
    rise = [(0, .78), (.06, .74), (.1, .76), (.16, .66), (.22, .69), (.28, .58), (.33, .6), (.4, .46), (.45, .5), (.52, .36),
            (.57, .4), (.63, .26), (.68, .3), (.74, .16), (.8, .2), (.86, .08)]
    fall = [(.86, .08), (.89, .3), (.91, .26), (.94, .62), (.96, .58), (1.0, .95)]
    P = lambda pts: "M" + " L".join(f"{box['x0'] + u * (box['x1'] - box['x0']):.1f} {box['y0'] + v * (box['y1'] - box['y0']):.1f}" for u, v in pts)
    fs = max(12, h * .17)
    svg = (f'<svg class="full" viewBox="0 0 1920 1080" id="{bid}">'
           f'<defs><filter id="{bid}-g"><feGaussianBlur stdDeviation="2.2"/></filter></defs>'
           f'<g id="{bid}-on"><text x="{x0 + w * .06:.1f}" y="{y0 + h * .24:.1f}" font-family="Inter" font-weight="700" font-size="{fs:.1f}" fill="#ffcf6a" letter-spacing="2">SHARE PRICE</text>'
           f'<text id="{bid}-up" x="{x0 + w * .9:.1f}" y="{y0 + h * .26:.1f}" text-anchor="end" font-family="Inter" font-weight="700" font-size="{fs * 1.15:.1f}" fill="#ffcf6a" opacity="0">▲</text>'
           f'<path id="{bid}-rise" d="{P(rise)}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1" fill="none" stroke="#ffcf6a" stroke-width="{max(2.5, h * .05):.1f}" stroke-linejoin="round"/>'
           f'<path id="{bid}-riseg" d="{P(rise)}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1" fill="none" stroke="#ffcf6a" stroke-width="{max(6, h * .12):.1f}" opacity=".4" filter="url(#{bid}-g)"/>'
           f'<path id="{bid}-fall" d="{P(fall)}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1" fill="none" stroke="#ff6a4a" stroke-width="{max(2.5, h * .05):.1f}" stroke-linejoin="round"/></g></svg>')
    return svg, box


def conveyor_js(sid: str, cam: Camera, light: str, t0: float, t1: float, run_until: float | None = None, extra: str = "") -> str:
    """Cartons riding the line toward the dock (live 3D); they stop dead at `run_until` (the floor shuts)."""
    stop = f"Math.min(t, {run_until:.3f})" if run_until is not None else "t"
    return f"""{{ const cam = {cam.js()}; {light}
  DECO.onFrame(t => {{ if (t < {t0 - .1:.2f} || t > {t1 + .1:.2f}) return; const sc = S3.scene(), u = {stop};
    for (let k = 0; k < 16; k++) {{ const z = 11 - ((u * 1.25 + k * 4.1) % 64), w = .5 + (k % 3) * .12, h = .32 + (k % 4) * .08, x = ((k * 7) % 5 - 2) * .07;
      sc.box([x - w / 2, .95, z - w * .8], [x + w / 2, .95 + h, z], {{ color: k % 2 ? '#b88e5a' : '#a8804e' }});
      sc.box([x - w / 2 - .005, .95 + h * .45, z - w * .8 - .005], [x + w / 2 + .005, .95 + h * .55, z + .005], {{ color: '#c8b48a' }}, {{ shadow: false, bias: .02 }}); }}
    {extra}
    document.getElementById('{sid}-live').innerHTML = S3.render(sc, cam, L, {{ ow: 1.4, shadowBlur: 3, uid: '{sid}' }}); }}); }}"""


def carry_fx(pid: str, w: int = 70, h: int = 52, col: str = "#b88e5a", until: float = 999) -> str:
    """A carton held between both hands (drawn at the grips every frame)."""
    return f"""
DECO.onFrame(t => {{ const el = document.getElementById('{pid}-fx'); if (!el) return; if (t > {until}) {{ el.innerHTML = ''; return; }}
  const A = DECO.grip('{pid}', 'L', 18), B = DECO.grip('{pid}', 'R', 18), c = [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2], s = SPR['{pid}'][2];
  const W = {w} * s * 10, H = {h} * s * 10;
  el.innerHTML = `<rect x="${{c[0] - W / 2}}" y="${{c[1] - H * .7}}" width="${{W}}" height="${{H}}" fill="{col}" stroke="#1b1410" stroke-width="2"/>` +
    `<rect x="${{c[0] - W / 2}}" y="${{c[1] - H * .7 + H * .42}}" width="${{W}}" height="${{H * .14}}" fill="#d8c49a"/>`; }});"""


def shot_store(t0, t1):
    """c01_01 · 1999: the packing floor at full tilt — cartons riding the line, packers at work, the share price climbing."""
    sid = "s01a"
    bg = plate(PLATES, "p_floor", Shot("p_floor", "floor", C_FLOOR, {}))
    board, _ = board_svg(C_FLOOR, f"{sid}-bd")
    p1 = Sprite("pk1", C_FLOOR, [4.75, 0, 5.3])
    p2 = Sprite("pk2", C_FLOOR, [-4.6, 0, -4.4])
    tape = [p1.local([3.75, 1.5, 5.6]), p1.local([3.3, 1.5, 5.0]), p1.local([3.7, 1.5, 4.7])]
    t_ch = W("change", 4.5)
    html = (layer(sid, "bg", 12, f'<img class="plate" src="{bg}"/><svg class="full" id="{sid}-live" viewBox="0 0 1920 1080"></svg>{board}'
                  f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible"><g id="pk2-fx"></g>{p2.svg()}{p1.svg()}<g id="pk1-fx"></g></svg>')
            + tag(f"{sid}-tag", "ILLUSTRATION", "A fictional online store · 1999"))
    box_extra = "sc.box([3.05, 1.0, 4.55], [3.85, 1.48, 5.75], { color: '#b88e5a' }); sc.box([3.05, 1.2, 4.55], [3.85, 1.28, 5.75], { color: '#d8c49a' }, { shadow: false, bias: .02 });"
    js = [p1.reg(), p2.reg(), person_js("pk1", "pack1", 400, -70, 31, t0, t1), person_js("pk2", "pack2", 400, 75, 32, t0, t1),
          # he tapes a carton shut on the bench: two hands, the tape hand sweeping across the lid
          f"R4.reach('pk1', 'L', {t0:.2f}, {json.dumps(tape[0])}, .01, {{ shape: 0, look: false }}); R4.reach('pk1', 'R', {t0:.2f}, {json.dumps(tape[1])}, .01, {{ shape: 1, look: false }});",
          f"R4.key('pk1', 'headPitch', {t0:.2f}, 22); R4.key('pk1', 'lean', {t0:.2f}, 14); R4.express('pk1', {t0:.2f}, {{ smile: .3 }}, .01);",
          *[f"R4.reach('pk1', 'R', {t0 + .5 + k * 1.1:.2f}, {json.dumps(tape[2] if k % 2 == 0 else tape[1])}, .8, {{ shape: 1, look: false }});" for k in range(4)],
          # …and glances up at the board as the price ticks higher
          f"R4.look('pk1', {t_ch - .3:.2f}, [-260, -420], .5); R4.key('pk1', 'headPitch', {t_ch - .3:.2f}, -12, .6); R4.express('pk1', {t_ch:.2f}, {{ smile: .7, brow: [.3, .3] }}, .4);",
          # she lifts a carton from the bench and turns toward the line
          f"R4.reach('pk2', 'L', {t0:.2f}, [470, 560, 70], .01, {{ shape: 1, look: false }}); R4.reach('pk2', 'R', {t0:.2f}, [520, 560, 20], .01, {{ shape: 1, look: false }});",
          f"R4.key('pk2', 'lean', {t0:.2f}, 18); R4.key('pk2', 'headPitch', {t0:.2f}, 20);",
          f"R4.reach('pk2', 'L', {t0 + 1.4:.2f}, [440, 430, 80], .9, {{ shape: 1, look: false }}); R4.reach('pk2', 'R', {t0 + 1.4:.2f}, [500, 430, 30], .9, {{ shape: 1, look: false }}); R4.key('pk2', 'lean', {t0 + 1.4:.2f}, 2, .9); R4.key('pk2', 'headPitch', {t0 + 1.5:.2f}, 0, .8);",
          f"R4.turn('pk2', {t0 + 2.6:.2f}, 120, .9);",
          carry_fx("pk2", 80, 58),
          conveyor_js(sid, C_FLOOR, WD.FLOOR_LIGHT, t0, t1, extra=box_extra),
          f"tl.to(['#{sid}-bd-rise', '#{sid}-bd-riseg'], {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: {t1 - t0 - .6:.2f}, ease: 'power1.in' }}, {t0 + .3:.2f});",
          f"tl.to('#{sid}-bd-up', {{ opacity: 1, duration: .3, repeat: 3, yoyo: true }}, {t_ch - .2:.2f}); tl.set('#{sid}-bd-up', {{ opacity: 1 }}, {t_ch + 1.1:.2f});",
          f"tl.fromTo('#{sid}', {{ opacity: 0 }}, {{ opacity: 1, duration: .8, ease: 'power1.out' }}, {t0:.2f});",
          f"DL.set('{sid}', {t0:.2f}, {{ dolly: 0, focal: 1300, focus: [820, 470] }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ dolly: 1.1, truck: -.25, focal: 1300, ease: 'sine.inOut', focus: [820, 470] }});",
          fade_in(f"#{sid}-tag", t0 + .9), fade_out(f"#{sid}-tag", t1 - .6)]
    return sid, html, "\n".join(js)


def shot_right(t0, t1):
    """c01_02 · "They were right." — the strand they were burying: Dale lifts one glass fibre and it catches the sun."""
    sid = "s01b"
    sky, post = trench_sky(C_CLOSE)
    bg = plate(PLATES, "p_trench_close", Shot("p_trench_close", "trench", C_CLOSE, {}, sky, post))
    dl = Sprite("dale1", C_CLOSE, [0.45, 0, -0.2])
    reel = dl.screen([-2.3, 0.6, -4.4])
    t_right = W("right", 6.9)
    html = (layer(sid, "bg", 3.4, f'<img class="plate" src="{bg}"/>' + wires(C_CLOSE)
                  + f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible">{GLINT_DEFS}<g id="dale1-fx"></g>{dl.svg()}</svg>')
            + layer(sid, "fg", 2.4, grass(7, 170, 800, skip=(820, 1300, 1000)))
            + tag(f"{sid}-tag", "ILLUSTRATION", "Illustrative character · 1999").replace("opacity:0", "opacity:1"))
    js = [dl.reg(), person_js("dale1", "dale99", 400, -40, 11, t0, t1),
          f"R4.reach('dale1', 'R', {t0:.2f}, [330, 500, 80], .01, {{ shape: 1, look: false }}); R4.reach('dale1', 'L', {t0:.2f}, [175, 110, 80], .01, {{ shape: 3, look: false }});",
          f"R4.look('dale1', {t0:.2f}, [150, 80], .01); R4.key('dale1', 'headPitch', {t0:.2f}, -12); R4.express('dale1', {t0:.2f}, {{ smile: .2, brow: [.15, .15] }}, .01);",
          f"R4.reach('dale1', 'L', {t0 + .2:.2f}, [160, 70, 85], .7, {{ shape: 3, look: false }});",
          f"R4.express('dale1', {t_right - .1:.2f}, {{ smile: .65, brow: [.4, .4] }}, .4);",
          strand_fx("dale1", reel, "#1e232c", glint_t=t_right - .15),
          f"DL.set('{sid}', {t0:.2f}, {{ dolly: .2, focal: 1158, focus: [1100, 380] }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ dolly: .45, rise: .03, focal: 1158, ease: 'sine.out', focus: [1100, 380] }});"]
    return sid, html, "\n".join(js)


def shot_ledger(t0, t1):
    """c01_03 · the ledger table: the real market value of US companies' shares grows out of the ledger's rule lines,
    peaks, and falls by $7.6 trillion (ACTUAL, Fed Z.1, quarterly)."""
    sid = "s01c"
    z = z1_series()
    PX0, PX1, PY0, PY1 = 190, 1200, 240, 690           # chart box on the paper (paper px)
    px = lambda yr: PX0 + (yr - 1999) / 4 * (PX1 - PX0)
    py = lambda v: PY1 - (v - 6) / 12 * (PY1 - PY0)    # 6 … 18 $T across the box
    pts = [(px(x), py(v)) for x, v, _ in z]
    seg = [0.0]
    for i in range(1, len(pts)):
        seg.append(seg[-1] + math.dist(pts[i - 1], pts[i]))
    tot = seg[-1]
    i_peak = next(i for i, (_, _, d) in enumerate(z) if d == "2000-01-01")
    i_low = next(i for i, (_, _, d) in enumerate(z) if d == "2002-07-01")
    f_peak, f_low = seg[i_peak] / tot, seg[i_low] / tot
    (hx, hy), (lx, ly) = pts[i_peak], pts[i_low]
    hv, lv = z[i_peak][1], z[i_low][1]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    rules = "".join(f'<path d="M60 {y} H1440" stroke="#9fb8cc" stroke-width="2" opacity=".55"/>' for y in range(130, 860, 45))
    cols = "".join(f'<path d="M{x} 110 V830" stroke="#d8a0a0" stroke-width="2" opacity=".5"/>' for x in (130, 1360))
    years = "".join(f'<text x="{px(y):.0f}" y="{PY1 + 56}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="34" fill="#4a4038">{y}</text>'
                    f'<path d="M{px(y):.0f} {PY1 + 6} v16" stroke="#4a4038" stroke-width="3"/>' for y in (1999, 2000, 2001, 2002, 2003))
    paper = f'''<svg viewBox="0 0 1500 900" width="1500" height="900" style="position:absolute;left:0;top:0;overflow:visible">
  <defs><linearGradient id="{sid}-pp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbf4e2"/><stop offset="1" stop-color="#efe2c4"/></linearGradient>
    <filter id="{sid}-sh"><feGaussianBlur stdDeviation="14"/></filter><filter id="{sid}-gl"><feGaussianBlur stdDeviation="6"/></filter></defs>
  <rect x="18" y="30" width="1480" height="880" fill="#000" opacity=".45" filter="url(#{sid}-sh)"/>
  <rect width="1500" height="900" fill="url(#{sid}-pp)"/>{rules}{cols}
  <text x="160" y="86" font-family="Inter" font-weight="700" font-size="36" fill="{INK}">MARKET VALUE OF US COMPANIES’ SHARES</text>
  <text x="160" y="124" font-family="Inter" font-weight="500" font-size="26" fill="#6a604e">Nonfinancial companies · quarterly · trillions of dollars</text>
  <path d="M{PX0} {PY1} H{PX1}" stroke="#4a4038" stroke-width="3"/>{years}
  <path id="{sid}-glow" d="{d}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1" fill="none" stroke="{BRASS}" stroke-width="20" opacity=".35" filter="url(#{sid}-gl)"/>
  <path id="{sid}-line" d="{d}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1" fill="none" stroke="#b07d22" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
  <g id="{sid}-hi" opacity="0"><circle cx="{hx:.1f}" cy="{hy:.1f}" r="13" fill="{BRASS}" stroke="{INK}" stroke-width="3"/>
    <text x="{hx + 26:.1f}" y="{hy - 30:.1f}" font-family="Fraunces" font-weight="800" font-size="64" fill="{INK}">${hv:.1f} trillion <tspan font-family="Inter" font-weight="500" font-size="28" fill="#6a604e">early 2000 (Q1)</tspan></text></g>
  <g id="{sid}-lo" opacity="0"><circle cx="{lx:.1f}" cy="{ly:.1f}" r="13" fill="{BRASS}" stroke="{INK}" stroke-width="3"/>
    <text x="{lx - 26:.1f}" y="{ly + 66:.1f}" text-anchor="end" font-family="Fraunces" font-weight="800" font-size="60" fill="{INK}">${lv:.1f} trillion <tspan font-family="Inter" font-weight="500" font-size="28" fill="#6a604e">2002 (Q3)</tspan></text></g>
  <g id="{sid}-gap" opacity="0"><path d="M{lx + 40:.1f} {hy:.1f} H{lx + 110:.1f} V{ly:.1f} H{lx + 40:.1f}" stroke="#a0342a" stroke-width="5" fill="none"/>
    <text x="{lx + 128:.1f}" y="{(hy + ly) / 2 + 4:.1f}" font-family="Fraunces" font-weight="800" font-size="76" fill="#a0342a">−${hv - lv:.1f}</text>
    <text x="{lx + 130:.1f}" y="{(hy + ly) / 2 + 52:.1f}" font-family="Inter" font-weight="700" font-size="36" fill="#a0342a">trillion</text></g>
</svg>'''
    html = (f'<div class="full" id="{sid}-desk" style="background:radial-gradient(ellipse 75% 70% at 46% 40%, #8a5a34 0%, #5a3a22 55%, #2a1a10 100%)"></div>'
            f'<div class="full" style="opacity:.18;background:repeating-linear-gradient(97deg, rgba(0,0,0,.5) 0 2px, rgba(0,0,0,0) 2px 26px)"></div>'
            f'<div id="{sid}-cam" class="full" style="transform-origin:960px 520px"><div style="position:absolute;left:210px;top:120px;width:1500px;height:900px;'
            f'transform:perspective(2600px) rotateX(9deg) rotateZ(-1.2deg);transform-origin:750px 450px">{paper}</div></div>'
            f'<div class="full" style="pointer-events:none;background:radial-gradient(ellipse 60% 55% at 42% 36%, rgba(255,230,170,.22), rgba(0,0,0,0) 60%, rgba(0,0,0,.35) 100%)"></div>'
            + tag(f"{sid}-tag", "ACTUAL", "Market value of US nonfinancial companies’ shares · quarterly, 1999–2003 · Federal Reserve Z.1", top=28))
    t_tr = W("trillions", 8.5)
    t_fall0, t_fall1 = W("dollars", 9.5), WE("value", 10.5)
    js = [f"tl.to(['#{sid}-line', '#{sid}-glow'], {{ attr: {{ 'stroke-dashoffset': {1 - f_peak:.4f} }}, duration: {t_tr + .35 - t0 - .2:.3f}, ease: 'power1.inOut' }}, {t0 + .2:.3f});",
          f"tl.fromTo('#{sid}-hi', {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: .45, ease: 'back.out(2)' }}, {t_tr + .3:.3f});",
          f"tl.to(['#{sid}-line', '#{sid}-glow'], {{ attr: {{ 'stroke-dashoffset': {1 - f_low:.4f} }}, duration: {t_fall1 - t_fall0 + .3:.3f}, ease: 'power2.in' }}, {t_fall0:.3f});",
          f"tl.fromTo('#{sid}-lo', {{ opacity: 0, y: -12 }}, {{ opacity: 1, y: 0, duration: .45, ease: 'back.out(2)' }}, {t_fall1 + .3:.3f});",
          f"tl.fromTo('#{sid}-gap', {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: .5, ease: 'power2.out' }}, {W('disappearing', 11.5):.3f});",
          f"tl.to(['#{sid}-line', '#{sid}-glow'], {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: 1.0, ease: 'power1.out' }}, {W('disappearing', 11.5) + .3:.3f});",
          f"tl.fromTo('#{sid}-cam', {{ scale: 1.0 }}, {{ scale: 1.07, duration: {t1 - t0:.2f}, ease: 'sine.inOut' }}, {t0:.2f});",
          fade_in(f"#{sid}-tag", t0 + .3), fade_out(f"#{sid}-tag", t1 - .4)]
    return sid, html, "\n".join(js)


def shot_dark(t0, t1):
    """c01_04a · "Companies collapsed," — the same store, 2001: the line stops, the board crashes, the lamps go out."""
    sid = "s01d"
    lit = plate(PLATES, "p_floor_low", Shot("p_floor_low", "floor", C_FLOOR_LOW, {}))
    dark = plate(PLATES, "p_floor_low_dark", Shot("p_floor_low_dark", "floor", C_FLOOR_LOW, {"dark": True}))
    board, _ = board_svg(C_FLOOR_LOW, f"{sid}-bd")
    pk = Sprite("pk3", C_FLOOR_LOW, [1.9, 0, -3.2])
    t_col = W("collapsed", 13.8)
    html = (layer(sid, "bg", 9, f'<img class="plate" src="{dark}"/><img class="plate" id="{sid}-lit" src="{lit}"/>'
                  f'<svg class="full" id="{sid}-live" viewBox="0 0 1920 1080"></svg>{board}'
                  f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible">{pk.svg()}<g id="pk3-fx"></g></svg>'
                  f'<div class="full" id="{sid}-shade" style="opacity:0;background:linear-gradient(180deg, rgba(10,14,24,.55), rgba(10,14,24,.25))"></div>')
            + tag(f"{sid}-tag", "ILLUSTRATION", "The same fictional store · 2001").replace("opacity:0", "opacity:1"))
    js = [pk.reg(), person_js("pk3", "pack1", 400, -30, 33, t0, t1),
          f"R4.reach('pk3', 'L', {t0:.2f}, [320, 590, 110], .01, {{ shape: 1, look: false }}); R4.reach('pk3', 'R', {t0:.2f}, [420, 590, 110], .01, {{ shape: 1, look: false }});",
          f"R4.key('pk3', 'headPitch', {t0:.2f}, 6); R4.express('pk3', {t0:.2f}, {{ smile: .1 }}, .01);",
          # the lamps clunk off: he looks up, then sets the carton down on the stopped line and lets his arms drop
          f"R4.look('pk3', {t_col - .1:.2f}, [-120, -520], .4); R4.key('pk3', 'headPitch', {t_col:.2f}, -20, .5); R4.express('pk3', {t_col + .1:.2f}, {{ smile: -.35, brow: [-.4, .5] }}, .4);",
          f"R4.reach('pk3', 'L', {t_col + .9:.2f}, [230, 640, 90], .7, {{ shape: 1, look: false }}); R4.reach('pk3', 'R', {t_col + .9:.2f}, [330, 640, 90], .7, {{ shape: 1, look: false }}); R4.key('pk3', 'lean', {t_col + .9:.2f}, 16, .7);",
          f"R4.release('pk3', 'L', {t_col + 1.6:.2f}, .5); R4.release('pk3', 'R', {t_col + 1.6:.2f}, .5); R4.key('pk3', 'lean', {t_col + 1.6:.2f}, 3, .6); R4.key('pk3', 'headPitch', {t_col + 1.7:.2f}, 18, .5);",
          carry_fx("pk3", 36, 26, until=t_col + 1.55),
          conveyor_js(sid, C_FLOOR_LOW, WD.FLOOR_LIGHT, t0, t1, run_until=t0 + .01),
          f"tl.set(['#{sid}-bd-rise', '#{sid}-bd-riseg'], {{ attr: {{ 'stroke-dashoffset': 0 }} }}, {t0:.2f});",
          f"tl.to('#{sid}-bd-fall', {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: .8, ease: 'power3.in' }}, {t_col - .35:.2f});",
          f"tl.to('#{sid}-bd-on', {{ opacity: 0, duration: .08, repeat: 3, yoyo: true }}, {t_col + .6:.2f}); tl.set('#{sid}-bd-on', {{ opacity: 0 }}, {t_col + .95:.2f});",
          f"tl.to('#{sid}-lit', {{ opacity: .55, duration: .06 }}, {t_col - .05:.2f}); tl.to('#{sid}-lit', {{ opacity: .7, duration: .05 }}, {t_col + .1:.2f});",
          f"tl.to('#{sid}-lit', {{ opacity: .25, duration: .06 }}, {t_col + .5:.2f}); tl.to('#{sid}-lit', {{ opacity: 0, duration: .08 }}, {t_col + 1.0:.2f});",
          f"tl.to('#{sid}-shade', {{ opacity: 1, duration: .6 }}, {t_col + 1.0:.2f});",
          f"DL.set('{sid}', {t0:.2f}, {{ dolly: 0, focal: 1300, focus: [1000, 430] }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ dolly: .5, focal: 1300, ease: 'sine.out', focus: [1000, 430] }});"]
    return sid, html, "\n".join(js)


def shot_kitchen(t0, t1):
    """c01_04b · "investors lost fortunes," — the family kitchen, 2002: Dale with the brokerage statement."""
    sid = "s01e"
    import frames_h2 as F2
    room = F2.kitchen(2002, "evening")
    t_f = W("fortunes", 15.9)
    html = (f'<div id="{sid}-cam" class="full" style="transform-origin:560px 420px">{room}'
            f'<div class="full" style="background:radial-gradient(ellipse 50% 60% at 22% 30%, rgba(255,200,140,.25), rgba(0,0,0,0) 70%)"></div>'
            f'<div style="position:absolute;left:250px;top:120px;width:380px;height:950px"><svg viewBox="0 0 400 1000" width="380" height="950" overflow="visible">'
            f'<g id="dk"></g><g id="dk-fx"></g></svg></div></div>'
            f'<div class="full" style="background:linear-gradient(180deg, rgba(20,24,40,.1), rgba(20,24,40,.35))"></div>'
            + tag(f"{sid}-tag", "ILLUSTRATION", "Illustrative character · 2002").replace("opacity:0", "opacity:1"))
    js = ["SPR['dk'] = [250, 120, .95];", person_js("dk", "dale02", 200, 25, 41, t0, t1),
          f"R4.key('dk', 'handWR', {t0:.2f}, [250, 470, 120]); R4.key('dk', 'handWL', {t0:.2f}, [150, 480, 120]); R4.key('dk', 'headPitch', {t0:.2f}, 24);",
          f"R4.key('dk', 'gaze', {t0:.2f}, [.2, .9]); R4.express('dk', {t0:.2f}, {{ smile: -.15, brow: [-.2, .2] }}, .01);",
          # he reads it again, lowers it, and presses his hand to his brow
          f"R4.express('dk', {t_f - .3:.2f}, {{ smile: -.45, brow: [-.5, .55] }}, .4);",
          f"R4.key('dk', 'handWR', {t_f:.2f}, [270, 640, 90], .7); R4.reach('dk', 'L', {t_f + .2:.2f}, [215, 135, 90], .6, {{ shape: 0, look: false }});",
          f"R4.key('dk', 'headPitch', {t_f + .2:.2f}, 30, .6); R4.key('dk', 'eyeOpen', {t_f + .5:.2f}, .2, .4);",
          f"""DECO.onFrame(t => {{ const el = document.getElementById('dk-fx'); const c = R4.chars['dk']; if (!el || !c || !c.J) return;
  const w = c.J.wristR, e = c.J.elbowR, a = Math.atan2(w[1] - e[1], w[0] - e[0]) * 180 / Math.PI;
  el.innerHTML = `<g transform="translate(${{w[0]}} ${{w[1]}}) rotate(${{a - 80}})"><rect x="-70" y="-10" width="150" height="196" fill="#fffdf6" stroke="#8a7e66" stroke-width="2"/>
  <rect x="-70" y="-10" width="150" height="30" fill="{INK}"/><path d="M-56 40 h120 M-56 56 h90" stroke="#b8ac94" stroke-width="5"/>
  <path d="M-56 96 L-30 104 L-6 128 L18 150 L42 158 L64 174" fill="none" stroke="#a0342a" stroke-width="5" stroke-linejoin="round"/></g>`; }});""",
          f"tl.fromTo('#{sid}-cam', {{ scale: 1.0 }}, {{ scale: 1.08, duration: {t1 - t0:.2f}, ease: 'sine.inOut' }}, {t0:.2f});"]
    return sid, html, "\n".join(js)


def shot_wide(t0, t1):
    """c01_04c · "…one of the greatest technological revolutions in history…" — the build-out: the trench runs to the
    horizon, reels and crews along it, Dale feeding the bundle in the foreground. A crane up reveals the scale."""
    sid = "s01f"
    sky, post = trench_sky(C_WIDE, seed=9)
    bg = plate(PLATES, "p_trench_wide", Shot("p_trench_wide", "trench", C_WIDE, {}, sky, post))
    dl = Sprite("dale2", C_WIDE, [0.35, 0, -0.6])
    reel = dl.screen([-2.3, 0.6, -4.4])
    duct = dl.screen([-0.75, -0.9, 0.6])
    html = (layer(sid, "bg", 7.7, f'<img class="plate" src="{bg}"/>' + wires(C_WIDE)
                  + f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible">{GLINT_DEFS}<g id="dale2-fx"></g>{dl.svg()}</svg>')
            + layer(sid, "fg", 4.0, grass(19, 120, 860)))
    t_h = W("history", 20)
    js = [dl.reg(), person_js("dale2", "dale99", 400, -62, 12, t0, t1),
          crouch("dale2", t0, 140, .01),
          f"R4.reach('dale2', 'R', {t0:.2f}, [300, 700, 80], .01, {{ shape: 1, look: false }}); R4.reach('dale2', 'L', {t0:.2f}, [250, 740, 90], .01, {{ shape: 1, look: false }});",
          f"R4.key('dale2', 'headPitch', {t0:.2f}, 22); R4.key('dale2', 'gaze', {t0:.2f}, [-.5, .9]); R4.express('dale2', {t0:.2f}, {{ smile: .3 }}, .01);",
          hand_over_hand("dale2", t0 + .2, t_h, [300, 690, 90], [200, 800, 60], period=1.3, lean=(14, 22)),
          f"R4.look('dale2', {t_h:.2f}, [-260, 330], .8); R4.key('dale2', 'headPitch', {t_h + .1:.2f}, 0, .8); R4.express('dale2', {t_h + .3:.2f}, {{ smile: .5, brow: [.3, .3] }}, .5);",
          strand_fx("dale2", reel, "#1e232c", into=duct),
          f"DL.set('{sid}', {t0:.2f}, {{ rise: -.35, dolly: 1.2, focal: 1203, focus: [960, 640] }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ rise: .55, dolly: 0, focal: 1203, ease: 'sine.inOut', focus: [960, 640] }});"]
    return sid, html, "\n".join(js)


def shot_lower(t0, t1):
    """c01_04d · "…associated with one of its most spectacular financial disasters." — he lowers the dark bundle into
    the duct; the sun goes behind cloud. Ends on the trench framing that the 2026 shot repeats (match cut)."""
    sid = "s01g"
    sky, post = trench_sky(C_CLOSE)
    bg = plate(PLATES, "p_trench_close", Shot("p_trench_close", "trench", C_CLOSE, {}, sky, post))
    dl = Sprite("dale3", C_CLOSE, [0.45, 0, -0.2])
    reel = dl.screen([-2.3, 0.6, -4.4])
    duct = dl.screen([-0.75, -0.9, 0.9])
    t_dis = W("disasters", 24.5)
    html = (layer(sid, "bg", 3.4, f'<img class="plate" src="{bg}"/>' + wires(C_CLOSE)
                  + f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible">{GLINT_DEFS}<g id="dale3-fx"></g>{dl.svg()}</svg>')
            + layer(sid, "fg", 2.4, grass(7, 170, 800, skip=(820, 1300, 1000)))
            + f'<div class="full" id="{sid}-cloud" style="opacity:0;background:linear-gradient(180deg, rgba(40,30,60,.6), rgba(30,24,40,.35) 55%, rgba(20,16,24,.2))"></div>')
    js = [dl.reg(), person_js("dale3", "dale99", 400, -48, 13, t0, t1),
          crouch("dale3", t0, 120, .01),
          f"R4.reach('dale3', 'R', {t0:.2f}, [300, 690, 80], .01, {{ shape: 1, look: false }}); R4.reach('dale3', 'L', {t0:.2f}, [240, 720, 90], .01, {{ shape: 1, look: false }});",
          f"R4.key('dale3', 'headPitch', {t0:.2f}, 20); R4.key('dale3', 'gaze', {t0:.2f}, [-.6, .8]); R4.express('dale3', {t0:.2f}, {{ smile: .25 }}, .01);",
          hand_over_hand("dale3", t0 + .2, t_dis - .4, [300, 680, 90], [190, 790, 60], period=1.35, lean=(12, 20)),
          # the last of the bundle goes in; he straightens a little and looks down the line as the light goes flat
          f"R4.key('dale3', 'handWR', {t_dis - .3:.2f}, [250, 820, 60], .8); R4.release('dale3', 'L', {t_dis:.2f}, .7);",
          f"R4.look('dale3', {t_dis + .2:.2f}, [-200, 380], .9); R4.key('dale3', 'headPitch', {t_dis + .3:.2f}, 2, .9); R4.express('dale3', {t_dis + .4:.2f}, {{ smile: 0, brow: [-.1, .3] }}, .6);",
          strand_fx("dale3", reel, "#1e232c", into=duct),
          f"tl.to('#{sid}-cloud', {{ opacity: 1, duration: 2.2, ease: 'sine.inOut' }}, {W('spectacular', 23):.2f});",
          f"DL.set('{sid}', {t0:.2f}, {{ truck: .22, dolly: .3, focal: 1158 }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ truck: 0, dolly: 0, focal: 1158, ease: 'sine.inOut' }});"]
    return sid, html, "\n".join(js)


def shot_her_trench(t0, t1):
    """c01_05–06 · match cut: 2026, night, the same framing; Ines pulls the cable; on 'intelligence' the halls light."""
    sid = "s02a"
    dark = plate(PLATES, "p_campus_close_dark", Shot("p_campus_close_dark", "campus", C_CLOSE, {"dark": True}, NIGHT_SKY()))
    lit = plate(PLATES, "p_campus_close", Shot("p_campus_close", "campus", C_CLOSE, {}, NIGHT_SKY()))
    ine = Sprite("ines1", C_CLOSE, [0.45, 0, -0.2])
    reel = ine.screen([-2.3, 0.95, -4.8])
    duct = ine.screen([-0.7, -1.0, 1.2])
    t_ai = W("artificial", 33.5)
    html = (layer(sid, "bg", 3.4, f'<img class="plate" src="{dark}"/><img class="plate" id="{sid}-lit" src="{lit}" style="opacity:0"/>'
                  + f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible"><g id="ines1-fx"></g>{ine.svg()}</svg>')
            + tag(f"{sid}-tag", "ILLUSTRATION", "Illustrative characters · 2026"))
    js = [ine.reg(), person_js("ines1", "ines26", 400, -48, 21, t0, t1),
          f"R4.reach('ines1', 'R', {t0:.2f}, [330, 470, 80], .01, {{ shape: 1, look: false }}); R4.reach('ines1', 'L', {t0:.2f}, [230, 430, 90], .01, {{ shape: 1, look: false }});",
          f"R4.key('ines1', 'headPitch', {t0:.2f}, 10); R4.key('ines1', 'gaze', {t0:.2f}, [-.6, .3]); R4.express('ines1', {t0:.2f}, {{ smile: .05, brow: [.1, .25] }}, .01);",
          hand_over_hand("ines1", t0 + .2, t_ai - .3, [220, 420, 90], [360, 520, 60], period=1.2, lean=(6, 14)),
          # she stops, straightens, looks up at the halls as their lights come on; wipes her brow with her wrist
          f"R4.key('ines1', 'lean', {t_ai - .2:.2f}, 2, .6); R4.release('ines1', 'L', {t_ai:.2f}, .5, [-30, 230, 40]);",
          f"R4.look('ines1', {t_ai + .1:.2f}, [-60, -260], .7); R4.key('ines1', 'headPitch', {t_ai + .2:.2f}, -16, .8);",
          f"R4.express('ines1', {t_ai + .5:.2f}, {{ smile: .25, brow: [.45, .45] }}, .6);",
          f"R4.reach('ines1', 'L', {t1 - 1.6:.2f}, [345, 120, 70], .5, {{ shape: 0, look: false }}); R4.release('ines1', 'L', {t1 - .9:.2f}, .5, [-30, 230, 40]);",
          cable_fx("ines1", reel, duct, speed_from=t0, speed_to=t_ai - .3),
          f"tl.to('#{sid}-lit', {{ opacity: 1, duration: 1.1, ease: 'power2.inOut' }}, {t_ai + .05:.2f});",
          f"DL.set('{sid}', {t0:.2f}, {{ focal: 1158 }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ dolly: .35, rise: .05, focal: 1158, ease: 'sine.inOut', focus: [900, 470] }});",
          fade_in(f"#{sid}-tag", t0 + .6), fade_out(f"#{sid}-tag", t1 - .8)]
    return sid, html, "\n".join(js)




def shot_build(t0, t1):
    """c01_07a · "Technology giants are constructing enormous data centres." — aerial: a roof truss rises on the crane."""
    sid = "s02b"
    bg = plate(PLATES, "p_campus_build", Shot("p_campus_build", "campus", C_BUILD, {"kit": False}, NIGHT_SKY(13)))
    t_c, t_e = W("constructing", 37.5), WE("centers", 39.5)
    html = (layer(sid, "bg", 40, f'<img class="plate" src="{bg}"/><svg class="full" id="{sid}-live" viewBox="0 0 1920 1080"></svg>')
            + tag(f"{sid}-tag", "ILLUSTRATION", "A generic data-centre campus under construction"))
    js = [CRANE_JS,
          f"{{ const cam = {C_BUILD.js()}; {WD.CAMPUS_LIGHT}",
          f"  const ty = t => {{ const p = Math.min(1, Math.max(0, (t - {t_c - .4:.2f}) / {t_e - t_c + .6:.2f})); return 1 + 14.2 * (p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2); }};",
          f"  DECO.onFrame(t => {{ if (t < {t0 - .1:.2f} || t > {t1 + .1:.2f}) return; const sc = S3.scene(); trussAt(sc, ty(t));",
          f"    document.getElementById('{sid}-live').innerHTML = S3.render(sc, cam, L, {{ ow: 1.6, shadowBlur: 4, uid: 'bl' }}); }}); }}",
          f"DL.set('{sid}', {t0:.2f}, {{ truck: -1.5, rise: -.6, focal: 1362 }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ truck: 1.4, rise: .7, dolly: 1.6, focal: 1362, ease: 'sine.inOut' }});",
          fade_in(f"#{sid}-tag", t0 + .4), fade_out(f"#{sid}-tag", t1 - .5)]
    return sid, html, "\n".join(js)


def accelerator(x: float, y: float, k: int) -> str:
    """One accelerator module on the tray (top view): board, the large processor die, memory stacks, power stages."""
    hbm = "".join(f'<rect x="{x + dx}" y="{y + dy}" width="34" height="46" rx="3" fill="#2a2c34" stroke="#0c0d10" stroke-width="2"/>'
                  for dx in (18, 168) for dy in (34, 92))
    vrm = "".join(f'<rect x="{x + 30 + i * 22}" y="{y + 168}" width="14" height="14" fill="#5a5e66"/>' for i in range(8))
    return (f'<rect x="{x}" y="{y}" width="220" height="200" rx="6" fill="#1e2a3a" stroke="#0c0d10" stroke-width="3"/>'
            f'<rect x="{x + 58}" y="{y + 30}" width="104" height="112" rx="5" fill="#8f949c" stroke="#0c0d10" stroke-width="3"/>'
            f'<rect x="{x + 70}" y="{y + 42}" width="80" height="88" fill="#a8adb6" id="die{k}"/>'
            f'<path d="M{x + 70} {y + 42} l80 88" stroke="#dfe6ef" stroke-width="6" opacity=".35"/>{hbm}{vrm}'
            + "".join(f'<rect x="{x + 6 + i * 26}" y="{y + 192}" width="16" height="8" fill="#c8a04a"/>' for i in range(8)))


def shot_chips(t0, t1):
    """c01_07b · "Semiconductor companies are selling advanced processors." — install day: an AI server tray, its
    processors visible, slides into the rack; the rack's lights come on with the word."""
    sid = "s02c"
    t_s, t_p = W("selling", 42.5), W("processors", 43.5)
    rack = "".join(f'<rect x="80" y="{y}" width="700" height="56" fill="#22262e" stroke="#0a0b0e" stroke-width="2"/>'
                   + "".join(f'<circle cx="{120 + i * 18}" cy="{y + 28}" r="4.5" class="{sid}-led" fill="#1a3a2a"/>' for i in range(5))
                   + f'<rect x="240" y="{y + 14}" width="500" height="28" fill="#15181e"/>'
                   for y in list(range(60, 400, 64)) + list(range(560, 1040, 64)))
    tray = (f'<g id="{sid}-tray"><rect x="0" y="0" width="1060" height="300" rx="8" fill="#3a404c" stroke="#0a0b0e" stroke-width="4"/>'
            + "".join(accelerator(40 + i * 250, 50, i) for i in range(4))
            + '<rect x="1000" y="20" width="40" height="260" fill="#2a2e36"/>'
            + "".join(f'<path d="M1006 {40 + i * 22} h28" stroke="#4a505c" stroke-width="6"/>' for i in range(11))
            + '</g>')
    hands = ('<g id="{sid}-hands" fill="#e07a2a" stroke="#3a1a0a" stroke-width="3">'
             '<path d="M1110 70 C1070 70 1040 90 1030 120 L1026 150 C1034 166 1060 160 1072 146 L1150 110 Z"/>'
             '<path d="M1110 240 C1070 240 1040 220 1030 190 L1026 160 C1034 146 1060 150 1072 164 L1150 200 Z"/>'
             '<rect x="1120" y="40" width="420" height="240" rx="40" fill="#e8732a"/>'
             '<path d="M1180 40 V280 M1240 40 V280" stroke="#e8eef0" stroke-width="16"/></g>').replace("{sid}", sid)
    html = (f'<div class="full" style="background:radial-gradient(ellipse 70% 80% at 40% 50%, #1d2432, #0b0e14)"></div>'
            f'<div id="{sid}-cam" class="full" style="transform-origin:760px 500px">'
            f'<svg class="full" viewBox="0 0 1920 1080"><rect x="60" y="30" width="740" height="1050" fill="#0e1118" stroke="#3a404c" stroke-width="6"/>{rack}'
            f'<rect x="80" y="440" width="700" height="100" fill="#06070a"/></svg>'
            f'<div id="{sid}-slide" style="position:absolute;left:0;top:0;width:1920px;height:1080px">'
            f'<div style="position:absolute;left:700px;top:330px;width:1600px;height:400px;transform:perspective(1800px) rotateX(48deg);transform-origin:0 50%">'
            f'<svg viewBox="0 0 1600 320" width="1600" height="320" overflow="visible">{tray}</svg></div></div>'
            f'<div class="full" id="{sid}-glow" style="opacity:0;background:radial-gradient(ellipse 40% 50% at 25% 50%, rgba(120,200,255,.25), rgba(0,0,0,0) 70%)"></div></div>'
            + tag(f"{sid}-tag", "ILLUSTRATION", "A generic AI server tray: four processors and their memory"))
    js = [f"tl.fromTo('#{sid}-slide', {{ x: 520 }}, {{ x: 120, duration: {t_s - t0:.2f}, ease: 'power1.out' }}, {t0:.2f});",
          f"tl.to('#{sid}-slide', {{ x: -560, duration: {t_p - t_s + .1:.2f}, ease: 'power2.inOut' }}, {t_s:.2f});",
          f"tl.to('.{sid}-led', {{ attr: {{ fill: '#3fe07a' }}, duration: .05, stagger: {{ each: .02, from: 'start' }} }}, {t_p + .05:.2f});",
          f"tl.to('#{sid}-glow', {{ opacity: 1, duration: .5 }}, {t_p:.2f});",
          f"tl.fromTo('#{sid}-cam', {{ scale: 1.08 }}, {{ scale: 1.0, duration: {t1 - t0:.2f}, ease: 'sine.inOut' }}, {t0:.2f});",
          fade_in(f"#{sid}-tag", t0 + .3), fade_out(f"#{sid}-tag", t1 - .5)]
    return sid, html, "\n".join(js)


def industry_card(i: int, x: int, y: int, title: str, sid: str) -> tuple[str, str]:
    """A small illustrated window onto one industry, with its own loop of motion (each a different action)."""
    w, h = 400, 300
    cid = f"{sid}-c{i}"
    scenes = [
        # health care: a scanner ring, a bed sliding through it, a monitor trace
        (f'<rect width="{w}" height="{h}" fill="#dfe8ee"/><rect y="210" width="{w}" height="90" fill="#b8c6d0"/>'
         f'<circle cx="230" cy="160" r="92" fill="#f4f6f8" stroke="#5a6a7a" stroke-width="6"/><circle cx="230" cy="160" r="46" fill="#2a3440"/>'
         f'<g id="{cid}-a"><rect x="40" y="168" width="200" height="22" rx="8" fill="#f8fafb" stroke="#5a6a7a" stroke-width="4"/>'
         f'<circle cx="62" cy="160" r="14" fill="#e8b48c" stroke="#3a2a1e" stroke-width="3"/></g>'
         f'<rect x="300" y="30" width="80" height="56" rx="4" fill="#1a2430"/><path id="{cid}-b" d="M306 60 h14 l6 -14 l8 26 l6 -12 h50" stroke="#3fe07a" stroke-width="3" fill="none" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="1"/>',
         f"tl.fromTo('#{cid}-a', {{ x: -60 }}, {{ x: 40, duration: 4, ease: 'sine.inOut' }}, T); tl.to('#{cid}-b', {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: 1.2, repeat: 2, ease: 'none' }}, T);"),
        # manufacturing: a jointed robot arm swinging a part from a belt onto a pallet
        (f'<rect width="{w}" height="{h}" fill="#e6e1d6"/><rect y="226" width="{w}" height="74" fill="#9a968c"/>'
         f'<rect x="20" y="200" width="150" height="26" fill="#3a3e46"/><rect x="250" y="206" width="120" height="20" fill="#a8804e"/>'
         f'<rect x="196" y="196" width="40" height="30" fill="#e0a83a" stroke="#3a2a10" stroke-width="3"/>'
         f'<g id="{cid}-a" style="transform-origin:216px 196px"><rect x="208" y="96" width="18" height="104" rx="8" fill="#e0a83a" stroke="#3a2a10" stroke-width="3"/>'
         f'<g id="{cid}-b" style="transform-origin:217px 100px"><rect x="210" y="96" width="110" height="16" rx="7" fill="#e0a83a" stroke="#3a2a10" stroke-width="3"/>'
         f'<rect x="312" y="104" width="30" height="24" fill="#b88e5a" stroke="#3a2a10" stroke-width="2"/></g></g>',
         f"tl.fromTo('#{cid}-a', {{ rotation: -30 }}, {{ rotation: 25, duration: 1.6, repeat: 3, yoyo: true, ease: 'sine.inOut' }}, T); tl.fromTo('#{cid}-b', {{ rotation: 20 }}, {{ rotation: -15, duration: 1.6, repeat: 3, yoyo: true, ease: 'sine.inOut' }}, T);"),
        # farming: rows of crops, a tractor working down a row, the sun low
        (f'<rect width="{w}" height="{h}" fill="#f2dfa8"/><circle cx="330" cy="70" r="34" fill="#f6c24a"/>'
         + "".join(f'<path d="M-20 {150 + k * 30} Q200 {136 + k * 30} 420 {150 + k * 30}" stroke="{["#5a8a3a", "#7a9a4a"][k % 2]}" stroke-width="16" fill="none"/>' for k in range(5))
         + f'<g id="{cid}-a"><rect x="40" y="166" width="70" height="36" rx="4" fill="#c0402e" stroke="#2a1a10" stroke-width="3"/><rect x="78" y="140" width="30" height="30" fill="#2c3646" stroke="#2a1a10" stroke-width="3"/>'
         f'<circle cx="56" cy="206" r="16" fill="#1c1c1e"/><circle cx="100" cy="210" r="10" fill="#1c1c1e"/></g>',
         f"tl.fromTo('#{cid}-a', {{ x: -40 }}, {{ x: 260, duration: 6, ease: 'none' }}, T);"),
        # transport: a road through hills, a lorry following a route line to a depot
        (f'<rect width="{w}" height="{h}" fill="#cfe2ea"/><path d="M0 170 Q120 120 220 160 T400 140 V300 H0Z" fill="#8ab07a"/>'
         f'<path d="M-10 250 C100 230 200 200 410 190" stroke="#4a4e56" stroke-width="34" fill="none"/><path d="M-10 250 C100 230 200 200 410 190" stroke="#e8e4d8" stroke-width="3" stroke-dasharray="14 14" fill="none"/>'
         f'<rect x="330" y="134" width="60" height="44" fill="#d8d4c8" stroke="#3a3a3a" stroke-width="3"/>'
         f'<g id="{cid}-a"><rect x="0" y="214" width="58" height="28" fill="#2f6fb3" stroke="#1a1a1e" stroke-width="3"/><rect x="52" y="220" width="20" height="22" fill="#d8d4c8" stroke="#1a1a1e" stroke-width="3"/>'
         f'<circle cx="14" cy="246" r="7" fill="#111"/><circle cx="58" cy="246" r="7" fill="#111"/></g>',
         f"tl.fromTo('#{cid}-a', {{ x: -40, y: 10 }}, {{ x: 270, y: -46, duration: 5.5, ease: 'none' }}, T);"),
    ]
    body, anim = scenes[i]
    html = (f'<div id="{cid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h + 64}px;opacity:0">'
            f'<div id="{cid}-f" style="position:absolute;left:-6px;top:-6px;width:{w + 12}px;height:{h + 12}px;border-radius:16px;background:{BRASS};box-shadow:0 0 0 rgba(212,162,76,0)"></div>'
            f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="position:absolute;left:0;top:0;border-radius:12px">{body}</svg>'
            f'<div style="position:absolute;left:0;top:{h + 14}px;width:{w}px;text-align:center;font:700 34px Inter;color:#f4ead5;text-shadow:0 2px 8px #000">{title}</div></div>')
    return html, anim


def shot_bets(t0, t1):
    """c01_07c · "Investors are betting on a future where intelligent machines transform nearly every industry." —
    investors' money (brass = expected) reaches out, line by line, to the industries they expect AI to change."""
    sid = "s02d"
    cards, anims = [], []
    xs = [70, 530, 990, 1450]
    titles = ["Health care", "Manufacturing", "Farming", "Transport"]
    times = [W("future", 46.5), W("intelligent", 47.5), W("transform", 48.8), W("every", 50.2)]
    for i, (x, tt) in enumerate(zip(xs, titles)):
        h, a = industry_card(i, x, 470, tt, sid)
        cards.append(h)
        anims.append(a.replace("T)", f"{times[i]:.2f})"))
    src = (960, 250)
    lines = "".join(f'<path id="{sid}-l{i}" d="M{src[0]} {src[1] + 70} C{src[0]} {src[1] + 150} {x + 200} {380} {x + 200} 462" pathLength="1" stroke="{BRASS}" stroke-width="6" '
                    f'stroke-dasharray="1 1" stroke-dashoffset="1" fill="none"/>' for i, x in enumerate(xs))
    coins = "".join(f'<ellipse cx="{960 + dx}" cy="{250 - k * 14 + dy}" rx="58" ry="17" fill="{BRASS}" stroke="#5a3a10" stroke-width="3"/>'
                    for (dx, dy, n) in ((-70, 30, 4), (0, 10, 6), (70, 34, 3)) for k in range(n))
    html = (f'<div class="full" style="background:radial-gradient(ellipse 80% 70% at 50% 30%, #2a2a3a, #0d0f16)"></div>'
            f'<div id="{sid}-cam" class="full" style="transform-origin:960px 500px">'
            f'<svg class="full" viewBox="0 0 1920 1080">{lines}<g id="{sid}-coins" opacity="0">{coins}'
            f'<text x="960" y="132" text-anchor="middle" font-family="Inter" font-weight="700" font-size="34" fill="#f4ead5">Investors’ money</text></g></svg>'
            + "".join(cards) + '</div>'
            + f'<div id="{sid}-key" style="position:absolute;right:56px;top:44px;opacity:0;font:700 28px Inter;color:#ffe9b8;display:flex;gap:12px;align-items:center">'
              f'<span style="width:44px;height:8px;background:{BRASS};border-radius:4px"></span>expected, not yet earned</div>'
            + tag(f"{sid}-tag", "ILLUSTRATION", "Industries investors expect AI to change"))
    t_bet = W("betting", 46)
    js = [f"tl.fromTo('#{sid}-coins', {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .6, ease: 'back.out(1.6)' }}, {t_bet - .2:.2f});",
          *[f"tl.to('#{sid}-l{i}', {{ attr: {{ 'stroke-dashoffset': 0 }}, duration: .6, ease: 'power1.inOut' }}, {tt - .5:.2f});"
            f"tl.fromTo('#{sid}-c{i}', {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .5, ease: 'power2.out' }}, {tt:.2f});" for i, tt in enumerate(times)],
          *anims,
          f"tl.to('[id^={sid}-c][id$=-f]', {{ boxShadow: '0 0 40px rgba(212,162,76,.85)', duration: .5, stagger: .08 }}, {W('industry', 50.8):.2f});",
          f"tl.fromTo('#{sid}-key', {{ opacity: 0 }}, {{ opacity: 1, duration: .5 }}, {times[0] + .4:.2f});",
          f"tl.fromTo('#{sid}-cam', {{ scale: 1.04 }}, {{ scale: 1.0, duration: {t1 - t0:.2f}, ease: 'sine.out' }}, {t0:.2f});",
          fade_in(f"#{sid}-tag", t0 + .3), fade_out(f"#{sid}-tag", t1 - .5)]
    return sid, html, "\n".join(js)


def cutaway(sid: str) -> str:
    """Below the campus, not to scale: soil layers, her new orange conduits near the surface, and deeper the old 1999
    duct with its dark, never-lit strand running through it."""
    soil = (f'<rect y="0" width="1920" height="30" fill="#5a5a62"/><rect y="30" width="1920" height="190" fill="#6a4a30"/>'
            f'<rect y="220" width="1920" height="380" fill="#7a5a3a"/><rect y="600" width="1920" height="480" fill="#5e4632"/>'
            + "".join(f'<ellipse cx="{(k * 397) % 1920}" cy="{60 + (k * 131) % 980}" rx="{8 + k % 5 * 4}" ry="{6 + k % 3 * 3}" fill="#4a3a28" opacity=".6"/>' for k in range(70)))
    new = (f'<rect x="-10" y="70" width="1940" height="120" fill="#b8b4aa" stroke="#3a3a3a" stroke-width="3"/>'
           + "".join(f'<rect x="-10" y="{86 + k * 32}" width="1940" height="22" rx="11" fill="#e0782a" stroke="#3a1a0a" stroke-width="3"/>' for k in range(3))
           + f'<text x="1780" y="62" text-anchor="end" font-family="Inter" font-weight="700" font-size="36" fill="#ffe2c4">2026 · new cables</text>')
    old = (f'<rect x="-10" y="560" width="1940" height="70" rx="35" fill="#8a8e96" stroke="#2a2a2e" stroke-width="4"/>'
           f'<rect id="{sid}-strand" x="-10" y="583" width="1940" height="24" rx="12" fill="#1a1d24" stroke="#000" stroke-width="2"/>'
           f'<text x="1780" y="540" text-anchor="end" font-family="Inter" font-weight="700" font-size="36" fill="#d8d2c4">1999 · the old fibre, still dark</text>')
    return f'<svg viewBox="0 0 1920 1080" width="1920" height="1080" style="position:absolute;left:0;top:1080px">{soil}{new}{old}</svg>'


def shot_beneath(t0, t1):
    """c01_08 · "But beneath this historic investment boom lies an uncomfortable question." — the frame sinks below the
    campus: her new cables near the surface, and under them the old 1999 strand, still dark."""
    sid = "s02e"
    bg = plate(PLATES, "p_campus_wide", Shot("p_campus_wide", "campus", C_CAMPUS, {}, NIGHT_SKY(12)))
    t_b = W("beneath", 52)
    html = (f'<div id="{sid}-stage" style="position:absolute;left:0;top:0;width:1920px;height:2160px">'
            f'<img src="{bg}" style="position:absolute;left:0;top:0;width:1920px;height:1080px"/>{cutaway(sid)}</div>'
            + tag(f"{sid}-tag", "ILLUSTRATION", "Illustration · not to scale"))
    js = [f"tl.fromTo('#{sid}-stage', {{ y: 0 }}, {{ y: -1000, duration: 2.6, ease: 'power2.inOut' }}, {t_b - .1:.2f});",
          f"tl.to('#{sid}-stage', {{ y: -1080, scale: 1.06, transformOrigin: '960px 1880px', duration: {t1 - t_b - 2.5:.2f}, ease: 'sine.out' }}, {t_b + 2.5:.2f});",
          fade_in(f"#{sid}-tag", t_b + 1.8), fade_out(f"#{sid}-tag", t1 - .4)]
    return sid, html, "\n".join(js)


def shot_split(t0, t1):
    """c01_09 · "Is humanity building its next great economic revolution, or repeating one of its most expensive
    financial mistakes?" — the lit campus (2026), then the dark floor (2001) wipes in beside it; the strand divides them."""
    sid = "s02f"
    lit = plate(PLATES, "p_campus_wide", Shot("p_campus_wide", "campus", C_CAMPUS, {}, NIGHT_SKY(12)))
    dark = plate(PLATES, "p_floor_dark", Shot("p_floor_dark", "floor", C_FLOOR, {"dark": True}))
    t_bd, t_rp = W("building", 58), W("repeating", 62)
    html = (f'<div id="{sid}-L" class="full" style="overflow:hidden"><img src="{lit}" id="{sid}-li" style="position:absolute;left:0;top:0;width:1920px;height:1080px"/>'
            f'<div id="{sid}-y1" style="position:absolute;left:56px;top:110px;font:800 64px Fraunces;color:#f4ead5;text-shadow:0 3px 14px #000;opacity:0">2026</div></div>'
            f'<div id="{sid}-R" class="full" style="overflow:hidden;clip-path:inset(0 0 0 100%)"><img src="{dark}" style="position:absolute;left:520px;top:0;width:1920px;height:1080px"/>'
            f'<div style="position:absolute;left:1010px;top:110px;font:800 64px Fraunces;color:#d8d2c4;text-shadow:0 3px 14px #000">2001</div></div>'
            f'<div id="{sid}-div" style="position:absolute;left:955px;top:0;width:10px;height:1080px;background:linear-gradient(180deg,#e0782a,#e0782a 45%,#1a1d24 55%,#1a1d24);'
            f'box-shadow:0 0 18px rgba(0,0,0,.8);opacity:0"></div>'
            + tag(f"{sid}-tag", "ILLUSTRATION", "The campus (2026) beside the fictional store’s floor (2001)"))
    js = [f"tl.fromTo('#{sid}-li', {{ scale: 1.0 }}, {{ scale: 1.08, transformOrigin: '700px 560px', duration: {t1 - t0:.2f}, ease: 'sine.inOut' }}, {t0:.2f});",
          f"tl.fromTo('#{sid}-y1', {{ opacity: 0 }}, {{ opacity: 1, duration: .5 }}, {t_bd:.2f});",
          f"tl.to('#{sid}-li', {{ x: -480, duration: 1.0, ease: 'power2.inOut' }}, {t_rp - .3:.2f});",
          f"tl.to('#{sid}-R', {{ clipPath: 'inset(0 0 0 50%)', duration: 1.0, ease: 'power2.inOut' }}, {t_rp - .3:.2f});",
          f"tl.to('#{sid}-div', {{ opacity: 1, duration: .4 }}, {t_rp + .4:.2f});",
          fade_in(f"#{sid}-tag", t_rp + .6), fade_out(f"#{sid}-tag", t1 - .4)]
    return sid, html, "\n".join(js)


def shot_back(t0, t1):
    """c01_10 · "To understand the answer, we need to travel back to a time when the internet was still new." — down to
    the old strand; on "travel back" it dissolves into the 1999 trench where it was laid."""
    sid = "s02g"
    sky, post = trench_sky(C_WIDE, seed=9)
    then = plate(PLATES, "p_trench_wide", Shot("p_trench_wide", "trench", C_WIDE, {}, sky, post))
    t_tr = W("travel", 68)
    html = (f'<div id="{sid}-stage" style="position:absolute;left:0;top:-1080px;width:1920px;height:2160px">{cutaway(sid)}</div>'
            f'<img class="plate" id="{sid}-then" src="{then}" style="opacity:0"/>'
            f'<div class="full" id="{sid}-warm" style="opacity:0;mix-blend-mode:screen;background:radial-gradient(ellipse 80% 60% at 50% 30%, rgba(255,210,150,.35), rgba(0,0,0,0) 70%)"></div>'
            + tag(f"{sid}-tag", "ILLUSTRATION", "1999").replace("opacity:0", "opacity:0"))
    js = [f"tl.fromTo('#{sid}-stage', {{ scale: 1.06, transformOrigin: '960px 1875px' }}, {{ scale: 2.4, x: -300, duration: {t_tr + .4 - t0:.2f}, ease: 'power2.in' }}, {t0:.2f});",
          f"tl.to('#{sid}-then', {{ opacity: 1, duration: 1.4, ease: 'sine.inOut' }}, {t_tr:.2f});",
          f"tl.fromTo('#{sid}-then', {{ scale: 1.12 }}, {{ scale: 1.0, duration: {t1 - t_tr:.2f}, ease: 'sine.out' }}, {t_tr:.2f});",
          f"tl.to('#{sid}-warm', {{ opacity: 1, duration: 1.8 }}, {t_tr + .6:.2f});",
          fade_in(f"#{sid}-tag", t_tr + 1.2), fade_out(f"#{sid}-tag", t1 - .4)]
    return sid, html, "\n".join(js)


def shots():
    """(scene id, start, end, [(shot id, html, js, t0, t1)])"""
    q01 = [(T0, CUT_RIGHT, shot_store), (CUT_RIGHT, CUT_LEDGER, shot_right), (CUT_LEDGER, CUT_DARK, shot_ledger),
           (CUT_DARK, CUT_KITCHEN, shot_dark), (CUT_KITCHEN, CUT_WIDE, shot_kitchen), (CUT_WIDE, CUT_LOWER, shot_wide),
           (CUT_LOWER, CUT_HER, shot_lower)]
    q02 = [(CUT_HER, CUT_BUILD, shot_her_trench), (CUT_BUILD, CUT_CHIPS, shot_build), (CUT_CHIPS, CUT_BETS, shot_chips),
           (CUT_BETS, CUT_BENEATH, shot_bets), (CUT_BENEATH, CUT_SPLIT, shot_beneath), (CUT_SPLIT, CUT_BACK, shot_split),
           (CUT_BACK, Q02_END, shot_back)]
    out = []
    for qid, seq in (("q01", q01), ("q02", q02)):
        parts = []
        for a, b, fn in seq:
            sid, html, js = fn(a, b)
            parts.append((sid, html, js, a, b))
        out.append((qid, seq[0][0], seq[-1][1], parts))
    return out
