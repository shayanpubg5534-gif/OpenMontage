// w1: the 2025 rental kitchen (second floor, 7 a.m.; the same room at evening for S18). Units: 1 = 10 cm.
// Counter top at y = 0, front edge at z = 4, backsplash wall at z = -6. Window in the back wall at the far left.
import { THREE, tex, rng, std, phys, box, rbox, mesh, contact, noiseTex, woodTex, paperTex, paper } from './lib.js';

export function kitchen2025(S, { evening = false, windowSun = true } = {}) {
  const { scene } = S, r = rng(11);
  // counter: pale quartz with speckle, rounded front edge, sage base cabinets below
  const quartz = noiseTex('#eeeeea', { n: 26000, amp: 22, size: 2, seed: 3, rep: [3, 1] });
  const ctop = rbox(60, .5, 10.4, .12, phys({ map: quartz, roughness: .32, clearcoat: .4, clearcoatRoughness: .25 }), 0, -.25, -.9, scene);
  const sage = evening ? '#8fa08a' : '#9fb19a';
  const doorM = std({ color: sage, roughness: .62 });
  for (let x = -29; x < 30; x += 6) { rbox(5.8, 8.6, .5, .06, doorM, x + 3, -4.95, 4.05, scene);
    rbox(4.6, 7.2, .2, .05, doorM, x + 3, -4.95, 4.38, scene);
    rbox(.24, 1.6, .3, .1, std({ color: '#2a2c2e', metalness: .8, roughness: .35 }), x + 5.2, -1.7, 4.55, scene); }
  // backsplash: white subway tile with warm-grey grout, then a pale blue-grey painted wall
  const tile = tex(1024, 512, (c, w, h) => { c.fillStyle = '#b9b5ad'; c.fillRect(0, 0, w, h);
    for (let y = 0, k = 0; y < h; y += 64, k++) for (let x = -(k % 2) * 64; x < w; x += 128) { const g = c.createLinearGradient(0, y, 0, y + 60);
      g.addColorStop(0, '#fbfaf6'); g.addColorStop(.5, '#f2f0ea'); g.addColorStop(1, '#e4e1da'); c.fillStyle = g; c.fillRect(x + 3, y + 3, 122, 58); } }, [6, 1.2]);
  const back = mesh(new THREE.PlaneGeometry(60, 4.6), phys({ map: tile, roughness: .25, clearcoat: .6 }), 0, 2.3, -6, scene);
  const wallM = std({ map: noiseTex(evening ? '#b9bcc0' : '#c9d2d8', { n: 14000, amp: 8, seed: 5, rep: [6, 3] }), roughness: .95 });
  const wall = mesh(new THREE.PlaneGeometry(60, 30), wallM, 0, 19.6, -6.02, scene);
  // upper cabinets with an under-cabinet warm strip
  const uM = std({ color: sage, roughness: .6 });
  for (let x = -6; x < 29; x += 6) { rbox(5.9, 7, 3.4, .06, uM, x + 3, 8.1, -4.3, scene); rbox(4.8, 5.8, .2, .05, uM, x + 3, 8.1, -2.5, scene); }
  const strip = box(34, .12, .2, std({ color: '#fff3dc', emissive: '#ffc98a', emissiveIntensity: evening ? 2.2 : 1.6 }), 11.5, 4.66, -3.1, scene); strip.castShadow = false;
  const under = new THREE.SpotLight('#ffcf94', evening ? 60 : 26, 14, 1.2, .9, 2); under.position.set(6, 4.3, -4.0); under.target.position.set(6, 0, -5.5); scene.add(under, under.target);
  const under2 = under.clone(); under2.position.x = 18; under2.target = new THREE.Object3D(); under2.target.position.set(18, 0, -5.5); scene.add(under2, under2.target);
  // window (back wall, left): sash frame, sill, a street of row houses outside
  const winX = -14, winW = 11, winY = 8.6, winH = 11;
  const hole = { x0: winX - winW / 2, x1: winX + winW / 2, y0: winY - winH / 2, y1: winY + winH / 2 };
  const trimM = std({ color: '#f4f2ec', roughness: .55 });
  for (const [w2, h2, x2, y2] of [[winW + 1, .6, winX, hole.y1 + .3], [winW + 1.6, .5, winX, hole.y0 - .2], [.5, winH, hole.x0 - .25, winY], [.5, winH, hole.x1 + .25, winY], [winW, .35, winX, winY], [.35, winH, winX, winY]])
    box(w2, h2, .6, trimM, x2, y2, -5.9, scene);
  box(winW + 2, .35, 1.6, trimM, winX, hole.y0 - .4, -5.3, scene);
  const outside = tex(1024, 1024, (c, w, h) => {
    const sky = c.createLinearGradient(0, 0, 0, h * .55); sky.addColorStop(0, evening ? '#33476e' : '#cfe0f0'); sky.addColorStop(1, evening ? '#c98a6a' : '#eef3f6');
    c.fillStyle = sky; c.fillRect(0, 0, w, h);
    const cols = evening ? ['#6b5a5a', '#5a5f6e', '#7a6455'] : ['#b86f52', '#c9b8a0', '#8c6a5a', '#a9b4bc'];
    for (let i = 0; i < 6; i++) { const x = i * 180 - 40, top = 300 + (i % 2) * 60; c.fillStyle = cols[i % cols.length]; c.fillRect(x, top, 176, h - top);
      c.fillStyle = evening ? '#2a2f3a' : '#e9eef2'; c.fillRect(x, top - 14, 176, 16);
      for (let fy = top + 50; fy < h - 60; fy += 150) for (let fx = x + 26; fx < x + 160; fx += 56) {
        c.fillStyle = evening && r() < .6 ? '#ffcf86' : evening ? '#3a3f4a' : '#5d7286'; c.fillRect(fx, fy, 32, 70); c.fillStyle = 'rgba(255,255,255,.5)'; c.fillRect(fx, fy, 32, 4); } }
    c.fillStyle = 'rgba(255,255,255,' + (evening ? .0 : .22) + ')'; c.fillRect(0, 0, w, h); });
  const view = mesh(new THREE.PlaneGeometry(winW * 2.2, winH * 2.2), new THREE.MeshBasicMaterial({ map: outside }), winX, winY, -16, scene); view.castShadow = view.receiveShadow = false;
  // cut the window opening out of the wall by rebuilding the painted wall around it
  scene.remove(wall);
  for (const [w2, h2, x2, y2] of [[60, 30 - (hole.y1 - 4.6), 0, (hole.y1 + 34.6) / 2], [60, hole.y0 - 4.6, 0, (hole.y0 + 4.6) / 2],
    [hole.x0 + 30, winH, (hole.x0 - 30) / 2, winY], [30 - hole.x1, winH, (hole.x1 + 30) / 2, winY]]) if (w2 > 0 && h2 > 0) mesh(new THREE.PlaneGeometry(w2, h2), wallM, x2, y2, -6.02, scene);
  // kettle and the two planted mugs by it
  const steel = std({ color: '#c9ccd0', metalness: 1, roughness: .22 });
  const kp = []; for (let i = 0; i <= 30; i++) { const t = i / 30; kp.push(new THREE.Vector2(1.6 * Math.sin(Math.PI * (.12 + .7 * t)) * (1 - .25 * t) + .2, t * 3.4)); }
  const kettle = mesh(new THREE.LatheGeometry(kp, 48), steel, 13.5, 0, -4.2, scene);
  box(.3, .3, 2.4, std({ color: '#1e2124', roughness: .5 }), 13.5, 3.7, -4.2, scene).rotation.z = 0;
  const mug = (x, z, col, ry) => { const g = new THREE.Group(); const m = std({ color: col, roughness: .35, side: THREE.DoubleSide });
    mesh(new THREE.CylinderGeometry(.62, .58, 1.5, 32, 1, true), m, 0, .75, 0, g); mesh(new THREE.CircleGeometry(.6, 32).rotateX(-Math.PI / 2), std({ color: '#3a2618', roughness: .2 }), 0, 1.2, 0, g);
    mesh(new THREE.CylinderGeometry(.58, .58, .05, 32), m, 0, .02, 0, g); const h2 = mesh(new THREE.TorusGeometry(.32, .08, 10, 24, Math.PI), m, .62, .75, 0, g); h2.rotation.z = -Math.PI / 2;
    g.position.set(x, 0, z); g.rotation.y = ry; scene.add(g); contact(2, 2, .35, scene, x, .003, z); return g; };
  const mugs = [mug(16.4, -3.6, '#d9d3c4', .4), mug(17.9, -3.0, '#5b6f78', 2.4)];
  contact(4.4, 4.4, .3, scene, 13.5, .003, -4.2);
  return { ctop, mugs, kettle, hole };
}
