// Episode 006 Phase 7 animated tests: runtime. One page = one test sequence. Every world is built once at setup; every
// frame is then a pure function of absolute narration time t (seconds), so any frame renders alone and chunks render in
// parallel (the Episode 005 director's-cut contract, kept). Worlds reuse the approved Phase 6B sets and materials
// (../../phase6b/keyframes, imported unchanged); this file adds the time layer: a persistent post chain per world,
// camera splines, animated sand, captions from the real Kokoro/Whisper word timings, and timed HTML overlays.
import { THREE, setup as stage6b, rng, tex, std, W, H } from '../../phase6b/keyframes/lib.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
export { THREE };

// ── time helpers ─────────────────────────────────────────────────────────────────────────────────────────────────
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const ease3 = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2; };
export const out3 = x => { x = clamp(x); return 1 - (1 - x) ** 3; };
export const in2 = x => { x = clamp(x); return x * x; };
export const ramp = (t, a, b) => clamp((t - a) / (b - a));
export const sm = (t, a, b) => ease((t - a) / (b - a));
export const lerp = (a, b, k) => a + (b - a) * k;
export const V = (x, y, z) => new THREE.Vector3(x, y, z);
// damped settle (no overshoot on financial content: critically damped)
export const settle = (t, a, d = .6) => { if (t <= a) return 0; const k = (t - a) / d * 5; return 1 - Math.exp(-k) * (1 + k); };

// word clock: K(key) = {s, e, w:[[start,end,word]]}; at(key, i) = start of word i of that sentence; find(key, word) = start
export const K = key => { const v = (window.TIMING || {})[key]; if (!v) throw new Error('no timing for ' + key); return v; };
export const ws = (key, i = 0) => K(key).w[Math.min(i, K(key).w.length - 1)][0];
export const we = (key, i) => { const w = K(key).w; return w[i == null ? w.length - 1 : Math.min(i, w.length - 1)][1]; };
export function wfind(key, word, nth = 0) { const w = K(key).w; const n = s => s.toLowerCase().replace(/[^a-z0-9%$.]/g, '').replace(/\.$/, '');
  let c = 0; for (const x of w) if (n(x[2]) === n(word) || n(x[2]).startsWith(n(word))) { if (c++ === nth) return x[0]; } throw new Error(`word "${word}" not in ${key}`); }
export function wfindEnd(key, word, nth = 0) { const w = K(key).w; const n = s => s.toLowerCase().replace(/[^a-z0-9%$.]/g, '').replace(/\.$/, '');
  let c = 0; for (const x of w) if (n(x[2]) === n(word) || n(x[2]).startsWith(n(word))) { if (c++ === nth) return x[1]; } throw new Error(`word "${word}" not in ${key}`); }

// camera path through keys [{t, p:[x,y,z], l:[x,y,z], fov}], centripetal Catmull-Rom; eased in at the first key and out
// at the last (o.in / o.out false = cut on motion). Inner keys never stop the camera.
export function camPath(keys, o = {}) {
  keys = keys.map(k => ({ ...k, p: Array.isArray(k.p) ? V(...k.p) : k.p, l: Array.isArray(k.l) ? V(...k.l) : k.l }));
  const n = keys.length;
  const sp = n > 2 ? new THREE.CatmullRomCurve3(keys.map(k => k.p), false, 'centripetal') : null;
  const sl = n > 2 ? new THREE.CatmullRomCurve3(keys.map(k => k.l), false, 'centripetal') : null;
  return t => { if (n === 1) return { p: keys[0].p.clone(), l: keys[0].l.clone(), fov: keys[0].fov ?? 30, roll: keys[0].roll || 0 };
    let i = 0; while (i < n - 2 && t > keys[i + 1].t) i++; const a = keys[i], b = keys[i + 1]; let k = clamp((t - a.t) / (b.t - a.t));
    const first = i === 0 && o.in !== false, last = i === n - 2 && o.out !== false;
    if (first && last) k = (1 - Math.cos(Math.PI * k)) / 2; else if (first) k = 1 - Math.cos(k * Math.PI / 2); else if (last) k = Math.sin(k * Math.PI / 2);
    const u = (i + k) / (n - 1);
    return { p: sp ? sp.getPoint(u) : a.p.clone().lerp(b.p, k), l: sl ? sl.getPoint(u) : a.l.clone().lerp(b.l, k),
      fov: lerp(a.fov ?? 30, b.fov ?? a.fov ?? 30, k), roll: lerp(a.roll || 0, b.roll || 0, k) }; };
}
// a tiny, seeded hand-held breathing on a locked camera (amplitude in world units); deterministic in t
export function breathe(t, amp = .01, seed = 1) { const f = [.13, .21, .08], ph = [seed, seed * 1.7, seed * 2.3];
  return V(Math.sin(t * f[0] * 6.283 + ph[0]) * amp, Math.sin(t * f[1] * 6.283 + ph[1]) * amp * .6, Math.sin(t * f[2] * 6.283 + ph[2]) * amp * .4); }

// ── worlds: one THREE.Scene + camera + persistent post chain each, sharing one renderer ───────────────────────────
let R0 = null;
export async function renderer(o = {}) { if (R0) return R0; R0 = await stage6b(o); return R0; }
// a new world that reuses the shared renderer; the 6B stage's room environment is rebuilt per world
export async function world(o = {}) {
  const S0 = await renderer(o);
  if (!S0.used) { S0.used = true; S0.camera.fov = o.fov || 30; S0.renderer.toneMappingExposure = o.exposure ?? .9; S0.scene.environmentIntensity = o.envIntensity ?? .32; return S0.scene.userData.w = wrapWorld(S0, S0.scene, S0.camera, o); }
  const scene = new THREE.Scene(); scene.environment = S0.scene.environment; scene.environmentIntensity = o.envIntensity ?? .32;
  const camera = new THREE.PerspectiveCamera(o.fov || 30, W / H, .1, 400);
  return wrapWorld(S0, scene, camera, o);
}
function wrapWorld(S0, scene, camera, o) { return { renderer: S0.renderer, scene, camera, exposure: o.exposure ?? .9, post: null, postOpts: null }; }

// the Phase 6B finishing chain, built once per world: MSAA half-float target, optional GTAO, bloom, depth of field,
// output, finishing pass (vignette, grain, split tone). Parameters that animate (focus, exposure, grade) are uniforms.
export function postChain(w, { bloom = 0, radius = .4, threshold = .95, ao = 0, aoRadius = .6, aoScale = 1, dof = null,
  vignette = .28, grain = .035, split = null } = {}) {
  const dpr = window.devicePixelRatio, R = w.renderer;
  const NP = new URLSearchParams(location.search).get('np') || ''; // debug: switch passes off (a = AO, b = bloom, d = DOF)
  if (NP.includes('a')) ao = 0; if (NP.includes('b')) bloom = 0; if (NP.includes('d')) dof = null;
  const rt = new THREE.WebGLRenderTarget(W * dpr, H * dpr, { type: THREE.HalfFloatType, samples: 4 });
  const comp = new EffectComposer(R, rt); comp.setPixelRatio(dpr); comp.setSize(W, H);
  comp.addPass(new RenderPass(w.scene, w.camera));
  let gtao = null;
  if (ao > 0) {
    gtao = new GTAOPass(w.scene, w.camera, W, H); gtao.blendIntensity = ao;
    gtao.updateGtaoMaterial({ radius: aoRadius, distanceExponent: 1.6, thickness: 1, scale: aoScale, samples: 12, distanceFallOff: 1 });
    gtao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 6, rings: 2, samples: 12 });
    const orig = gtao.render.bind(gtao);
    gtao.render = (...a) => { const hidden = []; w.scene.traverse(o => { if (o.visible && (o.userData.noAO || (o.material && o.material.transparent && !o.material.depthWrite))) hidden.push(o); });
      hidden.forEach(o => o.visible = false); orig(...a); hidden.forEach(o => o.visible = true); };
    comp.addPass(gtao);
  }
  // half-float scene buffers can hold an overflowed or NaN pixel (a specular spike); bloom would smear it into a full-frame
  // haze, so every value is made finite and capped before anything blurs it
  const clampP = new ShaderPass({ uniforms: { tDiffuse: { value: null }, cap: { value: 24 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform sampler2D tDiffuse; uniform float cap; varying vec2 vUv;
      void main(){ vec4 c = texture2D(tDiffuse, vUv); if (any(isnan(c)) || any(isinf(c))) c = vec4(0., 0., 0., 1.); gl_FragColor = vec4(min(c.rgb, vec3(cap)), c.a); }` });
  comp.addPass(clampP);
  let bl = null; if (bloom > 0) { bl = new UnrealBloomPass(new THREE.Vector2(W, H), bloom, radius, threshold); comp.addPass(bl); }
  let bk = null; if (dof) { bk = new BokehPass(w.scene, w.camera, { focus: dof.focus, aperture: dof.aperture || .0012, maxblur: dof.maxblur || .006 }); comp.addPass(bk); }
  comp.addPass(new OutputPass());
  const fin = new ShaderPass({ uniforms: { tDiffuse: { value: null }, vig: { value: vignette }, gr: { value: grain }, seed: { value: 0 }, fade: { value: 0 }, fadeCol: { value: new THREE.Color('#000') },
    sh: { value: new THREE.Color(split ? split[0] : '#808080') }, hi: { value: new THREE.Color(split ? split[1] : '#808080') }, sp: { value: split ? (split[2] || .06) : 0 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform sampler2D tDiffuse; uniform float vig, gr, sp, seed, fade; uniform vec3 sh, hi, fadeCol; varying vec2 vUv;
      float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
      void main(){ vec4 c = texture2D(tDiffuse, vUv); float l = dot(c.rgb, vec3(.299, .587, .114));
        c.rgb += sp * mix(sh - .5, hi - .5, smoothstep(.15, .85, l));
        vec2 d = vUv - .5; d.x *= 1.25; c.rgb *= 1. - vig * smoothstep(.35, .95, length(d) * 1.35);
        c.rgb += gr * (h(vUv * 1931.7 + seed) - .5); c.rgb = mix(c.rgb, fadeCol, fade); gl_FragColor = c; }` });
  comp.addPass(fin);
  w.post = { comp, gtao, bloom: bl, bokeh: bk, fin, clamp: clampP };
  return w.post;
}
// pose the camera, then render the world through its chain. grade = {sh, hi, sp, vig, fade, fadeCol}; dof = {focus, aperture, maxblur}
export function draw(w, cam, { dof, grade, exposure, frameNo = 0 } = {}) {
  const c = w.camera; c.position.copy(cam.p); c.fov = cam.fov; c.aspect = W / H; c.up.set(0, 1, 0); c.lookAt(cam.l); if (cam.roll) c.rotateZ(cam.roll);
  c.updateProjectionMatrix(); c.updateMatrixWorld();
  w.renderer.toneMappingExposure = exposure ?? w.exposure;
  const P = w.post; if (!P) throw new Error('postChain() not built for this world');
  if (P.bokeh && dof) { const u = P.bokeh.uniforms; if (dof.focus != null) u.focus.value = dof.focus; if (dof.aperture != null) u.aperture.value = dof.aperture; if (dof.maxblur != null) u.maxblur.value = dof.maxblur; }
  const U = P.fin.uniforms; U.seed.value = (frameNo % 97) * .37;
  if (grade) { if (grade.sh) U.sh.value.set(grade.sh); if (grade.hi) U.hi.value.set(grade.hi); if (grade.sp != null) U.sp.value = grade.sp; if (grade.vig != null) U.vig.value = grade.vig;
    U.fade.value = grade.fade || 0; if (grade.fadeCol) U.fadeCol.value.set(grade.fadeCol); } else U.fade.value = 0;
  P.comp.render();
}

// ── animated hourglass sand (same profile and volume law as lib.js hourglass(), so levels match the key frames) ──────
const HT = 8.6, NY = 4.3, RR = 2.45, NECK = .17;
const prof = (y) => { const t = Math.abs(NY - y) / (NY - .12); return NECK + (RR - NECK) * Math.pow(Math.max(0, Math.sin(Math.PI * Math.min(t, 1) * .6)), .42); };
const vol = (a, b) => { let v = 0; const n = 160; for (let i = 0; i < n; i++) { const y = a + (b - a) * (i + .5) / n; v += prof(y) ** 2; } return v * (b - a) / n; };
const TOTAL = vol(.14, NY - .25) * .78;
const findTop = (Vv) => { let lo = .14, hi = NY - .1; for (let k = 0; k < 34; k++) { const m = (lo + hi) / 2; vol(.14, m) < Vv ? lo = m : hi = m; } return lo; };
const findTopUpper = (Vv) => { let lo = NY + .05, hi = HT - .2; for (let k = 0; k < 34; k++) { const m = (lo + hi) / 2; vol(NY + .05, m) < Vv ? lo = m : hi = m; } return lo; };
// strip the static sand out of a lib.js hourglass group and give it setLevel(level, t): level = share of sand in the
// lower bulb (0..1), t drives the falling thread's grains (deterministic). Returns the group.
export function liveSand(g, { flowing = true, seed = 3 } = {}) {
  let sandM = null; const kill = [];
  g.children.forEach(o => { if (o.isMesh && o.material && o.material.bumpMap) { sandM = o.material; kill.push(o); } });
  kill.forEach(o => { g.remove(o); o.geometry.dispose(); });
  if (!sandM) throw new Error('liveSand: no sand found');
  const lower = new THREE.Mesh(new THREE.BufferGeometry(), sandM), upper = new THREE.Mesh(new THREE.BufferGeometry(), sandM);
  lower.renderOrder = upper.renderOrder = 2; lower.castShadow = upper.castShadow = true; g.add(lower, upper);
  const thread = new THREE.Mesh(new THREE.CylinderGeometry(.03, .026, 1, 8, 1, true), sandM); thread.renderOrder = 2; g.add(thread);
  // falling grains: 40 small spheres on the thread, positions from t
  const gm = new THREE.InstancedMesh(new THREE.SphereGeometry(.035, 6, 4), sandM, 40); gm.renderOrder = 2; g.add(gm);
  const r = rng(seed), ph = Array.from({ length: 40 }, () => [r(), (r() - .5) * .05, (r() - .5) * .05]);
  const M = new THREE.Matrix4();
  let lastKey = '';
  g.userData.setLevel = (level, t = 0) => {
    level = clamp(level, 0, 1); const key = level.toFixed(4);
    const yb = findTop(TOTAL * level), inset = .93;
    if (key !== lastKey) { lastKey = key;
      lower.geometry.dispose(); upper.geometry.dispose();
      if (level > .005) { const P = [new THREE.Vector2(0, .13)]; for (let i = 0; i <= 40; i++) { const y = .13 + (yb - .13) * i / 40; P.push(new THREE.Vector2(prof(y) * inset, y)); }
        const mound = Math.min(.55, prof(yb) * .35) * clamp(level * 6); P.push(new THREE.Vector2(prof(yb) * inset * .55, yb + mound * .55)); P.push(new THREE.Vector2(0, yb + mound));
        lower.geometry = new THREE.LatheGeometry(P, 64); lower.visible = true; } else { lower.geometry = new THREE.BufferGeometry(); lower.visible = false; }
      const topV = TOTAL * (1 - level);
      if (topV > .01) { const yt = findTopUpper(topV), P = [new THREE.Vector2(0, NY + .02)]; for (let i = 0; i <= 40; i++) { const y = NY + .02 + (yt - NY - .02) * i / 40; P.push(new THREE.Vector2(prof(y) * inset, y)); }
        const dip = Math.min(.6, (yt - NY) * .4); P.push(new THREE.Vector2(prof(yt) * inset * .5, yt - dip * .35)); P.push(new THREE.Vector2(.05, yt - dip));
        upper.geometry = new THREE.LatheGeometry(P, 64); upper.visible = true; } else { upper.geometry = new THREE.BufferGeometry(); upper.visible = false; }
    }
    const on = flowing && level > .005 && level < .995, top = NY, bot = yb + (level > .005 ? Math.min(.55, prof(yb) * .35) * clamp(level * 6) : .13);
    thread.visible = on; gm.visible = on;
    if (on) { const len = Math.max(.01, top - bot); thread.scale.set(1, len, 1); thread.position.y = (top + bot) / 2;
      for (let i = 0; i < 40; i++) { const u = ((ph[i][0] + t * 1.9) % 1 + 1) % 1, y = top - u * len; M.makeTranslation(ph[i][1] * (1 + u), y, ph[i][2] * (1 + u)); gm.setMatrixAt(i, M); }
      gm.instanceMatrix.needsUpdate = true; }
  };
  g.userData.setLevel(.5, 0);
  return g;
}

// ── captions: kit/captions.py look, timing from the film's own caption pages (artifacts/caption_phrases.json) ─────────
const ecapSpring = t => { const k = 120, c = 18, w0 = Math.sqrt(k), z = c / (2 * w0), wd = w0 * Math.sqrt(1 - z * z); return t <= 0 ? 0 : 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t)); };
export function captions(t) { const host = document.getElementById('cap'); const CP = window.CAPS || [];
  const pg = CP.find(p => t >= p.s && t < p.s + p.d);
  if (!pg || window.NOCAP) { host.innerHTML = ''; host.dataset.id = ''; return; }
  if (host.dataset.id !== String(pg.i)) { host.dataset.id = pg.i; host.innerHTML = `<div class="box"><span class="txt">${pg.w.map(w => `<span class="w">${w[2]}</span>`).join(' ')}</span></div>`; }
  const lt = t - pg.s, e = ecapSpring(lt), ms = t * 1000, box = host.firstChild;
  box.style.opacity = e; box.style.transform = `translateY(${20 * (1 - e)}px)`;
  box.querySelectorAll('.w').forEach((s, i) => { const w = pg.w[i], act = w[0] <= ms && w[1] > ms, past = w[1] <= ms;
    s.style.color = act ? '#f2c66d' : past ? '#F8FAFC' : '#F8FAFC99'; s.style.textShadow = act ? '0 0 20px #f2c66d66, 0 2px 4px rgba(0,0,0,0.5)' : '0 2px 4px rgba(0,0,0,0.5)'; }); }

// ── overlay helpers: evidence badges and credits (6B codes and look), timed fades ─────────────────────────────────────
const KC = { M: '#1f7a78', MD: '#7b5ea7', E: '#3d6fa8', IL: '#8a6a4a', C: '#5f6b7a', D: '#2f5f8a', I: '#b0573c', R: '#4b7f52' };
const KT = { M: 'Data', MD: 'Model', E: 'Estimate', IL: 'Illustration', C: 'Concept · not to scale', D: 'Document', I: 'Inferred · not measured', R: 'Research review · GAO' };
// fade-in over .45 s with a 10 px rise, out over .35 s
export const vis = (t, t0, t1) => (t0 == null ? 1 : sm(t, t0, t0 + .45)) * (t1 == null ? 1 : 1 - sm(t, t1, t1 + .35));
export function badges(list, a = 1, dark = false) { if (a <= .001 || !list.length) return '';
  return `<div class="badges" style="opacity:${a.toFixed(3)}">${list.map(k => `<div class="bdg${dark ? ' dark' : ''}"><i style="background:${KC[k]}"></i>${KT[k]}</div>`).join('')}</div>`; }
export function credit(text, a = 1, dark = false) { return a > .001 ? `<div class="credit${dark ? ' dark' : ''}" style="opacity:${a.toFixed(3)}">${text}</div>` : ''; }
// project a world point to overlay px (1920×1080 css)
export function proj(w, p) { const v = (Array.isArray(p) ? V(...p) : p.clone()).project(w.camera); return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H, z: v.z }; }

// ── the page contract ─────────────────────────────────────────────────────────────────────────────────────────────
// a test module default-exports async build() → { shots: [{t0, t1, world, frame(t, f) → {cam, dof, grade, exposure}, ov(t) → html}], fade?(t) }
let PLAN = null, LAST = null;
window.setupTest = async (mod) => { PLAN = await mod.default(); window.__ready = true; };
window.frame = async (t) => {
  const f = Math.round(t * 30); const sh = PLAN.shots.find(s => t >= s.t0 - 1e-6 && t < s.t1 - 1e-6) || PLAN.shots[PLAN.shots.length - 1];
  const r = sh.frame(t, f) || {};
  if (sh.world) { // shadow maps are re-rendered only when the shot says casters or lights moved (r.shadow), or on a shot change
    const R = sh.world.renderer; R.shadowMap.autoUpdate = false;
    if (r.shadow !== false || LAST !== sh) R.shadowMap.needsUpdate = true; LAST = sh;
    draw(sh.world, r.cam, { ...r, frameNo: f }); }
  document.getElementById('ov').innerHTML = sh.ov ? sh.ov(t) : '';
  captions(t);
  document.getElementById('fade').style.opacity = PLAN.fade ? PLAN.fade(t) : 0;
  await new Promise(res => requestAnimationFrame(() => res()));
  return sh.id || '';
};
