// Phase 8 · KD · Act 1, sequences A and B (0 to 49.6 s) plus the act's two returns to these worlds: F3, "It has two"
// (198.7 to 203.0 s) in the 2025 kitchen, and G1, the 1981 price tag (203.0 to 220.6 s) at the loan desk.
// Built from phase7d/anim/T1o.js (unchanged there). Phase 8 changes, per the user's Phase 8 notes:
//   0.0 to 7.2   "9.5 years" is set large over the Springville photograph on "Nine", with its model qualifier; on the
//                crane it travels down to the rule's mark and becomes the mark's reading (the folding-rule explanation
//                follows unchanged). The landing camera is moved so the jar's label reads whole.
//   19 to 24     the 1970 card ("same goal") arrives on "same", before the 5.4 reading, not with it.
//   47.0 to 49.6 the desk holds, then the camera pushes down onto the 1981 brochure lying by the price tag; the last
//                0.4 s dissolves into the brochure module's own print (BRO.js), which carries sequence C.
//   F3 / G1      see the notes at those shots.
import { THREE, world, postChain, camPath, ease, ease3, out3, sm, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, wfindEnd, K, breathe } from '../../phase7/anim/rt.js';
import { buildS01 } from '../../phase6b/keyframes/s01.js';
import { build1970 } from '../../phase7/anim/w01.js';
import { buildS03 } from '../../phase7/anim/w03.js';
import * as PH from '../../phase7b/anim/ph.js';
import { paperTex, paper, contact, std, mesh, rbox, box, rng, woodTex } from '../../phase6b/keyframes/lib.js';
import { makeSlip, eraLights } from '../../phase7/anim/slip.js';
import { makeRule, makeMark } from '../../phase7c/anim/rule.js';
import * as BR from './brochure.js';
import { show as showBro } from './BRO.js';

const SFX = [];
const W1 = (k, w, n = 0) => wfind(k, w, n), W1e = (k, w, n = 0) => wfindEnd(k, w, n);
const Q = new URLSearchParams(location.search);
const DBG = Q.get('cam') ? Q.get('cam').split(',').map(Number) : null;   // review only: cam=px,py,pz,lx,ly,lz,fov
const dbgCam = c => { const D = window.__cam || DBG; return D ? { p: V(D[0], D[1], D[2]), l: V(D[3], D[4], D[5]), fov: D[6] || 30, roll: 0 } : c; };   // review only

// ── shared label look: a cream card with a fine leader to the point of the instrument it names ──
const CARD = 'position:absolute;background:rgba(250,246,238,.92);border-radius:10px;box-shadow:0 4px 18px rgba(30,30,40,.16);padding:12px 20px 14px;color:#1d2430';
const lead = (ax, ay, bx, by, a, col = '#2a2f3a') => a > .001 ? `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;opacity:${a.toFixed(3)}"><path d="M${ax} ${ay} L${bx} ${by}" stroke="${col}" stroke-width="3" fill="none"/><circle cx="${ax}" cy="${ay}" r="7" fill="${col}"/></svg>` : '';
const onScreen = (q, m = 40) => q.z < 1 && q.x > -m && q.x < 1920 + m && q.y > -m && q.y < 1080 + m;

export default async function () {
  // ───────────────────────────── world 1: the kitchen, 2025 and 1970 in one room ─────────────────────────────
  const wk = await world({ fov: 32, exposure: .9, envIntensity: .32 });
  const g25 = new THREE.Group(), g70 = new THREE.Group(); wk.scene.add(g25, g70);
  const s01 = buildS01({ scene: g25, camera: wk.camera, renderer: wk.renderer }, { jarFace: Math.atan2(.8 - 7.7, 18.5 + 1.2) });
  const s70 = build1970(g70);
  // 7C: the hourglasses, their tags, strings and contact shadows leave both counters
  const near = (o, x, z, e = .06) => Math.abs(o.position.x - x) < e && Math.abs(o.position.z - z) < e;
  const strip = (g, spots) => g.children.forEach(o => { if (o.geometry && o.geometry.type === 'TubeGeometry') { o.geometry.computeBoundingBox(); const b = o.geometry.boundingBox; if (b.max.x < 3.5 && b.min.x > -3.6) o.visible = false; }
    if (spots.some(([x, z]) => near(o, x, z))) o.visible = false; });
  s01.glass.visible = false; s01.tag.visible = false; strip(g25, [[-3.5, -1.4], [.85, 2.2], [13.5, -4.2]]);
  s70.glass70.visible = false; s70.tag70.visible = false; strip(g70, [[-3.5, -1.4], [-.3, 1.5]]);

  // the rule: leaves are years; 9.5 lands in front of the 2025 jar, the 1970 tin stands at 5.4
  const L = 1.55, X0 = 7.7 - 9.5 * L, ZR = 1.3, at = y => X0 + y * L;
  const RW = .28, RT = .05;   // drawn a little wider than a real rule so the year numerals read on a phone
  const r25 = makeRule({ L, W: RW, T: RT, style: 'y2025', seed: 5 }), r70 = makeRule({ L, W: RW, T: RT, style: 'enamel', seed: 9 });
  r25.group.position.set(X0, 0, ZR); r70.group.position.set(X0, 0, ZR); g25.add(r25.group); g70.add(r70.group);
  const m25 = makeMark({ color: '#b3261e', len: 1.05 }); m25.position.set(at(9.5), 0, ZR); g25.add(m25);
  const m70 = makeMark({ color: '#9e2b24', len: 1.05, seed: 7 }); m70.position.set(at(5.4), 0, ZR); g70.add(m70);
  const X70 = at(5.4); s70.tin.position.x = X70; g70.children.forEach(o => { if (near(o, 7.7, -1.2) && o !== s70.tin) o.position.x = X70; });
  // turn the tin's hand-lettered band toward the long view down the rule
  s70.tin.rotation.y = Math.atan2(.6 - X70, 17.6 + 1.2) - Math.atan2(2.6 - 7.7, 20.5 + 1.2);

  // the photographs as prints in plain standing frames at the far end of each era's counter, facing down the rule
  await PH.load(['p_springville_2022', 'p_clearing_1973', 'p_heritage_1982']);
  const LEAN = .14, PZ = -5.62;
  function makePrint(n, PW, b, PX, g) { const im = PH.img(n), ar = im.height / im.width, Wd = PW + 2 * b, Hh = PW * ar + 2 * b;
    const c = document.createElement('canvas'), S = 2048 / Wd; c.width = 2048; c.height = Math.round(Hh * S); const x2 = c.getContext('2d');
    x2.fillStyle = '#f2ede2'; x2.fillRect(0, 0, c.width, c.height); x2.drawImage(im, b * S, b * S, PW * S, PW * ar * S);
    const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(Wd, Hh), std({ map: T, roughness: .62 }));
    m.rotation.x = -LEAN; m.position.set(PX, Hh / 2 * Math.cos(LEAN) + .01, PZ - Hh / 2 * Math.sin(LEAN)); m.castShadow = true; m.receiveShadow = true; g.add(m);
    contact(Wd, .5, .35, g, PX, .004, PZ + .2);
    const nrm = V(0, Math.sin(LEAN), Math.cos(LEAN)), d = PW / (2 * Math.tan(16 * Math.PI / 180) * 16 / 9);
    return { m, grp: m, close: { p: m.position.clone().add(nrm.clone().multiplyScalar(d)).toArray(), l: m.position.toArray(), fov: 32 }, Wd, Hh }; }
  const pr25 = makePrint('p_springville_2022', 3.0, .12, 10.75, g25);
  const pr70 = makePrint('p_clearing_1973', 1.7, .09, 4.45, g70);

  const JR0 = s01.jar.rotation.y;
  const L25 = eraLights(g25), L70 = eraLights(g70);
  const bg25 = new THREE.Color('#c9d2d8'), bg70 = new THREE.Color('#d9c29a'), fog25 = new THREE.Color('#d7dde2'), fog70 = new THREE.Color('#d8c49c');
  wk.scene.background = bg25.clone(); wk.scene.fog = new THREE.Fog(fog25.clone(), 34, 80);
  postChain(wk, { ao: .9, aoRadius: .5, dof: { focus: 12.5, aperture: .0007, maxblur: .007 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });
  const slip = makeSlip(wk.renderer, { normal: [1, 0, .22], glow: '#ffc56e', width: .5 });
  slip.addEra(g70, -1); slip.addEra(g25, 1);

  // ── timing, all from the words ──
  const tNine = W1('c0_01.1', 'nine'), tHalf = W1('c0_01.1', 'half'), tYrs = W1('c0_01.1', 'years'), tNot = K('c0_01.2').s, tDown = W1('c0_01.3', 'down'), tPay = W1e('c0_01.3', 'payment');
  const tModel = W1('c0_02.1', 'model'), tReal = W1('c0_02.1', 'real'), tSav = W1e('c0_02.1', 'savings'), tTenth = W1('c0_02.1', 'tenth'), tInc = W1e('c0_02.1', 'income'), tYear = W1e('c0_02.1', 'year');
  const tToward = W1('c0_02.1', 'toward'), t20 = W1('c0_02.1', '20%'), tDn = W1e('c0_02.1', 'down'), tMed = W1('c0_02.1', 'median', 1), tHome = W1e('c0_02.1', 'home'), t2025 = W1('c0_02.1', '2025.'), tEnd02 = K('c0_02.1').e;
  const t1970 = W1('c0_03.1', '1970'), tSame = W1('c0_03.1', 'same'), t54 = W1('c0_03.1', '5.4'), tYet = K('c0_04.1').s;
  const tJust = W1('c0_01.3', 'just'), tSave = W1('c0_01.3', 'save'), CUT1 = -1, KS = tJust - .05, KE = tYet - .02, CUT = 27.35;
  const SW0 = t1970 - .1, SW1 = SW0 + 3.2, D0 = -13, D1 = 19;
  const frontAt = t => lerp(D0, D1, ease(ramp(t, SW0, SW1)));
  // the rule's openness by time: two swings for the hook (leaves 9 and 10, a click on "Nine" and on "half"); the 1970
  // rule folds back from 10 to 6 leaves in four swings ending on "5.4"
  const k25 = t => 8 + ease(ramp(t, tSave - .1, tSave + .3)) + ease(ramp(t, tDown - .34, tDown + .1));   // 7D: the two swings on "save" and "down"
  const FB = [t54 - .74, t54];   // fold-back window
  const k70 = t => 10 - 4 * clamp((t - FB[0]) / (FB[1] - FB[0]));
  const clickAt = [tSave + .3, tDown + .1]; for (let i = 1; i <= 4; i++) clickAt.push(FB[0] + (FB[1] - FB[0]) * i / 4);

  // ── cameras: the hook close on the last leaves; the print held, then a crane back past the jar until the rule
  // runs out of frame toward the viewer; a cut on the new sentence to the rule's first leaf; a lateral track along
  // the leaves to the mark on "put toward"; a rise to the whole instrument; a slow push in through 1970 ──
  const HOOK0 = { p: [5.15, 3.0, 6.9], l: [7.05, .12, 1.0], fov: 30 }, HOOK1 = { p: [5.5, 2.8, 6.45], l: [7.3, .12, 1.0], fov: 29 };
  const KC = K('c0_02.1').s - .12;   // the cut to the first leaf, in the pause before "That's a model"
  const CRB = { p: [8.5, 3.0, 5.4], l: [7.6, 1.1, -1.8], fov: 32 };
  const KWIDE = { p: [-8.2, 4.4, 9.2], l: [4.6, .6, -1.5], fov: 34 }, KWIDE1 = { p: [-8.0, 4.3, 8.9], l: [4.6, .6, -1.5], fov: 33.4 };
  const START0 = { p: [-8.8, 3.9, 6.6], l: [-4.6, .2, .9], fov: 34 }, START1 = { p: [-8.55, 3.85, 6.5], l: [-4.35, .2, .9], fov: 34 };
  const MARK0 = { p: [5.4, 3.4, 7.2], l: [5.8, .7, .3], fov: 34 }, MARK1 = { p: [5.6, 3.35, 7.0], l: [5.95, .7, .3], fov: 34 };
  const WIDE2 = { p: [.6, 12.5, 15.5], l: [.6, .5, -.5], fov: 32 }, PUSH = { p: [1.4, 10.9, 13.4], l: [1.4, .4, -.6], fov: 32 };
  const tTrack0 = tToward - .1, tTrack1 = t20 + .55, HOLD = KS + .32;
  // 7D: the crane lands low behind the mark, the print still standing, soft, beyond it
  const CRB7 = { p: [11.0, 2.0, 2.6], l: [9.9, .75, -3.0], fov: 32 }, LAND0 = { p: [10.65, 2.6, 7.6], l: [7.85, .95, -.6], fov: 31 }, LAND1 = { p: [10.45, 2.55, 7.3], l: [7.8, .95, -.65], fov: 30.6 };   // 8: 0.45 left, the jar's label whole
  const camK = [
    camPath([{ t: -.2, ...HOOK0 }, { t: KS, ...HOOK1 }], { in: false, out: false }),
    camPath([{ t: KS, ...pr25.close }, { t: HOLD, ...pr25.close }], { in: false, out: false }),
    camPath([{ t: HOLD, ...pr25.close }, { t: tSave + .2, ...CRB7 }, { t: tDown + .25, ...LAND0 }], { in: false }),
    camPath([{ t: tDown + .25, ...LAND0 }, { t: KC, ...LAND1 }], { in: false, out: false }),
    camPath([{ t: KC, ...START0 }, { t: tTrack0, ...START1 }], { in: false, out: false }),
    camPath([{ t: tTrack0, ...START1 }, { t: tTrack1, ...MARK0 }]),
    camPath([{ t: tTrack1, ...MARK0 }, { t: tEnd02 - 1.0, ...MARK1 }], { in: false, out: false }),
    camPath([{ t: tEnd02 - 1.0, ...MARK1 }, { t: tEnd02 + 1.0, ...WIDE2 }]),
    camPath([{ t: tEnd02 + 1.0, ...WIDE2 }, { t: KE + .1, ...PUSH }], { in: false }),
  ];
  const bounds = [-1, KS, HOLD, tDown + .25, KC, tTrack0, tTrack1, tEnd02 - 1.0, tEnd02 + 1.0];
  const kcam = t => { let i = 0; while (i < camK.length - 1 && t >= bounds[i + 1]) i++; const c = camK[i](t); if (i === 0 || i === 3 || i === 4 || i === 6) c.p.add(breathe(t, .01, 2)); return dbgCam(c); };
  const focusAt = t => { const c = kcam(t), d = v => c.p.distanceTo(V(...v));
    if (t < CUT1) return lerp(d([at(8.6), .1, ZR]), d([at(9.5), .1, ZR]), ease(ramp(t, tHalf - .3, tHalf + .3)));
    if (t < HOLD) return c.p.distanceTo(pr25.m.position);
    if (t < KC) return lerp(c.p.distanceTo(pr25.m.position), d([at(9.5), .1, ZR]), ease(ramp(t, tSave, tDown + .2)));
    if (t < tTrack0) return d([at(.9), .1, ZR]);
    if (t < tTrack1) return d([c.l.x, .1, ZR]);
    if (t < tEnd02 - 1.0) return d([at(9.5), .1, ZR]);
    if (t < SW1) return lerp(d([at(9.5), .1, ZR]), d([at(4.5), .1, ZR]), ease(ramp(t, tEnd02 - 1.0, tEnd02 + 1.0)));
    return lerp(d([at(4.5), .1, ZR]), d([X70, .4, ZR]), ease(ramp(t, SW1, SW1 + 1))); };
  const aperture = t => t < HOLD ? .0006 : t < KC ? lerp(.0006, .0012, ease(ramp(t, tSave, tDown + .2))) : t < tEnd02 - 1.0 ? .0009 : .00045;

  SFX.push({ t: 0, kind: 'room', world: 'site_morning', until: KS + .5, gain: .55 }, { t: KS, kind: 'room', world: 'kitchen25', until: SW0 + 1.2 },
    { t: SW0 + .9, kind: 'room', world: 'kitchen70', until: KE }, { t: HOLD, kind: 'whoosh', dur: tDown + .25 - HOLD, gain: .3 }, { t: KC - .02, kind: 'cut_soft', gain: .5 }, { t: tTrack0, kind: 'whoosh', dur: tTrack1 - tTrack0, gain: .22 });
  clickAt.forEach((t, i) => SFX.push({ t, kind: 'rule_click', gain: i < 2 ? 1 : .8 }));
  SFX.push({ t: SW0, kind: 'slip', dur: SW1 - SW0 });

  // ── photographs: views and labels ──
  const FS = 'saturate(.95) contrast(1.03)', FH = 'saturate(.9) contrast(1.04)';
  const vSpring = t => PH.move({ u: .5, v: .63, span: .42 }, { u: .5, v: .5, span: 1.0 }, ease(ramp(t, 0, KS - .45)));   // 7D: one slow pull back from a porch to the street, settling in the pause before "Just"
  const vHer = t => PH.move({ u: .34, v: .70, span: .66 }, { u: .50, v: .70, span: .98 }, ease(ramp(t, tYet, CUT + .5)));
  const srcSpring = a => PH.srcBadge('PH', 'Photograph · Springville, Utah · 2022', a) + PH.srcCredit('Carol M. Highsmith · Library of Congress', a);
  const srcHer = a => PH.srcBadge('PH', 'Photograph · Winchester, Va. · 1982', a) + PH.srcCredit('Heritage Savings and Loan · John Margolies · Library of Congress', a);
  // ── 8: the reading, large over the photograph on "Nine", with its qualifier; on the crane it travels to the mark ──
  const CREAM = [246, 236, 214], AMB = [154, 90, 12];
  function fig9(t, Pm) {
    const a = vis(t, tNine - .1) * (1 - sm(t, KC - .25, KC + .1));
    if (a <= .001) return '';
    const k = Pm ? ease(ramp(t, HOLD + .1, tDown + .2)) : 0, tx = Pm ? clamp(Pm.x + 250, 60, 1500) : 120, ty = Pm ? clamp(Pm.y - 70, 60, 880) : 240;
    const x = lerp(120, tx, k), y = lerp(240, ty, k), fs = lerp(260, 110, k), ys = lerp(100, 50, k), c = CREAM.map((v, i) => Math.round(lerp(v, AMB[i], k)));
    const yA = vis(t, tYrs - .12), qA = vis(t, tYrs + .3) * (1 - ease(ramp(t, HOLD, HOLD + .35))), scr = a * (1 - ease(ramp(t, HOLD, HOLD + .6)));
    const sh = k < .5 ? '0 4px 36px rgba(8,12,20,.55)' : '0 2px 14px rgba(250,246,238,.95)';
    let h = scr > .001 ? `<div style="position:absolute;left:0;top:0;width:1150px;height:1080px;opacity:${scr.toFixed(3)};background:linear-gradient(90deg,rgba(10,14,22,.62),rgba(10,14,22,.38) 55%,rgba(10,14,22,0))"></div>` : '';
    if (Pm && k > .6 && onScreen(Pm)) h += lead(Pm.x, Pm.y, Pm.x + 230, Pm.y - 10, a * ease(ramp(t, tDown - .1, tDown + .25)));
    h += `<div class="fig" style="left:${x}px;top:${y + 12 * (1 - vis(t, tNine - .1))}px;opacity:${a};font-size:${fs}px;color:rgb(${c});text-shadow:${sh};white-space:nowrap">9.5<span style="font-size:${ys}px;font-weight:600;margin-left:${lerp(26, 14, k)}px;opacity:${yA};color:${k < .5 ? '#f6ecd6' : '#1d2430'}">years</span></div>`;
    if (qA > .001) h += `<div style="position:absolute;left:${x + 6}px;top:${y + 268 + 8 * (1 - qA)}px;opacity:${qA};display:flex;align-items:center;gap:18px;white-space:nowrap">
      <span style="font:800 36px/1 Inter;letter-spacing:4px;color:#f6ecd6;background:#5a3f8c;padding:9px 14px 8px;border-radius:6px">MODEL</span>
      <span style="font:600 44px/1.2 Inter;color:#f6ecd6;text-shadow:0 2px 16px rgba(8,12,20,.6)">years of saving for a down payment, 2025</span></div>`;
    return h;
  }
  const shotPA = { id: 'springville', t0: -1, t1: KS, world: null,
    frame(t, f) { PH.draw([{ n: 'p_springville_2022', v: vSpring(t), filter: FS }], { f, grain: .14, vig: .3 }); return {}; },
    ov(t) { return fig9(t, null) + srcSpring(vis(t, .4)); } };
  const shotPB = { id: 'heritage', t0: KE, t1: CUT, world: null,
    frame(t, f) { PH.draw([{ n: 'p_heritage_1982', v: vHer(t), filter: FH }], { f, grain: .2, vig: .34 }); return {}; },
    ov(t) { return srcHer(vis(t, KE + .15)); } };

  // ── the kitchen shot ──
  const shotK = {
    id: 'kitchen', t0: -1, t1: KE, world: wk,
    frame(t) {
      if (t >= CUT1 && t < KS) t = KS;   // (never drawn: the photograph shot owns this span)
      const cam = kcam(t);
      r25.setOpen(k25(t)); r70.setOpen(k70(t));
      s01.jar.rotation.y = JR0 + (t >= KS && t < KC ? .652 : 0);   // 8: the label turned to the landing camera (it read "WN PAYMENT")
      let d = frontAt(t), kf = Math.sin(Math.PI * ramp(t, SW0, SW1));
      slip.set(t < SW0 ? D0 - 5 : d, kf);
      // the photograph fades off over its own print as the camera leaves it
      const aIn = t >= KS ? 1 - ease(ramp(t, KS, KS + .35)) : 0;
      if (aIn > .001) PH.draw([{ n: 'p_springville_2022', v: vSpring(t), filter: FS }], { f: Math.round(t * 30), grain: .14, vig: .3, alpha: aIn }); else PH.hide();
      const p = ease(ramp(t, SW0 + .5, SW1 - .2));
      L25.L.forEach(([l, i0]) => l.intensity = i0 * (1 - p)); L70.L.forEach(([l, i0]) => l.intensity = i0 * p);
      L25.blockers.forEach(b => b.castShadow = p < .5); L70.blockers.forEach(b => b.castShadow = p >= .5);
      wk.scene.background.copy(bg25).lerp(bg70, p); wk.scene.fog.color.copy(fog25).lerp(fog70, p);
      const grade = { sh: p < .5 ? '#5a6b8a' : '#5a4a3a', hi: p < .5 ? '#f0d6a8' : '#ffd9a0', sp: .05 + .01 * p, vig: .3 + .02 * p };
      const moving = (t > tSave - .2 && t < tDown + .3) || (t > SW0 - .1 && t < SW1 + .1) || (t > FB[0] - .05 && t < FB[1] + .05) || (t > KS - .05 && t < KS + .05);
      return { cam, dof: { focus: focusAt(t), aperture: aperture(t) }, grade, exposure: .9 + .02 * p, shadow: moving };
    },
    ov(t) {
      const p = ease(ramp(t, SW0 + .5, SW1 - .2)), dF = frontAt(t), passed = x => t >= SW0 && dF > x * .977 + ZR * .215;   // has the front reached this point?
      const close = t < tEnd02 + .3, wide = vis(t, tEnd02 + .05);   // close views: one full label per part; the whole view: compact labels (they cross on the rise)
      let h = badges(['MD', 'IL'], vis(t, tYrs) * (t < CUT1 ? 1 : vis(t, tPay - .1))) + credit('Census Bureau: CPS ASEC H-5; New Residential Sales', vis(t, tPay + .2));
      const P0 = proj(wk, [X0 + .04, .06, ZR]), Pm = proj(wk, [at(9.5), .02, ZR]), P54 = proj(wk, [X70, .02, ZR]);
      // the reading at the mark: on "half" in the hook; again as the counter is revealed and on the mark close-up
      const hookA = t < CUT1 ? vis(t, tHalf + .12) : 0;
      if (hookA > .001) h += `<div class="fig" style="left:${Pm.x - 230}px;top:${Pm.y + 70 + 10 * (1 - hookA)}px;opacity:${hookA};font-size:170px;color:#9a5a0c;text-shadow:0 2px 18px rgba(250,246,238,.95)">9.5<span style="font-size:76px;font-weight:600;color:#1d2430;margin-left:16px">years</span></div>`;
      // 8: the photograph's reading carries down to the mark on the crane (it replaces the 7D label that rose here)
      if (t >= KS && t < KC + .1) h += fig9(t, Pm);
      if (t >= tTrack0 && close) { const a = vis(t, tTrack1 - .25, tEnd02 - .15);
        if (a > .001 && onScreen(Pm)) { const gA = vis(t, t20 - .05), hA = vis(t, tMed - .05), yA = vis(t, t2025 - .05), bx = Pm.x - 620, by = Pm.y - 330;
          h += lead(Pm.x, Pm.y, bx + 600, by + 230, a * gA);
          h += `<div class="fig" style="left:${bx}px;top:${by + 10 * (1 - a)}px;opacity:${a};font-size:110px;color:#9a5a0c;text-shadow:0 2px 14px rgba(250,246,238,.9)">9.5<span style="font-size:50px;font-weight:600;color:#1d2430;margin-left:14px">years</span></div>`;
          if (gA > .001) h += `<div style="${CARD};left:${bx}px;top:${by + 128 + 8 * (1 - gA)}px;opacity:${Math.min(a, gA)};width:600px">
            <div style="font:800 40px/1.2 Inter;color:#9a5a0c;letter-spacing:2px;opacity:${yA}">2025</div>
            <div style="font:700 44px/1.2 Inter">goal: 20% down<span style="opacity:${hA}"> on the median new home</span></div></div>`; } }
      // the model, on the end cap: "MODEL" on "model", "not real savings" on its words, the 7B tag's qualifiers kept
      if (t >= KC && t < tTrack1 && t > tModel - .4 && onScreen(P0, 300)) { const mA = vis(t, tModel - .05) * (1 - ease(ramp(t, tTrack0 - .1, tTrack0 + .3))), sA = vis(t, tReal - .05), oA = vis(t, tSav + .3);
        h += lead(P0.x, P0.y, P0.x, 330, mA);
        h += `<div style="${CARD};left:${P0.x - 60}px;top:${150 + 8 * (1 - mA)}px;opacity:${mA}"><div style="font:800 44px/1.1 Inter;color:#5a3f8c;letter-spacing:5px">MODEL</div>
          <div style="font:600 42px/1.25 Inter;opacity:${sA}">not real savings<span style="opacity:${oA}"> · not an observed average</span></div></div>`; }
      // one leaf = one year: a dimension string over leaf 1 on "a tenth of median household income a year"
      if (t >= KC && t < tTrack1 && t > tTenth - .2) { const bA = vis(t, tTenth - .05) * (1 - ease(ramp(t, tTrack0 - .1, tTrack0 + .3))), bk = ease(ramp(t, tTenth - .05, tTenth + .6)), off = .55;
        const A = proj(wk, [X0, .05, ZR - off]), B = proj(wk, [X0 + L, .05, ZR - off]), A0 = proj(wk, [X0, .05, ZR - .14]), B0 = proj(wk, [X0 + L, .05, ZR - .14]);
        if (onScreen(A, 1400)) { const Bx = lerp(A.x, B.x, bk), By = lerp(A.y, B.y, bk), iA = vis(t, tInc - .4), yA = vis(t, tYear - .2);
          h += `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;opacity:${bA.toFixed(3)}"><g stroke="#1d2430" stroke-width="4" fill="none">
            <path d="M${A0.x} ${A0.y} L${A.x} ${A.y - 14}"/><path d="M${B0.x} ${B0.y} L${B.x} ${B.y - 14}" opacity="${bk}"/><path d="M${A.x} ${A.y} L${Bx} ${By}"/>
            <path d="M${A.x - 10} ${A.y + 10} L${A.x + 10} ${A.y - 10}"/><path d="M${B.x - 10} ${B.y + 10} L${B.x + 10} ${B.y - 10}" opacity="${bk}"/></g></svg>`;
          h += `<div style="${CARD};left:${(A.x + B.x) / 2 - 40}px;top:${Math.min(A.y, B.y) - 150 + 8 * (1 - bA)}px;opacity:${bA}"><div style="font:800 46px/1.15 Inter">1 leaf = 1 year</div>
            <div style="font:600 40px/1.25 Inter;opacity:${iA};max-height:${(ease(iA) * 54).toFixed(1)}px;overflow:hidden">saving 10% of median household income<span style="opacity:${yA}"> a year</span></div></div>`; } }
      // the whole instrument: compact labels, rewritten as the time front passes each one
      if (wide > .001) { const e0 = passed(X0), fA = vis(t, tEnd02 + .3);   // 7C review: the fine print is never spoken, so it arrives in the pause after "2025." and stays through 1970
        h += lead(P0.x, P0.y, P0.x + 20, P0.y - 122, wide, e0 ? '#3a2414' : '#2a2f3a');
        h += `<div style="${CARD};left:${Math.max(70, P0.x - 40)}px;bottom:${1080 - P0.y + 120}px;white-space:nowrap;opacity:${wide};${e0 ? 'background:rgba(246,236,214,.94)' : ''}">
          <div style="font:800 40px/1.1 Inter;color:${e0 ? '#7a3f12' : '#5a3f8c'};letter-spacing:4px">${e0 ? 'SAME MODEL' : 'MODEL'}</div>
          <div style="font:600 40px/1.25 Inter">${e0 ? '1970 prices and pay' : 'not real savings · not an observed average'}</div>
          <div style="font:600 40px/1.25 Inter;opacity:${fA}">no interest · prices and pay held still</div></div>`;   // 7C review: three lines at phone size (the unit was shown on leaf 1)
        // the 2025 reading below the mark; when the 1970 room reaches it, it shrinks to a grey ghost tag of itself
        const fx = x => x * .977 + ZR * .215, gk = t < SW0 ? 0 : clamp((dF - fx(at(9.5))) / 1.6), n25 = wide * (1 - gk), gh25 = wide * gk;
        h += lead(Pm.x, Pm.y + 4, Pm.x, Pm.y + 44, n25);
        if (n25 > .001) h += `<div style="position:absolute;right:${1920 - Pm.x - 20}px;top:${Pm.y + 44}px;opacity:${n25};display:flex;align-items:flex-start;gap:16px">
          <div style="${CARD};position:static;padding:8px 18px 10px;font:800 40px/1.2 Inter;color:#9a5a0c;letter-spacing:2px">2025</div>
          <div class="fig" style="position:static;font-size:92px;color:#9a5a0c;text-shadow:0 2px 14px rgba(250,246,238,.95)">9.5<div style="font:600 40px Fraunces;color:#1d2430">years</div></div></div>`;
        if (gh25 > .001) h += `<div style="position:absolute;right:${1920 - Pm.x - 20}px;top:${Pm.y - 36 - 60 * gk}px;opacity:${gh25};font:700 40px Inter;color:#3a2a1a;background:rgba(243,232,210,.88);padding:6px 16px;border-radius:8px">2025 · 9.5 years</div>`;
        const r70a = vis(t, t54 + .02), s70a = vis(t, tSame - .05);   // 8: the 1970 card on "same", the reading on "5.4"
        if (s70a > .001) h += `<div style="${CARD};left:${P54.x + 196}px;top:${P54.y + 44 + 10 * (1 - s70a)}px;opacity:${s70a};padding:8px 18px 10px;background:rgba(246,236,214,.94)"><div style="font:800 40px/1.2 Inter;color:#7a3f12;letter-spacing:2px">1970</div><div style="font:700 40px/1.2 Inter;color:#2a1c10">same goal</div></div>`;
        if (r70a > .001) { const Pk = proj(wk, [at(6.05), .03, ZR]);
          h += `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;opacity:${(r70a * .9).toFixed(3)}"><path d="M${Pk.x} ${Pk.y} L${Pm.x} ${Pm.y}" stroke="#5b4a3a" stroke-width="5" stroke-dasharray="16 12" fill="none"/>
            <path d="M${Pm.x} ${Pm.y - 22} L${Pm.x} ${Pm.y + 22}" stroke="#5b4a3a" stroke-width="5"/></svg>`;
          h += lead(P54.x, P54.y + 4, P54.x, P54.y + 44, r70a, '#3a2414') + `<div class="fig" style="left:${P54.x - 46}px;top:${P54.y + 44 + 10 * (1 - r70a)}px;opacity:${r70a};font-size:92px;color:#7a3f12;text-shadow:0 2px 14px rgba(250,240,220,.95)">5.4<div style="font:600 40px Fraunces;color:#2a1c10">years</div></div>`; } }
      // the prints' own labels while they are in view (STANDARD §3G.4)
      const sp = vis(t, KS + .1, tDown); if (sp > .001) h += srcSpring(sp);
      const P73 = proj(wk, [pr70.m.position.x, pr70.Hh + .25, pr70.m.position.z]), c73 = vis(t, SW1 - .3) * (onScreen(P73) ? 1 : 0);
      if (c73 > .001) h += `<div class="credit" style="top:118px;opacity:${c73.toFixed(3)}">Photograph · near the Potomac River · April 1973<br>John Neubauer · DOCUMERICA (EPA) · National Archives</div>`;
      return h;
    },
  };

  // ───────────────────────────── world 2: the 1981 loan desk ─────────────────────────────
  const wd = await world({ fov: 38, exposure: .95, envIntensity: .3 });
  const gd = new THREE.Group(); wd.scene.add(gd);
  const SD = { scene: gd, camera: wd.camera, renderer: wd.renderer, buyerRY: .3, noPhone: true, buyerX: .2 };
  const s03 = await buildS03(SD, { glass: false, buyer: false });
  wd.scene.background = new THREE.Color('#cbb894'); wd.scene.fog = new THREE.Fog('#cdbd9a', 40, 90);
  const top = 7.7, XD = -8.4, ZD = 3.45, atD = y => XD + y * L;
  // the 1981 rule: lies by the front edge of the desk with one leaf open, until "in the model"
  const r81 = makeRule({ L, W: RW, T: RT, style: 'enamel', seed: 11 }); r81.group.position.set(XD, top, ZD); gd.add(r81.group);
  // the house paperweight and its price tag (7B), moved back a little so the rule's line is clear
  const house = new THREE.Group(); const hw = woodTex('#8a5a32', { seed: 14, rep: [1, 1], dark: [40, 20, 6] });
  rbox(2.0, 1.4, 1.6, .06, std({ map: hw, roughness: .45 }), 0, .7, 0, house);
  const roof = new THREE.Shape(); roof.moveTo(-1.18, 0); roof.lineTo(0, 1.0); roof.lineTo(1.18, 0); roof.lineTo(-1.18, 0);
  const rg = new THREE.ExtrudeGeometry(roof, { depth: 1.8, bevelEnabled: true, bevelThickness: .04, bevelSize: .04, bevelSegments: 2 }); rg.translate(0, 1.4, -.9);
  mesh(rg, std({ color: '#5a3a22', roughness: .5 }), 0, 0, 0, house);
  mesh(new THREE.BoxGeometry(.36, .6, .05), std({ color: '#3a2414', roughness: .5 }), .3, .3, .81, house);
  const HX = 8.1, HZ = .3; house.position.set(HX, top, HZ); house.rotation.y = -.5; gd.add(house); contact(3.2, 2.8, .45, gd, HX, top + .01, HZ);
  const ptT = paperTex(760, 300, [{ t: 'price', size: 58, weight: 600, color: '#5b4a36' }, { t: '3.6 yrs of income', size: 82, weight: 800, color: '#2b1e12', gap: 6 }], { pad: 34, bg: '#f4ead2', hole: [700, 52], seed: 21 });
  const pTag = paper(ptT, 2.7, 2.7 * 300 / 760, { curl: .02 }); pTag.position.set(HX - .9, top + .42, HZ + 1.5); pTag.rotation.set(-1.05, -.38, 0); gd.add(pTag); contact(2.8, 1.2, .3, gd, HX - .9, top + .01, HZ + 1.45);
  // the banker's lamp pool is dimmed for the rule's reading: at full strength it burns out the white enamel
  let pool = null; gd.traverse(o => { if (o.isSpotLight && Math.abs(o.position.x - 5.9) < .01 && Math.abs(o.position.z + 1.2) < .01) pool = o; }); const pool0 = pool ? pool.intensity : 0;
  // 8: the 1981 brochure (sequence C) lies at the desk's front right corner, by the price tag
  const BX0 = 7.75, BZ0 = 3.5, BWD = 2.5, bcv = document.createElement('canvas'); bcv.width = 2048; bcv.height = Math.round(2048 * BR.BH / BR.BW);
  bcv.getContext('2d').drawImage(BR.board(BR.STATE0), 0, 0, bcv.width, bcv.height);
  const bT = new THREE.CanvasTexture(bcv); bT.colorSpace = THREE.SRGBColorSpace; bT.anisotropy = 8;
  const bro = new THREE.Mesh(new THREE.PlaneGeometry(BWD, BWD * BR.BH / BR.BW), std({ map: bT, roughness: .7 })); bro.rotation.x = -Math.PI / 2; bro.position.set(BX0, top + .012, BZ0); bro.receiveShadow = true; gd.add(bro);
  contact(BWD + .3, BWD * .6, .25, gd, BX0, top + .006, BZ0);
  const slipD = makeSlip(wd.renderer, { normal: [1, 0, .22], glow: '#ffc56e', width: .5 }); slipD.addEra(gd, 1, { clip: false });
  postChain(wd, { ao: 1, aoRadius: 1, bloom: .2, radius: .5, threshold: .9, dof: { focus: 22, aperture: .0004, maxblur: .006 }, vignette: .34, split: ['#4a5a48', '#ffd9a0', .05] });

  // desk timing
  const tHeavy = W1('c0_04.1', 'heavier'), t25b = W1('c0_04.1', '2025'), tShare = W1('c0_04.1', 'share'), tE04 = K('c0_04.1').e;
  const tRates = W1('c0_04.2', 'rates'), t14 = W1('c0_04.2', '14%'), tE042 = K('c0_04.2').e, tGo = tE042 + .25;
  const tHouse = W1('c0_05.1', 'house'), tLess = W1('c0_05.1', 'less'), tInModel = W1('c0_05.1', 'model'), tTheir = W1('c0_05.1', 'their', 1), tCame = W1('c0_05.1', 'came'), tMore = W1('c0_05.1', 'more'), tSooner = W1('c0_05.1', 'sooner'), tEnd = K('c0_05.1').e;
  // the 1981 rule unfolds from 1 leaf to 8 (reading 7.2) between "model" and "more", seven clicks
  const U0 = tInModel + .05, U1 = tMore - .08;
  const k81 = t => 1 + 7 * ease3(ramp(t, U0, U1)) ** 1;
  for (let i = 1; i <= 7; i++) { const kk = i / 7; let lo = 0, hi = 1; for (let q = 0; q < 30; q++) { const m = (lo + hi) / 2; ease3(m) < kk ? lo = m : hi = m; } SFX.push({ t: U0 + (U1 - U0) * lo, kind: 'rule_click', gain: .7 }); }
  const WIDE = { p: [7.6, 13.6, 25], l: [.6, 9.4, -3], fov: 36 };
  // 8: after "sooner." the desk holds, then on "the barrier has moved" the camera comes down onto the brochure until it
  // fills the frame exactly as BRO.js's first view (fov 31: 3.0 units across at 3.04 units)
  const HB = W1('c0_06.1', 'from') - .1, PUSH0 = W1('c0_06.1', 'barrier') - .55, OVER = { p: [BX0, top + .012 + BWD / .98618, BZ0 + .01], l: [BX0, top + .012, BZ0], fov: 31 };
  const K04 = { p: [12, 16.5, 34], l: [.6, 13.6, -10], fov: 38 };
  const HOUSE = { p: [12.6, 11.6, 12.9], l: [7.6, 8.4, .7], fov: 30 };
  // the rule's reading is seen from above, as a clerk reads a desk: the coupon book's printed face, the rule's numerals
  const CUTR = (W1e('c0_05.1', 'income,') + W1('c0_05.1', 'and')) / 2;   // a cut in the pause before "and in the model"
  // 7C review fix: an oblique close view of the folded rule's hinged edge (the wide top view read as a plain white block)
  const RUL0 = { p: [-4.2, 10.4, 8.4], l: [-7.2, 7.75, 3.4], fov: 26 }, RUL0b = { p: [-4.0, 10.35, 8.3], l: [-7.0, 7.75, 3.4], fov: 26 };
  // 7C review fix: a little wider and to the right, so the price tag is whole in the final hold (it was cut at the frame edge)
  const DIFF = { p: [3.5, 14.5, 11.3], l: [3.8, 7.7, 2.4], fov: 31 }, DIFF2 = { p: [3.6, 14.2, 10.9], l: [3.9, 7.7, 2.4], fov: 31 };
  const HL = k => `display:inline-block;padding:0 4px;margin:0 -4px;border-radius:3px;background:linear-gradient(#f2c66d8c,#f2c66d8c) no-repeat 0 0/${(100 * k).toFixed(1)}% 100%,linear-gradient(#c8902e,#c8902e) no-repeat 0 100%/${(100 * k).toFixed(1)}% 4px`;
  const glide = (A, B, P, Q2, da = .5, dd = .4) => { const T = B - A, v = 1 / (T - (da + dd) / 2), pa = V(...P.p), pb = V(...Q2.p), la = V(...P.l), lb = V(...Q2.l);
    return t => { const s = clamp(t - A, 0, T); let k;
      if (s < da) k = v * s * s / (2 * da); else if (s < T - dd) k = v * (da / 2 + (s - da)); else { const r = T - s; k = 1 - v * r * r / (2 * dd); }
      return { p: pa.clone().lerp(pb, k), l: la.clone().lerp(lb, k), fov: lerp(P.fov, Q2.fov, k), roll: 0 }; }; };
  const camD = [
    camPath([{ t: CUT, p: [9.0, 14.6, 28.5], l: [.6, 9.6, -3], fov: 36 }, { t: tHeavy + .3, ...WIDE }]),
    glide(tHeavy + .3, tE04 + .1, WIDE, { p: [5.9, 12.45, 19.6], l: [.6, 9.1, -3], fov: 36 }),
    camPath([{ t: tE04 + .1, p: [5.9, 12.45, 19.6], l: [.6, 9.1, -3], fov: 36 }, { t: tRates + .55, ...K04 }]),
    camPath([{ t: tRates + .55, ...K04 }, { t: tGo, p: [11.6, 16.6, 33], l: [.4, 13.9, -10], fov: 37 }], { out: false }),
    camPath([{ t: tGo, p: [11.6, 16.6, 33], l: [.4, 13.9, -10], fov: 37 }, { t: tHouse + .45, ...HOUSE }]),
    camPath([{ t: tHouse + .45, ...HOUSE }, { t: CUTR, p: [11.0, 10.6, 10.6], l: [7.5, 8.3, .8], fov: 30 }], { out: false }),   // 7C review: a push onto the tag (the old drift read as a 1.3 s hold)
    camPath([{ t: CUTR, ...RUL0 }, { t: U0 + .2, ...RUL0b }], { in: false, out: false }),
    camPath([{ t: U0 + .2, ...RUL0b }, { t: U1 + .1, ...DIFF }]),
    camPath([{ t: U1 + .1, ...DIFF }, { t: tEnd + 1.0, ...DIFF2 }], { in: false }),
    camPath([{ t: PUSH0, ...DIFF2 }, { t: HB - .8, p: [BX0 - .25, top + 4.6, BZ0 + 1.8], l: [BX0, top, BZ0 - .1], fov: 31 }, { t: HB - .3, ...OVER }], { out: true }),
  ];
  const bD = [CUT, tHeavy + .3, tE04 + .1, tRates + .55, tGo, tHouse + .45, CUTR, U0 + .2, U1 + .1, PUSH0];
  const dcam = t => { let i = 0; while (i < camD.length - 1 && t >= bD[i + 1]) i++; return dbgCam(camD[i](t)); };
  const CB0 = s03.cb.position.clone(), LAND = tHeavy + .02, FALL = .42, G = 98.1, Y0 = .5 * G * FALL * FALL;
  const cbAt = t => { if (t < LAND - FALL) return { y: Y0, on: false }; if (t < LAND) { const u = LAND - t; return { y: .5 * G * u * u, on: true }; }
    const b = t - LAND, B = .16; if (b < B) { const v = G * B / 2; return { y: v * b - .5 * G * b * b, on: true }; } return { y: 0, on: true }; };
  SFX.push({ t: CUTR, kind: 'cut_soft', gain: .5 }, { t: KE, kind: 'cut_soft', gain: .8 }, { t: KE, kind: 'room', world: 'site_day', until: CUT + .3, gain: .5 }, { t: CUT - .1, kind: 'cut_soft' });
  SFX.push({ t: CUT, kind: 'room', world: 'desk81', until: tEnd + 1 }, { t: LAND, kind: 'thud', gain: 1 }, { t: LAND + .16, kind: 'thud', gain: .25 });
  const FL = s03.flaps, CHARS = ' 0123456789%+.AERGV';
  const target = [...'14%+', ...'1981AVERAGE'];
  const plan = target.map((ch, i) => { const big = i < 4; const stop = big ? t14 - .02 + i * .07 : t14 + .45 + (i - 4) * .06; const n = big ? 9 + i * 2 : 6 + (i % 3);
    const start = stop - n * .075; const seq = []; const r = rng(100 + i); for (let q = 0; q < n; q++) seq.push(CHARS[Math.floor(r() * CHARS.length)]); seq.push(ch); return { start, stop, seq, n }; });
  plan.forEach(p => { for (let q = 0; q <= p.n; q++) SFX.push({ t: p.start + q * .075, kind: 'clack', gain: .35 + .1 * (q === p.n) }); });
  const flapAt = (i, t) => { const p = plan[i]; if (t < p.start) return { c: ' ', k: 0, prev: null }; const q = Math.min(p.n, Math.floor((t - p.start) / .075)); const ph = ((t - p.start) / .075) - q;
    return { c: p.seq[q], prev: q > 0 ? p.seq[q - 1] : ' ', kk: q <= p.n ? clamp(1 - ph * 1.6) : 0 }; };

  const shotD = {
    id: 'desk', t0: CUT, t1: HB, world: wd,
    frame(t) {
      const cam = dcam(t);
      r81.setOpen(k81(t)); if (pool) pool.intensity = pool0 * lerp(1, .42, ease(ramp(t, tInModel - .8, tInModel + .3)));
      const c = cbAt(t); s03.cb.position.set(CB0.x, CB0.y + c.y, CB0.z); s03.cb.visible = c.on || t > LAND;
      s03.cbPad.material.opacity = clamp(1 - c.y / 3) * (s03.cb.visible ? 1 : 0);
      const aP = 1 - ease(ramp(t, CUT, CUT + .5));
      const aB = ease(ramp(t, HB - .3, HB - .03));
      if (aP > .001) PH.draw([{ n: 'p_heritage_1982', v: vHer(t), filter: FH }], { f: Math.round(t * 30), grain: .2, vig: .34, alpha: aP });
      else if (aB > .001) showBro(BR.STATE0, { u: .5, v: .5, span: 1 }, Math.round(t * 30), { alpha: aB }); else PH.hide();
      FL.forEach((f, i) => { const s = flapAt(i, t); f.userData.setChar(s.c, s.kk, s.prev); });
      slipD.U.uD.value = -1e4; slipD.U.uK.value = 0;
      const d = (x, y, z) => cam.p.distanceTo(V(x, y, z));
      let focus; if (t < tHeavy - .6) focus = lerp(d(2.6, 7.3, 4.4), d(1.6, 7.9, 1.2), ease(ramp(t, CUT, tHeavy - .6))); else if (t < tE04) focus = d(1.6, 7.9, 1.2);
      else if (t < CUTR) focus = lerp(d(-3.6, 23, -15.3), d(HX - .4, 8.3, HZ + .9), ease(ramp(t, tGo, tHouse + .3))); else if (t < PUSH0) focus = d(cam.l.x, top, ZD); else focus = lerp(d(cam.l.x, top, ZD), d(BX0, top, BZ0), ease(ramp(t, PUSH0, HB - .8)));
      return { cam, dof: { focus, aperture: t >= CUTR ? .0005 : lerp(.0004, .0008, ramp(t, tGo, tHouse + .3)) }, shadow: t > LAND - FALL - .05 && t < LAND + .5 || t < CUT + .05 || (t > U0 - .05 && t < U1 + .05) || t > PUSH0 - .05 };
    },
    ov(t) {
      let h = t < CUT + .5 ? srcHer(1 - ease(ramp(t, CUT, CUT + .4))) : '';
      const B = t < tE04 + .2 ? [['IL'], 'Calculated: 20% down, 30-year fixed at the year’s average rate (FHFA MIRS); Census CPS ASEC H-5', CUT + .3, tE04 + .2]
        : t < tE042 + .4 ? [['M'], 'FHFA, Monthly Interest Rate Survey, Table 10', tE04 + .2, tE042 + .4]
        : t < tInModel - .2 ? [['M'], 'Census Bureau: New Residential Sales; CPS ASEC H-5', tE042 + .4, tInModel - .2]
        : [['MD'], 'Model: 20% down ÷ 10% of median household income a year', tInModel - .2, 1e9];
      const a = vis(t, B[2], B[3] - .35);
      h += badges(B[0], a) + credit(B[1], a);
      const chipA = vis(t, CUT + .25, tE04 + .2);
      if (chipA > .001) {
        const r81b = ease(ramp(t, tHeavy + .25, tHeavy + 1.05)), r25 = ease(ramp(t, t25b - .05, t25b + .75)), cA = vis(t, tHeavy + .05);
        const row = (y, v, k, col, txt) => `<div style="display:flex;align-items:center;gap:18px;margin-top:14px;opacity:${clamp(k * 3)}"><span style="font:700 40px Inter;color:#2b1e12;width:104px">${y}</span>
          <span style="position:relative;display:inline-block;width:360px;height:34px;background:rgba(60,45,30,.12);border-radius:4px"><span style="position:absolute;left:0;top:0;bottom:0;width:${360 * v / 50 * k}px;background:${col};border-radius:4px"></span></span>
          <span style="font:800 44px Fraunces;color:#2b1e12;width:110px;text-align:right">${txt}</span></div>`;
        h += `<div class="card" style="right:96px;top:150px;width:600px;padding:18px 26px 20px;opacity:${chipA};background:rgba(246,236,214,.86)">
          <div style="font:800 64px/1 Fraunces;color:#7a3f12">1981</div>
          ${cA < .001 ? '' : `<div style="overflow:hidden;max-height:${cA * 400}px;opacity:${cA}"><div style="font:600 40px/1.25 Inter;color:#2b1e12;margin-top:10px">Monthly payment, <span style="${HL(ease(ramp(t, W1('c0_04.1', 'as') + .05, tShare + .4)))}">share of</span><br><span style="${HL(ease(ramp(t, tShare + .35, W1('c0_04.1', 'income') + .45)))}">median household income</span></div>
          ${row('1981', 41, r81b, '#b0573c', '41%')}${row('2025', 28, r25, '#6b7684', '28%')}
          <div style="font:600 40px/1.2 Inter;color:#6a4a2a;margin-top:14px">Illustration,<br>not observed payments</div></div>`}</div>`;
      }
      const hA = vis(t, tLess - .1, tInModel + .5);
      if (hA > .001) h += `<div class="lbl" style="left:96px;top:${190 + 10 * (1 - hA)}px;opacity:${hA};background:rgba(246,236,214,.84);backdrop-filter:blur(8px);padding:10px 18px;border-radius:10px;color:#2b1e12">
          <div style="font:600 40px Inter;color:#6a4a2a">price in years of income</div><div style="font:800 46px Fraunces">1981 · 3.6</div><div style="font:800 46px Fraunces;color:#5b6676">2025 · 4.8</div></div>`;
      // the rule's reading: 7.2 for 1981 on "more"; the 2025 reading dashed beyond it on the same scale; the bracket
      const rA = vis(t, U1 - .05);
      if (rA > .001) { const P72 = proj(wd, [atD(7.2), top + .03, ZD]), P95 = proj(wd, [atD(9.5), top + .03, ZD]), Pe = proj(wd, [atD(8), top + .03, ZD]);
        const dk = ease(ramp(t, tMore - .05, tMore + .55)), Gx = lerp(Pe.x, P95.x, dk), Gy = lerp(Pe.y, P95.y, dk);
        h += `<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><g fill="none" stroke-linecap="round">
          <path d="M${P72.x} ${P72.y - 26} L${P72.x} ${P72.y + 26}" stroke="#b3261e" stroke-width="6" opacity="${rA}"/>
          <path d="M${Pe.x} ${Pe.y} L${Gx} ${Gy}" stroke="#5b6676" stroke-width="5" stroke-dasharray="16 12" opacity="${.9 * vis(t, tMore - .05)}"/>
          <path d="M${P95.x} ${P95.y - 26} L${P95.x} ${P95.y + 26}" stroke="#5b6676" stroke-width="5" opacity="${dk}"/></g></svg>`;
        h += `<div style="${CARD};left:${P72.x - 210}px;top:${P72.y + 48 + 10 * (1 - rA)}px;opacity:${rA};background:rgba(246,236,214,.95)"><div style="font:800 54px/1 Fraunces;color:#7a3f12">7.2<span style="font:600 40px Inter;margin-left:10px;color:#2b1e12">years</span></div><div style="font:800 40px/1.2 Inter;color:#7a3f12;letter-spacing:2px;margin-top:4px">1981</div></div>`;
        const g2 = vis(t, tMore + .35);
        h += `<div style="${CARD};left:${P95.x - 40}px;top:${P95.y + 48 + 10 * (1 - g2)}px;opacity:${g2};background:rgba(240,238,232,.9)"><div style="font:800 50px/1 Fraunces;color:#4c5866">9.5<span style="font:600 40px Inter;margin-left:10px">years</span></div><div style="font:800 40px/1.2 Inter;color:#4c5866;letter-spacing:2px;margin-top:4px">2025</div></div>`;
        const bk = ease(ramp(t, tMore + .1, tSooner + .1)), bl = vis(t, tMore + .2);
        if (bk > .001) { const yb = Math.min(P72.y, P95.y) - 60, Lb = Math.abs(P95.x - P72.x) + 50;
          h += `<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><path d="M${P72.x} ${yb + 26} v-26 H${P95.x} v26" stroke="#f4ead2" stroke-width="11" fill="none" stroke-dasharray="${Lb}" stroke-dashoffset="${Lb * (1 - bk)}" opacity=".85"/><path d="M${P72.x} ${yb + 26} v-26 H${P95.x} v26" stroke="#2b1e12" stroke-width="5" fill="none" stroke-dasharray="${Lb}" stroke-dashoffset="${Lb * (1 - bk)}"/></svg>
            <div style="${CARD};left:${(P72.x + P95.x) / 2 - 230}px;top:${yb - 150 + 10 * (1 - bl)}px;width:420px;text-align:center;opacity:${bl};font:700 44px/1.15 Inter;background:rgba(246,236,214,.94);color:#2b1e12">more than<br>2 years sooner</div>`; } }
      const oa = 1 - ease(ramp(t, PUSH0, PUSH0 + .5));   // 8: the desk's labels clear as the camera leaves for the brochure
      return oa < .999 ? (oa > .001 ? `<div style="position:absolute;inset:0;opacity:${oa.toFixed(3)}">${h}</div>` : '') : h;
    },
  };

  // ───────────────────────────── F3 · "the household from the opening … It has two." (2025 kitchen) ─────────────────────────────
  // The paycheck sequence's time cards (7B render, kept) fade to dark on "household"; the opening's kitchen fades up in
  // its 2025 state, the rule still open to the mark. One pay statement slides in beside the jar on "comes in", the
  // second on "two". Replaces the 7B tail, which used the retired hourglass kitchen.
  const tHH = W1('c1_09.1', 'household'), tOpen = W1('c1_09.1', 'opening'), tIn9 = W1('c1_09.1', 'in.'), tTwo = W1('c1_09.2', 'two.'), G1T0 = K('c1_10.1').s - .2, F3T0 = tHH - .02;
  const stubTex = n => paperTex(720, 440, [{ t: 'PAY STATEMENT', size: 46, weight: 800, color: '#2b3340' }, { t: 'biweekly · 2025', size: 32, weight: 600, color: '#6a7380', gap: 6 },
    { t: `earner ${n}`, size: 64, weight: 800, color: '#1d2430', gap: 40 }, { t: 'net pay  ·  household account', size: 30, weight: 600, color: '#6a7380', gap: 18 }], { pad: 40, bg: n === 1 ? '#dfe9e4' : '#ece0c8', seed: 30 + n, border: n === 1 ? '#5f8a78' : '#a8824a' });
  const SW = 2.3, SH = SW * 440 / 720, stubs = [1, 2].map(n => { const m = paper(stubTex(n), SW, SH, { curl: .01 }); m.rotation.x = -Math.PI / 2; m.visible = false; g25.add(m); return m; });
  const SPOT1 = [5.9, .014, 2.55, .12], SPOT2 = [8.55, .02, 2.7, -.08];
  const slideIn = (m, t, tA, P, from) => { const k = ease3(ramp(t, tA - .55, tA)), b = Math.sin(Math.PI * k) * .18;
    m.visible = t > tA - .55; m.position.set(lerp(P[0] + from, P[0], k), P[1] + b, P[2] + (1 - k) * .4); m.rotation.z = P[3] + (1 - k) * .25; };
  const F3A = { p: [10.4, 6.0, 9.4], l: [7.1, .2, 1.5], fov: 33 }, F3B = { p: [10.1, 5.7, 8.9], l: [7.1, .25, 1.45], fov: 32.5 };
  const camF3 = camPath([{ t: F3T0, ...F3A }, { t: G1T0, ...F3B }], { in: false, out: false });
  SFX.push({ t: F3T0, kind: 'room', world: 'kitchen25', until: G1T0 + .05, gain: .9 }, { t: tIn9 - .55, kind: 'paper', dur: .55, gain: .5 }, { t: tTwo - .55, kind: 'paper', dur: .55, gain: .55 }, { t: tTwo, kind: 'paperland', gain: .6 });
  const shotF3 = { id: 'two', t0: F3T0, t1: G1T0, world: wk,
    frame(t) {
      r25.setOpen(10); r70.setOpen(6); s01.jar.rotation.y = JR0 + .5; slip.set(D0 - 5, 0); PH.hide();
      L25.L.forEach(([l, i0]) => l.intensity = i0); L70.L.forEach(([l]) => l.intensity = 0); L25.blockers.forEach(b => b.castShadow = true); L70.blockers.forEach(b => b.castShadow = false);
      wk.scene.background.copy(bg25); wk.scene.fog.color.copy(fog25);
      slideIn(stubs[0], t, tIn9 - .05, SPOT1, -3.2); slideIn(stubs[1], t, tTwo + .02, SPOT2, 3.4);
      const cam = camF3(t);
      return { cam, dof: { focus: cam.p.distanceTo(V(7.4, .3, 2.2)), aperture: .0006 }, grade: { sh: '#5a6b8a', hi: '#f0d6a8', sp: .05, vig: .3 }, exposure: .9, shadow: true };
    },
    ov(t) {
      const up = ease(ramp(t, F3T0, F3T0 + .5));   // fades up from the time cards' dark
      let h = `<div style="position:absolute;inset:0;background:#0d0b09;opacity:${(1 - up).toFixed(3)}"></div>` + badges(['MD', 'IL'], vis(t, F3T0 + .3));
      const Pm = proj(wk, [at(9.5), .02, ZR]), a = vis(t, F3T0 + .3);
      if (onScreen(Pm)) h += lead(Pm.x, Pm.y, Pm.x + 110, Pm.y - 60, a) + `<div class="fig" style="left:${Pm.x + 120}px;top:${Pm.y - 150}px;opacity:${a};font-size:96px;color:#9a5a0c;text-shadow:0 2px 14px rgba(250,246,238,.95)">9.5<span style="font-size:44px;font-weight:600;color:#1d2430;margin-left:12px">years</span></div>`;
      const c = vis(t, tTwo + .1);
      if (c > .001) h += `<div style="${CARD};right:110px;top:${170 + 10 * (1 - c)}px;opacity:${c}"><div style="font:800 46px/1.15 Inter">one household</div><div style="font:700 42px/1.25 Inter;color:#4c5866">two paychecks</div></div>`;
      return h;
    } };

  // ───────────────────────────── G1 · "On price alone … about 3.6 years of household income." (1981 desk) ─────────────────────────────
  // The desk of the opening, as it was left: the house paperweight with its price tag. On "2025" a second tag, 4.8, is
  // laid beside it; the camera returns to the 1981 tag for "3.6", then cranes up to the rate board, where 14% waits for
  // the next line ("The expensive part was the money").
  const tPrice = W1('c1_10.1', 'price'), tEasier = W1('c1_10.1', 'easier'), t25g = W1('c1_10.1', '2025.'), t1981 = W1('c1_10.2', '1981'), tMedG = W1('c1_10.2', 'median'), t36 = W1('c1_10.2', '3.6'), tIncG = W1('c1_10.2', 'income.'), ACTEND = K('c2_01.1').s - .3;
  const pt25 = paperTex(760, 300, [{ t: 'price · 2025', size: 58, weight: 600, color: '#4c5866' }, { t: '4.8 yrs of income', size: 82, weight: 800, color: '#26303c', gap: 6 }], { pad: 34, bg: '#c3ccd4', hole: [700, 52], seed: 23 });
  const tag25 = paper(pt25, 2.7, 2.7 * 300 / 760, { curl: .02 }); tag25.visible = false; gd.add(tag25);
  const cbTop = new THREE.Box3().setFromObject(s03.cb).max.y, T25 = [3.2, cbTop + .015, 1.75], TL = t25g + .05, TF = .38;   // laid on the coupon book
  const tagAt = t => { if (t < TL - TF) return null; if (t < TL) { const u = (TL - t) / TF; return { y: 2.4 * u * u, r: u * .5 }; } const b = t - TL; return { y: b < .12 ? 2.2 * b * (.12 - b) : 0, r: 0 }; };
  const G1a = { p: [11.4, 10.9, 9.4], l: [7.1, 8.0, 1.5], fov: 30 }, G1b = { p: [10.9, 10.7, 8.9], l: [6.9, 8.0, 1.5], fov: 30 };
  const G1c = { p: [9.0, 12.6, 11.4], l: [5.3, 8.0, 1.7], fov: 33 }, G1d = { p: [9.4, 10.2, 7.5], l: [7.0, 8.05, 1.7], fov: 27 }, G1e = { p: [9.2, 10.1, 7.2], l: [7.0, 8.05, 1.7], fov: 26.4 };
  const G1m = { p: [12.8, 12.4, 15.5], l: [4.2, 10.6, -3], fov: 33 }, G1f = { p: [13.2, 15.6, 26], l: [.6, 14.6, -10], fov: 36 };
  const camG = [camPath([{ t: G1T0, ...G1a }, { t: tEasier - .2, ...G1b }], { in: false, out: false }), camPath([{ t: tEasier - .2, ...G1b }, { t: t25g + .3, ...G1c }]),
    camPath([{ t: t25g + .3, ...G1c }, { t: t1981 - .1, ...G1c }], { in: false, out: false }), camPath([{ t: t1981 - .1, ...G1c }, { t: t36 - .2, ...G1d }]), camPath([{ t: t36 - .2, ...G1d }, { t: tIncG + .45, ...G1e }], { in: false, out: false }),
    camPath([{ t: tIncG + .45, ...G1e }, { t: (tIncG + .45 + ACTEND) / 2, ...G1m }, { t: ACTEND, ...G1f }], { out: true })];
  const bG = [G1T0, tEasier - .2, t25g + .3, t1981 - .1, t36 - .2, tIncG + .45];
  const gcam = t => { let i = 0; while (i < camG.length - 1 && t >= bG[i + 1]) i++; const c = camG[i](t); if (i === 0 || i === 2 || i === 4) c.p.add(breathe(t, .01, 2)); return c; };
  SFX.push({ t: G1T0, kind: 'cut_soft', gain: .6 }, { t: G1T0, kind: 'room', world: 'desk81', until: ACTEND + .5 }, { t: TL - TF, kind: 'paper', dur: TF, gain: .5 }, { t: TL, kind: 'paperland', gain: .7 },
    { t: tEasier - .2, kind: 'whoosh', dur: t25g + .5 - tEasier, gain: .12 }, { t: t1981 - .1, kind: 'whoosh', dur: t36 - t1981, gain: .12 }, { t: tIncG + .45, kind: 'whoosh', dur: ACTEND - tIncG - .45, gain: .2 });
  const shotG1 = { id: 'price', t0: G1T0, t1: ACTEND + 1, world: wd,
    frame(t) {
      const cam = gcam(t); r81.setOpen(8); if (pool) pool.intensity = pool0;
      s03.cb.position.copy(CB0); s03.cb.visible = true; s03.cbPad.material.opacity = 1; PH.hide();
      FL.forEach((f, i) => { const sch = flapAt(i, 1e6); f.userData.setChar(sch.c, sch.kk, sch.prev); });
      slipD.U.uD.value = -1e4; slipD.U.uK.value = 0;
      const g = tagAt(t); tag25.visible = !!g; if (g) { tag25.position.set(T25[0] + g.r * .6, T25[1] + g.y, T25[2]); tag25.rotation.set(-Math.PI / 2 + g.r * .5, 0, .1 + g.r * .6); }
      const d = (x, y, z) => cam.p.distanceTo(V(x, y, z)), up = ease(ramp(t, tIncG + .6, ACTEND - .4));
      const focus = lerp(t < t1981 ? lerp(d(HX - .9, top + .4, HZ + 1.5), d(4.6, cbTop, 1.8), ease(ramp(t, tEasier - .2, t25g + .3))) : lerp(d(4.6, cbTop, 1.8), d(HX - .9, top + .4, HZ + 1.5), ease(ramp(t, t1981 - .1, t36 - .2))), d(-1, 16, -10.3), up);
      return { cam, dof: { focus, aperture: lerp(.0007, .0004, up) }, shadow: (t > TL - TF - .05 && t < TL + .3) || t < G1T0 + .05 };
    },
    ov(t) {
      const a = vis(t, tPrice - .1, tIncG + .4);
      let h = badges(['M'], a) + credit('Census Bureau: New Residential Sales; CPS ASEC H-5 · median new home price ÷ median household income', a);
      const pA = vis(t, tPrice - .05, t1981 - .4);
      if (pA > .001) h += `<div style="${CARD};left:96px;top:${180 + 10 * (1 - pA)}px;opacity:${pA}"><div style="font:800 44px/1.15 Inter">on price alone</div><div style="font:600 40px/1.25 Inter;color:#6a4a2a">price in years of household income</div><div style="overflow:hidden;max-height:${80 * ease(ramp(t, t25g - .05, t25g + .4))}px;opacity:${ease(ramp(t, t25g - .05, t25g + .4))}"><div style="font:800 44px/1.3 Inter;color:#26303c;margin-top:8px">2025 · 4.8 years</div></div></div>`;
      // the underline under "3.6", in the tag's own plane (local units: 2.7 × 1.07, the figure's baseline at y −0.17)
      const hA = ease(ramp(t, t36 - .05, t36 + .5)), cA = vis(t, t36 + .15, tIncG + .5), wl = (x, y) => { const w = pTag.localToWorld(V(x, y, .02)); return proj(wd, [w.x, w.y, w.z]); };
      if (hA > .001) { const A = wl(-1.2, -.2), B = wl(-1.2 + .62 * hA, -.2), o = .9 * (1 - ease(ramp(t, tIncG + .45, tIncG + .9)));
        if (onScreen(A)) h += `<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><path d="M${A.x} ${A.y} L${B.x} ${B.y}" stroke="#c8902e" stroke-width="9" stroke-linecap="round" opacity="${o.toFixed(3)}"/></svg>`; }
      if (cA > .001) h += `<div style="${CARD};left:96px;top:${180 + 10 * (1 - cA)}px;opacity:${cA};background:rgba(246,236,214,.94);color:#2b1e12"><div style="font:800 64px/1 Fraunces;color:#7a3f12">1981</div><div style="font:700 42px/1.25 Inter;margin-top:8px">median new home:<br>about 3.6 years of<br>household income</div></div>`;
      const bA = vis(t, ACTEND - 1.2);
      if (bA > .001) h += `<div style="position:absolute;inset:0;background:#0b0907;opacity:${(.0 * bA).toFixed(3)}"></div>`;
      return h;
    } };
  window.SFX = SFX;
  // the photograph shot is listed first: the page takes the first shot whose span holds t, and the kitchen's span
  // runs underneath it
  return { shots: [shotPA, shotK, shotPB, shotD, shotF3, shotG1] };
}
