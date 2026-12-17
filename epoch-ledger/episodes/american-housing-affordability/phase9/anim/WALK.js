// Act 2 · Sequences J "Two walls" (340.40 to 386.94 s) and K "The window" (386.94 to 471.59 s): a front walk at dusk and
// at night. Two board-formed concrete walls stand across the walk, each carrying its figure in raised bronze numerals:
// nearest the street the entry wall (the clock: years to save a 20% down payment at 10% of household income), nearer
// the door the payment wall (principal and interest as a share of median household income; 20% down, 30-year loan).
// Each wall is drawn to its own scale: full height = its own highest value 1970 to 2025 (research model, model_2b).
// The house is an original illustration (no real address). The low retaining wall at the sidewalk carries the walls'
// 2019 to 2025 heights as two inlaid traces (K5).
import { THREE, world, postChain, camPath, wfind, badges, credit, vis, proj, sm, ramp, clamp, lerp, V, ease, ease3, out3, settle, breathe } from '../../phase7/anim/rt.js';
import { font, textGeo, ctex, speckle, mottle, concreteTex, bronze, mesh, box, card, fig, small, csv, skyDome, rng } from './a2lib.js';

const YARD = .45, WMAX = 2.6, ZE = 2.4, ZP = -1.8, WW = 3.0, WT = .26, ZH = -7.4;

export default async function build() {
  await font();
  const rows = await csv('model_2b_household_series_1967_2025.csv');
  const D = Object.fromEntries(rows.map(r => [r.year, r]));
  const CLK = y => D[y].years_save_20pct_at_10pct, SHR = y => D[y].pi_share_hh_pct;
  const span = rows.filter(r => r.year >= 1970);
  const CMAX = Math.max(...span.map(r => r.years_save_20pct_at_10pct)), SMAX = Math.max(...span.map(r => r.pi_share_hh_pct));
  const hE = v => WMAX * v / CMAX, hP = v => WMAX * v / SMAX;

  const w = await world({ fov: 36, exposure: 1.0, envIntensity: .12 });
  const S = w.scene;
  const sky = skyDome(S, [[0, '#18233c'], [.38, '#33456a'], [.49, '#b97a58'], [.52, '#3a3230'], [1, '#141210']]);
  const skyN = skyDome(S, [[0, '#04060d'], [.4, '#0c1424'], [.5, '#1c2436'], [.53, '#141414'], [1, '#0a0a0a']], 178); skyN.visible = false;
  S.fog = new THREE.FogExp2('#2a3046', .018);

  // ── ground: street, curb, sidewalk, retaining wall, raised yard, the walk ──────────────────────────────────────
  const asphalt = concreteTex({ base: '#3a3a3c', seed: 2, rep: [10, 3] });
  const st = mesh(new THREE.PlaneGeometry(60, 14), new THREE.MeshStandardMaterial({ map: asphalt.map, bumpMap: asphalt.bump, bumpScale: .6, roughness: .9 }), 0, -.12, 14.2, S); st.rotation.x = -Math.PI / 2; st.castShadow = false;
  const conc = concreteTex({ base: '#a19c94', seed: 6, rep: [12, 1] });
  const concM = new THREE.MeshStandardMaterial({ map: conc.map, bumpMap: conc.bump, bumpScale: .5, roughness: .88 });
  box(60, .16, .18, concM, 0, -.04, 7.12, S);                                              // curb
  box(60, .08, 1.45, concM, 0, -.04, 6.3, S);                                               // sidewalk
  for (let x = -30; x < 30; x += 1.5) box(.012, .005, 1.45, new THREE.MeshStandardMaterial({ color: '#5a5650', roughness: .9 }), x, .002, 6.3, S);
  // retaining wall (two runs, the walk passes between them) and its face texture with the K5 chart engraving
  const rw = concreteTex({ base: '#9b968d', seed: 9, boards: 3, rep: [6, 1] });
  const rwM = new THREE.MeshStandardMaterial({ map: rw.map, bumpMap: rw.bump, bumpScale: .5, roughness: .9 });
  box(8.25, .62, .26, rwM, -4.88, .31, 5.45, S); const rwR = box(8.25, .62, .26, rwM, 4.88, .31, 5.45, S);
  // the raised yard (lawn) and the walk
  const grass = ctex(1024, 1024, (x, W, H) => { x.fillStyle = '#232b1b'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 160, amp: .10, seed: 3, rmin: .05, rmax: .2 }); const r = rng(4);
    for (let i = 0; i < 160000; i++) { const g = 40 + r() * 46; x.fillStyle = `rgba(${g * .7 | 0},${g | 0},${g * .45 | 0},${.35 + r() * .4})`; x.fillRect(r() * W, r() * H, 1.4, 1.4 + r() * 1.6); } }, { rep: [22, 12] });
  const yard = mesh(new THREE.PlaneGeometry(60, 13.2), new THREE.MeshStandardMaterial({ map: grass, roughness: .95 }), 0, YARD, -1.2, S); yard.rotation.x = -Math.PI / 2; yard.castShadow = false;
  // steps up from the sidewalk and the walk slabs
  for (let i = 0; i < 3; i++) box(1.51, .15 * (i + 1), .32, concM, 0, .075 * (i + 1), 5.42 - i * .3, S);
  const slabs = []; for (let z = 4.6; z > ZH + .9; z -= 1.22) { const s = box(1.2, .06, 1.18, concM, 0, YARD + .03, z, S); slabs.push(s); }
  // stamped slabs: one near the street (J: the era), one between the walls (K: the year)
  const stampTex = (txt, bump) => ctex(512, 512, (x, W, H) => { x.fillStyle = bump ? '#808080' : '#a6a199'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 80, amp: .06, seed: 12 });
    speckle(x, W, H, { n: 9000, amp: bump ? 26 : 14, size: 1.5, seed: 13 }); x.font = '800 150px Fraunces'; x.textAlign = 'center'; x.textBaseline = 'middle';
    if (bump) { x.fillStyle = '#2a2a2a'; x.fillText(txt, W / 2, H / 2); } else { x.fillStyle = 'rgba(255,255,255,.18)'; x.fillText(txt, W / 2 + 3, H / 2 + 4); x.fillStyle = 'rgba(52,48,44,.55)'; x.fillText(txt, W / 2, H / 2); }
    x.strokeStyle = bump ? '#505050' : 'rgba(60,56,50,.5)'; x.lineWidth = 6; x.strokeRect(36, 36, W - 72, H - 72); });
  const stamps = {}; for (const y of ['1981', '2025', '2019', '2020', '2021', '2022', '2023', '2024']) stamps[y] = { map: stampTex(y, false), bump: stampTex(y, true) };
  const stampM = new THREE.MeshStandardMaterial({ map: stamps['1981'].map, bumpMap: stamps['1981'].bump, bumpScale: 1.2, roughness: .85 });
  const stampA = mesh(new THREE.PlaneGeometry(1.16, 1.14), stampM, 0, YARD + .061, 3.38, S); stampA.rotation.x = -Math.PI / 2; stampA.castShadow = false;
  const setStamp = (m, y) => { if (m.userData.y === y) return; m.userData.y = y; m.map = stamps[y].map; m.bumpMap = stamps[y].bump; m.needsUpdate = true; };

  // ── the two walls ──────────────────────────────────────────────────────────────────────────────────────────────
  const wc = concreteTex({ base: '#8c8881', seed: 31, boards: 14, ties: true, w: 1024, h: 1024, lineK: .45 });
  const wallM = new THREE.MeshStandardMaterial({ map: wc.map, bumpMap: wc.bump, bumpScale: .8, roughness: .92 });
  const capM = new THREE.MeshStandardMaterial({ color: '#b3aea5', roughness: .85, bumpMap: wc.bump, bumpScale: .3 });
  const brz = bronze({ color: '#9a7038', roughness: .38 });
  const mkWall = (z, label) => { const g = new THREE.Group(); S.add(g); g.position.set(0, 0, z);
    mesh(new THREE.BoxGeometry(WW, WMAX + .6, WT), wallM, 0, -(WMAX + .6) / 2, 0, g);                    // top of the wall at g.y
    mesh(new THREE.BoxGeometry(WW + .04, .04, WT + .04), capM, 0, -.02, 0, g);
    const num = new THREE.Mesh(new THREE.BufferGeometry(), brz); num.castShadow = true; g.add(num);
    const unit = mesh(textGeo(label, { size: .075, depth: .012, bevel: .002 }), brz, 0, 0, 0, g);
    return { g, num, unit, txt: null }; };
  const E = mkWall(ZE, 'YEARS OF SAVING'), P = mkWall(ZP, 'SHARE OF INCOME');
  const setNum = (Wl, txt) => { if (Wl.txt === txt) return; Wl.txt = txt; Wl.num.geometry.dispose(); Wl.num.geometry = textGeo(txt, { size: .42, depth: .035, bevel: .006 });
    Wl.num.position.set(-WW / 2 + .26, -.2 - .42, WT / 2 + .001); Wl.unit.position.set(-WW / 2 + .27, -.2 - .42 - .16, WT / 2 + .001); };
  const setWall = (Wl, h) => { Wl.g.position.y = YARD + Math.max(.001, h); };
  // ghost outline (J: the clock's 2025 height above the 1981 entry wall), drawn as chalk on the air
  const chalkM = new THREE.MeshBasicMaterial({ color: '#efe9dc', transparent: true, opacity: .85, fog: false });
  const ghost = new THREE.Group(); S.add(ghost); ghost.position.set(0, 0, ZE + WT / 2 + .02);
  const gl = (w2, h2, x, y) => mesh(new THREE.BoxGeometry(w2, h2, .004), chalkM, x, y, 0, ghost, false);
  const gTop = gl(WW, .014, 0, 0), gL = gl(.014, 1, -WW / 2, 0), gR = gl(.014, 1, WW / 2, 0);

  // ── the house: 1981 (a one-storey ranch) and 2025 (a taller house on the same lot); original illustration ─────────
  const siding = (base, lines, vert) => ctex(512, 512, (x, W, H) => { x.fillStyle = base; x.fillRect(0, 0, W, H); for (let i = 0; i < lines; i++) { x.fillStyle = 'rgba(0,0,0,.28)'; if (vert) x.fillRect(i * W / lines, 0, 4, H); else x.fillRect(0, i * H / lines, W, 3); } speckle(x, W, H, { n: 5000, amp: 8, size: 1.3, seed: 2 }); }, { rep: [6, 2] });
  const winT = {}; const winM = c => { if (!winT[c]) winT[c] = ctex(256, 256, (x, W, H) => { const g = x.createRadialGradient(W * .58, H * .32, 4, W * .5, H * .5, W * .8);
    g.addColorStop(0, '#ffffff'); g.addColorStop(.35, c); g.addColorStop(1, '#3a2410'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    x.fillStyle = 'rgba(70,40,20,.55)'; x.fillRect(0, 0, W * .16, H); x.fillRect(W * .84, 0, W * .16, H); x.fillStyle = 'rgba(40,24,12,.35)'; x.fillRect(0, H * .82, W, H * .18);
    x.fillStyle = '#1e140c'; x.fillRect(W / 2 - 4, 0, 8, H); x.fillRect(0, H / 2 - 4, W, 8); });
    return new THREE.MeshStandardMaterial({ color: '#000', emissive: '#ffffff', emissiveMap: winT[c], emissiveIntensity: .95, roughness: .3 }); };
  const mkHouse = (o) => { const g = new THREE.Group(); S.add(g);
    box(o.w, o.h, 6, new THREE.MeshStandardMaterial({ map: siding(o.col, o.lines, o.vert), roughness: .85 }), 0, YARD + .35 + o.h / 2, ZH - 3, g);
    // roof (a gable prism)
    const sh = new THREE.Shape(); sh.moveTo(-o.w / 2 - .4, 0); sh.lineTo(0, o.rh); sh.lineTo(o.w / 2 + .4, 0); sh.lineTo(-o.w / 2 - .4, 0);
    const roof = mesh(new THREE.ExtrudeGeometry(sh, { depth: 6.6, bevelEnabled: false }), new THREE.MeshStandardMaterial({ color: o.roof, roughness: .9 }), 0, YARD + .35 + o.h, ZH - 6.3, g);
    if (o.side) { roof.rotation.y = Math.PI / 2; roof.position.set(-3.3, YARD + .35 + o.h, ZH - 3); roof.scale.set(1, 1, 1); }
    // porch slab and steps
    box(3.2, .35, 1.4, concM, 0, YARD + .175, ZH + .7, g);
    // door, porch light, windows
    box(1.05, 2.1, .08, new THREE.MeshStandardMaterial({ color: o.door, roughness: .5 }), 0, YARD + .35 + 1.05, ZH + .02, g);
    box(1.22, 2.22, .05, new THREE.MeshStandardMaterial({ color: o.trim, roughness: .6 }), 0, YARD + .35 + 1.1, ZH + .005, g);
    for (const wd of o.wins) { box(wd[2] + .12, wd[3] + .12, .06, new THREE.MeshStandardMaterial({ color: o.frame, roughness: .6 }), wd[0], YARD + .35 + wd[1], ZH + .01, g);
      box(wd[2], wd[3], .05, winM(o.win), wd[0], YARD + .35 + wd[1], ZH + .03, g).castShadow = false; }
    const bulb = mesh(new THREE.SphereGeometry(.07, 16, 12), new THREE.MeshStandardMaterial({ color: '#000', emissive: o.porch, emissiveIntensity: 6 }), .82, YARD + .35 + 2.25, ZH + .14, g); bulb.castShadow = false;
    const L = new THREE.PointLight(o.porch, 5.5, 9, 1.8); L.position.set(.82, YARD + .35 + 2.2, ZH + .45); g.add(L);
    return g; };
  const H81 = mkHouse({ w: 13, h: 2.7, rh: 1.3, col: '#6b655a', lines: 22, roof: '#2c2a29', door: '#5a3a24', trim: '#d8d0c0', frame: '#d8d0c0', win: '#ffb35c', porch: '#ffb060',
    wins: [[-3.6, 1.35, 2.6, 1.25], [3.4, 1.4, 1.3, 1.0], [5.2, 1.4, 1.0, 1.0]] });
  const H25 = mkHouse({ w: 10.5, h: 5.6, rh: 2.9, col: '#555a61', lines: 26, vert: true, roof: '#1c1d20', door: '#1e2226', trim: '#202326', frame: '#15171a', win: '#ffd9a6', porch: '#e9efff',
    wins: [[-2.9, 1.45, 1.6, 1.9], [2.9, 1.45, 1.6, 1.9], [-2.9, 4.1, 1.3, 1.3], [0, 4.1, 1.3, 1.3], [2.9, 4.1, 1.3, 1.3]] });
  H25.visible = false;
  // the streetlight
  const pole = new THREE.Group(); pole.position.set(-6.4, 0, 6.85); S.add(pole);
  mesh(new THREE.CylinderGeometry(.08, .11, 6.8, 12), new THREE.MeshStandardMaterial({ color: '#3a3c40', roughness: .6, metalness: .4 }), 0, 3.4, 0, pole);
  mesh(new THREE.BoxGeometry(1.3, .08, .1), new THREE.MeshStandardMaterial({ color: '#3a3c40', roughness: .6 }), .6, 6.75, 0, pole);
  const head = mesh(new THREE.BoxGeometry(.55, .1, .28), new THREE.MeshStandardMaterial({ color: '#000', emissive: '#ffa04a', emissiveIntensity: 4 }), 1.2, 6.68, 0, pole); head.castShadow = false;
  const sl = new THREE.SpotLight('#ff9d4a', 60, 26, .95, .7, 1.7); sl.position.set(-5.2, 6.6, 6.85); sl.target.position.set(-1.5, 0, 2); sl.castShadow = true; sl.shadow.mapSize.set(2048, 2048); sl.shadow.bias = -.0003; S.add(sl, sl.target);
  const hemi = new THREE.HemisphereLight('#6a7aa0', '#2a241e', .5); S.add(hemi);
  const moon = new THREE.DirectionalLight('#9fb2d8', .35); moon.position.set(8, 12, -6); moon.castShadow = true; moon.shadow.mapSize.set(2048, 2048); Object.assign(moon.shadow.camera, { left: -12, right: 12, top: 12, bottom: -12 }); S.add(moon);

  // ── K5: the walls' 2019 to 2025 heights, inlaid in the retaining wall's face ────────────────────────────────────
  const KX = y => 1.5 + (y - 2019) * 1.05, KB = .06, KS = .5;
  const kE = y => KB + KS * CLK(y) / CMAX, kP = y => KB + KS * SHR(y) / SMAX;
  const tr = (fn, mat) => { const pts = []; for (let y = 2019; y <= 2025; y++) pts.push(V(KX(y), fn(y), 5.585));
    return mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'catmullrom', 0.0), 120, .017, 8, false), mat, 0, 0, 0, S); };
  const trE = tr(kE, new THREE.MeshStandardMaterial({ color: '#f4efe4', emissive: '#6a665e', roughness: .5 })), trP = tr(kP, bronze({ color: '#c88a42', roughness: .28, emissive: '#3a2410' }));
  const yrT = ctex(4096, 300, (x, W, H) => { x.clearRect(0, 0, W, H); x.font = '600 64px Inter'; x.textAlign = 'center'; const px = m => (m - .75) / 8.25 * W;
    for (let y = 2019; y <= 2025; y++) { x.fillStyle = 'rgba(255,255,255,.22)'; x.fillText(String(y), px(KX(y)) + 2, 252); x.fillStyle = 'rgba(40,36,32,.85)'; x.fillText(String(y), px(KX(y)), 250); x.fillRect(px(KX(y)) - 2, 168, 4, 26); } });
  const yrM = mesh(new THREE.PlaneGeometry(8.25, .6), new THREE.MeshStandardMaterial({ map: yrT, transparent: true, roughness: .9, depthWrite: false }), 4.875, .3, 5.582, S); yrM.castShadow = false;
  const dots = []; for (let y = 2019; y <= 2025; y++) { dots.push(mesh(new THREE.SphereGeometry(.028, 14, 10), trE.material, KX(y), kE(y), 5.59, S), mesh(new THREE.SphereGeometry(.03, 14, 10), trP.material, KX(y), kP(y), 5.59, S)); }
  // the current year's marker on each trace (moves with the walls)
  const mk = [mesh(new THREE.SphereGeometry(.045, 16, 12), new THREE.MeshStandardMaterial({ color: '#fff', emissive: '#fff3dc', emissiveIntensity: 1.2 }), 0, 0, 5.6, S, false), mesh(new THREE.SphereGeometry(.05, 16, 12), new THREE.MeshStandardMaterial({ color: '#ffb060', emissive: '#ff9a3c', emissiveIntensity: 1.4 }), 0, 0, 5.6, S, false)];

  postChain(w, { ao: .7, aoRadius: .6, bloom: .3, radius: .5, threshold: .85, vignette: .38, grain: .04, dof: { focus: 8, aperture: .0003, maxblur: .004 }, split: ['#1d2a44', '#ffbf80', .06] });

  // ── state over time ──────────────────────────────────────────────────────────────────────────────────────────
  const T = { y72: wfind('c2_08.1', '7.2'), nine: wfind('c2_08.1', 'nine'), money: wfind('c2_09.1', 'money'), pay: wfind('c2_09.1', 'payment'), y1981: wfind('c2_09.2', '1981'),
    higher: wfind('c2_09.2', 'higher'), lower: wfind('c2_09.2', 'lower'), by: wfind('c2_09.3', 'by'), rev: wfind('c2_09.3', 'reversed'), y2025: wfind('c2_09.3', '2025'), caution: wfind('c2_10.1', 'caution'),
    k_drop: wfind('c3_01.1', 'dropped'), k_20: wfind('c3_01.2', '20'), k_low: wfind('c3_01.2', 'lowest'), k_2021: wfind('c3_01.3', '2021'), k_31: wfind('c3_01.3', '3.1%'), k_49: wfind('c3_02.2', '4.9'),
    k_came: wfind('c3_03.1', 'came'), k_idx: wfind('c3_03.2', 'index'), k_63: wfind('c3_03.3', '6.3%'), k_2022: wfind('c3_05.1', '2022'), k_2023: wfind('c3_05.1', '2023'), k_25: wfind('c3_05.2', '2025') };
  // the year shown by the walls (fractional during moves) and the era of the street
  const yearAt = t => { if (t < 386.94) return t < T.by ? 1981 : lerp(1981, 2025, ease(ramp(t, T.by + .4, T.rev + .3)));
    if (t < T.k_drop) return lerp(2019, 2020, ease(ramp(t, 388.0, T.k_drop)));
    if (t < 456.38) return lerp(2020, 2025, ease(ramp(t, T.k_came, T.k_63 + .6)));
    if (t < T.k_2022) return 2025;
    if (t < T.k_2023) return lerp(2025, 2022, ease(ramp(t, T.k_2022 - .3, T.k_2022 + .9)));
    if (t < T.k_25) return lerp(2022, 2023, ease(ramp(t, T.k_2023 - .3, T.k_2023 + .9)));
    return lerp(2023, 2025, ease(ramp(t, T.k_25 - .3, T.k_25 + 1.2))); };
  const val = (fn, y) => { const a = Math.floor(y), b = Math.min(2025, a + 1), k = y - a; return a === 1981 && y > 1981 && y < 2025 ? lerp(fn(1981), fn(2025), (y - 1981) / 44) : lerp(fn(a), fn(b), k); };
  const fmtE = v => v.toFixed(1), fmtP = v => `${Math.round(v)}%`;
  const state = t => {
    const y = yearAt(t), J = t < 386.94, era = J ? ease(ramp(t, T.by + .4, T.rev + .3)) : 1;
    // walls
    const eUp = J ? settle(t, T.y72 - .5, 1.1) : 1, pUp = J ? settle(t, T.pay - .4, 1.1) : 1;
        const ce = J ? lerp(CLK(1981), CLK(2025), era) : val(CLK, y), cp = J ? lerp(SHR(1981), SHR(2025), era) : val(SHR, y);
    setWall(E, hE(ce) * eUp); setWall(P, hP(cp) * pUp);
    const ny = J ? (era < .5 ? 1981 : 2025) : Math.round(y);
    setNum(E, fmtE(CLK(ny))); setNum(P, ny === 2020 ? '20.5%' : fmtP(SHR(ny)));
    trE.visible = trP.visible = yrM.visible = !J; dots.forEach(d => d.visible = !J);
    E.num.visible = E.unit.visible = !(t >= T.k_49 - .5 && t < T.k_came);           // k2: the unit changes, so the entry wall's own figure dims
    const yk = J ? 2019 : clamp(y, 2019, 2025); mk[0].position.set(KX(yk), val(kE, yk), 5.6); mk[1].position.set(KX(yk), val(kP, yk), 5.6); mk[0].visible = mk[1].visible = !J;
    // the chalk ghost for 2025's clock above the 1981 entry wall
    const gA = J ? vis(t, T.nine, T.money - .5) : 0; ghost.visible = gA > .01; chalkM.opacity = .85 * gA;
    if (ghost.visible) { const top = YARD + hE(CLK(2025)), bot = YARD + hE(CLK(1981)); gTop.position.y = top; gL.scale.y = gR.scale.y = top - bot; gL.position.y = gR.position.y = (top + bot) / 2; }
    // the street's era
    H81.visible = era < .5; H25.visible = era >= .5;
    const night = J ? 0 : 1;
    sky.visible = !night; skyN.visible = !!night;
    const c81 = new THREE.Color('#ff9d4a'), c25 = new THREE.Color('#dfe8ff');
    sl.color.copy(c81).lerp(c25, era); head.material.emissive.copy(sl.color); sl.intensity = night ? 34 : (60 - 22 * era);
    hemi.intensity = night ? .14 : .5; moon.intensity = night ? .22 : .35; S.fog.color.set(night ? '#0c111d' : '#2a3046');
    // K: the porch light of the 2025 house reads warm (the household at the door)
    H25.children.forEach(o => { if (o.isPointLight) o.color.set(J ? '#e9efff' : '#ffc27a'); if (o.geometry && o.geometry.type === 'SphereGeometry') o.material.emissive.set(J ? '#e9efff' : '#ffc27a'); });
    setStamp(stampM, String(ny));
    return { dip: J ? Math.exp(-(((era - .5) / .16) ** 2)) * (era > 0 && era < 1 ? 1 : 0) : 0 };
  };

  // cameras
  const j1 = camPath([{ t: 340.4, p: [.55, YARD + .5, 9.6], l: [0, YARD + 1.3, -3], fov: 38 }, { t: 350.4, p: [.5, YARD + .55, 9.0], l: [0, YARD + 1.2, -3], fov: 38 }]);
  const j2 = camPath([{ t: 350.4, p: [.5, YARD + .55, 9.0], l: [0, YARD + 1.2, -3], fov: 38 }, { t: 357.0, p: [-4.4, 3.6, 10.6], l: [.3, 1.4, -.9], fov: 36 }]);
  const j2b = camPath([{ t: 357.0, p: [-4.4, 3.6, 10.6], l: [.3, 1.4, -.9], fov: 36 }, { t: 366.35, p: [-4.2, 3.55, 10.3], l: [.3, 1.4, -.9], fov: 36 }]);
  const j3 = camPath([{ t: 366.35, p: [-4.2, 3.55, 10.3], l: [.3, 1.4, -.9], fov: 36 }]);
  const j4 = camPath([{ t: 370.4, p: [-1.0, YARD + 1.1, ZP + 2.2], l: [-.2, YARD + .6, ZP], fov: 38 }, { t: 386.94, p: [-.8, YARD + 1.1, ZP + 2.0], l: [-.2, YARD + .6, ZP], fov: 38 }]);
  const k1 = camPath([{ t: 386.94, p: [.45, YARD + 1.5, ZE - .7], l: [0, YARD + .95, ZH], fov: 40 }, { t: 409.4, p: [.35, YARD + 1.5, ZE - 1.25], l: [0, YARD + .95, ZH], fov: 40 }]);
  const k2 = camPath([{ t: 409.4, p: [2.1, YARD + .45, ZE + 3.6], l: [0, YARD + 1.45, ZE - 1], fov: 40 }, { t: 421.9, p: [1.9, YARD + .45, ZE + 3.3], l: [0, YARD + 1.45, ZE - 1], fov: 40 }]);
  const k3 = camPath([{ t: 421.9, p: [5.2, 2.3, 6.4], l: [-.3, 1.3, -.4], fov: 36 }, { t: 441.26, p: [4.6, 2.2, 5.6], l: [-.4, 1.3, -.6], fov: 36 }]);
  const k5 = camPath([{ t: 456.38, p: [10.6, .54, 8.05], l: [4.4, .38, 5.58], fov: 32 }, { t: 471.59, p: [10.2, .52, 7.9], l: [4.2, .38, 5.58], fov: 32 }]);

  const CRJ = 'Model: years to save a 20% down payment at 10% of household income; principal and interest with 20% down, 30-year loan · Census, FHFA';
  const chips = (t, list, t0) => badges(list, vis(t, t0, null), true) + credit(CRJ, vis(t, t0 + .2, null) * .95, true);
  const at = (t, p, html, t0, t1, o = {}) => { const q = proj(w, p); return card(html, q.x + (o.dx || 0), q.y + (o.dy || 0), { a: vis(t, t0, t1), anchor: o.anchor || 'cb', dark: true, size: o.size || 38 }); };
  const shot = (id, t0, t1, path, ov, foc = null) => ({ id, t0, t1, world: w, frame(t) { const st = state(t); const c = path(t); return { cam: c, exposure: 1.0 * (1 - .82 * st.dip), dof: { focus: foc ?? c.p.distanceTo(c.l), aperture: .0003, maxblur: .004 }, shadow: true }; }, ov });
  const wallTop = (Wl, dy = .12) => [-.2, Wl.g.position.y + dy, Wl.g.position.z];

  const wallL = (Wl, txt, t, t0, t1 = null) => { const R = Wl === E, q = proj(w, [(R ? 1 : -1) * (WW / 2 + .06), Wl.g.position.y - .28, Wl.g.position.z]); return card(txt, q.x + (R ? 14 : -14), q.y, { a: vis(t, t0, t1), anchor: R ? 'lc' : 'rc', dark: true, size: 42 }); };
  const scaleNote = (t, t0) => card('each wall drawn to its own scale', 72, 246, { a: vis(t, t0, null), anchor: 'lt', dark: true, size: 36 });
  return { shots: [
    shot('j1', 340.4, 350.4, j1, t => chips(t, ['MD', 'IL'], 340.6) + card(`the clock · ${fig('1981 · 7.2 years', 48)}`, 72, 190, { a: vis(t, T.y72, 350.2), anchor: 'lt', dark: true }) +
      (ghost.visible ? at(t, [0, gTop.position.y + .06, ZE], `${fig('2025 · 9.5 years', 48)}`, T.nine, 350.2) : '')),
    shot('j2', 350.4, 357.0, j2, t => chips(t, ['MD', 'IL'], 340.6) + wallL(E, 'the money to get in', t, T.money) + wallL(P, 'the payment to stay in', t, T.pay)),
    shot('j2b', 357.0, 366.35, j2b, t => chips(t, ['MD', 'IL'], 340.6) + wallL(E, 'the money to get in', t, 0) + wallL(P, 'the payment to stay in', t, 0) +
      card(`${fig('1981', 50)} · payment ${fig('41%', 50)} · entry ${fig('7.2', 50)} yrs<br>${small('each wall drawn to its own scale', 32, .8)}`, 960, 150, { a: vis(t, T.y1981, 366.0), anchor: 'ct', dark: true })),
    shot('j3', 366.35, 370.4, j3, t => chips(t, ['MD', 'IL'], 340.6) + wallL(E, 'the money to get in', t, 0) + wallL(P, 'the payment to stay in', t, 0) +
      card(`${fig('2025', 50)} · payment ${fig('28%', 50)} · entry ${fig('9.5', 50)} yrs<br>${small('each wall drawn to its own scale', 32, .8)}`, 960, 150, { a: vis(t, T.y2025, null), anchor: 'ct', dark: true })),
    shot('j4', 370.4, 386.94, j4, t => chips(t, ['M'], 370.5)),
    shot('k1', 386.94, 409.4, k1, t => chips(t, ['MD', 'IL'], 387.1) + card(`payment share ${fig('≈ 20.5%', 52)} · lowest since 1972`, 960, 150, { a: vis(t, T.k_20, null), anchor: 'ct', dark: true }) +
      card(`${fig('2021', 46)} · rate ${fig('≈ 3.1%', 46)}`, 960, 250, { a: vis(t, T.k_31, null), anchor: 'ct', dark: true })),
    shot('k2', 409.4, 421.9, k2, t => chips(t, ['M'], 409.5) + card(`${fig('2020', 46)} · median new home ${fig('≈ 4.9 years', 46)} of household income`, 960, 150, { a: vis(t, T.k_49, null), anchor: 'ct', dark: true })),
    shot('k3', 421.9, 441.26, k3, t => chips(t, ['M', 'MD'], 422.0) + card(`repeat-sales price index ${fig('+52%', 50)} · 2020 to 2025`, 960, 150, { a: vis(t, T.k_idx, null), anchor: 'ct', dark: true }) +
      card(`rates ${fig('6.3%', 50)}`, 960, 250, { a: vis(t, T.k_63, null), anchor: 'ct', dark: true })),
    shot('k5', 456.38, 471.59, k5, t => chips(t, ['MD', 'IL'], 456.5) +
      at(t, [KX(2022), kE(2022) + .05, 5.6], `${fig('2022', 48)} · clock > 11.5 years`, T.k_2022, null, { size: 42 }) +
      at(t, [KX(2023), kP(2023) - .06, 5.6], `${fig('2023', 48)} · payment share peak`, T.k_2023, null, { anchor: 'ct', size: 42 }) +
      card(`<span style="color:#ece6d8">━</span> entry wall (clock) &nbsp; <span style="color:#c88a42">━</span> payment wall (share)`, 72, 200, { a: vis(t, 456.6, null), anchor: 'lt', dark: true, size: 38 })),
  ] };
}
