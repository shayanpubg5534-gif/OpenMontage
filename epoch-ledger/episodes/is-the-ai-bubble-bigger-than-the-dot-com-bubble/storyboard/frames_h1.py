"""Hero 1 · Opening (q01–q02): the strand, the falling sky, the daughter's trench, the campus."""
from sb import frame, tag, caption, frame_label, LF, BRASS, CORAL, GREEN, INK, csv_series, path, yearfrac

# ── world w1: prairie highway fibre trench, dawn 1999 (scene3d, metres; camera looks down −z) ───────────────────
TRENCH_JS = r"""
function trench(sc, o) {
  o = o || {};
  const grass = { color: '#7d7a45', receiver: true, outline: false }, dirt = { color: '#5a3c24', outline: '#2a1a10', ow: 1.2 }, wet = { color: '#2e1f14', outline: false };
  // fields either side, the road on the right, the trench on the left
  sc.ground(-60, -420, -1.1, 6, 0, 40, grass);
  sc.ground(-0.3, -420, 2.2, 6, 0, 40, { color: '#8a8650', receiver: true, outline: false });
  sc.ground(2.2, -420, 9.5, 6, 0, 6, { color: '#3b3a3e', tex: TEX + 'asphalt.jpg', texScale: 4, texMix: .55, receiver: true, outline: false });
  sc.ground(9.5, -420, 60, 6, 0, 40, grass);
  // road centre line (dashes)
  for (let z = 4; z > -400; z -= 9) sc.quad([5.8, .005, z], [6.0, .005, z], [6.0, .005, z - 4], [5.8, .005, z - 4], { color: '#e8d48a', emissive: .2, outline: false });
  // the trench: walls and floor below grade
  sc.quad([-1.1, -1.2, 6], [-1.1, -1.2, -420], [-1.1, 0, -420], [-1.1, 0, 6], wet, { allowBack: true });
  sc.quad([-0.3, 0, 6], [-0.3, 0, -420], [-0.3, -1.2, -420], [-0.3, -1.2, 6], dirt, { allowBack: true });
  sc.quad([-1.1, -1.2, 6], [-0.3, -1.2, 6], [-0.3, -1.2, -420], [-1.1, -1.2, -420], wet);
  // spoil mound along the left lip
  sc.extrude([[-2.6, 0], [-1.15, 0], [-1.6, .55], [-2.2, .5]], 'z', -420, 6, dirt, { shadow: false });
  // the duct in the trench floor (dark HDPE)
  sc.tube('z', 6, -420, -1.08, -0.7, .09, { color: '#25303f', gloss: .25 });
  // telephone poles to the horizon
  for (let z = -14; z > -400; z -= 38) { sc.cyl([11.5, 0, z], .14, 0, 8.5, { color: '#5a4430' }, { seg: 8 }); sc.box([10.6, 7.6, z - .06], [12.4, 7.75, z + .06], { color: '#5a4430' }, { shadow: false }); }
  if (o.kit !== false) {
    // splice trailer and the crew's pickup
    // splice trailer (white, a blue stripe, a lit door) and the crew's pickup
    sc.box([-7.4, .4, -26], [-4.8, 2.6, -20.5], { color: '#e8e4d8' }, { name: 'trailer' });
    sc.box([-7.42, 1.3, -26.02], [-4.78, 1.5, -20.48], { color: '#2f5a8a' }, { shadow: false, bias: .05 });
    sc.box([-4.79, .7, -22.8], [-4.76, 2.2, -21.9], { color: '#ffd28a', emissive: .9 }, { shadow: false, bias: .06 });
    [[-7.45, -24.6], [-4.75, -24.6]].forEach(p => sc.wheel([p[0], .4, p[1]], .4, .25, 'x', { color: '#1c1c1e' }));
    sc.box([-11.6, .45, -33], [-9.6, 1.4, -27.6], { color: '#7a2f2a' }); sc.box([-11.5, 1.4, -30.6], [-9.7, 2.15, -28.6], { color: '#7a2f2a' });
    sc.box([-11.4, 1.5, -28.65], [-9.8, 2.05, -28.58], { color: '#3a4656', gloss: .3 }, { shadow: false });
    [[-11.65, -28.6], [-9.55, -28.6], [-11.65, -32], [-9.55, -32]].forEach(p => sc.wheel([p[0], .42, p[1]], .42, .3, 'x', { color: '#1c1c1e' }));
    // cable reel on its stand at the lip, the dark bundle paying out into the trench
    sc.box([-2.75, 0, -4.4], [-2.6, .95, -4.3], { color: '#4a3a2a' }); sc.box([-2.75, 0, -5.3], [-2.6, .95, -5.2], { color: '#4a3a2a' });
    sc.wheel([-2.3, .95, -4.8], .82, .55, 'x', { color: '#c9a46a' }, { seg: 36, capMat: { color: '#b48f58' } });
    sc.wheel([-2.3, .95, -4.8], .6, .57, 'x', { color: '#22262f' });
  }
  return sc;
}
"""

SUN = {"dir": [-.05, .18, -1], "intensity": 1.25, "color": "#ffcf96"}


@frame
def h1_a_trench_dawn():
    sky = LF.sky("dusk", sun=(960, 520), sun_r=560, clouds=7, seed=5)
    body = (f'{sky}<svg id="set" class="full" viewBox="0 0 1920 1080"></svg>'
            + LF.haze(y=500, height=200, color="#f6b98a", strength=.55)
            + LF.glow([(960, 525, 260, "#ffe2a8")], opacity=.9)
            + '<svg id="fx" class="full" viewBox="0 0 1920 1080"></svg>'
            + tag("ILLUSTRATION", "Illustrative characters · 1999")
            + caption("In 1999, investors believed the internet was going to change the world.")
            + frame_label("H1·a", "c01_01 · the strand at dawn"))
    js = TRENCH_JS + r"""
const cam = S3.camera({ pos: [-0.75, 1.55, 3.2], look: [-0.75, 0.9, -40], fov: 50 });
const L = { sun: """ + str(SUN).replace("'", '"') + r""", sky: '#c9a3b4', ground: '#5a4030', ambient: .62,
            fog: { color: '#e9b89a', near: 60, far: 360, max: .55 }, shadowOpacity: .38, shadowColor: '#3a2030' };
const sc = trench(S3.scene());
sc.sprite([0.45, 0, -0.2], 1.86, SB.holder('dale'), .4, { viewBox: '0 0 400 1000' });
document.getElementById('set').innerHTML = S3.render(sc, cam, L, { ow: 2.0, shadowBlur: 6, uid: 'tr' });
SB.person('dale', 'dale99', { x: 200, yaw: -48 });
R4.reach('dale', 'R', 0, [110, 470, 80], .01, { shape: 1, look: false });
R4.reach('dale', 'L', 0, [70, 205, 60], .01, { shape: 1, look: false });
R4.key('dale', 'headPitch', 0, -8); R4.key('dale', 'gaze', 0, [-.8, -.5]); R4.key('dale', 'lean', 0, 0);
R4.express('dale', 0, { smile: .35, brow: [.25, .25] }, .01);
R4.draw(1); SB.stripes('dale', 1); SB.hat('dale', CAST.dale99.hat, 1);
// the glass strand: from the reel, over his fingers, catching the sun at the tip
// foreground grass tufts (hand-drawn, seeded) so the verge reads as prairie, not a plane
let GRASS = ''; { let a = 7; const rnd = () => { a = (a * 16807) % 2147483647; return a / 2147483647; };
  for (let i = 0; i < 140; i++) { const x = rnd() * 1920, y = 760 + rnd() * 340, h = 18 + rnd() * 40 * (y - 700) / 380; if (x > 560 && x < 1120 && y < 1000) continue;
    GRASS += `<path d="M${x} ${y} q${-4 + rnd() * 8} ${-h * .6} ${-8 + rnd() * 16} ${-h} M${x + 3} ${y} q${2} ${-h * .5} ${6 + rnd() * 10} ${-h * .8}" stroke="${rnd() < .5 ? '#5e5a2c' : '#8f8a4e'}" stroke-width="${2 + rnd() * 2}" fill="none" stroke-linecap="round"/>`; } }
const reel = cam.project([-0.7, -0.9, -3.5]);
const sp = document.querySelector('#set svg[viewBox="0 0 400 1000"]');
const r = sp.getBoundingClientRect(), k = r.height / 1000; const hand = [r.left + 70 * k, r.top + 205 * k], lh = [r.left + 110 * k, r.top + 470 * k];
document.getElementById('fx').innerHTML =
  `<path d="M${reel[0]} ${reel[1]} C${reel[0] - 40} ${reel[1] + 140} ${lh[0] + 60} ${lh[1] + 60} ${lh[0]} ${lh[1]}" fill="none" stroke="#1b1f2a" stroke-width="7"/>` +
  `<path d="M${lh[0]} ${lh[1]} C${lh[0] + 30} ${lh[1] - 80} ${hand[0] - 30} ${hand[1] + 60} ${hand[0]} ${hand[1]}" fill="none" stroke="#e9dcc0" stroke-width="2"/>` +
  `<path d="M${hand[0]} ${hand[1]} L${hand[0] - 30} ${hand[1] - 30}" stroke="#fff3cf" stroke-width="3" stroke-linecap="round"/>` +
  `<circle cx="${hand[0] - 32}" cy="${hand[1] - 32}" r="9" fill="#fffbe8" opacity=".9"/><circle cx="${hand[0] - 32}" cy="${hand[1] - 32}" r="26" fill="#fff1c0" opacity=".35"/>` + GRASS;
"""
    return body, js, {"vignette": .55, "grain": .06, "warmth": .08}


DALE_POSE = r"""
SB.person('dale', 'dale99', { x: 200, yaw: -48 });
R4.reach('dale', 'R', 0, [110, 470, 80], .01, { shape: 1, look: false });
R4.reach('dale', 'L', 0, [70, 205, 60], .01, { shape: 1, look: false });
R4.key('dale', 'headPitch', 0, -8); R4.key('dale', 'gaze', 0, [-.8, -.5]);
R4.express('dale', 0, { smile: .35, brow: [.25, .25] }, .01);
R4.draw(1); SB.stripes('dale', 1); SB.hat('dale', CAST.dale99.hat, 1);
"""


@frame
def h1_b_falling_sky():
    # the real fall: US nonfinancial corporate equities (Fed Z.1, $ millions), 1999 Q1 – 2003 Q1, drawn across the sky
    z = [(yearfrac(d), v / 1e6) for d, v in csv_series("fed_z1_nonfin_corp_equities_1999_2003.csv") if d <= "2003-01-01"]
    X0, W, Y0, H = 170, 1580, 215, 250
    d = path(z, X0, Y0, W, H, 1999.0, 2003.0, 7.0, 17.0)
    px = lambda yr: X0 + (yr - 1999) / 4 * W
    py = lambda v: Y0 + H - (v - 7) / 10 * H
    hi, lo = (2000.0, 16.26), (2002.5, 8.67)
    sky = LF.sky("dusk", sun=(960, 500), sun_r=520, clouds=5, seed=9)
    chart = f'''<svg class="full" viewBox="0 0 1920 1080">
  <defs><filter id="bl"><feGaussianBlur stdDeviation="7"/></filter></defs>
  <path d="{d}" fill="none" stroke="#ffd98a" stroke-width="16" opacity=".45" filter="url(#bl)"/>
  <path d="{d}" fill="none" stroke="{BRASS}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="{px(hi[0])}" cy="{py(hi[1])}" r="10" fill="{BRASS}" stroke="#fff3d0" stroke-width="3"/>
  <circle cx="{px(lo[0])}" cy="{py(lo[1])}" r="10" fill="{BRASS}" stroke="#fff3d0" stroke-width="3"/>
  <text x="{px(hi[0])}" y="{py(hi[1]) - 30}" text-anchor="middle" class="fr" font-size="46" font-weight="800" fill="#fff3d6">$16.3T</text>
  <text x="{px(hi[0])}" y="{py(hi[1]) - 82}" text-anchor="middle" class="in" font-size="22" font-weight="500" fill="#f2dcc0">2000 Q1</text>
  <text x="{px(lo[0])}" y="{py(lo[1]) + 66}" text-anchor="middle" class="fr" font-size="46" font-weight="800" fill="#fff3d6">$8.7T</text>
  <text x="{px(lo[0])}" y="{py(lo[1]) + 96}" text-anchor="middle" class="in" font-size="22" font-weight="500" fill="#f2dcc0">2002 Q3</text>
  <text x="{px(lo[0]) + 70}" y="{py(lo[1]) - 60}" class="fr" font-size="40" font-weight="600" fill="#ffd2b8">−$7.6 trillion</text>
</svg>'''
    body = (f'{sky}<svg id="set" class="full" viewBox="0 0 1920 1080"></svg>'
            + LF.haze(y=500, height=200, color="#f6b98a", strength=.5)
            + LF.glow([(960, 505, 240, "#ffe2a8")], opacity=.8)
            + '<svg id="fx" class="full" viewBox="0 0 1920 1080"></svg>' + chart
            + tag("ACTUAL", "Market value of US nonfinancial companies' shares · 1999–2002 · Federal Reserve Z.1", y=56)
            + caption("But that didn't stop trillions of dollars in market value from disappearing.")
            + frame_label("H1·b", "c01_03 · the price falls out of the sky; the trench keeps going"))
    js = TRENCH_JS + r"""
const cam = S3.camera({ pos: [-0.2, 2.1, 7.5], look: [-0.6, 1.4, -60], fov: 48 });
const L = { sun: { dir: [-.05, .2, -1], intensity: 1.2, color: '#ffcf96' }, sky: '#c9a3b4', ground: '#5a4030', ambient: .6,
            fog: { color: '#e9b89a', near: 60, far: 360, max: .55 }, shadowOpacity: .38, shadowColor: '#3a2030' };
const sc = trench(S3.scene());
sc.sprite([0.45, 0, -0.2], 1.86, SB.holder('dale'), .4, { viewBox: '0 0 400 1000' });
document.getElementById('set').innerHTML = S3.render(sc, cam, L, { ow: 2.0, shadowBlur: 6, uid: 'tr' });
""" + DALE_POSE
    return body, js, {"vignette": .55, "grain": .06, "warmth": .06}


# ── world w4: the 2026 campus at night (data halls, substation, cable trench with orange ducts) ──────────────
CAMPUS_JS = r"""
function campus(sc, o) {
  o = o || {};
  const gravel = { color: '#4a4a4e', receiver: true, outline: false }, soil = { color: '#4a3424', outline: '#1e140c', ow: 1 };
  sc.ground(-200, -500, -1.1, 6, 0, 50, gravel); sc.ground(-0.3, -500, 200, 6, 0, 50, gravel);
  sc.ground(1.2, -500, 8.5, 6, .01, 50, { color: '#2c2d33', receiver: true, outline: false });   // service road
  sc.quad([-1.1, -1.2, 6], [-1.1, -1.2, -500], [-1.1, 0, -500], [-1.1, 0, 6], soil, { allowBack: true });
  sc.quad([-0.3, 0, 6], [-0.3, 0, -500], [-0.3, -1.2, -500], [-0.3, -1.2, 6], soil, { allowBack: true });
  sc.quad([-1.1, -1.2, 6], [-0.3, -1.2, 6], [-0.3, -1.2, -500], [-1.1, -1.2, -500], { color: '#24180f', outline: false });
  [-.95, -.75, -.55].forEach((x, i) => sc.tube('z', 6, -500, x, -1.05 + (i % 2) * .05, .075, { color: '#e07a2a', gloss: .3 }));
  // data halls: long, low, windowless; lit louvres and doors
  const hall = (x0, x1, z0, z1, h) => {
    sc.box([x0, 0, z0], [x1, h, z1], { color: '#8a93a4', emissive: .06 });
    for (let z = z1 - 3; z > z0 + 2; z -= 7) { const xf = x1 > 0 && x0 > 0 ? x0 - .02 : x1 + .02;
      sc.box([Math.min(xf, xf + (x0 > 0 ? -.02 : .02)), h * .62, z - 2.4], [Math.max(xf, xf + (x0 > 0 ? -.02 : .02)), h * .7, z], { color: '#bfe8ff', emissive: .9 }, { shadow: false, bias: .05 }); }
    sc.box([x0 + 1, h, z0 + 2], [x1 - 1, h + 1.4, z1 - 2], { color: '#474f5c' }, { shadow: false });
  };
  hall(-48, -14, -150, -40, 13); hall(14, 52, -170, -46, 14); hall(-50, -16, -300, -175, 13); hall(16, 54, -320, -195, 14);
  // the next hall still a steel frame, with a tower crane
  for (let x = -12; x <= 10; x += 5.5) for (let z = -360; z <= -330; z += 7.5) sc.box([x - .2, 0, z - .2], [x + .2, 16, z + .2], { color: '#8a8f98' }, { shadow: false });
  sc.box([-12.2, 15.6, -360.2], [10.2, 16.2, -329.8], { color: '#8a8f98' }, { shadow: false });
  sc.box([18, 0, -340], [19.4, 58, -338.6], { color: '#d9a23a' }); sc.box([-30, 56, -339.9], [40, 57.6, -338.7], { color: '#d9a23a' }, { shadow: false });
  // substation: transformers and gantries on the right
  for (let z = -26; z > -40; z -= 6) { sc.box([10, 0, z - 2], [13, 3.2, z], { color: '#7a8270' }); sc.cyl([11.5, 3.2, z - 1], .25, .2, 2.2, { color: '#c8c0a8' }, { seg: 6 }); }
  sc.box([9, 0, -24], [9.3, 9, -23.7], { color: '#9aa0a8' }); sc.box([14.4, 0, -24], [14.7, 9, -23.7], { color: '#9aa0a8' }); sc.box([9, 8.7, -24], [14.7, 9, -23.7], { color: '#9aa0a8' });
  // light masts along the road
  for (let z = -8; z > -320; z -= 30) { sc.cyl([9.2, 0, z], .09, .06, 9, { color: '#6a6e76' }, { seg: 6 }); sc.box([8.4, 8.9, z - .25], [9.4, 9.2, z + .25], { color: '#fff2c8', emissive: 1.2 }, { shadow: false }); }
  if (o.kit !== false) {
    // her crew's reel trailer and a light tower beside the trench
    sc.wheel([-2.3, .95, -4.8], .82, .55, 'x', { color: '#c9a46a' }, { seg: 36, capMat: { color: '#b48f58' } });
    sc.wheel([-2.3, .95, -4.8], .6, .57, 'x', { color: '#d86a22' }, { seg: 36 });
    sc.box([-2.75, 0, -4.4], [-2.6, .95, -4.3], { color: '#3a3f48' }); sc.box([-2.75, 0, -5.3], [-2.6, .95, -5.2], { color: '#3a3f48' });
    sc.cyl([-4.2, 0, -9], .08, .06, 7.5, { color: '#c9c4b8' }, { seg: 6 }); sc.box([-4.9, 7.3, -9.2], [-3.5, 8.1, -8.9], { color: '#fff6d8', emissive: 1.4 }, { shadow: false });
  }
  return sc;
}
const NIGHT = { sky: '#6a78a8', ground: '#3a3a44', ambient: .78, sun: { dir: [.3, .6, .5], intensity: .45, color: '#9fb4e0' },
  points: [{ pos: [-4.2, 7.6, -9], color: '#ffe6b0', intensity: 2.4, range: 16 }, { pos: [9, 8.6, -8], color: '#ffdca0', intensity: 1.6, range: 14 },
           { pos: [9, 8.6, -38], color: '#ffdca0', intensity: 1.6, range: 14 }],
  fog: { color: '#2e3858', near: 60, far: 520, max: .55 }, shadowOpacity: .3, shadowColor: '#05060c' };
"""


INES_POSE = r"""
SB.person('ines', 'ines26', { x: 200, yaw: -48 });
R4.reach('ines', 'R', 0, [115, 480, 80], .01, { shape: 1, look: false });
R4.reach('ines', 'L', 0, [80, 230, 60], .01, { shape: 1, look: false });
R4.key('ines', 'headPitch', 0, -6); R4.key('ines', 'gaze', 0, [-.8, -.45]);
R4.express('ines', 0, { smile: .15, brow: [.15, .2] }, .01);
R4.draw(1); SB.stripes('ines', 1); SB.hat('ines', CAST.ines26.hat, 1);
"""


@frame
def h1_c_her_trench():
    sky = LF.sky("night", sun=None, clouds=5, seed=11)
    body = (f'{sky}<svg id="set" class="full" viewBox="0 0 1920 1080"></svg>'
            + LF.haze(y=470, height=160, color="#6a6a8e", strength=.2)
            + '<svg id="fx" class="full" viewBox="0 0 1920 1080"></svg>'
            + tag("ILLUSTRATION", "Illustrative characters · 2026")
            + caption("More than two decades later, another technological revolution is attracting extraordinary amounts of money.")
            + frame_label("H1·c", "c01_05 · match cut: the same framing, 2026, her trench"))
    js = CAMPUS_JS + r"""
const cam = S3.camera({ pos: [-0.75, 1.55, 3.2], look: [-0.75, 0.9, -40], fov: 50 });
const sc = campus(S3.scene());
sc.sprite([0.45, 0, -0.2], 1.74, SB.holder('ines'), .4, { viewBox: '0 0 400 1000' });
document.getElementById('set').innerHTML = S3.render(sc, cam, NIGHT, { ow: 1.8, shadowBlur: 6, uid: 'cp' });
""" + INES_POSE + r"""
const sp = document.querySelector('#set svg[viewBox="0 0 400 1000"]'), r = sp.getBoundingClientRect(), k = r.height / 1000;
const hand = [r.left + 80 * k, r.top + 230 * k], lh = [r.left + 115 * k, r.top + 480 * k], reel = cam.project([-0.7, -0.9, -3.5]);
let G = '';
[[-4.2, 7.7, -9, 130], [9, 9, -8, 90], [9, 9, -38, 50], [9, 9, -68, 32], [9, 9, -98, 22]].forEach(q => { const p = cam.project([q[0], q[1], q[2]]);
  G += `<circle cx="${p[0]}" cy="${p[1]}" r="${q[3]}" fill="#ffe6b0" opacity=".28" filter="url(#bl)"/><circle cx="${p[0]}" cy="${p[1]}" r="${q[3] * .25}" fill="#fff6dc" opacity=".8"/>`; });
document.getElementById('fx').innerHTML = `<defs><filter id="bl"><feGaussianBlur stdDeviation="18"/></filter></defs>` + G +
  `<path d="M${reel[0]} ${reel[1]} C${reel[0] - 40} ${reel[1] + 140} ${lh[0] + 60} ${lh[1] + 60} ${lh[0]} ${lh[1]}" fill="none" stroke="#d86a22" stroke-width="8"/>` +
  `<path d="M${lh[0]} ${lh[1]} C${lh[0] + 30} ${lh[1] - 80} ${hand[0] - 30} ${hand[1] + 60} ${hand[0]} ${hand[1]}" fill="none" stroke="#f0e4cc" stroke-width="2"/>` +
  `<circle cx="${hand[0] - 26}" cy="${hand[1] - 26}" r="7" fill="#cfe8ff" opacity=".9"/>`;
"""
    return body, js, {"vignette": .6, "grain": .07, "warmth": -.04}


@frame
def h1_d_campus_question():
    sky = LF.sky("night", sun=None, clouds=6, seed=12)
    body = (f'{sky}<svg id="set" class="full" viewBox="0 0 1920 1080"></svg>'
            + LF.haze(y=380, height=200, color="#6a6a8e", strength=.2)
            + '<svg id="fx" class="full" viewBox="0 0 1920 1080"></svg>'
            + caption("Is humanity building its next great economic revolution, or repeating one of its most expensive financial mistakes?")
            + frame_label("H1·d", "c01_08–09 · wide: the campus; she is small against the build"))
    js = CAMPUS_JS + r"""
const cam = S3.camera({ pos: [-7, 9, 14], look: [1, 2, -90], fov: 55 });
const sc = campus(S3.scene());
sc.sprite([0.2, 0, -16], 1.74, SB.holder('ines'), .4, { viewBox: '0 0 400 1000' });
document.getElementById('set').innerHTML = S3.render(sc, cam, NIGHT, { ow: 1.4, shadowBlur: 6, uid: 'cw' });
SB.person('ines', 'ines26', { x: 200, yaw: 150 });
R4.key('ines', 'headPitch', 0, 14); R4.draw(1); SB.stripes('ines', 1); SB.hat('ines', CAST.ines26.hat, 1);
let G = '';
for (let z = -8; z > -320; z -= 30) { const p = cam.project([8.9, 9.05, z]); const rr = 60 * 20 / Math.max(20, -z + 16);
  G += `<circle cx="${p[0]}" cy="${p[1]}" r="${rr * 2}" fill="#ffe6b0" opacity=".22" filter="url(#bl)"/><circle cx="${p[0]}" cy="${p[1]}" r="${rr * .3}" fill="#fff6dc" opacity=".85"/>`; }
{ const p = cam.project([-4.2, 7.7, -9]); G += `<circle cx="${p[0]}" cy="${p[1]}" r="120" fill="#ffe6b0" opacity=".3" filter="url(#bl)"/>`; }
document.getElementById('fx').innerHTML = `<defs><filter id="bl"><feGaussianBlur stdDeviation="20"/></filter></defs>` + G;
"""
    return body, js, {"vignette": .6, "grain": .07, "warmth": -.04}
