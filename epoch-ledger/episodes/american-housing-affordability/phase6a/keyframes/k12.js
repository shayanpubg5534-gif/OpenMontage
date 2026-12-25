// K12 · s12b (8:34) · w10 crane up to the isometric count: 30 houses, 19 teal flags (end of 2021: 64% of
// outstanding mortgages under 4%). Each house ≈ 1/30 of outstanding mortgages (rounded). FHFA NMDB.
import { THREE, setup, done, std, mesh, box, contact, noiseTex, rng } from './lib.js';
import { house, mailbox, duskWorld, BAND } from './s12.js';
const S = await setup({ fov: 30, exposure: 1.05, envIntensity: .25 });
const scene = duskWorld(S, { hemi: .75 });
// street: a stem with a turning bulb at the end
const asph = std({ map: noiseTex('#3c3e44', { n: 30000, amp: 16, size: 2, rep: [8, 8] }), roughness: .9 });
mesh(new THREE.PlaneGeometry(26, 250).rotateX(-Math.PI / 2), asph, 0, .05, 85, scene);
mesh(new THREE.CircleGeometry(40, 64).rotateX(-Math.PI / 2), asph, 0, .06, -40, scene);
// lots: 12 down each side of the stem, 6 around the bulb = 30
const lots = [];
for (let i = 0; i < 9; i++) for (const s of [-1, 1]) lots.push({ x: s * 40, z: 196 - i * 19.5, ry: -s * Math.PI / 2 });
for (let k = 0; k < 12; k++) { const a = Math.PI * (-.13 + k * 1.26 / 11); const dx = Math.cos(a), dz = -Math.sin(a); lots.push({ x: dx * 72, z: -40 + dz * 72, ry: Math.atan2(-dx, -dz) }); }
// flag bands from the Ledger (end of 2021): 19 teal, 9 sand, 2 coral, spread deterministically
const order = Array(30).fill('teal'); const r = rng(21); const idx = [...Array(30).keys()].sort(() => r() - .5);
idx.slice(0, 9).forEach(i => order[i] = 'sand'); idx.slice(9, 11).forEach(i => order[i] = 'coral');
const walls = ['#d9d2c3', '#c9d0d6', '#e0d4bd', '#cfc6b8', '#d6cbbf', '#bfc8c4'];
lots.forEach((L, i) => { const h = house({ wall: walls[i % walls.length], seed: i + 3, lit: .55, porch: true }); h.scale.setScalar(.7); h.position.set(L.x, 0, L.z); h.rotation.y = L.ry; scene.add(h);
  const m = mailbox(order[i], 3.0); const f = new THREE.Vector3(0, 0, 15).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry); const sd = new THREE.Vector3(6, 0, 0).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry);
  m.position.set(L.x + f.x + sd.x, 0, L.z + f.z + sd.z); m.rotation.y = L.ry; scene.add(m); });
const n = { teal: order.filter(x => x === 'teal').length, sand: order.filter(x => x === 'sand').length, coral: order.filter(x => x === 'coral').length };
console.log('flags', JSON.stringify(n));
// isometric camera (orthographic), cool dusk with warm windows
const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 1, 2000); const half = 138, Wd = 2 * half * 16 / 9; cam.left = -.285 * Wd; cam.right = .715 * Wd; cam.top = half; cam.bottom = -half; cam.updateProjectionMatrix();
cam.position.set(300, 330, 260); cam.lookAt(-6, 0, 62); S.camera = cam; scene.fog = new THREE.Fog('#5e5a80', 520, 1400);
const chip = (k, t) => `<div style="display:flex;align-items:center;gap:12px;margin-top:10px"><svg width="44" height="30"><defs><pattern id="p${k}" width="10" height="10" patternUnits="userSpaceOnUse">${k === 'sand' ? '<path d="M0 10 L10 0" stroke="rgba(70,50,20,.6)" stroke-width="3"/>' : k === 'coral' ? '<circle cx="5" cy="5" r="2.4" fill="#fff"/>' : ''}</pattern></defs><rect width="44" height="30" rx="4" fill="${BAND[k]}"/><rect width="44" height="30" rx="4" fill="url(#p${k})"/></svg><span>${t}</span></div>`;
await done(S, 'k12', { badges: ['M'], dark: true, credit: 'FHFA, National Mortgage Database (outstanding loans)',
  html: `<div class="fig" style="left:1330px;top:150px;font-size:96px;color:#f4f1ea;text-shadow:0 3px 10px rgba(0,0,0,.5)">64%<span style="font-family:Inter;font-weight:600;font-size:40px;display:block;margin-top:10px;line-height:1.25">end of 2021: under 4%</span></div>
<div class="lbl" style="left:1330px;top:400px;color:#f4f1ea;font-size:40px;text-shadow:0 2px 8px rgba(0,0,0,.5)">each house ≈ 1/30<br>of mortgages${chip('teal', 'under 4%')}${chip('sand', '4–6%')}${chip('coral', '6% and up')}</div>` });
