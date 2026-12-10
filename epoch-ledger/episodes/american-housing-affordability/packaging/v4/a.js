// Thumbnail A v4 — OUT OF REACH, environmental treatment: an ordinary American street at midday. Every neighbour's house
// sits on its lawn; this one sits on a tower of cash. Daylight, blue sky, greenery, depth.
import { THREE, stage, finish, colonialHouse, bundleMaterials, skyGradient, tex, rng } from './common.js';
const S = stage({ fov: 40, exposure: .92, envIntensity: .45 });
const { scene, camera } = S;
const r = rng(11);

scene.background = skyGradient([[0, '#2f6fbf'], [.35, '#5a97dc'], [.7, '#9cc6ee'], [.9, '#d6e9f6'], [1, '#e9f2f6']]);
scene.fog = new THREE.Fog('#cfe2ef', 45, 150);

// lawn, street, sidewalks, driveways
const grass = tex(512, 512, (c, w, h) => { c.fillStyle = '#5f8f3c'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 14000; i++) { const g = 110 + r() * 60; c.fillStyle = `rgba(${50 + r() * 40},${g},${30 + r() * 30},${.25 + r() * .3})`; c.fillRect(r() * w, r() * h, 1, 3); } }, [80, 80]);
const ground = new THREE.Mesh(new THREE.PlaneGeometry(500, 500), new THREE.MeshStandardMaterial({ map: grass, roughness: 1 }));
ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
const asphalt = tex(256, 256, (c, w, h) => { c.fillStyle = '#5b5d61'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 5000; i++) { const v = 70 + r() * 60; c.fillStyle = `rgba(${v},${v},${v + 4},.35)`; c.fillRect(r() * w, r() * h, 1.5, 1.5); } }, [60, 4]);
const flat = (w, d, mat, x, z, y = .02) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), mat); m.rotation.x = -Math.PI / 2; m.position.set(x, y, z); m.receiveShadow = true; scene.add(m); return m; };
const STREET_Z = 15;
flat(400, 9, new THREE.MeshStandardMaterial({ map: asphalt, roughness: .95 }), 0, STREET_Z);
const concrete = new THREE.MeshStandardMaterial({ color: '#cfccc4', roughness: .9 });
flat(400, 1.8, concrete, 0, STREET_Z - 5.6, .05); flat(400, 1.8, concrete, 0, STREET_Z + 5.6, .05);
const curb = new THREE.Mesh(new THREE.BoxGeometry(400, .2, .25), concrete); curb.position.set(0, .1, STREET_Z - 4.6); scene.add(curb);
const dash = new THREE.MeshBasicMaterial({ color: '#e8d58a' });
for (let x = -120; x < 120; x += 6) flat(3, .18, dash, x, STREET_Z, .03);

// deciduous trees: trunk + clustered canopy
const leafM = [new THREE.MeshStandardMaterial({ color: '#3f6f2c', roughness: .95, flatShading: true }), new THREE.MeshStandardMaterial({ color: '#4f8236', roughness: .95, flatShading: true })];
const barkM = new THREE.MeshStandardMaterial({ color: '#5a4434', roughness: 1 });
function tree(x, z, s = 1) {
  const t = new THREE.Group();
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(.22 * s, .32 * s, 4 * s, 8), barkM); trunk.position.y = 2 * s; t.add(trunk);
  for (let k = 0; k < 6; k++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry((1.7 + r() * .9) * s, 3), leafM[k % 2]);
    b.position.set((r() - .5) * 2.6 * s, (4.6 + r() * 2) * s, (r() - .5) * 2.4 * s); b.castShadow = true; b.receiveShadow = true; t.add(b); }
  trunk.castShadow = true; t.position.set(x, 0, z); scene.add(t);
}
function hedge(x, z, w) { const h = new THREE.Mesh(new THREE.BoxGeometry(w, 1, 1), leafM[0]); h.position.set(x, .5, z); h.castShadow = h.receiveShadow = true; scene.add(h); }
// white picket fence along the front of a lot
const pickM = new THREE.MeshStandardMaterial({ color: '#f4f2ec', roughness: .7 });
function fence(x0, x1, z) {
  for (let x = x0; x <= x1; x += .35) { const p = new THREE.Mesh(new THREE.BoxGeometry(.12, 1.1, .05), pickM); p.position.set(x, .55, z); p.castShadow = true; scene.add(p); }
  for (const y of [.35, .85]) { const rail = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, .08, .06), pickM); rail.position.set((x0 + x1) / 2, y, z - .05); scene.add(rail); }
}

// the street: ordinary houses on their lawns, in varied colours
const lots = [[-44, '#d9d2c3', '#4a4440', '#2f3b4a'], [-28, '#c9d6de', '#3b3936', '#7a2420'], [16, '#e8dcc0', '#5b3a2c', '#2c4a6e'], [32, '#d8cfc8', '#3a3633', '#1f3d2e'],
  [48, '#e4e0d6', '#4a3f38', '#7a2420'], [-60, '#cdbfa8', '#3a3633', '#2c4a6e']];
lots.forEach(([x, wall, roof, door], i) => {
  const h = colonialHouse({ wall, roof, door, lit: false, glow: 0, seed: 30 + i, shutter: i % 2 ? '#2b3a4a' : '#24402f' });
  h.scale.setScalar(.95); h.position.set(x, 0, -1); h.rotation.y = (r() - .5) * .06; scene.add(h);
  h.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  flat(3, STREET_Z - 6.5 - 2, concrete, x + 1.5, (STREET_Z - 6.5 + 2) / 2, .04);   // front walk
  if (x < -40 || x > 20) tree(x - 7.5, 4 + r() * 2, .9 + r() * .3);
});
// far side of the street and depth beyond
for (let i = 0; i < 10; i++) { const h = colonialHouse({ lit: false, glow: 0, seed: 60 + i, wall: ['#e0d8c8', '#cdd7dc', '#e6dcc6', '#d6ccc0'][i % 4], roof: '#4a4440' });
  h.scale.setScalar(.9); h.position.set(-110 + i * 22 + (r() - .5) * 4, 0, -38 - r() * 6); h.rotation.y = (r() - .5) * .2; scene.add(h); }
for (let i = 0; i < 40; i++) tree(-140 + r() * 280, -26 - r() * 50, 1 + r() * .6);
for (const x of [-70, -54, 30, 46, 62]) tree(x + r() * 4, STREET_Z + 9 + r() * 3, 1.1);   // near-side street trees, kept out of the sightline
hedge(-3.5, 6.8, 3); hedge(9, 6.8, 5);
fence(-6, -1.2, 7.4); fence(3.4, 7.2, 7.4);

// the tower of bundles (same construction as V3), on its own lot between the neighbours
const BX = 2.2, BY = .95, BZ = .46, LAYERS = 12, ROWS = 10;
const mats = bundleMaterials(3);
const geo = new THREE.BoxGeometry(BX, BY, BZ);
for (let L = 0; L < LAYERS; L++) {
  const shift = (L % 2 ? .2 : -.2);
  for (let i = 0; i < 3; i++) for (let k = 0; k < ROWS; k++) {
    if (k > 0 && k < ROWS - 1 && i === 1) continue;
    const m = new THREE.Mesh(geo, mats);
    const sy = .93 + r() * .07, sz = .86 + r() * .26;
    m.scale.set(1 + (r() - .5) * .04, sy, sz);
    const out = r() < .18 ? (r() - .3) * .16 : 0;
    m.position.set((i - 1) * BX + shift + (r() - .5) * .16, BY * sy / 2 + L * BY, (k - (ROWS - 1) / 2) * BZ + (r() - .5) * .05 + (k === ROWS - 1 ? out : 0));
    m.rotation.set((r() - .5) * .012, (r() - .5) * .07, (r() - .5) * .022);
    m.castShadow = m.receiveShadow = true; scene.add(m);
  }
  for (const s of [-1, 1]) for (let k = 0; k < 2; k++) {
    const m = new THREE.Mesh(geo, mats); const sy = .93 + r() * .07;
    m.scale.set(1, sy, .86 + r() * .26); m.rotation.set((r() - .5) * .012, Math.PI / 2 + (r() - .5) * .07, (r() - .5) * .02);
    m.position.set(s * (1.5 * BX + .23) + shift * .5 + (r() - .5) * .1, BY * sy / 2 + L * BY, (k - .5) * BX + (r() - .5) * .12);
    m.castShadow = m.receiveShadow = true; scene.add(m);
  }
}
const top = LAYERS * BY;
const house = colonialHouse({ lit: false, glow: 0, wall: '#f3eee2', roof: '#3a3633', door: '#7a2420' });
house.scale.setScalar(.98); house.position.set(.1, top, -.25); scene.add(house);
house.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });

// the short ladder
const wood = new THREE.MeshStandardMaterial({ color: '#b98650', roughness: .7 });
const lad = new THREE.Group(); const LL = 5.2;
for (const s of [-1, 1]) { const rail = new THREE.Mesh(new THREE.BoxGeometry(.15, LL, .12), wood); rail.position.set(s * .42, LL / 2, 0); lad.add(rail); }
for (let k = 1; k < 9; k++) { const rung = new THREE.Mesh(new THREE.CylinderGeometry(.055, .055, .84, 8), wood); rung.rotation.z = Math.PI / 2; rung.position.y = k * LL / 9; lad.add(rung); }
lad.rotation.x = -.26; lad.position.set(-1.6, 0, 2.3 + LL * Math.sin(.26) + .02);
lad.traverse(o => { if (o.isMesh) o.castShadow = true; }); scene.add(lad);

// daylight: high sun from front-right, sky fill, ground bounce
scene.add(new THREE.HemisphereLight('#bcd8f5', '#6f7a4c', 1.1));
const sun = new THREE.DirectionalLight('#fff3dc', 3.2); sun.position.set(46, 40, 16); sun.target.position.set(0, 4, 0); sun.castShadow = true;
sun.shadow.mapSize.set(4096, 4096); Object.assign(sun.shadow.camera, { left: -60, right: 60, top: 40, bottom: -30, near: 1, far: 160 }); sun.shadow.bias = -.0004; sun.shadow.normalBias = .03;
scene.add(sun, sun.target);

// camera: standing on the far sidewalk, eye height, looking up past the street
camera.fov = 40; camera.updateProjectionMatrix();
camera.position.set(-10.5, 1.7, 27);
camera.lookAt(-1.2, 9.6, 0);
camera.setViewOffset(1920, 1080, -330, 0, 1920, 1080);

// the buyer, seen from behind in daylight (original vector figure, coloured; sunlit on the right edge)
const parts = {
  head: `<ellipse cx="170" cy="66" rx="40" ry="48" transform="rotate(14 170 66)"/><ellipse cx="208" cy="74" rx="8" ry="14" transform="rotate(14 208 74)"/>`,
  hair: `<path d="M132 52c4-30 40-44 66-26 12 8 18 22 14 34-8-10-20-14-32-10-14-12-34-12-48 2z"/><circle cx="140" cy="38" r="14"/><circle cx="158" cy="26" r="15"/><circle cx="180" cy="24" r="14"/><circle cx="198" cy="34" r="12"/><circle cx="130" cy="58" r="11"/><path d="M128 70c6-24 70-30 84 0 2 14-4 24-10 26-16-14-50-16-70-4-4-6-6-14-4-22z"/>`,
  neck: `<path d="M150 104h34l4 34h-42z"/>`,
  hood: `<path d="M108 136c20-12 96-14 118 0 8 6 8 34-6 44-30 16-80 16-108 0-14-10-14-38-4-44z"/>`,
  torso: `<path d="M70 168c24-20 160-24 190 0 18 14 24 52 26 92l2 88c0 26-8 52-26 74l-14 14c-8 6-18 2-18-8l-2-40c0-6-6-6-6 0l4 92c-40 14-104 14-146 0l4-92c0-6-6-6-6 0l-2 40c0 10-10 14-18 8l-14-14c-18-22-26-48-26-74l2-88c2-40 8-78 30-92z"/>`,
  legs: `<path d="M96 474c44 12 102 12 140 0l-4 150-8 140h-46l-6-150h-6l-10 150h-46l-8-140z"/>`,
  shoes: `<path d="M104 760h52c4 10 4 22-2 28h-50c-6-6-6-18 0-28zM176 760h52c6 10 6 22 0 28h-50c-6-6-6-18-2-28z"/>`,
};
const all = Object.values(parts).join('');
document.getElementById('ov').innerHTML = `
<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
<defs><filter id="ts" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#ffffff" flood-opacity=".45"/></filter>
<filter id="sb"><feGaussianBlur stdDeviation="6"/></filter>
<linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset=".45" stop-color="#000" stop-opacity=".28"/><stop offset=".8" stop-color="#000" stop-opacity="0"/></linearGradient>
<clipPath id="figclip">${all}</clipPath></defs>
<g transform="translate(470 560) scale(.6) rotate(2 170 400)">
  <path d="M110 784C20 772-140 748-300 736-300 752-140 780 90 806z" fill="#1d2a12" opacity=".4" filter="url(#sb)"/>
  <ellipse cx="166" cy="792" rx="96" ry="10" fill="#1a2410" opacity=".6"/>
  <g fill="#fff3d8" transform="translate(5 -2)" opacity=".9">${all}</g>
  <g fill="#c58b67">${parts.head}${parts.neck}</g>
  <g fill="#2e1f15">${parts.hair}</g>
  <g fill="#4f7aa3">${parts.hood}${parts.torso}</g>
  <g fill="#2c3646">${parts.legs}</g>
  <g fill="#ecebe6">${parts.shoes}</g>
  <rect x="40" y="0" width="300" height="800" fill="url(#shade)" clip-path="url(#figclip)"/>
  <path d="M120 170c30 20 60 26 84 22" stroke="#365d82" stroke-width="5" fill="none"/>
  <path d="M166 480v130" stroke="#222a36" stroke-width="4"/>
</g>
<g font-family="ID" font-weight="900" filter="url(#ts)">
  <text x="78" y="232" font-size="218" fill="#0e1a2b" letter-spacing="-5">OUT OF</text>
  <text x="70" y="452" font-size="262" fill="#b3261e" letter-spacing="-6">REACH</text></g>
</svg>`;
finish(S, { bloom: 0 });
