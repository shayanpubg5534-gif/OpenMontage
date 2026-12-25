// Thumbnail C v3 — HOW MANY YEARS?: a glass hourglass; gold coins drain from the top bulb onto a lit American house below.
import { THREE, stage, finish, colonialHouse, tex, rng } from './common.js';
const S = stage({ fov: 33, exposure: .95, envIntensity: .3 });
const { scene, camera, renderer } = S;
const r = rng(7);
renderer.setClearColor('#000', 1);
scene.fog = new THREE.Fog('#0b1022', 22, 42);

scene.background = tex(16, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h);
  g.addColorStop(0, '#060a18'); g.addColorStop(.6, '#121a34'); g.addColorStop(1, '#0a0d18'); c.fillStyle = g; c.fillRect(0, 0, w, h); });

// glass profile (y up, neck at NY)
const HT = 8.6, NY = 4.3, R = 2.45, NECK = .17;
const prof = (y) => { const t = Math.abs(NY - y) / (NY - .12); return NECK + (R - NECK) * Math.pow(Math.max(0, Math.sin(Math.PI * Math.min(t, 1) * .6)), .42); };
const pts = []; for (let i = 0; i <= 160; i++) { const y = .12 + (HT - .24) * i / 160; pts.push(new THREE.Vector2(prof(y), y)); }
const glassM = new THREE.MeshPhysicalMaterial({ color: '#ffffff', metalness: 0, roughness: .015, transmission: 1, thickness: .1, ior: 1.46,
  clearcoat: .2, clearcoatRoughness: .03, specularIntensity: .4, envMapIntensity: 1.15, side: THREE.DoubleSide, transparent: true });
const glass = new THREE.Mesh(new THREE.LatheGeometry(pts, 96), glassM);
glass.renderOrder = 2; scene.add(glass);

// walnut + brass frame
const walnut = tex(512, 512, (c, w, h) => { c.fillStyle = '#3b2416'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 140; i++) { c.strokeStyle = `rgba(${20 + r() * 40},${10 + r() * 20},${5},${.25 + r() * .3})`; c.lineWidth = 1 + r() * 3;
    c.beginPath(); const y = r() * h; c.moveTo(0, y); for (let x = 0; x <= w; x += 16) c.lineTo(x, y + Math.sin(x / 60 + i) * 6); c.stroke(); } });
const woodM = new THREE.MeshStandardMaterial({ map: walnut, roughness: .45, metalness: 0 });
const brassM = new THREE.MeshStandardMaterial({ color: '#c99a4a', metalness: 1, roughness: .3 });
for (const y of [-.2, HT + .2]) {
  const plate = new THREE.Mesh(new THREE.CylinderGeometry(2.95, 3.05, .42, 96), woodM); plate.position.y = y; scene.add(plate);
  for (const dy of [-.2, .2]) { const ring = new THREE.Mesh(new THREE.TorusGeometry(3.0, .045, 12, 96), brassM); ring.rotation.x = Math.PI / 2; ring.position.y = y + dy; scene.add(ring); }
}
const postPts = []; for (let i = 0; i <= 60; i++) { const y = HT * i / 60, t = y / HT; postPts.push(new THREE.Vector2(.11 + .05 * Math.pow(Math.sin(t * Math.PI * 6), 2) + .04 * Math.cos(t * Math.PI * 2), y)); }
for (const a of [Math.PI * .36, Math.PI, -Math.PI * .36]) {
  const post = new THREE.Mesh(new THREE.LatheGeometry(postPts, 24), brassM); post.position.set(Math.sin(a) * 2.68, 0, Math.cos(a) * 2.68); scene.add(post);
}
// table
const table = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({ color: '#0d0907', roughness: .4, metalness: .1 }));
table.rotation.x = -Math.PI / 2; table.position.y = -.41; table.receiveShadow = true; scene.add(table);

// coins (instanced): reeded edge, raised rim and rings on the face (generic, no currency design)
const faceBump = tex(256, 256, (c, w) => { c.fillStyle = '#808080'; c.fillRect(0, 0, w, w); const m = w / 2;
  c.strokeStyle = '#fff'; c.lineWidth = 14; c.beginPath(); c.arc(m, m, m - 10, 0, 7); c.stroke();
  c.lineWidth = 4; c.beginPath(); c.arc(m, m, m - 40, 0, 7); c.stroke();
  c.fillStyle = '#d0d0d0'; c.beginPath(); c.moveTo(m - 46, m + 34); c.lineTo(m - 46, m - 6); c.lineTo(m, m - 48); c.lineTo(m + 46, m - 6); c.lineTo(m + 46, m + 34); c.fill(); }, null, false);
const edgeBump = tex(512, 16, (c, w, h) => { for (let x = 0; x < w; x += 4) { c.fillStyle = x % 8 ? '#fff' : '#333'; c.fillRect(x, 0, 4, h); } }, null, false);
const gold = { color: '#f0bb52', metalness: 1, roughness: .24 };
const coinMats = [new THREE.MeshStandardMaterial({ ...gold, bumpMap: edgeBump, bumpScale: 2 }),
  new THREE.MeshStandardMaterial({ ...gold, bumpMap: faceBump, bumpScale: 3 }), new THREE.MeshStandardMaterial({ ...gold, bumpMap: faceBump, bumpScale: 3 })];
const CR = .27, CT = .055;
const coinGeo = new THREE.CylinderGeometry(CR, CR, CT, 40);
const coins = [];
const inside = (x, y, z, pad = CR + .08) => Math.hypot(x, z) < prof(y) - pad;
// top bulb: a heap that falls toward the neck (sand-like surface dipping at the centre)
for (let n = 0; n < 1300; n++) {
  const y = NY + .5 + r() * 2.6, ang = r() * Math.PI * 2, rr = Math.sqrt(r()) * (prof(y) - .35);
  const surf = NY + 2.2 + .8 * (rr / R);          // surface height rises toward the wall
  if (y > surf || !inside(Math.cos(ang) * rr, y, Math.sin(ang) * rr)) continue;
  const tip = r() < .15 ? 1.4 : .5; coins.push([Math.cos(ang) * rr, y, Math.sin(ang) * rr, (r() - .5) * tip, r() * 6, (r() - .5) * tip]);
}
// the falling stream through the neck
for (let k = 0; k < 12; k++) { const y = NY + .2 - k * .22; coins.push([(r() - .5) * .06, y, (r() - .5) * .06, 1.2 + (r() - .5) * .8, r() * 6, (r() - .5) * .8]); }
// lower bulb: a low mound of coins the house stands on
for (let L = 0; L < 7; L++) for (let n = 0; n < 170; n++) {        // v3: settled layers, thinning toward the top
  const ang = r() * Math.PI * 2, rr = Math.sqrt(r()) * (2.15 - L * .2), h = .14 + L * (CT * 1.6) + r() * .03;
  if (!inside(Math.cos(ang) * rr, h, Math.sin(ang) * rr, CR + .05)) continue;
  const tip = r() < .12 ? 1.0 : .28; coins.push([Math.cos(ang) * rr, h, Math.sin(ang) * rr, (r() - .5) * tip, r() * 6, (r() - .5) * tip]);
}
const inst = new THREE.InstancedMesh(coinGeo, coinMats, coins.length);
const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), ONE = new THREE.Vector3(1, 1, 1);
coins.forEach(([x, y, z, a, b, c], i) => { Q.setFromEuler(E.set(a, b, c)); M.compose(new THREE.Vector3(x, y, z), Q, ONE); inst.setMatrixAt(i, M); });
inst.castShadow = true; inst.receiveShadow = true; scene.add(inst);

// the house in the lower chamber
const house = colonialHouse({ glow: .28, chimney: false, wall: '#f4efe4', roof: '#9a3f2c', door: '#2c4a6e' });
house.scale.setScalar(.5); house.position.set(.05, .56, -.15); house.rotation.y = -.32; scene.add(house);

// light
const key = new THREE.SpotLight('#ffd9a0', 110, 60, .32, .5, 2); key.position.set(9, 13, 10); key.target.position.set(0, 3, 0);
key.castShadow = true; key.shadow.mapSize.set(2048, 2048); scene.add(key, key.target);
const rimL = new THREE.SpotLight('#7fa2ff', 70, 60, .4, .6, 2); rimL.position.set(-8, 9, -9); rimL.target.position.set(0, 4, 0); scene.add(rimL, rimL.target);
const glowLow = new THREE.PointLight('#ffb050', 1.1, 6, 1.8); glowLow.position.set(-.6, 3.0, 1.0); scene.add(glowLow);
const glowCoin = new THREE.PointLight('#ffcc70', 1.2, 4, 2); glowCoin.position.set(0, .9, 1.8); scene.add(glowCoin);
const back = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex(256, 256, (c, w) => { const g = c.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
  g.addColorStop(0, 'rgba(255,170,90,.3)'); g.addColorStop(.5, 'rgba(160,90,120,.12)'); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, w, w); }),
  blending: THREE.AdditiveBlending, depthWrite: false }));
back.scale.set(22, 22, 1); back.position.set(0, 3.2, -10); scene.add(back);

camera.position.set(1.3, 3.0, 18.0);   // v3: slightly wider and higher so the top plate shows
camera.lookAt(0, 4.25, 0);
camera.setViewOffset(1920, 1080, -540, 0, 1920, 1080);
const roofLight = new THREE.SpotLight('#ffe2b8', 18, 12, .5, .6, 2); roofLight.position.set(2, 7.2, 4); roofLight.target.position.set(0, 2.6, 0); scene.add(roofLight, roofLight.target);

document.getElementById('ov').innerHTML = `
<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
<defs><filter id="ts" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity=".65"/></filter>
<radialGradient id="vig" cx="60%" cy="50%" r="80%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient></defs>
<rect width="1920" height="1080" fill="url(#vig)"/>
<g font-family="ID" font-weight="900" filter="url(#ts)">
  <text x="70" y="440" font-size="184" fill="#fff" letter-spacing="-5">HOW MANY</text>
  <text x="62" y="668" font-size="246" fill="#f3b544" letter-spacing="-6">YEARS?</text></g>
</svg>`;
finish(S, { bloom: .32, radius: .4, threshold: .95 });
