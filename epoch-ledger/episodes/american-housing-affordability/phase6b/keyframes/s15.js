// w13: one lot, one tripod, twenty years. The camera never moves; the light is the calendar.
// 2005 hard noon sun, a framing crew tilting up a wall; 2011 low overcast, a bare slab gone to weeds;
// 2025 clear morning, a half-built frame in house wrap and one carpenter back on site.
// The figures sit on the builder's chalkboard on the lot (Census Bureau, New Residential Construction).
// Units: 1 = 10 cm; ground y = 0; slab top y = 3; deck top y = 4.
import { THREE, std, mesh, box, rbox, contact, noiseTex, woodTex, tex, rng, peep, sunLight, grad } from './lib.js';
import { house } from './s12.js';

const lum = () => std({ map: woodTex('#c9a774', { seed: 5, rep: [1, 4], grain: 60, dark: [70, 45, 20] }), roughness: .8 });
// a stud wall in its own frame: along +x from 0 to len, rising +y to h; openings [[x0, x1, sillY, headY]]
function studWall(len, h, open = [], mat) { const g = new THREE.Group(), t = .4, d = 1.4;
  box(len, t, d, mat, len / 2, t / 2, 0, g); box(len, t, d, mat, len / 2, h - t / 2, 0, g); box(len, t, d, mat, len / 2, h - t * 1.5, 0, g);
  for (let x = .2; x <= len - .2 + 1e-6; x += 4) { const o = open.find(([a, b]) => x > a && x < b); if (o) continue; box(t, h - 3 * t, d, mat, x, h / 2 - t / 2, 0, g); }
  box(t, h - 3 * t, d, mat, len - .2, h / 2 - t / 2, 0, g);
  for (const [a, b, sill, head] of open) { box(b - a, 1.6, d, mat, (a + b) / 2, head + .8, 0, g); if (sill > 0) box(b - a, t, d, mat, (a + b) / 2, sill, 0, g);
    for (const x of [a + .2, b - .2]) box(t, h - 3 * t, d, mat, x, h / 2 - t / 2, 0, g); }
  return g; }
function wrapTex() { return tex(512, 256, (c, w, h) => { const r = rng(9); c.fillStyle = '#eef0f1'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 2500; i++) { c.fillStyle = r() < .5 ? 'rgba(0,0,0,.04)' : 'rgba(255,255,255,.3)'; c.fillRect(r() * w, r() * h, 3, 1); }
  c.strokeStyle = 'rgba(120,130,140,.35)'; c.lineWidth = 3; for (let y = 64; y < h; y += 128) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); } }, [3, 1]); }
// the chalkboard on two posts at the front of the lot
function chalkboard(lines) { const g = new THREE.Group(); const post = std({ map: woodTex('#7a6146', { seed: 3, rep: [1, 2] }), roughness: .85 });
  for (const x of [-11.5, 11.5]) box(1.2, 26, 1.2, post, x, 13, 0, g);
  const t = tex(1400, 700, (c, w, h) => { c.fillStyle = '#26302c'; c.fillRect(0, 0, w, h); const r = rng(4);
    for (let i = 0; i < 9000; i++) { c.fillStyle = `rgba(230,235,230,${r() * .05})`; c.fillRect(r() * w, r() * h, 6 + r() * 30, 1.5); }   // old erasures
    c.textBaseline = 'top'; c.fillStyle = '#f1efe6'; let y = 70;
    for (const L of lines) { c.font = `${L.w || 700} ${L.s}px Inter`; c.fillStyle = L.c || '#f1efe6'; c.fillText(L.t, 70, y); y += L.s * 1.22 + (L.g || 0); }
    c.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 26000; i++) { c.fillStyle = `rgba(0,0,0,${r() * .35})`; c.fillRect(r() * w, r() * h, 2, 2); } });   // chalk grain
  const back = tex(8, 8, (c, w, h) => { c.fillStyle = '#26302c'; c.fillRect(0, 0, w, h); });
  box(24, 12, .8, std({ map: woodTex('#8a6c4c', { seed: 6, rep: [2, 1] }), roughness: .8 }), 0, 19, -.1, g);
  mesh(new THREE.PlaneGeometry(22.4, 11.2), std({ color: '#ffffff', map: back, roughness: .95 }), 0, 19, .32, g);
  mesh(new THREE.PlaneGeometry(22.4, 11.2), std({ map: t, transparent: true, roughness: .95 }), 0, 19, .34, g);
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } }); return g; }

// 6B site props: a pickup, a roll-off dumpster, a gang box, a step ladder, a compressor with its hose
const HAT = (f) => ({ hat: { fill: f } });
function pickup(scene, x, z, ry, col) { const g = new THREE.Group(), body = std({ color: col, metalness: .5, roughness: .35 }), dark = std({ color: '#1d2024', roughness: .5 });
  rbox(15, 4.2, 7, .6, body, 0, 4.2, 0, g); rbox(6.4, 4, 6.6, .8, body, 2.6, 8, 0, g); rbox(6.0, 3.0, 6.8, .4, std({ color: '#2c3a46', roughness: .1, metalness: .6 }), 2.6, 8.3, 0, g);
  for (const sx of [-4.6, 4.6]) for (const sz of [-3.5, 3.5]) { const w = mesh(new THREE.CylinderGeometry(1.6, 1.6, 1.2, 20), dark, sx, 1.6, sz, g); w.rotation.x = Math.PI / 2; }
  box(7.6, .4, 6.4, dark, -3.6, 6.2, 0, g); g.position.set(x, 0, z); g.rotation.y = ry; scene.add(g); contact(18, 10, .5, scene, x, .05, z); return g; }
function dumpster(scene, x, z, ry, col, fill = true) { const g = new THREE.Group(), m = std({ color: col, metalness: .4, roughness: .6 });
  box(22, 1, 9, m, 0, .5, 0, g); for (const sz of [-4.3, 4.3]) box(22, 6, .4, m, 0, 3.5, sz, g); for (const sx of [-10.8, 10.8]) box(.4, 6, 9, m, sx, 3.5, 0, g);
  if (fill) { const r = rng(5); const L = std({ color: '#b89a6a', roughness: .9 }); for (let i = 0; i < 18; i++) { const b = box(6 + r() * 6, .5, .9, L, (r() - .5) * 16, 5 + r() * 2.5, (r() - .5) * 6, g); b.rotation.set(r() - .5, r() * 3, r() - .5); } }
  g.position.set(x, 0, z); g.rotation.y = ry; scene.add(g); contact(26, 13, .45, scene, x, .05, z); return g; }
function gangBox(scene, x, y, z) { const g = new THREE.Group(); rbox(5, 3, 2.6, .2, std({ color: '#c9a227', metalness: .5, roughness: .5 }), 0, 1.5, 0, g);
  box(5.1, .3, 2.7, std({ color: '#2a2a2a' }), 0, 3, 0, g); g.position.set(x, y, z); scene.add(g); contact(6, 4, .4, scene, x, y + .02, z); return g; }
function ladder(scene, x, y, z, ry) { const g = new THREE.Group(), m = std({ color: '#d7d9dc', metalness: .8, roughness: .35 });
  for (const s of [-1, 1]) { const rl = box(.4, 16, .5, m, s * 2, 8, 2, g); rl.rotation.x = .18; const bk = box(.4, 16, .5, m, s * 2, 8, -2, g); bk.rotation.x = -.18; }
  for (let i = 1; i < 6; i++) box(4, .3, .9, m, 0, i * 2.7, 2 - i * .48, g); box(4.6, .5, 2.4, std({ color: '#e0b23a' }), 0, 16, 0, g);
  g.position.set(x, y, z); g.rotation.y = ry; scene.add(g); return g; }

export async function buildLot(S, { year }) { const { scene } = S, r = rng(year);
  const Y = { 2005: { sky: [[0, '#4f86c6'], [.6, '#9fc3e6'], [1, '#dfeaf2']], lawn: '#5f7e3e', fog: '#c9dbea' },
              2011: { sky: [[0, '#8d949b'], [.6, '#a9aeb2'], [1, '#c4c6c6']], lawn: '#6d7150', fog: '#b6babc' },
              2025: { sky: [[0, '#7fa6cf'], [.6, '#c7d6df'], [1, '#f1dcc0']], lawn: '#6a8a46', fog: '#e0dccf' } }[year];
  scene.background = grad(Y.sky); scene.fog = new THREE.Fog(Y.fog, 260, 900);
  const lawn = tex(512, 512, (c, w, h) => { c.fillStyle = Y.lawn; c.fillRect(0, 0, w, h); for (let i = 0; i < 24000; i++) { c.fillStyle = r() < .5 ? 'rgba(20,35,10,.25)' : 'rgba(200,210,150,.12)'; c.fillRect(r() * w, r() * h, 1, 3); } }, [40, 40]);
  mesh(new THREE.PlaneGeometry(2400, 2400).rotateX(-Math.PI / 2), std({ map: lawn, roughness: 1 }), 0, 0, 0, scene);
  // street and curb in the foreground, sidewalk
  mesh(new THREE.PlaneGeometry(1200, 40).rotateX(-Math.PI / 2), std({ map: noiseTex('#4a4c50', { n: 20000, amp: 14, rep: [30, 1] }), roughness: .9 }), 0, .04, 112, scene);
  box(1200, 1, 2, std({ color: '#9a968e', roughness: .95 }), 0, .5, 91, scene);
  mesh(new THREE.PlaneGeometry(1200, 12).rotateX(-Math.PI / 2), std({ map: noiseTex('#a8a49b', { n: 9000, amp: 10, rep: [60, 1] }), roughness: .95 }), 0, .03, 82, scene);
  // the lot: graded dirt and the slab
  const dirt = std({ map: noiseTex(year === 2011 ? '#7d7059' : '#8a7355', { n: 30000, amp: 20, rep: [4, 4], seed: 7 }), roughness: 1 });
  mesh(new THREE.CircleGeometry(68, 48).rotateX(-Math.PI / 2), dirt, 0, .05, 6, scene);
  box(82, 3, 62, std({ map: noiseTex('#a9a59d', { n: 12000, amp: 12, rep: [2, 2] }), roughness: .95 }), 0, 1.5, 0, scene);
  // neighbours finished long ago (daytime: windows unlit)
  for (const [x, z, sd] of [[-150, -14, 21], [150, -8, 22], [-300, -20, 23], [300, -12, 24]]) { const h = house({ wall: ['#d6cbbf', '#c9d0d6', '#e0d4bd', '#bfc8c4'][sd % 4], seed: sd, lit: 0 }); h.scale.setScalar(2.4); h.position.set(x, 0, z); scene.add(h); }
  // a tree by the right-hand neighbour (fuller over the years)
  const leaf = std({ map: noiseTex(year === 2011 ? '#4c5a36' : '#3f6131', { n: 9000, amp: 22, rep: [2, 2] }), roughness: 1, flatShading: true });
  box(2.4, 30, 2.4, std({ map: woodTex('#5a4636', { seed: 2, rep: [1, 2] }), roughness: .9 }), 92, 15, -30, scene);
  const tr = rng(3); const k = { 2005: .8, 2011: .9, 2025: 1.15 }[year]; for (let i = 0; i < 10; i++) mesh(new THREE.IcosahedronGeometry((9 + tr() * 6) * k, 1), leaf, 92 + (tr() - .5) * 26 * k, 36 + tr() * 14 * k, -30 + (tr() - .5) * 20, scene);
  const L = lum(), H = 24;
  if (year !== 2011) box(82, 1, 62, std({ map: woodTex('#c8ad84', { seed: 8, rep: [4, 3], grain: 30 }), roughness: .85 }), 0, 3.5, 0, scene);   // subfloor deck
  if (year === 2005) {
    const back = studWall(82, H, [[30, 46, 9, 19]], L); back.position.set(-41, 4, -30.3); scene.add(back);
    const left = studWall(60, H, [[18, 30, 9, 19]], L); left.rotation.y = -Math.PI / 2; left.position.set(-40.3, 4, -30); scene.add(left);
    // the front wall being tilted up from the deck
    const front = studWall(56, H, [[8, 20, 9, 19], [30, 40, 0, 20]], L); const piv = new THREE.Group(); piv.position.set(-24, 4, 30); piv.rotation.x = -.95; front.position.set(0, 0, 0); piv.add(front); scene.add(piv);
    const brace = box(.5, 1.2, 28, L, 18, 12, 18, scene); brace.rotation.x = .6;
    for (let i = 0; i < 6; i++) box(36, .9, 1.6, L, 22, 5.5 + i * 1.0, 50 + (i % 2) * .2, scene);   // lumber stack
    for (const x of [-22, 6]) { box(10, .6, 1.8, L, x, 7, 44, scene); for (const s of [-1, 1]) for (const z of [-1, 1]) { const lg = box(.5, 7, .5, L, x + s * 4, 3.5, 44 + z * .6, scene); lg.rotation.z = s * .12; } }   // sawhorses
    // the 2005 crew in hard hats and hi-vis (kit safety gear drawn in the artist's line weight), feet on the deck boards
    const a = await peep('carp_shirt-3', 17.6, { gear: { hat: { fill: '#f2c230' }, vest: { over: '#d0d4cf', fill: '#d8e23c' } } }); a.position.set(-14, 4, 26); scene.add(a);
    const b = await peep('carp2_resting-1', 17.2, { gear: { hat: { fill: '#f4f1ea' }, vest: { over: '#8b4a3a', fill: '#f08a24' } } }); b.position.set(6, 4, 24); scene.add(b);
    const c = await peep('carp_walking-2', 17.4, { flip: true, gear: HAT('#f2c230') }); c.position.set(40, 0, 52); scene.add(c);
    const d = await peep('mason_shirt-3', 17.4, { flip: true, gear: { hat: { fill: '#e8742a' }, vest: { over: '#7d6a52', fill: '#d8e23c' } } }); d.position.set(-31, 4, -14); scene.add(d);
    pickup(scene, 56, -6, -1.2, '#b7bcc2'); dumpster(scene, 34, -46, .1, '#2f6a8a'); gangBox(scene, -30, 4, 14); ladder(scene, 22, 4, -18, .4);
    const hose = []; for (let i = 0; i <= 30; i++) { const t = i / 30; hose.push(new THREE.Vector3(-30 + t * 26, 4.2 + Math.sin(t * 9) * .1, 14 + Math.sin(t * 6) * 4 + t * 8)); }
    mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(hose), 80, .18, 6), std({ color: '#c0392b', roughness: .6 }), 0, 0, 0, scene);
    sunLight(scene, { dir: [-.15, -1, -.35], color: '#fff6e6', intensity: 4.2, aim: [0, 0, 10], span: 90, map: 4096 });
    scene.add(new THREE.HemisphereLight('#bcd6f2', '#8a7a60', .9));
  }
  if (year === 2011) {
    // the slab gone to weeds: tufts in the cracks, rebar stubs, a puddle, a silt fence sagging at the front
    const weed = std({ color: '#6f7a3e', roughness: 1, side: THREE.DoubleSide });
    const tuft = (x, y, z, k) => { const n = 4 + Math.floor(r() * 4); for (let j = 0; j < n; j++) { const h = (2 + r() * 4) * k;
        const b = mesh(new THREE.ConeGeometry(.22 * k, h, 4), std({ color: ['#6f7a3e', '#8a8a4c', '#5d6a34', '#9a8f5a'][Math.floor(r() * 4)], roughness: 1 }), x + (r() - .5) * 1.2 * k, y + h / 2, z + (r() - .5) * 1.2 * k, scene);
        b.rotation.set((r() - .5) * .9, 0, (r() - .5) * .9); } };
    for (let i = 0; i < 150; i++) { const x = (r() - .5) * 130, z = (r() - .5) * 120 + 6; if (Math.abs(x) < 42 && Math.abs(z) < 32) continue; tuft(x, 0, z, 1 + r() * .5); }
    // on the slab: tufts along two cracks and the edges
    for (let i = 0; i < 26; i++) { const t = r(); tuft(-40 + t * 80, 3, -8 + Math.sin(t * 7) * 6, .8); }
    for (let i = 0; i < 14; i++) { const t = r(); tuft(10 + Math.sin(t * 5) * 4, 3, -30 + t * 60, .7); }
    for (let i = 0; i < 20; i++) { const sd = r() < .5 ? -1 : 1; tuft((r() - .5) * 80, 3, sd * (29 + r() * 1.5), .8); }
    const rebar = std({ color: '#7a4a2e', roughness: .7, metalness: .4 }); for (let i = 0; i < 18; i++) { const x = -40 + (i % 9) * 10, z = i < 9 ? -30 : 30; mesh(new THREE.CylinderGeometry(.2, .2, 5, 6), rebar, x, 5.5, z, scene); }
    mesh(new THREE.CircleGeometry(9, 32).rotateX(-Math.PI / 2), std({ color: '#7c8790', roughness: .08, metalness: .2 }), 12, 3.06, 8, scene);
    for (let x = -36; x <= 36; x += 12) box(.4, 6, .4, std({ color: '#5b4a38' }), x, 3, 46, scene);
    const fence = mesh(new THREE.PlaneGeometry(72, 4.5, 12, 1), std({ color: '#2b2b2b', roughness: .9, side: THREE.DoubleSide }), 0, 3.6, 46, scene); const fp = fence.geometry.attributes.position; for (let i = 0; i < fp.count; i++) fp.setY(i, fp.getY(i) - Math.sin(fp.getX(i) / 12 * Math.PI) ** 2 * .9 - (fp.getX(i) > 10 ? 1.2 : 0)); fence.geometry.computeVertexNormals();
    dumpster(scene, 34, -46, .1, '#6b6255', false);                       // the empty, rusting roll-off left behind
    const tarp = mesh(new THREE.PlaneGeometry(14, 6, 8, 3), std({ color: '#3d5a6e', roughness: .9, side: THREE.DoubleSide }), -30, 3.4, 8, scene); tarp.rotation.x = -Math.PI / 2 + .08; tarp.rotation.z = .4;
    sunLight(scene, { dir: [.3, -1, -.2], color: '#d9dde0', intensity: .55, aim: [0, 0, 10], span: 90, map: 2048 }).shadow.radius = 12;
    scene.add(new THREE.HemisphereLight('#c9ced3', '#6c6a5e', 2.0));
  }
  if (year === 2025) {
    const back = studWall(82, H, [[30, 46, 9, 19]], L); back.position.set(-41, 4, -30.3); scene.add(back);
    const left = studWall(60, H, [[18, 30, 9, 19]], L); left.rotation.y = -Math.PI / 2; left.position.set(-40.3, 4, -30); scene.add(left);
    const right = studWall(60, H, [[24, 36, 9, 19]], L); right.rotation.y = -Math.PI / 2; right.position.set(40.3, 4, -30); scene.add(right);
    const front = studWall(82, H, [[12, 24, 9, 19], [36, 45, 0, 20], [56, 68, 9, 19]], L); front.position.set(-41, 4, 30.3); scene.add(front);
    // house wrap on the back and left walls, and the left half of the front
    const wm = std({ map: wrapTex(), roughness: .75, side: THREE.DoubleSide });
    mesh(new THREE.PlaneGeometry(82, H), wm, 0, 4 + H / 2, -31.1, scene);
    const lw = mesh(new THREE.PlaneGeometry(60, H), wm, -41.1, 4 + H / 2, 0, scene); lw.rotation.y = -Math.PI / 2;
    mesh(new THREE.PlaneGeometry(30, H), wm, -26, 4 + H / 2, 31.1, scene);
    // roof trusses: the first half set, the rest stacked on the deck
    const truss = () => { const g = new THREE.Group(); const sp = 64, rise = 18; const chord = box(sp, .5, 1.2, L, 0, 0, 0, g);
      for (const s of [-1, 1]) { const rf = box(Math.hypot(sp / 2, rise) + 2, .5, 1.2, L, s * sp / 4, rise / 2, 0, g); rf.rotation.z = -s * Math.atan2(rise, sp / 2); }
      for (const x of [-16, 0, 16]) box(.4, rise * (1 - Math.abs(x) / 32), 1.2, L, x, rise * (1 - Math.abs(x) / 32) / 2, 0, g); return g; };
    for (let i = 0; i < 6; i++) { const t = truss(); t.rotation.y = Math.PI / 2; t.position.set(-38 + i * 4, 4 + H + .3, 0); scene.add(t); }
    for (let i = 0; i < 5; i++) box(30, .9, 1.6, L, 18, 5 + i * 1.0, 50 + (i % 2) * .2, scene);
    const a = await peep('carp_walking-2', 17.4, { gear: HAT('#f2c230') }); a.position.set(-4, 0, 44); scene.add(a);
    pickup(scene, 56, -6, -1.2, '#7a2f2a'); gangBox(scene, 20, 4, 14); ladder(scene, -26, 4, 22, -.3);
    sunLight(scene, { dir: [1, -.42, -.35], color: '#ffd9ab', intensity: 3.6, aim: [0, 0, 10], span: 110, map: 4096 });
    scene.add(new THREE.HemisphereLight('#cfe0f0', '#8f7f66', .75));
  }
  const board = chalkboard({ 2005: [{ t: '2005', s: 170, w: 800 }, { t: '1.72 million', s: 150, w: 700 }, { t: 'the comparison year', s: 84, w: 600, c: '#d9dccf' }],
                             2011: [{ t: '2011', s: 170, w: 800 }, { t: '431,000', s: 150, w: 700 }, { t: '−75% vs 2005', s: 96, w: 700, c: '#f0c9a0' }],
                             2025: [{ t: '2025', s: 170, w: 800 }, { t: '940,000', s: 150, w: 700 }, { t: '−45% vs 2005 · not a target', s: 84, w: 700, c: '#f0c9a0' }] }[year]);
  board.scale.setScalar(1.3); board.position.set(-24, 0, 84); board.rotation.y = .22; scene.add(board); contact(36, 8, .3, scene, -24, .06, 84);
  // locked tripod
  S.camera.position.set(30, 30, 178); S.camera.lookAt(-25, 15, 14);
}
