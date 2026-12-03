"""q01–q02 · the opening (H1): the strand at dawn, the falling sky, the daughter's trench, the campus, the question.

Shots follow the approved storyboard frames h1_a–h1_d (same sets, cameras and blocking), at production detail:
rig-v4 acting, live props and machinery, baked lamp light, purposeful camera moves and the real Fed Z.1 series.
Original implementation.
"""
from __future__ import annotations

import json
import math

from common import (BRASS, CSS, PLATES, W, WE, Sprite, fade_in, fade_out, layer, line, person_js, tag, EP)
from plates import Camera, Shot, LF, render as plate, trench_sky

C_CLOSE = Camera([-0.75, 1.55, 3.2], [-0.75, 0.9, -40], 50)        # h1_a / h1_c: the same framing, 27 years apart
C_WIDE = Camera([-0.2, 2.1, 7.5], [-0.6, 1.4, -60], 48)             # h1_b
C_BUILD = Camera([6, 30, -60], [0, 6, -420], 44)                     # c01_07: over the halls' roofs to the frame and crane
C_CAMPUS = Camera([-7, 9, 14], [1, 2, -90], 55)                       # h1_d
C_DOWN = Camera([-0.7, 2.7, 2.2], [-0.7, -1.3, -2.6], 46)             # c01_10: into the trench
NIGHT_SKY = lambda seed=11: LF.sky("night", sun=None, clouds=5, seed=seed)

# ── timing (locked narration) ────────────────────────────────────────────────────────────────────────────────────
T0 = 0.0
CUT_B = round(W("but", 7.5) - .2, 3)                    # → the falling sky
CUT_C = round(W("and", 17.0) - .25, 3)                  # → back to Dale at the trench ("and one of the greatest…")
CUT_D = round(line("c01_05")[0] - .25, 3)               # match cut → Ines, 2026
Q01_END = CUT_D
CUT_E = round(W("technology", 35) - .3, 3)              # → the build (c01_07)
CUT_F = round(line("c01_08")[0] - .3, 3)                # → the campus wide (c01_08–09)
CUT_G = round(line("c01_10")[0] - .25, 3)               # → down into her trench (c01_10)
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


# ── shots ────────────────────────────────────────────────────────────────────────────────────────────────────────
def shot_strand(t0, t1):
    """c01_01–02 · Dale lifts one glass strand to the dawn sun; on 'right' it catches the light."""
    sid = "s01a"
    sky, post = trench_sky(C_CLOSE)
    bg = plate(PLATES, "p_trench_close", Shot("p_trench_close", "trench", C_CLOSE, {}, sky, post))
    dl = Sprite("dale1", C_CLOSE, [0.45, 0, -0.2])
    reel = dl.screen([-2.3, 0.6, -4.4])
    t_right = W("right", 6.5)
    html = (layer(sid, "bg", 3.4, f'<img class="plate" src="{bg}"/>' + wires(C_CLOSE)
                  + f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible">{GLINT_DEFS}<g id="dale1-fx"></g>{dl.svg()}</svg>')
            + layer(sid, "fg", 2.4, grass(7, 170, 800, skip=(820, 1300, 1000)))
            + tag(f"{sid}-tag", "ILLUSTRATION", "Illustrative characters · 1999"))
    js = [dl.reg(), person_js("dale1", "dale99", 400, -48, 11, t0, t1),
          crouch("dale1", t0, 150, .01),
          f"R4.reach('dale1', 'R', {t0:.2f}, [330, 760, 70], .01, {{ shape: 1, look: false }}); R4.reach('dale1', 'L', {t0:.2f}, [300, 720, 90], .01, {{ shape: 1, look: false }});",
          f"R4.key('dale1', 'headPitch', {t0:.2f}, 18); R4.key('dale1', 'gaze', {t0:.2f}, [-.4, .8]); R4.express('dale1', {t0:.2f}, {{ smile: .1, brow: [.1, .1] }}, .01);",
          # he separates one strand from the bundle, stands, and lifts it to the light
          f"R4.key('dale1', 'handWL', {t0 + 1.0:.2f}, [320, 740, 90], .5);",
          stand_up("dale1", t0 + 1.6, 1.3),
          f"R4.key('dale1', 'handWR', {t0 + 1.6:.2f}, [330, 500, 80], 1.2);",
          f"R4.key('dale1', 'handWL', {t0 + 2.0:.2f}, [170, 90, 80], 1.6);",
          f"R4.look('dale1', {t0 + 2.4:.2f}, [150, 60], .6); R4.key('dale1', 'headPitch', {t0 + 2.6:.2f}, -14, .8);",
          f"R4.key('dale1', 'handShapeL', {t0 + 3.3:.2f}, 3, .3);",
          f"R4.express('dale1', {t_right - .2:.2f}, {{ smile: .55, brow: [.35, .35] }}, .5);",
          f"R4.key('dale1', 'handWL', {t_right - .4:.2f}, [160, 70, 85], .6);",
          strand_fx("dale1", reel, "#1e232c", glint_t=t_right),
          f"tl.fromTo('#{sid}', {{ opacity: 0 }}, {{ opacity: 1, duration: 1.4, ease: 'power1.out' }}, {t0:.2f});",
          f"DL.set('{sid}', {t0:.2f}, {{ dolly: 0, focal: 1158, focus: [1100, 560] }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ dolly: .3, rise: .02, focal: 1158, ease: 'sine.inOut', focus: [1100, 560] }});",
          fade_in(f"#{sid}-tag", t0 + 1.8), fade_out(f"#{sid}-tag", t1 - 1.0)]
    return sid, html, "\n".join(js)


def shot_sky(t0, t1):
    """c01_03–04a · the price falls out of the sky (ACTUAL, Fed Z.1) while Dale keeps feeding the bundle below it."""
    sid = "s01b"
    sky, post = trench_sky(C_WIDE, seed=9)
    bg = plate(PLATES, "p_trench_wide", Shot("p_trench_wide", "trench", C_WIDE, {}, sky, post))
    dl = Sprite("dale2", C_WIDE, [0.35, 0, -0.6])
    reel = dl.screen([-2.3, 0.6, -4.4])
    duct = dl.screen([-0.75, -0.9, 0.6])
    chart, chart_js = sky_chart(W("trillions", 8) - .55, W("trillions", 8) + .25, W("value", 10.5) + .05, WE("disappearing", 12), W("companies", 13), t1)
    html = (layer(sid, "bg", 7.7, f'<img class="plate" src="{bg}"/>' + wires(C_WIDE)
                    + f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible">{GLINT_DEFS}<g id="dale2-fx"></g>{dl.svg()}</svg>')
            + layer(sid, "sky", 60, chart)
            + layer(sid, "fg", 4.0, grass(19, 120, 860))
            + tag(f"{sid}-tag", "ACTUAL", "Market value of US nonfinancial companies’ shares · 1999–2003 · Federal Reserve Z.1"))
    # the chart is drawn in the sky band above the horizon, in its own far layer (it barely moves when the camera cranes)
    js = [dl.reg(), person_js("dale2", "dale99", 400, -62, 12, t0, t1),
          crouch("dale2", t0, 140, .01),
          f"R4.reach('dale2', 'R', {t0:.2f}, [300, 700, 80], .01, {{ shape: 1, look: false }}); R4.reach('dale2', 'L', {t0:.2f}, [250, 740, 90], .01, {{ shape: 1, look: false }});",
          f"R4.key('dale2', 'headPitch', {t0:.2f}, 22); R4.key('dale2', 'gaze', {t0:.2f}, [-.5, .9]);",
          hand_over_hand("dale2", t0 + .4, t1, [300, 690, 90], [200, 800, 60], period=1.3, lean=(14, 22)),
          strand_fx("dale2", reel, "#1e232c", into=duct),
          chart_js,
          f"DL.set('{sid}', {t0:.2f}, {{ rise: -.3, dolly: .9, focal: 1203, focus: [960, 700] }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ rise: .4, dolly: 0, focal: 1203, ease: 'sine.inOut', focus: [960, 700] }});",
          fade_in(f"#{sid}-tag", W("trillions", 8) - .6), fade_out(f"#{sid}-tag", t1 - .8)]
    return sid, html, "\n".join(js)


def shot_lower(t0, t1):
    """c01_04b · back at the trench: he lowers the dark bundle into the duct; the trench runs on to the horizon."""
    sid = "s01c"
    sky, post = trench_sky(C_CLOSE)
    bg = plate(PLATES, "p_trench_close", Shot("p_trench_close", "trench", C_CLOSE, {}, sky, post))
    dl = Sprite("dale3", C_CLOSE, [0.45, 0, -0.2])
    reel = dl.screen([-2.3, 0.6, -4.4])
    duct = dl.screen([-0.75, -0.9, 0.9])
    html = (layer(sid, "bg", 3.4, f'<img class="plate" src="{bg}"/>' + wires(C_CLOSE)
                  + f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible">{GLINT_DEFS}<g id="dale3-fx"></g>{dl.svg()}</svg>')
            + layer(sid, "fg", 2.4, grass(7, 170, 800, skip=(820, 1300, 1000))))
    t_hist = W("history", 19)
    js = [dl.reg(), person_js("dale3", "dale99", 400, -48, 13, t0, t1),
          crouch("dale3", t0, 120, .01),
          f"R4.reach('dale3', 'R', {t0:.2f}, [300, 690, 80], .01, {{ shape: 1, look: false }}); R4.reach('dale3', 'L', {t0:.2f}, [240, 720, 90], .01, {{ shape: 1, look: false }});",
          f"R4.key('dale3', 'headPitch', {t0:.2f}, 20); R4.key('dale3', 'gaze', {t0:.2f}, [-.6, .8]); R4.express('dale3', {t0:.2f}, {{ smile: .25 }}, .01);",
          hand_over_hand("dale3", t0 + .3, t_hist + .5, [300, 680, 90], [190, 790, 60], period=1.35, lean=(12, 20)),
          # he pauses and looks down the line to the horizon, then back to the work
          f"R4.look('dale3', {t_hist + .6:.2f}, [-200, 380], .9); R4.key('dale3', 'headPitch', {t_hist + .7:.2f}, -2, .9);",
          f"R4.express('dale3', {t_hist + .8:.2f}, {{ smile: .45, brow: [.25, .25] }}, .6);",
          f"R4.look('dale3', {t1 - 2.4:.2f}, [220, 760], .8); R4.key('dale3', 'headPitch', {t1 - 2.3:.2f}, 18, .8);",
          strand_fx("dale3", reel, "#1e232c", into=duct),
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


def shot_build(t0, t1):
    """c01_07 · three clauses: the halls go up (a roof truss rises), processors arrive (a rack truck), the brass light of expectation."""
    sid = "s02b"
    bg = plate(PLATES, "p_campus_build", Shot("p_campus_build", "campus", C_BUILD, {"kit": False}, NIGHT_SKY(13)))
    t_dc, t_semi, t_inv, t_end = W("enormous", 38), W("semiconductor", 40), W("investors", 45), WE("industry", 50)
    html = (layer(sid, "bg", 40, f'<img class="plate" src="{bg}"/><svg class="full" id="{sid}-live" viewBox="0 0 1920 1080"></svg>'
                  f'<div class="full" id="{sid}-brass" style="opacity:0;mix-blend-mode:screen;background:radial-gradient(ellipse 70% 55% at 52% 62%, rgba(255,200,110,.55), rgba(212,162,76,.18) 55%, rgba(0,0,0,0) 80%)"></div>')
            + tag(f"{sid}-tag", "ILLUSTRATION", "A generic data-centre campus under construction"))
    cam = C_BUILD.js()
    js = [TRUCK_JS, CRANE_JS,
          f"{{ const cam = {cam}; {__import__('worlds').CAMPUS_LIGHT}",
          f"  const ty = t => {{ const p = Math.min(1, Math.max(0, (t - {t_dc - 1.2:.2f}) / {t_semi - t_dc + 1.0:.2f})); return 1 + 14.2 * (p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2); }};",
          f"  const tz = t => {{ const p = Math.min(1, Math.max(0, (t - {t_semi - 1.6:.2f}) / 5.2)); return -300 + 80 * (1 - Math.pow(1 - p, 3)); }};",
          f"  DECO.onFrame(t => {{ if (t < {t0 - .1:.2f} || t > {t1 + .1:.2f}) return; const sc = S3.scene(); trussAt(sc, ty(t)); rackTruck(sc, tz(t));",
          f"    document.getElementById('{sid}-live').innerHTML = S3.render(sc, cam, L, {{ ow: 1.6, shadowBlur: 4, uid: 'bl' }}); }}); }}",
          # the brass light of expectation: it washes over the halls on 'Investors are betting', not a figure
          f"tl.to('#{sid}-brass', {{ opacity: 1, duration: 1.6, ease: 'sine.inOut' }}, {t_inv:.2f}); tl.to('#{sid}-brass', {{ opacity: .75, duration: 2.5, ease: 'sine.inOut' }}, {t_inv + 2:.2f});",
          f"DL.set('{sid}', {t0:.2f}, {{ truck: -1.5, rise: -.6, focal: 1362 }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ truck: 1.6, rise: .9, dolly: 1.5, focal: 1362, ease: 'sine.inOut' }});",
          fade_in(f"#{sid}-tag", t0 + .5), fade_out(f"#{sid}-tag", t0 + 5.0)]
    return sid, html, "\n".join(js)


def shot_question(t0, t1):
    """c01_08–09 · the frame widens until she is small against the build."""
    sid = "s02c"
    bg = plate(PLATES, "p_campus_wide", Shot("p_campus_wide", "campus", C_CAMPUS, {}, NIGHT_SKY(12)))
    ine = Sprite("ines2", C_CAMPUS, [0.2, 0, -16])
    html = (layer(sid, "bg", 25, f'<img class="plate" src="{bg}"/>'
                  + f'<svg class="full" viewBox="0 0 1920 1080" overflow="visible">{ine.svg()}</svg>'
                  + f'<div class="full" id="{sid}-mist" style="background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(90,100,140,.22) 48%,rgba(0,0,0,0) 62%)"></div>'))
    t_q = W("uncomfortable", 55)
    js = [ine.reg(), person_js("ines2", "ines26", 400, 160, 22, t0, t1),
          f"R4.key('ines2', 'headPitch', {t0:.2f}, -6); R4.arm('ines2', 'L', {t0:.2f}, [-30, 230, 30], .01); R4.arm('ines2', 'R', {t0:.2f}, [30, 230, 30], .01);",
          f"R4.key('ines2', 'headPitch', {t_q - .4:.2f}, -18, 1.4);",
          f"R4.turn('ines2', {t1 - 4.2:.2f}, 140, 1.2);",
          f"tl.fromTo('#{sid}-mist', {{ x: -260 }}, {{ x: 260, duration: {t1 - t0:.2f}, ease: 'none' }}, {t0:.2f});",
          f"DL.set('{sid}', {t0:.2f}, {{ dolly: 8, focal: 942, focus: FOCUS }}); DL.move('{sid}', {t0:.2f}, {t1 - t0:.2f}, {{ dolly: 0, focal: 942, ease: 'sine.inOut', focus: FOCUS }});".replace('FOCUS', json.dumps(ine.screen([0.2, 1.0, -16])))]
    return sid, html, "\n".join(js)


def shot_back(t0, t1):
    """c01_10 · tilt down into her trench; on 'travel back' the conduits dissolve into the 1999 dawn soil."""
    sid = "s02d"
    now = plate(PLATES, "p_campus_down", Shot("p_campus_down", "campus", C_DOWN, {}, NIGHT_SKY(14)))
    sky, post = trench_sky(C_DOWN)
    then = plate(PLATES, "p_trench_down", Shot("p_trench_down", "trench", C_DOWN, {}, sky, post))
    t_back = W("travel", 68)
    html = layer(sid, "bg", 4.5, f'<img class="plate" src="{now}"/><img class="plate" id="{sid}-then" src="{then}" style="opacity:0"/>'
                 f'<div class="full" id="{sid}-warm" style="opacity:0;mix-blend-mode:screen;background:radial-gradient(ellipse 80% 60% at 50% 20%, rgba(255,210,150,.5), rgba(0,0,0,0) 70%)"></div>')
    js = [f"tl.to('#{sid}-then', {{ opacity: 1, duration: 1.6, ease: 'sine.inOut' }}, {t_back:.2f});",
          f"tl.to('#{sid}-warm', {{ opacity: 1, duration: 2.0, ease: 'sine.inOut' }}, {t_back + .6:.2f});",
          f"DL.set('{sid}', {t0:.2f}, {{ rise: .5, dolly: 0, focal: 1272 }}); DL.move('{sid}', {t0:.2f}, {t_back + 1.4 - t0:.2f}, {{ rise: 0, dolly: .9, focal: 1272, ease: 'power1.inOut' }});",
          f"DL.move('{sid}', {t_back + 1.4:.2f}, {t1 - t_back - 1.4:.2f}, {{ rise: -.1, dolly: 1.15, focal: 1272, ease: 'sine.out' }});"]
    return sid, html, "\n".join(js)


def shots():
    """(scene id, start, end, [(shot id, html, js, t0, t1)])"""
    q01 = [(T0, CUT_B, shot_strand), (CUT_B, CUT_C, shot_sky), (CUT_C, CUT_D, shot_lower)]
    q02 = [(CUT_D, CUT_E, shot_her_trench), (CUT_E, CUT_F, shot_build), (CUT_F, CUT_G, shot_question), (CUT_G, Q02_END, shot_back)]
    out = []
    for qid, seq in (("q01", q01), ("q02", q02)):
        parts = []
        for a, b, fn in seq:
            sid, html, js = fn(a, b)
            parts.append((sid, html, js, a, b))
        out.append((qid, seq[0][0], seq[-1][1], parts))
    return out
