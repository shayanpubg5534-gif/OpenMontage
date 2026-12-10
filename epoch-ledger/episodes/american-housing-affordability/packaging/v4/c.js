// Thumbnail C v4 — HOW MANY YEARS?, environmental treatment: late-afternoon sun through a window falls across a study
// wall and a wooden desk. The hourglass stands in the light; the window's shadow and a calendar mark the passing of time.
import { THREE, stage, finish, colonialHouse, tex, rng } from './common.js';
const S = stage({ fov: 33, exposure: .95, envIntensity: .35 });
const { scene, camera, renderer } = S;
const r = rng(7);
renderer.setClearColor('#cbb393', 1);
scene.fog = new THREE.Fog('#bda587', 40, 90);

scene.background = tex(16, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h);
  g.addColorStop(0, '#cdb594'); g.addColorStop(1, '#b39a7a'); c.fillStyle = g; c.fillRect(0, 0, w, h); });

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
const oak = tex(1024, 1024, (c, w, h) => { c.fillStyle = '#8a5d38'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 260; i++) { c.strokeStyle = `rgba(${60 + r() * 50},${35 + r() * 25},${15},${.12 + r() * .2})`; c.lineWidth = 1 + r() * 4;
    c.beginPath(); const y = r() * h; c.moveTo(0, y); for (let x = 0; x <= w; x += 24) c.lineTo(x, y + Math.sin(x / 140 + i) * 9); c.stroke(); }
  c.fillStyle = 'rgba(30,18,8,.5)'; for (let y = 0; y < h; y += 256) c.fillRect(0, y, w, 3); }, [4, 4]);
const table = new THREE.Mesh(new THREE.PlaneGeometry(80, 40), new THREE.MeshPhysicalMaterial({ map: oak, roughness: .42, clearcoat: .35, clearcoatRoughness: .3 }));
table.rotation.x = -Math.PI / 2; table.position.set(0, -.41, 12); table.receiveShadow = true; scene.add(table);

// the study: warm plaster wall with a dado rail, a wall calendar (days crossed off), coins stacked on the desk
const plaster = tex(1024, 1024, (c, w, h) => { c.fillStyle = '#d9c4a2'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 16000; i++) { const v = 190 + r() * 50; c.fillStyle = `rgba(${v},${v - 18},${v - 45},.12)`; c.fillRect(r() * w, r() * h, 3, 3); } }, [3, 2]);
const backWall = new THREE.Mesh(new THREE.PlaneGeometry(80, 30), new THREE.MeshStandardMaterial({ map: plaster, roughness: .95 }));
backWall.position.set(0, 12, -7.5); backWall.receiveShadow = true; scene.add(backWall);
const railM = new THREE.MeshStandardMaterial({ color: '#7a5434', roughness: .6 });
const rail = new THREE.Mesh(new THREE.BoxGeometry(80, .22, .18), railM); rail.position.set(0, 2.2, -7.4); rail.receiveShadow = rail.castShadow = true; scene.add(rail);
const lower = new THREE.Mesh(new THREE.PlaneGeometry(80, 2.6), new THREE.MeshStandardMaterial({ color: '#9b7b58', roughness: .8 })); lower.position.set(0, .9, -7.48); lower.receiveShadow = true; scene.add(lower);
const cal = tex(512, 640, (c, w, h) => { c.fillStyle = '#f4efe4'; c.fillRect(0, 0, w, h); c.fillStyle = '#8c2f24'; c.fillRect(0, 0, w, 120);
  c.strokeStyle = 'rgba(60,50,40,.45)'; c.lineWidth = 2; const cw = w / 7, ch = (h - 150) / 5;
  for (let i = 0; i <= 7; i++) { c.beginPath(); c.moveTo(i * cw, 150); c.lineTo(i * cw, h); c.stroke(); }
  for (let j = 0; j <= 5; j++) { c.beginPath(); c.moveTo(0, 150 + j * ch); c.lineTo(w, 150 + j * ch); c.stroke(); }
  c.strokeStyle = 'rgba(140,40,30,.8)'; c.lineWidth = 5;
  for (let d = 0; d < 26; d++) { const x = (d % 7) * cw, y = 150 + Math.floor(d / 7) * ch; c.beginPath(); c.moveTo(x + 14, y + 14); c.lineTo(x + cw - 14, y + ch - 14); c.moveTo(x + cw - 14, y + 14); c.lineTo(x + 14, y + ch - 14); c.stroke(); } });
const calendar = new THREE.Mesh(new THREE.BoxGeometry(2.6, 3.25, .05), [railM, railM, railM, railM, new THREE.MeshStandardMaterial({ map: cal, roughness: .9 }), railM]);
calendar.visible = false; calendar.position.set(6.6, 7.0, -7.42); calendar.rotation.z = .015; calendar.castShadow = true; scene.add(calendar);
const nail = new THREE.Mesh(new THREE.SphereGeometry(.06, 8, 6), new THREE.MeshStandardMaterial({ color: '#555', metalness: 1, roughness: .4 })); nail.position.set(6.6, 8.75, -7.4);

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
{ const cols = [[-5.2, 1.4, 11], [-5.85, 1.0, 7], [-5.45, 2.1, 4], [-6.6, 1.9, 2]]; let n = 0; cols.forEach(c => n += c[2]);
  const stack = new THREE.InstancedMesh(coinGeo, coinMats, n); let i = 0;
  for (const [x, z, k] of cols) for (let j = 0; j < k; j++) { Q.setFromEuler(E.set((r() - .5) * .04, r() * 6, (r() - .5) * .04));
    M.compose(new THREE.Vector3(x + (r() - .5) * .04, -.41 + CT / 2 + j * CT * 1.02, z + (r() - .5) * .04), Q, ONE); stack.setMatrixAt(i++, M); }
  stack.castShadow = stack.receiveShadow = true; scene.add(stack); }

// the house in the lower chamber
const house = colonialHouse({ glow: .28, chimney: false, wall: '#f4efe4', roof: '#9a3f2c', door: '#2c4a6e' });
house.scale.setScalar(.5); house.position.set(.05, .56, -.15); house.rotation.y = -.32; scene.add(house);

// light: low sun through a window off-frame right (a real window wall casts the mullion shadows), warm room bounce
const SUN = new THREE.Vector3(-.52, -.36, -.78).normalize();             // direction the sunlight travels
const winWall = new THREE.Shape(); winWall.moveTo(-40, -40); winWall.lineTo(40, -40); winWall.lineTo(40, 40); winWall.lineTo(-40, 40); winWall.lineTo(-40, -40);
const PW = 2.5, PHh = 2.7, MB = .24;                                        // a 4 x 3 sash window (panes and glazing bars)
for (let a = 0; a < 4; a++) for (let b = 0; b < 3; b++) { const x0 = -2 * PW - 1.5 * MB + a * (PW + MB), y0 = -1.5 * PHh - MB + b * (PHh + MB);
  const h = new THREE.Path(); h.moveTo(x0, y0); h.lineTo(x0 + PW, y0); h.lineTo(x0 + PW, y0 + PHh); h.lineTo(x0, y0 + PHh); h.lineTo(x0, y0); winWall.holes.push(h); }
const ww = new THREE.Mesh(new THREE.ShapeGeometry(winWall), new THREE.MeshBasicMaterial({ color: '#000', side: THREE.DoubleSide, colorWrite: false, depthWrite: false }));
const WC = new THREE.Vector3(-5.0, 6.4, -6.2).addScaledVector(SUN, -12);
ww.position.copy(WC); ww.lookAt(WC.clone().add(SUN)); ww.castShadow = true; scene.add(ww);
const sun = new THREE.DirectionalLight('#ffd29a', 5.6); sun.position.copy(SUN.clone().multiplyScalar(-40)); sun.target.position.set(0, 0, 0); sun.castShadow = true;
sun.shadow.mapSize.set(4096, 4096); Object.assign(sun.shadow.camera, { left: -26, right: 26, top: 26, bottom: -26, near: 1, far: 90 }); sun.shadow.bias = -.0003; sun.shadow.normalBias = .02;
scene.add(sun, sun.target);
scene.add(new THREE.HemisphereLight('#efdcc2', '#6b5038', .45));
const fillL = new THREE.SpotLight('#cfe0ff', 30, 40, .5, .8, 2); fillL.position.set(-9, 8, 9); fillL.target.position.set(0, 4, 0); scene.add(fillL, fillL.target);
const glowLow = new THREE.PointLight('#ffb050', .7, 6, 1.8); glowLow.position.set(-.6, 3.0, 1.0); scene.add(glowLow);
scene.traverse(o => { if (o.isMesh && o !== glass && o !== backWall && o !== table && o !== lower && o !== ww) o.castShadow = true; });
glass.castShadow = false;

camera.position.set(1.3, 3.0, 18.0);   // v3: slightly wider and higher so the top plate shows
camera.lookAt(0, 4.25, 0);
camera.setViewOffset(1920, 1080, -540, 0, 1920, 1080);
const roofLight = new THREE.SpotLight('#ffe2b8', 8, 12, .5, .6, 2); roofLight.position.set(2, 7.2, 4); roofLight.target.position.set(0, 2.6, 0); scene.add(roofLight, roofLight.target);

document.getElementById('ov').innerHTML = `
<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
<defs><filter id="ts" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#fff4e2" flood-opacity=".45"/></filter>
<radialGradient id="vig" cx="60%" cy="50%" r="80%"><stop offset=".6" stop-color="#3a2412" stop-opacity="0"/><stop offset="1" stop-color="#3a2412" stop-opacity=".35"/></radialGradient></defs>
<rect width="1920" height="1080" fill="url(#vig)"/>
<g font-family="ID" font-weight="900" filter="url(#ts)">
  <text x="70" y="440" font-size="184" fill="#1c1712" letter-spacing="-5">HOW MANY</text>
  <text x="62" y="668" font-size="246" fill="#1d4a66" letter-spacing="-6">YEARS?</text></g>
</svg>`;
finish(S, { bloom: .15, radius: .4, threshold: .98 });
