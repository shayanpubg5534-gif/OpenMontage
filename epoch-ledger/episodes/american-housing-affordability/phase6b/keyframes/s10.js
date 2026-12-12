// w8: the two walls. A modest brick house's front walk on an overcast day: a low garden wall with a gate at the sidewalk
// (getting in) and a second wall across the porch, the front door with its mail slot behind it (staying in). Neutral,
// era-less palette; bright overcast top light (a 'diagram light'). Units: 1 = 10 cm; ground y = 0; house front z = 0.
import { THREE, paperTex, paper, contact, sunLight, std, phys, mesh, box, rbox, tex, rng, noiseTex, woodTex, peep, grad, colonialHouse } from './lib.js';

export function brickTex(seed = 3, base = '#9a5a44', rep = [4, 2]) { const r = rng(seed);
  return tex(1024, 512, (c, w, h) => { c.fillStyle = '#b8b2a6'; c.fillRect(0, 0, w, h);
    for (let y = 0, k = 0; y < h; y += 32, k++) for (let x = -(k % 2) * 48; x < w; x += 96) { const v = (r() - .5) * 36;
      const col = new THREE.Color(base).offsetHSL((r() - .5) * .02, (r() - .5) * .08, v / 400); c.fillStyle = '#' + col.getHexString(); c.fillRect(x + 3, y + 3, 90, 26);
      c.fillStyle = 'rgba(0,0,0,.08)'; c.fillRect(x + 3, y + 23, 90, 6);
      for (let k2 = 0; k2 < 14; k2++) { c.fillStyle = `rgba(${r() < .5 ? '40,20,10' : '230,200,170'},.18)`; c.fillRect(x + 3 + r() * 88, y + 3 + r() * 24, 2, 2); } } }, rep); }
export const brickMat = (seed, base, rep) => { const t = brickTex(seed, base, rep); return std({ map: t, bumpMap: t, bumpScale: 3, roughness: .92 }); };
// buff limestone ashlar for the porch wall: a different material from the red gate wall, so the two never read as one
export function stoneMat(seed = 4, rep = [3, 2]) { const r = rng(seed);
  const t = tex(1024, 512, (c, w, h) => { c.fillStyle = '#a99c84'; c.fillRect(0, 0, w, h);
    for (let y = 0, k = 0; y < h; y += 64, k++) for (let x = -(k % 2) * 96; x < w; x += 192) { const col = new THREE.Color('#d8ccb0').offsetHSL((r() - .5) * .02, (r() - .5) * .05, (r() - .5) * .07);
      c.fillStyle = '#' + col.getHexString(); c.fillRect(x + 4, y + 4, 184, 56);
      for (let i = 0; i < 90; i++) { c.fillStyle = `rgba(${r() < .5 ? '90,80,60' : '255,250,235'},.16)`; c.fillRect(x + 4 + r() * 180, y + 4 + r() * 52, 2 + r() * 3, 2); } } }, rep);
  return std({ map: t, bumpMap: t, bumpScale: 2.5, roughness: .88 }); }
// the street around the lot: neighbours' houses, street trees, a curb and a parked car silhouette, so it is a place
export function suburb(scene, r) {
  for (const [x, z, ry, w, seed] of [[-66, -18, .0, '#e7e0cf', 3], [66, -18, 0, '#d9dfe0', 7], [-118, -8, .1, '#ece4d4', 9], [118, -8, -.1, '#e2d8c4', 11]]) {
    const h = colonialHouse({ wall: w, seed, lit: false, porchRoof: seed % 2 === 1 }); h.position.set(x, 0, z); h.rotation.y = ry; h.scale.setScalar(1.25); scene.add(h); }
  const bark = std({ color: '#5a4636', roughness: .95 }), leaf = [std({ color: '#5d7444', roughness: .9 }), std({ color: '#6f8550', roughness: .9 }), std({ color: '#4c6438', roughness: .9 })];
  for (const [x, z, s2] of [[-92, 50, 1.1], [40, 50, 1.0], [96, 44, 1.15], [-30, -34, .9], [30, -36, .95]]) { const t = new THREE.Group();
    mesh(new THREE.CylinderGeometry(.7, 1.0, 14, 10), bark, 0, 7, 0, t);
    for (let i = 0; i < 16; i++) { const b = mesh(new THREE.IcosahedronGeometry(3.6 + r() * 2.4, 1), leaf[i % 3], (r() - .5) * 10, 15 + r() * 9, (r() - .5) * 10, t); b.rotation.set(r(), r(), r()); }
    t.position.set(x, 0, z); t.scale.setScalar(s2); scene.add(t); contact(18, 18, .35, scene, x, .02, z); }
  box(300, .8, 1.0, std({ color: '#b7b3aa', roughness: .9 }), 0, .4, 39.5, scene);
  const hedgeM = std({ color: '#4f6a3c', roughness: .95 });
  for (const x of [-45, 45]) { const hg = new THREE.Group(); for (let i = 0; i < 9; i++) mesh(new THREE.IcosahedronGeometry(2.4 + r(), 1), hedgeM, (i - 4) * 2.6, 2 + r(), (r() - .5), hg); hg.position.set(x, 0, 27); scene.add(hg); }
}

export async function buildS10(S, { gateH = 9, porchH = 9, chalk = false, people = false, pw = 18 } = {}) {
  const { scene } = S, r = rng(10);
  scene.background = grad([[0, '#9fb8cf'], [.6, '#d6e0e6'], [1, '#eef0ec']]); scene.fog = new THREE.Fog('#dfe5e6', 110, 300);
  suburb(scene, r);
  // ground: muted lawn, a concrete path, the public sidewalk and a strip of street
  const lawn = tex(512, 512, (c, w, h) => { c.fillStyle = '#7f8f62'; c.fillRect(0, 0, w, h); for (let i = 0; i < 30000; i++) { const v = r(); c.fillStyle = v < .5 ? 'rgba(60,80,40,.25)' : 'rgba(170,180,120,.2)'; c.fillRect(r() * w, r() * h, 1, 3); } }, [16, 16]);
  mesh(new THREE.PlaneGeometry(300, 200).rotateX(-Math.PI / 2), std({ map: lawn, roughness: 1 }), 0, 0, 20, scene);
  const conc = noiseTex('#bdbab2', { n: 20000, amp: 16, size: 2, rep: [2, 8] });
  mesh(new THREE.PlaneGeometry(9, 22).rotateX(-Math.PI / 2), std({ map: conc, roughness: .95 }), 0, .03, 15, scene);
  for (let z = 5; z < 26; z += 4.4) box(9, .06, .12, std({ color: '#8f8b83' }), 0, .05, z, scene);
  mesh(new THREE.PlaneGeometry(300, 12).rotateX(-Math.PI / 2), std({ map: noiseTex('#c4c1b8', { n: 30000, amp: 14, size: 2, rep: [20, 1] }), roughness: .95 }), 0, .04, 33, scene);
  mesh(new THREE.PlaneGeometry(300, 40).rotateX(-Math.PI / 2), std({ map: noiseTex('#55575a', { n: 30000, amp: 18, size: 2, rep: [10, 2] }), roughness: .9 }), 0, .02, 59, scene);
  // the house: brick, white trim, a shallow gable, two windows and the door on a raised porch slab
  const brick = brickMat(3, '#9a5a44', [6, 3]);
  const trim = std({ color: '#f2f0ea', roughness: .6 });
  box(40, 26, 24, brick, 0, 13, -12, scene);
  const roofM = std({ map: noiseTex('#4a4846', { n: 20000, amp: 20, size: 3, rep: [6, 3] }), roughness: .9 });
  for (const s of [-1, 1]) { const rf = box(44, .8, 15.6, roofM, 0, 30.5, -12 + s * 6.4, scene); rf.rotation.x = s * .62; }
  const tri = new THREE.Shape(); tri.moveTo(-12, 0); tri.lineTo(12, 0); tri.lineTo(0, 8.6); tri.lineTo(-12, 0);
  for (const s of [-1, 1]) { const ge = mesh(new THREE.ShapeGeometry(tri), brick, s * 20.01, 26, -12, scene); ge.rotation.y = s * Math.PI / 2; }
  box(41, .8, 1.2, trim, 0, 26.2, .2, scene);
  const win = (x) => { box(7.4, 9.2, .5, trim, x, 15, .1, scene); box(6.4, 8.2, .3, std({ color: '#5d6a73', roughness: .15, metalness: .3 }), x, 15, .25, scene);
    box(.25, 8.2, .4, trim, x, 15, .35, scene); box(6.4, .25, .4, trim, x, 15, .35, scene); box(8.4, .5, 1.2, trim, x, 10.2, .5, scene); };
  win(-12); win(12);
  box(32, 2.0, 10, std({ map: conc, roughness: .9 }), 0, 1.0, 5, scene);                          // porch slab
  for (let i = 0; i < 2; i++) box(9, .66 * (i + 1), 1.4, std({ map: conc, roughness: .9 }), 0, .33 * (i + 1), 10.7 + (1 - i) * 1.4, scene);
  box(8.4, 18, .6, trim, 0, 11, .1, scene); const door = box(7, 16.6, .5, std({ color: '#2f4f5f', roughness: .5 }), 0, 10.3, .35, scene);
  box(3, .5, .3, std({ color: '#b9a77a', metalness: 1, roughness: .3 }), 0, 9.2, .65, scene);     // mail slot
  mesh(new THREE.SphereGeometry(.35, 12, 8), std({ color: '#b9a77a', metalness: 1, roughness: .3 }), 2.6, 9.8, .7, scene);
  // the porch wall (staying in) across the porch, and the gate wall (getting in) at the sidewalk with a timber gate
  const capM = std({ map: noiseTex('#c9c5bb', { n: 6000, amp: 12 }), roughness: .85 });
  const wall = (w, h, x, y, z, rep, mat, cap = capM) => { const m = box(w, h, 2, mat || brickMat(5 + w, '#a0604a', rep), x, y + h / 2, z, scene); box(w + .6, .6, 2.6, cap, x, y + h + .3, z, scene); return m; };
  const porchWall = wall(30, porchH, 0, 2.0, 9.0, null, stoneMat(4, [3, porchH / 8]), std({ color: '#6b6f72', roughness: .6 }));
  const gL = wall(26, gateH, -17.8, 0, 27, [3, gateH / 8]), gR = wall(26, gateH, 17.8, 0, 27, [3, gateH / 8]);
  for (const s of [-1, 1]) box(2.2, gateH + 2, 2.2, std({ map: brickTex(9, '#985844', [1, 1]), roughness: .9 }), s * 4.8, (gateH + 2) / 2, 27, scene);
  const gate = new THREE.Group(); const gw = std({ map: woodTex('#8a7a62', { seed: 4, rep: [1, 1], dark: [40, 35, 25] }), roughness: .8 });
  for (let x = -3.4; x <= 3.4; x += 1.1) box(.9, gateH - 1, .3, gw, x, (gateH - 1) / 2 + .5, 0, gate);
  for (const y of [1.6, gateH - 1.6]) box(7.6, .7, .4, gw, 0, y, .3, gate);
  gate.position.set(0, 0, 27); scene.add(gate);
  // plaques: the same size on each wall (each wall compared only with itself)
  const plaque = (t, x, y, z, w = 11) => { const T = paperTex(1300, 320, [{ t: t[0], size: 112, weight: 800, color: '#1f2a33', align: 'center' }, { t: t[1], size: 100, weight: 600, color: '#3a4652', align: 'center', gap: 4 }],
      { bg: '#ece7da', pad: 0, valign: 'middle', border: '#58626b', fiber: 1, seed: 2 });
    const p = paper(T, w, w * 320 / 1300, { curl: 0 }); p.position.set(x, y, z); scene.add(p); return p; };
  plaque(['getting in', 'the down payment'], -17.5, Math.max(gateH * .5, 1.9), 28.06, pw);
  plaque(['staying in', 'the monthly payment'], people ? 7.0 : -5.6, 2 + (people ? porchH * .42 : Math.max(porchH * .55, 1.9)), 10.06, pw);
  // chalk marks at each wall's own 1981 height
  if (chalk) { const ch = (x, y, z, w2) => { const T = tex(1024, 160, (c, w, h) => { c.strokeStyle = 'rgba(250,250,245,.95)'; c.lineWidth = 9; c.lineCap = 'round';
      c.beginPath(); c.moveTo(10, 40); for (let i = 10; i < w - 340; i += 20) c.lineTo(i, 40 + Math.sin(i * .3) * 2); c.stroke();
      c.fillStyle = 'rgba(250,250,245,.96)'; c.font = '800 128px Inter'; c.fillText('1981', w - 330, 140); });
      const m = mesh(new THREE.PlaneGeometry(w2, w2 * 160 / 1024), std({ map: T, transparent: true, roughness: 1 }), x, y, z, scene); m.castShadow = false; };
    ch(7.5, 2 + porchH - 1.2, 10.03, 15); ch(people ? 18 : -17.5, gateH - 1.2, 28.03, 15); }
  // a mason's pallet of bricks on the lawn by the porch wall
  const pal = new THREE.Group(); box(8, .8, 6, std({ map: woodTex('#a08a66', { seed: 8, rep: [1, 1] }), roughness: .9 }), 0, .4, 0, pal);
  for (let k = 0; k < 4; k++) for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) box(1.9, .62, .9, std({ color: new THREE.Color('#9a5a44').offsetHSL(0, 0, (r() - .5) * .06), roughness: .9 }), -2.9 + i * 1.95, 1.1 + k * .64, -1.9 + j * 1.95 + (k % 2) * .2, pal);
  pal.position.set(19, 0, 15); pal.rotation.y = -.3; scene.add(pal); contact(11, 9, .4, scene, 19, .01, 15);
  if (people) { // 6B: the couple stand on the front path (ground level), past the low gate wall, stopped at the foot of the porch steps
    const a = await peep('pair_a_resting-1', 17.0, { light: { side: 1 } }); a.position.set(-10.5, 0, 18.5); a.rotation.y = .2; scene.add(a);
    const b = await peep('pair_b_crossed_arms-1', 16.4, { light: { side: 1 } }); b.position.set(-5.2, 0, 18.0); b.rotation.y = .2; scene.add(b);
    const m = await peep('mason_shirt-3', 17.4, { flip: true, gear: { hat: { fill: '#f2c230' }, vest: { over: '#7d6a52', fill: '#d8e23c' } }, light: { side: 1 } });
    m.position.set(26.5, 0, 19.5); m.rotation.y = -.25; scene.add(m);
    // his trowel and a mortar tub by the pallet
    const tub = mesh(new THREE.CylinderGeometry(2.0, 1.7, 1.6, 24, 1, true), std({ color: '#2b2d30', roughness: .7, side: THREE.DoubleSide }), 23.5, .8, 21.5, scene);
    mesh(new THREE.CircleGeometry(1.9, 24).rotateX(-Math.PI / 2), std({ color: '#9c968c', roughness: 1 }), 23.5, 1.3, 21.5, scene); contact(5, 5, .45, scene, 23.5, .02, 21.5);
  }
  // 6B light: a clear late-morning sun from the right, raking across the brick so piers, copings and people throw
  // shadows the K09 and K10 cameras can both see (one sun for both shots); sky fill
  scene.add(new THREE.HemisphereLight('#dfe9f3', '#6f7a58', .7));
  const sun = sunLight(scene, { dir: [-.62, -.62, -.38], color: '#fff1dc', intensity: 2.8, aim: [0, 0, 14], span: 70, map: 4096 }); sun.shadow.radius = 4;
  return { gateH, porchH };
}
