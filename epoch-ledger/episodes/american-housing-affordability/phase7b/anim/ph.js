// Phase 7B archival layer: photographs and official documents drawn on a 2D canvas (#ph, 2560×1440) between the 3D
// canvas and the overlays. Every frame is a pure function of t (the Phase 7 contract): a view is a centre (u, v in
// 0..1 image coordinates) and a span (the share of the image's width across the frame), so camera moves on a still are
// motivated pushes, pulls and tilts. Finishing is applied to the photograph only: a mild grade, fine film grain, a
// sub-pixel gate weave and a vignette. Nothing is generated or altered: no upscaling, inpainting, colourisation or
// retouching of the archival pixels (STANDARD §3G). Highlights on documents are drawn as a separate translucent layer.
import { clamp, ease, lerp, sm, ramp } from '../../phase7/anim/rt.js';
const CV = document.getElementById('ph'), X = CV.getContext('2d'), FW = CV.width, FH = CV.height, CSS = FW / 1920;
export const ASSET = '/projects/american-housing-affordability/phase7b/work/use/';
const IM = {};
export async function load(names) { await Promise.all(names.map(async n => { const im = new Image(); im.src = ASSET + n + '.jpg'; await im.decode(); IM[n] = im; })); return IM; }
export const img = n => IM[n];

// grain: a few fixed noise tiles (seeded), one per frame in turn, laid over with 'overlay'
const GR = []; { let s = 12345; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let k = 0; k < 6; k++) { const c = document.createElement('canvas'); c.width = 1280; c.height = 720; const g = c.getContext('2d'), d = g.createImageData(1280, 720);
    for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (r() + r() + r() - 1.5) * 70; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); GR.push(c); } }

// view → the image's placement on the frame
function place(im, v) { const s = FW / (v.span * im.width); const w = im.width * s, h = im.height * s;
  return { s, x: FW / 2 - v.u * w + (v.dx || 0), y: FH / 2 - v.v * h + (v.dy || 0), w, h }; }
// image px → overlay css px (1920×1080), for labels and highlights placed by HTML
export function toScreen(n, v, px, py) { const p = place(IM[n], v); return { x: (p.x + px * p.s) / CSS, y: (p.y + py * p.s) / CSS, s: p.s / CSS }; }

export function hide() { CV.style.opacity = 0; }
// layers: [{n, v:{u,v,span,dx,dy}, a, filter, hl:[{box:[x0,y0,x1,y1], k, col}] , paper}]; o: {f, grain, vig, weave, alpha, flicker}
export function draw(layers, o = {}) {
  const f = o.f || 0; CV.style.opacity = o.alpha == null ? 1 : o.alpha;
  X.save(); X.globalCompositeOperation = 'source-over'; X.globalAlpha = 1; X.fillStyle = o.bg || '#0c0c0c'; X.fillRect(0, 0, FW, FH);
  // gate weave: a slow, tiny drift (≤0.7 px), deterministic in f
  const wv = o.weave == null ? 1 : o.weave, wx = wv * (.45 * Math.sin(f * .37) + .25 * Math.sin(f * 1.13)), wy = wv * (.35 * Math.sin(f * .29 + 1) + .2 * Math.sin(f * .91));
  for (const L of layers) { if (!L || (L.a ?? 1) <= .001) continue; const im = IM[L.n]; if (!im) throw new Error('image not loaded: ' + L.n);
    const p = place(im, L.v); X.globalAlpha = L.a ?? 1; X.filter = L.filter || 'none';
    if (L.frame) { // a physical print: paper border and a soft shadow, on the background
      const b = L.frame * p.s * im.width / 100; X.filter = 'none'; X.shadowColor = 'rgba(0,0,0,.35)'; X.shadowBlur = 40 * CSS; X.shadowOffsetY = 14 * CSS;
      X.fillStyle = L.paperCol || '#f3eee3'; X.fillRect(p.x - b + wx, p.y - b + wy, p.w + 2 * b, p.h + 2 * b); X.shadowColor = 'transparent'; X.filter = L.filter || 'none'; }
    X.drawImage(im, p.x + wx, p.y + wy, p.w, p.h);
    X.filter = 'none';
    for (const H of L.hl || []) { const k = clamp(H.k); if (k <= .001) continue; const [x0, y0, x1, y1] = H.box, pad = H.pad ?? 10;
      X.globalCompositeOperation = 'multiply'; X.fillStyle = H.col || 'rgba(255,214,90,.75)';
      const xx = p.x + (x0 - pad) * p.s + wx, yy = p.y + (y0 - pad * .6) * p.s + wy, ww = (x1 - x0 + 2 * pad) * p.s * k, hh = (y1 - y0 + pad * 1.2) * p.s;
      X.beginPath(); X.roundRect(xx, yy, ww, hh, 4 * p.s); X.fill(); X.globalCompositeOperation = 'source-over'; }
  }
  X.globalAlpha = 1;
  // flicker (black-and-white film only, very small) and grain
  if (o.flicker) { X.globalCompositeOperation = 'source-over'; X.fillStyle = `rgba(0,0,0,${(.018 * (1 + Math.sin(f * 2.1) * Math.sin(f * .7))).toFixed(4)})`; X.fillRect(0, 0, FW, FH); }
  const g = o.grain ?? .22; if (g > 0) { X.globalCompositeOperation = 'overlay'; X.globalAlpha = g; X.drawImage(GR[f % GR.length], 0, 0, FW, FH); X.globalAlpha = 1; }
  const vg = o.vig ?? .38; if (vg > 0) { X.globalCompositeOperation = 'multiply'; const rg = X.createRadialGradient(FW / 2, FH / 2, FH * .35, FW / 2, FH / 2, FW * .62);
    rg.addColorStop(0, '#ffffff'); rg.addColorStop(1, `rgb(${Math.round(255 * (1 - vg))},${Math.round(255 * (1 - vg))},${Math.round(255 * (1 - vg))})`); X.fillStyle = rg; X.fillRect(0, 0, FW, FH); }
  X.restore();
}
// a view moving between two views with an ease (u, v, span interpolate together)
export const move = (A, B, k) => ({ u: lerp(A.u, B.u, k), v: lerp(A.v, B.v, k), span: lerp(A.span, B.span, k) });

// on-screen source labelling (STANDARD §3G.4): a badge naming the kind of material, place and real date, and the
// archive credit in the credit slot. Same look as the Phase 7 evidence badges.
const KC = { PH: '#6e5a3c', DOC: '#2f5f8a', M: '#1f7a78', MD: '#7b5ea7', IL: '#8a6a4a', C: '#5f6b7a', ILL: '#8a6a4a' };
export function srcBadge(kind, text, a = 1, extra = '') { if (a <= .001) return '';
  return `<div class="badges" style="opacity:${a.toFixed(3)}"><div class="bdg"><i style="background:${KC[kind]}"></i>${text}</div>${extra}</div>`; }
export const tagBadge = (kind, text) => `<div class="bdg"><i style="background:${KC[kind]}"></i>${text}</div>`;
export function srcCredit(text, a = 1, cls = '') { return a > .001 ? `<div class="credit${cls ? ' ' + cls : ''}" style="opacity:${a.toFixed(3)}">${text}</div>` : ''; }
