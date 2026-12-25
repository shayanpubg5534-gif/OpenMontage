// Thumbnail B v3 — A LUXURY NOW?: a house key exhibited like a museum treasure, under glass, behind velvet ropes.
import { THREE, stage, finish, tex, rng } from './common.js';
const S = stage({ fov: 30, exposure: 1.0, envIntensity: .22 });
const { scene, camera, renderer } = S;
const r = rng(4);
renderer.setClearColor('#000', 1);
scene.background = tex(16, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h);
  g.addColorStop(0, '#05060c'); g.addColorStop(.55, '#11131f'); g.addColorStop(1, '#07080d'); c.fillStyle = g; c.fillRect(0, 0, w, h); });
scene.fog = new THREE.Fog('#080a12', 18, 40);

// gallery: dark wall with panelling, polished floor
const wallT = tex(512, 512, (c, w, h) => { c.fillStyle = '#1a1c26'; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(255,255,255,.05)'; c.lineWidth = 6;
  c.strokeRect(40, 40, w - 80, h - 80); c.strokeStyle = 'rgba(0,0,0,.4)'; c.strokeRect(46, 46, w - 92, h - 92); }, [8, 3]);
const wall = new THREE.Mesh(new THREE.PlaneGeometry(60, 20), new THREE.MeshStandardMaterial({ map: wallT, roughness: .9 }));
wall.position.set(0, 10, -9); wall.receiveShadow = true; scene.add(wall);
const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshStandardMaterial({ color: '#0b0b10', roughness: .22, metalness: .3 }));
floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);

// plinth (black stone) with brass plaque
const stone = tex(512, 512, (c, w, h) => { c.fillStyle = '#121218'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 60; i++) { c.strokeStyle = `rgba(255,255,255,${.02 + r() * .05})`; c.lineWidth = .5 + r() * 1.5; c.beginPath();
    let x = r() * w, y = r() * h; c.moveTo(x, y); for (let k = 0; k < 8; k++) { x += (r() - .3) * 80; y += (r() - .5) * 60; c.lineTo(x, y); } c.stroke(); } });
const stoneM = new THREE.MeshStandardMaterial({ map: stone, roughness: .35, metalness: .1 });
const PH = 3.6;
const plinth = new THREE.Mesh(new THREE.BoxGeometry(2.8, PH, 2.8), stoneM); plinth.position.y = PH / 2; plinth.castShadow = plinth.receiveShadow = true; scene.add(plinth);
const cap = new THREE.Mesh(new THREE.BoxGeometry(3.1, .16, 3.1), stoneM); cap.position.y = PH + .08; cap.castShadow = cap.receiveShadow = true; scene.add(cap);
const brassM = new THREE.MeshStandardMaterial({ color: '#d1a456', metalness: 1, roughness: .28 });
const plaqueT = tex(512, 160, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#e2bd73'); g.addColorStop(1, '#a87d38');
  c.fillStyle = g; c.fillRect(0, 0, w, h); c.strokeStyle = 'rgba(70,45,10,.8)'; c.lineWidth = 6; c.strokeRect(10, 10, w - 20, h - 20);
  c.fillStyle = '#3b2708'; c.font = '700 46px "Liberation Serif", serif'; c.textAlign = 'center'; c.fillText('HOMEOWNERSHIP', w / 2, 96, w - 60); });
const plaque = new THREE.Mesh(new THREE.BoxGeometry(1.7, .53, .04), [brassM, brassM, brassM, brassM, new THREE.MeshStandardMaterial({ map: plaqueT, metalness: .9, roughness: .35 }), brassM]);
plaque.position.set(0, PH - .75, 1.42); scene.add(plaque);

// velvet cushion
const cushion = new THREE.Mesh(new THREE.BoxGeometry(2.0, .28, 1.4, 8, 2, 8), new THREE.MeshPhysicalMaterial({ color: '#5a0f18', roughness: .9, sheen: 1, sheenColor: '#d0485a', sheenRoughness: .4 }));
{ const p = cushion.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), y = p.getY(i);
  if (y > 0) p.setY(i, y + .1 * Math.cos(x / 2.0 * Math.PI) * Math.cos(z / 1.4 * Math.PI)); } cushion.geometry.computeVertexNormals(); }
cushion.position.y = PH + .3; cushion.scale.set(1.05, .6, 1.05); cushion.castShadow = cushion.receiveShadow = true; scene.add(cushion);

// the key: bow shaped as a house (with a window), shaft and bit; bevelled brass
// v3: a bigger, bolder house bow (eaves overhang, chimney, door + window cut-outs) and a ~30% thicker shaft and blade
const sh = new THREE.Shape();
sh.moveTo(-.62, 0); sh.lineTo(-.62, .78); sh.lineTo(-.8, .78); sh.lineTo(0, 1.5); sh.lineTo(.36, 1.18); sh.lineTo(.36, 1.42); sh.lineTo(.56, 1.42); sh.lineTo(.56, 1.0);
sh.lineTo(.8, .78); sh.lineTo(.62, .78); sh.lineTo(.62, 0); sh.lineTo(.17, 0); sh.lineTo(.17, -1.95);
sh.lineTo(.5, -1.95); sh.lineTo(.5, -2.18); sh.lineTo(.32, -2.18); sh.lineTo(.32, -2.34); sh.lineTo(.52, -2.34); sh.lineTo(.52, -2.6); sh.lineTo(-.17, -2.6); sh.lineTo(-.17, 0); sh.lineTo(-.62, 0);
const door = new THREE.Path(); door.moveTo(-.4, .14); door.lineTo(-.12, .14); door.lineTo(-.12, .6); door.lineTo(-.4, .6); door.lineTo(-.4, .14); sh.holes.push(door);
const win = new THREE.Path(); win.moveTo(.08, .3); win.lineTo(.42, .3); win.lineTo(.42, .6); win.lineTo(.08, .6); win.lineTo(.08, .3); sh.holes.push(win);
const keyGeo = new THREE.ExtrudeGeometry(sh, { depth: .2, bevelEnabled: true, bevelThickness: .06, bevelSize: .045, bevelSegments: 5, curveSegments: 8 });
keyGeo.center();
const keyM = new THREE.MeshStandardMaterial({ color: '#e8b955', metalness: 1, roughness: .2, envMapIntensity: 2.0 });
const key = new THREE.Mesh(keyGeo, keyM);
key.scale.setScalar(.8); key.rotation.set(.04, -.24, .03); key.position.set(0, PH + .5 + 1.5, .2); key.castShadow = true; scene.add(key);
const rod = new THREE.Mesh(new THREE.CylinderGeometry(.035, .035, 1.8, 12), brassM); rod.position.set(0, PH + 1.1, -.14); scene.add(rod);
const foot = new THREE.Mesh(new THREE.CylinderGeometry(.35, .4, .08, 32), brassM); foot.position.set(0, PH + .48, -.1); scene.add(foot);

// glass bell jar on a brass ring
const jarPts = []; const JR = 1.35, JH = 2.6;
for (let i = 0; i <= 40; i++) jarPts.push(new THREE.Vector2(JR, PH + .18 + JH * i / 40));
for (let i = 1; i <= 30; i++) { const a = i / 30 * Math.PI / 2; jarPts.push(new THREE.Vector2(JR * Math.cos(a), PH + .18 + JH + JR * .8 * Math.sin(a))); }
const glassM = new THREE.MeshPhysicalMaterial({ color: '#ffffff', roughness: .02, transmission: 1, thickness: .06, ior: 1.46, clearcoat: .2, specularIntensity: .6,
  envMapIntensity: 1.0, side: THREE.DoubleSide, transparent: true });
const jar = new THREE.Mesh(new THREE.LatheGeometry(jarPts, 96), glassM); scene.add(jar);
const knob = new THREE.Mesh(new THREE.SphereGeometry(.16, 24, 16), glassM); knob.position.y = PH + .18 + JH + JR * .8 + .1; scene.add(knob);
const ring = new THREE.Mesh(new THREE.CylinderGeometry(JR + .1, JR + .12, .14, 96), brassM); ring.position.y = PH + .23; scene.add(ring);

// velvet rope between two brass stanchions, in front of the exhibit
const postPts = []; for (let i = 0; i <= 50; i++) { const y = 2.6 * i / 50; postPts.push(new THREE.Vector2(.07 + (y < .12 ? .42 * (1 - y / .12) + .05 : 0) + (y > 2.4 ? .06 : 0), y)); }
const posts = [[-3.1, 3.4], [3.1, 3.4]];
for (const [x, z] of posts) { const p = new THREE.Mesh(new THREE.LatheGeometry(postPts, 32), brassM); p.position.set(x, 0, z); p.castShadow = true; scene.add(p);
  const ball = new THREE.Mesh(new THREE.SphereGeometry(.17, 24, 16), brassM); ball.position.set(x, 2.72, z); scene.add(ball); }
const ropeC = new THREE.CatmullRomCurve3([...Array(21)].map((_, i) => { const t = i / 20; return new THREE.Vector3(-3.1 + 6.2 * t, 2.45 - 1.05 * Math.sin(Math.PI * t), 3.4 + .25 * Math.sin(Math.PI * t)); }));
const rope = new THREE.Mesh(new THREE.TubeGeometry(ropeC, 120, .085, 16), new THREE.MeshPhysicalMaterial({ color: '#7a0d1a', roughness: .8, sheen: 1, sheenColor: '#ff5a6a', sheenRoughness: .35 }));
rope.castShadow = true; scene.add(rope);

// light: one hard museum spot from above, a soft wall wash, faint fill
const spot = new THREE.SpotLight('#fff1d6', 140, 30, .17, .35, 2); spot.position.set(.6, 13, 2.2); spot.target.position.set(0, PH, 0);
spot.castShadow = true; spot.shadow.mapSize.set(2048, 2048); spot.shadow.bias = -.0004; scene.add(spot, spot.target);
const wash = new THREE.SpotLight('#6d7fb8', 120, 40, 1.05, 1, 2); wash.position.set(2, 8, 10); wash.target.position.set(1, 6, -9); scene.add(wash, wash.target);
const keyKick = new THREE.SpotLight('#ffe3b0', 22, 9, .22, .6, 2); keyKick.position.set(-2.6, PH + 3.2, 4.2); keyKick.target.position.set(0, PH + 2.2, .2); scene.add(keyKick, keyKick.target);
const keyRim = new THREE.SpotLight('#ffb15e', 30, 9, .3, .7, 2); keyRim.position.set(1.6, PH + 4.5, -3.2); keyRim.target.position.set(0, PH + 2.2, .2); scene.add(keyRim, keyRim.target); // warm back-rim: separates key from wall
scene.add(new THREE.HemisphereLight('#2a3250', '#050506', .35));
// visible beam: a camera-facing plane with soft edges (no hard cone silhouette)
const beamT = tex(256, 512, (c, w, h) => { for (let y = 0; y < h; y++) { const t = y / h, half = w * (.1 + .4 * t), a = .16 * Math.sin(Math.PI * Math.min(1, t * 1.25)) * (1 - t * .6);
  const g = c.createLinearGradient(w / 2 - half, 0, w / 2 + half, 0); g.addColorStop(0, 'rgba(255,238,205,0)'); g.addColorStop(.5, `rgba(255,238,205,${a})`); g.addColorStop(1, 'rgba(255,238,205,0)');
  c.fillStyle = g; c.fillRect(w / 2 - half, y, half * 2, 1); } });
const beam = new THREE.Mesh(new THREE.PlaneGeometry(5.2, 10), new THREE.MeshBasicMaterial({ map: beamT, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
beam.position.set(.3, PH + 4.4, 1.6); scene.add(beam);
const halo = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), new THREE.MeshBasicMaterial({ map: tex(256, 256, (c, w) => { const g = c.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
  g.addColorStop(0, 'rgba(255,190,120,.42)'); g.addColorStop(.5, 'rgba(150,90,60,.14)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, w, w); }),
  transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
halo.position.set(0, PH + 2.4, -8.97); scene.add(halo);   // lies flat on the wall: no intersection edge

camera.position.set(-2.0, 4.6, 12.4);
camera.lookAt(0, 4.3, 0);
camera.setViewOffset(1920, 1080, -470, -60, 1920, 1080);

document.getElementById('ov').innerHTML = `
<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
<defs><filter id="ts" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity=".7"/></filter>
<radialGradient id="vig" cx="62%" cy="45%" r="78%"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".65"/></radialGradient></defs>
<rect width="1920" height="1080" fill="url(#vig)"/>
<g font-family="ID" font-weight="900" filter="url(#ts)">
  <text x="74" y="430" font-size="200" fill="#fff" letter-spacing="-5">A LUXURY</text>
  <text x="66" y="664" font-size="252" fill="#f3b544" letter-spacing="-6">NOW?</text></g>
</svg>`;
finish(S, { bloom: .25, radius: .45, threshold: .95 });
