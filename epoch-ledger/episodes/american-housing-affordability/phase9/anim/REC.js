// Act 2 · Sequence I "Who they were" (328.75 to 340.40 s): the record. Two pages of the Statutes at Large, as printed
// (U.S. Government Publishing Office scans on GovInfo; United States government works), held in flat, cool light:
//   82 Stat. 83 · Public Law 90-284, April 11, 1968 (Civil Rights Act of 1968, Title VIII, the Fair Housing Act):
//                 Sec. 804, discrimination in the sale or rental of housing; Sec. 805, discrimination in the financing of housing
//   88 Stat. 1521 · Public Law 93-495, October 28, 1974, Title V, the Equal Credit Opportunity Act (§ 502, as enacted:
//                 credit "without discrimination on the basis of sex or marital status")
// The pages are shown as scanned (no retouching, no highlighting). On "model" the three marked months of the household
// model from H slide in on a thin strip and stop short of the pages: the median model has nothing to say about who could sign.
import { THREE, world, postChain, camPath, wfind, vis, sm, ramp, clamp, lerp, V, ease } from '../../phase7/anim/rt.js';
import { ctex, speckle, mottle, mesh, card, fig, small, photoLabel } from './a2lib.js';

const DOCS = '/projects/american-housing-affordability/phase9/docs/pages/';
const H0 = 10;                                        // page height in world units

export default async function build() {
  const w = await world({ fov: 30, exposure: 1.0, envIntensity: 0 });
  const S = w.scene; S.background = new THREE.Color('#8f959d');
  // the surface: a cool grey board, evenly lit
  const board = ctex(1024, 1024, (x, W, H) => { x.fillStyle = '#9aa1aa'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 140, amp: .05, seed: 3 }); speckle(x, W, H, { n: 50000, amp: 8, size: 1.3, seed: 4 }); }, { rep: [4, 3] });
  mesh(new THREE.PlaneGeometry(60, 40), new THREE.MeshBasicMaterial({ map: board, toneMapped: false, color: '#c9ced4' }), 0, 0, -.02, S, false);
  const shadowT = ctex(256, 256, (x, W, H) => { x.clearRect(0, 0, W, H); x.filter = 'blur(14px)'; x.fillStyle = 'rgba(20,24,30,.55)'; x.fillRect(26, 26, W - 52, H - 52); });
  const loader = new THREE.TextureLoader();
  const page = async (file, iw, ih, x) => { const t = await loader.loadAsync(DOCS + file); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    const W0 = H0 * iw / ih;
    mesh(new THREE.PlaneGeometry(W0 * 1.07, H0 * 1.05), new THREE.MeshBasicMaterial({ map: shadowT, transparent: true, depthWrite: false, toneMapped: false }), x + .1, -.14, -.01, S, false);
    mesh(new THREE.PlaneGeometry(W0, H0), new THREE.MeshBasicMaterial({ map: t, toneMapped: false, color: '#f4f4f2' }), x, 0, 0, S, false);
    // crop {cx, cy, w} in source pixels (16:9) → camera, as photoWorld
    return { iw, ih, x, W0, crop: ({ cx, cy, w: cw }) => { const ch = cw * 9 / 16, px = x + (cx / iw - .5) * W0, py = (.5 - cy / ih) * H0, hh = ch / ih * H0, d = hh / 2 / Math.tan(15 * Math.PI / 180);
      return { p: V(px, py, d), l: V(px, py, 0), fov: 30, roll: 0 }; } }; };
  const fha = await page('stat82_p83.jpg', 1897, 2839, -3.75), ecoa = await page('stat88_p1521.jpg', 1909, 2847, 3.75);

  // the household model's strip: 1970, 1981 and 2025, each a month of 30 cells with the payment's days marked (H)
  const SHR = { 1970: 19.359, 1981: 41.454, 2025: 28.359 };
  const stripT = ctex(1600, 560, (x, W, H) => { x.clearRect(0, 0, W, H); x.fillStyle = 'rgba(240,243,247,.92)'; x.beginPath(); x.roundRect(0, 0, W, H, 26); x.fill();
    x.textBaseline = 'middle';
    [1970, 1981, 2025].forEach((y, r) => { const cy = 100 + r * 180; x.font = '800 84px Inter'; x.fillStyle = '#1b1f27'; x.fillText(String(y), 34, cy + 4); const d = SHR[y] * 30 / 100;
      for (let k = 0; k < 30; k++) { const cx = 286 + k * 43; x.fillStyle = 'rgba(27,31,39,.13)'; x.beginPath(); x.roundRect(cx, cy - 40, 37, 80, 6); x.fill(); const f = clamp(d - k);
        if (f > 0) { x.fillStyle = '#3d6fd6'; x.beginPath(); x.roundRect(cx, cy - 40, 37 * f, 80, 6); x.fill(); } } }); }, { mip: true });
  const SW = 7.2, SH = SW * 560 / 1600;
  const strip = mesh(new THREE.PlaneGeometry(SW, SH), new THREE.MeshBasicMaterial({ map: stripT, transparent: true, toneMapped: false, depthWrite: false }), -20, -.4, .06, S, false);
  const STOP = fha.x - fha.W0 / 2 - .9 - SW / 2;                        // its right edge stops short of the first page
  postChain(w, { vignette: .16, grain: .028 });

  const T = { mort: wfind('c2_07.2', 'mortgage'), equal: wfind('c2_07.2', 'equal'), model: wfind('c2_07.2', 'model'), show: wfind('c2_07.2', 'show') };
  const fA = { cx: 960, cy: 1070, w: 1700 }, fB = { cx: 960, cy: 2110, w: 1700 }, fC = { cx: 960, cy: 2100, w: 1580 };
  const eA = { cx: 960, cy: 1330, w: 1760 }, eB = { cx: 960, cy: 1330, w: 1660 };
  const lc = (a, b, k) => ({ cx: lerp(a.cx, b.cx, k), cy: lerp(a.cy, b.cy, k), w: lerp(a.w, b.w, k) });
  const D15 = h => h / 2 / Math.tan(15 * Math.PI / 180);
  const i3a = { p: V(-4.0, -.55, D15(14.6)), l: V(-4.0, -.55, 0), fov: 30 };
  const i3b = { p: V(-4.35, -.6, D15(14.0)), l: V(-4.35, -.6, 0), fov: 30 };

  const LF = { date: 'April 11, 1968', what: 'Fair Housing Act: Title VIII of the Civil Rights Act of 1968<br>Sec. 804, sale or rental of housing · Sec. 805, financing', by: 'Statutes at Large, vol. 82, p. 83 (Public Law 90-284) · GovInfo' };
  const LE = { date: 'October 28, 1974', what: 'Equal Credit Opportunity Act: Title V of Public Law 93-495<br>as enacted: discrimination in credit on the basis of sex or marital status', by: 'Statutes at Large, vol. 88, p. 1521 · GovInfo' };
  const docLabel = (o, a) => photoLabel({ ...o, tag: null }, a).replace('max-width:820px', 'max-width:1320px');
  const SFX = [{ t: 328.75, kind: 'room', world: 'hall', until: 340.40, gain: .35 }, { t: 328.76, kind: 'cut_soft', gain: .35 }, { t: T.mort - .2, kind: 'paper', dur: .7, gain: .25 },
    { t: 334.2, kind: 'paperland', gain: .3 }, { t: T.model - .1, kind: 'paper', dur: 1.1, gain: .22 }];
  window.SFX = SFX;

  return { shots: [
    { id: 'i1', t0: 328.75, t1: 334.2, world: w, frame(t) { strip.position.x = -20;
        const k = ease(ramp(t, T.mort - .35, T.mort + .85)); const base = t < T.mort ? lc(fA, { ...fA, w: 1640 }, ramp(t, 328.75, T.mort)) : lc({ ...fA, w: 1640 }, fB, k);
        return { cam: fha.crop(t > T.mort + .85 ? lc(fB, fC, ramp(t, T.mort + .85, 334.2)) : base), shadow: false }; },
      ov: t => docLabel(LF, vis(t, 328.95, null)) },
    { id: 'i2', t0: 334.2, t1: 336.95, world: w, frame(t) { strip.position.x = -20; return { cam: ecoa.crop(lc(eA, eB, ramp(t, 334.2, 336.95))), shadow: false }; },
      ov: t => docLabel(LE, vis(t, 334.35, null)) },
    { id: 'i3', t0: 336.95, t1: 340.40, world: w, frame(t) { const k = ease(ramp(t, T.model - .15, T.model + 1.1)); strip.position.x = lerp(-24, STOP, k); strip.material.opacity = 1 - .4 * sm(t, T.show - .1, T.show + .6);
        const c = ease(ramp(t, 336.95, 340.40)); return { cam: { p: i3a.p.clone().lerp(i3b.p, c), l: i3a.l.clone().lerp(i3b.l, c), fov: 30, roll: 0 }, shadow: false }; },
      ov: t => { const q = (p) => { const v = V(...p).project(w.camera); return { x: (v.x + 1) / 2 * 1920, y: (1 - v.y) / 2 * 1080 }; };
        const a = q([fha.x, H0 / 2 + .12, 0]), b = q([ecoa.x, H0 / 2 + .12, 0]), s = q([strip.position.x, -.4 + SH / 2 + .15, 0]);
        const lab = (p, html, al) => `<div style="position:absolute;left:${p.x.toFixed(1)}px;top:${p.y.toFixed(1)}px;transform:translate(-50%,-100%);opacity:${al.toFixed(3)};font:700 40px/1.15 Inter;color:#f6f4ef;white-space:nowrap;text-shadow:0 2px 10px rgba(0,0,0,.55)">${html}</div>`;
        const pl = (yr, nm) => `<div style="text-align:center"><div style="font:800 44px/1 Fraunces">${yr}</div><div style="font:600 30px/1.2 Inter;margin-top:4px">${nm}</div></div>`;
        return lab(a, pl('1968', 'Fair Housing Act'), vis(t, 337.1, null)) + lab(b, pl('1974', 'Equal Credit Opportunity Act'), vis(t, 337.1, null)) +
          lab(s, `a model of the median household<div style="font:500 30px/1.3 Inter;opacity:.85;margin-top:6px">the payment's share of household income</div>`, vis(t, T.model + .25, null)); } },
  ] };
}
