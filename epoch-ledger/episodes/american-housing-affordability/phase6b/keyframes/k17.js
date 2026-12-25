// K17 · s18i (17:08) · w16 the receding door. A symmetrical hallway: the 2025 hourglass on a hall table in the
// foreground, the door at the far end with a price tag on its knob. Two ribbons run from the same start line on the
// floor: median household income (x10 since 1970) stops partway; the median new home (x18) reaches the door.
// Concept, not to scale (ratio of ribbon lengths only). Units: 1 = 10 cm. Floor y = 0, hall x in [-7, 7].
import { THREE, setup, done, hourglass, placeGlass, paperTex, paper, contact, std, phys, mesh, box, rbox, noiseTex, woodTex, tex, rng, string } from './lib.js';
const S = await setup({ fov: 34, exposure: .8, envIntensity: .14 });
const { scene, camera } = S; scene.background = new THREE.Color('#1c1a1f');
const HW = 9.5, HH = 26, Z0 = 14, ZD = -84;
// oak floor boards running toward the door
const oak = woodTex('#8a6440', { seed: 12, rep: [3, 12], grain: 120, dark: [50, 28, 12] });
mesh(new THREE.PlaneGeometry(2 * HW, Z0 - ZD + 4).rotateX(-Math.PI / 2), phys({ map: oak, roughness: .38, clearcoat: .5, clearcoatRoughness: .3 }), 0, 0, (Z0 + ZD) / 2, scene);
// walls: wainscot panels below a chair rail, warm plaster above, picture rail; ceiling
const plaster = std({ map: noiseTex('#cdbfa8', { n: 20000, amp: 9, rep: [8, 2] }), roughness: .95 }), trim = std({ color: '#ece4d4', roughness: .6 });
for (const s of [-1, 1]) { const w = mesh(new THREE.PlaneGeometry(Z0 - ZD + 4, HH), plaster, s * HW, HH / 2, (Z0 + ZD) / 2, scene); w.rotation.y = -s * Math.PI / 2;
  box(.5, 9, Z0 - ZD + 4, std({ color: '#e6ddca', roughness: .7 }), s * (HW - .25), 4.5, (Z0 + ZD) / 2, scene);
  for (let z = Z0 - 4; z > ZD + 6; z -= 12) { box(.15, 5.6, .35, trim, s * (HW - .45), 4.6, z, scene); box(.15, 5.6, .35, trim, s * (HW - .45), 4.6, z - 9.6, scene); box(.15, .35, 9.6, trim, s * (HW - .45), 7.25, z - 4.8, scene); box(.15, .35, 9.6, trim, s * (HW - .45), 1.95, z - 4.8, scene); }
  box(.7, .5, Z0 - ZD + 4, trim, s * (HW - .35), 9.2, (Z0 + ZD) / 2, scene); box(.5, .9, Z0 - ZD + 4, trim, s * (HW - .25), .45, (Z0 + ZD) / 2, scene);
  box(.4, .4, Z0 - ZD + 4, trim, s * (HW - .2), 21, (Z0 + ZD) / 2, scene); }
mesh(new THREE.PlaneGeometry(2 * HW, Z0 - ZD + 4).rotateX(Math.PI / 2), std({ color: '#d9d0c0', roughness: .95 }), 0, HH, (Z0 + ZD) / 2, scene);
// end wall and the door, with a price tag tied to its knob
const endW = mesh(new THREE.PlaneGeometry(2 * HW, HH), plaster, 0, HH / 2, ZD, scene);
box(10.6, 22.2, .6, trim, 0, 11.1, ZD + .3, scene); box(9, 21, .5, std({ color: '#4d3a2c', roughness: .45 }), 0, 10.5, ZD + .6, scene);
for (const [y, h] of [[5.5, 7], [15, 8]]) for (const x of [-2.1, 2.1]) box(3.2, h, .2, std({ color: '#5b4636', roughness: .45 }), x, y, ZD + .9, scene);
mesh(new THREE.SphereGeometry(.45, 16, 12), std({ color: '#c9a24a', metalness: .9, roughness: .25 }), 3.3, 10.2, ZD + 1.2, scene);
const tagT = paperTex(300, 180, [{ t: 'PRICE', size: 70, weight: 800, color: '#7a2f22', align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3e6c8', hole: [36, 90], seed: 3 });
const tag = paper(tagT, 3.4, 2.04, { curl: .03 }); tag.position.set(3.7, 7.9, ZD + 1.6); tag.rotation.z = .1; scene.add(tag);
scene.add(string([[3.3, 10.0, ZD + 1.3], [2.9, 9.1, ZD + 1.5], [2.7, 8.6, ZD + 1.5]], '#c8b48a', .05));
// ceiling fixtures (flush domes) and their light
for (const z of [2, -30, -62]) { mesh(new THREE.SphereGeometry(1.6, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2).rotateX(Math.PI), std({ color: '#fff4dc', emissive: '#ffd6a0', emissiveIntensity: 1.0 }), 0, HH - .05, z, scene);
  const L = new THREE.PointLight('#ffcf98', 150, 60, 1.6); L.position.set(0, HH - 2.5, z); L.castShadow = z === 2; if (L.castShadow) { L.shadow.mapSize.set(2048, 2048); L.shadow.bias = -.002; } scene.add(L); }
scene.add(new THREE.HemisphereLight('#bfb6c9', '#4a3a2e', .25));
// 6B: cased openings along the hall frame the recession; sconces on the walls; framed pictures; a cool transom over the
// far door so the light runs warm (here) to cool (the door, the goal)
for (const z of [-22, -46, -68]) { box(1.2, HH, 1.6, trim, -HW + .6, HH / 2, z, scene); box(1.2, HH, 1.6, trim, HW - .6, HH / 2, z, scene); box(2 * HW, 2.4, 1.6, trim, 0, HH - 1.2, z, scene); }
for (const z of [-8, -34, -58]) for (const sx of [-1, 1]) { mesh(new THREE.CylinderGeometry(.5, .3, 1.4, 16, 1, true), std({ color: '#fff0d4', emissive: '#ffc98a', emissiveIntensity: 1.2, side: THREE.DoubleSide }), sx * (HW - .7), 15, z, scene);
  const sl = new THREE.PointLight('#ffc98a', 22, 16, 2); sl.position.set(sx * (HW - 1.4), 15, z); scene.add(sl); }
for (const [z, sx, col] of [[-14, 1, '#6d7a8a'], [-40, -1, '#8a6d5a'], [-52, 1, '#5a7a6a']]) { const f = box(.3, 5, 4, std({ color: '#3a2a1e', roughness: .5 }), sx * (HW - .2), 14.5, z, scene); box(.32, 4, 3, std({ color: col, roughness: .8 }), sx * (HW - .3), 14.5, z, scene); }
const tr = mesh(new THREE.PlaneGeometry(9, 2.6), std({ color: '#cfe0ff', emissive: '#9fb8ff', emissiveIntensity: 1.4 }), 0, 23.3, ZD + .35, scene); tr.castShadow = false;
const coolL = new THREE.SpotLight('#9fb6ff', 60, 40, .7, .8, 2); coolL.position.set(0, 23, ZD + 2); coolL.target.position.set(0, 0, ZD + 16); scene.add(coolL, coolL.target);
// the two ribbons from one start line on the floor (rolled ends at the start); lengths in the ratio 10 : 18
const ribbon = (x, len, col) => { const geo = new THREE.PlaneGeometry(2.6, len, 1, 80).rotateX(-Math.PI / 2); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const z = p.getZ(i); p.setX(i, p.getX(i) + Math.sin(z * .12) * .25); p.setY(i, .06 + Math.abs(Math.sin(z * .23)) * .04); }
  geo.computeVertexNormals(); const m = mesh(geo, std({ color: col, roughness: .55, side: THREE.DoubleSide }), x, 0, 9 - len / 2, scene); m.castShadow = false;
  const roll = mesh(new THREE.CylinderGeometry(.6, .6, 2.6, 24).rotateZ(Math.PI / 2), std({ color: col, roughness: .55 }), x, .6, 9.4, scene); return m; };
const FULL = 9 - (ZD + 1.2); ribbon(2.6, FULL * 10 / 18, '#2f8f8a'); ribbon(-2.6, FULL, '#b4533c');
box(13, .08, .5, std({ color: '#f2efe8' }), 0, .07, 10.2, scene);   // the shared start line (1970)
// hall table against the left wall in the foreground with the 2025 hourglass
const tbl = new THREE.Group(); const wal = std({ map: woodTex('#5a3a24', { seed: 4, rep: [2, 1] }), roughness: .5 });
rbox(3.6, .5, 9, .1, wal, 0, 8.3, 0, tbl); for (const [x, z] of [[-1.4, -4], [1.4, -4], [-1.4, 4], [1.4, 4]]) box(.4, 8, .4, wal, x, 4, z, tbl);
tbl.position.set(-HW + 2.2, 0, -4); scene.add(tbl); contact(5, 11, .35, scene, -HW + 2.2, .01, -4);
scene.add(placeGlass(hourglass({ level: .5, style: 'ash2025', seed: 3 }), 4.2, -HW + 2.3, 8.55, -2.8, .4)); contact(2.6, 2.6, .5, scene, -HW + 2.3, 8.56, -2.8);
camera.position.set(0, 11, 26); camera.lookAt(0, 9.5, ZD); camera.updateMatrixWorld();
const P = (x, y, z) => { const v = new THREE.Vector3(x, y, z).project(camera); return [(v.x + 1) / 2 * 1920, (1 - v.y) / 2 * 1080]; };
const [ix, iy] = P(2.6, 0, 9 - FULL * 10 / 18), [hx, hy] = P(-2.6, 0, ZD + 1.5);
const lab = (x, y, t, col, al) => `<div class="lbl" style="left:${x}px;top:${y}px;transform:translate(${al === 'r' ? '-100%' : '0'},-100%);color:#f6f1e7;background:${col};padding:8px 16px;border-radius:8px;white-space:nowrap;font-size:40px">${t}</div>`;
await done(S, 'k17', { badges: ['C', 'M', 'MD'], dark: true, credit: 'Census Bureau: CPS ASEC H-5; New Residential Sales<br>Model: 20% down ÷ 10% of median household income a year',
  html: `<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><path d="M${ix + 70} ${iy - 150} L${ix} ${iy - 6}" stroke="#3aa6a0" stroke-width="4"/><path d="M${hx - 50} ${hy - 330} L${hx} ${hy - 4}" stroke="#d06a50" stroke-width="4"/></svg>`
    + lab(ix + 50, iy - 146, 'household income ×10<div style="font:600 30px Inter;opacity:.9">median · nominal · 1970–2025</div>', 'rgba(31,110,106,.92)', 'l')
    + lab(hx - 30, hy - 330, 'new home price ×18<div style="font:600 30px Inter;opacity:.9">median · nominal · 1970–2025</div>', 'rgba(150,62,44,.92)', 'r')
    + `<div class="fig" style="left:1250px;top:330px;font-size:96px;color:#f2c66d;background:rgba(20,22,30,.72);padding:14px 22px 12px;border-radius:10px">5.4 → 9.5<span style="font:600 44px Inter;color:#f6f1e7;margin-left:16px">years</span><div style="font:600 30px/1.2 Inter;color:#d9cdb8;margin-top:8px">modeled · 1970 → 2025</div></div>`
    + `<div style="position:absolute;left:72px;bottom:180px;font:600 30px Inter;color:#e9e2d4;background:rgba(20,22,30,.6);padding:8px 14px;border-radius:8px">ribbons: ratio of the two changes only · not to scale</div>` },
  { bloom: .3, radius: .45, threshold: .88, ao: .9, aoRadius: 2, vignette: .42, split: ['#34406a', '#ffc27a', .07] });
