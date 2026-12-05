"""Vertical (1080×1920) trailer: storyboard-still pages. Reuses the V2 Director's Cut code read-only.

  python3 build.py OUT     # writes OUT/<still>.html and OUT/core_v.js

3D stills load the approved worlds and shot rigs (director_cut_v2/anim) through a vertical copy of core.js
(generated here; the original is not modified) and a tall camera recomposed from the shot's own camera.
Paper stills (1999 page, 2002 newspaper, the ledger) are vertical layouts of the approved assets and shot.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
AN = HERE.parent / "director_cut_v2/anim"
sys.path.insert(0, str(AN))
import anim  # noqa: E402  (read-only: page assets, captions, CSS)

VW, VH = 1080, 1920
CSS = f"""html,body{{margin:0;width:{VW}px;height:{VH}px;overflow:hidden;background:#05060a}}
canvas{{position:absolute;left:0;top:0}}#labels{{position:absolute;inset:0}}
.ecap{{position:absolute;left:0;top:0;width:{VW}px;height:{VH}px;display:flex;justify-content:center;align-items:flex-end;pointer-events:none;padding-bottom:600px;padding-right:150px;padding-left:30px;box-sizing:border-box}}
.ecap .box{{border-radius:14px;padding:16px 28px;max-width:820px;text-align:center;background:rgba(20,33,61,0.84)}}
.ecap .txt{{font-weight:700;line-height:1.35;white-space:pre-wrap;font-size:52px;font-family:Inter, system-ui, sans-serif}}
.ecap .w{{display:inline-block;white-space:nowrap;text-shadow:0 2px 4px rgba(0,0,0,0.5)}}
#badge{{left:48px!important;top:210px!important;transform:scale(1.5);transform-origin:0 0;max-width:600px}}
#badge span{{white-space:normal!important}}
.lg .stage{{left:-420px!important;top:420px!important}}
.endc{{position:absolute;left:0;width:{VW}px;text-align:center;color:#f3ead8;font-family:'Liberation Serif',Georgia,serif;text-shadow:0 2px 18px rgba(0,0,0,.55)}}"""


def core_v() -> str:
    s = (AN / "core.js").read_text()
    for a, b in (("1920, 1080", "VW, VH"), ("16 / 9", "VW / VH"), ("'1920px'", "VW + 'px'"), ("'1080px'", "VH + 'px'")):
        assert a in s, a
        s = s.replace(a, b)
    return f"const VW = {VW}, VH = {VH};\n" + s


# tall cameras: f = horizontal coverage kept from the approved shot; dl = look-target offset (world units, y up)
HOOK = """
window.vcam = (o) => { const w = window.__W; const cp0 = w.cp; w.cp = t => { const k = cp0(t); const r = Object.assign({}, k);
  const hf = 2 * Math.atan(Math.tan(k.fov * Math.PI / 360) * 16 / 9) * o.f; r.fov = 2 * Math.atan(Math.tan(hf / 2) * VH / VW) * 180 / Math.PI;
  if (o.dl) r.l = k.l.clone().add(new THREE.Vector3(...o.dl)); if (o.dp) r.p = k.p.clone().add(new THREE.Vector3(...o.dp)); return r; }; };
// the ledger: a vertical framing [fx, fy, s, rx] (stage px focus at screen centre, zoom, tilt), same transform model as BL
window.blcam = (K) => { const D = SHOTS.BL, up = D.update; D.update = (w, r, t) => { up(w, r, t); const [fx, fy, s, rx] = K;
  const a = rx * Math.PI / 180, yC = 540 * 2200 / (2200 * Math.cos(a) + 540 * Math.sin(a)); const X = -s * (fx - 960), Y = yC - s * fy;
  r.cam.style.transform = `rotateX(${rx}deg) translate(${X}px,${Y}px) scale(${s})`;
  if (K[4]) { const [bx, by, L] = K[4]; r.pen.style.transform = `translate(${bx}px,${by - 22 * L}px)`; r.nibg.setAttribute('transform', `rotate(${34 + 4 * L}) scale(${1.1 + .06 * L})`);
    r.pen.style.filter = `drop-shadow(${10 + 26 * L}px ${12 + 30 * L}px ${5 + 10 * L}px rgba(20,10,0,${.5 - .2 * L}))`; r.pen.style.opacity = 1; } }; };
// keep every in-world label inside the frame's safe width (40 px margins, clear of the Shorts action column)
{ const f0 = window.frame; window.frame = async (t, c) => { await f0(t, c); document.querySelectorAll('#labels > *').forEach(e => { e.style.maxWidth = '880px'; e.style.whiteSpace = 'normal';
    const b = e.getBoundingClientRect(); const dx = b.right > 900 ? 900 - b.right : b.left < 40 ? 40 - b.left : 0; if (dx) e.style.marginLeft = dx + 'px'; }); return true; }; }
window.endcard = (t0) => { window.CAPS = []; const L = document.getElementById('labels'); const ov = document.createElement('div'); ov.id = 'endc'; document.body.appendChild(ov);
  const f = window.frame; window.frame = async t => { await f(t); const a = Math.min(1, Math.max(0, (t - t0) / .8));
    ov.innerHTML = `<div class="endc" style="top:640px;opacity:${a};font-size:92px;letter-spacing:6px;font-weight:700">THE EPOCH LEDGER</div>
    <div class="endc" style="top:790px;opacity:${a};font-size:46px;font-style:italic;padding:0 110px;box-sizing:border-box;line-height:1.25">Is the AI Bubble Bigger Than<br>the Dot-Com Bubble?</div>
    <div class="endc" style="top:975px;opacity:${Math.min(1, Math.max(0, (t - t0 - .5) / .6))};font-family:Inter,system-ui,sans-serif;font-size:46px;font-weight:600;color:#f2c66d">Watch the full documentary</div>
    <div class="endc" style="top:1052px;opacity:${Math.min(1, Math.max(0, (t - t0 - .5) / .6))};font-family:Inter,system-ui,sans-serif;font-size:40px;color:#e8e2d4">through the related video link</div>`;
    document.querySelectorAll('#labels > *').forEach(e => { if (/Epoch Ledger|Understanding|Decoding/.test(e.textContent)) e.style.display = 'none'; }); return true; }; };
"""


def page3d(shot: str) -> str:
    f0, f1 = anim.SHOT_F[shot]
    js = [(anim.EP / "production/studio3d.js").as_uri(), (anim.SB / "sb3d.js").as_uri(), (anim.SB / "sb3d_r2.js").as_uri(), "core_v.js"] + \
         [(AN / f"shots_{x}.js").as_uri() for x in "aebdc"]
    scripts = '<script src="vendor/three.min.js"></script>' + "".join(f'<script src="{u}"></script>' for u in js)
    return f"""<!doctype html><html><head><meta charset="utf-8"><base href="{anim.WS.as_uri()}/">
<style>{anim.C.CSS}{CSS}</style></head><body>
<canvas id="c"></canvas><canvas id="o" style="display:none"></canvas><div id="labels"></div>
<div style="position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 85% 75% at 50% 50%,rgba(0,0,0,0) 60%,rgba(0,0,0,.42) 100%)"></div>
<div id="badge" class="etag"></div><div id="cap" class="ecap"></div>
<div id="fade" style="position:absolute;inset:0;background:#000;opacity:0;pointer-events:none"></div>
<script>window.CAPS = {json.dumps(anim.caps(f0, f1))}; window.BASSETS = {json.dumps(anim.assets())};</script>{scripts}
<script>{HOOK}</script>
<script>setup({shot!r}).catch(e => {{ window.__err = String(e && e.stack || e); console.error(e); }});</script></body></html>"""


def paper(kind: str) -> str:
    """Row 1 (the 1999 page, stamped, with the 2026 valley glowing through) and row 3 (the 2002 newspaper chart)."""
    A = anim.assets()
    caps = anim.caps(0, 400)  # the film's own caption pages for the reused lines
    if kind == "R1":
        body = f"""<div class="desk"></div>
<div id="vall" style="position:absolute;left:0;top:0;width:{VW}px;height:{VH}px;background:url(VALLEY) center 62%/cover;opacity:0;filter:brightness(1.5) saturate(1.15)"></div>
<div id="pg" style="position:absolute;left:-560px;top:430px;width:1816px;height:700px;background:url({A['page']}) 0 0/1816px 700px;
  transform:perspective(1800px) rotateX(16deg) rotateZ(-4deg) scale(1.12);transform-origin:1100px 400px;box-shadow:0 40px 90px rgba(0,0,0,.7)"></div>
<div id="yr" style="position:absolute;left:0;width:{VW}px;top:1390px;text-align:center;font:700 110px/1 'Liberation Serif',serif;color:#f2c66d;letter-spacing:4px;text-shadow:0 0 30px rgba(242,198,109,.35)"></div>"""
        js = """const yr = Math.round(Math.min(2026, 2000 + 26 * Math.max(0, Math.min(1, (t - 2.6) / 1.6)))); q('yr').textContent = t > 2.4 ? yr : '';
q('vall').style.opacity = Math.max(0, Math.min(1, (t - 2.8) / 1.8)); q('pg').style.opacity = 1 - .55 * Math.max(0, Math.min(1, (t - 3.2) / 1.8));"""
        badge = ("RECREATION", "A fictional 1999 brokerage page · Nasdaq, daily closes")
    else:
        body = f"""<div class="desk"></div>
<div id="np" style="position:absolute;left:-1010px;top:330px;width:1900px;height:1080px;background:url({A['paper']}) 0 0/1900px 1080px;
  transform:perspective(2000px) rotateX(10deg) rotateZ(2deg) scale(1.38);transform-origin:1400px 500px;box-shadow:0 40px 90px rgba(0,0,0,.7)">
  <div id="mk" style="position:absolute;left:1622px;top:780px;width:22px;height:22px;margin:-11px;border-radius:50%;background:#c8322a;box-shadow:0 0 0 8px rgba(200,50,42,.25)"></div>
  <div id="mkl" style="position:absolute;left:1440px;top:690px;font:700 34px/1.1 Inter,system-ui,sans-serif;color:#c8322a;white-space:nowrap">1,114.11<br><span style="font-size:24px;font-weight:600">9 Oct 2002</span></div>
  <div style="position:absolute;left:1105px;top:385px;font:700 30px/1.1 Inter,system-ui,sans-serif;color:#1d1a16;white-space:nowrap">5,048.62 · 10 Mar 2000</div></div>"""
        js = ""
        badge = ("DATA", "Nasdaq Composite · daily closes · Nasdaq / FRED (NASDAQCOM)")
    return f"""<!doctype html><html><head><meta charset="utf-8"><base href="{anim.WS.as_uri()}/">
<style>{anim.C.CSS}{CSS}
.desk{{position:absolute;inset:0;background:radial-gradient(ellipse 80% 55% at 55% 40%,#3a2a1a 0%,#1a120b 60%,#0b0806 100%)}}</style></head><body>
{body}<div style="position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 70% 60% at 60% 35%,rgba(255,210,150,.10),rgba(0,0,0,0) 60%),radial-gradient(ellipse 85% 75% at 50% 50%,rgba(0,0,0,0) 55%,rgba(0,0,0,.5) 100%)"></div>
<div id="labels"></div><div id="badge" class="etag"><b style="background:{'#8a6fb0' if badge[0] == 'RECREATION' else '#1f7a78'}">{badge[0]}</b><span>{badge[1]}</span></div><div id="cap" class="ecap"></div>
<script>window.CAPS = {json.dumps(caps)};
const q = id => document.getElementById(id);
const ecapSpring = t => {{ const k = 120, c = 18, w0 = Math.sqrt(k), z = c / (2 * w0), wd = w0 * Math.sqrt(1 - z * z); return t <= 0 ? 0 : 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t)); }};
function captions(t) {{ const host = q('cap'); const pg = CAPS.find(p => t >= p.s && t < p.s + p.d); if (!pg) {{ host.innerHTML = ''; return; }}
  host.innerHTML = `<div class="box"><span class="txt">${{pg.w.map(w => `<span class="w">${{w[2]}}</span>`).join(' ')}}</span></div>`;
  const ms = pg.ms + (t - pg.s) * 1000; host.querySelectorAll('.w').forEach((s, i) => {{ const w = pg.w[i], act = w[0] <= ms && w[1] > ms, past = w[1] <= ms;
    s.style.color = act ? '#f2c66d' : past ? '#F8FAFC' : '#F8FAFC99'; }}); }}
window.frame = async (t, capT) => {{ {js} captions(capT ?? t); await new Promise(r => requestAnimationFrame(r)); return true; }};
Promise.all([...document.images].map(i => i.decode().catch(() => 0))).then(() => document.fonts.ready).then(() => window.__ready = true);</script></body></html>"""


if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    (out / "core_v.js").write_text(core_v())
    for s in ("E", "B2", "BL", "D", "A1"):
        (out / f"{s}.html").write_text(page3d(s).replace('"core_v.js"', f'"{(out / "core_v.js").as_uri()}"').replace("core_v.js\"></script>", "core_v.js\"></script>"))
    for k in ("R1", "R3"):
        (out / f"{k}.html").write_text(paper(k))
    print("pages", out)
