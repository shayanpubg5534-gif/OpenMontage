// S01 set dressing shared by K01 and K02: the 2025 counter, the hourglass with its model tag, the down-payment jar.
import { THREE, hourglass, placeGlass, paperTex, paper, string, contact, windowSun, std, phys, mesh, rng, tex } from './lib.js';
import { kitchen2025 } from './kitchen.js';

export function buildS01(S) {
  const { scene } = S;
  scene.background = new THREE.Color('#c9d2d8');
  scene.fog = new THREE.Fog('#d7dde2', 30, 70);
  kitchen2025(S);
  scene.add(placeGlass(hourglass({ level: .42, style: 'ash2025', seed: 3 }), 3.4, -3.5, 0, -1.4, .3));
  contact(3.6, 3.6, .5, scene, -3.5, .004, -1.4);
  const T = paperTex(1400, 420, [
    { t: 'MODEL · not real savings', size: 66, weight: 800, color: '#5a3f8c', ls: 1 },
    { t: '10% of median household income a year', size: 56, weight: 600, gap: 22 },
    { t: 'toward 20% down · 2025 median new home', size: 56, weight: 600, gap: 6 },
    { t: 'no interest · prices and pay held still', size: 56, weight: 600, gap: 6 }], { pad: 46, hole: [1352, 52], bg: '#f7f2e6', seed: 8 });
  const TW = 5.5, TH = TW * 420 / 1400;
  const tag = paper(T, TW, TH, { curl: .015 });
  tag.position.set(2.15, TH / 2 * Math.cos(.14) + .02, 2.2); tag.rotation.set(-.14, -.16, 0); scene.add(tag);
  contact(5.8, 1.1, .38, scene, 2.15, .004, 2.3);
  scene.add(string([[-2.4, 3.1, -1.0], [-1.4, 2.4, .2], [.6, 1.8, 1.4], [4.7, 1.45, 2.0]], '#c8b48a', .014));
  // the down-payment jar: thick glass, a few folded notes and coins at the bottom, a masking-tape label
  const r = rng(4), jar = new THREE.Group();
  const jp = []; for (let i = 0; i <= 24; i++) { const t = i / 24; jp.push(new THREE.Vector2(1.25 - (t > .86 ? (t - .86) * 2.2 : 0), t * 3.6)); }
  mesh(new THREE.LatheGeometry(jp, 64), phys({ color: '#f4fbff', roughness: .03, transmission: 1, thickness: .3, ior: 1.5, side: THREE.DoubleSide, transparent: true, envMapIntensity: 1.6 }), 0, 0, 0, jar).castShadow = false;
  mesh(new THREE.CylinderGeometry(1.0, 1.0, .35, 48), std({ color: '#b8bcc2', metalness: 1, roughness: .3 }), 0, 3.75, 0, jar);
  const note = std({ color: '#a9bb93', roughness: .8 });
  for (let i = 0; i < 9; i++) { const n = mesh(new THREE.BoxGeometry(1.5, .05, .6), note, (r() - .5) * .9, .15 + i * .07, (r() - .5) * .6, jar); n.rotation.set((r() - .5) * .4, r() * 3, (r() - .5) * .3); }
  const coinM = std({ color: '#c9a061', metalness: 1, roughness: .3 });
  for (let i = 0; i < 14; i++) { const c = mesh(new THREE.CylinderGeometry(.18, .18, .04, 24), coinM, (r() - .5) * 1.6, .1 + r() * .5, (r() - .5) * 1.4, jar); c.rotation.set(r(), r(), r()); }
  const lab = paperTex(560, 200, [{ t: 'DOWN PAYMENT', size: 74, weight: 800, color: '#2a3140', align: 'center' }], { bg: '#e8d9b0', pad: 0, valign: 'middle', seed: 9 });
  const L = mesh(new THREE.CylinderGeometry(1.27, 1.27, .9, 48, 1, true, -.75, 1.5), std({ map: lab, roughness: .9 }), 0, 2.2, 0, jar);
  L.material.map.wrapS = THREE.ClampToEdgeWrapping;
  jar.position.set(7.7, 0, -1.2); jar.rotation.y = -.34; scene.add(jar); contact(3.2, 3.2, .45, scene, 7.7, .004, -1.2);
  windowSun(scene, { dir: [1, -.42, -.24], color: '#e3ebff', intensity: 7.5, aim: [1, 1, 0], dist: 13, cols: 3, rows: 3, pw: 2.6, ph: 2.7, bar: .22, span: 18 });
  scene.add(new THREE.HemisphereLight('#d5e1ee', '#a49c90', .2));
  const fill = new THREE.SpotLight('#fff1dc', 7, 40, .6, .9, 2); fill.position.set(6, 6, 14); fill.target.position.set(0, 1, 0); scene.add(fill, fill.target);
}
