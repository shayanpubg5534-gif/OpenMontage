// Phase 8 R2 · WIN2 · Act 1, sequence D: the down-payment clock defined (63.2 to 115.7 s), Revision 5.2 narration
// (identical to 5.1 in this span). Replaces WIN.js in the revised reel; WIN.js stays unchanged for the first master.
//
// One renter's kitchen table by a window, in one apartment across three times: an unnamed "now" for the definition,
// 1970, and 2025. Units are feet. The idea of the sequence: the clock is counted, not stamped. Every year of saving
// becomes one deposit slip laid on the table, peeled from the household-income band, and one leaf of the folding rule
// (the cold open's instrument, 1 leaf = 1 year) opens beside it at the same tempo in both eras (0.4 s a year). In 1970
// the row stops at 5.4 on the table; in 2025 it runs off the end of the table and the rule overhangs into the room.
//   d1 63.2  "Call it the down-payment clock."  The title's brochure is a printed sheet on this table: the camera rises
//            off it, the room's daylight comes up, and the rule's first leaf opens on "clock".
//   d2 65.9  "It doesn't measure how long people actually saved."  Low along an open passbook: uneven deposits,
//            a withdrawal, interest lines. Real saving.
//   d3 69.7  "It asks how long ... if nothing else changed."  A printed MODEL card slides over the passbook; its
//            subtitle is underlined in red pencil on "nothing else changed".
//   d4 74.3  "Household income ... everyone combined."  Top down: two pay statements slide together, the household
//            band drops across them, the card's first line is typed: "everyone combined".
//   d5 79.1  "no interest" stamps 0.00 on the card; "prices and pay hold still": a low angle toward the window, the
//            seasons turn outside and the window light sweeps across the table while every paper stays where it is.
//   d6 84.8  1970: warm late light, calendar 1970, a typed listing. $23,000 and under $9,000 are stamped as spoken.
//   d7 95.4  The count, from the table's front edge: five slips and a fraction, six leaves, a red pencil mark at 5.4.
//   d8 100.9 2025: cool daylight, a printed listing stamped $417,000.
//   d9 109.7 The same framing as d7: about $87,000 is stamped on the band, the count runs at the same tempo, nine slips
//            and a half; the row reaches the table's end and the rule's last leaf overhangs it. Hard cut to E.
// R2 (after the styleframe review): clear-coated oak with worn roughness, paper tooth, contact shadows, a sun beam through
//   the window with dust lit only inside it. 1970 has wallpaper, a curtain, a radio, a classified page, low warm sun and
//   heavier grain; 2025 has plaster, a raised blind, a phone, a higher cooler sun. Both counts run from one wide and end
//   on the same 1.3 s move to the same low frame at the table's end; in 2025 the rule passes the red 1970 mark ("1970 ·
//   5.4 years") and focus racks to the 9.5 tip. The two photographs are brief full-frame inserts with date and credit
//   (1973 Potomac aerial at 86.8 s, Springville 2022 at 103.0 s) instead of window backgrounds. Overlays: one ledger card
//   per era, the slip legend during the count only, one reading card per era; all clear before the cut to E.
// Illustration of a model; figures: Census Bureau, New Residential Sales; CPS ASEC H-5 (exact inputs: 1970 $23,400 and
// $8,734 → 5.36 years; 2025 $417,400 and $87,460 → 9.54 years; research/data/derived/model_2b_outputs.json). No people.
import { THREE, world, postChain, ease, ease3, sm, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, wfindEnd, K, breathe } from '../../phase7/anim/rt.js';
import { std, mesh, box, rbox, paper as paperLib, contact, rng, noiseTex, woodTex } from '../../phase6b/keyframes/lib.js';
import * as PH from '../../phase7b/anim/ph.js';
import { makeRule, makeMark } from '../../phase7c/anim/rule.js';
import * as BR from './brochure.js';
import { show as showBro } from './BRO.js';

const SFX = [];
const W1 = (k, w, n = 0) => wfind(k, w, n), W1e = (k, w, n = 0) => wfindEnd(k, w, n);
const CARD = 'position:absolute;background:rgba(250,246,238,.93);border-radius:10px;box-shadow:0 4px 18px rgba(30,30,40,.16);padding:12px 20px 14px;color:#1d2430';
const lead = (ax, ay, bx, by, a, col = '#2a2f3a') => a > .001 ? `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;opacity:${a.toFixed(3)}"><path d="M${ax} ${ay} L${bx} ${by}" stroke="${col}" stroke-width="3" fill="none"/><circle cx="${ax}" cy="${ay}" r="7" fill="${col}"/></svg>` : '';
const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const ctex = (c, rep) => { const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 16; if (rep) { T.wrapS = T.wrapT = THREE.RepeatWrapping; T.repeat.set(...rep); } return T; };
const TYPE = '"Courier 10 Pitch", "Liberation Mono", monospace';
// paper tooth: a fine fiber relief that the raking window light picks up on every sheet
let TOOTH = null;
const toothTex = () => { if (TOOTH) return TOOTH; const c = cv(512, 512), g = c.getContext('2d'), r = rng(808); g.fillStyle = '#808080'; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 9000; i++) { const v = 96 + r() * 80 | 0, x = r() * 512, y = r() * 512, a = r() * 6.3, l = 3 + r() * 10; g.strokeStyle = `rgba(${v},${v},${v},.55)`; g.lineWidth = .6 + r(); g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
  TOOTH = new THREE.CanvasTexture(c); TOOTH.wrapS = TOOTH.wrapT = THREE.RepeatWrapping; TOOTH.repeat.set(3, 3); return TOOTH; };
const paper = (map, w, h, o = {}) => { const g = paperLib(map, w, h, o), m = g.children[0].material; m.bumpMap = toothTex(); m.bumpScale = .5; m.roughness = .88; return g; };

// a smooth camera path parameterised by time: cubic Hermite through keys {t, p, l, fov}, tangents from the neighbours
// (C1 in time, so speed never jumps at a key); the ends ease unless a key gives a velocity (v: [dx, dy, dz] per second)
export function tPath(keys) {
  const n = keys.length, T = keys.map(k => k.t), P = keys.map(k => V(...k.p)), L = keys.map(k => V(...k.l)), F = keys.map(k => k.fov ?? 32);
  const tanV = (A, vk) => A.map((a, i) => { if (keys[i][vk]) return V(...keys[i][vk]); if (i === 0 || i === n - 1 || keys[i].hold) return V(0, 0, 0);
    return A[i + 1].clone().sub(A[i - 1]).multiplyScalar(1 / (T[i + 1] - T[i - 1])); });
  const mP = tanV(P, 'v'), mL = tanV(L, 'vl'), mF = F.map((f, i) => (i === 0 || i === n - 1 || keys[i].hold) ? 0 : (F[i + 1] - F[i - 1]) / (T[i + 1] - T[i - 1]));
  const H = (s) => { const s2 = s * s, s3 = s2 * s; return [2 * s3 - 3 * s2 + 1, s3 - 2 * s2 + s, -2 * s3 + 3 * s2, s3 - s2]; };
  return t => { if (n === 1 || t <= T[0]) return { p: P[0].clone(), l: L[0].clone(), fov: F[0] }; if (t >= T[n - 1]) return { p: P[n - 1].clone(), l: L[n - 1].clone(), fov: F[n - 1] };
    let i = 0; while (i < n - 2 && t > T[i + 1]) i++; const h = T[i + 1] - T[i], [a, b, c, d] = H((t - T[i]) / h);
    const hv = (A, M) => A[i].clone().multiplyScalar(a).addScaledVector(M[i], b * h).addScaledVector(A[i + 1], c).addScaledVector(M[i + 1], d * h);
    return { p: hv(P, mP), l: hv(L, mL), fov: F[i] * a + mF[i] * b * h + F[i + 1] * c + mF[i + 1] * d * h }; };
}

// R3 camera moves. glide(u): distance covered at time fraction u for a move whose speed rises on a half-cosine over the
// first rin of its time, cruises, and settles on a half-cosine over the last rout (no braking at keys; acceleration is
// continuous, so a move starts and lands the way a dolly does). gpath(keys): holds and single moves between framings,
// the position on a cubic arc (bow lifts or swings it), aim and lens on the same eased parameter. Each key may carry
// rin, rout and bow for the move that ends on it; two keys with the same framing make a hold.
export const glide = (u, rin = .3, rout = .4) => { u = clamp(u); const A = 1 - (rin + rout) / 2; let d;
  if (u < rin) d = u / 2 - rin / (2 * Math.PI) * Math.sin(Math.PI * u / rin);
  else if (u <= 1 - rout) d = rin / 2 + (u - rin);
  else { const v = 1 - u; d = A - (v / 2 - rout / (2 * Math.PI) * Math.sin(Math.PI * v / rout)); }
  return d / A; };
export function gpath(keys) {
  const n = keys.length;
  return t => { let i = 0; while (i < n - 1 && t >= keys[i + 1].t) i++;
    const A = keys[i]; if (i === n - 1 || t <= keys[0].t) { const K0 = t <= keys[0].t ? keys[0] : A; return { p: V(...K0.p), l: V(...K0.l), fov: K0.fov ?? 32, s: 1 }; }
    const B = keys[i + 1], s = glide((t - A.t) / (B.t - A.t), B.rin ?? .3, B.rout ?? .4), bw = V(...(B.bow || [0, 0, 0]));
    const pa = V(...A.p), pb = V(...B.p), c1 = pa.clone().lerp(pb, 1 / 3).add(bw), c2 = pa.clone().lerp(pb, 2 / 3).add(bw), q = 1 - s;
    const p = pa.multiplyScalar(q * q * q).addScaledVector(c1, 3 * q * q * s).addScaledVector(c2, 3 * q * s * s).addScaledVector(pb, s * s * s);
    return { p, l: V(...A.l).lerp(V(...B.l), s), fov: lerp(A.fov ?? 32, B.fov ?? 32, s), s }; };
}
// R3 rule and slip physics. A leaf is flicked open: it speeds up, meets its hinge stop still moving (the click) and
// rebounds a few degrees. rule.js eases each swing with ease3, so the wanted angle is passed through ease3's inverse.
const inv3 = s => s < .5 ? Math.cbrt(s / 4) : 1 - Math.cbrt(2 * (1 - s)) / 2;
const SWING = .27, REB = .08;
const leafS = (t, t0) => { const u = (t - t0) / SWING; if (u <= 0) return 0; if (u <= 1) return 2 * u * u - u * u * u;
  const w = (t - t0 - SWING) / REB; return w >= 1 ? 1 : 1 - .02 * Math.sin(Math.PI * w); };
const ruleK = (sum) => { const m = Math.floor(sum + 1e-9), f = sum - m; return f < 1e-6 ? m : m + inv3(f); };

// paper fiber and a little handling: every printed sheet gets it
function fibre(g, w, h, seed, a = .05, col = '110,90,60') { const r = rng(seed); for (let i = 0; i < w * h / 110; i++) { g.fillStyle = `rgba(${col},${r() * a})`; g.fillRect(r() * w, r() * h, 1 + r() * 2, 1); } }
// a rubber-stamp impression in red ink, slightly uneven (as in WIN.js)
function stamp(g, x, y, lines, k, rot, seed, col = '#b3261e') {
  if (k <= .001) return; const r = rng(seed); g.save(); g.translate(x, y); g.rotate(rot); g.globalAlpha = .9 * Math.min(1, k * 1.4);
  const s = 1 + .25 * (1 - ease(k)); g.scale(s, s);
  const w = Math.max(...lines.map(l => { g.font = `800 ${l[1]}px Inter`; return g.measureText(l[0]).width; })) + 44, h = lines.reduce((a, l) => a + l[1] * 1.15, 0) + 30;
  g.strokeStyle = col; g.lineWidth = 6; g.strokeRect(-w / 2, -h / 2, w, h); g.lineWidth = 2; g.strokeRect(-w / 2 + 8, -h / 2 + 8, w - 16, h - 16);
  g.fillStyle = col; g.textAlign = 'center'; let yy = -h / 2 + 15;
  for (const [s2, sz] of lines) { g.font = `800 ${sz}px Inter`; yy += sz * 1.15; g.fillText(s2, 0, yy - sz * .2); }
  g.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 260; i++) { g.globalAlpha = .5 * r(); g.fillRect(-w / 2 + r() * w, -h / 2 + r() * h, 2 + r() * 5, 2 + r() * 3); }
  g.restore();
}
// a red-pencil stroke drawn from x0 to x0 + k·len, a little wavy
function pencilLine(g, x0, y, len, k, seed, col = 'rgba(178,38,30,.9)', wdt = 7) { if (k <= .001) return; const r = rng(seed); g.save(); g.strokeStyle = col; g.lineWidth = wdt; g.lineCap = 'round';
  g.beginPath(); g.moveTo(x0, y); const n = 40; for (let i = 1; i <= n * k; i++) g.lineTo(x0 + len * i / n, y + Math.sin(i * .7 + seed) * 2.2 + (r() - .5) * 1.5); g.stroke(); g.restore(); }

export default async function () {
  for (const f of ['800 60px Inter', '700 40px Inter', '600 40px Inter', '800 60px Fraunces', '600 40px Fraunces', 'italic 600 60px Fraunces', '700 60px Fraunces']) await document.fonts.load(f);
  await PH.load(['p_clearing_1973', 'p_springville_2022']);
  await document.fonts.load(`400 40px ${TYPE}`);
  const w = await world({ fov: 32, exposure: .95, envIntensity: .28 });
  const sc = w.scene; sc.background = new THREE.Color('#1c1915'); w.camera.near = .04; w.camera.far = 200;
  const PHC = document.getElementById('ph');

  // ───────── timing ─────────
  const T0 = K('c1_01.1').s - .3, tClock = W1('c1_01.1', 'clock.'), tDoesnt = W1('c1_01.2', 'doesn'), tActually = W1('c1_01.2', 'actually');
  const tAsks = W1('c1_01.3', 'asks'), tNothing = W1('c1_01.3', 'nothing'), tChanged = W1e('c1_01.3', 'changed.');
  const tHH = K('c1_02.1').s, tEvery = W1('c1_02.1', 'everyone'), tComb = W1('c1_02.1', 'combined.'), tCombE = W1e('c1_02.1', 'combined.');
  const tSav = K('c1_02.2').s, tNo = W1('c1_02.2', 'no'), tPrices = W1('c1_02.2', 'prices'), tStill = W1('c1_02.2', 'still'), tSaveE = W1e('c1_02.2', 'save.');
  const t70 = K('c1_03.1').s, t1970 = W1('c1_03.1', '1970,'), t23 = W1('c1_03.1', '$23,000,'), t9k = W1('c1_03.1', '9,000'), tTenth = W1('c1_03.2', 'tenth'), tReads = W1('c1_03.2', 'reads'), t54 = W1('c1_03.2', '5.4');
  const t25 = K('c1_04.1').s, t2025 = W1('c1_04.1', '2025,'), t417 = W1('c1_04.1', '$417,000,'), t87 = W1('c1_04.1', '87,000.'), tNine = W1('c1_04.2', 'nine'), tYrs = W1('c1_04.2', 'years.');
  const END = K('c1_05.1').s - .2;
  // shot boundaries
  const S2 = K('c1_01.2').s - .02, S3 = K('c1_01.3').s - .05, S4 = tHH - .05, S5 = tSav - .1, S5b = tPrices - .25, S6 = t70 - .08, S7 = K('c1_03.2').s - .1, S8 = t25 - .06, S9 = t87 - .1;
  // the count: 0.4 s a year in both eras; exact model outputs
  const YR = .4, Y70 = 5.358, Y25 = 9.545, C70 = t54 - .07 - Y70 * YR, C25 = t87 + .05, tRead25 = C25 + 9 * YR + .22;
  const leafT = (C, i) => C + (i - 1) * YR;   // leaf i swings over [leafT, leafT + .32]; its slip lands at leafT + .3
  // the matched ending (R3): in both eras the camera leaves the band with the first slip and has settled on the same final
  // framing before the count passes 5.4; in 2025 the rule crosses the 1970 mark at tX25 with the camera still
  const tX25 = C25 + Y70 * YR, S9b = END + 1;
  // one archival photograph per era, cut in on "the median new home" and out before the price is stamped (real dates, credited)
  const INS = [{ a: W1('c1_03.1', 'the') - .25, b: t23 - .55, n: 'p_clearing_1973', A: { u: .5, v: .66, span: .9 }, B: { u: .53, v: .6, span: .84 }, filter: 'saturate(.92) contrast(1.04)',
      label: 'Photograph · near the Potomac River · April 1973', credit: 'John Neubauer · DOCUMERICA (EPA) · National Archives' },
    { a: W1('c1_04.1', 'the') - .25, b: t417 - .55, n: 'p_springville_2022', A: { u: .6, v: .56, span: .56 }, B: { u: .64, v: .55, span: .5 }, filter: 'saturate(.95) contrast(1.03)',
      label: 'Photograph · Springville, Utah · 2022', credit: 'Carol M. Highsmith · Library of Congress' }];
  const [I70, I25] = INS;
  const insOf = t => { for (const I of INS) { const k = ramp(t, I.a, I.a + .16) * (1 - ramp(t, I.b - .2, I.b)); if (k > .001) return { ...I, k }; } return null; };

  // ───────── the room ─────────
  const TY = 2.5, TX = 2.35, TZ = 1.5, X0 = -2.15, ZR = 1.16, ZS = .84, LEAF = .5;   // table top, half-sizes; rule start, rule and slip-row z
  const WZ = -3.6, WX0 = -1.1, WX1 = 2.3, WY0 = 3.0, WY1 = 7.6, WT = .45;           // back wall plane, window opening
  const plaster = std({ map: noiseTex('#cfc6b3', { n: 16000, amp: 9, size: 2, seed: 7, rep: [4, 4] }), roughness: .93 });
  const trim = std({ map: noiseTex('#efe9dc', { n: 5000, amp: 7, size: 2, seed: 9, rep: [2, 2] }), roughness: .5 });
  const wz = WZ - WT / 2, plTex = plaster.map;
  // 1970: a mustard-and-olive kitchen wallpaper of the period (rings, small orange flowers); now and 2025: painted plaster
  const wpCanvas = (() => { const c = cv(512, 512), g = c.getContext('2d'), r = rng(70); g.fillStyle = '#d3bd8a'; g.fillRect(0, 0, 512, 512);
    for (let i = 0; i < 6000; i++) { g.fillStyle = `rgba(${r() < .5 ? '255,250,230' : '90,70,30'},${r() * .06})`; g.fillRect(r() * 512, r() * 512, 2, 2); }
    for (let row = 0; row < 4; row++) for (let col = 0; col <= 4; col++) { const x = col * 128 + (row % 2) * 64, y = row * 128 + 64;
      g.strokeStyle = 'rgba(122,114,60,.55)'; g.lineWidth = 10; g.beginPath(); g.arc(x, y, 46, 0, 7); g.stroke();
      g.strokeStyle = 'rgba(150,140,70,.3)'; g.lineWidth = 3; g.beginPath(); g.arc(x, y, 34, 0, 7); g.stroke();
      g.fillStyle = 'rgba(168,88,46,.62)'; for (let k = 0; k < 6; k++) { const a = k * Math.PI / 3; g.beginPath(); g.arc(x + Math.cos(a) * 13, y + Math.sin(a) * 13, 8.5, 0, 7); g.fill(); }
      g.fillStyle = 'rgba(222,182,104,.8)'; g.beginPath(); g.arc(x, y, 7, 0, 7); g.fill(); }
    return c; })();
  const WALLS = [];
  const wall = (bw, bh, bd, x, y, z, fw, fh) => { const m = std({ map: plTex, roughness: .93 }); box(bw, bh, bd, m, x, y, z, sc); WALLS.push({ m, wp: ctex(wpCanvas, [fw / 1.45, fh / 1.45]) }); };
  wall(20, 12, WT, WX0 - 10, 6, wz, 20, 12); wall(20, 12, WT, WX1 + 10, 6, wz, 20, 12);
  wall(WX1 - WX0, 6, WT, (WX0 + WX1) / 2, WY1 + 3, wz, WX1 - WX0, 6); wall(WX1 - WX0, WY0, WT, (WX0 + WX1) / 2, WY0 / 2, wz, WX1 - WX0, WY0);
  wall(WT, 12, 14, -5.6, 6, 2.9, 14, 12); wall(WT, 12, 14, 6.4, 6, 2.9, 14, 12); wall(14, 12, WT, .4, 6, 7.2, 14, 12); box(14, WT, 14, plaster, .4, 10.2, 2.9, sc);
  const setWalls = era => { for (const W of WALLS) { W.m.map = era === 1970 ? W.wp : plTex; W.m.color.set(era === 1970 ? '#ffffff' : era === 2025 ? '#e2e6ea' : '#f6f1e8'); } };
  { const bb = std({ color: '#e6dfd0', roughness: .5 }); box(13, .45, .06, bb, .4, .22, WZ + .03, sc); box(.06, .45, 10.5, bb, -5.35, .22, 1.7, sc); box(.06, .45, 10.5, bb, 6.15, .22, 1.7, sc); box(13, .45, .06, bb, .4, .22, 6.95, sc); }
  { const cx = (WX0 + WX1) / 2, ow = WX1 - WX0;
    box(.12, WY1 - WY0, WT + .04, trim, WX0 - .06, (WY0 + WY1) / 2, wz, sc); box(.12, WY1 - WY0, WT + .04, trim, WX1 + .06, (WY0 + WY1) / 2, wz, sc);
    box(ow + .24, .12, WT + .04, trim, cx, WY1 + .06, wz, sc);
    rbox(ow + .7, .09, WT + .42, .02, trim, cx, WY0 - .045, WZ + .05, sc);                       // the stool (inside sill)
    for (const s of [-1, 1]) box(.28, WY1 - WY0 + .45, .06, trim, s > 0 ? WX1 + .2 : WX0 - .2, (WY0 + WY1) / 2 + .1, WZ + .03, sc);
    box(ow + .68, .3, .06, trim, cx, WY1 + .3, WZ + .03, sc); box(ow + .5, .22, .05, trim, cx, WY0 - .2, WZ + .03, sc);
    // two sashes, two over two, old glass
    const glass = new THREE.MeshPhysicalMaterial({ color: '#dfe8ea', roughness: .06, transparent: true, opacity: .08, clearcoat: 1, depthWrite: false });
    const sash = (y0, y1, z) => { const g = new THREE.Group(), t = .1, d = .08;
      box(ow, t, d, trim, cx, y0 + t / 2, z, g); box(ow, t, d, trim, cx, y1 - t / 2, z, g); box(t, y1 - y0, d, trim, WX0 + t / 2, (y0 + y1) / 2, z, g); box(t, y1 - y0, d, trim, WX1 - t / 2, (y0 + y1) / 2, z, g);
      box(.045, y1 - y0, .05, trim, cx, (y0 + y1) / 2, z, g); box(ow, .045, .05, trim, cx, (y0 + y1) / 2, z, g);
      const gl = mesh(new THREE.PlaneGeometry(ow, y1 - y0), glass, cx, (y0 + y1) / 2, z, g); gl.castShadow = gl.receiveShadow = false; gl.userData.noAO = true; sc.add(g); };
    sash(WY0, WY0 + 2.4, WZ - .14); sash(WY0 + 2.25, WY1, WZ - .26); }
  // a sheer curtain gathered at the left of the window; its hem moves in the draught
  const cg = new THREE.PlaneGeometry(1.3, 5.3, 30, 12), cp = cg.attributes.position, c0 = Float32Array.from(cp.array);
  const curtain = new THREE.Mesh(cg, new THREE.MeshStandardMaterial({ color: '#efe4cc', roughness: .95, transparent: true, opacity: .7, side: THREE.DoubleSide, depthWrite: false }));
  curtain.position.set(WX0 + .25, (WY0 + WY1) / 2 + .15, WZ + .22); curtain.userData.noAO = true; curtain.castShadow = false; sc.add(curtain);
  const blind = new THREE.Group(); sc.add(blind);
  { const c = cv(256, 128), g = c.getContext('2d'); g.fillStyle = '#ecebe6'; g.fillRect(0, 0, 256, 128); for (let y = 0; y < 128; y += 9) { g.fillStyle = 'rgba(80,80,80,.28)'; g.fillRect(0, y, 256, 2); g.fillStyle = 'rgba(255,255,255,.5)'; g.fillRect(0, y + 2, 256, 2); }
    const bm = std({ map: ctex(c), roughness: .45 }), cx = (WX0 + WX1) / 2, ow = WX1 - WX0;
    box(ow - .04, .34, .1, bm, cx, WY1 - .19, WZ - .07, blind); box(ow - .02, .07, .12, std({ color: '#e2e0da', roughness: .4 }), cx, WY1 - .035, WZ - .07, blind);
    for (const x of [WX0 + .35, WX1 - .35]) mesh(new THREE.CylinderGeometry(.006, .006, 1.9, 5), std({ color: '#d8d4ca', roughness: .7 }), x, WY1 - 1.3, WZ - .03, blind);
    mesh(new THREE.CylinderGeometry(.02, .016, .09, 10), std({ color: '#e2e0da', roughness: .5 }), WX1 - .35, WY1 - 2.28, WZ - .03, blind); }
  mesh(new THREE.CylinderGeometry(.025, .025, 4.2, 8), std({ color: '#8a7a62', roughness: .4, metalness: .5 }), (WX0 + WX1) / 2, WY1 + .5, WZ + .25, sc).rotation.z = Math.PI / 2;
  const sway = t => { for (let i = 0; i < cp.count; i++) { const x = c0[3 * i], y = c0[3 * i + 1], h = (2.65 - y) / 5.3; cp.setZ(i, .07 * Math.sin(x * 14 + 1.3) + h * h * .08 * Math.sin(t * .9 + x * 5 + y * .6)); } cp.needsUpdate = true; cg.computeVertexNormals(); };
  // floor: worn wide boards
  { const c = cv(1024, 1024), g = c.getContext('2d'), r = rng(31); for (let i = 0; i < 6; i++) { const b = 120 + r() * 30; g.fillStyle = `rgb(${b},${b * .72},${b * .48})`; g.fillRect(0, i * 171, 1024, 171); g.fillStyle = 'rgba(30,18,8,.55)'; g.fillRect(0, i * 171, 1024, 3); }
    for (let i = 0; i < 260; i++) { g.strokeStyle = `rgba(60,35,15,${.05 + r() * .1})`; g.lineWidth = 1 + r() * 3; const y = r() * 1024; g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= 1024; x += 32) g.lineTo(x, y + Math.sin(x / 90 + i) * 3); g.stroke(); }
    const fl = mesh(new THREE.PlaneGeometry(30, 30), std({ map: ctex(c, [5, 5]), roughness: .7 }), 0, 0, 0, sc); fl.rotation.x = -Math.PI / 2; }
  // the table: an oak-veneer top with a rounded edge, an apron and four legs
  const oakTex = (() => { const c = cv(2048, 1300), g = c.getContext('2d'), r = rng(77), NB = 4, bh = 1300 / NB;
    for (let b = 0; b < NB; b++) { const y0 = b * bh, tone = [[146, 112, 80], [138, 104, 74], [151, 117, 84], [141, 108, 77]][b];
      const gr = g.createLinearGradient(0, 0, 2048, 0); gr.addColorStop(0, `rgb(${tone.map(v => v - 6)})`); gr.addColorStop(.5, `rgb(${tone})`); gr.addColorStop(1, `rgb(${tone.map(v => v - 4)})`); g.fillStyle = gr; g.fillRect(0, y0, 2048, bh);
      for (let i = 0; i < 70; i++) { const y = y0 + r() * bh, a = .035 + r() * .07, ph = r() * 9, amp = 2 + r() * 6; g.strokeStyle = `rgba(${70 + r() * 20},${46 + r() * 14},${26},${a})`; g.lineWidth = .8 + r() * 2.2;
        g.beginPath(); g.moveTo(0, y); for (let x = 0; x <= 2048; x += 32) g.lineTo(x, y + Math.sin(x / (380 + 200 * r()) + ph) * amp); g.stroke(); }
      if (b === 1 || b === 3) for (let k = 0; k < 9; k++) { const cx = 500 + r() * 1100, w2 = 260 + k * 46, yc = y0 + bh * (.35 + r() * .3); g.strokeStyle = `rgba(80,52,28,${.05 + r() * .05})`; g.lineWidth = 1.5 + r() * 2;
        g.beginPath(); for (let x = -w2; x <= w2; x += 12) { const yy = yc + (k * 6 + 8) * (1 - (x / w2) ** 2) * (b === 1 ? 1 : -1); x === -w2 ? g.moveTo(cx + x, yy) : g.lineTo(cx + x, yy); } g.stroke(); }
      for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(55,35,18,${.05 + r() * .08})`; g.fillRect(r() * 2048, y0 + r() * bh, 3 + r() * 9, 1); }
      g.fillStyle = 'rgba(40,24,12,.35)'; g.fillRect(0, y0, 2048, 1.5); }
    return ctex(c); })();
  const oakR = (() => { const c = cv(1024, 650), g = c.getContext('2d'), r = rng(78); g.fillStyle = 'rgb(120,120,120)'; g.fillRect(0, 0, 1024, 650);
    for (let i = 0; i < 26; i++) { const x = r() * 1024, y = r() * 650, rr = 60 + r() * 180, v = 120 + (r() - .3) * 70 | 0, gr = g.createRadialGradient(x, y, 0, x, y, rr);
      gr.addColorStop(0, `rgba(${v},${v},${v},.5)`); gr.addColorStop(1, `rgba(${v},${v},${v},0)`); g.fillStyle = gr; g.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); }
    for (let i = 0; i < 420; i++) { const v = 150 + r() * 60 | 0, x = r() * 1024, y = r() * 650, a = (r() - .5) * .6, l = 10 + r() * 50; g.strokeStyle = `rgba(${v},${v},${v},.35)`; g.lineWidth = .6 + r(); g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
    for (const [x, y, rr] of [[700, 230, 34], [742, 262, 33]]) { g.strokeStyle = 'rgba(178,178,178,.6)'; g.lineWidth = 6; g.beginPath(); g.arc(x, y, rr, 0, 7); g.stroke(); }
    const T = new THREE.CanvasTexture(c); T.anisotropy = 8; return T; })();
  const oak = new THREE.MeshPhysicalMaterial({ map: oakTex, roughnessMap: oakR, roughness: 1, bumpMap: oakTex, bumpScale: .35, clearcoat: .28, clearcoatRoughness: .5, clearcoatRoughnessMap: oakR });
  const top = rbox(2 * TX, .1, 2 * TZ, .03, oak, 0, TY - .05, 0, sc);
  const oakA = oakTex.clone(); oakA.repeat.set(1, .25); oakA.needsUpdate = true;
  const apron = std({ map: oakA, color: '#c4a88a', roughness: .55 });
  box(2 * TX - .5, .35, .07, apron, 0, TY - .28, TZ - .2, sc); box(2 * TX - .5, .35, .07, apron, 0, TY - .28, -TZ + .2, sc); box(.07, .35, 2 * TZ - .5, apron, TX - .2, TY - .28, 0, sc); box(.07, .35, 2 * TZ - .5, apron, -TX + .2, TY - .28, 0, sc);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(.16, TY - .1, .16, apron, sx * (TX - .22), (TY - .1) / 2, sz * (TZ - .22), sc);
  // a chair pushed in at the far left, for the scale of a person who is not shown
  { const ch = new THREE.Group(); ch.position.set(-1.35, 0, -TZ - .55); sc.add(ch); box(1.35, .1, 1.3, apron, 0, 1.55, 0, ch); for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(.1, 1.55, .1, apron, sx * .58, .78, sz * .56, ch);
    for (const sx of [-1, 1]) box(.1, 1.7, .1, apron, sx * .58, 2.45, -.6, ch); box(1.3, .32, .08, apron, 0, 3.0, -.6, ch); box(1.3, .12, .08, apron, 0, 2.35, -.6, ch); }

  // ───────── outside: a painted street (brick walk-up, a street tree) on a live canvas; the seasons can turn ─────────
  const OC = cv(2048, 1152), OG = OC.getContext('2d'), OT = ctex(OC);
  const outM = new THREE.MeshBasicMaterial({ map: OT, toneMapped: false, color: '#ffffff' });
  const out = new THREE.Mesh(new THREE.PlaneGeometry(26, 14.6), outM); out.position.set(.6, 5.6, -13.5); sc.add(out);
  const tr = rng(41), BR2 = [];
  (function grow(x, y, a, l, d) { const x2 = x + Math.cos(a) * l, y2 = y - Math.sin(a) * l; BR2.push([x, y, x2, y2, d]);
    if (d < 6) { const n = d < 2 ? 2 : 2 + (tr() < .4 ? 1 : 0); for (let i = 0; i < n; i++) grow(x2, y2, a + (tr() - .5) * 1.1 + (i - (n - 1) / 2) * .35, l * (.68 + tr() * .14), d + 1); } })(760, 1152, 1.42, 330, 0);
  const tips = BR2.filter(b => b[4] >= 4).map(b => [b[2], b[3]]); const LV = []; tips.forEach(([x, y]) => { for (let i = 0; i < 6; i++) LV.push([x + (tr() - .5) * 90, y + (tr() - .5) * 70, 20 + tr() * 22, tr(), tr()]); });
  const SN = Array.from({ length: 420 }, () => [tr(), tr(), .6 + tr() * .8, tr()]);
  const mixc = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  let okey = ''; const FAC = {};
  // the building across the street (cached once per era): a four-storey brick walk-up and a corner shop
  function facade(era) { if (FAC[era]) return FAC[era]; const c = cv(2048, 1152), g = c.getContext('2d'), r = rng(era === 2025 ? 91 : era === 1970 ? 92 : 93);
    for (let y = 300; y < 1152; y += 13) for (let x = -20 + ((y / 13) % 2) * 14; x < 1460; x += 28) { const k = r(); g.fillStyle = `rgb(${142 + k * 26 | 0},${76 + k * 16 | 0},${58 + k * 12 | 0})`; g.fillRect(x, y, 26.5, 11.5); }
    g.fillStyle = 'rgba(90,70,60,.55)'; for (let y = 300; y < 1152; y += 13) g.fillRect(-20, y + 11.5, 1480, 1.5);
    const sh = g.createLinearGradient(0, 300, 0, 1152); sh.addColorStop(0, 'rgba(255,240,220,.10)'); sh.addColorStop(1, 'rgba(30,20,20,.22)'); g.fillStyle = sh; g.fillRect(-20, 300, 1480, 852);
    g.fillStyle = '#5d4034'; g.fillRect(-20, 262, 1480, 40); g.fillStyle = '#4b3329'; g.fillRect(-20, 300, 1480, 8); for (let x = -10; x < 1460; x += 22) { g.fillStyle = '#6d4c3e'; g.fillRect(x, 302, 12, 14); }
    for (let rr = 0; rr < 4; rr++) for (let cc = 0; cc < 7; cc++) { const x = 60 + cc * 205, y = 400 + rr * 190, q = r();
      g.fillStyle = '#c9bca4'; g.fillRect(x - 14, y - 22, 128, 20); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(x - 14, y - 3, 128, 3);       // stone lintel
      g.fillStyle = '#e9e2d2'; g.fillRect(x - 6, y - 4, 112, 150);                                                                                    // frame
      const gl = g.createLinearGradient(x, y, x + 60, y + 140); gl.addColorStop(0, '#5e6f7c'); gl.addColorStop(.45, '#2b343c'); gl.addColorStop(1, '#1f262c'); g.fillStyle = gl; g.fillRect(x, y, 100, 140);
      if (q < .45) { g.fillStyle = era === 2025 ? '#d9d6cf' : '#e4d3a8'; g.fillRect(x, y, 100, 18 + q * 120); g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(x, y + 16 + q * 120, 100, 3); }       // a shade
      else if (q > .82) { g.fillStyle = era === 1970 ? 'rgba(214,190,150,.8)' : 'rgba(225,225,220,.75)'; g.fillRect(x + 4, y + 4, 24, 132); g.fillRect(x + 72, y + 4, 24, 132); }  // curtains
      g.fillStyle = '#e9e2d2'; g.fillRect(x, y + 66, 100, 7); g.fillRect(x + 47, y, 6, 140);                                                     // sash rails
      g.fillStyle = 'rgba(210,225,235,.18)'; g.beginPath(); g.moveTo(x + 6, y + 6); g.lineTo(x + 40, y + 6); g.lineTo(x + 6, y + 60); g.fill();
      g.fillStyle = '#d2c7b1'; g.fillRect(x - 12, y + 146, 124, 12); g.fillStyle = 'rgba(0,0,0,.28)'; g.fillRect(x - 12, y + 158, 124, 5);          // sill
      if (era === 2025 && (rr + cc) % 3 === 0) { g.fillStyle = '#9ea4aa'; g.fillRect(x + 8, y + 96, 84, 46); g.fillStyle = '#7b8288'; for (let i = 0; i < 8; i++) g.fillRect(x + 12 + i * 10, y + 100, 5, 38); g.fillStyle = 'rgba(0,0,0,.3)'; g.fillRect(x + 8, y + 142, 84, 6); } }
    // the corner shop
    g.fillStyle = '#d4c6a8'; g.fillRect(1460, 520, 620, 640); for (let y = 520; y < 1152; y += 22) { g.fillStyle = 'rgba(120,100,70,.18)'; g.fillRect(1460, y, 620, 1.5); }
    for (let cc = 0; cc < 3; cc++) { const x = 1520 + cc * 180; g.fillStyle = '#e8e0cc'; g.fillRect(x - 6, 650, 122, 142); g.fillStyle = '#323c44'; g.fillRect(x, 656, 110, 130); g.fillStyle = '#e8e0cc'; g.fillRect(x + 52, 656, 6, 130); }
    g.fillStyle = '#2c2a28'; g.fillRect(1480, 860, 580, 292); const sg = g.createLinearGradient(1480, 870, 1700, 1152); sg.addColorStop(0, '#5f6d76'); sg.addColorStop(1, '#262d33'); g.fillStyle = sg; g.fillRect(1500, 880, 400, 272);
    g.fillStyle = 'rgba(220,230,235,.15)'; g.beginPath(); g.moveTo(1510, 890); g.lineTo(1620, 890); g.lineTo(1510, 1060); g.fill(); g.fillStyle = '#3c2f26'; g.fillRect(1920, 900, 120, 252);
    if (era === 1970) { for (let i = 0; i < 12; i++) { g.fillStyle = i % 2 ? '#efe4cc' : '#8e2f24'; g.beginPath(); g.moveTo(1470 + i * 50, 800); g.lineTo(1520 + i * 50, 800); g.lineTo(1530 + i * 50, 856); g.lineTo(1480 + i * 50, 856); g.fill(); }
      g.fillStyle = '#7a2e22'; g.fillRect(1470, 800, 600, 14); g.fillStyle = '#f2e4c8'; g.font = '800 30px Inter'; g.fillText('DRUGS · SODA · CIGARS', 1560, 845); }
    else { g.fillStyle = '#2f3a34'; g.fillRect(1470, 812, 600, 46); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(1470, 858, 600, 8); }
    FAC[era] = c; return c; }
  function paintOut(t, s, era, live) {   // s: 0 summer, 1 autumn, 2 winter; era: 0 now, 1970, 2025
    const key = s.toFixed(3) + era + (live ? (t * 30 | 0) : ''); if (key === okey) return; okey = key;
    const g = OG, W = 2048, H = 1152, sw = clamp(s - 1), au = clamp(s) - sw;
    const sky0 = mixc(mixc([150, 190, 222], [176, 192, 204], au), [196, 202, 208], sw), sky1 = mixc(mixc([222, 232, 238], [228, 222, 206], au), [226, 228, 230], sw);
    const sk = g.createLinearGradient(0, 0, 0, H); sk.addColorStop(0, `rgb(${sky0})`); sk.addColorStop(1, `rgb(${sky1})`); g.fillStyle = sk; g.fillRect(0, 0, W, H);
    g.drawImage(facade(era), 0, 0);
    if (sw > 0) { g.fillStyle = `rgba(250,252,255,${.85 * sw})`; g.fillRect(-20, 276, 1480, 16); g.fillRect(1460, 548, 620, 14); for (let r = 0; r < 4; r++) for (let c = 0; c < 7; c++) g.fillRect(48 + c * 205, 540 + r * 190 + 10, 124, 6); }
    g.lineCap = 'round'; for (const [x, y, x2, y2, d] of BR2) { g.strokeStyle = '#3b3029'; g.lineWidth = Math.max(2, 34 * Math.pow(.62, d)); g.beginPath(); g.moveTo(x, y); g.lineTo(x2, y2); g.stroke(); }
    const keep = 1 - clamp((s - .55) / .45), leafC = q => mixc(mixc([74 + 30 * q, 118 + 30 * q, 58], [200, 120 + 50 * q, 40], clamp(au * 1.3)), [150, 100, 50], sw);
    for (const [x, y, r, q, z] of LV) { if (z > keep) continue; g.fillStyle = `rgba(${leafC(q)},.9)`; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
    if (au > .2 && sw < .9) for (let i = 0; i < 40; i++) { const q = rng(500 + i)(), p = ((t * .12 + i / 40) % 1), x = 500 + (i * 197) % 900 + 60 * Math.sin(t * 1.3 + i), y = 250 + p * 900;
      g.fillStyle = `rgba(${leafC(q)},${.85 * Math.sin(Math.PI * clamp((au - .2) / .3)) * (1 - sw)})`; g.save(); g.translate(x, y); g.rotate(t * 2 + i); g.fillRect(-9, -5, 18, 10); g.restore(); }
    if (sw > 0) { g.strokeStyle = `rgba(250,252,255,${.9 * sw})`; for (const [x, y, x2, y2, d] of BR2) if (d < 5) { g.lineWidth = Math.max(2, 14 * Math.pow(.62, d)); g.beginPath(); g.moveTo(x, y - 6); g.lineTo(x2, y2 - 6); g.stroke(); }
      for (const [u, v, sz, ph2] of SN) { const y = ((v + t * .07 * sz) % 1) * H, x = (u * W + 40 * Math.sin(t * .8 + ph2 * 9)) % W; g.fillStyle = `rgba(255,255,255,${.8 * sw})`; g.beginPath(); g.arc(x, y, 3 * sz + 1, 0, 7); g.fill(); } }
    OT.needsUpdate = true;
  }
  // a wall calendar left of the window: month picture, month, and (in 1970 and 2025) the year in red
  const MON = ['JUNE', 'JULY', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER', 'JANUARY', 'FEBRUARY'];
  const CC = cv(900, 1240), CG = CC.getContext('2d'), CT = ctex(CC); let ckey = '';
  function drawCal(mi, yr) { const key = mi + '|' + yr; if (key === ckey) return; ckey = key; const g = CG;
    g.fillStyle = '#f4efe2'; g.fillRect(0, 0, 900, 1240); fibre(g, 900, 1240, 5); const hue = [[120, 150, 110], [110, 140, 90], [150, 130, 70], [190, 120, 60], [180, 100, 50], [130, 110, 90], [150, 160, 175], [170, 180, 195]][mi];
    const gr = g.createLinearGradient(0, 60, 0, 560); gr.addColorStop(0, `rgb(${hue.map(v => Math.min(255, v + 70))})`); gr.addColorStop(1, `rgb(${hue})`); g.fillStyle = gr; g.fillRect(40, 60, 820, 500);
    g.fillStyle = 'rgba(40,40,40,.25)'; g.beginPath(); g.moveTo(40, 560); g.lineTo(300, 380); g.lineTo(520, 470); g.lineTo(700, 330); g.lineTo(860, 430); g.lineTo(860, 560); g.fill();
    g.fillStyle = '#2b2f36'; g.font = '800 104px Inter'; g.textAlign = 'center'; g.fillText(MON[mi], 450, 690); if (yr) { g.font = '800 120px Inter'; g.fillStyle = '#b3261e'; g.fillText(String(yr), 450, 815); }
    g.fillStyle = 'rgba(40,46,54,.55)'; g.font = '600 34px Inter'; for (let r = 0; r < 4; r++) for (let c = 0; c < 7; c++) { const d = r * 7 + c + 1; if (d <= 31) g.fillText(String(d), 110 + c * 113, (yr ? 900 : 860) + r * 76); }
    g.fillStyle = '#3a3a3a'; g.beginPath(); g.arc(450, 30, 12, 0, 7); g.fill(); g.textAlign = 'left'; CT.needsUpdate = true; }
  drawCal(0, 0);
  const cal = paper(CT, 1.05, 1.45, { curl: .015 }); cal.position.set(-2.2, 5.35, WZ + .03); sc.add(cal);

  // ───────── the papers ─────────
  // flat(): a sheet lying on the table, turned by rot about its normal; y lifts it above the sheets beneath
  const flat = (map, wd, ht, x, z, rot = 0, y = .002, curl = .006) => { const m = paper(map, wd, ht, { curl }); m.rotation.set(-Math.PI / 2, 0, rot); m.position.set(x, TY + y, z); sc.add(m); return m; };
  // the brochure from sequence C, printed as it was left at the title
  const BRS = { band: .28, lift: 1, lblPay: 1, lblIn: 1, lblLow: 1, tag: 1, sway: 0 };
  const broT = ctex(BR.board(BRS)); const BW_ = 1.78, BH_ = BW_ * BR.BH / BR.BW;
  const BROX = .25, BROZ = -.28, BROR = -.035;
  const bro = flat(broT, BW_, BH_, BROX, BROZ, BROR, .002, .004);
  // the passbook: two typed pages, deposits uneven, a withdrawal, interest credited
  const PBC = cv(1800, 1200), pb = PBC.getContext('2d');
  { pb.fillStyle = '#e9e3cf'; pb.fillRect(0, 0, 1800, 1200); fibre(pb, 1800, 1200, 12); pb.fillStyle = 'rgba(80,60,30,.18)'; pb.fillRect(896, 0, 8, 1200);
    pb.fillStyle = '#3b4a5a'; pb.font = '800 64px Inter'; pb.fillText('SAVINGS ACCOUNT', 80, 170); pb.font = '600 40px Inter'; pb.fillStyle = '#5a6672'; pb.fillText('passbook · illustration', 82, 236);
    pb.strokeStyle = 'rgba(60,80,100,.35)'; pb.lineWidth = 3; for (let i = 0; i < 8; i++) { pb.beginPath(); pb.moveTo(80, 360 + i * 100); pb.lineTo(820, 360 + i * 100); pb.stroke(); }
    pb.fillStyle = '#5a6672'; pb.font = '600 34px Inter'; pb.fillText('DATE', 960, 120); pb.fillText('WITHDRAWAL', 1150, 120); pb.fillText('DEPOSIT', 1420, 120); pb.fillText('BALANCE', 1620, 120);
    pb.strokeStyle = 'rgba(60,80,100,.4)'; for (let i = 0; i < 11; i++) { pb.beginPath(); pb.moveTo(940, 150 + i * 96); pb.lineTo(1780, 150 + i * 96); pb.stroke(); }
    const E = [['JAN 05', '', '40.00', '40.00'], ['FEB 02', '', '40.00', '80.00'], ['FEB 27', '', '15.00', '95.00'], ['APR 14', '', '60.00', '155.00'], ['APR 30', 'INT', '1.21', '156.21'],
      ['JUN 09', '120.00', '', '36.21'], ['AUG 18', '', '25.00', '61.21'], ['SEP 01', '', '40.00', '101.21'], ['NOV 22', '', '80.00', '181.21'], ['DEC 31', 'INT', '2.04', '183.25']];
    const r = rng(77); E.forEach((e, i) => { const y = 225 + i * 96, dx = (r() - .5) * 6; pb.font = `400 44px ${TYPE}`; pb.fillStyle = e[1] && e[1] !== 'INT' ? '#a3261e' : '#22262c';
      pb.fillText(e[0], 950 + dx, y); if (e[1]) pb.fillText(e[1], 1190 + dx, y); if (e[2]) pb.fillText(e[2].padStart(7), 1410 + dx, y); pb.fillStyle = '#22262c'; pb.fillText(e[3].padStart(7), 1610 + dx, y); }); }
  const PBX = -1.2, PBZ = -.62;
  const pbook = flat(ctex(PBC), .9, .6, PBX, PBZ, .08, .006, .02);
  const pcover = flat(ctex((() => { const c = cv(400, 1200), g = c.getContext('2d'); g.fillStyle = '#28425a'; g.fillRect(0, 0, 400, 1200); fibre(g, 400, 1200, 3, .08, '255,255,255'); return c; })()), .2, .6, PBX - .55, PBZ - .04, .08, .004, .0);
  // the MODEL card: the model's rules, filled in as they are spoken
  const MCC = cv(1500, 1000), MG = MCC.getContext('2d'), MCT = ctex(MCC); let mkey = '';
  function drawModel(u, ty, s0, s1) { const key = [u, ty, s0, s1].map(v => v.toFixed(3)).join(); if (key === mkey) return; mkey = key; const g = MG;
    g.fillStyle = '#f7f3ea'; g.fillRect(0, 0, 1500, 1000); fibre(g, 1500, 1000, 21, .04);
    g.fillStyle = '#6a3fb0'; g.beginPath(); g.roundRect(80, 70, 210, 70, 12); g.fill(); g.fillStyle = '#fff'; g.font = '800 46px Inter'; g.fillText('MODEL', 104, 122);
    g.fillStyle = '#1d2430'; g.font = '800 92px Fraunces'; g.fillText('the down-payment clock', 80, 255);
    g.fillStyle = '#4c5866'; g.font = '600 46px Inter'; g.fillText('how long the saving would take,', 82, 335); g.fillText('if nothing else changes', 82, 392);
    pencilLine(g, 80, 410, 520, u, 3);
    g.fillStyle = '#26303c'; g.fillRect(80, 450, 1340, 5);
    const rows = [['household income', 560], ['interest on savings', 720], ['prices and pay', 880]];
    g.font = '700 50px Inter'; g.fillStyle = '#2b3340'; for (const [l, y] of rows) { g.fillText(l, 80, y); g.fillStyle = 'rgba(40,50,60,.35)'; g.fillRect(620, y + 12, 800, 3); g.fillStyle = '#2b3340'; }
    const typed = 'everyone combined'.slice(0, Math.round(17 * ty)); g.font = `400 62px ${TYPE}`; g.fillStyle = '#1d2430'; g.fillText(typed, 640, 566);
    stamp(g, 830, 700, [['0.00', 66]], s0, -.04, 11); stamp(g, 900, 862, [['held still', 54]], s1, .03, 13); MCT.needsUpdate = true;
  }
  drawModel(0, 0, 0, 0);
  const MCX = -1.12, MCZ = -.6, MCR = -.05;
  const mcard = paper(MCT, 1.05, .7, { curl: .006 }); mcard.rotation.set(-Math.PI / 2, 0, MCR); sc.add(mcard);
  // two pay statements and the household band; the band is stamped with the era's household income
  const stubC = n => { const c = cv(900, 540), g = c.getContext('2d'); g.fillStyle = n === 1 ? '#dfe9e4' : '#ece0c8'; g.fillRect(0, 0, 900, 540); fibre(g, 900, 540, 30 + n);
    g.strokeStyle = n === 1 ? '#5f8a78' : '#a8824a'; g.lineWidth = 7; g.strokeRect(14, 14, 872, 512);
    g.fillStyle = '#2b3340'; g.font = '800 60px Inter'; g.fillText('PAY STATEMENT', 52, 110); g.font = '600 40px Inter'; g.fillStyle = '#6a7380'; g.fillText('gross pay · a year', 54, 168);
    g.font = '800 92px Inter'; g.fillStyle = '#1d2430'; g.fillText(`earner ${n}`, 52, 330); g.fillStyle = 'rgba(40,50,60,.25)'; for (let i = 0; i < 3; i++) g.fillRect(52, 400 + i * 34, 600 - i * 110, 14); return ctex(c); };
  const stubs = [1, 2].map(n => { const m = paper(stubC(n), .66, .4, { curl: .008 }); m.rotation.set(-Math.PI / 2, 0, 0); sc.add(m); return m; });
  const BC = cv(1300, 340), BG = BC.getContext('2d'), BT = ctex(BC); let bkey = '';
  function drawBand(era, k1) { const key = era + k1.toFixed(3); if (key === bkey) return; bkey = key; const g = BG; g.fillStyle = '#f7f2e6'; g.fillRect(0, 0, 1300, 340); fibre(g, 1300, 340, 8);
    g.fillStyle = '#26303c'; g.fillRect(0, 0, 1300, 16); g.fillRect(0, 324, 1300, 16); g.font = '800 82px Inter'; g.fillText('HOUSEHOLD INCOME', 54, 132); g.font = '600 46px Inter'; g.fillStyle = '#5a6470'; g.fillText('everyone combined · a year', 56, 204);
    if (era) stamp(g, 990, 258, [[era === 1970 ? 'under $9,000' : 'about $87,000', 56]], k1, .04, era + 7); BT.needsUpdate = true; }
  drawBand(0, 0);
  const band = paper(BT, 1.02, .27, { curl: .004 }); band.rotation.set(-Math.PI / 2, 0, 0); sc.add(band);
  const BNX = -1.32, BNZ = .3;   // where the stubs and band come to rest
  // the listing sheet for a new home: neutral, typed (1970) or printed (2025)
  const LC = cv(1000, 1300), LG = LC.getContext('2d'), LT = ctex(LC); let lkey = '';
  function drawListing(era, k1) { const key = era + k1.toFixed(3); if (key === lkey) return; lkey = key; const g = LG;
    const old = era === 1970; g.fillStyle = old ? '#efe6cc' : era === 2025 ? '#f2f1ec' : '#f5f0e4'; g.fillRect(0, 0, 1000, 1300); fibre(g, 1000, 1300, 3, old ? .08 : .04);
    if (old) { g.fillStyle = '#2a2420'; g.font = `400 78px ${TYPE}`; g.fillText('NEW HOME FOR SALE', 60, 150); g.font = `400 44px ${TYPE}`; g.fillText('median new home sold, 1970', 62, 222); }
    else { g.fillStyle = '#26303c'; g.font = '800 92px Inter'; g.fillText(era === 2025 ? 'New home' : 'NEW HOME', 70, 150); g.font = '600 46px Inter'; g.fillStyle = '#5a6470'; g.fillText(era === 2025 ? 'median new home sold, 2025' : 'for sale · median new home', 72, 222); }
    g.strokeStyle = old ? '#3a3028' : '#26303c'; g.lineWidth = 6; g.beginPath();
    if (era === 2025) { g.moveTo(170, 640); g.lineTo(170, 400); g.lineTo(420, 300); g.lineTo(560, 360); g.lineTo(560, 330); g.lineTo(830, 430); g.lineTo(830, 640); g.closePath(); g.stroke(); g.strokeRect(620, 520, 150, 120); g.strokeRect(230, 470, 120, 110); g.strokeRect(400, 470, 120, 110); }
    else { g.moveTo(170, 640); g.lineTo(170, 420); g.lineTo(500, 300); g.lineTo(830, 420); g.lineTo(830, 640); g.closePath(); g.stroke(); g.strokeRect(440, 500, 120, 140); g.strokeRect(230, 470, 140, 100); g.strokeRect(630, 470, 140, 100); }
    g.fillStyle = old ? '#3a3028' : '#26303c'; g.fillRect(70, 640, 860, 6);
    g.font = old ? `400 64px ${TYPE}` : '700 56px Inter'; g.fillText('PRICE', 72, 820); g.fillRect(72, 990, 856, 4);
    if (era) stamp(g, 520, 915, [[era === 1970 ? '$23,000' : '$417,000', 108]], k1, -.05, era);
    g.fillStyle = '#9aa2ac'; g.font = '500 30px Inter'; g.fillText('figure: Census Bureau, New Residential Sales', 72, 1250); LT.needsUpdate = true; }
  drawListing(0, 0);
  const LSX = 1.42, LSZ = -.2, LSR = .1, L70X = 1.0, L70Z = -.05;   // 2025 and now; 1970 (inside the evening light)
  const listing = paper(LT, .86, 1.12, { curl: .01 }); listing.rotation.set(-Math.PI / 2, 0, LSR); listing.position.set(LSX, TY + .003, LSZ); sc.add(listing);
  // deposit slips: one a year, a tenth of household income each (typed in 1970, printed in 2025)
  const slipC = (i, era, frac = 1) => { const W0 = 1000, c = cv(Math.round(W0 * frac), 440), g = c.getContext('2d'), old = era === 1970;
    g.fillStyle = old ? '#dfe9d8' : '#eceef0'; g.fillRect(0, 0, c.width, 440); fibre(g, c.width, 440, 40 + i);
    g.strokeStyle = old ? '#6f8f6a' : '#7d8a99'; g.lineWidth = 6; g.strokeRect(12, 12, W0 - 24, 416);
    g.fillStyle = old ? '#3d5a3a' : '#3c4a5a'; g.font = '800 46px Inter'; g.fillText('DEPOSIT', 44, 82);
    g.fillStyle = '#1d2430'; g.font = old ? `400 120px ${TYPE}` : '800 116px Inter'; g.fillText(`year ${i}`, 44, 236);
    g.fillStyle = '#4c5866'; g.font = '600 46px Inter'; g.fillText('a tenth of household income', 46, 330);
    if (frac < 1) { g.globalCompositeOperation = 'destination-out'; const r = rng(i * 13); g.beginPath(); g.moveTo(c.width, 0); for (let y = 0; y <= 440; y += 22) g.lineTo(c.width - 6 - r() * 22, y); g.lineTo(c.width, 440); g.fill(); }
    const T = ctex(c); return T; };
  const SL = .47, SW = .24;
  const mkSlips = (era, nFull, frac) => { const a = []; for (let i = 1; i <= nFull + 1; i++) { const f = i <= nFull ? 1 : frac, m = paper(slipC(i, era, f), SL * f, SW, { curl: .004 }); m.visible = false; sc.add(m); a.push({ m, f, i }); } return a; };
  const slips70 = mkSlips(1970, 5, Y70 - 5), slips25 = mkSlips(2025, 9, Y25 - 9);
  // the rules: the 2025 yellow rule (also the "now" rule) and the white-enamelled 1970 rule
  const ruleY = makeRule({ n: 10, L: LEAF, W: .06, T: .016, style: 'y2025', seed: 15 }), ruleE = makeRule({ n: 10, L: LEAF, W: .06, T: .016, style: 'enamel', seed: 16 });
  for (const R of [ruleY, ruleE]) { R.group.position.set(X0, TY, ZR); sc.add(R.group); }
  // R3: the 1970 mark at phone size: a longer, heavier crow's foot and a larger "5.4", written to read from the final framing
  const mark70 = makeMark({ color: '#c0281d', len: .95, seed: 4 }); mark70.scale.setScalar(.56); mark70.position.set(X0 + Y70 * LEAF, TY + .001, ZR); sc.add(mark70);
  // the red-pencil "5.4" written beside the mark in 1970; it is still on the table in 2025
  const HWC = cv(360, 170), HW = HWC.getContext('2d'), HWT = ctex(HWC); let hwk = -1;
  const drawHW = k => { if (Math.abs(k - hwk) < .002) return; hwk = k; HW.clearRect(0, 0, 360, 170);
    if (k > 0) { HW.save(); HW.beginPath(); HW.rect(0, 0, 360 * k, 170); HW.clip(); HW.fillStyle = 'rgba(170,36,28,.92)'; HW.font = 'italic 600 118px Fraunces'; HW.fillText('5.4', 18, 130);
      HW.globalCompositeOperation = 'destination-out'; const r = rng(54); for (let i = 0; i < 900; i++) { HW.globalAlpha = .5 * r(); HW.fillRect(r() * 360, r() * 170, 2, 1.5); } HW.restore(); }
    HWT.needsUpdate = true; };
  const hw = new THREE.Mesh(new THREE.PlaneGeometry(.32, .15), new THREE.MeshStandardMaterial({ map: HWT, transparent: true, roughness: .9, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));
  hw.rotation.order = 'YXZ'; hw.rotation.set(-Math.PI / 2, 1.06, 0); hw.position.set(X0 + Y70 * LEAF + .3, TY + .0015, ZR + .2); hw.userData.noAO = true; sc.add(hw);
  const tick25 = new THREE.Mesh(new THREE.PlaneGeometry(.012, .07), new THREE.MeshBasicMaterial({ color: '#b3261e', transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }));
  tick25.rotation.x = -Math.PI / 2; tick25.position.set((Y25 - 9) * LEAF, .016 / 2 + .0015, 0); ruleY.leaves[9].add(tick25);
  // era props: a pencil (always); a transistor radio (1970); a mug and a phone (2025)
  const pencil = new THREE.Group(); sc.add(pencil); pencil.position.set(-.35, TY + .014, .42); pencil.rotation.y = .6;
  { const b = mesh(new THREE.CylinderGeometry(.014, .014, .58, 6), std({ color: '#e2b23a', roughness: .5 }), 0, 0, 0, pencil); b.rotation.z = Math.PI / 2;
    const tip = mesh(new THREE.ConeGeometry(.014, .05, 6), std({ color: '#d9b98c', roughness: .7 }), .315, 0, 0, pencil); tip.rotation.z = -Math.PI / 2;
    const er = mesh(new THREE.CylinderGeometry(.015, .015, .04, 12), std({ color: '#d98a8a', roughness: .8 }), -.31, 0, 0, pencil); er.rotation.z = Math.PI / 2; }
  const radio = new THREE.Group(); sc.add(radio); radio.position.set(1.75, TY, -1.12); radio.rotation.y = -.35;
  { const gc = cv(512, 256), g = gc.getContext('2d'); g.fillStyle = '#c9bfa8'; g.fillRect(0, 0, 512, 256); g.fillStyle = '#3a342c'; for (let y = 18; y < 240; y += 16) for (let x = 18; x < 300; x += 16) { g.beginPath(); g.arc(x, y, 4, 0, 7); g.fill(); }
    g.fillStyle = '#efe6cf'; g.fillRect(330, 40, 150, 90); g.fillStyle = '#b3261e'; g.fillRect(400, 44, 4, 82); g.fillStyle = '#5a5044'; g.font = '600 18px Inter'; for (let k = 0; k < 5; k++) g.fillText(String(55 + k * 25), 338 + k * 28, 120);
    rbox(.62, .4, .16, .03, std({ color: '#6b3f26', roughness: .55 }), 0, .2, 0, radio);
    mesh(new THREE.PlaneGeometry(.58, .3), std({ map: ctex(gc), roughness: .5, metalness: .2 }), 0, .2, .081, radio);
    const kb = mesh(new THREE.CylinderGeometry(.035, .035, .03, 20), std({ color: '#d8d0bc', roughness: .3, metalness: .4 }), .23, .07, .09, radio); kb.rotation.x = Math.PI / 2;
    const hd = mesh(new THREE.TorusGeometry(.18, .012, 8, 24, Math.PI), std({ color: '#c8c0ac', metalness: .6, roughness: .3 }), 0, .4, 0, radio); }
  const mug = new THREE.Group(); sc.add(mug); mug.position.set(1.66, TY, -1.08);
  { const cer = std({ color: '#e9e6df', roughness: .35 }); mesh(new THREE.CylinderGeometry(.13, .12, .32, 32, 1, true), cer, 0, .16, 0, mug).material.side = THREE.DoubleSide;
    mesh(new THREE.CylinderGeometry(.12, .12, .01, 32), cer, 0, .005, 0, mug); mesh(new THREE.CylinderGeometry(.118, .118, .01, 32), std({ color: '#3b2616', roughness: .2 }), 0, .24, 0, mug);
    const hd = mesh(new THREE.TorusGeometry(.07, .018, 10, 20), cer, .15, .17, 0, mug); }
  const phone = rbox(.25, .018, .52, .03, std({ color: '#22252a', roughness: .35, metalness: .3 }), .62, TY + .009, -.95, sc); phone.rotation.y = .3;
  contact(.95, .42, .55, radio, 0, .008, .02); contact(.42, .42, .5, mug, 0, .003, 0); contact(.66, .08, .4, pencil, 0, -.0125, 0);
  const phC = contact(.36, .64, .42, sc, .62, TY + .0035, -.95); phC.rotation.z = .3;
  // 1970: the classifieds, folded open at the homes column under the radio (no figures printed on it)
  const NPC = cv(1400, 940), np = NPC.getContext('2d');
  { np.fillStyle = '#e2dac6'; np.fillRect(0, 0, 1400, 940); fibre(np, 1400, 940, 51, .09);
    np.fillStyle = '#2a2622'; np.font = '800 30px Inter'; np.fillText('CLASSIFIED', 60, 66); np.fillRect(60, 80, 1280, 4);
    np.font = '700 86px Fraunces'; np.fillText('Homes for Sale', 60, 178); np.fillRect(60, 200, 1280, 2);
    const r = rng(52); for (let c = 0; c < 5; c++) { const x0 = 60 + c * 262; let y = 240;
      while (y < 900) { if (r() < .22) { np.fillStyle = 'rgba(40,36,32,.85)'; np.fillRect(x0, y, 140 + r() * 80, 15); y += 26; }
        const n = 3 + (r() * 6 | 0); for (let i = 0; i < n && y < 900; i++) { np.fillStyle = `rgba(60,55,50,${.35 + r() * .15})`; np.fillRect(x0, y, 230 - (i === n - 1 ? r() * 120 : r() * 14), 8); y += 15; } y += 14; }
      if (c) { np.fillStyle = 'rgba(40,36,32,.4)'; np.fillRect(x0 - 16, 220, 1.5, 690); } }
    np.fillStyle = 'rgba(120,100,70,.18)'; np.fillRect(694, 0, 12, 940); }
  const news = flat(ctex(NPC), .9, .6, 1.6, -1.0, .25, .0008, .012);

  // ───────── light ─────────
  const hemi = new THREE.HemisphereLight('#e8eef2', '#6a5a48', .3); sc.add(hemi);
  const sun = new THREE.DirectionalLight('#fff1dc', 3.0); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096);
  Object.assign(sun.shadow.camera, { left: -7, right: 7, top: 7, bottom: -7, near: 1, far: 70 }); sun.shadow.bias = -.0002; sun.shadow.normalBias = .01; sc.add(sun, sun.target);
  const fill = new THREE.PointLight('#ffe2c0', 4, 30, 2); fill.position.set(1.5, 7.5, 5); sc.add(fill);
  // az 0 = the sun straight behind the window wall, its light running into the room (+z); el = elevation
  const SUND = V(0, -1, 1);
  const setSun = (az, el, I, col) => { const d = V(Math.sin(az) * Math.cos(el), -Math.sin(el), Math.cos(az) * Math.cos(el)); SUND.copy(d); sun.position.copy(d.clone().multiplyScalar(-30)).add(V(0, TY, 0)); sun.target.position.set(0, TY, 0); sun.intensity = I; sun.color.set(col); };
  // dust in the beam: lit only where a mote can see the sun through the window opening; faded near the lens
  const NM = 320, mg = new THREE.BufferGeometry(), MP = new Float32Array(NM * 3), MCc = new Float32Array(NM * 3), MB = [];
  { const r = rng(606); for (let i = 0; i < NM; i++) MB.push([-2.6 + r() * 5.6, TY + .15 + r() * 4.8, -3.4 + r() * 5.4, r() * 6.3, r() * 6.3, r() * 6.3, .5 + r() * .5]); }
  mg.setAttribute('position', new THREE.BufferAttribute(MP, 3)); mg.setAttribute('color', new THREE.BufferAttribute(MCc, 3));
  const moteTex = (() => { const c = cv(64, 64), g = c.getContext('2d'), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.35, 'rgba(255,255,255,.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const motes = new THREE.Points(mg, new THREE.PointsMaterial({ size: .02, map: moteTex, vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }));
  motes.userData.noAO = true; motes.frustumCulled = false; sc.add(motes);
  const moveMotes = (t, cp) => { const cc = sun.color, I = sun.intensity * .045;
    for (let i = 0; i < NM; i++) { const [x, y, z, a, b, c2, br] = MB[i];
      const px = x + .09 * Math.sin(t * .11 + a) + .03 * Math.sin(t * .37 + b), py = y + .06 * Math.sin(t * .09 + b) - .02 * Math.sin(t * .23 + c2), pz = z + .07 * Math.sin(t * .13 + c2);
      MP[3 * i] = px; MP[3 * i + 1] = py; MP[3 * i + 2] = pz;
      const lam = (pz - WZ) / SUND.z, wx = px - SUND.x * lam, wy = py - SUND.y * lam;
      const inB = lam > 0 && wx > WX0 + .05 && wx < WX1 - .05 && wy > WY0 + .05 && wy < WY1 - .05 ? 1 : 0;
      const near = clamp((Math.hypot(px - cp.x, py - cp.y, pz - cp.z) - .9) / 1.2), k = inB * near * (.65 + .35 * Math.sin(t * 1.7 + a * 5)) * br * I;
      MCc[3 * i] = cc.r * k; MCc[3 * i + 1] = cc.g * k; MCc[3 * i + 2] = cc.b * k; }
    mg.attributes.position.needsUpdate = mg.attributes.color.needsUpdate = true; };
  postChain(w, { ao: .9, aoRadius: .12, bloom: .14, radius: .5, threshold: .92, dof: { focus: 3, aperture: .004, maxblur: .007 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });

  // ───────── motion ─────────
  const leafOpen = (t, C, n) => { let k = 0; for (let i = 1; i <= n; i++) k += leafS(t, leafT(C, i)); return ruleK(k); };
  // a slip is peeled off the band (its edge lifts first), carried over in a low arc, touches down just short of its place
  // and slides the last inch to rest with a small flutter
  const slipPos = (s, era, C) => { const a = leafT(C, s.i) - .02, T = t_ - a, x1 = X0 + (s.i - 1) * LEAF + LEAF * s.f / 2, z1 = ZS, x0 = BNX + .2, z0 = BNZ;
    const pk = ease(clamp(T / .07)), fk = clamp((T - .05) / .22), fe = ease(fk), sk = 1 - (1 - clamp((T - .27) / .18)) ** 2.5, r0 = .5 * (s.i % 2 ? 1 : -1);
    if (T < .27) return { k: fk, x: lerp(x0, x1 - .035, fe), z: lerp(z0, z1, fe), y: .004 + .025 * pk * (1 - fk) + .1 * Math.sin(Math.PI * fk), rx: .22 * pk * (1 - fk) + .06 * Math.sin(Math.PI * fk), r: r0 * (1 - fe) };
    const d = T - .27; return { k: 1, x: x1 - .035 + .035 * sk, z: z1, y: .004, rx: .05 * Math.exp(-d / .05) * Math.cos(40 * d), r: 0 }; };
  let t_ = 0;
  for (const [C, n, e] of [[C70, 6, 1970], [C25, 10, 2025]]) for (let i = 1; i <= n; i++) SFX.push({ t: leafT(C, i) + SWING, kind: 'rule_click', gain: 1.15 }, { t: leafT(C, i) + .25, kind: 'paperland', gain: .42 });   // R3: clicks lifted 6.4 dB (still short, high transients under the count)
  // cameras, one path per shot
  // recurring framings: the room with the window (the seasons, then each era opens here); the band; the same wide for both readings
  const ROOM = { p: [2.7, TY + 1.4, 2.75], l: [-.15, TY + .6, -1.35], fov: 40 }, BAND = { p: [-.25, TY + 1.3, 2.35], l: [-1.75, TY, .62], fov: 32 }, BAND0 = { p: [-.05, TY + 1.5, 2.6], l: [-1.6, TY, .55], fov: 33 };
  // R3: one framing ends both counts and is E's match frame: a high three-quarter view down onto the rule, the 1970 mark a
  // little left of center, the table's end and the 2025 overhang at about 85% of the width. The crane outpaces the
  // leading leaf just enough that the tip stays between a fifth and a third of the width all the way. Each count reaches it in one
  // continuous crane that starts with the first leaf and has settled (C + 1.7 s) before the count passes 5.4 (C + 2.14 s).
  const FIN = { p: [1.34, TY + 2.8, 3.94], l: [1.02, TY, .85], fov: 36 }, CMV = 1.7, FMOVE = { rin: .32, rout: .5, bow: [0, .12, .22] };
  const P = {
    d1: tPath([{ t: T0, p: [BROX, TY + 1.96, BROZ + .02], l: [BROX, TY, BROZ], fov: 30 }, { t: T0 + .55, p: [BROX, TY + 2.0, BROZ + .07], l: [BROX, TY, BROZ - .02], fov: 30, v: [0, .03, .12], vl: [0, 0, 0] },
      { t: tClock - .2, p: [-.35, TY + 2.7, 2.2], l: [-.55, TY, -.1], fov: 33 }, { t: S2, p: [-.5, TY + 2.45, 2.75], l: [-.75, TY + .02, .2], fov: 33, v: [-.05, -.1, .12] }]),
    d2: tPath([{ t: S2, p: [-1.78, TY + .36, -.02], l: [-1.15, TY + .01, -.66], fov: 30, v: [.12, 0, 0] }, { t: S3 + .6, p: [-1.22, TY + .4, .02], l: [-.92, TY + .01, -.64], fov: 30 }]),
    d3: tPath([{ t: S3, p: [-1.1, TY + .62, .32], l: [-1.05, TY, -.55], fov: 30 }, { t: tNothing - .2, p: [-1.12, TY + 1.05, .22], l: [-1.12, TY, -.6], fov: 30 }, { t: S4, p: [-1.12, TY + 1.12, .2], l: [-1.12, TY, -.6], fov: 30 }]),
    d4: tPath([{ t: S4, p: [-.7, TY + 2.65, .62], l: [-.7, TY, -.14], fov: 36 }, { t: S5, p: [-.8, TY + 2.45, .58], l: [-.8, TY, -.14], fov: 36 }]),
    d5: tPath([{ t: S5, p: [-1.0, TY + 1.0, .3], l: [-1.12, TY, -.58], fov: 30 }, { t: S5b, p: [-1.05, TY + .92, .26], l: [-1.12, TY, -.6], fov: 30 }]),
    d5b: tPath([{ t: S5b, p: [2.95, TY + 1.5, 3.0], l: [-.1, TY + .55, -1.3], fov: 40 }, { t: S6, ...ROOM }]),
    // each era is one take with one photograph cut into it: the room, the photograph, the listing (stamped), across to the band,
    // the count from the same wide, then the same move to the table's end. Under each photograph the camera crosses unseen.
    d6: tPath([{ t: S6, ...ROOM }, { t: I70.a, p: [2.6, TY + 1.36, 2.65], l: [-.1, TY + .62, -1.35], fov: 40, hold: 1 },
      { t: I70.b, p: [1.76, TY + 1.4, 2.0], l: [.9, TY, -.02], fov: 32, v: [-.05, -.06, -.08] }, { t: t23 - .05, p: [1.63, TY + 1.25, 1.8], l: [.88, TY, -.05], fov: 32, hold: 1 },
      { t: t23 + .6, p: [1.55, TY + 1.2, 1.72], l: [.86, TY, -.05], fov: 32 }, { t: t9k - .7, ...BAND0 }, { t: S7, ...BAND }]),
    d7: gpath([{ t: S7, ...BAND }, { t: C70, ...BAND }, { t: C70 + CMV, ...FIN, ...FMOVE }]),
    d8: tPath([{ t: S8, ...ROOM }, { t: I25.a, p: [2.6, TY + 1.36, 2.65], l: [-.1, TY + .62, -1.35], fov: 40, hold: 1 },
      { t: I25.b, p: [2.18, TY + 1.4, 1.85], l: [1.32, TY, -.17], fov: 32, v: [-.05, -.06, -.08] }, { t: t417 - .05, p: [2.05, TY + 1.25, 1.65], l: [1.3, TY, -.2], fov: 32, hold: 1 },
      { t: t417 + .6, p: [1.97, TY + 1.2, 1.57], l: [1.28, TY, -.2], fov: 32 }, { t: t87 - 1.0, ...BAND0 }, { t: t87 - .3, ...BAND }]),
    d9: gpath([{ t: S9, ...BAND }, { t: C25, ...BAND }, { t: C25 + CMV, ...FIN, ...FMOVE }]),
  };
  P.d9b = P.d9;
  const shotOf = t => t < S2 ? 'd1' : t < S3 ? 'd2' : t < S4 ? 'd3' : t < S5 ? 'd4' : t < S5b ? 'd5' : t < S6 ? 'd5b' : t < S7 ? 'd6' : t < S8 ? 'd7' : t < S9 ? 'd8' : t < S9b ? 'd9' : 'd9b';
  const eraOf = t => t < S6 ? 0 : t < S8 ? 1970 : 2025;
  // sound
  SFX.push({ t: T0, kind: 'room', world: 'kitchen25', until: S6, gain: .7 }, { t: S6, kind: 'room', world: 'kitchen70', until: S8, gain: .7 }, { t: S8, kind: 'room', world: 'kitchen25', until: END + .3, gain: .7 },
    { t: T0 + .3, kind: 'whoosh', dur: 2.2, gain: .16 }, { t: tClock - .05, kind: 'rule_click', gain: .8 }, { t: S2, kind: 'cut_soft', gain: .4 },
    { t: S3 + .15, kind: 'paper', dur: .7, gain: .5 }, { t: tNothing - .05, kind: 'pencil', dur: .7, gain: .5 },
    { t: S4 + .1, kind: 'paper', dur: .6, gain: .45 }, { t: S4 + .5, kind: 'paper', dur: .6, gain: .4 }, { t: tEvery - .05, kind: 'paperland', gain: .6 });
  for (let i = 0; i < 17; i++) SFX.push({ t: tComb - .45 + i * .05, kind: 'clack', gain: .55 });
  SFX.push({ t: tNo + .02, kind: 'stamp', gain: .8 }, { t: S5b, kind: 'cut_soft', gain: .4 }, { t: S5b + .1, kind: 'timelapse', dur: S6 - S5b, gain: .45 }, { t: tStill + .02, kind: 'stamp', gain: .6 },
    { t: S6, kind: 'cut_soft', gain: .5 }, { t: t23 + .02, kind: 'stamp', gain: .8 }, { t: t9k + .02, kind: 'stamp', gain: .8 }, { t: t54, kind: 'pencil', dur: .4, gain: .5 },
    { t: S8, kind: 'cut_soft', gain: .5 }, { t: t417 + .02, kind: 'stamp', gain: .8 }, { t: t87 + .02, kind: 'stamp', gain: .8 });
  // both counts pull back to the wide with the same breath of air, so the two eras sound alike as they look alike
  for (const C of [C70, C25]) SFX.push({ t: C + .1, kind: 'whoosh', dur: 2.3, gain: .1 });
  for (const I of INS) SFX.push({ t: I.a, kind: 'cut_soft', gain: .28 }, { t: I.b - .12, kind: 'cut_soft', gain: .28 });

  const shot = { id: 'win2', t0: T0, t1: END + 1, world: w,
    frame(t, f) {
      t_ = t; const id = shotOf(t), era = eraOf(t);
      // the brochure handoff: the 2D print fades as the same sheet, in 3D, takes over
      const aB = 1 - ease(ramp(t, T0 + .05, T0 + .45)), ins = insOf(t);
      if (ins) PH.draw([{ n: ins.n, v: PH.move(ins.A, ins.B, ease(ramp(t, ins.a - .6, ins.b + .6))), filter: ins.filter }], { f, grain: .2, vig: .34, alpha: ins.k });
      else if (aB > .001) showBro(BRS, { u: .5, v: .5, span: 1.05 }, f, { dim: 150, night: .5, alpha: aB }); else PHC.style.opacity = 0;
      // what is on the table in each era
      const now = era === 0; bro.visible = now && t < S5b; pbook.visible = pcover.visible = t < S4; radio.visible = news.visible = curtain.visible = era === 1970; mug.visible = phone.visible = phC.visible = era === 2025; blind.visible = era !== 1970; setWalls(era);
      ruleY.group.visible = era !== 1970; ruleE.group.visible = era === 1970;
      if (era === 0) ruleY.setOpen(ease3(ramp(t, tClock - .22, tClock + .18)));
      else if (era === 1970) ruleE.setOpen(leafOpen(t, C70, 6));
      else ruleY.setOpen(leafOpen(t, C25, 10));
      if (era === 2025) { const k = clamp(leafOpen(t, C25, 10) - 9); ruleY.leaves[9].rotation.z = -.05 * ease(k); }   // the overhanging leaf dips a little
      tick25.visible = era === 2025 && t > tRead25 + .2; tick25.material.opacity = ease(ramp(t, tRead25 + .2, tRead25 + .45));
      // 1970: drawn on the reading; 2025: the same mark is laid back over the table as the count approaches it
      const back = ease(ramp(t, C25 + .7, C25 + 1.3));
      mark70.visible = (era === 1970 && t > t54 - .1) || (era === 2025 && back > .001); mark70.children.forEach(m => m.material.opacity = .9 * (era === 2025 ? back : ease(ramp(t, t54 - .1, t54 + .25))));
      drawHW(era === 1970 ? ease(ramp(t, t54 + .05, t54 + .45)) : era === 2025 ? 1 : 0); hw.visible = era === 1970 || (era === 2025 && back > .001); hw.material.opacity = era === 2025 ? .85 * back : 1;
      // the model card: slides over the passbook, then stays (it is the model's, in every era)
      const mIn = ease3(ramp(t, S3 + .1, S3 + .75)); mcard.visible = t > S3; mcard.position.set(lerp(-3.4, MCX, mIn), TY + .012 + .03 * Math.sin(Math.PI * mIn), lerp(-.35, MCZ, mIn)); mcard.rotation.z = MCR + .25 * (1 - mIn);
      drawModel(ease(ramp(t, tNothing - .05, tChanged + .1)), ramp(t, tComb - .45, tComb + .4), ease(ramp(t, tNo, tNo + .14)), ease(ramp(t, tStill, tStill + .14)));
      // the pay statements slide together and the band drops across them; from 1970 on they rest where they ended
      const sIn = t < S6 ? ease3(ramp(t, S4 + .1, S4 + 1.1)) : 1, bIn = t < S6 ? ease3(ramp(t, tEvery - .35, tEvery + .15)) : 1;
      stubs[0].visible = stubs[1].visible = t > S4; stubs[0].position.set(lerp(-3.6, BNX - .1, sIn), TY + .006, BNZ - .03); stubs[0].rotation.z = .06 + .3 * (1 - sIn);
      stubs[1].position.set(lerp(1.6, BNX + .12, sIn), TY + .009, BNZ + .04); stubs[1].rotation.z = -.05 - .3 * (1 - sIn);
      band.visible = t > tEvery - .4; band.position.set(BNX, TY + .014 + .5 * (1 - bIn), BNZ); band.rotation.z = .02 + .2 * (1 - bIn);
      drawBand(era, era === 1970 ? ease(ramp(t, t9k, t9k + .14)) : era === 2025 ? ease(ramp(t, t87, t87 + .14)) : 0);
      drawListing(era, era === 1970 ? ease(ramp(t, t23, t23 + .14)) : era === 2025 ? ease(ramp(t, t417, t417 + .14)) : 0);
      listing.visible = t > S4 - .01; listing.position.set(era === 1970 ? L70X : LSX, TY + .003, era === 1970 ? L70Z : LSZ);
      // the deposit slips
      for (const [arr, C, e] of [[slips70, C70, 1970], [slips25, C25, 2025]]) arr.forEach(s => { const on = era === e && t > leafT(C, s.i) - .02; s.m.visible = on; if (!on) return;
        const q = slipPos(s, e, C); s.m.position.set(q.x, TY + .02 + q.y + s.i * .0004, q.z); s.m.rotation.set(-Math.PI / 2 + q.rx, 0, q.r); });
      // the window, the light and the seasons
      const sea = id === 'd5b' ? 2.0 * ease(ramp(t, S5b + .2, S6 - .15)) : 0;
      paintOut(t, sea, era, id === 'd5b' || id === 'd1');
      drawCal(id === 'd5b' ? Math.min(7, Math.floor(8 * ramp(t, S5b + .1, S6 - .05))) : 0, era);
      // the sun through the window: now, summer to winter (d5b); 1970, a low warm evening sun; 2025, high cool daylight
      if (era === 0) { const k = id === 'd5b' ? ease(ramp(t, S5b + .2, S6 - .15)) : 0;
        setSun(lerp(-.3, -.08, k), lerp(.45, .33, k), lerp(3.3, 2.8, k), k < .5 ? '#ffeed6' : '#e9eeff'); hemi.color.set('#e8eef2'); hemi.intensity = .3; fill.color.set('#ffe6cc'); fill.intensity = 2.6; outM.color.set('#ffffff'); }
      else if (era === 1970) { setSun(-.28, .3, 4.4, '#ffb46e'); hemi.color.set('#f2dcc0'); hemi.intensity = .26; fill.color.set('#ffcf98'); fill.intensity = 2.6; outM.color.set('#ffe6c4'); }
      else { setSun(.08, .95, 1.75, '#f1f5ff'); hemi.color.set('#e8eef6'); hemi.intensity = .5; fill.color.set('#eef2ff'); fill.intensity = 3.2; outM.color.set('#f2f6ff'); }
      w.post.fin.uniforms.gr.value = era === 1970 ? .065 : .035;
      sway(t);
      // camera and grade
      const c = P[id](t); if (['d4', 'd6', 'd8'].includes(id)) c.p.add(breathe(t, .006 * (id === 'd6' ? 1 - ease(ramp(t, S7 - .9, S7)) : id === 'd8' ? 1 - ease(ramp(t, S9 - .9, S9)) : 1), 3));   // R3: the drift dies out before d7/d9 take over the same framing (it used to stop dead there, a 5 px jump)
      moveMotes(t, c.p);
      const PAP = [-.4, TY, -.2], ROW = [-.6, TY, ZS], BND = [BNX, TY, BNZ], MARK = [X0 + Y70 * LEAF, TY, ZR], TIP = [X0 + Y25 * LEAF, TY, ZR], fd = a => c.p.distanceTo(V(...a));
      let focus;
      // the counts: focus travels with the move from the band to the span between the 1970 mark and the table's end, and the
      // aperture closes as it settles, so mark and tip are both sharp for the comparison (no rack during the reading)
      const MID = [X0 + (Y70 + Y25) / 2 * LEAF, TY, ZR];
      if (id === 'd7' || id === 'd9' || id === 'd9b') focus = lerp(fd(BND), fd(MID), c.s);
      else focus = fd({ d1: [BROX, TY, BROZ], d2: [PBX + .1, TY, PBZ], d3: [MCX, TY, MCZ], d4: [-.6, TY, 0], d5: [MCX, TY, MCZ], d5b: PAP,
        d6: t < I70.b ? PAP : t < t9k - 1.2 ? [L70X, TY, L70Z] : BND, d8: t < I25.b ? PAP : t < t87 - 1.2 ? [LSX, TY, LSZ] : BND }[id]);
      let ap = { d1: .002, d2: .012, d3: .006, d4: .002, d5: .006, d5b: .004, d6: .004, d7: .004, d8: .005, d9: .004, d9b: .004 }[id];
      if (id === 'd7' || id === 'd9' || id === 'd9b') ap = lerp(.004, .0014, c.s);
      const grade = era === 1970 ? { sh: '#5c4632', hi: '#ffca84', sp: .095, vig: .34 } : era === 2025 ? { sh: '#4b6688', hi: '#eef3f8', sp: .05, vig: .28 } : { sh: '#5a6b8a', hi: '#f0d6a8', sp: .05, vig: .3 };
      grade.fade = .5 * (1 - ease(ramp(t, T0 + .1, T0 + 1.2))); grade.fadeCol = '#120e0a';
      return { cam: c, dof: { focus, aperture: ap }, grade, exposure: era === 1970 ? .92 : .95, shadow: true };
    },
    ov(t) {
      let h = ''; const era = eraOf(t), ins = insOf(t), aI = ins ? ins.k : 0, clr = 1 - ease(ramp(t, END + .22, END + .5)), clrM = 1 - ease(ramp(t, END - .15, END + .2));
      // R3: nothing clears before the cut. The reading, badges and credit carry across it into E (LAY2 draws the same
      // overlays with the same fades) and go once E's crane is under way; the 1970 label goes a little earlier.
      // the episode title carries over from C and fades as the room comes up
      const aT = 1 - ease(ramp(t, T0 + .15, T0 + .8));
      if (aT > .001) h += `<div style="position:absolute;left:0;right:0;top:380px;text-align:center;opacity:${aT}"><div style="font:800 104px/1.06 Fraunces;color:#f4ead4;text-shadow:0 4px 30px rgba(10,8,6,.55)">Why Buying a House<br>in America Got So Hard</div></div>`;
      const B = era ? [['M', 'MD', 'IL'], 'Census Bureau: New Residential Sales; CPS ASEC H-5'] : [['MD', 'IL'], ''];
      const aB = (era ? vis(t, era === 1970 ? S6 + .3 : S8 + .3) : vis(t, T0 + .7)) * (1 - aI);
      h += badges(B[0], aB * clr) + credit(B[1], aB * clr);
      if (aI > .001) h += PH.srcBadge('PH', ins.label, aI) + PH.srcCredit(ins.credit, aI);
      const tA = vis(t, tClock - .3, S3 - .2);
      if (tA > .001) h += `<div style="${CARD};left:96px;top:${236 + 10 * (1 - tA)}px;opacity:${tA}"><div style="font:800 60px/1.1 Fraunces">the down-payment clock</div>
        <div style="overflow:hidden;max-height:${70 * ease(ramp(t, tDoesnt, tDoesnt + .4))}px"><div style="font:600 38px/1.3 Inter;color:#4c5866;margin-top:6px">not how long anyone actually saved</div></div></div>`;
      // the ledger card: the era, then each figure as it is stamped (it replaces the era title and two figure cards); during the count, the slip legend
      const LG = era === 1970 ? { y: 1970, col: '#7a3f12', bar: '#6f8f6a', p: 'about $23,000', i: 'under $9,000 a year', tP: t23, tI: t9k, a0: S6 + .1, a1: C70 + .7, w: 690 }
        : era === 2025 ? { y: 2025, col: '#26303c', bar: '#7d8a99', p: 'about $417,000', i: 'about $87,000 a year', tP: t417, tI: t87, a0: S8 + .1, a1: C25 + 1.25, w: 760 } : null;   // R3: the 2025 figure is wider ("a year" was clipped at 690)
      if (LG) { const a = vis(t, LG.a0, LG.a1) * (1 - aI);
        if (a > .001) { const kP = ease(ramp(t, LG.tP + .05, LG.tP + .4)), kI = ease(ramp(t, LG.tI + .05, LG.tI + .4));
          const row = (lab, val, k) => `<div style="overflow:hidden;max-height:${(56 * k).toFixed(1)}px;opacity:${k.toFixed(3)}"><div style="display:flex;gap:18px;align-items:baseline;margin-top:6px;white-space:nowrap"><span style="font:600 30px/1.3 Inter;color:#4c5866;width:282px;flex:none">${lab}</span><span style="font:800 38px/1.25 Inter;color:${LG.col}">${val}</span></div></div>`;
          h += `<div style="${CARD};left:96px;top:${236 + 10 * (1 - a)}px;opacity:${a};border-left:12px solid ${LG.bar};width:${Math.round(lerp(190, LG.w, kP))}px;overflow:hidden"><div style="font:800 76px/1 Fraunces;color:${LG.col}">${LG.y}</div>`
            + row('median new home', LG.p, kP) + row('household income', LG.i, kI) + `</div>`; } }
      // the slip legend: fixed at the lower left, above the caption line, only while the count gets going
      const tenth = era === 1970 ? vis(t, tTenth - .1, C70 + 1.5) : era === 2025 ? vis(t, C25 + .1, C25 + 1.5) : 0;
      if (tenth > .001) { const lx = 96, ly = 744;
        h += `<div style="${CARD};left:${lx}px;top:${ly + 10 * (1 - tenth)}px;opacity:${tenth};border-left:12px solid ${era === 1970 ? '#6f8f6a' : '#7d8a99'}"><div style="font:700 38px/1.25 Inter">1 slip = 1 year of saving</div><div style="font:600 34px/1.25 Inter;color:#4c5866">a tenth of household income</div></div>`; }
      // the readings: the same card in the same place in both eras; in 2025 the 1970 mark is labeled as the count passes it
      const reading = (yr, val, a, q, col) => lead(q.x, q.y, 1240, 400, a, col) + `<div style="${CARD};left:1170px;top:${236 + 10 * (1 - a)}px;opacity:${a}"><div style="font:700 32px/1.1 Inter;color:${col}">${yr}</div><div style="font:800 96px/1 Fraunces;color:${col}">${val} <span style="font:700 46px Inter">years</span></div><div style="font:600 34px/1.3 Inter;color:#4c5866">to save 20% down</div></div>`;
      const MK = proj(window.__w, [X0 + Y70 * LEAF, TY, ZR]);
      if (era === 1970) { const a = vis(t, t54 - .05, S8 - .25); if (a > .001) h += reading(1970, '5.4', a, MK, '#7a3f12'); }
      if (era === 2025) { const a0 = vis(t, C25 + 1.6) * clrM;
        if (a0 > .001) h += lead(MK.x, MK.y, MK.x - 36, MK.y - 104, a0, '#7a3f12') + `<div style="${CARD};left:${MK.x - 210}px;top:${MK.y - 168 + 8 * (1 - a0)}px;opacity:${a0};padding:8px 16px 10px"><div style="font:700 34px/1.2 Inter;color:#7a3f12;white-space:nowrap">1970 · 5.4 years</div></div>`;
        const a = vis(t, tRead25) * clr; if (a > .001) h += reading(2025, '9.5', a, proj(window.__w, ruleY.leaves[9].localToWorld(V((Y25 - 9) * LEAF, .01, 0))), '#26303c'); }
      return h;
    } };
  window.__w = w;
  window.SFX = SFX;
  return { shots: [shot] };
}
