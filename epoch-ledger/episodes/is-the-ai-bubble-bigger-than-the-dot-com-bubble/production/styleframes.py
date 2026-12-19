"""Style frames (2026-12 art-direction reset): six representative frames in the proposed editorial direction, built by
the production pipeline (kit.assemble + preflight + render.py) — see ../style_direction.md.

    python3 epoch-ledger/episodes/is-the-ai-bubble-bigger-than-the-dot-com-bubble/styleframes_build.py [WS]

Each frame is a short scene (FRAME_LEN s) with its own light and purposeful motion; the review still is taken at
STILL_AT s into it. People are the approved Open Peeps identities (peeps_cast.py) at the size the frame's camera gives
their foot point. Original implementation.
"""
from __future__ import annotations

import math
import random

import common as C
import editorial as E
from editorial import INK, Camera, box, carton, face, line, mix, on_plane, poly, proj, rect, shade, svg, text

FRAME_LEN = 4.0
STILL_AT = 2.6


def people(pid, cid, body, cam, foot, host, t0, t1, seed, k=1.0, **kw) -> str:
    return C.person(pid, cid, body, cam, foot, host, k=k, t0=t0, t1=t1, seed=seed, **kw)


def drift(sel: str, t0: float, dx: float, dy: float = 0, s0: float = 1, s1: float = 1) -> str:
    """slow parallax: each layer moves by its depth share of the camera drift"""
    return (f"tl.fromTo('{sel}', {{ x: {-dx / 2:.1f}, y: {-dy / 2:.1f}, scale: {s0} }}, {{ x: {dx / 2:.1f}, y: {dy / 2:.1f}, scale: {s1}, "
            f"duration: {FRAME_LEN}, ease: 'none', immediateRender: true }}, {t0:.2f});")


def layer(sid, k, inner, style="") -> str:
    return f'<div class="layer" id="{sid}-{k}" style="transform-origin:960px 600px;{style}">{inner}</div>'


def etag(sid, s) -> str:
    return (f'<div class="etag" id="{sid}-tag" style="left:56px;top:44px"><b style="background:{C.ILLUS}">ILLUSTRATION</b>'
            f'<span>{s}</span></div>')


# ═══ the online store's warehouse, 1999 (frames 2 and 3) ═══════════════════════════════════════════════════════════
TEAL, RACK_UP, RACK_BEAM = "#2a6a8a", "#d4652a", "#2f5878"
WALL, WALL_LOW, FLOOR = "#e3d3b2", "#8fa58c", "#bdb19a"


def _rack_bays(cam, open_: bool, rnd) -> str:
    """pallet racking along the right wall (x 5.4..6.6), far bay first; cartons vary by size, tone and tape"""
    out = []
    xs0, xs1 = 5.3, 6.5
    for zb in [-15.5 + 2.8 * i for i in range(6)][::-1][::-1]:
        za, zbb = zb, zb + 2.8
        # cartons first (behind the near upright), level by level, back to front
        for y in (0.12, 1.55, 2.95, 4.35):
            x = xs0 + .1
            zz = za + .12
            while zz < zbb - .3:
                w = rnd.uniform(.55, .95)
                h = rnd.uniform(.5, 1.05)
                if not open_ and rnd.random() < .55:        # an emptied bay: what is left after the liquidator
                    zz += w + .06
                    continue
                col = rnd.choice(["#b88a55", "#c49a64", "#a87b48", "#caa676", "#9e7444"])
                out.append(carton(cam, x + .45, zz + w / 2, .9, w, h, y=y + .08, col=col, sw=2.0,
                                  light={"left": .78, "front": .7, "top": 1.1},
                                  label="#efe8dc" if rnd.random() < .5 else None, tape=rnd.random() < .7))
                zz += w + .06
        for y in (0.12, 1.55, 2.95, 4.35):                   # beams (front face toward the aisle)
            out.append(box(cam, xs0 - .02, xs0 + .1, y, y + .14, za, zbb, RACK_BEAM, 2.2, light={"left": 1.0}))
        for z in (za, zbb):                                   # uprights with punched holes
            out.append(box(cam, xs0 - .06, xs0 + .06, 0, 5.6, z - .06, z + .06, RACK_UP, 2.2, light={"left": 1.0}))
    return "".join(out)


def warehouse(sid: str, cam: Camera, open_: bool = True):
    """returns (defs, back, mid) SVG for the store's warehouse; open_ False is the same building after the collapse"""
    rnd = random.Random(7)
    d = [E.defs_common(sid),
         E.linear(f"{sid}-sky", [(0, "#cfe3ef", 1), (1, "#f7e6c4", 1)]),
         E.linear(f"{sid}-shaft", [(0, "#fff4d8", .85), (1, "#fff4d8", 0)]),
         E.linear(f"{sid}-dock", [(0, "#fff2d2", 1), (1, "#f1c98a", 1)]),
         E.radial(f"{sid}-warm", "#ffd89a", 1), E.radial(f"{sid}-pool", "#fff1cf", .9),
         E.linear(f"{sid}-fog", [(0, "#f4e6c8", 0), (.55, "#f4e6c8", .35), (1, "#f4e6c8", 0)]),
         E.linear(f"{sid}-floorG", [(0, "#a99d86", 1), (1, "#cbbfa6", 1)])]
    if not open_:
        d[3] = E.linear(f"{sid}-dock", [(0, "#e9eef0", 1), (1, "#b9c4c8", 1)])
        d[1] = E.linear(f"{sid}-sky", [(0, "#9fb2c2", 1), (1, "#c9ccc8", 1)])
        d[2] = E.linear(f"{sid}-shaft", [(0, "#dfe8ef", .5), (1, "#dfe8ef", 0)])
    b = []
    BZ, RX, LX, CY = -16.5, 6.6, -9.0, 7.6
    # back wall: painted block, a green dado, two roll-up dock doors (one open on daylight and a waiting box truck)
    b.append(face(cam, [[LX, 0, BZ], [RX, 0, BZ], [RX, CY, BZ], [LX, CY, BZ]], WALL if open_ else "#b9b4a4", 2.4))
    b.append(face(cam, [[LX, 0, BZ], [RX, 0, BZ], [RX, 1.3, BZ], [LX, 1.3, BZ]], WALL_LOW if open_ else "#76857a", 2.4))
    for yy in [k * .4 for k in range(1, 19)]:
        b.append(line(proj(cam, [[LX, yy, BZ], [RX, yy, BZ]]), 1.0, op=.18))
    for i, dx in enumerate((-4.4, -.4)):
        x0, x1 = dx, dx + 3.0
        b.append(face(cam, [[x0 - .15, 0, BZ], [x1 + .15, 0, BZ], [x1 + .15, 3.9, BZ], [x0 - .15, 3.9, BZ]], "#e9b23a", 2.6))
        if i == 1:      # open: daylight (frame 2: a box truck backed in; frame 3: an empty yard)
            b.append(face(cam, [[x0, 0, BZ], [x1, 0, BZ], [x1, 3.7, BZ], [x0, 3.7, BZ]], f"url(#{sid}-dock)", 2.4))
            if open_:
                b.append(face(cam, [[x0 + .25, .1, BZ - .5], [x1 - .25, .1, BZ - .5], [x1 - .25, 3.0, BZ - .5], [x0 + .25, 3.0, BZ - .5]], "#f4f1ea", 2.0))
                b.append(face(cam, [[x0 + .25, 1.0, BZ - .45], [x1 - .25, 1.0, BZ - .45], [x1 - .25, 1.1, BZ - .45], [x0 + .25, 1.1, BZ - .45]], TEAL, 0))
            else:
                b.append(face(cam, [[x0, 0, BZ - .3], [x1, 0, BZ - .3], [x1, .9, BZ - .3], [x0, .9, BZ - .3]], "#9aa09c", 1.6))
                b.append(face(cam, [[x0 + .3, .9, BZ - .3], [x0 + .5, .9, BZ - .3], [x0 + .5, 2.2, BZ - .3], [x0 + .3, 2.2, BZ - .3]], "#6c7270", 1.4))
            b.append(face(cam, [[x0, 3.1, BZ - .05], [x1, 3.1, BZ - .05], [x1, 3.7, BZ - .05], [x0, 3.7, BZ - .05]], "#c9c1b0", 2.0))
            for k in range(1, 4):
                b.append(line(proj(cam, [[x0, 3.1 + k * .15, BZ - .05], [x1, 3.1 + k * .15, BZ - .05]]), 1.2, op=.6))
        else:                     # shut: corrugated steel
            b.append(face(cam, [[x0, 0, BZ], [x1, 0, BZ], [x1, 3.7, BZ], [x0, 3.7, BZ]], "#a9b0b4" if open_ else "#8a9196", 2.4))
            for k in range(1, 24):
                b.append(line(proj(cam, [[x0, k * .155, BZ], [x1, k * .155, BZ]]), 1.1, op=.45))
        b.append(E.text(*proj(cam, [[x0 + 1.5, 4.4, BZ]])[0], f"DOCK {i + 1}", 26, INK, 800, anchor="middle"))
    # back-wall clock and order board (frame 2: busy; frame 3: zero)
    b.append(on_plane(cam, [-5.7, 6.5, BZ + .02], [1, 0, 0], [0, -1, 0], 2.5, 1.63, _order_board(open_), 260, 170))
    # ceiling: deck, trusses, skylights
    b.append(face(cam, [[LX, CY, BZ], [RX, CY, BZ], [RX, CY, 6], [LX, CY, 6]], "#cfc4ac" if open_ else "#9c9a94", 0))
    for z in [BZ + 2.4 * k for k in range(9)]:
        b.append(line(proj(cam, [[LX, CY - .05, z], [RX, CY - .05, z]]), 3.2))
        b.append(line(proj(cam, [[LX, CY - .7, z], [RX, CY - .7, z]]), 2.4))
        zig = [[LX + .9 * j, CY - (.05 if j % 2 else .7), z] for j in range(int((RX - LX) / .9) + 1)]
        b.append(line(proj(cam, zig), 1.6, op=.7))
    b.append(face(cam, [[LX, 0, BZ], [LX, 0, 6], [LX, CY, 6], [LX, CY, BZ]], shade(WALL, .74) if open_ else "#8f8c82", 2.4))
    b.append(face(cam, [[LX, 0, BZ], [LX, 0, 6], [LX, 1.3, 6], [LX, 1.3, BZ]], shade(WALL_LOW, .8) if open_ else "#6b7870", 2.4))
    for z in [BZ + 1.2 + 2.9 * k for k in range(7)]:
        b.append(face(cam, [[LX + .01, 5.9, z], [LX + .01, 5.9, z + 2.1], [LX + .01, 7.1, z + 2.1], [LX + .01, 7.1, z]], f"url(#{sid}-sky)", 2.2))
    # right wall above the racks: high windows (the day's light comes in here)
    b.append(face(cam, [[RX, 0, 6], [RX, 0, BZ], [RX, CY, BZ], [RX, CY, 6]], shade(WALL, .82) if open_ else "#9d998c", 2.4))
    for z in [BZ + 1.2 + 2.9 * k for k in range(7)]:
        b.append(face(cam, [[RX - .01, 5.9, z + 2.1], [RX - .01, 5.9, z], [RX - .01, 7.1, z], [RX - .01, 7.1, z + 2.1]], f"url(#{sid}-sky)", 2.2))
        b.append(line(proj(cam, [[RX - .02, 6.5, z], [RX - .02, 6.5, z + 2.1]]), 1.4))
    # floor: sealed concrete, a painted walkway and bay numbers
    b.append(face(cam, [[LX, 0, 6], [RX, 0, 6], [RX, 0, BZ], [LX, 0, BZ]], f"url(#{sid}-floorG)" if open_ else "#9a9488", 0))
    for x in (-1.9, 4.6):
        b.append(face(cam, [[x, .002, 4], [x + .1, .002, 4], [x + .1, .002, BZ], [x, .002, BZ]], "#e7b93c" if open_ else "#a99a5e", 0))
    for z in range(-15, 4, 3):
        b.append(line(proj(cam, [[LX, .002, z], [RX, .002, z]]), 1.0, op=.12))
    # left: a second run of racking seen end-on, deep in the room
    for z in (-13.5, -10.0):
        b.append(box(cam, -8.2, -6.0, 0, 4.4, z - 1.1, z + 1.1, "#9b8466" if open_ else "#7d7466", 2.2, light={"right": .95, "front": .78}))
        for y in (1.4, 2.9):
            b.append(line(proj(cam, [[-6.0, y, z + 1.1], [-8.2, y, z + 1.1]]), 2.6, RACK_BEAM))
    b.append(_rack_bays(cam, open_, rnd))
    b.append(_pallet(cam, -4.3, -4.8, random.Random(11), wrapped=open_))
    b.append(_pallet(cam, -5.2, -7.2, random.Random(12), wrapped=open_, n=2))
    if open_:      # the pallet jack that will take the next one to the dock
        b.append(box(cam, -4.6, -4.4, 0, .09, -4.2, -3.0, "#d63c2a", 2.2))
        b.append(box(cam, -4.2, -4.0, 0, .09, -4.2, -3.0, "#d63c2a", 2.2))
        b.append(box(cam, -4.7, -3.9, 0, .5, -3.05, -2.8, "#d63c2a", 2.2))
        b.append(line(proj(cam, [[-4.3, .5, -2.9], [-4.2, 1.15, -2.5]]), 5, INK))
        b.append(line(proj(cam, [[-4.45, 1.15, -2.5], [-3.95, 1.15, -2.5]]), 7, INK))
    # light: shafts from the high windows onto the floor, warm pools under the lamps, haze in the far room
    if open_:
        for z in [BZ + 1.2 + 2.9 * k for k in range(1, 6)]:
            top = proj(cam, [[RX, 7.0, z], [RX, 7.0, z + 2.1]])
            bot = proj(cam, [[RX - 6.5, 0, z + 2.6], [RX - 6.5, 0, z + 4.7]])
            b.append(E.shaft([top[0], top[1], bot[1], bot[0]], f"{sid}-shaft", .45))
        x, y, _ = cam.project([0.8, 0, -16.2])
        b.append(E.pool(x, y, 520, 160, f"{sid}-warm", .9))
    if not open_:
        # the closure: notices on the shut dock door, the daylight from the open one lying across an empty floor
        b.append(on_plane(cam, [-4.0, 2.7, BZ + .03], [1, 0, 0], [0, -1, 0], 1.0, 1.3, _notice(), 100, 130))
        b.append(on_plane(cam, [-2.7, 2.4, BZ + .03], [1, 0, 0], [0, -1, 0], .8, 1.04, _notice(small=True), 100, 130))
        P = proj(cam, [[-.4, 0, BZ], [2.6, 0, BZ], [3.6, 0, -6], [-1.6, 0, -6]])
        b.append(E.shaft(P, f"{sid}-shaft", .55))
    b.append(f'<rect x="0" y="0" width="1920" height="1080" fill="url(#{sid}-fog)" opacity="{.8 if open_ else .18}"/>')
    # hanging lamps over the work area (lit in frame 2, dark in frame 3)
    for (x, z) in ((-0.6, -3.2), (2.4, -3.2), (-0.6, -8.8), (2.4, -8.8), (-0.6, -13.6)):
        top, lamp = proj(cam, [[x, CY - .7, z], [x, 4.3, z]])
        b.append(line([top, lamp], 1.6))
        s = 46 * 3.4 / max(1.5, cam.project([x, 4.3, z])[2]) * 3
        b.append(f'<path d="M{lamp[0] - s * .25:.1f} {lamp[1]:.1f} L{lamp[0] + s * .25:.1f} {lamp[1]:.1f} L{lamp[0] + s * .6:.1f} {lamp[1] + s * .45:.1f} '
                 f'L{lamp[0] - s * .6:.1f} {lamp[1] + s * .45:.1f} Z" fill="{"#2a5d6e" if open_ else "#3a4248"}" stroke="{INK}" stroke-width="2"/>')
        if open_:
            b.append(f'<ellipse cx="{lamp[0]:.1f}" cy="{lamp[1] + s * .47:.1f}" rx="{s * .55:.1f}" ry="{s * .1:.1f}" fill="#fff3cf"/>')
            fx, fy, _ = cam.project([x, 0, z])
            b.append(E.pool(fx, fy, s * 3.2, s * .9, f"{sid}-pool", .55))
    # the store's banner, hung from the trusses
    b.append(on_plane(cam, [-2.2, 6.3, -10.5], [1, 0, 0], [0, -1, 0], 7.6, 1.25, _banner(open_), 760, 125))
    # conveyor: rollers from the packing bench to dock 2
    cx0, cx1 = 1.5, 2.3
    for z0 in [-14.0 + 1.0 * k for k in range(12)]:
        b.append(box(cam, cx0, cx1, .78, .88, z0, z0 + 1.0, "#9aa3a8" if open_ else "#7d8388", 1.8, light={"left": .8}))
        for zz in (z0 + .25, z0 + .5, z0 + .75):
            b.append(line(proj(cam, [[cx0, .885, zz], [cx1, .885, zz]]), 1.2, op=.6))
        if int(z0) % 2 == 0:
            for lx in (cx0 + .03, cx1 - .09):
                b.append(box(cam, lx, lx + .06, 0, .78, z0 + .47, z0 + .53, "#5e666c", 1.6))
    return "".join(d), "".join(b)


def _banner(open_: bool) -> str:
    if open_:
        return (rect(0, 0, 760, 125, TEAL, 5, 6) + rect(10, 10, 740, 105, "none", 2, 4, "#e9f2f0")
                + text(380, 62, "NOW SHIPPING TO ALL 50 STATES", 46, "#fff7e6", 800, "Fraunces", "middle", extra='textLength="700" lengthAdjust="spacingAndGlyphs"')
                + text(380, 102, "ORDER ONLINE · 24 HOURS A DAY · FREE GIFT WRAP", 25, "#bfe3e6", 700, anchor="middle"))
    return ('<g transform="rotate(9 0 0)">' + rect(0, 0, 760, 125, "#3d5560", 5, 6)
            + text(380, 62, "NOW SHIPPING TO ALL 50 STATES", 46, "#a9b6b8", 800, "Fraunces", "middle", extra='textLength="700" lengthAdjust="spacingAndGlyphs"')
            + text(380, 102, "ORDER ONLINE · 24 HOURS A DAY", 25, "#8fa2a6", 700, anchor="middle")
            + '<path d="M760 0 C 790 -60 800 -120 806 -190" stroke="#1e1b19" stroke-width="2.5" fill="none"/></g>'
            + '<path d="M0 0 L0 -200" stroke="#1e1b19" stroke-width="2.5"/>')


def _notice(small=False) -> str:
    """a typed closure notice, taped to the door"""
    s = (rect(0, 0, 100, 130, "#fbfaf4", 1.6) + '<rect x="38" y="-6" width="24" height="12" fill="#e8dfc4" opacity=".9"/>')
    if small:
        return s + text(50, 22, "AUCTION", 12, "#b0281f", 800, anchor="middle") + "".join(
            line([(12, 34 + k * 9), (88 - (k % 3) * 9, 34 + k * 9)], 1.4, "#555", .8) for k in range(10))
    return (s + text(50, 20, "NOTICE", 15, "#b0281f", 800, anchor="middle") + text(50, 36, "THIS FACILITY", 8.6, INK, 800, anchor="middle")
            + text(50, 47, "IS CLOSED", 8.6, INK, 800, anchor="middle")
            + "".join(line([(12, 60 + k * 8), (88 - (k % 4) * 8, 60 + k * 8)], 1.2, "#555", .8) for k in range(8)))


def _order_board(open_: bool) -> str:
    s = rect(0, 0, 260, 170, "#f6f3ea", 4, 4) + text(14, 30, "ORDERS TODAY", 20, "#2a6a8a", 800)
    if open_:
        s += text(14, 84, "1,248", 52, "#c0392b", 800, "Fraunces")
        s += line([(20, 150), (60, 140), (100, 132), (140, 118), (180, 100), (220, 78), (246, 64)], 3.4, "#2a6a8a")
        s += text(178, 120, "▲ 31%", 24, "#2f7d5b", 800)
    else:
        s += text(14, 84, "0", 52, "#7a7a7a", 800, "Fraunces")
        s += '<path d="M10 100 C80 118 160 92 250 128" stroke="#cfcac0" stroke-width="22" fill="none" opacity=".9"/>'
    return s


def _bench(cam, sid: str, open_: bool) -> str:
    """the packing bench nearest the camera: butcher-block top, steel frame, the day's tools"""
    o = []
    X0, X1, Z0, Z1, H = -1.9, 1.3, .55, 1.45, .92
    for x, z in ((X0 + .08, Z1 - .08), (X1 - .08, Z1 - .08), (X0 + .08, Z0 + .08), (X1 - .08, Z0 + .08)):
        o.append(box(cam, x - .04, x + .04, 0, H - .06, z - .04, z + .04, "#6f777d", 2.4))
    o.append(box(cam, X0 + .05, X1 - .05, .22, .27, Z0 + .05, Z1 - .05, "#6f777d", 2.4))
    for k in range(3):                                                         # flat cartons on the low shelf
        o.append(box(cam, X0 + .3, X0 + 1.4, .27 + k * .035, .30 + k * .035, Z0 + .15, Z1 - .15, "#c8a06a", 1.6))
    o.append(box(cam, X0, X1, H - .06, H, Z0, Z1, "#c79a5e" if open_ else "#a58a64", 3.0, light={"top": 1.18, "front": .78}))
    for k in range(1, 9):                                                      # butcher-block strips
        z = Z0 + k * (Z1 - Z0) / 9
        o.append(line(proj(cam, [[X0, H + .001, z], [X1, H + .001, z]]), 1.0, op=.25))
    if open_:
        # an open carton being packed, crumpled kraft paper, a tape gun, a dot-matrix pick list
        o.append(box(cam, .35, 1.15, H, H + .42, .75, 1.3, "#b88a55", 2.4, light={"top": .6}))
        flaps = [[[.35, H + .42, 1.3], [1.15, H + .42, 1.3], [1.2, H + .62, 1.55], [.3, H + .62, 1.55]],
                 [[1.15, H + .42, 1.3], [1.15, H + .42, .75], [1.4, H + .64, .75], [1.4, H + .64, 1.3]]]
        for fl in flaps:
            o.append(face(cam, fl, "#d2ad78", 2.2))
        o.append(face(cam, [[.4, H + .4, .8], [1.1, H + .4, .8], [1.1, H + .4, 1.25], [.4, H + .4, 1.25]], "#e9dcc0", 1.6))
        for i in range(7):
            x, y = proj(cam, [[.5 + i * .09, H + .43, .95 + (i % 3) * .1]])[0]
            o.append(f'<path d="M{x - 14:.0f} {y + 6:.0f} q 8 -16 16 -4 q 6 -12 14 2 q -4 10 -16 8 z" fill="#e3d3b0" stroke="{INK}" stroke-width="1.6"/>')
        # pick list feeding from the printer
        o.append(box(cam, -1.75, -1.05, H, H + .22, .7, 1.15, "#d8d2c2", 2.4))
        o.append(face(cam, [[-1.65, H + .22, .82], [-1.15, H + .22, .82], [-1.15, H + .02, 1.62], [-1.65, H + .02, 1.62]], "#f8f6ef", 1.6))
        for k in range(1, 8):
            P = proj(cam, [[-1.6, H + .22 - k * .025, .82 + k * .1], [-1.2, H + .22 - k * .025, .82 + k * .1]])
            o.append(line(P, 1.4, "#5b6570", op=.8))
        # tape gun
        x, y = proj(cam, [[-.55, H + .02, 1.2]])[0]
        o.append(f'<g transform="translate({x:.0f},{y:.0f}) rotate(-12)"><circle cx="0" cy="-34" r="30" fill="#c9b89a" stroke="{INK}" stroke-width="3"/>'
                 f'<circle cx="0" cy="-34" r="12" fill="#d63c2a" stroke="{INK}" stroke-width="3"/><path d="M-26 -10 L60 -4 L70 20 L-10 20 Z" fill="#d63c2a" stroke="{INK}" stroke-width="3"/>'
                 f'<path d="M20 16 L36 60 L52 58 L44 16 Z" fill="#d63c2a" stroke="{INK}" stroke-width="3"/></g>')
    else:
        # a dust sheet half over the bench, the tape gun left on its side, an auction lot tag
        P = proj(cam, [[X0 - .05, H + .01, Z0 - .05], [.2, H + .01, Z0 - .05], [.35, H + .01, Z1 + .05], [X0 - .1, H - .35, Z1 + .08]])
        o.append(poly(P, "#d8d4ca", 2.4))
        o.append(_lot_tag(cam, [.6, H + .02, 1.2], "LOT 214", 1.0))
    return "".join(o)


def _lot_tag(cam, p, s, k=1.0) -> str:
    x, y = proj(cam, [p])[0]
    w = 120 * k
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate(-8)"><path d="M0 0 C -30 -40 -10 -70 10 -80" stroke="{INK}" stroke-width="2" fill="none"/>'
            f'<rect x="-6" y="-4" width="{w:.0f}" height="{w * .55:.0f}" rx="6" fill="#f2c94c" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="8" cy="10" r="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{w * .5:.0f}" y="{w * .36:.0f}" font-family="Inter" font-weight="800" font-size="{22 * k:.0f}" text-anchor="middle" fill="{INK}">{s}</text></g>')


def _pallet(cam, x, z, rnd, wrapped=True, n=3, cols=("#b88a55", "#c49a64", "#a87b48", "#caa676")) -> str:
    """a wooden pallet of order cartons, stacked n high, optionally stretch-wrapped"""
    o = [box(cam, x - .6, x + .6, 0, .14, z - .5, z + .5, "#b48a5a", 2.4)]
    for k in range(3):
        o.append(box(cam, x - .6 + k * .5, x - .5 + k * .5, 0, .1, z - .5, z + .5, "#7a5a3a", 1.4))
    for lv in range(n):
        for i in (-1, 1):
            for j in (-1, 1):
                o.append(carton(cam, x + i * .29, z + j * .24, .56, .46, .42, y=.14 + lv * .42, col=rnd.choice(cols), sw=2.2,
                                label="#efe8dc" if rnd.random() < .4 else None))
    if wrapped:
        H = .14 + n * .42
        for P in ([[x - .6, .14, z + .5], [x + .6, .14, z + .5], [x + .6, H, z + .5], [x - .6, H, z + .5]],
                  [[x + .6, .14, z + .5], [x + .6, .14, z - .5], [x + .6, H, z - .5], [x + .6, H, z + .5]]):
            o.append(face(cam, P, "#dfeaf0", 1.4, op=.28))
            o.append(line(proj(cam, [P[0], P[2]]), 1.2, "#ffffff", .5))
    return "".join(o)


def _fg_cartons(cam, open_: bool) -> str:
    rnd = random.Random(11)
    o = []
    for (x, z, w, d, h, y, col) in ((-3.75, .7, .8, .6, .62, 0, "#a57a46"), (-3.7, .65, .7, .55, .5, .62, "#b88a55"), (-3.55, 1.35, .6, .5, .45, 0, "#c49a64")):
        o.append(carton(cam, x, z, w, d, h, y=y, col=col, sw=3.2, label="#efe8dc" if open_ else None))
    return "".join(o)


def frame_business(sid: str, t0: float) -> tuple[str, str]:
    """2 · a functioning dot-com business: the store's warehouse at full tilt — a packer sealing the next order at the
    bench, a colleague reading the pick list at the line, orders on the board, daylight through the high windows."""
    t1 = t0 + FRAME_LEN
    cam = Camera(pos=[-2.9, 1.48, 3.3], look=[1.6, 1.35, -5.0], fov=52)
    defs, back = warehouse(sid, cam, True)
    host_mid, host_fg = f"#{sid}-pm", f"#{sid}-pf"
    dust, dust_id = E.dust(sid, (700, 100, 1500, 820), 90)
    html = (layer(sid, "bg", svg(f"<defs>{defs}<filter id='glowblur'><feGaussianBlur stdDeviation='18'/></filter></defs>{back}{dust}"))
            + layer(sid, "pm", "")
            + layer(sid, "bench", svg(_bench(cam, sid, True)))
            + layer(sid, "pf", "")
            + layer(sid, "fg", svg(_fg_cartons(cam, True)), "filter:blur(1.5px)")
            + layer(sid, "gr", E.grain_overlay(sid, .5))
            + etag(sid, "A fictional online store · 1999"))
    t_lift = t0 + .6
    js = [people("sf2a", "pack1", "pose/standing/robot_dance-1", cam, [-.35, 0, .05], host_mid, t0, t1, 41, rig="robot_dance-1", disc_role="top",
                 facing="right", z=2, faces=[[t0, "Smile"]], joints={"hand": [[t0, -6], [t_lift, -6], [t_lift + 1.2, 8], [t1, 6]]},
                 light={"side": 1, "rim": .45, "tint": "#ffe0a8", "tintA": .08, "shade": "#3a2a40", "shadow": .28},
                 props=[{"joint": "hand", "svg": _carton_prop(), "show": [[0, 99]]}]),
          people("sf2b", "pack2", "pose/standing/easing-1", cam, [-2.75, 0, -.9], host_mid, t0, t1, 42, z=1, facing="right",
                 faces=[[t0, "Calm"], [t0 + 1.6, "Smile"]], tilts=[[t0, t1, -8]], nods=[[t0 + 1.4, .6, 5]],
                 light={"side": 1, "rim": .55, "tint": "#ffe0a8", "tintA": .1, "shade": "#3a2a40", "shadow": .26}),
          _conveyor_js(sid, cam, t0),
          drift(f"#{sid}-bg", t0, 22, 0, 1.0, 1.025), drift(f"#{sid}-pm", t0, 30, 0, 1.0, 1.03),
          drift(f"#{sid}-bench", t0, 44, 0, 1.0, 1.035), drift(f"#{sid}-fg", t0, 70, 0, 1.0, 1.04),
          f"tl.fromTo('#{dust_id}', {{ y: 0, x: 0 }}, {{ y: -30, x: 24, duration: {FRAME_LEN}, ease: 'none', immediateRender: true }}, {t0:.2f});"]
    return html, "\n".join(js)


def _carton_prop() -> str:
    """a small sealed order carton held on the palm (robot_dance-1: palm at root (1230, 1325)), in root units"""
    return ('<rect x="1000" y="980" width="480" height="340" rx="8" fill="#b88e5a" stroke="#1e1b19" stroke-width="14"/>'
            '<rect x="1000" y="1100" width="480" height="58" fill="#d8c49a" stroke="#1e1b19" stroke-width="7"/>'
            '<rect x="1060" y="1185" width="150" height="90" fill="#efe8dc" stroke="#1e1b19" stroke-width="6"/>'
            '<path d="M1240 988 V1100" stroke="#7a5a34" stroke-width="11"/>')


def _conveyor_js(sid: str, cam, t0: float) -> str:
    """cartons riding the conveyor toward dock 2 (deterministic: position is a function of time)"""
    rows = []
    for k, (w, h, col) in enumerate(((.6, .45, "#b88a55"), (.7, .5, "#c49a64"), (.5, .4, "#a87b48"), (.65, .55, "#caa676"), (.55, .42, "#b88a55"))):
        rows.append(dict(w=w, h=h, col=col, z0=-2.4 - k * 2.3))
    # pre-project each carton along its path at 13 stations; the page interpolates
    out = []
    for i, r in enumerate(rows):
        frames = []
        for j in range(13):
            z = r["z0"] - j * .35
            if z < -14:
                z += 13
            frames.append(carton(cam, 1.9, z, .62, r["w"], r["h"], y=.88, col=r["col"], sw=2.0))
        out.append(frames)
    import json
    return (f"(() => {{ const F = {json.dumps(out)}; const host = document.querySelector('#{sid}-bg svg');"
            f" const g = document.createElementNS('http://www.w3.org/2000/svg', 'g'); host.appendChild(g);"
            f" const P = {{ t: 0 }}; tl.fromTo(P, {{ t: 0 }}, {{ t: {FRAME_LEN}, duration: {FRAME_LEN}, ease: 'none', immediateRender: true, onUpdate() {{"
            f" const j = Math.min(12, Math.floor(P.t / {FRAME_LEN} * 12.999)); g.innerHTML = F.map(f => f[j]).join(''); }} }}, {t0:.2f}); }})();")


CSS = """
.shot .layer{will-change:transform}
"""
HEAD: list[str] = []
GATES: list[str] = []


def _belongings_prop() -> str:
    """the packer's own things in a carton on his palm (robot_dance-1 palm at root (1230, 1325)): a desk plant, a mug,
    a framed photo, a rolled company T-shirt — root units"""
    return ('<path d="M1080 760 C1050 600 1120 560 1150 700 C1160 560 1240 560 1220 720 C1270 620 1330 660 1260 780 Z" fill="#5f9a52" stroke="#1e1b19" stroke-width="12"/>'
            '<rect x="1110" y="760" width="140" height="150" fill="#c8643c" stroke="#1e1b19" stroke-width="12"/>'
            '<rect x="1290" y="700" width="200" height="250" rx="6" fill="#3a3a3a" stroke="#1e1b19" stroke-width="12" transform="rotate(8 1390 820)"/>'
            '<rect x="1318" y="728" width="144" height="194" fill="#a9c6d8" stroke="#1e1b19" stroke-width="7" transform="rotate(8 1390 820)"/>'
            '<circle cx="1385" cy="805" r="34" fill="#e3b28a" stroke="#1e1b19" stroke-width="6" transform="rotate(8 1390 820)"/>'
            '<rect x="1240" y="830" width="110" height="120" rx="10" fill="#f1ede2" stroke="#1e1b19" stroke-width="12"/>'
            '<path d="M1350 860 C1400 860 1400 930 1350 925" fill="none" stroke="#1e1b19" stroke-width="12"/>'
            '<rect x="960" y="900" width="560" height="420" rx="8" fill="#b88e5a" stroke="#1e1b19" stroke-width="14"/>'
            '<path d="M960 900 L900 820 L1020 830 Z" fill="#c9a06a" stroke="#1e1b19" stroke-width="10"/>'
            '<path d="M1520 900 L1590 815 L1470 830 Z" fill="#c9a06a" stroke="#1e1b19" stroke-width="10"/>'
            '<rect x="1020" y="1060" width="200" height="110" fill="#efe8dc" stroke="#1e1b19" stroke-width="7"/>')


def _auction_sign() -> str:
    return (rect(0, 0, 220, 300, "#f7f3e6", 4, 4) + rect(0, 0, 220, 62, "#b0281f", 4, 4)
            + text(110, 42, "AUCTION", 34, "#fff7e6", 800, "Fraunces", "middle")
            + text(110, 98, "ALL WAREHOUSE", 19, INK, 800, anchor="middle") + text(110, 124, "EQUIPMENT", 19, INK, 800, anchor="middle")
            + text(110, 160, "LOTS 1 – 412", 22, "#b0281f", 800, anchor="middle")
            + "".join(line([(26, 190 + k * 16), (194 - (k % 3) * 20, 190 + k * 16)], 2, "#666", .8) for k in range(5))
            + text(110, 288, "BY ORDER OF THE TRUSTEE", 12, "#555", 700, anchor="middle"))


def _dock_light(cam, sid) -> str:
    """cold daylight from the open dock door, laid across the empty floor toward the camera (screened over the grade)"""
    d = (f"<defs>{E.linear(sid + '-dl', [(0, '#eef6ff', .75), (1, '#eef6ff', 0)])}"
         f"{E.radial(sid + '-dg', '#f2f8ff', .9)}</defs>")
    P = proj(cam, [[-.4, 0, -16.5], [2.6, 0, -16.5], [4.6, 0, -2.0], [-2.6, 0, -2.0]])
    door = proj(cam, [[1.1, 1.8, -16.5]])[0]
    return (d + f'<polygon points="{E.pts(P)}" fill="url(#{sid}-dl)" opacity=".55" style="mix-blend-mode:screen"/>'
            + E.pool(door[0], door[1], 330, 260, sid + "-dg", .8))


def frame_collapse(sid: str, t0: float) -> tuple[str, str]:
    """3 · the collapse of a dot-com company: the same warehouse months later — the line stopped, racks half emptied by
    the liquidator, lot tags on the benches, closure notices on the dock door, the lamps off; the packer from frame 2
    walks out toward the open dock with his own things in a carton."""
    t1 = t0 + FRAME_LEN
    cam = Camera(pos=[3.4, 1.3, 1.5], look=[-.6, 1.5, -9.0], fov=50)
    defs, back = warehouse(sid, cam, False)
    rnd = random.Random(5)
    extra = [on_plane(cam, [-2.7, 1.85, -1.0], [1, 0, 0], [0, -1, 0], .9, 1.23, _auction_sign(), 220, 300),
             line(proj(cam, [[-2.6, 0, -1.0], [-2.35, 1.0, -1.0]]), 4), line(proj(cam, [[-1.9, 0, -1.0], [-2.15, 1.0, -1.0]]), 4),
             carton(cam, 1.9, -6.0, .62, .6, .45, y=.88, col="#a87b48", sw=2.0),
             _lot_tag(cam, [1.9, 1.33, -5.8], "LOT 88", .8)]
    # a fallen banner corner: the store's sign coming down
    html = (layer(sid, "bg", svg(f"<defs>{defs}<filter id='glowblur'><feGaussianBlur stdDeviation='18'/></filter></defs>{back}{''.join(extra)}"))
            + layer(sid, "grade", '<div class="full" style="background:radial-gradient(ellipse 60% 70% at 62% 52%,#c9d3da 0%,#7d8a98 55%,#2c3340 100%);mix-blend-mode:multiply;opacity:.42"></div>')
            + layer(sid, "light", svg(_dock_light(cam, sid)))
            + layer(sid, "pm", "")
            + layer(sid, "bench", svg(_bench(cam, sid, False)))
            + layer(sid, "gr", E.grain_overlay(sid, .55))
            + etag(sid, "The same fictional store · 2001"))
    js = [people("sf3a", "pack1", "pose/standing/robot_dance-1", cam, [2.0, 0, -1.35], f"#{sid}-pm", t0, t1, 43, rig="robot_dance-1", disc_role="top",
                 facing="left", z=2, faces=[[t0, "Tired"]], joints={"hand": [[t0, 4]]}, tilts=[[t0, t1, 6]], nods=[[t0 + 1.2, 1.2, -4]],
                 light={"side": -1, "rim": .5, "tint": "#a8bccc", "tintA": .14, "shade": "#28304a", "shadow": .32},
                 props=[{"joint": "hand", "svg": _belongings_prop(), "show": [[0, 99]]}]),
          drift(f"#{sid}-bg", t0, -16, 0, 1.0, 1.02), drift(f"#{sid}-pm", t0, -22, 0, 1.0, 1.025),
          drift(f"#{sid}-bench", t0, -34, 0, 1.0, 1.03)]
    return html, "\n".join(js)


# ═══ 4 · the investor's kitchen, October 2002 ═════════════════════════════════════════════════════════════════════════
def _statement() -> str:
    """Dale's brokerage statement (fictional figures, labelled ILLUSTRATION): 620 x 820 page units"""
    P = [(60, 520), (110, 470), (160, 430), (200, 445), (240, 520), (290, 560), (330, 610), (380, 640), (420, 690),
         (470, 700), (510, 740), (560, 760)]
    return (rect(0, 0, 620, 820, "#fbf8ef", 3, 3)
            + rect(0, 0, 620, 70, "#24384f", 0) + text(30, 46, "QUARTERLY ACCOUNT STATEMENT", 28, "#f4efe2", 800)
            + text(30, 112, "Period ending September 30, 2002", 22, "#55606c", 600)
            + text(30, 175, "Total account value", 24, INK, 700)
            + text(30, 245, "$96,140", 64, "#b0281f", 800, "Fraunces")
            + text(330, 205, "March 2000", 20, "#55606c", 600) + text(330, 240, "$412,380", 34, INK, 800, "Fraunces")
            + text(330, 278, "Change  −77%", 26, "#b0281f", 800)
            + line([(30, 320), (590, 320)], 2, "#9aa4ae")
            + "".join(line([(60, y), (560, y)], 1, "#c9cfd4") for y in (450, 550, 650, 750))
            + line(P, 6, "#b0281f")
            + text(60, 800, "2000", 18, "#55606c", 600) + text(520, 800, "2002", 18, "#55606c", 600)
            + "".join(line([(30, 345 + k * 22), (590 - (k % 3) * 70, 345 + k * 22)], 1.6, "#9aa4ae", .8) for k in range(4)))


def _newspaper() -> str:
    return (rect(0, 0, 560, 700, "#ece6d6", 3, 2)
            + text(280, 52, "THE EVENING LEDGER", 34, INK, 800, "Fraunces", "middle") + line([(20, 70), (540, 70)], 3)
            + text(280, 132, "TECH STOCKS SINK", 54, INK, 800, "Fraunces", "middle")
            + text(280, 190, "TO SIX-YEAR LOW", 54, INK, 800, "Fraunces", "middle")
            + text(280, 230, "Thursday, October 10, 2002", 20, "#444", 600, anchor="middle")
            + "".join(line([(24 + c * 180, 270 + k * 18), (176 + c * 180 - (k % 4) * 12, 270 + k * 18)], 2, "#777", .7)
                      for c in range(3) for k in range(22)))


def _tv_screen() -> str:
    P = " ".join(f"{6 + i * 4.4:.1f},{14 + i * 2.1 + (6 if i % 4 == 1 else 0) - (3 if i % 5 == 3 else 0):.1f}" for i in range(21))
    return ('<rect x="0" y="0" width="100" height="70" fill="#0c1a2a"/>'
            f'<polyline points="{P}" fill="none" stroke="#ff5a4a" stroke-width="2.6" stroke-linejoin="round"/>'
            '<rect x="0" y="52" width="100" height="18" fill="#132c4a"/>'
            '<text x="4" y="60" font-family="Inter" font-weight="800" font-size="6.5" fill="#fff">NASDAQ COMPOSITE · OCT 9 CLOSE</text>'
            '<text x="4" y="68" font-family="Inter" font-weight="800" font-size="7" fill="#ff8a7a">1,114.11  ▼ 78% FROM PEAK</text>')


def frame_loss(sid: str, t0: float) -> tuple[str, str]:
    """4 · an investor experiencing financial loss: Dale at his kitchen table late at night in October 2002, the
    statement in front of him (a fictional account, −77% since March 2000), the evening paper, the TV news on the
    counter, a calculator and a cold coffee; the house asleep around one lamp."""
    t1 = t0 + FRAME_LEN
    cam = Camera(pos=[0.1, 1.16, 1.65], look=[0.2, 0.98, -2.0], fov=44)
    BZ, H = -2.6, 2.55
    d = (E.defs_common(sid) + E.radial(f"{sid}-lamp", "#ffd58a", 1, ((0, 1), (.35, .55), (1, 0)))
         + E.linear(f"{sid}-night", [(0, "#0d1a33", 1), (1, "#26406a", 1)])
         + E.radial(f"{sid}-dark", "#120c14", 1, ((0, 0), (.55, .55), (1, .96))))
    b = []
    WALLC = "#b89d6e"
    b.append(face(cam, [[-3, 0, BZ], [3.2, 0, BZ], [3.2, H, BZ], [-3, H, BZ]], WALLC, 2.4))
    for k in range(-12, 26):        # wallpaper: a faded vertical stripe of the era
        x = k * .24
        b.append(face(cam, [[x, .95, BZ + .001], [x + .08, .95, BZ + .001], [x + .08, H, BZ + .001], [x, H, BZ + .001]], "#c9ae7c", 0, op=.55))
    b.append(face(cam, [[-3, 0, BZ], [-3, 0, 2], [-3, H, 2], [-3, H, BZ]], shade(WALLC, .75), 2.4))
    b.append(face(cam, [[-3, 0, 2], [3.2, 0, 2], [3.2, 0, BZ], [-3, 0, BZ]], "#8a7a62", 0))
    for k in range(-10, 12):        # vinyl check floor
        b.append(line(proj(cam, [[k * .3, .001, BZ], [k * .3, .001, 2]]), 1, op=.18))
    # counter along the back wall: base cabinets, worktop, backsplash tiles, sink window, upper cabinets
    b.append(box(cam, -3, .15, 0, .88, BZ, BZ + .6, "#e6dcc4", 2.4))
    for x in (-2.4, -1.6, -.8):
        b.append(face(cam, [[x + .05, .1, BZ + .601], [x + .75, .1, BZ + .601], [x + .75, .8, BZ + .601], [x + .05, .8, BZ + .601]], "#ddd1b6", 1.6))
    b.append(box(cam, -3, .2, .88, .93, BZ, BZ + .64, "#8fb0a6", 2.4))
    for i in range(14):
        for j in range(3):
            x = -3 + i * .23
            b.append(face(cam, [[x, .93 + j * .15, BZ + .002], [x + .23, .93 + j * .15, BZ + .002], [x + .23, 1.08 + j * .15, BZ + .002], [x, 1.08 + j * .15, BZ + .002]],
                          "#e9eee6" if (i + j) % 2 else "#d8e3dc", 1.0))
    b.append(face(cam, [[-1.55, 1.05, BZ + .003], [-.35, 1.05, BZ + .003], [-.35, 2.0, BZ + .003], [-1.55, 2.0, BZ + .003]], f"url(#{sid}-night)", 4))
    b.append(line(proj(cam, [[-.95, 1.05, BZ + .004], [-.95, 2.0, BZ + .004]]), 4))
    b.append(line(proj(cam, [[-1.55, 1.55, BZ + .004], [-.35, 1.55, BZ + .004]]), 4))
    x, y = proj(cam, [[-1.2, 1.8, BZ]])[0]
    b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" fill="#f3e6b0" opacity=".9"/>')     # a streetlight beyond the yard
    b.append(face(cam, [[-1.6, 2.02, BZ + .004], [-.3, 2.02, BZ + .004], [-.3, 2.15, BZ + .004], [-1.6, 2.15, BZ + .004]], "#a8433a", 2))   # valance
    for (x0, x1) in ((-3, -1.7), (-.2, .15)):
        b.append(box(cam, x0, x1, 1.6, H - .05, BZ, BZ + .35, "#e6dcc4", 2.4))
    # on the counter: the CRT TV with the evening news, a dish rack, a cookie jar
    b.append(box(cam, -2.32, -1.62, .93, 1.45, BZ + .08, BZ + .55, "#3a3633", 2.4))
    b.append(on_plane(cam, [-2.25, 1.4, BZ + .552], [1, 0, 0], [0, -1, 0], .56, .4, f'<svg viewBox="0 0 100 70" width="100" height="70">{_tv_screen()}</svg>', 100, 70))
    x, y = proj(cam, [[-1.97, 1.2, BZ + .56]])[0]
    b.append(E.pool(x, y, 230, 160, f"{sid}-lamp", .25))
    for k in range(5):
        b.append(line(proj(cam, [[-1.4 + k * .1, .93, BZ + .3], [-1.42 + k * .1, 1.18, BZ + .3]]), 2.2, "#9aa4ae"))
    b.append(box(cam, -.4, -.1, .93, 1.2, BZ + .15, BZ + .45, "#c96a3a", 2.2))
    # the fridge (magnets, a child's drawing, a school photo) and the wall phone with its coiled cord
    b.append(box(cam, 1.55, 2.35, 0, 1.78, BZ, BZ + .7, "#ece6d4", 2.6))
    b.append(line(proj(cam, [[1.55, 1.12, BZ + .701], [2.35, 1.12, BZ + .701]]), 2.4))
    b.append(on_plane(cam, [1.7, 1.55, BZ + .702], [1, 0, 0], [0, -1, 0], .3, .36, rect(0, 0, 100, 120, "#fff", 2) + '<circle cx="50" cy="45" r="18" fill="#f2c230" stroke="#1e1b19" stroke-width="2"/><path d="M10 110 L40 70 L60 95 L90 60" stroke="#3a8a4a" stroke-width="5" fill="none"/>', 100, 120))
    b.append(on_plane(cam, [2.05, 1.0, BZ + .702], [1, 0, 0], [0, -1, 0], .2, .26, rect(0, 0, 100, 130, "#f7f3e6", 2) + rect(12, 12, 76, 80, "#9fb6c6", 1.5) + '<circle cx="50" cy="45" r="16" fill="#b97c55"/>', 100, 130))
    b.append(box(cam, -.05, .14, 1.3, 1.62, BZ, BZ + .07, "#e9e1c8", 2.2))
    P = [proj(cam, [[.02 + .03 * math.sin(i * 1.3), 1.3 - i * .035, BZ + .08]])[0] for i in range(12)]
    b.append(line(P, 2.4, "#555"))
    # wall calendar, October 2002
    b.append(on_plane(cam, [1.1, 2.1, BZ + .003], [1, 0, 0], [0, -1, 0], .36, .48, _calendar(), 120, 160))
    # pendant lamp above the table
    lt = proj(cam, [[-.35, H, -.2], [-.35, 1.78, -.2]])
    b.append(line(lt, 2))
    lx, ly = lt[1]
    lamp = (line(lt, 2) + f'<path d="M{lx - 30:.0f} {ly:.0f} L{lx + 30:.0f} {ly:.0f} L{lx + 120:.0f} {ly + 80:.0f} L{lx - 120:.0f} {ly + 80:.0f} Z" fill="#7a3a2a" stroke="{INK}" stroke-width="3"/>'
             f'<ellipse cx="{lx:.0f}" cy="{ly + 80:.0f}" rx="120" ry="16" fill="#fff0c6" stroke="{INK}" stroke-width="2"/>')
    b.pop()      # the cord is drawn with the lamp, in front
    sx, sy = proj(cam, [[.75, 1.05, BZ + .01]])[0]
    b.append(f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="250" ry="330" fill="#2a1a14" opacity=".35" filter="url(#{sid}-soft)" style="mix-blend-mode:multiply"/>')
    for x in (.0, .64):             # the chair he sits on: two back posts and a top rail behind his shoulders
        b.append(box(cam, x, x + .05, .45, 1.12, -1.25, -1.2, "#6a4428", 2.4))
    b.append(box(cam, -.02, .71, .98, 1.1, -1.26, -1.2, "#7a5030", 2.6))
    # the night: everything away from the lamp falls off into dark
    dark = f'<rect x="-100" y="-100" width="2120" height="1280" fill="url(#{sid}-dark)" style="mix-blend-mode:multiply" opacity=".92" transform="translate({lx - 960:.0f},{ly + 330 - 540:.0f}) scale(1.25 1.05) translate(-192 -27)"/>'
    glow = E.pool(lx, ly + 260, 900, 520, f"{sid}-lamp", .55) + E.pool(lx, ly + 90, 220, 70, f"{sid}-lamp", .9)
    # table (front layer): oak top, the statement, the paper, calculator, mug, reading glasses, bills
    T = []
    TY = .74
    T.append(box(cam, -1.25, 1.55, TY - .04, TY, -1.2, .95, "#8a5a32", 3, light={"top": 1.08}))
    for k in range(1, 7):
        T.append(line(proj(cam, [[-1.25, TY + .001, -1.2 + k * .31], [1.55, TY + .001, -1.2 + k * .31]]), 1, op=.2))
    T.append(on_plane(cam, [-1.0, TY + .002, -.35], [1, 0, 0], [0, 0, 1], .62, .78, _newspaper(), 560, 700))
    T.append(on_plane(cam, [-.18, TY + .004, -.13], [math.cos(.12), 0, -math.sin(.12)], [math.sin(.12), 0, math.cos(.12)], .6, .79, _statement(), 620, 820))
    for k, (x, z) in enumerate(((-.95, .55), (-.9, .6))):   # envelopes
        T.append(on_plane(cam, [x, TY + .003 + k * .002, z], [1, 0, 0], [0, 0, 1], .34, .2, rect(0, 0, 340, 200, "#f2ead8" if k else "#e8dcc0", 2) + text(30, 60, "PAST DUE" if k else "", 30, "#b0281f", 800), 340, 200))
    T.append(box(cam, .72, .94, TY, TY + .025, .05, .38, "#2d2f33", 2.2))       # calculator
    for i in range(4):
        for j in range(4):
            T.append(face(cam, [[.75 + i * .05, TY + .026, .2 + j * .042], [.79 + i * .05, TY + .026, .2 + j * .042], [.79 + i * .05, TY + .026, .23 + j * .042], [.75 + i * .05, TY + .026, .23 + j * .042]], "#cfcac0", .8))
    T.append(face(cam, [[.76, TY + .026, .08], [.9, TY + .026, .16], [.9, TY + .026, .16], [.76, TY + .026, .16]], "#9fb08a", 1))
    mx, my = proj(cam, [[1.05, TY, -.1]])[0]                          # mug, half drunk, gone cold
    T.append(f'<g transform="translate({mx:.0f},{my:.0f})"><path d="M-46 0 L-46 -110 L46 -110 L46 0 Q0 16 -46 0 Z" fill="#e9e3d2" stroke="{INK}" stroke-width="3.5"/>'
             f'<ellipse cx="0" cy="-110" rx="46" ry="12" fill="#5a3a22" stroke="{INK}" stroke-width="3"/><path d="M46 -86 C86 -86 86 -30 46 -34" fill="none" stroke="{INK}" stroke-width="9"/>'
             f'<path d="M46 -86 C80 -86 80 -30 46 -34" fill="none" stroke="#e9e3d2" stroke-width="4"/><text x="0" y="-48" font-family="Fraunces" font-weight="800" font-size="22" text-anchor="middle" fill="#a8433a">#1 DAD</text></g>')
    gx, gy = proj(cam, [[.62, TY + .01, .62]])[0]                       # reading glasses, set down
    T.append(f'<g transform="translate({gx:.0f},{gy:.0f}) rotate(-8)"><ellipse cx="-50" cy="0" rx="42" ry="20" fill="#cfe0ea" fill-opacity=".35" stroke="{INK}" stroke-width="5"/>'
             f'<ellipse cx="50" cy="0" rx="42" ry="20" fill="#cfe0ea" fill-opacity=".35" stroke="{INK}" stroke-width="5"/><path d="M-8 -2 Q0 -10 8 -2" stroke="{INK}" stroke-width="5" fill="none"/>'
             f'<path d="M-92 -4 L-150 -30 M92 -4 L150 -30" stroke="{INK}" stroke-width="4"/></g>')
    T.append(E.pool(*proj(cam, [[.2, TY, -.1]])[0], 760, 260, f"{sid}-lamp", .5))
    host = f"#{sid}-pm"
    fx, fy = proj(cam, [[.32, TY, -.95]])[0]
    fy += 30
    html = (layer(sid, "bg", svg(f"<defs>{d}</defs>{''.join(b)}"))
            + layer(sid, "pm", "")
            + layer(sid, "table", svg(f"<defs>{d}</defs>{''.join(T)}"))
            + layer(sid, "night", svg(f"<defs>{d}</defs>{dark}{lamp}{glow}"))
            + layer(sid, "gr", E.grain_overlay(sid, .55))
            + etag(sid, "Illustrative character · a fictional account · 2002"))
    js = [C.cast().add_js("sf4a", "dale02", "body/Button Shirt 2", host=host, x=round(fx, 1), y=round(fy + 40, 1), height=640, zoom=1.6,
                          faces=[[t0, "Concerned"], [t0 + 2.0, "Tired"]], blinks=__import__("kit.peeps", fromlist=["blinks"]).blinks(14, t0, t1),
                          tilts=[[t0, t1, 9]], nods=[[t0 + 1.6, 1.4, -5]],
                          light={"side": 1, "rim": .6, "tint": "#ffc46a", "tintA": .16, "shade": "#1c1426", "shadow": .42}, shadow=False),
          drift(f"#{sid}-bg", t0, 0, 0, 1.0, 1.03), drift(f"#{sid}-pm", t0, 0, 0, 1.0, 1.04), drift(f"#{sid}-table", t0, 0, 0, 1.0, 1.05),
          drift(f"#{sid}-night", t0, 0, 0, 1.0, 1.04)]
    return html, "\n".join(js)


def _calendar() -> str:
    days = "".join(text(12 + (i % 7) * 15.5, 82 + (i // 7) * 15, str(i - 1) if i > 1 else "", 9, INK, 600)
                   for i in range(2, 33))
    return (rect(0, 0, 120, 160, "#f7f3e6", 2) + rect(0, 0, 120, 52, "#3d6a8a", 2) + text(60, 22, "OCTOBER", 15, "#fff", 800, anchor="middle")
            + text(60, 44, "2002", 18, "#fff", 800, "Fraunces", "middle") + days
            + '<circle cx="64" cy="93" r="8" fill="none" stroke="#b0281f" stroke-width="2"/>')


# ═══ 1 · the 1999 internet investment boom: a discount brokerage's window at dusk ═══════════════════════════════════
TICKERS = [("NETX", "+38%"), ("WEBV", "+112%"), ("DOTC", "+64%"), ("CLIK", "+21%"), ("SURF", "+87%"), ("PORT", "+45%"),
           ("BYTE", "+29%"), ("LINK", "+73%")]      # invented symbols (no real company is implied)


def _ticker_tape() -> str:
    s = rect(0, 0, 1600, 60, "#0b0d0a", 3)
    x = 20
    for sym, ch in TICKERS * 2:
        s += text(x, 42, sym, 34, "#ffcf4a", 800, "Inter") + text(x + 96, 42, "▲ " + ch, 30, "#58e07a", 800)
        x += 250
    return s


def _poster_ipo() -> str:
    return (rect(0, 0, 200, 270, "#f4ead2", 3) + rect(0, 0, 200, 80, "#c0392b", 3)
            + text(100, 56, "IPO", 52, "#fff7e6", 800, "Fraunces", "middle")
            + text(100, 118, "GET IN ON", 22, INK, 800, anchor="middle") + text(100, 146, "THE NEXT ONE", 22, INK, 800, anchor="middle")
            + line([(30, 240), (70, 220), (100, 200), (130, 180), (170, 150)], 5, "#2f7d5b") + text(100, 262, "ask inside", 15, "#555", 700, anchor="middle"))


def _poster_trade() -> str:
    return (rect(0, 0, 240, 170, "#1f3f66", 3) + text(120, 52, "TRADE", 40, "#fff", 800, "Fraunces", "middle")
            + text(120, 92, "ONLINE", 40, "#ffcf4a", 800, "Fraunces", "middle") + text(120, 140, "$8.95 a trade", 24, "#cfe0f0", 700, anchor="middle"))


def _big_tv() -> str:
    P = " ".join(f"{6 + i * 4.4:.1f},{56 - i * 2.0 - (5 if i % 4 == 2 else 0) + (3 if i % 5 == 1 else 0):.1f}" for i in range(21))
    return ('<rect x="0" y="0" width="100" height="70" fill="#081a1a"/>'
            f'<polyline points="{P}" fill="none" stroke="#58e07a" stroke-width="2.8" stroke-linejoin="round"/>'
            '<rect x="0" y="54" width="100" height="16" fill="#143a3a"/>'
            '<text x="4" y="64.5" font-family="Inter" font-weight="800" font-size="7.4" fill="#fff">NASDAQ IN 1999  <tspan fill="#7dff9a">▲ 86%</tspan></text>')


def frame_boom(sid: str, t0: float) -> tuple[str, str]:
    """1 · the 1999 internet investment boom: at dusk, Dale (on his way home from the trench, still in his crew tee)
    stops at a discount brokerage's window — rows of screens, a ticker running hot, the year's Nasdaq on the TV, IPO and
    online-trading posters, a full room inside; the street outside already blue."""
    t1 = t0 + FRAME_LEN
    cam = Camera(pos=[-1.2, 1.45, 6.2], look=[3.0, 1.85, -.5], fov=50)
    d = (E.defs_common(sid) + E.linear(f"{sid}-sky", [(0, "#2b3566", 1), (.6, "#7a5a8a", 1), (1, "#e7a36a", 1)])
         + E.linear(f"{sid}-in", [(0, "#ffe2a6", 1), (1, "#d79a52", 1)])
         + E.radial(f"{sid}-glow", "#ffd27a", 1) + E.radial(f"{sid}-green", "#58e07a", 1)
         + E.linear(f"{sid}-refl", [(0, "#ffd27a", .55), (1, "#ffd27a", 0)])
         + E.linear(f"{sid}-dusk", [(0, "#3a3a7a", .75), (.45, "#7a6a9a", .25), (1, "#ffffff", 0)])
         + E.linear(f"{sid}-glass", [(0, "#ffffff", .0), (.5, "#ffffff", .22), (1, "#ffffff", 0)], 0, 0, 1, 1))
    b = [f'<rect width="1920" height="1080" fill="url(#{sid}-sky)"/>']
    # the far side of the street: a block of shopfronts dissolving into dusk (left of frame)
    for i, (x0, w, h, col) in enumerate(((-14, 4, 11, "#3b3f5e"), (-10, 3.4, 8, "#4a4766"), (-6.6, 4.2, 13, "#3a3a58"))):
        b.append(face(cam, [[x0, -.15, -6], [x0 + w, -.15, -6], [x0 + w, h, -6], [x0, h, -6]], col, 2))
        for r in range(int(h / 1.6)):
            for c in range(3):
                lit = (i * 7 + r * 3 + c) % 4 == 0
                wx, wy = x0 + .5 + c * (w - .8) / 3, 1.2 + r * 1.6
                b.append(face(cam, [[wx, wy, -5.99], [wx + .7, wy, -5.99], [wx + .7, wy + .9, -5.99], [wx, wy + .9, -5.99]], "#ffd98a" if lit else "#2b2e48", 1.2))
    # street and sidewalk
    b.append(face(cam, [[-30, -.15, 30], [40, -.15, 30], [40, -.15, -6], [-30, -.15, -6]], "#2a2d40", 0))
    for k in range(-8, 9):
        b.append(line(proj(cam, [[k * 3.0, -.149, 3.6], [k * 3.0 + 1.6, -.149, 3.6]]), 5, "#d9c46a", .5))
    # the brokerage building: facade on z = 0 from x = 0 (corner) to x = 14, a return wall on x = 0 going back
    FX0, FX1 = -9.0, 14.0
    b.append(face(cam, [[FX0, -.15, 0], [FX1, -.15, 0], [FX1, 12, 0], [FX0, 12, 0]], "#8a4a3a", 2.6))
    for k in range(1, 60):          # brick courses
        b.append(line(proj(cam, [[FX0, k * .2, .001], [FX1, k * .2, .001]]), .9, "#3a2420", .35))
    for r in range(2):              # upper floors' windows, some lit (late in the office)
        for c in range(6):
            wx, wy = .6 + c * 2.2, 5.2 + r * 3.0
            lit = (r + c) % 3 != 1
            b.append(face(cam, [[wx, wy, .01], [wx + 1.3, wy, .01], [wx + 1.3, wy + 1.9, .01], [wx, wy + 1.9, .01]], "#ffe3a0" if lit else "#3b3550", 2.2))
            b.append(line(proj(cam, [[wx + .65, wy, .02], [wx + .65, wy + 1.9, .02]]), 2))
    # interior seen through the window: warm room, ticker, the big TV, rows of desks and screens, people watching
    IX0, IX1, IY0, IY1, IZ = .4, 9.6, .55, 3.55, -7.0
    win = E.clip(cam, [[IX0, IY0, 0], [IX1, IY0, 0], [IX1, IY1, 0], [IX0, IY1, 0]])
    b.append(f'<clipPath id="{sid}-win"><polygon points="{E.pts(win)}"/></clipPath><g clip-path="url(#{sid}-win)">')
    b.append(face(cam, [[IX0, IY0, IZ], [IX1, IY0, IZ], [IX1, IY1 + 1, IZ], [IX0, IY1 + 1, IZ]], f"url(#{sid}-in)", 0))
    b.append(face(cam, [[IX0, .0, 0], [IX1, 0, 0], [IX1, 0, IZ], [IX0, 0, IZ]], "#7a5a3a", 0))
    b.append(face(cam, [[IX0, 4.2, 0], [IX1, 4.2, 0], [IX1, 4.2, IZ], [IX0, 4.2, IZ]], "#e9d7b0", 0))
    for z in (-1.5, -3.5, -5.5):                                        # ceiling lights
        b.append(face(cam, [[1.0, 4.19, z], [9.0, 4.19, z], [9.0, 4.19, z - .4], [1.0, 4.19, z - .4]], "#fff8e0", 1.2))
    for i, (sym, ch) in enumerate(TICKERS):                           # the ticker, one quote per panel (true perspective)
        b.append(on_plane(cam, [.8 + i * 1.05, 3.9, IZ + .02], [1, 0, 0], [0, -1, 0], 1.05, .32,
                          rect(0, 0, 200, 60, "#0b0d0a", 0) + text(12, 42, sym, 32, "#ffcf4a", 800) + text(100, 42, "▲" + ch, 28, "#58e07a", 800), 200, 60))
    b.append(on_plane(cam, [5.2, 3.45, IZ + .05], [1, 0, 0], [0, -1, 0], 2.4, 1.68, f'<svg viewBox="0 0 100 70" width="100" height="70">{_big_tv()}</svg>', 100, 70))
    b.append(face(cam, [[5.1, 1.7, IZ + .04], [7.7, 1.7, IZ + .04], [7.7, 3.55, IZ + .04], [5.1, 3.55, IZ + .04]], "none", 4))
    rnd = random.Random(19)
    for z in (-5.6, -3.9, -2.2):                                        # three rows of trading desks, far row first
        for x in (1.2, 2.9, 4.6, 6.3, 8.0):
            b.append(box(cam, x - .7, x + .7, .7, .78, z - .4, z + .4, "#6a4a32", 1.6))
            sx, sy = proj(cam, [[x, .78, z - .1]])[0]
            k = 300 / cam.project([x, .78, z])[2]
            b.append(E.crt(sx - 60 * k / 50, sy - 52 * k / 50, 120 * k / 50, 92 * k / 50, E.chart_up(seed=int(x * 10 + z * 3)), "#d9d2c0", 1.6))
            if rnd.random() < .7:          # a person at the desk, seen from behind as a silhouette against the screens
                hx, hy = proj(cam, [[x + rnd.uniform(-.35, .35), 1.25, z + .55]])[0]
                r_ = 11 * k / 50 * 2.2
                b.append(f'<path d="M{hx - r_ * 2.2:.1f} {hy + r_ * 4.2:.1f} Q{hx - r_ * 2:.1f} {hy + r_ * 1.4:.1f} {hx:.1f} {hy + r_ * 1.3:.1f} '
                         f'Q{hx + r_ * 2:.1f} {hy + r_ * 1.4:.1f} {hx + r_ * 2.2:.1f} {hy + r_ * 4.2:.1f} Z" fill="#3a2a2a" stroke="{INK}" stroke-width="1.4"/>'
                         f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{r_:.1f}" fill="#3a2a2a" stroke="{INK}" stroke-width="1.4"/>')
    gx, gy = proj(cam, [[5, 2.0, -3]])[0]
    b.append(E.pool(gx, gy, 700, 300, f"{sid}-glow", .55))
    b.append('</g>')
    # the window itself: frame, mullions, sign band, posters and the glass's reflections
    b.append(face(cam, [[IX0 - .25, .5, .03], [IX1 + .25, .5, .03], [IX1 + .25, IY0, .03], [IX0 - .25, IY0, .03]], "#3a3a3a", 2.4))
    for x in (IX0, 3.47, 6.53, IX1):
        b.append(box(cam, x - .07, x + .07, IY0, IY1, 0, .08, "#2c2c2c", 2.2))
    b.append(box(cam, IX0 - .1, IX1 + .1, IY1, IY1 + .12, 0, .1, "#2c2c2c", 2.2))
    b.append(box(cam, -.05, 10.5, 3.75, 4.55, 0, .25, "#1f3f66", 2.8))
    x = .35
    for word, w in (("DISCOUNT", 2.0), ("BROKERAGE", 2.25), ("·", .4), ("ONLINE", 1.55), ("TRADING", 1.75), ("·", .4), ("OPEN LATE", 2.1)):
        b.append(on_plane(cam, [x, 4.45, .26], [1, 0, 0], [0, -1, 0], w, .6, text(w * 50, 46, word, 46, "#ffcf4a", 800, "Fraunces", "middle",
                                                                                 extra=f'textLength="{w * 92:.0f}" lengthAdjust="spacingAndGlyphs"' if len(word) > 1 else ""), w * 100, 60))
        x += w + .05
    b.append(on_plane(cam, [.8, 2.9, .04], [1, 0, 0], [0, -1, 0], .8, 1.08, _poster_ipo(), 200, 270))
    b.append(on_plane(cam, [7.1, 1.9, .04], [1, 0, 0], [0, -1, 0], 1.3, .92, _poster_trade(), 240, 170))
    b.append(on_plane(cam, [-1.6, 2.2, .05], [1, 0, 0], [0, -1, 0], .8, .36, rect(0, 0, 200, 90, "none", 5, 20, "#ff5a6a") + text(100, 64, "OPEN", 54, "#ff7a86", 800, anchor="middle"), 200, 90))
    # the entrance: a lit glass door left of the window
    b.append(face(cam, [[-1.9, 0, .02], [-.5, 0, .02], [-.5, 2.6, .02], [-1.9, 2.6, .02]], f"url(#{sid}-in)", 3))
    b.append(face(cam, [[-1.75, .15, .03], [-.65, .15, .03], [-.65, 2.45, .03], [-1.75, 2.45, .03]], "#c98a4a", 2, op=.55))
    b.append(on_plane(cam, [-1.55, 1.75, .04], [1, 0, 0], [0, -1, 0], .7, .45, rect(0, 0, 140, 90, "#f4ead2", 2) + text(70, 38, "NEW ACCOUNTS", 15, INK, 800, anchor="middle") + text(70, 66, "WELCOME", 20, "#c0392b", 800, "Fraunces", "middle"), 140, 90))
    b.append(line(proj(cam, [[-1.55, 1.2, .04], [-.85, 1.2, .04]]), 5, "#b9b2a0"))
    b.append(on_plane(cam, [-1.9, 3.3, .04], [1, 0, 0], [0, -1, 0], 1.4, .45, text(70, 34, "214", 30, "#ffcf4a", 800, "Fraunces", "middle"), 140, 45))
    for x in (1.2, 4.0, 7.4):           # glass sheen
        b.append(face(cam, [[x, IY0, .05], [x + .9, IY0, .05], [x + 2.0, IY1, .05], [x + 1.1, IY1, .05]], f"url(#{sid}-glass)", 0))
    # light spilling onto the wet pavement, and its reflections in the street
    P = proj(cam, [[IX0, -.149, .1], [IX1, -.149, .1], [IX1 + 1.6, -.149, 4.6], [IX0 - .8, -.149, 4.6]])
    b.append(f'<polygon points="{E.pts(P)}" fill="url(#{sid}-refl)" opacity=".8" style="mix-blend-mode:screen"/>')
    b.append(face(cam, [[-30, 0, 3.4], [40, 0, 3.4], [40, 0, 0], [-30, 0, 0]], "#5a5a6a", 1.6, op=.7))
    b.append(face(cam, [[-30, -.15, 3.4], [40, -.15, 3.4], [40, 0, 3.4], [-30, 0, 3.4]], "#7a7a86", 1.6))
    for k in range(-10, 14):
        b.append(line(proj(cam, [[k * 1.5, .001, 0], [k * 1.5, .001, 3.4]]), 1, op=.3))
    # street furniture: a lamp post and a newspaper box with the day's headline
    for P3, w in (([[6.2, 0, 3.1], [6.2, 5.6, 3.1]], 9), ([[6.2, 5.6, 3.1], [5.3, 5.9, 3.1]], 6)):
        b.append(line(proj(cam, P3), w, "#22252e"))
    lx, ly = proj(cam, [[5.3, 5.8, 3.1]])[0]
    b.append(E.pool(lx, ly + 30, 160, 120, f"{sid}-glow", .9))
    fg = []
    fg.append(box(cam, -1.3, -.85, 0, 1.0, 3.35, 3.75, "#c43a2a", 2.8))
    fg.append(on_plane(cam, [-1.26, .92, 3.76], [1, 0, 0], [0, -1, 0], .37, .34, rect(0, 0, 140, 130, "#efe8d6", 2)
                      + text(70, 30, "NET STOCKS", 18, INK, 800, "Fraunces", "middle") + text(70, 52, "SOAR AGAIN", 18, INK, 800, "Fraunces", "middle")
                      + "".join(line([(12, 66 + k * 9), (128 - (k % 3) * 14, 66 + k * 9)], 1.4, "#666") for k in range(6)), 140, 130))
    fg.append(E.ellipse_shadow(*proj(cam, [[-1.07, 0, 3.55]])[0], 90, 18, .4))
    wx, wy = proj(cam, [[5, 1.8, .05]])[0]
    b.append(f'<rect width="1920" height="1080" fill="url(#{sid}-dusk)" style="mix-blend-mode:multiply"/>')
    b.append(E.pool(wx, wy + 60, 1100, 520, f"{sid}-glow", .35))
    host = f"#{sid}-pm"
    foot = [-.35, 0, 2.2]
    js = [people("sf1a", "dale99", "pose/standing/walking-1", cam, foot, host, t0, t1, 51, facing="right", gear=None, z=2,
                 faces=[[t0, "Awe"]], tilts=[[t0, t1, -7]], nods=[[t0 + 1.0, 1.4, -3]],
                 light={"side": 1, "rim": .7, "tint": "#ffcf8a", "tintA": .1, "shade": "#1c1c3a", "shadow": .45}),
          drift(f"#{sid}-bg", t0, -24, 0, 1.0, 1.03), drift(f"#{sid}-pm", t0, -34, 0, 1.0, 1.04), drift(f"#{sid}-fg", t0, -48, 0, 1.0, 1.05)]
    html = (layer(sid, "bg", svg(f"<defs>{d}<filter id='glowblur'><feGaussianBlur stdDeviation='18'/></filter></defs>{''.join(b)}"))
            + layer(sid, "pm", "")
            + layer(sid, "fg", svg(f"<defs>{d}</defs>" + "".join(fg[::-1][:1] + fg[:-1])))
            + layer(sid, "gr", E.grain_overlay(sid, .5))
            + etag(sid, "Illustrative scene · 1999"))
    return html, "\n".join(js)


# ═══ 5 · a large modern AI infrastructure build: an AI campus under construction, 2026 ═══════════════════════════════
def _lattice(cam, a, b, w, col="#e9b23a", sw=2.0, n=None) -> str:
    """a lattice girder (crane mast or jib) from a to b with width w across x and z, drawn as two chords and a zigzag"""
    import math as m
    d = [b[i] - a[i] for i in range(3)]
    L = m.sqrt(sum(v * v for v in d)) or 1
    side = [w, 0, 0] if abs(d[0]) < .5 * L else [0, w, 0] if abs(d[1]) < .5 * L else [0, 0, w]
    a2, b2 = [a[i] + side[i] for i in range(3)], [b[i] + side[i] for i in range(3)]
    n = n or max(4, int(L / (w * 1.2)))
    zig = []
    for k in range(n + 1):
        u = k / n
        p = [a[i] + d[i] * u + (side[i] if k % 2 else 0) for i in range(3)]
        zig.append(p)
    return (line(proj(cam, [a, b]), sw * 1.6, col) + line(proj(cam, [a2, b2]), sw * 1.6, col) + line(proj(cam, zig), sw * .8, col)
            + line(proj(cam, [a, b]), sw * .5, INK, .6) + line(proj(cam, [a2, b2]), sw * .5, INK, .6))


def _crane(cam, x, z, h, ang, jib=48, load=None, sid="") -> str:
    import math as m
    c, s_ = m.cos(ang), m.sin(ang)
    o = [_lattice(cam, [x, 0, z], [x, h, z], 2.0, "#e9b23a", 2.2)]
    o.append(box(cam, x - .9, x + .9, h, h + 2.0, z - .9, z + .9, "#e9b23a", 2))     # slewing unit and cab
    tip, back = [x + c * jib, h + 2.4, z + s_ * jib], [x - c * 14, h + 2.4, z - s_ * 14]
    o.append(_lattice(cam, [x, h + 2.4, z], tip, 1.6, "#e9b23a", 1.8, 14))
    o.append(_lattice(cam, [x, h + 2.4, z], back, 1.6, "#e9b23a", 1.8, 5))
    o.append(box(cam, back[0] - 1.5, back[0] + 1.5, h - .6, h + 2.2, back[2] - 1.5, back[2] + 1.5, "#8a8f96", 1.8))   # counterweight
    o.append(line(proj(cam, [[x, h + 9, z], tip]), 1.2) + line(proj(cam, [[x, h + 9, z], back]), 1.2) + line(proj(cam, [[x, h + 2.4, z], [x, h + 9, z]]), 2.2, "#e9b23a"))
    if load:
        u = .62
        hx, hz = x + c * jib * u, z + s_ * jib * u
        o.append(line(proj(cam, [[hx, h + 2.4, hz], [hx, load[1], hz]]), 1.4))
        o.append(load[0](hx, hz))
    return "".join(o)


def _worker(cam, p, col="#cfe03a", k=1.0) -> str:
    """a tiny distant ironworker silhouette (scale figure, not a character): hard hat and hi-vis"""
    x, y = proj(cam, [p])[0]
    k = 1.8 * k * cam.focal / cam.project(p)[2]
    return (f'<g transform="translate({x:.1f},{y:.1f}) scale({k / 40:.3f})"><path d="M-5 0 L-3 -18 L3 -18 L5 0" stroke="{INK}" stroke-width="3" fill="none"/>'
            f'<rect x="-6" y="-31" width="12" height="15" fill="{col}" stroke="{INK}" stroke-width="2"/><circle cx="0" cy="-35" r="4.5" fill="#f4f1e8" stroke="{INK}" stroke-width="1.6"/></g>')


def frame_ai_build(sid: str, t0: float) -> tuple[str, str]:
    """5 · a large modern AI infrastructure construction project: at sundown Ines (high-voltage electrician) stands at
    the duct bank she is wiring while the campus rises behind her against the low sun — Hall 1 finished, chillers on
    its roof and a yard of generators; Hall 2 in bare steel with ironworkers and welding sparks on the beams; three
    tower cranes, one lifting a rooftop chiller; a flatbed of crated AI servers at the gate; the new substation and its
    transmission line. The scale is the subject: people are specks on the steel."""
    t1 = t0 + FRAME_LEN
    camB = Camera(pos=[-6.0, 2.2, 34.0], look=[10.0, 7.5, -6.0], fov=50)
    HAZE = "#e7b88a"
    d = (E.defs_common(sid) + E.linear(f"{sid}-sky", [(0, "#4a5a8c", 1), (.5, "#c98a7a", 1), (.82, "#f2b77a", 1), (1, "#ffd9a0", 1)])
         + E.radial(f"{sid}-sun", "#fff0c8", 1, ((0, 1), (.18, .9), (.4, .35), (1, 0))) + E.radial(f"{sid}-flood", "#fff6d8", 1)
         + E.radial(f"{sid}-spark", "#fff3b0", 1, ((0, 1), (.25, .6), (1, 0)))
         + E.linear(f"{sid}-haze", [(0, HAZE, 0), (.55, HAZE, .5), (.8, HAZE, .25), (1, HAZE, 0)])
         + E.linear(f"{sid}-ground", [(0, "#a06a44", 1), (1, "#4a3020", 1)])
         + E.linear(f"{sid}-fgfade", [(0, "#2a1a14", 0), (1, "#2a1a14", .75)]))
    b = [f'<rect width="1920" height="1080" fill="url(#{sid}-sky)"/>']
    sx, sy = proj(camB, [[70, 3, -140]])[0]
    b.append(E.pool(sx, sy, 1100, 700, f"{sid}-sun", 1) + f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="70" fill="#fff6dc"/>')
    cam = camB
    # far: hills, the transmission line, the substation
    b.append(poly(proj(cam, [[-300, 0, -300], [-120, 22, -300], [0, 12, -300], [140, 26, -300], [400, 8, -300], [400, 0, -300]]), "#b38a86", 2, op=.85))
    towers = [(-110, -170), (-70, -120), (-42, -86), (-26, -60)]
    for (x, z) in towers:
        for dx in (-3, 3):
            b.append(line(proj(cam, [[x + dx, 0, z], [x, 30, z]]), 2, "#6a5a66"))
        for yy in (22, 28):
            b.append(line(proj(cam, [[x - 7, yy, z], [x + 7, yy, z]]), 2, "#6a5a66"))
    for yy in (21.5, 27.5):
        for side in (-7, 7):
            P = []
            for (xa, za), (xb, zb) in zip(towers, towers[1:] + [(-16, -40)]):
                for k in range(9):
                    u = k / 8
                    P.append([xa + side + (xb - xa) * u, yy - 4 * m_sin(u), za + (zb - za) * u])
            b.append(line(proj(cam, P), 1.2, "#5a4a56", .8))
    for i in range(5):
        x = -34 + i * 4.2
        b.append(box(cam, x, x + 2.6, 0, 3.4, -44, -41, "#8a8a8a", 1.6))
    b.append(f'<rect width="1920" height="1080" fill="url(#{sid}-haze)" opacity=".8"/>')
    # Hall 1 (finished) and its generator yard
    b.append(box(cam, -30, 0, 0, 13, -64, -30, "#b9bcc4", 2.4, light={"front": .78, "right": .62, "top": .95}))
    for k in range(1, 15):
        b.append(line(proj(cam, [[-30 + k * 2, 0, -29.99], [-30 + k * 2, 13, -29.99]]), 1, op=.25))
    b.append(face(cam, [[-28, 9.6, -29.98], [-2, 9.6, -29.98], [-2, 11.2, -29.98], [-28, 11.2, -29.98]], "#6f7880", 1.6))
    for k in range(11):
        x = -28 + k * 2.5
        b.append(box(cam, x, x + 2, 13, 14.6, -40, -32, "#8e959c", 1.4))
    for k in range(9):
        x = -28 + k * 3.1
        b.append(box(cam, x, x + 2.6, 0, 2.9, -26, -19, "#cfc9ba", 1.6, light={"front": .8}))
        b.append(line(proj(cam, [[x + 2.2, 2.9, -20.5], [x + 2.2, 4.8, -20.5]]), 3, "#4a4a4a"))
    b.append(f'<rect width="1920" height="1080" fill="url(#{sid}-haze)" opacity=".35"/>')
    # cranes (silhouetted lattice against the sun)
    chiller = lambda hx, hz: box(cam, hx - 2, hx + 2, 20, 22.4, hz - 1.4, hz + 1.4, "#9aa3aa", 1.8)
    b.append(_crane(cam, -14, -50, 36, -.25, 40))
    b.append(_crane(cam, 34, -34, 40, 2.8, 44, (chiller, 22.4)))
    b.append(_crane(cam, 30, -30, 30, .35, 34))
    # Hall 2: bare steel, backlit; ironworkers; sparks
    X0, X1, Z0, Z1, HH = 6, 70, -12, -40, 16
    STEEL = "#2e3644"
    for z in (Z1, -33, -26, -19):
        for x in range(X0, X1 + 1, 6):
            b.append(line(proj(cam, [[x, 0, z], [x, HH, z]]), 2.0, STEEL, .75))
        for y in (5.5, 11, HH):
            b.append(line(proj(cam, [[X0, y, z], [X1, y, z]]), 2.0, STEEL, .75))
    for x in range(X0, X1 + 1, 6):
        for y in (5.5, 11, HH):
            b.append(line(proj(cam, [[x, y, Z0], [x, y, Z1]]), 1.8, STEEL, .8))
    b.append(face(cam, [[X0, 5.5, Z0], [X1, 5.5, Z0], [X1, 5.5, Z1], [X0, 5.5, Z1]], "#6a6460", 1.4, op=.55))
    b.append(box(cam, X0, X0 + 14, 0, HH, Z1, Z0, "#a7adb6", 2.4, light={"front": .7, "right": .55, "left": .55}))
    for k in range(1, 7):
        b.append(line(proj(cam, [[X0 + k * 2, 0, Z0 + .01], [X0 + k * 2, HH, Z0 + .01]]), 1, op=.3))
    b.append(face(cam, [[X0 + .6, 12.0, Z0 + .02], [X0 + 13.4, 12.0, Z0 + .02], [X0 + 13.4, 14.2, Z0 + .02], [X0 + .6, 14.2, Z0 + .02]], "#5f6872", 1.6))
    for k in range(18):
        b.append(line(proj(cam, [[X0 + .6, 12.1 + k * .12, Z0 + .03], [X0 + 13.4, 12.1 + k * .12, Z0 + .03]]), .8, "#9aa3ad", .7))
    b.append(face(cam, [[X0 + 5, 0, Z0 + .02], [X0 + 9, 0, Z0 + .02], [X0 + 9, 4.5, Z0 + .02], [X0 + 5, 4.5, Z0 + .02]], "#ffd89a", 2))
    for x in range(X0 + 14, X1 + 1, 6):
        b.append(line(proj(cam, [[x, 0, Z0], [x, HH, Z0]]), 5.0, STEEL))
        b.append(line(proj(cam, [[x + .25, 0, Z0], [x + .25, HH, Z0]]), 1.4, "#ffc98a", .8))    # sun rim on the columns
    for y in (5.5, 11, HH):
        b.append(line(proj(cam, [[X0 + 14, y, Z0], [X1, y, Z0]]), 4.4, STEEL))
    for x in range(X0 + 14, X1, 6):
        b.append(line(proj(cam, [[x, 0, Z0], [x + 6, 5.5, Z0]]), 1.6, STEEL))
        b.append(line(proj(cam, [[x + 6, 5.5, Z0], [x, 11, Z0]]), 1.6, STEEL))
    for p in ([23, HH + .05, -12], [35, 11.05, -12], [41.5, HH + .05, -12], [47, 5.55, -12], [29, 5.55, -16], [53, 11.05, -12], [59, HH + .05, -12]):
        b.append(_worker(cam, p, k=.55))
    for p in ([35.3, 11.6, -12], [59.4, 16.6, -12], [47.5, 6.0, -12]):
        x, y = proj(cam, [p])[0]
        b.append(E.pool(x, y, 46, 46, f"{sid}-spark", 1) + "".join(
            f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x + 26 * math.cos(a):.0f}" y2="{y + 26 * math.sin(a) + 10:.0f}" stroke="#fff3b0" stroke-width="1.6"/>'
            for a in (.3, 1.1, 1.9, 2.6, 3.6)))
    for (x, z) in ((2, -9), (74, -12)):
        b.append(line(proj(cam, [[x, 0, z], [x, 18, z]]), 3, "#3a3a3a"))
        fx, fy = proj(cam, [[x, 18, z]])[0]
        b.append(f'<rect x="{fx - 12:.0f}" y="{fy - 7:.0f}" width="24" height="10" fill="#fff6d8" stroke="{INK}" stroke-width="2"/>' + E.pool(fx, fy, 150, 100, f"{sid}-flood", .9))
    # ground: graded earth, a haul road, the flatbed of crated servers at the gate
    b.append(face(cam, [[-300, 0, 33], [300, 0, 33], [300, 0, -12], [-300, 0, -12]], f"url(#{sid}-ground)", 0))
    b.append(face(cam, [[-60, .01, -3], [90, .01, -6], [90, .01, -1.5], [-60, .01, 1.5]], "#8a6a52", 0))
    x, z = 14.0, 2.0
    b.append(box(cam, x, x + 11, .9, 1.4, z - 1.3, z + 1.3, "#2f3238", 1.8))
    b.append(box(cam, x + 11, x + 13.5, .9, 3.6, z - 1.3, z + 1.3, "#2a6a8a", 2))
    for k in range(4):
        b.append(box(cam, x + .4 + k * 2.6, x + 2.6 + k * 2.6, 1.4, 3.6, z - 1.1, z + 1.1, "#d8b27a", 1.8))
        b.append(on_plane(cam, [x + .6 + k * 2.6, 3.3, z + 1.11], [1, 0, 0], [0, -1, 0], 1.8, 1.6,
                          text(90, 50, "AI SERVERS", 24, INK, 800, anchor="middle") + text(90, 84, "FRAGILE ↑", 19, "#b0281f", 800, anchor="middle")
                          + text(90, 126, "8 × GPU", 30, INK, 800, "Fraunces", "middle"), 180, 160))
    # foreground (drawn flat, close to the lens): the duct bank Ines is wiring, conduit stubs, a cable drum, the berm
    fg = (f'<path d="M0 760 C 300 740 640 770 980 830 C 1180 866 1400 930 1560 1080 L0 1080 Z" fill="#6a4630" stroke="{INK}" stroke-width="4"/>'
          f'<path d="M0 760 C 300 740 640 770 980 830 C 1180 866 1400 930 1560 1080 L0 1080 Z" fill="url(#{sid}-fgfade)"/>'
          + "".join(f'<path d="M{700 + k * 34} 1080 L{712 + k * 34} 905 Q{716 + k * 34} 890 {730 + k * 34} 890 L{742 + k * 34} 890" '
                    f'fill="none" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M{700 + k * 34} 1080 L{712 + k * 34} 905 Q{716 + k * 34} 890 {730 + k * 34} 890 L{742 + k * 34} 890" '
                    f'fill="none" stroke="{"#3a6ea8" if k == 2 else "#e8752a"}" stroke-width="15" stroke-linecap="round"/>' for k in range(6))
          + f'<rect x="680" y="930" width="240" height="160" fill="#8a8c88" stroke="{INK}" stroke-width="4"/><rect x="680" y="930" width="240" height="26" fill="#a9aba6" stroke="{INK}" stroke-width="3"/>'
          + f'<g transform="translate(1120,1010) scale(1.15)"><ellipse cx="0" cy="-120" rx="70" ry="130" fill="#8a5a2e" stroke="{INK}" stroke-width="4"/>'
          f'<rect x="0" y="-250" width="120" height="260" fill="#222" stroke="{INK}" stroke-width="4"/><ellipse cx="120" cy="-120" rx="70" ry="130" fill="#b07a40" stroke="{INK}" stroke-width="4"/>'
          f'<circle cx="120" cy="-120" r="20" fill="#5a3a22" stroke="{INK}" stroke-width="3"/><text x="122" y="-30" font-family="Inter" font-weight="800" font-size="18" text-anchor="middle" fill="{INK}">HV CABLE</text>'
          f'<path d="M60 -10 C 20 40 -140 70 -330 -60" stroke="{INK}" stroke-width="16" fill="none"/><path d="M60 -10 C 20 40 -140 70 -330 -60" stroke="#2a2a2a" stroke-width="10" fill="none"/></g>'
          + f'<path d="M0 1080 L0 1000 C 120 990 260 1010 380 1080 Z" fill="#3a2618" opacity=".9"/>')
    host = f"#{sid}-pm"
    js = [C.cast().add_js("sf5a", "ines26", "pose/standing/walking-1", host=host, x=430, y=1290, height=1030, zoom=1.6, facing="right", z=2,
                          faces=[[t0, "Serious"]], tilts=[[t0, t1, -6]], nods=[[t0 + 2.2, 1.0, 3]],
                          blinks=__import__("kit.peeps", fromlist=["blinks"]).blinks(52, t0, t1),
                          light={"side": 1, "rim": .95, "tint": "#ffb46a", "tintA": .18, "shade": "#2a2440", "shadow": .5}, shadow=False),
          drift(f"#{sid}-bg", t0, -14, 0, 1.0, 1.02), drift(f"#{sid}-pm", t0, -36, 0, 1.0, 1.04), drift(f"#{sid}-fg", t0, -44, 0, 1.0, 1.045)]
    html = (layer(sid, "bg", svg(f"<defs>{d}</defs>{''.join(b)}"))
            + layer(sid, "fg", svg(f"<defs>{d}</defs>{fg}"))
            + layer(sid, "pm", "")
            + layer(sid, "gr", E.grain_overlay(sid, .5))
            + etag(sid, "Illustrative scene · an AI campus under construction · 2026"))
    return html, "\n".join(js)


def m_sin(u: float) -> float:
    return math.sin(math.pi * u)


# ═══ 6 · inside an AI accelerator: Three.js exploded package with callouts ═══════════════════════════════════════════
CHIP_LABELS = [  # (id, anchor [x, y, z] in package units, title, line, side)
    ("lid", [1.6, 4.25, -.9], "Heat spreader", "a metal lid that carries the heat away", "R"),
    ("die", [-.9, 1.62, .3], "Two compute dies", "the processors: where the model's arithmetic runs", "L"),
    ("hbm", [2.6, 1.72, .5], "High-bandwidth memory", "stacked DRAM chips beside the processors", "R"),
    ("int", [-.4, 1.0, 2.0], "Silicon interposer", "thousands of fine wires between dies and memory", "L"),
    ("sub", [3.4, .28, 2.3], "Package substrate", "connects the chip to the circuit board", "R"),
]


def frame_chip(sid: str, t0: float) -> tuple[str, str]:
    """6 · a detailed AI processor visualisation (Three.js, CPU WebGL): a generic modern accelerator package pulled
    apart in layers under studio light — substrate with capacitors, silicon interposer, two compute dies, eight
    stacked-memory (HBM) towers, the heat spreader lifted off — with editorial callouts that track the parts as the
    camera turns. Generic architecture, no specific product."""
    import json
    t1 = t0 + FRAME_LEN
    labels = "".join(
        f'<div class="cl" id="{sid}-l-{i}" style="{"right" if side == "R" else "left"}:0"><b>{title}</b><span>{sub}</span></div>'
        for i, (_, _a, title, sub, side) in enumerate(CHIP_LABELS))
    html = (f'<div class="full" style="background:radial-gradient(ellipse 80% 70% at 50% 45%,#1d2433 0%,#0b0e15 70%,#06070b 100%)"></div>'
            f'<canvas id="{sid}-gl" class="full" width="1920" height="1080"></canvas>'
            f'<svg class="full" id="{sid}-ln" viewBox="0 0 1920 1080"></svg>{labels}'
            + layer(sid, "gr", E.grain_overlay(sid, .35).replace(f"url(#{sid}-grain)", f"url(#{sid}-grain)"))
            + f'<svg width="0" height="0" style="position:absolute"><defs>{E.defs_common(sid)}</defs></svg>'
            + f'<div class="etag" id="{sid}-tag" style="left:56px;top:44px"><b style="background:{C.TEAL}">EXPLAINER</b><span>Inside an AI accelerator · generic design, not a specific product</span></div>')
    js = f"""(() => {{
  const T0 = {t0}, LEN = {FRAME_LEN}, LBL = {json.dumps(CHIP_LABELS)};
  const cv = document.getElementById('{sid}-gl'), zoom = (document.documentElement.clientWidth || 1920) / 1920;
  const R = new THREE.WebGLRenderer({{ canvas: cv, antialias: true, preserveDrawingBuffer: true, alpha: true }});
  R.setPixelRatio(1); R.setSize(1920 * zoom, 1080 * zoom, false); cv.style.width = '1920px'; cv.style.height = '1080px';
  R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.1;
  R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  const S = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(R), es = new THREE.Scene();
  es.add(new THREE.Mesh(new THREE.BoxGeometry(40, 40, 40), new THREE.MeshBasicMaterial({{ color: 0x0c0f16, side: THREE.BackSide }})));
  [[0xfff3e0, -10, 14, 8, 22, 9], [0x8fb8ff, 14, 6, -4, 8, 16], [0xffc78a, 0, -12, 10, 20, 4], [0xffffff, 4, 16, -10, 14, 8], [0xe8eeff, 0, 20, 0, 18, 18]].forEach(([c, x, y, z, w, h]) => {{
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({{ color: c, side: THREE.DoubleSide }})); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m); }});
  S.environment = pm.fromScene(es, .03).texture;
  const tex = (w, h, draw) => {{ const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }};
  let sd = 7; const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
  // die: a floorplan of compute blocks around a cache spine, I/O at the edges
  const dieMap = tex(1024, 1400, (g, w, h) => {{ g.fillStyle = '#1b1830'; g.fillRect(0, 0, w, h);
    for (let r = 0; r < 12; r++) for (let c = 0; c < 6; c++) {{ const x = 40 + c * 158, y = 60 + r * 108; if (c === 2 || c === 3) continue;
      g.fillStyle = ['#3b3a74', '#41407e', '#363569'][(r + c) % 3]; g.fillRect(x, y, 140, 92);
      g.fillStyle = 'rgba(255,215,140,.55)'; for (let k = 0; k < 6; k++) g.fillRect(x + 8 + k * 22, y + 8, 14, 30);
      g.fillStyle = 'rgba(120,220,230,.35)'; g.fillRect(x + 8, y + 50, 124, 32); }}
    g.fillStyle = '#5a4a8a'; g.fillRect(360, 60, 300, 1290); g.strokeStyle = 'rgba(255,230,170,.6)'; g.lineWidth = 2;
    for (let y = 70; y < 1350; y += 18) {{ g.beginPath(); g.moveTo(370, y); g.lineTo(650, y); g.stroke(); }}
    g.fillStyle = '#8a7a4a'; g.fillRect(0, 0, w, 34); g.fillRect(0, h - 34, w, 34); g.fillRect(0, 0, 24, h); g.fillRect(w - 24, 0, 24, h); }});
  const subMap = tex(1024, 820, (g, w, h) => {{ g.fillStyle = '#16301f'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(214,170,80,.45)'; g.lineWidth = 2;
    for (let i = 0; i < 220; i++) {{ const x = Math.round(rnd() * 64) * 16, y = Math.round(rnd() * 51) * 16, L = 40 + rnd() * 140; g.beginPath(); g.moveTo(x, y);
      if (rnd() < .5) {{ g.lineTo(x + L, y); g.lineTo(x + L + 20, y + 20); }} else {{ g.lineTo(x, y + L); g.lineTo(x + 20, y + L + 20); }} g.stroke(); }}
    g.fillStyle = 'rgba(230,190,90,.8)'; for (let i = 0; i < 40; i++) g.fillRect(30 + i * 24, h - 26, 12, 12); }});
  const intMap = tex(1024, 720, (g, w, h) => {{ g.fillStyle = '#4a4a5a'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(255,210,150,.35)'; g.lineWidth = 1;
    for (let y = 0; y < h; y += 6) {{ g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }} }});
  const M = {{
    sub: new THREE.MeshStandardMaterial({{ map: subMap, roughness: .55, metalness: .15 }}),
    edge: new THREE.MeshStandardMaterial({{ color: 0x1a2a20, roughness: .6 }}),
    inter: new THREE.MeshPhysicalMaterial({{ map: intMap, roughness: .18, metalness: .55, clearcoat: .6 }}),
    die: new THREE.MeshPhysicalMaterial({{ map: dieMap, roughness: .12, metalness: .35, clearcoat: 1, clearcoatRoughness: .08, iridescence: .6 }}),
    side: new THREE.MeshStandardMaterial({{ color: 0x9a9aa8, roughness: .3, metalness: .7 }}),
    hbm: new THREE.MeshStandardMaterial({{ color: 0x24242c, roughness: .35, metalness: .4 }}),
    hbmLayer: new THREE.MeshStandardMaterial({{ color: 0xb8b8c4, roughness: .25, metalness: .8 }}),
    lid: new THREE.MeshPhysicalMaterial({{ color: 0xe4e7ec, roughness: .38, metalness: .85, clearcoat: .2 }}),
    cap: new THREE.MeshStandardMaterial({{ color: 0xb0865a, roughness: .4, metalness: .3 }}), capEnd: new THREE.MeshStandardMaterial({{ color: 0xe8e8ee, metalness: .9, roughness: .2 }}),
    ball: new THREE.MeshStandardMaterial({{ color: 0xd8dade, metalness: 1, roughness: .25 }}),
  }};
  const G = new THREE.Group(); S.add(G);
  const B = (w, h, d, mat, x, y, z, top) => {{ const ms = top ? [mat.side || M.side, mat.side || M.side, top, mat.side || M.side, mat.side || M.side, mat.side || M.side] : mat;
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), ms); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; G.add(m); return m; }};
  // layers (y): substrate 0..0.24, interposer 0.9.., dies & HBM above it, lid at 2.9 (exploded)
  const sub = B(8.4, .24, 6.4, [M.edge, M.edge, M.sub, M.edge, M.edge, M.edge], 0, .12, 0);
  const balls = new THREE.InstancedMesh(new THREE.SphereGeometry(.07, 10, 8), M.ball, 30 * 22); let n = 0; const o = new THREE.Object3D();
  for (let i = 0; i < 30; i++) for (let j = 0; j < 22; j++) {{ o.position.set(-3.95 + i * .272, -.03, -2.95 + j * .28); o.updateMatrix(); balls.setMatrixAt(n++, o.matrix); }} G.add(balls);
  const caps = new THREE.InstancedMesh(new THREE.BoxGeometry(.2, .1, .11), M.cap, 160); n = 0;
  for (let i = 0; i < 28; i++) for (const zz of [-3.0, -2.78, 2.78, 3.0]) {{ o.position.set(-3.65 + i * .27, .29, zz); o.rotation.y = 0; o.updateMatrix(); caps.setMatrixAt(n++, o.matrix); }}
  for (let j = 0; j < 12; j++) for (const xx of [-3.95, 3.95]) {{ o.position.set(xx, .29, -1.9 + j * .34); o.rotation.y = Math.PI / 2; o.updateMatrix(); caps.setMatrixAt(n++, o.matrix); }}
  caps.count = n;
  caps.castShadow = true; G.add(caps);
  const inter = B(5.8, .1, 4.2, [M.side, M.side, M.inter, M.side, M.side, M.side], 0, .95, 0);
  // micro-bumps between interposer and substrate, shown as a ghosted lattice of pins
  const pins = new THREE.InstancedMesh(new THREE.CylinderGeometry(.018, .018, .66, 5), M.ball, 24 * 16); n = 0;
  for (let i = 0; i < 24; i++) for (let j = 0; j < 16; j++) {{ o.position.set(-2.7 + i * .235, .57, -1.95 + j * .26); o.rotation.set(0, 0, 0); o.updateMatrix(); pins.setMatrixAt(n++, o.matrix); }} G.add(pins);
  for (const dx of [-.86, .86]) B(1.6, .09, 2.75, [M.side, M.side, M.die, M.side, M.side, M.side], dx, 1.55, 0);
  for (const sx of [-1, 1]) for (let k = 0; k < 4; k++) {{          // 8 HBM stacks: 8 dies + base each, visible on the edge
    const x = sx * 2.25, z = -1.5 + k * 1.0, st = new THREE.Group(); st.position.set(x, 1.0, z); G.add(st);
    for (let l = 0; l < 9; l++) {{ const m = new THREE.Mesh(new THREE.BoxGeometry(.78, .055, .86), l % 2 ? M.hbmLayer : M.hbm); m.position.y = .03 + l * .075; m.castShadow = true; st.add(m); }}
    const cap = new THREE.Mesh(new THREE.BoxGeometry(.8, .06, .88), M.hbm); cap.position.y = .7; st.add(cap); }}
  const lid = B(6.6, .22, 4.8, M.lid, 0, 4.15, 0);
  const rim = B(6.6, .5, .22, M.lid, 0, 3.9, 2.29); const rim2 = B(6.6, .5, .22, M.lid, 0, 3.9, -2.29);
  const rim3 = B(.22, .5, 4.8, M.lid, 3.19, 3.9, 0); const rim4 = B(.22, .5, 4.8, M.lid, -3.19, 3.9, 0);
  const lidG = [lid, rim, rim2, rim3, rim4];
  // light: a warm key, a cool rim, a soft fill, a floor that catches the shadow
  const key = new THREE.DirectionalLight(0xfff0dc, 2.6); key.position.set(-6, 12, 7); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, {{ left: -7, right: 7, top: 7, bottom: -7 }}); S.add(key);
  const rimL = new THREE.DirectionalLight(0x8fb4ff, 2.2); rimL.position.set(8, 5, -8); S.add(rimL);
  S.add(new THREE.HemisphereLight(0xb8c4ff, 0x1a1410, .45));
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.ShadowMaterial({{ opacity: .45 }})); floor.rotation.x = -Math.PI / 2; floor.position.y = -.12; floor.receiveShadow = true; S.add(floor);
  const cam = new THREE.PerspectiveCamera(30, 16 / 9, .1, 200);
  const lines = document.getElementById('{sid}-ln'), els = LBL.map((_, i) => document.getElementById('{sid}-l-' + i));
  function draw(t) {{ const u = Math.max(0, Math.min(1, (t - T0) / LEN)), e = u * u * (3 - 2 * u);
    const a = -.62 + .22 * e, r = 19.5 - 1.2 * e;
    cam.position.set(Math.sin(a) * r, 12.5 - .6 * e, Math.cos(a) * r); cam.lookAt(.3, 1.7, 0); cam.updateMatrixWorld();
    const lift = .35 * Math.min(1, u * 1.6); lidG.forEach(m => m.position.y = (m === lid ? 4.15 : 3.9) + lift);
    R.render(S, cam);
    // callouts: an anchor dot on the part, a leader to a fixed label column (labels never leave the safe area)
    let svgs = ''; const colY = {{ L: [300, 520, 740], R: [260, 470, 680] }}, used = {{ L: 0, R: 0 }};
    LBL.forEach((L, i) => {{ const p = new THREE.Vector3(...L[1]).applyMatrix4(G.matrixWorld); if (L[0] === 'lid') p.y += lift; p.project(cam);
      const x = (p.x + 1) / 2 * 1920, y = (1 - p.y) / 2 * 1080, side = L[4], ly = colY[side][used[side]++], lx = side === 'L' ? 470 : 1450;
      const el = els[i]; el.style.top = (ly - 44) + 'px'; el.style[side === 'L' ? 'left' : 'right'] = '70px';
      const show = Math.max(0, Math.min(1, (t - T0 - .25 - i * .22) / .45)); el.style.opacity = show;
      svgs += `<g opacity="${{show}}"><polyline points="${{lx}},${{ly}} ${{side === 'L' ? lx + 40 : lx - 40}},${{ly}} ${{x}},${{y}}" fill="none" stroke="#f3e6c8" stroke-width="2.4"/>` +
              `<circle cx="${{x}}" cy="${{y}}" r="9" fill="#0b0e15" stroke="#f3c96a" stroke-width="3.5"/><circle cx="${{x}}" cy="${{y}}" r="3.5" fill="#f3c96a"/></g>`; }});
    lines.innerHTML = svgs; }}
  const P = {{ t: T0 }}; tl.fromTo(P, {{ t: T0 }}, {{ t: T0 + LEN, duration: LEN, ease: 'none', immediateRender: true, onUpdate: () => draw(P.t) }}, T0);
  draw(T0);
  if (window.__elReady) window.__elReady('chip'); else (window.__elPending = window.__elPending || []).push('chip');
}})();"""
    return html, js


CSS += """
.cl{position:absolute;width:400px;padding:16px 22px;background:rgba(10,13,20,.82);border-left:5px solid #f3c96a;border-radius:6px;color:#f6efe0;box-shadow:0 8px 24px rgba(0,0,0,.45)}
.cl b{display:block;font:800 34px Fraunces;line-height:1.1}.cl span{display:block;font:500 22px Inter;color:#cfc8b8;margin-top:6px;line-height:1.3}
"""

GATES.append("chip")
