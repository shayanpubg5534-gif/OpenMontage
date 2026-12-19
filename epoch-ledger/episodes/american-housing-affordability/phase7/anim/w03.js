// Phase 7 copy of phase6b/keyframes/s03.js (unchanged set; the 6B file is not modified). Changes for animation: the
// split-flap characters are live (cached glyph textures, flip(t)), and the props that move are returned to the shot.
// w3: a 1981 savings-and-loan branch (invented institution). Wood-grain loan desk, brown carpet, a split-flap rate
// board high on the back wall, a payment coupon book, venetian blinds. Flat fluorescent with a faint green cast;
// blind stripes across the desk from a mid-morning window at frame right. Units: 1 = 10 cm; floor y = 0.
import { THREE, hourglass, placeGlass, paperTex, paper, contact, windowSun, std, phys, mesh, box, rbox, tex, rng, noiseTex, woodTex, peep } from '../../phase6b/keyframes/lib.js';

export function flap(ch, { w = 1.1, h = 1.6, size = 300, font = '700 ', ink = '#f4f1e8', bg = '#15171a' } = {}) {
  const t = tex(256, 372, (c, W2, H2) => { const g = c.createLinearGradient(0, 0, 0, H2); g.addColorStop(0, '#191b1e'); g.addColorStop(.5, bg); g.addColorStop(1, '#121416');
    c.fillStyle = g; c.fillRect(0, 0, W2, H2); c.fillStyle = ink; c.font = `${font}${size}px Inter`; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText(ch, W2 / 2, H2 / 2 + 8); c.fillStyle = 'rgba(0,0,0,.85)'; c.fillRect(0, H2 / 2 - 3, W2, 6); c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(0, H2 / 2 + 3, W2, 2); });
  const g = new THREE.Group(); rbox(w, h, .25, .05, std({ map: t, roughness: .7, emissive: '#ffffff', emissiveMap: t, emissiveIntensity: .12 }), 0, 0, 0, g);
  for (const s of [-1, 1]) box(.06, .18, .3, std({ color: '#888', metalness: 1, roughness: .4 }), s * (w / 2 + .02), 0, 0, g);
  return g;
}

// a live split-flap module: glyph textures are cached per character; setChar(ch, k) shows ch with the falling half-flap
// at phase k (0 = settled, 1 = just released); the upper leaf hinges on the centre line, as a real Solari module does.
const GLYPH = new Map();
function glyph(ch, size) { const key = ch + '|' + size; if (GLYPH.has(key)) return GLYPH.get(key);
  const t = tex(256, 372, (c, W2, H2) => { const g = c.createLinearGradient(0, 0, 0, H2); g.addColorStop(0, '#191b1e'); g.addColorStop(.5, '#15171a'); g.addColorStop(1, '#121416');
    c.fillStyle = g; c.fillRect(0, 0, W2, H2); c.fillStyle = '#f4f1e8'; c.font = `700 ${size}px Inter`; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText(ch, W2 / 2, H2 / 2 + 8); c.fillStyle = 'rgba(0,0,0,.85)'; c.fillRect(0, H2 / 2 - 3, W2, 6); c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(0, H2 / 2 + 3, W2, 2); });
  GLYPH.set(key, t); return t; }
export function liveFlap(ch, { w = 1.1, h = 1.6, size = 300 } = {}) {
  const g = new THREE.Group(), m = std({ map: glyph(ch, size), roughness: .7, emissive: '#ffffff', emissiveMap: glyph(ch, size), emissiveIntensity: .12 });
  rbox(w, h, .25, .05, m, 0, 0, 0, g);
  for (const s of [-1, 1]) box(.06, .18, .3, std({ color: '#888', metalness: 1, roughness: .4 }), s * (w / 2 + .02), 0, 0, g);
  // the falling upper leaf: a thin card hinged at the centre line, front shows the old glyph's top half
  const leafM = std({ map: glyph(ch, size).clone(), roughness: .7, emissive: '#ffffff', emissiveIntensity: .1, side: THREE.DoubleSide });
  leafM.map.repeat.set(1, .5); leafM.map.offset.set(0, .5); leafM.map.needsUpdate = true; leafM.emissiveMap = leafM.map;
  const leafG = new THREE.PlaneGeometry(w * .96, h / 2); leafG.translate(0, h / 4, 0);
  const leaf = new THREE.Mesh(leafG, leafM); leaf.position.set(0, 0, .14); leaf.visible = false; g.add(leaf);
  g.userData = { ch, size, setChar(c, k = 0, prev = null) { if (c !== g.userData.cur) { m.map = m.emissiveMap = glyph(c, size); m.needsUpdate = true; g.userData.cur = c; }
      if (k > .001 && prev != null) { leaf.visible = true; const gl = glyph(prev, size); if (leafM.map.source !== gl.source) { leafM.map.dispose(); leafM.map = gl.clone(); leafM.map.repeat.set(1, .5); leafM.map.offset.set(0, .5); leafM.map.needsUpdate = true; leafM.emissiveMap = leafM.map; leafM.needsUpdate = true; }
        leaf.rotation.x = (1 - k) * Math.PI * .98; } else leaf.visible = false; } };
  g.userData.cur = ch;
  return g;
}

export async function buildS03(S, { buyer = true, glass = true } = {}) {
  const { scene } = S, r = rng(81);
  scene.background = new THREE.Color('#cbb894'); scene.fog = new THREE.Fog('#cdbd9a', 40, 90);
  // carpet, walls (beige grasscloth), a walnut-veneer dado, the window wall at right with venetian blinds
  mesh(new THREE.PlaneGeometry(120, 80).rotateX(-Math.PI / 2), std({ map: noiseTex('#5e3f28', { n: 40000, amp: 26, size: 2, seed: 3, rep: [10, 10] }), roughness: 1 }), 0, 0, -10, scene);
  const grass = tex(512, 512, (c, w, h) => { c.fillStyle = '#cdb78f'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 2) { c.fillStyle = `rgba(${r() < .5 ? '110,85,50' : '240,225,190'},${.06 + r() * .12})`; c.fillRect(0, y, w, 1); }
    for (let x = 0; x < w; x += 128) { c.fillStyle = 'rgba(80,60,30,.12)'; c.fillRect(x, 0, 2, h); } }, [8, 3]);
  mesh(new THREE.PlaneGeometry(120, 40), std({ map: grass, roughness: .95 }), 0, 20, -16, scene);
  const veneer = woodTex('#6b4526', { seed: 2, rep: [6, 1], dark: [35, 18, 6] });
  mesh(new THREE.PlaneGeometry(120, 9), std({ map: veneer, roughness: .55 }), 0, 4.5, -15.95, scene);
  box(120, .4, .5, std({ color: '#4a2e18', roughness: .5 }), 0, 9.1, -15.8, scene);
  // the split-flap rate board (invented branch name painted on its header)
  const board = new THREE.Group();
  rbox(22, 10.6, .8, .15, std({ map: woodTex('#3a2414', { seed: 5, rep: [1, 1], dark: [20, 10, 4] }), roughness: .4 }), 0, 0, -.4, board);
  rbox(20.6, 8.4, .2, .1, std({ color: '#0e0f10', roughness: .8 }), 0, -.5, .05, board);
  const head = paperTex(1400, 150, [{ t: 'CIVIC SAVINGS & LOAN', size: 84, weight: 700, color: '#d9b46a', align: 'center', ls: 6 }], { bg: '#2b2118', fiber: 0, pad: 0, valign: 'middle' });
  mesh(new THREE.PlaneGeometry(20, 2.15), std({ map: head, roughness: .5 }), 0, 4.0, .02, board);
  const flaps = [];
  const big = '14%+'; [...big].forEach((ch, i) => { const f = liveFlap(ch, { w: 2.5, h: 3.6, size: 300 }); f.position.set(-3.9 + i * 2.6, .2, .2); board.add(f); flaps.push(f); });
  const small = '1981 AVERAGE'; [...small].forEach((ch, i) => { if (ch === ' ') return; const f = liveFlap(ch, { w: 1.12, h: 1.55, size: 260 }); f.position.set(-7.0 + i * 1.27, -3.15, .2); board.add(f); flaps.push(f); });
  board.position.set(-3.6, 23, -15.3); scene.add(board);
  // fluorescent troffers in the ceiling (emissive panels) + their flat light, faintly green
  const ceil = mesh(new THREE.PlaneGeometry(120, 80).rotateX(Math.PI / 2), std({ color: '#e9e4d6', roughness: .95 }), 0, 32, -10, scene);
  for (const [x, z] of [[-12, -8], [12, -8], [-12, 6], [12, 6], [0, -1]]) { box(6, .2, 12, std({ color: '#f4fff0', emissive: '#eaffea', emissiveIntensity: 1.2 }), x, 31.85, z, scene).castShadow = false;
  }
  scene.add(new THREE.HemisphereLight('#eef8e8', '#6a5038', .55));
  const top = new THREE.DirectionalLight('#eefbe9', 1.1); top.position.set(2, 40, 6); top.target.position.set(0, 0, -6); top.castShadow = true;
  top.shadow.mapSize.set(2048, 2048); Object.assign(top.shadow.camera, { left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 80 }); top.shadow.radius = 8; scene.add(top, top.target);
  // the loan desk: walnut veneer top with a darker edge band, modesty panel, desk props
  const desk = new THREE.Group();
  rbox(18, .7, 8.5, .08, phys({ map: woodTex('#7a4f2b', { seed: 9, rep: [2, 1], dark: [40, 20, 6] }), roughness: .35, clearcoat: .5, clearcoatRoughness: .3 }), 0, 7.35, 0, desk);
  box(18.2, .5, 8.7, std({ color: '#3e2614', roughness: .5 }), 0, 6.85, 0, desk);
  box(17, 6.6, .5, std({ map: veneer, roughness: .55 }), 0, 3.3, 3.7, desk);
  for (const s of [-1, 1]) box(4.2, 6.6, 8, std({ map: veneer, roughness: .55 }), s * 6.6, 3.3, 0, desk);
  desk.position.set(0, 0, 0); scene.add(desk);
  // coupon book: a thick pad of perforated payment coupons with a card cover folded back
  const cb = new THREE.Group();
  const edge = tex(256, 64, (c, w, h) => { c.fillStyle = '#efe7d2'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 2) { c.fillStyle = `rgba(120,100,70,${.15 + r() * .25})`; c.fillRect(0, y, w, 1); } });
  const couponT = paperTex(900, 420, [{ t: 'MONTHLY PAYMENT', size: 64, weight: 800, color: '#7a2f1e', ls: 2 }, { t: 'coupon 1 of 360', size: 46, weight: 600, gap: 14 }, { t: 'due the 1st · 1981', size: 46, weight: 500, gap: 4, color: '#5b4a36' }],
    { bg: '#f1e6c4', pad: 40, seed: 12, border: '#b49a6a' });
  const pad = mesh(new THREE.BoxGeometry(5.2, .9, 2.4), [std({ map: edge }), std({ map: edge }), std({ map: couponT, roughness: .85 }), std({ color: '#d9cfb8' }), std({ map: edge }), std({ map: edge })], 0, .45, 0, cb);
  const cover = mesh(new THREE.BoxGeometry(5.3, .06, 2.5), std({ color: '#2f4a3a', roughness: .6 }), -.1, .06, -2.35, cb); cover.rotation.x = .05;
  cb.position.set(1.6, 7.7, 1.2); cb.rotation.y = -.12; scene.add(cb); const cbPad = contact(6, 4.6, .4, scene, 1.6, 7.71, 1.0);
  // a beige push-button desk phone, a pen set, a short brass-and-smoked hourglass
  const phone = new THREE.Group(); rbox(2.4, .9, 2.6, .3, std({ color: '#d8c7a2', roughness: .45 }), 0, .45, 0, phone); rbox(2.6, .55, .8, .25, std({ color: '#d8c7a2', roughness: .45 }), 0, 1.1, -.6, phone);
  phone.position.set(-6.2, 7.7, -1.6); phone.rotation.y = .4; if (!S.noPhone) { scene.add(phone); contact(3.4, 3.4, .35, scene, -6.2, 7.71, -1.6); }
  const pens = new THREE.Group(); rbox(2.0, .4, 1.0, .1, std({ color: '#3a2a1c', roughness: .4 }), 0, .2, 0, pens);
  for (const s of [-1, 1]) { const p = mesh(new THREE.CylinderGeometry(.06, .04, 2.2, 12), std({ color: '#c9a35a', metalness: 1, roughness: .3 }), s * .5, 1.1, 0, pens); p.rotation.z = s * .35; }
  pens.position.set(7.4, 7.7, -1.4); // pen stand dropped from the hero frames (read as clutter)
  let g81 = null;
  let buyerP = null, chairP = null;
  if (glass) { g81 = placeGlass(hourglass({ level: .55, style: 'brass1981', seed: 9, sand: '#d0944a' }), 3.4 * 7.2 / 9.5 * 1.15, -2.8, 7.7, -.8, .2); scene.add(g81); contact(2.6, 2.6, .45, scene, -2.8, 7.71, -.8); }
  // the buyer, seated across the desk on an upholstered chair (seen from the loan officer's side)
  if (buyer) {
    const chair = new THREE.Group(); const uph = std({ color: '#9a5a2a', roughness: .9 });
    rbox(6, 1.2, 5.4, .4, uph, 0, 4.6, 0, chair); rbox(6, 7.2, 1.1, .5, uph, 0, 8.6, -2.6, chair);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) mesh(new THREE.CylinderGeometry(.18, .14, 4, 10), std({ color: '#2a2a2a', metalness: .8, roughness: .3 }), sx * 2.6, 2, sz * 2.2, chair);
    chair.position.set((S.buyerX ?? .2) + .4, 0, -9.0); scene.add(chair); chairP = chair; contact(8, 7, .5, scene, (S.buyerX ?? .2) + .4, .01, -9.0);
    const b = await peep('buyer81_mid-2', 13.0, { pads: false, light: { side: -1, rim: .35 } }); b.position.set(S.buyerX ?? .2, 0, -7.0); b.rotation.y = S.buyerRY || 0; scene.add(b); buyerP = b;
  }
  // 6B desk dressing: a leather blotter, a green-glass banker's lamp with a warm pool, a nameplate facing the buyer
  rbox(8.4, .08, 4.6, .04, std({ color: '#2c3a2e', roughness: .7 }), -.4, 7.74, .6, scene);
  const lamp = new THREE.Group(); const brass = std({ color: '#c9a35a', metalness: 1, roughness: .28 });
  mesh(new THREE.CylinderGeometry(.9, 1.0, .25, 32), brass, 0, .12, 0, lamp); mesh(new THREE.CylinderGeometry(.09, .09, 3.0, 12), brass, 0, 1.6, 0, lamp);
  const sh = mesh(new THREE.CylinderGeometry(.85, .85, 3.0, 48, 1, true, 0, Math.PI), phys({ color: '#1f6b45', roughness: .12, transmission: .2, side: THREE.DoubleSide, emissive: '#0d3a22', emissiveIntensity: .5 }), 0, 3.15, 0, lamp);
  sh.rotation.z = Math.PI / 2;
  mesh(new THREE.CylinderGeometry(.22, .22, 2.4, 16), std({ color: '#fff4d8', emissive: '#ffd79a', emissiveIntensity: 1.6 }), 0, 2.85, 0, lamp).rotation.z = Math.PI / 2;
  for (const sx of [-1, 1]) mesh(new THREE.CircleGeometry(.85, 32, 0, Math.PI), std({ color: '#1f6b45', roughness: .2, side: THREE.DoubleSide }), sx * 1.5, 3.15, 0, lamp).rotation.y = Math.PI / 2;
  lamp.position.set(6.4, 7.7, -1.8); lamp.rotation.y = -.5; scene.add(lamp); contact(2.6, 2.6, .4, scene, 6.4, 7.71, -1.8);
  const pool = new THREE.SpotLight('#ffd49a', 90, 18, .9, .7, 2); pool.position.set(5.9, 10.6, -1.2); pool.target.position.set(2.5, 7.7, .8); pool.castShadow = true; pool.shadow.mapSize.set(1024, 1024); scene.add(pool, pool.target);
  const np = paperTex(700, 160, [{ t: 'LOAN OFFICER', size: 70, weight: 700, color: '#e6cf98', align: 'center', ls: 6 }], { bg: '#2a1c12', fiber: 0, pad: 0, valign: 'middle' });
  const plate = new THREE.Group(); mesh(new THREE.BoxGeometry(3.6, .3, .9), std({ color: '#3a2414', roughness: .4 }), 0, .15, 0, plate);
  const face = mesh(new THREE.PlaneGeometry(3.4, .8), std({ map: np, roughness: .4, metalness: .2 }), 0, .62, -.08, plate); face.rotation.x = -.35; face.rotation.y = Math.PI;
  mesh(new THREE.BoxGeometry(3.5, .85, .12), std({ color: '#c9a35a', metalness: 1, roughness: .3 }), 0, .6, -.02, plate).rotation.x = -.35;
  plate.position.set(-1.6, 7.7, -3.2); scene.add(plate);
  // the rate board gets its own picture lights and an aluminium bezel
  for (const bx of [-9, 1.8]) { const pl = new THREE.SpotLight('#fff2d8', 60, 14, .7, .8, 2); pl.position.set(-3.6 + bx + 3.6, 30.5, -12.5); pl.target.position.set(-3.6 + bx + 3.6, 23, -15.3); scene.add(pl, pl.target);
    mesh(new THREE.CylinderGeometry(.25, .25, 4, 16), std({ color: '#c9a35a', metalness: 1, roughness: .3 }), -3.6 + bx + 3.6, 29.2, -14.5, scene).rotation.z = Math.PI / 2; }
  // a rubber plant in a glazed pot and a second, empty customer chair: the branch is a lived-in room
  const plant = new THREE.Group(), q = rng(33);
  const pp = []; for (let i = 0; i <= 12; i++) { const t = i / 12; pp.push(new THREE.Vector2(1.6 + .5 * t + (t > .9 ? .2 : 0), t * 4)); }
  mesh(new THREE.LatheGeometry(pp, 40), phys({ color: '#9a4a2a', roughness: .3, clearcoat: .6 }), 0, 0, 0, plant);
  const leafM = std({ color: '#2f5a2c', roughness: .45, side: THREE.DoubleSide });
  for (let i = 0; i < 34; i++) { const h = 5 + q() * 9, a = q() * 6.28, rr = .4 + q() * 1.6;
    const lf = mesh(new THREE.SphereGeometry(1, 12, 8), leafM, Math.cos(a) * rr, h, Math.sin(a) * rr, plant); lf.scale.set(.95, .08, .45); lf.rotation.set(q() - .5, a, -.4 + q() * .3); }
  mesh(new THREE.CylinderGeometry(.12, .16, 12, 8), std({ color: '#4a3a22' }), 0, 7, 0, plant);
  plant.position.set(-17, 0, -9); scene.add(plant); contact(6, 6, .5, scene, -17, .01, -9);
  // mid-morning sun through venetian blinds at frame right: many thin slats → stripes across the desk
  windowSun(scene, { dir: [-1, -.42, -.18], color: '#fff0d6', intensity: 3.2, aim: [0, 7.7, 0], dist: 20, cols: 2, rows: 14, pw: 6, ph: .55, bar: .35, span: 26 });
  return { g81, flaps, board, cb, buyer: buyerP, chair: chairP, lamp, plate, cbPad, deskTop: 7.7 };
}
