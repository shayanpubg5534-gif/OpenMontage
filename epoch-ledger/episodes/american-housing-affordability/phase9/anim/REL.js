// Act 2 · Sequence G "The price of money" (220.57 to 274.62 s): the relief. Twenty years (1970 to 1990) cast at true
// annual values: the mortgage rate as a dark steel profile (FHFA MIRS Table 10, contract rate), inflation as an amber
// glass profile standing behind it (BLS CPI-U, annual average change). Late sun rakes across it from a gallery window.
// Two authentic photographs (Library of Congress, U.S. News & World Report collection) are full-frame inserts.
import { THREE, world, postChain, camPath, wfind, K, badges, credit, vis, proj, sm, ramp, clamp, lerp, V, ease, out3, settle, breathe } from '../../phase7/anim/rt.js';
import { windowSun } from '../../phase6b/keyframes/lib.js';
import { font, textGeo, ctex, speckle, mottle, concreteTex, steel, mesh, box, card, lockup, fig, small, csv, photoWorld, lerpCrop, photoLabel } from './a2lib.js';

const YS = .8, KP = .085, Y0 = .45;                  // metres per year, metres per percentage point, plinth top
const xOf = y => (y - 1980) * YS;
const ARCH = '/projects/american-housing-affordability/phase9/arch/';

export default async function build() {
  await font();
  const mirs = Object.fromEntries((await csv('fhfa_mirs_table10_annual.csv')).map(r => [r.year, r.contract_rate_pct]));
  const cpiA = Object.fromEntries((await csv('bls_annual_values.csv')).filter(r => r.series_id === 'CUUR0000SA0').map(r => [r.year, r.value]));
  const infl = y => (cpiA[y] / cpiA[y - 1] - 1) * 100;
  const YRS = []; for (let y = 1970; y <= 1990; y++) YRS.push(y);

  // ── the gallery ──────────────────────────────────────────────────────────────────────────────────────────────────
  const w = await world({ fov: 32, exposure: 1.0, envIntensity: .55 });
  const S = w.scene; S.background = new THREE.Color('#2b2824');
  const fl = concreteTex({ base: '#9d968c', seed: 11, rep: [6, 3] });
  const floor = mesh(new THREE.PlaneGeometry(60, 30), new THREE.MeshStandardMaterial({ map: fl.map, bumpMap: fl.bump, bumpScale: .4, roughness: .48, metalness: 0 }), 0, 0, 0, S);
  floor.rotation.x = -Math.PI / 2; floor.castShadow = false;
  const pl = ctex(1024, 1024, (x, W, H) => { x.fillStyle = '#cdc3b3'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 300, amp: .07, seed: 4 }); speckle(x, W, H, { n: 60000, amp: 10, size: 1.5, seed: 5 }); }, { rep: [8, 2] });
  const back = mesh(new THREE.PlaneGeometry(60, 9), new THREE.MeshStandardMaterial({ map: pl, roughness: .92 }), 0, 4.5, -7.5, S); back.castShadow = false;
  // baseboard line on the back wall (scale cue)
  box(60, .12, .03, new THREE.MeshStandardMaterial({ color: '#8b8377', roughness: .7 }), 0, .06, -7.48, S);

  // ── plinth: pale cast stone, years cut into its front edge ────────────────────────────────────────────────────
  const stone = concreteTex({ base: '#d8d0c2', seed: 21, rep: [10, 1] });
  const plMat = new THREE.MeshStandardMaterial({ map: stone.map, bumpMap: stone.bump, bumpScale: .5, roughness: .86 });
  const PL = 21 * YS + .8; box(PL, Y0, 1.9, plMat, 0, Y0 / 2, -.42, S);
  const front = .53, backZ = -1.37;                                   // plinth front face z
  for (const y of YRS) {
    const big = y % 5 === 0;
    const t = ctex(420, 140, (x, W, H) => { x.clearRect(0, 0, W, H); x.font = `${big ? 700 : 600} 86px Inter`; x.textAlign = 'center'; x.textBaseline = 'middle';
      x.fillStyle = 'rgba(255,255,255,.55)'; x.fillText(String(y), W / 2 + 1.5, H / 2 + 2); x.fillStyle = 'rgba(70,62,52,.92)'; x.fillText(String(y), W / 2, H / 2); });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(.6, .2), new THREE.MeshStandardMaterial({ map: t, transparent: true, roughness: .9, depthWrite: false }));
    m.position.set(xOf(y), .24, front + .002); S.add(m);
    const mb = m.clone(); mb.position.set(xOf(y), .24, backZ - .002); mb.rotation.y = Math.PI; S.add(mb);
    // a small cut tick above each year
    box(.012, .05, .004, new THREE.MeshStandardMaterial({ color: '#6d6458', roughness: .8 }), xOf(y), .4, front + .002, S);
  }

  // ── the two profiles ───────────────────────────────────────────────────────────────────────────────────────────
  const stepShape = vals => { const s = new THREE.Shape(); s.moveTo(xOf(1970) - YS / 2, 0);
    YRS.forEach((y, i) => { const h = vals(y) * KP; s.lineTo(xOf(y) - YS / 2, h); s.lineTo(xOf(y) + YS / 2, h); }); s.lineTo(xOf(1990) + YS / 2, 0); s.lineTo(xOf(1970) - YS / 2, 0); return s; };
  const stTex = ctex(1024, 512, (x, W, H) => { x.fillStyle = '#7a7a7a'; x.fillRect(0, 0, W, H); for (let i = 0; i < 900; i++) { x.fillStyle = `rgba(${Math.random() > .5 ? 255 : 0},${Math.random() > .5 ? 255 : 0},${Math.random() > .5 ? 255 : 0},.0)`; }
    const r = Math.random; speckle(x, W, H, { n: 50000, amp: 30, size: 1.2, seed: 8 }); for (let k = 0; k < 300; k++) { x.strokeStyle = `rgba(255,255,255,${.03 + (k % 7) * .006})`; x.lineWidth = 1; const yy = (k * 37) % H; x.beginPath(); x.moveTo(0, yy); x.lineTo(W, yy + 3); x.stroke(); } }, { srgb: false, rep: [6, 2] });
  const stMap = ctex(512, 512, (x, W, H) => { x.fillStyle = '#62666d'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 60, amp: .035, seed: 31, rmin: .2, rmax: .5 });
    for (let k = 0; k < 160; k++) { x.strokeStyle = `rgba(${k % 2 ? '255,255,255' : '0,0,0'},${.02 + (k % 5) * .006})`; x.lineWidth = 1 + (k % 3); const yy = (k * 53) % H; x.beginPath(); x.moveTo(0, yy); x.lineTo(W, yy + (k % 7) - 3); x.stroke(); }
    speckle(x, W, H, { n: 12000, amp: 14, size: 1.2, seed: 32 }); }, { rep: [1, 1] });
  stMap.wrapS = stMap.wrapT = THREE.RepeatWrapping;
  const stM = steel({ color: '#ffffff', map: stMap, roughness: .52, roughnessMap: stTex, metalness: .5 });
  const rateG = new THREE.ExtrudeGeometry(stepShape(y => mirs[y]), { depth: .16, bevelEnabled: true, bevelThickness: .006, bevelSize: .005, bevelSegments: 2, curveSegments: 1 });
  const rate = mesh(rateG, stM, 0, Y0, 0, S);
  const glassM = new THREE.MeshPhysicalMaterial({ color: '#f6c47a', transmission: .86, roughness: .1, thickness: .12, ior: 1.5, attenuationColor: '#d88a2a', attenuationDistance: .45, metalness: 0, specularIntensity: .18, emissive: '#5a2a00', emissiveIntensity: .25 });
  const inflG = new THREE.ExtrudeGeometry(stepShape(infl), { depth: .12, bevelEnabled: true, bevelThickness: .005, bevelSize: .004, bevelSegments: 2, curveSegments: 1 });
  const glass = mesh(inflG, glassM, 0, Y0, -.87, S); glass.castShadow = false;
  // a faint amber "light" on the plinth behind the glass (the sun through it), so the glass reads as coloured light
  const glow = ctex(512, 64, (x, W, H) => { const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(255,170,70,.0)'); g.addColorStop(.5, 'rgba(255,170,70,.55)'); g.addColorStop(1, 'rgba(255,170,70,0)'); x.fillStyle = g; x.fillRect(0, 0, W, H); });
  const glowM = new THREE.Mesh(new THREE.PlaneGeometry(PL - .8, .5), new THREE.MeshBasicMaterial({ map: glow, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .28 }));
  glowM.rotation.x = -Math.PI / 2; glowM.position.set(.6, Y0 + .002, -1.12); glowM.userData.noAO = true; S.add(glowM);

  // cast numerals standing on their steps
  const numM = steel({ color: '#6a6e75', roughness: .34, metalness: .62 });
  const n81 = mesh(textGeo('14.1%', { size: .15, depth: .055, bevel: .006 }), numM, 0, 0, 0, S);
  const n82 = mesh(textGeo('14.5%', { size: .15, depth: .055, bevel: .006 }), numM, 0, 0, 0, S);
  const placeNum = (m, y) => { m.geometry.computeBoundingBox(); const b = m.geometry.boundingBox; m.position.set(xOf(y) - (b.max.x - b.min.x) / 2, Y0 + mirs[y] * KP + .004, .06); };
  placeNum(n81, 1981); placeNum(n82, 1982);

  // brass label plate at the foot of 1981 and 1982 (appears on "averages")
  const brassM = new THREE.MeshStandardMaterial({ color: '#a8854d', metalness: 1, roughness: .3 });
  const plateT = ctex(1400, 360, (x, W, H) => { x.fillStyle = '#9a7a46'; x.fillRect(0, 0, W, H); speckle(x, W, H, { n: 30000, amp: 14, size: 1.3, seed: 3 });
    x.strokeStyle = 'rgba(48,34,14,.5)'; x.lineWidth = 4; x.strokeRect(22, 22, W - 44, H - 44);
    x.font = '600 100px Inter'; x.textAlign = 'center'; x.textBaseline = 'middle';
    [['averages mix fixed', 128], ['and adjustable loans', 240]].forEach(([s, y]) => { x.fillStyle = 'rgba(255,236,190,.55)'; x.fillText(s, W / 2 + 2, y + 3); x.fillStyle = 'rgba(48,34,14,.94)'; x.fillText(s, W / 2, y); }); });
  const plate = new THREE.Group(); S.add(plate);
  const pm = mesh(new THREE.BoxGeometry(1.4, .36, .014), [brassM, brassM, brassM, brassM, new THREE.MeshStandardMaterial({ map: plateT, metalness: .95, roughness: .32 }), brassM], 0, .18, 0, plate);
  plate.position.set(xOf(1981.5), Y0 + .002, .5); plate.rotation.x = -1.05;

  // the 10% line: a fine brass rod between the profiles, with its value cut at the left end
  const rodLen = PL - .4;
  const rod = mesh(new THREE.CylinderGeometry(.0065, .0065, 1, 10), brassM, 0, Y0 + 10 * KP, -.37, S); rod.rotation.z = Math.PI / 2;
  const tag10 = mesh(textGeo('10%', { size: .07, depth: .012, bevel: .002 }), brassM, xOf(1970) - .55, Y0 + 10 * KP - .035, -.37, S);
  // October 1979: a brass blade dropped into the plinth, with its legend on a plate at the foot
  const xOct = xOf(1979) - YS / 2 + YS * .75;
  const blade = mesh(new THREE.BoxGeometry(.014, 1.9, .05), new THREE.MeshStandardMaterial({ color: '#c9a35f', metalness: 1, roughness: .22 }), xOct, Y0 + .95, .4, S);
  // the Federal Reserve's own words (press release, October 6, 1979), typeset; the scan is not shown (see ASSETS_ACT2.md, A2-D3)
  const legT = ctex(1600, 380, (x, W, H) => { x.fillStyle = '#9a7a46'; x.fillRect(0, 0, W, H); speckle(x, W, H, { n: 40000, amp: 14, size: 1.3, seed: 9 });
    x.strokeStyle = 'rgba(48,34,14,.5)'; x.lineWidth = 4; x.strokeRect(22, 22, W - 44, H - 44);
    const L = [['October 6, 1979', '800 92px Fraunces', 40], ['“A change in the method used', 'italic 600 66px Inter', 152], ['to conduct monetary policy”', 'italic 600 66px Inter', 226], ['Federal Reserve press release', '500 44px Inter', 312]];
    x.textAlign = 'left'; x.textBaseline = 'top';
    L.forEach(([s, f, y]) => { x.font = f; x.fillStyle = 'rgba(255,236,190,.5)'; x.fillText(s, 62, y + 3); x.fillStyle = 'rgba(48,34,14,.94)'; x.fillText(s, 60, y); }); });
  const leg = new THREE.Group(); S.add(leg);
  mesh(new THREE.BoxGeometry(1.6, .38, .014), [brassM, brassM, brassM, brassM, new THREE.MeshStandardMaterial({ map: legT, metalness: .95, roughness: .32 }), brassM], 0, .19, 0, leg);
  leg.position.set(xOct - .95, Y0 + .002, .52); leg.rotation.x = -1.05;
  // the lag: a dimension line cut into the plinth top between the profiles, 1983 to 1986
  // a dark bronze dimension bracket standing on the back strip of the plinth, read from behind (the rear elevation)
  const lagM = new THREE.MeshStandardMaterial({ color: '#2e2820', metalness: .6, roughness: .45 });
  const LZ = -1.17, LY = Y0 + .22;
  const lagLine = mesh(new THREE.BoxGeometry(1, .012, .012), lagM, 0, LY, LZ, S);
  const lagA = box(.012, .2, .012, lagM, xOf(1983), Y0 + .1, LZ, S), lagB = box(.012, .2, .012, lagM, xOf(1986), Y0 + .1, LZ, S);
  const lagTxt = mesh(textGeo('the lag', { size: .1, depth: .012, bevel: .002, align: 'center' }), lagM, xOf(1984.5), Y0 + .06, LZ, S); lagTxt.rotation.y = Math.PI;

  // ── light: late sun through a tall window at the left, a cool fill from the room ─────────────────────────────────
  const sunDir = [.86, -.30, -.40];
  const sun = windowSun(S, { dir: sunDir, color: '#ffc98c', intensity: 3.6, aim: [.5, .9, -.6], dist: 13, cols: 7, rows: 2, pw: 2.3, ph: 2.6, bar: .16, span: 16, map: 4096 });
  S.add(new THREE.HemisphereLight('#b9c3d2', '#6b5a46', .42));
  const fill = new THREE.DirectionalLight('#aebbd0', .35); fill.position.set(6, 5, 8); S.add(fill);
  postChain(w, { ao: .9, aoRadius: .5, aoScale: 1, bloom: .08, radius: .45, threshold: .95, vignette: .3, grain: .03, dof: { focus: 4, aperture: .0004, maxblur: .004 }, split: ['#2b3240', '#ffd7a0', .045] });

  // ── animation state ────────────────────────────────────────────────────────────────────────────────────────────
  const T = { avg: wfind('c2_02.1', 'averages'), behind: wfind('c2_03.1', 'behind'), ten: wfind('c2_03.2', '10%'), cons: wfind('c2_03.2', 'consumer'),
    oct: wfind('c2_03.3', 'october'), paul: wfind('c2_03.3', 'paul'), bring: wfind('c2_03.3', 'bringing'), three: wfind('c2_04.1', '3%'), slowly: wfind('c2_04.1', 'slowly'),
    ten2: wfind('c2_04.1', '10%'), y1986: wfind('c2_04.1', '1986'), n82: wfind('c2_02.1', 'fourteen'), y81: wfind('c2_02.1', '1981') };
  const setState = t => {
    const a = settle(t, T.avg - .1, .7); plate.position.y = Y0 + .002 + (1 - a) * .3; plate.visible = t > T.avg - .1;
    const r = clamp((t - T.ten) / .9); rod.scale.y = Math.max(.001, rodLen * out3(r)); rod.position.x = xOf(1970) - YS / 2 - .2 + rodLen * out3(r) / 2; rod.visible = tag10.visible = r > 0;
    const b = settle(t, T.oct - .05, .55); blade.position.y = Y0 + .95 + (1 - b) * 2.4; blade.visible = t > T.oct - .4;
    const lg = settle(t, T.oct + .5, .7); leg.position.y = Y0 + .002 + (1 - lg) * .3; leg.visible = t > T.oct + .5;
    const lag = clamp((t - T.slowly) / 1.2); const L = (xOf(1986) - xOf(1983)) * out3(lag); lagLine.scale.x = Math.max(.001, L); lagLine.position.x = xOf(1983) + L / 2;
    lagLine.visible = lagA.visible = lag > 0; lagB.visible = lag > .98; lagTxt.visible = lag > .5;
    n82.visible = t > T.n82 - .2; n82.position.y = Y0 + mirs[1982] * KP + .004 + (1 - settle(t, T.n82 - .2, .5)) * .25;
  };
  const sunAt = t => { const k = sm(t, 255, 274); sun.intensity = lerp(3.4, 2.5, k); sun.color.set(new THREE.Color('#ffc98c').lerp(new THREE.Color('#ffb070'), k)); };

  // cameras (narration seconds)
  const g1 = camPath([{ t: 220.57, p: [xOf(1981) + .30, Y0 + 1.32, .95], l: [xOf(1981) - .02, Y0 + 1.27, .06], fov: 26 }, { t: 223.7, p: [xOf(1981) + .38, Y0 + 1.33, 1.0], l: [xOf(1981) + .02, Y0 + 1.27, .06], fov: 26 }]);
  const g2 = camPath([{ t: 223.7, p: [xOf(1981) + .38, Y0 + 1.33, 1.0], l: [xOf(1981) + .02, Y0 + 1.27, .06], fov: 26 },
    { t: 230.0, p: [xOf(1982.9), Y0 + 1.75, 2.6], l: [xOf(1980.9), Y0 + 1.05, -.2], fov: 32 },
    { t: 239.0, p: [xOf(1981.0), 1.3, 6.4], l: [xOf(1980.9), Y0 + .53, -.2], fov: 30 }]);
  // the walk-round: past the 1990 end to the back, where the sun comes through the amber profile
  const g3 = camPath([{ t: 239.21, p: [xOf(1981.0), 1.3, 6.4], l: [xOf(1980.9), Y0 + .53, -.2], fov: 30 },
    { t: 242.3, p: [xOf(1990.2), 2.2, 2.2], l: [xOf(1982.4), Y0 + .85, -.45], fov: 34 },
    { t: 246.3, p: [xOf(1983.5), 1.75, -3.7], l: [xOf(1980.0), Y0 + .9, -.6], fov: 34 }]);
  // the blade drops; the camera follows it down to the plate at its foot, which carries the Federal Reserve's words
  const legC = [xOct - .95, Y0 + .0965, .355];
  const g4 = camPath([{ t: 251.4, p: [xOct - 1.6, 1.75, 2.7], l: [xOct + .55, Y0 + .7, -.3], fov: 34 }, { t: 252.7, p: [xOct - 1.5, 1.72, 2.6], l: [xOct + .3, Y0 + .6, -.2], fov: 34 },
    { t: 256.27, p: [legC[0] - .23, legC[1] + 1.43, legC[2] + 1.80], l: legC, fov: 30 }]);
  // insert: the plate set down at the foot of 1981 and 1982, the steel steps rising behind it
  const avC = [xOf(1981.5), Y0 + .092, .344];
  const g2b = camPath([{ t: 235.3, p: [avC[0] + .35, avC[1] + 1.27, avC[2] + 1.89], l: [avC[0], avC[1] + .05, avC[2]], fov: 30 }, { t: 239.21, p: [avC[0] + .32, avC[1] + 1.16, avC[2] + 1.72], l: [avC[0], avC[1] + .05, avC[2]], fov: 30 }]);
  // the lag: along the back, low, from 1983 to 1986, between the low amber steps and the tall steel behind them
  const g5 = camPath([{ t: 260.51, p: [xOf(1983.5), 1.75, -3.7], l: [xOf(1980.6), Y0 + .8, -.6], fov: 34 },
    { t: 265.2, p: [xOf(1981.9), Y0 + .8, -2.3], l: [xOf(1984.6), Y0 + .32, -.45], fov: 42 },
    { t: 267.6, p: [xOf(1982.3), Y0 + .79, -2.29], l: [xOf(1985.0), Y0 + .32, -.45], fov: 42 }], { out: false });
  // the lag from above: inflation's low amber steps in front, the steel steps behind still above 10% until 1986
  const g5b = camPath([{ t: 267.6, p: [xOf(1984.25), Y0 + .58, -6.4], l: [xOf(1984.25), Y0 + .56, -.5], fov: 20 },
    { t: 274.62, p: [xOf(1984.6), Y0 + .58, -6.1], l: [xOf(1984.6), Y0 + .56, -.5], fov: 20 }]);

  const CR = 'FHFA Monthly Interest Rate Survey, Table 10 (contract rate, conventional purchase loans) · BLS CPI-U, annual average change';
  const relOv = (t, extra = '') => badges(['M'], vis(t, 220.8, null)) + credit(CR, vis(t, 221.0, null) * .95) + extra;
  const at = (t, p, html, t0, t1, o = {}) => { const q = proj(w, p); return card(html, q.x + (o.dx || 0), q.y + (o.dy || 0), { a: vis(t, t0, t1), anchor: o.anchor || 'lb', size: o.size || 40, dark: o.dark }); };

  // the cast numerals read correctly from the front only: they fade as the camera passes behind the relief (solid for z ≥ .9,
  // so the g1 close-up at z .95 sees them opaque; gone for z ≤ .1)
  numM.transparent = true;
  const shotRel = (id, t0, t1, path) => ({ id, t0, t1, world: w, frame(t) { setState(t); sunAt(t); const c = path(t); const d = c.p.distanceTo(c.l);
    numM.opacity = clamp((c.p.z - .1) / .8); numM.depthWrite = numM.opacity > .99; n81.visible = n82.visible = numM.opacity > .002;
    return { cam: c, dof: { focus: d, aperture: .00022, maxblur: .0025 }, shadow: true }; }, ov: null });

  // ── archival inserts ───────────────────────────────────────────────────────────────────────────────────────────
  const shop = await photoWorld(ARCH + '98247_full.jpg', 3589, 5296);
  const volk = await photoWorld(ARCH + '87454_full.jpg', 3658, 5340);
  const shopA = { cx: 1790, cy: 1350, w: 3300 }, shopB = { cx: 1830, cy: 3560, w: 3240 };
  const volkA = { cx: 1860, cy: 1790, w: 3300 }, volkB = { cx: 1880, cy: 1760, w: 2980 };

  const shots = [
    { ...shotRel('g1', 220.567, 223.7, g1), ov: t => relOv(t) },
    { ...shotRel('g2', 223.7, 235.3, g2), ov: t => relOv(t) },
    { ...shotRel('g2b', 235.3, 239.21, g2b), ov: t => relOv(t) },
    { ...shotRel('g3', 239.21, 246.3, g3), ov: t => relOv(t, lockup(`consumer prices rose more than ${fig('10%', 56)} a year · 1979 to 1981`, 960, 170, { a: vis(t, T.cons, 246.0), anchor: 'ct', size: 42 })) },
    { id: 'g3b', t0: 246.3, t1: 251.4, world: shop, frame(t) { return { cam: shop.crop(lerpCrop(shopA, shopB, ease(ramp(t, 246.3, 251.4)))), shadow: false }; },
      ov: t => photoLabel({ date: 'May 29, 1980', what: 'shoppers in check-out lines at a food store', tag: 'illustrative', by: 'Photo: Warren K. Leffler · Library of Congress, Prints & Photographs Division,<br>U.S. News & World Report Magazine Collection, LC-U9-39328-24A/25' }, vis(t, 246.45, null)).replace('max-width:820px', 'max-width:1180px') },
    { ...shotRel('g4', 251.4, 256.27, g4), ov: t => relOv(t) },
    { id: 'g4b', t0: 256.27, t1: 260.51, world: volk, frame(t) { return { cam: volk.crop(lerpCrop(volkA, volkB, ease(ramp(t, 256.27, 260.51)))), shadow: false }; },
      ov: t => photoLabel({ date: 'February 16, 1983', what: 'Paul Volcker, chairman of the Federal Reserve, testifying before the Senate<br>Committee on Banking, Housing, and Urban Affairs, Washington, D.C.', by: 'Photo: Chick Harrity · Library of Congress, Prints & Photographs Division,<br>U.S. News & World Report Magazine Collection, LC-U9-41297-29' }, vis(t, 256.35, null)).replace('max-width:820px', 'max-width:1180px') },
    { ...shotRel('g5', 260.51, 267.6, g5), ov: t => relOv(t,
      at(t, [xOf(1983), Y0 + infl(1983) * KP + .06, -.87], `inflation ${fig('≈ 3%', 50)} · 1983`, T.three, null, { anchor: 'cb', dy: -10 })) },
    { ...shotRel('g5b', 267.6, 274.62, g5b), ov: t => relOv(t,
      at(t, [xOf(1983.35), Y0 + infl(1983) * KP + .03, -.87], `inflation ${fig('≈ 3%', 44)} · 1983`, 267.6, null, { anchor: 'cb', dy: -8, size: 34 }) +
      at(t, [xOf(1986), Y0 + mirs[1986] * KP + .08, 0], `rates under ${fig('10%', 50)} · 1986`, T.ten2, null, { anchor: 'cb', dy: -10 })) },
  ];
  // sound: the gallery's room tone over the relief, held low under the two photographs; steel and plate events on their words
  window.SFX = [{ t: 220.567, kind: 'room', world: 'hall', until: 246.3, gain: .4 }, { t: T.n82 - .2, kind: 'clack', gain: .14 }, { t: T.avg - .1, kind: 'thud', gain: .22 },
    { t: T.ten, kind: 'slide_far', dur: .9, gain: .3 }, { t: 239.4, kind: 'whoosh', dur: 6.6, gain: .22 },
    { t: 246.3, kind: 'cut_soft', gain: .25 }, { t: 246.3, kind: 'room', world: 'hall', until: 251.4, gain: .18 }, { t: 251.4, kind: 'cut_soft', gain: .22 }, { t: 251.4, kind: 'room', world: 'hall', until: 256.27, gain: .4 },
    { t: T.oct + .45, kind: 'thud', gain: .45 }, { t: T.oct + 1.1, kind: 'clack', gain: .2 },
    { t: 256.27, kind: 'cut_soft', gain: .25 }, { t: 256.27, kind: 'room', world: 'hall', until: 260.51, gain: .18 }, { t: 260.51, kind: 'cut_soft', gain: .22 }, { t: 260.51, kind: 'room', world: 'hall', until: 274.62, gain: .4 },
    { t: T.slowly, kind: 'pen', dur: 1.2, gain: .25 }, { t: 267.6, kind: 'cut_soft', gain: .2 }];
  return { shots };
}
