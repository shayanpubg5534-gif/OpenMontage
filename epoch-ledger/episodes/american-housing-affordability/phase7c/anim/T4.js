// Phase 7C · T4 · The construction bust and the completions ratio, c5_02.1 to c5_04.2 (657.5 to 720 s) on the locked
// Revision 5.1 narration. Approved concept N1, "the phased plat".
//
// One subdivision plat, printed in diazo blue on cream, carries both ideas. It opens empty: three phases platted with
// the same 171 lots each (the 2005 count at 1 lot = 10,000 single-family starts). Homes are stamped onto the lots in
// the order a builder works, from the entrance inward, so a year's count reads as how far down its street building
// reached: 2005 to the end; 2011 surveyed and staked to the end but built only a quarter of the way, the stamps
// slowing to a stop; 2025 a little past half. When the camera rises back to the opening view, the built lots are
// shaded in one pencil sweep and the three phases become the shape of the bust; a red dimension runs down the empty
// half of the 2025 street to the end of 2005. Each figure gets a 1.6-second card of the Census release that first
// printed it. Detail A, boxed on the same sheet at its own scale, is the 2010s: 100 lots, one red dot per 1 of every
// 100 households added; 84 homes are stamped; the 16 dots with no new home to match are ringed, then double up on
// built lots (illustration). The plat's title block carries the caveats on their words.
//   Figures (first estimates, as printed in each December release): 1,714.3 / 428.6 / 943.0 thousand single-family
//   starts → 171 / 43 / 94 lots. 2010s: 9,155 thousand completions ÷ 10,913 thousand households added (CPS HH-1,
//   March 2010 to March 2020) = 0.84. Decades (same method): 1970s .98, 1980s 1.18, 1990s 1.17, 2000s 1.22.
import { THREE, world, postChain, camPath, ease, ease3, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, wfindEnd, K } from '../../phase7/anim/rt.js';
import * as PH from '../../phase7b/anim/ph.js';
import { std, mesh, rng } from '../../phase6b/keyframes/lib.js';

const SFX = [];
const W1 = (k, w, n = 0) => wfind(k, w, n), W1e = (k, w, n = 0) => wfindEnd(k, w, n);
const Q = new URLSearchParams(location.search);
const DBG = Q.get('cam') ? Q.get('cam').split(',').map(Number) : null;
const dbgCam = c => { const D = window.__cam || DBG; return D ? { p: V(D[0], D[1], D[2]), l: V(D[3], D[4], D[5]), fov: D[6] || 30, roll: 0 } : c; };   // review only
const CARD = 'position:absolute;background:rgba(250,246,238,.94);border-radius:10px;box-shadow:0 4px 18px rgba(30,30,40,.16);padding:12px 20px 14px;color:#1d2430';

// ── inks ──
const PAPER = '#efe8d6', DIAZO = '#3f63a6', INK = '#1e2f57', ORANGE = '#de6a1c', RED = '#b3261e', PENCIL = '#2b2622', WASH = '#eec46a';
const FOOT_SVG = (c = INK, h = 36) => `<svg width="${(h * .62).toFixed(0)}" height="${h}" viewBox="0 0 26 42" style="vertical-align:middle"><path d="M2 13h15V2h7v38H2z" fill="${c}"/></svg>`;
const DOT_SVG = (h = 30) => `<svg width="${h}" height="${h}" viewBox="0 0 30 30" style="vertical-align:middle"><circle cx="15" cy="15" r="11" fill="${RED}" stroke="#fbf3e4" stroke-width="3"/></svg>`;
const RING_SVG = (h = 34) => `<svg width="${h}" height="${h}" viewBox="0 0 34 34" style="vertical-align:middle"><circle cx="17" cy="17" r="14" fill="none" stroke="#8a2a20" stroke-width="3" stroke-dasharray="6 4"/><circle cx="17" cy="17" r="7" fill="${RED}"/></svg>`;

function canvasTex(wpx, hpx, draw) { const c = document.createElement('canvas'); c.width = wpx; c.height = hpx; const g = c.getContext('2d'); draw(g, wpx, hpx);
  const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 16; return T; }
const flatMat = (o) => std({ transparent: true, roughness: .9, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, ...o });
// a flat label printed on the sheet: lines [{t, size, weight, color, ls, font, gap}] in a w × h world-unit box
function label(lines, w, h, { ppu = 200, align = 'left', back = null } = {}) {
  const T = canvasTex(Math.round(w * ppu), Math.round(h * ppu), (g, W, H) => {
    if (back) { g.fillStyle = back; g.fillRect(0, 0, W, H); }
    let yy = 0; for (const L of lines) { const s = L.size * ppu, al = L.align || align; yy += (L.gap || 0) * ppu;
      g.font = `${L.weight || 700} ${s}px ${L.font || 'Inter'}`; g.fillStyle = L.color || INK; g.textBaseline = 'top'; g.letterSpacing = (L.ls || 0) * s + 'px';
      g.textAlign = al; g.fillText(L.t, al === 'center' ? W / 2 : al === 'right' ? W : 0, yy); yy += s * (L.lh || 1.22); } });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), flatMat({ map: T })); m.rotation.x = -Math.PI / 2; m.position.y = .004; m.renderOrder = 3; m.userData.w = w; return m;
}
// a write-on: the mesh is revealed left to right by a clipping plane, like a pen lettering it
function writeOn(m) { const P = new THREE.Plane(V(-1, 0, 0), 0); m.material.clippingPlanes = [P]; m.userData.clip = P; return m; }
function setWrite(m, a0, a1, k) { m.userData.clip.constant = lerp(a0, a1, clamp(k)); m.visible = k > .001; }

export default async function () {
  await Promise.all(['800 40px Inter', '700 40px Inter', '600 40px Inter', '800 40px Fraunces', '600 40px Fraunces'].map(f => document.fonts.load(f)));
  const w = await world({ fov: 30, exposure: 1.0, envIntensity: .3 });
  w.renderer.localClippingEnabled = true;
  w.camera.near = .1; w.camera.far = 600;
  const S = w.scene; S.background = new THREE.Color('#2a2420'); S.fog = null;

  // ── the table and the sheet ──
  const r0 = rng(41);
  const tableT = canvasTex(1024, 1024, (g, W, H) => { g.fillStyle = '#5b4535'; g.fillRect(0, 0, W, H);
    for (let i = 0; i < 260; i++) { g.strokeStyle = `rgba(${r0() > .5 ? '30,18,10' : '120,90,60'},${.05 + r0() * .1})`; g.lineWidth = 1 + r0() * 3; g.beginPath(); const y = r0() * H; g.moveTo(0, y);
      for (let x = 0; x <= W; x += 32) g.lineTo(x, y + Math.sin(x / 140 + i) * 6); g.stroke(); } });
  tableT.wrapS = tableT.wrapT = THREE.RepeatWrapping; tableT.repeat.set(6, 4);
  const table = mesh(new THREE.PlaneGeometry(320, 200), std({ map: tableT, roughness: .62 }), 33, -.08, 0, S); table.rotation.x = -Math.PI / 2;
  const fiberT = canvasTex(1024, 1024, (g, W, H) => { g.fillStyle = PAPER; g.fillRect(0, 0, W, H); const r = rng(7);
    for (let i = 0; i < 60000; i++) { const v = (r() - .5) * 22; g.fillStyle = v > 0 ? `rgba(255,255,255,${v / 255})` : `rgba(110,90,60,${-v / 255})`; g.fillRect(r() * W, r() * H, 1 + r() * 2, 1); } });
  fiberT.wrapS = fiberT.wrapT = THREE.RepeatWrapping; fiberT.repeat.set(9, 5);
  const SX0 = -16, SX1 = 78, SZ0 = -34, SZ1 = 23.5;
  const sheet = mesh(new THREE.PlaneGeometry(SX1 - SX0, SZ1 - SZ0), std({ map: fiberT, roughness: .88 }), (SX0 + SX1) / 2, 0, (SZ0 + SZ1) / 2, S); sheet.rotation.x = -Math.PI / 2;
  const shade = mesh(new THREE.PlaneGeometry(SX1 - SX0 + 1.6, SZ1 - SZ0 + 1.6), new THREE.MeshBasicMaterial({ color: '#000', transparent: true, opacity: .3, depthWrite: false }), (SX0 + SX1) / 2 + .5, -.05, (SZ0 + SZ1) / 2 + .6, S);
  shade.rotation.x = -Math.PI / 2;
  for (const o of [table, sheet, shade]) o.castShadow = false;

  // ── light: soft daylight, and a broad pool that follows what the camera is reading ──
  S.add(new THREE.HemisphereLight('#f4f1ea', '#5a4a3c', .5));
  const sun = new THREE.DirectionalLight('#fff3df', 1.45); sun.position.set(-40, 60, 30); sun.target.position.set(30, 0, 0); S.add(sun, sun.target); sun.castShadow = false;
  const pool = new THREE.SpotLight('#ffecd0', 2400, 300, .62, 1, 2); S.add(pool, pool.target); pool.castShadow = false;

  // ── the plat: three phases, each a gently curving street with lots on both sides ──
  const FW = .8, LD = 1.9, SWD = 1.3, A = .85, LAM = 58;
  const STREETS = [{ key: 'y05', z: -14, n: 171 }, { key: 'y11', z: -7, n: 171 }, { key: 'y25', z: 0, n: 171 }];
  const cz = (st, s) => st.z + A * Math.sin(2 * Math.PI * s / LAM);
  const tang = (st, s) => { const dz = A * 2 * Math.PI / LAM * Math.cos(2 * Math.PI * s / LAM); const l = Math.hypot(1, dz); return [1 / l, dz / l]; };
  const pt = (st, s, off) => { const [tx, tz] = tang(st, s); return [s - tz * off, cz(st, s) + tx * off]; };
  const lotOf = k => { const side = k % 2, j = Math.floor(k / 2); return { side, s0: .6 + j * FW, s1: .6 + (j + 1) * FW }; };
  const LS = .6 + 86 * FW;   // every phase street's length
  const lineG = new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2);
  function segMesh(segs, color, op = 1) { const im = new THREE.InstancedMesh(lineG, std({ color, roughness: .9, transparent: op < 1, opacity: op, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1 }), segs.length);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = V(0, 1, 0);
    segs.forEach(([x0, z0, x1, z1, wd], i) => { const L = Math.hypot(x1 - x0, z1 - z0) + wd * .5; q.setFromAxisAngle(up, -Math.atan2(z1 - z0, x1 - x0));
      m4.compose(V((x0 + x1) / 2, .002, (z0 + z1) / 2), q, V(L, 1, wd)); im.setMatrixAt(i, m4); });
    im.castShadow = false; im.receiveShadow = true; im.frustumCulled = false; S.add(im); return im; }
  const segs = [], stSegs = [];
  for (const st of STREETS) {
    const half = SWD / 2, segs = []; stSegs.push(segs);   // each phase's linework is its own mesh, surveyed in on its own
    for (const sd of [-1, 1]) for (let s = 0; s < LS - 1e-6; s += .4) { const s2 = Math.min(LS, s + .4);
      const a = pt(st, s, sd * half), b = pt(st, s2, sd * half); segs.push([...a, ...b, .07]);
      if (s >= .6 - 1e-6) { const c = pt(st, s, sd * (half + LD)), d = pt(st, s2, sd * (half + LD)); segs.push([...c, ...d, .06]); } }
    for (let k = 0; k < st.n + 1; k++) { const L = lotOf(k), sd = L.side ? 1 : -1;
      for (const s of [L.s0, L.s1]) { const a = pt(st, s, sd * half), b = pt(st, s, sd * (half + LD)); segs.push([...a, ...b, .05]); } }
    const e0 = pt(st, LS, -half), e1 = pt(st, LS, half); segs.push([...e0, ...e1, .05]);
  }
  for (const x of [-1.9, -.5]) segs.push([x, -19.2, x, 3.6, .08]);   // the existing road every phase leaves from
  const frameSegs = [[SX0 + 1, SZ0 + 1, SX1 - 1, SZ0 + 1], [SX1 - 1, SZ0 + 1, SX1 - 1, SZ1 - 1], [SX1 - 1, SZ1 - 1, SX0 + 1, SZ1 - 1], [SX0 + 1, SZ1 - 1, SX0 + 1, SZ0 + 1]].map(s => [...s, .1]);
  const TB = { x0: 40, x1: 73, z0: 6.2, z1: 21.8 };
  frameSegs.push([TB.x0, TB.z0, TB.x1, TB.z0, .1], [TB.x0, TB.z0, TB.x0, TB.z1, .1], [TB.x1, TB.z0, TB.x1, TB.z1, .1], [TB.x0, TB.z1, TB.x1, TB.z1, .1], [TB.x0, TB.z0 + 3.8, TB.x1, TB.z0 + 3.8, .07], [TB.x0, TB.z0 + 5.2, TB.x1, TB.z0 + 5.2, .07]);
  segMesh(segs, DIAZO); segMesh(frameSegs, PENCIL);
  // 7C review fix: the three phases are surveyed in, entrance outward, on "Start with the bust" (the opening was a held empty sheet)
  const STM = stSegs.map(a => { const m = segMesh(a, DIAZO), P = new THREE.Plane(V(-1, 0, 0), -9); m.material.clippingPlanes = [P]; m.userData.clip = P; return m; });

  // ── per-lot instances: wash, stamped homes, survey stakes ──
  const flatG = (w2, h2) => new THREE.PlaneGeometry(w2, h2).rotateX(-Math.PI / 2);
  const lotPose = (st, k, inset, depth) => { const L = lotOf(k), sd = L.side ? 1 : -1, sm2 = (L.s0 + L.s1) / 2, off = sd * (SWD / 2 + inset + depth / 2);
    const [x, z] = pt(st, sm2, off), [tx, tz] = tang(st, sm2); return { x, z, ang: -Math.atan2(tz, tx) + (L.side ? Math.PI : 0) }; };
  function inst(P, geo, mat, y) { const im = new THREE.InstancedMesh(geo, mat, P.length); im.receiveShadow = true; im.castShadow = false; im.frustumCulled = false;
    im.userData.P = P; im.userData.y = y; S.add(im); return im; }
  const _m4 = new THREE.Matrix4(), _q = new THREE.Quaternion(), _up = V(0, 1, 0);
  function setInst(im, scaleOf, posOf) { const P = im.userData.P;
    for (let k = 0; k < P.length; k++) { const s = scaleOf(k), p = posOf ? posOf(k) : P[k]; _q.setFromAxisAngle(_up, P[k].ang); _m4.compose(V(p.x, im.userData.y, p.z), _q, V(s || 1e-4, 1, s || 1e-4)); im.setMatrixAt(k, _m4); }
    im.instanceMatrix.needsUpdate = true; }
  const fpT = canvasTex(256, 448, (g, W, H) => { const r = rng(3); g.fillStyle = INK;
    g.beginPath(); g.moveTo(W * .06, H * .30); g.lineTo(W * .62, H * .30); g.lineTo(W * .62, H * .05); g.lineTo(W * .94, H * .05); g.lineTo(W * .94, H * .95); g.lineTo(W * .06, H * .95); g.closePath(); g.fill();
    g.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 1100; i++) { g.fillStyle = `rgba(0,0,0,${.12 + r() * .45})`; g.fillRect(r() * W, r() * H, 1 + r() * 3, 1 + r() * 3); }
    g.globalCompositeOperation = 'source-over'; g.strokeStyle = 'rgba(239,232,214,.5)'; g.lineWidth = 6; g.strokeRect(W * .2, H * .46, W * .58, H * .36); });
  const fpM = std({ map: fpT, transparent: true, alphaTest: .05, roughness: .5, polygonOffset: true, polygonOffsetFactor: -3, depthWrite: false });
  const ringTex = (col, dashed, fillDot) => canvasTex(192, 192, (g, W, H) => { g.strokeStyle = col; g.lineWidth = 14; if (dashed) g.setLineDash([22, 14]);
    g.beginPath(); g.arc(W / 2, H / 2, W * .4, 0, 7); g.stroke(); g.setLineDash([]);
    if (fillDot) { g.fillStyle = col; g.beginPath(); g.arc(W / 2, H / 2, W * .1, 0, 7); g.fill(); g.lineWidth = 10; g.beginPath(); g.moveTo(W / 2, H * .02); g.lineTo(W / 2, H * .98); g.moveTo(W * .02, H / 2); g.lineTo(W * .98, H / 2); g.stroke(); } });
  const FP = [], WASHM = [], MKS = [];
  const washG = flatG(FW * .86, LD * .9), fpG = flatG(.54, .95), mkG = flatG(.44, .44);
  const washMat = std({ color: WASH, roughness: .95, polygonOffset: true, polygonOffsetFactor: -2, transparent: true, opacity: .82, depthWrite: false });
  for (const st of STREETS) { const P = [], Pw = [], Pm = []; for (let k = 0; k < st.n; k++) { P.push(lotPose(st, k, .33, .95)); Pw.push(lotPose(st, k, .095, LD * .9)); Pm.push(lotPose(st, k, .04, .44)); }
    WASHM.push(inst(Pw, washG, washMat, .003)); FP.push(inst(P, fpG, fpM, .006)); MKS.push(Pm); }
  const MK = inst(MKS[1], mkG, std({ map: ringTex(ORANGE, false, true), transparent: true, alphaTest: .05, roughness: .8, polygonOffset: true, polygonOffsetFactor: -3, depthWrite: false }), .007);

  // ── printed labels ──
  const at = (m, x, z, rot = 0) => { m.position.set(x + m.userData.w / 2, .004, z); m.rotation.z = rot; S.add(m); return m; };
  const big = (t, size = .62, color = INK, w2 = 10) => label([{ t, size, weight: 800, color, ls: .06 }], w2, size * 1.35);
  at(big('PHASE 1 · 2005', .62, INK, 8.4), .4, -17.05); at(big('PHASE 2 · 2011', .62, INK, 8.4), .4, -10.05); at(big('PHASE 3 · 2025', .62, INK, 8.4), .4, -3.05);
  const counts = [at(big('171 BUILT', .62, INK, 6), 9.3, -17.05), at(big('43 BUILT · 128 STAKED, EMPTY', .62, INK, 15), 9.3, -10.05), at(big('94 BUILT', .62, INK, 6), 9.3, -3.05)];
  at(big('SCALE   1 LOT = 10,000 SINGLE-FAMILY HOMES STARTED', .5, PENCIL, 22), .4, -19.2);
  const road = big('EXISTING ROAD', .42, DIAZO, 5.5); road.position.set(-2.9, .004, -9); road.rotation.z = Math.PI / 2; S.add(road);
  // the title block
  const TBX = TB.x0 + .9, TBW = TB.x1 - TB.x0 - 1.8;
  at(label([{ t: 'PLAT OF SINGLE-FAMILY HOMES STARTED', size: .8, weight: 800, color: PENCIL, ls: .03 }, { t: 'PHASES 2005 · 2011 · 2025, WITH DETAIL A: THE 2010s', size: .46, weight: 700, color: PENCIL, gap: .08 },
    { t: 'U.S. CENSUS BUREAU, NEW RESIDENTIAL CONSTRUCTION (FIRST ESTIMATES); CPS TABLE HH-1', size: .33, weight: 600, color: '#4a443d', gap: .14 }], TBW, 2.9), TBX, TB.z0 + 1.95);
  at(label([{ t: 'SCALE  1 LOT = 10,000 HOMES STARTED · DETAIL A: PER 100 HOUSEHOLDS ADDED, MARCH 2010 TO MARCH 2020', size: .31, weight: 700, color: '#4a443d' }], TBW, .5), TBX, TB.z0 + 4.5);
  at(label([{ t: 'NOTES', size: .5, weight: 800, color: PENCIL, ls: .25 }], 5, .7), TBX, TB.z0 + 6.0);
  const NOTES = [
    at(label([{ t: 'A POINTER, NOT A SHORTAGE COUNT', size: 1.12, weight: 800, color: RED, ls: .02 }], TBW, 1.45), TBX, TB.z0 + 7.5),
    at(label([{ t: '1.  LEAVES OUT DEMOLITIONS', size: .74, weight: 800, color: PENCIL, ls: .02 }], TBW, 1.0), TBX, TB.z0 + 9.35),
    at(label([{ t: '2.  LEAVES OUT MANUFACTURED HOMES', size: .74, weight: 800, color: PENCIL, ls: .02 }], TBW, 1.0), TBX, TB.z0 + 10.75),
    at(label([{ t: '3.  NO PUBLISHED SHORTAGE ESTIMATE', size: .74, weight: 800, color: PENCIL, ls: .02 }, { t: '     CLEARED OUR CHECKS', size: .74, weight: 800, color: PENCIL, ls: .02, gap: .05 }], TBW, 2.0), TBX, TB.z0 + 12.65) ];
  NOTES.forEach(m => writeOn(m));

  // ── red pencil on the phases: the shortfall dimension down the empty 2025 street, and the line to the 2005 peak ──
  const S25 = STREETS[2], S05 = STREETS[0], s25 = .6 + 47 * FW;
  const redClip = (n) => { const m = std({ color: RED, roughness: .8, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -5 }); const P = new THREE.Plane(n, 0); m.clippingPlanes = [P]; return [m, P]; };
  const [dimM, dimP] = redClip(V(-1, 0, 0));    // keeps x ≤ constant
  const dimSegs = []; for (let s = s25; s < LS - 1e-6; s += .4) { const a = pt(S25, s, 0), b = pt(S25, Math.min(LS, s + .4), 0); dimSegs.push([...a, ...b, .13]); }
  for (const s of [s25, LS]) { const a = pt(S25, s, -.9), b = pt(S25, s, .9); dimSegs.push([...a, ...b, .12]); }
  const DIM = segMesh(dimSegs, RED); DIM.material = dimM; DIM.renderOrder = 6;
  const [pkM, pkP] = redClip(V(0, 0, 1));       // keeps z ≥ −constant: drawn from the 2025 street up to the 2005 street's end
  const xPk = LS + .55, zA = cz(S25, LS), zB = cz(S05, LS);
  const PK = segMesh([[xPk, zA, xPk, zB, .1]], RED); PK.material = pkM; PK.renderOrder = 6;
  const pkRing = mesh(flatG(1.6, 1.6), std({ map: ringTex(RED, false, false), transparent: true, alphaTest: .05, roughness: .8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -5 }), LS - .3, .01, zB, S); pkRing.castShadow = false;
  const dimTxt = label([{ t: '45% BELOW THE 2005 PEAK', size: 1.05, weight: 800, color: RED, ls: .03 }], 21, 1.4, { back: 'rgba(239,232,214,.88)' });
  const DTX = [44, 65]; { const a = pt(S25, DTX[0], -1.62), b = pt(S25, DTX[1], -1.62); dimTxt.position.set((a[0] + b[0]) / 2, .008, (a[1] + b[1]) / 2); dimTxt.rotation.z = -Math.atan2(b[1] - a[1], b[0] - a[0]); dimTxt.renderOrder = 6; S.add(dimTxt); writeOn(dimTxt); }

  // ── Detail A: the 2010s, at its own scale. 100 lots in five blocks of 20, one red dot per 1 of every 100 households added ──
  const DA = { X0: 3, Z0: 9.6, LW: 1.0, LH: .95, SW: .9 };
  const daLot = k => { const r = Math.floor(k / 10), c = k % 10, b = Math.floor(c / 2), side = c % 2;
    return { r, c, side, x: DA.X0 + b * (2 * DA.LW + DA.SW) + side * DA.LW + DA.LW / 2, z: DA.Z0 + r * DA.LH + DA.LH / 2 }; };
  const daSegs = [];
  for (let b = 0; b < 5; b++) { const x0 = DA.X0 + b * (2 * DA.LW + DA.SW), x1 = x0 + 2 * DA.LW, z0 = DA.Z0, z1 = DA.Z0 + 10 * DA.LH;
    daSegs.push([x0, z0, x1, z0, .07], [x0, z1, x1, z1, .07], [x0, z0, x0, z1, .07], [x1, z0, x1, z1, .07], [x0 + DA.LW, z0, x0 + DA.LW, z1, .045]);
    for (let r = 1; r < 10; r++) daSegs.push([x0, z0 + r * DA.LH, x1, z0 + r * DA.LH, .035]); }
  const DBOX = { x0: 1, x1: 31.5, z0: 6.2, z1: 21.8 };
  const DALOT = segMesh(daSegs.splice(0), DIAZO), daRowP = new THREE.Plane(V(-.5, 0, -1).normalize(), -50); DALOT.material.clippingPlanes = [daRowP];   // a diagonal front: every row is ruled left to right
  daSegs.push([DBOX.x0, DBOX.z0, DBOX.x1, DBOX.z0, .1], [DBOX.x1, DBOX.z0, DBOX.x1, DBOX.z1, .1], [DBOX.x1, DBOX.z1, DBOX.x0, DBOX.z1, .1], [DBOX.x0, DBOX.z1, DBOX.x0, DBOX.z0, .1]);
  const DAL = segMesh(daSegs, DIAZO, .999); DAL.material.opacity = 0;
  const daHead = at(label([{ t: 'DETAIL A · THE 2010s', size: .72, weight: 800, color: '#7a241c', ls: .06 }, { t: 'HOMES COMPLETED AGAINST HOUSEHOLDS ADDED, PER 100', size: .34, weight: 700, color: PENCIL, gap: .1, ls: .03 }], 12.8, 1.6), 18.3, 7.75);
  writeOn(daHead);
  const PA = [], PD = []; for (let k = 0; k < 100; k++) { const L = daLot(k); PA.push({ x: L.x + (L.side ? .1 : -.1), z: L.z - .06, ang: L.side ? -Math.PI / 2 : Math.PI / 2 }); PD.push({ x: L.x + (L.side ? -.3 : .3), z: L.z, ang: 0 }); }
  const FPA = inst(PA, flatG(.5, .76), fpM, .006);
  const WASHA = inst(Array.from({ length: 100 }, (_, k) => ({ x: daLot(k).x, z: daLot(k).z, ang: 0 })), flatG(DA.LW * .88, DA.LH * .84), washMat, .003); WASHA.renderOrder = -1;   // under the stamped footprints, as on the plat
  const dotT = canvasTex(128, 128, (g, W) => { g.fillStyle = '#fbf3e4'; g.beginPath(); g.arc(W / 2, W / 2, W * .46, 0, 7); g.fill(); g.fillStyle = RED; g.beginPath(); g.arc(W / 2, W / 2, W * .36, 0, 7); g.fill(); });
  const DOT = inst(PD, flatG(.34, .34), std({ map: dotT, transparent: true, alphaTest: .05, roughness: .7, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6 }), .012);
  const RING = inst(PD, flatG(.78, .78), std({ map: ringTex('#8a2a20', true, false), transparent: true, alphaTest: .05, roughness: .8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -5 }), .011);
  const upT = canvasTex(96, 160, (g, W, H) => { g.strokeStyle = RED; g.fillStyle = RED; g.lineWidth = 13; g.beginPath(); g.moveTo(W / 2, H * .95); g.lineTo(W / 2, H * .32); g.stroke();
    g.beginPath(); g.moveTo(W * .1, H * .4); g.lineTo(W / 2, H * .03); g.lineTo(W * .9, H * .4); g.closePath(); g.fill(); });
  const PU = []; for (let k = 0; k < 100; k++) { const L = daLot(k); PU.push({ x: L.x + (L.side ? .38 : -.38), z: L.z, ang: 0 }); }
  const UP = inst(PU, flatG(.3, .54), std({ map: upT, transparent: true, alphaTest: .05, roughness: .8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6 }), .013);
  const bareList = Array.from({ length: 16 }, (_, j) => Math.min(99, Math.round((j + .5) * 100 / 16))), bare = new Set(bareList);
  const built10 = []; for (let k = 0; k < 100; k++) if (!bare.has(k)) built10.push(k);
  const bi = {}; built10.forEach((k, i) => bi[k] = i);
  // where each unmatched household doubles up: the built lot beside it in its row (its block-mate first)
  const dest = {}; for (const k of bareList) dest[k] = [k - 10, k + 10, k - 1, k + 1].find(b => b >= 0 && b < 100 && !bare.has(b) && !Object.values(dest).includes(b));
  const PV = k => ({ x: daLot(k).x, z: daLot(k).z + .02 });   // where a visiting household's dot sits on a built lot
  const destSet = [...new Set(Object.values(dest))];
  // the decade schedule, printed beside the lots, and the red ring around the 2010s
  const SCH = { x: 18.2, z: 15.2, w: 13.0, h: 3.6 };
  const DEC = [['1970s', '98'], ['1980s', '118'], ['1990s', '117'], ['2000s', '122'], ['2010s', '84']];
  const schT = canvasTex(Math.round(SCH.w * 200), Math.round(SCH.h * 200), (g, W, H) => { const u = 200;
    g.textBaseline = 'top'; g.fillStyle = PENCIL; g.font = `800 ${.44 * u}px Inter`; g.letterSpacing = '2px'; g.fillText('HOMES COMPLETED PER 100 HOUSEHOLDS ADDED', 0, .05 * u);
    g.font = `700 ${.3 * u}px Inter`; g.fillStyle = '#4a443d'; g.fillText('BY DECADE, MARCH TO MARCH · CENSUS NRC; CPS TABLE HH-1', 0, .62 * u);
    g.fillStyle = PENCIL; g.fillRect(0, 1.08 * u, W, .04 * u); g.letterSpacing = '0px';
    DEC.forEach(([d, v], i) => { const cx = (i + .5) * W / 5; g.textAlign = 'center'; g.fillStyle = i === 4 ? RED : INK; g.font = `800 ${1.05 * u}px Fraunces`; g.fillText(v, cx, 1.38 * u);
      g.fillStyle = '#4a443d'; g.font = `700 ${.4 * u}px Inter`; g.fillText(d, cx, 2.62 * u); if (i) { g.fillStyle = 'rgba(43,38,34,.35)'; g.fillRect(i * W / 5, 1.3 * u, .03 * u, 1.95 * u); } }); });
  const SCHM = new THREE.Mesh(new THREE.PlaneGeometry(SCH.w, SCH.h), flatMat({ map: schT })); SCHM.rotation.x = -Math.PI / 2; SCHM.position.set(SCH.x + SCH.w / 2, .004, SCH.z + SCH.h / 2); SCHM.userData.w = SCH.w; S.add(SCHM); writeOn(SCHM);
  const RX = SCH.x + SCH.w * .9;
  const schRing = mesh(flatG(2.45, 2.25), std({ map: canvasTex(256, 300, (g, W, H) => { g.strokeStyle = RED; g.lineWidth = 9; g.beginPath(); g.ellipse(W / 2, H / 2, W * .44, H * .44, -.06, .3, 6.9); g.stroke(); }),
    transparent: true, alphaTest: .05, roughness: .8, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -6 }), RX, .012, SCH.z + 2.28, S); schRing.castShadow = false; writeOn(schRing);

  postChain(w, { ao: 0, bloom: 0, dof: { focus: 30, aperture: .00025, maxblur: .004 }, vignette: .3, grain: .03, split: ['#2c3d5c', '#f3dfbc', .05] });

  // ── timing, all from the words ──
  const tStart = K('c5_02.1').s, t05 = W1('c5_02.2', '2005,'), tBuild = W1('c5_02.2', 'builders'), t17 = W1('c5_02.2', '1.7'), tHomes05 = W1e('c5_02.2', 'homes.');
  const t11 = W1('c5_02.3', '2011,'), tCrash = W1('c5_02.3', 'housing'), tDown = W1('c5_02.3', 'down'), t430 = W1('c5_02.3', '430,000.'), tE11 = K('c5_02.3').e;
  const t25 = W1('c5_02.4', '2025,'), t940 = W1('c5_02.4', '940,000,'), tStill = W1('c5_02.4', 'still'), t45 = W1('c5_02.4', '45%'), tPeak = W1('c5_02.4', 'peak.');
  const tSlow = K('c5_03.1').s, tRatio = W1('c5_03.1', 'ratio.'), t2010s = W1('c5_03.2', '2010s,'), tCompl = W1('c5_03.2', 'completed'), t84 = W1('c5_03.2', '84'), tHundred = W1('c5_03.2', 'hundred');
  const tLowest = W1('c5_03.2', 'lowest'), tWhen = K('c5_03.3').s, tMore = W1('c5_03.3', 'more'), tCompete = W1('c5_03.3', 'compete'), tPush = W1('c5_03.3', 'push'), tE033 = K('c5_03.3').e;
  const tPointer = K('c5_04.1').s, tDemol = W1('c5_04.2', 'demolitions'), tManu = W1('c5_04.2', 'manufactured'), tNone = W1('c5_04.2', 'none');
  const T0 = 657.5, T1 = 720;

  // a builder's rhythm: 2005 fast and even; 2011 slowing to a stop; 2025 steady
  const st05 = k => tBuild + .02 + 2.45 * Math.pow(k / 170, .92);
  const st11 = k => tCrash + .55 + 1.45 * Math.pow(k / 42, 1.9);
  const st25f = k => t25 + .75 + 1.7 * (k / 93);
  const sk = k => t11 + .3 + 1.25 * (k / 170);
  const tg = k => t2010s + .45 + 1.8 * (k / 99);
  const stR = i => tCompl + .05 + 1.5 * (i / 83);
  const ringAt = k => tHundred + .1 + .03 * bareList.indexOf(k);
  const moveAt = k => tCompete - .15 + .07 * bareList.indexOf(k);   // one household after another (was .025: done in a blink, then a held frame)
  const upAt = k => tPush + .05 + .085 * destSet.indexOf(k);       // the arrows rise across "push prices and rents up"
  const tFin = W1('c5_03.3', 'finished');
  const washDA = k => tFin - .05 + .2 * Math.floor((k % 10) / 2) + 1.0 * (Math.floor(k / 10) / 9);
  const washAt = (i, k) => tStill - .05 + .22 * i + .85 * (lotOf(k).s1 / LS);
  const pop = (t, tk, d = .09) => t < tk ? 0 : t < tk + d ? 1.18 - .18 * ((t - tk) / d) : 1;
  const grow = (t, tk, d = .16) => ease(ramp(t, tk, tk + d));
  for (let k = 0; k < 171; k += 3) SFX.push({ t: st05(k), kind: 'stamp', gain: .3 });
  for (let k = 0; k < 43; k++) SFX.push({ t: st11(k), kind: 'stamp', gain: .55 });
  for (let k = 0; k < 94; k += 2) SFX.push({ t: st25f(k), kind: 'stamp', gain: .4 });
  for (let i = 0; i < 84; i += 2) SFX.push({ t: stR(i), kind: 'stamp', gain: .36 });
  for (let k = 0; k < 171; k += 10) SFX.push({ t: sk(k), kind: 'pen', dur: .1, gain: .6 });
  for (let k = 0; k < 100; k += 5) SFX.push({ t: tg(k), kind: 'paperland', gain: .22 });

  // ── cameras: an aerial reading of the plat. Open on the whole empty sheet; drop to each phase's entrance and follow its
  // stamps away; rise back to the opening view for the comparison; descend into Detail A; slide to the title block ──
  const C = (p, l, fov = 30) => ({ p, l, fov });
  const CM = {
    ov0: C([34.5, 77.5, 24.2], [34.5, 0, -1.0]), ov0b: C([34.2, 76.6, 23.9], [34.4, 0, -1.0]),
    e05: C([-5.5, 10, -8.2], [6.5, 0, -14.2]), r05: C([2, 21, -1.5], [32, 0, -12]),
    e11: C([-5.5, 10, -1.2], [6.5, 0, -7.2]), e11b: C([-4.8, 9.6, -1.5], [7.6, 0, -7.2]), d11: C([22, 9, -.6], [36, 0, -7.4]),
    e25: C([-5.5, 10, 5.8], [6.5, 0, -.2]), r25: C([-2, 20, 9.5], [24, 0, -.3]), r25b: C([-1.4, 19.6, 9.3], [24.4, 0, -.3]),
    ov1: C([34.5, 76, 23.7], [34.5, 0, -1.0]), ov1b: C([47.0, 60.0, 18.0], [47.0, 0, -1.5]),
    da0: C([16.5, 33.2, 23.9], [16.5, 0, 13.1]), da1: C([15.9, 31.0, 23.2], [16.0, 0, 13.2]),
    ds: C([24.7, 19.5, 23.4], [24.7, 0, 17.0]), dsb: C([24.9, 19.0, 23.1], [24.8, 0, 17.0]),
    dl: C([15.3, 31.8, 23.6], [15.4, 0, 13.3]), dl2: C([15.1, 31.3, 23.4], [15.2, 0, 13.3]), dlb: C([13.6, 24.4, 22.3], [13.6, 0, 14.4]),
    tb0: C([56.5, 33, 27.3], [56.5, 0, 14.0]), tb1: C([55.9, 32.4, 27.1], [55.9, 0, 14.1]) };   // 7C review: the end of the push keeps a margin left of the notes (note 3 touched the frame edge)
  const SEG = [
    [T0 - 1, 'ov0', t05 - .1, 'ov0b'], [t05 - .1, 'ov0b', tBuild, 'e05'], [tBuild, 'e05', tHomes05 - .1, 'r05'], [tHomes05 - .1, 'r05', t11 + .1, 'e11'],
    [t11 + .1, 'e11', tCrash + 1.6, 'e11b'], [tCrash + 1.6, 'e11b', tE11 + .2, 'd11'], [tE11 + .2, 'd11', t25 + .6, 'e25'], [t25 + .6, 'e25', t940 + .2, 'r25'],
    [t940 + .2, 'r25', tStill - .05, 'r25b'], [tStill - .05, 'r25b', t45 + .8, 'ov1'], [t45 + .8, 'ov1', tSlow + .2, 'ov1b'], [tSlow + .2, 'ov1b', tRatio - .1, 'da0'],
    [tRatio - .1, 'da0', tLowest - .3, 'da1'], [tLowest - .3, 'da1', tLowest + 1.0, 'ds'], [tLowest + 1.0, 'ds', tWhen - .3, 'dsb'],
    [tWhen - .3, 'dsb', tWhen + 1.3, 'dl'], [tWhen + 1.3, 'dl', tCompete + .5, 'dl2'], [tCompete + .5, 'dl2', tE033, 'dlb'], [tE033, 'dlb', tPointer + .45, 'tb0'], [tPointer + .45, 'tb0', T1 + .5, 'tb1'] ];
  const toKey = (t, c) => ({ t, p: V(...c.p), l: V(...c.l), fov: c.fov });
  const cams = SEG.map(([a, A0, b, B0]) => ({ a, b, f: camPath([toKey(a, CM[A0]), toKey(b, CM[B0])]) }));
  const camAt = t => { let c = cams[0]; for (const k of cams) if (t >= k.a) c = k; return dbgCam(c.f(clamp(t, c.a, c.b))); };

  // ── the Census release stamps: each figure's first printing, held 1.6 s as a card over the plat ──
  await PH.load(['doc_2005', 'doc_2011', 'doc_2025']);
  const PHC = document.getElementById('ph'), X = PHC.getContext('2d'), CS = PHC.width / 1920;
  const DOCS = [
    { n: 'doc_2005', crop: [250, 2700, 2000, 3100], box: [1573, 2950, 1700, 2988], a: t17 + .9, badge: 'Document · Census Bureau · released Jan. 19, 2006',
      cap: 'New Residential Construction, December 2005 · 1 unit, 2005: 1,714.3 thousand', sub: 'first estimate · revised series 1,715.8 thousand' },
    { n: 'doc_2011', crop: [250, 2750, 2050, 3150], box: [1612, 3000, 1707, 3038], a: t430 + .5, badge: 'Document · Census Bureau · released Jan. 19, 2012',
      cap: 'New Residential Construction, December 2011 · 1 unit, 2011: 428.6 thousand', sub: 'first estimate · revised series 430.6 thousand' },
    { n: 'doc_2025', crop: [230, 2600, 1900, 2990], box: [1318, 2882, 1500, 2933], a: t940 + .55, badge: 'Document · Census Bureau · released Feb. 18, 2026',
      cap: 'New Residential Construction, December 2025 · 1 unit, 2025: 943.0 thousand', sub: 'first estimate · revised series 939.7 thousand' } ];
  DOCS.forEach(D => D.b = D.a + 1.6);
  const CARDX = 1060, CARDY = 160, CARDW = 780;
  const docAt = t => DOCS.find(D => t >= D.a - .05 && t < D.b + .4);
  function drawDoc(D, t) { const a = vis(t, D.a, D.b - .3), im = PH.img(D.n); if (a <= .001) { PH.hide(); return; }
    PHC.style.opacity = 1; X.setTransform(1, 0, 0, 1, 0, 0); X.clearRect(0, 0, PHC.width, PHC.height);
    const [cx0, cy0, cx1, cy1] = D.crop, cw = cx1 - cx0, ch = cy1 - cy0, Wc = CARDW * CS, Hc = Wc * ch / cw, x = CARDX * CS, y = (CARDY + 14 * (1 - ease(a))) * CS, pad = 14 * CS;
    X.globalAlpha = a; X.shadowColor = 'rgba(0,0,0,.45)'; X.shadowBlur = 36 * CS; X.shadowOffsetY = 12 * CS; X.fillStyle = '#f4f1ea'; X.fillRect(x - pad, y - pad, Wc + 2 * pad, Hc + 2 * pad);
    X.shadowColor = 'transparent'; X.filter = 'sepia(.12) contrast(1.05)'; X.drawImage(im, cx0, cy0, cw, ch, x, y, Wc, Hc); X.filter = 'none';
    const k = ease(ramp(t, D.a + .25, D.a + .7)), s = Wc / cw, [bx0, by0, bx1, by1] = D.box;
    if (k > .001) { X.globalCompositeOperation = 'multiply'; X.fillStyle = 'rgba(255,206,80,.8)'; X.beginPath(); X.roundRect(x + (bx0 - cx0 - 14) * s, y + (by0 - cy0 - 9) * s, (bx1 - bx0 + 28) * s * k, (by1 - by0 + 18) * s, 4 * CS); X.fill(); X.globalCompositeOperation = 'source-over'; }
    X.globalAlpha = 1; }
  const docOv = (D, t) => { const a = vis(t, D.a, D.b - .3); if (a <= .001) return ''; const [cx0, cy0, cx1, cy1] = D.crop, Hc = CARDW * (cy1 - cy0) / (cx1 - cx0);
    return `<div style="position:absolute;left:${CARDX - 14}px;top:${CARDY + Hc + 14 + 14 * (1 - ease(a))}px;width:${CARDW + 28}px;box-sizing:border-box;opacity:${a.toFixed(3)};background:rgba(20,24,34,.86);color:#f2eee6;border-radius:0 0 8px 8px;padding:10px 16px 12px">
      <div style="font:700 22px/1.25 Inter;color:#c9d6ee">${D.badge}</div><div style="font:700 25px/1.3 Inter;margin-top:2px">${D.cap}</div><div style="font:500 22px/1.3 Inter;color:#cfc8bb">${D.sub}</div></div>`; };

  // ── figures in the series' type ──
  const fig = (x, y, a, bigT, unit, line2, col = INK) => a <= .001 ? '' : `<div style="position:absolute;left:${x}px;top:${y + 10 * (1 - a)}px;opacity:${a.toFixed(3)}">
    <div class="fig" style="position:static;font-size:104px;color:${col};text-shadow:0 2px 18px rgba(250,246,238,1),0 0 6px rgba(250,246,238,.9)">${bigT}${unit ? `<span style="font:600 44px Fraunces;color:#1d2430;margin-left:14px">${unit}</span>` : ''}</div>
    <div style="${CARD};position:static;display:inline-block;margin-top:8px;font:700 40px/1.25 Inter">${line2}</div></div>`;

  const shot = {
    id: 'plat', t0: T0 - 1, t1: 1e9, world: w,
    frame(t) {
      const cam = camAt(t);
      setInst(FP[0], k => pop(t, st05(k))); setInst(FP[1], k => k < 43 ? pop(t, st11(k)) : 0); setInst(FP[2], k => k < 94 ? pop(t, st25f(k)) : 0);
      const nB = [171, 43, 94]; WASHM.forEach((im, i) => setInst(im, k => k < nB[i] ? grow(t, washAt(i, k), .14) : 0));
      setInst(MK, k => pop(t, sk(k), .12) * (k < 43 ? 1 - ramp(t, st11(k) - .02, st11(k) + .06) : 1));
      // Detail A
      DAL.material.opacity = ease(ramp(t, tSlow + .4, tSlow + 1.6)); DAL.visible = DAL.material.opacity > .002;
      { const k = ease(ramp(t, tRatio - .05, t2010s + .05)); daRowP.constant = lerp(9.7, 24.8, k); DALOT.visible = k > .001; }
      setInst(WASHA, k => bare.has(k) ? 0 : grow(t, washDA(k), .14));
      STM.forEach((m, i) => { const k = ease(ramp(t, tStart - .05 + .35 * i, tStart + .95 + .35 * i)); m.userData.clip.constant = lerp(-.3, LS + 1.2, k); m.visible = k > .001; });
      setWrite(daHead, 18.3, 31.1, ramp(t, tSlow + 1.2, tRatio + .3));
      setInst(FPA, k => bare.has(k) ? 0 : pop(t, stR(bi[k])));
      setInst(DOT, k => pop(t, tg(k), .1), k => { if (!bare.has(k) || t < moveAt(k)) return PD[k]; const u = ease3(ramp(t, moveAt(k), moveAt(k) + .85)), D = PV(dest[k]);
        return { x: lerp(PD[k].x, D.x, u), z: lerp(PD[k].z, D.z, u) }; });
      setInst(RING, k => bare.has(k) ? pop(t, ringAt(k), .14) * (1 - .999 * ramp(t, moveAt(k) + .55, moveAt(k) + .95)) : 0, k => { if (!bare.has(k) || t < moveAt(k)) return PD[k]; const u = ease3(ramp(t, moveAt(k), moveAt(k) + .85)), D = PV(dest[k]); return { x: lerp(PD[k].x, D.x, u), z: lerp(PD[k].z, D.z, u) }; });
      { const P = UP.userData.P; for (let k = 0; k < 100; k++) { const g = destSet.includes(k) ? ease(ramp(t, upAt(k), upAt(k) + .6)) : 0;   // grows from its base
        _m4.compose(V(P[k].x, UP.userData.y, P[k].z + .27 * (1 - g)), _q.set(0, 0, 0, 1), V(g ? 1 : 1e-4, 1, Math.max(1e-4, g))); UP.setMatrixAt(k, _m4); } UP.instanceMatrix.needsUpdate = true; }
      setWrite(SCHM, SCH.x, SCH.x + SCH.w, ramp(t, tLowest - .05, tLowest + 1.3));
      setWrite(schRing, RX - 1.25, RX + 1.25, ramp(t, tLowest + 1.35, tLowest + 1.85));
      { const f = 1 - ease(ramp(t, tWhen + .9, tWhen + 1.7)); SCHM.material.opacity = f; schRing.material.opacity = f; if (f < .001) SCHM.visible = schRing.visible = false; }   // 7C review: the schedule fades before the push onto the lots crops it at the frame edge
      // red pencil on the phases
      dimP.constant = lerp(s25 - .2, LS + .2, ease(ramp(t, t45 - .1, t45 + .6))); DIM.visible = t > t45 - .1;
      setWrite(dimTxt, DTX[0] - 1, DTX[1] + 1, ramp(t, t45 + .25, t45 + 1.0));
      pkP.constant = -lerp(zA + .2, zB - .2, ease(ramp(t, tPeak - .2, tPeak + .3))); PK.visible = t > tPeak - .2;
      pkRing.visible = t > tPeak + .15; pkRing.scale.setScalar(Math.max(1e-3, pop(t, tPeak + .15, .14)));
      counts.forEach((m, i) => { const a = [vis(t, tHomes05 - .5), vis(t, tDown + .25), vis(t, t940 + .3)][i]; m.material.opacity = a; m.visible = a > .002; });
      setWrite(NOTES[0], TBX, TBX + TBW, ramp(t, tPointer + .25, tPointer + 1.3)); setWrite(NOTES[1], TBX, TBX + TBW * .62, ramp(t, tDemol - .15, tDemol + .55));
      setWrite(NOTES[2], TBX, TBX + TBW * .82, ramp(t, tManu - .15, tManu + .7)); setWrite(NOTES[3], TBX, TBX + TBW * .86, ramp(t, tNone - .1, tNone + 1.4));
      const D = docAt(t); if (D) drawDoc(D, t); else PH.hide();
      pool.target.position.copy(cam.l); pool.position.copy(cam.l).add(V(-14, 46, 18));
      return { cam, dof: { focus: cam.p.distanceTo(cam.l), aperture: .00025 }, exposure: 1.0, shadow: false };
    },
    ov(t) {
      const ratioPart = t >= tSlow + .3, ilA = vis(t, tCompete - .2, tE033 - .1);
      let h = badges(ilA > .5 ? ['M', 'IL'] : ['M'], vis(t, T0 + .3))
        + credit(ratioPart ? 'Census Bureau: New Residential Construction (completions); CPS Table HH-1 (households)' : 'Census Bureau: New Residential Construction, single-family starts (first estimates)', t < tSlow + .3 ? vis(t, T0 + .6, tSlow) : vis(t, tSlow + .5));
      // the plat's key, top left
      const k1 = vis(t, tStart + .2, tSlow - .2);
      if (k1 > .001) h += `<div style="${CARD};left:72px;top:${122 + 8 * (1 - k1)}px;opacity:${k1.toFixed(3)};display:flex;align-items:center;gap:14px;padding:10px 20px 10px 16px;font:700 40px/1.2 Inter">${FOOT_SVG(INK, 46)}<span>1 lot = 10,000 single-family homes started</span></div>`;
      const k2 = vis(t, t2010s + .2, tPush - .7), k2r = vis(t, tHundred);   // 7C review: leaves before the close push, where it would cover the top rows
      if (k2 > .001) h += `<div style="${CARD};left:72px;top:${122 + 56 * ilA + 8 * (1 - k2)}px;opacity:${k2.toFixed(3)};padding:8px 22px 10px 16px;font:700 40px/1.4 Inter">
        <div>${DOT_SVG(40)} households added: 100</div><div style="opacity:${vis(t, tCompl).toFixed(3)}">${FOOT_SVG(INK, 42)}&nbsp; homes completed: 84</div>
        <div style="opacity:${k2r.toFixed(3)}">${RING_SVG(42)} no new home to match: 16</div></div>`;   // 7C review: phone size; the title is on the sheet and the 84 card
      const D = docAt(t); if (D) h += docOv(D, t);
      // the year's figure, low left, as its stamps run
      h += fig(96, 690, vis(t, t17 - .05, t11 - .4), 'about 1.7', 'million', '2005 single-family starts · 171 lots');
      h += fig(96, 690, vis(t, t430 - .1, t25 - .4), 'about 430,000', '', `2011 · <span style="color:${RED}">down three-quarters</span> · 43 lots`);
      h += fig(96, 690, vis(t, t940 - .1, tSlow - .2), 'about 940,000', '', `2025 · 94 lots<span style="opacity:${vis(t, t45).toFixed(3)}"> · <span style="color:${RED}">still 45% below the peak</span></span>`);
      // the 2010s figure, pinned to the paper beside the lots
      const P84 = proj(w, V(SCH.x + .2, 0, 9.9)), r84 = vis(t, t84 - .05, tLowest - .55), ill = vis(t, tMore - .1, tE033 - .25);
      if (r84 > .001) h += `<div style="position:absolute;left:${P84.x.toFixed(1)}px;top:${(P84.y + 8 * (1 - r84)).toFixed(1)}px;opacity:${r84.toFixed(3)}">
        <div class="fig" style="position:static;font-size:116px;color:#8a2a20;text-shadow:0 2px 18px rgba(250,246,238,1)">84<span style="font:600 42px Fraunces;color:#1d2430;margin-left:14px">homes completed</span></div>
        <div style="${CARD};position:static;display:inline-block;margin-top:6px;font:700 40px/1.25 Inter">per 100 households added · 2010s</div></div>`;
      if (ill > .001) h += `<div style="${CARD};right:72px;top:${(300 + 8 * (1 - ill)).toFixed(1)}px;opacity:${ill.toFixed(3)};width:640px;box-sizing:border-box">
        <div style="font:800 42px/1.2 Inter;color:#7a241c">more buyers and renters for each home</div>
        <div style="font:600 40px/1.25 Inter;margin-top:4px;opacity:${vis(t, tPush - .1).toFixed(3)}">which can push prices and rents up · illustration</div></div>`;
      return h;
    },
  };
  window.SFX = SFX;
  SFX.push({ t: T0, kind: 'room', world: 'desk81', until: T1, gain: .45 });
  for (const [a, b] of [[t05 - .1, tBuild], [tHomes05 - .1, t11 + .1], [tE11 + .2, t25 + .6], [tStill - .05, t45 + .8], [tSlow + .2, tRatio - .1], [tE033, tPointer + .45]])
    SFX.push({ t: a, kind: 'whoosh', dur: b - a, gain: .22 });
  SFX.push({ t: tStill + .1, kind: 'pen', dur: 1.2, gain: .7 }, { t: t45 - .1, kind: 'pen', dur: .7, gain: 1 }, { t: tPeak - .2, kind: 'pen', dur: .5, gain: .9 });
  SFX.push({ t: tSlow + 1.2, kind: 'pen', dur: 1.1, gain: .8 }, { t: tLowest - .05, kind: 'pen', dur: 1.3, gain: .8 }, { t: tLowest + 1.35, kind: 'pen', dur: .5, gain: .9 });
  for (const k of bareList) SFX.push({ t: ringAt(k), kind: 'pen', dur: .08, gain: .45 });
  SFX.push({ t: tCompete - .15, kind: 'paper', dur: 1.9, gain: .35 });
  [0, 1, 2].forEach(i => SFX.push({ t: tStart - .05 + .35 * i, kind: 'pen', dur: 1.0, gain: .45 }));
  SFX.push({ t: tRatio - .05, kind: 'pen', dur: 1.9, gain: .6 }, { t: tFin - .05, kind: 'pen', dur: 1.8, gain: .4 }, { t: t45 + .8, kind: 'whoosh', dur: tSlow - t45 - .6, gain: .14 });
  for (let j = 0; j < destSet.length; j += 3) SFX.push({ t: upAt(destSet[j]), kind: 'pen', dur: .08, gain: .5 });
  [[tPointer + .25, 1.05], [tDemol - .15, .7], [tManu - .15, .85], [tNone - .1, 1.5]].forEach(([a, d]) => SFX.push({ t: a, kind: 'pen', dur: d, gain: .9 }));
  DOCS.forEach(D => SFX.push({ t: D.a, kind: 'paper', dur: .35, gain: .6 }, { t: D.a + .25, kind: 'marker', dur: .45, gain: .7 }));
  return { shots: [shot] };
}
