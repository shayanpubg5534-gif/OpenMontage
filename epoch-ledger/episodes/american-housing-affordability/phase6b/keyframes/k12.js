// K12 · s12b (8:34) · w10 crane up to the isometric count: 30 houses, 19 teal flags (end of 2021: 64% of
// outstanding mortgages under 4%). Each house ≈ 1/30 of outstanding mortgages (rounded). FHFA NMDB.
import { THREE, setup, done, std, mesh, box, contact, noiseTex, rng } from './lib.js';
import { house, mailbox, duskWorld, BAND } from './s12.js';
const S = await setup({ fov: 30, exposure: 1.1, envIntensity: .25 });
const scene = duskWorld(S, { hemi: .75 });
// street: a stem with a turning bulb at the end
const asph = std({ map: noiseTex('#3c3e44', { n: 30000, amp: 16, size: 2, rep: [8, 8] }), roughness: .9 });
mesh(new THREE.PlaneGeometry(26, 280).rotateX(-Math.PI / 2), asph, 0, .05, 100, scene);
mesh(new THREE.CircleGeometry(46, 64).rotateX(-Math.PI / 2), asph, 0, .06, -40, scene);
// lots: 12 down each side of the stem, 6 around the bulb = 30
const lots = [];
for (let i = 0; i < 9; i++) for (const s of [-1, 1]) lots.push({ x: s * 42, z: 214 - i * 24, ry: -s * Math.PI / 2 });
for (let k = 0; k < 12; k++) { const a = Math.PI * (-.16 + k * 1.32 / 11); const dx = Math.cos(a), dz = -Math.sin(a); lots.push({ x: dx * 82, z: -40 + dz * 82, ry: Math.atan2(-dx, -dz) }); }
// flag bands from the Ledger (end of 2021): 19 teal, 9 sand, 2 coral, spread deterministically
const order = Array(30).fill('teal'); const r = rng(21); const idx = [...Array(30).keys()].sort(() => r() - .5);
idx.slice(0, 9).forEach(i => order[i] = 'sand'); idx.slice(9, 11).forEach(i => order[i] = 'coral');
const walls = ['#d9d2c3', '#c9d0d6', '#e0d4bd', '#cfc6b8', '#d6cbbf', '#bfc8c4'];
lots.forEach((L, i) => { const h = house({ wall: walls[i % walls.length], seed: i + 3, lit: .55, porch: true }); h.scale.setScalar(.7); h.position.set(L.x, 0, L.z); h.rotation.y = L.ry; scene.add(h);
  const m = mailbox(order[i], 4.4); const f = new THREE.Vector3(0, 0, 15).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry); const sd = new THREE.Vector3(6, 0, 0).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry);
  m.position.set(L.x + f.x + sd.x, 0, L.z + f.z + sd.z); m.rotation.y = L.ry; scene.add(m);
  const fl = m.children[m.children.length - 1]; fl.rotation.y = 1.02 - L.ry; fl.position.set(1.3, 12.6 + 3.4 * .6, 0); // every flag turned square to the camera so none reads edge-on
  // a hedge line and a tree between neighbours so each lot reads as its own house
  const side = new THREE.Vector3(12.5, 0, 0).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry);
  const hg = box(1.6, 2.2, 22, std({ color: '#2f4430', roughness: 1 }), L.x + side.x, 1.1, L.z + side.z, scene); hg.rotation.y = L.ry;
  if (i % 2 === 0) { const back = new THREE.Vector3(-8, 0, -12).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry);
    mesh(new THREE.CylinderGeometry(.5, .7, 8, 8), std({ color: '#3a2e26' }), L.x + back.x, 4, L.z + back.z, scene);
    mesh(new THREE.IcosahedronGeometry(5, 1), std({ color: '#2c4030', roughness: 1, flatShading: true }), L.x + back.x, 11, L.z + back.z, scene); } });
const n = { teal: order.filter(x => x === 'teal').length, sand: order.filter(x => x === 'sand').length, coral: order.filter(x => x === 'coral').length };
console.log('flags', JSON.stringify(n));
// isometric camera (orthographic), cool dusk with warm windows
const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 1, 2000); const half = 150, Wd = 2 * half * 16 / 9; cam.left = -.285 * Wd; cam.right = .715 * Wd; cam.top = half; cam.bottom = -half; cam.updateProjectionMatrix();
cam.position.set(300, 330, 260); cam.lookAt(6, 0, 86); S.camera = cam; scene.fog = new THREE.Fog('#5e5a80', 520, 1400);
cam.updateMatrixWorld(); window.__vis = lots.map(L => { const v = new THREE.Vector3(L.x, 6, L.z).project(cam); return [Math.round((v.x + 1) / 2 * 1920), Math.round((1 - v.y) / 2 * 1080)]; });
const chip = (k, t) => `<div style="display:flex;align-items:center;gap:12px;margin-top:10px"><svg width="44" height="30"><defs><pattern id="p${k}" width="10" height="10" patternUnits="userSpaceOnUse">${k === 'sand' ? '<path d="M0 10 L10 0" stroke="rgba(70,50,20,.6)" stroke-width="3"/>' : k === 'coral' ? '<circle cx="5" cy="5" r="2.4" fill="#fff"/>' : ''}</pattern></defs><rect width="44" height="30" rx="4" fill="${BAND[k]}"/><rect width="44" height="30" rx="4" fill="url(#p${k})"/></svg><span>${t}</span></div>`;
await done(S, 'k12', { badges: ['M', 'IL'], dark: true, credit: 'FHFA, National Mortgage Database (outstanding loans)',
  html: `<div style="position:absolute;left:1300px;top:150px;width:540px;background:rgba(16,18,34,.62);backdrop-filter:blur(8px);border-radius:16px;padding:22px 28px;color:#f4f1ea">
<div class="fig" style="position:static;font-size:104px">64%</div>
<div style="font:600 36px/1.25 Inter;margin-top:6px">of outstanding mortgages<br>were under 4% · end of 2021</div>
<div style="font:600 30px/1 Inter;color:#9fd6cf;letter-spacing:.06em;margin-top:10px">DATA · EXACT</div>
<div style="height:2px;background:rgba(255,255,255,.25);margin:18px 0"></div>
<div style="font:700 40px/1.2 Inter">19 of 30 houses ≈ 64%</div>
<div style="font:600 30px/1 Inter;color:#d9c2a0;letter-spacing:.06em;margin-top:10px">ILLUSTRATION · ROUNDED</div>
<div style="font:600 34px/1.2 Inter;margin-top:14px">${chip('teal', 'under 4%')}${chip('sand', '4% to under 6%')}${chip('coral', '6% or higher')}</div></div>` },
  { ao: .8, aoRadius: 3, vignette: .3, bloom: .2, radius: .4, threshold: .92 });
