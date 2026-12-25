"""Director's cut V2 animation pages and render plan (Sequence A).

  python3 anim.py pages OUT          # write OUT/<shot>.html for every shot
  python3 anim.py plan               # print shot frame ranges (absolute frames at 30 fps; frame f = narration f/30 s)

Each page builds one shot's world once; rec.mjs then calls frame(t) for every frame and screenshots 2560×1440.
Captions are the film's own pages (artifacts/caption_phrases.json) with the kit's timing and look.
"""
from __future__ import annotations
import base64, json, math, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parents[1]
SB = HERE.parent / "storyboard"
sys.path.insert(0, str(EP / "production"))
import common as C  # noqa: E402
WS = EP.parents[2] / "projects/is-the-ai-bubble-bigger-than-the-dot-com-bubble/hyperframes"
FPS = 30

# the three V1 spans Sequence A replaces (absolute frames, V1 act2 chunk boundaries)
SPANS = {"S1": (13441, 17345), "S2": (18823, 19172), "S3": (20223, 20843)}
SEQ_SPANS = {"A": SPANS, "E": {"E": (12838, 12957)}, "B": {"B": (31386, 32975)}, "D": {"D": (41235, 41842)}, "C": {"C": (23010, 24414)}}
# shot: (first frame, end frame)
SHOT_F = {
    "A1": (13441, 13650), "A2": (13650, 13800), "A3": (13800, 13908), "A3b": (13908, 13998), "A3c": (13998, 14241),
    "A4": (14241, 14580), "A5": (14580, 15096), "G": (15096, 15324), "A6": (15324, 15555), "F": (15555, 15741),
    "A7": (15741, 16059), "A8": (16059, 17115), "A9": (17115, 17345),
    "S2": (18823, 19172), "A10": (20223, 20843),
    "E": (12838, 12957),
    "B1": (31386, 31665), "B2": (31665, 31881), "BL": (31881, 32975),
    "D": (41235, 41842),
    "C": (23010, 24414),
}

CSS = """.ecap{position:absolute;left:0;top:0;width:1920px;height:1080px;display:flex;justify-content:center;align-items:flex-end;pointer-events:none;padding-bottom:60px;box-sizing:border-box}
.ecap .box{border-radius:12px;padding:14px 28px;max-width:80%;text-align:center;background:rgba(20,33,61,0.82)}
.ecap .txt{font-weight:700;line-height:1.4;white-space:pre-wrap;font-size:46px;font-family:Inter, system-ui, sans-serif}
.ecap .w{display:inline-block;white-space:nowrap;text-shadow:0 2px 4px rgba(0,0,0,0.5)}
.ledger{position:absolute}"""


def caps(f0: int, f1: int) -> list:
    P = json.load(open(EP / "artifacts/caption_phrases.json"))
    out = []
    for i, p in enumerate(P):
        w = p["words"]; s_ms = int(w[0]["start"] * 1000); e_ms = int(w[-1]["end"] * 1000)
        n_ms = int(P[i + 1]["words"][0]["start"] * 1000) if i + 1 < len(P) else math.inf
        fr = round(s_ms / 1000 * FPS); du = max(1, round((min(n_ms, e_ms + 700) - s_ms) / 1000 * FPS))
        if fr + du < f0 - 2 or fr > f1 + 2: continue
        esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        out.append({"i": i, "s": fr / FPS, "d": du / FPS, "ms": s_ms, "w": [[int(x["start"] * 1000), int(x["end"] * 1000), esc(x["word"])] for x in w]})
    return out


# derived stills: the B2 freeze and its engraving (bfreeze.py) and the storyboard's 1999 page / 2002 newspaper recreations; kept out of git
ASSETS = WS.parent / "v2_assets"


def assets() -> dict:
    d = {k: (ASSETS / f).as_uri() for k, f in (("freeze", "b2_freeze.png"), ("engr", "b2_engraving.png"), ("page", "page1999.png"), ("paper", "paper2002.png"))}
    pg = ASSETS / "page1999.png"   # WebGL will not take a file:// image as a texture: the page goes in as a data URL
    if pg.exists(): d["pageData"] = "data:image/png;base64," + base64.b64encode(pg.read_bytes()).decode()
    return d


def page(shot: str) -> str:
    f0, f1 = SHOT_F[shot]
    js = [(EP / "production/studio3d.js").as_uri(), (SB / "sb3d.js").as_uri(), (SB / "sb3d_r2.js").as_uri(), (HERE / "core.js").as_uri(), (HERE / "shots_a.js").as_uri(), (HERE / "shots_e.js").as_uri(), (HERE / "shots_b.js").as_uri(), (HERE / "shots_d.js").as_uri(), (HERE / "shots_c.js").as_uri()]
    scripts = '<script src="vendor/three.min.js"></script>' + "".join(f'<script src="{u}"></script>' for u in js)
    return f"""<!doctype html><html><head><meta charset="utf-8"><base href="{WS.as_uri()}/">
<style>html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#05060a}}{C.CSS}{CSS}
canvas{{position:absolute;left:0;top:0}}#labels{{position:absolute;inset:0}}</style></head><body>
<canvas id="c"></canvas><canvas id="o" style="display:none"></canvas><div id="labels"></div>
<div style="position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 75% 70% at 50% 50%,rgba(0,0,0,0) 60%,rgba(0,0,0,.45) 100%)"></div>
<div id="badge" class="etag" style="left:56px;top:44px"></div><div id="cap" class="ecap"></div>
<div id="fade" style="position:absolute;inset:0;background:#000;opacity:0;pointer-events:none"></div>
<script>window.CAPS = {json.dumps(caps(f0, f1))}; window.BASSETS = {json.dumps(assets())};</script>{scripts}
<script>setup({shot!r}).catch(e => {{ window.__err = String(e && e.stack || e); console.error(e); }});</script></body></html>"""


if __name__ == "__main__":
    if sys.argv[1] == "pages":
        out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
        for s in (sys.argv[3:] or SHOT_F):
            (out / f"{s}.html").write_text(page(s))
        print("pages", out)
    elif sys.argv[1] == "plan":
        for s, (a, b) in SHOT_F.items(): print(s, a, b, b - a)
        tot = sum(b - a for a, b in SHOT_F.values()); print("total", tot, "spans", sum(b - a for a, b in SPANS.values()))
