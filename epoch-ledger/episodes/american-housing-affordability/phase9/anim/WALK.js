// Act 2 · Sequences J "Two walls" (340.40 to 386.94 s) and K "The window" (386.94 to 471.59 s): a front walk at dusk and
// at night. Two board-formed concrete walls stand across the walk, each carrying its figure in raised bronze numerals and
// its own unit: nearest the street the entry wall (years of saving for a 20% down payment at 10% of household income),
// nearer the door the payment wall (principal and interest as a share of median household income; 20% down, 30-year
// loan). Each wall is drawn to its own scale: full height = its own highest value 1970 to 2025 (research model, model_2b).
// Each wall is lit by its own ground fixtures (a front wash and two grazing uplights). Wall names are cut into the
// faces; chalk marks other years' heights and other measures. Mortgage rates are never bronze and never on a wall: they
// appear on a bronze survey plaque (the series break), as steel rods (J4) and as cool type.
// K4 is an insert: a monthly statement (an illustration, no dollar figures) from a generic curbside mailbox.
// The house is an original illustration (no real address). The low retaining wall at the sidewalk carries the walls'
// 2019 to 2025 heights as two inlaid traces (K5).
import { THREE, world, postChain, camPath, wfind, badges, credit, vis, proj, sm, ramp, clamp, lerp, V, ease, settle } from '../../phase7/anim/rt.js';
import { font, textGeo, ctex, speckle, mottle, concreteTex, bronze, mesh, box, lockup, fig, small, csv, skyDome, rng } from './a2lib.js';

const YARD = .45, WMAX = 2.6, ZE = 2.4, ZP = -1.8, WW = 3.0, WT = .26, ZH = -7.4, ZPQ = .94;
const FACE = WT / 2;
const RATE = '#cfe0ff';
const MARK = '#1d2430';                                   // lumber-crayon marks on the light concrete faces (chalk is for marks on the air)                                   // mortgage rates: cool type, never bronze, never on a wall
const MC = document.createElement('canvas').getContext('2d');
const measure = (f, s, ls = 0) => { MC.font = f; MC.letterSpacing = ls + 'px'; return MC.measureText(s).width; };

export default async function build() {
  await font(); await Promise.all(['800 100px Fraunces', '600 100px Fraunces'].map(f => document.fonts.load(f)));
  const rows = await csv('model_2b_household_series_1967_2025.csv');
  const D = Object.fromEntries(rows.map(r => [r.year, r]));
  const CLK = y => D[y].years_save_20pct_at_10pct, SHR = y => D[y].pi_share_hh_pct, PTI = y => D[y].price_to_hh_income, RT = y => D[y].rate_pct;
  const span = rows.filter(r => r.year >= 1970);
  const CMAX = Math.max(...span.map(r => r.years_save_20pct_at_10pct)), SMAX = Math.max(...span.map(r => r.pi_share_hh_pct));
  const hE = v => WMAX * v / CMAX, hP = v => WMAX * v / SMAX;
  const pmt = r => { const i = r / 1200; return i / (1 - (1 + i) ** -360); };
  const RATIO = pmt(RT(2025)) / pmt(RT(2020));             // same loan, same price: 6.3% vs 3.3% → 1.4133

  const w = await world({ fov: 36, exposure: 1.0, envIntensity: .14 });
  const S = w.scene;
  const sky = skyDome(S, [[0, '#1c2842'], [.38, '#3b4f78'], [.49, '#c48660'], [.52, '#3e3632'], [1, '#141210']]);
  const skyN = skyDome(S, [[0, '#05070f'], [.4, '#0e1729'], [.5, '#212a3e'], [.53, '#161616'], [1, '#0a0a0a']], 178); skyN.visible = false;
  S.fog = new THREE.FogExp2('#2a3046', .016);

  // ── text on surfaces: cut letters (engraved), chalk (written progressively), chalk lines ───────────────────────────
  const engrave = (txt, cap, parent, x, y, z) => {
    const fs = 110, ls = 16, pad = 12, f = `700 ${fs}px Inter`;
    const cw = Math.ceil(measure(f, txt, ls) + pad * 2), ch = Math.ceil(fs * 1.3), by = Math.round(fs);
    const tex = ctex(cw, ch, (c) => { c.clearRect(0, 0, cw, ch); c.font = f; c.letterSpacing = ls + 'px';
      c.fillStyle = 'rgba(255,250,240,.5)'; c.fillText(txt, pad, by + 4); c.fillStyle = 'rgba(34,31,28,.94)'; c.fillText(txt, pad, by); });
    const mpp = cap / (.727 * fs), Wm = cw * mpp, Hm = ch * mpp;
    const g = new THREE.PlaneGeometry(Wm, Hm); g.translate(Wm / 2, (2 * by - ch) * mpp / 2, 0);
    const m = mesh(g, new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: .95, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, opacity: 0 }), x - pad * mpp, y, z, parent, false);
    m.receiveShadow = true; return m;
  };
  const chalk = (txt, cap, { weight = 600, col = '#ebe6da', halo = false } = {}) => {
    const fs = 120, pad = 10, f = `${weight} ${fs}px Inter`;
    const cw = Math.ceil(measure(f, txt) + pad * 2), ch = Math.ceil(fs * 1.32), by = Math.round(fs * 1.02);
    const tex = ctex(cw, ch, (c) => { c.clearRect(0, 0, cw, ch); c.font = f; c.fillStyle = '#fff'; c.fillText(txt, pad, by);
      c.globalCompositeOperation = 'destination-out'; const r = rng(txt.length * 13 + 5);
      for (let i = 0; i < cw * ch / 24; i++) { c.fillStyle = `rgba(0,0,0,${.18 + r() * .5})`; c.fillRect(r() * cw, r() * ch, 1 + r() * 2.2, 1 + r() * 1.2); }
      if (halo) { c.globalCompositeOperation = 'destination-over'; c.filter = 'blur(9px)'; c.fillStyle = 'rgba(8,10,16,.6)'; c.fillText(txt, pad, by); c.filter = 'none'; }
      c.globalCompositeOperation = 'source-over'; });
    const mpp = cap / (.727 * fs), Wm = cw * mpp, Hm = ch * mpp;
    const g = new THREE.PlaneGeometry(Wm, Hm); g.translate(Wm / 2, (2 * by - ch) * mpp / 2, 0);
    const mat = new THREE.MeshBasicMaterial({ map: tex, color: col, transparent: true, depthWrite: false, opacity: 0 });
    const m = new THREE.Mesh(g, mat); m.visible = false; m.renderOrder = 2;
    return { m, W: Wm - 2 * pad * mpp,
      set(k, a = 1) { k = clamp(k); m.visible = k > .002 && a > .002; m.scale.x = Math.max(.002, k); tex.repeat.x = Math.max(.002, k); mat.opacity = .94 * a; },
      at(parent, x, y, z, align = 'left', ry = 0) { const x0 = align === 'left' ? x - pad * mpp : align === 'right' ? x - Wm + pad * mpp : x - Wm / 2;
        if (ry) { m.rotation.y = ry; m.position.set(x, y, z - (x0 - x)); } else m.position.set(x0, y, z);       // ry = π/2: local +x runs along world −z
        parent.add(m); return this; } };
  };
  const lineTex = ctex(1024, 32, (c) => { c.clearRect(0, 0, 1024, 32); const r = rng(77);
    for (let i = 0; i < 1024; i += 2) { const h = 12 + r() * 8; c.fillStyle = `rgba(255,255,255,${.6 + r() * .4})`; c.fillRect(i, 16 - h / 2 + (r() - .5) * 3, 2, h); }
    c.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 1600; i++) { c.fillStyle = `rgba(0,0,0,${.3 + r() * .6})`; c.fillRect(r() * 1024, r() * 32, 1 + r() * 3, 1 + r() * 2); } });
  const cline = (len, th = .016, col = '#ebe6da') => { const t = lineTex.clone(); t.needsUpdate = true;
    const g = new THREE.PlaneGeometry(len, th); g.translate(len / 2, 0, 0);
    const mat = new THREE.MeshBasicMaterial({ map: t, color: col, transparent: true, depthWrite: false, opacity: 0 }); const m = new THREE.Mesh(g, mat); m.visible = false; m.renderOrder = 2;
    return { m, set(k, a = 1) { k = clamp(k); m.visible = k > .002 && a > .002; m.scale.x = Math.max(.002, k); t.repeat.x = Math.max(.002, k); mat.opacity = .92 * a; } }; };
  const put = (o, parent, x, y, z, rz = 0, ry = 0) => { o.m.position.set(x, y, z); o.m.rotation.set(0, ry, rz); parent.add(o.m); return o; };

  // ── ground: street, curb, sidewalk, retaining wall, raised yard, the walk ──────────────────────────────────────
  const asphalt = concreteTex({ base: '#3a3a3c', seed: 2, rep: [10, 3] });
  const st = mesh(new THREE.PlaneGeometry(60, 14), new THREE.MeshStandardMaterial({ map: asphalt.map, bumpMap: asphalt.bump, bumpScale: .6, roughness: .9 }), 0, -.12, 14.2, S); st.rotation.x = -Math.PI / 2; st.castShadow = false;
  const conc = concreteTex({ base: '#a7a299', seed: 6, rep: [12, 1] });
  const concM = new THREE.MeshStandardMaterial({ map: conc.map, bumpMap: conc.bump, bumpScale: .5, roughness: .88 });
  box(60, .16, .18, concM, 0, -.04, 7.12, S);                                              // curb
  box(60, .08, 1.45, concM, 0, -.04, 6.3, S);                                               // sidewalk
  for (let x = -30; x < 30; x += 1.5) box(.012, .005, 1.45, new THREE.MeshStandardMaterial({ color: '#5a5650', roughness: .9 }), x, .002, 6.3, S);
  const rw = concreteTex({ base: '#a19c93', seed: 9, boards: 3, rep: [6, 1] });
  const rwM = new THREE.MeshStandardMaterial({ map: rw.map, bumpMap: rw.bump, bumpScale: .5, roughness: .9 });
  box(8.25, .62, .26, rwM, -4.88, .31, 5.45, S); box(8.25, .62, .26, rwM, 4.88, .31, 5.45, S);
  const grass = ctex(1024, 1024, (x, W, H) => { x.fillStyle = '#26301d'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 160, amp: .10, seed: 3, rmin: .05, rmax: .2 }); const r = rng(4);
    for (let i = 0; i < 160000; i++) { const g = 40 + r() * 46; x.fillStyle = `rgba(${g * .7 | 0},${g | 0},${g * .45 | 0},${.35 + r() * .4})`; x.fillRect(r() * W, r() * H, 1.4, 1.4 + r() * 1.6); } }, { rep: [22, 12] });
  const yard = mesh(new THREE.PlaneGeometry(60, 13.2), new THREE.MeshStandardMaterial({ map: grass, roughness: .95 }), 0, YARD, -1.2, S); yard.rotation.x = -Math.PI / 2; yard.castShadow = false;
  for (let i = 0; i < 3; i++) box(1.51, .15 * (i + 1), .32, concM, 0, .075 * (i + 1), 5.42 - i * .3, S);
  for (let z = 4.6; z > ZH + .9; z -= 1.22) box(1.2, .06, 1.18, concM, 0, YARD + .03, z, S);
  // the stamped slab near the street: the year
  const stampTex = (txt, bump) => ctex(512, 512, (x, W, H) => { x.fillStyle = bump ? '#808080' : '#aca79e'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 80, amp: .06, seed: 12 });
    speckle(x, W, H, { n: 9000, amp: bump ? 26 : 14, size: 1.5, seed: 13 }); x.font = '800 150px Fraunces'; x.textAlign = 'center'; x.textBaseline = 'middle';
    if (bump) { x.fillStyle = '#2a2a2a'; x.fillText(txt, W / 2, H / 2); } else { x.fillStyle = 'rgba(255,255,255,.2)'; x.fillText(txt, W / 2 + 3, H / 2 + 4); x.fillStyle = 'rgba(46,42,38,.72)'; x.fillText(txt, W / 2, H / 2); }
    x.strokeStyle = bump ? '#505050' : 'rgba(60,56,50,.5)'; x.lineWidth = 6; x.strokeRect(36, 36, W - 72, H - 72); });
  const stamps = {}; for (const y of ['1981', '2025', '2019', '2020', '2021', '2022', '2023', '2024']) stamps[y] = { map: stampTex(y, false), bump: stampTex(y, true) };
  const stampM = new THREE.MeshStandardMaterial({ map: stamps['1981'].map, bumpMap: stamps['1981'].bump, bumpScale: 1.2, roughness: .85 });
  const stampA = mesh(new THREE.PlaneGeometry(1.16, 1.14), stampM, 0, YARD + .061, 3.38, S); stampA.rotation.x = -Math.PI / 2; stampA.castShadow = false;
  const setStamp = (m, y) => { if (m.userData.y === y) return; m.userData.y = y; m.map = stamps[y].map; m.bumpMap = stamps[y].bump; m.needsUpdate = true; };

  // ── the two walls ──────────────────────────────────────────────────────────────────────────────────────────────
  const wc = concreteTex({ base: '#a6a199', seed: 31, boards: 14, ties: true, w: 1024, h: 1024, lineK: .45 });
  const wallM = new THREE.MeshStandardMaterial({ map: wc.map, bumpMap: wc.bump, bumpScale: .8, roughness: .9 });
  const capM = new THREE.MeshStandardMaterial({ color: '#c2bdb3', roughness: .85, bumpMap: wc.bump, bumpScale: .3 });
  const brz = bronze({ color: '#b88a4a', metalness: .62, roughness: .4 });
  if (S.environment) { brz.envMap = S.environment; brz.envMapIntensity = .9; }
  const mkWall = (z, u1, u2, name) => { const g = new THREE.Group(); S.add(g); g.position.set(0, 0, z);
    mesh(new THREE.BoxGeometry(WW, WMAX + .6, WT), wallM, 0, -(WMAX + .6) / 2, 0, g);                    // top of the wall at g.y
    mesh(new THREE.BoxGeometry(WW + .04, .04, WT + .04), capM, 0, -.02, 0, g);
    const num = new THREE.Mesh(new THREE.BufferGeometry(), brz); num.castShadow = true; num.receiveShadow = true; g.add(num);
    mesh(textGeo(u1, { size: .115, depth: .014, bevel: .002 }), brz, -WW / 2 + .25, -.93, FACE + .001, g);
    mesh(textGeo(u2, { size: .062, depth: .01, bevel: .0015 }), brz, -WW / 2 + .25, -1.07, FACE + .001, g);
    const ins = engrave(name, .072, g, -WW / 2 + .25, -.19, FACE + .003);
    const yr = new THREE.Mesh(new THREE.BufferGeometry(), brz); yr.castShadow = true; yr.receiveShadow = true; yr.visible = false; g.add(yr);   // K3 on: the wall's year, cast beside its figure
    return { g, num, ins, txt: null, yr, ytxt: null }; };
  const E = mkWall(ZE, 'YEARS OF SAVING', 'FOR A 20% DOWN PAYMENT', 'THE MONEY TO GET IN');
  const P = mkWall(ZP, 'OF HOUSEHOLD INCOME', 'MONTHLY PRINCIPAL AND INTEREST', 'THE PAYMENT TO STAY IN');
  const setNum = (Wl, txt) => { if (Wl.txt === txt) return; Wl.txt = txt; Wl.num.geometry.dispose(); Wl.num.geometry = textGeo(txt, { size: .42, depth: .035, bevel: .006 });
    Wl.num.position.set(-WW / 2 + .24, -.75, FACE + .001); };
  const setYr = (Wl, y, on) => { Wl.yr.visible = on; if (!on) return; if (Wl.ytxt !== y) { Wl.ytxt = y; Wl.yr.geometry.dispose(); Wl.yr.geometry = textGeo(y, { size: .15, depth: .02, bevel: .003 }); }
    const nb = Wl.num.geometry.boundingBox; Wl.yr.position.set(Wl.num.position.x + nb.max.x + .13, Wl.num.position.y + .42 - .15, FACE + .001); };
  const setWall = (Wl, h) => { Wl.g.position.y = YARD + Math.max(.001, h); };

  // wall lighting: a front wash (shadowed, so the numerals cast) and two grazing uplights per wall, with their fixtures
  const fixM = new THREE.MeshStandardMaterial({ color: '#2a2b2e', metalness: .6, roughness: .5 });
  const lensM = new THREE.MeshStandardMaterial({ color: '#000', emissive: '#fff4e0', emissiveIntensity: .8 });
  const fixture = (x, y, z) => { mesh(new THREE.CylinderGeometry(.075, .075, .02, 20), fixM, x, y, z, S, false); mesh(new THREE.CylinderGeometry(.048, .048, .022, 20), lensM, x, y + .002, z, S, false); };
  const lightWall = (Wl) => { const fz = Wl.g.position.z + FACE;
    const s = new THREE.SpotLight('#ffffff', 16, 9, .64, .55, 2); s.position.set(.95, YARD + .05, fz + 2.2); s.target.position.set(-.15, YARD + 1.2, fz);
    s.castShadow = true; s.shadow.mapSize.set(1024, 1024); s.shadow.bias = -.0004; s.shadow.normalBias = .01; S.add(s, s.target); fixture(.95, YARD + .01, fz + 2.2);
    const ups = [-1.18, 1.18].map(x => { const u = new THREE.SpotLight('#ffffff', 3, 4, .55, 1, 2); u.position.set(x, YARD + .03, fz + .3); u.target.position.set(x, YARD + 2.4, fz); S.add(u, u.target); fixture(x, YARD + .01, fz + .3); return u; });
    return { s, ups }; };
  const LE = lightWall(E), LP = lightWall(P);

  // chalk: the 2025 entry-wall height above the 1981 wall (J1), drawn on the air in front of the face
  const zG = ZE + FACE + .02, gTopY = YARD + hE(CLK(2025)), gBotY = YARD + hE(CLK(1981));
  const gL = put(cline(gTopY - gBotY), S, -WW / 2, gBotY, zG, Math.PI / 2), gR = put(cline(gTopY - gBotY), S, WW / 2, gBotY, zG, Math.PI / 2), gT = put(cline(WW), S, -WW / 2, gTopY, zG);
  const gTxt = chalk('2025 · 9.5 YEARS', .12, { weight: 700 }).at(S, 0, gBotY + .2, zG, 'center');
  // J2b, side elevation: each wall's 2025 height chalked on (or above) its end
  const xs = WW / 2 + .004, RY = Math.PI / 2;
  const tP = put(cline(.62), S, xs, YARD + hP(SHR(2025)), ZP + .31, 0, RY), tPx = chalk('2025', .11, { weight: 700 }).at(S, xs, YARD + hP(SHR(2025)) + .04, ZP - .36, 'left', RY);
  const tE = put(cline(.62), S, xs, YARD + hE(CLK(2025)), ZE + .31, 0, RY), tEx = chalk('2025', .11, { weight: 700 }).at(S, xs, YARD + hE(CLK(2025)) + .04, ZE - .36, 'left', RY);
  const tEv = [ZE + FACE, ZE - FACE].map(z => put(cline(hE(CLK(2025)) - hE(CLK(1981))), S, xs, YARD + hE(CLK(1981)), z, Math.PI / 2, RY));
  // K1: the 2019 payment-wall height left on the air when the wall drops; the 1972 share scribed on the face
  const zPF = ZP + FACE + .006;
  const l19 = put(cline(1.5), S, .05, YARD + hP(SHR(2019)), zPF), l19x = chalk('2019 · 22%', .085, { weight: 700, halo: true }).at(S, WW / 2 - .02, YARD + hP(SHR(2019)) + .035, zPF, 'right');
  const l72 = put(cline(1.05, .018, MARK), S, .4, YARD + hP(SHR(1972)), zPF), l72x = chalk('1972 · 19%', .085, { weight: 700, col: MARK }).at(S, 1.45, YARD + hP(SHR(1972)) - .125, zPF, 'right');
  // K2: the price, in another unit, chalked on the entry wall's face (the bronze stays: it is the wall's own measure)
  const kc = [chalk('2020 · the median new home', .085, { weight: 600, col: MARK }), chalk(`≈ ${PTI(2020).toFixed(1)} years of household income`, .1, { weight: 700, col: MARK }), chalk(`2025 · ${PTI(2025).toFixed(1)} years`, .085, { weight: 600, col: MARK })];
  const kcY = [-1.28, -1.47, -1.67]; kc.forEach((c, i) => c.at(E.g, -WW / 2 + .25, kcY[i], FACE + .006));

  // ── the house: 1981 (a one-storey ranch) and 2025 (a taller house on the same lot); original illustration ─────────
  const siding = (base, lines, vert) => ctex(512, 512, (x, W, H) => { x.fillStyle = base; x.fillRect(0, 0, W, H); for (let i = 0; i < lines; i++) { x.fillStyle = 'rgba(0,0,0,.28)'; if (vert) x.fillRect(i * W / lines, 0, 4, H); else x.fillRect(0, i * H / lines, W, 3); } speckle(x, W, H, { n: 5000, amp: 8, size: 1.3, seed: 2 }); }, { rep: [6, 2] });
  const winT = {}; const winM = c => { if (!winT[c]) winT[c] = ctex(256, 256, (x, W, H) => { const g = x.createRadialGradient(W * .58, H * .32, 4, W * .5, H * .5, W * .8);
    g.addColorStop(0, '#ffffff'); g.addColorStop(.35, c); g.addColorStop(1, '#3a2410'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    x.fillStyle = 'rgba(70,40,20,.55)'; x.fillRect(0, 0, W * .16, H); x.fillRect(W * .84, 0, W * .16, H); x.fillStyle = 'rgba(40,24,12,.35)'; x.fillRect(0, H * .82, W, H * .18);
    x.fillStyle = '#1e140c'; x.fillRect(W / 2 - 4, 0, 8, H); x.fillRect(0, H / 2 - 4, W, 8); });
    return new THREE.MeshStandardMaterial({ color: '#000', emissive: '#ffffff', emissiveMap: winT[c], emissiveIntensity: .8, roughness: .3 }); };
  const mkHouse = (o) => { const g = new THREE.Group(); S.add(g);
    box(o.w, o.h, 6, new THREE.MeshStandardMaterial({ map: siding(o.col, o.lines, o.vert), roughness: .85 }), 0, YARD + .35 + o.h / 2, ZH - 3, g);
    const sh = new THREE.Shape(); sh.moveTo(-o.w / 2 - .4, 0); sh.lineTo(0, o.rh); sh.lineTo(o.w / 2 + .4, 0); sh.lineTo(-o.w / 2 - .4, 0);
    mesh(new THREE.ExtrudeGeometry(sh, { depth: 6.6, bevelEnabled: false }), new THREE.MeshStandardMaterial({ color: o.roof, roughness: .9 }), 0, YARD + .35 + o.h, ZH - 6.3, g);
    box(3.2, .35, 1.4, concM, 0, YARD + .175, ZH + .7, g);
    box(1.05, 2.1, .08, new THREE.MeshStandardMaterial({ color: o.door, roughness: .5 }), 0, YARD + .35 + 1.05, ZH + .02, g);
    box(1.22, 2.22, .05, new THREE.MeshStandardMaterial({ color: o.trim, roughness: .6 }), 0, YARD + .35 + 1.1, ZH + .005, g);
    for (const wd of o.wins) { box(wd[2] + .12, wd[3] + .12, .06, new THREE.MeshStandardMaterial({ color: o.frame, roughness: .6 }), wd[0], YARD + .35 + wd[1], ZH + .01, g);
      box(wd[2], wd[3], .05, winM(o.win), wd[0], YARD + .35 + wd[1], ZH + .03, g).castShadow = false; }
    const bulb = mesh(new THREE.SphereGeometry(.07, 16, 12), new THREE.MeshStandardMaterial({ color: '#000', emissive: o.porch, emissiveIntensity: 5 }), .82, YARD + .35 + 2.25, ZH + .14, g); bulb.castShadow = false;
    const L = new THREE.PointLight(o.porch, 5.5, 9, 1.8); L.position.set(.82, YARD + .35 + 2.2, ZH + .45); g.add(L);
    g.userData.bulb = bulb; g.userData.L = L; return g; };
  const H81 = mkHouse({ w: 13, h: 2.7, rh: 1.3, col: '#6b655a', lines: 22, roof: '#2c2a29', door: '#5a3a24', trim: '#d8d0c0', frame: '#d8d0c0', win: '#ffb35c', porch: '#ffb060',
    wins: [[-3.6, 1.35, 2.6, 1.25], [3.4, 1.4, 1.3, 1.0], [5.2, 1.4, 1.0, 1.0]] });
  const H25 = mkHouse({ w: 10.5, h: 5.6, rh: 2.9, col: '#555a61', lines: 26, vert: true, roof: '#1c1d20', door: '#1e2226', trim: '#202326', frame: '#15171a', win: '#ffd9a6', porch: '#e9efff',
    wins: [[-2.9, 1.45, 1.6, 1.9], [2.9, 1.45, 1.6, 1.9], [-2.9, 4.1, 1.3, 1.3], [0, 4.1, 1.3, 1.3], [2.9, 4.1, 1.3, 1.3]] });
  H25.visible = false;
  // streetlights: one on this side (shadowed), one across the street lighting the sidewalk and the retaining wall
  const poleM = new THREE.MeshStandardMaterial({ color: '#3a3c40', roughness: .6, metalness: .4 });
  const pole = new THREE.Group(); pole.position.set(-6.4, 0, 6.85); S.add(pole);
  mesh(new THREE.CylinderGeometry(.08, .11, 6.8, 12), poleM, 0, 3.4, 0, pole); mesh(new THREE.BoxGeometry(1.3, .08, .1), poleM, .6, 6.75, 0, pole);
  const head = mesh(new THREE.BoxGeometry(.55, .1, .28), new THREE.MeshStandardMaterial({ color: '#000', emissive: '#ffa04a', emissiveIntensity: 3 }), 1.2, 6.68, 0, pole); head.castShadow = false;
  const sl = new THREE.SpotLight('#ff9d4a', 60, 26, .95, .7, 1.7); sl.position.set(-5.2, 6.6, 6.85); sl.target.position.set(-1.5, 0, 2); sl.castShadow = true; sl.shadow.mapSize.set(2048, 2048); sl.shadow.bias = -.0003; S.add(sl, sl.target);
  const sl2 = new THREE.SpotLight('#ff9d4a', 40, 22, .36, .6, 1.7); sl2.position.set(5.5, 6.6, 11.9); sl2.target.position.set(4.8, .3, 5.6); S.add(sl2, sl2.target);
  const hemi = new THREE.HemisphereLight('#6a7aa0', '#2a241e', .55); S.add(hemi);
  const fill = new THREE.DirectionalLight('#ffc9a0', .6); fill.position.set(10, 3, 3); S.add(fill);        // dusk: the sunset side (J only)
  const moon = new THREE.DirectionalLight('#9fb2d8', .35); moon.position.set(8, 12, -6); moon.castShadow = true; moon.shadow.mapSize.set(2048, 2048); Object.assign(moon.shadow.camera, { left: -12, right: 12, top: 12, bottom: -12 }); S.add(moon);

  // ── J4: the bronze survey plaque set in the walk between the walls, its path light, and three steel rate rods ──────
  const PW = 1.1, PD = .78, PX = 2000;                       // plaque size (m) and canvas px per metre
  const plq = (layer) => ctex(PW * PX, PD * PX, (x, W, H) => {
    const bg = layer === 'map' ? '#3b2d1e' : layer === 'bump' ? '#5a5a5a' : '#c8c8c8', fg = layer === 'map' ? '#d9ad66' : layer === 'bump' ? '#e8e8e8' : '#4a4a4a';
    x.fillStyle = bg; x.fillRect(0, 0, W, H); if (layer === 'map') { mottle(x, W, H, { n: 120, amp: .12, seed: 41, light: '120,150,110', dark: '0,0,0' }); speckle(x, W, H, { n: 30000, amp: 14, size: 2, seed: 42 }); }
    x.strokeStyle = fg; x.lineWidth = 26; x.strokeRect(40, 40, W - 80, H - 80); x.lineWidth = 6; x.strokeRect(84, 84, W - 168, H - 168);
    x.fillStyle = fg; x.textAlign = 'center'; const L = (s, y, f, ls = 4) => { x.font = f; x.letterSpacing = ls + 'px'; x.fillText(s, W / 2, y); };
    L('MORTGAGE RATES', 260, '800 150px Inter', 10); L('TWO FEDERAL SERIES', 380, '700 92px Inter', 8);
    L('TO 2018', 560, '800 100px Inter'); L('MONTHLY INTEREST RATE SURVEY', 668, '600 84px Inter');
    L('FROM 2019', 830, '800 100px Inter'); L('NATIONAL MORTGAGE DATABASE', 938, '600 84px Inter');
    L('CHECKED IN 2008 AND 2018, THE NEWER', 1110, '600 78px Inter'); L('RAN 0.3 TO 0.4 POINTS HIGHER', 1222, '800 96px Inter');
    L('FEDERAL HOUSING FINANCE AGENCY', 1410, '600 64px Inter', 8); }, layer === 'map' ? {} : { srgb: false });
  const plaqueM = new THREE.MeshStandardMaterial({ map: plq('map'), bumpMap: plq('bump'), bumpScale: 2.2, roughnessMap: plq('rough'), roughness: 1, metalness: .7 });
  if (S.environment) { plaqueM.envMap = S.environment; plaqueM.envMapIntensity = .8; }
  box(PW + .03, .016, PD + .03, bronze({ color: '#4a3826', roughness: .6 }), 0, YARD + .065, ZPQ, S);
  const plaque = mesh(new THREE.PlaneGeometry(PW, PD), plaqueM, 0, YARD + .0735, ZPQ, S, false); plaque.rotation.x = -Math.PI / 2; plaque.receiveShadow = true;
  const bol = new THREE.Group(); bol.position.set(-.86, YARD, ZPQ + .62); S.add(bol);
  mesh(new THREE.CylinderGeometry(.05, .055, .55, 16), fixM, 0, .275, 0, bol); const bolHead = mesh(new THREE.CylinderGeometry(.052, .052, .06, 16), new THREE.MeshStandardMaterial({ color: '#000', emissive: '#fff1da', emissiveIntensity: 1.2 }), 0, .5, 0, bol, false);
  const bolL = new THREE.PointLight('#fff1da', 2.2, 4.5, 2); bolL.position.set(-.86, YARD + .5, ZPQ + .62); S.add(bolL);
  const rodM = new THREE.MeshStandardMaterial({ color: '#c9ced6', metalness: .85, roughness: .28 }); if (S.environment) { rodM.envMap = S.environment; rodM.envMapIntensity = 1.2; }
  const capR = new THREE.MeshStandardMaterial({ color: '#000', emissive: RATE, emissiveIntensity: .9 });
  const ringM = new THREE.MeshBasicMaterial({ color: RATE, transparent: true, opacity: 0, depthWrite: false });
  const GAP = .35;                                            // NMDB minus MIRS in the overlap years: 0.37 (2008), 0.27 (2018) → "0.3 to 0.4"
  const rods = [[RT(1981), ZPQ - .62], [RT(2025), ZPQ], [GAP, ZPQ + .62]].map(([v, z]) => { const g = new THREE.Group(); g.position.set(2.0, YARD, z); S.add(g); g.visible = false;
    mesh(new THREE.CylinderGeometry(.1, .1, .02, 24), fixM, 0, .01, 0, g);
    const r = mesh(new THREE.CylinderGeometry(.024, .024, 1, 16), rodM, 0, .5, 0, g); const c = mesh(new THREE.CylinderGeometry(.03, .03, .012, 16), capR, 0, 1, 0, g, false);
    return { g, r, c, h: v * .1, set(k) { const hh = Math.max(.004, this.h * k); r.scale.y = hh; r.position.y = .02 + hh / 2; c.position.y = .02 + hh + .006; g.visible = k > .001; } }; });
  const ring19 = mesh(new THREE.TorusGeometry(.04, .0035, 8, 40), ringM, 2.0, YARD + .02 + RT(2019) * .1, ZPQ - .62, S, false); ring19.rotation.x = Math.PI / 2; ring19.visible = false;

  // ── K4: a generic curbside mailbox on a post at the sidewalk ────────────────────────────────────────────────────────
  const boxM = new THREE.MeshStandardMaterial({ color: '#4f565d', metalness: .3, roughness: .5 }); if (S.environment) { boxM.envMap = S.environment; boxM.envMapIntensity = .25; }
  const mb = new THREE.Group(); mb.position.set(-3.2, 0, 6.82); S.add(mb);
  mesh(new THREE.BoxGeometry(.09, 1.0, .09), new THREE.MeshStandardMaterial({ color: '#3a3027', roughness: .8 }), 0, .5, 0, mb);
  mesh(new THREE.BoxGeometry(.2, .14, .48), boxM, 0, 1.07, 0, mb);
  const archG = new THREE.CylinderGeometry(.1, .1, .48, 24, 1, false, 0, Math.PI); archG.rotateX(Math.PI / 2); archG.rotateZ(Math.PI / 2); mesh(archG, boxM, 0, 1.14, 0, mb);
  mesh(new THREE.BoxGeometry(.012, .2, .03), new THREE.MeshStandardMaterial({ color: '#8a2e24', roughness: .55 }), -.106, 1.08, -.1, mb);   // the flag, down
  const doorM = new THREE.MeshStandardMaterial({ color: '#474e55', metalness: .3, roughness: .55 }); if (S.environment) { doorM.envMap = S.environment; doorM.envMapIntensity = .25; }
  mesh(new THREE.BoxGeometry(.206, .145, .008), doorM, 0, 1.07, .243, mb); const dArc = new THREE.CylinderGeometry(.103, .103, .008, 24, 1, false, 0, Math.PI); dArc.rotateX(Math.PI / 2); dArc.rotateZ(Math.PI / 2); mesh(dArc, doorM, 0, 1.14, .243, mb);
  mesh(new THREE.BoxGeometry(.03, .016, .012), fixM, 0, 1.17, .25, mb);                                                             // the latch
  const mbFill = new THREE.SpotLight('#dfe6f4', 0, 5, .32, .9, 2); mbFill.position.set(-2.55, 1.75, 9.3); mbFill.target.position.set(-3.2, 1.08, 7.0); S.add(mbFill, mbFill.target);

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
  const mk = [mesh(new THREE.SphereGeometry(.045, 16, 12), new THREE.MeshStandardMaterial({ color: '#fff', emissive: '#fff3dc', emissiveIntensity: 1.2 }), 0, 0, 5.6, S, false), mesh(new THREE.SphereGeometry(.05, 16, 12), new THREE.MeshStandardMaterial({ color: '#ffb060', emissive: '#ff9a3c', emissiveIntensity: 1.4 }), 0, 0, 5.6, S, false)];

  postChain(w, { ao: .6, aoRadius: .6, bloom: .12, radius: .4, threshold: .9, vignette: .3, grain: .035, dof: { focus: 8, aperture: .0003, maxblur: .004 }, split: ['#1d2a44', '#ffbf80', .05] });

  // ── K4 insert: the statement, in its own small world (a table at night) ────────────────────────────────────────
  const w2 = await world({ fov: 30, exposure: 1.0, envIntensity: .2 });
  const S2 = w2.scene; S2.background = new THREE.Color('#0c0b0a');
  const wood = ctex(1024, 1024, (x, W, H) => { x.fillStyle = '#3a2618'; x.fillRect(0, 0, W, H); const r = rng(61);
    for (let i = 0; i < 900; i++) { const y = r() * H; x.strokeStyle = `rgba(${r() > .5 ? '20,10,4' : '90,60,36'},${.1 + r() * .25})`; x.lineWidth = 1 + r() * 3; x.beginPath(); x.moveTo(0, y); for (let xx = 0; xx <= W; xx += 64) x.lineTo(xx, y + Math.sin(xx / 170 + i) * 6); x.stroke(); }
    speckle(x, W, H, { n: 20000, amp: 10, size: 1.4, seed: 62 }); }, { rep: [2, 2] });
  const tbl = mesh(new THREE.PlaneGeometry(3, 2), new THREE.MeshStandardMaterial({ map: wood, roughness: .55 }), 0, 0, 0, S2, false); tbl.rotation.x = -Math.PI / 2; tbl.receiveShadow = true;
  const env = mesh(new THREE.BoxGeometry(.241, .003, .105), new THREE.MeshStandardMaterial({ color: '#e9e3d6', roughness: .9 }), .11, .0016, -.13, S2); env.rotation.y = .32;
  const PCW = 1700, PCH = 2200; let PX2 = null;
  const ptex = ctex(PCW, PCH, (x) => { PX2 = x; }, { aniso: 16 });
  const pg = new THREE.PlaneGeometry(.216, .2794, 24, 24); { const a = pg.attributes.position; for (let i = 0; i < a.count; i++) { const u = a.getX(i), v = a.getY(i); a.setZ(i, .0035 * Math.cos(u / .108 * 1.3) + .002 * Math.sin(v * 22)); } pg.computeVertexNormals(); }
  const paper = mesh(pg, new THREE.MeshStandardMaterial({ map: ptex, roughness: .9 }), 0, .004, 0, S2); paper.rotation.x = -Math.PI / 2; paper.rotation.z = -.035;
  const lamp = new THREE.SpotLight('#ffd9a8', 2.2, 2.5, .55, .7, 2); lamp.position.set(-.42, .72, .28); lamp.target.position.set(0, 0, -.03); lamp.castShadow = true; lamp.shadow.mapSize.set(1024, 1024); lamp.shadow.bias = -.0002; S2.add(lamp, lamp.target);
  S2.add(new THREE.HemisphereLight('#7a86a6', '#2a1c12', .25));
  postChain(w2, { bloom: .04, radius: .3, threshold: .95, vignette: .38, grain: .035, dof: { focus: .3, aperture: .0012, maxblur: .005 }, split: ['#1d2a44', '#ffbf80', .04] });
  const INK = '#1f2530', BLUE = '#2a58a6', BRN = '#8a5626';
  const L0 = 760, BX = 120;
  let lastKey = '';
  const drawPaper = (flip, grow, pctA, hl) => { const key = [Math.round(flip * 24), Math.round(grow * 48), Math.round(pctA * 12), Math.round(hl * 12)].join(); if (key === lastKey) return; lastKey = key;
    const x = PX2, W = PCW, H = PCH; x.globalAlpha = 1; x.fillStyle = '#f3efe6'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 60, amp: .035, seed: 71 }); speckle(x, W, H, { n: 14000, amp: 8, size: 1.3, seed: 72 });
    x.textAlign = 'left'; x.letterSpacing = '0px';
    x.fillStyle = INK; x.font = '800 86px Inter'; x.fillText('MONTHLY STATEMENT', BX, 190);
    x.font = '700 46px Inter'; const tw = measure('700 46px Inter', 'ILLUSTRATION') + 40; x.fillStyle = '#8a6a4a'; x.beginPath(); x.roundRect(W - BX - tw, 132, tw, 70, 10); x.fill(); x.fillStyle = '#f8f4ec'; x.fillText('ILLUSTRATION', W - BX - tw + 20, 184);
    x.fillStyle = '#3c4450'; x.font = '500 60px Inter'; x.fillText('Same loan · 2025 prices · 20% down · 30-year fixed', BX, 290);
    x.fillStyle = 'rgba(30,36,48,.35)'; x.fillRect(BX, 340, W - 2 * BX, 4);
    // the rate field
    x.fillStyle = INK; x.font = '700 62px Inter'; x.fillText('Interest rate', BX, 450);
    x.fillStyle = '#5a6270'; x.font = '500 46px Inter'; x.fillText('annual average, all purchase loans', BX, 520);
    if (hl > 0) { x.fillStyle = `rgba(120,160,230,${.22 * hl})`; x.fillRect(W - BX - 620, 380, 620, 300); }
    const val = (s, sub, dy, a) => { if (a <= .01) return; x.globalAlpha = a; x.textAlign = 'right'; x.fillStyle = BLUE; x.font = '800 200px Fraunces'; x.fillText(s, W - BX - 20, 600 + dy);
      x.font = '600 50px Inter'; x.fillText(sub, W - BX - 20, 668 + dy); x.textAlign = 'left'; x.globalAlpha = 1; };
    x.save(); x.beginPath(); x.rect(W - BX - 640, 370, 640, 320); x.clip();
    val(`${RT(2020).toFixed(1)}%`, '2020 average', -flip * 260, 1 - flip); val(`${RT(2025).toFixed(1)}%`, '2025 average', (1 - flip) * 260, flip); x.restore();
    x.fillStyle = 'rgba(30,36,48,.35)'; x.fillRect(BX, 730, W - 2 * BX, 4);
    // the payment bar
    x.fillStyle = INK; x.font = '700 62px Inter'; x.fillText('Monthly principal and interest', BX, 840);
    const Lg = L0 * (1 + (RATIO - 1) * grow);
    x.fillStyle = 'rgba(138,86,38,.16)'; x.fillRect(BX, 900, L0 * RATIO + 40, 130);
    x.fillStyle = BRN; x.fillRect(BX, 910, Lg, 110);
    x.fillStyle = INK; x.fillRect(BX + L0 - 3, 880, 6, 170);
    x.fillStyle = '#5a6270'; x.font = '600 46px Inter'; x.fillText(`at ${RT(2020).toFixed(1)}%`, BX + L0 - 3 - measure('600 46px Inter', `at ${RT(2020).toFixed(1)}%`) / 2, 1110);
    { const l1 = `at ${RT(2020).toFixed(1)}%`, l2 = `at ${RT(2025).toFixed(1)}%`, w1 = measure('600 46px Inter', l1), w2 = measure('600 46px Inter', l2);
      const sep = (Lg + 20) - (L0 - 3), la = grow > .02 ? clamp((sep - (w1 + w2) / 2 - 24) / 50) : 0;   // the 6.3% label appears once it clears the 3.3% label
      if (la > .01) { x.globalAlpha = la; x.fillStyle = BLUE; x.fillText(l2, BX + Lg - w2 / 2 + 20, 1110); x.globalAlpha = 1; } }
    if (pctA > .01) { x.globalAlpha = pctA; x.fillStyle = BRN; x.font = '800 150px Fraunces'; x.fillText(`+${Math.round((RATIO - 1) * 100)}%`, BX + L0 * RATIO + 70, 1020); x.globalAlpha = 1; }
    x.fillStyle = 'rgba(30,36,48,.35)'; x.fillRect(BX, 1180, W - 2 * BX, 4);
    // the rest of the page: unprinted rules (no figures)
    for (let i = 0; i < 9; i++) { x.fillStyle = 'rgba(30,36,48,.10)'; x.fillRect(BX, 1290 + i * 70, (i % 3 === 2 ? .55 : .9) * (W - 2 * BX), 22); }
    x.fillStyle = '#5a6270'; x.font = '500 44px Inter'; x.fillText('Rates: 2020 and 2025 annual averages, FHFA National Mortgage Database.', BX, 2000);
    x.fillText('Payment ratio from the standard 30-year amortization formula. No dollar amounts.', BX, 2062);
    ptex.needsUpdate = true; };
  drawPaper(0, 0, 0, 0);

  // ── state over time ──────────────────────────────────────────────────────────────────────────────────────────
  const T = { y72: wfind('c2_08.1', '7.2'), nine: wfind('c2_08.1', 'nine'), money: wfind('c2_09.1', 'money'), pay: wfind('c2_09.1', 'payment'), y1981: wfind('c2_09.2', '1981'),
    y2025a: wfind('c2_09.2', '2025'), higher: wfind('c2_09.2', 'higher'), lower: wfind('c2_09.2', 'lower'), by: wfind('c2_09.3', 'by'), rev: wfind('c2_09.3', 'reversed'), y2025: wfind('c2_09.3', '2025'),
    caution: wfind('c2_10.1', 'caution'), rates: wfind('c2_10.1', 'rates'), newer: wfind('c2_10.1', 'newer'), r14: wfind('c2_10.2', '14%'), six: wfind('c2_10.2', 'six'), small: wfind('c2_10.2', 'small'),
    k2020: wfind('c3_01.1', '2020'), k_drop: wfind('c3_01.1', 'dropped'), k_20: wfind('c3_01.2', '20'), k_hh: wfind('c3_01.2', 'household'), k_low: wfind('c3_01.2', 'lowest'), k_2021: wfind('c3_01.3', '2021'), k_fell: wfind('c3_01.3', 'fell'), k_31: wfind('c3_01.3', '3.1%'),
    k_49: wfind('c3_02.2', '4.9'), k_med: wfind('c3_02.2', 'median'), k_25a: wfind('c3_02.2', '2025'), k_came: wfind('c3_03.1', 'came'), k_idx: wfind('c3_03.2', 'index'), k_52: wfind('c3_03.2', '52%'),
    k_dbl: wfind('c3_03.3', 'doubled'), k_63: wfind('c3_03.3', '6.3%'), k_prices: wfind('c3_04.1', 'prices'), k_33: wfind('c3_04.1', '3.3%'), k_63b: wfind('c3_04.1', '6.3%'), k_raise: wfind('c3_04.1', 'raises'), k_41: wfind('c3_04.1', '41%'),
    k_2022: wfind('c3_05.1', '2022'), k_2023: wfind('c3_05.1', '2023'), k_25: wfind('c3_05.2', '2025') };
  // K3: the years tick 2020 → 2025 (each a short eased move, so the stamp and numerals change once per year)
  const KN = [[422.96, 2020], [424.2, 2021], [426.6, 2022], [429.2, 2023], [432.6, 2024], [436.4, 2025]];
  const knots = t => { if (t <= KN[0][0]) return 2020; for (let i = 1; i < KN.length; i++) if (t < KN[i][0]) return lerp(KN[i - 1][1], KN[i][1], ease(ramp(t, KN[i - 1][0], KN[i][0]))); return 2025; };
  const yearAt = t => { if (t < 386.94) return t < T.by ? 1981 : lerp(1981, 2025, ease(ramp(t, T.by + .4, T.rev + .3)));
    if (t < T.k_came - .2) return lerp(2019, 2020, ease(ramp(t, T.k_drop - .45, T.k_drop + .55)));
    if (t < 456.38) return knots(t);
    if (t < T.k_2022) return 2025;
    if (t < T.k_2023) return lerp(2025, 2022, ease(ramp(t, T.k_2022 - .3, T.k_2022 + .9)));
    if (t < T.k_25) return lerp(2022, 2023, ease(ramp(t, T.k_2023 - .3, T.k_2023 + .9)));
    return lerp(2023, 2025, ease(ramp(t, T.k_25 - .3, T.k_25 + 1.2))); };
  const val = (fn, y) => { const a = Math.floor(y), b = Math.min(2025, a + 1), k = y - a; return a === 1981 && y > 1981 && y < 2025 ? lerp(fn(1981), fn(2025), (y - 1981) / 44) : lerp(fn(a), fn(b), k); };
  const fmtE = v => v.toFixed(1), fmtP = v => `${Math.round(v)}%`;
  const WARM = new THREE.Color('#ffcf96'), LED = new THREE.Color('#f4f6ff'), c81 = new THREE.Color('#ff9d4a'), c25 = new THREE.Color('#dfe8ff');
  const state = t => {
    const y = yearAt(t), J = t < 386.94, era = J ? ease(ramp(t, T.by + .4, T.rev + .3)) : 1;
    // walls
    const eUp = J ? settle(t, T.y72 - .5, 1.1) : 1, pUp = J ? settle(t, T.pay - .4, 1.1) : 1;
    const ce = J ? lerp(CLK(1981), CLK(2025), era) : val(CLK, y), cp = J ? lerp(SHR(1981), SHR(2025), era) : val(SHR, y);
    setWall(E, hE(ce) * eUp); setWall(P, hP(cp) * pUp);
    const ny = J ? (era < .5 ? 1981 : 2025) : Math.round(y);
    setNum(E, fmtE(CLK(ny))); setNum(P, ny === 2020 ? '20.5%' : fmtP(SHR(ny)));
    { const on = !J && t >= 421.92; setYr(E, String(ny), on); setYr(P, String(ny), on); }   // from k3a the slab stamp leaves frame, so each wall carries its year
    E.ins.material.opacity = .95 * sm(t, T.money - .1, T.money + .6); P.ins.material.opacity = .95 * sm(t, T.pay + .3, T.pay + 1.0);
    const kd = ramp(t, 456.6, 458.4), k5 = t >= 456.38; trE.visible = trP.visible = yrM.visible = k5 && kd > .001; yrM.material.opacity = sm(t, 456.4, 457.2);
    for (const tb of [trE, trP]) { const n = tb.geometry.index.count; tb.geometry.setDrawRange(0, Math.floor(n * kd / 48) * 48); }
    dots.forEach((d, i) => d.visible = k5 && kd >= Math.floor(i / 2) / 6 - .001);
    const yk = J ? 2019 : clamp(y, 2019, 2025); mk[0].position.set(KX(yk), val(kE, yk), 5.6); mk[1].position.set(KX(yk), val(kP, yk), 5.6); mk[0].visible = mk[1].visible = k5 && kd >= 1;
    // chalk: J1 ghost (written at "nine"), J2b 2025 ticks, K1 2019 and 1972 lines, K2 the price in years of income
    const gA = J ? vis(t, T.nine - .1, T.money - .6) : 0;
    gL.set(ramp(t, T.nine - .1, T.nine + .3), gA); gR.set(ramp(t, T.nine - .1, T.nine + .3), gA); gT.set(ramp(t, T.nine + .2, T.nine + .7), gA); gTxt.set(ramp(t, T.nine + .5, T.nine + 1.5), gA);
    const tA = (t >= 357.07 && t < 362.0) ? 1 : 0;
    tE.set(ramp(t, T.y2025a + .1, T.y2025a + .5), tA); tEx.set(ramp(t, T.y2025a + .4, T.y2025a + .8), tA); tEv.forEach(o => o.set(ramp(t, T.y2025a + .1, T.y2025a + .4), tA * .8));
    tP.set(ramp(t, T.y2025a + .6, T.y2025a + 1.0), tA); tPx.set(ramp(t, T.y2025a + .9, T.y2025a + 1.3), tA);
    const k19 = (t >= T.k_drop - .5 && t < 398.6) ? vis(t, T.k_drop + .25, 397.6) : 0; l19.set(ramp(t, T.k_drop + .25, T.k_drop + .9), k19); l19x.set(ramp(t, T.k_drop + .7, T.k_drop + 1.3), k19);
    const k72 = (t >= T.k_low - .3 && t < 402.7) ? 1 : 0; l72.set(ramp(t, T.k_low - .2, T.k_low + .5), k72); l72x.set(ramp(t, T.k_low + .3, T.k_low + 1.0), k72);
    const kA = (t >= 412.2 && t < 421.9) ? 1 : 0;
    kc[0].set(ramp(t, T.k_med - .1, T.k_med + 1.0), kA); kc[1].set(ramp(t, T.k_49 - .05, T.k_49 + 1.4), kA); kc[2].set(ramp(t, T.k_25a - .1, T.k_25a + .7), kA);
    // the street's era and the light
    H81.visible = era < .5; H25.visible = era >= .5;
    const night = J ? 0 : 1; sky.visible = !night; skyN.visible = !!night;
    sl.color.copy(c81).lerp(c25, era); head.material.emissive.copy(sl.color); sl.intensity = night ? 34 : (60 - 22 * era); sl2.color.copy(sl.color); sl2.intensity = night ? 46 : 34;
    hemi.intensity = night ? .22 : .55; fill.intensity = night ? 0 : .6; moon.intensity = night ? .3 : .35; S.fog.color.set(night ? '#0c111d' : '#2a3046');
    const wcol = WARM.clone().lerp(LED, era), wI = night ? 20 : 15;
    for (const L of [LE, LP]) { L.s.color.copy(wcol); L.s.intensity = wI; L.ups.forEach(u => { u.color.copy(wcol); u.intensity = night ? 2.2 : 1.8; }); }
    lensM.emissive.copy(wcol); bolL.color.copy(wcol); bolHead.material.emissive.copy(wcol); bolL.intensity = (t >= 370.4 && t < 386.94) || (t >= 402.7 && t < 409.4) || (t >= 437.7 && t < 441.26) ? 3.2 : .8; mbFill.intensity = t >= 441.26 && t < 445.0 ? 2.6 : 0;
    { const lo = t >= 431.4 && t < 437.7; brz.roughness = lo ? .52 : .4; brz.envMapIntensity = lo ? .35 : .9; }   // k3b2 looks up at the face: less sky in the bronze
    // K: the porch light of the 2025 house reads warm (the household at the door)
    H25.userData.L.color.set(J ? '#e9efff' : '#ffc27a'); H25.userData.bulb.material.emissive.set(J ? '#e9efff' : '#ffc27a');
    // the stamp: the era in J; in K, 2019 until the word "2020", then the walls' year
    setStamp(stampM, String(J ? ny : t < T.k2020 ? 2019 : t < T.k_came - .2 ? 2020 : ny));
    // J4b: the rods rise on their words
    if (t >= 380.6 && t < 386.94) { rods[0].h = RT(1981) * .1; rods[1].h = RT(2025) * .1; rods[2].h = GAP * .1;
      rods[0].set(settle(t, T.r14 - .15, .9)); rods[1].set(settle(t, T.six - .15, .9)); rods[2].set(settle(t, T.small - .15, .6)); }
    else if (t >= 402.7 && t < 409.4) { rods[0].h = lerp(RT(2019), RT(2021), ease(ramp(t, T.k_fell - .05, T.k_fell + .95))) * .1; rods[0].set(1); rods[1].g.visible = rods[2].g.visible = false; }
    else if (t >= 437.7 && t < 441.26) { rods[0].h = RT(2021) * .1; rods[0].set(1); rods[1].h = lerp(RT(2021), RT(2025), settle(t, T.k_dbl - .1, 1.0)) * .1; rods[1].set(1); rods[2].g.visible = false; }
    else rods.forEach(r => r.g.visible = false);
    ring19.visible = t >= 402.7 && t < 409.4; ringM.opacity = .75 * sm(t, T.k_fell + .3, T.k_fell + .8);
    return { dip: J ? Math.exp(-(((era - .5) / .16) ** 2)) * (era > 0 && era < 1 ? 1 : 0) : 0 };
  };

  // ── cameras ─────────────────────────────────────────────────────────────────────────────────────────────────────
  // glide: hold a framing and make discrete eased moves at given times (each key: start t, duration d), with a slow drift
  const glide = (keys, drift = [0, 0, 0]) => t => { const p = V(...keys[0].p), l = V(...keys[0].l); let fov = keys[0].fov ?? 34;
    for (let i = 1; i < keys.length; i++) { const k = keys[i], e = ease(ramp(t, k.t, k.t + k.d)); if (e <= 0) break; p.lerp(V(...k.p), e); l.lerp(V(...k.l), e); fov = lerp(fov, k.fov ?? fov, e); }
    const dv = V(...drift).multiplyScalar(t - keys[0].t); return { p: p.add(dv), l: l.add(dv), fov, roll: 0 }; };
  const Y = YARD, FE = ZE + FACE, FP = ZP + FACE;
  const j1 = camPath([{ t: 340.4, p: [.95, .72, 10.4], l: [0, Y + 1.05, 0], fov: 34 }, { t: 344.9, p: [.8, .76, 9.6], l: [0, Y + 1.1, 0], fov: 34 }], { out: false });
  const j1b = glide([{ t: 344.9, p: [-.5, Y + 1.0, FE + 1.3], l: [-.62, Y + 1.12, FE], fov: 34 }, { t: T.nine - .3, d: 1.7, p: [-.05, Y + 1.45, FE + 3.65], l: [0, Y + 1.34, FE] }], [.005, 0, .004]);
  const j1e = j1b(350.4);
  const j2 = camPath([{ t: 350.4, p: j1e.p, l: j1e.l, fov: 34 }, { t: 353.5, p: [.55, Y + 1.95, FE + 2.3], l: [-.5, Y + 1.45, FE], fov: 34 },
    { t: 357.07, p: [1.6, Y + 3.7, FE + 2.2], l: [0, Y + 1.25, ZP - .3], fov: 36 }], { in: false });
  const j2b = camPath([{ t: 357.07, p: [9.6, Y + 1.38, .35], l: [0, Y + 1.38, .35], fov: 26 }, { t: 362.0, p: [9.25, Y + 1.36, .45], l: [0, Y + 1.36, .45], fov: 26 }]);
  const j2c = glide([{ t: 362.0, p: [.18, Y + 1.66, 4.6], l: [-.1, Y + 2.3, ZP], fov: 40 }, { t: T.lower - .25, d: 1.3, p: [.12, Y + 1.62, 5.1], l: [-.35, Y + 1.1, FE] }], [0, -.004, -.01]);
  const j3 = camPath([{ t: 366.35, p: [-5.2, 3.1, 6.2], l: [0, 1.72, .2], fov: 34 }, { t: 370.4, p: [-5.0, 3.05, 5.95], l: [0, 1.72, .2], fov: 34 }]);
  const j4a = glide([{ t: 370.4, p: [.05, Y + .78, ZPQ + .32], l: [0, Y + .07, ZPQ - .2], fov: 34 }, { t: T.rates - .05, d: 1.1, p: [.04, Y + .74, ZPQ + .48], l: [0, Y + .07, ZPQ - .02] },
    { t: T.newer - .2, d: 1.1, p: [.03, Y + .74, ZPQ + .66], l: [0, Y + .07, ZPQ + .17] }, { t: 379.55, d: 1.05, p: [.04, Y + 1.12, ZPQ + .82], l: [0, Y + .07, ZPQ + .02] }], [.004, 0, 0]);
  const j4b = camPath([{ t: 380.6, p: [-1.0, Y + .86, ZPQ], l: [2.0, Y + .75, ZPQ], fov: 38 }, { t: 386.94, p: [-.75, Y + .84, ZPQ + .04], l: [2.0, Y + .75, ZPQ], fov: 38 }]);
  const k1 = camPath([{ t: 386.94, p: [.28, Y + 1.0, 4.2], l: [0, Y + .06, 3.3], fov: 34 }, { t: 389.4, p: [.22, Y + .9, 4.05], l: [0, Y + .06, 3.32], fov: 34 }]);
  const k1a = camPath([{ t: 389.4, p: [-2.1, Y + 1.45, 1.75], l: [.05, Y + 1.05, ZP], fov: 36 }, { t: 394.6, p: [-1.85, Y + 1.42, 1.5], l: [.1, Y + 1.05, ZP], fov: 36 }]);
  const k1b = glide([{ t: 394.6, p: [-.3, Y + 1.0, FP + 2.9], l: [-.05, Y + .95, FP], fov: 36 }, { t: T.k_low - .4, d: 1.6, p: [.12, Y + 1.05, FP + 2.95], l: [.2, Y + 1.04, FP] }], [.005, 0, -.006]);
  const k1c = camPath([{ t: 402.7, p: [.545, Y + .42, 1.447], l: [2.1, Y + .3, .444], fov: 34 }, { t: 409.4, p: [.847, Y + .36, .903], l: [2.07, Y + .3, .464], fov: 34 }]);   // low, beside the 2021 rod; the walls stay out of frame. A slow push toward the rod through the setup, arriving as it falls
  const k2 = camPath([{ t: 409.4, p: [1.4, .95, 10.2], l: [0, Y + 1.2, .9], fov: 36 }, { t: 412.2, p: [1.3, 1.05, 8.6], l: [-.05, Y + 1.15, FE], fov: 36 },
    { t: 421.9, p: [.6, Y + 1.08, FE + 3.9], l: [-.15, Y + 1.3, FE], fov: 36 }], {});
  const k3a = camPath([{ t: 421.9, p: [-3.5, 3.5, 7.0], l: [.15, 1.05, -.6], fov: 34 }, { t: 424.5, p: [-3.3, 3.45, 6.75], l: [.15, 1.05, -.6], fov: 34 }]);
  const k3b = camPath([{ t: 424.5, p: [4.5, Y + 2.05, 1.5], l: [-.3, Y + 1.2, FP], fov: 34 }, { t: 431.4, p: [3.3, Y + 1.8, .7], l: [-.35, Y + 1.35, FP], fov: 34 }]);
  const k3b2 = camPath([{ t: 431.4, p: [-1.4, Y + .45, 1.15], l: [-.2, Y + 1.45, FP], fov: 36 }, { t: 437.7, p: [-1.25, Y + .5, 1.0], l: [-.2, Y + 1.45, FP], fov: 36 }]);
  const k3c = camPath([{ t: 437.7, p: [.15, Y + .5, ZPQ + .15], l: [2.0, Y + .4, ZPQ - .3], fov: 34 }, { t: 441.26, p: [.35, Y + .5, ZPQ + .1], l: [2.0, Y + .4, ZPQ - .3], fov: 34 }]);
  const k4a = camPath([{ t: 441.26, p: [-3.4, 1.15, 8.25], l: [-.4, 1.2, 1.4], fov: 34 }, { t: 445.0, p: [-3.32, 1.15, 8.1], l: [-.2, 1.18, 2.0], fov: 34 }]);
  const k4b = glide([{ t: 445.0, p: [0, .265, -.02], l: [-.004, 0, -.075], fov: 30 }, { t: T.k_33 - .2, d: 1.2, p: [.004, .234, -.036], l: [0, 0, -.087] }], [0, -.0012, 0]);
  const k4e = k4b(451.0); const k4c = glide([{ t: 451.0, p: k4e.p.toArray(), l: k4e.l.toArray(), fov: 30 }, { t: 451.0, d: 1.0, p: [-.004, .285, .03], l: [-.004, 0, -.03] }], [0, -.0008, 0]);
  const k5a = camPath([{ t: 456.38, p: [9.9, .62, 8.35], l: [4.4, .36, 5.58], fov: 32 }, { t: 460.2, p: [7.3, .6, 7.45], l: [KX(2022), .4, 5.58], fov: 32 }, { t: 466.87, p: [7.75, .6, 7.35], l: [KX(2023) - .3, .4, 5.58], fov: 32 }], {});
  const k5b = camPath([{ t: 466.87, p: [.18, 1.62, 6.55], l: [0, 2.05, -6], fov: 40 }, { t: 471.59, p: [.15, 1.62, 6.15], l: [0, 2.05, -6], fov: 40 }]);

  // ── overlays: evidence chips and credits; boxless type on the scene ─────────────────────────────────────────────
  const CRJ = 'Each wall drawn to its own scale · Model: 20% down, 30-year loan, median household income · Census, FHFA';
  const CRR = 'Rates: FHFA Monthly Interest Rate Survey (to 2018), National Mortgage Database (from 2019)';
  const CRK2 = 'Each wall drawn to its own scale · Price to income: Census new-home median ÷ median household income';
  const CRK3 = 'Each wall drawn to its own scale · Home prices: FHFA all-transactions house price index · Rates: FHFA';
  const CRK4 = 'Illustration: same loan at 2025 prices · Rates: FHFA annual averages · Ratio from the 30-year amortization formula';
  const chips = (t, list, t0, cr = CRJ) => badges(list, vis(t, t0, null), true) + credit(cr, vis(t, t0 + .2, null) * .95, true);
  const TL = n => 56 + n * 58 + 18;                                                   // the first free line under n chips
  const at = (t, p, html, t0, t1, o = {}) => { const q = proj(w, p); return lockup(html, q.x + (o.dx || 0), q.y + (o.dy || 0), { a: vis(t, t0, t1), anchor: o.anchor || 'cb', size: o.size || 36, col: o.col, align: o.align || 'center' }); };
  const head2 = (t, x, y, big, sub, t0, t1 = null, o = {}) => lockup(`${fig(big, o.bs || 58, o.bc || 'inherit')}${sub ? `<div style="font:600 ${o.ss || 34}px/1.25 Inter;margin-top:6px">${sub}</div>` : ''}`, x, y,
    { a: vis(t, t0, t1), anchor: o.anchor || 'lt', align: o.align || 'left', col: o.col });
  const fadeK = t => t < 386.94 ? sm(t, 386.6, 386.94) : 1 - sm(t, 386.94, 387.45);   // J → K: night falls (a short dip to black at the chapter turn)
  const shot = (id, t0, t1, path, ov, o = {}) => ({ id, t0, t1, world: o.world || w, frame(t) { const st = o.world ? { dip: 0 } : state(t); const c = path(t);
    const dof = o.dof ? o.dof(t, c) : { focus: c.p.distanceTo(c.l), aperture: .0003, maxblur: .004 };
    return { cam: c, exposure: (o.exp || 1.0) * (1 - .82 * st.dip), dof, shadow: true }; }, ov });
  const IDX = '<div style="font:700 28px/1 Inter;letter-spacing:.1em;opacity:.9">HOME PRICES · REPEAT-SALES INDEX</div>';
  const k3lockA = t => lockup(IDX, 72, TL(3), { a: vis(t, T.k_idx - .1, 431.25) });
  const k3lockB = t => lockup(`${IDX}<div style="margin-top:10px">${fig('+52%', 60)}</div><div style="font:600 32px/1.2 Inter;margin-top:4px">the index, 2020 to 2025</div>`, 1848, 182, { a: vis(t, T.k_52 - .15, null), anchor: 'rt', align: 'right' });
  const rateTag = (t, x, y, html, t0, t1 = null, left = false) => lockup(`<div style="font:700 26px/1 Inter;letter-spacing:.14em;opacity:.85">MORTGAGE RATE</div><div style="margin-top:8px">${html}</div>`, x, y, { a: vis(t, t0, t1), anchor: left ? 'lt' : 'rt', align: left ? 'left' : 'right', col: RATE, size: 40 });
  const st4 = t => { const flip = ease(ramp(t, T.k_63b - .1, T.k_63b + .45)), grow = ease(ramp(t, T.k_raise, T.k_raise + 1.9)), pa = sm(t, T.k_41 - .05, T.k_41 + .5), hl = vis(t, T.k_33 - .1, 451.0); drawPaper(flip, grow, pa, hl); };

  const SFX = [{ t: 340.40, kind: 'room', world: 'dusk_street', until: 386.94, gain: .55 }, { t: T.y72 - .5, kind: 'slide_far', dur: 1.4, gain: .5 }, { t: T.nine, kind: 'chalk', dur: 1.4, gain: .3 },
    { t: 350.7, kind: 'whoosh', dur: 5.8, gain: .3 }, { t: T.pay - .4, kind: 'slide_far', dur: 1.4, gain: .55 }, { t: 357.07, kind: 'cut_soft', gain: .25 }, { t: T.y2025a + .1, kind: 'chalk', dur: 1.1, gain: .25 },
    { t: T.by + .4, kind: 'timelapse', dur: 3.0, gain: .35 }, { t: 370.4, kind: 'cut_soft', gain: .25 }, { t: T.r14 + .6, kind: 'thud_far', gain: .35 }, { t: T.six + .6, kind: 'thud_far', gain: .3 }, { t: T.small + .3, kind: 'thud_far', gain: .2 },
    { t: 386.94, kind: 'room', world: 'dusk_porch', until: 445.0, gain: .5 }, { t: T.k2020, kind: 'stamp', gain: .28 }, { t: T.k_drop - .45, kind: 'slide_far', dur: 1.1, gain: .45 }, { t: T.k_drop + .25, kind: 'chalk', dur: .9, gain: .22 },
    { t: T.k_low - .2, kind: 'chalk', dur: 1.0, gain: .22 }, { t: T.k_med - .1, kind: 'chalk', dur: 1.1, gain: .22 }, { t: T.k_49, kind: 'chalk', dur: 1.4, gain: .22 }, { t: T.k_25a, kind: 'chalk', dur: .8, gain: .22 },
    ...KN.slice(1).map(([kt]) => ({ t: kt - .05, kind: 'stamp', gain: .2 })), { t: 422.96, kind: 'slide_far', dur: 2.2, gain: .35 }, { t: 424.2, kind: 'slide_far', dur: 2.4, gain: .3 },
    { t: 431.4, kind: 'cut_soft', gain: .2 }, { t: 437.7, kind: 'cut_soft', gain: .22 }, { t: T.k_dbl + .55, kind: 'thud_far', gain: .25 }, { t: 441.26, kind: 'cut_soft', gain: .2 }, { t: 445.0, kind: 'room', world: 'kitchen_evening', until: 456.38, gain: .45 }, { t: 445.0, kind: 'paperland', gain: .3 }, { t: T.k_63b - .05, kind: 'paper', dur: .4, gain: .22 },
    { t: T.k_raise, kind: 'marker', dur: 1.9, gain: .3 }, { t: 456.38, kind: 'room', world: 'dusk_porch', until: 471.59, gain: .5 }, { t: 456.38, kind: 'cut_soft', gain: .25 }];
  window.SFX = SFX;

  return { fade: fadeK, shots: [
    shot('j1', 340.4, 344.9, j1, t => chips(t, ['MD', 'IL'], 340.6) + head2(t, 72, TL(2), '1981', 'the entry wall · 7.2 years of saving', T.y72 + .2)),
    shot('j1b', 344.9, 350.4, j1b, t => chips(t, ['MD', 'IL'], 340.6)),
    shot('j2', 350.4, 357.07, j2, t => chips(t, ['MD', 'IL'], 340.6)),
    shot('j2b', 357.07, 362.0, j2b, t => chips(t, ['MD', 'IL'], 340.6) + head2(t, 960, 196, '1981', 'chalk marks each wall’s 2025 height<br>each wall drawn to its own scale', T.y1981 - .1, null, { anchor: 'ct', align: 'center', ss: 28 }) +
      at(t, [-WW / 2, YARD + 1.4, ZP + FACE], `payment wall<br>${fig('41%', 46)} <span style="font:600 28px Inter">of household income</span>`, T.y1981 + .5, null, { size: 32, anchor: 'rc', align: 'right', dx: -40 }) +
      at(t, [-WW / 2, YARD + .7, ZE - FACE], `entry wall<br>${fig('7.2', 46)} <span style="font:600 28px Inter">years of saving</span>`, T.y1981 + .9, null, { size: 32, anchor: 'lc', align: 'left', dx: 40 })),
    shot('j2c', 362.0, 366.35, j2c, t => chips(t, ['MD', 'IL'], 340.6)),
    shot('j3', 366.35, 370.4, j3, t => chips(t, ['MD', 'IL'], 340.6) + head2(t, 72, TL(2), '2025', `payment ${fig('28%', 44)} of household income<br>entry ${fig('9.5', 44)} years of saving<div style="font:500 28px/1.3 Inter;opacity:.85;margin-top:4px">each wall drawn to its own scale</div>`, T.rev + .2, null, { ss: 32 })),
    shot('j4a', 370.4, 380.6, j4a, t => chips(t, ['M'], 370.5, CRR)),
    shot('j4b', 380.6, 386.94, j4b, t => chips(t, ['M'], 370.5, CRR) + lockup(`average rate on home-purchase loans<div style="font:500 28px/1.3 Inter;opacity:.85;margin-top:4px">steel rods, one scale for all three</div>`, 1848, 182, { a: vis(t, 380.8, 386.5), col: RATE, size: 34, anchor: 'rt', align: 'right' }) +
      at(t, [2.0, YARD + rods[0].h + .08, rods[0].g.position.z], `1981 · ${fig(RT(1981).toFixed(1) + '%', 44)}`, T.r14 + .3, 386.5, { col: RATE, size: 32 }) +
      at(t, [2.0, YARD + rods[1].h + .08, rods[1].g.position.z], `2025 · ${fig(RT(2025).toFixed(1) + '%', 44)}`, T.six + .3, 386.5, { col: RATE, size: 32 }) +
      at(t, [2.0, YARD + .09, rods[2].g.position.z], `the gap between<br>the two series<br>${fig('0.3 to 0.4', 40)}`, T.small, 386.5, { col: RATE, size: 30 })),
    shot('k1', 386.94, 389.4, k1, t => chips(t, ['MD', 'IL'], 387.3)),
    shot('k1a', 389.4, 394.6, k1a, t => chips(t, ['MD', 'IL'], 387.3)),
    shot('k1b', 394.6, 402.7, k1b, t => chips(t, ['MD', 'IL'], 387.3) + head2(t, 72, TL(2), '2020', `monthly payment ≈ ${fig('20.5%', 44)} of household income`, T.k_20 - .1, null, { ss: 34 }) +
      lockup('the lowest share since 1972', 72, TL(2) + 128, { a: vis(t, T.k_low + .1, null), size: 32 })),
    shot('k1c', 402.7, 409.4, k1c, t => chips(t, ['M'], 402.8, CRR) + rateTag(t, 72, TL(1), 'average on home-purchase loans', T.k_2021 - .1, null, true) +
      at(t, [2.0, YARD + .02 + RT(2019) * .1, rods[0].g.position.z], `2019 · ${fig(RT(2019).toFixed(1) + '%', 34)}`, 403.2, null, { col: RATE, size: 28, anchor: 'lc', align: 'left', dx: 58 }) +
      at(t, [2.0, YARD + .02 + rods[0].h, rods[0].g.position.z], `2021 · ${fig(RT(2021).toFixed(1) + '%', 50)}`, T.k_31 - .1, null, { col: RATE, size: 34, anchor: 'lc', align: 'left', dx: 58 }),
      { dof: (t, c) => ({ focus: c.p.distanceTo(V(2.0, YARD + .2, ZPQ - .62)), aperture: .0012, maxblur: .008 }) }),
    shot('k2a', 409.4, 412.2, k2, t => chips(t, ['MD', 'IL'], 387.3)),
    shot('k2b', 412.2, 421.9, k2, t => chips(t, ['MD', 'M', 'IL'], 412.3, CRK2)),
    shot('k3a', 421.9, 424.5, k3a, t => chips(t, ['MD', 'M', 'IL'], 422.0, CRK3)),
    shot('k3b', 424.5, 431.4, k3b, t => chips(t, ['MD', 'M', 'IL'], 422.0, CRK3) + k3lockA(t)),
    shot('k3b2', 431.4, 437.7, k3b2, t => chips(t, ['MD', 'M', 'IL'], 422.0, CRK3) + k3lockB(t), { exp: .86 }),
    shot('k3c', 437.7, 441.26, k3c, t => chips(t, ['M'], 437.8, CRR) + rateTag(t, 72, TL(1), 'average on home-purchase loans · one scale', 437.85, null, true) +
      at(t, [2.0, YARD + RT(2021) * .1 + .07, rods[0].g.position.z], `2021 · ${fig(RT(2021).toFixed(1) + '%', 44)}`, 437.85, null, { col: RATE, size: 32 }) +
      at(t, [2.0, YARD + rods[1].h + .07, rods[1].g.position.z], `2025 · ${fig(RT(2025).toFixed(1) + '%', 44)}`, T.k_63 - .1, null, { col: RATE, size: 32 })),
    shot('k4a', 441.26, 445.0, k4a, t => chips(t, ['IL'], 441.4, CRK4), { dof: (t, c) => ({ focus: lerp(7.3, 1.45, ease(ramp(t, T.k_prices - .2, T.k_prices + .9))), aperture: .0035, maxblur: .01 }) }),
    { ...shot('k4b', 445.0, 451.0, k4b, t => chips(t, ['IL', 'MD'], 445.15, CRK4), { world: w2 }), frame(t) { st4(t); const c = k4b(t); return { cam: c, dof: { focus: c.p.distanceTo(c.l), aperture: .0012, maxblur: .005 }, shadow: false }; } },
    { ...shot('k4c', 451.0, 456.38, k4c, t => chips(t, ['IL', 'MD'], 445.15, CRK4), { world: w2 }), frame(t) { st4(t); const c = k4c(t); return { cam: c, dof: { focus: c.p.distanceTo(c.l), aperture: .0012, maxblur: .005 }, shadow: false }; } },
    shot('k5a', 456.38, 466.87, k5a, t => chips(t, ['MD', 'IL'], 456.5) +
      lockup(`<span style="color:#ece6d8">━━</span> entry wall · years of saving<br><span style="color:#d79a52">━━</span> payment wall · share of household income<div style="font:500 26px/1.3 Inter;opacity:.85;margin-top:4px">2019 to 2025 · each line drawn to its own wall’s scale</div>`, 72, TL(2), { a: vis(t, 456.6, null), size: 32 }) +
      at(t, [KX(2022), kE(2022) + .05, 5.6], `${fig('2022', 44)} · above 11.5 years of saving`, T.k_2022, null, { size: 32 }) +
      at(t, [KX(2023), kP(2023) - .07, 5.6], `${fig('2023', 44)} · payment peak · ${fig('32%', 44)}`, T.k_2023, null, { anchor: 'ct', size: 32 })),
    shot('k5b', 466.87, 471.59, k5b, t => chips(t, ['MD', 'IL'], 456.5)),
  ] };
}
