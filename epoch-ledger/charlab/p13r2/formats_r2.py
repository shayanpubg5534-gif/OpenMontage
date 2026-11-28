"""P13R2 formats (STANDARD §3C: the narrated beat communicated through action and objects). The P13R and P13 formats are
unchanged and reused; these two replace P13R's insert and journey map.

  signing_insert  the agreement on their kitchen table, from above: on "signs a mortgage" the pen writes the whole
                  signature (the hand out of frame, a cut on action from his lean, as approved in P13); on "first home"
                  the camera finds the photograph of their house clipped to it; on "the monthly payment" it returns to
                  the one budget bar; on "lender" it pushes into the photograph, whose house becomes the gold house on
                  the map (a match on the object)
  pool_map_r2     P13R's journey map, opening on their gold house (where the photograph left us) and following it to
                  their lender; on "sells it on" their gold loan folder is carried from the lender along the thread
                  into the pool, the camera pulling back with it, and lands as their tile among the others
"""
from __future__ import annotations

import base64
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "p13"), str(HERE.parent / "p12")]
import formats as F  # noqa: E402  (P13)
from visuals import E, GOLD, INK, MUTED, RED, Scene  # noqa: E402  (P12)

NAVY = F.NAVY


def _cam(sel, keys):
    """an HTML 'camera' over 1920×1080 layers: keys [(t, scale, cx, cy)] bring (cx, cy) to the frame centre"""
    (t0, z, x, y) = keys[0]
    js = [f"gsap.set({sel},{{transformOrigin:'0 0',x:{960 - x * z:.1f},y:{540 - y * z:.1f},scale:{z}}});"]
    for (ta, za, xa, ya), (tb, zb, xb, yb) in zip(keys, keys[1:]):
        if (za, xa, ya) == (zb, xb, yb): continue
        js.append(f"tl.fromTo({sel},{{x:{960 - xa * za:.1f},y:{540 - ya * za:.1f},scale:{za}}},{{x:{960 - xb * zb:.1f},y:{540 - yb * zb:.1f},scale:{zb},"
                  f"duration:{tb - ta:.3f},ease:'sine.inOut',immediateRender:false}},{ta:.3f});")
    return "".join(js)


def signing_insert(sid, t0, dur, *, sign_t, t_home, t_pay, t_bar, t_left, t_rise, photo_png, video):
    uri = "data:image/png;base64," + base64.b64encode(Path(photo_png).read_bytes()).decode()
    px, py = 560, 150                                           # the agreement's top-left on the table
    sig = (f'<svg width="680" height="120" style="position:absolute;left:60px;top:150px;overflow:visible"><path id="{sid}s" d="M10 80 C40 15 70 15 60 70 C55 95 95 35 110 45 C125 55 120 75 140 60 '
           f'C165 40 175 25 185 65 C190 85 215 35 240 50 C260 60 270 67 300 45 C330 30 350 70 380 55" fill="none" stroke="#1f3a6b" stroke-width="6" stroke-linecap="round"/></svg>')
    bar = (f'<div style="position:absolute;left:60px;right:60px;top:400px">'
           f'<div style="font:800 46px Inter,sans-serif;color:{INK};margin-bottom:14px">Income</div>'
           f'<div style="position:relative;height:110px;border:5px solid {INK};border-radius:8px;background:#efe6d3">'
           f'<div id="{sid}b" style="position:absolute;left:0;top:0;bottom:0;width:90%;background:#5b6b7d;transform:scaleX(0);transform-origin:0 50%"></div>'
           f'<div id="{sid}bl" style="position:absolute;left:28px;top:26px;font:800 44px Inter,sans-serif;color:#f6eedf;opacity:0">Monthly payment</div>'
           f'<div id="{sid}l" style="position:absolute;left:90%;right:-10px;top:-14px;bottom:-14px;border:6px solid {RED};border-radius:6px;opacity:0"></div></div>'
           f'<div id="{sid}lt" style="text-align:right;font:900 46px Inter,sans-serif;color:{RED};margin-top:14px;opacity:0">little left</div></div>')
    paper = (f'<div class="vdoc" style="left:{px}px;top:{py}px;width:800px;height:780px;padding:46px 60px">'
             f'<div class="vh" style="font-size:44px">MORTGAGE AGREEMENT</div><div style="height:3px;background:{INK};margin:12px 0 0"></div>'
             f'<div class="f" style="position:absolute;left:60px;top:128px">Signature</div>'
             f'<div style="position:absolute;left:60px;top:262px;width:420px;height:3px;background:{INK}"></div>{sig}{bar}</div>')
    # the photograph of their house, clipped to the agreement's top-right corner (in the room's world, not a card)
    photo = (f'<div style="position:absolute;left:1210px;top:96px;width:330px;height:380px;background:#f4efe4;box-shadow:0 12px 26px rgba(20,10,4,.45);'
             f'transform:rotate(7deg);padding:16px 16px 0;box-sizing:border-box">'
             f'<div style="width:298px;height:290px;background:url({uri}) center/cover;filter:saturate(.9) sepia(.15)"></div>'
             f'<div style="font:italic 600 34px Georgia,serif;color:#3a2c22;text-align:center;margin-top:16px">our home</div></div>'
             f'<svg width="60" height="120" style="position:absolute;left:1286px;top:66px;transform:rotate(7deg)"><path d="M18 8 L18 92 Q18 108 32 108 Q46 108 46 92 L46 22 Q46 12 38 12 Q30 12 30 22 L30 84" '
             f'fill="none" stroke="#8c939c" stroke-width="6" stroke-linecap="round"/></svg>')
    pen = (f'<svg id="{sid}p" width="1920" height="1080" style="position:absolute;inset:0;opacity:0;pointer-events:none;overflow:visible"><g id="{sid}pg">'
           f'<path d="M0 0 L16 -12 L820 560 L800 580 Z" fill="#2b2b33"/><path d="M0 0 L16 -12 L44 8 L28 26 Z" fill="#c9a25a"/></g></svg>')
    layer = f'<div id="{sid}w" style="position:absolute;left:0;top:0;width:1920px;height:1080px">{paper}{photo}{pen}</div>'
    # camera: the signature (close) → on "first home" the photograph → on "the monthly payment" the bar → on "lender" into the photo
    hx, hy = 1375, 250
    keys = [(t0, 1.3, 900, 350), (t_home - .05, 1.3, 900, 350), (t_home + .9, 1.25, 1150, 330), (t_pay - .05, 1.25, 1150, 330),
            (t_pay + .85, 1.05, 960, 600), (t_rise, 1.05, 960, 600), (t0 + dur, 3.0, hx, hy)]
    js = [_cam(f"['#{sid}w','#{video}']", keys),
          f"(function(){{const p=document.getElementById('{sid}s'),pg=document.getElementById('{sid}pg'),n=p.getTotalLength(),st={{u:0}};"
          f"gsap.set(p,{{strokeDasharray:n,strokeDashoffset:n}});"
          f"const put=()=>{{const q=p.getPointAtLength(st.u*n),m=p.getScreenCTM(),r=document.getElementById('{sid}p').getScreenCTM().inverse().multiply(m);"
          f"pg.setAttribute('transform','translate('+(r.a*q.x+r.c*q.y+r.e)+' '+(r.b*q.x+r.d*q.y+r.f)+')');p.style.strokeDashoffset=n*(1-st.u);}};"
          f"tl.fromTo('#{sid}p',{{opacity:0}},{{opacity:1,duration:.1,immediateRender:false}},{t0:.2f});"
          f"tl.fromTo(st,{{u:0}},{{u:1,duration:1.15,ease:'none',onUpdate:put,immediateRender:false}},{sign_t:.2f});"
          f"tl.to('#{sid}p',{{opacity:0,duration:.35}},{sign_t + 1.35:.2f});put();}})();",
          f"tl.fromTo('#{sid}b',{{scaleX:0}},{{scaleX:1,duration:.7,ease:'power2.out',immediateRender:false}},{t_bar:.2f});",
          f"tl.fromTo('#{sid}bl',{{opacity:0}},{{opacity:1,duration:.3,immediateRender:false}},{t_bar + .4:.2f});",
          f"tl.fromTo(['#{sid}l','#{sid}lt'],{{opacity:0}},{{opacity:1,duration:.3,immediateRender:false}},{t_left:.2f});"]
    return Scene(sid, t0, dur, layer, js="".join(js))


def pool_map_r2(sid, t0, dur, *, t_keep, t_sells, t_bundled, t_thousands, t_out):
    blocks, lenders, houses, (fx, fy), roads = F._town(sid)
    pool = (1610, 540); l0, l1 = lenders
    hs = "".join(F._house_svg(x, y, 34, i) for i, (x, y, *_r) in enumerate(houses))
    orig = [f'<path class="{sid}o" d="M{x:.0f} {y:.0f} L{(l0 if bi in (0, 1) else l1)[0]} {(l0 if bi in (0, 1) else l1)[1]}" stroke="{MUTED}" stroke-width="1.8" opacity=".6" fill="none"/>'
            for (x, y, bi, _rq, rv) in houses if rv < .6]
    sale_other = f'<path class="{sid}s1" d="M{l1[0]} {l1[1] + 44} C{l1[0] + 200} {l1[1] - 40}, {pool[0] - 300} {pool[1] + 20}, {pool[0] - 150} {pool[1] + 20}" stroke="{NAVY}" stroke-width="10" stroke-linecap="round" fill="none"/>'
    to_lender = f'<path class="{sid}g1" d="M{fx:.0f} {fy:.0f} L{l0[0]} {l0[1] + 44}" stroke="{GOLD}" stroke-width="8" stroke-linecap="round" fill="none"/>'
    end = (pool[0] - 4 + 11, pool[1] + 10 + 8)                      # their tile's centre in the pool
    to_pool = (f'<path id="{sid}g2" class="{sid}g2" d="M{l0[0]} {l0[1] + 44} C{l0[0] + 260} {l0[1] + 300}, {pool[0] - 300} {pool[1] + 8}, {end[0]} {end[1]}" '
               f'stroke="{GOLD}" stroke-width="8" stroke-linecap="round" fill="none"/>')
    lend = "".join(f'<g><rect x="{x - 62}" y="{y - 44}" width="124" height="88" rx="6" fill="{NAVY}" stroke="{INK}" stroke-width="3"/>'
                   + "".join(f'<rect x="{x - 46 + k * 26}" y="{y - 26}" width="12" height="52" fill="#d9cfbd"/>' for k in range(4)) + "</g>" for x, y in lenders)
    famg = F._house_svg(fx, fy, 52, 0, fill="#f1c45c", roof="#b9862c") + f'<circle cx="{fx:.0f}" cy="{fy - 12:.0f}" r="46" fill="none" stroke="{GOLD}" stroke-width="5"/>'
    tiles = "".join(f'<rect class="{sid}d" x="{pool[0] - 120 + (i % 10) * 24:.0f}" y="{pool[1] - 150 + (i // 10) * 24:.0f}" width="18" height="14" rx="2" fill="#d2ae6c" stroke="{INK}" stroke-width="1.5" opacity="0"/>' for i in range(130))
    poolg = (f'<g id="{sid}P" opacity="0"><rect x="{pool[0] - 150}" y="{pool[1] - 180}" width="300" height="360" rx="18" fill="#efe3c9" stroke="{NAVY}" stroke-width="8"/>{tiles}</g>'
             f'<rect id="{sid}ft" x="{pool[0] - 4}" y="{pool[1] + 10}" width="22" height="16" rx="2" fill="#f1c45c" stroke="{INK}" stroke-width="2" opacity="0"/>')
    # their loan, as an object: a gold folder that waits at the lender, then is carried along the thread into the pool
    folder = (f'<g id="{sid}F" opacity="0"><g id="{sid}Fi"><path d="M-30 -18 L-8 -18 L-2 -24 L30 -24 L30 20 L-30 20 Z" fill="#f1c45c" stroke="{INK}" stroke-width="3"/>'
              f'<rect x="-22" y="-8" width="38" height="6" fill="#b9862c"/><rect x="-22" y="4" width="28" height="5" fill="#b9862c"/></g></g>')
    lab = lambda i, x, y, txt, size=40, anchor="middle", w=800: (f'<text id="{sid}t{i}" x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" font-family="Inter" font-weight="{w}" '
                                                                 f'font-size="{size}" fill="{INK}" stroke="#f5ecd9" stroke-width="10" paint-order="stroke" opacity="0">{E(txt)}</text>')
    labels = (lab(0, fx + 40, fy - 70, "their loan", 34, "start") + lab(1, l0[0], l0[1] - 64, "their lender", 34) +
              lab(2, pool[0], pool[1] + 240, "THE POOL", 54) + lab(3, pool[0], pool[1] + 292, "thousands of loans", 36, w=600))
    svg = (f'<svg width="1920" height="1080" style="position:absolute;inset:0;overflow:visible"><g id="{sid}c">{roads}{"".join(orig)}{sale_other}{hs}'
           f'{to_lender}{to_pool}{famg}{lend}{poolg}{folder}{labels}</g></svg>')
    mid = ((fx + l0[0]) / 2, (fy + l0[1]) / 2)
    t_land = t_sells + 1.8
    cam = F._cam_js(f"#{sid}c", [(t0, 3.0, fx, fy - 12), (t0 + .35, 3.0, fx, fy - 12), (t_keep + .9, 1.7, *mid), (t_sells, 1.7, *mid),
                                 (t_sells + .9, 1.0, 960, 560), (t_out, 1.0, 960, 560), (t0 + dur, 2.2, *pool)], t0)   # the whole route in view while the folder travels
    fade = lambda sel, t, d=.35: f"tl.fromTo('{sel}',{{opacity:0}},{{opacity:1,duration:{d},immediateRender:false}},{t:.2f});"
    carry = (f"(function(){{const p=document.getElementById('{sid}g2'),n=p.getTotalLength(),f=document.getElementById('{sid}F'),st={{u:0}};"
             f"const put=()=>{{const q=p.getPointAtLength(st.u*n);f.setAttribute('transform','translate('+q.x+' '+q.y+') scale('+(1.5-.7*st.u)+')');}};"
             f"gsap.set('#{sid}F',{{attr:{{transform:'translate({l0[0]} {l0[1] - 2})'}}}});"
             f"tl.fromTo(st,{{u:0}},{{u:1,duration:{t_land - t_sells:.2f},ease:'power1.inOut',onUpdate:put,immediateRender:false}},{t_sells:.2f});}})();")
    js = [cam, f"mDrawOn('.{sid}g1',{t_keep:.2f},{{dur:.7}});", fade(f"#{sid}t1", t_keep + .5),
          fade(f"#{sid}F", t_keep + .55, .3), carry,
          f"tl.to('#{sid}t1',{{opacity:0,duration:.3}},{t_bundled - .1:.2f});",
          f"mDrawOn('.{sid}g2',{t_sells:.2f},{{dur:{t_land - t_sells:.2f}}});", fade(f"#{sid}P", t_sells + .5), fade(f"#{sid}t2", t_land + .1),
          f"tl.fromTo('#{sid}ft',{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{t_land - .05:.2f});tl.to('#{sid}F',{{opacity:0,duration:.2}},{t_land:.2f});",
          f"mDrawOn('.{sid}o',{t_bundled:.2f},{{dur:.6,stagger:.01}});mDrawOn('.{sid}s1',{t_bundled + .8:.2f},{{dur:.8}});",
          f"tl.fromTo('.{sid}d',{{opacity:0}},{{opacity:1,duration:.03,stagger:.012,immediateRender:false}},{t_thousands:.2f});", fade(f"#{sid}t3", t_thousands + .1),
          f"tl.to(['#{sid}t2','#{sid}t3'],{{opacity:0,duration:.3}},{t_out:.2f});"]
    return Scene(sid, t0, dur, f'<div class="vpaper"></div><div class="vgrain"></div><div class="vx">{svg}</div>', js="".join(js))
