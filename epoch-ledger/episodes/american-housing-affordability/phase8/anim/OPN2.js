// Phase 8 · OPN2 · Act 1 opening, Treatment A+ R2 (0 to 50.25 s). R1 (OPN.js) is kept unchanged beside it. KD.js still
// builds the act's two later returns (198.7-220.6 s) and BRO.js (49.6-63.2 s) is unchanged: from 49.6 s this module draws
// BRO.js's own frames (its default export, called read-only) with the Illustration chip held at full strength, and BRO.js
// takes over at 50.25 s, when its own chip has finished fading in.
//
// R2 refinements (Dec 16, 2026): the pull-out starts at the photograph's native resolution on a wider framing; between
// 9.85 and 16.09 s the Springville photograph is seen in three held compositions cut on the narration (its gables, then
// its front entrance, both at 1:1 from the Library of Congress original, then the wide street); the Census source prints
// at 7.3 s; the Illustration chip stays on through the brochure hand-off; the split-flap board is re-gridded with margins,
// larger figures and its full header landing with the first value; the mortgage rate keeps its FHFA line after the page
// turns to Census; qualifiers 46 px and sources 38 px (the two optional model marks are dropped, as the fallback allows).
// Task #98 (Dec 16, 2026, before the 1440p act render; R2 as reviewed is commit 2eaec9d): the 41% and 28% modules flap to
// blank at 39.33-39.53 s, before the new header's first module lands, and the house number in the entrance composition is
// softened by a blurred patch of the photograph's own pixels (redact_ent.py; see ASSETS_USE_ADDENDUM.md).
//
// One line carries the passage. Photographs sit below it, for what is real; the brochure's paper and its two inks sit
// above it, for what is modelled. The frame is 9.5 years wide (202.1 px a year from the left edge) and a brick-red door
// stands on the line where each wait ends: 2025 at the frame edge, 1970 at 1091 px, 1981 at 1455 px. The 1981 turn is
// told on a split-flap board, the passage's only built object. Nothing is counted (no rule, jar, slips or desk).
// Everything is 2D: the archival canvas (#ph, 2560 x 1440) for photographs, paper and the board, and an ink overlay.
// Direction: Treatment A+ (Dec 16, 2026). All times come from the Revision 5.2 word timings (identical to 5.1 here).
import { ease, ease3, out3, ramp, clamp, lerp, vis, wfind, wfindEnd, K, badges } from '../../phase7/anim/rt.js';
import * as PH from '../../phase7b/anim/ph.js';
import * as BR from './brochure.js';
import broBuild, { show as showBro } from './BRO.js';

// the two 1:1 crops of the Springville original (LC-DIG-highsm-70710, 8530 x 5687 TIFF), each 2592 x 992 with a 16 px
// margin: the blue house's gables at TIFF (3440, 2680) and its front entrance at (3480, 3330); see ASSETS_USE_ADDENDUM.md
const ASSET2 = '/projects/american-housing-affordability/phase8/work/opn2/', IM2 = {};
async function load2(ns, ext = '.jpg') { await Promise.all(ns.map(async n => { const im = new Image(); im.src = ASSET2 + n + ext; await im.decode(); IM2[n] = im; })); }
const img = n => IM2[n] || PH.img(n);

const SFX = [];
const CV = document.getElementById('ph'), X = CV.getContext('2d'), FW = CV.width, FH = CV.height, S = FW / 1920;
const NAVY = 'rgb(32,58,92)', RED = 'rgb(200,70,46)', PAPER = '#efe5cf', CREAM = '#f6ecd6', FLAPC = '#ece2cb';
const FR = 1 / 30, PRINT = 7 * FR, DT = .075, PXY = 202.1;
const SPR = 'p_springville_2022', P73 = 'p_clearing_1973', HER = 'p_heritage_1982', FAC = 'p_spr22_facade', ENT = 'p_spr22_entrance', ENTR = 'p_spr22_entrance_redact';
const FS = 'saturate(.95) contrast(1.03)', FH8 = 'saturate(.9) contrast(1.04)';

// grain tiles generated exactly as the archival layer's (ph.js, seed 12345) and the brochure's (BRO.js, seed 4242)
function grainTiles(seed, amp) { const out = []; let s = seed; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let k = 0; k < 6; k++) { const c = document.createElement('canvas'); c.width = 1280; c.height = 720; const g = c.getContext('2d'), d = g.createImageData(1280, 720);
    for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (r() + r() + r() - 1.5) * amp; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); out.push(c); } return out; }
const GR = grainTiles(12345, 70), GRB = grainTiles(4242, 60);
// the brochure's paper, made as brochure.js makes it (same seed), at the brochure's own scale on the full frame
const PAPERC = (() => { const c = document.createElement('canvas'); c.width = BR.BW; c.height = BR.BH; const g = c.getContext('2d');
  g.fillStyle = PAPER; g.fillRect(0, 0, BR.BW, BR.BH); let s = 77; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 2600; i++) { g.strokeStyle = `rgba(120,95,60,${.03 + r() * .05})`; g.lineWidth = 1 + r(); const x = r() * BR.BW, y = r() * BR.BH, a = r() * 6.28, l = 8 + r() * 26;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
  for (let i = 0; i < 90; i++) { const x = r() * BR.BW, y = r() * BR.BH, rr = 120 + r() * 380, gr = g.createRadialGradient(x, y, 0, x, y, rr);
    gr.addColorStop(0, `rgba(150,120,80,${.025 + r() * .03})`); gr.addColorStop(1, 'rgba(150,120,80,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); }
  return c; })();
const PK = S * BR.BW / FW;   // layout px -> paper canvas px

// ── the picture compositor: the archival layer's look (grade, grain, gate weave, vignette) with panels clipped to rects ──
const weave = f => [.45 * Math.sin(f * .37) + .25 * Math.sin(f * 1.13), .35 * Math.sin(f * .29 + 1) + .2 * Math.sin(f * .91)];
function place(im, v) { const s = FW / (v.span * im.width), w = im.width * s, h = im.height * s; return { x: FW / 2 - v.u * w, y: FH / 2 - v.v * h, w, h }; }
function pics(ctx, layers, o) {
  const [wx, wy] = weave(o.f);
  ctx.save(); ctx.globalCompositeOperation = 'source-over'; ctx.globalAlpha = 1; ctx.filter = 'none'; ctx.fillStyle = '#0c0c0c'; ctx.fillRect(0, 0, FW, FH);
  for (const L of layers) { const im = img(L.n); ctx.save();
    if (L.clip) { ctx.beginPath(); ctx.rect(L.clip[0] * S, L.clip[1] * S, L.clip[2] * S, L.clip[3] * S); ctx.clip(); }
    ctx.filter = L.filter || 'none';
    if (L.v) { const p = place(im, L.v); ctx.drawImage(im, p.x + wx, p.y + wy, p.w, p.h); }
    else { const [sx, sy, sw, sh] = L.src, [x, y, w, h] = L.rect; ctx.drawImage(im, sx, sy, sw, sh, x * S + wx, y * S + wy, w * S, h * S);
      // privacy patch (Task #98): the photo's own pixels, blurred offline by redact_ent.py, drawn over the same spot, same grade
      if (L.patch) { const pi = img(L.patch.n), [px, py] = L.patch.at, kx = w * S / sw, ky = h * S / sh;
        ctx.drawImage(pi, x * S + wx + (px - sx) * kx, y * S + wy + (py - sy) * ky, pi.width * kx, pi.height * ky); } }
    ctx.restore(); }
  const g = o.grain ?? .14; if (g > 0) { ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = g; ctx.drawImage(GR[o.f % GR.length], 0, 0, FW, FH); ctx.globalAlpha = 1; }
  const vg = o.vig ?? .3; if (vg > 0) { ctx.globalCompositeOperation = 'multiply'; const rg = ctx.createRadialGradient(FW / 2, FH / 2, FH * .35, FW / 2, FH / 2, FW * .62);
    rg.addColorStop(0, '#ffffff'); const c = Math.round(255 * (1 - vg)); rg.addColorStop(1, `rgb(${c},${c},${c})`); ctx.fillStyle = rg; ctx.fillRect(0, 0, FW, FH); }
  ctx.restore();
}
// the 1981 brochure in a rect (layout px), whole sheet, filled; on the full frame this is BRO.js's first view exactly
function broRect(ctx, rect, f) {
  const bc = BR.board(BR.STATE0), [x, y, w, h] = rect.map(v => v * S), s = Math.max(w / BR.BW, h / BR.BH), bw = BR.BW * s, bh = BR.BH * s;
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); ctx.fillStyle = '#2a2018'; ctx.fillRect(x, y, w, h);
  ctx.drawImage(bc, x + w / 2 - bw / 2, y + h / 2 - bh / 2, bw, bh);
  ctx.globalCompositeOperation = 'multiply'; const lg = ctx.createRadialGradient(x + w * .28, y + h * .1, h * .2, x + w * .5, y + h * .6, w * .85);
  lg.addColorStop(0, '#fffaf0'); lg.addColorStop(1, 'rgb(214,204,184)'); ctx.fillStyle = lg; ctx.fillRect(x, y, w, h);
  ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = .1; ctx.drawImage(GRB[f % GRB.length], 0, 0, FW, FH);
  ctx.restore();
}
// the paper band above the line: from y0 to y1 (layout), the paper moving up by `up` px as the band retracts
function band(ctx, y0, y1, up = 0) { if (y1 - y0 < .5) return;
  ctx.drawImage(PAPERC, 0, (y0 + up) * PK, BR.BW, (y1 - y0) * PK, 0, y0 * S, FW, (y1 - y0) * S); }

// ── the split-flap board (R2 grid): the area below the line, 1920 x 830, in rows of flap modules with 112 px margins left
// and right. Header lines in narrow modules (42 across 112-1808); the 1981 and 2025 rows: year (4 modules), gap, bar (20
// cells of 52 px; 20 cells are 50% of income on page 1 and 5 years of income on page 2), gap, value (3 large modules);
// a spacer row; the rate row (label in narrow modules, the value in 4 modules); two blank rows under the caption band.
// Every module is a flap: faces are blank, a character, a bar cell, or a tile of the picture behind it ──
const BY0 = 250;
const ROWS = { H1: [250, 76], H2: [326, 76], R1: [402, 140], R2: [542, 140], SP: [682, 64], R3: [746, 104], B1: [850, 116], B2: [966, 114] };
const MODS = [], MID = {}; let NB = 0;
const addM = (id, x, y, w, h, fs, sx) => { const m = { id, x: x + 2, y: y + 2, w: w - 4, h: h - 4, fs, sx, ev: [] }; MODS.push(m); MID[id] = m; };
const seg = (r, x0, x1, n, pre, fs, sx) => { const [y, h] = ROWS[r], w = (x1 - x0) / n; for (let i = 0; i < n; i++) addM(pre ? `${pre}${i}` : `z${NB++}`, x0 + i * w, y, w, h, fs, sx); };
for (const [r, pre] of [['H1', 'h0_'], ['H2', 'h1_']]) { seg(r, 0, 112, 2); seg(r, 112, 1808, 42, pre, 48, .86); seg(r, 1808, 1920, 2); }
for (const [r, pre] of [['R1', 'r1'], ['R2', 'r2']]) { seg(r, 0, 112, 2); seg(r, 112, 368, 4, `${pre}y`, 88, .88); seg(r, 368, 408, 1); seg(r, 408, 1448, 20, `${pre}b`);
  seg(r, 1448, 1496, 1); seg(r, 1496, 1808, 3, `${pre}v`, 124, .92); seg(r, 1808, 1920, 2); }
seg('SP', 0, 1920, 30);
seg('R3', 0, 112, 2); seg('R3', 112, 1448, 33, 'l', 48, .86); seg('R3', 1448, 1496, 1); seg('R3', 1496, 1808, 4, 'r3v', 84, .9); seg('R3', 1808, 1920, 2);
seg('B1', 0, 1920, 30); seg('B2', 0, 1920, 30);
const BLANK = { k: 'blank' }, PIC = { k: 'pic' }, ch = c => (c === ' ' ? BLANK : { k: 'ch', c }), bar = (f, col) => ({ k: 'bar', f, col });
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
let SEED = 20261216; const rnd = () => (SEED = (SEED * 16807) % 2147483647) / 2147483647;
const CHARS = 'ABCDEFGHIJKLMNOPRSTUVWY0123456789%.+';
// the module's static board body (frame, flap faces, hinge, top light), drawn once
const BBG = document.createElement('canvas'); BBG.width = FW; BBG.height = Math.ceil(830 * S);
const SEAM = document.createElement('canvas'); SEAM.width = FW; SEAM.height = BBG.height;
{ const g = BBG.getContext('2d'), o = BY0 * S; g.fillStyle = '#060606'; g.fillRect(0, 0, FW, BBG.height);
  for (const m of MODS) { const x = m.x * S, y = m.y * S - o, w = m.w * S, h = m.h * S, hy = y + h / 2;
    g.save(); g.shadowColor = 'rgba(0,0,0,.75)'; g.shadowBlur = 6 * S; g.shadowOffsetY = 2.5 * S;
    let gr = g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, '#272727'); gr.addColorStop(.49, '#1e1e1e'); gr.addColorStop(.51, '#171717'); gr.addColorStop(1, '#121212');
    g.fillStyle = gr; g.beginPath(); g.roundRect(x, y, w, h, 4 * S); g.fill(); g.restore();
    g.fillStyle = 'rgba(255,255,255,.07)'; g.fillRect(x + 3 * S, y + .8 * S, w - 6 * S, 1.2 * S);          // the top light on each flap's upper edge
    gr = g.createLinearGradient(0, hy, 0, hy + 9 * S); gr.addColorStop(0, 'rgba(0,0,0,.45)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x, hy, w, 9 * S);   // the upper flap's shadow
    g.fillStyle = '#050505'; g.fillRect(x, hy - 1.1 * S, w, 2.2 * S); }
  const tl = g.createLinearGradient(0, 0, 0, BBG.height); tl.addColorStop(0, 'rgba(255,244,226,.07)'); tl.addColorStop(.45, 'rgba(255,244,226,0)'); tl.addColorStop(1, 'rgba(0,0,0,.22)');
  g.fillStyle = tl; g.fillRect(0, 0, FW, BBG.height);
  const s = SEAM.getContext('2d'); s.fillStyle = '#070707'; s.fillRect(0, 0, FW, SEAM.height); s.globalCompositeOperation = 'destination-out';
  for (const m of MODS) { s.beginPath(); s.roundRect(m.x * S, m.y * S - o, m.w * S, m.h * S, 4 * S); s.fill(); } }
const OFF = document.createElement('canvas'); OFF.width = FW; OFF.height = FH; const OX = OFF.getContext('2d');

// a glyph's width at a size (layout px), so each character is condensed only as much as its module needs
const GW = {}; const gw = (fs, c) => { const k = fs + c; if (GW[k] == null) { X.save(); X.font = `800 ${fs * S}px Inter`; X.letterSpacing = '0px'; GW[k] = X.measureText(c).width / S; X.restore(); } return GW[k]; };
// faces, drawn in master px into the module's rect (the caller may have set a clip and a scale about the hinge)
function face(m, fc, hinge = 1) {
  const x = m.x * S, y = m.y * S, w = m.w * S, h = m.h * S;
  if (fc.k === 'pic') { X.drawImage(OFF, x, y, w, h, x, y, w, h); if (hinge > .01) { X.fillStyle = `rgba(6,6,6,${.55 * hinge})`; X.fillRect(x, y + h / 2 - 1 * S, w, 2 * S); } return; }
  X.drawImage(BBG, x, y - BY0 * S, w, h, x, y, w, h);
  if (fc.k === 'ch') { const fs = m.fs || 48, dp = fc.c.length === 2 && fc.c[1] === '.', c0 = fc.c[0], by = y + h / 2 + .36 * fs * S;
    const room = m.w * (dp ? .7 : 1) - Math.max(6, m.w * .12), sx = Math.min(m.sx || .9, room / gw(fs, c0));
    X.save(); X.fillStyle = FLAPC; X.font = `800 ${fs * S}px Inter`; X.letterSpacing = '0px'; X.textAlign = 'center'; X.translate(x + w / 2 - (dp ? .15 * w : 0), by); X.scale(sx, 1); X.fillText(c0, 0, 0); X.restore();
    if (dp) { const r = .055 * fs * S; X.fillStyle = FLAPC; X.beginPath(); X.arc(x + w - .17 * w, by - r, r, 0, 6.2832); X.fill(); }
    X.fillStyle = 'rgba(5,5,5,.95)'; X.fillRect(x, y + h / 2 - 1.1 * S, w, 2.2 * S); }
  else if (fc.k === 'bar') { const bh = h * .5; X.fillStyle = fc.col === 'red' ? RED : FLAPC; X.fillRect(x + 2 * S, y + (h - bh) / 2, (w - 4 * S) * fc.f, bh);
    X.fillStyle = 'rgba(5,5,5,.95)'; X.fillRect(x, y + h / 2 - 1.1 * S, w, 2.2 * S); }
}
// one flap turning over: the upper half of the old face falls past the hinge, then the lower half of the new face lands
function flap(m, A, B, ph, hinge) {
  const x = m.x * S, y = m.y * S, w = m.w * S, h = m.h * S, hy = y + h / 2;
  X.save(); X.beginPath(); X.rect(x - 1, y - 1, w + 2, h / 2 + 1); X.clip(); face(m, B, hinge); X.restore();
  X.save(); X.beginPath(); X.rect(x - 1, hy, w + 2, h / 2 + 1); X.clip(); face(m, A, hinge); X.restore();
  const k = Math.cos(Math.PI * ph);
  X.save();
  if (k > 0) { X.translate(0, hy); X.scale(1, k); X.translate(0, -hy); X.beginPath(); X.rect(x - 1, y - 1, w + 2, h / 2 + 1); X.clip(); face(m, A, hinge); X.fillStyle = `rgba(0,0,0,${(.6 * (1 - k)).toFixed(3)})`; X.fillRect(x - 1, y - 1, w + 2, h / 2 + 1); }
  else { X.translate(0, hy); X.scale(1, -k); X.translate(0, -hy); X.beginPath(); X.rect(x - 1, hy, w + 2, h / 2 + 1); X.clip(); face(m, B, hinge); X.fillStyle = `rgba(0,0,0,${(.4 * (1 + k)).toFixed(3)})`; X.fillRect(x - 1, hy, w + 2, h / 2 + 1); }
  X.restore();
}
function modState(m, t) { let prev = PIC;
  for (const e of m.ev) { if (t < e.t0) break; const q = Math.floor((t - e.t0) / e.dt), n = e.faces.length;
    if (q >= n) { prev = e.faces[n - 1]; continue; } return { from: q ? e.faces[q - 1] : prev, to: e.faces[q], ph: (t - e.t0) / e.dt - q }; }
  return { face: prev }; }
// a wave: cells land left to right between L0 and L1, each stepping every DT through random characters to its own
function wave(cells, L0, L1, nMin, nMax, tMin = -1e9, w = 1) {
  const N = cells.length;
  cells.forEach(([m, fc, firm], i) => { const land = N > 1 ? L0 + (L1 - L0) * i / (N - 1) : L1, last = m.ev[m.ev.length - 1], t0 = Math.max(tMin, last ? last.t0 + last.dt * last.faces.length : -1e9);
    let n = nMin + Math.floor(rnd() * (nMax - nMin + 1)); n = Math.max(1, Math.min(n, Math.floor((land - t0) / DT + 1e-6)));
    const faces = []; for (let q = 0; q < n - 1; q++) faces.push(ch(CHARS[Math.floor(rnd() * CHARS.length)])); faces.push(fc);
    m.ev.push({ t0: land - n * DT, dt: DT, faces, w, firm }); });
}
// board content, as [module id, face] pairs
const splitVal = (value, n) => { const v = value.replace(/(\d)\./g, '$1\u0001').split('').reduce((a, c) => (c === '\u0001' ? (a[a.length - 1] += '.', a) : (a.push(c), a)), []);
  while (v.length < n) v.unshift(' '); return v; };
const rowF = (pre, year, cells, col, value) => { const out = [...year].map((c, i) => [`${pre}y${i}`, ch(c)]);
  for (let i = 0; i < 20; i++) { const k = clamp(cells - i); out.push([`${pre}b${i}`, k > 0 ? bar(+k.toFixed(3), col) : BLANK]); }
  splitVal(value, 3).forEach((c, i) => out.push([`${pre}v${i}`, ch(c)])); return out; };
const lineF = (pre, s) => [...s.padEnd(42)].slice(0, 42).map((c, i) => [`${pre}${i}`, ch(c)]);
// plates on the board's frame, cream on black, flipping like status flaps: the page's status at the header's right end
// (right-aligned to the margin), and DATA beside the rate row's label
const PLATES = [{ right: 1808, y: 258, h: 60, ev: [] }, { x: 1272, y: 766, h: 64, ev: [] }];
const PT = { ILL: 'ILLUSTRATION · NOT OBSERVED PAYMENTS', DATA: 'DATA' }, PFS = 40;
let PW = {};
const plateX = (p, k) => (p.right ? p.right - PW[k] : p.x);
function plateFace(p, k) { if (!k) return; const x = plateX(p, k) * S, y = p.y * S, w = PW[k] * S, h = p.h * S;
  X.save(); X.shadowColor = 'rgba(0,0,0,.7)'; X.shadowBlur = 8 * S; X.shadowOffsetY = 3 * S; X.fillStyle = '#0d0d0d'; X.beginPath(); X.roundRect(x, y, w, h, 7 * S); X.fill(); X.restore();
  X.strokeStyle = FLAPC; X.lineWidth = 2 * S; X.beginPath(); X.roundRect(x + 5 * S, y + 5 * S, w - 10 * S, h - 10 * S, 4 * S); X.stroke();
  X.fillStyle = FLAPC; X.font = `700 ${PFS * S}px Inter`; X.letterSpacing = `${2 * S}px`; X.textAlign = 'left'; X.fillText(PT[k], x + 26 * S, y + h / 2 + .36 * PFS * S); X.letterSpacing = '0px'; }
function plate(p, t) { let prev = null, cur = null, ph = 1;
  for (const e of p.ev) { if (t < e.t) break; const k = (t - e.t) / .2; if (k >= 1) { prev = e.k; continue; } cur = e.k; ph = k; break; }
  if (ph >= 1 || cur === undefined) { plateFace(p, prev); return; }
  const hy = (p.y + p.h / 2) * S, x0 = 0, k = Math.cos(Math.PI * ph);
  const half = (top, k2, fk) => { X.save(); if (k2 !== 1) { X.translate(0, hy); X.scale(1, k2); X.translate(0, -hy); } X.beginPath(); X.rect(x0, top ? 0 : hy, FW, top ? hy : FH); X.clip(); plateFace(p, fk); X.restore(); };
  half(true, 1, cur); half(false, 1, prev);
  if (k > 0) half(true, k, prev); else half(false, -k, cur);
}

export default async function () {
  // BRO.js's own build, read-only: its first 0.65 s are drawn here (window.SFX is set again below, so its sound list is not used)
  const BRO = (await broBuild()).shots[0];
  await PH.load([SPR, P73, HER]); await load2([FAC, ENT]); await load2([ENTR], '.png');
  for (const f of ['800 152px Fraunces', '600 48px Fraunces', '800 260px Fraunces', '600 100px Fraunces', '800 60px Inter', '700 40px Inter', '600 46px Inter', '600 40px Inter', '700 44px Inter', '600 38px Inter', '600 34px Inter']) await document.fonts.load(f);
  const W = (k, w, n = 0) => wfind(k, w, n), We = (k, w, n = 0) => wfindEnd(k, w, n);
  const mt = (font, s) => { X.font = font; X.letterSpacing = '0px'; return X.measureText(s).width; };   // fonts given in layout px
  X.font = `700 ${PFS * S}px Inter`; X.letterSpacing = `${2 * S}px`; PW = { ILL: X.measureText(PT.ILL).width / S + 52, DATA: X.measureText(PT.DATA).width / S + 52 }; X.letterSpacing = '0px';

  // ── timing, all from the words ──
  const tNine = W('c0_01.1', 'nine'), tYrs = W('c0_01.1', 'years'), tJust = W('c0_01.3', 'just'), tSave = W('c0_01.3', 'save'), tDown = W('c0_01.3', 'down'), tPay = W('c0_01.3', 'payment');
  const KS = tJust - .05;                                                       // as built: the pull-out settles .45 s before this
  const tThats = K('c0_02.1').s, tNot = W('c0_02.1', 'not'), tTenth = W('c0_02.1', 'tenth'), tMed = W('c0_02.1', 'median'), tAyear = W('c0_02.1', 'a', 2);
  const t20 = W('c0_02.1', '20%'), tOn = W('c0_02.1', 'on'), t2025 = W('c0_02.1', '2025'), tE02 = K('c0_02.1').e;
  const T19 = K('c0_03.1').s, tQ70 = We('c0_03.1', '1970') - .11, t54 = W('c0_03.1', '5.4') + .12;
  const tYet = K('c0_04.1').s, t1981 = W('c0_04.1', '1981'), tSign = (t1981 + We('c0_04.1', '1981')) / 2, tA4 = W('c0_04.1', 'a'), tSeam = tA4 - .41, tTiles = tA4 - .26;
  const tHeavy = W('c0_04.1', 'heavier'), tPayB = W('c0_04.1', 'payment'), t25b = W('c0_04.1', '2025'), tShare = W('c0_04.1', 'share'), tE04 = K('c0_04.1').e;
  const tMort = K('c0_04.2').s, t14 = W('c0_04.2', '14%');
  const tBut = K('c0_05.1').s, tCost = W('c0_05.1', 'cost'), tBuyers = W('c0_05.1', 'buyers'), tOut = We('c0_05.1', 'income') + .15;
  const T43 = W('c0_05.1', 'model') - .17, tCame = W('c0_05.1', 'came'), tMore = W('c0_05.1', 'more') + .03;
  const tThen = W('c0_06.1', 'then'), HB = W('c0_06.1', 'from') - .1, FULL = tThen + .8;
  const tPage = tBut + .02, tExt = tE02 + .11;

  // ── the line: a cream hairline over the photograph from 4.5 s, navy and full width from "That's", up to y 250 on "For 1970",
  // retracting upward into the brochure's paper from "then" ──
  const tHair = tJust + .05, tHair1 = tPay - .05, WIPE = .4;
  const lineAt = t => t < T19 ? 360 : t < tThen ? lerp(360, 250, out3(ramp(t, T19, T19 + .5))) : 250 * (1 - ease3(ramp(t, tThen, FULL)));
  const bandTop = t => t < tThats ? 360 : 360 * (1 - out3(ramp(t, tThats, tThats + WIPE)));   // the paper wipes in above the hairline
  const doorX = y => Math.min(1920, y * PXY);

  // ── Springville. The pull-out (0 to 3.95 s) now starts at the working copy's native resolution (span .61: 2560 master px
  // from 2560 source px), wider than R1's 1.45x start, and ends where R1 ended (x 0-80 %, y 10-77.5 %). The street then
  // holds. Three cuts on the narration, each a held composition: "A tenth of median household income" (9.85 s) the blue
  // house's gables under the Wasatch Range; "put toward 20% down on the median new home" (12.39 s) its front entrance;
  // "in 2025" (16.09 s) the wide street, its vanishing point under the 2025 door (R1's resting framing, carried to 24.8 s) ──
  const V0 = { u: .5, v: .63, span: .61 }, V1 = { u: .4, v: .4375, span: .8 }, V2 = { u: .6, v: .4375, span: .8 };
  const DA = tThats, CUT1 = W('c0_02.1', 'a', 1) - 2 * FR, CUT2 = W('c0_02.1', 'put') - 2 * FR, CUT3 = W('c0_02.1', 'in', 1) - 2 * FR;
  const vSpring = t => t < DA ? PH.move(V0, V1, ease(ramp(t, 0, KS - .45))) : t < CUT3 ? V1 : V2;
  const CROP = [16, 16, 2560, 960], CROPR = [0, 360, 1920, 720];   // 1:1 at the master, filling the picture below the line
  const springL = t => t >= CUT1 && t < CUT2 ? { n: FAC, src: CROP, rect: CROPR, filter: FS } : t >= CUT2 && t < CUT3 ? { n: ENT, src: CROP, rect: CROPR, filter: FS, patch: { n: ENTR, at: [1168, 318] } } : { n: SPR, v: vSpring(t), filter: FS };
  // 1973: the lower middle of the aerial, the road running up the frame, the full width inside the slide mount
  const C73 = { x0: 22, x1: 1882, y1: 2745 };
  const crop73 = h => { const sw = C73.x1 - C73.x0, sh = sw * h / 1091; return [C73.x0, C73.y1 - sh, sw, sh]; };
  const panel73 = t => -1091 * (1 - out3(ramp(t, T19, T19 + .5)));           // the panel's left edge; it stops at 1091 px
  // Heritage: crops 2560 source px wide (1:1 at the 2560 master)
  const HLANT = [350, 150, 2560, 2560 * 830 / 1920], HSIGN = [350, 2897, 2560, 2560 * 830 / 1920];
  const SIGNC = [(657 - 350) * .75 + (1258 - 657) * .375, 250 + (3285 - 2897) * .75 + (3620 - 3285) * .375];

  function picLayers(t) {
    const L = lineAt(t);
    if (t < T19) return [[springL(t)], { grain: .14, vig: .3 }];
    if (t < tYet) { const px = panel73(t);
      return [[springL(t), { n: P73, src: crop73(1080 - L), rect: [px, L, 1091, 1080 - L], clip: [Math.max(0, px), L, 1091 + Math.min(0, px), 1080 - L], filter: FS }], { grain: .15, vig: .3, edge: px + 1091 }]; }
    if (t < tSign) return [[{ n: HER, src: HLANT, rect: [0, 250, 1920, 830], filter: FH8 }], { grain: .2, vig: .34 }];
    if (t < tOut - .2) return [[{ n: HER, src: HSIGN, rect: [0, 250, 1920, 830], filter: FH8 }], { grain: .2, vig: .34 }];
    return [[{ n: SPR, v: V2, filter: FS }], { grain: .14, vig: .3, bro: true }];
  }
  const broRectAt = t => { const k = ease3(ramp(t, tThen, FULL)), L = lineAt(t); return [0, L, lerp(1455, 1920, k), 1080 - L]; };
  function drawPics(ctx, t, f) {
    const [layers, o] = picLayers(t); pics(ctx, layers, { ...o, f });
    if (o.edge != null && o.edge > 0) { const ex = o.edge * S, L = lineAt(t) * S, g = ctx.createLinearGradient(ex, 0, ex + 16 * S, 0);   // the print's edge over the street
      g.addColorStop(0, 'rgba(0,0,0,.38)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(ex, L, 16 * S, FH - L); }
    if (o.bro) { const r = broRectAt(t); broRect(ctx, r, f);
      const ex = r[0] + r[2]; if (ex < 1919) { const g = ctx.createLinearGradient(ex * S, 0, (ex + 16) * S, 0); g.addColorStop(0, 'rgba(0,0,0,.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(ex * S, r[1] * S, 16 * S, FH); } }
  }

  // ── the board's choreography ──
  const R = id => MID[id];
  // in: from the sign outward in 0.6 s, each tile turning over in 0.15 s
  const DMAX = Math.max(...MODS.map(m => Math.hypot(m.x + m.w / 2 - SIGNC[0], m.y + m.h / 2 - SIGNC[1])));
  MODS.forEach(m => m.ev.push({ t0: tTiles + .45 * Math.hypot(m.x + m.w / 2 - SIGNC[0], m.y + m.h / 2 - SIGNC[1]) / DMAX, dt: .15, faces: [BLANK], w: .35 }));
  const H1 = lineF('h0_', 'MONTHLY PAYMENT'), H2 = lineF('h1_', 'SHARE OF MEDIAN HOUSEHOLD INCOME'), H1b = lineF('h0_', 'PRICE IN YEARS OF INCOME'), H2b = lineF('h1_', '');
  const R1 = rowF('r1', '1981', 16.4, 'red', '41%'), R2 = rowF('r2', '2025', 11.2, 'cream', '28%'), R1b = rowF('r1', '1981', 14.4, 'red', '3.6'), R2b = rowF('r2', '2025', 19.2, 'cream', '4.8');
  const LAB = [...'AVERAGE MORTGAGE RATE · 1981'].map((c, i) => [`l${i}`, ch(c)]), V3 = [...'14%+'].map((c, i) => [`r3v${i}`, ch(c)]);
  const cells = F => F.map(([id, fc]) => [R(id), fc, false]);
  const nonBlank = F => cells(F).filter(([m, fc]) => fc.k !== 'blank');
  const firmLast = cs => { cs.slice(-3).forEach(c => { if (c[1].k === 'ch') c[2] = true; }); return cs; };
  // page 1: both header lines land with the 1981 row on "payment" (29.05 s), so 41% is never read without its denominator
  wave(nonBlank(H1), tHeavy + .25, tPayB - .12, 3, 5, tHeavy);
  wave(nonBlank(H2), tHeavy + .32, tPayB - .02, 3, 5, tHeavy);
  wave(firmLast(nonBlank(R1)), tHeavy + .3, tPayB + .04, 3, 5, tHeavy);
  wave(firmLast(nonBlank(R2)), t25b + .26, t25b + .71, 3, 5, t25b);
  wave(nonBlank(LAB), tMort + .25, tMort + 1.05, 3, 5, tMort);
  wave(cells(V3).map(c => [c[0], c[1], true]), t14 - .21, t14, 3, 5, t14 - .55);
  // "But": the header and rows 1 and 2 turn in one wave (every module, the longest cascade of the opening); row 3 stays.
  // Task #98: the 41% and 28% value modules flap to blank first (one flap each, 39.33-39.53 s, before the first module of
  // the new header lands at 39.55 s), so no outgoing percentage is ever read under "PRICE IN YEARS OF INCOME". Pushed
  // directly (no rnd() draws), so every other module's faces and timings are exactly R2's
  ['r1v0', 'r1v1', 'r1v2', 'r2v0', 'r2v1', 'r2v2'].forEach((id, i) => R(id).ev.push({ t0: tPage + .08 + .04 * i - DT, dt: DT, faces: [BLANK], w: 1.15 }));
  wave(cells(H1b), tPage + .3, tPage + .85, 3, 6, tPage, 1.15);
  wave(cells(H2b), tPage + .35, tPage + .9, 3, 6, tPage, 1.15);
  wave(firmLast(cells(R1b)), tPage + .4, tCost + .23, 3, 6, tPage, 1.15);
  wave(firmLast(cells(R2b)), tPage + .75, tBuyers + .09, 3, 6, tPage, 1.15);
  // out: every tile turns to the picture behind it, left to right, then the seams fade
  MODS.forEach(m => m.ev.push({ t0: tOut + .45 * (m.x + m.w / 2) / 1920, dt: .15, faces: [PIC], w: .3 }));
  PLATES[0].ev.push({ t: tHeavy + .19, k: 'ILL' }, { t: tPage, k: 'DATA' }, { t: tOut + .01, k: null });
  PLATES[1].ev.push({ t: tMort, k: 'DATA' }, { t: tOut + .01, k: null });
  // sound of the board: one flap sound per 25 ms at most (a ripple, not a roar), louder as more flaps land together; the
  // last character of each value lands firmer. The flip on "But" moves the most flaps and is the loudest; in and out are softer
  { const bins = new Map();
    for (const m of MODS) for (const e of m.ev) e.faces.forEach((fc, q) => { const tl = e.t0 + (q + .75) * e.dt, b = Math.round(tl / .025); const o = bins.get(b) || { t: b * .025, s: 0 }; o.s += e.w; bins.set(b, o);
      if (e.firm && q === e.faces.length - 1) SFX.push({ t: tl, kind: 'flapfirm', gain: 1 }); });
    for (const p of PLATES) for (const e of p.ev) SFX.push({ t: e.t + .15, kind: 'flap', gain: .6 });
    for (const o of bins.values()) SFX.push({ t: o.t, kind: 'flap', gain: +Math.min(1, .25 + .2 * Math.log2(1 + o.s)).toFixed(3) }); }
  const boardOn = t => t >= tSeam && t < tOut + .8;

  function drawBoard(t, f) {
    const seamA = ramp(t, tSeam, tSeam + .12), outA = ramp(t, tOut + .6, tOut + .8), pre = t < tTiles + .7;
    const needOff = t < tTiles + .7 || t >= tOut - .05;
    if (needOff) drawPics(OX, t < tTiles + .7 ? tSeam : t, f);
    X.save(); X.globalCompositeOperation = 'source-over'; X.globalAlpha = 1; X.filter = 'none';
    if (needOff) X.drawImage(OFF, 0, 0);
    X.drawImage(BBG, 0, BY0 * S);
    const hinge = pre ? seamA : 1 - outA;
    for (const m of MODS) { const st = modState(m, t);
      if (st.face) { if (st.face.k !== 'blank') face(m, st.face, hinge); } else flap(m, st.from, st.to, st.ph, hinge); }
    for (const p of PLATES) plate(p, t);
    if (t < tTiles) { X.globalAlpha = 1 - seamA; X.drawImage(OFF, 0, BY0 * S, FW, FH - BY0 * S, 0, BY0 * S, FW, FH - BY0 * S); }
    if (outA > 0) { X.globalAlpha = outA; X.drawImage(OFF, 0, BY0 * S, FW, FH - BY0 * S, 0, BY0 * S, FW, FH - BY0 * S); }
    X.restore();
  }

  // ── sound: one bed per place, the door latch (a new synthesized kind), paper, stamps, flaps ──
  const BED = { spring: 1.4, aerial: 1.4, road: 1.4, board: 1.4 };   // beds near -40 dBFS RMS in the mix
  SFX.push({ t: 0, kind: 'room', world: 'site_morning', until: T19, gain: BED.spring }, { t: T19, kind: 'room', world: 'aerial73', until: tYet, gain: BED.aerial },
    { t: tYet, kind: 'room', world: 'road82', until: tSeam, gain: BED.road }, { t: tSeam, kind: 'room', world: 'board', until: T43, gain: BED.board },
    { t: T43, kind: 'room', world: 'site_morning', until: HB, gain: BED.spring });
  SFX.push({ t: tPay, kind: 'latch', gain: 1 }, { t: t54, kind: 'latch', gain: 1 }, { t: tCame, kind: 'latch', gain: 1 });
  SFX.push({ t: tThats, kind: 'paper', dur: WIPE + .1, gain: .7 }, { t: T19, kind: 'paper', dur: .55, gain: .7 }, { t: tThen, kind: 'paper', dur: .8, gain: .6 });
  SFX.push({ t: tNot, kind: 'stamp', gain: .25 }, { t: t20 + 4 * FR, kind: 'stamp', gain: .25 }, { t: tMore, kind: 'stamp', gain: .25 });
  SFX.push({ t: tYet, kind: 'cut_soft', gain: .6 }, { t: tSign, kind: 'cut_soft', gain: .5 });
  SFX.push({ t: CUT1, kind: 'cut_soft', gain: .35 }, { t: CUT2, kind: 'cut_soft', gain: .35 }, { t: CUT3, kind: 'cut_soft', gain: .35 });   // the three held compositions

  // ── ink ──
  const inkA = (t, t0, t1) => (t0 == null ? 1 : clamp((t - t0) / PRINT)) * (t1 == null ? 1 : 1 - clamp((t - t1) / (6 * FR)));
  const redA = (t, t0, t1) => inkA(t, t0 + 3 * FR, t1);
  const redOff = (t, t0) => { const k = out3(clamp((t - t0 - 3 * FR) / PRINT)); return [lerp(2.2, 0, k), lerp(1.6, 0, k)]; };   // the red plate settles exactly into register
  const T = (x, y, s, o = {}) => `<text x="${x.toFixed(1)}" y="${y.toFixed(1)}" style="white-space:pre" font-family="${o.ff || 'Inter'}" font-weight="${o.fw || 600}" font-size="${o.fs || 40}" fill="${o.fill || NAVY}"${o.anchor ? ` text-anchor="${o.anchor}"` : ''}${o.ls ? ` letter-spacing="${o.ls}"` : ''} opacity="${(o.a ?? 1).toFixed(3)}">${s}</text>`;
  const Ts = (x, y, parts, o = {}) => `<text x="${x}" y="${y}" style="white-space:pre" font-family="Inter" font-weight="${o.fw || 600}" font-size="${o.fs || 40}" fill="${o.fill || NAVY}">${parts.map(([s, a]) => `<tspan fill-opacity="${a.toFixed(3)}">${s}</tspan>`).join('')}</text>`;
  const svg = (body, mul, extra = '') => body ? `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;overflow:visible${mul ? ';mix-blend-mode:multiply' : ''}${extra}">${body}</svg>` : '';
  // the brochure's door, in brick red, 56 x 100, standing on the line with its outer edge at x; a navy lintel prints first
  function door(xo, L, t, t0, t1) { const a = redA(t, t0, t1), n = inkA(t, t0 - 3 * FR, t1); if (n <= .001) return '';
    const x = xo - 56, y = L - 100, [dx, dy] = redOff(t, t0);
    return `<rect x="${x}" y="${y - 6.5}" width="56" height="4.5" fill="${NAVY}" opacity="${n.toFixed(3)}"/>
      <g opacity="${a.toFixed(3)}" transform="translate(${dx.toFixed(2)} ${dy.toFixed(2)})"><rect x="${x}" y="${y}" width="56" height="100" fill="${RED}"/>
      <g fill="none" stroke="${PAPER}" stroke-width="2.6"><rect x="${x + 9.6}" y="${y + 10}" width="36.8" height="33.3"/><rect x="${x + 9.6}" y="${y + 50}" width="36.8" height="40"/></g>
      <circle cx="${x + 47.2}" cy="${y + 50}" r="3.2" fill="${PAPER}"/></g>`; }
  // a year tab: a navy plate, the year knocked out in paper
  const ytab = (x, y, s, a) => a > .001 ? `<g opacity="${a.toFixed(3)}"><rect x="${x}" y="${y}" width="108" height="40" rx="3" fill="${NAVY}"/>${T(x + 54, y + 31, s, { fw: 800, fs: 34, fill: PAPER, anchor: 'middle' })}</g>` : '';
  // the figure and its door: the numeral, then "years" over the year tab, immediately left of the door
  const NW = { '9.5': mt('800 152px Fraunces', '9.5'), '5.4': mt('800 152px Fraunces', '5.4'), '7.2': mt('800 152px Fraunces', '7.2') }, YW = Math.max(mt('600 48px Fraunces', 'years'), 108);
  const lock = (yrs, L) => { const R = doorX(yrs) - 56 - 16, sx = R - YW, nx = sx - 12 - NW[yrs.toFixed(1)], b = L - 7; return { nx, sx, b }; };
  function lockup(yrs, year, L, t, t0, t1) { const a = inkA(t, t0, t1); if (a <= .001) return ''; const p = lock(yrs, L), num = yrs.toFixed(1);
    return T(p.nx, p.b, num, { ff: 'Fraunces', fw: 800, fs: 152, a }) + T(p.sx, p.b - 54, 'years', { ff: 'Fraunces', fw: 600, fs: 48, a }) + ytab(p.sx, p.b - 38, year, a); }
  // chips, credits and tabs
  const KC = { MD: ['#7b5ea7', 'Model'], IL: ['#8a6a4a', 'Illustration'], M: ['#1f7a78', 'Data'], PH: ['#6e5a3c', ''] };
  const chip = (k, a, txt) => `<div class="bdg" style="font-size:34px;padding:10px 20px 10px 12px;gap:13px;opacity:${a.toFixed(3)}"><i style="background:${KC[k][0]};width:15px;height:34px"></i>${txt || KC[k][1]}</div>`;
  const chipRow = (list, dy = 0) => `<div style="position:absolute;left:72px;top:${18 + dy}px;display:flex;gap:14px">${list.join('')}</div>`;
  const tab = (x, L, l1, l2, a) => a > .001 ? `<div style="position:absolute;left:${x.toFixed(1)}px;top:${(L + 2).toFixed(1)}px;opacity:${a.toFixed(3)};background:${PAPER};color:${NAVY};font:600 34px/1.24 Inter;padding:8px 18px 10px;border-radius:0 0 8px 8px;box-shadow:0 5px 14px rgba(0,0,0,.32);white-space:nowrap">${l1}<br>${l2}</div>` : '';
  const SPRC = ['Photograph · Springville, Utah · 2022', 'Carol M. Highsmith · Library of Congress'];
  const C73T = ['Photograph · near the Potomac River · April 1973', 'John Neubauer · DOCUMERICA (EPA) · National Archives'];
  const HERC = ['Photograph · Winchester, Va. · 1982', 'Heritage Savings and Loan · John Margolies · Library of Congress'];
  const SRC1 = 'Census Bureau: CPS ASEC H-5; New Residential Sales', SRC2 = 'Calculated: 20% down, 30-year fixed at the year’s average rate (FHFA MIRS); Census CPS ASEC H-5',
    SRC3 = 'FHFA, Monthly Interest Rate Survey, Table 10', SRC4 = 'Census Bureau: New Residential Sales; CPS ASEC H-5', SRC5 = 'Model: 20% down ÷ 10% of median household income a year';
  const QA1 = 'not real savings · not an observed average', QA2 = 'same model · 1970 prices and pay', QB = 'no interest · prices and pay held still';
  // the hero: the opening 9.5 as built (Fraunces 800, 260 px, "years" 100 px), about 100 px higher; it travels to its door on "For 1970"
  const HX = 76, HB0 = 272, HYX = HX + mt('800 260px Fraunces', '9.5') + 22;
  const hero = t => { const k = out3(ramp(t, T19 + .12, T19 + .62)), p = lock(9.5, lineAt(t));   // travels once the terms have cleared
    return { nx: lerp(HX, p.nx, k), nb: lerp(HB0, p.b, k), nf: lerp(260, 152, k), yx: lerp(HYX, p.sx, k), yb: lerp(HB0, p.b - 54, k), yf: lerp(100, 48, k), tx: lerp(1812, p.sx, k), ty: lerp(206, p.b - 38, k) }; };

  // the band's text rows (7.3 to 24.8 s): row A (baseline 58) the chip, then the qualifier; row B (110) the second
  // qualifier; the two model terms at 178 and 236 beside the hero; the Census source as a two-line block right-aligned at
  // 1848 on rows A and B. It prints at 7.07 s over the photograph (cream, on a scrim) and the paper re-inks it navy
  const tSrc = tThats - .2, tCred = tSrc - .22;
  const SRC1L = ['Census Bureau: CPS ASEC H-5;', 'New Residential Sales'], SRC2L = ['Calculated: 20% down, 30-year fixed at the year’s', 'average rate (FHFA MIRS); Census CPS ASEC H-5'];
  const src1 = (fill, a) => T(1848, 58, SRC1L[0], { fs: 38, anchor: 'end', fill, a }) + T(1848, 110, SRC1L[1], { fs: 38, anchor: 'end', fill, a });

  function ov(t) {
    const L = lineAt(t), bt = bandTop(t), onPaper = t >= tThats;
    let B = '', N = '', M = '', H = '';   // B: html behind the ink, N: ink over the photograph (normal), M: ink on paper (multiply), H: html
    // ── 0 to 24.79 s: Springville, then 1973 beside it ──
    if (t < tYet) {
      const a = vis(t, tNine - .1), yA = vis(t, tYrs - .12), rise = 12 * (1 - a), h = hero(t), sA = inkA(t, tSrc);
      // the hook, over the photograph, in cream (as built); the paper re-inks it navy where it stands as the wipe passes
      if (bt > .5) {
        B += `<div style="position:absolute;left:0;top:0;width:1150px;height:${bt.toFixed(1)}px;opacity:${a.toFixed(3)};background:linear-gradient(90deg,rgba(10,14,22,.62),rgba(10,14,22,.38) 55%,rgba(10,14,22,0));-webkit-mask-image:linear-gradient(180deg,#000 0,#000 ${(bt - 150).toFixed(0)}px,transparent ${bt.toFixed(0)}px)"></div>`;
        const sr = ramp(t, tSrc - .12, tSrc + .1), sh2 = Math.min(bt, 190);
        if (sr > .001) B += `<div style="position:absolute;right:0;top:0;width:1060px;height:${sh2.toFixed(1)}px;opacity:${sr.toFixed(3)};background:linear-gradient(270deg,rgba(10,14,22,.66),rgba(10,14,22,.42) 60%,rgba(10,14,22,0));-webkit-mask-image:linear-gradient(180deg,#000 0,#000 ${(sh2 - 50).toFixed(0)}px,transparent ${sh2.toFixed(0)}px)"></div>`;
        const sh = 'filter:drop-shadow(0 4px 16px rgba(8,12,20,.6))', clip = `<clipPath id="ab"><rect x="0" y="0" width="1920" height="${bt.toFixed(1)}"/></clipPath>`;
        let c = T(HX, HB0 + rise, '9.5', { ff: 'Fraunces', fw: 800, fs: 260, fill: CREAM, a }) + T(HYX, HB0 + rise, 'years', { ff: 'Fraunces', fw: 600, fs: 100, fill: CREAM, a: a * yA });
        c += Ts(82, 336, [['years of saving', inkA(t, tSave)], [' for a down payment ·', inkA(t, tDown)], [' 2025', inkA(t, tYrs + .3)]], { fill: CREAM });
        if (t >= tHair) c += `<rect x="${HYX + 6}" y="359" width="${((1920 - HYX - 6) * ease(ramp(t, tHair, tHair1))).toFixed(1)}" height="3" fill="${CREAM}" opacity="${(1 - ramp(t, tThats, tThats + .15)).toFixed(3)}"/>`;
        if (sA > .001) c += src1(CREAM, sA);
        N += `<defs>${clip}</defs><g clip-path="url(#ab)" style="${sh}">${c}</g>`;
      }
      if (onPaper) {
        const below = `<clipPath id="bl"><rect x="0" y="${bt.toFixed(1)}" width="1920" height="1080"/></clipPath>`, k = out3(ramp(t, T19 + .12, T19 + .62)), out19 = T19 - .08;
        let c = T(h.nx, h.nb, '9.5', { ff: 'Fraunces', fw: 800, fs: h.nf }) + T(h.yx, h.yb, 'years', { ff: 'Fraunces', fw: 600, fs: h.yf });
        c += Ts(82, 336, [['years of saving for a down payment · 2025', inkA(t, null, out19)]]);
        c += src1(NAVY, sA);
        M += `<defs>${below}</defs><g clip-path="url(#bl)">${c}</g>`;
        M += `<rect x="0" y="${(L - 2).toFixed(1)}" width="1920" height="4" fill="${NAVY}" opacity="${ramp(t, tThats, tThats + .15).toFixed(3)}"/>`;
        if (bt < 262) M += door(1920, L, t, tPay);
        // the model's two terms beside the hero (cleared on "For 1970"); the qualifiers on rows A and B
        M += Ts(812, 178, [['saving 10%', inkA(t, tTenth, out19)], [' of median household income', inkA(t, tMed, out19)], [' a year', inkA(t, tAyear, out19)]], { fw: 700, fs: 44 });
        M += Ts(812, 236, [['goal: 20% down', inkA(t, t20, out19)], [' on the median new home', inkA(t, tOn, out19)]], { fw: 700, fs: 44 });
        M += T(260, 58, QA1, { fs: 46, a: inkA(t, tNot, tQ70) }) + T(260, 58, QA2, { fs: 46, a: inkA(t, tQ70 + 2 * FR) }) + T(540, 110, QB, { fs: 46, a: inkA(t, tExt) });
        M += ytab(h.tx, h.ty + (L - 360) * (1 - k), '2025', inkA(t, t2025));
        // 1970: the second door at the photograph's edge, on "5.4"
        M += door(doorX(5.4), L, t, t54) + lockup(5.4, '1970', L, t, t54);
      }
      H += chipRow([chip('MD', vis(t, .4))]);
      // the credit: as chips at the top right from the first frame; just before the source prints (6.85 s) it moves to a
      // paper tab hanging from the line at the left edge of each photograph
      const cA = 1 - ramp(t, tCred, tCred + .2);
      if (cA > .001) H += `<div style="position:absolute;right:72px;top:18px;display:flex;flex-direction:column;align-items:flex-end;gap:8px;opacity:${cA.toFixed(3)}">${chip('PH', 1, SPRC[0])}
        <div class="credit" style="position:static;font:600 34px/1.2 Inter;padding:8px 16px;max-width:none">${SPRC[1]}</div></div>`;
      const px = panel73(t);
      H += tab(Math.max(24, px + 1091 + 14), L, SPRC[0], SPRC[1], inkA(t, tCred));
      if (t >= T19) H += tab(px + 24, L, C73T[0], C73T[1], 1);
    }
    // ── 24.79 to 42.6 s: Heritage, then the board. Sources right-aligned at 1848, 38 px: the calculation (two lines) while
    // page 1 is up; FHFA for the rate row from 34.7 s to the end of the board; Census for page 2 above it from 39.2 s ──
    else if (t < tOut) {
      M += `<rect x="0" y="248" width="1920" height="4" fill="${NAVY}"/>`;
      M += T(76, 243, '1981', { ff: 'Fraunces', fw: 800, fs: 160, a: inkA(t, t1981) });
      const a2 = inkA(t, tA4, tBut - .25);
      if (t >= tA4 && a2 > .001) M += T(1848, 58, SRC2L[0], { fs: 38, anchor: 'end', a: a2 }) + T(1848, 104, SRC2L[1], { fs: 38, anchor: 'end', a: a2 });
      if (t >= tE04 + .19) M += T(1848, 150, SRC3, { fs: 38, anchor: 'end', a: inkA(t, tE04 + .19) });
      if (t >= tBut - .03) M += T(1848, 104, SRC4, { fs: 38, anchor: 'end', a: inkA(t, tBut - .03) });
      H += chipRow([chip('IL', vis(t, tSeam)), chip('M', vis(t, tMort))]);
      H += tab(24, 250, HERC[0], HERC[1], 1 - clamp((t - tA4 - .34) / (6 * FR)));
    }
    // ── 42.6 to 49.6 s: the brochure under the 1981 door, Springville under 2025; then the brochure takes the frame ──
    else {
      const up = t < tThen ? 0 : 250 - L, g = up ? ` transform="translate(0 ${(-up).toFixed(1)})"` : '';
      let c = `<rect x="0" y="248" width="1920" height="4" fill="${NAVY}"/>`;
      c += T(76, 243, '1981', { ff: 'Fraunces', fw: 800, fs: 160, a: 1 - clamp((t - tOut) / (6 * FR)) });
      c += door(1920, 250, t, T43) + lockup(9.5, '2025', 250, t, T43);
      c += door(doorX(7.2), 250, t, tCame) + lockup(7.2, '1981', 250, t, tCame);
      const bA = inkA(t, tMore);
      if (bA > .001) c += `<g opacity="${bA.toFixed(3)}"><path d="M${doorX(7.2) - 28} 146 V118 H${1892} V146" fill="none" stroke="${NAVY}" stroke-width="4"/>${T((doorX(7.2) - 28 + 1892) / 2, 104, 'more than 2 years sooner', { anchor: 'middle' })}</g>`;
      c += T(76, 108, SRC5, { fs: 38, a: inkA(t, T43, tThen) }) + T(1848, 58, `${SPRC[0]} · ${SPRC[1]}`, { fs: 34, anchor: 'end', a: inkA(t, tOut) });   // with the photograph's return
      if (t < FULL) M += `<g${g}>${c}</g>`;   // gone with the band once the brochure holds the frame
      // the Illustration chip never leaves: it holds its place while the band rises, settles to the brochure's chip size and
      // place (48.25-48.65 s) and hands over to BRO.js's own badge there (48.57-48.72 s); the Model chip rides up with the band
      const kM = ease(ramp(t, tThen + .3, tThen + .7)), kX = ramp(t, tThen + .62, tThen + .77);
      if (kX < 1) H += `<div style="position:absolute;left:72px;top:${lerp(18, 56, kM).toFixed(2)}px;transform:scale(${lerp(1, 30 / 34, kM).toFixed(4)});transform-origin:0 0;opacity:${(1 - kX).toFixed(3)};display:flex">${chip('IL', 1)}</div>`;
      H += chipRow([chip('IL', 0), t < T43 ? chip('M', 1 - ramp(t, tOut, tOut + .2)) : chip('MD', vis(t, T43, tThen))], -up);
      if (kX > 0) H += badges(['IL'], kX);
    }
    if (!onPaper || bt >= 262) N += door(1920, 360, t, tPay);
    return B + svg(N, false) + svg(M, true) + H;
  }

  const shot = { id: 'opening', t0: -1, t1: HB, world: null,
    frame(t, f) {
      if (t >= FULL) { showBro(BR.STATE0, { u: .5, v: .5, span: 1 }, f, {}); return {}; }
      CV.style.opacity = 1;
      if (t < tThats) PH.draw([{ n: SPR, v: vSpring(t), filter: FS }], { f, grain: .14, vig: .3 });
      else if (boardOn(t)) drawBoard(t, f);
      else drawPics(X, t, f);
      if (t >= tThats) { const L = lineAt(t); band(X, t < tOut ? bandTop(t) : 0, L, t >= tThen ? 250 - L : 0); }
      return {};
    },
    ov };
  // 49.6 to 50.25 s: BRO.js's own frames, with the Illustration chip held at full strength while BRO.js's fades in
  const handoff = { id: 'handoff', t0: HB, t1: HB + .65, world: null, frame: (t, f) => BRO.frame(t, f), ov: t => badges(['IL'], 1) };
  window.SFX = SFX;
  window.OPN = { lineAt, bandTop, doorX, lock, T: { tPay, t54, tCame, tMore, T19, tYet, tSeam, tTiles, tPage, tOut, T43, tThen, FULL, HB, CUT1, CUT2, CUT3, tSrc } };
  return { shots: [shot, handoff] };
}
