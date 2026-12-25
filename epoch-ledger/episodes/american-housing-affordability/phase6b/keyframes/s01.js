// S01 set dressing shared by K01 and K02 (Phase 6B): the 2025 counter at 7 a.m., the hourglass with its model tag
// tied to the frame, and the down-payment jar. 6B: thicker glass, grained sand, a back rim light on the glass, dust in
// the window beam, a heavier jar with a screw lid and a taped label turned to camera, a tag with a clear hierarchy.
import { THREE, hourglass, placeGlass, paperTex, paper, string, contact, windowSun, std, phys, mesh, rng, tex } from './lib.js';
import { kitchen2025 } from './kitchen.js';

export const TAG = [
  { t: 'MODEL', size: 64, weight: 800, color: '#5a3f8c', ls: 6 },
  { t: 'not an observed average', size: 54, weight: 700, color: '#5a3f8c', gap: 2 },
  { t: 'saves 10% of median household income a year', size: 50, weight: 600, gap: 26 },
  { t: 'goal: 20% down on the 2025 median new home', size: 50, weight: 600, gap: 8 },
  { t: 'no interest · prices and pay held still', size: 50, weight: 600, gap: 8 }];

export function buildS01(S, { jarFace = null } = {}) {
  const { scene } = S;
  scene.background = new THREE.Color('#c9d2d8');
  scene.fog = new THREE.Fog('#d7dde2', 34, 80);
  kitchen2025(S);
  const glass = placeGlass(hourglass({ level: .42, style: 'ash2025', seed: 3 }), 3.4, -3.5, 0, -1.4, .3); scene.add(glass);
  contact(3.4, 3.4, .55, scene, -3.5, .004, -1.4); contact(2.2, 2.2, .5, scene, -3.5, .006, -1.4);
  // the model tag: card stock, a punched hole with a brass eyelet, tied to the hourglass frame with twine
  const T = paperTex(1280, 520, TAG, { pad: 52, hole: [1220, 60], bg: '#f8f3e8', seed: 8 });
  const TW = 4.6, TH = TW * 520 / 1280;
  const tag = paper(T, TW, TH, { curl: .02 });
  tag.position.set(.85, TH / 2 * Math.cos(.3) + .03, 2.1); tag.rotation.set(-.3, -.1, 0); scene.add(tag);
  contact(5.0, 1.6, .42, scene, .85, .004, 2.2);
  scene.add(string([[-2.55, 3.05, -1.05], [-1.6, 2.2, .2], [.4, 1.7, 1.7], [2.85, 1.6, 1.75]], '#bda57a', .016));
  // the down-payment jar: heavy glass with a thick base and a thread ridge, a screw lid, folded notes and coins
  const r = rng(4), jar = new THREE.Group();
  const jp = [new THREE.Vector2(0, .02), new THREE.Vector2(1.12, .02), new THREE.Vector2(1.24, .12)];
  for (let i = 0; i <= 30; i++) { const t = i / 30; jp.push(new THREE.Vector2(1.26 - (t > .84 ? (t - .84) * 1.6 : 0), .12 + t * 3.45)); }
  jp.push(new THREE.Vector2(1.03, 3.62), new THREE.Vector2(1.03, 3.78));
  const jg = phys({ color: '#f2f8fa', roughness: .02, transmission: 1, thickness: .45, ior: 1.5, clearcoat: 1, attenuationColor: '#dfeee6', attenuationDistance: 9,
    side: THREE.DoubleSide, transparent: true, envMapIntensity: 2 });
  const jm = mesh(new THREE.LatheGeometry(jp, 96), jg, 0, 0, 0, jar); jm.castShadow = false; jm.renderOrder = 3;
  mesh(new THREE.CylinderGeometry(1.1, 1.1, .16, 64), phys({ color: '#e8f2ef', transmission: .9, thickness: .6, roughness: .05, transparent: true }), 0, .1, 0, jar).castShadow = false;
  const lidM = std({ color: '#b9a27a', metalness: 1, roughness: .32 });
  mesh(new THREE.CylinderGeometry(1.1, 1.1, .42, 64), lidM, 0, 3.86, 0, jar);
  for (let k = 0; k < 2; k++) { const t = mesh(new THREE.TorusGeometry(1.1, .035, 8, 64), lidM, 0, 3.72 + k * .28, 0, jar); t.rotation.x = Math.PI / 2; }
  const note = std({ color: '#a9bb93', roughness: .82 }), note2 = std({ color: '#c2cfb0', roughness: .82 });
  for (let i = 0; i < 11; i++) { const n = mesh(new THREE.BoxGeometry(1.5, .05, .62), i % 3 ? note : note2, (r() - .5) * .9, .22 + i * .065, (r() - .5) * .6, jar); n.rotation.set((r() - .5) * .4, r() * 3, (r() - .5) * .3); }
  const roll = mesh(new THREE.CylinderGeometry(.22, .22, 1.3, 20), note, .3, 1.05, .1, jar); roll.rotation.set(.3, .4, 1.2);
  const coinM = std({ color: '#c9a061', metalness: 1, roughness: .3 }), coinS = std({ color: '#c3c6c9', metalness: 1, roughness: .28 });
  for (let i = 0; i < 18; i++) { const c = mesh(new THREE.CylinderGeometry(.18, .18, .04, 24), i % 3 ? coinS : coinM, (r() - .5) * 1.6, .18 + r() * .55, (r() - .5) * 1.4, jar); c.rotation.set(r(), r(), r()); }
  // masking-tape label, torn ends, marker lettering; centred on the side that faces the camera
  const lab = tex(900, 260, (c, w, h) => { c.fillStyle = '#e9dcb4'; c.beginPath(); c.moveTo(14, 8);
      for (let y = 8; y < h - 8; y += 18) c.lineTo(6 + (y / 18 % 2) * 10, y); c.lineTo(14, h - 8); c.lineTo(w - 14, h - 8);
      for (let y = h - 8; y > 8; y -= 18) c.lineTo(w - 6 - (y / 18 % 2) * 10, y); c.closePath(); c.fill();
      const q = rng(9); for (let i = 0; i < 2400; i++) { c.fillStyle = `rgba(120,90,40,${q() * .08})`; c.fillRect(q() * w, q() * h, 2, 2); }
      c.font = '800 104px Fraunces'; c.fillStyle = '#2a2622'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('DOWN PAYMENT', w / 2, h / 2 + 6); });
  lab.wrapS = THREE.ClampToEdgeWrapping;
  const arc = 1.45, th0 = jarFace == null ? -arc / 2 : jarFace - arc / 2;
  const L = mesh(new THREE.CylinderGeometry(1.272, 1.272, .95, 64, 1, true, th0, arc), std({ map: lab, roughness: .85, transparent: true, alphaTest: .4 }), 0, 2.15, 0, jar);
  L.castShadow = false;
  jar.position.set(7.7, 0, -1.2); jar.rotation.y = 0; scene.add(jar); contact(3.0, 3.0, .5, scene, 7.7, .004, -1.2);
  windowSun(scene, { dir: [1, -.42, -.24], color: '#e8eeff', intensity: 7.5, aim: [1, 1, 0], dist: 13, cols: 3, rows: 3, pw: 2.6, ph: 2.7, bar: .22, span: 18 });
  scene.add(new THREE.HemisphereLight('#d5e1ee', '#a49c90', .22));
  const fill = new THREE.SpotLight('#fff1dc', 7, 40, .6, .9, 2); fill.position.set(6, 6, 14); fill.target.position.set(0, 1, 0); scene.add(fill, fill.target);
  // back rim on the glass: a cool light behind and above draws its silhouette and lights the sand thread
  const rim = new THREE.SpotLight('#eaf2ff', 40, 16, .35, .6, 2); rim.position.set(-4.6, 6.5, -6.5); rim.target.position.set(-3.5, 1.7, -1.4); rim.castShadow = false; scene.add(rim, rim.target);
  // dust in the window beam: tiny additive motes inside the sunlit volume
  const dr = rng(21), N = 420, pos = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) { const t = dr(); pos[i * 3] = -12 + t * 14 + (dr() - .5) * 3; pos[i * 3 + 1] = 1 + (1 - t) * 6 + (dr() - .5) * 3; pos[i * 3 + 2] = -5 + dr() * 6; }
  const dg = new THREE.BufferGeometry(); dg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const mote = tex(32, 32, (c, w) => { const g = c.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, w, w); });
  const dust = new THREE.Points(dg, new THREE.PointsMaterial({ map: mote, size: .07, transparent: true, opacity: .55, depthWrite: false, blending: THREE.AdditiveBlending }));
  scene.add(dust);
  return { glass, tag, jar };
}
