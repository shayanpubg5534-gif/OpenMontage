// K05 · s03e (0:51) · w3 1981 loan desk. The 1981 glass (7.2) beside a translucent ghost of 2025's (9.5); a bracket
// marks the difference: more than 2 years sooner. 6B: the buyer is out of the glass line. The camera sits low at the
// desk edge and looks across the blotter; the buyer stays soft and to the right, clear of both glasses, and the ghost
// stands to the left of the 1981 glass so nothing crosses a face.
import { THREE, setup, done, hourglass, placeGlass, paperTex, paper, contact } from './lib.js';
import { buildS03 } from './s03.js';
const S = await setup({ fov: 30, exposure: .95, envIntensity: .32 }); S.buyerRY = -.25; S.noPhone = true; S.buyerX = 3.0;
await buildS03(S, { glass: false });
const { scene, camera } = S, k = 1.6, top = 7.7;
const H81 = 3.4 * 7.2 / 9.5 * k, H25 = 3.4 * k;
const X81 = -2.2, X25 = -6.6, Z = .9;
scene.add(placeGlass(hourglass({ level: .62, style: 'brass1981', seed: 9, sand: '#d0944a' }), H81, X81, top, Z, .2)); contact(3.4, 3.4, .5, scene, X81, top + .01, Z);
scene.add(placeGlass(hourglass({ level: .62, style: 'ash2025', seed: 3, ghost: 1 }), H25, X25, top, Z, .3));
const card = (t, x, col) => { const T = paperTex(620, 170, [{ t, size: 78, weight: 700, color: col, align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3ead6', seed: 3 });
  const c = paper(T, 3.5, 3.5 * 170 / 620, { curl: .02 }); c.position.set(x, top + .45, 3.4); c.rotation.x = -.35; scene.add(c); contact(3, .8, .3, scene, x, top + .01, 3.5); };
card('1981 · 7.2 yrs', X81, '#3a2414'); card('2025 · 9.5 yrs', X25, '#4c5866');
camera.position.set(-4.6, 11.4, 22.5); camera.lookAt(-5.0, 10.8, 0); camera.updateMatrixWorld();
const P = (x, y, z) => { const v = new THREE.Vector3(x, y, z).project(camera); return [(v.x + 1) / 2 * 1920, (1 - v.y) / 2 * 1080]; };
// the bracket runs between the two glass tops, on the left of the ghost, labelled out in clear wall space
const [gx, ay] = P(X25 - H25 * .42, top + H25, Z), [, by] = P(X25 - H25 * .42, top + H81, Z);
const bx = gx - 40;
const svg = `<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><g stroke="#2b1e12" stroke-width="5" fill="none" stroke-linecap="round">
<path d="M${bx} ${ay} h-26 V${by} h26"/><path d="M${bx - 26} ${(ay + by) / 2} h-22"/>
<path d="M${bx + 6} ${by} H${P(X81 + H81 * .3, top + H81, Z)[0]}" stroke-dasharray="4 12" stroke-width="3" opacity=".7"/></g></svg>
<div class="lbl" style="left:${bx - 512}px;top:${(ay + by) / 2 - 52}px;width:440px;text-align:right;color:#2b1e12;background:rgba(246,236,214,.78);backdrop-filter:blur(8px);padding:8px 16px;border-radius:10px">more than<br>2 years sooner</div>`;
await done(S, 'k05', { badges: ['MD', 'C'], credit: 'Model: 20% down ÷ 10% of median household income a year', html: svg },
  { ao: 1, aoRadius: 1, dof: { focus: 22, aperture: .0009, maxblur: .008 }, bloom: .2, radius: .5, threshold: .9, vignette: .34, split: ['#4a5a48', '#ffd9a0', .05] });
