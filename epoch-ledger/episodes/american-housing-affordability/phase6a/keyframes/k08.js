// K08 · s07e (3:51) · w1 the 2025 kitchen, morning. "It has two." Two printed pay stubs laid edge to edge, the two
// lanyards just lifted off their hooks, the two mugs. No figures: the stubs are generic (no amounts printed).
import { THREE, setup, done, hourglass, placeGlass, paperTex, paper, contact, windowSun, std, mesh, rbox, tex, rng, string } from './lib.js';
import { kitchen2025 } from './kitchen.js';
const S = await setup({ fov: 32, exposure: .86, envIntensity: .3 });
const { scene, camera } = S, r = rng(8);
scene.background = new THREE.Color('#c9d2d8'); scene.fog = new THREE.Fog('#d7dde2', 30, 70);
const K = kitchen2025(S);
// move the two planted mugs into the shot, by the stubs
K.mugs[0].position.set(4.4, 0, -3.6); K.mugs[1].position.set(6.6, 0, -3.0);
scene.add(placeGlass(hourglass({ level: .42, style: 'ash2025', seed: 3 }), 3.4, -6.3, 0, -3.4, .3)); contact(3.6, 3.6, .45, scene, -6.3, .004, -3.4);
const stub = (who, seed) => tex(700, 1000, (c, w, h) => { c.fillStyle = '#f4f1ea'; c.fillRect(0, 0, w, h); c.fillStyle = '#2d3a48'; c.font = '700 44px Inter'; c.fillText('EARNINGS STATEMENT', 40, 80);
  c.fillStyle = '#7a8794'; c.font = '500 30px Inter'; c.fillText(who, 40, 130); c.fillStyle = '#e3e8ee'; c.fillRect(40, 170, w - 80, 4);
  const rr = rng(seed); for (let y = 210; y < h - 120; y += 52) { c.fillStyle = '#c3cbd4'; c.fillRect(40, y, 180 + rr() * 140, 16); c.fillRect(w - 40 - (80 + rr() * 60), y, 80 + rr() * 60, 16); }
  c.fillStyle = '#e3e8ee'; c.fillRect(40, h - 110, w - 80, 4); c.fillStyle = '#2d3a48'; c.font = '700 34px Inter'; c.fillText('NET PAY', 40, h - 50); c.fillStyle = '#9aa6b2'; c.fillRect(w - 260, h - 76, 220, 26);
  c.strokeStyle = '#c9d0d8'; c.setLineDash([10, 8]); c.lineWidth = 3; c.beginPath(); c.moveTo(0, 190); c.lineTo(w, 190); c.stroke(); });
const s1 = paper(stub('employee 1', 3), 2.8, 4.0, { curl: .006 }); s1.rotation.set(-Math.PI / 2, 0, .04); s1.position.set(-1.45, .02, -.2); scene.add(s1);
const s2 = paper(stub('employee 2', 7), 2.8, 4.0, { curl: .006 }); s2.rotation.set(-Math.PI / 2, 0, -.03); s2.position.set(1.4, .02, -.25); scene.add(s2);
// two work lanyards: woven straps coiled on the counter, each with a plastic badge holder (blank, no logos)
const lanyard = (x, z, col, rot, seed) => { const g = new THREE.Group(), pts = [];
  for (let i = 0; i <= 48; i++) { const a = i / 48 * Math.PI * 2; pts.push(new THREE.Vector3(Math.sin(a) * 1.0 * (1 - .5 * Math.cos(a) ** 8), 0, -1.7 + 1.7 * Math.cos(a))); }
  const strap = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, true), 160, .14, 8, true), std({ color: col, roughness: .8 })); strap.scale.y = .25; strap.position.y = .05; strap.castShadow = strap.receiveShadow = true; g.add(strap);
  rbox(.5, .14, .5, .05, std({ color: '#2a2d31', metalness: .8, roughness: .3 }), 0, .08, .15, g);
  const card = rbox(1.5, .06, 2.1, .1, std({ color: '#f2f4f6', roughness: .25 }), 0, .05, 1.35, g);
  rbox(1.2, .07, .5, .05, std({ color: col, roughness: .6 }), 0, .06, .55, g);
  g.position.set(x, 0, z); g.rotation.y = rot; scene.add(g); contact(3, 4.4, .25, scene, x, .003, z); };
lanyard(-4.4, 1.6, '#2f6f6a', .5, 2); lanyard(4.4, 1.9, '#b8652e', -.6, 5);
windowSun(scene, { dir: [1, -.6, -.2], color: '#e3ebff', intensity: 6.0, aim: [0, 0, 0], dist: 13, cols: 2, rows: 2, pw: 4.6, ph: 4.0, bar: .3, span: 18 });
scene.add(new THREE.HemisphereLight('#d5e1ee', '#a49c90', .25));
const fill = new THREE.SpotLight('#fff1dc', 7, 40, .6, .9, 2); fill.position.set(6, 9, 14); fill.target.position.set(0, 0, 0); scene.add(fill, fill.target);
camera.position.set(0, 9.5, 10.5); camera.lookAt(0, .2, -.8);
await done(S, 'k08', { badges: ['IL'] });
