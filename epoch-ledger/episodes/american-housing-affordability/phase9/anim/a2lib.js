// Episode 006 Act 2: shared helpers for the Act 2 worlds (relief, hall, walk, field) and the archival inserts.
// Imports the Phase 7 runtime and the Phase 6B library read-only. Figures come from the research files at run time.
import { THREE, world, postChain, clamp, sm, lerp, V } from '../../phase7/anim/rt.js';
import { FontLoader } from 'three/addons/loaders/FontLoader.js';
import { TextGeometry } from 'three/addons/geometries/TextGeometry.js';
import { rng } from '../../phase6b/keyframes/lib.js';
export { THREE, rng };

export const DATA = '../../research/data/derived/';
export async function csv(name) {
  const t = await (await fetch(DATA + name)).text(); const [h, ...rows] = t.trim().split('\n'); const k = h.split(',');
  return rows.map(r => { const v = r.split(','); const o = {}; k.forEach((kk, i) => o[kk] = v[i] === '' || isNaN(+v[i]) ? v[i] : +v[i]); return o; });
}

// ── dimensional type: Fraunces 800 outlines (fonts/mkfont.py) as cast, bronze or stamped solids ───────────────────────
let FONT = null;
export async function font() { if (!FONT) FONT = new FontLoader().parse(await (await fetch('./fonts/fraunces800.typeface.json')).json()); return FONT; }
// size = cap height in metres (approximately); align left|center|right; the baseline sits at y = 0, front face at z = depth
export function textGeo(str, { size = .2, depth = .03, bevel = .004, curve = 8, align = 'left', track = 0 } = {}) {
  const s = size / .7;   // Fraunces cap height ≈ 0.7 em
  const g = new TextGeometry(str, { font: FONT, size: s, depth, curveSegments: curve, bevelEnabled: bevel > 0, bevelThickness: bevel, bevelSize: bevel * .7, bevelSegments: 3 });
  g.computeBoundingBox(); const b = g.boundingBox;
  g.translate(align === 'center' ? -(b.max.x + b.min.x) / 2 : align === 'right' ? -b.max.x : -b.min.x, 0, 0);
  g.computeBoundingBox(); g.computeVertexNormals(); return g;
}

// ── canvas textures ─────────────────────────────────────────────────────────────────────────────────────────────────
export function ctex(w, h, fn, { srgb = true, rep = null, aniso = 8, mip = true } = {}) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); fn(x, w, h, c);
  const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = aniso;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); }
  if (!mip) { t.generateMipmaps = false; t.minFilter = THREE.LinearFilter; }
  return t;
}
// speckle noise, for roughness / bump variation
export function speckle(x, w, h, { n = 20000, amp = 18, size = 2, seed = 5, base = null } = {}) {
  const r = rng(seed); if (base) { x.fillStyle = base; x.fillRect(0, 0, w, h); }
  for (let i = 0; i < n; i++) { const v = (r() - .5) * 2 * amp; x.fillStyle = v > 0 ? `rgba(255,255,255,${v / 255})` : `rgba(0,0,0,${-v / 255})`; x.fillRect(r() * w, r() * h, size * (.5 + r()), size * (.5 + r())); }
}
// a smooth large-scale mottling (cloudy variation) drawn as soft blobs
export function mottle(x, w, h, { n = 260, amp = .06, seed = 7, light = '255,255,255', dark = '0,0,0', rmin = .04, rmax = .18 } = {}) {
  const r = rng(seed);
  for (let i = 0; i < n; i++) { const cx = r() * w, cy = r() * h, rr = (rmin + r() * (rmax - rmin)) * Math.max(w, h), a = r() * amp, col = r() > .5 ? light : dark;
    const g = x.createRadialGradient(cx, cy, 0, cx, cy, rr); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(1, `rgba(${col},0)`); x.fillStyle = g; x.fillRect(cx - rr, cy - rr, rr * 2, rr * 2); }
}

// ── materials ───────────────────────────────────────────────────────────────────────────────────────────────────────
export function concreteTex({ w = 1024, h = 1024, base = '#8d8a84', boards = 0, seed = 3, ties = false, rep = null, wet = 0, lineK = 1 } = {}) {
  const draw = (x, W, H, bump) => {
    x.fillStyle = bump ? '#808080' : base; x.fillRect(0, 0, W, H);
    mottle(x, W, H, { n: 180, amp: bump ? .05 : .09, seed, rmin: .03, rmax: .14 });
    if (boards) { const r = rng(seed + 1), bh = H / boards;
      for (let i = 0; i < boards; i++) { const y = i * bh;
        for (let k = 0; k < 40; k++) { x.strokeStyle = `rgba(${r() > .5 ? '255,255,255' : '0,0,0'},${((bump ? .05 : .035) + r() * .05) * lineK})`; x.lineWidth = 1 + r() * 2;
          const yy = y + r() * bh; x.beginPath(); x.moveTo(0, yy); for (let xx = 0; xx <= W; xx += 32) x.lineTo(xx, yy + Math.sin(xx / 90 + k) * 2); x.stroke(); }
        x.fillStyle = bump ? `rgba(0,0,0,${.55 * lineK})` : `rgba(30,28,26,${.28 * lineK})`; x.fillRect(0, y, W, 2.5); x.fillStyle = bump ? `rgba(255,255,255,${.25 * lineK})` : `rgba(255,255,255,${.08 * lineK})`; x.fillRect(0, y + 2.5, W, 1.5); } }
    if (ties) { const r = rng(seed + 9); for (let i = 1; i < 4; i++) for (let j = 1; j < 3; j++) { const cx = W * i / 4 + (r() - .5) * 6, cy = H * j / 3 + (r() - .5) * 6;
      x.fillStyle = bump ? '#202020' : 'rgba(40,38,36,.75)'; x.beginPath(); x.arc(cx, cy, W * .007, 0, 7); x.fill(); } }
    speckle(x, W, H, { n: W * H / 40, amp: bump ? 40 : 16, size: 1.6, seed: seed + 2 });
  };
  return { map: ctex(w, h, (x, W, H) => draw(x, W, H, false), { rep }), bump: ctex(w, h, (x, W, H) => draw(x, W, H, true), { srgb: false, rep }) };
}
export const bronze = (o = {}) => new THREE.MeshStandardMaterial({ color: '#8f6a3a', metalness: 1, roughness: .34, ...o });
export const steel = (o = {}) => new THREE.MeshStandardMaterial({ color: '#3a3d42', metalness: .9, roughness: .36, ...o });

// ── geometry helpers ────────────────────────────────────────────────────────────────────────────────────────────────
export function mesh(geo, mat, x = 0, y = 0, z = 0, parent, shadow = true) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = m.receiveShadow = shadow; if (parent) parent.add(m); return m; }
export const box = (w, h, d, mat, x, y, z, p) => mesh(new THREE.BoxGeometry(w, h, d), mat, x, y, z, p);
// a sky dome with a vertical gradient (stops: [offset 0 = zenith .. 1 = below horizon, colour])
export function skyDome(scene, stops, r = 180) {
  const t = ctex(16, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); for (const [o, c] of stops) g.addColorStop(o, c); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  const m = new THREE.Mesh(new THREE.SphereGeometry(r, 48, 24), new THREE.MeshBasicMaterial({ map: t, side: THREE.BackSide, fog: false, depthWrite: false }));
  m.userData.noAO = true; m.renderOrder = -10; scene.add(m); return m;
}

// ── overlay helpers (1920×1080 css px; the page scales to 2560×1440) ─────────────────────────────────────────────────
// a card: html at (x, y) (left/top unless anchor says otherwise); a = opacity
export function card(html, x, y, { a = 1, dark = false, anchor = 'lt', pad = '14px 22px', size = 40, w = null, weight = 600 } = {}) {
  if (a <= .001) return '';
  const tx = anchor[0] === 'c' ? '-50%' : anchor[0] === 'r' ? '-100%' : '0', ty = anchor[1] === 'c' ? '-50%' : anchor[1] === 'b' ? '-100%' : '0';
  const bg = dark ? 'rgba(16,20,30,.74)' : 'rgba(248,244,236,.86)', col = dark ? '#f2eee6' : '#1d2430';
  return `<div style="position:absolute;left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;transform:translate(${tx},${ty}) translateY(${(8 * (1 - a)).toFixed(1)}px);opacity:${a.toFixed(3)};` +
    `background:${bg};color:${col};font:${weight} ${size}px/1.18 Inter;padding:${pad};border-radius:12px;${w ? `width:${w}px;` : 'white-space:nowrap;'}` +
    `box-shadow:0 6px 26px rgba(0,0,0,${dark ? .35 : .16});${dark ? 'backdrop-filter:blur(10px);' : 'backdrop-filter:blur(14px);'}">${html}</div>`;
}
// type set directly on the scene, without a box: for skies, dark walls and other quiet backgrounds (a soft shadow keeps it legible)
export function lockup(html, x, y, { a = 1, anchor = 'lt', size = 40, weight = 600, col = '#f4f1ea', align = 'left', shadow = .6, w = null } = {}) {
  if (a <= .001) return '';
  const tx = anchor[0] === 'c' ? '-50%' : anchor[0] === 'r' ? '-100%' : '0', ty = anchor[1] === 'c' ? '-50%' : anchor[1] === 'b' ? '-100%' : '0';
  return `<div style="position:absolute;left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;transform:translate(${tx},${ty}) translateY(${(6 * (1 - a)).toFixed(1)}px);opacity:${a.toFixed(3)};` +
    `color:${col};font:${weight} ${size}px/1.18 Inter;text-align:${align};${w ? `width:${w}px;` : 'white-space:nowrap;'}` +
    `text-shadow:0 2px 3px rgba(0,0,0,${shadow}),0 0 22px rgba(0,0,0,${(shadow * .7).toFixed(2)})">${html}</div>`;
}
export const fig = (s, size = 64, col = 'inherit') => `<span style="font:800 ${size}px/1 Fraunces;color:${col};letter-spacing:-.01em">${s}</span>`;
export const small = (s, size = 30, op = .78) => `<span style="font:500 ${size}px/1.25 Inter;opacity:${op}">${s}</span>`;

// ── archival photograph world: the whole photograph on a plane; frame(t) chooses the crop (pixel rectangle) ──────────
// crop = {cx, cy, w} in source pixels (16:9 height implied)
export async function photoWorld(url, iw, ih, { grain = .03, vignette = .18 } = {}) {
  const w = await world({ fov: 30, exposure: 1, envIntensity: 0 });
  const t = await new THREE.TextureLoader().loadAsync(url); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const H0 = 10, W0 = H0 * iw / ih;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(W0, H0), new THREE.MeshBasicMaterial({ map: t, toneMapped: false }));
  w.scene.add(m); w.scene.background = new THREE.Color('#0b0b0c');
  postChain(w, { vignette, grain });
  w.crop = ({ cx, cy, w: cw }) => { const ch = cw * 9 / 16, x = (cx / iw - .5) * W0, y = (.5 - cy / ih) * H0, hh = ch / ih * H0, d = hh / 2 / Math.tan(15 * Math.PI / 180);
    return { p: V(x, y, d), l: V(x, y, 0), fov: 30, roll: 0 }; };
  return w;
}
export const lerpCrop = (a, b, k) => ({ cx: lerp(a.cx, b.cx, k), cy: lerp(a.cy, b.cy, k), w: lerp(a.w, b.w, k) });
// the archival label (top left) and credit (top right) used on every Act 2 photograph
export function photoLabel({ date, what, tag = null, by }, a = 1) {
  if (a <= .001) return '';
  return `<div style="position:absolute;left:72px;top:56px;opacity:${a.toFixed(3)};background:rgba(248,244,236,.90);color:#1d2430;border-radius:12px;padding:16px 24px 18px;max-width:820px;box-shadow:0 6px 26px rgba(0,0,0,.25)">` +
    `<div style="font:800 46px/1.05 Fraunces">${date}</div><div style="font:600 32px/1.3 Inter;margin-top:6px">${what}</div>` +
    (tag ? `<div style="display:inline-block;margin-top:10px;font:600 26px/1 Inter;color:#f8f4ec;background:#8a6a4a;border-radius:6px;padding:7px 12px">${tag}</div>` : '') +
    `<div style="font:500 24px/1.3 Inter;margin-top:10px;opacity:.72">${by}</div></div>`;
}
export { clamp, sm, lerp, V };
