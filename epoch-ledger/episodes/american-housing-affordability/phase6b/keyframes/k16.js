// K16 · s18a (15:30) · w16+w1 back to the clock: the 2025 counter at evening, three glasses in a row, each with its
// own era frame: 1970 teak (5.4 yrs), 1981 brass (7.2), 2025 ash (9.5). Glass height is proportional to the years.
// Low raking sun across the counter; under-cabinet practicals on. Model as in the opening.
import { THREE, setup, done, hourglass, placeGlass, paperTex, paper, contact, windowSun } from './lib.js';
import { kitchen2025 } from './kitchen.js';
const S = await setup({ fov: 30, exposure: .82, envIntensity: .14 });
const { scene, camera } = S;
scene.background = new THREE.Color('#5a5a72'); scene.fog = new THREE.Fog('#6b6475', 34, 80);
const K = kitchen2025(S, { evening: true });
K.mugs[0].position.set(9.6, 0, -4.4); K.mugs[1].position.set(11.1, 0, -3.6); K.kettle.visible = false;
const k = 1.35, base = 3.4 * k;
const G = [[1970, 5.4, 'teak1970', '#c98f4f', -5.6], [1981, 7.2, 'brass1981', '#d0944a', 0], [2025, 9.5, 'ash2025', '#d9a35b', 5.6]];
for (const [yr, y, style, sand, x] of G) {
  scene.add(placeGlass(hourglass({ level: .35, style, sand, seed: yr % 17 }), base * y / 9.5, x, 0, -1.6, .25)); contact(3.8, 3.8, .5, scene, x, .004, -1.6);
  const T = paperTex(560, 180, [{ t: `${yr} · ${y} yrs`, size: 76, weight: 700, color: '#2a2018', align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3ead6', seed: yr });
  const c = paper(T, 3.5, 3.5 * 180 / 560, { curl: .02 }); c.position.set(x, .36, 3.55); c.rotation.x = -.95; scene.add(c); contact(3.4, 1.2, .3, scene, x, .004, 3.5); }
windowSun(scene, { dir: [1, -.2, -.3], color: '#ffbf80', intensity: 8.5, aim: [0, 1, -1], dist: 16, cols: 2, rows: 2, pw: 3.2, ph: 2.6, bar: .25, span: 20 });
scene.add(new THREE.HemisphereLight('#7d81ab', '#4a3c34', .22));
const fill = new THREE.SpotLight('#ffd9ae', 5, 40, .6, .9, 2); fill.position.set(4, 7, 16); fill.target.position.set(0, 1, 0); scene.add(fill, fill.target);
camera.position.set(-.6, 5.6, 21.5); camera.lookAt(-.5, 2.6, -1);
// 6B: a pendant over the counter adds a warm pool and a second shadow direction; a cool window fill from the left
const pend = new THREE.PointLight('#ffc78a', 40, 26, 2); pend.position.set(-1, 13, 1); pend.castShadow = true; pend.shadow.mapSize.set(2048, 2048); pend.shadow.radius = 6; scene.add(pend);
const cool = new THREE.SpotLight('#8f9fd8', 14, 50, .8, .9, 2); cool.position.set(-18, 10, 8); cool.target.position.set(0, 1, -1); scene.add(cool, cool.target);
await done(S, 'k16', { badges: ['MD'], credit: 'Model: 20% down ÷ 10% of median household income a year',
  html: `<div class="lbl" style="left:72px;top:124px;font:700 42px/1.2 Inter;color:#f6efe2;background:rgba(24,22,30,.6);backdrop-filter:blur(8px);padding:12px 20px;border-radius:10px">modeled years to save<br>a 20% down payment<div style="font:600 30px/1.3 Inter;color:#d9cdb8">same model each year · not observed savings</div></div>` },
  { bloom: .3, radius: .45, threshold: .9, ao: .9, aoRadius: .6, dof: { focus: 23, aperture: .0006, maxblur: .006 }, vignette: .4, split: ['#3a3a6a', '#ffc27a', .07] });
