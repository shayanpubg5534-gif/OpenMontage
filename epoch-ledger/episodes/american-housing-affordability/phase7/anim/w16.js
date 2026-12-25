// Phase 7 module copy of phase6b/keyframes/k16.js (K16 · s18a): the 2025 counter at evening, three glasses in a row,
// each with its own era frame: 1970 teak (5.4 yrs), 1981 brass (7.2), 2025 ash (9.5); glass height proportional to the
// years. Phase 7 adds one prop: a paper PRICE tag lying on the counter beside the 2025 glass (the same tag is on the
// knob of the receding door in K17).
import { THREE, hourglass, placeGlass, paperTex, paper, contact, windowSun, string } from '../../phase6b/keyframes/lib.js';
import { kitchen2025 } from '../../phase6b/keyframes/kitchen.js';
export function buildK16(S) {
  const { scene } = S;
  scene.background = new THREE.Color('#5a5a72'); scene.fog = new THREE.Fog('#6b6475', 34, 80);
  const K = kitchen2025(S, { evening: true });
  K.mugs[0].position.set(9.6, 0, -4.4); K.mugs[1].position.set(11.1, 0, -3.6); K.kettle.visible = false;
  const k = 1.35, base = 3.4 * k, glasses = {};
  const G = [[1970, 5.4, 'teak1970', '#c98f4f', -5.6], [1981, 7.2, 'brass1981', '#d0944a', 0], [2025, 9.5, 'ash2025', '#d9a35b', 5.6]];
  for (const [yr, y, style, sand, x] of G) {
    const g = placeGlass(hourglass({ level: .35, style, sand, seed: yr % 17 }), base * y / 9.5, x, 0, -1.6, .25); scene.add(g); glasses[yr] = g; contact(3.8, 3.8, .5, scene, x, .004, -1.6);
    const T = paperTex(560, 180, [{ t: `${yr} · ${y} yrs`, size: 76, weight: 700, color: '#2a2018', align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3ead6', seed: yr });
    const c = paper(T, 3.5, 3.5 * 180 / 560, { curl: .02 }); c.position.set(x, .36, 3.55); c.rotation.x = -.95; scene.add(c); contact(3.4, 1.2, .3, scene, x, .004, 3.5); }
  // the price tag, lying still on the counter beside the 2025 glass (prices "wait")
  const tagT = paperTex(300, 180, [{ t: 'PRICE', size: 70, weight: 800, color: '#7a2f22', align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3e6c8', hole: [36, 90], seed: 3 });
  const tag = paper(tagT, 1.9, 1.14, { curl: .03 }); tag.rotation.set(-Math.PI / 2, 0, .35); tag.position.set(8.9, .03, 0.6); scene.add(tag);
  scene.add(string([[8.05, .04, 0.2], [7.6, .04, -.4], [7.5, .04, -1.0]], '#c8b48a', .025));
  windowSun(scene, { dir: [1, -.2, -.3], color: '#ffbf80', intensity: 8.5, aim: [0, 1, -1], dist: 16, cols: 2, rows: 2, pw: 3.2, ph: 2.6, bar: .25, span: 20 });
  scene.add(new THREE.HemisphereLight('#7d81ab', '#4a3c34', .22));
  const fill = new THREE.SpotLight('#ffd9ae', 5, 40, .6, .9, 2); fill.position.set(4, 7, 16); fill.target.position.set(0, 1, 0); scene.add(fill, fill.target);
  const pend = new THREE.PointLight('#ffc78a', 40, 26, 2); pend.position.set(-1, 13, 1); pend.castShadow = true; pend.shadow.mapSize.set(2048, 2048); pend.shadow.radius = 6; scene.add(pend);
  const cool = new THREE.SpotLight('#8f9fd8', 14, 50, .8, .9, 2); cool.position.set(-18, 10, 8); cool.target.position.set(0, 1, -1); scene.add(cool, cool.target);
  return { glasses, tag, base };
}
