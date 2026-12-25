// Episode 006 Phase 6B hero key frames (refined from Phase 6A): shared scene library (three.js r186 from .runtime, served over local HTTP).
// Original implementation. All geometry and textures are procedural; people are Open Peeps (CC0) composed by
// kit/peeps.py (cast.py) and placed as lit, shadow-casting cut-outs inside the 3D set.
import { THREE, stage, tex, rng, colonialHouse, RoundedBoxGeometry } from '../../packaging/v4/common.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { BokehPass } from 'three/addons/postprocessing/BokehPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
export { THREE, tex, rng, colonialHouse, RoundedBoxGeometry };
export const W = 1920, H = 1080;

export async function setup(o = {}) {
  await Promise.all(['700 40px Inter', '600 40px Inter', '500 40px Inter', '800 40px Fraunces', '600 40px Fraunces']
    .map(f => document.fonts.load(f)));
  const S = stage(o);
  S.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  return S;
}

// Phase 6B render chain: 4x MSAA target, optional ground-truth ambient occlusion (GTAO, people excluded from the
// occlusion depth so their cut-out rectangles never darken the set), bloom, optional depth of field, then a finishing
// pass (soft vignette, gentle warm/cool split and fine grain) so surfaces stop reading as clean plastic.
export function render(S, { bloom = 0, radius = .4, threshold = .95, ao = 0, aoRadius = .6, aoScale = 1, dof = null,
  vignette = .28, grain = .035, split = null } = {}) {
  const dpr = window.devicePixelRatio;
  const rt = new THREE.WebGLRenderTarget(W * dpr, H * dpr, { type: THREE.HalfFloatType, samples: 4 });
  const comp = new EffectComposer(S.renderer, rt);
  comp.setPixelRatio(dpr); comp.setSize(W, H);
  comp.addPass(new RenderPass(S.scene, S.camera));
  if (ao > 0) {
    const p = new GTAOPass(S.scene, S.camera, W, H); p.blendIntensity = ao;
    p.updateGtaoMaterial({ radius: aoRadius, distanceExponent: 1.6, thickness: 1, scale: aoScale, samples: 16, distanceFallOff: 1 });
    p.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 6, rings: 2, samples: 16 });
    const hidden = []; S.scene.traverse(o => { if (o.userData.noAO || (o.material && o.material.transparent && !o.material.depthWrite)) hidden.push(o); });
    const orig = p.render.bind(p);
    p.render = (...a) => { const vis = hidden.map(o => o.visible); hidden.forEach(o => o.visible = false); orig(...a); hidden.forEach((o, i) => o.visible = vis[i]); };
    comp.addPass(p);
  }
  if (bloom > 0) comp.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), bloom, radius, threshold));
  if (dof) comp.addPass(new BokehPass(S.scene, S.camera, { focus: dof.focus, aperture: dof.aperture || .0012, maxblur: dof.maxblur || .006 }));
  comp.addPass(new OutputPass());
  comp.addPass(new ShaderPass({ uniforms: { tDiffuse: { value: null }, vig: { value: vignette }, gr: { value: grain },
    sh: { value: new THREE.Color(split ? split[0] : '#808080') }, hi: { value: new THREE.Color(split ? split[1] : '#808080') }, sp: { value: split ? (split[2] || .06) : 0 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform sampler2D tDiffuse; uniform float vig, gr, sp; uniform vec3 sh, hi; varying vec2 vUv;
      float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
      void main(){ vec4 c = texture2D(tDiffuse, vUv); float l = dot(c.rgb, vec3(.299, .587, .114));
        c.rgb += sp * mix(sh - .5, hi - .5, smoothstep(.15, .85, l));
        vec2 d = vUv - .5; d.x *= 1.25; c.rgb *= 1. - vig * smoothstep(.35, .95, length(d) * 1.35);
        c.rgb += gr * (h(vUv * 1931.7) - .5); gl_FragColor = c; }` }));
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
  // 6B glass: thick borosilicate (inner wall + outer wall), a faint warm attenuation, clearcoat highlights
  const glassM = phys({ color: '#ffffff', roughness: .012, transmission: ghost ? 0 : 1, thickness: .35, ior: 1.47, clearcoat: 1, clearcoatRoughness: .04,
    attenuationColor: '#efe9dc', attenuationDistance: 22, specularIntensity: 1, envMapIntensity: 2.2, side: THREE.DoubleSide, transparent: true, opacity: ghost ? .2 : 1, depthWrite: !ghost });
  const glass = new THREE.Mesh(new THREE.LatheGeometry(pts, 128), glassM); glass.renderOrder = 3; g.add(glass);
  if (!ghost) { // inner wall and a faint rim so the glass edge reads against bright walls
    const inner = new THREE.Mesh(new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(Math.max(.02, p.x * .955 - .02), p.y)), 128),
      phys({ color: '#ffffff', roughness: .02, transmission: 1, thickness: .05, ior: 1.47, side: THREE.BackSide, transparent: true, envMapIntensity: 1.4 }));
    inner.renderOrder = 3; g.add(inner);
    const rimM = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: .2, side: THREE.BackSide, depthWrite: false });
    const rim = new THREE.Mesh(new THREE.LatheGeometry(pts.map(p => new THREE.Vector2(p.x * 1.012, p.y)), 128), rimM); rim.renderOrder = 4; g.add(rim);
  }
  // sand: grain texture, two volumes from the same total (volume ∝ ∫πr² dy), plus the falling thread
  const grain = tex(512, 512, (c, w, h) => { c.fillStyle = sand; c.fillRect(0, 0, w, h); for (let i = 0; i < 52000; i++) { const v = (r() - .5) * 90;
    c.fillStyle = v > 0 ? `rgba(255,244,220,${v / 255})` : `rgba(70,36,6,${-v / 255})`; const s = 1 + r() * 2.2; c.fillRect(r() * w, r() * h, s, s); } }, [4, 4]);
  const sandM = std({ map: grain, bumpMap: grain, bumpScale: 2.2, roughness: .92, transparent: !!ghost, opacity: ghost ? .4 : 1, depthWrite: !ghost });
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
  g.traverse(o => { if (o.isMesh) { o.castShadow = !ghost && o !== glass; o.receiveShadow = !ghost; } });  // a ghost takes no shadow: acne stripes on thin transparent shells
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

// ── people: Open Peeps SVG → lit, grounded cut-out ───────────────────────────────────────────────────────────
// Phase 6B: the drawing is measured in the DOM like the production character layer (kit/peeps.js): foot = bottom
// centre of #BODY, head top from #HEAD. `height` is foot-to-head-top in world units (true scale) and the group origin
// is the foot point, so a peep placed at y = floor stands on it. The canvas is cropped to the figure, the kit's window
// light filter (form shadow, warm rim, ambient tint) is baked in, safety gear (hard hat, hi-vis vest) is drawn in the
// artist's line weight by the kit's own wear() routine, the feet get a baked ambient-occlusion fade and the group
// carries two contact pads (a tight dark core under the shoes and a wide soft falloff).
const NS = 'http://www.w3.org/2000/svg';
function lightFilter(L, lx, u) {
  return '<filter id="lt" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">' +
    '<feOffset in="SourceAlpha" dx="' + (-14 * lx * u) + '" dy="' + (4 * u) + '" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="b"/><feGaussianBlur in="b" stdDeviation="' + 3 * u + '" result="b2"/>' +
    '<feComposite in="b2" in2="SourceAlpha" operator="in" result="b3"/><feFlood flood-color="' + L.shade + '" flood-opacity="' + L.shadow + '"/><feComposite in2="b3" operator="in" result="sh"/>' +
    '<feOffset in="SourceAlpha" dx="' + (5 * lx * u) + '" dy="' + (8 * u) + '" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="c"/><feGaussianBlur in="c" stdDeviation="' + 2 * u + '" result="c2"/>' +
    '<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.2 2.4 0.4 0 -0.75" result="lum"/>' +
    '<feComposite in="c2" in2="lum" operator="in" result="c3"/><feFlood flood-color="#ffe6bd" flood-opacity="' + L.rim + '"/><feComposite in2="c3" operator="in" result="rim"/>' +
    '<feFlood flood-color="' + L.tint + '" flood-opacity="' + L.tintA + '"/><feComposite in2="SourceAlpha" operator="in" result="amb"/>' +
    '<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="amb"/><feMergeNode in="sh"/><feMergeNode in="rim"/></feMerge></filter>';
}
function wear(ts, BE, HE, m0, g) {
  const rootOf = el => m0.multiply(el.getCTM()), FE = ts.querySelector('#FACE'), inkW = g.ink || 12, INK = '#1e1b19';
  const mk = (parent, html) => { const n = document.createElementNS(NS, 'g'); n.innerHTML = html; parent.appendChild(n); return n; };
  if (g.hat) {
    const L = HE.getCTM().inverse().multiply(FE.getCTM()), fb = FE.getBBox(), hb = HE.getBBox();
    const a = new DOMPoint(fb.x, fb.y).matrixTransform(L), b = new DOMPoint(fb.x + fb.width, fb.y + fb.height).matrixTransform(L);
    const fw = b.x - a.x, cx = a.x + fw * (g.hat.cx != null ? g.hat.cx : .22), hw = Math.max(fw * 1.02, Math.min(hb.width * .49, fw * (g.hat.maxw || 1.32))) * (g.hat.scale || 1);
    const by = a.y - fw * (g.hat.lift != null ? g.hat.lift : .06), top = by - hw * (g.hat.tall || .98), f = g.hat.fill || '#f2c230';
    const dome = `M${cx - hw} ${by} C${cx - hw} ${top + .3 * (by - top)} ${cx - .6 * hw} ${top} ${cx} ${top} C${cx + .6 * hw} ${top} ${cx + hw} ${top + .3 * (by - top)} ${cx + hw} ${by} Z`;
    const brim = `M${cx - hw * 1.08} ${by - hw * .05} H${cx + hw * 1.42} Q${cx + hw * 1.5} ${by + hw * .06} ${cx + hw * 1.38} ${by + hw * .1} H${cx - hw * 1.08} Q${cx - hw * 1.16} ${by + hw * .02} ${cx - hw * 1.08} ${by - hw * .05} Z`;
    mk(HE, `<path d="${dome}" fill="${f}" stroke="${INK}" stroke-width="${inkW}" stroke-linejoin="round"/>` +
      `<path d="M${cx + hw * .1} ${top + 4} Q${cx + hw * .16} ${(top + by) / 2} ${cx + hw * .12} ${by - 6}" stroke="${INK}" stroke-width="${inkW * .6}" fill="none" stroke-linecap="round"/>` +
      `<path d="M${cx - hw * .62} ${top + (by - top) * .34} Q${cx - hw * .4} ${top + (by - top) * .12} ${cx - hw * .08} ${top + (by - top) * .08}" stroke="#fff" stroke-width="${inkW * 1.3}" fill="none" opacity=".55" stroke-linecap="round"/>` +
      `<path d="${brim}" fill="${f}" stroke="${INK}" stroke-width="${inkW}" stroke-linejoin="round"/>` + (g.hat.badge ? `<circle cx="${cx + hw * .55}" cy="${by - (by - top) * .38}" r="${hw * .12}" fill="${g.hat.badge}" stroke="${INK}" stroke-width="${inkW * .5}"/>` : ''));
  }
  if (g.vest) {
    const want = String(g.vest.over).toLowerCase(), paths = [...BE.querySelectorAll('path')].filter(p => (p.getAttribute('fill') || '').toLowerCase() === want);
    if (!paths.length) throw new Error('vest: no garment of colour ' + want + ' on the body');
    const fb = FE.getBBox(), F = rootOf(FE), fa = new DOMPoint(fb.x, fb.y).matrixTransform(F), fz = new DOMPoint(fb.x + fb.width, fb.y + fb.height).matrixTransform(F);
    const fw = fz.x - fa.x, cx = fa.x + fw * (g.vest.cx != null ? g.vest.cx : .05), hw = fw * (g.vest.half || 1.0), V = g.vest;
    for (const p of paths) {
      const R = rootOf(p.parentNode), pb = p.getBBox(), q = [[pb.x, pb.y], [pb.x + pb.width, pb.y + pb.height]].map(([x, y]) => new DOMPoint(x, y).matrixTransform(R));
      const y0 = Math.min(q[0].y, q[1].y), y1 = Math.max(q[0].y, q[1].y), H = y1 - y0, inv = R.inverse(), cid = 'vest' + Math.random().toString(36).slice(2, 8);
      const m = `matrix(${inv.a} ${inv.b} ${inv.c} ${inv.d} ${inv.e} ${inv.f})`, vy = y0 + H * (V.neck || .3);
      const shape = `M${cx - hw} ${y0 - 40} H${cx - hw * .34} L${cx} ${vy} L${cx + hw * .34} ${y0 - 40} H${cx + hw} V${y1 + 40} H${cx - hw} Z`;
      const band = yy => `<rect x="${cx - hw - 20}" y="${yy}" width="${2 * hw + 40}" height="${H * .075}" fill="#d9dcd6" stroke="${INK}" stroke-width="${inkW * .5}"/>`;
      const n = document.createElementNS(NS, 'g');
      n.innerHTML = `<clipPath id="${cid}"><path d="${p.getAttribute('d')}"${p.getAttribute('transform') ? ` transform="${p.getAttribute('transform')}"` : ''}/></clipPath>` +
        `<g clip-path="url(#${cid})"><g transform="${m}"><path d="${shape}" fill="${V.fill || '#cfe03a'}" stroke="${INK}" stroke-width="${inkW}" stroke-linejoin="round"/>` +
        band(y0 + H * .56) + band(y0 + H * .74) + `</g></g>`;
      p.after(n);
    }
  }
}
export async function peep(name, height, { flip = false, tint = null, px = 1500, rough = .88, gear = null, light = {}, glow = 0,
  ao = .32, pads = true, padW = 1, padOp = .55, hideFace = false } = {}) {
  const txt = await (await fetch(`cast/${name}.svg`)).text();
  const tmp = document.createElement('div'); tmp.style.cssText = 'position:absolute;left:-99999px;top:0'; tmp.innerHTML = txt; document.body.appendChild(tmp);
  const ts = tmp.querySelector('svg'), vb = ts.viewBox.baseVal; ts.setAttribute('width', vb.width); ts.setAttribute('height', vb.height);
  const m0 = ts.getCTM().inverse(), pt = (el, x, y) => { const p = new DOMPoint(x, y).matrixTransform(m0.multiply(el.getCTM())); return [p.x, p.y]; };
  const BE = ts.querySelector('#BODY'), HE = ts.querySelector('#Head') || ts.querySelector('#HEAD');
  const bb = BE.getBBox(), hb = HE.getBBox();
  const foot = pt(BE, bb.x + bb.width * .5, bb.y + bb.height), top = pt(HE, hb.x, hb.y)[1];
  if (gear) wear(ts, BE, HE, m0, gear);
  const rg = ts.querySelector('g'), rb = rg.getBBox(), r0 = pt(rg, rb.x, rb.y), r1 = pt(rg, rb.x + rb.width, rb.y + rb.height);
  const L = { side: 1, shadow: .26, rim: .30, tint: '#f3d9b0', tintA: .07, shade: '#2a170d', ...light };
  const lx = (L.side || 1) * (flip ? -1 : 1);
  const df = document.createElementNS(NS, 'defs'); df.innerHTML = lightFilter(L, lx, 1.5); ts.insertBefore(df, ts.firstChild);
  const wrap = document.createElementNS(NS, 'g'); wrap.setAttribute('filter', 'url(#lt)'); rg.parentNode.insertBefore(wrap, rg); wrap.appendChild(rg);
  const svgText = new XMLSerializer().serializeToString(ts); tmp.remove();
  const mg = (r1[0] - r0[0]) * .04, bot = Math.max(r1[1], foot[1]) + 8;
  const box = [r0[0] - mg, r0[1] - mg, r1[0] - r0[0] + 2 * mg, bot - (r0[1] - mg)];
  const k = px / box[3], cw = Math.round(box[2] * k), chh = Math.round(box[3] * k);
  const s2 = svgText.replace(/^<svg([^>]*?) viewBox="[^"]*"/, '<svg$1').replace(/ width="[^"]*" height="[^"]*"/, '')
    .replace(/^<svg/, `<svg viewBox="${box.join(' ')}" width="${cw}" height="${chh}"`);
  const img = new Image(); img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(s2))); await img.decode();
  const cv = document.createElement('canvas'); cv.width = cw; cv.height = chh; const c = cv.getContext('2d');
  if (flip) { c.translate(cw, 0); c.scale(-1, 1); }
  c.drawImage(img, 0, 0, cw, chh); c.setTransform(1, 0, 0, 1, 0, 0);
  if (ao > 0) { // ambient occlusion near the ground: shoes and ankles darken where they meet the floor
    const fy = (foot[1] - box[1]) * k, gr = c.createLinearGradient(0, fy - .10 * (foot[1] - top) * k, 0, fy);
    gr.addColorStop(0, 'rgba(20,12,6,0)'); gr.addColorStop(1, `rgba(20,12,6,${ao})`);
    c.globalCompositeOperation = 'source-atop'; c.fillStyle = gr; c.fillRect(0, 0, cw, chh); c.globalCompositeOperation = 'source-over'; }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const s = height / (foot[1] - top), w = box[2] * s, h = box[3] * s;
  let fx = (foot[0] - box[0]) * s; if (flip) fx = w - fx;
  const geo = new THREE.PlaneGeometry(w, h); geo.translate(w / 2 - fx, h / 2 - (bot - foot[1]) * s, 0);
  const mat = std({ map: t, alphaTest: .5, side: THREE.DoubleSide, roughness: rough, color: tint || '#ffffff' });
  if (glow) { mat.emissive = new THREE.Color('#ffffff'); mat.emissiveMap = t; mat.emissiveIntensity = glow; }
  const m = new THREE.Mesh(geo, mat);
  m.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: t, alphaTest: .5 });
  m.castShadow = true; m.receiveShadow = false;
  const g = new THREE.Group(); g.add(m);
  const fw = (r1[0] - r0[0]) * s * padW;
  if (pads) { contact(fw * .95, fw * .42, padOp * .55, g, 0, .012, 0); contact(fw * .55, fw * .2, padOp, g, 0, .016, 0); }
  g.userData = { w, h: height, canvas: cv, scale: s, foot, box, flip,
    // a drawing point (root units of the SVG) → local position in the group (for hands, held props)
    at: (x, y) => new THREE.Vector3((flip ? -1 : 1) * (x - foot[0]) * s, (foot[1] - y) * s, .02) };
  return g;
}

// ── overlay: evidence badges, source credit, caption page, on-screen figures and labels (HTML over WebGL) ─────
const KC = { M: '#1f7a78', MD: '#7b5ea7', E: '#3d6fa8', IL: '#8a6a4a', C: '#5f6b7a', D: '#2f5f8a', I: '#b0573c', R: '#4b7f52' };
const KT = { M: 'Data', MD: 'Model', E: 'Estimate', IL: 'Illustration', C: 'Concept · not to scale', D: 'Document', I: 'Inferred · not measured', R: 'Research review · GAO' };
let CAPS = null;
export async function overlay(id, { badges = [], credit = '', dark = false, html = '', nocap = false } = {}) {
  CAPS = CAPS || await (await fetch('caps.json')).json();
  const cp = nocap ? null : CAPS[id];  // nocap: clean plates for composites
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
