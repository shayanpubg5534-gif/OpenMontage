"""The vertical trailer Short (1080×1920, 30 fps): timeline, narration, captions, animation pages, assembly.

  python3 trailer.py assets          # derived stills → projects/<slug>/trailer_assets (stamp layers, valley, vertical B2 freeze + engraving)
  python3 trailer.py pages OUT       # OUT/pages/<seg>.html, OUT/jobs.txt (≤150-frame chunks)
  python3 trailer.py still OUT seg f [f …]   # test stills of one segment at trailer frames
  python3 trailer.py audio OUT       # OUT/narration.wav (48 kHz stereo) + OUT/captions.json
  python3 trailer.py assemble OUT    # OUT/trailer.mp4 from OUT/chunks/*.mp4 + narration

Reuses the V2 Director's Cut code and assets read-only (worlds, shot rigs, line recordings, caption pages). Vertical copies
of core.js and shots_d.js are generated here by string replacement; nothing in director_cut_v2 is modified.
Nine of the ten narration lines are the film's own recordings (Kokoro bm_george, speed 0.95); the call to action is new,
generated with the same voice and speed, trimmed like the others. Each 3D segment maps trailer time to film time (MAP).
"""
import json, math, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build  # noqa: E402  (storyboard page builder: vertical CSS, hooks, core_v)
from build import anim, VW, VH  # noqa: E402

FPS = 30
EP = HERE.parent
PROJ = anim.WS.parent
TA = PROJ / "trailer_assets"
SEGS_JSON = json.load(open(EP / "artifacts/narration_timing.json"))["segments"]
SEG = {s["id"]: s for s in SEGS_JSON}
GAIN = 1.3124          # the film's narration mix level relative to the raw line recordings (measured on c01_01)
CTA_TEXT = "Watch the full documentary through the related video link."

# ── narration: [line id, trailer start (s)] ─────────────────────────────────────────────────────────────────────────
LINES = [("c01_01", 0.45), ("c01_02", 7.05), ("c01_03", 8.35), ("c01_05", 13.82), ("c01_06", 21.15), ("c04_16", 23.55),
         ("c07_13", 29.85), ("c07_16", 29.85 + (1062.952 - 1055.566)), ("c10_09", 41.30), ("CTA", 45.50)]
END_F = 1500           # 50.0 s

# ── picture: [name, page, f0, f1 (trailer frames), film-time knots [[tt, t], …] or None, hook JS] ─────────────────
B_OFF = 1055.566 - 29.85   # B2 and the ledger run in the film's own sync with c07_13 / c07_16
SEGMENTS = [
    ("R1", "R1", 0, 210, None, ""),
    ("R3", "R3", 210, 415, None, ""),
    ("A1", "A1", 403, 630, [[403 / 30, 448.0333], [630 / 30, 455.0]],
     "vcam({f:.62, dl:[0,-60,0]}); SHOTS.A1.badges=[[0,'EXPLAINER','A simplified model · a fictional AI campus, 2026']]; document.getElementById('labels').style.visibility='hidden';"),
    ("E", "E", 630, 774, [[630 / 30, 12838 / 30], [774 / 30, 12957 / 30]], "vcam({f:.7, dl:[0,140,0]}); fcardT(21.1);"),
    ("B1", "B1", 774, 894, [[774 / 30, 1046.2], [894 / 30, 1046.2 + 120 / 30]], "vcam({f:.6});"),
    ("B2", "B2", 894, 1110, [[0, B_OFF], [100, 100 + B_OFF]], "vcam({f:.6});"),
    ("BL", "BL", 1110, 1235, [[0, B_OFF], [100, 100 + B_OFF]], "blpath();"),
    ("D", "D", 1235, END_F, [[1235 / 30, 1379.8], [45.6, 1389.5], [END_F / 30, 1393.6]], "vcam({f:.72}); endcardT(45.55);"),
]
XFADE = ("R3", "A1", 12)   # the falling line's glow dissolves into the valley's lights (frames of overlap)
FREEZE_T = 1109 / 30 + B_OFF   # B2's last trailer frame, in film time: the engraving is made from exactly this frame


def captions() -> list:
    """the film's caption pages for the reused lines, placed in trailer time (no caption on the call to action:
    the end card carries it)"""
    P = json.load(open(EP / "artifacts/caption_phrases.json"))
    out = []
    for lid, ts in LINES:
        if lid == "CTA": continue
        s = SEG[lid]; ph = [p for p in P if s["start"] - .02 <= p["words"][0]["start"] <= s["end"]]
        for j, p in enumerate(ph):
            w = p["words"]; a = ts + w[0]["start"] - s["start"]; e = ts + w[-1]["end"] - s["start"]
            nx = ts + ph[j + 1]["words"][0]["start"] - s["start"] if j + 1 < len(ph) else e + .45
            esc = lambda x: x.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            out.append({"i": len(out), "s": round(a, 3), "d": round(min(nx, e + .45) - a, 3), "ms": int(w[0]["start"] * 1000),
                        "w": [[int(x["start"] * 1000), int(x["end"] * 1000), esc(x["word"])] for x in w]})
    return out


# ── shared page JS: trailer captions, film-time map, tt-keyed overlays ──────────────────────────────────────────────
TJS = """
const clp = x => Math.max(0, Math.min(1, x)), smo = x => { x = clp(x); return x * x * (3 - 2 * x); };
window.__post = [];
const capSpring = t => { const k = 120, c = 18, w0 = Math.sqrt(k), z = c / (2 * w0), wd = w0 * Math.sqrt(1 - z * z); return t <= 0 ? 0 : 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t)); };
window.tcaps = tt => { const host = document.getElementById('cap'); const pg = window.TCAPS.find(p => tt >= p.s && tt < p.s + p.d);
  if (!pg) { host.innerHTML = ''; host.dataset.id = ''; return; }
  if (host.dataset.id !== String(pg.i) || !host.firstChild) { host.dataset.id = pg.i; host.innerHTML = `<div class="box"><span class="txt">${pg.w.map(w => `<span class="w">${w[2]}</span>`).join(' ')}</span></div>`; }
  const lt = tt - pg.s, e = capSpring(lt), ms = pg.ms + lt * 1000, box = host.firstChild; box.style.opacity = e; box.style.transform = `translateY(${20 * (1 - e)}px)`;
  box.querySelectorAll('.w').forEach((s, i) => { const w = pg.w[i], act = w[0] <= ms && w[1] > ms, past = w[1] <= ms;
    s.style.color = act ? '#f2c66d' : past ? '#F8FAFC' : '#F8FAFC99'; s.style.textShadow = act ? '0 0 20px #f2c66d66, 0 2px 4px rgba(0,0,0,0.5)' : '0 2px 4px rgba(0,0,0,0.5)'; }); };
// trailer time → film time: monotone cubic through the knots
window.mapT = tt => { const K = window.MAPK; if (!K) return tt; const n = K.length; if (n === 2 || tt <= K[0][0] || tt >= K[n - 1][0]) {
    const a = tt <= K[0][0] ? 0 : tt >= K[n - 1][0] ? n - 2 : 0; const [x0, y0] = K[a], [x1, y1] = K[a + 1]; return y0 + (tt - x0) * (y1 - y0) / (x1 - x0); }
  const d = [], m = []; for (let i = 0; i < n - 1; i++) d.push((K[i + 1][1] - K[i][1]) / (K[i + 1][0] - K[i][0]));
  m.push(d[0]); for (let i = 1; i < n - 1; i++) m.push(d[i - 1] * d[i] <= 0 ? 0 : 2 / (1 / d[i - 1] + 1 / d[i])); m.push(d[n - 2]);
  let i = 0; while (i < n - 2 && tt > K[i + 1][0]) i++; const h = K[i + 1][0] - K[i][0], k = (tt - K[i][0]) / h, k2 = k * k, k3 = k2 * k;
  return (2 * k3 - 3 * k2 + 1) * K[i][1] + (k3 - 2 * k2 + k) * h * m[i] + (-2 * k3 + 3 * k2) * K[i + 1][1] + (k3 - k2) * h * m[i + 1]; };
window.tframe = async tt => { window.__tt = tt; window.CAPS = []; const t = mapT(tt); await window.frame(t); for (const f of window.__post) f(tt, t); tcaps(tt);
  await new Promise(r => requestAnimationFrame(() => r())); return true; };
// E · the forecast card (Revision 2), keyed on trailer time
window.fcardT = (t0) => { const ov = document.createElement('div'); document.body.insertBefore(ov, document.getElementById('badge'));
  __post.push(tt => { document.querySelectorAll('#labels > *').forEach(e => { if (e.textContent.includes('5.5')) e.style.display = 'none'; });
    const a = smo((tt - t0) / .5);
    ov.innerHTML = `<div style="position:absolute;left:50px;width:980px;top:360px;opacity:${a};transform:translateY(${(16 * (1 - a)).toFixed(1)}px);text-align:center;font-family:Inter,system-ui,sans-serif;color:#f3ead8;
      background:radial-gradient(ellipse 60% 62% at 50% 50%,rgba(6,10,24,.78),rgba(6,10,24,.55) 65%,rgba(6,10,24,0) 100%);padding:36px 0 44px">
      <div style="display:inline-block;background:#d4a24c;color:#14110c;font-weight:800;font-size:30px;letter-spacing:3px;padding:6px 16px;border-radius:6px">FORECAST</div>
      <div style="font-weight:800;font-size:128px;line-height:1.05;color:#f2c66d;margin-top:14px;text-shadow:0 0 34px rgba(242,198,109,.35)">$5.5 trillion</div>
      <div style="font-size:38px;line-height:1.3;font-weight:600;margin-top:10px">cumulative capital spending through 2030<br>by seven major US tech companies</div>
      <div style="font-size:33px;line-height:1.35;margin-top:12px;color:#e8e2d4">includes spending beyond AI · <b style="color:#fff">not money already spent</b></div></div>`; }); };
// D · the end card (Revision 2), keyed on trailer time; the film's own title and the badge give way to it
window.endcardT = (t0) => { const ov = document.createElement('div'); ov.id = 'endc'; document.body.appendChild(ov);
  __post.push(tt => { const a = smo((tt - t0) / .8), b = smo((tt - t0 - .35) / .6);
    ov.innerHTML = `<div style="position:absolute;left:0;right:0;top:520px;height:720px;opacity:${a};background:linear-gradient(rgba(12,9,6,0),rgba(12,9,6,.62) 22%,rgba(12,9,6,.62) 78%,rgba(12,9,6,0))"></div>
    <div class="endc" style="top:650px;opacity:${a};transform:translateY(${(12 * (1 - a)).toFixed(1)}px);font-size:74px;letter-spacing:3px;font-weight:700;padding:0 80px;box-sizing:border-box">THE EPOCH LEDGER</div>
    <div class="endc" style="top:790px;opacity:${a};font-size:46px;font-style:italic;padding:0 110px;box-sizing:border-box;line-height:1.25">Is the AI Bubble Bigger Than<br>the Dot-Com Bubble?</div>
    <div class="endc" style="top:975px;opacity:${b};font-family:Inter,system-ui,sans-serif;font-size:46px;font-weight:600;color:#f2c66d">Watch the full documentary</div>
    <div class="endc" style="top:1052px;opacity:${b};font-family:Inter,system-ui,sans-serif;font-size:40px;color:#e8e2d4">through the related video link</div>`;
    const bd = document.getElementById('badge'); if (tt > t0 - .4) bd.style.opacity = (1 - smo((tt - t0 + .4) / .4)).toFixed(3); }); };
// BL · the ledger in vertical: a tall slot holding the vertical B2 freeze; the camera pulls back across the spread to the question;
// the pen glides in and hovers below it, lifted (the page stays blank)
window.blpath = () => { const lg = document.querySelector('.lg'); const sl = lg.querySelector('#slotE').parentNode;
  Object.assign(sl.style, { left: '255px', top: '110px', width: '270px', height: '480px' }); sl.querySelectorAll('img').forEach(i => { i.style.width = '270px'; i.style.height = '480px'; });
  lg.querySelector('#engcap').style.top = '602px';
  ['ovF', 'ovE'].forEach(id => { const e = lg.querySelector('#' + id); e.style.width = VW + 'px'; e.style.height = VH + 'px'; e.style.backgroundSize = VW + 'px ' + VH + 'px'; });
  const K = [[1062.7, 570, 410, 4.0, 0], [1063.3, 570, 410, 4.0, 0], [1064.45, 960, 560, .62, 18], [1065.35, 1215, 450, 1.12, 26], [1066.9, 1226, 455, 1.16, 26]];
  const HOLD = new Set([0, 1, K.length - 1]);
  const camK = t => { const n = K.length; let i = 0; while (i < n - 2 && t > K[i + 1][0]) i++; const a = K[i], b = K[i + 1], h = b[0] - a[0], k = clp((t - a[0]) / h);
    const tan = (j, c) => { if (HOLD.has(j)) return 0; const p = K[j - 1], q = K[j + 1], f = v => c === 3 ? Math.log(v) : v; return (f(q[c]) - f(p[c])) / (q[0] - p[0]); };
    const o = []; for (let c = 1; c <= 4; c++) { const f = v => c === 3 ? Math.log(v) : v; const k2 = k * k, k3 = k2 * k;
      const v = (2 * k3 - 3 * k2 + 1) * f(a[c]) + (k3 - 2 * k2 + k) * tan(i, c) * h + (-2 * k3 + 3 * k2) * f(b[c]) + (k3 - k2) * tan(i + 1, c) * h; o.push(c === 3 ? Math.exp(v) : v); }
    return o; };
  const D = SHOTS.BL, up = D.update; D.update = (w, r, t) => { up(w, r, t); const [fx, fy, s, rx] = camK(t);
    const a = rx * Math.PI / 180, yC = 540 * 2200 / (2200 * Math.cos(a) + 540 * Math.sin(a)); const X = -s * (fx - 960), Y = yC - s * fy;
    r.cam.style.transform = `rotateX(${rx.toFixed(3)}deg) translate(${X.toFixed(2)}px,${Y.toFixed(2)}px) scale(${s.toFixed(4)})`;
    const g = smo((t - 1065.25) / .8), bx = 1500 + (1190 - 1500) * g, by = 900 + (600 - 900) * g + 4 * Math.sin((t - 1065) * 3.4) * g, L = .65 + .2 * (1 - g);
    r.pen.style.transform = `translate(${bx.toFixed(2)}px,${(by - 22 * L).toFixed(2)}px)`; r.nibg.setAttribute('transform', `rotate(${(34 + 4 * L).toFixed(2)}) scale(${(1.1 + .06 * L).toFixed(3)})`);
    r.pen.style.filter = `drop-shadow(${(10 + 26 * L).toFixed(1)}px ${(12 + 30 * L).toFixed(1)}px ${(5 + 10 * L).toFixed(1)}px rgba(20,10,0,${(.5 - .2 * L).toFixed(2)}))`;
    r.pen.style.opacity = smo((t - 1065.25) / .45).toFixed(3); }; };
"""


def core_v_paths(out: Path) -> dict:
    (out / "core_v.js").write_text(build.core_v())
    s = (AN / "shots_d.js").read_text()
    rep = [("const PG = { cx: 960, cy: 470, w: 1300 };", "const PG = { cx: 540, cy: 800, w: 1000 };"),
           ("const SK = [[TH, PG.cx, PG.cy, PG.w, 0, 0, 0, 0], [1383.4, 650, 600, 1120, .42, -.1, -.1, .9], [1386.0, 720, 520, 980, .34, -.06, -.05, .8], [1388.0, 780, 430, 760, .26, -.1, 0, .7]];",
            "const SK = [[TH, PG.cx, PG.cy, PG.w, 0, 0, 0, 0], [1383.4, 470, 860, 900, .42, -.1, -.1, .9], [1386.0, 520, 720, 800, .34, -.06, -.05, .8], [1388.0, 560, 600, 640, .26, -.1, 0, .7]];"),
           ("new THREE.PerspectiveCamera(FOV, 16 / 9, .1, 100)", "new THREE.PerspectiveCamera(FOV, VW / VH, .1, 100)"),
           (".dk .stage{position:absolute;left:0;top:0;width:1920px;height:1080px;perspective:1800px}",
            ".dk .stage{position:absolute;left:0;top:0;width:1920px;height:1080px;perspective:1800px;transform-origin:0 0;transform:translate(-228px,388px) scale(.8)}"),
           ("const lift = { dx: PG.cx - (b0.x + b0.width / 2), dy: PG.cy - (b0.y + b0.height / 2), k: PG.w / b0.width };",
            "const lift = { dx: (PG.cx - (b0.x + b0.width / 2)) / .8, dy: (PG.cy - (b0.y + b0.height / 2)) / .8, k: PG.w / b0.width };"),
           ("sx = (v.x + 1) / 2 * 1920, sy = (1 - v.y) / 2 * 1080;", "sx = (v.x + 1) / 2 * VW, sy = (1 - v.y) / 2 * VH;"),
           ("const s = wd / 1080 * 2 * HT / 2.6;", "const s = wd / VH * 2 * HT / 2.6;"),
           ("r.sh.position.set((cx - 960) / 540 * HT, -(cy - 540) / 540 * HT, -DZ);", "r.sh.position.set((cx - VW / 2) / (VH / 2) * HT, -(cy - VH / 2) / (VH / 2) * HT, -DZ);"),
           ('<svg width="1920" height="1080"', '<svg width="${VW}" height="${VH}"'),
           ("function title(t) {", "function title(t) { return '';")]
    for a, b in rep:
        assert a in s, a[:70]; s = s.replace(a, b)
    (out / "shots_d_v.js").write_text("// generated by short_trailer/trailer.py from director_cut_v2/anim/shots_d.js (vertical)\n" + s)
    return {"core": (out / "core_v.js").as_uri(), "d": (out / "shots_d_v.js").as_uri()}


AN = build.AN


def page3d(name: str, shot: str, knots, hook: str, out: Path, caps: list, P: dict) -> str:
    h = build.page3d(shot).replace('"core_v.js"', f'"{P["core"]}"')
    if shot == "D": h = h.replace((AN / "shots_d.js").as_uri(), P["d"])
    A = anim.assets()
    if shot == "BL": A.update(freeze=(TA / "b2v_freeze.png").as_uri(), engr=(TA / "b2v_engraving.png").as_uri())
    import re
    h = re.sub(r"window\.CAPS = \[.*?\]; window\.BASSETS = \{.*?\};</script>",
               lambda m: f"window.CAPS = []; window.TCAPS = {json.dumps(caps)}; window.MAPK = {json.dumps(knots)}; window.BASSETS = {json.dumps(A)};</script>", h, count=1, flags=re.S)
    assert "window.TCAPS" in h
    h = h.replace("</style>", ".ecap{padding-bottom:440px!important}</style>", 1)
    return h.replace(f"<script>{build.HOOK}</script>", f"<script>{build.HOOK}{TJS}\nwindow.__trailerHook = () => {{ {hook} }};</script>")


def paper(kind: str, caps: list) -> str:
    A = anim.assets(); T = {k: (TA / f).as_uri() for k, f in (("nost", "page1999_nostamp.png"), ("stamp", "stamp_layer.png"), ("valley", "valley_a1.png"))}
    if kind == "R1":
        x0, y0, x1, y1 = map(int, (TA / "stamp_bbox.txt").read_text().split())
        body = f"""<div class="desk"></div>
<div id="vall" style="position:absolute;left:0;top:0;width:{VW}px;height:{VH}px;background:url({T['valley']}) center 62%/cover;opacity:0;filter:brightness(1.5) saturate(1.15);transform-origin:50% 55%"></div>
<div id="pw" style="position:absolute;left:-546px;top:270px;width:1816px;height:700px;transform-origin:1180px 570px">
  <div id="pgB" style="position:absolute;inset:0;background:url({T['nost']}) 0 0/1816px 700px;box-shadow:0 40px 90px rgba(0,0,0,.7)"></div>
  <div id="pgP" style="position:absolute;inset:0;background:url({A['page']}) 0 0/1816px 700px;opacity:0;box-shadow:0 40px 90px rgba(0,0,0,.7)"></div>
  <img id="stp" src="{T['stamp']}" style="position:absolute;left:{x0}px;top:{y0}px;width:{x1 - x0}px;height:{y1 - y0}px;transform-origin:{(x1 - x0) / 2}px {(y1 - y0) / 2}px;opacity:0"/>
  <div id="fl" style="position:absolute;left:{x0 - 200}px;top:{y0 - 200}px;width:{x1 - x0 + 400}px;height:{y1 - y0 + 400}px;background:radial-gradient(ellipse 50% 50% at 50% 50%,rgba(255,236,200,.55),rgba(255,236,200,0) 70%);mix-blend-mode:screen;opacity:0"></div></div>
<div id="hd" style="position:absolute;left:0;width:{VW}px;top:975px;text-align:center;font:700 56px/1.1 'Liberation Serif',serif;color:#f3ead8;letter-spacing:2px;text-shadow:0 2px 14px rgba(0,0,0,.8);opacity:0">THE DOT-COM CRASH<br><span style="font-size:40px;font-weight:400;letter-spacing:6px">2000 – 2002</span></div>
<div id="yrb" style="position:absolute;left:60px;width:960px;top:1130px;height:190px;background:radial-gradient(ellipse 50% 50% at 50% 50%,rgba(4,6,16,.78),rgba(4,6,16,.5) 55%,rgba(4,6,16,0) 100%);opacity:0"></div>
<div id="yr" style="position:absolute;left:0;width:{VW}px;top:1180px;text-align:center;font:700 86px/1 'Liberation Serif',serif;color:#f2c66d;letter-spacing:4px;text-shadow:0 3px 12px rgba(0,0,0,.9),0 0 30px rgba(242,198,109,.35)"></div>"""
        js = """const d = t - .3, P = 6.283;
// the stamp: falls from above the page and lands at 0.30 s; the page shudders; the stamped page takes over on contact
const kf = clp((t - .16) / .14), p = kf * kf; const stp = q('stp');
if (t < .3) { stp.style.opacity = smo((t - .16) / .05).toFixed(3); stp.style.transform = `scale(${(2.6 - 1.6 * p).toFixed(4)}) rotate(${(-4 * (1 - p)).toFixed(2)}deg)`;
  stp.style.filter = `drop-shadow(0 ${(40 * (1 - p)).toFixed(1)}px ${(26 * (1 - p)).toFixed(1)}px rgba(0,0,0,${(.45 * (1 - p)).toFixed(3)}))`; q('pgP').style.opacity = 0; }
else { stp.style.opacity = 0; q('pgP').style.opacity = 1; }
const amp = d >= 0 ? Math.exp(-d / .09) : 0; const shY = 9 * amp * Math.cos(d * P / .085), shR = .5 * amp * Math.sin(d * P / .1), bump = d >= 0 ? .014 * Math.exp(-d / .06) : 0;
q('fl').style.opacity = (d >= 0 ? .9 * Math.exp(-d / .07) : 0).toFixed(3);
const push = smo((t - .3) / 2.6), k = smo((t - 2.9) / 1.4);
q('pw').style.transform = `translateY(${(shY - 24 * push - 420 * k).toFixed(2)}px) rotateZ(${(-1.5 + shR - 3 * k).toFixed(3)}deg) scale(${(.92 + .03 * push + bump - .12 * k).toFixed(4)})`;
q('pw').style.opacity = (1 - k).toFixed(3);
const ha = smo((t - .42) / .4) * (1 - smo((t - 2.6) / .6)); q('hd').style.opacity = ha.toFixed(3); q('hd').style.transform = `translateY(${(12 * (1 - smo((t - .42) / .4))).toFixed(1)}px)`;
q('vall').style.opacity = k.toFixed(3); q('vall').style.transform = `scale(${(1 + .05 * smo((t - 2.9) / 4.1)).toFixed(4)})`;
const yr = Math.round(2000 + 26 * smo((t - 2.6) / 1.5)); q('yr').innerHTML = t > 2.4 ? (yr >= 2026 ? '2026 <span style="color:#f3ead8">·</span> AI BOOM' : yr) : '';
q('yr').style.opacity = smo((t - 2.4) / .2).toFixed(3); q('yrb').style.opacity = smo((t - 2.4) / .3).toFixed(3); q('yr').style.transform = `scale(${(1 + (t > 4.1 ? .06 * Math.exp(-(t - 4.1) / .15) : 0)).toFixed(4)})`;
const bd = q('badge'); if (t > 3.4 && !bd.dataset.v) { bd.dataset.v = 1; bd.innerHTML = '<b style="background:#1f7a78">EXPLAINER</b><span>A simplified model · a fictional AI campus, 2026</span>'; }
bd.style.opacity = (1 - Math.max(0, 1 - Math.abs(t - 3.4) / .18)).toFixed(3);"""
        badge = ("RECREATION", "A fictional 1999 brokerage page · Nasdaq, daily closes"); extra_css = ".ecap{padding-bottom:440px!important}"
    else:
        # the 2002 newspaper chart, rebuilt natively for 9:16 from the daily closes (Jan 1998 → the low, 9 Oct 2002)
        import csv, datetime as D
        rows = [r for r in csv.reader(open(EP / "data/nasdaq_composite_daily_1994-12_2004-01.csv"))][1:]
        a0, a1 = D.date(1998, 1, 2).toordinal(), D.date(2002, 10, 31).toordinal()
        X0, X1, YB, YT, VMAX = 110, 850, 820, 230, 5500      # plot box in paper px; paper at screen (40, 330)
        fx = lambda o: X0 + (o - a0) / (a1 - a0) * (X1 - X0); fy = lambda v: YB - v / VMAX * (YB - YT)
        allp, pts = [], []
        for r in rows:
            if r[1] in ("", "."): continue
            dd = D.date.fromisoformat(r[0])
            if not (D.date(1998, 1, 2) <= dd <= D.date(2002, 10, 9)): continue
            q = [round(fx(dd.toordinal()), 2), round(fy(float(r[1])), 2)]; allp.append(q)
            if dd >= D.date(2000, 3, 10): pts.append(q + [r[1], f"{dd.day} {dd.strftime('%b %Y')}"])
        assert pts[0][2] == "5048.62" and pts[-1][2] == "1114.11", (pts[0], pts[-1])
        px, py = pts[0][:2]; lx, ly = pts[-1][:2]
        line = "M" + " L".join(f"{x} {y}" for x, y in allp)
        grid = "".join(f'<line x1="{X0}" x2="{X1}" y1="{fy(v):.1f}" y2="{fy(v):.1f}" stroke="#b9ad94" stroke-width="{2 if v == 0 else 1}"/>'
                       f'<text x="{X0 - 14}" y="{fy(v) + 9:.1f}" text-anchor="end" style="font:600 25px Inter,system-ui,sans-serif;fill:#5a5040">{v:,}</text>' for v in range(0, 5001, 1000))
        yrs = "".join(f'<line x1="{fx(D.date(y, 1, 1).toordinal()):.1f}" x2="{fx(D.date(y, 1, 1).toordinal()):.1f}" y1="{YB}" y2="{YB + 12}" stroke="#5a5040" stroke-width="2"/>'
                      f'<text x="{fx(D.date(y, 7, 1).toordinal()) if y < 2002 else fx(D.date(2002, 5, 15).toordinal()):.1f}" y="{YB + 46}" text-anchor="middle" style="font:700 27px Inter,system-ui,sans-serif;fill:#3a3226">{y}</text>' for y in range(1998, 2003))
        body = f"""<div class="desk"></div>
<div id="np" style="position:absolute;left:40px;top:330px;width:1000px;height:980px;background:linear-gradient(170deg,#f4ecda,#ebe0c8 60%,#e4d7bc);transform-origin:500px 490px;box-shadow:0 40px 90px rgba(0,0,0,.7)">
  <div style="position:absolute;inset:0;opacity:.35;background:repeating-linear-gradient(0deg,rgba(90,70,40,.06) 0 1px,rgba(0,0,0,0) 1px 4px)"></div>
  <div style="position:absolute;left:40px;right:40px;top:22px;border-top:3px solid #2a241c;border-bottom:1px solid #2a241c;padding:8px 0 6px;text-align:center;font:700 48px/1 'Liberation Serif',serif;letter-spacing:3px;color:#1d1a16">THE DAILY LEDGER</div>
  <div style="position:absolute;left:40px;right:40px;top:92px;text-align:center;font:italic 24px 'Liberation Serif',serif;color:#3a3226">Thursday, October 10, 2002</div>
  <div style="position:absolute;left:60px;top:140px;font:800 34px Inter,system-ui,sans-serif;color:#1d1a16">Nasdaq Composite <span style="font-weight:500;color:#5a5040">· daily close</span></div>
  <svg width="1000" height="980" style="position:absolute;left:0;top:0;overflow:visible">{grid}{yrs}
    <path d="{line}" fill="none" stroke="#1d1a16" stroke-width="3" stroke-linejoin="round"/>
    <path id="trail" fill="none" stroke="#c8322a" stroke-width="5" stroke-linejoin="round" stroke-linecap="round" d=""/></svg>
  <div style="position:absolute;left:60px;top:925px;font:500 21px Inter,system-ui,sans-serif;color:#5a5040">Source: Nasdaq / FRED (NASDAQCOM), daily closing values</div>
  <div id="pkl" style="position:absolute;left:{px - 40:.0f}px;top:{py - 64:.0f}px;font:700 30px/1.1 Inter,system-ui,sans-serif;color:#1d1a16;white-space:nowrap;background:rgba(244,236,218,.95);padding:3px 8px;opacity:0">5,048.62 · 10 Mar 2000</div>
  <div id="pkd" style="position:absolute;left:{px}px;top:{py}px;width:16px;height:16px;margin:-8px;border-radius:50%;background:#1d1a16;opacity:0"></div>
  <div id="glow" style="position:absolute;left:{lx - 600:.0f}px;top:{ly - 600:.0f}px;width:1200px;height:1200px;background:radial-gradient(circle,rgba(255,226,170,1) 0,rgba(255,196,120,.7) 10%,rgba(255,170,90,.22) 30%,rgba(255,170,90,0) 55%);mix-blend-mode:screen;opacity:0;pointer-events:none"></div>
  <div id="mk" style="position:absolute;left:0;top:0;width:22px;height:22px;margin:-11px;border-radius:50%;background:#c8322a;box-shadow:0 0 0 8px rgba(200,50,42,.25);opacity:0"></div>
  <div id="mkl" style="position:absolute;left:0;top:0;background:rgba(244,236,218,.95);padding:2px 8px;font:700 34px/1.1 Inter,system-ui,sans-serif;color:#c8322a;white-space:nowrap;text-align:right;opacity:0"><span id="mkv"></span><br><span id="mkd" style="font-size:24px;font-weight:600"></span></div></div>
<div id="stat" style="position:absolute;left:90px;width:900px;top:420px;text-align:center;background:rgba(14,12,10,.9);border-radius:18px;padding:28px 0 32px;color:#f3ead8;font-family:Inter,system-ui,sans-serif;box-shadow:0 20px 60px rgba(0,0,0,.5)">
  <div style="font-size:30px;letter-spacing:4px;font-weight:700;color:#d8cdb8">US INTERNET USERS</div>
  <div style="font-size:120px;font-weight:800;line-height:1.1;color:#f2c66d">43% <span style="color:#f3ead8;font-weight:400">→</span> <span id="s1">43%</span></div>
  <div style="font-size:34px">share of the population · 2000 → 2002</div></div>"""
        js = f"""const PTS = window.PTS || (window.PTS = {json.dumps(pts)});
// a slow push on the whole page (never past the frame's safe width)
q('np').style.transform = `scale(${{(1 + .02 * smo((t - 7.0) / 6.8)).toFixed(4)}})`;
// "They were right": US internet users, 2000 → 2002
const sa = smo((t - 7.0) / .12) * (1 - smo((t - 8.15) / .3)); q('stat').style.opacity = sa.toFixed(3); q('stat').style.transform = `translateY(${{(-30 * smo((t - 8.15) / .3)).toFixed(1)}}px)`;
q('s1').textContent = Math.round(43 + 16 * smo((t - 7.15) / .7)) + '%';
const bd = q('badge'); const bk = t < 8.3 ? 0 : 1; if (bd.dataset.k !== String(bk)) {{ bd.dataset.k = bk; bd.innerHTML = bk ? '<b style="background:#1f7a78">DATA</b><span>Nasdaq Composite · daily closes · Nasdaq / FRED (NASDAQCOM)</span>' : '<b style="background:#1f7a78">DATA</b><span>US internet users, % of population · World Bank (IT.NET.USER.ZS)</span>'; }}
bd.style.opacity = (1 - Math.max(0, 1 - Math.abs(t - 8.3) / .15)).toFixed(3);
// the peak, then a live marker riding the daily closes down to the low; the fall is inked red behind it
const pa = smo((t - 8.45) / .35); q('pkl').style.opacity = pa.toFixed(3); q('pkd').style.opacity = pa.toFixed(3);
const pr = smo((t - 9.27) / 3.33), n = PTS.length - 1, j = Math.round(pr * n), P = PTS[j];
q('trail').setAttribute('d', t < 9.27 ? '' : 'M' + PTS.slice(0, j + 1).map(p => p[0] + ' ' + p[1]).join(' L'));
const ma = smo((t - 9.1) / .25); q('mk').style.opacity = ma.toFixed(3); q('mk').style.left = P[0] + 'px'; q('mk').style.top = P[1] + 'px';
const la = smo((pr - .04) / .06); const ml = q('mkl'); ml.style.opacity = la.toFixed(3); q('mkv').textContent = Number(P[2]).toLocaleString('en-US', {{ minimumFractionDigits: 2 }}); q('mkd').textContent = P[3];
ml.style.left = (P[0] - 20 - ml.offsetWidth) + 'px'; ml.style.top = (P[1] + 18) + 'px';
// the beat: the low point blooms into light (dissolving to the valley's lights)
q('glow').style.opacity = smo((t - 13.2) / .62).toFixed(3);"""
        badge = ("DATA", "US internet users, % of population · World Bank (IT.NET.USER.ZS)"); extra_css = ".ecap{padding-bottom:420px!important}"
    return f"""<!doctype html><html><head><meta charset="utf-8"><base href="{anim.WS.as_uri()}/">
<style>{anim.C.CSS}{build.CSS}{extra_css}
.desk{{position:absolute;inset:0;background:radial-gradient(ellipse 80% 55% at 55% 40%,#3a2a1a 0%,#1a120b 60%,#0b0806 100%)}}</style></head><body>
{body}<div style="position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 70% 60% at 60% 35%,rgba(255,210,150,.10),rgba(0,0,0,0) 60%),radial-gradient(ellipse 85% 75% at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.5) 100%)"></div>
<div id="labels"></div><div id="badge" class="etag"><b style="background:{'#8a6fb0' if badge[0] == 'RECREATION' else '#1f7a78'}">{badge[0]}</b><span>{badge[1]}</span></div><div id="cap" class="ecap"></div>
<script>window.TCAPS = {json.dumps(caps)};
const q = id => document.getElementById(id);
{TJS}
window.frame = async (t) => {{ {js} return true; }};
window.__trailerHook = () => {{}};
Promise.all([...document.images].map(i => i.decode().catch(() => 0))).then(() => document.fonts.ready).then(() => window.__ready = true);</script></body></html>"""


def pages(out: Path):
    pg = out / "pages"; pg.mkdir(parents=True, exist_ok=True); caps = captions(); P = core_v_paths(pg)
    for name, shot, f0, f1, knots, hook in SEGMENTS:
        html = paper(shot, caps) if shot in ("R1", "R3") else page3d(name, shot, knots, hook, pg, caps, P)
        (pg / f"{name}.html").write_text(html)
    jobs = []
    for name, shot, f0, f1, knots, hook in SEGMENTS:
        n = math.ceil((f1 - f0) / 150); step = math.ceil((f1 - f0) / n)
        for a in range(f0, f1, step): jobs.append(f"{name} {a} {min(f1, a + step)}")
    (out / "jobs.txt").write_text("\n".join(jobs) + "\n"); (out / "captions.json").write_text(json.dumps(caps, indent=1))
    print("pages", pg, len(jobs), "jobs")


def loud(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    t = r[r.rindex("Summary:"):]; num = lambda k: float(re.search(k + r"\s*(-?[\d.]+)", t).group(1))
    return {"I": num("I:"), "TP": num("Peak:"), "LRA": num("LRA:")}


def audio(out: Path):
    import numpy as np, soundfile as sf
    sr = 24000; buf = np.zeros(int(END_F / FPS * sr) + sr, np.float32); place = []
    for lid, ts in LINES:
        f = TA / "cta.wav" if lid == "CTA" else Path(SEG[lid]["file"])
        x, r = sf.read(str(f), dtype="float32"); assert r == sr; i = int(round(ts * sr)); buf[i:i + len(x)] += x * GAIN
        place.append({"id": lid, "start": ts, "end": round(ts + len(x) / sr, 3), "text": CTA_TEXT if lid == "CTA" else SEG[lid]["text"]})
    buf = buf[:int(END_F / FPS * sr)]; assert np.abs(buf).max() < .99
    sf.write(str(out / "narration_24k.wav"), buf, sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out / "narration_24k.wav"), "-af", "aresample=48000:resampler=soxr", "-ac", "2", str(out / "narration_48k_raw.wav")], check=True)
    # loudness for Shorts: one static linear gain to -16 LUFS integrated (no compression, no limiting); true peak must stay < -1 dBTP
    m = loud(out / "narration_48k_raw.wav"); g = -16.0 - m["I"]; assert m["TP"] + g < -1.0, (m, g)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out / "narration_48k_raw.wav"), "-af", f"volume={g:.3f}dB", "-c:a", "pcm_s24le", str(out / "narration.wav")], check=True)
    print("loudness before", m, "gain", round(g, 2), "dB → after", loud(out / "narration.wav"))
    (out / "narration_placement.json").write_text(json.dumps(place, indent=1)); print("audio", out / "narration.wav", place[-1])


def assemble(out: Path):
    ch = out / "chunks"; segs = {}
    for name, shot, f0, f1, knots, hook in SEGMENTS:
        fs = sorted(ch.glob(f"{name}_*.mp4"), key=lambda p: int(p.stem.split("_")[1]))
        lst = out / f"seg_{name}.txt"; lst.write_text("".join(f"file '{p}'\n" for p in fs))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out / f"seg_{name}.mp4")], check=True)
        segs[name] = out / f"seg_{name}.mp4"
    names = [s[0] for s in SEGMENTS]; a, b, ov = XFADE
    inputs = []; [inputs.extend(["-i", str(segs[n])]) for n in names]; inputs += ["-i", str(out / "narration.wav")]
    ia, ib = names.index(a), names.index(b); fa = [s for s in SEGMENTS if s[0] == a][0]
    norm = "".join(f"[{i}:v]settb=1/{FPS},setpts=N[v{i}];" for i in range(len(names)))
    pre = "".join(f"[v{i}]" for i in range(ia + 1)); off = (fa[3] - ov) / FPS
    fg = (norm + f"{pre}concat=n={ia + 1}:v=1:a=0,settb=1/{FPS}[pre];[pre][v{ib}]xfade=transition=fade:duration={ov / FPS:.4f}:offset={off:.4f}[x];"
          + "[x]" + "".join(f"[v{i}]" for i in range(ib + 1, len(names))) + f"concat=n={len(names) - ib}:v=1:a=0,setpts=N/{FPS}/TB,"
          + "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]")
    dst = out / "trailer.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fg, "-map", "[v]", "-map", f"{len(names)}:a",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-profile:v", "high", "-level", "4.2", "-r", str(FPS), "-g", "60",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
                    "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-frames:v", str(END_F), "-t", f"{END_F / FPS:.4f}", "-movflags", "+faststart", str(dst)], check=True)
    print("trailer", dst)


def engrave_v(src: Path, dst: Path):
    """bfreeze.engrave, at the vertical frame's own size and the film's line pitch"""
    from PIL import Image, ImageOps
    im = ImageOps.autocontrast(Image.open(src).convert("L").resize((VW, VH), Image.LANCZOS), cutoff=2)
    W, H = im.size; o = Image.new("RGB", (W, H)); px, op = im.load(), o.load(); k = 1280 / 1920
    for y in range(H):
        for x in range(W):
            v = px[x, y] / 255; xs, ys = x * k, y * k
            s = .5 + .5 * math.sin((xs + ys) * .9) * (1 if (int(xs) // 3 + int(ys) // 3) % 2 else .8)
            op[x, y] = (27, 42, 74) if v < s * .85 + .05 else (244, 234, 213)
    o.save(dst)


def make_assets():
    """Derived stills, from approved material only (written to projects/<slug>/trailer_assets, kept out of git):
    - page1999_nostamp.png: V1 master at 1377.85 s (the frame before the stamp lands), registered to page1999.png
      (which is V1 at 1378.6 s rotated −1.85° and cropped 351,234–2167,934; best fit scale .989, shift 10,4 px)
    - stamp_layer.png + stamp_bbox.txt: the approved stamp, lifted from page1999.png inside the convex hull of its red ink
    - chartfit.json: the 2002 newspaper chart's affine fit to the Nasdaq daily closes (peak 10 Mar 2000 → low 9 Oct 2002)
    - valley_a1.png: storyboard still (A1 at 452 s, vertical camera, labels hidden); cta.wav: the new line, trimmed
    - b2v_freeze.png (B2's last trailer frame, clean) and b2v_engraving.png (python3 trailer.py engrave …)"""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    TA.mkdir(parents=True, exist_ok=True); v1 = PROJ / "renders/epoch_ledger_ai_bubble_full_v1_1440p.mp4"; tmp = TA / "_v1.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1377.85", "-i", str(v1), "-frames:v", "1", str(tmp)], check=True)
    R = Image.open(tmp).convert("RGB").rotate(-1.85, resample=Image.BICUBIC); s, tx, ty, cx, cy = .989, 10, 4, 908, 350
    R.transform((1816, 700), Image.AFFINE, (1 / s, 0, 351 + cx - cx / s + tx, 0, 1 / s, 234 + cy - cy / s + ty), resample=Image.BICUBIC).save(TA / "page1999_nostamp.png"); tmp.unlink()
    Pi = Image.open(anim.ASSETS / "page1999.png").convert("RGB"); P = np.asarray(Pi).astype(float)
    m = (P[..., 0] - (P[..., 1] + P[..., 2]) / 2) > 70; m[:, :560] = False; pts = sorted(set(zip(*np.nonzero(m.T))))
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); lo, up = [], []
    for q in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], q) <= 0: lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], q) <= 0: up.pop()
        up.append(q)
    M = Image.new("L", Pi.size, 0); ImageDraw.Draw(M).polygon([tuple(map(int, q)) for q in lo[:-1] + up[:-1]], fill=255); M = M.filter(ImageFilter.GaussianBlur(1))
    bb = M.getbbox(); L = Pi.copy(); L.putalpha(M); L.crop(bb).save(TA / "stamp_layer.png"); (TA / "stamp_bbox.txt").write_text(" ".join(map(str, bb)))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "pages": pages(Path(sys.argv[2]))
    elif cmd == "audio": audio(Path(sys.argv[2]))
    elif cmd == "assemble": assemble(Path(sys.argv[2]))
    elif cmd == "engrave": engrave_v(Path(sys.argv[2]), Path(sys.argv[3]))
    elif cmd == "assets": make_assets()
    elif cmd == "segs": print(json.dumps([[s[0], s[2], s[3]] for s in SEGMENTS]))
