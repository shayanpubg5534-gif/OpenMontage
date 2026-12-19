// Phase 7 animated version of phase6b/keyframes/s15.js (w13: one lot, one tripod, twenty years).
// All three years are built into one world so time can change the lot in place: the stud walls come apart and go back
// up stud by stud, the deck is lifted and relaid plank by plank, weeds grow and are cut, the dumpster rusts, trucks
// come and go in time-lapse jumps, and the light moves from hard 2005 noon to 2011 overcast to a clear 2025 morning.
// The chalkboard is a live canvas: figures are chalked on their words and wiped between years.
// Units: 1 = 10 cm; ground y = 0; slab top y = 3; deck top y = 4.
import { THREE, std, mesh, box, rbox, contact, noiseTex, woodTex, tex, rng, peep } from '../../phase6b/keyframes/lib.js';
import { house } from '../../phase6b/keyframes/s12.js';

const lum = () => std({ map: woodTex('#c9a774', { seed: 5, rep: [1, 4], grain: 60, dark: [70, 45, 20] }), roughness: .8 });
// a stud wall whose pieces can be revealed in build order (bottom plate, studs left to right, headers, top plates)
function studWall(len, h, open = [], mat) { const g = new THREE.Group(), t = .4, d = 1.4;
  box(len, t, d, mat, len / 2, t / 2, 0, g); box(len, t, d, mat, len / 2, h - t / 2, 0, g); box(len, t, d, mat, len / 2, h - t * 1.5, 0, g);
  for (let x = .2; x <= len - .2 + 1e-6; x += 4) { const o = open.find(([a, b]) => x > a && x < b); if (o) continue; box(t, h - 3 * t, d, mat, x, h / 2 - t / 2, 0, g); }
  box(t, h - 3 * t, d, mat, len - .2, h / 2 - t / 2, 0, g);
  for (const [a, b, sill, head] of open) { box(b - a, 1.6, d, mat, (a + b) / 2, head + .8, 0, g); if (sill > 0) box(b - a, t, d, mat, (a + b) / 2, sill, 0, g);
    for (const x of [a + .2, b - .2]) box(t, h - 3 * t, d, mat, x, h / 2 - t / 2, 0, g); }
  const parts = [...g.children].sort((p, q) => (Math.round(p.position.y) - Math.round(q.position.y)) || (p.position.x - q.position.x));
  g.userData.set = k => { const n = Math.round(k * parts.length); parts.forEach((p, i) => p.visible = i < n); g.visible = n > 0; };
  return g; }
function wrapTex() { return tex(512, 256, (c, w, h) => { const r = rng(9); c.fillStyle = '#eef0f1'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 2500; i++) { c.fillStyle = r() < .5 ? 'rgba(0,0,0,.04)' : 'rgba(255,255,255,.3)'; c.fillRect(r() * w, r() * h, 3, 1); }
  c.strokeStyle = 'rgba(120,130,140,.35)'; c.lineWidth = 3; for (let y = 64; y < h; y += 128) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); } }, [3, 1]); }

// the chalkboard: a live canvas. state = { old: [lines], erase: 0..1, lines: [{t, s, w, c, p}], under: 0..1 }
function chalkboard() { const g = new THREE.Group(); const post = std({ map: woodTex('#7a6146', { seed: 3, rep: [1, 2] }), roughness: .85 });
  for (const x of [-11.5, 11.5]) box(1.2, 26, 1.2, post, x, 13, 0, g);
  const W = 1400, H = 700, r = rng(4);
  const base = document.createElement('canvas'); base.width = W; base.height = H; { const c = base.getContext('2d'); c.fillStyle = '#26302c'; c.fillRect(0, 0, W, H);
    for (let i = 0; i < 9000; i++) { c.fillStyle = `rgba(230,235,230,${r() * .05})`; c.fillRect(r() * W, r() * H, 6 + r() * 30, 1.5); } }
  const grain = document.createElement('canvas'); grain.width = W; grain.height = H; { const c = grain.getContext('2d'); for (let i = 0; i < 26000; i++) { c.fillStyle = `rgba(0,0,0,${r() * .35})`; c.fillRect(r() * W, r() * H, 2, 2); } }
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const ctx = cv.getContext('2d');
  const layer = document.createElement('canvas'); layer.width = W; layer.height = H; const lc = layer.getContext('2d');
  const T = new THREE.CanvasTexture(cv); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8;
  box(24, 12, .8, std({ map: woodTex('#8a6c4c', { seed: 6, rep: [2, 1] }), roughness: .8 }), 0, 19, -.1, g);
  mesh(new THREE.PlaneGeometry(22.4, 11.2), std({ map: T, roughness: .95 }), 0, 19, .32, g);
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  const yOf = (lines, i) => { let y = 70; for (let k = 0; k < i; k++) y += lines[k].s * 1.22 + (lines[k].g || 0); return y; };
  const text = (c, lines, prog) => { c.textBaseline = 'top'; lines.forEach((L, i) => { const p = prog ? prog(L) : 1; if (p <= 0) return; const y = yOf(lines, i);
      c.font = `${L.w || 700} ${L.s}px Inter`; const tw = c.measureText(L.t).width; c.save(); c.beginPath(); c.rect(60, y - 10, 10 + tw * p, L.s * 1.3); c.clip();
      c.fillStyle = L.c || '#f1efe6'; c.fillText(L.t, 70, y); c.restore(); }); };
  let key = '';
  g.userData.draw = st => { const k = JSON.stringify(st); if (k === key) return; key = k;
    ctx.globalCompositeOperation = 'source-over'; ctx.drawImage(base, 0, 0);
    if (st.old && st.erase < 1) { lc.clearRect(0, 0, W, H); text(lc, st.old); const ex = st.erase * (W + 200) - 100;
      // the wiped part leaves a faint smear; the rest of the old figures stay
      ctx.filter = 'blur(9px)'; ctx.globalAlpha = .018; ctx.drawImage(layer, 0, 0, Math.max(0, ex), H, 0, 0, Math.max(0, ex), H); ctx.globalAlpha = 1; ctx.filter = 'none';
      if (ex < W) ctx.drawImage(layer, Math.max(0, ex), 0, W - Math.max(0, ex), H, Math.max(0, ex), 0, W - Math.max(0, ex), H); }
    else if (st.old) { lc.clearRect(0, 0, W, H); text(lc, st.old); ctx.filter = 'blur(9px)'; ctx.globalAlpha = .018; ctx.drawImage(layer, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none'; }
    if (st.lines) text(ctx, st.lines, L => L.p);
    if (st.under > 0 && st.lines) { const i = st.lines.length - 1, L = st.lines[i], y = yOf(st.lines, i) + L.s * 1.18; ctx.font = `${L.w || 700} ${L.s}px Inter`;
      const tw = ctx.measureText(L.t).width; ctx.strokeStyle = '#f0c9a0'; ctx.lineWidth = 7; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(72, y); ctx.lineTo(72 + tw * st.under, y + 3 * st.under); ctx.stroke(); }
    ctx.globalCompositeOperation = 'destination-out'; ctx.drawImage(grain, 0, 0); ctx.globalCompositeOperation = 'destination-over'; ctx.fillStyle = '#26302c'; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'source-over'; T.needsUpdate = true; };
  return g; }

const HAT = (f) => ({ hat: { fill: f } });
function pickup(scene, x, z, ry, col) { const g = new THREE.Group(), body = std({ color: col, metalness: .5, roughness: .35 }), dark = std({ color: '#1d2024', roughness: .5 });
  rbox(15, 4.2, 7, .6, body, 0, 4.2, 0, g); rbox(6.4, 4, 6.6, .8, body, 2.6, 8, 0, g); rbox(6.0, 3.0, 6.8, .4, std({ color: '#2c3a46', roughness: .1, metalness: .6 }), 2.6, 8.3, 0, g);
  for (const sx of [-4.6, 4.6]) for (const sz of [-3.5, 3.5]) { const w = mesh(new THREE.CylinderGeometry(1.6, 1.6, 1.2, 20), dark, sx, 1.6, sz, g); w.rotation.x = Math.PI / 2; }
  box(7.6, .4, 6.4, dark, -3.6, 6.2, 0, g); g.position.set(x, 0, z); g.rotation.y = ry; scene.add(g); g.userData.c = contact(18, 10, .5, scene, x, .05, z); return g; }
function dumpster(scene, x, z, ry, col) { const g = new THREE.Group(), m = std({ color: col, metalness: .4, roughness: .6 });
  box(22, 1, 9, m, 0, .5, 0, g); for (const sz of [-4.3, 4.3]) box(22, 6, .4, m, 0, 3.5, sz, g); for (const sx of [-10.8, 10.8]) box(.4, 6, 9, m, sx, 3.5, 0, g);
  const fill = new THREE.Group(); g.add(fill); const r = rng(5); const L = std({ color: '#b89a6a', roughness: .9 }); for (let i = 0; i < 18; i++) { const b = box(6 + r() * 6, .5, .9, L, (r() - .5) * 16, 5 + r() * 2.5, (r() - .5) * 6, fill); b.rotation.set(r() - .5, r() * 3, r() - .5); }
  g.position.set(x, 0, z); g.rotation.y = ry; scene.add(g); g.userData = { c: contact(26, 13, .45, scene, x, .05, z), m, fill }; return g; }
function gangBox(scene, x, y, z) { const g = new THREE.Group(); rbox(5, 3, 2.6, .2, std({ color: '#c9a227', metalness: .5, roughness: .5 }), 0, 1.5, 0, g);
  box(5.1, .3, 2.7, std({ color: '#2a2a2a' }), 0, 3, 0, g); g.position.set(x, y, z); scene.add(g); g.userData.c = contact(6, 4, .4, scene, x, y + .02, z); return g; }
function ladder(scene, x, y, z, ry) { const g = new THREE.Group(), m = std({ color: '#d7d9dc', metalness: .8, roughness: .35 });
  for (const s of [-1, 1]) { const rl = box(.4, 16, .5, m, s * 2, 8, 2, g); rl.rotation.x = .18; const bk = box(.4, 16, .5, m, s * 2, 8, -2, g); bk.rotation.x = -.18; }
  for (let i = 1; i < 6; i++) box(4, .3, .9, m, 0, i * 2.7, 2 - i * .48, g); box(4.6, .5, 2.4, std({ color: '#e0b23a' }), 0, 16, 0, g);
  g.position.set(x, y, z); g.rotation.y = ry; scene.add(g); return g; }
const vis = (o, v) => { o.visible = v; if (o.userData && o.userData.c) o.userData.c.visible = v; };

export async function buildW15(S) { const { scene } = S, r = rng(2005);
  // sky and fog are lerped by the test; the sky is a live gradient canvas
  const sky = document.createElement('canvas'); sky.width = 16; sky.height = 512; const skyT = new THREE.CanvasTexture(sky); skyT.colorSpace = THREE.SRGBColorSpace; scene.background = skyT;
  scene.fog = new THREE.Fog('#c9dbea', 260, 900);
  const setSky = (stops) => { const c = sky.getContext('2d'), g = c.createLinearGradient(0, 0, 0, 512); for (const [o, col] of stops) g.addColorStop(o, col); c.fillStyle = g; c.fillRect(0, 0, 16, 512); skyT.needsUpdate = true; };
  const lawnT = tex(512, 512, (c, w, h) => { c.fillStyle = '#5f7e3e'; c.fillRect(0, 0, w, h); for (let i = 0; i < 24000; i++) { c.fillStyle = r() < .5 ? 'rgba(20,35,10,.25)' : 'rgba(200,210,150,.12)'; c.fillRect(r() * w, r() * h, 1, 3); } }, [40, 40]);
  const lawnM = std({ map: lawnT, roughness: 1 }); mesh(new THREE.PlaneGeometry(2400, 2400).rotateX(-Math.PI / 2), lawnM, 0, 0, 0, scene);
  mesh(new THREE.PlaneGeometry(1200, 40).rotateX(-Math.PI / 2), std({ map: noiseTex('#4a4c50', { n: 20000, amp: 14, rep: [30, 1] }), roughness: .9 }), 0, .04, 112, scene);
  box(1200, 1, 2, std({ color: '#9a968e', roughness: .95 }), 0, .5, 91, scene);
  mesh(new THREE.PlaneGeometry(1200, 12).rotateX(-Math.PI / 2), std({ map: noiseTex('#a8a49b', { n: 9000, amp: 10, rep: [60, 1] }), roughness: .95 }), 0, .03, 82, scene);
  const dirt = std({ map: noiseTex('#8a7355', { n: 30000, amp: 20, rep: [4, 4], seed: 7 }), roughness: 1 });
  mesh(new THREE.CircleGeometry(68, 48).rotateX(-Math.PI / 2), dirt, 0, .05, 6, scene);
  box(82, 3, 62, std({ map: noiseTex('#a9a59d', { n: 12000, amp: 12, rep: [2, 2] }), roughness: .95 }), 0, 1.5, 0, scene);
  for (const [x, z, sd] of [[-150, -14, 21], [150, -8, 22], [-300, -20, 23], [300, -12, 24]]) { const h = house({ wall: ['#d6cbbf', '#c9d0d6', '#e0d4bd', '#bfc8c4'][sd % 4], seed: sd, lit: 0 }); h.scale.setScalar(2.4); h.position.set(x, 0, z); scene.add(h); }
  // the neighbour's tree: one crown group whose scale and colour follow the years
  const leafM = std({ map: noiseTex('#ffffff', { n: 9000, amp: 22, rep: [2, 2] }), color: '#3f6131', roughness: 1, flatShading: true });
  box(2.4, 30, 2.4, std({ map: woodTex('#5a4636', { seed: 2, rep: [1, 2] }), roughness: .9 }), 92, 15, -30, scene);
  const crown = new THREE.Group(); crown.position.set(92, 30, -30); scene.add(crown);
  { const tr = rng(3); for (let i = 0; i < 10; i++) mesh(new THREE.IcosahedronGeometry(9 + tr() * 6, 1), leafM, (tr() - .5) * 26, 6 + tr() * 14, (tr() - .5) * 20, crown); }
  const L = lum(), H = 24;
  // the subfloor deck as ten planks (laid front to back)
  const deckM = std({ map: woodTex('#c8ad84', { seed: 8, rep: [4, .3], grain: 30 }), roughness: .85 });
  const deck = []; for (let i = 0; i < 10; i++) deck.push(box(82, 1, 6.2, deckM, 0, 3.5, -27.9 + i * 6.2, scene));
  const setDeck = k => { const n = Math.round(k * deck.length); deck.forEach((p, i) => p.visible = i < n); };
  // walls shared by 2005 and 2025 (same footprint), and the 2005 front wall on its tilt-up pivot
  const back = studWall(82, H, [[30, 46, 9, 19]], L); back.position.set(-41, 4, -30.3); scene.add(back);
  const left = studWall(60, H, [[18, 30, 9, 19]], L); left.rotation.y = -Math.PI / 2; left.position.set(-40.3, 4, -30); scene.add(left);
  const front05 = studWall(56, H, [[8, 20, 9, 19], [30, 40, 0, 20]], L); const piv = new THREE.Group(); piv.position.set(-24, 4, 30); piv.rotation.x = -.95; piv.add(front05); scene.add(piv);
  const brace = box(.5, 1.2, 28, L, 18, 12, 18, scene); brace.rotation.x = .6;
  const stack05 = []; for (let i = 0; i < 6; i++) stack05.push(box(36, .9, 1.6, L, 22, 5.5 + i * 1.0, 50 + (i % 2) * .2, scene));
  const horses = new THREE.Group(); scene.add(horses); for (const x of [-22, 6]) { box(10, .6, 1.8, L, x, 7, 44, horses); for (const s of [-1, 1]) for (const z of [-1, 1]) { const lg = box(.5, 7, .5, L, x + s * 4, 3.5, 44 + z * .6, horses); lg.rotation.z = s * .12; } }
  const crewA = await peep('carp_shirt-3', 17.6, { gear: { hat: { fill: '#f2c230' }, vest: { over: '#d0d4cf', fill: '#d8e23c' } } }); crewA.position.set(-14, 4, 26); scene.add(crewA);
  const crewB = await peep('carp2_resting-1', 17.2, { gear: { hat: { fill: '#f4f1ea' }, vest: { over: '#8b4a3a', fill: '#f08a24' } } }); crewB.position.set(6, 4, 24); scene.add(crewB);
  const crewC = await peep('carp_walking-2', 17.4, { flip: true, gear: HAT('#f2c230') }); crewC.position.set(40, 0, 52); scene.add(crewC);
  const crewD = await peep('mason_shirt-3', 17.4, { flip: true, gear: { hat: { fill: '#e8742a' }, vest: { over: '#7d6a52', fill: '#d8e23c' } } }); crewD.position.set(-31, 4, -14); scene.add(crewD);
  const truck05 = pickup(scene, 56, -6, -1.2, '#b7bcc2'); const dump = dumpster(scene, 34, -46, .1, '#2f6a8a');
  const gang05 = gangBox(scene, -30, 4, 14); const lad05 = ladder(scene, 22, 4, -18, .4);
  const hp = []; for (let i = 0; i <= 30; i++) { const t = i / 30; hp.push(new THREE.Vector3(-30 + t * 26, 4.2 + Math.sin(t * 9) * .1, 14 + Math.sin(t * 6) * 4 + t * 8)); }
  const hose = mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(hp), 80, .18, 6), std({ color: '#c0392b', roughness: .6 }), 0, 0, 0, scene);
  // 2011: weeds as tufts that can grow and be cut, rebar stubs, a puddle, a sagging silt fence, a tarp
  const tufts = []; const R = rng(2011);
  const tuft = (x, y, z, k) => { const g = new THREE.Group(); g.position.set(x, y, z); scene.add(g); const n = 4 + Math.floor(R() * 4);
    for (let j = 0; j < n; j++) { const h = (2 + R() * 4) * k; const b = mesh(new THREE.ConeGeometry(.22 * k, h, 4), std({ color: ['#6f7a3e', '#8a8a4c', '#5d6a34', '#9a8f5a'][Math.floor(R() * 4)], roughness: 1 }), (R() - .5) * 1.2 * k, h / 2, (R() - .5) * 1.2 * k, g);
      b.rotation.set((R() - .5) * .9, 0, (R() - .5) * .9); b.castShadow = false; }
    g.userData.ph = R() * 6.28; g.userData.d = R(); tufts.push(g); };
  for (let i = 0; i < 150; i++) { const x = (R() - .5) * 130, z = (R() - .5) * 120 + 6; if (Math.abs(x) < 42 && Math.abs(z) < 32) continue; tuft(x, 0, z, 1 + R() * .5); }
  for (let i = 0; i < 26; i++) { const t = R(); tuft(-40 + t * 80, 3, -8 + Math.sin(t * 7) * 6, .8); }
  for (let i = 0; i < 14; i++) { const t = R(); tuft(10 + Math.sin(t * 5) * 4, 3, -30 + t * 60, .7); }
  for (let i = 0; i < 20; i++) { const sd = R() < .5 ? -1 : 1; tuft((R() - .5) * 80, 3, sd * (29 + R() * 1.5), .8); }
  const rebar = new THREE.Group(); scene.add(rebar); const rbM = std({ color: '#7a4a2e', roughness: .7, metalness: .4 }); for (let i = 0; i < 18; i++) mesh(new THREE.CylinderGeometry(.2, .2, 5, 6), rbM, -40 + (i % 9) * 10, 5.5, i < 9 ? -30 : 30, rebar);
  const puddle = mesh(new THREE.CircleGeometry(9, 32).rotateX(-Math.PI / 2), std({ color: '#7c8790', roughness: .08, metalness: .2, transparent: true, opacity: 0 }), 12, 3.06, 8, scene);
  const silt = new THREE.Group(); scene.add(silt); for (let x = -36; x <= 36; x += 12) box(.4, 6, .4, std({ color: '#5b4a38' }), x, 3, 46, silt);
  const fence = mesh(new THREE.PlaneGeometry(72, 4.5, 24, 1), std({ color: '#2b2b2b', roughness: .9, side: THREE.DoubleSide }), 0, 3.6, 46, silt);
  const fp = fence.geometry.attributes.position, f0 = Float32Array.from(fp.array);
  const sagFence = (t) => { for (let i = 0; i < fp.count; i++) { const x = f0[i * 3], y = f0[i * 3 + 1]; fp.setY(i, y - Math.sin(x / 12 * Math.PI) ** 2 * .9 - (x > 10 ? 1.2 : 0)); fp.setZ(i, Math.sin(t * 2.1 + x * .15) * .25 * (y > 0 ? 1 : .2)); } fp.needsUpdate = true; fence.geometry.computeVertexNormals(); };
  sagFence(0);
  const tarp = mesh(new THREE.PlaneGeometry(14, 6, 8, 3), std({ color: '#3d5a6e', roughness: .9, side: THREE.DoubleSide }), -30, 3.4, 8, scene); tarp.rotation.x = -Math.PI / 2 + .08; tarp.rotation.z = .4;
  // 2025: the right and front walls, house wrap, trusses, a smaller lumber stack, one carpenter, a red pickup
  const right = studWall(60, H, [[24, 36, 9, 19]], L); right.rotation.y = -Math.PI / 2; right.position.set(40.3, 4, -30); scene.add(right);
  const front25 = studWall(82, H, [[12, 24, 9, 19], [36, 45, 0, 20], [56, 68, 9, 19]], L); front25.position.set(-41, 4, 30.3); scene.add(front25);
  const wm = std({ map: wrapTex(), roughness: .75, side: THREE.DoubleSide });
  const wrapB = new THREE.Group(); wrapB.position.set(-41, 0, -31.1); scene.add(wrapB); mesh(new THREE.PlaneGeometry(82, H), wm, 41, 4 + H / 2, 0, wrapB);
  const wrapL = new THREE.Group(); wrapL.position.set(-41.1, 0, -30); wrapL.rotation.y = -Math.PI / 2; scene.add(wrapL); mesh(new THREE.PlaneGeometry(60, H), wm, 30, 4 + H / 2, 0, wrapL);
  const wrapF = new THREE.Group(); wrapF.position.set(-41, 0, 31.1); scene.add(wrapF); mesh(new THREE.PlaneGeometry(30, H), wm, 15, 4 + H / 2, 0, wrapF);
  const truss = () => { const g = new THREE.Group(); const sp = 64, rise = 18; box(sp, .5, 1.2, L, 0, 0, 0, g);
    for (const s of [-1, 1]) { const rf = box(Math.hypot(sp / 2, rise) + 2, .5, 1.2, L, s * sp / 4, rise / 2, 0, g); rf.rotation.z = -s * Math.atan2(rise, sp / 2); }
    for (const x of [-16, 0, 16]) box(.4, rise * (1 - Math.abs(x) / 32), 1.2, L, x, rise * (1 - Math.abs(x) / 32) / 2, 0, g); return g; };
  const trusses = []; for (let i = 0; i < 6; i++) { const t = truss(); t.rotation.y = Math.PI / 2; t.position.set(-38 + i * 4, 4 + H + .3, 0); scene.add(t); trusses.push(t); }
  const stack25 = []; for (let i = 0; i < 5; i++) stack25.push(box(30, .9, 1.6, L, 18, 5 + i * 1.0, 50 + (i % 2) * .2, scene));
  const carp = await peep('carp_walking-2', 17.4, { gear: HAT('#f2c230') }); carp.position.set(-4, 0, 44); scene.add(carp);
  const truck25 = pickup(scene, 56, -6, -1.2, '#7a2f2a'); const gang25 = gangBox(scene, 20, 4, 14); const lad25 = ladder(scene, -26, 4, 22, -.3);
  // one sun and one sky light, lerped between the years by the test
  const sun = new THREE.DirectionalLight('#fff6e6', 4.2); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096);
  Object.assign(sun.shadow.camera, { left: -110, right: 110, top: 110, bottom: -110, near: 1, far: 400 }); sun.shadow.bias = -.0004; sun.shadow.normalBias = .03;
  sun.target.position.set(0, 0, 10); scene.add(sun, sun.target);
  const hemi = new THREE.HemisphereLight('#bcd6f2', '#8a7a60', .9); scene.add(hemi);
  const board = chalkboard(); board.scale.setScalar(1.3); board.position.set(-24, 0, 84); board.rotation.y = .22; scene.add(board); contact(36, 8, .3, scene, -24, .06, 84);
  return { scene, setSky, lawnM, leafM, crown, deck, setDeck, back, left, piv, front05, brace, stack05, horses, crew: [crewA, crewB, crewC, crewD], truck05, dump, gang05, lad05, hose,
    tufts, rebar, puddle, silt, sagFence, tarp, right, front25, wrapB, wrapL, wrapF, trusses, stack25, carp, truck25, gang25, lad25, sun, hemi, board, vis };
}
