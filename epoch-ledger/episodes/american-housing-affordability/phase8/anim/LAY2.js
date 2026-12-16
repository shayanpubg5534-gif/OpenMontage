// Phase 8 · LAY2 · Act 1, sequence E, redesigned: "It isn't the same house, or built in the same places." (115.7 to 170.4 s)
// Revision 5.2 narration (locked). Units: 1 = 1 foot. No people. LAY.js (the string layout) is kept unchanged.
//   e1  115.7  Match cut from D: the same folding rule, overhanging the end of a bunk of studs the way it overhung the
//              table. The camera cranes up and back: a 2014-size timber frame, a 1981-size frame beside it, and the
//              edge of a new subdivision (lots at different stages, open field beyond) on "built in the same places".
//   e2  119.9  Eye-height dolly through the 1981 frame's front door (52 x 30 ft = 1,560 sq ft, one level). On "to" the
//              cut on motion lands at the same step inside the 2014 frame (63.15 x 40 ft = 2,526 sq ft): the room goes on.
//              Three chalk lines snap the 1981 footprint onto the 2014 subfloor, and "1981" is written in crayon at its back line.
//   e3  128.8  Both frames from above with their figures; "shrinking since" is a card line only (no figure narrated).
//              A low glide over the 2014 subfloor to a steel framing square; a carpenter's pencil draws one square
//              foot; a tag drops into it on "rose": +38%, median price per square foot, 2020 to 2025.
//   e4  143.4  Three short shots: a bunk of studs empties in a time-lapse while a wall is tilted up next door (cost
//              to build); a survey pin, and marking paint running down the lot line between the two houses (land);
//              close on an interest list filling with names, then a pull back to the builder's sign ("lots 12 to 30") on
//              "the homes available" (competition). Then all three in one view from across the street.
//   e5  157.4  The price tag hangs in the 2014 frame's front door: 2.7 years of household income in 1970, turned to
//              4.8 for 2025. Hard cut to T7 at 170.4.
// R2 (after the styleframe review): a richer site (sky with high cloud, graded ground with ruts, stone entrances, offcuts,
//   a subfloor stack and sawhorses; lumber in six grades and tints, twisted studs, kicker braces; warmer low sun, cooler fill,
//   aerial haze, a print-like curve, no shallow focus on wide or aerial shots). The 1981 footprint is hatched over a pale wash
//   and its lines throw chalk dust; on "shrinking" an orange line marks the 2025 median (2,194 sq ft, the 2014 outline scaled
//   by the square root of 2194/2526 about the front center), labeled "2025" in crayon, with no figure on screen. The square
//   foot moves onto bare subfloor behind the 1981 line; a tag reading $112 (2020) flutters into it, the pencil strikes it and
//   writes $155 (2025); one card leads with +38%. e4a is a time-lapse (bunk empties in jumps, sun swings) before the wall is
//   walked up. e5 opens on the whole 2014 frame and pushes in; tag and card read "whole price" in years of household income.
// The frames are illustrative: median floor areas laid out on one level, not measured houses.
// Figures: Census Bureau, Characteristics of New Housing (median floor area of new single-family homes sold: 1,560 sq ft
// in 1981, 2,526 in 2014; median sales price per sq ft 112.47 in 2020, 154.79 in 2025); New Residential Sales; CPS ASEC H-5.
import { THREE, world, postChain, ease, ease3, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, wfindEnd, K, breathe } from '../../phase7/anim/rt.js';
import { std, mesh, box, paper, paperTex, rng, contact } from '../../phase6b/keyframes/lib.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { makeRule } from '../../phase7c/anim/rule.js';

const SFX = [];
const W1 = (k, w, n = 0) => wfind(k, w, n), W1e = (k, w, n = 0) => wfindEnd(k, w, n);
const CARD = 'position:absolute;background:rgba(250,246,238,.93);border-radius:10px;box-shadow:0 4px 18px rgba(30,30,40,.16);padding:12px 20px 14px;color:#1d2430';
// R3 camera moves (as in WIN2): a glide is one move with eased ends and a steady middle (no keyframe braking);
// gpath holds and moves between framings with it, the position on a gentle bezier (key.bow lifts its middle)
const glide = (u, rin = .3, rout = .4) => { u = clamp(u); const A = 1 - (rin + rout) / 2; let d;
  if (u < rin) d = u / 2 - rin / (2 * Math.PI) * Math.sin(Math.PI * u / rin);
  else if (u <= 1 - rout) d = rin / 2 + (u - rin);
  else { const v = 1 - u; d = A - (v / 2 - rout / (2 * Math.PI) * Math.sin(Math.PI * v / rout)); }
  return d / A; };
function gpath(keys) {
  const n = keys.length;
  return t => { let i = 0; while (i < n - 1 && t >= keys[i + 1].t) i++;
    const A = keys[i]; if (i === n - 1 || t <= keys[0].t) { const K0 = t <= keys[0].t ? keys[0] : A; return { p: V(...K0.p), l: V(...K0.l), fov: K0.fov ?? 32, s: 1 }; }
    const B = keys[i + 1], s = glide((t - A.t) / (B.t - A.t), B.rin ?? .3, B.rout ?? .4), bw = V(...(B.bow || [0, 0, 0]));
    const pa = V(...A.p), pb = V(...B.p), c1 = pa.clone().lerp(pb, 1 / 3).add(bw), c2 = pa.clone().lerp(pb, 2 / 3).add(bw), q = 1 - s;
    const p = pa.multiplyScalar(q * q * q).addScaledVector(c1, 3 * q * q * s).addScaledVector(c2, 3 * q * s * s).addScaledVector(pb, s * s * s);
    // aim: by default the look point slides between the keys; with B.dir the view direction turns at a steady share of the
    // move instead (for a crane that starts a foot from its subject, where a sliding look point would whip the view round)
    if (B.dir) { const dA = V(...A.l).sub(V(...A.p)), dB = V(...B.l).sub(V(...B.p)), rA = dA.length(), rB = dB.length(); dA.normalize(); dB.normalize();
      const q = new THREE.Quaternion().slerp(new THREE.Quaternion().setFromUnitVectors(dA, dB), s), dir = dA.clone().applyQuaternion(q);
      return { p, l: p.clone().addScaledVector(dir, lerp(rA, rB, s)), fov: lerp(A.fov ?? 32, B.fov ?? 32, s), s }; }
    return { p, l: V(...A.l).lerp(V(...B.l), s), fov: lerp(A.fov ?? 32, B.fov ?? 32, s), s }; };
}
const lead = (ax, ay, bx, by, a, col = '#2a2f3a') => a > .001 ? `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;opacity:${a.toFixed(3)}"><path d="M${ax} ${ay} L${bx} ${by}" stroke="${col}" stroke-width="3" fill="none"/><circle cx="${ax}" cy="${ay}" r="7" fill="${col}"/></svg>` : '';
const onScreen = (q, m = 40) => q.z < 1 && q.x > -m && q.x < 1920 + m && q.y > -m && q.y < 1080 + m;
const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const ctex = (c, rep, lin) => { const T = new THREE.CanvasTexture(c); T.colorSpace = lin ? THREE.NoColorSpace : THREE.SRGBColorSpace; T.anisotropy = 16; if (rep) { T.wrapS = T.wrapT = THREE.RepeatWrapping; T.repeat.set(...rep); } return T; };

// time-parameterised camera path (as in WIN2): cubic Hermite through keys {t, p, l, fov, v?, vl?, hold?}
function tPath(keys) {
  const n = keys.length, T = keys.map(k => k.t), P = keys.map(k => V(...k.p)), L = keys.map(k => V(...k.l)), F = keys.map(k => k.fov ?? 34);
  const tanV = (A, vk) => A.map((a, i) => { if (keys[i][vk]) return V(...keys[i][vk]); if (i === 0 || i === n - 1 || keys[i].hold) return V(0, 0, 0);
    return A[i + 1].clone().sub(A[i - 1]).multiplyScalar(1 / (T[i + 1] - T[i - 1])); });
  const mP = tanV(P, 'v'), mL = tanV(L, 'vl'), mF = F.map((f, i) => (i === 0 || i === n - 1 || keys[i].hold) ? 0 : (F[i + 1] - F[i - 1]) / (T[i + 1] - T[i - 1]));
  const H = s => { const s2 = s * s, s3 = s2 * s; return [2 * s3 - 3 * s2 + 1, s3 - 2 * s2 + s, -2 * s3 + 3 * s2, s3 - s2]; };
  return t => { if (n === 1 || t <= T[0]) return { p: P[0].clone(), l: L[0].clone(), fov: F[0] }; if (t >= T[n - 1]) return { p: P[n - 1].clone(), l: L[n - 1].clone(), fov: F[n - 1] };
    let i = 0; while (i < n - 2 && t > T[i + 1]) i++; const h = T[i + 1] - T[i], [a, b, c, d] = H((t - T[i]) / h);
    const hv = (A, M) => A[i].clone().multiplyScalar(a).addScaledVector(M[i], b * h).addScaledVector(A[i + 1], c).addScaledVector(M[i + 1], d * h);
    return { p: hv(P, mP), l: hv(L, mL), fov: F[i] * a + mF[i] * b * h + F[i + 1] * c + mF[i + 1] * d * h }; };
}

// ───────── materials drawn on canvases ─────────
// spruce-pine-fir: pale, planed, long grain, the odd knot and an inked grade mark; four variants so neighbours differ
function lumberTex(seed) { const c = cv(256, 2048), g = c.getContext('2d'), r = rng(seed);
  const base = [[226, 197, 146], [208, 176, 128], [230, 208, 160], [203, 174, 134], [218, 186, 140], [196, 170, 132]][seed % 6]; g.fillStyle = `rgb(${base})`; g.fillRect(0, 0, 256, 2048);
  // broad tone drift along the board (heartwood streaks, sap stain), then weathering: gray rain marks and dark handling smudges
  for (let i = 0; i < 6; i++) { const y = r() * 2048, hh = 200 + r() * 700, gr = g.createLinearGradient(0, y, 0, y + hh), c2 = r() < .5 ? '170,120,70' : '235,215,170'; gr.addColorStop(0, `rgba(${c2},0)`); gr.addColorStop(.5, `rgba(${c2},${.08 + r() * .1})`); gr.addColorStop(1, `rgba(${c2},0)`); g.fillStyle = gr; g.fillRect(0, y, 256, hh); }
  if (seed % 3 === 1) for (let i = 0; i < 5; i++) { const y = r() * 2048, rg = g.createRadialGradient(128, y, 0, 128, y, 80 + r() * 160); rg.addColorStop(0, 'rgba(120,124,128,.16)'); rg.addColorStop(1, 'rgba(120,124,128,0)'); g.fillStyle = rg; g.fillRect(0, y - 260, 256, 520); }
  for (let i = 0; i < 3; i++) { const y = r() * 2048, rg = g.createRadialGradient(60 + r() * 140, y, 0, 60 + r() * 140, y, 20 + r() * 40); rg.addColorStop(0, 'rgba(70,50,34,.14)'); rg.addColorStop(1, 'rgba(70,50,34,0)'); g.fillStyle = rg; g.fillRect(0, y - 80, 256, 160); }
  for (let y = 0; y < 2048; y += 9 + r() * 7) { g.fillStyle = `rgba(255,248,230,${.015 + r() * .03})`; g.fillRect(0, y, 256, 2); }
  for (let i = 0; i < 14; i++) { g.fillStyle = `rgba(${150 + r() * 30},${110 + r() * 20},60,${.04 + r() * .06})`; g.fillRect(r() * 256, 0, 10 + r() * 40, 2048); }
  for (let i = 0; i < 90; i++) { const x0 = r() * 256, a = .05 + r() * .12, amp = 2 + r() * 8, f = 200 + r() * 500, ph = r() * 9; g.strokeStyle = `rgba(${120 + r() * 30},${80 + r() * 20},40,${a})`; g.lineWidth = .6 + r() * 1.6;
    g.beginPath(); for (let y = 0; y <= 2048; y += 32) { const x = x0 + Math.sin(y / f + ph) * amp; y ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); }
  const nk = 1 + (r() * 3 | 0); for (let k = 0; k < nk; k++) { const kx = 40 + r() * 176, ky = 100 + r() * 1848, rx = 5 + r() * 10, ry = rx * (1.6 + r());
    for (let j = 6; j >= 0; j--) { g.fillStyle = `rgba(${120 - j * 6},${78 - j * 4},34,${.06 + .08 * (6 - j) / 6})`; g.beginPath(); g.ellipse(kx, ky, rx * (1 + j * .5), ry * (1 + j * .9), 0, 0, 7); g.fill(); }
    g.fillStyle = 'rgba(78,46,20,.75)'; g.beginPath(); g.ellipse(kx, ky, rx * .7, ry * .6, 0, 0, 7); g.fill(); }
  if (seed % 2 === 0) { g.save(); g.translate(150, 500 + r() * 1000); g.rotate(-Math.PI / 2); g.fillStyle = 'rgba(46,48,70,.5)'; g.font = '700 34px Inter'; g.fillText('S-P-F  No.2', -100, -14); g.font = '600 26px Inter'; g.fillText('KD-HT · STUD', -96, 22); g.restore(); }
  return ctex(c); }
// end grain: growth rings from a pith off the board, saw marks; some ends carry mill paint
function endTex(seed) { const c = cv(256, 256), g = c.getContext('2d'), r = rng(seed); g.fillStyle = ['#d8b984', '#cfae78', '#dec08e', '#cba871'][seed % 4]; g.fillRect(0, 0, 256, 256);
  const cx = 128 + (r() < .5 ? -1 : 1) * (220 + r() * 300), cy = 128 + (r() - .5) * 500;
  for (let rad = 6; rad < 1000; rad += 6 + r() * 5) { g.strokeStyle = `rgba(140,96,50,${.07 + r() * .13})`; g.lineWidth = 1 + r() * 2; g.beginPath(); g.arc(cx, cy, rad, 0, 7); g.stroke(); }
  for (let i = 0; i < 50; i++) { g.strokeStyle = `rgba(255,240,210,${.04 + r() * .06})`; g.lineWidth = 2; const y = r() * 256; g.beginPath(); g.moveTo(0, y); g.lineTo(256, y + (r() - .5) * 24); g.stroke(); }
  // R3: more character from end to end: some faces hold the pith (boxed heart) with drying checks running out from it,
  // faint saw arcs, a gray-blue sap stain, and on two of the six a swipe of the mill's end paint
  if (seed % 3 === 0) { const px = 70 + r() * 116, py = 70 + r() * 116; for (let rad = 3; rad < 260; rad += 3 + r() * 4) { g.strokeStyle = `rgba(120,80,40,${.08 + r() * .14})`; g.lineWidth = 1 + r() * 1.6; g.beginPath(); g.arc(px, py, rad, 0, 7); g.stroke(); }
    g.fillStyle = 'rgba(90,56,28,.55)'; g.beginPath(); g.arc(px, py, 4, 0, 7); g.fill();
    for (let k = 0; k < 2 + (r() * 2 | 0); k++) { const a = r() * 6.28, L = 50 + r() * 90; g.strokeStyle = 'rgba(60,38,20,.6)'; g.lineWidth = 1.5 + r(); g.beginPath(); g.moveTo(px, py); g.lineTo(px + Math.cos(a) * L * .5 + (r() - .5) * 8, py + Math.sin(a) * L * .5); g.lineTo(px + Math.cos(a) * L, py + Math.sin(a) * L); g.stroke(); } }
  for (let i = 0; i < 4; i++) { g.strokeStyle = `rgba(255,236,200,${.05 + r() * .05})`; g.lineWidth = 3; g.beginPath(); g.arc(-300 + r() * 100, 128 + (r() - .5) * 200, 380 + i * 40, -.5, .5); g.stroke(); }
  if (seed % 4 === 1) { const rg = g.createRadialGradient(40 + r() * 170, 40 + r() * 170, 0, 128, 128, 160); rg.addColorStop(0, 'rgba(90,104,118,.28)'); rg.addColorStop(1, 'rgba(90,104,118,0)'); g.fillStyle = rg; g.fillRect(0, 0, 256, 256); }
  if (seed % 6 === 2 || seed % 6 === 5) { g.fillStyle = seed % 6 === 2 ? 'rgba(58,110,70,.78)' : 'rgba(160,52,40,.72)'; g.beginPath(); g.moveTo(0, 150 + r() * 40); g.bezierCurveTo(80, 120 + r() * 30, 170, 190 + r() * 30, 256, 140 + r() * 40); g.lineTo(256, 256); g.lineTo(0, 256); g.fill();
    for (let i = 0; i < 400; i++) { g.clearRect(r() * 256, 120 + r() * 136, 2 + r() * 3, 1 + r() * 2); } }
  const vg = g.createRadialGradient(128, 128, 40, 128, 128, 190); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(90,60,30,.18)'); g.fillStyle = vg; g.fillRect(0, 0, 256, 256);
  if (seed % 4 === 0) { g.fillStyle = 'rgba(70,120,96,.10)'; g.fillRect(0, 0, 256, 256); }
  return ctex(c); }
// oriented strand board, two 4 x 8 sheets per tile (seams staggered), nail lines on 16 in centers with blue chalk, ink marks
// R3: real strand board: straw-pale strands two to seven inches long laid in overlapping layers, a few darker bark strands,
// each strand with its own tone and a faint shaded edge (was finer, redder streaks that read as orange paint up close)
function osbTex() { const c = cv(2048, 2048), g = c.getContext('2d'), r = rng(19); g.fillStyle = '#bfa274'; g.fillRect(0, 0, 2048, 2048);
  for (let i = 0; i < 11000; i++) { const x = r() * 2048, y = r() * 2048, L = 50 + r() * 110, W = 12 + r() * 18, a = (r() - .5) * .55, k = r(), bark = r() < .05;
    const col = bark ? [118 + k * 30, 88 + k * 22, 58 + k * 16] : [188 + k * 46, 158 + k * 40, 108 + k * 42];
    g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = `rgba(${col[0] | 0},${col[1] | 0},${col[2] | 0},${.5 + r() * .4})`; g.beginPath(); g.moveTo(-L / 2, -W / 2); g.lineTo(L / 2, -W / 2 + (r() - .5) * 6); g.lineTo(L / 2 - 4, W / 2); g.lineTo(-L / 2 + 3, W / 2 + (r() - .5) * 5); g.closePath(); g.fill();
    g.strokeStyle = 'rgba(96,70,40,.16)'; g.lineWidth = 1.4; g.stroke(); g.restore(); }
  for (let i = 0; i < 1300; i++) { g.fillStyle = `rgba(100,66,32,${.12 + r() * .16})`; g.save(); g.translate(r() * 2048, r() * 2048); g.rotate((r() - .5) * .6); g.fillRect(0, 0, 14 + r() * 40, 3 + r() * 4); g.restore(); }
  const px = 256; // px per foot
  for (let x = 0; x < 2048; x += px * 4 / 3) { g.strokeStyle = 'rgba(70,110,170,.22)'; g.lineWidth = 3; g.beginPath(); g.moveTo(x + 4, 0); g.lineTo(x + 6, 2048); g.stroke();
    for (let y = 30; y < 2048; y += px / 2) { g.fillStyle = 'rgba(60,62,66,.85)'; g.beginPath(); g.arc(x + 5, y + (r() - .5) * 6, 4.5, 0, 7); g.fill(); g.fillStyle = 'rgba(210,210,215,.5)'; g.beginPath(); g.arc(x + 4, y - 1, 1.6, 0, 7); g.fill(); } }
  g.fillStyle = 'rgba(50,30,14,.6)'; g.fillRect(0, 0, 2048, 5); g.fillRect(0, 1024, 2048, 5); g.fillRect(0, 0, 5, 1024); g.fillRect(1024, 1024, 5, 1024);
  g.save(); g.fillStyle = 'rgba(60,70,120,.4)'; g.font = '700 46px Inter'; for (const [x, y] of [[300, 420], [1300, 1520]]) { g.fillText('RATED SUBFLOOR', x, y); g.font = '600 38px Inter'; g.fillText('23/32 IN · 24 OC · EXPOSURE 1', x, y + 50); g.font = '700 46px Inter'; } g.restore();
  for (let i = 0; i < 18; i++) { const x = r() * 2048, y = r() * 2048, rg = g.createRadialGradient(x, y, 0, x, y, 60 + r() * 120); rg.addColorStop(0, 'rgba(90,70,50,.10)'); rg.addColorStop(1, 'rgba(90,70,50,0)'); g.fillStyle = rg; g.fillRect(x - 200, y - 200, 400, 400); }
  return c; }
// concrete: form-board seams and tie holes
// R3: the 1981 frame stands on plywood (pale veneer, long grain, football patches, a grade stamp); the 2014 frame on OSB.
// The two subfloors make the cut between the frames read at a glance
function plyTex() { const c = cv(2048, 2048), g = c.getContext('2d'), r = rng(23); g.fillStyle = '#d8bf8a'; g.fillRect(0, 0, 2048, 2048);
  for (let sh = 0; sh < 4; sh++) { const x0 = (sh % 2) * 1024, y0 = (sh >> 1) * 1024, tone = (r() - .5) * 22; g.fillStyle = `rgba(${tone > 0 ? '255,240,210' : '120,90,50'},${Math.abs(tone) / 160})`; g.fillRect(x0, y0, 1024, 1024);
    for (let k = 0; k < 70; k++) { const y = y0 + r() * 1024, amp = 8 + r() * 60, ph = r() * 6.3, fr = .002 + r() * .004, a = .05 + r() * .12;
      g.strokeStyle = `rgba(${150 + r() * 30 | 0},${108 + r() * 24 | 0},${60 + r() * 20 | 0},${a})`; g.lineWidth = 1 + r() * 4; g.beginPath();
      for (let x = 0; x <= 1024; x += 16) { const yy = y + amp * Math.sin(ph + x * fr) + 6 * Math.sin(x * .03 + k); x ? g.lineTo(x0 + x, yy) : g.moveTo(x0, yy); } g.stroke(); }
    for (let k = 0; k < 5; k++) { const px = x0 + 80 + r() * 860, py = y0 + 80 + r() * 860; g.fillStyle = 'rgba(206,182,128,.9)'; g.beginPath(); g.ellipse(px, py, 46, 15, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(120,90,50,.35)'; g.lineWidth = 2; g.stroke(); } }
  const px = 256; for (let x = 0; x < 2048; x += px * 4 / 3) for (let y = 30; y < 2048; y += px / 2) { g.fillStyle = 'rgba(60,62,66,.8)'; g.beginPath(); g.arc(x + 5, y + (r() - .5) * 6, 4.5, 0, 7); g.fill(); }
  g.fillStyle = 'rgba(60,40,20,.55)'; g.fillRect(0, 0, 2048, 5); g.fillRect(0, 1024, 2048, 5); g.fillRect(0, 0, 5, 2048); g.fillRect(1024, 0, 5, 2048);
  g.fillStyle = 'rgba(40,40,40,.45)'; for (const [x, y] of [[260, 520], [1290, 1560]]) { g.font = '700 44px Inter'; g.fillText('C-D PLUGGED', x, y); g.font = '600 36px Inter'; g.fillText('EXTERIOR GLUE · 23/32 IN', x, y + 46); }
  return c; }
function concTex() { const c = cv(1024, 256), g = c.getContext('2d'), r = rng(3); g.fillStyle = '#b3aea3'; g.fillRect(0, 0, 1024, 256);
  for (let i = 0; i < 9000; i++) { const v = (r() - .5) * 40; g.fillStyle = v > 0 ? `rgba(255,255,250,${v / 255})` : `rgba(40,40,40,${-v / 255})`; g.fillRect(r() * 1024, r() * 256, 1 + r() * 3, 1 + r() * 2); }
  for (let x = 0; x < 1024; x += 256) { g.fillStyle = 'rgba(80,80,80,.25)'; g.fillRect(x, 0, 2, 256); for (const y of [70, 180]) { g.fillStyle = 'rgba(60,60,60,.6)'; g.beginPath(); g.arc(x + 128, y, 5, 0, 7); g.fill(); } }
  g.fillStyle = 'rgba(70,60,50,.25)'; g.fillRect(0, 226, 1024, 30); return ctex(c, [1, 1]); }
// a soft detail texture (linear data, mean about .5) multiplied into big ground maps at a much finer repeat
function detailTex(seed, amp = 60) { const c = cv(1024, 1024), g = c.getContext('2d'), r = rng(seed); g.fillStyle = 'rgb(128,128,128)'; g.fillRect(0, 0, 1024, 1024);
  for (let i = 0; i < 40000; i++) { const v = 128 + (r() - .5) * amp; g.fillStyle = `rgb(${v | 0},${v | 0},${v | 0})`; g.fillRect(r() * 1024, r() * 1024, 1 + r() * 4, 1 + r() * 3); }
  for (let i = 0; i < 2500; i++) { const v = 128 + (r() - .5) * amp * 1.6; g.fillStyle = `rgb(${v | 0},${v | 0},${v | 0})`; g.beginPath(); g.arc(r() * 1024, r() * 1024, 1 + r() * 4, 0, 7); g.fill(); }
  return ctex(c, null, true); }
function detailMat(map, det, rep, o = {}) { const m = std({ map, roughness: .97, ...o }); m.onBeforeCompile = sh => { sh.uniforms.detMap = { value: det }; sh.uniforms.detRep = { value: rep };
  sh.fragmentShader = 'uniform sampler2D detMap; uniform float detRep;\n' + sh.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\n  diffuseColor.rgb *= texture2D(detMap, vMapUv * detRep).rgb * 2.0;'); }; return m; }

export default async function () {
  await document.fonts.load('800 60px Inter'); await document.fonts.load('600 40px Inter'); await document.fonts.load('800 60px Fraunces');
  const w = await world({ fov: 34, exposure: .9, envIntensity: .38 });
  const sc = w.scene; w.camera.near = .05; w.camera.far = 3000;
  sc.fog = new THREE.Fog('#d9d3c6', 45, 1500);   // a little aerial haze from 50 ft out: the far frames and the field fall back

  // ───────── timing ─────────
  const T0 = K('c1_05.1').s - .2, tSame = W1('c1_05.1', 'same'), tPlaces = W1('c1_05.1', 'places.');
  const tNew = K('c1_05.2').s, tFifteen = W1('c1_05.2', 'fifteen'), t1981 = W1('c1_05.2', '1981'), tTo = W1('c1_05.2', 'to'), t2500 = W1('c1_05.2', '2,500'), t2014 = W1('c1_05.2', '2014.');
  const tShr = W1('c1_05.3', 'shrinking'), t2020 = W1('c1_05.3', '2020'), tMed = W1('c1_05.3', 'median'), tPrice = W1('c1_05.3', 'price'), tSq = W1('c1_05.3', 'square'), tRose = W1('c1_05.3', 'rose'), t38 = W1('c1_05.3', '38%.');
  const tBeyond = K('c1_06b.1').s, tAnew = W1('c1_06b.1', 'a'), tBuild = W1('c1_06b.1', 'build,'), tWhat2 = W1('c1_06b.1', 'what', 1), tLand = W1('c1_06b.1', 'land'), tAnd = W1('c1_06b.1', 'and');
  const tComp = W1('c1_06b.1', 'competing'), tAvail = W1('c1_06b.1', 'available'), tAny = K('c1_06b.2').s, tPush = W1('c1_06b.2', 'push'), tFilm = W1('c1_06b.2', 'film');
  const tPay = K('c1_07.1').s, t27 = W1('c1_07.1', '2.7'), t1970 = W1('c1_07.1', '1970,'), t48 = W1('c1_07.1', '4.8'), t2025 = W1('c1_07.1', '2025.'), END = K('c1_08.1').s - .2;
  // R3 retiming: e1 runs on to "1,560" (121.3), the walk enters the 1981 frame there and stays in the 2014 frame until
  // "They've" (131.0); the aerial is the 2.1 s of "They've been shrinking since"
  // shots: e1 match and crane, e2a 1981 dolly, e2b 2014 dolly, e3a both from above, e3b the square foot, e4a bunk, e4b pin, e4c sign, e4d all three, e5 door tag
  const S2a = tFifteen - .05, S2b = tTo, S3a = K('c1_05.3').s - .08, S3b = t2020 - .1, S4a = tAnew - .02, S4b = tWhat2 - .04, S4c = tAnd - .02, S4d = tAny - .05, S5 = tPay - .2;
  const tWL = tBuild - .01, tR0 = tWL - 2.2;   // R3: the wall next door lands on "build," after a 2.2 s raise
  const shotOf = t => t < S2a ? 'e1' : t < S2b ? 'e2a' : t < S3a ? 'e2b' : t < S3b ? 'e3a' : t < S4a ? 'e3b' : t < S4b ? 'e4a' : t < S4c ? 'e4b' : t < S4d ? 'e4c' : t < S5 ? 'e4d' : 'e5';

  // ───────── sky, haze, distant trees, ground ─────────
  { const c = cv(4096, 1024), g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 1024), r = rng(61);
    gr.addColorStop(0, '#4f74a6'); gr.addColorStop(.25, '#7f9ec2'); gr.addColorStop(.42, '#b9c6d2'); gr.addColorStop(.485, '#e3dccd'); gr.addColorStop(.5, '#eed9b9'); gr.addColorStop(.53, '#d6cab9'); gr.addColorStop(1, '#bfb2a0'); g.fillStyle = gr; g.fillRect(0, 0, 4096, 1024);
    // the sun's side of the sky is warmer and brighter (sun azimuth at u = .357, 21 degrees up)
    const su = .357 * 4096, sv = 368; for (const dx of [-4096, 0, 4096]) { const rg = g.createRadialGradient(su + dx, sv, 0, su + dx, sv, 1500); rg.addColorStop(0, 'rgba(255,236,200,.55)'); rg.addColorStop(.25, 'rgba(255,226,186,.22)'); rg.addColorStop(1, 'rgba(255,226,186,0)'); g.fillStyle = rg; g.fillRect(su + dx - 1500, 0, 3000, 1024); }
    // thin altocumulus and cirrus streaks, flattened toward the horizon
    for (let i = 0; i < 520; i++) { const x = r() * 4096, y = 140 + Math.pow(r(), .7) * 340, k = (y - 140) / 340, rx = (30 + r() * 150) * (1 - k * .5), ry = rx * (.12 + .18 * (1 - k)), dxs = Math.min(Math.abs(x - su), 4096 - Math.abs(x - su)) / 2048;
      const a = (.05 + r() * .12) * (1 - k * .55), col = `${248 - dxs * 20 | 0},${240 - dxs * 14 | 0},${228 - dxs * 4 | 0}`;
      for (const dx of [-4096, 0, 4096]) { const rg = g.createRadialGradient(x + dx, y, 0, x + dx, y, rx); rg.addColorStop(0, `rgba(${col},${a})`); rg.addColorStop(1, `rgba(${col},0)`); g.save(); g.translate(x + dx, y); g.scale(1, ry / rx); g.translate(-x - dx, -y); g.fillStyle = rg; g.beginPath(); g.arc(x + dx, y, rx, 0, 7); g.fill(); g.restore(); } }
    for (let i = 0; i < 40; i++) { const x = r() * 4096, y = 90 + r() * 200, L = 200 + r() * 500; g.strokeStyle = `rgba(250,246,238,${.05 + r() * .07})`; g.lineWidth = 3 + r() * 8; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + L * .3, y - 10 - r() * 20, x + L * .7, y + r() * 20, x + L, y + (r() - .5) * 30); g.stroke(); }
    const sky = new THREE.Mesh(new THREE.SphereGeometry(2800, 64, 32), new THREE.MeshBasicMaterial({ map: ctex(c), side: THREE.BackSide, fog: false, depthWrite: false })); sky.renderOrder = -10; sc.add(sky); }
  { const TC = cv(4096, 512), tg = TC.getContext('2d'), rr = rng(23);
    const band = (col, base, amp, n, alpha) => { tg.fillStyle = col; tg.globalAlpha = alpha; for (let i = 0; i < n; i++) { const x = rr() * 4096, rad = 10 + rr() * amp, y = base - rr() * amp * 1.5; tg.beginPath(); tg.arc(x, y, rad, 0, 7); tg.fill(); tg.fillRect(x - rad * .9, y, rad * 1.8, 512 - y); } tg.globalAlpha = 1; };
    band('#aab0ad', 330, 34, 900, .55); band('#8f9a8e', 365, 36, 1100, .8); band('#76826f', 400, 30, 1200, .95); tg.fillStyle = '#76826f'; tg.fillRect(0, 410, 4096, 102);
    const T = ctex(TC); T.wrapS = THREE.RepeatWrapping; T.repeat.set(3, 1);
    const cyl = new THREE.Mesh(new THREE.CylinderGeometry(1500, 1500, 120, 96, 1, true), new THREE.MeshBasicMaterial({ map: T, transparent: true, side: THREE.BackSide, fog: false, depthWrite: false }));
    cyl.position.set(0, 52, 0); cyl.renderOrder = -9; sc.add(cyl); }
  const detD = detailTex(7, 70), detG = detailTex(8, 90);
  // the graded ground of the subdivision: big-scale tones, blade passes, tire tracks; fine grit from the detail map
  { const c = cv(2048, 2048), g = c.getContext('2d'), r = rng(11); g.fillStyle = '#b29674'; g.fillRect(0, 0, 2048, 2048);
    const P2 = (wx, wz) => [(wx + 200) * 2048 / 420, (wz + 200) * 2048 / 420];   // world feet to canvas pixels on the graded pad
    for (let i = 0; i < 1400; i++) { const x = r() * 2048, y = r() * 2048, rad = 14 + r() * 130, rg = g.createRadialGradient(x, y, 0, x, y, rad), k = r(); rg.addColorStop(0, `rgba(${k > .55 ? '212,190,152' : k > .25 ? '140,112,82' : '118,94,70'},${.1 + r() * .14})`); rg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = rg; g.fillRect(x - rad, y - rad, 2 * rad, 2 * rad); }
    // damp, darker soil where the frames shade it and along the stem walls
    for (const [hx, hz, hw2, hd2] of [[-46, 5, 26, 15], [22, 0, 31.6, 20], [-118, 5, 23, 15], [96, 2, 25, 17]]) { const [x0, y0] = P2(hx - hw2 - 4, hz - hd2 - 4), [x1, y1] = P2(hx + hw2 + 4, hz + hd2 + 4); g.strokeStyle = 'rgba(80,60,42,.22)'; g.lineWidth = 26; g.strokeRect(x0 + 13, y0 + 13, x1 - x0 - 26, y1 - y0 - 26); }
    for (let i = 0; i < 70; i++) { g.strokeStyle = `rgba(90,66,40,${.05 + r() * .06})`; g.lineWidth = 8 + r() * 16; const y = r() * 2048; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(700, y + (r() - .5) * 60, 1400, y + (r() - .5) * 60, 2048, y + (r() - .5) * 40); g.stroke(); }
    // tire ruts: a truck's in from the street to the bunk, a loader's across the front of the lots
    const rut = (pts, w2, a) => { for (const off of [-w2, w2]) { g.strokeStyle = `rgba(66,48,32,${a})`; g.lineWidth = 7; g.beginPath(); pts.forEach(([wx, wz], i) => { const [x, y] = P2(wx + off, wz); i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke();
      g.strokeStyle = `rgba(205,184,150,${a * .6})`; g.lineWidth = 2; g.beginPath(); pts.forEach(([wx, wz], i) => { const [x, y] = P2(wx + off + .5, wz); i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke(); } };
    rut([[56, 48], [55, 42], [52, 37], [49, 34.5]], 3, .28); rut([[-30, 48], [-31, 40], [-33, 30], [-36, 25]], 2.8, .22); rut([[-140, 30], [-80, 27.5], [-20, 28.5], [40, 26], [120, 28]], 2.6, .16);
    const dirt = detailMat(ctex(c), detD, 26);
    const pad = mesh(new THREE.PlaneGeometry(420, 420), dirt, 10, 0, 10, sc); pad.rotation.x = -Math.PI / 2; pad.castShadow = false; }
  { const c = cv(1024, 1024), g = c.getContext('2d'), r = rng(12); g.fillStyle = '#8e8a5a'; g.fillRect(0, 0, 1024, 1024);
    for (let i = 0; i < 1600; i++) { const x = r() * 1024, y = r() * 1024, rad = 8 + r() * 60, k = r(); g.fillStyle = `rgba(${k > .5 ? '170,158,104' : '96,104,62'},${.15 + r() * .2})`; g.beginPath(); g.arc(x, y, rad, 0, 7); g.fill(); }
    const fld = mesh(new THREE.PlaneGeometry(6000, 6000), detailMat(ctex(c, [8, 8]), detG, 120), 0, -.08, 0, sc); fld.rotation.x = -Math.PI / 2; fld.castShadow = false; }
  // weeds along the edges of the graded ground (instanced blades)
  { const geo = new THREE.ConeGeometry(.08, 1.1, 3), mat = std({ color: '#76784a', roughness: 1 }), N = 9000, im = new THREE.InstancedMesh(geo, mat, N), M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), r = rng(5); let k = 0;
    while (k < N) { const x = -200 + r() * 420, z = -420 + r() * 900; const inPad = x > -200 && x < 220 && z > -200 && z < 220; if (inPad && !(z < -64 || x < -170 || x > 190)) continue; if (z > 46 && z < 76) continue;
      e.set((r() - .5) * .6, r() * 6, (r() - .5) * .6); q.setFromEuler(e); const s = .5 + r() * 1.4; M.compose(V(x, .5 * s, z), q, V(s, s, s)); im.setMatrixAt(k++, M); } im.castShadow = false; im.receiveShadow = true; sc.add(im); }

  // the street, a curb and a sidewalk on the house side; it stops in raw ground to the left (the edge of the subdivision)
  const asph = std({ map: (() => { const c = cv(1024, 256), g = c.getContext('2d'), r = rng(8); g.fillStyle = '#505154'; g.fillRect(0, 0, 1024, 256); for (let i = 0; i < 30000; i++) { const v = (r() - .5) * 50; g.fillStyle = v > 0 ? `rgba(255,255,255,${v / 255})` : `rgba(0,0,0,${-v / 255})`; g.fillRect(r() * 1024, r() * 256, 1 + r() * 2, 1 + r() * 2); } return ctex(c, [24, 3]); })(), roughness: .92 });
  const concM = std({ map: (() => { const c = cv(512, 128), g = c.getContext('2d'), r = rng(4); g.fillStyle = '#c6c1b5'; g.fillRect(0, 0, 512, 128); for (let i = 0; i < 6000; i++) { const v = (r() - .5) * 30; g.fillStyle = v > 0 ? `rgba(255,255,255,${v / 255})` : `rgba(0,0,0,${-v / 255})`; g.fillRect(r() * 512, r() * 128, 1 + r() * 2, 1); } g.fillStyle = 'rgba(60,60,60,.35)'; for (let x = 0; x < 512; x += 102) g.fillRect(x, 0, 2, 128); return ctex(c, [50, 1]); })(), roughness: .85 });
  { const road = mesh(new THREE.PlaneGeometry(520, 28), asph, 130, .03, 61.5, sc); road.rotation.x = -Math.PI / 2; road.castShadow = false;
    box(520, .5, 1.0, concM, 130, .25, 47.0, sc).castShadow = false; const walk = mesh(new THREE.PlaneGeometry(520, 4.5), concM, 130, .06, 44.2, sc); walk.rotation.x = -Math.PI / 2; walk.castShadow = false;
    box(1.0, .5, 28, concM, 130, .25, 75.5, sc); const walk2 = mesh(new THREE.PlaneGeometry(520, 4.5), concM, 130, .06, 78.6, sc); walk2.rotation.x = -Math.PI / 2;
    // the end of the paving: barricade
    const bar = new THREE.Group(); sc.add(bar); bar.position.set(-128, 0, 61.5); const st = std({ map: (() => { const c = cv(512, 64), g = c.getContext('2d'); for (let i = 0; i < 16; i++) { g.fillStyle = i % 2 ? '#f2efe8' : '#d8602a'; g.beginPath(); g.moveTo(i * 32, 0); g.lineTo(i * 32 + 32, 0); g.lineTo(i * 32, 64); g.lineTo(i * 32 - 32, 64); g.fill(); } return ctex(c); })(), roughness: .6 });
    for (const y of [3.0, 4.4]) box(.15, .8, 20, st, 0, y, 0, bar); for (const z of [-9, 9]) box(.3, 5, .3, std({ color: '#d8d2c4' }), 0, 2.5, z, bar); }
  // street lights along the sidewalk
  for (const x of [-84, 118, 236]) { const g = new THREE.Group(); sc.add(g); g.position.set(x, 0, 45.8); mesh(new THREE.CylinderGeometry(.22, .3, 24, 10), std({ color: '#7d7f80', metalness: .6, roughness: .45 }), 0, 12, 0, g);
    const arm = box(.3, .3, 6, std({ color: '#7d7f80', metalness: .6, roughness: .45 }), 0, 23.8, 3, g); box(1.2, .4, 2, std({ color: '#5d5f60', metalness: .5, roughness: .4 }), 0, 23.6, 6, g); }
  // utility poles and wires along the back of the field
  { const pm = std({ color: '#6a5442', roughness: .9 }), xs = [-260, -110, 40, 190, 340]; for (const x of xs) { mesh(new THREE.CylinderGeometry(.5, .65, 38, 8), pm, x, 19, -190, sc); box(9, .5, .5, pm, x, 35, -190, sc); }
    const wm = std({ color: '#2b2b2b', roughness: .6 }); for (let i = 0; i < xs.length - 1; i++) for (const dx of [-4, 0, 4]) { const a = V(xs[i] + dx, 35.3, -190), b = V(xs[i + 1] + dx, 35.3, -190);
      const crv = new THREE.CatmullRomCurve3([a, a.clone().lerp(b, .25).add(V(0, -2.6, 0)), a.clone().lerp(b, .5).add(V(0, -3.6, 0)), a.clone().lerp(b, .75).add(V(0, -2.6, 0)), b]);
      const tb = mesh(new THREE.TubeGeometry(crv, 24, .06, 4), wm, 0, 0, 0, sc); tb.castShadow = false; } }

  // ───────── framing: every stick is an instance of one unit box (long axis y), in four lumber variants ─────────
  const LT = [0, 1, 2, 3, 4, 5].map(i => lumberTex(i + 6)), ET = [0, 1, 2, 3, 4, 5].map(i => endTex(i + 5)), NB = LT.length;
  // planed faces take a little sheen along the grain; the grain itself is a faint relief
  const sideM = LT.map(t => std({ map: t, roughness: .74, bumpMap: t, bumpScale: 1.1 })), endM = ET.map(t => std({ map: t, roughness: .86, bumpMap: t, bumpScale: 1.6 }));
  // per-board color: most fresh and pale, some warmer or pinker, a few gray from weather, the odd dark one
  const PAL = [[1, .98, .93, 5], [1, .93, .82, 3], [.97, .87, .78, 2], [.88, .87, .84, 2], [.84, .77, .66, 1]], PW = PAL.reduce((a, p) => a + p[3], 0);
  const tint = r => { let u = r() * PW, p = PAL[0]; for (const q of PAL) { if (u < q[3]) { p = q; break; } u -= q[3]; } const k = .9 + r() * .12; return new THREE.Color(p[0] * k, p[1] * k, p[2] * k); };
  const unit = new THREE.BoxGeometry(1, 1, 1);
  const Mx = new THREE.Matrix4(), Q = new THREE.Quaternion(), QX = new THREE.Quaternion().setFromAxisAngle(V(0, 0, 1), -Math.PI / 2), QZ = new THREE.Quaternion().setFromAxisAngle(V(1, 0, 0), Math.PI / 2);
  // a stick: center, axis ('y' upright, 'x' or 'z' lying), length, and its section (a: across, b: through; for lying sticks a is the height)
  // a stick may also carry its own quaternion (braces); upright studs get a slight twist, as real ones do
  function sticks() { const L = []; const add = (x, y, z, axis, len, a, b, q) => { if (len > .01) L.push([x, y, z, axis, len, a, b, q]); }; return { L, add }; }
  const QT = new THREE.Quaternion(), ET2 = new THREE.Euler();
  function build(L, parent, seed = 1) { const r = rng(seed), buckets = Array.from({ length: NB }, () => []); L.forEach(s => buckets[(r() * NB) | 0].push(s));
    return buckets.map((B, k) => { const im = new THREE.InstancedMesh(unit, [sideM[k], sideM[k], endM[k], endM[k], sideM[k], sideM[k]], Math.max(1, B.length)); im.count = B.length;
      B.forEach((s, i) => { const [x, y, z, axis, len, a, b, qq] = s; let q = qq || (axis === 'y' ? Q.identity() : axis === 'x' ? QX : QZ); const sc3 = axis === 'y' || axis === 'q' ? V(a, len, b) : axis === 'x' ? V(a, len, b) : V(b, len, a);
        if (axis === 'y' && len > 4) { ET2.set((r() - .5) * .004, (r() - .5) * .05, (r() - .5) * .004); q = QT.setFromEuler(ET2); }
        Mx.compose(V(x, y, z), q, sc3); im.setMatrixAt(i, Mx); im.setColorAt(i, tint(r)); });
      im.castShadow = im.receiveShadow = true; im.userData.list = B; parent.add(im); return im; }); }

  const FL = 1.96, ST = 7.72, PT = .125, WT = .292, WH = PT + ST + 2 * PT;   // floor level; stud length; plate; wall thickness; wall height
  const oc = 4 / 3;
  // a wall from (x0, z0) to (x1, z1) along x or z, openings [{at, w, h, sill}] measured from the start
  function wall(S, x0, z0, x1, z1, opens = [], y0 = FL) { const along = Math.abs(x1 - x0) > Math.abs(z1 - z0) ? 'x' : 'z', len = along === 'x' ? Math.abs(x1 - x0) : Math.abs(z1 - z0), dir = along === 'x' ? Math.sign(x1 - x0) : Math.sign(z1 - z0);
    const at = s => along === 'x' ? [x0 + dir * s, z0] : [x0, z0 + dir * s];
    const stud = (s, h = ST, yb = y0 + PT) => { const [x, z] = at(s); S.add(x, yb + h / 2, z, 'y', h, along === 'x' ? .125 : WT, along === 'x' ? WT : .125); };
    const flat = (s0, s1, y, h = PT, thick = WT) => { const [xa, za] = at(s0), [xb, zb] = at(s1); for (let s = s0; s < s1 - .01; s += 14) { const e = Math.min(s1, s + 14), [xc, zc] = at((s + e) / 2);
      S.add(xc, y, zc, along, e - s - .012, h, thick); } };
    // bottom plate (cut at doors), double top plate
    const cuts = opens.filter(o => !o.sill).map(o => [o.at - .07, o.at + o.w + .07]).sort((a, b) => a[0] - b[0]); let s0 = 0; for (const [a, b] of cuts) { flat(s0, a, y0 + PT / 2); s0 = b; } flat(s0, len, y0 + PT / 2);
    flat(0, len, y0 + PT + ST + PT / 2); flat(0, len, y0 + PT + ST + 1.5 * PT);
    const inOpen = s => opens.some(o => s > o.at - .2 && s < o.at + o.w + .2);
    for (let s = .0625; s < len; s += oc) if (!inOpen(s)) stud(s); stud(len - .0625); stud(.25); stud(len - .25);
    for (const o of opens) { const hh = o.h ?? 6.83, hd = .77, sill = o.sill || 0;
      stud(o.at - .0625 - .125); stud(o.at + o.w + .0625 + .125);                                   // kings
      stud(o.at - .0625, hh - PT, y0 + PT); stud(o.at + o.w + .0625, hh - PT, y0 + PT);            // jacks
      flat(o.at - .125, o.at + o.w + .125, y0 + hh + hd / 2, hd);                                    // header
      for (let s = o.at + .6; s < o.at + o.w - .2; s += oc) { const top = y0 + PT + ST, hb = y0 + hh + hd; if (top - hb > .05) stud(s, top - hb, hb); }
      if (sill) { flat(o.at, o.at + o.w, y0 + sill - PT / 2); for (let s = o.at + .4; s < o.at + o.w - .2; s += oc) stud(s, sill - PT * 2, y0 + PT); } } }
  // a platform: concrete stem wall, sill, rim board and a 23/32 subfloor
  const osbC = osbTex(), plyC = plyTex(), conc = concTex();
  function platform(cx, cz, W, D, parent, S, ply = false) { const osb = std({ map: ctex(ply ? plyC : osbC, [W / 8, D / 8]), roughness: ply ? .74 : .82 });
    const top = box(W, .06, D, osb, cx, FL - .03, cz, parent);
    top.material = [std({ color: '#b08c5c', roughness: .9 }), std({ color: '#b08c5c', roughness: .9 }), osb, std({ color: '#2e2620' }), std({ color: '#b08c5c', roughness: .9 }), std({ color: '#b08c5c', roughness: .9 })];
    const cm = std({ map: conc, roughness: .9 });
    for (const [x, z, w2, d2] of [[cx, cz + D / 2 - .33, W, .67], [cx, cz - D / 2 + .33, W, .67], [cx - W / 2 + .33, cz, .67, D], [cx + W / 2 - .33, cz, .67, D]]) { const b = box(w2, 1.4, d2, cm, x, .3, z, parent); }
    const dark = box(W - 1.4, .9, D - 1.4, std({ color: '#2a241e', roughness: 1 }), cx, .55, cz, parent); dark.castShadow = false;
    // sill and rim (sticks), so they carry grain and end grain like the rest
    for (const [x0, z0, x1, z1] of [[cx - W / 2, cz + D / 2, cx + W / 2, cz + D / 2], [cx - W / 2, cz - D / 2, cx + W / 2, cz - D / 2], [cx - W / 2, cz - D / 2, cx - W / 2, cz + D / 2], [cx + W / 2, cz - D / 2, cx + W / 2, cz + D / 2]]) {
      const along = z0 === z1 ? 'x' : 'z', len = along === 'x' ? W : D, n = Math.ceil(len / 14);
      for (let i = 0; i < n; i++) { const a = i / n, b2 = (i + 1) / n, mx = lerp(x0, x1, (a + b2) / 2), mz = lerp(z0, z1, (a + b2) / 2), inset = .0625, ox = along === 'z' ? (x0 < cx ? inset : -inset) : 0, oz = along === 'x' ? (z0 < cz ? inset : -inset) : 0;
        S.add(mx + ox, FL - .06 - .385, mz + oz, along, len / n - .012, .77, .125); S.add(mx + ox * 3, 1.0 + .0625 + .1, mz + oz * 3, along, len / n - .012, .125, .46); } }
    return top; }
  // a house frame on its platform; walls and partitions in house coordinates (x across, z from front (+) to back (-))
  function house(cx, cz, W, D, plan, parent, seed, { front = 1, ply = false } = {}) { const S = sticks(); platform(cx, cz, W, D, parent, S, ply);
    const X = x => cx + x * front, Z = z => cz + z * front, hw = W / 2, hd = D / 2;
    const ext = [[[-hw, hd], [hw, hd], plan.front], [[hw, -hd], [-hw, -hd], plan.back], [[-hw, -hd + WT], [-hw, hd - WT], plan.left], [[hw, hd - WT], [hw, -hd + WT], plan.right]];
    const inset = (a, b) => { const along = Math.abs(b[0] - a[0]) > .1 ? 'x' : 'z'; return along === 'x' ? [[a[0], a[1] - Math.sign(a[1]) * WT / 2], [b[0], b[1] - Math.sign(b[1]) * WT / 2]] : [[a[0] - Math.sign(a[0]) * WT / 2, a[1]], [b[0] - Math.sign(b[0]) * WT / 2, b[1]]]; };
    for (const [a, b, op] of ext) { const [a2, b2] = inset(a, b); wall(S, X(a2[0]), Z(a2[1]), X(b2[0]), Z(b2[1]), op || []); }
    for (const [a, b, op] of plan.parts) wall(S, X(a[0]), Z(a[1]), X(b[0]), Z(b[1]), op || []);
    // temporary kicker braces: top plate (inside face) down to a cleat on the deck, as a crew leaves them until the sheathing goes on
    for (const [px, pz, nx, nz] of [[-.58 * hw, hd - WT, 0, -1], [.58 * hw, hd - WT, 0, -1], [-.45 * hw, -hd + WT, 0, 1], [.45 * hw, -hd + WT, 0, 1], [-hw + WT, -.35 * hd, 1, 0], [hw - WT, -.35 * hd, -1, 0]]) {
      const top = V(X(px - nx * .07), FL + PT + ST - .25, Z(pz - nz * .07)), foot = V(X(px + nx * 6.2), FL + .19, Z(pz + nz * 6.2)), d = top.clone().sub(foot), L = d.length(), alongX = nz !== 0;
      const q = new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize()), m = top.clone().add(foot).multiplyScalar(.5);
      S.add(m.x, m.y, m.z, 'q', L, alongX ? .292 : .125, alongX ? .125 : .292, q);
      S.add(X(px + nx * 6.55), FL + .0625, Z(pz + nz * 6.55), alongX ? 'x' : 'z', 1.2, .125, .292); }
    return build(S.L, parent, seed); }
  const win = (at, w = 3, sill = 3.0, h = 6.83) => ({ at, w, sill, h }), door = (at, w = 3.17, h = 6.83) => ({ at, w, h });
  // 1981 (A): 52 x 30 = 1,560 sq ft · 2014 (B): 63.15 x 40 = 2,526 sq ft · both laid out on one level, fronts on one line (z = 20)
  const A = { x: -46, z: 5, W: 52, D: 30 }, B = { x: 22, z: 0, W: 63.15, D: 40 };
  const planA = { front: [win(5), win(11), door(24.4), win(36), win(43)], back: [win(6), win(14), door(23, 6), win(38), win(45)], left: [win(8), win(19)], right: [win(8), win(19)],
    parts: [[[6, 15 - WT], [6, -15 + WT], [door(4.5, 2.67), door(13.5, 2.67)]], [[-26 + WT, -3], [6 - WT / 2, -3], [door(18, 6)]], [[6 + WT / 2, 1], [26 - WT, 1], [door(4, 2.67)]], [[16, 1 - WT / 2], [16, -15 + WT], [door(3, 2.67)]]] };
  const planB = { front: [win(5), win(11), win(19), door(29.99), win(41), win(49), win(56)], back: [win(6), win(14), win(22), door(28.6, 6), win(41), win(50), win(57)], left: [win(8), win(17), win(28)], right: [win(8), win(17), win(28)],
    parts: [[[9, 20 - WT], [9, -20 + WT], [door(6, 2.67), door(19, 2.67), door(31, 2.67)]], [[-31.575 + WT, -8], [-12, -8], [door(6, 2.67)]], [[9 + WT / 2, 3], [31.575 - WT, 3], [door(5, 2.67)]], [[20, 3 - WT / 2], [20, -20 + WT], [door(4, 2.67), door(16, 2.67)]], [[9 + WT / 2, -9], [20 - WT / 2, -9]]] };
  const gA = new THREE.Group(), gB = new THREE.Group(); sc.add(gA, gB);
  house(A.x, A.z, A.W, A.D, planA, gA, 31, { ply: true }); house(B.x, B.z, B.W, B.D, planB, gB, 32);
  // other lots: a foundation to the left, a deck with a wall about to be tilted up on the right, and frames further along and across the street
  { const S = sticks(); platform(-118, 5, 46, 30, sc, S); build(S.L, sc, 41); }
  const N = { x: 82, z: 2, W: 44, D: 34 }; let tiltW, braces = [];   // R3: nearer (was x 96, 50 ft wide) so the raise is framed large from the bunk
  { const S = sticks(); platform(N.x, N.z, N.W, N.D, sc, S); wall(S, N.x - N.W / 2 + WT / 2, N.z - N.D / 2 + WT, N.x - N.W / 2 + WT / 2, N.z + N.D / 2 - WT, [win(6), win(18)]); wall(S, N.x - N.W / 2, N.z - N.D / 2 + WT / 2, N.x + N.W / 2, N.z - N.D / 2 + WT / 2, [win(8), win(30)]); build(S.L, sc, 42);
    tiltW = new THREE.Group(); tiltW.position.set(N.x, FL, N.z + N.D / 2 - WT / 2); sc.add(tiltW); const T = sticks(); wall(T, -N.W / 2 + 2, 0, N.W / 2 - 2, 0, [win(6), win(14), door(22), win(33)], 0); build(T.L, tiltW, 43);
    // two temporary braces, nailed to the wall at 6 ft: their feet slide along the deck as the wall rises and are stopped
    // by a cleat nailed to the deck, which is what catches the wall at plumb
    const bm = std({ map: lumberTex(12), roughness: .8 });
    for (const bx of [-11, 9]) { const b = box(.125, 9, .292, bm, 0, 0, 0, sc); b.castShadow = true; braces.push({ b, bx });
      box(1.1, .125, .292, bm, N.x + bx, FL + .0625, N.z + N.D / 2 - WT / 2 - Math.sqrt(81 - 35.3) + .26, sc); } }
  house(170, 2, 54, 34, planA, sc, 44); house(-40, 104, 56, 36, planA, sc, 45, { front: -1 }); house(40, 108, 60, 40, planB, sc, 46, { front: -1 });
  // a portable toilet on the next lot by the street, a stack of block for a step at each front door
  const blockM = std({ color: '#9d9a92', roughness: .95 }); for (const hx of [A.x, B.x]) for (const [y, z] of [[.33, 21.4], [.33, 22.7], [1.0, 21.4]]) box(2.6, .66, 1.3, blockM, hx, y, z, sc);
  // crushed-stone construction entrances from the curb
  { const c = cv(512, 512), g = c.getContext('2d'), r = rng(17); g.fillStyle = '#8f8b84'; g.fillRect(0, 0, 512, 512);
    for (let i = 0; i < 9000; i++) { const x = r() * 512, y = r() * 512, rad = 1.5 + r() * 4.5, v = 95 + r() * 110 | 0; g.fillStyle = `rgb(${v},${v - 4},${v - 10})`; g.beginPath(); g.ellipse(x, y, rad, rad * (.6 + r() * .4), r() * 3, 0, 7); g.fill();
      g.fillStyle = 'rgba(40,36,32,.35)'; g.beginPath(); g.ellipse(x + 1, y + 1.5, rad * .9, rad * .4, 0, 0, 7); g.fill(); }
    const gm = std({ map: ctex(c, [1, 1]), roughness: .95, transparent: false });
    for (const [x0, x1, z0, z1] of [[50, 62, 29.5, 46.5], [-36, -25, 22, 46.5]]) { const gw = x1 - x0, gd = z1 - z0, T = gm.clone(); T.map = gm.map.clone(); T.map.repeat.set(gw / 3, gd / 3); T.map.needsUpdate = true;
      const gp = mesh(new THREE.PlaneGeometry(gw, gd), T, (x0 + x1) / 2, .025, (z0 + z1) / 2, sc); gp.rotation.x = -Math.PI / 2; gp.castShadow = false; } }
  // offcuts and scraps on the ground around the frames, where a crew drops them
  { const S = sticks(), r = rng(91); for (const [hx, hz, hw2, hd2] of [[A.x, A.z, A.W / 2, A.D / 2], [B.x, B.z, B.W / 2, B.D / 2]]) for (let i = 0; i < 26; i++) {
      const side = r() * 4 | 0, u = r() * 2 - 1, o = 1.2 + r() * 6, x = side < 2 ? hx + u * hw2 : hx + (side === 2 ? -1 : 1) * (hw2 + o), z = side < 2 ? hz + (side === 0 ? 1 : -1) * (hd2 + o) : hz + u * hd2;
      if (z > hz + hd2 && Math.abs(x - hx) < 4) continue; const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI / 2, 0, r() * 6.28)), L = .4 + r() * 2.4;
      S.add(x, .07, z, 'q', L, .292, .125, q); }
    build(S.L, sc, 92); }
  // a stack of subfloor sheets on dunnage beside the bunk, and a pair of sawhorses with a plank in front of the 2014 frame
  { const st = new THREE.Group(); st.position.set(55.5, 0, 22.5); st.rotation.y = .12; sc.add(st);
    const ec = cv(64, 512), eg = ec.getContext('2d'), r = rng(29); for (let y = 0; y < 512; y += 16) { eg.fillStyle = `rgb(${176 + r() * 30 | 0},${136 + r() * 24 | 0},${84 + r() * 20 | 0})`; eg.fillRect(0, y, 64, 15); eg.fillStyle = 'rgba(70,46,24,.55)'; eg.fillRect(0, y + 15, 64, 1); }
    const edge = std({ map: ctex(ec, [4, 1]), roughness: .9 }), top = std({ map: ctex(osbC, [.5, 1]), roughness: .84 }), edgeE = std({ map: ctex(ec, [2, 1]), roughness: .9 });
    const H = 32 * .06; box(4, H, 8, [edgeE, edgeE, top, edge, edge, edge], 0, .36 + H / 2, 0, st).material = [edge, edge, top, edge, edgeE, edgeE];
    const dS = sticks(); for (const z of [-3.2, 0, 3.2]) dS.add(0, .18, z, 'x', 4.6, .29, .29); build(dS.L, st, 93); contact(5.6, 9.6, .5, st, 0, .03, 0); }
  { const hm = std({ map: lumberTex(13), roughness: .8, bumpMap: lumberTex(13), bumpScale: 1 }), SH = new THREE.Group(); SH.position.set(B.x - 19, 0, 28.4); SH.rotation.y = -.08; sc.add(SH);
    for (const x of [-2.6, 2.6]) { const h = new THREE.Group(); h.position.x = x; SH.add(h); box(3.4, .292, .125, hm, 0, 2.55, 0, h);
      for (const [sx, sz] of [[-1.25, 1], [1.25, 1], [-1.25, -1], [1.25, -1]]) { const leg = box(.29, 2.7, .125, hm, sx, 1.3, sz * .36, h); leg.rotation.x = sz * .26; leg.rotation.z = -sx * .06; } }
    const pl = box(8.6, .125, .96, hm, 0, 2.77, 0, SH); pl.rotation.y = .03; contact(8, 2.4, .35, SH, 0, .03, 0); }

  // ───────── the bunk of studs in front of the 2014 frame (the rule lies on it at the cut) ─────────
  const BK = { x: 44, z: 31, len: 7.72, nW: 12, nL: 18 }, bw = .2917, bt = .125, dun = .29, BTOP = dun + BK.nL * bt, BX1 = BK.x + BK.len / 2, BZ1 = BK.z + BK.nW * bw / 2;
  const bunk = new THREE.Group(); sc.add(bunk);
  const bS = sticks(); for (let l = 0; l < BK.nL; l++) for (let i = 0; i < BK.nW; i++) bS.add(BK.x + (rng(l * 31 + i)() - .5) * .09, dun + bt * (l + .5), BK.z - BK.nW * bw / 2 + bw * (i + .5), 'x', BK.len, bt - .002, bw - .003);
  for (const x of [-2.9, 0, 2.9]) bS.add(BK.x + x, dun / 2, BK.z, 'z', 4.2, dun, dun);
  const bunkIM = build(bS.L, bunk, 51);
  const bandM = std({ color: '#9aa1a8', metalness: .55, roughness: .42 });
  const bands = [-3.0, .9].map(dx => { const g = new THREE.Group(); bunk.add(g); const H = BK.nL * bt + .02, Wd = BK.nW * bw + .02; box(.1, .012, Wd, bandM, BK.x + dx, BTOP + .006, BK.z, g); box(.07, H, .012, bandM, BK.x + dx, dun + H / 2, BK.z + Wd / 2, g); box(.07, H, .012, bandM, BK.x + dx, dun + H / 2, BK.z - Wd / 2, g); return g; });
  // a mill tag stapled to an end
  { const c = cv(480, 320), g = c.getContext('2d'); g.fillStyle = '#f4f2ec'; g.fillRect(0, 0, 480, 320); g.fillStyle = '#1d2228'; g.font = '800 44px Inter'; g.fillText('SPF  2X4  STUD', 24, 64); g.font = '600 32px Inter'; g.fillText('92-5/8 IN · KD-HT · No.2', 24, 112); g.fillText('216 PCS', 24, 156);
    for (let i = 0; i < 60; i++) { g.fillRect(24 + i * 7 + (i % 3), 190, i % 4 ? 3 : 5, 90); }
    const mt = mesh(new THREE.PlaneGeometry(.5, .333), std({ map: ctex(c), roughness: .5 }), BK.x - BK.len / 2 - .03, dun + bt * 9.5, BK.z + .55, bunk); mt.rotation.y = -Math.PI / 2 - .04; mt.rotation.z = .03; }
  // the same folding rule as sequence D, ten leaves open, the last one past the end; the red pencil tick at 9.545
  const rule = makeRule({ n: 10, L: .5, W: .06, T: .016, style: 'y2025', seed: 15 }); rule.group.position.set(BX1 - 4.5, BTOP, BZ1 - .34); sc.add(rule.group); rule.setOpen(10); rule.leaves[9].rotation.z = -.05;
  { const tk = new THREE.Mesh(new THREE.PlaneGeometry(.012, .07), new THREE.MeshBasicMaterial({ color: '#b3261e', polygonOffset: true, polygonOffsetFactor: -2 })); tk.rotation.x = -Math.PI / 2; tk.position.set(.545 * .5, .016 / 2 + .0015, 0); rule.leaves[9].add(tk); }

  // ───────── the square foot: a steel framing square on the 2014 subfloor, a carpenter's pencil, graphite lines, a tag ─────────
  const SQ = V(B.x - 7, FL, -12.6);   // on bare subfloor in the 2014 frame's extra depth, between the 1981 line and the 2025 line
  const fsq = new THREE.Group(); fsq.position.copy(SQ); fsq.rotation.y = .06; sc.add(fsq); fsq.updateMatrixWorld(true);
  const sqTex = (len, wd) => { const c = cv(2048, Math.round(2048 * wd / len)), g = c.getContext('2d'), H2 = c.height; g.fillStyle = '#9ea3a6'; g.fillRect(0, 0, 2048, H2); const gr = g.createLinearGradient(0, 0, 0, H2); gr.addColorStop(0, 'rgba(255,255,255,.18)'); gr.addColorStop(1, 'rgba(0,0,0,.12)'); g.fillStyle = gr; g.fillRect(0, 0, 2048, H2);
    const px = 2048 / (len * 12); g.fillStyle = '#1c1f22'; for (let i = 0; i <= len * 12 * 8; i++) { const x = i * px / 8, h = i % 8 === 0 ? H2 * .32 : i % 4 === 0 ? H2 * .2 : i % 2 === 0 ? H2 * .14 : H2 * .09; g.fillRect(x, 0, 1.4, h); g.fillRect(x, H2 - h, 1.4, h); }
    g.font = `700 ${H2 * .22}px Inter`; for (let i = 1; i < len * 12; i++) g.fillText(String(i), i * px - H2 * .08, H2 * .62); return ctex(c); };
  const steel = (len, wd, tex) => std({ map: tex, metalness: .55, roughness: .46 });   // R3: brushed, less mirror-like (it took on the deck's color from above)
  const blade = mesh(new THREE.BoxGeometry(2, .012, .167), steel(2, .167, sqTex(2, .167)), 1, .006, -.0835, fsq), tongue = mesh(new THREE.BoxGeometry(.125, .012, 1.333), steel(1.333, .125, sqTex(1.333, .125)), .0625, .006, -.6665, fsq);
  tongue.material.map.rotation = Math.PI / 2; tongue.material.map.center.set(.5, .5);
  const IC = V(.125, 0, -.167);   // inner corner of the L, in the square's frame
  const gline = new THREE.MeshBasicMaterial({ color: '#3d3f44', transparent: true, opacity: .85, polygonOffset: true, polygonOffsetFactor: -3 });
  const sides = [[IC, IC.clone().add(V(1, 0, 0))], [IC.clone().add(V(1, 0, 0)), IC.clone().add(V(1, 0, -1))], [IC.clone().add(V(1, 0, -1)), IC.clone().add(V(0, 0, -1))], [IC.clone().add(V(0, 0, -1)), IC]].map(([a, b]) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(1, .02), gline); m.rotation.x = -Math.PI / 2; m.position.y = .002; fsq.add(m); return { m, a, b }; });
  const pencil = new THREE.Group(); fsq.add(pencil); { const pm = std({ color: '#c23b22', roughness: .45 }); const body = box(.56, .024, .044, pm, -.37, 0, 0, pencil); const wood2 = box(.07, .018, .04, std({ color: '#d8b98a', roughness: .8 }), -.055, 0, 0, pencil); box(.022, .006, .03, std({ color: '#2a2a2c', metalness: .4, roughness: .35 }), -.011, 0, 0, pencil);
    const c = cv(512, 96), g = c.getContext('2d'); g.fillStyle = '#c23b22'; g.fillRect(0, 0, 512, 96); g.fillStyle = 'rgba(255,240,220,.8)'; g.font = '800 44px Inter'; g.fillText('CARPENTER', 60, 64); body.material = [pm, pm, std({ map: ctex(c), roughness: .45 }), pm, pm, pm]; }
  // R3: one writing pose, the butt leaning back toward the lens and to the right at about 55 degrees, the label face to the camera
  const PQ = (() => { const PX = V(-.258, -.819, -.51).normalize(), TC = V(-.3, 1.6, 1.4), PY = TC.sub(PX.clone().multiplyScalar(TC.dot(PX))).normalize(), PZ = PX.clone().cross(PY);
    return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(PX, PY, PZ)); })();
  // the tag that drops into the square foot: 2020's price, struck through by the pencil, and 2025's written beside it
  const TGW = 1080, TGH = 560, tagC = cv(TGW, TGH), tagG = tagC.getContext('2d'), tagBG = cv(TGW, TGH);
  { const g = tagBG.getContext('2d'), r = rng(5); g.fillStyle = '#dccaa4'; g.fillRect(0, 0, TGW, TGH); for (let i = 0; i < TGW * TGH / 70; i++) { const v = (r() - .5) * 28; g.fillStyle = v > 0 ? `rgba(255,255,255,${v / 255})` : `rgba(90,70,40,${-v / 255})`; g.fillRect(r() * TGW, r() * TGH, 1 + r() * 3, 1); }
    g.fillStyle = 'rgba(120,90,50,.18)'; g.fillRect(0, 0, TGW, 6); g.fillRect(0, TGH - 6, TGW, 6); g.fillStyle = '#2a2016'; g.beginPath(); g.arc(TGW - 70, 70, 22, 0, 7); g.fill(); g.strokeStyle = '#b8a27a'; g.lineWidth = 10; g.beginPath(); g.arc(TGW - 70, 70, 34, 0, 7); g.stroke();
    g.fillStyle = '#5b4a36'; g.font = '600 52px Inter'; g.fillText('median price · one square foot', 52, 92); g.fillStyle = 'rgba(91,74,54,.35)'; g.fillRect(52, 118, TGW - 190, 3);
    g.fillStyle = '#5b4a36'; g.font = '700 50px Inter'; g.fillText('2020', 70, 214); g.fillText('2025', 590, 214);
    g.fillStyle = '#3a3a3c'; g.font = '800 200px Fraunces'; g.fillText('$112', 52, 430); }
  const tagT = ctex(tagC); let tagKey = '';
  const drawTag = (ks, kw) => { const key = (ks * 20 | 0) + ':' + (kw * 30 | 0); if (key === tagKey) return; tagKey = key; const g = tagG; g.drawImage(tagBG, 0, 0);
    if (ks > 0) { g.strokeStyle = 'rgba(178,38,30,.92)'; g.lineWidth = 16; g.lineCap = 'round'; g.beginPath(); g.moveTo(40, 372); g.lineTo(40 + 420 * ks, 352 - 24 * ks); g.stroke(); }
    if (kw > 0) { g.save(); g.beginPath(); g.rect(560, 230, 480 * kw, 300); g.clip(); g.fillStyle = '#b2261e'; g.save(); g.translate(580, 430); g.transform(1, 0, -.14, 1, 0, 0); g.font = '800 196px Fraunces'; g.fillText('$155', 0, 0); g.restore(); g.restore(); }
    tagT.needsUpdate = true; };
  drawTag(0, 0);
  const sqTag = paper(tagT, .72, .373, { curl: .012 }); sqTag.rotation.set(-Math.PI / 2, 0, .12); sc.add(sqTag);
  const TAGU = (u, v) => V((u - .5) * .72, (.5 - v) * .373, .004);   // a point on the tag, in the tag's own frame
  const tagRest = new THREE.Object3D(); sc.add(tagRest);   // where the tag comes to rest (the pencil works to this)
  // chalk lines snapped on the 2014 subfloor: blue for the 1981 footprint (52 x 30 ft against the front wall), hatched inside;
  // orange, on "shrinking", for the 2025 median (2,194 sq ft: the 2014 outline scaled by its square root about the front center)
  const chalkTex = (rgb, seed) => { const c = cv(64, 1024), g = c.getContext('2d'), r = rng(seed); for (let i = 0; i < 9000; i++) { const x = 32 + (r() + r() + r() - 1.5) * 16, y = r() * 1024; g.fillStyle = `rgba(${rgb},${.22 + r() * .55})`; g.fillRect(x, y, 1 + r() * 2, 1 + r() * 3); }
    g.fillStyle = `rgba(${rgb},.92)`; g.fillRect(19, 0, 26, 1024); for (let i = 0; i < 60; i++) { g.clearRect(19 + r() * 26, r() * 1024, 2 + r() * 4, 4 + r() * 14); } return c; };
  const chalkLine = (C, a, b2, wd, y) => { const L = Math.hypot(b2[0] - a[0], b2[1] - a[1]), T = ctex(C); T.wrapT = THREE.RepeatWrapping; T.repeat.set(1, L / 6);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(wd, L), new THREE.MeshStandardMaterial({ map: T, transparent: true, depthWrite: false, roughness: .95, polygonOffset: true, polygonOffsetFactor: -3 }));
    m.rotation.x = -Math.PI / 2; m.rotation.z = a[0] === b2[0] ? 0 : Math.PI / 2; m.position.set((a[0] + b2[0]) / 2, FL + y, (a[1] + b2[1]) / 2); m.receiveShadow = true; m.userData.noAO = true; sc.add(m); m.userData.ab = [a, b2]; return m; };
  const blueC = chalkTex('64,140,236', 33), oraC = chalkTex('248,116,24', 34);
  const AF = [[[B.x - 26, 20 - WT], [B.x - 26, -10]], [[B.x - 26, -10], [B.x + 26, -10]], [[B.x + 26, -10], [B.x + 26, 20 - WT]]].map(([a, b2]) => chalkLine(blueC, a, b2, .42, .004));
  const SK = Math.sqrt(2194 / 2526), OW = B.W * SK / 2, OB = 20 - B.D * SK;
  const OF = [[[B.x - OW, 20 - WT], [B.x - OW, OB]], [[B.x - OW, OB], [B.x + OW, OB]], [[B.x + OW, OB], [B.x + OW, 20 - WT]]].map(([a, b2]) => chalkLine(oraC, a, b2, .62, .0045));
  // the dust a snapped line throws either side of itself: a soft orange spread, so the outline also reads from the air
  const haloC = (() => { const c = cv(64, 256), g = c.getContext('2d'), r = rng(36); for (let i = 0; i < 5000; i++) { const x = 32 + (r() + r() + r() + r() - 2) * 22, y = r() * 256, a = .5 * Math.exp(-Math.pow((x - 32) / 18, 2)); g.fillStyle = `rgba(248,128,40,${a * (.3 + r() * .7)})`; g.fillRect(x, y, 1 + r() * 2, 1 + r() * 2); } return c; })();
  const OH = OF.map(m => { const [a, b2] = m.userData.ab, h2 = chalkLine(haloC, a, b2, 1.7, .0042); h2.material.opacity = 0; return h2; });
  // R3: on "shrinking" the band between the 1981 line and the 2025 line is rubbed with orange chalk, so from the air the
  // areas read as nested tones: blue for 1981, orange for the rest of 2025, bare subfloor for what 2014 had beyond it
  const ringC = (() => { const c = cv(512, 512), g = c.getContext('2d'), r = rng(38); g.fillStyle = 'rgba(246,124,38,.2)'; g.fillRect(0, 0, 512, 512);
    for (let i = 0; i < 3200; i++) { g.fillStyle = `rgba(240,112,30,${.08 + r() * .24})`; g.save(); g.translate(r() * 512, r() * 512); g.rotate(-.7 + (r() - .5) * .3); g.fillRect(0, 0, 6 + r() * 26, 2 + r() * 2); g.restore(); } return c; })();
  const RING = [[B.x - OW, B.x - 26, -10, 20 - WT], [B.x + 26, B.x + OW, -10, 20 - WT], [B.x - OW, B.x + OW, OB, -10]].map(([x0, x1, z0, z1]) => {
    const T = ctex(ringC); T.wrapS = T.wrapT = THREE.RepeatWrapping; T.repeat.set((x1 - x0) / 6, (z1 - z0) / 6);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(x1 - x0, z1 - z0), new THREE.MeshStandardMaterial({ map: T, transparent: true, depthWrite: false, roughness: .95, opacity: 0, polygonOffset: true, polygonOffsetFactor: -2 }));
    m.rotation.x = -Math.PI / 2; m.position.set((x0 + x1) / 2, FL + .0028, (z0 + z1) / 2); m.receiveShadow = true; m.userData.noAO = true; m.visible = false; sc.add(m); return m; });
  // the hatch inside the 1981 footprint, revealed front to back (world-anchored so the strokes never slide)
  const HT = 6, hatchC = (() => { const c = cv(512, 512), g = c.getContext('2d'), r = rng(35); for (let k = -4; k < 8; k++) { const c0 = k * 128;
      for (let i = 0; i < 1500; i++) { const u = r() * 760 - 120, x = c0 + u, y = u + (r() - .5) * 9; if (x < -20 || x > 532 || y < -20 || y > 532) continue; g.fillStyle = `rgba(70,140,238,${.18 + r() * .4})`; g.fillRect(x, y, 2 + r() * 3, 2 + r() * 2); }
      for (const dx of [0, 512, -512]) { g.strokeStyle = 'rgba(70,140,238,.36)'; g.lineWidth = 5; g.setLineDash([60 + r() * 90, 6 + r() * 14]); g.beginPath(); g.moveTo(c0 + dx, 0); g.lineTo(c0 + dx + 512, 512); g.stroke(); g.setLineDash([]); } }
    // a pale rubbed wash under the strokes, so the area reads as one shape from the air
    g.globalCompositeOperation = 'destination-over'; g.fillStyle = 'rgba(40,136,240,.4)'; g.fillRect(0, 0, 512, 512); g.globalCompositeOperation = 'source-over'; return c; })();
  const hatchT = ctex(hatchC); hatchT.wrapS = hatchT.wrapT = THREE.RepeatWrapping;
  const HZ0 = 20 - WT - .25, HZ1 = -10 + .25, HW = 52 - .5, hatch = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshStandardMaterial({ map: hatchT, transparent: true, depthWrite: false, roughness: .95, polygonOffset: true, polygonOffsetFactor: -2 }));
  hatch.rotation.x = -Math.PI / 2; hatch.receiveShadow = true; hatch.userData.noAO = true; sc.add(hatch);
  const setHatch = k => { const L = Math.max(.001, (HZ0 - HZ1) * k); hatch.visible = k > .001; hatch.scale.set(HW, L, 1); hatch.position.set(B.x, FL + .003, HZ1 + L / 2);   // R3: from the back line forward, ahead of the walk
    hatchT.repeat.set(HW / HT, L / HT); hatchT.offset.set(0, (HZ0 - HZ1 - L) / HT); };   // offset keeps the strokes fixed to the floor as the front edge moves
  // chalk dust: a puff rises off each line as it is snapped
  const NDp = 1800, dGeo = new THREE.BufferGeometry(), dPos = new Float32Array(NDp * 3), dCol = new Float32Array(NDp * 4), dSeed = [], rdp = rng(37);
  for (let i = 0; i < NDp; i++) dSeed.push([rdp(), rdp(), rdp(), rdp(), rdp()]);
  dGeo.setAttribute('position', new THREE.BufferAttribute(dPos, 3)); dGeo.setAttribute('color', new THREE.BufferAttribute(dCol, 4));
  const dotT = (() => { const c = cv(64, 64), g = c.getContext('2d'), rg = g.createRadialGradient(32, 32, 0, 32, 32, 32); rg.addColorStop(0, 'rgba(255,255,255,1)'); rg.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = rg; g.fillRect(0, 0, 64, 64); return ctex(c); })();
  const dust = new THREE.Points(dGeo, new THREE.PointsMaterial({ size: .24, map: dotT, vertexColors: true, transparent: true, depthWrite: false, sizeAttenuation: true }));
  dust.frustumCulled = false; dust.userData.noAO = true; dust.castShadow = false; sc.add(dust);
  const puffs = []; // [line mesh, time, rgb]
  const WPUFF = [];   // R3: where the raised wall kicks up sawdust: along its bottom plate and at each brace foot
  { const zf = N.z + N.D / 2 - WT / 2; WPUFF.push({ userData: { ab: [[N.x - 20, zf - .5], [N.x + 20, zf - .5]] } }); for (const bx of [-11, 9]) WPUFF.push({ userData: { ab: [[N.x + bx - .6, zf - 6.6], [N.x + bx + .4, zf - 6.6]] } }); }
  const setDust = t => { let any = false; for (let i = 0; i < NDp; i++) { const P0 = puffs[i % Math.max(1, puffs.length)], [u, v, w2, x2, y2] = dSeed[i];
      if (!P0) { dCol[i * 4 + 3] = 0; continue; } const [m, ts, col] = P0, age = t - ts - x2 * .06; const [a, b2] = m.userData.ab;
      if (age < 0 || age > 1.3) { dCol[i * 4 + 3] = 0; continue; } any = true; const px = lerp(a[0], b2[0], u), pz = lerp(a[1], b2[1], u), dr = 1 - Math.exp(-age * 3.2);
      dPos[i * 3] = px + (v - .5) * .5 + (w2 - .5) * 1.6 * dr; dPos[i * 3 + 1] = FL + .03 + (.35 + y2 * 1.3) * dr; dPos[i * 3 + 2] = pz + (w2 - .5) * .5 + (v - .5) * 1.6 * dr;
      dCol[i * 4] = col[0]; dCol[i * 4 + 1] = col[1]; dCol[i * 4 + 2] = col[2]; dCol[i * 4 + 3] = .8 * clamp(age / .05) * Math.pow(1 - age / 1.3, 1.6); }
    dust.visible = any; dGeo.attributes.position.needsUpdate = dGeo.attributes.color.needsUpdate = true; };
  const crayonTex = (txt, rgb) => { const c = cv(1024, 300), g = c.getContext('2d'); g.font = '800 210px Inter'; g.fillStyle = `rgba(${rgb},.9)`; g.save(); g.transform(1, 0, -.12, 1, 0, 0); g.fillText(txt, 120, 222); g.restore();
    g.globalCompositeOperation = 'destination-out'; const r = rng(txt.length * 7); for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(0,0,0,${.3 + r() * .6})`; g.fillRect(r() * 1024, r() * 300, 2 + r() * 4, 1 + r() * 3); } g.globalCompositeOperation = 'source-over';
    g.strokeStyle = `rgba(${rgb},.85)`; g.lineWidth = 12; g.beginPath(); g.moveTo(100, 262); g.quadraticCurveTo(500, 246, 900, 264); g.stroke(); return ctex(c); };
  const crayonM = new THREE.MeshStandardMaterial({ map: crayonTex('1981', '40,110,215'), transparent: true, depthWrite: false, roughness: .9, polygonOffset: true, polygonOffsetFactor: -4 });
  const yr81 = new THREE.Mesh(new THREE.PlaneGeometry(5.0, 1.47), crayonM); yr81.rotation.x = -Math.PI / 2; yr81.position.set(B.x + 5.2, FL + .005, -8.6); yr81.userData.noAO = true; sc.add(yr81);   // R3: right of the walk line, so it never passes under the captions
  const crayon25M = new THREE.MeshStandardMaterial({ map: crayonTex('2025', '226,104,30'), transparent: true, depthWrite: false, roughness: .9, polygonOffset: true, polygonOffsetFactor: -4 });
  const yr25 = new THREE.Mesh(new THREE.PlaneGeometry(13.0, 3.8), crayon25M); yr25.rotation.x = -Math.PI / 2; yr25.position.set(B.x + 4.5, FL + .005, OB + 2.2); yr25.userData.noAO = true; sc.add(yr25);
  // a black extension cord across the deck: a leading line and a working site (R3: no longer orange, which belongs to 2025)
  { const pts = [V(B.x - 31, FL + .04, 12), V(B.x - 22, FL + .04, 10.5), V(B.x - 15, FL + .04, 13.5), V(B.x - 6, FL + .04, 12.2), V(B.x + 2, FL + .04, 6), V(B.x + 6, FL + .04, -2)];
    const cord = mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 120, .03, 6), std({ color: '#2b2d2f', roughness: .55 }), 0, 0, 0, sc); }
  // offcuts on the 2014 deck
  { const S = sticks(), r = rng(71); for (let i = 0; i < 9; i++) { const x = B.x - 25 + r() * 18, z = -7 + r() * 21; S.add(x, FL + .0625, z, r() < .5 ? 'x' : 'z', .5 + r() * 1.8, .125, .292); } build(S.L, sc, 72); }

  // ───────── R3: traces of the crew (no people): a hard hat and a coffee cup by the bunk, a nailer and its hose and a
  // bucket on the 2014 deck, sawdust and dusty boot prints, a hard hat beyond the square foot
  { const white = std({ color: '#efede6', roughness: .42 }), ink = std({ color: '#26282b', roughness: .6 });
    const hardHat = (x, y, z, ry, col = '#efede6') => { const g = new THREE.Group(); g.position.set(x, y, z); g.rotation.y = ry; sc.add(g); const m = std({ color: col, roughness: .42 });
      const sh = mesh(new THREE.SphereGeometry(.36, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), m, 0, .03, 0, g); sh.scale.set(1, .9, 1.2);
      const br = mesh(new THREE.CylinderGeometry(.43, .45, .025, 30), m, 0, .03, .05, g); br.scale.set(1, 1, 1.18);
      box(.07, .05, .7, m, 0, .33, 0, g); const st = mesh(new THREE.PlaneGeometry(.16, .1), std({ color: '#3d6e9e', roughness: .5 }), .3, .17, 0, g); st.rotation.y = Math.PI / 2 + .05; return g; };
    hardHat(41.0, .02, 34.1, .6); hardHat(SQ.x + 3.1, FL + .02, SQ.z - 2.4, -.8, '#e8c33a');
    { const g = new THREE.Group(); g.position.set(41.9, .02, 34.4); sc.add(g); mesh(new THREE.CylinderGeometry(.145, .1, .46, 24), white, 0, .23, 0, g);
      mesh(new THREE.CylinderGeometry(.152, .15, .035, 24), std({ color: '#2d2a28', roughness: .5 }), 0, .475, 0, g); mesh(new THREE.CylinderGeometry(.142, .128, .15, 24), std({ color: '#9a6a3c', roughness: .9 }), 0, .26, 0, g); }
    // the 5-gallon bucket and the nailer with a coil of hose
    // R3: a used bucket: dull grey-white plastic with a rolled lip, a grey slurry stain inside and down one side, the bail dropped against the rim
    { const g = new THREE.Group(); g.position.set(B.x - 6.5, FL, -18.2); g.rotation.y = .5; sc.add(g);
      const bc = cv(256, 128), bg = bc.getContext('2d'), br = rng(57); bg.fillStyle = '#b8b3a8'; bg.fillRect(0, 0, 256, 128);
      for (let i = 0; i < 260; i++) { bg.fillStyle = `rgba(${br() < .5 ? '120,114,104' : '210,205,196'},${.05 + .08 * br()})`; bg.fillRect(br() * 256, br() * 128, 2 + br() * 10, 1 + br() * 3); }
      bg.fillStyle = 'rgba(128,124,116,.55)'; bg.beginPath(); bg.moveTo(40, 0); bg.bezierCurveTo(52, 40, 36, 70, 48, 104); bg.lineTo(62, 104); bg.bezierCurveTo(56, 66, 74, 34, 70, 0); bg.fill();
      bg.fillStyle = 'rgba(70,66,60,.35)'; bg.fillRect(0, 118, 256, 10);
      const bm = std({ map: ctex(bc), roughness: .86, side: THREE.DoubleSide });
      mesh(new THREE.CylinderGeometry(.5, .44, 1.2, 30, 1, true), bm, 0, .6, 0, g); mesh(new THREE.CircleGeometry(.44, 30), std({ color: '#5e5a53', roughness: .95 }), 0, .02, 0, g).rotation.x = -Math.PI / 2;
      const lip = mesh(new THREE.TorusGeometry(.505, .035, 8, 30), std({ color: '#aaa59a', roughness: .8 }), 0, 1.19, 0, g); lip.rotation.x = Math.PI / 2;
      mesh(new THREE.CircleGeometry(.47, 30), std({ color: '#8d897f', roughness: .95 }), 0, .62, 0, g).rotation.x = -Math.PI / 2;
      const hd = mesh(new THREE.TorusGeometry(.5, .012, 6, 30, Math.PI), ink, 0, 1.2, 0, g); hd.rotation.x = 1.3; }
    { const g = new THREE.Group(); g.position.set(B.x + 4.6, FL + .01, -16.4); g.rotation.y = -.7; sc.add(g); const gm = std({ color: '#2f3134', roughness: .45, metalness: .3 });
      box(.95, .3, .14, gm, 0, .38, 0, g); const hdl = box(.13, .42, .1, ink, -.25, .2, 0, g); hdl.rotation.z = .5; const mg = box(.62, .09, .07, gm, .12, .07, 0, g); mg.rotation.z = -.32;
      mesh(new THREE.CylinderGeometry(.05, .05, .2, 12), std({ color: '#8a8f94', metalness: .7, roughness: .35 }), .5, .16, 0, g);
      const pts = []; for (let i = 0; i <= 90; i++) { const a = i / 90 * Math.PI * 2 * 3.2, rr = .9 + .08 * Math.sin(i * .7); pts.push(V(-1.9 + Math.cos(a) * rr, .03 + i * .0012, .4 + Math.sin(a) * rr * .8)); } pts.push(V(-.45, .06, .1));
      mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 260, .035, 6), std({ color: '#3e5a3a', roughness: .55 }), 0, 0, 0, g); }
    // sawdust and dusty boot prints: decals on the deck and in the dirt
    // a worn work-boot print: a soft sole and heel of dust with broken chevron lugs, blurred, never complete
    const bootC = (() => { const c = cv(128, 320), g = c.getContext('2d'), r = rng(81);
      const sole = () => { g.beginPath(); g.ellipse(64, 92, 44, 80, 0, 0, 7); g.ellipse(64, 252, 34, 56, 0, 0, 7); };
      g.filter = 'blur(2.5px)'; g.save(); sole(); g.clip(); g.fillStyle = 'rgba(255,255,255,.22)'; g.fillRect(0, 0, 128, 320);
      g.strokeStyle = 'rgba(255,255,255,.75)'; g.lineWidth = 6; for (let y = 18; y < 320; y += 19) { if (r() < .3) continue; const o = (r() - .5) * 6; g.beginPath(); g.moveTo(20 + o, y + 7); g.lineTo(64 + o, y); g.lineTo(108 + o, y + 7); g.stroke(); }
      g.restore(); g.filter = 'none'; g.globalCompositeOperation = 'destination-out';
      for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(0,0,0,${.35 + r() * .6})`; g.beginPath(); g.ellipse(r() * 128, r() * 320, 8 + r() * 26, 6 + r() * 18, r() * 3, 0, 7); g.fill(); }
      g.globalCompositeOperation = 'source-over'; return c; })();
    const dustM = std({ map: ctex(bootC), color: '#d8cdb8', transparent: true, opacity: .3, depthWrite: false, roughness: 1, polygonOffset: true, polygonOffsetFactor: -2 });
    const dirtM = std({ map: ctex(bootC), color: '#3a2e24', transparent: true, opacity: .42, depthWrite: false, roughness: 1, polygonOffset: true, polygonOffsetFactor: -2 });
    const prints = (m, y, x0, z0, dx, dz, n, seed) => { const r = rng(seed), a = Math.atan2(dx, dz); for (let i = 0; i < n; i++) { const side = i % 2 ? 1 : -1, x = x0 + dx * i * 1.3 + Math.cos(a) * side * .28, z = z0 + dz * i * 1.3 - Math.sin(a) * side * .28;
        const p = mesh(new THREE.PlaneGeometry(.38, .95), m, x, y, z, sc); p.rotation.x = -Math.PI / 2; p.rotation.z = a + (r() - .5) * .25; p.castShadow = false; p.userData.noAO = true; } };
    prints(dustM, FL + .006, SQ.x + 2.2, SQ.z + 3.5, -.25, -.97, 6, 82); prints(dustM, FL + .006, B.x + 3.2, 6, .1, -1, 9, 83);
    prints(dirtM, .03, 38.6, 40, .42, -.9, 7, 84); prints(dirtM, .03, 62, 30, .2, -.98, 8, 85);
    const sawC = (() => { const c = cv(256, 256), g = c.getContext('2d'), r = rng(86);   // a drift of sawdust: a soft warm haze with fine chips, densest in the middle
      const rg = g.createRadialGradient(128, 128, 0, 128, 128, 120); rg.addColorStop(0, 'rgba(214,184,138,.45)'); rg.addColorStop(.6, 'rgba(214,184,138,.16)'); rg.addColorStop(1, 'rgba(214,184,138,0)'); g.fillStyle = rg; g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 1300; i++) { const x = 128 + (r() + r() + r() - 1.5) * 100, y = 128 + (r() + r() + r() - 1.5) * 100; g.fillStyle = `rgba(${206 + r() * 28 | 0},${172 + r() * 26 | 0},${118 + r() * 34 | 0},${.25 + r() * .45})`; g.fillRect(x, y, 1 + r() * 2, 1 + r() * 1.5); } return c; })();
    const sawM = std({ map: ctex(sawC), transparent: true, depthWrite: false, roughness: 1, polygonOffset: true, polygonOffsetFactor: -2 });
    for (const [x, y, z, s2] of [[B.x - 19, .03, 28.4, 3.2], [B.x - 17.6, .03, 27.9, 1.8], [SQ.x + 1.9, FL + .005, SQ.z + .5, 1.1], [SQ.x - .6, FL + .005, SQ.z - 1.7, .8], [N.x - 12, FL + .005, 14, 2.4], [N.x + 6, FL + .005, 12, 1.8], [BK.x - 4.6, .03, BK.z + 1.2, 1.6]]) {
      const p = mesh(new THREE.PlaneGeometry(s2, s2), sawM, x, y, z, sc); p.rotation.x = -Math.PI / 2; p.castShadow = false; p.userData.noAO = true; } }

  // ───────── land: a survey pin at the front corner of the 2014 lot; pink marking paint down the lot line between the houses ─────────
  const PIN = V(-15, 0, 41.6), LATH = V(-16.3, 0, 41.95);
  { mesh(new THREE.CylinderGeometry(.03, .03, .55, 8), std({ color: '#5a3a28', roughness: .8, metalness: .3 }), PIN.x, .2, PIN.z, sc); mesh(new THREE.CylinderGeometry(.07, .06, .1, 14), std({ color: '#f04f9a', roughness: .5 }), PIN.x, .5, PIN.z, sc);
    const lath = box(.125, 3.2, .04, std({ map: lumberTex(9), roughness: .8 }), LATH.x, 1.3, LATH.z, sc); lath.rotation.y = .5;
    const lc = cv(64, 512), lg = lc.getContext('2d'); lg.fillStyle = '#d9c39a'; lg.fillRect(0, 0, 64, 512); lg.save(); lg.translate(40, 300); lg.rotate(-Math.PI / 2); lg.fillStyle = '#1f2a6a'; lg.font = '800 34px Inter'; lg.fillText('PIN · LOT 14', -110, 0); lg.restore(); lath.material = std({ map: ctex(lc), roughness: .8 }); }
  const flags = [0, 1, 2].map(i => { const geo = new THREE.PlaneGeometry(.11, 1.2, 1, 12); geo.translate(0, -.6, 0); const m = mesh(geo, std({ color: '#f2559e', side: THREE.DoubleSide, roughness: .6 }), PIN.x + .55 + (i === 2 ? 0 : 0), i === 2 ? 2.85 : .52, PIN.z + .1 + i * .02, sc); m.userData.p0 = Float32Array.from(geo.attributes.position.array); m.castShadow = false; return m; });
  flags[1].position.set(PIN.x + .02, .52, PIN.z); flags[1].scale.y = .42; flags[0].position.set(LATH.x, 2.85, LATH.z + .03); flags[2].position.set(LATH.x + .02, 2.82, LATH.z + .05);
  const paintC = cv(64, 2048), pg2 = paintC.getContext('2d'), rp = rng(14); pg2.clearRect(0, 0, 64, 2048); for (let i = 0; i < 9000; i++) { const x = 32 + (rp() + rp() + rp() - 1.5) * 18, y = rp() * 2048; pg2.fillStyle = `rgba(242,70,150,${.25 + rp() * .5})`; pg2.fillRect(x, y, 1 + rp() * 3, 1 + rp() * 3); }
  pg2.fillStyle = 'rgba(242,70,150,.9)'; pg2.fillRect(20, 0, 24, 2048);
  const PL = 97, paintM = new THREE.MeshStandardMaterial({ map: ctex(paintC, [1, 1]), transparent: true, depthWrite: false, roughness: .9, polygonOffset: true, polygonOffsetFactor: -4 });
  const paint = new THREE.Mesh(new THREE.PlaneGeometry(.32, 1), paintM); paint.rotation.x = -Math.PI / 2; paint.receiveShadow = true; sc.add(paint);
  const setPaint = k => { const L = Math.max(.001, PL * k); paint.scale.set(1, L, 1); paint.position.set(PIN.x, .07, PIN.z - .2 - L / 2); paintM.map.repeat.set(1, L / 18); };

  // ───────── competition: the builder's sign at the curb, and its interest list ─────────
  const SG = V(30.5, 0, 44.9), sign = new THREE.Group(); sign.position.copy(SG); sc.add(sign);
  { const pm = std({ map: lumberTex(10), roughness: .8 }); box(.29, 7.4, .29, pm, -2.2, 3.4, 0, sign); box(.29, 7.4, .29, pm, 2.2, 3.4, 0, sign);
    const sc2 = cv(1200, 860), g = sc2.getContext('2d'); g.fillStyle = '#25303b'; g.fillRect(0, 0, 1200, 860); g.fillStyle = '#b4441a'; g.fillRect(0, 214, 1200, 14); g.fillStyle = '#c9c2b2'; g.font = '800 150px Inter'; g.fillText('NEW HOMES', 120, 168);
    g.fillStyle = '#c9c2b2'; g.font = '700 96px Inter'; g.fillText('now selling', 120, 360); g.fillStyle = '#9aa1a9'; g.font = '600 62px Inter'; g.fillText('lots 12 to 30 · from the 400s', 120, 470); g.fillStyle = '#b4441a'; g.fillRect(120, 540, 700, 10);
    g.fillStyle = '#c9c2b2'; g.font = '600 56px Inter'; g.fillText('model home open weekends', 120, 640); g.strokeStyle = 'rgba(255,255,255,.18)'; g.lineWidth = 8; g.strokeRect(4, 4, 1192, 852);
    const panel = box(4.9, 3.5, .08, std({ map: ctex(sc2), roughness: .6 }), 0, 5.0, .2, sign); panel.material = [std({ color: '#ddd' }), std({ color: '#ddd' }), std({ color: '#ddd' }), std({ color: '#ddd' }), std({ map: ctex(sc2), roughness: .8 }), std({ color: '#cfcac0' })]; }
  const LC = cv(700, 1000), LG = LC.getContext('2d'), LTX = ctex(LC); let lkey = -1;
  const drawList = k => { const n = Math.floor(k); if (n === lkey) return; lkey = n; const g = LG, r = rng(5); g.fillStyle = '#cfc9bb'; g.fillRect(0, 0, 700, 1000); g.fillStyle = '#1d2430'; g.font = '800 64px Inter'; g.fillText('INTEREST LIST', 60, 112); g.font = '600 30px Inter'; g.fillStyle = '#5a6470'; g.fillText('name · phone', 60, 160);
    for (let i = 0; i < 16; i++) { g.fillStyle = 'rgba(90,120,170,.45)'; g.fillRect(60, 220 + i * 48, 580, 2); }
    for (let i = 0; i < Math.min(16, n); i++) { g.strokeStyle = ['#1f2a6a', '#222', '#1d3d6b', '#333'][i % 4]; g.lineWidth = 5; g.beginPath(); let x = 70 + r() * 20; const y = 210 + i * 48; g.moveTo(x, y); const L = 220 + r() * 220;
      for (let s = 0; s < L; s += 6) { x += 6; g.lineTo(x, y - 6 - 12 * Math.abs(Math.sin(s * .21 + i)) * (r() * .6 + .5)); } g.stroke(); g.beginPath(); g.moveTo(430 + r() * 40, y - 4); for (let s = 0; s < 150; s += 6) g.lineTo(430 + s + r() * 30, y - 4 - 8 * Math.abs(Math.sin(s * .4))); g.stroke(); }
    LTX.needsUpdate = true; };
  const clip = new THREE.Group(); sign.add(clip); clip.position.set(-3.35, 4.0, .62); clip.rotation.set(0, .3, .03); box(.17, 4.4, .17, std({ map: lumberTex(11), roughness: .8 }), -3.35, 2.0, .52, sign);
  { box(.78, 1.08, .03, std({ color: '#7a5a3a', roughness: .7 }), 0, 0, 0, clip); mesh(new THREE.PlaneGeometry(.7, 1.0), std({ map: LTX, roughness: .85 }), 0, -.02, .018, clip); box(.36, .12, .05, std({ color: '#b9bcc0', metalness: .8, roughness: .3 }), 0, .5, .03, clip); }
  drawList(0);

  // ───────── the door tag: the price in years of household income, hung in the 2014 frame's front door ─────────
  const DX = B.x - B.W / 2 + 29.99 + 1.585, DZ = B.z + B.D / 2 - WT / 2, HB = FL + 6.83;
  // the whole price, not a savings goal: the tag reads in years of a household's entire income
  const tagF = paperTex(760, 420, [{ t: 'WHOLE PRICE · 1970', size: 50, weight: 800, color: '#5b4a36' }, { t: '2.7 years', size: 112, weight: 800, color: '#7a3f12', gap: 4, font: 'Fraunces' }, { t: 'of household income', size: 48, weight: 600, color: '#6a5a46', gap: 4 }], { pad: 34, bg: '#dcc9a2', hole: [700, 56], seed: 21 });
  const tagB = paperTex(760, 420, [{ t: 'WHOLE PRICE · 2025', size: 50, weight: 800, color: '#4c5866' }, { t: '4.8 years', size: 112, weight: 800, color: '#26303c', gap: 4, font: 'Fraunces' }, { t: 'of household income', size: 48, weight: 600, color: '#5a6470', gap: 4 }], { pad: 34, bg: '#c8cfd4', hole: [700, 56], seed: 22 });
  const dtag = new THREE.Group(); sc.add(dtag); dtag.position.set(DX, HB - .9, DZ + .02);
  const tF = mesh(new THREE.PlaneGeometry(1.25, .69), std({ map: tagF, roughness: .85, side: THREE.FrontSide }), 0, -.35, 0, dtag), tB = mesh(new THREE.PlaneGeometry(1.25, .69), std({ map: tagB, roughness: .85 }), 0, -.35, -.004, dtag); tB.rotation.y = Math.PI;
  const twine = mesh(new THREE.CylinderGeometry(.006, .006, 1, 5), std({ color: '#b9a27a', roughness: .9 }), 0, 0, 0, sc);
  const aimT = (m, a, b) => { const d = b.clone().sub(a), L = d.length(); m.position.copy(a).add(b).multiplyScalar(.5); m.scale.set(1, L, 1); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); };

  // ───────── light: a low morning sun from the front right, raking through the studs; cool sky fill ─────────
  const SUN0 = V(-.58, -.43, -.73).normalize(), SUN = SUN0.clone();
  const sun = new THREE.DirectionalLight('#ffcb90', 4.1); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -.0003; sun.shadow.normalBias = .02; sc.add(sun, sun.target);
  const setBox = (cx, cz, span) => { sun.target.position.set(cx, 0, cz); sun.position.set(cx, 0, cz).addScaledVector(SUN, -320); Object.assign(sun.shadow.camera, { left: -span, right: span, top: span, bottom: -span, near: 150, far: 520 }); sun.shadow.camera.updateProjectionMatrix(); };
  const hemi = new THREE.HemisphereLight('#a3bcdc', '#7a6448', .44); sc.add(hemi);
  postChain(w, { ao: 1.0, aoRadius: 1.1, bloom: .14, radius: .5, threshold: .92, dof: { focus: 20, aperture: .0006, maxblur: .007 }, vignette: .3, grain: .045, split: ['#46658a', '#ffd6a0', .07] });
  // a gentle print-like S-curve in display space (deeper mid shadows, held highlights), just before the finishing pass
  { const look = new ShaderPass({ uniforms: { tDiffuse: { value: null }, amt: { value: .3 }, sat: { value: 1.0 } },
      vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
      fragmentShader: `uniform sampler2D tDiffuse; uniform float amt, sat; varying vec2 vUv;
        void main(){ vec4 c = texture2D(tDiffuse, vUv); vec3 x = clamp(c.rgb, 0., 1.); vec3 s = x * x * (3. - 2. * x); c.rgb = mix(x, s, amt);
          float l = dot(c.rgb, vec3(.299, .587, .114)); c.rgb = mix(vec3(l), c.rgb, sat); gl_FragColor = c; }` });
    const P = w.post.comp.passes; w.post.comp.insertPass(look, P.indexOf(w.post.fin)); w.post.look = look; }

  // ───────── cameras ─────────
  const Ce = V(BX1, BTOP, BZ1 - .34), cO = (o) => Ce.clone().add(V(...o)).toArray();
  const EYE = FL + 5.25, ME = { p: cO([-1.01, 2.8, 2.78]), l: cO([-1.33, 0, -.31]), fov: 36 }, HOLD = .45;   // ME: WIN2's FIN less the table end
  const VW = 5.2, ZC = 8, TD = 2.2, PITCH = Math.tan(13 * Math.PI / 180);   // walking speed (ft/s), the step at the cut (z), the final ease (s), 13 degrees down
  const P = {
    // R3: the cut lands on D's last frame (the same rule, overhang and lens) and holds 14 frames; then one crane rises and
    // backs away over the bunk until both frames and the edge of the subdivision are in view, still easing out when it cuts
    // inside the 1981 frame on "1,560"
    e1: gpath([{ t: T0, ...ME }, { t: T0 + HOLD, ...ME }, { t: S2a, p: [60, 18, 56], l: [6, 4, -6], fov: 38, rin: .2, rout: .62, bow: [4, 6, 2], dir: 1 }]),
    // R3 walk: a steady dolly at eye height with no bob. It comes in through the 1981 front door; on "to" the cut lands at
    // the same step inside the 2014 frame, the 1981 back line comes up ahead and passes under the lens, and the walk eases
    // to a stop well inside the extra depth just before "They've"
    e2a: t => { const z = ZC + VW * (S2b - t); return { p: V(A.x, EYE, z), l: V(A.x, EYE - PITCH * 12, z - 12), fov: 44 }; },
    e2b: t => { const u = clamp(t - S2b, 0, S3a - S2b), tc = S3a - S2b - TD, v = clamp((u - tc) / TD);
      const d = VW * Math.min(u, tc) + (u > tc ? VW * TD * (v / 2 + Math.sin(Math.PI * v) / (2 * Math.PI)) : 0), z = ZC - d;
      return { p: V(B.x, EYE, z), l: V(B.x, EYE - PITCH * 12, z - 12), fov: 44 }; },
    // both frames from above: one slow push while the 2025 line is snapped
    e3a: gpath([{ t: S3a, p: [22, 76, 108], l: [-10, 0, -3], fov: 38 }, { t: S3b + .4, p: [27, 64, 93], l: [1, 0, -4], fov: 38, rin: .25, rout: .3 }]),
    // R3: the cut lands above the square and settles onto it by 134.5 (critically damped: no braking at a key), then
    // creeps in by a few inches until "38%"; after the card it rises and backs away, still moving at the cut
    e3b: (() => { const P0 = V(SQ.x - 1.5, FL + 3.1, SQ.z + 3.3), L0 = V(SQ.x + .5, FL, SQ.z - .55), P1 = V(SQ.x - .22, FL + 1.72, SQ.z + 1.32), L1 = V(SQ.x + .62, FL, SQ.z - .6),
        P2 = V(SQ.x - .14, FL + 1.6, SQ.z + 1.2), L2 = V(SQ.x + .63, FL, SQ.z - .61), P3 = V(SQ.x - .4, FL + 3.2, SQ.z + 2.35), L3 = V(SQ.x + .6, FL, SQ.z - .6), tR = t38 + .6;
      return t => { const u = Math.max(0, t - S3b), g = (1 + 3.6 * u) * Math.exp(-3.6 * u), h = glide((t - S3b) / (tR - S3b), .35, .45), r = glide((t - tR) / (S4a - tR), .6, 0);   // still rising at full speed through the cut
        const p = P1.clone().lerp(P2, h).addScaledVector(P0.clone().sub(P1), g).lerp(P3, r), l = L1.clone().lerp(L2, h).addScaledVector(L0.clone().sub(L1), g).lerp(L3, r);
        return { p, l, fov: lerp(34, 36, g), s: 1 - g }; }; })(),
    // R3: one continuous move from the bunk (emptying in time-lapse) up and across to the next lot, where a 40 ft wall is
    // walked up in real time and lands on "build,"; the move is still easing out at the cut
    e4a: (() => { const g = gpath([{ t: S4a, p: [40, 2.6, 41.5], l: [47.5, 2.0, 29.5], fov: 36 }, { t: S4b + .3, p: [49, 4.6, 39], l: [74, 4.4, 18.5], fov: 34, rin: .3, rout: .6 }]); return t => g(t); })(),
    e4b: tPath([{ t: S4b, p: [PIN.x + .32, .6, PIN.z + 2.4], l: [PIN.x - .05, .42, PIN.z - 25], fov: 32 }, { t: S4c, p: [PIN.x + .26, .95, PIN.z + 2.0], l: [PIN.x - .1, .9, PIN.z - 40], fov: 32 }]),
    e4c: tPath([{ t: S4c, p: [SG.x - 2.45, 4.45, SG.z + 3.45], l: [SG.x - 3.3, 4.0, SG.z + .62], fov: 34 }, { t: tComp - .25, hold: 1, p: [SG.x - 2.6, 4.41, SG.z + 3.2], l: [SG.x - 3.32, 4.0, SG.z + .62], fov: 34 },
      { t: tAvail, p: [SG.x - 3.5, 4.85, SG.z + 7.3], l: [SG.x - 1.55, 4.65, SG.z], fov: 34, v: [-.08, .04, .24], vl: [-.04, 0, 0] }, { t: S4d, p: [SG.x - 3.6, 4.9, SG.z + 7.6], l: [SG.x - 1.6, 4.65, SG.z], fov: 34 }]),
    e4d: tPath([{ t: S4d, p: [52, 10.5, 76], l: [14, 4, 28], fov: 40 }, { t: S5, p: [46, 10, 78], l: [11, 4, 28], fov: 40 }]),
    e5: tPath([{ t: S5, p: [DX - 5, FL + 5.6, DZ + 36], l: [DX - .4, FL + 4.6, DZ], fov: 34, v: [.9, -.05, -5.5] }, { t: t27 - .45, p: [DX - .25, FL + 5.05, DZ + 6.4], l: [DX - .72, FL + 5.55, DZ], fov: 32 },
      { t: END + .1, p: [DX - .1, FL + 5.45, DZ + 3.5], l: [DX - .55, FL + 5.62, DZ], fov: 32 }]),
  };
  const SHB = { e1: [36, 22, 30], e2a: [A.x, 8, 36], e2b: [B.x, 4, 40], e3a: [-8, 8, 90], e3b: [SQ.x + 3, SQ.z - 4, 12], e4a: [70, 20, 60], e4b: [PIN.x, PIN.z - 20, 40], e4c: [SG.x, SG.z - 8, 26], e4d: [20, 18, 90], e5: [DX, DZ - 2, 36] };

  // ───────── sound ─────────
  SFX.push({ t: T0, kind: 'room', world: 'site_morning', until: END + .3, gain: .8 }, { t: T0, kind: 'cut_soft', gain: .45 }, { t: T0 + HOLD, kind: 'whoosh', dur: 3.6, gain: .13 },
    { t: S2a, kind: 'cut_soft', gain: .4 }, { t: S2b, kind: 'cut_soft', gain: .3 }, { t: S3a, kind: 'cut_soft', gain: .35 }, { t: S3b, kind: 'cut_soft', gain: .35 });
  // a chalk line snapped on the deck: the string's dull slap, a breath of dust; the hatch is rubbed in; quieter from the air
  for (const [ts, gn] of [[S2b + .3, 1], [S2b + .8, 1], [S2b + 1.05, 1], [tShr + .05, .45], [tShr + .3, .45], [tShr + .55, .45]]) SFX.push({ t: ts, kind: 'stamp', gain: .75 * gn }, { t: ts, kind: 'thud', gain: .32 * gn }, { t: ts + .02, kind: 'sand', dur: .45, gain: .12 * gn });   // R3: a heavier slap (a low body under the knock)
  SFX.push({ t: S2b + .55, kind: 'chalk', dur: .4, gain: .32 }, { t: S2b + 1.0, kind: 'chalk', dur: .8, gain: .28 });
  // R3: the price is pencilled right after the camera settles on the square (tDraw, as in frame()); the tag lands at tDraw + 2.17
  { const tDraw = S3b + 1.55; for (let i = 0; i < 4; i++) SFX.push({ t: tDraw + i * .3, kind: 'pencil', dur: .27, gain: .5 }); SFX.push({ t: tDraw + 2.17, kind: 'paperland', gain: .5 }); }
  SFX.push({ t: tRose - .02, kind: 'pencil', dur: .28, gain: .6 }, { t: tRose + .4, kind: 'pencil', dur: t38 - tRose - .38, gain: .45 },
    { t: S4a, kind: 'cut_soft', gain: .4 }, { t: S4a + .1, kind: 'timelapse', dur: 1.0, gain: .4 }, { t: tR0 + .25, kind: 'creak', dur: 1.2, gain: .3 }, { t: tWL - 1.0, kind: 'creak', dur: 1.0, gain: .38 },
    { t: tWL, kind: 'thud', gain: 1.3 }, { t: tWL + .01, kind: 'brick', gain: 1.0 }, { t: tWL + .07, kind: 'thud', gain: .62 }, { t: tWL + .03, kind: 'sand', dur: .7, gain: .2 },
    { t: S4b, kind: 'cut_soft', gain: .4 }, { t: tLand - .1, kind: 'sand', dur: 1.3, gain: .3 }, { t: S4c, kind: 'cut_soft', gain: .4 });
  for (let i = 0; i < 12; i++) SFX.push({ t: S4c + .5 + i * .2, kind: 'pen', gain: .35 });
  SFX.push({ t: S4d, kind: 'whoosh', dur: 2.6, gain: .14 }, { t: S5, kind: 'cut_soft', gain: .45 }, { t: S5 + .05, kind: 'whoosh', dur: t27 - .45 - S5, gain: .08 }, { t: t48 - .15, kind: 'tag_swing', dur: 1.1, gain: .55 });

  // the bunk empties over the build shot; the wall next door is tilted up
  // R3: the bunk empties in a one-second time-lapse; the wall then rises for 2.2 s, accelerating as the crew walks it up, and
  // lands against the braces' cleats on "build,"
  const emptyK = t => ease(ramp(t, S4a + .12, S4a + 1.05)), tiltK = t => 1 - Math.cos(Math.PI / 2 * ramp(t, tR0, tWL));
  const bunkBoards = bunkIM.map(im => im.userData.list.map((s, i) => ({ i, s, M: (() => { const m = new THREE.Matrix4(); im.getMatrixAt(i, m); return m; })() })));
  let lastEmpty = -1;
  const setEmpty = k => { const gone = Math.round(k * 9 * BK.nW); if (gone === lastEmpty) return; lastEmpty = gone; const Z = new THREE.Matrix4().makeScale(0, 0, 0);
    bunkIM.forEach((im, b) => { bunkBoards[b].forEach(({ i, s, M }) => { const layer = Math.round((s[1] - dun - bt / 2) / bt), col = Math.round((s[2] - (BK.z - BK.nW * bw / 2) - bw / 2) / bw);
      const order = (BK.nL - 1 - layer) * BK.nW + (col * 7 + layer * 5) % BK.nW; im.setMatrixAt(i, s[3] === 'x' && order < gone ? Z : M); }); im.instanceMatrix.needsUpdate = true; }); };

  const shot = { id: 'lay2', t0: T0, t1: END + 1, world: w,
    frame(t) {
      const id = shotOf(t);
      // the rule is on the bunk only in e1; the bunk empties in e4a and stays emptied
      rule.group.visible = id === 'e1';
      // e4a is a time-lapse: the bunk empties in jumps (8 exposures a second) while the sun swings round; the wall next door is then walked up in real time
      const tq = t < S4a + .12 ? t : S4a + .12 + Math.floor((t - S4a - .12) / .125) * .125; setEmpty(t < S4a ? 0 : emptyK(tq)); bands.forEach(b => b.visible = t < S4a + .4);
      { const k = tiltK(t), dt = t - tWL; tiltW.rotation.x = (1 - k) * (-Math.PI / 2) + (dt > 0 ? .02 * Math.exp(-dt * 7) * Math.sin(dt * 24) : 0); tiltW.updateMatrixWorld(true);
        // each brace hangs from a nail 6 ft up the wall; its foot drags across the deck toward the wall until it meets the cleat
        for (const { b, bx } of braces) { const pin = tiltW.localToWorld(V(bx - .2, 6, 0)), hy = Math.max(0, pin.y - FL - .06), foot = V(pin.x, FL + .06, pin.z - Math.sqrt(Math.max(0, 81 - hy * hy)));
          b.position.copy(pin).add(foot).multiplyScalar(.5); b.quaternion.setFromUnitVectors(V(0, 1, 0), pin.clone().sub(foot).normalize()); } }
      { const tl = id === 'e4a' ? .5 * ease(ramp(t, S4a + .12, S4a + 1.05)) : 0; SUN.copy(SUN0).applyAxisAngle(V(0, 1, 0), -.95 * tl); SUN.y -= .1 * tl; SUN.normalize();
        sun.color.set('#ffcb90').lerp(new THREE.Color('#ffae68'), tl); sun.intensity = 4.1 - .7 * tl; }
      // R3 the square foot: the pencil comes in from the lower right (the hand is just out of frame), draws the four sides
      // round the framing square's inside corner in one loop and is drawn away again; it never hangs in the air
      const tDraw = S3b + 1.55, sd = [0, 1, 2, 3].map(i => tDraw + i * .3), dk = sd.map(a => ease(ramp(t, a, a + .27))), endD = sd[3] + .27;
      sides.forEach(({ m, a, b }, i) => { const k = dk[i]; m.visible = k > .001; const e = a.clone().lerp(b, k), mid = a.clone().add(e).multiplyScalar(.5), L = a.distanceTo(e); m.position.set(mid.x, .002, mid.z); m.scale.set(Math.max(.001, L), 1, 1); m.rotation.z = Math.abs(b.x - a.x) > .5 ? 0 : Math.PI / 2; });
      // the tag flutters down into the square (a paper tag falls slowly and rocks), lands, slides a little: it is in place
      // about three seconds before "rose", so $112 can be read
      const tDrop = tDraw + 1.55, tTagL = tDrop + .62, ctr = fsq.localToWorld(IC.clone().add(V(.5, 0, -.5)));
      { const dt = t - tDrop, s1 = clamp(dt / .62), y = dt < 0 ? 1.5 : dt < .62 ? 1.5 * (1 - Math.pow(s1, 1.5)) : 0, sl = dt > .62 ? .035 * (1 - Math.exp(-(dt - .62) * 9)) : 0;
        sqTag.visible = dt > -.05; sqTag.position.set(ctr.x + .02 + sl * .6, FL + .012 + y, ctr.z + .03 + sl * .4);
        sqTag.rotation.set(-Math.PI / 2 + (dt < .62 ? .5 * (1 - s1) * Math.sin(s1 * 10) : 0), (dt < .62 ? .3 * (1 - s1) * Math.cos(s1 * 8) : 0), .12 + (dt < .62 ? .7 * (1 - s1) : 0)); sqTag.updateMatrixWorld(true);
        tagRest.position.set(ctr.x + .02 + .021, FL + .012, ctr.z + .03 + .014); tagRest.rotation.set(-Math.PI / 2, 0, .12); tagRest.updateMatrixWorld(true); }
      // on "rose" the pencil comes back in, strikes 2020's price, writes 2025's beside it and is drawn away
      const tS = tRose - .02, tW = tRose + .4, tWe = t38 + .02;
      drawTag(clamp((t - tS) / .28), clamp((t - tW) / (tWe - tW)));
      { const tg = (u, v) => fsq.worldToLocal((t < tTagL ? tagRest : sqTag).localToWorld(TAGU(u, v))), AW = V(1.1, .5, 1.1);
        const eo = k => Math.sin(k * Math.PI / 2), ei = k => 1 - Math.cos(k * Math.PI / 2);
        const come = (a, t0, t1) => a.clone().addScaledVector(AW, 1 - eo(ramp(t, t0, t1))), go = (a, t0, t1) => a.clone().addScaledVector(AW, ei(ramp(t, t0, t1)));
        let tip = null, lift = 0;
        if (t >= tDraw - .45 && t < sd[0]) tip = come(sides[0].a, tDraw - .45, sd[0]);
        else if (t >= sd[0] && t < endD) { let i = dk.findIndex(k => k < 1); if (i < 0) i = 3; tip = sides[i].a.clone().lerp(sides[i].b, dk[i]); }
        else if (t >= endD && t < endD + .45) tip = go(sides[3].b, endD + .05, endD + .45);
        else if (t >= tS - .42 && t < tS) tip = come(tg(.037, .664), tS - .42, tS);
        else if (t >= tS && t < tS + .28) { const k = ramp(t, tS, tS + .28); tip = tg(.037 + .389 * k, .664 - .078 * k); }
        else if (t >= tS + .28 && t < tW) { const k = ease(ramp(t, tS + .28, tW)); tip = tg(.426, .586).lerp(tg(.53, .66), k); lift = .04 * Math.sin(Math.PI * k); }
        else if (t >= tW && t < tWe) { const k = clamp((t - tW) / (tWe - tW)); tip = tg(.53 + .42 * k, .64 + .07 * Math.sin(k * 26) - .04 * k); }
        else if (t >= tWe && t < tWe + .5) tip = tg(.95, .62).addScaledVector(V(1.0, .1, 1.6), ei(ramp(t, tWe + .05, tWe + .5)));   // out low to the right, clear of the +38% card
        pencil.visible = id === 'e3b' && !!tip;
        if (tip) { pencil.quaternion.copy(PQ); pencil.position.set(tip.x, tip.y + lift + .002, tip.z); } }
      // the chalk: three blue snaps, the hatch drawn in from the front, the crayon year; on "shrinking" three orange snaps and "2025"
      const snB = [S2b + .8, S2b + .3, S2b + 1.05],   // R3: the back line (ahead of the walk) first, then the sides
        snO = [0, 1, 2].map(i => tShr + .05 + i * .25);
      AF.forEach((m, i) => { m.visible = t > snB[i]; m.material.opacity = .82 + .18 * Math.exp(-(t - snB[i]) * 6); });
      OF.forEach((m, i) => { m.visible = OH[i].visible = t > snO[i]; m.material.opacity = .9 + .1 * Math.exp(-(t - snO[i]) * 6); OH[i].material.opacity = .85 * ease(ramp(t, snO[i], snO[i] + .5)); });
      setHatch(ease(ramp(t, S2b + 1.0, S2b + 1.75)));
      puffs.length = 0; if (id === 'e4a') { for (const P of WPUFF) puffs.push([P, tWL + .02, [.86, .77, .62]]); } else { AF.forEach((m, i) => puffs.push([m, snB[i], [.62, .78, 1]])); OF.forEach((m, i) => puffs.push([m, snO[i], [1, .74, .52]])); } setDust(t);
      yr81.visible = t > S2b + .55; crayonM.opacity = ease(ramp(t, S2b + .55, S2b + .9));
      RING.forEach(m => { const k = ease(ramp(t, tShr + .6, tShr + 1.2)); m.visible = k > .001; m.material.opacity = k * (id === 'e3b' ? .35 : 1); });   // R3: up close the rub is a light dusting, so the deck still reads
      yr25.visible = t > tShr + .75; crayon25M.opacity = ease(ramp(t, tShr + .75, tShr + 1.15));
      // land, competition
      setPaint(ease3(ramp(t, tLand - .1, tLand + 1.25)) * (t > S4b ? 1 : 0));
      flags.forEach((f, j) => { const p = f.geometry.attributes.position, p0 = f.userData.p0; for (let i = 0; i < p.count; i++) { const y = p0[3 * i + 1], k = -y / 1.2; p.setZ(i, p0[3 * i + 2] + .22 * k * Math.sin(t * 5.2 + j * 2 + y * 4)); p.setX(i, p0[3 * i] + .12 * k * Math.sin(t * 3.7 + j + y * 3)); } p.needsUpdate = true; f.geometry.computeVertexNormals(); });
      drawList(t < S4c ? 0 : clamp((t - S4c - .3) / .11, 0, 16));
      // the door tag
      const fk = ease3(ramp(t, t48 - .15, t48 + .45)); dtag.rotation.y = Math.PI * fk + .06 * Math.sin(t * 1.3); dtag.rotation.z = .04 * Math.sin(t * 1.05); dtag.updateMatrixWorld(true); dtag.visible = twine.visible = t > S5 - .1;
      aimT(twine, V(DX, HB - .02, DZ + .02), dtag.localToWorld(V(0, -.02, 0)));
      // camera, light, focus
      const c = P[id](t); if (['e3a', 'e4d', 'e5'].includes(id)) c.p.add(breathe(t, id === 'e5' ? .004 : .05, 3));
      const [bx, bz, sp] = SHB[id]; setBox(bx, bz, sp);
      const near = { e1: .05, e2a: .3, e2b: .3, e3a: 1, e3b: .05, e4a: .1, e4b: .05, e4c: .1, e4d: 1, e5: .1 }[id]; w.camera.near = near;
      const d = v => c.p.distanceTo(v);
      const cs = id === 'e1' && t > T0 + HOLD ? ease(clamp(c.s * 2.2)) : 0;
      const focus = { e1: lerp(d(V(BX1 - .77, BTOP, BZ1 - .34)), d(V(22, 6, 18)), cs),   // starts on D's focus (the middle of the rule)
        e2a: 15, e2b: 15, e3a: d(V(-10, 4, 4)), e3b: d(fsq.localToWorld(IC.clone().add(V(.5, 0, -.5)))),
        e4a: lerp(d(V(BK.x - 1, 1.8, BK.z)), d(V(N.x - 8, FL + 3.5, N.z + N.D / 2 - 2)), ease(ramp(t, S4a + .7, S4a + 1.8))), e4b: d(PIN.clone().add(V(0, .5, 0))), e4c: d(SG.clone().add(V(-3.35, 4.0, .62))) * (1 - ease(ramp(t, tComp - .1, tAvail - .2))) + d(SG.clone().add(V(-.3, 5.0, .2))) * ease(ramp(t, tComp - .1, tAvail - .2)), e4d: d(V(20, 4, 24)), e5: d(V(DX, HB - 1.2, DZ)) }[id];
      const ap = { e1: lerp(.0014, .00006, cs), e2a: .0008, e2b: .0008, e3a: .00004, e3b: lerp(.001, .0016, ease(ramp(t, S3b + .6, S3b + 1.6))) * (1 - .4 * ease(ramp(t, t38 + .6, S4a))), e4a: .0009, e4b: .004, e4c: .003, e4d: .00006, e5: t < t27 - 1.2 ? lerp(.0004, .003, ease(ramp(t, S5, t27 - 1.2))) : .003 }[id];
      return { cam: c, dof: { focus, aperture: ap }, grade: { sh: '#4f6a8a', hi: '#ffd9a8', sp: .06, vig: .3 }, exposure: .92, shadow: true };
    },
    ov(t) {
      let h = ''; const id = shotOf(t);
      const seg = t < S4a ? 0 : t < S5 ? 1 : 2;
      const B0 = [[['M', 'IL'], 'Census Bureau: Characteristics of New Housing · median floor area of new single-family homes sold; median sales price per sq ft'], [['C'], 'Concept: three things a new home’s price reflects'], [['M'], 'Census Bureau: New Residential Sales; CPS ASEC H-5 · median new home price ÷ median household income']][seg];
      const segA = seg === 0 ? vis(t, T0 + .5, S4a - .3) : seg === 1 ? vis(t, S4a + .1, S5 - .35) : vis(t, S5 + .2);
      h += badges(B0[0], segA) + credit(B0[1], segA);
      // R3: D's last overlays carry across the cut unchanged (WIN2 draws the same ones with the same fades): the 2025 reading,
      // its badges and credit go as the crane gets under way; the 1970 label goes first, since the lumber has no mark
      { const XC = 1 - ease(ramp(t, T0 + .22, T0 + .5)), XM = 1 - ease(ramp(t, T0 - .15, T0 + .2));
        if (XM > .001) { const MK = proj(w, [BX1 - 4.5 + 5.358 * .5, BTOP, BZ1 - .34]);
          h += lead(MK.x, MK.y, MK.x - 36, MK.y - 104, XM, '#7a3f12') + `<div style="${CARD};left:${MK.x - 210}px;top:${MK.y - 168}px;opacity:${XM};padding:8px 16px 10px"><div style="font:700 34px/1.2 Inter;color:#7a3f12;white-space:nowrap">1970 · 5.4 years</div></div>`; }
        if (XC > .001) { rule.leaves[9].updateWorldMatrix(true, false); const q = proj(w, rule.leaves[9].localToWorld(V(.545 * .5, .01, 0)));
          h += badges(['M', 'MD', 'IL'], XC) + credit('Census Bureau: New Residential Sales; CPS ASEC H-5', XC) + lead(q.x, q.y, 1240, 400, XC, '#26303c')
            + `<div style="${CARD};left:1170px;top:236px;opacity:${XC}"><div style="font:700 32px/1.1 Inter;color:#26303c">2025</div><div style="font:800 96px/1 Fraunces;color:#26303c">9.5 <span style="font:700 46px Inter">years</span></div><div style="font:600 34px/1.3 Inter;color:#4c5866">to save 20% down</div></div>`; } }
      // what the frames are: from the moment both are in view
      const qA = vis(t, T0 + 1.9, S3b - .4);
      if (qA > .001) h += `<div style="${CARD};right:72px;top:158px;opacity:${qA * .96};padding:8px 16px;white-space:nowrap"><div style="font:600 28px/1.25 Inter;color:#4c5866">illustrative frames at the median floor area, on one level · not actual houses</div></div>`;
      // 1981 and 2014
      const a81 = vis(t, tFifteen - .05, S3b - .4), a14 = vis(t, S2b + .05, S3b - .4), k14 = ease(ramp(t, t2500 - .05, t2500 + .35)), shA = ease(ramp(t, tShr - .05, tShr + .45));
      const fig = (yr, txt, col, a, side, extra = '', kt = 1) => `<div style="${CARD};${side}:96px;top:${236 + 10 * (1 - a)}px;opacity:${a};border-left:12px solid ${col}"><div style="font:800 64px/1 Fraunces;color:#2b1e12">${yr}</div><div style="overflow:hidden;max-height:${(64 * kt).toFixed(1)}px;opacity:${kt.toFixed(3)}"><div style="font:700 44px/1.25 Inter;margin-top:6px;white-space:nowrap">${txt}</div></div>${extra}</div>`;
      if (id === 'e3a') { const pa = proj(w, [A.x, FL + WH + .5, A.z]), pb = proj(w, [B.x, FL + WH + .5, B.z]);
        if (a81 > .001) h += lead(pa.x, pa.y, 300, 420, a81, '#2f6fc4'); if (a14 > .001) h += lead(pb.x, pb.y, 1620, 470, a14 * (1 - shA * .0), '#5a4a36'); }
      // the 1981 card carries the blue of its chalk footprint; the 2014 card takes the orange line's "smaller since" on "shrinking"
      if (a81 > .001) h += fig('1981', 'about 1,560 sq ft', '#3f86e0', a81, 'left');
      // the 2014 card comes with the cut into its frame; its figure on "2,500"
      if (a14 > .001) h += fig('2014', 'over 2,500 sq ft', '#8a6a44', a14, 'right', `<div style="overflow:hidden;max-height:${70 * shA}px;opacity:${shA}"><div style="font:600 38px/1.3 Inter;color:#4c5866;margin-top:6px;display:flex;align-items:center;gap:14px"><span style="display:inline-block;width:40px;height:10px;border-radius:3px;background:#e8762a"></span>smaller since</div></div>`, k14);
      // the square foot: one card, the change first
      const qq = vis(t, t38 - .1, S4a - .3);
      if (qq > .001) h += `<div style="${CARD};right:96px;top:${236 + 10 * (1 - qq)}px;opacity:${qq};border-left:12px solid #c4521f;padding:14px 26px 16px">
        <div style="font:800 112px/1 Fraunces;color:#a8401a;letter-spacing:-.01em">+38%</div>
        <div style="font:700 44px/1.2 Inter;color:#1d2430;margin-top:8px">about $112 → $155</div>
        <div style="font:600 30px/1.3 Inter;color:#4c5866;margin-top:6px">median price per sq ft · 2020 to 2025</div></div>`;
      // the three causes
      const cause = (n, l1, l2, a) => a > .001 ? `<div style="${CARD};left:96px;top:${236 + 10 * (1 - a)}px;opacity:${a}"><div style="font:800 46px/1.15 Inter">${n} · ${l1}</div><div style="font:600 36px/1.3 Inter;color:#4c5866">${l2}</div></div>` : '';
      if (id === 'e4a') h += cause(1, 'cost to build', 'lumber, labor, materials', vis(t, tBuild - .3, S4b - .1));
      if (id === 'e4b') h += cause(2, 'land', 'the lot under it', vis(t, tLand - .05, S4c - .1));
      if (id === 'e4c') h += cause(3, 'competition', 'buyers for the homes available', vis(t, tComp - .1, S4d - .1));
      if (id === 'e4d') { const a = vis(t, S4d + .5, S5 - .35); [[V(BK.x, BTOP, BK.z), '1 · cost to build', 1020, 640], [V(PIN.x, .5, PIN.z), '2 · land', 280, 760], [V(SG.x, 6.8, SG.z), '3 · competition', 760, 300]].forEach(([p, l, x, y], i) => {
          const q = proj(w, p), ai = a * ease(ramp(t, S4d + .5 + i * .25, S4d + 1.0 + i * .25)); if (ai > .001 && onScreen(q)) h += lead(q.x, q.y, x + 40, y + 30, ai) + `<div style="${CARD};left:${x}px;top:${y - 40}px;opacity:${ai};white-space:nowrap"><div style="font:800 40px/1.15 Inter">${l}</div></div>`; }); }
      // the tag's reading, as a card for the phone
      const r70 = vis(t, t27 - .05), r25 = vis(t, t48 + .1);
      if (r70 > .001) h += `<div style="${CARD};left:96px;top:${236 + 10 * (1 - r70)}px;opacity:${r70};background:rgba(246,236,214,.95);color:#2b1e12">
        <div style="font:800 30px/1.2 Inter;color:#6a4a2a;letter-spacing:.06em">THE WHOLE PRICE</div>
        <div style="font:600 34px/1.25 Inter;color:#6a4a2a">median new home ÷<br>a year of household income</div>
        <div style="display:flex;gap:40px;margin-top:8px"><div><div style="font:800 40px/1.2 Inter;color:#7a3f12">1970</div><div style="font:800 72px/1 Fraunces;color:#7a3f12">2.7</div></div>
        <div style="opacity:${r25}"><div style="font:800 40px/1.2 Inter;color:#26303c">2025</div><div style="font:800 72px/1 Fraunces;color:#26303c">4.8</div></div></div></div>`;
      return h;
    } };
  window.SFX = SFX;
  return { shots: [shot] };
}
