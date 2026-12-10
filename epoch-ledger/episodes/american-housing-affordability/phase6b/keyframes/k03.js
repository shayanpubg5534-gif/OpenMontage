// K03 · s02a (0:25) · w2 the same counter in 1970. Locked camera and counter line from S01; the light comes from the
// opposite side (warm low afternoon sun from frame right). Harvest-gold laminate, walnut panelling, avocado
// refrigerator, a corded wall phone, a gingham curtain, a generic wall calendar. Historical illustration, no brands.
import { THREE, setup, done, hourglass, placeGlass, paperTex, paper, string, contact, windowSun, std, phys, mesh, box, rbox, tex, rng, noiseTex, woodTex } from './lib.js';
const S = await setup({ fov: 28, exposure: .92, envIntensity: .28 });
const { scene, camera } = S; const r = rng(70);
scene.background = new THREE.Color('#d9c29a'); scene.fog = new THREE.Fog('#d8c49c', 30, 70);

// counter: harvest-gold boomerang laminate with an aluminium edge band, walnut base doors
const lam = tex(1024, 512, (c, w, h) => { c.fillStyle = '#cfa04c'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 420; i++) { const x = r() * w, y = r() * h, s = 4 + r() * 8, a = r() * 6; c.strokeStyle = `rgba(${r() < .5 ? '130,90,30' : '245,215,150'},.22)`; c.lineWidth = 1.5;
    c.beginPath(); c.moveTo(x - Math.cos(a) * s, y - Math.sin(a) * s); c.quadraticCurveTo(x + Math.sin(a) * s * .4, y - Math.cos(a) * s * .4, x + Math.cos(a) * s, y + Math.sin(a) * s); c.stroke(); } }, [6, 1.2]);
rbox(60, .5, 10.4, .04, std({ map: lam, roughness: .45 }), 0, -.25, -.9, scene);
box(60, .55, .12, std({ color: '#c8ccd0', metalness: 1, roughness: .25 }), 0, -.27, 4.33, scene);
const walnut = woodTex('#5a3a22', { seed: 3, rep: [1, 2], dark: [30, 15, 5] });
for (let x = -29; x < 30; x += 6) { rbox(5.8, 8.6, .5, .03, std({ map: walnut, roughness: .5 }), x + 3, -4.95, 4.05, scene);
  box(1.2, .25, .2, std({ color: '#b8935a', metalness: 1, roughness: .35 }), x + 3, -1.4, 4.4, scene); }
// backsplash: harvest-gold square tile; upper wall: walnut tongue-and-groove panelling
const tile = tex(512, 512, (c, w, h) => { c.fillStyle = '#9a7a40'; c.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { const g = c.createLinearGradient(x, y, x + 60, y + 60); g.addColorStop(0, '#dcb26a'); g.addColorStop(1, '#c79a4c');
    c.fillStyle = g; c.fillRect(x + 3, y + 3, 58, 58); } }, [16, 1.2]);
mesh(new THREE.PlaneGeometry(60, 4.6), phys({ map: tile, roughness: .3, clearcoat: .5 }), 0, 2.3, -6, scene);
const panel = tex(1024, 1024, (c, w, h) => { c.fillStyle = '#6e4a2c'; c.fillRect(0, 0, w, h);
  for (let x = 0; x < w; x += 64) { c.fillStyle = `rgba(${40 + r() * 30},${20 + r() * 15},8,.35)`; c.fillRect(x, 0, 64, h); c.fillStyle = 'rgba(20,10,4,.75)'; c.fillRect(x, 0, 3, h);
    for (let k = 0; k < 18; k++) { c.strokeStyle = `rgba(30,15,5,${.1 + r() * .15})`; c.lineWidth = 1 + r() * 2; c.beginPath(); const gx = x + 6 + r() * 54; c.moveTo(gx, 0);
      for (let y = 0; y <= h; y += 32) c.lineTo(gx + Math.sin(y / 90 + k) * 3, y); c.stroke(); } } }, [8, 2]);
mesh(new THREE.PlaneGeometry(60, 30), std({ map: panel, roughness: .55 }), 0, 19.6, -6.02, scene);
// upper cabinets: walnut with brass pulls
for (let x = -6; x < 29; x += 6) { rbox(5.9, 7, 3.4, .03, std({ map: walnut, roughness: .5 }), x + 3, 8.1, -4.3, scene);
  box(.25, 1.1, .2, std({ color: '#b8935a', metalness: 1, roughness: .35 }), x + 5.2, 5.4, -2.5, scene); }
// avocado refrigerator at frame right, rounded top, chrome handle
const fr = rbox(8, 24, 7, .9, std({ color: '#7f8b3a', roughness: .35, metalness: .1 }), 14.6, 6, -2.4, scene);
box(.35, 5, .5, std({ color: '#d7dade', metalness: 1, roughness: .2 }), 11.1, 6, 1.3, scene);
// corded wall phone and a generic 1970 calendar on the panelling (left)
const ph = new THREE.Group(); rbox(1.6, 2.6, .9, .25, std({ color: '#d9c48c', roughness: .4 }), 0, 0, 0, ph);
rbox(.7, 2.8, .7, .3, std({ color: '#d9c48c', roughness: .4 }), -1.25, 0, .4, ph);
const coil = []; for (let i = 0; i <= 160; i++) { const t = i / 160; coil.push(new THREE.Vector3(-1.25 + Math.cos(t * 60) * .18, -1.4 - t * 1.0, .5 + Math.sin(t * 60) * .18 + t * 1.2)); }
mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(coil), 400, .04, 6), std({ color: '#cdb67a', roughness: .5 }), 0, 0, 0, ph);
ph.scale.setScalar(.62); ph.position.set(6.4, 3.2, -5.6); scene.add(ph);
const calT = paperTex(520, 700, [{ t: '1970', size: 120, weight: 800, font: 'Fraunces', color: '#8b3a26', align: 'center' }, { t: 'OCTOBER', size: 46, weight: 700, align: 'center', gap: 10 }], { pad: 40, bg: '#f2ead6', seed: 3 });
const cal = paper(calT, 3.1, 4.17, { curl: .01 }); cal.position.set(-1.5, 10.3, -5.9); scene.add(cal);
const grid = tex(520, 380, (c, w, h) => { c.fillStyle = '#f2ead6'; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(60,40,20,.5)'; c.lineWidth = 2;
  for (let i = 0; i <= 7; i++) { c.beginPath(); c.moveTo(20 + i * 68, 10); c.lineTo(20 + i * 68, h - 10); c.stroke(); } for (let j = 0; j <= 5; j++) { c.beginPath(); c.moveTo(20, 10 + j * 72); c.lineTo(w - 24, 10 + j * 72); c.stroke(); } });
mesh(new THREE.PlaneGeometry(2.9, 2.1), std({ map: grid, roughness: .9 }), -1.5, 8.6, -5.88, scene);
// a chrome two-slot toaster on the counter (rounded loaf shape)
const toast = rbox(2.4, 1.6, 1.4, .42, std({ color: '#dfe2e6', metalness: 1, roughness: .18 }), 9.6, .8, -3.9, scene);
box(.5, .5, .25, std({ color: '#2a2018', roughness: .5 }), 9.6, .55, -3.15, scene); contact(3.2, 2.2, .35, scene, 9.6, .004, -3.9);
// gingham curtain at the window on the right (off-frame window; we see the curtain edge and its sunlight)
const ging = tex(256, 256, (c, w, h) => { c.fillStyle = '#f4ecdc'; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(196,72,52,.45)';
  for (let x = 0; x < w; x += 32) c.fillRect(x, 0, 16, h); for (let y = 0; y < h; y += 32) c.fillRect(0, y, w, 16); }, [6, 8]);
const cg = new THREE.PlaneGeometry(6, 16, 40, 4); const cp = cg.attributes.position; for (let i = 0; i < cp.count; i++) cp.setZ(i, Math.sin(cp.getX(i) * 3.2) * .3);
cg.computeVertexNormals(); const curtain = mesh(cg, std({ map: ging, roughness: .9, side: THREE.DoubleSide }), 20, 12, -5.4, scene);

// the 1970 hourglass: teak, visibly shorter (5.4 against 9.5), on the same spot as 2025's
const h70 = 3.4 * 5.4 / 9.5;
scene.add(placeGlass(hourglass({ level: .5, style: 'teak1970', seed: 7, sand: '#d49a4e' }), h70, -3.5, 0, -1.4, .3));
contact(2.6, 2.6, .5, scene, -3.5, .004, -1.4);
const tT = paperTex(700, 200, [{ t: '1970 · same model', size: 62, weight: 700, color: '#3a2a1a', align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3e9d2', hole: [40, 100], seed: 5 });
const tg = paper(tT, 3.2, 3.2 * 200 / 700, { curl: .02 }); tg.position.set(-.4, .48, 2.1); tg.rotation.set(-.22, .08, 0); scene.add(tg); contact(2.8, .6, .3, scene, -.3, .004, 1.5);
scene.add(string([[-2.9, 1.95, -1.0], [-2.2, 1.0, .2], [-1.95, .6, 1.95]], '#c8a870', .012));
// late-afternoon sun from the right, through the curtained window; warm bounce
windowSun(scene, { dir: [-1, -.32, -.22], color: '#ffc78a', intensity: 7.0, aim: [-1, 1, 0], dist: 13, cols: 2, rows: 3, pw: 2.8, ph: 2.6, bar: .28, span: 18 });
scene.add(new THREE.HemisphereLight('#ffe2b8', '#6b4a2c', .26));
const fill = new THREE.SpotLight('#ffe9cc', 6, 40, .6, .9, 2); fill.position.set(-6, 6, 14); fill.target.position.set(0, 1, 0); scene.add(fill, fill.target);

camera.position.set(2.6, 3.0, 20.5); camera.lookAt(2.3, 2.75, -1); // the K02 camera, locked: only the era changes
const plate = new URLSearchParams(location.search).get('plate');
await done(S, 'k03', plate ? { nocap: true } : { badges: ['MD', 'IL'], credit: 'Census Bureau: CPS ASEC H-5; New Residential Sales',
  html: `<div class="fig" style="left:96px;top:180px;font-size:132px;color:#7a3f12;background:rgba(246,232,204,.74);backdrop-filter:blur(14px);padding:20px 28px 18px;border-radius:14px">5.4<span style="font-size:66px;font-weight:600;color:#2b1e12;margin-left:18px">years</span>
  <div style="font:600 36px/1.25 Inter;color:#2b1e12;margin-top:10px">same model · 1970 prices and pay</div></div>` },
  { ao: .9, aoRadius: .5, dof: { focus: 21.5, aperture: .0005, maxblur: .006 }, vignette: .32, split: ['#5a4a3a', '#ffd9a0', .06] });
