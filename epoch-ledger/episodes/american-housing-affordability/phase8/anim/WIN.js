// Phase 8 · WIN · Act 1, sequence D: the down-payment clock defined (63.2 to 115.7 s), on the locked Revision 5.1
// narration. A renter's window, seen from inside the apartment. Everything the model holds still lies on the sill: the
// folding rule (its leaves are years, as in the cold open), a listing sheet for a new home, a savings envelope whose
// interest line reads 0.00, and two pay statements. Everything the model ignores happens outside the glass.
//   d1 63.2  "Call it the down-payment clock."  The title's brochure dissolves into the window's daylight; the rule
//            opens its first leaf on "clock". On "if nothing else changed" the light outside starts to move.
//   d2 74.2  Push in to the sill. "everyone ... combined": the two statements slide together under one paper band;
//            "no interest": the envelope's printed interest line; "prices and pay hold still": the seasons turn outside
//            (summer, autumn, snow) while nothing on the sill moves.
//   d3 84.8  The window runs back to 1970: the view becomes an authentic 1973 photograph of a new suburb (DOCUMERICA,
//            labelled with its real date). Census figures are stamped onto the listing sheet and the band as they are
//            spoken; the rule opens to 5.4 leaf by leaf on "5.4 years".
//   d4 100.9 The window runs forward to 2025 (Springville, Utah, 2022, labelled). New stamps; on "nine and a half
//            years" the rule unfolds past the end of the sill.
// Illustration of a model; the figures are Census Bureau data (New Residential Sales; CPS ASEC H-5). No people.
import { THREE, world, postChain, camPath, ease, ease3, sm, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, wfindEnd, K, breathe } from '../../phase7/anim/rt.js';
import { std, mesh, box, rbox, contact, paper, rng, noiseTex, woodTex } from '../../phase6b/keyframes/lib.js';
import { makeRule, makeMark } from '../../phase7c/anim/rule.js';
import * as PH from '../../phase7b/anim/ph.js';
import * as BR from './brochure.js';
import { show as showBro } from './BRO.js';

const SFX = [];
const W1 = (k, w, n = 0) => wfind(k, w, n), W1e = (k, w, n = 0) => wfindEnd(k, w, n);
const CARD = 'position:absolute;background:rgba(250,246,238,.93);border-radius:10px;box-shadow:0 4px 18px rgba(30,30,40,.16);padding:12px 20px 14px;color:#1d2430';
const lead = (ax, ay, bx, by, a, col = '#2a2f3a') => a > .001 ? `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;opacity:${a.toFixed(3)}"><path d="M${ax} ${ay} L${bx} ${by}" stroke="${col}" stroke-width="3" fill="none"/><circle cx="${ax}" cy="${ay}" r="7" fill="${col}"/></svg>` : '';
const onScreen = (q, m = 40) => q.z < 1 && q.x > -m && q.x < 1920 + m && q.y > -m && q.y < 1080 + m;
const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const ctex = c => { const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8; return T; };

// ── the stamp impression: a rubber stamp in red ink, slightly uneven ──
function stamp(g, x, y, lines, k, rot, seed) {
  if (k <= .001) return; const r = rng(seed); g.save(); g.translate(x, y); g.rotate(rot); g.globalAlpha = .88 * k;
  g.font = '800 30px Inter'; const w = Math.max(...lines.map((l, i) => { g.font = `800 ${l[1]}px Inter`; return g.measureText(l[0]).width; })) + 44, h = lines.reduce((a, l) => a + l[1] * 1.15, 0) + 30;
  g.strokeStyle = '#b3261e'; g.lineWidth = 6; g.strokeRect(-w / 2, -h / 2, w, h); g.lineWidth = 2; g.strokeRect(-w / 2 + 8, -h / 2 + 8, w - 16, h - 16);
  g.fillStyle = '#b3261e'; g.textAlign = 'center'; let yy = -h / 2 + 15;
  for (const [s, sz] of lines) { g.font = `800 ${sz}px Inter`; yy += sz * 1.15; g.fillText(s, 0, yy - sz * .2); }
  g.globalCompositeOperation = 'destination-out'; for (let i = 0; i < 260; i++) { g.globalAlpha = .5 * r(); g.fillRect(-w / 2 + r() * w, -h / 2 + r() * h, 2 + r() * 5, 2 + r() * 3); }
  g.restore();
}

export default async function () {
  await document.fonts.load('800 60px Inter'); await document.fonts.load('600 40px Inter'); await document.fonts.load('800 60px Fraunces');
  await PH.load(['p_clearing_1973', 'p_springville_2022']);
  const w = await world({ fov: 30, exposure: .9, envIntensity: .3 });
  const sc = w.scene; sc.background = new THREE.Color('#2a2622');

  // ───────── the room: a plaster wall with a deep double-hung window, a painted sill, a radiator beneath ─────────
  const OX = 6.2, OY0 = .55, OY1 = 15.5, WT = 1.6;                   // opening half-width, sill top .55 above y=0? (sill board below)
  const plaster = std({ map: noiseTex('#cbc3b0', { n: 16000, amp: 10, size: 2, seed: 7, rep: [3, 3] }), roughness: .92 });
  const paint = std({ map: noiseTex('#eee9de', { n: 6000, amp: 8, size: 2, seed: 9, rep: [2, 2] }), roughness: .55 });
  box(40, 30, WT, plaster, -OX - 20, 5, -WT / 2, sc).position.x = -OX - 20;    // left of the opening
  box(40, 30, WT, plaster, OX + 20, 5, -WT / 2, sc);
  box(2 * OX, 20, WT, plaster, 0, OY1 + 10, -WT / 2, sc);                      // above
  box(2 * OX, 20, WT, plaster, 0, -10, -WT / 2, sc);                           // below (to the sill)
  // jambs, head and the sill board (painted trim), with the casing on the room side
  box(.5, OY1 + .3, WT + .1, paint, -OX - .25, OY1 / 2, -WT / 2, sc); box(.5, OY1 + .3, WT + .1, paint, OX + .25, OY1 / 2, -WT / 2, sc);
  box(2 * OX + 1, .5, WT + .1, paint, 0, OY1 + .25, -WT / 2, sc);
  rbox(2 * OX + 2.2, .5, WT + 2.6, .06, paint, 0, -.25, .45, sc);                     // the sill: y = 0 is its top, front at z ≈ 1.75
  for (const s of [-1, 1]) box(.7, OY1 + 1.2, .25, paint, s * (OX + .85), OY1 / 2 + .3, .12, sc);
  box(2 * OX + 3.1, .8, .25, paint, 0, OY1 + .9, .12, sc); box(2 * OX + 2.4, .45, .3, paint, 0, -.75, .1, sc);   // head casing, apron
  // the sashes: two panes wide, two high each, painted muntins, old glass with a faint sheen
  const SZ = -WT + .35, glass = new THREE.MeshPhysicalMaterial({ color: '#dfe8ea', roughness: .08, transmission: 0, transparent: true, opacity: .1, metalness: 0, clearcoat: 1, depthWrite: false });
  const sash = (y0, y1, z) => { const g = new THREE.Group(); const t = .32;
    box(2 * OX, t, .3, paint, 0, y0 + t / 2, z, g); box(2 * OX, t, .3, paint, 0, y1 - t / 2, z, g); box(t, y1 - y0, .3, paint, -OX + t / 2, (y0 + y1) / 2, z, g); box(t, y1 - y0, .3, paint, OX - t / 2, (y0 + y1) / 2, z, g);
    box(.14, y1 - y0, .2, paint, 0, (y0 + y1) / 2, z, g); box(2 * OX, .14, .2, paint, 0, (y0 + y1) / 2, z, g);
    const gl = mesh(new THREE.PlaneGeometry(2 * OX, y1 - y0), glass, 0, (y0 + y1) / 2, z, g); gl.castShadow = false; gl.receiveShadow = false; gl.userData.noAO = true; sc.add(g); return g; };
  sash(0, 8.0, SZ + .35); sash(7.6, OY1, SZ);
  // the radiator under the sill: cast-iron columns, painted
  const rad = std({ color: '#cbc4b6', roughness: .6, metalness: .2 });
  for (let i = 0; i < 18; i++) rbox(.48, 6.2, 1.0, .2, rad, -5.1 + i * .6, -4.3, .9, sc);
  box(11, .3, .5, rad, 0, -7.4, .9, sc); box(11, .3, .5, rad, 0, -1.25, .9, sc);
  // a sheer curtain at the left, gathered on a rod; its hem moves with the draught
  const cg = new THREE.PlaneGeometry(4.2, 16.4, 40, 12), cp = cg.attributes.position, c0 = Float32Array.from(cp.array);
  const curtain = new THREE.Mesh(cg, new THREE.MeshStandardMaterial({ color: '#efe4cc', roughness: .95, transparent: true, opacity: .72, side: THREE.DoubleSide, depthWrite: false }));
  curtain.position.set(-OX - .2, 7.9, .75); curtain.userData.noAO = true; curtain.castShadow = true; sc.add(curtain);
  box(16.5, .18, .18, std({ color: '#8a7a62', roughness: .4, metalness: .5 }), 0, 16.2, .8, sc);
  const sway = t => { for (let i = 0; i < cp.count; i++) { const x = c0[3 * i], y = c0[3 * i + 1], h = (8.2 - y) / 16.4;
      cp.setZ(i, .22 * Math.sin(x * 4.6 + 1.3) + h * h * .25 * Math.sin(t * .9 + x * 1.7 + y * .2)); cp.setX(i, x * (.86 + .14 * (1 - h)) - 1.2 * (1 - h) * 0); }
    cp.needsUpdate = true; cg.computeVertexNormals(); };

  // ───────── outside: a painted street view (a brick building across the street, a street tree) on a live canvas;
  // in 1970 and 2025 the view is an authentic photograph instead ─────────
  const OC = cv(2048, 1152), OG = OC.getContext('2d'), OT = ctex(OC);
  const out = new THREE.Mesh(new THREE.PlaneGeometry(48, 27), new THREE.MeshBasicMaterial({ map: OT, toneMapped: false }));
  out.position.set(0, 8, -14); sc.add(out);
  const tr = rng(41), BR2 = [];   // the tree's branches, grown once
  (function grow(x, y, a, l, d) { const x2 = x + Math.cos(a) * l, y2 = y - Math.sin(a) * l; BR2.push([x, y, x2, y2, d]);
    if (d < 6) { const n = d < 2 ? 2 : 2 + (tr() < .4 ? 1 : 0); for (let i = 0; i < n; i++) grow(x2, y2, a + (tr() - .5) * 1.1 + (i - (n - 1) / 2) * .35, l * (.68 + tr() * .14), d + 1); } })(470, 1152, 1.42, 330, 0);
  const tips = BR2.filter(b => b[4] >= 4).map(b => [b[2], b[3]]); const LV = []; tips.forEach(([x, y]) => { for (let i = 0; i < 6; i++) LV.push([x + (tr() - .5) * 90, y + (tr() - .5) * 70, 20 + tr() * 22, tr(), tr()]); });
  const SN = Array.from({ length: 420 }, () => [tr(), tr(), .6 + tr() * .8, tr()]);
  const mixc = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  // season s: 0 summer, 1 autumn, 2 winter; ph = era photograph {n, a}
  function paintOut(t, s, ph) {
    const g = OG, W = 2048, H = 1152, sw = clamp(s - 1), au = clamp(s) - sw;   // au: summer→autumn, sw: autumn→winter
    const sky0 = mixc(mixc([150, 190, 222], [176, 192, 204], au), [196, 202, 208], sw), sky1 = mixc(mixc([222, 232, 238], [228, 222, 206], au), [226, 228, 230], sw);
    const sk = g.createLinearGradient(0, 0, 0, H); sk.addColorStop(0, `rgb(${sky0})`); sk.addColorStop(1, `rgb(${sky1})`); g.fillStyle = sk; g.fillRect(0, 0, W, H);
    // across the street: a four-storey brick walk-up with a cornice, and a lower stucco building to the right
    g.fillStyle = `rgb(${mixc([150, 86, 66], [134, 92, 80], sw)})`; g.fillRect(-20, 300, 1480, 900);
    g.fillStyle = '#6e4a3a'; g.fillRect(-20, 286, 1480, 34); g.fillRect(-20, 330, 1480, 10);
    for (let r = 0; r < 4; r++) for (let c = 0; c < 7; c++) { const x = 60 + c * 205, y = 400 + r * 190; g.fillStyle = '#e8e0d0'; g.fillRect(x - 8, y - 8, 116, 156); g.fillStyle = (r * 7 + c) % 5 === 2 ? '#3a4650' : '#29323a'; g.fillRect(x, y, 100, 140);
      g.fillStyle = 'rgba(200,215,225,.25)'; g.fillRect(x + 6, y + 6, 40, 128); g.fillStyle = '#d9d2c2'; g.fillRect(x - 12, y + 140, 124, 12); }
    g.fillStyle = '#d8ccb0'; g.fillRect(1460, 560, 620, 600); for (let c = 0; c < 3; c++) { g.fillStyle = '#39434b'; g.fillRect(1520 + c * 180, 660, 110, 130); g.fillRect(1520 + c * 180, 880, 110, 130); }
    g.fillStyle = 'rgba(0,0,0,.08)'; g.fillRect(1460, 560, 620, 18);
    if (sw > 0) { g.fillStyle = `rgba(250,252,255,${.85 * sw})`; g.fillRect(-20, 276, 1480, 16); g.fillRect(1460, 548, 620, 14); for (let r = 0; r < 4; r++) for (let c = 0; c < 7; c++) g.fillRect(48 + c * 205, 540 + r * 190 + 10, 124, 6); }
    // the street tree: branches, then the leaf canopy by season; leaves fall in autumn; snow lies on the limbs
    g.lineCap = 'round'; for (const [x, y, x2, y2, d] of BR2) { g.strokeStyle = '#3b3029'; g.lineWidth = Math.max(2, 34 * Math.pow(.62, d)); g.beginPath(); g.moveTo(x, y); g.lineTo(x2, y2); g.stroke(); }
    const keep = 1 - clamp((s - .55) / .45), leafC = (q) => mixc(mixc([74 + 30 * q, 118 + 30 * q, 58], [200, 120 + 50 * q, 40], clamp(au * 1.3)), [150, 100, 50], sw);
    for (const [x, y, r, q, z] of LV) { if (z > keep) continue; g.fillStyle = `rgba(${leafC(q)},.9)`; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
    if (au > .2 && sw < .9) for (let i = 0; i < 40; i++) { const q = rng(500 + i)(), p = ((t * .12 + i / 40) % 1), x = 200 + (i * 197) % 900 + 60 * Math.sin(t * 1.3 + i), y = 250 + p * 900;
      g.fillStyle = `rgba(${leafC(q)},${.85 * Math.sin(Math.PI * clamp((au - .2) / .3)) * (1 - sw)})`; g.save(); g.translate(x, y); g.rotate(t * 2 + i); g.fillRect(-9, -5, 18, 10); g.restore(); }
    if (sw > 0) { g.strokeStyle = `rgba(250,252,255,${.9 * sw})`; for (const [x, y, x2, y2, d] of BR2) if (d < 5) { g.lineWidth = Math.max(2, 14 * Math.pow(.62, d)); g.beginPath(); g.moveTo(x, y - 6); g.lineTo(x2, y2 - 6); g.stroke(); }
      for (const [u, v, sz, ph2] of SN) { const y = ((v + t * .07 * sz) % 1) * H, x = (u * W + 40 * Math.sin(t * .8 + ph2 * 9)) % W; g.fillStyle = `rgba(255,255,255,${.8 * sw})`; g.beginPath(); g.arc(x, y, 3 * sz + 1, 0, 7); g.fill(); } }
    if (false) { const im = PH.img(ph.n), s2 = Math.max(W / im.width, H / im.height), iw = im.width * s2, ih = im.height * s2;
      g.save(); g.globalAlpha = ph.a; g.filter = ph.n === 'p_clearing_1973' ? 'saturate(.9) contrast(1.04)' : 'saturate(.95) contrast(1.03)'; g.drawImage(im, (W - iw) / 2 + (ph.dx || 0), (H - ih) / 2 + (ph.dy || 0), iw, ih); g.restore(); }
    if (ph && ph.flash > .001) { g.fillStyle = `rgba(255,248,236,${ph.flash})`; g.fillRect(0, 0, W, H); }
    OT.needsUpdate = true;
  }

  // ───────── light: daylight through the window; the sun moves once "nothing else changed" is spoken ─────────
  const hemi = new THREE.HemisphereLight('#e8eef2', '#6a5a48', .3); sc.add(hemi);
  const sun = new THREE.DirectionalLight('#fff1dc', 3.2); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096);
  Object.assign(sun.shadow.camera, { left: -22, right: 22, top: 22, bottom: -22, near: 1, far: 120 }); sun.shadow.bias = -.0004; sun.shadow.normalBias = .03; sc.add(sun, sun.target);
  const fill = new THREE.PointLight('#ffe2c0', 14, 60, 2); fill.position.set(8, 14, 26); sc.add(fill);   // the room's own lamp, behind the camera
  const setSun = (az, el, I, col) => { const d = V(Math.sin(az) * Math.cos(el), -Math.sin(el), Math.cos(az) * Math.cos(el)); sun.position.copy(d.clone().multiplyScalar(-60)).add(V(0, 2, 0)); sun.target.position.set(0, 2, 0); sun.intensity = I; sun.color.set(col); };

  // ───────── the sill: rule, listing sheet, envelope, two pay statements and their band ─────────
  const L = 1.4, X0 = -6.4, ZR = 1.32, at = y => X0 + y * L;
  const rule = makeRule({ L, W: .26, T: .045, style: 'y2025', seed: 15 }); rule.group.position.set(X0, 0, ZR); sc.add(rule.group);
  const m54 = makeMark({ color: '#b3261e', len: .95, seed: 4 }); m54.position.set(at(5.4), 0, ZR); sc.add(m54);
  const m95 = makeMark({ color: '#b3261e', len: .95, seed: 6 }); m95.position.set(at(9.5), 0, ZR); sc.add(m95);
  // the listing sheet, leaning on the lower sash
  const LC = cv(1000, 1300), LG = LC.getContext('2d'), LT = ctex(LC); let lkey = '';
  function drawListing(era, k1) { const key = era + k1.toFixed(3); if (key === lkey) return; lkey = key; const g = LG;
    g.fillStyle = '#f5f0e4'; g.fillRect(0, 0, 1000, 1300); const r = rng(3); for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(110,90,60,${r() * .05})`; g.fillRect(r() * 1000, r() * 1300, 2, 1); }
    g.fillStyle = '#26303c'; g.font = '800 92px Inter'; g.fillText('NEW HOME', 70, 150); g.font = '600 48px Inter'; g.fillStyle = '#5a6470'; g.fillText('for sale · median new home', 72, 222);
    g.strokeStyle = '#26303c'; g.lineWidth = 6; g.beginPath(); g.moveTo(170, 640); g.lineTo(170, 420); g.lineTo(500, 300); g.lineTo(830, 420); g.lineTo(830, 640); g.closePath(); g.stroke();
    g.strokeRect(440, 500, 120, 140); g.strokeRect(230, 470, 140, 100); g.strokeRect(630, 470, 140, 100); g.fillStyle = '#26303c'; g.fillRect(70, 640, 860, 6);
    g.font = '700 56px Inter'; g.fillStyle = '#26303c'; g.fillText('PRICE', 72, 820); g.fillRect(72, 990, 856, 4); g.font = '600 40px Inter'; g.fillStyle = '#7a828c'; g.fillText('$', 80, 960);
    g.font = '600 36px Inter'; g.fillText('year', 72, 1110); g.fillRect(72, 1180, 380, 3);
    if (era) { stamp(g, 520, 920, [[era === 1970 ? '$23,000' : '$417,000', 96]], k1, -.05, era); g.save(); g.globalAlpha = k1; g.font = '800 64px Inter'; g.fillStyle = '#b3261e'; g.fillText(String(era), 92, 1168); g.restore(); }
    g.fillStyle = '#9aa2ac'; g.font = '500 30px Inter'; g.fillText('source: Census Bureau, New Residential Sales', 72, 1260); LT.needsUpdate = true; }
  drawListing(0, 0);
  const listing = paper(LT, 3.0, 3.9, { curl: .02 }); listing.position.set(3.7, 1.95 * Math.cos(.16) + .02, -.12); listing.rotation.set(-.16, -.06, 0); sc.add(listing); contact(3.2, .9, .3, sc, 3.7, .004, .15);
  // the savings envelope, lying flat
  const EC = cv(1100, 600), EG = EC.getContext('2d'), ET = ctex(EC);
  (function () { const g = EG; g.fillStyle = '#e9dcc0'; g.fillRect(0, 0, 1100, 600); const r = rng(8); for (let i = 0; i < 7000; i++) { g.fillStyle = `rgba(110,80,40,${r() * .06})`; g.fillRect(r() * 1100, r() * 600, 2, 1); }
    g.strokeStyle = 'rgba(120,90,50,.35)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 0); g.lineTo(550, 300); g.lineTo(1100, 0); g.stroke();
    g.fillStyle = '#3a2a18'; g.font = '700 74px Fraunces'; g.fillText('savings', 70, 400); g.font = '600 40px Inter'; g.fillStyle = '#4a3a28'; g.fillText('deposits   a tenth of income / yr', 70, 470);
    g.fillText('interest', 70, 540); g.font = '800 50px Inter'; g.fillText('0.00', 330, 542); g.fillRect(330, 552, 120, 4); ET.needsUpdate = true; })();
  const env = paper(ET, 2.7, 1.47, { curl: .01 }); env.rotation.x = -Math.PI / 2; env.position.set(-3.7, .012, .45); env.rotation.z = .05; sc.add(env);
  // the pay statements and the household band (stamped with the era's household income)
  const stubC = n => { const c = cv(760, 460), g = c.getContext('2d'); g.fillStyle = n === 1 ? '#dfe9e4' : '#ece0c8'; g.fillRect(0, 0, 760, 460); g.strokeStyle = n === 1 ? '#5f8a78' : '#a8824a'; g.lineWidth = 6; g.strokeRect(12, 12, 736, 436);
    g.fillStyle = '#2b3340'; g.font = '800 50px Inter'; g.fillText('PAY STATEMENT', 44, 92); g.font = '600 34px Inter'; g.fillStyle = '#6a7380'; g.fillText('one earner · gross pay', 46, 144);
    g.font = '800 76px Inter'; g.fillStyle = '#1d2430'; g.fillText(`earner ${n}`, 44, 300); g.fillStyle = 'rgba(40,50,60,.25)'; for (let i = 0; i < 3; i++) g.fillRect(44, 350 + i * 28, 520 - i * 90, 12); return ctex(c); };
  const stubs = [1, 2].map(n => { const m = paper(stubC(n), 2.15, 1.3, { curl: .008 }); m.rotation.x = -Math.PI / 2; sc.add(m); return m; });
  const BC = cv(1100, 300), BG = BC.getContext('2d'), BT = ctex(BC); let bkey = '';
  function drawBand(era, k1) { const key = era + k1.toFixed(3); if (key === bkey) return; bkey = key; const g = BG; g.fillStyle = '#f7f2e6'; g.fillRect(0, 0, 1100, 300);
    g.fillStyle = '#26303c'; g.fillRect(0, 0, 1100, 14); g.fillRect(0, 286, 1100, 14); g.font = '800 70px Inter'; g.fillText('HOUSEHOLD INCOME', 50, 120); g.font = '600 40px Inter'; g.fillStyle = '#5a6470'; g.fillText('everyone combined · a year', 52, 180);
    if (era) stamp(g, 830, 225, [[era === 1970 ? 'under $9,000' : 'about $87,000', 46]], k1, .04, era + 7); BT.needsUpdate = true; }
  drawBand(0, 0);
  const band = paper(BT, 3.3, .9, { curl: .004 }); band.rotation.x = -Math.PI / 2; sc.add(band);

  // the era photographs: prints taped to the inside of the lower sash (photographs of the period, not the view)
  const tapeM = std({ color: '#efe6c8', roughness: .8, transparent: true, opacity: .75 });
  const mkPrint = n => { const im = PH.img(n), land = n === 'p_springville_2022', Wd = land ? 6.6 : 4.5, Hh = land ? 4.4 : 6.6, b = .22, cw = 1400, ch = Math.round(1400 * (Hh + 2 * b) / (Wd + 2 * b));
    const c = cv(cw, ch), g = c.getContext('2d'); g.fillStyle = '#f3efe4'; g.fillRect(0, 0, cw, ch); const S = cw / (Wd + 2 * b), iw = Wd * S, ih = Hh * S, s2 = Math.max(iw / im.width, ih / im.height);
    g.save(); g.beginPath(); g.rect(b * S, b * S, iw, ih); g.clip(); g.drawImage(im, b * S + (iw - im.width * s2) / 2, b * S + (ih - im.height * s2) * (land ? .5 : .62), im.width * s2, im.height * s2); g.restore();
    const grp = new THREE.Group(), mat = std({ map: ctex(c), roughness: .7, transparent: true }), m = mesh(new THREE.PlaneGeometry(Wd + 2 * b, Hh + 2 * b), mat, 0, 0, 0, grp); m.castShadow = true;
    for (const i of [0, 1]) { const tp = mesh(new THREE.PlaneGeometry(1.1, .38), tapeM, (i ? 1 : -1) * (Wd / 2 - .3), (Hh + 2 * b) / 2 - .05, .02, grp); tp.rotation.z = i ? -.5 : .5; tp.castShadow = false; }
    grp.position.set(-2.9, land ? 4.0 : 4.25, SZ + .52); grp.visible = false; sc.add(grp); return { grp, mat }; };
  const PR = { p_clearing_1973: mkPrint('p_clearing_1973'), p_springville_2022: mkPrint('p_springville_2022') };
  const setPrint = (n, a) => { for (const k in PR) { PR[k].grp.visible = k === n && a > .001; PR[k].mat.opacity = a; } };
  // a wall calendar right of the window: its pages turn with the seasons; in 1970 and 2025 it shows the year
  const CC = cv(900, 1240), CG = CC.getContext('2d'), CT = ctex(CC); let ckey = '';
  const MON = ['JUNE', 'JULY', 'AUGUST', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER', 'JANUARY'];
  function drawCal(mi, yr) { const key = mi + '|' + yr; if (key === ckey) return; ckey = key; const g = CG;
    g.fillStyle = '#f4efe2'; g.fillRect(0, 0, 900, 1240); const hue = [[120, 150, 110], [110, 140, 90], [150, 130, 70], [190, 120, 60], [180, 100, 50], [130, 110, 90], [150, 160, 175], [170, 180, 195]][mi];
    const gr = g.createLinearGradient(0, 60, 0, 560); gr.addColorStop(0, `rgb(${hue.map(v => Math.min(255, v + 70))})`); gr.addColorStop(1, `rgb(${hue})`); g.fillStyle = gr; g.fillRect(40, 60, 820, 500);
    g.fillStyle = 'rgba(40,40,40,.25)'; g.beginPath(); g.moveTo(40, 560); g.lineTo(300, 380); g.lineTo(520, 470); g.lineTo(700, 330); g.lineTo(860, 430); g.lineTo(860, 560); g.fill();
    g.fillStyle = '#2b2f36'; g.font = '800 104px Inter'; g.textAlign = 'center'; g.fillText(MON[mi], 450, 690); if (yr) { g.font = '800 70px Inter'; g.fillStyle = '#b3261e'; g.fillText(String(yr), 450, 780); }
    g.fillStyle = 'rgba(40,46,54,.55)'; g.font = '600 34px Inter'; for (let r = 0; r < 5; r++) for (let c = 0; c < 7; c++) { const d = r * 7 + c + 1; if (d <= 31) g.fillText(String(d), 110 + c * 113, 860 + r * 76); }
    g.fillStyle = '#3a3a3a'; g.beginPath(); g.arc(450, 30, 12, 0, 7); g.fill(); CT.needsUpdate = true; }
  drawCal(0, 0);
  const cal = paper(CT, 3.2, 4.4, { curl: .015 }); cal.position.set(OX + 4.4, 9.2, .06); sc.add(cal);
  postChain(w, { ao: .9, aoRadius: .5, bloom: .15, radius: .5, threshold: .92, dof: { focus: 30, aperture: .0004, maxblur: .006 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });

  // ───────── timing, all from the words ─────────
  const T0 = K('c1_01.1').s - .3, tDown = W1('c1_01.1', 'down-payment'), tClock = W1('c1_01.1', 'clock.'), tDoesnt = W1('c1_01.2', 'doesn'), tActually = W1('c1_01.2', 'actually');
  const tAsks = W1('c1_01.3', 'asks'), tNothing = W1('c1_01.3', 'nothing'), tChanged = W1e('c1_01.3', 'changed.');
  const tHH = K('c1_02.1').s, tEvery = W1('c1_02.1', 'everyone'), tComb = W1e('c1_02.1', 'combined.'), tSav = W1('c1_02.2', 'savings'), tNo = W1('c1_02.2', 'no'), tPrices = W1('c1_02.2', 'prices'), tSave = W1e('c1_02.2', 'save.');
  const t70 = K('c1_03.1').s, t1970 = W1('c1_03.1', '1970,'), t23 = W1('c1_03.1', '$23,000,'), t9k = W1('c1_03.1', '9,000'), tTenth = W1('c1_03.2', 'tenth'), t54 = W1('c1_03.2', '5.4'), tE03 = K('c1_03.2').e;
  const t25 = K('c1_04.1').s, t2025 = W1('c1_04.1', '2025,'), t417 = W1('c1_04.1', '$417,000,'), t87 = W1('c1_04.1', '87,000.'), tNine = W1('c1_04.2', 'nine'), tYrs = W1('c1_04.2', 'years.'), END = K('c1_05.1').s - .2;
  const ERA70 = t70 - .1, ERA25 = t25 - .1;
  // the rule: one leaf on "clock"; 1 → 6 leaves between "reads" and "5.4" in 1970; folded back to 1 as the window runs
  // to 2025; 1 → 10 leaves on "nine and a half years", the last two past the sill's end
  const t54r = W1('c1_03.2', 'reads'), tNr = W1('c1_04.2', 'reads');
  const kRule = t => { if (t < ERA25) return ease(ramp(t, tClock - .1, tClock + .35)) + 5 * ease(ramp(t, t54r - .1, t54 + .1));
    if (t < tNr) return 6 - 5 * ease(ramp(t, ERA25, ERA25 + 1.2)); return 1 + 9 * ease3(ramp(t, tNr - .05, tYrs + .2)); };
  [[tClock - .1, tClock + .35, 1], [t54r - .1, t54 + .1, 5], [tNr - .05, tYrs + .2, 9]].forEach(([a, b, n]) => { for (let i = 1; i <= n; i++) SFX.push({ t: a + (b - a) * (i - .35) / n, kind: 'rule_click', gain: .7 }); });
  // seasons: summer until "prices", then autumn by "hold", snow by "save."; the light starts moving on "nothing"
  const season = t => t < ERA70 ? 2 * ease(ramp(t, tPrices - .2, tSave + .4)) : t < ERA70 + .5 ? 2 - 2 * ramp(t, ERA70, ERA70 + .5) : 0;
  const sunAz = t => -.42 + .9 * ease(ramp(t, tNothing - .1, ERA70 + 1)) * (t < ERA70 + 1 ? 1 : 1) + (t > ERA70 ? .25 * Math.sin((t - ERA70) * .08) : 0);
  // the era photographs: the window "runs" (a brief exposure flash, the street dissolving into the photograph)
  const photoAt = t => { if (t < ERA70) return null; const run = ERA25;
    if (t < run) { const k = ease(ramp(t, ERA70, ERA70 + 1.0)); return { n: 'p_clearing_1973', a: k, flash: .55 * Math.sin(Math.PI * ramp(t, ERA70, ERA70 + 1.0)), dx: -60 * ramp(t, ERA70, run) }; }
    const k = ease(ramp(t, run, run + 1.0)); return { n: k < .5 ? 'p_clearing_1973' : 'p_springville_2022', a: 1, flash: .7 * Math.sin(Math.PI * ramp(t, run, run + 1.0)), dx: k < .5 ? -60 : -60 * ramp(t, run + .5, END) }; };
  // the pay statements: apart, then together under the band on "everyone"
  const togetherK = t => ease3(ramp(t, tEvery - .1, tEvery + .55)), bandK = t => ease(ramp(t, tEvery + .45, tEvery + .95));

  // ───────── cameras ─────────
  const D1a = { p: [.6, 6.6, 31], l: [.6, 6.2, -1], fov: 30 }, D1b = { p: [1.0, 6.4, 29.6], l: [.6, 6.0, -1], fov: 30 };
  const D2a = { p: [.8, 9.2, 15.2], l: [.2, .4, .5], fov: 30 }, D2b = { p: [.3, 8.6, 14.0], l: [.1, .3, .4], fov: 30 };
  const D3a = { p: [-1.0, 6.8, 27.5], l: [.4, 3.4, -1], fov: 30 }, D3b = { p: [-.4, 6.4, 25.8], l: [.6, 3.2, -1], fov: 30 };
  const D4a = { p: [1.2, 6.8, 27.5], l: [.6, 3.4, -1], fov: 30 }, D4b = { p: [1.4, 7.6, 16.5], l: [1.0, .6, .6], fov: 30 }, D3R = { p: [-1.6, 7.4, 14.6], l: [-2.0, .4, .7], fov: 30 };
  const cams = [camPath([{ t: T0, ...D1a }, { t: tHH - .35, ...D1b }], { in: false, out: false }),
    camPath([{ t: tHH - .35, ...D1b }, { t: tHH + 1.3, ...D2a }]), camPath([{ t: tHH + 1.3, ...D2a }, { t: ERA70, ...D2b }], { in: false, out: false }),
    camPath([{ t: ERA70, ...D2b }, { t: ERA70 + 2.2, ...D3a }]), camPath([{ t: ERA70 + 2.2, ...D3a }, { t: t54r - .7, ...D3b }], { in: false, out: false }),
    camPath([{ t: t54r - .7, ...D3b }, { t: t54 + .3, ...D3R }]), camPath([{ t: t54 + .3, ...D3R }, { t: ERA25, ...D3R }], { in: false, out: false }),
    camPath([{ t: ERA25, ...D3R }, { t: ERA25 + 1.8, ...D4a }]), camPath([{ t: ERA25 + 1.8, ...D4a }, { t: tNr - .2, ...D4a }], { in: false, out: false }), camPath([{ t: tNr - .2, ...D4a }, { t: END + .3, ...D4b }], { out: false })];
  const bounds = [T0, tHH - .35, tHH + 1.3, ERA70, ERA70 + 2.2, t54r - .7, t54 + .3, ERA25, ERA25 + 1.8, tNr - .2];
  const cam = t => { let i = 0; while (i < cams.length - 1 && t >= bounds[i + 1]) i++; const c = cams[i](t); if ([0, 2, 4, 6, 8].includes(i)) c.p.add(breathe(t, .012, 3)); return c; };

  SFX.push({ t: T0, kind: 'room', world: 'street_day', until: tPrices, gain: .6 }, { t: tPrices - .2, kind: 'timelapse', dur: tSave - tPrices + .6, gain: .5 },
    { t: tPrices + .5, kind: 'room', world: 'wind_overcast', until: ERA70 + .3, gain: .5 }, { t: ERA70, kind: 'timelapse', dur: 1.1, gain: .6 }, { t: ERA70 + .5, kind: 'room', world: 'street_day', until: ERA25 + .2, gain: .45 },
    { t: ERA25, kind: 'timelapse', dur: 1.1, gain: .6 }, { t: ERA25 + .5, kind: 'room', world: 'street_day', until: END + .3, gain: .5 },
    { t: tEvery - .1, kind: 'paper', dur: .65, gain: .55 }, { t: tEvery + .5, kind: 'paperland', gain: .5 }, { t: tHH - .35, kind: 'whoosh', dur: 1.7, gain: .15 },
    ...[1, 2, 3, 4, 5, 6, 7].map(i => ({ t: tPrices - .2 + (tSave + .6 - tPrices) * i / 8, kind: 'paper', dur: .18, gain: .25 })),
    { t: t23 - .02, kind: 'stamp', gain: 1 }, { t: t9k - .02, kind: 'stamp', gain: 1 }, { t: t417 - .02, kind: 'stamp', gain: 1 }, { t: t87 - .02, kind: 'stamp', gain: 1 });

  const shot = { id: 'window', t0: T0, t1: END + 1, world: w,
    frame(t, f) {
      const era = t < ERA70 ? 0 : t < ERA25 + .5 ? 1970 : 2025;
      const pa = photoAt(t); paintOut(t, season(t), pa ? { flash: pa.flash } : null);
      setPrint(era === 1970 ? 'p_clearing_1973' : era === 2025 ? 'p_springville_2022' : null, era === 1970 ? ease(ramp(t, ERA70 + .3, ERA70 + .9)) : era === 2025 ? ease(ramp(t, ERA25 + .5, ERA25 + 1.0)) : 0);
      const mi = era ? 0 : Math.min(7, Math.floor(8 * ramp(t, tPrices - .2, tSave + .4))); drawCal(mi, era);
      const sn = clamp(season(t) - 1), el = lerp(.62, .42, sn), I = era ? 2.2 : lerp(2.4, .9, sn);
      setSun(sunAz(t), el, I, sn > .5 ? '#e6ecf2' : '#fff1dc'); hemi.intensity = .3 + .18 * sn;
      sway(t); rule.setOpen(kRule(t));
      m54.visible = era === 1970 && t > t54 - .05; m95.visible = era === 2025 && t > tNine - .05;
      // stamps print onto the sheet and the band on their words
      const sk = (a) => ease(ramp(t, a - .04, a + .12));
      if (era === 1970) { drawListing(1970, sk(t23)); drawBand(1970, sk(t9k)); } else if (era === 2025) { drawListing(2025, sk(t417)); drawBand(2025, sk(t87)); } else { drawListing(0, 0); drawBand(0, 0); }
      const k = togetherK(t); stubs[0].position.set(lerp(-1.9, -.95, k), .012, lerp(.25, .52, k)); stubs[0].rotation.z = lerp(.16, .02, k); stubs[1].position.set(lerp(1.15, .85, k), .016, lerp(.7, .5, k)); stubs[1].rotation.z = lerp(-.2, -.03, k);
      const bk = bandK(t); band.visible = bk > .001; band.position.set(-.05, .03 + .5 * (1 - bk), lerp(.95, .62, bk)); band.rotation.z = .02;
      // the dissolve from the title on the brochure
      const aB = 1 - ease(ramp(t, T0, T0 + .7));
      if (aB > .001) showBro({ band: .28, lift: 1, lblPay: 1, lblIn: 1, lblLow: 1, tag: 1, sway: 0 }, { u: .5, v: .5, span: 1.05 }, f, { dim: 150, night: .5, alpha: aB }); else PH.hide();
      const c = cam(t), d = v => c.p.distanceTo(V(...v));
      const focus = t < tHH ? d([0, 3, 0]) : t < ERA70 + .5 ? d([0, .2, .6]) : (t > t54r - .7 && t < ERA25 + .5) || t > tNr - .2 ? d([c.l.x, .2, ZR]) : d([0, 2.2, .2]);
      const moving = (t > tEvery - .15 && t < tEvery + 1) || (t > tPrices - .3 && t < tSave + .5) || t < T0 + .1 || (t > ERA70 - .1 && t < ERA70 + 1.2) || (t > ERA25 - .1 && t < ERA25 + 1.3) || (t > tNothing - .2);
      return { cam: c, dof: { focus, aperture: t < tHH ? .00035 : .0006 }, grade: { sh: '#5a6b8a', hi: era === 1970 ? '#ffd9a0' : '#f0d6a8', sp: .05, vig: .3 }, exposure: .9, shadow: moving };
    },
    ov(t) {
      let h = '';
      // the title's dissolve (the cream title fades with the brochure)
      const aT = 1 - ease(ramp(t, T0, T0 + .55));
      if (aT > .001) h += `<div style="position:absolute;left:0;right:0;top:380px;text-align:center;opacity:${aT}"><div style="font:800 104px/1.06 Fraunces;color:#f4ead4;text-shadow:0 4px 30px rgba(10,8,6,.55)">Why Buying a House<br>in America Got So Hard</div></div>`;
      const era = t < ERA70 ? 0 : t < ERA25 + .5 ? 1970 : 2025;
      // badges and credits
      if (!era) { const a = vis(t, T0 + .6); h += badges(['MD', 'IL'], a); }
      else { const ph = era === 1970 ? 'Photograph · near the Potomac River · April 1973 · John Neubauer · DOCUMERICA (EPA) · National Archives' : 'Photograph · Springville, Utah · 2022 · Carol M. Highsmith · Library of Congress';
        const a = vis(t, (era === 1970 ? ERA70 : ERA25) + .5), aw = era === 1970 ? 1 - ease(ramp(t, ERA25, ERA25 + .4)) : 1;
        h += badges(['M', 'MD', 'IL'], a * aw) + credit(`${ph}<br>Census Bureau: New Residential Sales; CPS ASEC H-5`, a * aw); }
      // d1: the title, then the model's question
      const tA = vis(t, tDown - .1, tAsks - .3);
      if (tA > .001) h += `<div style="position:absolute;left:96px;top:${190 + 10 * (1 - tA)}px;opacity:${tA}"><div style="font:800 84px/1.05 Fraunces;color:#1d2430;text-shadow:0 2px 20px rgba(250,246,238,.9)">the down-payment clock</div>
        <div style="font:600 42px/1.3 Inter;color:#3a4250;margin-top:12px;opacity:${vis(t, tDoesnt - .05)}">not how long anyone actually saved</div></div>`;
      const qA = vis(t, tAsks - .05, tHH + .9);
      if (qA > .001) h += `<div style="${CARD};left:96px;top:${190 + 10 * (1 - qA)}px;opacity:${qA}"><div style="display:flex;align-items:center;gap:16px"><span style="font:800 34px/1 Inter;letter-spacing:4px;color:#f6ecd6;background:#5a3f8c;padding:9px 14px 8px;border-radius:6px">MODEL</span>
        <span style="font:800 46px/1.2 Inter">how long saving would take</span></div><div style="font:600 42px/1.3 Inter;color:#4c5866;margin-top:8px;opacity:${vis(t, tNothing - .1)}">if nothing else changed</div></div>`;
      // d2: the assumptions, each beside its object
      const Pb = proj(w, [-.05, .03, .62]), Pe = proj(w, [-3.2, .02, .3]), hA = vis(t, tEvery + .3, tSav - .3), iA = vis(t, tNo - .1, ERA70 + .2), pA = vis(t, tPrices - .05, ERA70 + .5);
      if (hA > .001 && onScreen(Pb)) h += lead(Pb.x, Pb.y, Pb.x + 120, Pb.y - 250, hA) + `<div style="${CARD};left:${Pb.x + 60}px;top:${Pb.y - 380 + 10 * (1 - hA)}px;opacity:${hA}"><div style="font:800 46px/1.2 Inter">household income</div><div style="font:600 42px/1.25 Inter;color:#4c5866">= everyone combined</div></div>`;
      if (iA > .001 && onScreen(Pe)) h += lead(Pe.x, Pe.y, Pe.x - 60, Pe.y - 230, iA) + `<div style="${CARD};left:${Pe.x - 300}px;top:${Pe.y - 350 + 10 * (1 - iA)}px;opacity:${iA}"><div style="font:800 46px/1.2 Inter">interest: 0.00</div><div style="font:600 40px/1.25 Inter;color:#4c5866">the savings earn nothing</div></div>`;
      if (pA > .001) h += `<div style="${CARD};right:96px;top:${190 + 10 * (1 - pA)}px;opacity:${pA}"><div style="font:800 46px/1.2 Inter">prices and pay</div><div style="font:600 42px/1.25 Inter;color:#4c5866">held still while you save</div></div>`;
      // d3 / d4: era tag, the stamped figures as cards, the reading at the mark
      const eA = era === 1970 ? vis(t, t1970 - .1, ERA25) : era === 2025 ? vis(t, t2025 - .1) : 0;
      if (eA > .001) h += `<div style="position:absolute;left:96px;top:${236 + 10 * (1 - eA)}px;opacity:${eA};font:800 110px/1 Fraunces;color:${era === 1970 ? '#7a3f12' : '#26303c'};text-shadow:0 2px 24px rgba(250,246,238,.85)">${era}</div>`;
      const Pl = proj(w, [3.7, 1.4, .1]), Pbd = proj(w, [-.05, .03, .62]);
      const fig = (P, a, big, small, dx, dy, col, fx) => a > .001 && onScreen(P, 400) ? lead(P.x, P.y, fx ? 330 : P.x + dx * .7, fx ? 520 : P.y + dy * .7, a, col) + `<div style="${CARD};left:${fx ? 96 : P.x + dx}px;top:${(fx ? 400 : P.y + dy) + 10 * (1 - a)}px;opacity:${a};background:rgba(250,246,238,.95)"><div style="font:600 38px/1.2 Inter;color:#4c5866">${small}</div><div style="font:800 64px/1.1 Fraunces;color:${col}">${big}</div></div>` : '';
      if (era === 1970) { h += fig(Pl, vis(t, t23 - .05, tE03 + .3), '≈ $23,000', 'median new home', 220, -260, '#7a3f12') + fig(Pbd, vis(t, t9k - .05, tE03 + .3), 'under $9,000', 'household income a year', 0, 0, '#7a3f12', 1); }
      if (era === 2025) { h += fig(Pl, vis(t, t417 - .05, END), '≈ $417,000', 'median new home', 220, -260, '#26303c') + fig(Pbd, vis(t, t87 - .05, END), '≈ $87,000', 'household income a year', 0, 0, '#26303c', 1); }
      const mark = (y, tt, t1, col, yr) => { const P = proj(w, [at(y), .02, ZR + .4]), a = vis(t, tt + .02, t1); return a > .001 && onScreen(P, 200) ? lead(P.x, P.y, P.x, P.y - 70, a, col) + `<div class="fig" style="left:${P.x - 60}px;top:${P.y - 190 + 10 * (1 - a)}px;opacity:${a};font-size:104px;color:${col};text-shadow:0 2px 14px rgba(250,246,238,.95)">${y}<span style="font-size:46px;font-weight:600;color:#1d2430;margin-left:12px">years</span></div>` : ''; };
      if (era === 1970) h += mark(5.4, t54, ERA25 - .2, '#7a3f12');
      if (era === 2025) h += mark(9.5, tNine, END + 2, '#9a5a0c');
      return h;
    } };
  window.SFX = SFX;
  return { shots: [shot] };
}
