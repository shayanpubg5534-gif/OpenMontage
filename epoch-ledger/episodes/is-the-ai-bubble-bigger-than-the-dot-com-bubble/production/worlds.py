"""Production sets for "Is the AI Bubble Bigger Than the Dot-Com Bubble?" (scene3d, metres, camera looks down −z).

Each world is a JS function body that fills `sc` (a scene3d scene). They are this episode's own sets, grown from the
approved storyboard compositions (storyboard/frames_h1.py, frames_h3.py) to production detail: the same layout,
camera lines and colour grammar, with real machinery, materials and life. Original implementation.

  w1  TRENCH  · prairie highway fibre trench, dawn, 1999        (q01; reused at night for the ch 8 payoff)
  w4  CAMPUS  · data-centre campus under construction, 2026     (q02)
  w5  CHAIN   · the Chain: a night-time model landscape          (q10–q13)
"""
from __future__ import annotations

# ── shared helpers (a few composite props built from scene3d primitives) ─────────────────────────────────────────
HELPERS = r"""
const H = {
  // split a long run along z into segments that grow with distance (keeps sorting and near clipping clean)
  zs(z0, z1) { const out = []; let a = z0; while (a > z1) { const b = Math.max(z1, a - Math.min(40, 1.2 + Math.abs(a) * .12)); out.push([a, b]); a = b; } return out; },
  rnd(seed) { let a = seed >>> 0 || 1; return () => { a = (a * 16807) % 2147483647; return a / 2147483647; }; },
  // conifer / deciduous tree from stacked prisms (silhouette reads at distance)
  tree(sc, x, z, h, kind, col, o) {
    o = o || {}; const trunk = { color: '#4a3424' }, leaf = { color: col || '#3d5a32' };
    sc.cyl([x, 0, z], h * .035, 0, h * .35, trunk, { seg: 6, shadow: false, layer: o.layer });
    if (kind === 'pine') { for (let i = 0; i < 4; i++) { const y0 = h * (.25 + i * .18), r = h * (.26 - i * .055);
        sc.extrude([[x - r, y0], [x + r, y0], [x, y0 + h * .3]], 'z', z - r * .7, z + r * .7, leaf, { shadow: i === 0, layer: o.layer }); } }
    else { const r = h * .32; [[0, .62, 1], [-.45, .5, .75], [.45, .52, .8], [0, .8, .7]].forEach(([dx, dy, k]) =>
        sc.cyl([x + dx * r, 0, z], r * k * .8, h * dy - r * k * .55, h * dy + r * k * .55, leaf, { seg: 9, shadow: dx === 0 && dy < .7, layer: o.layer })); }
  },
  // pickup truck along z (front toward −z): body, cab with raked glass, bed, wheels with hubs, lights
  pickup(sc, x, z, col, o) {
    o = o || {}; const body = { color: col, gloss: .35 }, glass = { color: '#2c3646', gloss: .6 }, tyre = { color: '#18181a' }, chrome = { color: '#b8b8b0', gloss: .7 };
    sc.extrude([[z - 2.9, .55], [z + 2.5, .55], [z + 2.5, 1.12], [z - .4, 1.12], [z - .9, 1.12], [z - 1.55, 1.05], [z - 2.75, .98], [z - 2.9, .8]], 'x', x - .95, x + .95, body, { layer: o.layer });
    sc.extrude([[z - .95, 1.12], [z + .35, 1.12], [z + .35, 1.86], [z - .35, 1.86]], 'x', x - .86, x + .86, body, { layer: o.layer });
    sc.extrude([[z - .9, 1.18], [z - .4, 1.8], [z - .36, 1.8], [z - .86, 1.18]], 'x', x - .8, x + .8, glass, { shadow: false, bias: .04, layer: o.layer });
    sc.box([x - .87, 1.24, z - .25], [x - .86, 1.76, z + .28], glass, { shadow: false, bias: .05, layer: o.layer });
    sc.box([x + .86, 1.24, z - .25], [x + .87, 1.76, z + .28], glass, { shadow: false, bias: .05, layer: o.layer });
    sc.box([x - .9, 1.12, z + .4], [x + .9, 1.22, z + 2.5], { color: '#1e1e22' }, { shadow: false, bias: .03, layer: o.layer });   // bed floor
    sc.box([x - .97, .5, z - 2.97], [x + .97, .66, z - 2.9], chrome, { shadow: false, bias: .03, layer: o.layer });
    [[-1, z - 2.92, '#fff0c8'], [1, z - 2.92, '#fff0c8']].forEach(([s, zz, c]) => sc.box([x + s * .72 - .14, .8, zz - .02], [x + s * .72 + .14, .92, zz], { color: c, emissive: .3 }, { shadow: false, bias: .06, layer: o.layer }));
    [[z - 1.9], [z + 1.6]].forEach(([zz]) => [-1, 1].forEach(s => { sc.wheel([x + s * .92, .4, zz], .4, .26, 'x', tyre, { seg: 18, layer: o.layer });
      sc.wheel([x + s * 1.06, .4, zz], .2, .02, 'x', chrome, { seg: 12, layer: o.layer }); }));
  },
  // traffic cone (stacked frusta approximated by cylinders) with a reflective band
  cone(sc, x, z, o) { const or = { color: '#e8641e' }; sc.box([x - .2, 0, z - .2], [x + .2, .04, z + .2], { color: '#2a2a2a' }, { shadow: false, layer: o && o.layer });
    [[.15, .04, .2], [.12, .2, .36], [.09, .36, .52], [.06, .52, .7]].forEach(([r, a, b], i) => sc.cyl([x, 0, z], r, a, b, i === 2 ? { color: '#f2f0e8' } : or, { seg: 10, shadow: i === 0, layer: o && o.layer })); },
  // utility pole with crossarm and insulators
  pole(sc, x, z, h, o) { const wood = { color: '#5a4430' };
    sc.cyl([x, 0, z], .15, 0, h, wood, { seg: 8, layer: o && o.layer }); sc.box([x - 1.1, h - .9, z - .07], [x + 1.1, h - .75, z + .07], wood, { shadow: false, layer: o && o.layer });
    [-.95, -.35, .35, .95].forEach(dx => sc.cyl([x + dx, h - .75, z], .05, h - .75, h - .58, { color: '#7aa0a0', gloss: .5 }, { seg: 6, shadow: false, layer: o && o.layer })); },
};
"""

# ── w1 · the 1999 fibre trench (dawn) ────────────────────────────────────────────────────────────────────────────
TRENCH = HELPERS + r"""
function trench(sc, o) {
  o = o || {}; const R = H.rnd(o.seed || 19);
  const stub = { color: '#9a8a52', receiver: true, outline: false }, grass = { color: '#7f7c46', receiver: true, outline: false };
  // ploughed field on the left: furrows converge on the sun; stubble field on the right beyond the poles
  sc.ground(-260, -560, -2.6, 8, 0, 60, { color: '#6e5838', receiver: true, outline: false });
  for (let x = -6; x > -260; x -= 2.4 + (x < -60 ? 3 : 0)) sc.quad([x, .01, 8], [x + .35, .01, 8], [x + .35, .01, -560], [x, .01, -560], { color: '#76603e', outline: false }, { bias: .01 });
  sc.ground(-2.6, -560, -1.1, 8, 0, 60, grass);
  sc.ground(-0.3, -560, 1.6, 8, 0, 60, grass);
  sc.ground(1.6, -560, 2.4, 8, .005, 60, { color: '#8a8070', receiver: true, outline: false });                  // gravel shoulder
  sc.ground(2.4, -560, 9.6, 8, .01, 8, { color: '#3b3a3e', tex: TEX + 'asphalt.jpg', texScale: 4, texMix: .6, receiver: true, outline: false });
  sc.ground(9.6, -560, 10.6, 8, .005, 60, { color: '#8a8070', receiver: true, outline: false });
  sc.ground(10.6, -560, 260, 8, 0, 60, stub);
  for (let x = 14; x < 260; x += 3 + (x > 60 ? 4 : 0)) sc.quad([x, .01, 8], [x + .5, .01, 8], [x + .5, .01, -560], [x, .01, -560], { color: '#a29460', outline: false }, { bias: .01 });
  // road markings: white edge lines, yellow centre dashes
  [2.6, 9.3].forEach(x => sc.quad([x, .02, 8], [x + .12, .02, 8], [x + .12, .02, -560], [x, .02, -560], { color: '#e8e4d8', emissive: .15, outline: false }, { bias: .02 }));
  for (let z = 6; z > -560; z -= 12) sc.quad([5.95, .02, z], [6.07, .02, z], [6.07, .02, z - 4], [5.95, .02, z - 4], { color: '#e8c85a', emissive: .2, outline: false }, { bias: .02 });
  // the trench: textured soil walls, a wet floor, two orange ducts and the dark fibre bundle
  const wall = { color: '#5c3e26', outline: '#2a1a10', ow: 1 }, wall2 = { color: '#6a4a2e', outline: '#2a1a10', ow: 1 };
  H.zs(8, -560).forEach(([a, b]) => {
    sc.quad([-1.1, -1.2, a], [-1.1, -1.2, b], [-1.1, 0, b], [-1.1, 0, a], { color: '#3a2618', outline: false }, { allowBack: true });
    sc.quad([-0.3, 0, a], [-0.3, 0, b], [-0.3, -1.2, b], [-0.3, -1.2, a], wall2, { allowBack: true });
    sc.quad([-1.1, -1.2, a], [-0.3, -1.2, a], [-0.3, -1.2, b], [-1.1, -1.2, b], { color: '#2e1f14', outline: false });
    sc.tube('z', a, b, -1.12, -0.85, .07, { color: '#e07a2a', gloss: .3 }, { seg: 10 });
    sc.tube('z', a, b, -1.12, -0.6, .07, { color: '#d86a22', gloss: .3 }, { seg: 10 }); });
  for (let z = 8; z > -40; z -= 1.3) sc.quad([-0.299, -.1 - R() * .3, z], [-0.299, -.1 - R() * .3, z - .9], [-0.299, -.5 - R() * .4, z - .9], [-0.299, -.5 - R() * .4, z], wall, { allowBack: true, bias: .01 });
  // spoil pile along the left lip: irregular clods in short runs
  for (let z = 8; z > -300; z -= 3) { const h = .28 + R() * .16, w = 1.0 + R() * .3;
    sc.extrude([[-1.15 - w, 0], [-1.15, 0], [-1.25 - w * .25, h * (.9 + R() * .2)], [-1.15 - w * .6, h], [-1.15 - w * .85, h * .7]], 'z', z - 3.05, z, { color: R() < .5 ? '#5a3c24' : '#62432a', outline: '#2a1a10', ow: .8 }, { shadow: z > -60 }); }
  // orange survey flags along the route
  for (let z = -3; z > -220; z -= 9) { sc.cyl([-1.5, 0, z], .012, 0, .75, { color: '#8a8a8a' }, { seg: 4, shadow: false }); sc.quad([-1.5, .55, z], [-1.5, .55, z - .22], [-1.5, .73, z - .22], [-1.5, .73, z], { color: '#ff6a1e', emissive: .2, outline: false }, { allowBack: true, bias: .02 }); }
  // utility poles to the horizon (wires are drawn live, sagging between the crossarms)
  for (let z = -14; z > -560; z -= 38) H.pole(sc, 11.8, z, 8.6);
  // farm fence on the far left; a farmstead and windbreak on the horizon
  for (let z = 6; z > -400; z -= 6) sc.cyl([-24, 0, z], .06, 0, 1.2, { color: '#6a5a46' }, { seg: 5, shadow: false });
  const far = { color: '#3a3e40', outline: false };
  sc.extrude([[-420, 0], [-400, 9], [-370, 12], [-340, 8], [-300, 11], [-250, 7], [-200, 10], [-150, 6], [-110, 9], [-60, 4], [-20, 0]], 'z', -520, -516, { color: '#3b4038', outline: false }, { shadow: false });
  sc.box([-118, 0, -470], [-96, 9, -455], { color: '#7a2e24' }); sc.extrude([[-119, 9], [-95, 9], [-107, 16]], 'z', -470.5, -454.5, { color: '#4a2a22' }, { shadow: false });
  [-86, -80].forEach(x => sc.cyl([x, 0, -462], 3, 0, 19, { color: '#a8aaa4', gloss: .3 }, { seg: 14, shadow: false }));
  sc.box([60, 0, -500], [72, 34, -490], { color: '#b8b2a2' }); sc.box([62, 34, -498], [70, 40, -492], { color: '#a8a292' });    // grain elevator
  [[-150, -440, 22], [-140, -446, 18], [-60, -470, 16], [80, -460, 20], [96, -452, 15], [150, -480, 24]].forEach(([x, z, h]) => H.tree(sc, x, z, h, 'round', '#2e3a2a'));
  if (o.kit !== false) {
    // the trenching machine working ahead in the trench line (orange body, cab cage, angled digging boom, tracks)
    const T = -44, orange = { color: '#e07a1e', gloss: .25 }, dark = { color: '#26262a' };
    sc.box([-6.1, .1, T - 2.4], [-3.7, .55, T + .6], dark); sc.box([-6.15, .35, T - 2.3], [-3.65, .48, T + .5], { color: '#3a3a40' }, { shadow: false, bias: .02 });
    sc.box([-5.9, .55, T - 2.2], [-3.9, 1.5, T - .2], orange);
    sc.box([-5.7, 1.5, T - 1.2], [-4.1, 1.9, T - .2], orange, { shadow: false });
    [[-1.65, T - .25], [.25, T - .25], [-1.65, T - 1.3], [.25, T - 1.3]].forEach(([x, z]) => sc.cyl([x - 4.2, 1.5, z], .04, 1.5, 2.7, dark, { seg: 6, shadow: false }));
    sc.box([-5.9, 2.7, T - 1.35], [-3.9, 2.78, T - .15], orange, { shadow: false });
    sc.extrude([[T + .4, 1.0], [T + .7, 1.2], [T + 3.4, -.9], [T + 3.0, -1.1]], 'x', -5.15, -4.65, { color: '#c86a18' });
    sc.box([-5.2, 1.0, T - 2.45], [-4.6, 1.9, T - 2.25], { color: '#3a3a40' }, { shadow: false });
    // splice trailer (white, a blue stripe, a lit door, a generator) and the crew's pickup
    sc.box([-7.6, .45, -27], [-4.9, 2.75, -20.5], { color: '#ece8dc' }, { name: 'trailer' });
    sc.extrude([[-27, 2.75], [-20.5, 2.75], [-20.8, 2.95], [-26.7, 2.95]], 'x', -7.6, -4.9, { color: '#d8d4c8' }, { shadow: false });
    sc.box([-7.62, 1.35, -27.02], [-4.88, 1.55, -20.48], { color: '#2f5a8a' }, { shadow: false, bias: .05 });
    sc.box([-4.89, .7, -22.9], [-4.86, 2.25, -21.95], { color: '#ffd28a', emissive: 1.1 }, { shadow: false, bias: .06 });
    sc.box([-4.88, .45, -22.95], [-4.4, .55, -21.9], { color: '#8a8a8a' }, { shadow: false }); sc.box([-4.88, .2, -22.95], [-4.2, .3, -21.9], { color: '#8a8a8a' }, { shadow: false });
    sc.box([-4.86, 1.0, -26.2], [-4.84, 1.9, -24.4], { color: '#9ab0c4', gloss: .6 }, { shadow: false, bias: .05 });
    [[-7.65, -25], [-4.85, -25]].forEach(p => sc.wheel([p[0], .42, p[1]], .42, .25, 'x', { color: '#1c1c1e' }, { seg: 16 }));
    sc.box([-7.2, .2, -20.5], [-5.3, .45, -19.2], { color: '#4a4a4e' }, { shadow: false });
    sc.box([-8.6, 0, -24], [-7.7, .9, -22.6], { color: '#c83a2a' });                                                // generator
    H.pickup(sc, -11.2, -31, '#8a2a24');
    // cable reel on its stand at the lip: wooden flanges, the dark bundle wound on the drum
    const wood = { color: '#c9a46a', outline: '#3a2a1a', ow: 1.2 }, woodC = { color: '#b48f58' };
    sc.box([-2.85, 0, -4.35], [-2.65, 1.0, -4.15], { color: '#4a3a2a' }); sc.box([-2.85, 0, -5.45], [-2.65, 1.0, -5.25], { color: '#4a3a2a' });
    sc.box([-2.0, 0, -4.35], [-1.8, 1.0, -4.15], { color: '#4a3a2a' }, { shadow: false }); sc.box([-2.0, 0, -5.45], [-1.8, 1.0, -5.25], { color: '#4a3a2a' }, { shadow: false });
    sc.tube('x', -3.0, -1.6, 1.0, -4.8, .05, { color: '#6a6a6a' }, { seg: 8 });
    sc.wheel([-2.62, 1.0, -4.8], .86, .07, 'x', wood, { seg: 40, capMat: woodC }); sc.wheel([-1.98, 1.0, -4.8], .86, .07, 'x', wood, { seg: 40, capMat: woodC });
    sc.wheel([-2.3, 1.0, -4.8], .64, .58, 'x', { color: '#22262f', gloss: .3 }, { seg: 40 });
    // work-zone cones along the road edge
    for (let z = -8; z > -46; z -= 6) H.cone(sc, 2.1, z);
  }
  return sc;
}
// sun on the horizon behind the trench; the camera looks into it (backlit faces, long shadows toward the camera)
"""
TRENCH_LIGHT = ("const L = { sun: { dir: [-.04, .14, -1], intensity: 1.35, color: '#ffcf96' }, sky: '#d8a8b8', ground: '#6a4a34', ambient: .66," +
  " fog: { color: '#f0bf9c', near: 50, far: 420, max: .62 }, shadowOpacity: .42, shadowColor: '#3a2030' };")


# ── w4 · the 2026 campus at night ────────────────────────────────────────────────────────────────────────────────
CAMPUS = HELPERS + r"""
function campus(sc, o) {
  o = o || {}; const R = H.rnd(o.seed || 7);
  const gravel = { color: '#55555a', receiver: true, outline: false }, soil = { color: '#4e3826', outline: '#1e140c', ow: 1 };
  sc.ground(-220, -620, -1.1, 8, 0, 60, gravel); sc.ground(-0.3, -620, 1.2, 8, 0, 60, gravel);
  sc.ground(1.2, -620, 8.6, 8, .01, 8, { color: '#34353c', receiver: true, outline: false });
  sc.ground(8.6, -620, 220, 8, 0, 60, gravel);
  for (let z = 6; z > -620; z -= 10) sc.quad([4.85, .02, z], [4.95, .02, z], [4.95, .02, z - 5], [4.85, .02, z - 5], { color: '#e8e4d8', emissive: .25, outline: false }, { bias: .02 });
  // her trench: soil walls, a concrete duct bank form with three orange conduits, a pulling rope
  H.zs(8, -620).forEach(([a, b]) => {
    sc.quad([-1.1, -1.3, a], [-1.1, -1.3, b], [-1.1, 0, b], [-1.1, 0, a], { color: '#2e2016', outline: false }, { allowBack: true });
    sc.quad([-0.3, 0, a], [-0.3, 0, b], [-0.3, -1.3, b], [-0.3, -1.3, a], soil, { allowBack: true });
    sc.quad([-1.1, -1.3, a], [-0.3, -1.3, a], [-0.3, -1.3, b], [-1.1, -1.3, b], { color: '#24180f', outline: false });
    [-.98, -.7, -.42].forEach((x, i) => sc.tube('z', a, b, -1.12 + (i % 2) * .04, x, .085, { color: '#e07a2a', gloss: .35 }, { seg: 10 })); });
  for (let z = 4; z > -120; z -= 2.5) sc.box([-1.12, -1.22, z - .08], [-0.28, -1.12, z], { color: '#8a8a82' }, { shadow: false, bias: .02 });   // conduit spacers
  sc.extrude([[-2.4, 0], [-1.15, 0], [-1.35, .5], [-2.1, .46]], 'z', -620, 8, { color: '#4a3424', outline: '#1e140c', ow: .8 }, { shadow: false });
  // barrier fence along the trench, with lamps clipped on
  for (let z = 2; z > -160; z -= 3.2) { sc.box([-2.55, 0, z - .06], [-2.45, 1.1, z + .06], { color: '#e8641e' }, { shadow: false });
    sc.box([-2.53, .9, z - 3.2], [-2.47, 1.0, z], { color: '#e8641e' }, { shadow: false }); sc.box([-2.53, .5, z - 3.2], [-2.47, .58, z], { color: '#f2f0e8' }, { shadow: false }); }
  // data halls: long, windowless, ribbed cladding, rooftop chillers, lit louvres and loading doors
  const hall = (x0, x1, z0, z1, h, lit) => {
    const clad = { color: '#8e98aa' };
    sc.box([x0, 0, z0], [x1, h, z1], clad);
    const face = x0 > 0 ? x0 - .02 : x1 + .02, s = x0 > 0 ? -1 : 1;
    // the end wall facing the road: panel ribs, a dark fascia, a lit louvre band and a personnel door with a lamp
    for (let x = x0 + 1; x < x1 - .5; x += 2.2) sc.box([x, .3, z1], [x + .24, h - .4, z1 + .08], { color: '#7a8496' }, { shadow: false, bias: .03 });
    sc.box([x0, h - 1.2, z1], [x1, h - .4, z1 + .1], { color: '#3e4656' }, { shadow: false, bias: .04 });
    sc.box([x0 + 3, h * .66, z1 + .02], [x1 - 3, h * .72, z1 + .1], { color: '#bfe8ff', emissive: lit ? .9 : .12 }, { shadow: false, bias: .07 });
    const dx = x0 > 0 ? x0 + 3 : x1 - 6; sc.box([dx, 0, z1], [dx + 1.6, 2.6, z1 + .1], { color: lit ? '#ffe2a8' : '#30384a', emissive: lit ? .7 : 0 }, { shadow: false, bias: .08 });
    sc.box([dx + .5, 2.9, z1], [dx + 1.1, 3.1, z1 + .2], { color: '#fff2c8', emissive: 1.2 }, { shadow: false, bias: .08 });
    for (let z = z1 - 1; z > z0; z -= 2.2) sc.box([Math.min(face, face + s * .08), .3, z - .12], [Math.max(face, face + s * .08), h - .4, z], { color: '#7a8496' }, { shadow: false, bias: .03 });
    for (let z = z1 - 4; z > z0 + 3; z -= 9) { sc.box([Math.min(face, face + s * .05), h * .66, z - 3.2], [Math.max(face, face + s * .05), h * .74, z], { color: '#bfe8ff', emissive: lit ? 1.0 : .15 }, { shadow: false, bias: .06 }); }
    for (let z = z1 - 10; z > z0 + 6; z -= 26) sc.box([Math.min(face, face + s * .06), 0, z - 4], [Math.max(face, face + s * .06), 4.5, z], { color: lit ? '#ffe2a8' : '#3a4050', emissive: lit ? .8 : 0 }, { shadow: false, bias: .06 });
    for (let x = x0 + 2.5; x < x1 - 2; x += 5) for (let z = z1 - 4; z > z0 + 3; z -= 8) { sc.box([x - 1.6, h, z - 2.6], [x + 1.6, h + 1.6, z], { color: '#5c6676' }, { shadow: false });
      sc.cyl([x - .7, h + 1.6, z - 1.3], .55, h + 1.6, h + 1.75, { color: '#2a3040' }, { seg: 10, shadow: false }); sc.cyl([x + .8, h + 1.6, z - 1.3], .55, h + 1.6, h + 1.75, { color: '#2a3040' }, { seg: 10, shadow: false }); }
  };
  const lit = !o.dark; hall(-56, -16, -170, -44, 14, lit); hall(16, 58, -190, -52, 15, lit); hall(-58, -18, -330, -196, 14, lit); hall(18, 60, -350, -214, 15, false);
  // the next hall still a steel frame (columns, beams, a roof truss going up) and a tower crane
  const steel = { color: '#9a9fa8' };
  for (let x = -14; x <= 12; x += 6.5) for (let z = -400; z >= -440; z -= 8) sc.box([x - .22, 0, z - .22], [x + .22, 16, z + .22], steel, { shadow: false });
  for (let z = -400; z >= -440; z -= 8) sc.box([-14.2, 15.6, z - .2], [12.2, 16.2, z + .2], steel, { shadow: false });
  [-14, 12].forEach(x => sc.box([x - .2, 15.6, -440.2], [x + .2, 16.2, -399.8], steel, { shadow: false }));
  const Y = { color: '#e0a83a' };
  sc.box([20, 0, -420], [21.6, 64, -418.4], Y); for (let y = 4; y < 64; y += 4) sc.box([19.9, y, -420.1], [21.7, y + .25, -418.3], { color: '#b8862a' }, { shadow: false });
  sc.box([-34, 62, -419.8], [46, 64, -418.6], Y, { shadow: false }); sc.box([38, 58, -421], [46, 62, -417], { color: '#5a5e66' }, { shadow: false });
  sc.box([20.2, 64, -419.6], [21.4, 70, -418.8], Y, { shadow: false });
  // substation: transformers with radiators and bushings, gantries, a fence
  for (let z = -22; z > -46; z -= 8) { sc.box([10.5, 0, z - 3], [14, 3.4, z], { color: '#7c8474' });
    for (let k = 0; k < 6; k++) sc.box([14, .5, z - 2.8 + k * .45], [14.6, 3.0, z - 2.6 + k * .45], { color: '#6a7264' }, { shadow: false });
    [-.8, 0, .8].forEach(d => sc.cyl([12.2, 3.4, z - 1.5 + d], .14, 3.4, 5.2, { color: '#c8c0a8', gloss: .4 }, { seg: 6, shadow: false })); }
  [-20, -48].forEach(z => { sc.box([9.6, 0, z - .2], [9.9, 11, z + .2], { color: '#a0a6ae' }, { shadow: false }); sc.box([15, 0, z - .2], [15.3, 11, z + .2], { color: '#a0a6ae' }, { shadow: false });
    sc.box([9.6, 10.7, z - .2], [15.3, 11, z + .2], { color: '#a0a6ae' }, { shadow: false }); });
  // a transformer arriving on a low-loader
  sc.box([3.2, .4, -70], [6.6, 1.0, -56], { color: '#2a2a2e' }); sc.box([3.6, 1.0, -66], [6.2, 4.6, -60], { color: '#7c8474' });
  sc.box([3.1, .5, -55.5], [6.7, 3.6, -51.5], { color: '#f2c63a' }); sc.box([3.3, 2.2, -51.55], [6.5, 3.3, -51.5], { color: '#2c3646', gloss: .6 }, { shadow: false, bias: .04 });
  // light masts along the service road, and her crew's reel trailer and light tower
  for (let z = -8; z > -400; z -= 30) { sc.cyl([9.2, 0, z], .1, 0, 10, { color: '#6a6e76' }, { seg: 6 }); sc.box([8.3, 9.9, z - .3], [9.4, 10.2, z + .3], { color: '#fff2c8', emissive: 1.4 }, { shadow: false }); }
  if (o.kit !== false) {
    const wood = { color: '#c9a46a', outline: '#3a2a1a', ow: 1.2 };
    sc.box([-3.1, .35, -6.2], [-1.5, .55, -3.4], { color: '#3a3f48' }); [[-3.15, -4.8], [-1.45, -4.8]].forEach(p => sc.wheel([p[0], .35, p[1]], .35, .2, 'x', { color: '#18181a' }, { seg: 14 }));
    sc.wheel([-2.62, 1.45, -4.8], .95, .07, 'x', wood, { seg: 40 }); sc.wheel([-1.98, 1.45, -4.8], .95, .07, 'x', wood, { seg: 40 });
    sc.wheel([-2.3, 1.45, -4.8], .72, .58, 'x', { color: '#d86a22', gloss: .3 }, { seg: 40 });
    sc.cyl([-4.4, 0, -10], .09, 0, 8, { color: '#c9c4b8' }, { seg: 6 }); sc.box([-5.2, 7.8, -10.3], [-3.6, 8.7, -9.9], { color: '#fff6d8', emissive: 1.5 }, { shadow: false });
    sc.box([-5, 0, -11.2], [-3.8, 1.1, -8.8], { color: '#e8d24a' });
    for (let z = -16; z > -60; z -= 7) H.cone(sc, 1.0, z);
  }
  return sc;
}
"""
CAMPUS_LIGHT = ("const L = { sky: '#6a78a8', ground: '#3a3a44', ambient: .74, sun: { dir: [.35, .6, .5], intensity: .42, color: '#9fb4e0' }," +
  " points: [{ pos: [-4.4, 8.2, -10], color: '#ffe6b0', intensity: 2.6, range: 18 }, { pos: [9, 9.8, -8], color: '#ffdca0', intensity: 1.8, range: 15 }," +
  " { pos: [9, 9.8, -38], color: '#ffdca0', intensity: 1.8, range: 15 }, { pos: [9, 9.8, -68], color: '#ffdca0', intensity: 1.8, range: 15 }]," +
  " fog: { color: '#2e3858', near: 70, far: 600, max: .55 }, shadowOpacity: .3, shadowColor: '#05060c' };")


# ── w5 · the Chain: a night-time model landscape of four places joined by one road ─────────────────────────────
CHAIN_STATIONS = {"chip": [-32, 0, -12], "cloud": [-10, 0, -54], "dev": [13, 0, -27], "town": [37, 0, -4]}
# roads as polylines (x, z); money travels along these, so the build reads them too
CHAIN_ROADS = {
    "chip_dev":   [(-25, -12), (-12, -14), (0, -22), (8, -27)],
    "dev_cloud":  [(9, -31), (4, -40), (-3, -50), (-4, -54)],
    "cloud_chip": [(-16, -54), (-24, -44), (-30, -30), (-32, -19)],
    "town_dev":   [(31, -6), (24, -12), (18, -20), (17, -24)],
}
CHAIN = HELPERS + r"""
const ST = """ + __import__("json").dumps(CHAIN_STATIONS) + r""", ROADS = """ + __import__("json").dumps(CHAIN_ROADS) + r""";
function roadSeg(sc, a, b, w, mat) {
  const dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz), nx = -dz / l * w / 2, nz = dx / l * w / 2;
  sc.quad([a[0] - nx, .04, a[1] - nz], [b[0] - nx, .04, b[1] - nz], [b[0] + nx, .04, b[1] + nz], [a[0] + nx, .04, a[1] + nz], mat, { allowBack: true, bias: .02 });
}
function chain(sc, o) {
  o = o || {}; const R = H.rnd(o.seed || 23);
  // the model board: dark felt terrain, a river with a bridge, low hills behind
  sc.ground(-140, -200, 150, 70, 0, 35, { color: '#34452f', receiver: true, outline: false });
  sc.poly([[-140, .02, 24], [150, .02, 4], [150, .02, 9], [-140, .02, 29]].reverse(), { color: '#14263a', emissive: .05, outline: false }, { bias: .01 });
  sc.extrude([[-160, 0], [-120, 14], [-80, 9], [-40, 18], [0, 11], [40, 20], [90, 12], [160, 0]], 'z', -190, -186, { color: '#26332a', outline: false }, { shadow: false });
  sc.extrude([[-160, 0], [-100, 8], [-50, 5], [10, 10], [70, 6], [160, 0]], 'z', -150, -146, { color: '#2c3a2c', outline: false }, { shadow: false });
  // field patches: the board is farmland between the places
  for (let i = 0; i < 26; i++) { const x = -120 + R() * 250, z = -170 + R() * 160, w = 8 + R() * 16, d = 6 + R() * 12;
    sc.quad([x, .015, z + d], [x + w, .015, z + d], [x + w, .015, z], [x, .015, z], { color: ['#3a4a30', '#2e3e2a', '#40502e', '#36442c'][i % 4], outline: false }, { bias: .005 }); }
  // roads: asphalt with a pale centre line, streetlamps along them
  const asphalt = { color: '#3c3d44', outline: false }, lineM = { color: '#d8d0b0', emissive: .3, outline: false };
  Object.values(ROADS).forEach(pts => { for (let i = 0; i < pts.length - 1; i++) { roadSeg(sc, pts[i], pts[i + 1], 3.2, asphalt); roadSeg(sc, pts[i], pts[i + 1], .16, lineM);
    sc.cyl([pts[i][0] + 2.2, 0, pts[i][1] + 1], .07, 0, 3.2, { color: '#5a5e66' }, { seg: 5, shadow: false }); sc.box([pts[i][0] + 1.9, 3.1, pts[i][1] + .8], [pts[i][0] + 2.5, 3.3, pts[i][1] + 1.2], { color: '#fff0c8', emissive: 1.3 }, { shadow: false }); } });
  roadSeg(sc, [17, -24], [17.5, 30], 3.2, asphalt);       // the town road runs on south over the river
  sc.box([15.4, .05, 6], [19.6, .5, 13], { color: '#8a8478' }); [15.5, 19.5].forEach(x => sc.box([x - .1, .5, 6], [x + .1, 1.1, 13], { color: '#a8a296' }, { shadow: false }));
  // forests between the places
  [[-60, -80, 14], [-55, 10, 10], [30, -70, 12], [60, -40, 10], [-5, 0, 6], [-45, -60, 8], [55, -95, 14]].forEach(([cx, cz, n]) => {
    for (let i = 0; i < n; i++) H.tree(sc, cx + (R() - .5) * 18, cz + (R() - .5) * 14, 3 + R() * 2.5, R() < .6 ? 'pine' : 'round', R() < .5 ? '#2a4a2e' : '#335a34'); });
  // ── the chip maker: a white fab with brass trim, a support block, gas tanks, stacks, a fenced yard, parking ──
  const c = ST.chip, white = { color: '#dedad2' }, trim = { color: '#d4a24c', emissive: .35 };
  sc.box([c[0] - 10, 0, c[2] - 6], [c[0] + 8, 6, c[2] + 5], white); sc.box([c[0] - 10.05, 5.4, c[2] - 6.05], [c[0] + 8.05, 5.8, c[2] + 5.05], trim, { shadow: false });
  sc.box([c[0] - 8, 6, c[2] - 4], [c[0] + 6, 7.6, c[2] + 3], { color: '#c8c4bc' }, { shadow: false });
  for (let x = -8; x < 6; x += 2.4) sc.box([c[0] + x, 7.6, c[2] - 3], [c[0] + x + 1.4, 8.4, c[2] - 1.6], { color: '#9a9890' }, { shadow: false });
  sc.box([c[0] + 8, 0, c[2] - 4], [c[0] + 14, 4, c[2] + 3], { color: '#c4bfb4' });
  [[c[0] - 13, c[2] - 3], [c[0] - 13, c[2] + 1], [c[0] - 16, c[2] - 1]].forEach(([x, z]) => sc.cyl([x, 0, z], 1.3, 0, 5.5, { color: '#e8e6e0', gloss: .4 }, { seg: 14 }));
  [[c[0] + 10, c[2] - 2], [c[0] + 12, c[2] - 2]].forEach(([x, z]) => sc.cyl([x, 4, z], .45, 4, 11, { color: '#b8b4ac' }, { seg: 10 }));
  for (let x = -9; x < 8; x += 1.6) sc.box([c[0] + x, 1.8, c[2] + 5.01], [c[0] + x + 1.0, 2.6, c[2] + 5.06], { color: '#ffe2a0', emissive: 1.0 }, { shadow: false, bias: .3 });
  [-6, -1, 4].forEach(x => sc.box([c[0] + x, 0, c[2] + 5.02], [c[0] + x + 2.4, 1.5, c[2] + 5.07], { color: '#4a4a52' }, { shadow: false, bias: .3 }));
  for (let x = -18; x < 15; x += 1) { sc.cyl([c[0] + x, 0, c[2] + 9], .04, 0, 1.0, { color: '#8a8a8a' }, { seg: 4, shadow: false }); }
  sc.quad([c[0] - 18, .03, c[2] + 6.5], [c[0] + 15, .03, c[2] + 6.5], [c[0] + 15, .03, c[2] + 9], [c[0] - 18, .03, c[2] + 6.5 + 2.5], { color: '#4a4a50', outline: false });
  for (let x = -16; x < 12; x += 2.2) { const col = ['#a83a2a', '#2f5a8a', '#d8d4c8', '#3a3a3e', '#7a8a5a'][Math.floor(R() * 5)];
    sc.box([c[0] + x, .05, c[2] + 6.9], [c[0] + x + 1.0, .6, c[2] + 8.7], { color: col, gloss: .4 }, { shadow: false }); }
  // ── the cloud company: four ribbed halls, chillers, a substation and a pylon line ──
  const d = ST.cloud;
  [[-12, -6], [-2, -6], [8, -6], [-7, 8]].forEach(([dx, dz], i) => {
    const x0 = d[0] + dx - 4, x1 = d[0] + dx + 4, z0 = d[2] + dz - 6, z1 = d[2] + dz + 6;
    sc.box([x0, 0, z0], [x1, 4.6, z1], { color: '#7e8798' });
    for (let z = z0 + 1; z < z1; z += 1.2) sc.box([x1, .2, z], [x1 + .06, 4.4, z + .1], { color: '#6c7484' }, { shadow: false, bias: .03 });
    for (let z = z0 + 1.5; z < z1 - 1; z += 2.6) sc.box([x1 + .02, 3.0, z], [x1 + .08, 3.5, z + 1.6], { color: '#bfe8ff', emissive: 1.0 }, { shadow: false, bias: .06 });
    for (let x = x0 + .8; x < x1 - 1; x += 1.7) sc.box([x, 2.9, z1 + .02], [x + 1.1, 3.4, z1 + .08], { color: '#bfe8ff', emissive: 1.0 }, { shadow: false, bias: .3 });
    for (let x = x0 + 1; x < x1 - 1; x += 2) for (let z = z0 + 1; z < z1 - 1; z += 2.4) sc.box([x, 4.6, z], [x + 1.4, 5.3, z + 1.6], { color: '#5c6676' }, { shadow: false });
  });
  for (let k = 0; k < 3; k++) { sc.box([d[0] + 14, 0, d[2] - 4 + k * 3], [d[0] + 16, 2, d[2] - 2.4 + k * 3], { color: '#7c8474' }); sc.cyl([d[0] + 15, 2, d[2] - 3.2 + k * 3], .1, 2, 3.2, { color: '#c8c0a8' }, { seg: 5, shadow: false }); }
  [[d[0] + 26, d[2] - 2], [d[0] + 44, d[2] + 4], [d[0] + 62, d[2] + 10]].forEach(([x, z]) => { sc.box([x - .8, 0, z - .1], [x - .6, 9, z + .1], { color: '#9aa0a8' }, { shadow: false });
    sc.box([x + .6, 0, z - .1], [x + .8, 9, z + .1], { color: '#9aa0a8' }, { shadow: false }); sc.box([x - 2, 8, z - .1], [x + 2, 8.3, z + .1], { color: '#9aa0a8' }, { shadow: false }); });
  // ── the AI developer: a stepped glass tower with lit floors, an annex and a plaza ──
  const e = ST.dev, glass = { color: '#33465e', gloss: .6 };
  sc.box([e[0] - 4.5, 0, e[2] - 4.5], [e[0] + 4.5, 13, e[2] + 4.5], glass); sc.box([e[0] - 3.2, 13, e[2] - 3.2], [e[0] + 3.2, 18, e[2] + 3.2], glass);
  for (let y = 1.2; y < 12.6; y += 1.4) { sc.box([e[0] - 4.2, y, e[2] + 4.51], [e[0] + 4.2, y + .75, e[2] + 4.56], o.devDark ? { color: '#26304a', emissive: .05 } : { color: '#ffe6b0', emissive: .85 }, { shadow: false, bias: .05, name: 'devlit' });
    sc.box([e[0] + 4.51, y, e[2] - 4.2], [e[0] + 4.56, y + .75, e[2] + 4.2], o.devDark ? { color: '#222a40', emissive: .05 } : { color: '#ffe6b0', emissive: .65 }, { shadow: false, bias: .05, name: 'devlit' }); }
  for (let y = 13.8; y < 17.6; y += 1.4) { sc.box([e[0] - 3, y, e[2] + 3.21], [e[0] + 3, y + .7, e[2] + 3.26], { color: '#ffe6b0', emissive: .8 }, { shadow: false, bias: .05 });
    sc.box([e[0] + 3.21, y, e[2] - 3], [e[0] + 3.26, y + .7, e[2] + 3], { color: '#ffe6b0', emissive: .6 }, { shadow: false, bias: .05 }); }
  sc.box([e[0] + 4.5, 0, e[2] - 2], [e[0] + 10, 4, e[2] + 4], { color: '#4a5a6e' });
  for (let x = 5; x < 9.5; x += 1.5) sc.box([e[0] + x, 1.5, e[2] + 4.01], [e[0] + x + 1, 3, e[2] + 4.05], { color: '#ffe6b0', emissive: .8 }, { shadow: false, bias: .05 });
  sc.quad([e[0] - 6, .03, e[2] + 4.6], [e[0] + 10, .03, e[2] + 4.6], [e[0] + 10, .03, e[2] + 8], [e[0] - 6, .03, e[2] + 8], { color: '#6a6660', outline: false });
  [[-4, 6.3], [0, 6.3], [4, 6.3], [8, 6.3]].forEach(([dx, dz]) => H.tree(sc, e[0] + dx, e[2] + dz, 3, 'round', '#3a6a3a'));
  // ── the customers' town: houses on a grid, a main street of shops, a school, gardens ──
  const t = ST.town; let k = 0;
  for (let i = -3; i <= 3; i++) for (let j = -2; j <= 2; j++) { if (i === 0 || (i * 7 + j * 3 + 20) % 9 === 0) continue; k++;
    const x = t[0] + i * 4.2, z = t[2] + j * 4.6, w = 1.2 + R() * .3, dd = 1.0 + R() * .3, hh = 1.6 + R() * .6;
    sc.box([x - w, 0, z - dd], [x + w, hh, z + dd], { color: ['#cdb48c', '#b9a07a', '#d6c6a0', '#c8b8a8', '#a8b0b8'][k % 5] });
    sc.extrude([[z - dd - .15, hh], [z + dd + .15, hh], [z, hh + 1.1]], 'x', x - w - .1, x + w + .1, { color: ['#7a3a2a', '#5a4a44', '#6a3a30'][k % 3] }, { shadow: false });
    sc.box([x - .45, .55, z + dd + .01], [x + .25, 1.15, z + dd + .04], { color: R() < .75 ? '#ffd892' : '#3a3a44', emissive: .95 }, { shadow: false, bias: .05 });
    if (R() < .4) H.tree(sc, x + w + .9, z + .4, 2.4, 'round', '#3a6a3a'); }
  for (let j = -3; j <= 3; j++) { const z = t[2] + j * 4.6; sc.box([t[0] - 1.6, 0, z - 1.8], [t[0] + 1.6, 2.8, z + 1.8], { color: '#a89a86' });
    sc.box([t[0] + 1.61, .3, z - 1.4], [t[0] + 1.66, 1.6, z + 1.4], { color: '#ffe2a0', emissive: 1.0 }, { shadow: false, bias: .05 }); }
  sc.box([t[0] + 15, 0, t[2] - 12], [t[0] + 22, 3, t[2] - 7], { color: '#b88a6a' });
  // traffic: lorries and vans on the chain roads (lit cabs, headlights), cars in the town street
  const vehicle = (x, z, ang, len, col) => { const ca = Math.cos(ang), sa = Math.sin(ang), hw = .7;
    const P = (u, v) => [x + ca * u - sa * v, z + sa * u + ca * v];
    const box = (u0, u1, h0, h1, m) => { const a = P(u0, -hw), b = P(u1, hw); sc.box([Math.min(a[0], b[0]), h0, Math.min(a[1], b[1])], [Math.max(a[0], b[0]), h1, Math.max(a[1], b[1])], m, { shadow: false }); };
    box(-len / 2, len / 2 - 1, .3, 1.9, { color: col }); box(len / 2 - 1, len / 2, .3, 1.4, { color: '#2a2e38' });
    const h = P(len / 2 + .05, 0); sc.box([h[0] - .25, .5, h[1] - .25], [h[0] + .25, .8, h[1] + .25], { color: '#fff6d0', emissive: 1.4 }, { shadow: false }); };
  Object.entries(ROADS).forEach(([nm, pts], ri) => { for (let i = 0; i < pts.length - 1; i++) { if ((i + ri) % 2) continue;
    const a = pts[i], b = pts[i + 1], f = .35 + .3 * R(); vehicle(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, Math.atan2(b[1] - a[1], b[0] - a[0]), nm === 'cloud_chip' ? 4 : 2.6, ['#d8d4c8', '#c8a040', '#8a3a2a'][ri % 3]); } });
  for (let j = -3; j <= 3; j += 2) vehicle(t[0] - 2.6, t[2] + j * 4.6 + 1, Math.PI / 2, 2, ['#a83a2a', '#2f5a8a', '#d8d4c8', '#3a3a3e'][(j + 3) / 2]);
  // the cloud company's security fence and gate lights; a water tower and playing field by the town
  for (let x = d[0] - 20; x < d[0] + 20; x += 1.2) sc.cyl([x, 0, d[2] + 16], .04, 0, 1.2, { color: '#8a8a8a' }, { seg: 4, shadow: false });
  [-2, 2].forEach(dx => sc.box([d[0] + dx - .2, 2, d[2] + 16], [d[0] + dx + .2, 2.4, d[2] + 16.4], { color: '#bfe8ff', emissive: 1.4 }, { shadow: false }));
  sc.cyl([t[0] + 20, 0, t[2] + 10], .25, 0, 7, { color: '#8a8a90' }, { seg: 6 }); sc.cyl([t[0] + 20, 7, t[2] + 10], 1.6, 7, 9.2, { color: '#a8b0b8', gloss: .3 }, { seg: 14 });
  sc.quad([t[0] - 22, .02, t[2] + 2], [t[0] - 14, .02, t[2] + 2], [t[0] - 14, .02, t[2] - 8], [t[0] - 22, .02, t[2] - 8], { color: '#4a6a3a', outline: false }, { bias: .01 });
  return sc;
}
"""
CHAIN_LIGHT = ("const L = { sky: '#4a5a8a', ground: '#1e2a22', ambient: .9, sun: { dir: [-.45, .75, .5], intensity: .55, color: '#a8bce8' },"
               " fog: { color: '#18223a', near: 90, far: 300, max: .5 }, shadowOpacity: .38, shadowColor: '#05060c' };")


# ── w3 · a fictional online store's packing floor, 1999 (lit) / 2001 (dark) ─────────────────────────────────────────
FLOOR_BOARD = ([-3.05, 7.75, -7.94], [3.05, 5.75, -7.94])     # share-price board face: top-left, bottom-right
FLOOR_LAMPS = [[s * 4.5, 8.3, z] for z in range(6, -58, -8) for s in (-1, 1)]
FLOOR = HELPERS + r"""
function floor(sc, o) {
  o = o || {}; const dark = !!o.dark, r = H.rnd(31);
  const conc = { color: '#9a968c' }, wall = { color: '#8a8478' }, steel = { color: '#3a5f86' }, truss = { color: '#5a5e66' };
  // concrete slab in strips (sorting), painted aisle lines, the walls and roof
  H.zs(16, -62).forEach(([a, b]) => { sc.box([-14, -.2, b], [14, 0, a], conc, { shadow: false });
    [-2.2, 2.2].forEach(x => sc.box([x - .08, 0, b], [x + .08, .005, a], { color: '#d8b23a' }, { shadow: false, bias: .02 })); });
  sc.quad([-14, 0, -62], [14, 0, -62], [14, 10, -62], [-14, 10, -62], wall);
  H.zs(16, -62).forEach(([a, b]) => { sc.quad([-14, 0, a], [-14, 0, b], [-14, 10, b], [-14, 10, a], wall, { allowBack: true });
    sc.quad([14, 0, b], [14, 0, a], [14, 10, a], [14, 10, b], wall, { allowBack: true });
    sc.quad([-14, 10, a], [14, 10, a], [14, 10, b], [-14, 10, b], { color: '#2e3038' }, { allowBack: true, shadow: false }); });
  // wall panels ribs and a band of high windows (dark outside before dawn / at night)
  for (let z = 14; z > -62; z -= 4) [-13.98, 13.98].forEach(x => sc.box([x - .04, 0, z - .1], [x + .04, 10, z + .1], { color: '#767064' }, { shadow: false, bias: .02 }));
  for (let z = 12; z > -60; z -= 8) [-13.97, 13.97].forEach(x => sc.box([x - .02, 7.6, z - 3], [x + .02, 8.8, z], { color: dark ? '#1a2030' : '#c8d8e8', emissive: dark ? 0 : .4 }, { shadow: false, bias: .03 }));
  // columns and roof trusses
  for (let z = 10; z > -60; z -= 8) { [-6.5, 6.5].forEach(x => sc.box([x - .18, 0, z - .18], [x + .18, 10, z + .18], steel));
    sc.box([-14, 9.2, z - .12], [14, 9.45, z + .12], truss, { shadow: false }); sc.box([-14, 8.5, z - .1], [14, 8.65, z + .1], truss, { shadow: false });
    for (let x = -13; x < 13; x += 2) sc.box([x, 8.6, z - .06], [x + .1, 9.3, z + .06], truss, { shadow: false }); }
  // shelving bays both sides, loaded with cartons (some gaps)
  for (let z = 8; z > -50; z -= 8) for (const s of [-1, 1]) {
    const x0 = s < 0 ? -13.2 : 8.4, x1 = s < 0 ? -8.4 : 13.2;
    for (const y of [0, 2.2, 4.4]) sc.box([x0, y + 1.95, z - 6.6], [x1, y + 2.05, z - .4], { color: '#c0602a' }, { shadow: false });
    [x0, x1].forEach(x => [z - .4, z - 6.6].forEach(zz => sc.box([x - .06, 0, zz - .06], [x + .06, 6.6, zz + .06], { color: '#2f5a8a' }, { shadow: false })));
    for (const y of [0, 2.2, 4.4]) for (let k = 0; k < 4; k++) if (r() > (dark ? .45 : .12)) {
      const w = .9 + r() * .3, h = .8 + r() * .6, zz = z - .8 - k * 1.5;
      sc.box([x0 + .2 + r() * .3, y ? y - .15 : 0, zz - w], [x0 + 1.3 + r() * .3, (y ? y - .15 : 0) + h, zz], { color: r() < .5 ? '#b88e5a' : '#a8804e' }); }
  }
  // the conveyor line down the middle: frame, belt, rollers, legs; packing tables beside it
  H.zs(12, -54).forEach(([a, b]) => { sc.box([-.75, .85, b], [.75, .95, a], { color: '#2a2c30' }, { shadow: false }); sc.box([-.8, .7, b], [-.7, 1.02, a], { color: '#8a9098' }); sc.box([.7, .7, b], [.8, 1.02, a], { color: '#8a9098' }); });
  for (let z = 12; z > -54; z -= 3) [-.65, .65].forEach(x => sc.box([x - .05, 0, z - .05], [x + .05, .8, z + .05], { color: '#5a5e66' }, { shadow: false }));
  for (let z = 6; z > -44; z -= 12) [-1, 1].forEach(s => { const x = s * 2.9;
    sc.box([x - 1, .9, z - 1.8], [x + 1, 1.0, z], { color: '#c8b088' }); [[-.9, -.1], [.9, -1.7]].forEach(([dx, dz]) => sc.box([x + dx - .05, 0, z + dz - .05], [x + dx + .05, .9, z + dz + .05], { color: '#5a5e66' }, { shadow: false }));
    sc.box([x - .7, 1.0, z - 1.4], [x - .1, 1.4, z - .9], { color: '#b88e5a' });
    sc.cyl([x + .5, 1.0, z - .6], .14, 1.0, 1.08, { color: '#c8a060' }, { seg: 10, shadow: false }); });
  // dock doors at the far end: two open, daylight / night beyond; a delivery van backed into one
  [[-5, true], [0, false], [5, true]].forEach(([x, open]) => {
    sc.quad([x - 2, 0, -61.9], [x + 2, 0, -61.9], [x + 2, 4.4, -61.9], [x - 2, 4.4, -61.9], open ? { color: dark ? '#2a3450' : '#f6e8c8', emissive: dark ? .3 : 1.2 } : { color: '#6a6e76' }, { bias: .05 });
    if (!open) for (let y = .4; y < 4.4; y += .45) sc.box([x - 2, y, -61.88], [x + 2, y + .04, -61.86], { color: '#4a4e56' }, { shadow: false, bias: .06 }); });
  sc.box([-6.6, .35, -61.5], [-3.4, 3.4, -55.2], { color: '#e8e4dc', gloss: .2 }); sc.box([-6.62, 1.7, -55.22], [-3.38, 2.3, -55.18], { color: '#2f7d5b' }, { shadow: false, bias: .05 });
  [-56.4, -60.2].forEach(zz => [-6.5, -3.5].forEach(x => sc.wheel([x, .42, zz], .42, .3, 'x', { color: '#1c1c1e' })));
  // pallets and a pallet jack in the aisle
  sc.box([3.2, 0, -8], [4.4, .15, -6.8], { color: '#a8804e' }); sc.box([3.3, .15, -7.9], [4.3, 1.1, -6.9], { color: '#b88e5a' });
  sc.box([-4.6, 0, -20], [-3.4, .12, -18.4], { color: '#c0602a' }); sc.box([-4.1, .12, -18.4], [-3.9, 1.2, -18.2], { color: '#2a2a2a' });
  // the share-price board hung from the trusses over the line (its numbers are live, drawn over the plate)
  sc.box([-3.2, 5.6, -8.25], [3.2, 7.9, -7.95], { color: '#141820' }); sc.box([-3.3, 5.5, -8.3], [3.3, 5.6, -7.9], { color: '#8a9098' }, { shadow: false });
  [-2.6, 2.6].forEach(x => sc.box([x - .03, 7.9, -8.12], [x + .03, 9.2, -8.08], { color: '#5a5e66' }, { shadow: false }));
  // overhead lamps (fixtures; lit ones glow)
  for (let z = 6; z > -58; z -= 8) for (const s of [-1, 1]) { const x = s * 4.5, y = 8.3, on = !dark || z < -40; sc.box([x - 1.1, y, z - .3], [x + 1.1, y + .18, z + .3], { color: on ? '#fff3d0' : '#3a3c42', emissive: on ? 1.3 : 0 }, { shadow: false }); }
  return sc;
}
"""
FLOOR_LIGHT = ("const L = { sky: '#9a9a96', ground: '#4a4640', ambient: .7, points: " + str([{"pos": [x, 7.9, z], "color": "#fff0cc", "intensity": 1.5, "range": 13} for x, _, z in FLOOR_LAMPS])
               .replace("'", '"') + ", fog: { color: '#3a3a40', near: 45, far: 120, max: .35 }, shadowOpacity: .28 };")
FLOOR_LIGHT_DARK = ("const L = { sky: '#5a6070', ground: '#262628', ambient: .64, points: " + str([{"pos": [x, 7.9, z], "color": "#fff0cc", "intensity": 1.5, "range": 13} for x, _, z in FLOOR_LAMPS if z < -40] + [{"pos": [-5, 3, -60], "color": "#a8b8e0", "intensity": 1.2, "range": 16}])
                    .replace("'", '"') + ", fog: { color: '#1a1c24', near: 30, far: 100, max: .5 }, shadowOpacity: .32 };")
