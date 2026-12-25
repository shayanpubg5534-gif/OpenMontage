// Episode 006 Phase 6A hero key frames: shared scene library (three.js r186 from .runtime, served over local HTTP).
// Original implementation. All geometry and textures are procedural; people are Open Peeps (CC0) composed by
// kit/peeps.py (cast.py) and placed as lit, shadow-casting cut-outs inside the 3D set.
import { THREE, stage, tex, rng, colonialHouse, RoundedBoxGeometry } from '../../packaging/v4/common.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
export { THREE, tex, rng, colonialHouse, RoundedBoxGeometry };
export const W = 1920, H = 1080;

export async function setup(o = {}) {
  await Promise.all(['700 40px Inter', '600 40px Inter', '500 40px Inter', '800 40px Fraunces', '600 40px Fraunces']
    .map(f => document.fonts.load(f)));
  const S = stage(o);
  S.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  return S;
}

export function render(S, { bloom = 0, radius = .4, threshold = .95 } = {}) {
  const comp = new EffectComposer(S.renderer);
  comp.setPixelRatio(window.devicePixelRatio); comp.setSize(W, H);
  comp.addPass(new RenderPass(S.scene, S.camera));
  if (bloom > 0) comp.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), bloom, radius, threshold));
  comp.addPass(new OutputPass());
  comp.render();
}

// ── materials ──────────────────────────────────────────────────────────────────────────────────────────────────
export function noiseTex(base, { n = 9000, amp = 14, size = 3, seed = 3, rep = [2, 2], streak = 0 } = {}) {
  const r = rng(seed);
  return tex(512, 512, (c, w, h) => { c.fillStyle = base; c.fillRect(0, 0, w, h);
    for (let i = 0; i < n; i++) { const v = (r() - .5) * 2 * amp; c.fillStyle = v > 0 ? `rgba(255,255,255,${v / 255})` : `rgba(0,0,0,${-v / 255})`;
      c.fillRect(r() * w, r() * h, size + (streak ? r() * streak : 0), size); } }, rep);
}
export function woodTex(base, { seed = 4, rep = [2, 2], grain = 180, dark = [40, 22, 10] } = {}) {
  const r = rng(seed);
  return tex(1024, 1024, (c, w, h) => { c.fillStyle = base; c.fillRect(0, 0, w, h);
    for (let i = 0; i < grain; i++) { c.strokeStyle = `rgba(${dark[0] + r() * 30},${dark[1] + r() * 20},${dark[2]},${.08 + r() * .16})`; c.lineWidth = 1 + r() * 4;
      c.beginPath(); const y = r() * h; c.moveTo(0, y); for (let x = 0; x <= w; x += 24) c.lineTo(x, y + Math.sin(x / 140 + i) * 7); c.stroke(); } }, rep);
}
export const std = (o) => new THREE.MeshStandardMaterial(o);
export const phys = (o) => new THREE.MeshPhysicalMaterial(o);
export function mesh(geo, mat, x = 0, y = 0, z = 0, parent) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; if (parent) parent.add(m); return m; }
export const box = (w, h, d, mat, x, y, z, p) => mesh(new THREE.BoxGeometry(w, h, d), mat, x, y, z, p);
export const rbox = (w, h, d, r, mat, x, y, z, p) => mesh(new RoundedBoxGeometry(w, h, d, 3, r), mat, x, y, z, p);

// soft contact shadow (an ambient-occlusion pad under objects and feet)
export function contact(w, d, op = .45, parent, x = 0, y = .002, z = 0) {
  const t = tex(128, 128, (c, W2) => { const g = c.createRadialGradient(W2 / 2, W2 / 2, 0, W2 / 2, W2 / 2, W2 / 2);
    g.addColorStop(0, `rgba(0,0,0,${op})`); g.addColorStop(.55, `rgba(0,0,0,${op * .45})`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W2, W2); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false }));
  m.rotation.x = -Math.PI / 2; m.position.set(x, y, z); m.renderOrder = 1; if (parent) parent.add(m); return m;
}

// ── hourglass: lathe glass, real sand volumes, era-specific frame ────────────────────────────────────────────
// Unit model: glass HT tall (8.6). level = fraction of sand already in the lower bulb. style picks the frame.
const HT = 8.6, NY = 4.3, R = 2.45, NECK = .17;
const prof = (y) => { const t = Math.abs(NY - y) / (NY - .12); return NECK + (R - NECK) * Math.pow(Math.max(0, Math.sin(Math.PI * Math.min(t, 1) * .6)), .42); };
const STYLES = {
  ash2025: { plate: '#d9c7a8', plateRough: .55, post: '#22262b', postMetal: .6, postRough: .35, ring: null, grain: [120, 95, 60] },
  teak1970: { plate: '#7a4a24', plateRough: .5, post: '#5a3418', postMetal: 0, postRough: .5, ring: null, grain: [50, 25, 8] },
  brass1981: { plate: '#4a2e1c', plateRough: .45, post: '#c99a4a', postMetal: 1, postRough: .3, ring: '#c99a4a', grain: [30, 15, 5] },
  walnut: { plate: '#3b2416', plateRough: .45, post: '#c99a4a', postMetal: 1, postRough: .3, ring: '#c99a4a', grain: [20, 10, 5] },
};
export function hourglass({ level = .55, style = 'ash2025', sand = '#d9a35b', ghost = 0, seed = 2, posts = 3 } = {}) {
  const g = new THREE.Group(), st = STYLES[style], r = rng(seed);
  const pts = []; for (let i = 0; i <= 140; i++) { const y = .12 + (HT - .24) * i / 140; pts.push(new THREE.Vector2(prof(y), y)); }
  const glassM = phys({ color: '#ffffff', roughness: .02, transmission: ghost ? 0 : 1, thickness: .1, ior: 1.46, clearcoat: .2,
    specularIntensity: .7, envMapIntensity: 1.8, side: THREE.DoubleSide, transparent: true, opacity: ghost ? .22 : 1 });
  const glass = new THREE.Mesh(new THREE.LatheGeometry(pts, 96), glassM); glass.renderOrder = 3; g.add(glass);
  if (!ghost) { // a faint rim so the glass edge reads against bright walls
    const rimM = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .16, side: THREE.BackSide, depthWrite: false });
    const rim = new THREE.Mesh(new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(p.x * 1.012, p.y)), 96), rimM); rim.renderOrder = 4; g.add(rim);
  }
  // sand: grain texture, two volumes from the same total (volume ∝ ∫πr² dy), plus the falling thread
  const grain = tex(256, 256, (c, w, h) => { c.fillStyle = sand; c.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { const v = (r() - .5) * 60;
    c.fillStyle = v > 0 ? `rgba(255,240,210,${v / 255})` : `rgba(60,30,0,${-v / 255})`; c.fillRect(r() * w, r() * h, 2, 2); } }, [3, 3]);
  const sandM = std({ map: grain, roughness: .95, transparent: !!ghost, opacity: ghost ? .4 : 1, depthWrite: !ghost });
  const vol = (a, b) => { let v = 0; const n = 200; for (let i = 0; i < n; i++) { const y = a + (b - a) * (i + .5) / n; v += prof(y) ** 2; } return v * (b - a) / n; };
  const total = vol(.14, NY - .25) * .78;
  const findTop = (V) => { let lo = .14, hi = NY - .1; for (let k = 0; k < 40; k++) { const m = (lo + hi) / 2; vol(.14, m) < V ? lo = m : hi = m; } return lo; };
  const yb = findTop(total * level); const inset = .93;
  if (level > 0.01) { const P = [new THREE.Vector2(0, .13)]; for (let i = 0; i <= 40; i++) { const y = .13 + (yb - .13) * i / 40; P.push(new THREE.Vector2(prof(y) * inset, y)); }
    const mound = Math.min(.55, prof(yb) * .35); P.push(new THREE.Vector2(prof(yb) * inset * .55, yb + mound * .55)); P.push(new THREE.Vector2(0, yb + mound));
    g.add(Object.assign(new THREE.Mesh(new THREE.LatheGeometry(P, 64), sandM), { renderOrder: 2 })); }
  const topV = total * (1 - level);
  if (topV > .01) { let lo = NY + .05, hi = HT - .2; for (let k = 0; k < 40; k++) { const m = (lo + hi) / 2; vol(NY + .05, m) < topV ? lo = m : hi = m; }
    const yt = lo, P = [new THREE.Vector2(0, NY + .02)]; for (let i = 0; i <= 40; i++) { const y = NY + .02 + (yt - NY - .02) * i / 40; P.push(new THREE.Vector2(prof(y) * inset, y)); }
    const dip = Math.min(.6, (yt - NY) * .4); P.push(new THREE.Vector2(prof(yt) * inset * .5, yt - dip * .35)); P.push(new THREE.Vector2(.05, yt - dip));
    g.add(Object.assign(new THREE.Mesh(new THREE.LatheGeometry(P, 64), sandM), { renderOrder: 2 }));
    if (level > .01) { const th = new THREE.Mesh(new THREE.CylinderGeometry(.035, .03, NY - yb, 8), sandM); th.position.y = (NY + yb) / 2; g.add(th); } }
  // frame
  const plateM = std({ map: woodTex(st.plate, { seed: seed + 9, rep: [1, 1], dark: st.grain }), roughness: st.plateRough, transparent: !!ghost, opacity: ghost ? .2 : 1 });
  const postM = std({ color: st.post, metalness: st.postMetal, roughness: st.postRough, transparent: !!ghost, opacity: ghost ? .2 : 1 });
  for (const y of [-.2, HT + .2]) {
    const plate = new THREE.Mesh(new RoundedBoxGeometry(6.0, .42, 6.0, 4, .12), plateM); plate.position.y = y;
    if (style !== 'ash2025') { plate.geometry = new THREE.CylinderGeometry(2.95, 3.05, .42, 96); }
    g.add(plate);
    if (st.ring) for (const dy of [-.2, .2]) { const ring = new THREE.Mesh(new THREE.TorusGeometry(3.0, .045, 12, 96), postM); ring.rotation.x = Math.PI / 2; ring.position.y = y + dy; g.add(ring); }
  }
  const postPts = []; for (let i = 0; i <= 60; i++) { const y = HT * i / 60, t = y / HT;
    const turned = style === 'ash2025' ? .1 : .11 + .05 * Math.pow(Math.sin(t * Math.PI * 6), 2) + .04 * Math.cos(t * Math.PI * 2);
    postPts.push(new THREE.Vector2(turned, y)); }
  const ang = posts === 4 ? [Math.PI / 4, 3 * Math.PI / 4, 5 * Math.PI / 4, 7 * Math.PI / 4] : [Math.PI * .36, Math.PI, -Math.PI * .36];
  for (const a of ang) { const post = new THREE.Mesh(new THREE.LatheGeometry(postPts, 20), postM); const rr = style === 'ash2025' ? 2.62 * 1.08 : 2.68;
    post.position.set(Math.sin(a) * rr, 0, Math.cos(a) * rr); g.add(post); }
  g.traverse(o => { if (o.isMesh) { o.castShadow = !ghost && o !== glass; o.receiveShadow = true; } });
  g.userData = { HT, NY, topY: HT + .41, baseY: -.41 };
  return g;
}
// place an hourglass so its base sits on y=floorY and the whole glass is `height` tall
export function placeGlass(g, height, x, floorY, z, ry = 0) { const s = height / (HT + .82); g.scale.setScalar(s); g.position.set(x, floorY + .41 * s, z); g.rotation.y = ry; return g; }

// ── paper: tags, cards, stubs, signs ────────────────────────────────────────────────────────────────────────
// lines: [{t, size, weight, font, color, gap}] laid out top-down in px on a canvas of wpx×hpx; returns a texture.
export function paperTex(wpx, hpx, lines, { bg = '#f6f0e2', ink = '#1d2430', pad = 36, fiber = 1, seed = 6, hole = false, border = null, align = 'left', valign = 'top', rule = null } = {}) {
  const r = rng(seed);
  return tex(wpx, hpx, (c, w, h) => {
    c.fillStyle = bg; c.fillRect(0, 0, w, h);
    if (fiber) for (let i = 0; i < w * h / 90; i++) { const v = (r() - .5) * 26; c.fillStyle = v > 0 ? `rgba(255,255,255,${v / 255})` : `rgba(90,70,40,${-v / 255})`; c.fillRect(r() * w, r() * h, 1 + r() * 3, 1); }
    if (border) { c.strokeStyle = border; c.lineWidth = 4; c.strokeRect(12, 12, w - 24, h - 24); }
    let tot = 0; for (const L of lines) tot += (L.size * (L.lh || 1.18)) + (L.gap || 0);
    let y = valign === 'middle' ? (h - tot) / 2 : pad;
    for (const L of lines) {
      y += L.gap || 0;
      c.font = `${L.weight || 600} ${L.size}px ${L.font || 'Inter'}`; c.fillStyle = L.color || ink; c.textBaseline = 'top';
      const al = L.align || align; c.textAlign = al; const x = al === 'center' ? w / 2 : al === 'right' ? w - pad : pad + (L.indent || 0);
      if (L.ls) c.letterSpacing = L.ls + 'px'; else c.letterSpacing = '0px';
      c.fillText(L.t, x, y);
      if (L.under) { const m = c.measureText(L.t); c.fillStyle = L.under; c.fillRect(al === 'center' ? x - m.width / 2 : x, y + L.size * 1.02, m.width, 4); }
      y += L.size * (L.lh || 1.18);
      if (rule && L.rule) { c.fillStyle = rule; c.fillRect(pad, y + 4, w - 2 * pad, 2); y += 12; }
    }
    if (hole) { c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.arc(hole[0], hole[1], 15, 0, 7); c.fill(); c.strokeStyle = '#c9b27a'; c.lineWidth = 7; c.beginPath(); c.arc(hole[0], hole[1], 19, 0, 7); c.stroke(); }
  });
}
// a slightly curved paper card mesh (width w world units, aspect from the texture size)
export function paper(map, w, h, { curl = .02, rough = .9, back = '#efe7d4', seg = 16 } = {}) {
  const geo = new THREE.PlaneGeometry(w, h, seg, 2); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i) / (w / 2); p.setZ(i, curl * w * (1 - x * x) * .5); }
  geo.computeVertexNormals();
  const front = std({ map, roughness: rough, side: THREE.FrontSide }), bk = std({ color: back, roughness: rough, side: THREE.BackSide });
  const g = new THREE.Group(); const a = new THREE.Mesh(geo, front), b = new THREE.Mesh(geo, bk); a.castShadow = b.castShadow = true; a.receiveShadow = true; g.add(a, b); return g;
}
export function string(points, color = '#b9a27a', r = .012) {
  const c = new THREE.CatmullRomCurve3(points.map(p => new THREE.Vector3(...p)));
  const m = new THREE.Mesh(new THREE.TubeGeometry(c, 40, r, 6), std({ color, roughness: .9 })); m.castShadow = true; return m;
}

// ── people: Open Peeps SVG → lit cut-out with a real cast shadow and a contact pad ───────────────────────────
export async function peep(name, height, { flip = false, tint = null, px = 1600, rough = .88 } = {}) {
  const img = new Image(); img.src = `cast/${name}.svg`; await img.decode();
  const ar = img.naturalWidth / img.naturalHeight, ch = px, cw = Math.round(px * ar);
  const cv = document.createElement('canvas'); cv.width = cw; cv.height = ch; const c = cv.getContext('2d');
  if (flip) { c.translate(cw, 0); c.scale(-1, 1); }
  c.drawImage(img, 0, 0, cw, ch);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const w = height * ar, geo = new THREE.PlaneGeometry(w, height); geo.translate(0, height / 2, 0);
  const m = new THREE.Mesh(geo, std({ map: t, alphaTest: .5, side: THREE.DoubleSide, roughness: rough, color: tint || '#ffffff' }));
  m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: t, alphaTest: .5 });
  m.castShadow = true; m.receiveShadow = false;
  const g = new THREE.Group(); g.add(m); g.userData = { w, h: height, canvas: cv }; return g;
}

// ── overlay: evidence badges, source credit, caption page, on-screen figures and labels (HTML over WebGL) ─────
const KC = { M: '#1f7a78', MD: '#7b5ea7', E: '#3d6fa8', IL: '#8a6a4a', C: '#5f6b7a', D: '#2f5f8a', I: '#b0573c', R: '#4b7f52' };
const KT = { M: 'Data', MD: 'Model', E: 'Estimate', IL: 'Illustration', C: 'Concept · not to scale', D: 'Document', I: 'Inferred · not measured', R: 'Research review · GAO' };
let CAPS = null;
export async function overlay(id, { badges = [], credit = '', dark = false, html = '' } = {}) {
  CAPS = CAPS || await (await fetch('caps.json')).json();
  const cp = CAPS[id];
  const cap = cp ? `<div class="ecap"><div class="box"><span class="txt">${cp.words.map((w, i) =>
    `<span class="w" style="color:${i === cp.active ? '#f2c66d' : i < cp.active ? '#F8FAFC' : '#F8FAFC99'};${i === cp.active ? 'text-shadow:0 0 20px #f2c66d66, 0 2px 4px rgba(0,0,0,0.5)' : ''}">${w}</span>`).join(' ')}</span></div></div>` : '';
  const bd = badges.length ? `<div class="badges">${badges.map(k => `<div class="bdg${dark ? ' dark' : ''}"><i style="background:${KC[k]}"></i>${KT[k]}</div>`).join('')}</div>` : '';
  const cr = credit ? `<div class="credit${dark ? ' dark' : ''}">${credit}</div>` : '';
  document.getElementById('ov').innerHTML = html + bd + cr + cap;
}
export async function done(S, id, ov, post = {}) { render(S, post); await overlay(id, ov); window.__done = true; }

// ── light helpers ──────────────────────────────────────────────────────────────────────────────────────────
// sun (directional) through a window: an invisible shadow-only wall with pane holes, placed up-sun of `aim`
export function windowSun(scene, { dir, color = '#ffffff', intensity = 4, aim = [0, 0, 0], dist = 10, cols = 3, rows = 2, pw = 1.2, ph = 1.4, bar = .1, span = 24, map = 4096 }) {
  const SUN = new THREE.Vector3(...dir).normalize();
  const shp = new THREE.Shape(); shp.moveTo(-40, -40); shp.lineTo(40, -40); shp.lineTo(40, 40); shp.lineTo(-40, 40); shp.lineTo(-40, -40);
  const x00 = -(cols * pw + (cols - 1) * bar) / 2, y00 = -(rows * ph + (rows - 1) * bar) / 2;
  for (let a = 0; a < cols; a++) for (let b = 0; b < rows; b++) { const x0 = x00 + a * (pw + bar), y0 = y00 + b * (ph + bar);
    const h = new THREE.Path(); h.moveTo(x0, y0); h.lineTo(x0 + pw, y0); h.lineTo(x0 + pw, y0 + ph); h.lineTo(x0, y0 + ph); h.lineTo(x0, y0); shp.holes.push(h); }
  const ww = new THREE.Mesh(new THREE.ShapeGeometry(shp), new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, colorWrite: false, depthWrite: false }));
  const C = new THREE.Vector3(...aim).addScaledVector(SUN, -dist); ww.position.copy(C); ww.lookAt(C.clone().add(SUN)); ww.castShadow = true; scene.add(ww);
  const L = new THREE.DirectionalLight(color, intensity); L.position.copy(SUN.clone().multiplyScalar(-40).add(new THREE.Vector3(...aim))); L.target.position.set(...aim);
  L.castShadow = true; L.shadow.mapSize.set(map, map); Object.assign(L.shadow.camera, { left: -span, right: span, top: span, bottom: -span, near: 1, far: 90 });
  L.shadow.bias = -.0003; L.shadow.normalBias = .02; scene.add(L, L.target); return L;
}
export function sunLight(scene, { dir, color = '#fff', intensity = 3, aim = [0, 0, 0], span = 20, map = 4096, bias = -.0004 }) {
  const SUN = new THREE.Vector3(...dir).normalize(); const L = new THREE.DirectionalLight(color, intensity);
  L.position.copy(SUN.clone().multiplyScalar(-50).add(new THREE.Vector3(...aim))); L.target.position.set(...aim); L.castShadow = true;
  L.shadow.mapSize.set(map, map); Object.assign(L.shadow.camera, { left: -span, right: span, top: span, bottom: -span, near: 1, far: 120 });
  L.shadow.bias = bias; L.shadow.normalBias = .03; scene.add(L, L.target); return L;
}
export function grad(stops) { return tex(16, 512, (c, w, h) => { const g = c.createLinearGradient(0, 0, 0, h); for (const [o, col] of stops) g.addColorStop(o, col); c.fillStyle = g; c.fillRect(0, 0, w, h); }); }
