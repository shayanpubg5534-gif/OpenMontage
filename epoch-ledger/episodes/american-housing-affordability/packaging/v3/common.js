// Episode 006 Phase 3B thumbnails: shared Three.js setup (r186 from .runtime, served over local HTTP).
// Original implementation. All geometry and textures are procedural (no downloaded models or images).
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
export { THREE, RoundedBoxGeometry };

export const W = 1920, H = 1080;
export function rng(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

export function stage({ fov = 35, exposure = 1.0, envIntensity = 1.0, studio = false } = {}) {
  const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('c'), antialias: true, preserveDrawingBuffer: true, alpha: true });
  renderer.setPixelRatio(window.devicePixelRatio);
  renderer.setSize(W, H, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = exposure;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(renderer);
  scene.environment = pm.fromScene(studio ? studioEnv() : new RoomEnvironment(), studio ? 0.015 : 0.04).texture;
  scene.environmentIntensity = envIntensity;
  const camera = new THREE.PerspectiveCamera(fov, W / H, 0.1, 400);
  return { renderer, scene, camera };
}

// Product-photography environment: dark room, two tall softboxes and a top strip, so glass and metal show long,
// clean highlight streaks instead of many point sparkles.
function studioEnv() {
  const e = new THREE.Scene();
  e.add(new THREE.Mesh(new THREE.SphereGeometry(20, 32, 16), new THREE.MeshBasicMaterial({ color: '#07080c', side: THREE.BackSide })));
  const box = (w, h, x, y, z, ry, k, col = '#ffffff') => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(col).multiplyScalar(k), side: THREE.DoubleSide }));
    m.position.set(x, y, z); m.lookAt(0, y * .3, 0); e.add(m); };
  box(2.2, 12, -9, 2, 6, 0, 6);            // key softbox, front-left
  box(1.4, 12, 9, 2, -4, 0, 3.5, '#ffe2bd'); // warm strip, back-right
  box(10, 1.2, 0, 11, 2, 0, 2.5);           // top strip
  return e;
}
export function finish({ renderer, scene, camera }, { bloom = 0.6, radius = 0.5, threshold = 0.85 } = {}) {
  const comp = new EffectComposer(renderer);
  comp.setPixelRatio(window.devicePixelRatio);
  comp.setSize(W, H);
  comp.addPass(new RenderPass(scene, camera));
  if (bloom > 0) comp.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), bloom, radius, threshold));
  comp.addPass(new OutputPass());
  comp.render();
  window.__done = true;
}

export function tex(w, h, draw, repeat, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  return t;
}

// Gradient sky as scene.background (canvas, vertical stops).
export function skyGradient(stops) {
  return tex(16, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    for (const [o, c] of stops) gr.addColorStop(o, c);
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
}

// ── An American two-storey colonial house (centre-bottom at origin, facing +z), about 6 wide, 6.4 tall ─────────
export function colonialHouse({ wall = '#efe9dc', roof = '#3a3633', trim = '#ffffff', shutter = '#20262e', door = '#7a2420',
  glow = 1.0, lit = true, seed = 5, chimney = true, porchRoof = false } = {}) {
  const r = rng(seed);
  const g = new THREE.Group();
  const siding = tex(512, 512, (c, w, h) => {
    c.fillStyle = wall; c.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 16) {
      const gr = c.createLinearGradient(0, y, 0, y + 16);
      gr.addColorStop(0, 'rgba(255,255,255,.10)'); gr.addColorStop(.85, 'rgba(0,0,0,.0)'); gr.addColorStop(1, 'rgba(0,0,0,.28)');
      c.fillStyle = gr; c.fillRect(0, y, w, 16);
    }
  }, [3, 3]);
  const shingles = tex(512, 512, (c, w, h) => {
    c.fillStyle = roof; c.fillRect(0, 0, w, h);
    for (let y = 0, row = 0; y < h; y += 20, row++) for (let x = -((row % 2) * 16); x < w; x += 32) {
      const v = (r() - .5) * 30; c.fillStyle = `rgba(${v > 0 ? 255 : 0},${v > 0 ? 255 : 0},${v > 0 ? 255 : 0},${Math.abs(v) / 255})`;
      c.fillRect(x + 1, y + 1, 30, 18); c.fillStyle = 'rgba(0,0,0,.45)'; c.fillRect(x, y + 17, 32, 3); c.fillRect(x, y, 2, 20);
    }
  }, [4, 4]);
  const wallM = new THREE.MeshStandardMaterial({ map: siding, roughness: .85 });
  const trimM = new THREE.MeshStandardMaterial({ color: trim, roughness: .6 });
  const roofM = new THREE.MeshStandardMaterial({ map: shingles, roughness: .9 });
  const shutM = new THREE.MeshStandardMaterial({ color: shutter, roughness: .7 });
  const glassM = new THREE.MeshStandardMaterial({ color: lit ? '#ffc777' : '#30384a', emissive: lit ? '#ffb24a' : '#000', emissiveIntensity: lit ? .62 * glow : 0, roughness: .3 });
  const Wd = 6.2, D = 4.2, H1 = 4.6;
  const body = new THREE.Mesh(new THREE.BoxGeometry(Wd, H1, D), wallM);
  body.position.y = H1 / 2; body.castShadow = body.receiveShadow = true; g.add(body);
  // corner boards, frieze, foundation
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
    const cb = new THREE.Mesh(new THREE.BoxGeometry(.18, H1, .18), trimM); cb.position.set(sx * Wd / 2, H1 / 2, sz * D / 2); g.add(cb);
  }
  const fr = new THREE.Mesh(new THREE.BoxGeometry(Wd + .3, .22, D + .3), trimM); fr.position.y = H1; g.add(fr);
  const fnd = new THREE.Mesh(new THREE.BoxGeometry(Wd + .1, .35, D + .1), new THREE.MeshStandardMaterial({ color: '#7d7a74', roughness: .95 }));
  fnd.position.y = .17; g.add(fnd);
  // gable roof (ridge along x), overhangs
  const RH = 2.0, ov = .35;
  const roofShape = (sideSign) => {
    const len = Math.hypot(D / 2 + ov, RH + ov * RH / (D / 2));
    const m = new THREE.Mesh(new THREE.BoxGeometry(Wd + .7, .14, len), roofM);
    const ang = Math.atan2(RH, D / 2);
    m.rotation.x = sideSign * ang;
    m.position.set(0, H1 + RH / 2 - .05, sideSign * (D / 4 + ov / 2) * 1.0);
    m.castShadow = true; return m;
  };
  g.add(roofShape(1)); g.add(roofShape(-1));
  // fascia along the eaves and rake boards up the gables (white trim defines the roof edge)
  for (const sz of [-1, 1]) { const fa = new THREE.Mesh(new THREE.BoxGeometry(Wd + .75, .2, .1), trimM); fa.position.set(0, H1 - .02, sz * (D / 2 + ov - .02)); g.add(fa); }
  const rakeLen = Math.hypot(D / 2 + ov, RH + .05), rakeAng = Math.atan2(RH, D / 2 + ov);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
    const rk = new THREE.Mesh(new THREE.BoxGeometry(.1, .2, rakeLen), trimM);
    rk.position.set(sx * (Wd / 2 + .36), H1 + RH / 2, sz * (D / 2 + ov) / 2); rk.rotation.x = sz * rakeAng; g.add(rk);
  }
  // gable end walls
  const tri = new THREE.Shape(); tri.moveTo(-D / 2, 0); tri.lineTo(D / 2, 0); tri.lineTo(0, RH); tri.lineTo(-D / 2, 0);
  for (const sx of [-1, 1]) {
    const ge = new THREE.Mesh(new THREE.ShapeGeometry(tri), wallM); ge.rotation.y = sx * Math.PI / 2; ge.position.set(sx * (Wd / 2 + .001), H1, 0); g.add(ge);
  }
  // chimney
  const brick = tex(256, 256, (c, w, h) => { c.fillStyle = '#7b3a2a'; c.fillRect(0, 0, w, h); c.fillStyle = 'rgba(220,200,180,.35)';
    for (let y = 0, k = 0; y < h; y += 16, k++) { c.fillRect(0, y, w, 2); for (let x = (k % 2) * 16; x < w; x += 32) c.fillRect(x, y, 2, 16); } }, [1, 3]);
  const ch = new THREE.Mesh(new THREE.BoxGeometry(.8, 3.4, .8), new THREE.MeshStandardMaterial({ map: brick, roughness: .9 }));
  ch.position.set(Wd / 2 - .5, H1 + 1.6, -.6); ch.castShadow = true; if (chimney) g.add(ch);
  // windows: 6-over-6 with shutters
  const winTex = tex(128, 192, (c, w, h) => { c.fillStyle = '#fff'; c.fillRect(0, 0, w, h);
    c.fillStyle = '#000'; const m = 10, bw = 6; const pw = (w - 2 * m - 2 * bw) / 3, ph = (h - 2 * m - 3 * bw) / 4;
    for (let i = 0; i < 3; i++) for (let j = 0; j < 4; j++) c.fillRect(m + i * (pw + bw), m + j * (ph + bw) + (j > 1 ? bw : 0), pw, ph); }, null, false);
  const paneM = glassM.clone(); paneM.alphaMap = winTex; paneM.transparent = false; paneM.alphaTest = .5;
  const sashM = trimM;
  const addWin = (x, y, z, rotY = 0) => {
    const wg = new THREE.Group();
    const back = new THREE.Mesh(new THREE.PlaneGeometry(.9, 1.35), sashM); wg.add(back);
    const pane = new THREE.Mesh(new THREE.PlaneGeometry(.9, 1.35), paneM); pane.position.z = .01; wg.add(pane);
    const frame = new THREE.Mesh(new THREE.BoxGeometry(1.08, 1.55, .08), trimM); frame.position.z = -.03; wg.add(frame);
    const sill = new THREE.Mesh(new THREE.BoxGeometry(1.2, .08, .18), trimM); sill.position.set(0, -.8, .05); wg.add(sill);
    const head = new THREE.Mesh(new THREE.BoxGeometry(1.26, .14, .14), trimM); head.position.set(0, .86, .04); wg.add(head);
    for (const s of [-1, 1]) { const sh = new THREE.Mesh(new THREE.BoxGeometry(.42, 1.5, .05), shutM); sh.position.set(s * .78, 0, 0); wg.add(sh); }
    wg.position.set(x, y, z); wg.rotation.y = rotY; g.add(wg);
  };
  for (const x of [-2.1, -0.9, 0.9, 2.1]) addWin(x, 3.4, D / 2 + .05);
  for (const x of [-2.1, -0.9, 2.1]) addWin(x, 1.45, D / 2 + .05);
  for (const z of [-1, 1]) { addWin(Wd / 2 + .05, 3.4, z, Math.PI / 2); addWin(Wd / 2 + .05, 1.45, z, Math.PI / 2); }
  // door, portico with columns, porch light
  const dr = new THREE.Mesh(new THREE.BoxGeometry(.95, 2.0, .08), new THREE.MeshStandardMaterial({ color: door, roughness: .5 }));
  dr.position.set(.9 + .0, 1.25, D / 2 + .05); g.add(dr);
  for (const [px, py] of [[-.2, .45], [.2, .45], [-.2, -.35], [.2, -.35]]) { const pn = new THREE.Mesh(new THREE.BoxGeometry(.3, .62, .03), new THREE.MeshStandardMaterial({ color: door, roughness: .4 }));
    pn.position.set(.9 + px, 1.25 + py, D / 2 + .1); g.add(pn); }
  for (const s of [-1, 1]) { const pil = new THREE.Mesh(new THREE.BoxGeometry(.14, 2.2, .1), trimM); pil.position.set(.9 + s * .58, 1.25, D / 2 + .07); g.add(pil); }
  const tr = new THREE.Mesh(new THREE.BoxGeometry(1.2, .45, .06), paneM); tr.position.set(.9, 2.5, D / 2 + .05); g.add(tr);
  const port = new THREE.Mesh(new THREE.BoxGeometry(2.0, .18, 1.2), trimM); port.position.set(.9, 2.95, D / 2 + .6); port.castShadow = true; g.add(port);
  const pr = new THREE.Mesh(new THREE.ConeGeometry(1.25, .6, 4, 1), roofM); pr.rotation.y = Math.PI / 4; pr.scale.set(1, 1, .7);
  pr.position.set(.9, 3.33, D / 2 + .6); if (porchRoof) g.add(pr);
  for (const s of [-1, 1]) { const col = new THREE.Mesh(new THREE.CylinderGeometry(.08, .09, 2.6, 16), trimM); col.position.set(.9 + s * .85, 1.6, D / 2 + 1.1); col.castShadow = true; g.add(col); }
  const step = new THREE.Mesh(new THREE.BoxGeometry(2.0, .3, 1.4), new THREE.MeshStandardMaterial({ color: '#a19c92', roughness: .9 }));
  step.position.set(.9, .15, D / 2 + .7); g.add(step);
  const lampM = new THREE.MeshStandardMaterial({ color: '#ffd99a', emissive: '#ffb347', emissiveIntensity: lit ? .9 * Math.min(1, glow * 1.4) : 0 });
  const lamp = new THREE.Mesh(new THREE.SphereGeometry(.09, 12, 8), lampM); lamp.position.set(.2, 2.2, D / 2 + .15); g.add(lamp);
  if (lit) {
    const pl = new THREE.PointLight('#ffb35a', .9 * glow, 5, 1.8); pl.position.set(.9, 2.3, D / 2 + .9); g.add(pl);
    const inside = new THREE.PointLight('#ffad55', 1.6 * glow, 9, 1.6); inside.position.set(0, 2.4, D / 2 + 1.6); g.add(inside);
  }
  g.traverse(o => { if (o.isMesh) { o.castShadow = true; o.receiveShadow = true; } });
  return g;
}

// ── Cash bundle (stylised note: guilloche pattern, no portraits, seals, serials or denominations) ────────────────
export function bundleMaterials(seed = 1) {
  const r = rng(seed);
  const face = tex(1024, 440, (c, w, h) => {
    const gr = c.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#a8bd92'); gr.addColorStop(1, '#8fa67c'); c.fillStyle = gr; c.fillRect(0, 0, w, h);
    c.strokeStyle = 'rgba(40,80,55,.55)'; c.lineWidth = 1.2;
    for (let k = 0; k < 70; k++) { c.beginPath(); for (let x = 0; x <= w; x += 6) { const y = h / 2 + Math.sin(x / 40 + k * .35) * (h * .38) * Math.cos(x / 170 + k * .1); x ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); }
    c.strokeStyle = 'rgba(30,70,45,.8)'; c.lineWidth = 10; c.strokeRect(22, 22, w - 44, h - 44); c.lineWidth = 3; c.strokeRect(44, 44, w - 88, h - 88);
    for (const cx of [w * .27, w * .73]) { c.beginPath(); c.arc(cx, h / 2, h * .28, 0, 7); c.fillStyle = 'rgba(214,224,200,.95)'; c.fill();
      c.lineWidth = 2; for (let i = 0; i < 18; i++) { c.beginPath(); c.arc(cx, h / 2, h * (.08 + i * .011), 0, 7); c.stroke(); } }
    // paper band
    c.fillStyle = '#e9dcb4'; c.fillRect(w * .44, 0, w * .12, h); c.fillStyle = 'rgba(120,80,30,.55)'; c.fillRect(w * .44, h * .44, w * .12, h * .12);
    c.fillStyle = 'rgba(0,0,0,.12)'; c.fillRect(w * .44, 0, 3, h); c.fillRect(w * .56 - 3, 0, 3, h);
  });
  const edge = tex(512, 64, (c, w, h) => { c.fillStyle = '#dfe3d1'; c.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 2) { c.fillStyle = `rgba(60,80,60,${.12 + r() * .25})`; c.fillRect(0, y, w, 1); }
    c.fillStyle = '#e9dcb4'; c.fillRect(w * .44, 0, w * .12, h); });
  const faceM = new THREE.MeshStandardMaterial({ map: face, roughness: .75 });
  const edgeM = new THREE.MeshStandardMaterial({ map: edge, roughness: .9 });
  const endM = new THREE.MeshStandardMaterial({ color: '#d8dcc8', roughness: .9 });
  // BoxGeometry material order: +x, -x, +y, -y, +z, -z. Bundles stand on edge: long axis x, height y, thickness z,
  // so the note face (with its paper band) faces the camera and the stacked paper edges show on top and sides.
  return [endM, endM, edgeM, edgeM, faceM, faceM];
}
