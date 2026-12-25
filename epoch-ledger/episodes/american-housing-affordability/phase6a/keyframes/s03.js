// w3: a 1981 savings-and-loan branch (invented institution). Wood-grain loan desk, brown carpet, a split-flap rate
// board high on the back wall, a payment coupon book, venetian blinds. Flat fluorescent with a faint green cast;
// blind stripes across the desk from a mid-morning window at frame right. Units: 1 = 10 cm; floor y = 0.
import { THREE, hourglass, placeGlass, paperTex, paper, contact, windowSun, std, phys, mesh, box, rbox, tex, rng, noiseTex, woodTex, peep } from './lib.js';

export function flap(ch, { w = 1.1, h = 1.6, size = 300, font = '700 ', ink = '#f4f1e8', bg = '#15171a' } = {}) {
  const t = tex(256, 372, (c, W2, H2) => { const g = c.createLinearGradient(0, 0, 0, H2); g.addColorStop(0, '#191b1e'); g.addColorStop(.5, bg); g.addColorStop(1, '#121416');
    c.fillStyle = g; c.fillRect(0, 0, W2, H2); c.fillStyle = ink; c.font = `${font}${size}px Inter`; c.textAlign = 'center'; c.textBaseline = 'middle';
    c.fillText(ch, W2 / 2, H2 / 2 + 8); c.fillStyle = 'rgba(0,0,0,.85)'; c.fillRect(0, H2 / 2 - 3, W2, 6); c.fillStyle = 'rgba(255,255,255,.08)'; c.fillRect(0, H2 / 2 + 3, W2, 2); });
  const g = new THREE.Group(); rbox(w, h, .25, .05, std({ map: t, roughness: .7, emissive: '#ffffff', emissiveMap: t, emissiveIntensity: .12 }), 0, 0, 0, g);
  for (const s of [-1, 1]) box(.06, .18, .3, std({ color: '#888', metalness: 1, roughness: .4 }), s * (w / 2 + .02), 0, 0, g);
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
  const big = '14%+'; [...big].forEach((ch, i) => { const f = flap(ch, { w: 2.5, h: 3.6, size: 300 }); f.position.set(-3.9 + i * 2.6, .2, .2); board.add(f); });
  const small = '1981 AVERAGE'; [...small].forEach((ch, i) => { if (ch === ' ') return; const f = flap(ch, { w: 1.12, h: 1.55, size: 260 }); f.position.set(-7.0 + i * 1.27, -3.15, .2); board.add(f); });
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
  cb.position.set(1.6, 7.7, 1.2); cb.rotation.y = -.12; scene.add(cb); contact(6, 4.6, .4, scene, 1.6, 7.71, 1.0);
  // a beige push-button desk phone, a pen set, a short brass-and-smoked hourglass
  const phone = new THREE.Group(); rbox(2.4, .9, 2.6, .3, std({ color: '#d8c7a2', roughness: .45 }), 0, .45, 0, phone); rbox(2.6, .55, .8, .25, std({ color: '#d8c7a2', roughness: .45 }), 0, 1.1, -.6, phone);
  phone.position.set(-6.2, 7.7, -1.6); phone.rotation.y = .4; scene.add(phone); contact(3.4, 3.4, .35, scene, -6.2, 7.71, -1.6);
  const pens = new THREE.Group(); rbox(2.0, .4, 1.0, .1, std({ color: '#3a2a1c', roughness: .4 }), 0, .2, 0, pens);
  for (const s of [-1, 1]) { const p = mesh(new THREE.CylinderGeometry(.06, .04, 2.2, 12), std({ color: '#c9a35a', metalness: 1, roughness: .3 }), s * .5, 1.1, 0, pens); p.rotation.z = s * .35; }
  pens.position.set(7.4, 7.7, -1.4); // pen stand dropped from the hero frames (read as clutter)
  let g81 = null;
  if (glass) { g81 = placeGlass(hourglass({ level: .55, style: 'brass1981', seed: 9, sand: '#d0944a' }), 3.4 * 7.2 / 9.5 * 1.15, -2.8, 7.7, -.8, .2); scene.add(g81); contact(2.6, 2.6, .45, scene, -2.8, 7.71, -.8); }
  // the buyer, seated across the desk on an upholstered chair (seen from the loan officer's side)
  if (buyer) {
    const chair = new THREE.Group(); const uph = std({ color: '#9a5a2a', roughness: .9 });
    rbox(6, 1.2, 5.4, .4, uph, 0, 4.6, 0, chair); rbox(6, 7.2, 1.1, .5, uph, 0, 8.6, -2.6, chair);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) mesh(new THREE.CylinderGeometry(.18, .14, 4, 10), std({ color: '#2a2a2a', metalness: .8, roughness: .3 }), sx * 2.6, 2, sz * 2.2, chair);
    chair.position.set(.6, 0, -9.0); scene.add(chair); contact(8, 7, .5, scene, .6, .01, -9.0);
    const b = await peep('buyer81_mid-2', 13.6); b.position.set(.2, 0, -7.0); scene.add(b);
  }
  // mid-morning sun through venetian blinds at frame right: many thin slats → stripes across the desk
  windowSun(scene, { dir: [-1, -.42, -.18], color: '#fff0d6', intensity: 3.2, aim: [0, 7.7, 0], dist: 20, cols: 2, rows: 14, pw: 6, ph: .55, bar: .35, span: 26 });
  return { g81 };
}
