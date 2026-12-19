// Thumbnail B v4 — A LUXURY NOW?, environmental treatment: a daylit ivory-stone gallery. The house key is the exhibit,
// under glass on a cushion, set against a deep-green niche so the gold separates at any size.
import { THREE, stage, finish, tex, rng } from './common.js';
const S = stage({ fov: 30, exposure: .85, envIntensity: .3 });
const { scene, camera, renderer } = S;
const r = rng(4);
renderer.setClearColor('#e8e0d2', 1);
scene.background = tex(16, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h);
  g.addColorStop(0, '#efe8dc'); g.addColorStop(.55, '#e4dccd'); g.addColorStop(1, '#d9d0c0'); c.fillStyle = g; c.fillRect(0, 0, w, h); });
scene.fog = new THREE.Fog('#d9cfbd', 40, 110);

// gallery: ivory limestone wall in ashlar courses, pilasters, a cornice, and a deep-green arched niche behind the exhibit
const wallT = tex(1024, 1024, (c, w, h) => { c.fillStyle = '#e9e1d2'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 9000; i++) { const v = 200 + r() * 40; c.fillStyle = `rgba(${v},${v - 8},${v - 22},.18)`; c.fillRect(r() * w, r() * h, 2, 2); }
  c.strokeStyle = 'rgba(120,105,85,.22)'; c.lineWidth = 3;
  for (let y = 0, row = 0; y <= h; y += 128, row++) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke();
    for (let x = (row % 2) * 128; x < w; x += 256) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 128); c.stroke(); } } }, [6, 2.5]);
const wallM = new THREE.MeshStandardMaterial({ map: wallT, roughness: .85 });
const wall = new THREE.Mesh(new THREE.PlaneGeometry(60, 20), wallM);
wall.position.set(0, 10, -9); wall.receiveShadow = true; scene.add(wall);
const ivoryM = new THREE.MeshStandardMaterial({ color: '#efe8da', roughness: .7 });
for (const x of [-11, -4.6, 4.6, 11]) { const p = new THREE.Mesh(new THREE.BoxGeometry(1.1, 20, .5), ivoryM); p.position.set(x, 10, -8.75); p.castShadow = p.receiveShadow = true; scene.add(p);
  const base = new THREE.Mesh(new THREE.BoxGeometry(1.4, .6, .7), ivoryM); base.position.set(x, .3, -8.7); scene.add(base); }
const cornice = new THREE.Mesh(new THREE.BoxGeometry(60, .5, .9), ivoryM); cornice.position.set(0, 11.6, -8.6); cornice.castShadow = cornice.receiveShadow = true; scene.add(cornice);
const skirting = new THREE.Mesh(new THREE.BoxGeometry(60, .45, .3), ivoryM); skirting.position.set(0, .22, -8.85); scene.add(skirting);
const nicheShape = new THREE.Shape(); const NW = 3.4, NH = 8.4;
nicheShape.moveTo(-NW, 0); nicheShape.lineTo(-NW, NH); nicheShape.absarc(0, NH, NW, Math.PI, 0, true); nicheShape.lineTo(NW, 0); nicheShape.lineTo(-NW, 0);
const nicheM = new THREE.MeshStandardMaterial({ color: '#27443d', roughness: .95 });
const niche = new THREE.Mesh(new THREE.ShapeGeometry(nicheShape, 48), nicheM); niche.position.set(0, .45, -8.96); niche.receiveShadow = true; scene.add(niche);
const archPts = new THREE.CurvePath(); { const q = new THREE.Shape(); q.moveTo(-NW - .25, 0); q.lineTo(-NW - .25, NH); q.absarc(0, NH, NW + .25, Math.PI, 0, true); q.lineTo(NW + .25, 0);
  const tube = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q.getSpacedPoints(120).map(p => new THREE.Vector3(p.x, p.y, 0))), 240, .13, 12), ivoryM);
  tube.position.set(0, .45, -8.85); tube.castShadow = true; scene.add(tube); }
// polished white marble floor with grey veins
const marble = tex(1024, 1024, (c, w, h) => { c.fillStyle = '#ece8e1'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 40; i++) { c.strokeStyle = `rgba(110,105,100,${.08 + r() * .18})`; c.lineWidth = .6 + r() * 2.2; c.beginPath();
    let x = r() * w, y = r() * h; c.moveTo(x, y); for (let k = 0; k < 14; k++) { x += (r() - .35) * 90; y += (r() - .5) * 50; c.lineTo(x, y); } c.stroke(); }
  c.strokeStyle = 'rgba(90,85,80,.35)'; c.lineWidth = 2; for (let x = 0; x <= w; x += 256) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); c.beginPath(); c.moveTo(0, x); c.lineTo(w, x); c.stroke(); } }, [8, 8]);
const floor = new THREE.Mesh(new THREE.PlaneGeometry(60, 60), new THREE.MeshPhysicalMaterial({ map: marble, roughness: .18, clearcoat: .6, clearcoatRoughness: .1 }));
floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);

// plinth (black stone) with brass plaque
const stone = tex(512, 512, (c, w, h) => { c.fillStyle = '#d8ccb6'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 60; i++) { c.strokeStyle = `rgba(150,130,100,${.08 + r() * .14})`; c.lineWidth = .5 + r() * 1.5; c.beginPath();
    let x = r() * w, y = r() * h; c.moveTo(x, y); for (let k = 0; k < 8; k++) { x += (r() - .3) * 80; y += (r() - .5) * 60; c.lineTo(x, y); } c.stroke(); } });
const stoneM = new THREE.MeshStandardMaterial({ map: stone, roughness: .55, metalness: 0 });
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

// light: a skylight (soft daylight from above-left), a warm gallery spot on the exhibit, a rim from behind for the gold
scene.add(new THREE.HemisphereLight('#fff6e8', '#8f8270', .55));
const sky = new THREE.DirectionalLight('#fff4e2', 1.7); sky.position.set(-6, 16, 8); sky.target.position.set(0, 3, -2); sky.castShadow = true;
sky.shadow.mapSize.set(2048, 2048); Object.assign(sky.shadow.camera, { left: -14, right: 14, top: 14, bottom: -6, near: 1, far: 50 }); sky.shadow.bias = -.0004; scene.add(sky, sky.target);
const spot = new THREE.SpotLight('#fff1d6', 90, 30, .2, .5, 2); spot.position.set(.6, 13, 2.2); spot.target.position.set(0, PH + 1.6, 0); scene.add(spot, spot.target);
const keyKick = new THREE.SpotLight('#ffe9c4', 26, 9, .22, .6, 2); keyKick.position.set(-2.6, PH + 3.2, 4.2); keyKick.target.position.set(0, PH + 2.2, .2); scene.add(keyKick, keyKick.target);
const keyRim = new THREE.SpotLight('#ffc77a', 36, 9, .3, .7, 2); keyRim.position.set(1.6, PH + 4.5, -3.2); keyRim.target.position.set(0, PH + 2.2, .2); scene.add(keyRim, keyRim.target);

camera.position.set(-2.0, 4.6, 12.4);
camera.lookAt(0, 4.3, 0);
camera.setViewOffset(1920, 1080, -470, -60, 1920, 1080);

document.getElementById('ov').innerHTML = `
<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
<defs><filter id="ts" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#fff8ec" flood-opacity=".6"/></filter>
<radialGradient id="vig" cx="62%" cy="45%" r="80%"><stop offset=".6" stop-color="#5a4a33" stop-opacity="0"/><stop offset="1" stop-color="#5a4a33" stop-opacity=".28"/></radialGradient></defs>
<rect width="1920" height="1080" fill="url(#vig)"/>
<g font-family="ID" font-weight="900" filter="url(#ts)">
  <text x="74" y="430" font-size="200" fill="#1d1a16" letter-spacing="-5">A LUXURY</text>
  <text x="66" y="664" font-size="252" fill="#7a1c24" letter-spacing="-6">NOW?</text></g>
</svg>`;
finish(S, { bloom: .12, radius: .4, threshold: .98 });
