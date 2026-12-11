// Phase 7 module copy of phase6b/keyframes/k12.js (K12 · s12b) (8:34) · w10 crane up to the isometric count: 30 houses, 19 teal flags (end of 2021: 64% of
// outstanding mortgages under 4%). Each house ≈ 1/30 of outstanding mortgages (rounded). FHFA NMDB.
import { THREE, std, mesh, box, contact, noiseTex, rng } from '../../phase6b/keyframes/lib.js';
import { house, mailbox, duskWorld, BAND } from '../../phase6b/keyframes/s12.js';
export function buildK12(S) {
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
  const m = mailbox(order[i], 4.4); L.mb = m; const f = new THREE.Vector3(0, 0, 15).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry); const sd = new THREE.Vector3(6, 0, 0).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry);
  m.position.set(L.x + f.x + sd.x, 0, L.z + f.z + sd.z); m.rotation.y = L.ry; scene.add(m);
  const fl = m.children[m.children.length - 1]; L.flag = fl; fl.rotation.y = 1.02 - L.ry; fl.position.set(1.3, 12.6 + 3.4 * .6, 0); // every flag turned square to the camera so none reads edge-on
  // a hedge line and a tree between neighbours so each lot reads as its own house
  const side = new THREE.Vector3(12.5, 0, 0).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry);
  const hg = box(1.6, 2.2, 22, std({ color: '#2f4430', roughness: 1 }), L.x + side.x, 1.1, L.z + side.z, scene); hg.rotation.y = L.ry;
  if (i % 2 === 0) { const back = new THREE.Vector3(-8, 0, -12).applyAxisAngle(new THREE.Vector3(0, 1, 0), L.ry);
    mesh(new THREE.CylinderGeometry(.5, .7, 8, 8), std({ color: '#3a2e26' }), L.x + back.x, 4, L.z + back.z, scene);
    mesh(new THREE.IcosahedronGeometry(5, 1), std({ color: '#2c4030', roughness: 1, flatShading: true }), L.x + back.x, 11, L.z + back.z, scene); } });
return { scene, lots, order };
}
