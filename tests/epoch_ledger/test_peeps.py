"""Production character layer (kit/peeps.py + kit/peeps.js): Open Peeps 2.5D, promoted under PRODUCTION_AUDIT.md A1."""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
EL = ROOT / "epoch-ledger"
sys.path.insert(0, str(EL))

from kit import peeps  # noqa: E402
from kit.assemble import Scene, assemble  # noqa: E402

needs_fig = pytest.mark.skipif(not peeps.FIG.exists(), reason="Open Peeps source not restored (run scripts/restore_assets.py)")
BODY = "pose/standing/pointing_finger-1"
B = {BODY: {0: "skin", 1: "shoes", 2: "top"}}


def ident(**kw):
    d = dict(head={"HEAD": "head/Short 4", "FACIAL HAIR": "facial-hair/* None", "ACCESORIES": "accessories/* None"},
             skin="#e6b08a", hair="#b08a48", wardrobe={"top": "#9a3a2c", "shoes": "#3a2a20"}, bodies=[BODY])
    d.update(kw)
    return d


def test_missing_source_is_an_error_not_a_fallback(monkeypatch, tmp_path):
    monkeypatch.setattr(peeps, "FIG", tmp_path / "absent.fig")
    with pytest.raises(peeps.MissingAsset, match="restore_assets.py"):
        peeps.composer()


@needs_fig
def test_identity_is_locked_across_variants():
    cast = peeps.Cast(B, {"a": ident()})
    svg = cast.svg("a", BODY, ["Calm", "Serious"])
    assert svg.count("data-face=") == 2 and "#9a3a2c" in svg and 'data-symbol="head/Short 4"' in svg
    assert cast.validate() == {f"a:{BODY}": []}


@needs_fig
def test_continuity_errors_stop_the_build():
    C = peeps.composer()
    with pytest.raises(ValueError, match="no colour for role"):
        peeps.Cast(B, {"a": ident(wardrobe={"top": "#9a3a2c"})}, C=C)                  # shoes role unassigned
    with pytest.raises(ValueError, match="earlier cast"):
        peeps.Cast(B, {"a": ident()}, used_before={"head/Short 4"}, C=C)                # reused part
    cast = peeps.Cast(B, {"a": ident()}, C=C)
    with pytest.raises(ValueError, match="may not wear"):
        cast.svg("a", "pose/standing/shirt-3")                                          # a body the identity does not own
    with pytest.raises(ValueError, match="cut for its own pose"):
        cast.spec("a", BODY, host="#h", x=0, y=0, height=100, rig="robot_dance-1")


@needs_fig
@pytest.mark.skipif(not shutil.which("node"), reason="node not available")
def test_page_runtime_gates_and_animates(tmp_path):
    vendor = next((c for c in sorted((ROOT / "projects").glob("*/*/vendor")) if (c / "gsap.min.js").exists() and (c / "three.min.js").exists()), None)
    if vendor is None:
        pytest.skip("no vendored GSAP/three.js workspace")
    (tmp_path / "vendor").mkdir()
    for f in ("gsap.min.js", "three.min.js"):
        shutil.copy(vendor / f, tmp_path / "vendor" / f)
    (tmp_path / "vendor" / "vault3d.js").write_text("")
    shutil.copy(EL / "kit" / "peeps.js", tmp_path / "vendor" / "peeps.js")
    cast = peeps.Cast(B, {"a": ident()})
    js = cast.add_js("p1", "a", BODY, host="#s1 .stage", x=700, y=950, height=600, rig="pointing_finger-1", disc_role="top",
                     faces=[[0, "Calm"], [1.0, "Serious"]], blinks=[[0.5, 0.62]], joints={"fore": [[0, 0], [1.0, -30]]},
                     path=[[0, 600, 950], [1.0, 700, 950]])
    html = "<div class='stage' style='position:absolute;inset:0'></div>"
    (tmp_path / "index.html").write_text(assemble(title="t", duration=2.0, audio=None, head_scripts=["vendor/peeps.js"], ready_gate=["peeps"],
                                                  scenes=[Scene("s1", 0, 2, html, "", js + "\nPeeps.bind(tl, 2);\nPeeps.ready();")]))
    probe = tmp_path / "p.cjs"
    probe.write_text("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));await p.goto('file://'+process.argv[2]);
await p.waitForFunction(()=>window.__elGateOpen||window.__hfStartupError,null,{timeout:60000});
const r=await p.evaluate(()=>{const tl=window.__timelines.main;const vis=()=>[...document.querySelectorAll('.peep canvas')].filter(c=>c.style.visibility==='inherit').length;
const s=t=>{tl.seek(t,false);const ch=document.querySelector('.peep');return {t:ch.style.transform,fore:[...ch.querySelectorAll('div')].map(d=>d.style.transform).find(x=>x&&x.includes('rotate')),heads:vis()};};
return {gate:!!window.__elGateOpen,err:window.__hfStartupError||null,layers:document.querySelectorAll('.peep canvas').length,a:s(0.2),b:s(1.5),blink:s(0.55)};});
console.log(JSON.stringify({...r,errs}));await b.close();})();""")
    r = subprocess.run(["node", str(probe), str(tmp_path / "index.html")], capture_output=True, text=True, timeout=180)
    assert r.returncode == 0, r.stderr[-2000:]
    out = json.loads(r.stdout.strip().splitlines()[-1])
    assert out["gate"] and not out["err"] and not out["errs"]
    assert out["layers"] >= 6                                    # shadow, body, forearm, 3 heads (Calm, Serious, Eyes Closed)
    assert out["a"]["heads"] == 1 and out["b"]["heads"] == 1     # exactly one expression visible
    assert "rotate(-30deg)" in out["b"]["fore"] and out["a"]["fore"] == "rotate(-3.12deg)"          # eased: smoothstep(0.2) of -30
    assert out["a"]["t"] != out["b"]["t"]                        # the path moves the character


MID = "pose/sitting/mid-2"
B2 = {MID: {0: "skin", 1: "shoes", 2: "top"}}
GEAR = {"hat": {"fill": "#f2c230"}, "vest": {"over": "#9a3a2c", "fill": "#ff8a1c"}}


@needs_fig
def test_working_pose_rig_and_gear_spec():
    cast = peeps.Cast(B2, {"a": ident(bodies=[MID], gear=GEAR)})
    spec = cast.spec("a", MID, host="#h", x=0, y=0, height=100, rig="mid-2")
    assert spec["gear"] == GEAR                                              # an identity's safety gear travels with it
    fore = [p for p in spec["rig"] if p["id"] == "fore"]
    assert fore and fore[0].get("hole")                                     # the cut under the forearm is filled
    assert "gear" not in cast.spec("a", MID, host="#h", x=0, y=0, height=100, gear=None)   # a shot may take it off


@needs_fig
@pytest.mark.skipif(not shutil.which("node"), reason="node not available")
def test_page_runtime_gear_props_and_hand_points(tmp_path):
    vendor = next((c for c in sorted((ROOT / "projects").glob("*/*/vendor")) if (c / "gsap.min.js").exists()), None)
    if vendor is None:
        pytest.skip("no vendored GSAP workspace")
    (tmp_path / "vendor").mkdir()
    shutil.copy(vendor / "gsap.min.js", tmp_path / "vendor" / "gsap.min.js")
    shutil.copy(EL / "kit" / "peeps.js", tmp_path / "vendor" / "peeps.js")
    cast = peeps.Cast(B2, {"a": ident(bodies=[MID], gear=GEAR), "b": ident(bodies=[MID])})
    box = '<rect x="600" y="1400" width="300" height="200" fill="#b88e5a"/>'
    js = (cast.add_js("g", "a", MID, host="#s1 .stage", x=500, y=900, height=500, rig="mid-2", joints={"fore": [[0, 0], [1.0, -14]]},
                      props=[{"joint": "fore", "svg": box, "show": [[0, 1.2]]}]) + "\n"
          + cast.add_js("n", "b", MID, host="#s1 .stage", x=1300, y=900, height=500, rig="mid-2", gear=None))
    html = "<div class='stage' style='position:absolute;inset:0'></div>"
    (tmp_path / "index.html").write_text(assemble(title="t", duration=2.0, audio=None, head_scripts=["vendor/peeps.js"], ready_gate=["peeps"],
                                                  scenes=[Scene("s1", 0, 2, html, "", js + "\nPeeps.bind(tl, 2);\nPeeps.ready();")]))
    probe = tmp_path / "p.cjs"
    probe.write_text("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));await p.goto('file://'+process.argv[2]);
await p.waitForFunction(()=>window.__elGateOpen||window.__hfStartupError,null,{timeout:60000});
const r=await p.evaluate(()=>{const tl=window.__timelines.main;const sc=id=>(document.querySelector('[data-peep="'+id+'"]').style.transform.match(/scale\\(([-\\d.]+)/)||[])[1];
const prop=()=>{const w=[...document.querySelectorAll('[data-peep="g"] div')].filter(d=>d.style.visibility&&d.querySelector('canvas,img')&&!d.style.transformOrigin.includes('px '));return w.map(d=>d.style.visibility);};
tl.seek(0.1,false);const h0=Peeps.at('g',[745,1495],'fore');const p0=prop();tl.seek(1.0,false);const h1=Peeps.at('g',[745,1495],'fore');tl.seek(1.6,false);const p1=prop();
return {gate:!!window.__elGateOpen,err:window.__hfStartupError||null,sg:sc('g'),sn:sc('n'),h0,h1,p0,p1};});
console.log(JSON.stringify({...r,errs}));await b.close();})();""")
    r = subprocess.run(["node", str(probe), str(tmp_path / "index.html")], capture_output=True, text=True, timeout=180)
    assert r.returncode == 0, r.stderr[-2000:]
    out = json.loads(r.stdout.strip().splitlines()[-1])
    assert out["gate"] and not out["err"] and not out["errs"], out
    assert abs(float(out["sg"]) - float(out["sn"])) < 1e-6                # a hard hat never rescales the figure (measured before gear)
    assert abs(out["h0"][1] - out["h1"][1]) > 5 or abs(out["h0"][0] - out["h1"][0]) > 5   # the hand point follows the joint
    assert "inherit" in out["p0"] and "inherit" not in out["p1"]          # the held prop shows only in its window
