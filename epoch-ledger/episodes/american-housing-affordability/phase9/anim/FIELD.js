// Act 2 · Sequence L "Lock-in" (471.59 to 550.40 s; Act 2 ends at frame 16512, 0.3 s before c4_01.1 "Now,"): every outstanding mortgage in FHFA's National Mortgage Database as
// one field of small marks at blue hour, one mark for 10,000 loans, set into five plots along a rate axis (under 3%, 3 to
// 4%, 4 to 5%, 5 to 6%, 6% or more). The quarters advance 2021 Q4 to 2026 Q2 from the quarterly file (counts between
// quarters are interpolated for motion only; the quarter stamp shows the quarter whose figures are on screen). New
// purchase loans stand as a lit blade at 6.1% (end of 2025). L5: one bar for a median full-time worker's month and the
// three things that would bring its payment share back to 2020's (research model, model_burden_series_1979_2025.csv).
import { THREE, world, postChain, camPath, wfind, badges, credit, vis, proj, sm, ramp, clamp, lerp, V, ease, settle } from '../../phase7/anim/rt.js';
import { font, textGeo, ctex, speckle, mottle, concreteTex, bronze, mesh, box, card, lockup, fig, small, csv, skyDome, rng } from './a2lib.js';

const XR = r => (r - 5) * 2.2, PITCH = .1, ACROSS = 18, PER = 10;   // PER: thousand loans per mark (TOT_LOANS is in thousands)
const BANDS = [['PCT_INTRATE_LT_3', 2, 3, 'under 3%'], ['PCT_INTRATE_3_4', 3, 4, '3 to 4%'], ['PCT_INTRATE_4_5', 4, 5, '4 to 5%'], ['PCT_INTRATE_5_6', 5, 6, '5 to 6%'], ['PCT_INTRATE_GE_6', 6, 7, '6% or more']];

export default async function build() {
  await font();
  const out = await csv('fhfa_nmdb_outstanding_national_quarterly.csv');
  const Q = out.filter(r => r.period >= '2021Q4' && r.period <= '2026Q2');
  const counts = Q.map(r => BANDS.map(b => r[b[0]] / 100 * r.TOT_LOANS / PER));
  const burden = await csv('model_burden_series_1979_2025.csv'); const B = Object.fromEntries(burden.map(r => [r.year, r]));
  const S20 = B[2020].pi_share_pct, S25 = B[2025].pi_share_pct;

  const w = await world({ fov: 36, exposure: 1.0, envIntensity: .18 });
  const S = w.scene;
  skyDome(S, [[0, '#0b1630'], [.30, '#1f3460'], [.45, '#5b6f96'], [.495, '#c9b6a8'], [.51, '#2a2c33'], [1, '#101114']]);
  S.fog = new THREE.FogExp2('#3b4a6a', .03);

  // ground: dark meadow; each plot a bed of turned earth
  const meadow = ctex(1024, 1024, (x, W, H) => { x.fillStyle = '#1b2219'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 140, amp: .1, seed: 5, rmin: .05, rmax: .2 }); const r = rng(6);
    for (let i = 0; i < 150000; i++) { const g = 30 + r() * 40; x.fillStyle = `rgba(${g * .75 | 0},${g | 0},${g * .6 | 0},${.3 + r() * .4})`; x.fillRect(r() * W, r() * H, 1.3, 1.3 + r() * 1.5); } }, { rep: [40, 40] });
  const gr = mesh(new THREE.PlaneGeometry(200, 200), new THREE.MeshStandardMaterial({ map: meadow, roughness: .95 }), 0, 0, -20, S); gr.rotation.x = -Math.PI / 2; gr.castShadow = false;
  const earth = concreteTex({ base: '#2e2620', seed: 41, rep: [3, 8] });
  const bedM = new THREE.MeshStandardMaterial({ map: earth.map, bumpMap: earth.bump, bumpScale: 1.2, roughness: .97 });
  const maxN = BANDS.map((_, i) => Math.max(...counts.map(c => c[i])));
  const plotX = i => (XR(BANDS[i][1]) + XR(BANDS[i][2])) / 2;
  const beds = BANDS.map((b, i) => { const depth = Math.ceil(maxN[i] / ACROSS) * PITCH + .2; return box(ACROSS * PITCH + .16, .03, depth, bedM, plotX(i), .015, -depth / 2 + .1, S); });

  // the marks: a steel pin with a round head; under 4% the heads hold an amber light
  const stemG = new THREE.CylinderGeometry(.007, .009, .16, 6); stemG.translate(0, .08, 0);
  const headG = new THREE.SphereGeometry(.024, 12, 8); headG.translate(0, .17, 0);
  const stemM = new THREE.MeshStandardMaterial({ color: '#8d939b', metalness: .7, roughness: .38 });
  const headCool = new THREE.MeshStandardMaterial({ color: '#c9ced6', metalness: .5, roughness: .3, emissive: '#1b2436', emissiveIntensity: 1 });
  const headAmber = new THREE.MeshStandardMaterial({ color: '#ffcf8a', metalness: .2, roughness: .35, emissive: '#ff9a3c', emissiveIntensity: 0 });
  const head6 = new THREE.MeshStandardMaterial({ color: '#dfe8f6', metalness: .3, roughness: .3, emissive: '#7fa6ee', emissiveIntensity: 0 });
  const r0 = rng(77), M4 = new THREE.Matrix4(), Qt = new THREE.Quaternion(), Sc = new THREE.Vector3(1, 1, 1);
  const plots = BANDS.map((b, i) => { const n = Math.ceil(maxN[i]);
    const stems = new THREE.InstancedMesh(stemG, stemM, n), heads = new THREE.InstancedMesh(headG, i < 2 ? headAmber : i === 4 ? head6 : headCool, n);
    for (let k = 0; k < n; k++) { const col = k % ACROSS, row = Math.floor(k / ACROSS);
      const p = V(plotX(i) - (ACROSS - 1) * PITCH / 2 + col * PITCH + (r0() - .5) * .018, .03, -row * PITCH + (r0() - .5) * .018);
      Qt.setFromEuler(new THREE.Euler((r0() - .5) * .08, r0() * 6, (r0() - .5) * .08)); Sc.setScalar(.92 + r0() * .16); M4.compose(p, Qt, Sc); stems.setMatrixAt(k, M4); heads.setMatrixAt(k, M4); }
    stems.castShadow = heads.castShadow = true; stems.receiveShadow = heads.receiveShadow = true; S.add(stems, heads); return { stems, heads }; });
  const setQ = q => { const a = Math.floor(q), b = Math.min(Q.length - 1, a + 1), k = q - a;
    plots.forEach((p, i) => { const n = Math.round(lerp(counts[a][i], counts[b][i], k)); p.stems.count = p.heads.count = n; }); };

  // the rate axis: a brass rule along the front with ticks, and each plot's name set into the ground
  const brass = bronze({ color: '#a27a40', roughness: .3 });
  box(XR(7) - XR(2) + .4, .012, .03, brass, (XR(2) + XR(7)) / 2, .006, .42, S);
  for (let r = 2; r <= 7; r++) box(.012, .014, .14, brass, XR(r), .007, .42, S);
  const lab = ctex(4096, 256, (x, W, H) => { x.clearRect(0, 0, W, H); x.textAlign = 'center'; const px = m => (m - XR(2) + .2) / (XR(7) - XR(2) + .4) * W;
    x.font = '500 64px Inter'; x.fillStyle = 'rgba(220,226,236,.75)'; for (let r = 3; r <= 6; r++) x.fillText(`${r}%`, px(XR(r)), 226); });
  const labM = mesh(new THREE.PlaneGeometry(XR(7) - XR(2) + .4, .55), new THREE.MeshBasicMaterial({ map: lab, transparent: true, depthWrite: false, fog: false }), (XR(2) + XR(7)) / 2, .02, .78, S, false); labM.rotation.x = -Math.PI / 2;

  // the blade: new purchase loans at 6.1% (end of 2025)
  const XB = XR(6.1);
  const bladeM = new THREE.MeshBasicMaterial({ color: '#bcd4ff', transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, side: THREE.DoubleSide });
  const bladeT = ctex(64, 512, (x, W, H) => { const g = x.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.55, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,1)'); x.fillStyle = g; x.fillRect(0, 0, W, H); });
  bladeM.map = bladeT; const blade = mesh(new THREE.PlaneGeometry(13, 1.6), bladeM, XB, .8, -5.6, S, false); blade.rotation.y = Math.PI / 2;
  const bladeLine = mesh(new THREE.BoxGeometry(.02, .02, 13), new THREE.MeshBasicMaterial({ color: '#dfe9ff', transparent: true, opacity: 0, fog: false }), XB, .02, -5.6, S, false);
  const bladeL = new THREE.PointLight('#bcd4ff', 0, 6, 1.6); bladeL.position.set(XB, .5, .2); S.add(bladeL);

  // L2: one mark at 3% and the same balance's monthly payment at 3% and at 6% (ratio from the 30-year amortization formula)
  const pmt = r => { const i = r / 1200, n = 360; return i / (1 - (1 + i) ** -n); }, RATIO = pmt(6) / pmt(3);
  const pay = new THREE.Group(); pay.position.set(XR(4.5), 0, 1.5); S.add(pay);
  const barM = bronze({ color: '#c9944c', roughness: .26, emissive: '#3a220c' }); const barA = box(.34, 1, .34, barM, -.3, 0, 0, pay), barB = box(.34, 1, .34, barM, .3, 0, 0, pay);
  const H3 = .5, H6 = H3 * RATIO;
  const lockT = ctex(1024, 256, (x, W, H) => { x.clearRect(0, 0, W, H); x.font = '800 170px Fraunces'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = 'rgba(255,214,160,.92)'; x.fillText('lock-in', W / 2, H / 2 + 8); });
  const lockM = mesh(new THREE.PlaneGeometry(2.6, .65), new THREE.MeshBasicMaterial({ map: lockT, transparent: true, opacity: 0, depthWrite: false, fog: false }), (plotX(1) + XB) / 2 + .2, .03, -1.6, S, false); lockM.rotation.x = -Math.PI / 2;
  // L3: the measured gap, average outstanding rate to the blade
  const gapBar = mesh(new THREE.BoxGeometry(1, .02, .05), new THREE.MeshBasicMaterial({ color: '#ffd9a0', transparent: true, opacity: 0, fog: false }), 0, .05, .6, S, false);

  // L5: a median full-time worker's month: pay as a glass column, the payment as the bronze part inside it, the 2020 share as a line
  const PH = 1.5, GZ = 2.6;
  const glass = () => new THREE.MeshStandardMaterial({ color: '#d6dde8', roughness: .4, transparent: true, opacity: .26, depthWrite: false, emissive: '#2a3346' });
  const edgeM = new THREE.MeshStandardMaterial({ color: '#e9edf4', roughness: .4, emissive: '#3c4658' });
  const fillM = new THREE.MeshStandardMaterial({ color: '#d4902e', metalness: .2, roughness: .4, emissive: '#7a4206', emissiveIntensity: .7 });
  const ringM = new THREE.MeshBasicMaterial({ color: '#f2f6ff', fog: false });
  const routes = [{ x: -2.25, name: '2025' }, { x: -.75, name: 'rates near 3%' }, { x: .75, name: 'prices 31% lower' }, { x: 2.25, name: 'pay 46% higher' }];
  const cols = routes.map((r, i) => { const g = new THREE.Group(); g.position.set(r.x, 0, GZ); S.add(g);
    const col = mesh(new THREE.BoxGeometry(.5, 1, .5), glass(), 0, 0, 0, g); col.castShadow = false; col.renderOrder = 2;
    const edges = [[-.25, -.25], [.25, -.25], [-.25, .25], [.25, .25]].map(([ex, ez]) => mesh(new THREE.BoxGeometry(.018, 1, .018), edgeM, ex, 0, ez, g));
    const cap = mesh(new THREE.BoxGeometry(.52, .018, .52), edgeM, 0, 0, 0, g);
    // the dimension line (L5 @far): from where the payment or pay stood in 2025 to where 2020's share would need it
    const dim = [mesh(new THREE.BoxGeometry(.014, 1, .014), ringM, .36, 0, .1, g, false), mesh(new THREE.BoxGeometry(.1, .014, .014), ringM, .36, 0, .1, g, false), mesh(new THREE.BoxGeometry(.1, .014, .014), ringM, .36, 0, .1, g, false)];
    const fill = mesh(new THREE.BoxGeometry(.44, 1, .44), fillM, 0, 0, 0, g);
    const dashes = []; for (let k = 0; k < 7; k++) dashes.push(mesh(new THREE.BoxGeometry(.06, .012, .012), ringM, -.22 + k * .073, 0, .262, g, false));
    const plinth = mesh(new THREE.BoxGeometry(.7, .06, .7), new THREE.MeshStandardMaterial({ color: '#3a3d44', roughness: .6 }), 0, .03, 0, g);
    g.visible = false; return { g, col, fill, dashes, edges, cap, dim, ghost: i > 0 }; });
  const setDim = (c, y0, y1, a) => { const lo = Math.min(y0, y1), hi = Math.max(y0, y1); c.dim.forEach(d => d.visible = a > .01); c.dim[0].scale.y = Math.max(.001, (hi - lo) * a); c.dim[0].position.y = .06 + lo + (hi - lo) * a / 2; c.dim[1].position.y = .06 + y0; c.dim[2].position.y = .06 + lo + (hi - lo) * (y1 < y0 ? 1 - a : a); };
  const setCol = (c, payH, fillH, lineH, a) => { c.col.scale.y = payH; c.col.position.y = .06 + payH / 2; c.edges.forEach(e => { e.scale.y = payH; e.position.y = .06 + payH / 2; }); c.cap.position.y = .06 + payH; c.fill.scale.y = Math.max(.001, fillH); c.fill.position.y = .06 + fillH / 2;
    c.dashes.forEach(d => { d.position.y = .06 + lineH; }); c.g.visible = a > .01; c.g.scale.setScalar(.6 + .4 * a); c.col.material.opacity = .22 * a; };

  // light: blue hour, the dawn low behind the field
  const hemi = new THREE.HemisphereLight('#7d93c4', '#1c1a18', .55); S.add(hemi);
  const dawn = new THREE.DirectionalLight('#ffd6b0', 1.1); dawn.position.set(6, 3.2, -16); dawn.target.position.set(0, 0, -2); dawn.castShadow = true;
  dawn.shadow.mapSize.set(4096, 4096); Object.assign(dawn.shadow.camera, { left: -9, right: 9, top: 10, bottom: -10, near: 1, far: 40 }); dawn.shadow.bias = -.0004; S.add(dawn, dawn.target);
  const fillL = new THREE.DirectionalLight('#9fb4e0', .35); fillL.position.set(-4, 6, 8); S.add(fillL);
  postChain(w, { ao: .8, aoRadius: .25, bloom: .2, radius: .4, threshold: .9, vignette: .36, grain: .04, dof: { focus: 9, aperture: .0003, maxblur: .005 }, split: ['#1a2a4a', '#ffc890', .07] });

  // ── cues ──
  const T = { two: wfind('c3_06.2', 'two-thirds'), mid: wfind('c3_06.3', 'mid-2026'), half: wfind('c3_06.3', 'half'), r61: wfind('c3_06.3', '6.1'), trade: wfind('c3_07.1', 'trade'),
    stay: wfind('c3_07.1', 'stay'), lock: wfind('c3_07.2', 'lock-in'), fewer: wfind('c3_07.3', 'fewer'), meas: wfind('c3_07.4', 'measured'), inf: wfind('c3_07.4', 'inferred'),
    its: wfind('c3_08.1', "it's"), trip: wfind('c3_08.2', 'tripled'), five: wfind('c3_08.2', 'five'), y20: wfind('c3_09.1', '2020'), r3: wfind('c3_09.1', '3%'), p31: wfind('c3_09.1', '31%'),
    p46: wfind('c3_09.1', '46%'), none: wfind('c3_09.2', 'none'), far: wfind('c3_09.3', 'far') };
  const qAt = t => t < T.its - .2 ? (t < T.mid ? 0 : (Q.length - 1) * ease(ramp(t, T.mid, T.half + .2))) : (t < T.its + .6 ? Q.length - 1 : (Q.length - 1) * ease(ramp(t, T.its + .6, T.trip + .4)));
  const qName = q => Q[Math.round(q)].period.replace('Q', ' Q');
  const state = t => {
    const q = t < 517.45 ? qAt(t) : (t < T.its + .6 ? 0 : qAt(t)); setQ(q);   // the field returns to 2021 Q4 on the cut into l4, not before it
    const glow = vis(t, T.two - .3, 527.4); headAmber.emissiveIntensity = 1.2 * glow;
    head6.emissiveIntensity = .45 * vis(t, T.its + .3, 527.4);
    const bA = vis(t, T.r61 - .2, null) * (t > 527.6 ? 1 - .7 * sm(t, 527.6, 529.5) : 1); bladeM.opacity = .55 * bA; bladeLine.material.opacity = bA; bladeL.intensity = 2.5 * bA;
    // L2
    // the payment blocks leave with the cut into l3
    const pA = vis(t, T.trade, 505.0); pay.visible = pA > .01 && t < 505.13; const gb = settle(t, T.trade + .4, .9), gc = settle(t, T.trade + 1.6, .9);
    barA.scale.y = Math.max(.001, H3 * gb); barA.position.y = H3 * gb / 2; barB.scale.y = Math.max(.001, H6 * gc); barB.position.y = H6 * gc / 2;
    lockM.material.opacity = vis(t, T.lock - .1, 527.4);
    // L3: the measured gap from the average outstanding rate to the blade
    const ga = vis(t, T.meas - .6, 517.2); gapBar.material.opacity = ga; const xa = XR(Q[Q.length - 1].AVE_INTRATE); gapBar.scale.x = (XB - xa) * ease(ramp(t, T.meas - .6, T.meas + .4)) + .001; gapBar.position.x = xa + gapBar.scale.x / 2;
    // L5
    const a5 = vis(t, T.y20 - .8, null), ph = PH, f25 = PH * S25 / 100, l20 = PH * S20 / 100;
    const g1 = ease(ramp(t, T.r3, T.r3 + 1.1)), g2 = ease(ramp(t, T.p31, T.p31 + 1.1)), g3 = ease(ramp(t, T.p46, T.p46 + 1.1));
    setCol(cols[0], ph, f25, l20, a5);
    setCol(cols[1], ph, lerp(f25, l20, g1), l20, vis(t, T.r3 - .5, null));
    setCol(cols[2], ph, lerp(f25, l20, g2), l20, vis(t, T.p31 - .5, null));
    setCol(cols[3], lerp(ph, ph * S25 / S20, g3), f25, lerp(l20, l20 * S25 / S20, g3), vis(t, T.p46 - .5, null));
    const dA = ease(ramp(t, T.far - .2, T.far + .8)); cols[0].dim.forEach(d => d.visible = false);
    setDim(cols[1], f25, l20, dA); setDim(cols[2], f25, l20, dA); setDim(cols[3], ph, ph * S25 / S20, dA);
    const dim = sm(t, 527.6, 530.0); dawn.intensity = 1.1 * (1 - .6 * dim); hemi.intensity = .55 * (1 - .3 * dim); S.fog.density = .03 + .06 * dim;
    return { q };
  };

  const l1 = camPath([{ t: 471.59, p: [plotX(1) + .12, .32, .55], l: [plotX(1), .16, -.35], fov: 34 }, { t: 476.8, p: [plotX(1) + .8, 1.6, 3.2], l: [plotX(1), .1, -2], fov: 36 }, { t: 479.6, p: [-1.2, 5.4, 9.3], l: [-1.1, 0, -4.4], fov: 36 }]);
  const l1b = camPath([{ t: 479.6, p: [-1.2, 5.4, 9.3], l: [-1.1, 0, -4.4], fov: 36 }, { t: 494.3, p: [-.8, 5.1, 8.9], l: [-.9, 0, -4.4], fov: 36 }]);
  const l2 = camPath([{ t: 494.3, p: [-3.1, .95, 4.2], l: [-.2, .42, -.4], fov: 38 }, { t: 505.13, p: [-2.8, 1.0, 3.9], l: [-.2, .42, -.4], fov: 38 }]);
  const l3 = camPath([{ t: 505.13, p: [1.4, 3.4, 7.6], l: [0, .1, -3.2], fov: 38 }, { t: 517.45, p: [1.0, 3.6, 7.9], l: [0, .1, -3.2], fov: 38 }]);
  const l4 = camPath([{ t: 517.45, p: [7.6, 1.9, 4.6], l: [plotX(4) - 1.2, .1, -3.6], fov: 38 }, { t: 527.57, p: [7.2, 1.9, 4.1], l: [plotX(4) - 1.2, .1, -3.6], fov: 38 }]);
  const l5 = camPath([{ t: 527.57, p: [0, 3.6, 10.6], l: [0, .6, -1], fov: 36 }, { t: 532.0, p: [0, 1.3, 9.7], l: [0, 1.06, GZ], fov: 37.5 }, { t: 550.4, p: [0, 1.28, 9.45], l: [0, 1.06, GZ], fov: 37.5 }]);

  const CR = 'FHFA National Mortgage Database: outstanding mortgages by rate band (quarterly); new purchase loans, average rate';
  const CR5 = 'Model: P&I (20% down, 30 years) ÷ median full-time pay · Census, FHFA';
  // the quarter on screen, the unit, and what each quarter is: a snapshot of all loans then outstanding (no loan is followed)
  const stamp = (t, q, t0, t1 = t0) => card(`${fig(qName(q), 48)}` +
    `<div style="overflow:hidden;max-height:${(vis(t, t1, null) * 230).toFixed(1)}px;opacity:${vis(t, t1, null).toFixed(3)}"><div style="margin-top:10px">1 mark = 10,000 mortgages</div>` +
    `<div style="margin-top:8px;font:500 26px/1.3 Inter;opacity:.82;white-space:normal;width:430px">each quarter is a snapshot of all outstanding loans; the mix changes as loans are paid off and new ones are made</div></div>`,
    72, 200, { a: vis(t, t0, null), anchor: 'lt', dark: true, size: 34 });
  const unit = () => '';
  // the plots' names, set along the front of the field (overlay type, sized for a phone screen)
  const plotNames = (t, a) => a <= .001 ? '' : BANDS.map((b, i) => { const q = proj(w, [plotX(i), 0, .62]); return `<div style="position:absolute;left:${q.x.toFixed(1)}px;top:${(q.y + 6).toFixed(1)}px;transform:translateX(-50%);opacity:${a.toFixed(3)};white-space:nowrap;font:700 40px/1 Inter;color:${i < 2 ? '#ffc684' : '#eef1f6'};text-shadow:0 2px 10px rgba(0,0,0,.85),0 0 2px rgba(0,0,0,.9)">${b[3]}</div>`; }).join('');
  const at = (t, p, html, t0, t1, o = {}) => { const q = proj(w, p), x = q.x + (o.dx || 0), y = q.y + (o.dy || 0);
    return o.bare ? lockup(html, x, y, { a: vis(t, t0, t1), anchor: o.anchor || 'cb', size: o.size || 36, shadow: .75 }) : card(html, x, y, { a: vis(t, t0, t1), anchor: o.anchor || 'cb', dark: true, size: o.size || 36 }); };   // bare: a dimension note set on the scene, no box
  const shot = (id, t0, t1, path, ov) => ({ id, t0, t1, world: w, frame(t) { const st = state(t); const c = path(t); st.c = c; return { cam: c, dof: { focus: c.p.distanceTo(c.l), aperture: .00028, maxblur: .005 }, shadow: true }; },
    ov: t => { const q = t < 517.45 ? qAt(t) : (t < T.its + .6 ? 0 : qAt(t)); return ov(t, q); } });

  // sound: an open field at blue hour; the quarters advance as a time-lapse; lock-in is a deadbolt; the gap is measured with a rule
  window.SFX = [{ t: 471.59, kind: 'room', world: 'wind_overcast', until: 527.57, gain: .35 }, { t: 474.5, kind: 'stamp', gain: .2 },
    { t: T.mid, kind: 'timelapse', dur: Math.max(1, T.half + .2 - T.mid), gain: .3 }, { t: T.r61 - .2, kind: 'glow', dur: 1.2, gain: .22 },
    { t: 494.3, kind: 'cut_soft', gain: .22 }, { t: T.trade + .4, kind: 'slide_far', dur: .9, gain: .3 }, { t: T.trade + 1.6, kind: 'slide_far', dur: .9, gain: .3 }, { t: T.lock - .1, kind: 'deadbolt', gain: .3 },
    { t: 505.13, kind: 'cut_soft', gain: .22 }, { t: T.meas - .6, kind: 'rule_click', gain: .25 },
    { t: 517.45, kind: 'cut_soft', gain: .22 }, { t: T.its + .6, kind: 'timelapse', dur: Math.max(1, T.trip + .4 - T.its - .6), gain: .3 },
    { t: 527.57, kind: 'cut_soft', gain: .22 }, { t: 527.57, kind: 'room', world: 'site_morning', until: 550.4, gain: .32 },
    { t: T.r3, kind: 'slide_far', dur: 1.1, gain: .22 }, { t: T.p31, kind: 'slide_far', dur: 1.1, gain: .22 }, { t: T.p46, kind: 'slide_far', dur: 1.1, gain: .22 }, { t: T.far - .2, kind: 'pen', dur: 1.0, gain: .2 }];
  return { shots: [
    shot('l1', 471.59, 479.6, l1, (t, q) => badges(['M'], vis(t, 471.8, null), true) + credit(CR, vis(t, 472.0, null) * .95, true) + stamp(t, q, 474.5, 475.0) +
      card(`under 4% · end of 2021 · ${fig('almost two-thirds', 46)}`, 960, 150, { a: vis(t, T.two, null), anchor: 'ct', dark: true })),
    shot('l1b', 479.6, 494.3, l1b, (t, q) => badges(['M'], 1, true) + credit(CR, .95, true) + stamp(t, q, 0) + plotNames(t, vis(t, 479.0, null)) +
      card(`under 4% · end of 2021 · ${fig('almost two-thirds', 46)}`, 960, 150, { a: vis(t, 0, T.mid - .2), anchor: 'ct', dark: true }) +
      card(`under 4% · mid-2026 · ${fig('about half', 46)}`, 960, 150, { a: vis(t, T.half, null), anchor: 'ct', dark: true }) +
      at(t, [XB, 1.62, -1.0], `new purchase loans ${fig('≈ 6.1%', 48)}<br>${small('end of 2025', 34)}`, T.r61 - .1, null, { size: 40 })),
    shot('l2', 494.3, 505.13, l2, (t, q) => badges(['M', 'MD'], 1, true) + credit(CR, .95, true) +
      at(t, [XR(4.5) - .3, H3 + .06, 1.5], `at ${fig('3%', 40)}`, T.trade + .4, null, { size: 30 }) + at(t, [XR(4.5) + .3, H6 + .06, 1.5], `at ${fig('6%', 40)}`, T.trade + 1.6, null, { size: 30 }) +
      card(`same balance · 30-year fixed · ${fig('monthly payment', 44)}`, 960, 150, { a: vis(t, T.trade + 1.0, null), anchor: 'ct', dark: true })),
    shot('l3', 505.13, 517.45, l3, (t, q) => badges(['M', 'I'], 1, true) + credit(CR, .95, true) + stamp(t, q, 0) + plotNames(t, 1) +
      at(t, [(XR(Q[Q.length - 1].AVE_INTRATE) + XB) / 2, .1, .6], `rate gap · ${fig('measured', 40)}`, T.meas - .4, null, { size: 32 }) +
      card(`homes kept off the market · <i>inferred</i>`, 960, 150, { a: vis(t, T.inf - .3, null), anchor: 'ct', dark: true, size: 36 })),
    shot('l4', 517.45, 527.57, l4, (t, q) => badges(['M'], 1, true) + credit(CR, .95, true) + stamp(t, q, 0) +
      card(`outstanding mortgages at 6% or more · ${fig('7.8%', 44)} → ${fig('22.5%', 44)}<br>${small('share of all loans outstanding · 2021 Q4 to 2026 Q2', 30, .85)}`, 1848, 170, { a: vis(t, T.trip - .2, null), anchor: 'rt', dark: true }) +
      card(`more than ${fig('1 in 5', 44)}`, 1848, 310, { a: vis(t, T.five - .2, null), anchor: 'rt', dark: true })),
    shot('l5', 527.57, 550.4, l5, (t, q) => badges(['MD'], vis(t, 527.8, null), true) + credit(CR5, vis(t, 528.0, null) * .95, true) +
      routes.map((r, i) => at(t, [r.x, .1 + cols[i].col.scale.y + .08, GZ], i === 0 ? `${fig('2025', 44)}` : r.name, [T.y20, T.r3, T.p31, T.p46][i], null, { size: 38 })).join('') +
      [[1, `payment<br>${fig('−31%', 44)}`], [2, `payment<br>${fig('−31%', 44)}`], [3, `pay<br>${fig('+46%', 44)}`]].map(([i, s]) => at(t, [routes[i].x + .42, .06 + (i < 3 ? (PH * S25 / 100 + PH * S20 / 100) / 2 : PH * (1 + S25 / S20) / 2), GZ + .1], s, T.far + .4, null, { anchor: 'lc', size: 30, bare: true, dx: 16 })).join('') +
      at(t, [cols[0].g.position.x - .3, .06 + PH * S20 / 100, GZ + .26], `2020 · ${fig('27%', 40)}<br>${small('of full-time pay', 26, .85)}`, T.y20 + .4, null, { anchor: 'rc', dx: -10, size: 32 }) +
      at(t, [cols[0].g.position.x + .3, .06 + PH * S25 / 100, GZ + .26], `2025<br>${fig('40%', 44)}`, T.y20 + .4, null, { anchor: 'lc', dx: 10, size: 30 }) +
      card(`<div>${fig('a different measure', 46)}</div><div style="margin-top:6px">the payment as a share of ${fig('one median full-time worker’s pay', 38)}</div>` +
        `<div style="margin-top:8px">${small('not household income, as on the walls (20.5% in 2020, 28% in 2025)', 28, .85)}</div>`, 72, 118, { a: vis(t, 528.3, T.none - .35), anchor: 'lt', dark: true, size: 32 }) +
      card(`what it would take · ${fig('none is a forecast', 44)}`, 72, 118, { a: vis(t, T.none - .1, T.far - .3), anchor: 'lt', dark: true }) +
      card(`how far away 2020 is · ${fig('none is a forecast', 44)}`, 72, 118, { a: vis(t, T.far, null), anchor: 'lt', dark: true })),
  ] };
}
