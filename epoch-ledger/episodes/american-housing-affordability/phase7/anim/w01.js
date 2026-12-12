// Phase 7 · w1/w2 kitchen pair for the cold open: the 1970 counter of key frame K03, as a function, so it can share one
// scene with the 2025 counter (phase6b/keyframes/s01.js) and the time-slip can transform one room into the other.
// The 1970 set below is the approved K03 build (phase6b/keyframes/k03.js lines 8-65: unchanged geometry, materials and
// light) plus one new prop: the 1970 savings tin standing where the 2025 jar stands. Historical illustration, no brands.
import { THREE, hourglass, placeGlass, paperTex, paper, string, contact, windowSun, std, phys, mesh, box, rbox, tex, rng, noiseTex, woodTex } from '../../phase6b/keyframes/lib.js';

export function build1970(scene) {
  const r = rng(70);
  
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
  const glass70 = placeGlass(hourglass({ level: .5, style: 'teak1970', seed: 7, sand: '#d49a4e' }), h70, -3.5, 0, -1.4, .3); scene.add(glass70);
  contact(2.6, 2.6, .5, scene, -3.5, .004, -1.4);
  const tT = paperTex(700, 200, [{ t: '1970 · same model', size: 62, weight: 700, color: '#3a2a1a', align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3e9d2', hole: [40, 100], seed: 5 });
  const tg = paper(tT, 3.2, 3.2 * 200 / 700, { curl: .02 }); tg.position.set(-.4, .48, 2.1); tg.rotation.set(-.22, .08, 0); scene.add(tg); contact(2.8, .6, .3, scene, -.3, .004, 1.5);
  scene.add(string([[-2.9, 1.95, -1.0], [-2.2, 1.0, .2], [-1.95, .6, 1.95]], '#c8a870', .012));
  // late-afternoon sun from the right, through the curtained window; warm bounce
  windowSun(scene, { dir: [-1, -.32, -.22], color: '#ffc78a', intensity: 7.0, aim: [-1, 1, 0], dist: 13, cols: 2, rows: 3, pw: 2.8, ph: 2.6, bar: .28, span: 18 });
  scene.add(new THREE.HemisphereLight('#ffe2b8', '#6b4a2c', .26));
  const fill = new THREE.SpotLight('#ffe9cc', 6, 40, .6, .9, 2); fill.position.set(-6, 6, 14); fill.target.position.set(0, 1, 0); scene.add(fill, fill.target);
  
  // the 1970 savings tin (new in Phase 7): a painted steel can with a rolled rim and a hand-lettered paper band
  const tin = new THREE.Group(), tinM = std({ color: '#8a3a2a', metalness: .6, roughness: .38 }), rimM = std({ color: '#c9ccd0', metalness: 1, roughness: .25 });
  mesh(new THREE.CylinderGeometry(1.25, 1.25, 3.4, 64), tinM, 0, 1.7, 0, tin);
  for (const y of [.05, 3.38]) { const t = mesh(new THREE.TorusGeometry(1.25, .07, 10, 64), rimM, 0, y, 0, tin); t.rotation.x = Math.PI / 2; }
  mesh(new THREE.CylinderGeometry(1.29, 1.29, .3, 64), rimM, 0, 3.5, 0, tin);
  mesh(new THREE.BoxGeometry(.9, .08, .18), std({ color: '#1a1510', roughness: .6 }), 0, 3.67, 0, tin); // coin slot
  const band = tex(900, 260, (c, w, h) => { c.fillStyle = '#efe3c4'; c.fillRect(0, 0, w, h); const q = rng(19); for (let i = 0; i < 2200; i++) { c.fillStyle = `rgba(120,90,40,${q() * .08})`; c.fillRect(q() * w, q() * h, 2, 2); }
    c.font = '800 92px Fraunces'; c.fillStyle = '#3a2416'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText('DOWN PAYMENT', w / 2, h / 2 + 6); });
  const tinFace = Math.atan2(2.6 - 7.7, 20.5 + 1.2), arc = 1.6;
  const B = mesh(new THREE.CylinderGeometry(1.262, 1.262, 1.1, 64, 1, true, tinFace - arc / 2, arc), std({ map: band, roughness: .85 }), 0, 1.75, 0, tin); B.castShadow = false;
  tin.position.set(7.7, 0, -1.2); scene.add(tin); contact(3.0, 3.0, .5, scene, 7.7, .004, -1.2);
  return { glass70, tag70: tg, tin };
}
