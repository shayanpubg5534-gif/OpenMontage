// w10: the cul-de-sac of rate flags at dusk (the film's only low-light exterior). Each house ≈ 1/30 of outstanding
// mortgages; its mailbox flag shows its rate band in a colour-blind-safe set with patterns: teal solid (<4%),
// sand striped (4–6%), coral dotted (6%+). Units: 1 = 10 cm; ground y = 0.
import { THREE, paperTex, paper, contact, sunLight, std, phys, mesh, box, rbox, tex, rng, noiseTex, woodTex, peep, grad } from './lib.js';

export const BAND = { teal: '#2f8f8a', sand: '#d8b56a', coral: '#e0705a' };
const flagTex = {};
function flagMap(kind) { if (flagTex[kind]) return flagTex[kind];
  return flagTex[kind] = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 160; const g = c.getContext('2d');
    g.fillStyle = BAND[kind]; g.fillRect(0, 0, 256, 160);
    // 6B: bolder patterns (they must survive a phone screen): wide dark stripes on sand, large white dots on coral
    if (kind === 'sand') { g.fillStyle = 'rgba(60,40,10,.7)'; for (let x = -160; x < 256; x += 56) { g.beginPath(); g.moveTo(x, 160); g.lineTo(x + 26, 160); g.lineTo(x + 186, 0); g.lineTo(x + 160, 0); g.fill(); } }
    if (kind === 'coral') { g.fillStyle = 'rgba(255,246,238,.95)'; for (let y = 32; y < 160; y += 52) for (let x = 30 + (y % 104 > 40 ? 26 : 0); x < 256; x += 52) { g.beginPath(); g.arc(x, y, 14, 0, 7); g.fill(); } }
    g.strokeStyle = '#f4efe6'; g.lineWidth = 12; g.strokeRect(6, 6, 244, 148);
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })(); }

// a curbside mailbox on a post with a raised rate flag (flag size exaggerated for counting; concept)
export function mailbox(kind, s = 1) { const g = new THREE.Group();
  box(.5, 9, .5, std({ map: woodTex('#6d5a44', { seed: 3, rep: [1, 1] }), roughness: .8 }), 0, 4.5, 0, g);
  const bx = rbox(2.2, 2.0, 4.4, .9, std({ color: '#2a2d31', metalness: .6, roughness: .4 }), 0, 9.9, 0, g);
  box(.16, 4.2, .16, std({ color: '#222' }), 1.25, 11.6, -1.2, g);
  const f = mesh(new THREE.PlaneGeometry(3.2 * s, 2.0 * s), std({ map: flagMap(kind), side: THREE.DoubleSide, roughness: .7, emissive: '#ffffff', emissiveMap: flagMap(kind), emissiveIntensity: .25 }), 1.3, 12.6 + (s - 1) * .6, -1.2 + 1.6 * s, g);
  f.rotation.y = Math.PI / 2; return g; }

// a small two-storey suburban house with lit windows and a porch light (lightweight, for 30 instances)
export function house({ wall = '#d9d2c3', roof = '#4b4a4e', trim = '#efece4', seed = 1, lit = .7, porch = true } = {}) {
  const r = rng(seed), g = new THREE.Group(); const sid = noiseTex(wall, { n: 3000, amp: 8, rep: [2, 2], seed });
  box(22, 16, 16, std({ map: sid, roughness: .9 }), 0, 8, 0, g);
  const rf = std({ color: roof, roughness: .85 }); for (const s of [-1, 1]) { const p = box(24, .6, 10.6, rf, 0, 19.6, s * 4.4, g); p.rotation.x = s * .72; }
  const tri = new THREE.Shape(); tri.moveTo(-8, 0); tri.lineTo(8, 0); tri.lineTo(0, 7.4); tri.lineTo(-8, 0);
  for (const s of [-1, 1]) { const ge = mesh(new THREE.ShapeGeometry(tri), std({ map: sid, roughness: .9 }), s * 11.01, 16, 0, g); ge.rotation.y = s * Math.PI / 2; }
  const glow = (on) => std({ color: on ? '#ffd79a' : '#3b4252', emissive: on ? '#ffb35c' : '#000', emissiveIntensity: on ? 1.3 : 0, roughness: .3 });
  for (const [x, y] of [[-7, 12], [0, 12], [7, 12], [-7, 5], [7, 5]]) { box(3.6, 4.4, .3, std({ color: trim }), x, y, 8.05, g); box(3.0, 3.8, .3, glow(r() < lit), x, y, 8.15, g); }
  box(3.6, 7, .3, std({ color: trim }), 0, 3.5, 8.05, g); box(3.0, 6.6, .3, std({ color: '#4a3a2e', roughness: .5 }), 0, 3.3, 8.18, g);
  if (porch) { box(10, .8, 5, std({ color: '#b9b4aa', roughness: .9 }), 0, .4, 10.5, g); const pr = box(11, .5, 5.6, rf, 0, 8.4, 10.6, g); pr.rotation.x = -.12;
    for (const s of [-1, 1]) mesh(new THREE.CylinderGeometry(.25, .25, 7.6, 10), std({ color: trim }), s * 4.6, 4.4, 12.8, g);
    mesh(new THREE.SphereGeometry(.45, 12, 8), std({ color: '#fff1d0', emissive: '#ffc067', emissiveIntensity: 3 }), 2.4, 6.3, 8.6, g); }
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g; }

export function duskWorld(S, { hemi = .55 } = {}) { const { scene } = S;
  scene.background = grad([[0, '#2b3564'], [.55, '#6a5f8e'], [1, '#d88f7a']]);
  scene.fog = new THREE.Fog('#5e5a80', 120, 380);
  const lawn = tex(512, 512, (c, w, h) => { const r = rng(5); c.fillStyle = '#43553e'; c.fillRect(0, 0, w, h); for (let i = 0; i < 20000; i++) { c.fillStyle = r() < .5 ? 'rgba(20,35,20,.3)' : 'rgba(110,130,90,.2)'; c.fillRect(r() * w, r() * h, 1, 3); } }, [30, 30]);
  mesh(new THREE.PlaneGeometry(2400, 2400).rotateX(-Math.PI / 2), std({ map: lawn, roughness: 1 }), 0, 0, 0, scene);
  scene.add(new THREE.HemisphereLight('#8f96c8', '#3a3040', hemi));
  const moon = sunLight(scene, { dir: [-.5, -.7, -.4], color: '#b7b9ea', intensity: .6, aim: [0, 0, 0], span: 160, map: 2048 }); moon.shadow.radius = 6;
  return scene; }
