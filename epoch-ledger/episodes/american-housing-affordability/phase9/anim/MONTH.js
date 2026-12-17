// Act 2 · Sequence H "The month" (274.62 to 328.75 s): one hallway wall in three era finishes (1970 wallpaper, 1981
// wood paneling, 2025 plain paint), each with that era's April. The share of the month's household income that goes to
// principal and interest (research model, payment illustration: 20% down, 30-year loan) is marked off day by day in each
// era's own hand: pencil (1970), red felt-tip (1981), highlighted cells on a tablet (2025). April has 30 days and the
// income is spread evenly over them (disclosed). The front door stands at the end of the hall.
import { THREE, world, postChain, camPath, wfind, badges, credit, vis, proj, sm, ramp, clamp, lerp, V, ease, out3, settle } from '../../phase7/anim/rt.js';
import { woodTex } from '../../phase6b/keyframes/lib.js';
import { ctex, speckle, mottle, mesh, box, card, fig, small, csv, rng } from './a2lib.js';

const DAYS = 30;
// draw an April on a canvas: o = {year, dow1, kind: 'print70'|'kitchen81'|'tablet25', n (days marked, fractional)}
function drawApril(x, W, H, o) {
  const tab = o.kind === 'tablet25';
  x.fillStyle = tab ? '#fbfbfd' : o.kind === 'print70' ? '#efe6d2' : '#f5efe2'; x.fillRect(0, 0, W, H);
  if (!tab) speckle(x, W, H, { n: 9000, amp: 8, size: 1.4, seed: o.year });
  let gy0;
  if (tab) {
    x.fillStyle = '#1b1f27'; x.font = '700 64px Inter'; x.textBaseline = 'alphabetic'; x.fillText('April', 56, 104); x.fillStyle = '#8a8f99'; x.font = '500 64px Inter'; x.fillText('2025', 250, 104);
    gy0 = 150;
  } else {
    // the picture (printed, halftone feel)
    const ph = H * .44, pad = 34;
    x.save(); x.beginPath(); x.rect(pad, pad, W - pad * 2, ph - pad); x.clip();
    const g = x.createLinearGradient(0, pad, 0, ph); const sky = o.kind === 'print70' ? ['#9cc0c9', '#e7d9b4'] : ['#7fa6c9', '#f0d7b0'];
    g.addColorStop(0, sky[0]); g.addColorStop(1, sky[1]); x.fillStyle = g; x.fillRect(0, 0, W, ph);
    const hill = (y0, amp, col, f) => { x.fillStyle = col; x.beginPath(); x.moveTo(0, ph); for (let i = 0; i <= 40; i++) { const xx = i / 40 * W; x.lineTo(xx, y0 + Math.sin(i / 40 * Math.PI * f + y0) * amp); } x.lineTo(W, ph); x.fill(); };
    if (o.kind === 'print70') { hill(ph * .62, 26, '#9aa66a', 2.2); hill(ph * .76, 18, '#7d8f4c', 3.1);
      x.fillStyle = '#5b4a33'; x.fillRect(W * .68, ph * .48, 10, ph * .3); x.fillStyle = '#e7b9c4'; for (let i = 0; i < 70; i++) { const a = i * 2.39, r = 8 + (i % 9) * 6; x.globalAlpha = .7; x.beginPath(); x.arc(W * .68 + 5 + Math.cos(a) * r * 1.4, ph * .45 + Math.sin(a) * r, 11, 0, 7); x.fill(); } x.globalAlpha = 1; }
    else { hill(ph * .66, 22, '#8fae5e', 1.7); hill(ph * .8, 14, '#6f9246', 2.6);
      x.fillStyle = '#9c3b2c'; x.fillRect(W * .2, ph * .5, W * .2, ph * .22); x.fillStyle = '#6b2a20'; x.beginPath(); x.moveTo(W * .18, ph * .5); x.lineTo(W * .3, ph * .36); x.lineTo(W * .42, ph * .5); x.fill();
      x.fillStyle = '#f1e6cf'; x.fillRect(W * .28, ph * .6, W * .04, ph * .12); }
    // halftone screen
    x.globalAlpha = .12; x.fillStyle = '#000'; for (let yy = 0; yy < ph; yy += 7) for (let xx = (yy / 7 % 2) * 3.5; xx < W; xx += 7) { x.beginPath(); x.arc(xx, yy, 1.6, 0, 7); x.fill(); } x.globalAlpha = 1;
    x.restore();
    x.fillStyle = o.kind === 'print70' ? '#7a3b1d' : '#1f3d6b'; x.textAlign = 'center';
    x.font = o.kind === 'print70' ? '800 88px Fraunces' : '700 80px Inter'; x.fillText(o.kind === 'print70' ? `APRIL ${o.year}` : `April ${o.year}`, W / 2, ph + 92); x.textAlign = 'left';
    gy0 = ph + 120;
  }
  const pad = tab ? 40 : 40, cw = (W - pad * 2) / 7, hdr = tab ? 54 : 50, rh = (H - gy0 - hdr - (tab ? 30 : 40)) / 5;
  const DN = ['S', 'M', 'T', 'W', 'T', 'F', 'S'];
  x.font = tab ? '600 34px Inter' : '700 34px Inter'; x.fillStyle = tab ? '#8a8f99' : '#4a3a2a'; x.textAlign = 'center';
  DN.forEach((d, i) => x.fillText(d, pad + cw * (i + .5), gy0 + 38)); x.textAlign = 'left';
  const top = gy0 + hdr;
  if (!tab) { x.strokeStyle = 'rgba(60,45,30,.45)'; x.lineWidth = 2; for (let r = 0; r <= 5; r++) { x.beginPath(); x.moveTo(pad, top + r * rh); x.lineTo(W - pad, top + r * rh); x.stroke(); } for (let c = 0; c <= 7; c++) { x.beginPath(); x.moveTo(pad + c * cw, top); x.lineTo(pad + c * cw, top + 5 * rh); x.stroke(); } }
  const R = rng(o.year * 7 + 1), cell = d => { const i = o.dow1 + d - 1; return [pad + (i % 7) * cw, top + Math.floor(i / 7) * rh]; };
  const full = Math.floor(o.n + 1e-6), frac = o.n - full;
  for (let d = 1; d <= DAYS; d++) {
    const [cx, cy] = cell(d);
    if (tab) { const on = d <= full, part = d === full + 1 && frac > .01;
      if (on || part) { x.fillStyle = '#3d6fd6'; const ww = on ? cw - 10 : (cw - 10) * frac; x.beginPath(); x.roundRect(cx + 5, cy + 6, ww, rh - 12, 16); x.fill(); }
      x.font = '600 40px Inter'; x.fillStyle = d <= full ? '#ffffff' : '#1b1f27'; x.textAlign = 'center'; x.fillText(String(d), cx + cw / 2, cy + rh / 2 + 14); x.textAlign = 'left'; continue; }
    x.font = o.kind === 'print70' ? '600 40px Fraunces' : '700 38px Inter'; x.fillStyle = '#2a2018'; x.fillText(String(d), cx + 12, cy + 44);
    const mark = (k) => { // k = share of the day (1 = whole)
      if (o.kind === 'kitchen81') { x.strokeStyle = 'rgba(196,28,30,.88)'; x.lineWidth = cw * .075; x.lineCap = 'round';
        if (k >= .999) { for (const [a, b, c2, e] of [[.14, .16, .86, .86], [.86, .14, .14, .86]]) { x.beginPath(); x.moveTo(cx + a * cw + (R() - .5) * 6, cy + b * rh); x.quadraticCurveTo(cx + .5 * cw + (R() - .5) * 14, cy + .5 * rh + (R() - .5) * 14, cx + c2 * cw, cy + e * rh); x.stroke(); } }
        else { x.save(); x.beginPath(); x.rect(cx, cy, cw * k, rh); x.clip(); x.lineWidth = cw * .05; for (let s = -rh; s < cw; s += cw * .14) { x.beginPath(); x.moveTo(cx + s, cy + rh * .92); x.lineTo(cx + s + rh * .8, cy + rh * .1); x.stroke(); } x.restore(); } }
      else { x.strokeStyle = 'rgba(48,48,54,.9)'; x.lineCap = 'round';   // a soft pencil, pressed hard: heavy enough to read on a phone
        if (k >= .999) { const e = (R() - .5) * 8; for (const [lw, o] of [[cw * .06, 0], [cw * .025, 3]]) { x.lineWidth = lw; x.beginPath(); x.moveTo(cx + cw * .12 + o, cy + rh * .88); x.lineTo(cx + cw * .9 + e + o, cy + rh * .14); x.stroke(); } }
        else { x.save(); x.beginPath(); x.rect(cx, cy, cw * k, rh); x.clip(); x.lineWidth = 3.5; for (let s = -rh; s < cw; s += 10) { x.beginPath(); x.moveTo(cx + s, cy + rh); x.lineTo(cx + s + rh, cy); x.stroke(); } x.restore(); } } };
    if (d <= full) mark(1); else if (d === full + 1 && frac > .01) mark(frac);
  }
}

export default async function build() {
  const hh = Object.fromEntries((await csv('model_2b_household_series_1967_2025.csv')).map(r => [r.year, r]));
  const SH = { 1970: hh[1970].pi_share_hh_pct, 1981: hh[1981].pi_share_hh_pct, 2025: hh[2025].pi_share_hh_pct };
  const ND = y => SH[y] / 100 * DAYS;                       // marked days

  const w = await world({ fov: 34, exposure: 1.0, envIntensity: .18 });
  const S = w.scene; S.background = new THREE.Color('#120f0c');
  // floor: one continuous oak floor
  const oak = woodTex('#9a7650', { seed: 12, rep: [6, 2], grain: 260, dark: [60, 40, 20] });
  const floor = mesh(new THREE.PlaneGeometry(14, 10), new THREE.MeshStandardMaterial({ map: oak, roughness: .5 }), .7, 0, 4.4, S); floor.rotation.x = -Math.PI / 2; floor.castShadow = false;
  // planks
  const plank = ctex(2048, 2048, (x, W, H) => { x.fillStyle = 'rgba(0,0,0,0)'; x.clearRect(0, 0, W, H); x.strokeStyle = 'rgba(30,18,8,.5)'; x.lineWidth = 3; for (let i = 0; i < 18; i++) { x.beginPath(); x.moveTo(0, i * H / 18); x.lineTo(W, i * H / 18); x.stroke(); } });
  const pl = mesh(new THREE.PlaneGeometry(14, 10), new THREE.MeshBasicMaterial({ map: plank, transparent: true, depthWrite: false }), .7, .001, 4.4, S); pl.rotation.x = -Math.PI / 2; pl.userData.noAO = true;

  // ── the wall, three finishes ───────────────────────────────────────────────────────────────────────────────────
  const WH = 2.6, X70 = [-3.6, -1.2], X81 = [-1.2, 1.2], X25 = [1.2, 3.6], XD = [3.6, 5.2];
  const paper70 = ctex(512, 512, (x, W, H) => { x.fillStyle = '#e2d4ad'; x.fillRect(0, 0, W, H); mottle(x, W, H, { n: 60, amp: .05, seed: 70 });
    const cols = ['rgba(168,104,58,.55)', 'rgba(132,92,52,.45)', 'rgba(190,150,80,.5)']; for (let r = 0; r < 2; r++) for (let c = 0; c < 2; c++) { const cx = (c + .5) * W / 2 + (r % 2) * W / 4, cy = (r + .5) * H / 2;
      for (let k = 0; k < 3; k++) { x.strokeStyle = cols[k % 3]; x.lineWidth = 9; x.beginPath(); x.arc(cx, cy, 70 - k * 22, 0, 7); x.stroke(); } x.fillStyle = 'rgba(150,110,60,.35)'; x.beginPath(); x.arc(cx, cy, 10, 0, 7); x.fill(); }
    speckle(x, W, H, { n: 8000, amp: 8, size: 1.4, seed: 71 }); }, { rep: [9, 9.75] });
  const panel81 = ctex(1024, 1024, (x, W, H) => { x.fillStyle = '#6e4b2e'; x.fillRect(0, 0, W, H); const r = rng(81);
    for (let i = 0; i < 260; i++) { x.strokeStyle = `rgba(${30 + r() * 30},${16 + r() * 14},6,${.1 + r() * .2})`; x.lineWidth = 1 + r() * 4; const xx = r() * W; x.beginPath(); x.moveTo(xx, 0); for (let y = 0; y <= H; y += 24) x.lineTo(xx + Math.sin(y / 120 + i) * 6, y); x.stroke(); }
    for (let i = 0; i < 5; i++) { const xx = i * W / 5; x.fillStyle = 'rgba(20,10,4,.85)'; x.fillRect(xx, 0, 7, H); x.fillStyle = 'rgba(255,220,170,.08)'; x.fillRect(xx + 7, 0, 3, H); } }, { rep: [2.4, 1] });
  const paint25 = ctex(512, 512, (x, W, H) => { x.fillStyle = '#e8e4dc'; x.fillRect(0, 0, W, H); speckle(x, W, H, { n: 12000, amp: 5, size: 1.2, seed: 25 }); }, { rep: [4, 4] });
  const sect = (xr, map, rough) => mesh(new THREE.PlaneGeometry(xr[1] - xr[0], WH), new THREE.MeshStandardMaterial({ map, roughness: rough }), (xr[0] + xr[1]) / 2, WH / 2, 0, S);
  sect(X70, paper70, .85); sect(X81, panel81, .55); sect(X25, paint25, .9); sect(XD, paint25, .9);
  const ceil = mesh(new THREE.PlaneGeometry(14, 8), new THREE.MeshStandardMaterial({ color: '#d9d2c6', roughness: .95 }), .7, WH, 4, S); ceil.rotation.x = Math.PI / 2; ceil.castShadow = false;
  box(9.2, .08, .06, new THREE.MeshStandardMaterial({ color: '#cfc7b8', roughness: .8 }), .8, WH - .04, .03, S);
  // seams and baseboards
  const trim = c => new THREE.MeshStandardMaterial({ color: c, roughness: .6 });
  box(.05, WH, .025, trim('#4a3220'), X70[1], WH / 2, .012, S); box(.05, WH, .025, trim('#d9d4ca'), X25[0], WH / 2, .012, S);
  box(X70[1] - X70[0], .1, .02, trim('#5a3b22'), (X70[0] + X70[1]) / 2, .05, .01, S);
  box(X81[1] - X81[0], .12, .02, trim('#4a3220'), 0, .06, .01, S);
  box(XD[1] - X25[0], .11, .02, trim('#f1efe9'), (X25[0] + XD[1]) / 2, .055, .01, S);
  // the front door at the end, with a small lite showing the dusk outside
  const doorM = new THREE.MeshStandardMaterial({ color: '#2f3a44', roughness: .55 });
  const DX = 4.4; box(1.04, 2.14, .05, trim('#f1efe9'), DX, 1.07, .02, S); const door = box(.92, 2.04, .05, doorM, DX, 1.02, .04, S);
  const lite = mesh(new THREE.PlaneGeometry(.5, .32), new THREE.MeshBasicMaterial({ color: '#46628a' }), DX, 1.68, .066, S);
  box(.03, .14, .04, new THREE.MeshStandardMaterial({ color: '#b8955a', metalness: 1, roughness: .3 }), DX - .36, 1.0, .08, S);

  // ── the three Aprils ───────────────────────────────────────────────────────────────────────────────────────────
  const mk = (kind, year, dow1, W, H) => { const c = document.createElement('canvas'); c.width = W; c.height = H; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    let last = -1; return { t, set(n) { const q = Math.round(n * 40) / 40; if (q === last) return; last = q; drawApril(c.getContext('2d'), W, H, { kind, year, dow1, n: q }); t.needsUpdate = true; } }; };
  const c70 = mk('print70', 1970, 3, 1100, 1580), c81 = mk('kitchen81', 1981, 3, 1100, 1580), c25 = mk('tablet25', 2025, 2, 1400, 980);
  const paperM = t => [0, 0, 0, 0, new THREE.MeshStandardMaterial({ map: t, roughness: .85 }), 0].map(m => m || new THREE.MeshStandardMaterial({ color: '#e9e0cc', roughness: .9 }));
  const cal70 = mesh(new THREE.BoxGeometry(.46, .66, .004), paperM(c70.t), -2.4, 1.46, .006, S);
  const cal81 = mesh(new THREE.BoxGeometry(.46, .66, .004), paperM(c81.t), 0, 1.46, .006, S); cal81.rotation.z = -.012;
  // nails
  for (const xx of [-2.4, 0]) mesh(new THREE.SphereGeometry(.006, 8, 6), new THREE.MeshStandardMaterial({ color: '#555', metalness: 1, roughness: .4 }), xx, 1.8, .012, S);
  // 2025: a tablet in a wall dock
  const tab = new THREE.Group(); tab.position.set(2.4, 1.38, .02); S.add(tab);
  mesh(new THREE.BoxGeometry(.42, .3, .012), new THREE.MeshStandardMaterial({ color: '#16181c', roughness: .35, metalness: .3 }), 0, 0, .006, tab);
  const scr = mesh(new THREE.PlaneGeometry(.395, .277), new THREE.MeshBasicMaterial({ map: c25.t }), 0, 0, .0125, tab); scr.material.color.setScalar(.8); scr.castShadow = false;
  mesh(new THREE.BoxGeometry(.24, .03, .05), new THREE.MeshStandardMaterial({ color: '#d8d6d0', roughness: .4 }), 0, -.165, .02, tab);
  // ILLUSTRATION stamp on the 1981 calendar's corner
  const stampT = ctex(700, 160, (x, W, H) => { x.clearRect(0, 0, W, H); x.strokeStyle = 'rgba(170,40,40,.85)'; x.lineWidth = 9; x.strokeRect(10, 10, W - 20, H - 20);
    x.font = '800 92px Inter'; x.fillStyle = 'rgba(170,40,40,.85)'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('ILLUSTRATION', W / 2, H / 2 + 4);
    x.globalCompositeOperation = 'destination-out'; const r = rng(4); for (let i = 0; i < 900; i++) { x.fillStyle = `rgba(0,0,0,${r() * .7})`; x.fillRect(r() * W, r() * H, 2 + r() * 4, 2 + r() * 3); } });
  const stamp = mesh(new THREE.PlaneGeometry(.26, .06), new THREE.MeshBasicMaterial({ map: stampT, transparent: true, depthWrite: false }), .09, 1.70, .0095, S); stamp.rotation.z = .12; stamp.castShadow = false;

  // ── lamps ──────────────────────────────────────────────────────────────────────────────────────────────────────
  S.add(new THREE.HemisphereLight('#6d7890', '#2a1d12', .22));
  const spot = (col, I, p, aim, ang = .7, pen = .8) => { const L = new THREE.SpotLight(col, I, 12, ang, pen, 1.6); L.position.set(...p); L.target.position.set(...aim); L.castShadow = true; L.shadow.mapSize.set(1024, 1024); L.shadow.bias = -.0004; S.add(L, L.target); return L; };
  // 1970: a globe pendant
  mesh(new THREE.SphereGeometry(.16, 24, 16), new THREE.MeshStandardMaterial({ color: '#fff1d0', emissive: '#ffd79a', emissiveIntensity: 2.2 }), -2.3, 2.25, 1.0, S).castShadow = false;
  spot('#ffcf8c', 3.2, [-2.3, 2.05, 1.0], [-2.4, 1.3, 0], .95, .9);
  // 1981: a brass sconce with a fabric shade
  const sc = new THREE.Group(); sc.position.set(-.82, 1.95, .0); S.add(sc);
  mesh(new THREE.CylinderGeometry(.03, .03, .1, 16), new THREE.MeshStandardMaterial({ color: '#b08a4a', metalness: 1, roughness: .3 }), 0, -.05, .03, sc);
  mesh(new THREE.CylinderGeometry(.07, .11, .15, 24, 1, true), new THREE.MeshStandardMaterial({ color: '#f3e2bf', emissive: '#ffcf8a', emissiveIntensity: 1.3, side: THREE.DoubleSide, roughness: .9 }), 0, .06, .12, sc).castShadow = false;
  spot('#ffc27a', 4.5, [-.82, 2.0, .16], [-.2, 1.35, 0], 1.1, .95);
  spot('#ffc27a', 2, [-.82, 1.9, .16], [-1.0, .4, 0], 1.0, .9);
  // 2025: recessed downlights washing the wall
  for (const xx of [1.85, 2.95]) spot('#fff0dc', 2.6, [xx, 2.58, .45], [xx, 1.0, 0], .62, .75);
  spot('#cfd9ea', 1.2, [4.4, 2.5, 1.2], [4.4, 1.0, 0], .8, .9);
  postChain(w, { ao: .8, aoRadius: .35, bloom: .25, radius: .5, threshold: .85, vignette: .34, grain: .035, dof: { focus: 1.5, aperture: .0006, maxblur: .006 }, split: ['#25303d', '#ffd8a8', .05] });

  // ── timing ─────────────────────────────────────────────────────────────────────────────────────────────────────
  const T = { ill: wfind('c2_05.1', 'illustration'), pct20: wfind('c2_05.2', '20%'), p41: wfind('c2_05.2', '41%'), y25: wfind('c2_05.3', '2025'), p28: wfind('c2_05.3', '28'),
    par: wfind('c2_06.1', 'parents'), more: wfind('c2_06.1', 'more'), y70: wfind('c2_06.2', '1970'), price: wfind('c2_06.2', 'price'), rates: wfind('c2_06.2', 'rates'), p19: wfind('c2_06.2', '19%'),
    low: wfind('c2_06.2', 'lowest'), year: wfind('c2_07.1', 'year') };
  const setMarks = t => {
    c81.set(ND(1981) * clamp((t - T.pct20) / (T.p41 - T.pct20)));
    c25.set(ND(2025) * clamp((t - (T.y25 - .3)) / (T.p28 - T.y25 + .3)));
    c70.set(ND(1970) * clamp((t - T.y70) / (T.p19 - T.y70)));
    const s = settle(t, T.ill - .05, .25); stamp.visible = t > T.ill - .05; stamp.scale.setScalar(1 + (1 - s) * .5); stamp.material.opacity = s;
  };
  const h1 = camPath([{ t: 274.62, p: [-.05, 1.52, 1.56], l: [.2, 1.494, 0], fov: 34 }, { t: 288.6, p: [-.04, 1.52, 1.47], l: [.17, 1.494, 0], fov: 34 }]);   // calendar kept left of the cards and below the credit
  const h2 = camPath([{ t: 288.6, p: [2.34, 1.39, .78], l: [2.4, 1.38, 0], fov: 34 }, { t: 294.4, p: [2.36, 1.39, .7], l: [2.4, 1.38, 0], fov: 34 }]);
  // h2b: on "parents bought in 1981" the 1981 calendar alone; on "then took more" the camera moves along the wall and back,
  // so on "2025" the tablet comes into the same frame beside it
  const h2b = camPath([{ t: 294.4, p: [.42, 1.49, 1.35], l: [.14, 1.47, 0], fov: 36 }, { t: 301.3, p: [.52, 1.49, 1.45], l: [.2, 1.46, 0], fov: 36 },
    { t: 304.4, p: [1.2, 1.48, 2.72], l: [1.19, 1.42, 0], fov: 36 }, { t: 307.6, p: [1.17, 1.48, 2.62], l: [1.19, 1.42, 0], fov: 36 }]);
  const h4 = camPath([{ t: 323.9, p: [.55, 1.5, 6.6], l: [.75, 1.32, 0], fov: 42 }, { t: 328.75, p: [.6, 1.5, 6.3], l: [.78, 1.32, 0], fov: 42 }]);
  // h3: the camera settles onto the 1970 calendar on "If they bought in 1970", holds close while the pencil marks the month,
  // and on "among the lowest in this data" pulls back along the wall to the three calendars, coming to rest on h4's
  // first frame (h4 then continues its own slow push, so the comparison arrives without a cut)
  const h3 = (() => { const K = [[307.6, [-2.2, 1.5, 1.95], [-2.24, 1.43, 0], 34], [310.4, [-2.07, 1.48, 1.45], [-2.15, 1.42, 0], 34],
      [321.25, [-2.04, 1.48, 1.34], [-2.135, 1.42, 0], 34], [323.9, [.55, 1.5, 6.6], [.75, 1.32, 0], 42]];
    const seg = (i, k) => ({ p: V(...K[i][1]).lerp(V(...K[i + 1][1]), k), l: V(...K[i][2]).lerp(V(...K[i + 1][2]), k), fov: lerp(K[i][3], K[i + 1][3], k), roll: 0 });
    return t => { const u = i => clamp((t - K[i][0]) / (K[i + 1][0] - K[i][0]));
      if (t < K[1][0]) return seg(0, 1 - Math.pow(1 - u(0), 3));
      if (t < K[2][0]) return seg(1, (1 - Math.cos(Math.PI * u(1))) / 2);
      return seg(2, (1 - Math.cos(Math.PI * u(2))) / 2); }; })();

  const CR = 'Calculated: 20% down, 30-year fixed at the year\'s average rate (FHFA MIRS; FHFA NMDB from 2019) · Census CPS ASEC median household income';
  const base = (t, extra) => badges(['IL', 'MD'], vis(t, T.ill, null)) + credit(CR, vis(t, T.ill + .3, null) * .95) + extra;
  const at = (t, p, html, t0, t1, o = {}) => { const q = proj(w, p); return card(html, q.x + (o.dx || 0), q.y + (o.dy || 0), { a: vis(t, t0, t1), anchor: o.anchor || 'cb', size: o.size || 40 }); };
  const note = small('income spread evenly over the month', 28, .75);
  const lineup = t => t < 323.3 ? '' : at(t, [-2.4, 1.9, 0], fig('1970 · 19%', 46), 323.3, null) + at(t, [0, 1.9, 0], fig('1981 · 41%', 46), 323.3, null) + at(t, [2.4, 1.68, 0], fig('2025 · 28%', 46), 323.3, null);
  // a card row that opens smoothly (height and opacity follow the same ramp)
  const row = (v, mt, h, html) => `<div style="overflow:hidden;max-height:${(v * h).toFixed(1)}px;margin-top:${(v * mt).toFixed(1)}px;opacity:${v.toFixed(3)}">${html}</div>`;
  const shot = (id, t0, t1, path, ov) => ({ id, t0, t1, world: w, frame(t) { setMarks(t); const c = path(t); return { cam: c, dof: { focus: c.p.distanceTo(c.l), aperture: .0005, maxblur: .005 }, shadow: false }; }, ov });
  // sound: each era's room under its own wall finish; the marks in each era's hand (felt-tip, tablet, pencil) as they are made
  window.SFX = [{ t: 274.62, kind: 'room', world: 'desk81', until: 288.6, gain: .4 }, { t: T.ill - .05, kind: 'stamp', gain: .25 }, { t: T.pct20, kind: 'marker', dur: Math.max(.5, T.p41 - T.pct20), gain: .25 },
    { t: 288.6, kind: 'cut_soft', gain: .22 }, { t: 288.6, kind: 'room', world: 'kitchen25', until: 294.4, gain: .35 }, { t: T.y25 - .3, kind: 'glow', dur: Math.max(.5, T.p28 - T.y25 + .3), gain: .15 },
    { t: 294.4, kind: 'cut_soft', gain: .2 }, { t: 294.4, kind: 'room', world: 'hall', until: 307.6, gain: .35 },
    { t: 307.6, kind: 'cut_soft', gain: .22 }, { t: 307.6, kind: 'room', world: 'kitchen70', until: 323.9, gain: .35 }, { t: T.y70, kind: 'pencil', dur: Math.max(.5, T.p19 - T.y70), gain: .25 },
    { t: 321.6, kind: 'cut_soft', gain: .2 }, { t: 323.9, kind: 'room', world: 'hall', until: 328.75, gain: .35 }];   // the air swell rides the pull-back
  return { shots: [
    shot('h1', 274.62, 288.6, h1, t => base(t,
      card(`illustration · 20% down · 30-year loan`, 1848, 190, { a: vis(t, T.ill + .2, T.p41), anchor: 'rt' }) +
      card(`<div>${fig('1981 · 41%', 58)}</div><div style="margin-top:4px">of median household income goes to principal and interest</div><div style="margin-top:6px">${note}</div>`, 1848, 190, { a: vis(t, T.p41, null), anchor: 'rt', w: 560, size: 32 }))),
    shot('h2', 288.6, 294.4, h2, t => base(t, card(`<div>${fig('2025 · 28%', 58)}</div><div style="margin-top:4px">of median household income</div>`, 1848, 190, { a: vis(t, T.p28 - .1, null), anchor: 'rt', size: 32 }))),
    shot('h2b', 294.4, 307.6, h2b, t => base(t, at(t, [.26, 1.62, 0], fig('1981 · 41%', 50), T.par, null, { anchor: 'lc', dx: 18 }) +
      at(t, [2.17, 1.55, 0], fig('2025 · 28%', 50), wfind('c2_06.1', '2025') - .1, null, { anchor: 'rc', dx: -18 }))),
    shot('h3', 307.6, 323.9, h3, t => base(t,
      card(`<div style="font:800 46px/1 Fraunces">1970</div>` +
        row(vis(t, T.price, null), 12, 60, `price under ${fig('3 years', 44)} of household income`) +
        row(vis(t, T.rates, null), 10, 60, `mortgage rates a little over ${fig('8%', 44)}`) +
        row(vis(t, T.p19, null), 12, 110, `payment ${fig('≈ 19%', 54)} of household income<br>${small('among the lowest in this data', 28, .8)}`),
        1848, 190, { a: vis(t, T.price - .3, 321.5), anchor: 'rt', size: 32, w: 720 }) + lineup(t))),
    shot('h4', 323.9, 328.75, h4, t => base(t, lineup(t))),
  ] };
}
