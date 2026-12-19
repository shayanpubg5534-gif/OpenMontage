// Thumbnail A v3 — OUT OF REACH: an American colonial house on a tower of cash bundles, seen from the ground at dusk.
import { THREE, stage, finish, colonialHouse, bundleMaterials, skyGradient, tex, rng } from './common.js';
const P = new URLSearchParams(location.search);
const S = stage({ fov: 40, exposure: 1.05, envIntensity: .25 });
const { scene, camera } = S;
const r = rng(11);

scene.background = skyGradient([[0, '#070d22'], [.35, '#17264d'], [.62, '#3d3b62'], [.8, '#a25d55'], [.9, '#e48b4a'], [1, '#f2a65a']]);
scene.fog = new THREE.Fog('#3b3552', 30, 78);

// ground
const grass = tex(512, 512, (c, w, h) => { c.fillStyle = '#1b2219'; c.fillRect(0, 0, w, h);
  for (let i = 0; i < 9000; i++) { c.fillStyle = `rgba(${60 + r() * 40},${80 + r() * 50},${50 + r() * 30},${.15 + r() * .2})`; c.fillRect(r() * w, r() * h, 1, 3); } }, [60, 60]);
const ground = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ map: grass, roughness: 1 }));
ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);

// tower of bundles, standing on edge (faces out), staggered like brickwork
const BX = 2.2, BY = .95, BZ = .46, LAYERS = 12, ROWS = 10;
const mats = bundleMaterials(3);
const geo = new THREE.BoxGeometry(BX, BY, BZ);
for (let L = 0; L < LAYERS; L++) {
  const shift = (L % 2 ? .2 : -.2);
  for (let i = 0; i < 3; i++) for (let k = 0; k < ROWS; k++) {
    if (k > 0 && k < ROWS - 1 && i === 1) continue;           // hollow core: only the shell is seen
    const m = new THREE.Mesh(geo, mats);
    const sy = .93 + r() * .07, sz = .86 + r() * .26;                 // v3: bundles differ a little in height and thickness
    m.scale.set(1 + (r() - .5) * .04, sy, sz);
    const out = r() < .18 ? (r() - .3) * .16 : 0;                     // the odd bundle pushed in or out
    m.position.set((i - 1) * BX + shift + (r() - .5) * .16, BY * sy / 2 + L * BY, (k - (ROWS - 1) / 2) * BZ + (r() - .5) * .05 + (k === ROWS - 1 ? out : 0));
    m.rotation.set((r() - .5) * .012, (r() - .5) * .07, (r() - .5) * .022);
    m.castShadow = m.receiveShadow = true; scene.add(m);
  }
  for (const s of [-1, 1]) for (let k = 0; k < 2; k++) {          // side faces: bundles turned 90 degrees
    const m = new THREE.Mesh(geo, mats); const sy = .93 + r() * .07;
    m.scale.set(1, sy, .86 + r() * .26); m.rotation.set((r() - .5) * .012, Math.PI / 2 + (r() - .5) * .07, (r() - .5) * .02);
    m.position.set(s * (1.5 * BX + .23) + shift * .5 + (r() - .5) * .1, BY * sy / 2 + L * BY, (k - .5) * BX + (r() - .5) * .12);
    m.castShadow = m.receiveShadow = true; scene.add(m);
  }
}
const top = LAYERS * BY;

// the house
const house = colonialHouse({ glow: .95 });
house.scale.setScalar(.98); house.position.set(.1, top, -.25); scene.add(house);

// warm halo behind the house (additive sprite)
const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex(256, 256, (c, w) => { const g = c.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2);
  g.addColorStop(0, 'rgba(255,190,110,.75)'); g.addColorStop(.4, 'rgba(255,150,80,.25)'); g.addColorStop(1, 'rgba(255,120,60,0)'); c.fillStyle = g; c.fillRect(0, 0, w, w); }),
  blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
halo.scale.set(26, 26, 1); halo.position.set(1, top + 3.5, -8); scene.add(halo);

// the short ladder, leaning on the tower's front face
const wood = new THREE.MeshStandardMaterial({ color: '#c4935a', roughness: .7, emissive: '#3b2410', emissiveIntensity: .35 }); // v3: lighter, catches the light
const lad = new THREE.Group();
const LL = 5.2;
for (const s of [-1, 1]) { const rail = new THREE.Mesh(new THREE.BoxGeometry(.15, LL, .12), wood); rail.position.set(s * .42, LL / 2, 0); lad.add(rail); }
for (let k = 1; k < 9; k++) { const rung = new THREE.Mesh(new THREE.CylinderGeometry(.055, .055, .84, 8), wood); rung.rotation.z = Math.PI / 2; rung.position.y = k * LL / 9; lad.add(rung); }
lad.rotation.x = -.26; lad.position.set(-1.6, 0, 2.3 + LL * Math.sin(.26) + .02);
lad.traverse(o => { if (o.isMesh) o.castShadow = true; }); scene.add(lad);

// distant street: dim houses lost in the fog, a few lit windows
for (let i = 0; i < 9; i++) {
  const h = colonialHouse({ glow: .35, lit: r() > .45, seed: 20 + i, wall: '#9a958c' });
  h.scale.setScalar(.75); h.position.set(-70 + i * 17 + (r() - .5) * 4, 0, -60 - r() * 12); h.rotation.y = (r() - .5) * .3; scene.add(h);
}
for (let i = 0; i < 26; i++) { // trees as dark cones
  const t = new THREE.Mesh(new THREE.ConeGeometry(1.8 + r(), 7 + r() * 5, 8), new THREE.MeshStandardMaterial({ color: '#141a1a', roughness: 1 }));
  t.position.set(-90 + r() * 180, 4, -50 - r() * 30); scene.add(t);
}

// light
scene.add(new THREE.HemisphereLight('#7083b8', '#141218', .55));
const rim = new THREE.DirectionalLight('#ff9b5a', 3.2); rim.position.set(18, 14, -26); rim.castShadow = true;
rim.shadow.mapSize.set(2048, 2048); Object.assign(rim.shadow.camera, { left: -14, right: 14, top: 22, bottom: -4, near: 1, far: 90 }); rim.shadow.bias = -.0005;
scene.add(rim);
const fill = new THREE.DirectionalLight('#8aa6e0', .9); fill.position.set(-14, 6, 20); scene.add(fill);
const up = new THREE.SpotLight('#ffcf8a', 14, 40, .45, .7, 1.2); up.position.set(-3, 1, 9); up.target.position.set(0, 9, 0); scene.add(up, up.target);
const ladLight = new THREE.SpotLight('#ffd7a0', 6, 14, .35, .8, 1.2); ladLight.position.set(-5, 2, 9); ladLight.target.position.set(-1.6, 2.6, 2.6); scene.add(ladLight, ladLight.target);

// camera: on the ground, looking up
camera.fov = 31; camera.updateProjectionMatrix();
camera.position.set(-13, 1.0, 27.5);
camera.lookAt(-1.0, 9.4, 0);
camera.setViewOffset(1920, 1080, -330, 0, 1920, 1080); // push the tower right of centre, leaving room for type

// overlay: type + the buyer, seen from behind, head lifted toward the house (original silhouette, rim-lit from the right)
// buyer seen from behind: hoodie, hands in the front pocket, head lifted and turned toward the house
const fig = `<ellipse cx="170" cy="66" rx="40" ry="48" transform="rotate(14 170 66)"/>
<path d="M132 52c4-30 40-44 66-26 12 8 18 22 14 34-8-10-20-14-32-10-14-12-34-12-48 2z"/>
<circle cx="140" cy="38" r="14"/><circle cx="158" cy="26" r="15"/><circle cx="180" cy="24" r="14"/><circle cx="198" cy="34" r="12"/><circle cx="130" cy="58" r="11"/><ellipse cx="208" cy="74" rx="8" ry="14" transform="rotate(14 208 74)"/>
<path d="M150 104h34l4 34h-42z"/>
<path d="M108 136c20-12 96-14 118 0 8 6 8 34-6 44-30 16-80 16-108 0-14-10-14-38-4-44z"/>
<path d="M70 168c24-20 160-24 190 0 18 14 24 52 26 92l2 88c0 26-8 52-26 74l-14 14c-8 6-18 2-18-8l-2-40c0-6-6-6-6 0l4 92c-40 14-104 14-146 0l4-92c0-6-6-6-6 0l-2 40c0 10-10 14-18 8l-14-14c-18-22-26-48-26-74l2-88c2-40 8-78 30-92z"/>
<path d="M96 474c44 12 102 12 140 0l-4 150-8 140h-46l-6-150h-6l-10 150h-46l-8-140z"/>
<path d="M104 760h52c4 10 4 22-2 28h-50c-6-6-6-18 0-28zM176 760h52c6 10 6 22 0 28h-50c-6-6-6-18-2-28z"/>`;
document.getElementById('ov').innerHTML = `
<svg width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0">
<defs><filter id="ts" x="-10%" y="-10%" width="130%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity=".6"/></filter>
<filter id="rb"><feGaussianBlur stdDeviation="3"/></filter>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".7" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient>
<radialGradient id="vig" cx="55%" cy="45%" r="80%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient></defs>
<rect width="1920" height="1080" fill="url(#fade)"/><rect width="1920" height="1080" fill="url(#vig)"/>
<g>
  <path d="M0 1010C140 1000 300 1022 420 1032S640 1040 760 1052 940 1080 980 1080H0z" fill="#0c0e15"/>
  <path d="M0 1010C140 1000 300 1022 420 1032S640 1040 760 1052 940 1080 980 1080" fill="none" stroke="#ffb070" stroke-opacity=".55" stroke-width="2.5"/>
  ${Array.from({length: 70}, (_, i) => { const x = i * 14 + (i * 37 % 9); const y = x < 420 ? 1010 + (x - 140) * .08 : 1032 + (x - 420) * .05 + (x > 760 ? (x - 760) * .08 : 0);
    const h = 8 + (i * 53 % 11); return `<path d="M${x} ${y + 2}l${2 + i % 3} -${h}l${2 + i % 2} ${h}z" fill="#0c0e15"/><path d="M${x + 2 + i % 3} ${y + 2 - h}l${1 + i % 2} ${h * .6}" stroke="#ffae6a" stroke-opacity=".35" stroke-width="1.2"/>`; }).join('')}
  <path d="M560 1034C600 1040 610 1048 560 1060 470 1080 300 1086 250 1080 330 1066 430 1052 520 1036z" fill="#000" opacity=".5" filter="url(#rb)"/>
</g>
<g transform="translate(442 545) scale(.6) rotate(3 170 400)">
  <g fill="#ff9e55" filter="url(#rb)" transform="translate(8 -5)">${fig}</g>
  <g fill="#ffc787" transform="translate(4 -2)">${fig}</g>
  <g fill="#0b0d16">${fig}</g>
  <path d="M120 170c30 20 60 26 84 22" stroke="#232737" stroke-width="5" fill="none"/>
  <path d="M166 480v130" stroke="#1a1d2a" stroke-width="4"/>
  <ellipse cx="166" cy="792" rx="96" ry="10" fill="#000" opacity=".75"/>
</g>
<g class="h" font-family="ID" font-weight="900" filter="url(#ts)">
  <text x="78" y="232" font-size="218" fill="#fff" letter-spacing="-5">OUT OF</text>
  <text x="70" y="452" font-size="262" fill="#f3b544" letter-spacing="-6">REACH</text></g>
</svg>`;
finish(S, { bloom: .3, radius: .45, threshold: .95 });
