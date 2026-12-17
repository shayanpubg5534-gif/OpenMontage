// Act 2 · Sequence G "The price of money" (220.57 to 274.62 s): the relief. Twenty years (1970 to 1990) cast at true
// annual values: the mortgage rate as a dark steel profile (FHFA MIRS Table 10, contract rate), inflation as an amber
// glass profile standing behind it (BLS CPI-U, annual average change). Late sun rakes across it from a gallery window.
// Two authentic photographs (Library of Congress, U.S. News & World Report collection) are full-frame inserts.
import { THREE, world, postChain, camPath, wfind, K, badges, credit, vis, proj, sm, ramp, clamp, lerp, V, ease, out3, settle, breathe } from '../../phase7/anim/rt.js';
import { windowSun } from '../../phase6b/keyframes/lib.js';
import { font, textGeo, ctex, speckle, mottle, concreteTex, steel, mesh, box, card, fig, small, csv, photoWorld, lerpCrop, photoLabel } from './a2lib.js';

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
  const plateT = ctex(1400, 240, (x, W, H) => { x.fillStyle = '#9a7a46'; x.fillRect(0, 0, W, H); speckle(x, W, H, { n: 30000, amp: 14, size: 1.3, seed: 3 });
    x.font = '600 74px Inter'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = 'rgba(255,236,190,.55)'; x.fillText('averages mix fixed and adjustable loans', W / 2 + 2, H / 2 + 3); x.fillStyle = 'rgba(48,34,14,.92)'; x.fillText('averages mix fixed and adjustable loans', W / 2, H / 2); });
  const plate = new THREE.Group(); S.add(plate);
  const pm = mesh(new THREE.BoxGeometry(1.4, .24, .014), [brassM, brassM, brassM, brassM, new THREE.MeshStandardMaterial({ map: plateT, metalness: .95, roughness: .32 }), brassM], 0, .12, 0, plate);
  plate.position.set(xOf(1981.5), Y0 + .002, .36); plate.rotation.x = -1.05;

  // the 10% line: a fine brass rod between the profiles, with its value cut at the left end
  const rodLen = PL - .4;
  const rod = mesh(new THREE.CylinderGeometry(.0065, .0065, 1, 10), brassM, 0, Y0 + 10 * KP, -.37, S); rod.rotation.z = Math.PI / 2;
  const tag10 = mesh(textGeo('10%', { size: .07, depth: .012, bevel: .002 }), brassM, xOf(1970) - .55, Y0 + 10 * KP - .035, -.37, S);
  // October 1979: a brass blade dropped into the plinth, with its legend on a plate at the foot
  const xOct = xOf(1979) - YS / 2 + YS * .75;
  const blade = mesh(new THREE.BoxGeometry(.014, 1.9, .05), new THREE.MeshStandardMaterial({ color: '#c9a35f', metalness: 1, roughness: .22 }), xOct, Y0 + .95, .4, S);
  const legT = ctex(1600, 420, (x, W, H) => { x.fillStyle = '#9a7a46'; x.fillRect(0, 0, W, H); speckle(x, W, H, { n: 40000, amp: 14, size: 1.3, seed: 9 });
    const L = ['October 1979', 'the Federal Reserve changes how it runs monetary policy', 'aim: bring inflation down']; x.textAlign = 'left'; x.textBaseline = 'top';
    L.forEach((s, i) => { x.font = i ? '600 62px Inter' : '800 96px Fraunces'; const y = i ? 170 + (i - 1) * 90 : 40; x.fillStyle = 'rgba(255,236,190,.5)'; x.fillText(s, 62, y + 3); x.fillStyle = 'rgba(48,34,14,.94)'; x.fillText(s, 60, y); }); });
  const leg = new THREE.Group(); S.add(leg);
  mesh(new THREE.BoxGeometry(1.6, .42, .014), [brassM, brassM, brassM, brassM, new THREE.MeshStandardMaterial({ map: legT, metalness: .95, roughness: .32 }), brassM], 0, .21, 0, leg);
  leg.position.set(xOct - .95, Y0 + .002, .36); leg.rotation.x = -1.05;
  // the lag: a dimension line cut into the plinth top between the profiles, 1983 to 1986
  const lagM = new THREE.MeshStandardMaterial({ color: '#4a4136', roughness: .7 });
  const lagLine = mesh(new THREE.BoxGeometry(1, .004, .014), lagM, 0, Y0 + .001, -.37, S);
  const lagA = box(.014, .006, .16, lagM, xOf(1983), Y0 + .002, -.37, S), lagB = box(.014, .006, .16, lagM, xOf(1986), Y0 + .002, -.37, S);
  const lagTxt = mesh(textGeo('the lag', { size: .075, depth: .004, bevel: 0, align: 'center' }), lagM, xOf(1984.5), Y0 + .002, -.5, S); lagTxt.rotation.x = -Math.PI / 2; lagTxt.rotation.z = Math.PI;

  // ── light: late sun through a tall window at the left, a cool fill from the room ─────────────────────────────────
  const sunDir = [.86, -.30, -.40];
  const sun = windowSun(S, { dir: sunDir, color: '#ffc98c', intensity: 3.6, aim: [.5, .9, -.6], dist: 13, cols: 7, rows: 2, pw: 2.3, ph: 2.6, bar: .16, span: 16, map: 4096 });
  S.add(new THREE.HemisphereLight('#b9c3d2', '#6b5a46', .42));
  const fill = new THREE.DirectionalLight('#aebbd0', .35); fill.position.set(6, 5, 8); S.add(fill);
  postChain(w, { ao: .9, aoRadius: .5, aoScale: 1, bloom: .18, radius: .5, threshold: .9, vignette: .3, grain: .03, dof: { focus: 4, aperture: .0004, maxblur: .004 }, split: ['#2b3240', '#ffd7a0', .045] });

  // ── animation state ────────────────────────────────────────────────────────────────────────────────────────────
  const T = { avg: wfind('c2_02.1', 'averages'), behind: wfind('c2_03.1', 'behind'), ten: wfind('c2_03.2', '10%'), cons: wfind('c2_03.2', 'consumer'),
    oct: wfind('c2_03.3', 'october'), paul: wfind('c2_03.3', 'paul'), bring: wfind('c2_03.3', 'bringing'), three: wfind('c2_04.1', '3%'), slowly: wfind('c2_04.1', 'slowly'),
    ten2: wfind('c2_04.1', '10%'), y1986: wfind('c2_04.1', '1986'), n82: wfind('c2_02.1', 'fourteen'), y81: wfind('c2_02.1', '1981') };
  const setState = t => {
    const a = settle(t, T.avg - .1, .7); plate.scale.setScalar(Math.max(.001, a)); plate.visible = a > .01;
    const r = clamp((t - T.ten) / .9); rod.scale.y = Math.max(.001, rodLen * out3(r)); rod.position.x = xOf(1970) - YS / 2 - .2 + rodLen * out3(r) / 2; rod.visible = tag10.visible = r > 0;
    const b = settle(t, T.oct - .05, .55); blade.position.y = Y0 + .95 + (1 - b) * 2.4; blade.visible = t > T.oct - .4;
    const lg = settle(t, T.oct + .5, .7); leg.scale.setScalar(Math.max(.001, lg)); leg.visible = lg > .01;
    const lag = clamp((t - T.slowly) / 1.2); const L = (xOf(1986) - xOf(1983)) * out3(lag); lagLine.scale.x = Math.max(.001, L); lagLine.position.x = xOf(1983) + L / 2;
    lagLine.visible = lagA.visible = lag > 0; lagB.visible = lag > .98; lagTxt.visible = lag > .5; lagTxt.material.opacity = 1;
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
  const g4 = camPath([{ t: 251.4, p: [xOct - 1.6, 1.75, 2.7], l: [xOct + .55, Y0 + .7, -.3], fov: 34 }, { t: 256.3, p: [xOct - 1.35, 1.7, 2.45], l: [xOct + .55, Y0 + .7, -.3], fov: 34 }]);
  // the lag: along the back, low, from 1983 to 1986, between the low amber steps and the tall steel behind them
  const g5 = camPath([{ t: 260.51, p: [xOf(1983.5), 1.75, -3.7], l: [xOf(1980.6), Y0 + .8, -.6], fov: 34 },
    { t: 265.2, p: [xOf(1981.9), Y0 + .8, -2.3], l: [xOf(1984.6), Y0 + .32, -.45], fov: 42 },
    { t: 274.62, p: [xOf(1983.5), Y0 + .76, -2.25], l: [xOf(1986.6), Y0 + .32, -.45], fov: 42 }]);

  const CR = 'FHFA Monthly Interest Rate Survey, Table 10 (contract rate, conventional purchase loans) · BLS CPI-U, annual average change';
  const relOv = (t, extra = '') => badges(['M'], vis(t, 220.8, null)) + credit(CR, vis(t, 221.0, null) * .95) + extra;
  const at = (t, p, html, t0, t1, o = {}) => { const q = proj(w, p); return card(html, q.x + (o.dx || 0), q.y + (o.dy || 0), { a: vis(t, t0, t1), anchor: o.anchor || 'lb', size: o.size || 40, dark: o.dark }); };

  // the cast numerals read correctly from the front only: they fade as the camera passes behind the relief
  numM.transparent = true;
  const shotRel = (id, t0, t1, path) => ({ id, t0, t1, world: w, frame(t) { setState(t); sunAt(t); const c = path(t); const d = c.p.distanceTo(c.l);
    numM.opacity = clamp((c.p.z - .2) / 1.2); numM.depthWrite = numM.opacity > .99; n81.visible = n82.visible = numM.opacity > .002;
    return { cam: c, dof: { focus: d, aperture: .00022, maxblur: .0025 }, shadow: true }; }, ov: null });

  // ── archival inserts ───────────────────────────────────────────────────────────────────────────────────────────
  const shop = await photoWorld(ARCH + '98247_full.jpg', 3589, 5296);
  const volk = await photoWorld(ARCH + '87454_full.jpg', 3658, 5340);
  const shopA = { cx: 1790, cy: 1350, w: 3300 }, shopB = { cx: 1830, cy: 3560, w: 3240 };
  const volkA = { cx: 1860, cy: 1790, w: 3300 }, volkB = { cx: 1880, cy: 1760, w: 2980 };

  const shots = [
    { ...shotRel('g1', 220.567, 223.7, g1), ov: t => relOv(t) },
    { ...shotRel('g2', 223.7, 239.21, g2), ov: t => relOv(t, card(`averages mix fixed and adjustable loans`, 960, 150, { a: vis(t, T.avg, 241.2), anchor: 'ct', size: 40 })) },
    { ...shotRel('g3', 239.21, 246.3, g3), ov: t => relOv(t, card(`consumer prices rose more than ${fig('10%', 52)} a year · 1979 to 1981`, 960, 150, { a: vis(t, T.cons, 246.0), anchor: 'ct', size: 40 })) },
    { id: 'g3b', t0: 246.3, t1: 251.4, world: shop, frame(t) { return { cam: shop.crop(lerpCrop(shopA, shopB, ease(ramp(t, 246.3, 251.4)))), shadow: false }; },
      ov: t => photoLabel({ date: 'May 29, 1980', what: 'shoppers at a discount food store', tag: 'illustrative', by: 'Photo: Warren K. Leffler · U.S. News & World Report Collection, Library of Congress' }, vis(t, 246.45, null)) },
    { ...shotRel('g4', 251.4, 256.27, g4), ov: t => relOv(t, card(`${fig('October 1979', 52)}<br>${small('Federal Reserve · Paul Volcker', 34, .9)}`, 960, 140, { a: vis(t, T.oct, null), anchor: 'ct' })) },
    { id: 'g4b', t0: 256.27, t1: 260.51, world: volk, frame(t) { return { cam: volk.crop(lerpCrop(volkA, volkB, ease(ramp(t, 256.27, 260.51)))), shadow: false }; },
      ov: t => photoLabel({ date: 'February 16, 1983', what: 'Paul Volcker, chairman of the Federal Reserve, testifying to the Senate Banking Committee', by: 'Photo: Chick Harrity · U.S. News & World Report Collection, Library of Congress' }, vis(t, 256.35, null)) },
    { ...shotRel('g5', 260.51, 274.62, g5), ov: t => relOv(t,
      at(t, [xOf(1983), Y0 + infl(1983) * KP + .06, -.87], `inflation ${fig('≈ 3%', 50)} · 1983`, T.three, null, { anchor: 'cb', dy: -10 }) +
      at(t, [xOf(1986), Y0 + mirs[1986] * KP + .08, 0], `rates under ${fig('10%', 50)} · 1986`, T.ten2, null, { anchor: 'cb', dy: -10 }) +
      card(`the lag`, 960, 860, { a: vis(t, T.slowly + .6, null), anchor: 'cb', size: 44, weight: 700 })) },
  ];
  return { shots };
}
