// Phase 7 animated version of phase6b/keyframes/k17.js (K17 · s18i): the receding door. The end wall and its door are
// one group that can slide along the hall; the hall beyond is built to the 18x mark so the recession reveals real
// hallway. Two ribbons unroll from one start line (a roll travels with each tip). A chalk-white ghost frame marks where
// the door stood. Concept, not to scale (ratio of ribbon lengths only). Units: 1 = 10 cm. Floor y = 0, hall x in [-9.5, 9.5].
import { THREE, hourglass, placeGlass, paperTex, paper, contact, std, phys, mesh, box, rbox, noiseTex, woodTex, string } from '../../phase6b/keyframes/lib.js';
export const HW = 9.5, HH = 26, Z0 = 14, ZD = -84, START = 9;
export const FULL = START - (ZD + 1.2), L10 = FULL * 10 / 18;
export function buildK17(S) {
  const { scene } = S; scene.background = new THREE.Color('#1c1a1f');
  const oak = woodTex('#8a6440', { seed: 12, rep: [3, 12], grain: 120, dark: [50, 28, 12] });
  mesh(new THREE.PlaneGeometry(2 * HW, Z0 - ZD + 4).rotateX(-Math.PI / 2), phys({ map: oak, roughness: .38, clearcoat: .5, clearcoatRoughness: .3 }), 0, 0, (Z0 + ZD) / 2, scene);
  const plaster = std({ map: noiseTex('#cdbfa8', { n: 20000, amp: 9, rep: [8, 2] }), roughness: .95 }), trim = std({ color: '#ece4d4', roughness: .6 });
  for (const s of [-1, 1]) { const w = mesh(new THREE.PlaneGeometry(Z0 - ZD + 4, HH), plaster, s * HW, HH / 2, (Z0 + ZD) / 2, scene); w.rotation.y = -s * Math.PI / 2;
    box(.5, 9, Z0 - ZD + 4, std({ color: '#e6ddca', roughness: .7 }), s * (HW - .25), 4.5, (Z0 + ZD) / 2, scene);
    for (let z = Z0 - 4; z > ZD + 6; z -= 12) { box(.15, 5.6, .35, trim, s * (HW - .45), 4.6, z, scene); box(.15, 5.6, .35, trim, s * (HW - .45), 4.6, z - 9.6, scene); box(.15, .35, 9.6, trim, s * (HW - .45), 7.25, z - 4.8, scene); box(.15, .35, 9.6, trim, s * (HW - .45), 1.95, z - 4.8, scene); }
    box(.7, .5, Z0 - ZD + 4, trim, s * (HW - .35), 9.2, (Z0 + ZD) / 2, scene); box(.5, .9, Z0 - ZD + 4, trim, s * (HW - .25), .45, (Z0 + ZD) / 2, scene);
    box(.4, .4, Z0 - ZD + 4, trim, s * (HW - .2), 21, (Z0 + ZD) / 2, scene); }
  mesh(new THREE.PlaneGeometry(2 * HW, Z0 - ZD + 4).rotateX(Math.PI / 2), std({ color: '#d9d0c0', roughness: .95 }), 0, HH, (Z0 + ZD) / 2, scene);
  // the end wall, the door, the tag on its knob and the cool transom: one group, local z = 0 at ZD
  const end = new THREE.Group(); end.position.z = ZD; scene.add(end);
  mesh(new THREE.PlaneGeometry(2 * HW, HH), plaster, 0, HH / 2, 0, end);
  box(10.6, 22.2, .6, trim, 0, 11.1, .3, end); box(9, 21, .5, std({ color: '#4d3a2c', roughness: .45 }), 0, 10.5, .6, end);
  for (const [y, h] of [[5.5, 7], [15, 8]]) for (const x of [-2.1, 2.1]) box(3.2, h, .2, std({ color: '#5b4636', roughness: .45 }), x, y, .9, end);
  mesh(new THREE.SphereGeometry(.45, 16, 12), std({ color: '#c9a24a', metalness: .9, roughness: .25 }), 3.3, 10.2, 1.2, end);
  const tagT = paperTex(300, 180, [{ t: 'PRICE', size: 70, weight: 800, color: '#7a2f22', align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3e6c8', hole: [36, 90], seed: 3 });
  // the tag hangs from the knob on a short string: a pivot at the knob so it can swing
  const tagPiv = new THREE.Group(); tagPiv.position.set(3.3, 10.0, 1.35); end.add(tagPiv);
  const tag = paper(tagT, 3.4, 2.04, { curl: .03 }); tag.position.set(.4, -2.1, .25); tag.rotation.z = .1; tagPiv.add(tag);
  tagPiv.add(string([[0, 0, 0], [-.4, -.9, .15], [-.6, -1.4, .15]], '#c8b48a', .05));
  const tr = mesh(new THREE.PlaneGeometry(9, 2.6), std({ color: '#cfe0ff', emissive: '#9fb8ff', emissiveIntensity: 1.4 }), 0, 23.3, .35, end); tr.castShadow = false;
  const coolL = new THREE.SpotLight('#9fb6ff', 60, 40, .7, .8, 2); coolL.position.set(0, 23, 2); end.add(coolL); coolL.target.position.set(0, 0, ZD + 16); scene.add(coolL.target);
  // ceiling fixtures, cased openings, sconces, pictures (as K17)
  const domes = [];
  for (const z of [2, -30, -62]) { domes.push(mesh(new THREE.SphereGeometry(1.6, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2).rotateX(Math.PI), std({ color: '#fff4dc', emissive: '#ffd6a0', emissiveIntensity: 1.0 }), 0, HH - .05, z, scene));
    const L = new THREE.PointLight('#ffcf98', 150, 60, 1.6); L.position.set(0, HH - 2.5, z); L.castShadow = z === 2; if (L.castShadow) { L.shadow.mapSize.set(2048, 2048); L.shadow.bias = -.002; } scene.add(L); domes.push(L); }
  scene.add(new THREE.HemisphereLight('#bfb6c9', '#4a3a2e', .25));
  for (const z of [-22, -46, -68]) { box(1.2, HH, 1.6, trim, -HW + .6, HH / 2, z, scene); box(1.2, HH, 1.6, trim, HW - .6, HH / 2, z, scene); box(2 * HW, 2.4, 1.6, trim, 0, HH - 1.2, z, scene); }
  for (const z of [-8, -34, -58]) for (const sx of [-1, 1]) { mesh(new THREE.CylinderGeometry(.5, .3, 1.4, 16, 1, true), std({ color: '#fff0d4', emissive: '#ffc98a', emissiveIntensity: 1.2, side: THREE.DoubleSide }), sx * (HW - .7), 15, z, scene);
    const sl = new THREE.PointLight('#ffc98a', 22, 16, 2); sl.position.set(sx * (HW - 1.4), 15, z); scene.add(sl); }
  for (const [z, sx, col] of [[-14, 1, '#6d7a8a'], [-40, -1, '#8a6d5a'], [-52, 1, '#5a7a6a']]) { box(.3, 5, 4, std({ color: '#3a2a1e', roughness: .5 }), sx * (HW - .2), 14.5, z, scene); box(.32, 4, 3, std({ color: col, roughness: .8 }), sx * (HW - .3), 14.5, z, scene); }
  // ribbons: a strip that unrolls from the start line toward -z; a roll travels with the tip
  const ribbon = (x, col) => { const g = new THREE.Group(); g.position.set(x, 0, START); scene.add(g);
    const geo = new THREE.PlaneGeometry(2.6, 1, 1, 1).rotateX(-Math.PI / 2).translate(0, .06, -.5); const m = mesh(geo, std({ color: col, roughness: .55, side: THREE.DoubleSide }), 0, 0, 0, g); m.castShadow = false;
    const roll = mesh(new THREE.CylinderGeometry(1, 1, 2.6, 24).rotateZ(Math.PI / 2), std({ color: col, roughness: .55 }), 0, 0, 0, g);
    const edge = mesh(new THREE.CylinderGeometry(.35, .35, 2.66, 16).rotateZ(Math.PI / 2), std({ color: '#efe6d2', roughness: .8 }), 0, 0, 0, g); edge.castShadow = false;
    g.userData.set = (len) => { const L = Math.max(.001, len); m.scale.z = L; m.visible = len > .01; const r = .95 - .4 * len / FULL;
      roll.scale.set(1, r, r); roll.position.set(0, r, -L); edge.position.set(0, r, -L); roll.rotation.x = -L / r; };
    g.userData.set(0); return g; };
  const inc = ribbon(2.6, '#2f8f8a'), price = ribbon(-2.6, '#b4533c');
  box(13, .08, .5, std({ color: '#f2efe8' }), 0, .07, START + 1.2, scene);   // the shared start line (1970)
  // the ghost frame: chalk-white outline where the door stood before it receded (at the 10x mark)
  const ghost = new THREE.Group(); ghost.position.z = START - L10 - 1.2; scene.add(ghost);
  const gm = new THREE.MeshBasicMaterial({ color: '#f2ebdc', transparent: true, opacity: 0, depthWrite: false });
  for (const [w, h, x, y] of [[.25, 21, -4.5, 10.5], [.25, 21, 4.5, 10.5], [9.25, .25, 0, 21], [2 * HW, .2, 0, .02]]) { const b = mesh(new THREE.BoxGeometry(w, h, .05), gm, x, y, .6, ghost); b.castShadow = b.receiveShadow = false; }
  // the gap strip on the floor between the two tips (amber, appears on "That gap")
  const gapM = new THREE.MeshBasicMaterial({ color: '#f2c66d', transparent: true, opacity: 0, depthWrite: false });
  const gap = mesh(new THREE.PlaneGeometry(13, 1).rotateX(-Math.PI / 2).translate(0, 0, -.5), gapM, 0, .1, START - L10, scene); gap.castShadow = gap.receiveShadow = false;
  // hall table against the left wall in the foreground with the 2025 hourglass
  const tbl = new THREE.Group(); const wal = std({ map: woodTex('#5a3a24', { seed: 4, rep: [2, 1] }), roughness: .5 });
  rbox(3.6, .5, 9, .1, wal, 0, 8.3, 0, tbl); for (const [x, z] of [[-1.4, -4], [1.4, -4], [-1.4, 4], [1.4, 4]]) box(.4, 8, .4, wal, x, 4, z, tbl);
  tbl.position.set(-HW + 2.2, 0, -4); scene.add(tbl); contact(5, 11, .35, scene, -HW + 2.2, .01, -4);
  const glass = placeGlass(hourglass({ level: .5, style: 'ash2025', seed: 3 }), 4.2, -HW + 2.3, 8.55, -2.8, .4); scene.add(glass); contact(2.6, 2.6, .5, scene, -HW + 2.3, 8.56, -2.8);
  return { end, tagPiv, inc, price, ghost, gm, gap, gapM, glass, domes };
}
