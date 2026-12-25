// K08 · s07e (3:51) · w1 the 2025 kitchen, morning. "It has two." 6B: two printed pay statements, each with its
// detachable check (amounts masked, no names, no employer marks), laid side by side; two work lanyards with flat
// woven straps, metal clips and blank ID cards; the two mugs. Soft morning light (no hard window bars on the paper).
import { THREE, setup, done, hourglass, placeGlass, paper, contact, sunLight, std, mesh, rbox, box, tex, rng } from './lib.js';
import { kitchen2025 } from './kitchen.js';
const S = await setup({ fov: 34, exposure: .9, envIntensity: .34 });
const { scene, camera } = S, r = rng(8);
scene.background = new THREE.Color('#c9d2d8'); scene.fog = new THREE.Fog('#d7dde2', 30, 70);
const K = kitchen2025(S);
K.mugs[0].position.set(5.2, 0, -3.4); K.mugs[1].position.set(7.3, 0, -2.6);
scene.add(placeGlass(hourglass({ level: .42, style: 'ash2025', seed: 3 }), 3.4, -7.6, 0, -3.6, .3)); contact(3.4, 3.4, .5, scene, -7.6, .004, -3.6);
// pay statement + check: top two thirds the statement, a perforation, the check below; every amount is a masked bar
const stub = (seed) => tex(760, 1240, (c, w, h) => { const q = rng(seed); c.fillStyle = '#f6f3ec'; c.fillRect(0, 0, w, h);
  c.fillStyle = '#2d3a48'; c.font = '800 44px Inter'; c.fillText('EARNINGS STATEMENT', 40, 76);
  c.fillStyle = '#7a8794'; c.font = '600 28px Inter'; c.fillText('PAY PERIOD · BIWEEKLY', 40, 120);
  c.fillStyle = '#d9dfe6'; c.fillRect(40, 146, w - 80, 4);
  c.font = '600 28px Inter'; c.fillStyle = '#56626e'; ['Regular hours', 'Gross pay', 'Federal tax', 'Social Security', 'Medicare', 'Health plan'].forEach((t, i) => {
    c.fillText(t, 40, 200 + i * 54); c.fillStyle = '#c6ced7'; c.fillRect(w - 230, 180 + i * 54, 190, 24); c.fillStyle = '#56626e'; });
  c.fillStyle = '#2d3a48'; c.font = '800 34px Inter'; c.fillText('NET PAY', 40, 560); c.fillStyle = '#9aa6b2'; c.fillRect(w - 260, 534, 220, 32);
  c.strokeStyle = '#a8b2bc'; c.setLineDash([12, 9]); c.lineWidth = 3; c.beginPath(); c.moveTo(0, 640); c.lineTo(w, 640); c.stroke(); c.setLineDash([]);
  c.fillStyle = '#e9efe9'; c.fillRect(0, 646, w, h - 646);
  for (let i = 0; i < 26; i++) { c.strokeStyle = `rgba(80,120,100,${.05 + q() * .05})`; c.lineWidth = 2; c.beginPath(); c.moveTo(0, 660 + i * 22); c.bezierCurveTo(w * .3, 640 + i * 22, w * .6, 690 + i * 22, w, 660 + i * 22); c.stroke(); }
  c.fillStyle = '#2d3a48'; c.font = '700 28px Inter'; c.fillText('PAY TO THE ORDER OF', 40, 740); c.fillStyle = '#c6ced7'; c.fillRect(40, 760, w - 300, 30);
  c.fillStyle = '#2d3a48'; c.fillText('$', w - 230, 790); c.strokeStyle = '#2d3a48'; c.lineWidth = 3; c.strokeRect(w - 200, 756, 160, 44); c.fillStyle = '#9aa6b2'; c.fillRect(w - 190, 766, 140, 24);
  c.fillStyle = '#c6ced7'; c.fillRect(40, 850, w - 80, 22); c.fillStyle = '#56626e'; c.font = '600 24px Inter'; c.fillText('NON-NEGOTIABLE', 40, 950);
  c.strokeStyle = '#2d3a48'; c.lineWidth = 2; c.beginPath(); c.moveTo(w - 330, 1040); c.lineTo(w - 40, 1040); c.stroke();
  c.fillStyle = '#2d3a48'; c.font = '500 30px Inter'; c.fillText('⑆ 0000 ⑆ 000000 ⑈ 0000', 40, 1170); });
const s1 = paper(stub(3), 3.4, 5.55, { curl: .004 }); s1.rotation.set(-Math.PI / 2, 0, .06); s1.position.set(-2.1, .02, .2); scene.add(s1);
const s2 = paper(stub(7), 3.4, 5.55, { curl: .004 }); s2.rotation.set(-Math.PI / 2, 0, -.05); s2.position.set(1.9, .021, .1); scene.add(s2);
// a woven placemat under the two statements so the paper separates from the pale quartz
const mat = tex(512, 384, (c, w, h) => { c.fillStyle = '#7d7468'; c.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 6) { c.fillStyle = y % 12 ? 'rgba(255,255,255,.06)' : 'rgba(0,0,0,.10)'; c.fillRect(0, y, w, 3); }
  for (let x = 0; x < w; x += 9) { c.fillStyle = 'rgba(0,0,0,.05)'; c.fillRect(x, 0, 2, h); } });
rbox(9.4, .06, 6.8, .2, std({ map: mat, roughness: .95 }), 0, .03, .15, scene);
s1.position.y = s2.position.y = .075;
// lanyard: a flat woven ribbon (a thin box swept along a loose loop), a metal swivel clip, a clear sleeve and a blank card
const ribbon = (pts, col) => { const curve = new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p)), true), N = 220, g = new THREE.Group();
  const M = std({ color: col, roughness: .75, map: tex(64, 64, (c, w, h) => { c.fillStyle = col; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(255,255,255,.12)'; for (let y = 0; y < h; y += 4) c.fillRect(0, y, w, 1); }, [40, 1]) });
  for (let i = 0; i < N; i++) { const a = curve.getPoint(i / N), b = curve.getPoint((i + 1) / N), d = b.clone().sub(a);
    const seg = new THREE.Mesh(new THREE.BoxGeometry(.5, .05, d.length() * 1.05), M); seg.position.copy(a.clone().add(b).multiplyScalar(.5)); seg.lookAt(b.x, seg.position.y, b.z); seg.castShadow = seg.receiveShadow = true; g.add(seg); }
  return g; };
const lanyard = (x, z, col, rot) => { const g = new THREE.Group();
  g.add(ribbon([[0, .03, 0], [-1.6, .03, -1.4], [-1.2, .03, -3.6], [.4, .03, -4.2], [1.7, .03, -2.6], [1.1, .03, -.6]], col));
  const metal = std({ color: '#b9bec4', metalness: 1, roughness: .25 });
  rbox(.62, .22, .9, .08, metal, .4, .12, .4, g); mesh(new THREE.TorusGeometry(.22, .06, 8, 20), metal, .4, .1, .95, g).rotation.x = Math.PI / 2;
  rbox(2.2, .08, 3.0, .12, std({ color: '#eef3f7', roughness: .12, transparent: true, opacity: .9 }), .4, .07, 2.6, g);
  const card = tex(440, 600, (c, w, h) => { c.fillStyle = '#ffffff'; c.fillRect(0, 0, w, h); c.fillStyle = col; c.fillRect(0, 0, w, 120);
    c.fillStyle = '#d7dde3'; c.fillRect(40, 170, 170, 210); c.fillStyle = '#b4bec8'; c.beginPath(); c.arc(125, 245, 50, 0, 7); c.fill(); c.fillRect(65, 300, 120, 80);
    c.fillStyle = '#c6ced7'; c.fillRect(240, 190, 160, 26); c.fillRect(240, 240, 120, 22); c.fillRect(40, 430, 360, 26); c.fillRect(40, 480, 260, 22); });
  const cm = mesh(new THREE.PlaneGeometry(1.95, 2.66), std({ map: card, roughness: .4 }), .4, .115, 2.65, g); cm.rotation.x = -Math.PI / 2;
  g.position.set(x, 0, z); g.rotation.y = rot; scene.add(g); contact(4, 6, .2, scene, x, .003, z - .5); return g; };
lanyard(-5.7, 1.4, '#1f6f6a', 1.1).scale.setScalar(.72); lanyard(5.5, 1.8, '#c0622a', -1.0).scale.setScalar(.72);
// soft morning light: a broad sun with a wide penumbra (no window-bar shadows), a cool sky fill, a warm bounce
const sun = sunLight(scene, { dir: [.8, -.9, -.45], color: '#fff3e2', intensity: 3.0, aim: [0, 0, 0], span: 16 }); sun.shadow.radius = 10; sun.shadow.blurSamples = 20;
S.renderer.shadowMap.type = THREE.VSMShadowMap;
scene.add(new THREE.HemisphereLight('#dfe8f2', '#a49c90', .55));
const fill = new THREE.SpotLight('#fff1dc', 9, 40, .7, .9, 2); fill.position.set(-4, 10, 14); fill.target.position.set(0, 0, 0); scene.add(fill, fill.target);
camera.position.set(-.4, 8.2, 11.6); camera.lookAt(-.1, .1, -.2);
await done(S, 'k08', { badges: ['IL'] }, { ao: 1, aoRadius: .5, dof: { focus: 13.6, aperture: .0007, maxblur: .006 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });
