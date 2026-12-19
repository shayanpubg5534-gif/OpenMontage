// K05 · s03e (0:51) · w3 1981 loan desk. The 1981 glass (7.2) beside a translucent ghost of 2025's (9.5); a bracket
// marks the difference: more than 2 years sooner. Slow lateral slide at desk height; the buyer soft behind.
import { THREE, setup, done, hourglass, placeGlass, paperTex, paper, contact } from './lib.js';
import { buildS03 } from './s03.js';
const S = await setup({ fov: 30, exposure: 1.0, envIntensity: .32 });
await buildS03(S, { glass: false });
const { scene, camera } = S, k = 1.6, top = 7.7;
const H81 = 3.4 * 7.2 / 9.5 * k, H25 = 3.4 * k;
scene.add(placeGlass(hourglass({ level: .62, style: 'brass1981', seed: 9, sand: '#d0944a' }), H81, -3.6, top, .6, .2)); contact(3.4, 3.4, .5, scene, -3.6, top + .01, .6);
scene.add(placeGlass(hourglass({ level: .62, style: 'ash2025', seed: 3, ghost: 1 }), H25, .9, top, .6, .3));
const card = (t, x, col) => { const T = paperTex(620, 170, [{ t, size: 78, weight: 700, color: col, align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3ead6', seed: 3 });
  const c = paper(T, 3.7, 3.7 * 170 / 620, { curl: .02 }); c.position.set(x, top + .5, 3.1); c.rotation.x = -.2; scene.add(c); contact(3, .8, .3, scene, x, top + .01, 3.2); };
card('1981 · 7.2 yrs', -3.6, '#3a2414'); card('2025 · 9.5 yrs', .9, '#4c5866');
camera.position.set(.4, 12.4, 23.5); camera.lookAt(.6, 10.4, 0);
// the bracket spans the two glass tops (projected from the scene), drawn in ink on the frame
const P = (x, y, z) => { const v = new THREE.Vector3(x, y, z).project(camera); return [(v.x + 1) / 2 * 1920, (1 - v.y) / 2 * 1080]; };
camera.updateMatrixWorld();
const [ax, ay] = P(3.4, top + H25, .6), [, by] = P(3.4, top + H81, .6);
const bx = ax + 20;
const svg = `<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><g stroke="#2b1e12" stroke-width="5" fill="none" stroke-linecap="round">
<path d="M${bx} ${ay} h26 V${by} h-26"/><path d="M${bx + 26} ${(ay + by) / 2} h22"/></g></svg>
<div class="lbl" style="left:${bx + 64}px;top:${(ay + by) / 2 - 50}px;width:420px;color:#2b1e12">more than<br>2 years sooner</div>`;
await done(S, 'k05', { badges: ['MD', 'C'], credit: 'Model: 20% down ÷ 10% of median household income a year', html: svg });
