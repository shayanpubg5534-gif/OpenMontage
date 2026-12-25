// Phase 8 · LAY · Act 1, sequence E: "It isn't the same house" (115.7 to 170.4 s), on the locked Revision 5.1 narration.
// A house laid out at full size, the way builders set one out: a graded building pad at early morning, batter boards
// at the corners, mason's lines between them. Units: 1 = 1 foot (this world only).
//   e1 115.7 "New homes grew from about fifteen hundred and sixty square feet in 1981": yellow lines are run board to
//            board around 1,560 sq ft of floor area (52 × 30 ft, laid out on one level). "to over 2,500 by 2014": pink
//            lines slide outward along the same boards to 2,500 sq ft (62.5 × 40 ft); the camera comes down to eye
//            height inside the strings.
//   e2 131.1 "They've been shrinking since": the pink lines ease inward a little (no figure: none is narrated). "price
//            per square foot … nearly 38%": one square foot is staked out with orange line at the centre; its tag.
//   e3 142.3 Crane up over the lot: a strapped lumber delivery (1, cost to build), the lot pins and boundary line
//            (2, land), the street edge with its sign (3, competition). Numbered stencil plates stay for chapter 5.
//   e4 157.5 Push to the front stake: the price tag from the 1981 desk (price in years of household income), 2.7 for
//            1970, turned over to 4.8 for 2025.
// Figures: Census Bureau, Characteristics of New Housing; New Residential Sales; CPS ASEC H-5. No people.
import { THREE, world, postChain, camPath, ease, ease3, sm, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, wfindEnd, K, breathe } from '../../phase7/anim/rt.js';
import { std, mesh, box, rbox, contact, paper, paperTex, rng, noiseTex, woodTex, sunLight } from '../../phase6b/keyframes/lib.js';

const SFX = [];
const W1 = (k, w, n = 0) => wfind(k, w, n), W1e = (k, w, n = 0) => wfindEnd(k, w, n);
const CARD = 'position:absolute;background:rgba(250,246,238,.93);border-radius:10px;box-shadow:0 4px 18px rgba(30,30,40,.16);padding:12px 20px 14px;color:#1d2430';
const lead = (ax, ay, bx, by, a, col = '#2a2f3a') => a > .001 ? `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;opacity:${a.toFixed(3)}"><path d="M${ax} ${ay} L${bx} ${by}" stroke="${col}" stroke-width="3" fill="none"/><circle cx="${ax}" cy="${ay}" r="7" fill="${col}"/></svg>` : '';
const onScreen = (q, m = 40) => q.z < 1 && q.x > -m && q.x < 1920 + m && q.y > -m && q.y < 1080 + m;
const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const ctex = (c, rep) => { const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8; if (rep) { T.wrapS = T.wrapT = THREE.RepeatWrapping; T.repeat.set(...rep); } return T; };

export default async function () {
  await document.fonts.load('800 60px Inter'); await document.fonts.load('600 40px Inter'); await document.fonts.load('800 60px Fraunces');
  const w = await world({ fov: 34, exposure: .9, envIntensity: .35 });
  const sc = w.scene;
  // dawn sky and haze
  const SK = cv(16, 512), sg = SK.getContext('2d'), gr = sg.createLinearGradient(0, 0, 0, 512);
  gr.addColorStop(0, '#7f9cc0'); gr.addColorStop(.55, '#c9cdd2'); gr.addColorStop(.8, '#f0cfa8'); gr.addColorStop(1, '#f4dcc0'); sg.fillStyle = gr; sg.fillRect(0, 0, 16, 512);
  sc.background = ctex(SK); sc.fog = new THREE.Fog('#e6d6c2', 160, 520);

  // ───────── ground: the graded pad (smooth, blade-marked, tire-tracked) inside rough ground and weeds ─────────
  const PC = cv(2048, 2048), pg = PC.getContext('2d'), r = rng(11);
  pg.fillStyle = '#b39573'; pg.fillRect(0, 0, 2048, 2048);
  for (let i = 0; i < 60000; i++) { const v = (r() - .5) * 40; pg.fillStyle = v > 0 ? `rgba(255,240,220,${v / 255})` : `rgba(40,25,10,${-v / 255})`; pg.fillRect(r() * 2048, r() * 2048, 2 + r() * 3, 2); }
  for (let i = 0; i < 70; i++) { pg.strokeStyle = `rgba(90,65,40,${.02 + r() * .03})`; pg.lineWidth = 6 + r() * 10; const y = r() * 2048; pg.beginPath(); pg.moveTo(0, y); pg.bezierCurveTo(700, y + (r() - .5) * 60, 1400, y + (r() - .5) * 60, 2048, y + (r() - .5) * 40); pg.stroke(); }   // grader blade passes
  for (const x0 of [300, 395]) { pg.strokeStyle = 'rgba(70,50,30,.07)'; pg.lineWidth = 26; pg.beginPath(); pg.moveTo(x0, 2048); pg.bezierCurveTo(x0 + 160, 1500, x0 + 420, 1100, x0 + 900, 760); pg.stroke(); }  // tire tracks
  for (let i = 0; i < 5000; i++) { const g0 = 90 + r() * 70; pg.fillStyle = `rgba(${g0 + 14},${g0 + 4},${g0 - 8},.55)`; const s2 = .8 + r() * 1.8; pg.beginPath(); pg.arc(r() * 2048, r() * 2048, s2, 0, 7); pg.fill(); }   // pebbles
  const pad = mesh(new THREE.PlaneGeometry(130, 130), std({ map: ctex(PC), roughness: .96 }), 0, 0, 0, sc); pad.rotation.x = -Math.PI / 2; pad.castShadow = false;
  const rough = mesh(new THREE.PlaneGeometry(1200, 1200), std({ map: noiseTex('#8f8358', { n: 30000, amp: 26, size: 3, seed: 5, rep: [60, 60] }), roughness: 1 }), 0, -.05, 0, sc); rough.rotation.x = -Math.PI / 2; rough.castShadow = false;
  // weeds: tufts around the pad, instanced blades
  { const geo = new THREE.ConeGeometry(.12, 1.4, 3), mat = std({ color: '#6f7a43', roughness: 1 }), N = 4200, im = new THREE.InstancedMesh(geo, mat, N), M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(); let k = 0;
    while (k < N) { const x = (r() - .5) * 300, z = (r() - .5) * 300; if (Math.abs(x) < 66 && Math.abs(z) < 66) continue; if (z > 48 && z < 80) continue; e.set((r() - .5) * .5, r() * 6, (r() - .5) * .5); q.setFromEuler(e);
      const s = .6 + r() * 1.3; M.compose(V(x, .6 * s, z), q, V(s, s, s)); im.setMatrixAt(k++, M); } im.castShadow = true; im.receiveShadow = true; sc.add(im); }
  // the street: a curb and asphalt along the front of the lot, a gutter line; a distant tree line
  const asph = std({ map: noiseTex('#4b4c4f', { n: 40000, amp: 22, size: 2, seed: 8, rep: [40, 6] }), roughness: .9 }), conc = std({ map: noiseTex('#c9c4b8', { n: 8000, amp: 14, size: 2, seed: 4, rep: [30, 1] }), roughness: .85 });
  const road = mesh(new THREE.PlaneGeometry(1200, 30), asph, 0, .02, 66, sc); road.rotation.x = -Math.PI / 2; road.castShadow = false;
  box(1200, .55, 1.2, conc, 0, .27, 50.6, sc); const walk = mesh(new THREE.PlaneGeometry(1200, 5), conc, 0, .03, 47.5, sc); walk.rotation.x = -Math.PI / 2;
  { const TC = cv(4096, 512), tg = TC.getContext('2d'), rr = rng(23);
    const band = (col, base, amp, n, alpha) => { tg.fillStyle = col; tg.globalAlpha = alpha; for (let i = 0; i < n; i++) { const x = rr() * 4096, rad = 14 + rr() * amp, y = base - rr() * amp * 1.6; tg.beginPath(); tg.arc(x, y, rad, 0, 7); tg.fill(); tg.fillRect(x - rad * .9, y, rad * 1.8, 512 - y); } tg.globalAlpha = 1; };
    band('#9aa0a0', 300, 40, 700, .5); band('#7d8679', 340, 46, 900, .75); band('#5d6650', 380, 36, 900, .9); tg.fillStyle = '#5d6650'; tg.fillRect(0, 400, 4096, 112);
    for (let i = 0; i < 60; i++) { const x = rr() * 4096; tg.fillStyle = 'rgba(70,60,50,.5)'; tg.fillRect(x, 330 + rr() * 50, 3, 120); }
    const T = ctex(TC); T.wrapS = THREE.RepeatWrapping; T.repeat.set(2, 1);
    const cyl = new THREE.Mesh(new THREE.CylinderGeometry(420, 420, 70, 64, 1, true), new THREE.MeshBasicMaterial({ map: T, transparent: true, side: THREE.BackSide, fog: true, depthWrite: false }));
    cyl.position.set(0, 30, 0); sc.add(cyl); }

  // ───────── the layout: batter boards at the corners, mason's lines between them ─────────
  const F81 = [26, 15], F14 = [31.25, 20], FSH = [30.55, 19.6], BB = [37, 26], HL = 1.75;   // half sizes (ft); boards 5–6 ft outside 2014; line height
  const wood = std({ map: woodTex('#b08a5a', { seed: 3, rep: [1, 1], dark: [50, 30, 12] }), roughness: .8 });
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const cx = sx * BB[0], cz = sz * BB[1];
    // an L of two boards on three stakes, the boards' tops at line height
    for (const [x, z] of [[cx, cz], [cx - sx * 12, cz], [cx, cz - sz * 10]]) box(.3, HL + 1.3, .3, wood, x, (HL + 1.3) / 2 - .9, z, sc);
    box(12.6, .5, .12, wood, cx - sx * 6, HL - .25, cz + sz * .2, sc); box(.12, .5, 10.6, wood, cx + sx * .2, HL - .25, cz - sz * 5, sc); }
  // a line is a thin cylinder between two points (re-aimed each frame)
  const lineMat = c => new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: .22, roughness: .5 });
  const mkLine = (c, rad = .07) => { const m = new THREE.Mesh(new THREE.CylinderGeometry(rad, rad, 1, 6), lineMat(c)); m.castShadow = true; m.userData.noAO = true; sc.add(m); return m; };
  const aim = (m, a, b) => { const d = b.clone().sub(a), L = d.length(); m.visible = L > .01; if (!m.visible) return; m.position.copy(a).add(b).multiplyScalar(.5); m.scale.set(1, L, 1); m.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); };
  // four lines per rectangle: two along x (at ±hz), two along z (at ±hx), each running board to board
  const rectLines = c => [0, 1, 2, 3].map(() => mkLine(c));
  const Y81 = rectLines('#f2cf2e'), Y14 = rectLines('#ff4f9a'); Y14.forEach(m => { m.material.transparent = true; });
  function setRect(ls, hx, hz, grow = [1, 1, 1, 1], y = HL) { const ext = [BB[0] + .2, BB[1] + .2];
    const seg = [[V(-ext[0], y, hz), V(ext[0], y, hz)], [V(ext[0], y, -hz), V(-ext[0], y, -hz)], [V(hx, y, ext[1]), V(hx, y, -ext[1])], [V(-hx, y, -ext[1]), V(-hx, y, ext[1])]];
    seg.forEach(([a, b], i) => aim(ls[i], a, a.clone().lerp(b, grow[i]))); }
  // the floor area under each rectangle: marking-paint tint on the dirt
  const tint = (c, o) => { const m = mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, depthWrite: false }), 0, .06, 0, sc); m.rotation.x = -Math.PI / 2; m.castShadow = m.receiveShadow = false; return m; };
  const A81 = tint('#f5d64a', .0), A14 = tint('#ff6aa8', .0); A14.position.y = .05;
  // corner hubs where the 1981 lines cross
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) box(.25, .9, .25, wood, sx * F81[0], .45, sz * F81[1], sc);
  // one square foot at the centre: four little stakes and orange line, with its tag
  const sq = new THREE.Group(); sc.add(sq); const sqL = [0, 1, 2, 3].map(() => { const m = mkLine('#ff7a1a', .03); sq.add(m); return m; });
  const sqS = [[-.5, -.5], [.5, -.5], [.5, .5], [-.5, .5]].map(([x, z]) => box(.09, .7, .09, wood, x, .35, z, sq));
  const sqTagT = paperTex(760, 380, [{ t: 'price per sq ft', size: 52, weight: 600, color: '#5b4a36' }, { t: '+38%', size: 120, weight: 800, color: '#b4441a', gap: 4 }, { t: '2020 to 2025', size: 50, weight: 700, color: '#2b1e12', gap: 4 }], { pad: 30, bg: '#d9c9a6', hole: [700, 50], seed: 5 });
  const sqTag = paper(sqTagT, .9, .45, { curl: .02 }); sq.add(sqTag); sqTag.position.set(.55, .5, .62); sqTag.rotation.set(-.5, -.3, 0);

  // ───────── the three causes: lumber delivery (1), lot pins and boundary (2), street edge and sign (3) ─────────
  const lumber = new THREE.Group(); sc.add(lumber); lumber.position.set(-50, 0, -6); lumber.rotation.y = .12;
  const lw = std({ map: woodTex('#d2b07c', { seed: 6, rep: [3, 1], dark: [40, 25, 10] }), roughness: .75 });
  for (let i = 0; i < 3; i++) box(.35, .35, 5, wood, -6 + i * 6, .18, 0, lumber);
  for (let y = 0; y < 8; y++) for (let x = 0; x < 9; x++) box(16, .15 * 1.0 + .2, .45, lw, 0, .45 + y * .36, -2 + x * .5, lumber);
  const strapM = std({ color: '#3a3f46', metalness: .6, roughness: .4 }); for (const x of [-5, 0, 5]) { box(.1, 3.1, 4.7, strapM, x, 1.75, 0, lumber).material = strapM; }
  // sawhorse and bucket by the stack (human scale without people)
  const sh = new THREE.Group(); sc.add(sh); sh.position.set(-40, 0, 6); sh.rotation.y = .5; box(4, .3, .3, wood, 0, 2.4, 0, sh);
  for (const sx of [-1.6, 1.6]) for (const sz of [-1, 1]) { const l = box(.22, 2.5, .22, wood, sx, 1.2, sz * .35, sh); l.rotation.x = sz * .25; }
  mesh(new THREE.CylinderGeometry(.55, .5, 1.2, 18), std({ color: '#e8e2d4', roughness: .6 }), -42, .6, 9, sc);
  // lot pins (rebar with pink caps) and a white boundary line around the lot
  const LOT = [[-46, -44], [46, -44], [46, 46], [-46, 46]];
  const pinCap = std({ color: '#ff3d8b', roughness: .5 }), pins = LOT.map(([x, z]) => { const g = new THREE.Group(); sc.add(g); g.position.set(x, 0, z); mesh(new THREE.CylinderGeometry(.06, .06, 1.6, 6), strapM, 0, .8, 0, g); mesh(new THREE.CylinderGeometry(.2, .2, .25, 10), pinCap, 0, 1.6, 0, g); return g; });
  const bnd = LOT.map(() => mkLine('#f6f4ee', .05));
  // the sign at the street edge
  const sign = new THREE.Group(); sc.add(sign); sign.position.set(30, 0, 47); sign.rotation.y = -.35;
  box(.35, 7, .35, wood, -2.2, 3.5, 0, sign); box(.35, 7, .35, wood, 2.2, 3.5, 0, sign);
  const sgT = paperTex(900, 520, [{ t: 'NEW HOME', size: 120, weight: 800, color: '#26303c' }, { t: 'for sale', size: 70, weight: 600, color: '#5a6470', gap: 6 }], { pad: 50, bg: '#f2efe6', border: '#26303c', seed: 2 });
  const sgP = mesh(new THREE.PlaneGeometry(5.2, 3.0), std({ map: sgT, roughness: .7 }), 0, 5.2, .2, sign);
  // stencil plates on short stakes: 1, 2, 3 (they stay for chapter 5)
  const plateTex = n => { const c = cv(400, 400), g = c.getContext('2d'); g.fillStyle = '#e9e4d8'; g.fillRect(0, 0, 400, 400); g.strokeStyle = '#2b2f36'; g.lineWidth = 16; g.strokeRect(14, 14, 372, 372);
    g.fillStyle = '#2b2f36'; g.font = '800 300px Inter'; g.textAlign = 'center'; g.fillText(String(n), 200, 310); g.fillStyle = '#e9e4d8'; g.fillRect(186, 60, 28, 300 * 0); return ctex(c); };
  const plates = [[-40, 2.5, 3.5], [-46, 2.5, 40], [22, 2.5, 46]].map(([x, s, z], i) => { const g = new THREE.Group(); sc.add(g); g.position.set(x, 0, z); box(.3, 4.2, .3, wood, 0, 2.1, 0, g);
    const p = mesh(new THREE.PlaneGeometry(s, s), std({ map: plateTex(i + 1), roughness: .6, metalness: .2 }), 0, 4.2, .2, g); g.rotation.y = .25; g.scale.setScalar(0.001); return g; });
  // the front stake and its price tag (1970 on the face, 2025 on the back)
  const stake = new THREE.Group(); sc.add(stake); stake.position.set(5, 0, 24.5); box(.35, 3.4, .35, wood, 0, 1.7, 0, stake);
  const flag = mesh(new THREE.PlaneGeometry(.35, 1.6, 6, 1), new THREE.MeshStandardMaterial({ color: '#ff6a1a', side: THREE.DoubleSide, roughness: .7 }), .22, 2.5, 0, stake);
  const fg = flag.geometry.attributes.position, f0 = Float32Array.from(fg.array);
  const tagF = paperTex(760, 400, [{ t: 'price · 1970', size: 58, weight: 600, color: '#5b4a36' }, { t: '2.7 yrs of income', size: 84, weight: 800, color: '#2b1e12', gap: 6 }, { t: 'household income', size: 44, weight: 600, color: '#6a5a46', gap: 6 }], { pad: 34, bg: '#d9c9a6', hole: [700, 52], seed: 21 });
  const tagB = paperTex(760, 400, [{ t: 'price · 2025', size: 58, weight: 600, color: '#4c5866' }, { t: '4.8 yrs of income', size: 84, weight: 800, color: '#26303c', gap: 6 }, { t: 'household income', size: 44, weight: 600, color: '#5a6470', gap: 6 }], { pad: 34, bg: '#bfc8d0', hole: [700, 52], seed: 22 });
  const tag = new THREE.Group(); stake.add(tag); tag.position.set(0, 3.0, .25);
  const tgF = mesh(new THREE.PlaneGeometry(1.9, 1.0), std({ map: tagF, roughness: .8 }), -.85, -.55, 0, tag), tgB = mesh(new THREE.PlaneGeometry(1.9, 1.0), std({ map: tagB, roughness: .8 }), -.85, -.55, -.01, tag); tgB.rotation.y = Math.PI;
  tgB.position.x = -.85;
  const twine = mkLine('#b9a27a', .015);

  // ───────── light: low sun from the front left, long shadows, a cool sky fill ─────────
  const sun = sunLight(sc, { dir: [.62, -.32, -.6], color: '#ffd3a0', intensity: 3.4, aim: [0, 0, 0], span: 95, map: 4096, bias: -.0003 });
  sc.add(new THREE.HemisphereLight('#b9c8de', '#6a5240', .42));
  postChain(w, { ao: .8, aoRadius: 1.2, bloom: .18, radius: .5, threshold: .9, dof: { focus: 120, aperture: .0002, maxblur: .006 }, vignette: .3, split: ['#4f6a8a', '#ffd9a8', .06] });

  // ───────── timing ─────────
  const T0 = K('c1_05.1').s - .2, tSame = W1('c1_05.1', 'same'), tPlaces = W1e('c1_05.1', 'places.'), tFifteen = W1('c1_05.2', 'fifteen'), tFeet = W1e('c1_05.2', 'feet'), t1981 = W1('c1_05.2', '1981');
  const t2500 = W1('c1_05.2', '2,500'), t2014 = W1('c1_05.2', '2014.'), tE52 = K('c1_05.2').e;
  const tShrink = W1('c1_05.3', 'shrinking'), t2020 = W1('c1_05.3', '2020'), tPrice = W1('c1_05.3', 'price'), tSq = W1('c1_05.3', 'square'), t38 = W1('c1_05.3', '38%.'), tRose = W1('c1_05.3', 'rose'), tE53 = K('c1_05.3').e;
  const tBeyond = K('c1_06b.1').s, tBuild = W1('c1_06b.1', 'build,'), tLand = W1('c1_06b.1', 'land'), tComp = W1('c1_06b.1', 'competing'), tE6 = K('c1_06b.2').e;
  const tPay = K('c1_07.1').s, t27 = W1('c1_07.1', '2.7'), t1970 = W1('c1_07.1', '1970,'), t48 = W1('c1_07.1', '4.8'), t2025 = W1('c1_07.1', '2025.'), END = K('c1_08.1').s - .2;
  const grow81 = t => [0, 1, 2, 3].map(i => ease3(ramp(t, tFifteen - .2 + i * .38, tFifteen + .55 + i * .38)));
  const out14 = t => ease3(ramp(t, t2500 - .15, t2500 + 1.1)), in14 = t => ease(ramp(t, tShrink - .05, tShrink + 1.6));
  const rect14 = t => { const k = out14(t), s = in14(t); return [lerp(lerp(F81[0], F14[0], k), FSH[0], s), lerp(lerp(F81[1], F14[1], k), FSH[1], s)]; };
  const sqK = t => ease(ramp(t, tSq - .45, tSq + .25)), plateK = (t, a) => ease3(ramp(t, a - .1, a + .4));
  const flipK = t => ease3(ramp(t, t48 - .15, t48 + .45));
  SFX.push({ t: T0, kind: 'room', world: 'site_morning', until: END + .3, gain: .8 }, { t: T0, kind: 'cut_soft', gain: .5 });
  for (let i = 0; i < 4; i++) SFX.push({ t: tFifteen - .2 + i * .38, kind: 'unroll', dur: .75, gain: .22 });
  SFX.push({ t: t2500 - .15, kind: 'unroll', dur: 1.2, gain: .3 }, { t: t2014 + .1, kind: 'whoosh', dur: 2.6, gain: .2 }, { t: tShrink - .05, kind: 'unroll', dur: 1.5, gain: .15 });
  for (let i = 0; i < 4; i++) SFX.push({ t: tSq - .45 + i * .12, kind: 'thud', gain: .25 });
  SFX.push({ t: tRose - .05, kind: 'tag_swing', dur: 1.1, gain: .4 }, { t: tBeyond - .1, kind: 'whoosh', dur: 3.2, gain: .22 });
  for (const a of [tBuild, tLand, tComp]) SFX.push({ t: a - .05, kind: 'thud', gain: .45 });
  SFX.push({ t: tPay - .2, kind: 'whoosh', dur: 2.2, gain: .2 }, { t: t48 - .15, kind: 'tag_swing', dur: 1.1, gain: .6 });

  // ───────── cameras ─────────
  const E0 = { p: [-46, 7.5, 64], l: [0, 1.5, 4], fov: 36 }, E1a = { p: [-6, 96, 80], l: [0, 0, 5], fov: 36 }, E1b = { p: [16, 76, 62], l: [2, 0, 2], fov: 36 };
  const E1c = { p: [-17, 5.4, 11], l: [12, 3.0, -6], fov: 40 }, E1d = { p: [-10, 5.2, 5.6], l: [18, 3.0, -9], fov: 40 };
  const E2a = { p: [3.2, 6.4, 8.0], l: [0, .2, .2], fov: 34 }, E2b = { p: [2.0, 4.4, 5.2], l: [.1, .25, .2], fov: 30 };
  const E3a = { p: [40, 64, 98], l: [-8, 0, 8], fov: 40 }, E3b = { p: [33, 60, 92], l: [-8, 0, 8], fov: 40 };
  const E4a = { p: [9.6, 4.6, 34.5], l: [3.3, 2.3, 24.5], fov: 30 }, E4b = { p: [7.9, 4.0, 31.6], l: [4.5, 2.4, 24.6], fov: 27 };
  const D0 = t2014 - .1;
  const UP = tFifteen - .5; const cams = [camPath([{ t: T0, ...E0 }, { t: tSame + .4, p: [-42, 8.5, 58], l: [0, 1.5, 4], fov: 36 }, { t: UP, ...E1a }], { in: false }), camPath([{ t: UP, ...E1a }, { t: D0, ...E1b }], { in: false, out: false }),
    camPath([{ t: D0, ...E1b }, { t: D0 + 1.6, p: [-30, 34, 40], l: [4, 1, -2], fov: 38 }, { t: tE52 + .9, ...E1c }]),
    camPath([{ t: tE52 + .9, ...E1c }, { t: t2020 - .1, ...E1d }], { in: false, out: false }),
    camPath([{ t: t2020 - .1, ...E1d }, { t: tSq + .2, ...E2a }]), camPath([{ t: tSq + .2, ...E2a }, { t: tBeyond - .1, ...E2b }], { in: false, out: false }),
    camPath([{ t: tBeyond - .1, ...E2b }, { t: tBeyond + 1.0, p: [10, 22, 30], l: [0, 1, 0], fov: 36 }, { t: tBuild - .5, ...E3a }]), camPath([{ t: tBuild - .5, ...E3a }, { t: tPay - .2, ...E3b }], { in: false, out: false }),
    camPath([{ t: tPay - .2, ...E3b }, { t: t27 - .4, ...E4a }]), camPath([{ t: t27 - .4, ...E4a }, { t: END + .3, ...E4b }], { in: false, out: false })];
  const bnds = [T0, UP, D0, tE52 + .9, t2020 - .1, tSq + .2, tBeyond - .1, tBuild - .5, tPay - .2, t27 - .4];
  const cam = t => { let i = 0; while (i < cams.length - 1 && t >= bnds[i + 1]) i++; const c = cams[i](t); if ([1, 3, 5, 7, 9].includes(i)) c.p.add(breathe(t, i === 1 || i === 7 ? .08 : .01, 3)); return c; };

  const shot = { id: 'layout', t0: T0, t1: END + 1, world: w,
    frame(t) {
      setRect(Y81, F81[0], F81[1], grow81(t)); const [hx, hz] = rect14(t); const k14 = out14(t);
      Y14.forEach(m => { m.visible = k14 > .001; m.material.opacity = ease(ramp(t, t2500 - .15, t2500 + .35)); }); if (k14 > .001) setRect(Y14, hx, hz, [1, 1, 1, 1], HL + .04);
      { const fk = ease(ramp(t, tFifteen + 1.7, t2500 - .3)); A81.scale.set(Math.max(.001, 2 * F81[0] * fk), 2 * F81[1], 1); A81.position.x = -F81[0] * (1 - fk); A81.material.opacity = .2 * Math.min(...grow81(t)) * (fk > 0 ? 1 : 0); } A14.scale.set(2 * hx, 2 * hz, 1); A14.material.opacity = .14 * k14;
      const s = sqK(t); sq.visible = s > .001; sq.position.set(0, 0, 0); sqS.forEach(m => { m.scale.y = s; m.position.y = .35 * s; });
      const cs = [[-.5, -.5], [.5, -.5], [.5, .5], [-.5, .5]]; sqL.forEach((m, i) => { const a = cs[i], b = cs[(i + 1) % 4], k = ease(ramp(t, tSq + i * .12, tSq + .3 + i * .12)); aim(m, V(a[0], .55, a[1]), V(lerp(a[0], b[0], k), .55, lerp(a[1], b[1], k))); });
      { const dk = 1 - (1 - clamp((t - tRose + .1) / .38)) ** 3; sqTag.position.y = .5 + 1.3 * (1 - dk); } sqTag.visible = t > tRose - .1; sqTag.rotation.z = t > tRose - .1 ? .25 * Math.exp(-(t - tRose + .1) * 1.6) * Math.sin((t - tRose + .2) * 6) : 0;
      // causes
      [tBuild, tLand, tComp].forEach((a, i) => { const k = plateK(t, a); plates[i].scale.setScalar(Math.max(.001, k)); });
      const land = ease(ramp(t, tLand - .1, tLand + .8)); bnd.forEach((m, i) => { const a = LOT[i], b = LOT[(i + 1) % 4]; aim(m, V(a[0], 1.5, a[1]), V(lerp(a[0], b[0], land), 1.5, lerp(a[1], b[1], land))); });
      pins.forEach(p => p.scale.setScalar(.6 + .4 * land + .25 * Math.sin(Math.PI * ramp(t, tLand - .1, tLand + .5))));
      // the flagging tape on the front stake, and the price tag
      for (let i = 0; i < fg.count; i++) { const y = f0[3 * i + 1], xx = f0[3 * i]; const k = (y + .8) / 1.6; fg.setZ(i, .12 * Math.sin(t * 3.1 + y * 3) * (1 - k)); fg.setX(i, xx + .1 * (1 - k) * Math.sin(t * 2.3 + y)); } fg.needsUpdate = true;
      const fk = flipK(t), sw = t > t27 - .4 ? .05 * Math.sin(t * 1.4) : 0; tag.visible = t > tPay - .4; tag.rotation.y = Math.PI * fk + sw; tag.rotation.z = .06 * Math.sin(t * 1.1);
      aim(twine, stake.localToWorld(V(0, 3.15, .2)), tag.localToWorld(V(-.2, -.15, 0)));
      const c = cam(t), d = v => c.p.distanceTo(V(...v));
      const focus = t < UP - .3 ? d([0, 1.5, 4]) : t < tE52 + .5 ? d([0, 0, 0]) : t < t2020 ? d([10, 2, -4]) : t < tBeyond ? d([0, .4, 0]) : t < tPay - .2 ? d([-2, 0, 4]) : d([4.2, 2.5, 24.7]);
      const ap = (t > UP - .3 && t < tE52 + .5) || (t > tBeyond && t < tPay - .2) ? .0002 : .0007;
      return { cam: c, dof: { focus, aperture: ap }, grade: { sh: '#4f6a8a', hi: '#ffd9a8', sp: .06, vig: .3 }, exposure: .9, shadow: true };
    },
    ov(t) {
      let h = '';
      const B = t < tBeyond ? [['M', 'IL'], 'Census Bureau: Characteristics of New Housing · median floor area of new single-family homes; median sales price per sq ft']
        : t < tPay - .3 ? [['C'], 'Concept: three things a new home’s price reflects'] : [['M'], 'Census Bureau: New Residential Sales; CPS ASEC H-5 · median new home price ÷ median household income'];
      const segA = t < tBeyond ? vis(t, T0 + .4, tBeyond - .35) : t < tPay - .3 ? vis(t, tBeyond, tPay - .65) : vis(t, tPay - .3);
      h += badges(B[0], segA) + credit(B[1], segA);
      const sA = vis(t, tSame - .1, tFifteen - .55);
      if (sA > .001) h += `<div style="${CARD};left:96px;top:${236 + 10 * (1 - sA)}px;opacity:${sA}"><div style="font:800 44px/1.2 Inter">floor area at full size</div><div style="font:600 40px/1.25 Inter;color:#4c5866">laid out on one level · 1 ft = 1 ft</div></div>`;
      const a81 = vis(t, tFifteen - .05, tShrink - .3), a14 = vis(t, t2500 - .05, t2020 + .2), shA = ease(ramp(t, tShrink - .05, tShrink + .45));
      const P81 = proj(w, [-F81[0], HL, F81[1]]), [hx, hz] = rect14(t), P14 = proj(w, [hx, HL, hz]);
      if (a81 > .001) h += `<div style="${CARD};left:96px;top:${236 + 10 * (1 - a81)}px;opacity:${a81};border-left:12px solid #e2b81c"><div style="font:800 64px/1 Fraunces;color:#2b1e12">1981</div><div style="font:700 44px/1.25 Inter;margin-top:6px">about 1,560 sq ft</div></div>`;
      if (a14 > .001) h += `<div style="${CARD};right:96px;top:${236 + 10 * (1 - a14)}px;opacity:${a14};border-left:12px solid #ff4f9a"><div style="font:800 64px/1 Fraunces;color:#2b1e12">2014</div><div style="font:700 44px/1.25 Inter;margin-top:6px">over 2,500 sq ft</div><div style="overflow:hidden;max-height:${70 * shA}px;opacity:${shA}"><div style="font:600 40px/1.3 Inter;color:#4c5866;margin-top:6px">smaller since then</div></div></div>`;
      const Psq = proj(w, [.55, .9, .6]), qA = vis(t, t38 - .1, tBeyond + .3);
      if (qA > .001 && onScreen(Psq)) h += `<div style="${CARD};right:96px;top:${236 + 10 * (1 - qA)}px;opacity:${qA};border-left:12px solid #ff7a1a"><div style="font:600 40px/1.2 Inter;color:#4c5866">median price per sq ft</div><div style="font:800 72px/1.05 Fraunces;color:#b4441a">+38%</div><div style="font:700 40px/1.2 Inter">2020 to 2025</div></div>`;
      // the three causes, beside their plates
      [[tBuild, '1 · cost to build', 'lumber, labor, materials'], [tLand, '2 · land', 'the lot under it'], [tComp, '3 · competition', 'buyers for the homes available']].forEach(([a, l1, l2], i) => {
        const P = proj(w, plates[i].localToWorld(V(0, 5.6, 0))), A = vis(t, a - .05, tPay - .6) * (onScreen(P) ? 1 : 0);
        const cx = clamp(P.x - 150, 96, 1420), cy = clamp(P.y - 200, 236, 680); if (A > .001) h += lead(P.x, P.y, cx + 60, cy + 104, A) + `<div style="${CARD};left:${cx}px;top:${cy + 10 * (1 - A)}px;opacity:${A};white-space:nowrap"><div style="font:800 44px/1.15 Inter">${l1}</div><div style="font:600 36px/1.25 Inter;color:#4c5866">${l2}</div></div>`; });
      const bA = vis(t, K('c1_06b.2').s + 1.4, tPay - .6);
      if (bA > .001) h += `<div style="${CARD};left:50%;transform:translateX(-50%);bottom:190px;opacity:${bA}"><div style="font:700 42px/1.2 Inter">the film returns to each</div></div>`;
      // e4: the tag's reading as a card for the phone
      const r70 = vis(t, t27 - .05), r25 = vis(t, t48 + .1);
      if (r70 > .001) h += `<div style="${CARD};left:96px;top:${236 + 10 * (1 - r70)}px;opacity:${r70};background:rgba(246,236,214,.95);color:#2b1e12">
        <div style="font:600 36px/1.2 Inter;color:#6a4a2a">median new home<br>in years of household income</div>
        <div style="display:flex;gap:40px;margin-top:8px"><div><div style="font:800 40px/1.2 Inter;color:#7a3f12">1970</div><div style="font:800 72px/1 Fraunces;color:#7a3f12">2.7</div></div>
        <div style="opacity:${r25}"><div style="font:800 40px/1.2 Inter;color:#26303c">2025</div><div style="font:800 72px/1 Fraunces;color:#26303c">4.8</div></div></div></div>`;
      return h;
    } };
  window.SFX = SFX;
  return { shots: [shot] };
}
