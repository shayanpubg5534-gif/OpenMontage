// Phase 7B · T1 hybrid · Cold open on the locked Revision 5.1 narration (0 to 47.6 s).
// Real places frame the model. 0 to 3.6 s: a street of new homes in Springville, Utah (Carol M. Highsmith, 2022,
// Library of Congress), pulling out from its houses to the whole photograph, which becomes a print propped on the 2025
// kitchen counter; the camera keeps pulling back into the Phase 7 kitchen, where the model is explained on the hourglass
// tag (narration unchanged, every qualifier kept). On "1970" the time front rebuilds the room, and the print on the
// counter becomes a new suburban street of April 1973 (John Neubauer, DOCUMERICA, National Archives); the camera pushes
// into it until the print is the frame. On "1981" it dissolves to Heritage Savings and Loan, Winchester, Virginia, 1982
// (John Margolies, Library of Congress), then into the 1981 loan desk, now without the cartoon buyer: the coupon book,
// rate board, price tag and the two glasses carry the comparison as before. Each photograph carries its own place,
// date and archive on screen; none is presented as the narrated year (STANDARD §3G.4).
//
// Phase 7 header, kept for the animated worlds:
// T1 · Cold open, 0:00 to the end of c0_05 (s01a to s03e) on the real Revision 5.1 narration.
// Two worlds. (1) The kitchen: the approved 2025 counter (K01/K02) and 1970 counter (K03) share one scene; on "1970" a
// time front sweeps the room left to right, rebuilding counter, wall, glass and jar in place while the light swings
// from cool morning (left) to warm afternoon (right). (2) The 1981 loan desk (K04/K05): a match cut on the counter edge,
// a coupon book lands on "heavier", the split-flap board clacks to 14%+ on "fourteen", the paperweight's price tag
// answers "the house itself", and the 1981 glass meets the 2025 ghost with the bracket landing on "sooner".
import { THREE, world, postChain, camPath, liveSand, ease, ease3, out3, sm, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, wfindEnd, K, breathe, settle } from '../../phase7/anim/rt.js';
import { buildS01, TAG } from '../../phase6b/keyframes/s01.js';
import { build1970 } from '../../phase7/anim/w01.js';
import { buildS03 } from '../../phase7/anim/w03.js';
import * as PH from './ph.js';
import { hourglass, placeGlass, paperTex, paper, contact, std, mesh, rbox, box, tex, rng, woodTex } from '../../phase6b/keyframes/lib.js';
import { makeSlip, eraLights } from '../../phase7/anim/slip.js';

const SFX = [];  // sound events (read back by the recorder for the sound-design pass)
const W1 = (k, w, n = 0) => wfind(k, w, n), W1e = (k, w, n = 0) => wfindEnd(k, w, n);

export default async function () {
  // ───────────────────────────── world 1: the kitchen, 2025 and 1970 in one room ─────────────────────────────
  const wk = await world({ fov: 28, exposure: .9, envIntensity: .32 });
  const g25 = new THREE.Group(), g70 = new THREE.Group(); wk.scene.add(g25, g70);
  const jarFace = Math.atan2(2.6 - 7.7, 20.5 + 1.2);
  const s01 = buildS01({ scene: g25, camera: wk.camera, renderer: wk.renderer }, { jarFace });
  const s70 = build1970(g70);
  liveSand(s01.glass, { seed: 3 }); liveSand(s70.glass70, { seed: 7 });
  // 7B: each era's counter has a photograph of its own era's new homes, printed and propped against the backsplash
  await PH.load(['p_springville_2022', 'p_clearing_1973', 'p_heritage_1982']);
  const LEAN = .14, PX = 2.4, PZ = -5.62;
  function makePrint(n, PW, b) { const im = PH.img(n), ar = im.height / im.width, W = PW + 2 * b, Hh = PW * ar + 2 * b;
    const c = document.createElement('canvas'), S = 2048 / W; c.width = 2048; c.height = Math.round(Hh * S); const g = c.getContext('2d');
    g.fillStyle = '#f2ede2'; g.fillRect(0, 0, c.width, c.height); g.drawImage(im, b * S, b * S, PW * S, PW * ar * S);
    const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 8;
    const m = new THREE.Mesh(new THREE.PlaneGeometry(W, Hh), std({ map: T, roughness: .62 }));
    m.rotation.x = -LEAN; m.position.set(PX, Hh / 2 * Math.cos(LEAN) + .01, PZ - Hh / 2 * Math.sin(LEAN)); m.castShadow = true; m.receiveShadow = true;
    const nrm = V(0, Math.sin(LEAN), Math.cos(LEAN)), d = PW / (2 * Math.tan(14 * Math.PI / 180) * 16 / 9);
    return { m, close: { p: m.position.clone().add(nrm.clone().multiplyScalar(d)).toArray(), l: m.position.toArray(), fov: 28 }, W, Hh }; }
  const pr25 = makePrint('p_springville_2022', 3.2, .12), pr70 = makePrint('p_clearing_1973', 2.2, .1);
  g25.add(pr25.m); g70.add(pr70.m); contact(pr25.W, .5, .35, g25, PX, .004, PZ + .2); contact(pr70.W, .5, .35, g70, PX, .004, PZ + .2);
  const L25 = eraLights(g25), L70 = eraLights(g70);
  const bg25 = new THREE.Color('#c9d2d8'), bg70 = new THREE.Color('#d9c29a'), fog25 = new THREE.Color('#d7dde2'), fog70 = new THREE.Color('#d8c49c');
  wk.scene.background = bg25.clone(); wk.scene.fog = new THREE.Fog(fog25.clone(), 34, 80);
  postChain(wk, { ao: .9, aoRadius: .5, dof: { focus: 12.5, aperture: .0007, maxblur: .006 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });

  // pencil underlines on the tag (s01d: "as each assumption is spoken its line is underlined in pencil")
  const tag = s01.tag, TW = 4.6, TH = TW * 520 / 1280;
  const cv = document.createElement('canvas').getContext('2d');
  const lineBox = []; { let y = 52; for (const L of TAG) { y += L.gap || 0; cv.font = `${L.weight} ${L.size}px Inter`; cv.letterSpacing = (L.ls || 0) + 'px';
    lineBox.push({ y0: y, y1: y + L.size, w: cv.measureText(L.t).width }); y += L.size * 1.18; } }
  const pencilM = new THREE.MeshBasicMaterial({ color: '#34363c', transparent: true, opacity: .86, polygonOffset: true, polygonOffsetFactor: -2, depthWrite: false });
  const under = [];
  function underline(i, j = i) { // a hand-drawn pencil stroke under lines i..j (one stroke under the lower, as a person underlines a pair)
    const b = lineBox[j], x0 = -TW / 2 + (52 - 6) / 1280 * TW, x1 = x0 + (Math.max(...lineBox.slice(i, j + 1).map(l => l.w)) + 14) / 1280 * TW;
    const y = TH / 2 - (b.y1 + 9) / 520 * TH, seg = 48;
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array((seg + 1) * 2 * 3), 3));
    const idx = []; for (let k = 0; k < seg; k++) { const a = k * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } geo.setIndex(idx);
    const m = new THREE.Mesh(geo, pencilM); m.castShadow = false; m.renderOrder = 5; tag.add(m);
    const r = rng(40 + i);
    const wob = Array.from({ length: seg + 1 }, (_, k) => .006 * Math.sin(k * .7 + r() * 6) + .004 * (r() - .5));
    const o = { m, set(k) { k = clamp(k); m.visible = k > .002; if (!m.visible) return; const P = geo.attributes.position;
      for (let q = 0; q <= seg; q++) { const u = q / seg * k, x = x0 + (x1 - x0) * u, yy = y + wob[q] - .01 * u, z = .02 * TW * (1 - (x / (TW / 2)) ** 2) * .5 + .008;
        const th = .016 * (q === 0 || q === seg ? .55 : 1); P.setXYZ(q * 2, x, yy + th, z); P.setXYZ(q * 2 + 1, x, yy - th, z); }
      P.needsUpdate = true; geo.computeBoundingSphere(); } };
    o.set(0); under.push(o); return o;
  }
  const U12 = underline(0, 1), U3 = underline(2), U4 = underline(3);
  const slip = makeSlip(wk.renderer, { normal: [1, 0, .22], glow: '#ffc56e', width: .5 });
  slip.addEra(g70, -1); slip.addEra(g25, 1);

  // ── kitchen timing (all from the words) ──
  const tModel = W1('c0_02.1', 'model'), tTenth = W1('c0_02.1', 'tenth'), tYear = W1e('c0_02.1', 'year'), tToward = W1('c0_02.1', 'toward'), tHome = W1e('c0_02.1', 'home');
  const t1970 = W1('c0_03.1', '1970'), t54 = W1('c0_03.1', '5.4'), tYet = K('c0_04.1').s, tFor = W1('c0_04.1', 'for'), t1981 = W1('c0_04.1', '1981');
  const tDown = W1('c0_01.3', 'down'), tNot = K('c0_01.2').s, tEnd02 = K('c0_02.1').e;
  const SW0 = t1970 - .1, SW1 = SW0 + 3.2;            // the time front's sweep
  const KS = 3.6, PUSH0 = 20.6, PUSH1 = 23.3, KE = 23.75, CUT = 27.35, CARD_END = 24.6;   // 7B: kitchen from KS to KE; desk from CUT
  const D0 = -13, D1 = 19;                              // front travel (along n) across the room
  const frontAt = t => lerp(D0, D1, ease(ramp(t, SW0, SW1)));
  const K01 = { p: [-.2, 1.2, 12.6], l: [-.4, 2.05, -1], fov: 28 }, K02 = { p: [2.6, 3.0, 20.5], l: [2.3, 2.75, -1], fov: 30 };
  const MAC = { p: [.92, 2.45, 8.1], l: [.78, .84, 2.1], fov: 28 }, MAC2 = { p: [1.1, 2.3, 7.7], l: [.9, .86, 2.1], fov: 28 };
  const EDGE = { p: [4.6, .12, 8.6], l: [4.6, -.32, 4.3], fov: 30 };
  const camK = [
    camPath([{ t: 0, ...pr25.close }, { t: KS, ...pr25.close }], { out: false }),
    camPath([{ t: KS, ...pr25.close }, { t: KS + 1.1, p: [2.45, 1.75, 2.4], l: [2.35, 1.6, -4.5], fov: 28.5 }, { t: tDown + .45, ...K02 }]),
    camPath([{ t: tDown + .45, ...K02 }, { t: tModel - .35, p: [2.5, 2.98, 20.1], l: [2.25, 2.72, -1], fov: 30 }], { out: false }),
    camPath([{ t: tModel - .35, p: [2.5, 2.98, 20.1], l: [2.25, 2.72, -1], fov: 30 }, { t: tModel + 1.15, ...MAC }], { in: false }),
    camPath([{ t: tModel + 1.15, ...MAC }, { t: tEnd02 - .9, ...MAC2 }]),
    camPath([{ t: tEnd02 - .9, ...MAC2 }, { t: tEnd02 + .4, p: [2.0, 2.8, 15.5], l: [1.9, 2.6, -1], fov: 29.5 }, { t: t1970 - .25, ...K02 }]),
    camPath([{ t: t1970 - .25, ...K02 }, { t: PUSH0, p: [2.6, 3.0, 20.2], l: [2.3, 2.75, -1], fov: 30 }], { out: false }),
    camPath([{ t: PUSH0, p: [2.6, 3.0, 20.2], l: [2.3, 2.75, -1], fov: 30 }, { t: PUSH1, ...pr70.close }, { t: KE + .2, ...pr70.close }], { in: false }),
  ];
  const bounds = [0, KS, tDown + .45, tModel - .35, tModel + 1.15, tEnd02 - .9, t1970 - .25, PUSH0, KE + .2];
  const kcam = t => { let i = 0; while (i < camK.length - 1 && t >= bounds[i + 1]) i++; const c = camK[i](t); if (i === 6) c.p.add(breathe(t, .015, 2)); return c; };
  const fPrint25 = () => kcam(0).p.distanceTo(pr25.m.position), fP = (c, m) => c.p.distanceTo(m.position);
  // depth of field by shot: glass (K01) → jar (K02) → tag (macro) → room → edge
  const focusAt = t => { const c = kcam(t); const d = (x, y, z) => c.p.distanceTo(V(x, y, z));
    const fGlass = d(-3.5, 1.6, -1.4), fJar = d(7.7, 1.9, -1.2), fTag = d(.85, .9, 2.1), fEdge = d(4.6, -.3, 4.3), fRoom = d(1.5, 1.5, -1.2);
    if (t < KS + .2) return fP(c, pr25.m); if (t < tDown + .2) return lerp(fP(c, pr25.m), fJar, ease(ramp(t, KS + .2, tDown + .2)));
    if (t < tModel - .3) return fJar; if (t < tModel + 1.0) return lerp(fJar, fTag, ease(ramp(t, tModel - .3, tModel + 1.0)));
    if (t < tEnd02 - .9) return fTag; if (t < t1970 - .3) return lerp(fTag, fRoom, ease(ramp(t, tEnd02 - .9, t1970 - .3)));
    if (t < PUSH0) return fRoom; return lerp(fRoom, fP(c, pr70.m), ease(ramp(t, PUSH0, PUSH0 + 1.4))); };

  // the edge sweep that carries the cut: a second front of light only (no era change) along the counter edge
  const edgeFront = t => lerp(-2, 12, ramp(t, CUT - .75, CUT + .45));

  SFX.push({ t: 0, kind: 'room', world: 'site_morning', until: KS + .6, gain: .6 }, { t: KS, kind: 'room', world: 'kitchen25', until: SW0 + 1.2 }, { t: SW0 + .9, kind: 'room', world: 'kitchen70', until: KE });
  SFX.push({ t: KS + .3, kind: 'sand', until: PUSH0 + 1, gain: .5 }, { t: KS - .1, kind: 'cut_soft' }, { t: PUSH1 - .1, kind: 'cut_soft' }, { t: KE, kind: 'room', world: 'site_day', until: CUT + .3, gain: .5 }, { t: 24.7, kind: 'cut_soft', gain: .6 }, { t: CUT - .1, kind: 'cut_soft' });
  for (const [a, d] of [[tModel + .05, .7], [tTenth, 1.6], [tToward, 1.4]]) SFX.push({ t: a, kind: 'pencil', dur: d });
  SFX.push({ t: SW0, kind: 'slip', dur: SW1 - SW0 });

  // ── 7B photographs: views (u, v = centre in the image, span = share of its width across the frame) and labels ──
  const FS = 'saturate(.95) contrast(1.03)', FC = 'contrast(1.04)', FH = 'saturate(.9) contrast(1.04)';
  const vSpring = t => PH.move({ u: .52, v: .60, span: .58 }, { u: .5, v: .5, span: 1.0 }, ease(ramp(t, 0, KS)));
  const vClear = t => PH.move({ u: .5, v: .5, span: 1.0 }, { u: .5, v: .64, span: .86 }, ease(ramp(t, KE - .4, 25.4)));
  const vHer = t => PH.move({ u: .34, v: .70, span: .66 }, { u: .50, v: .70, span: .98 }, ease(ramp(t, 24.7, CUT + .5)));   // pull back from the sign to the sign and the office
  const srcSpring = a => PH.srcBadge('PH', 'Photograph · Springville, Utah · 2022', a) + PH.srcCredit('Carol M. Highsmith · Library of Congress', a);
  const srcClear = a => PH.srcBadge('PH', 'Photograph · near the Potomac River · April 1973', a) + PH.srcCredit('John Neubauer · DOCUMERICA (EPA) · National Archives', a);
  const srcHer = a => PH.srcBadge('PH', 'Photograph · Winchester, Va. · 1982', a) + PH.srcCredit('Heritage Savings and Loan · John Margolies · Library of Congress', a);
  const shotPA = { id: 'springville', t0: 0, t1: KS, world: null,
    frame(t, f) { PH.draw([{ n: 'p_springville_2022', v: vSpring(t), filter: FS }], { f, grain: .14, vig: .3 }); return {}; },
    ov(t) { return srcSpring(vis(t, .15)) + shotK.ov(t, true); } };
  const shotPB = { id: 'clearing-heritage', t0: KE, t1: CUT, world: null,
    frame(t, f) { const a = ease(ramp(t, 24.7, 25.3));
      PH.draw([{ n: 'p_clearing_1973', v: vClear(t), filter: FC, a: 1 }, { n: 'p_heritage_1982', v: vHer(t), filter: FH, a }], { f, grain: .2, vig: .34 }); return {}; },
    ov(t) { return srcClear(vis(t, KE - .2, 24.75)) + srcHer(vis(t, 25.2)) + shotK.ov(t, true); } };
  const shotK = {
    id: 'kitchen', t0: KS, t1: KE, world: wk,
    frame(t) {
      const cam = kcam(t);
      // sand: deterministic, both glasses run the whole time (the glass height encodes years; the flow does not)
      s01.glass.userData.setLevel(.40 + t * .0016, t); s70.glass70.userData.setLevel(.48 + t * .0016, t);
      // underlines on their words
      U12.set(ramp(t, tModel + .05, tModel + .75)); U3.set(ease(ramp(t, tTenth, tYear))); U4.set(ease(ramp(t, tToward, tHome)));
      // time front
      let d = frontAt(t), k = Math.sin(Math.PI * ramp(t, SW0, SW1)) * 1.0;
      slip.set(t < SW0 ? D0 - 5 : d, k);
      const aIn = 1 - ease(ramp(t, KS, KS + .5)), aOut = ease(ramp(t, PUSH1 - .05, KE));
      if (aIn > .001) PH.draw([{ n: 'p_springville_2022', v: vSpring(t), filter: FS }], { f: Math.round(t * 30), grain: .14, vig: .3, alpha: aIn });
      else if (aOut > .001) PH.draw([{ n: 'p_clearing_1973', v: vClear(t), filter: FC }], { f: Math.round(t * 30), grain: .2, vig: .34, alpha: aOut });
      else PH.hide();
      // light and air follow the front's progress across the frame
      const p = ease(ramp(t, SW0 + .5, SW1 - .2));
      L25.L.forEach(([l, i0]) => l.intensity = i0 * (1 - p)); L70.L.forEach(([l, i0]) => l.intensity = i0 * p);
      L25.blockers.forEach(b => b.castShadow = p < .5); L70.blockers.forEach(b => b.castShadow = p >= .5);
      wk.scene.background.copy(bg25).lerp(bg70, p); wk.scene.fog.color.copy(fog25).lerp(fog70, p);
      const grade = { sh: p < .5 ? '#5a6b8a' : '#5a4a3a', hi: p < .5 ? '#f0d6a8' : '#ffd9a0', sp: .05 + .01 * p, vig: .3 + .02 * p };
      const moving = (t > SW0 - .1 && t < SW1 + .1) || t < KS + .05 || t > PUSH0;
      return { cam, dof: { focus: focusAt(t), aperture: t < tNot + .6 ? .0007 : (t > tModel && t < tEnd02 - .9) ? .0008 : .0005 }, grade, exposure: .9 + .02 * p, shadow: moving };
    },
    ov(t, cardOnly = false) {
      const p = ease(ramp(t, SW0 + .5, SW1 - .2)), era70 = p >= .5;
      const b = era70 ? ['MD', 'IL'] : ['MD', 'C'];
      const bA = 1; const swap = 1 - Math.sin(Math.PI * clamp((p - .35) / .3));
      const gk = cardOnly ? 0 : vis(t, 5.1) * (1 - sm(t, PUSH1 - .4, PUSH1));
      let h = badges(b, gk * Math.max(.0, swap)) + credit('Census Bureau: CPS ASEC H-5; New Residential Sales', gk);
      if (!cardOnly && t < 5.2) h += srcSpring(1 - sm(t, 4.7, 5.1));
      // the figure card: frame 1 at top right (K01), then top left (K02 onward); hidden for the tag macro
      const aR = 0, aL = vis(t, .12, tModel - .5) + vis(t, tEnd02 - .2, CARD_END) * (1 - sm(p, .15, .4) * (1 - sm(t, t54 - .25, t54 + .2)));
      const roll = sm(t, t54 - .05, t54 + .35), yr = sm(p, .35, .7);
      const num = (a, b2) => `<span style="display:inline-block;height:1.0em;line-height:1.0em;overflow:hidden;vertical-align:top"><span style="display:block;line-height:1.0em;transform:translateY(${-roll * 50}%)">${a}<br>${b2}</span></span>`;
      const chip = (a, b2) => `<span style="display:inline-block;height:1.2em;overflow:hidden;vertical-align:top"><span style="display:block;transform:translateY(${-yr * 50}%);line-height:1.2em">${a}<br>${b2}</span></span>`;
      if (aR > .001) h += `<div class="card" style="right:96px;top:120px;padding:22px 34px 24px;opacity:${aR}"><div style="font:700 30px/1.2 Inter;color:#5a3f8c;letter-spacing:3px">2025</div>
        <div class="fig" style="position:static;font-size:180px;color:#b0700f">9.5<span style="font-size:92px;font-weight:600;color:#2a3140;margin-left:22px">years</span></div>
        <div style="font:600 40px/1.25 Inter;color:#2a3140;margin-top:14px">modeled time to save<br>a 20% down payment</div></div>`;
      if (aL > .001) { const warm = p; const bgc = `rgba(${Math.round(lerp(248, 246, warm))},${Math.round(lerp(244, 232, warm))},${Math.round(lerp(236, 204, warm))},.78)`;
        h += `<div class="card" style="left:96px;top:190px;padding:18px 28px 20px;opacity:${Math.min(1, aL)};background:${bgc}"><div style="font:700 28px/1.2 Inter;color:${era70 ? '#7a3f12' : '#5a3f8c'};letter-spacing:3px">${chip('2025', '1970')}</div>
        <div class="fig" style="position:static;font-size:132px;color:${roll > .5 ? '#7a3f12' : '#a96c12'}">${num('9.5', '5.4')}<span style="font-size:66px;font-weight:600;color:#2a3140;margin-left:18px">years</span></div>
        <div style="font:600 36px/1.25 Inter;color:#2a3140;margin-top:10px">${roll < .5 ? 'modeled · to save a 20% down payment' : 'same model · 1970 prices and pay'}</div></div>`; }
      return h;
    },
  };

  // ───────────────────────────── world 2: the 1981 loan desk ─────────────────────────────
  const wd = await world({ fov: 38, exposure: .95, envIntensity: .3 });
  const gd = new THREE.Group(); wd.scene.add(gd);
  const SD = { scene: gd, camera: wd.camera, renderer: wd.renderer, buyerRY: .3, noPhone: true, buyerX: .2 };
  const s03 = await buildS03(SD, { glass: false, buyer: false });   // 7B: no cartoon buyer
  wd.scene.background = new THREE.Color('#cbb894'); wd.scene.fog = new THREE.Fog('#cdbd9a', 40, 90);
  const top = 7.7, kk = 1.6, H81 = 3.4 * 7.2 / 9.5 * kk, H25 = 3.4 * kk, X81 = -3.6, X25 = -8.0, Z = .9;
  const g81 = placeGlass(hourglass({ level: .62, style: 'brass1981', seed: 9, sand: '#d0944a' }), H81, X81, top, Z, .2); gd.add(g81); contact(3.4, 3.4, .5, gd, X81, top + .01, Z);
  const g81Mats = []; g81.traverse(o => { if (o.material && o.material.isMeshPhysicalMaterial) { o.material.userData.ccr0 = o.material.clearcoatRoughness; o.material.userData.si0 = o.material.specularIntensity; o.material.userData.env0 = o.material.envMapIntensity; g81Mats.push(o.material); } });
  liveSand(g81, { seed: 9 });
  const ghost = placeGlass(hourglass({ level: .62, style: 'ash2025', seed: 3, ghost: 1 }), H25, X25, top, Z, .3); wd.scene.add(ghost); liveSand(ghost, { seed: 4 });
  const ghostMats = []; ghost.traverse(o => { if (o.material) { o.material.userData.op0 = o.material.opacity * .8; ghostMats.push(o.material); o.material.transparent = true; } });
  // the house paperweight (s03d): turned walnut block with a pitched roof, a string price tag leaning on it
  const house = new THREE.Group(); const hw = woodTex('#8a5a32', { seed: 14, rep: [1, 1], dark: [40, 20, 6] });
  rbox(2.0, 1.4, 1.6, .06, std({ map: hw, roughness: .45 }), 0, .7, 0, house);
  const roof = new THREE.Shape(); roof.moveTo(-1.18, 0); roof.lineTo(0, 1.0); roof.lineTo(1.18, 0); roof.lineTo(-1.18, 0);
  const rg = new THREE.ExtrudeGeometry(roof, { depth: 1.8, bevelEnabled: true, bevelThickness: .04, bevelSize: .04, bevelSegments: 2 }); rg.translate(0, 1.4, -.9);
  mesh(rg, std({ color: '#5a3a22', roughness: .5 }), 0, 0, 0, house);
  mesh(new THREE.BoxGeometry(.36, .6, .05), std({ color: '#3a2414', roughness: .5 }), .3, .3, .81, house);
  house.position.set(7.0, top, 2.2); house.rotation.y = -.5; gd.add(house); contact(3.2, 2.8, .45, gd, 7.0, top + .01, 2.2);
  const ptT = paperTex(760, 300, [{ t: 'price', size: 58, weight: 600, color: '#5b4a36' }, { t: '3.6 yrs of income', size: 82, weight: 800, color: '#2b1e12', gap: 6 }], { pad: 34, bg: '#f4ead2', hole: [700, 52], seed: 21 });
  const pTag = paper(ptT, 2.7, 2.7 * 300 / 760, { curl: .02 }); pTag.position.set(6.1, top + .42, 3.75); pTag.rotation.set(-1.05, -.38, 0); gd.add(pTag); contact(2.8, 1.2, .3, gd, 6.1, top + .01, 3.7);
  const card = (txt, x, col, ghostly) => { const T = paperTex(620, 170, [{ t: txt, size: 78, weight: 700, color: col, align: 'center' }], { pad: 0, valign: 'middle', bg: '#f3ead6', seed: 3 });
    const c = paper(T, 3.5, 3.5 * 170 / 620, { curl: .02 }); c.position.set(x, top + .45, 3.4); c.rotation.x = -.35; gd.add(c); const pad = contact(3, .8, .3, gd, x, top + .01, 3.5);
    if (ghostly) c.traverse(o => { if (o.material) { o.material.transparent = true; o.material.opacity = 0; ghostMats.push(o.material); o.material.userData.op0 = 1; } });
    return { c, pad }; };
  const slipD = makeSlip(wd.renderer, { normal: [1, 0, .22], glow: '#ffc56e', width: .5 }); slipD.addEra(gd, 1, { clip: false });
  postChain(wd, { ao: 1, aoRadius: 1, bloom: .2, radius: .5, threshold: .9, dof: { focus: 22, aperture: .0004, maxblur: .006 }, vignette: .34, split: ['#4a5a48', '#ffd9a0', .05] });

  // desk timing
  const tHeavy = W1('c0_04.1', 'heavier'), t2025 = W1('c0_04.1', '2025'), tShare = W1('c0_04.1', 'share'), tE04 = K('c0_04.1').e;
  const tRates = W1('c0_04.2', 'rates'), t14 = W1('c0_04.2', '14%'), tE042 = K('c0_04.2').e;
  const tGo = tE042 + .25;   // the rate board holds a beat after "14%" before the move to the house
  const tBut = K('c0_05.1').s, tHouse = W1('c0_05.1', 'house'), tLess = W1('c0_05.1', 'less'), tInModel = W1('c0_05.1', 'model'), tMore = W1('c0_05.1', 'more'), tSooner = W1('c0_05.1', 'sooner'), tEnd = K('c0_05.1').e;
  const DEDGE = { p: [2.6, 7.92, 8.9], l: [2.6, 7.28, 4.6], fov: 30 };
  const WIDE = { p: [7.6, 13.6, 25], l: [.6, 9.4, -3], fov: 36 };
  const K04 = { p: [12, 16.5, 34], l: [.6, 13.6, -10], fov: 38 };
  const HOUSE = { p: [11.4, 11.5, 14.6], l: [6.4, 8.4, 2.4], fov: 30 };
  const K05 = { p: [-5.8, 11.9, 22.5], l: [-6.2, 10.4, 0], fov: 30 };
  // the card's key words are marked on the narration, a highlighter sweeping behind them with a gold rule under it
  // (QC: the desk held still from the 2025 bar to 'household income')
  const HL = k => `display:inline-block;padding:0 4px;margin:0 -4px;border-radius:3px;background:linear-gradient(#f2c66d8c,#f2c66d8c) no-repeat 0 0/${(100 * k).toFixed(1)}% 100%,linear-gradient(#c8902e,#c8902e) no-repeat 0 100%/${(100 * k).toFixed(1)}% 4px`;
  // a steady dolly across the 1981 explanation: accelerate for 0.5 s, glide at constant speed, settle for 0.4 s,
  // so the push reads as continuous motion through "as a share of household income" (no static hold)
  const glide = (A, B, P, Q, da = .5, dd = .4) => { const T = B - A, v = 1 / (T - (da + dd) / 2), pa = V(...P.p), pb = V(...Q.p), la = V(...P.l), lb = V(...Q.l);
    return t => { const s = clamp(t - A, 0, T); let k;
      if (s < da) k = v * s * s / (2 * da); else if (s < T - dd) k = v * (da / 2 + (s - da)); else { const r = T - s; k = 1 - v * r * r / (2 * dd); }
      return { p: pa.clone().lerp(pb, k), l: la.clone().lerp(lb, k), fov: lerp(P.fov, Q.fov, k), roll: 0 }; }; };
  const camD = [
    camPath([{ t: CUT, p: [9.0, 14.6, 28.5], l: [.6, 9.6, -3], fov: 36 }, { t: tHeavy + .3, ...WIDE }]),
    glide(tHeavy + .3, tE04 + .1, WIDE, { p: [5.9, 12.45, 19.6], l: [.6, 9.1, -3], fov: 36 }),
    camPath([{ t: tE04 + .1, p: [5.9, 12.45, 19.6], l: [.6, 9.1, -3], fov: 36 }, { t: tRates + .55, ...K04 }]),
    camPath([{ t: tRates + .55, ...K04 }, { t: tGo, p: [11.6, 16.6, 33], l: [.4, 13.9, -10], fov: 37 }], { out: false }),
    camPath([{ t: tGo, p: [11.6, 16.6, 33], l: [.4, 13.9, -10], fov: 37 }, { t: tHouse + .45, ...HOUSE }]),
    camPath([{ t: tHouse + .45, ...HOUSE }, { t: tInModel - .35, p: [10.8, 11.3, 14.2], l: [6.2, 8.4, 2.4], fov: 30 }], { out: false }),
    camPath([{ t: tInModel - .35, p: [10.8, 11.3, 14.2], l: [6.2, 8.4, 2.4], fov: 30 }, { t: tInModel + .9, p: [0.2, 11.8, 20.0], l: [-3.5, 10.0, 1.2], fov: 30 }, { t: tMore - .1, ...K05 }], { in: false }),
    camPath([{ t: tMore - .1, ...K05 }, { t: tEnd + 1.0, p: [-5.9, 11.85, 21.6], l: [-6.2, 10.4, 0], fov: 30 }], { in: false }),
  ];
  const bD = [CUT, tHeavy + .3, tE04 + .1, tRates + .55, tGo, tHouse + .45, tInModel - .35, tMore - .1];
  const dcam = t => { let i = 0; while (i < camD.length - 1 && t >= bD[i + 1]) i++; return camD[i](t); };
  // coupon book drop: free fall from just above the frame, lands on "heavier", one small bounce, settles
  const CB0 = s03.cb.position.clone(), LAND = tHeavy + .02, FALL = .42, G = 98.1, Y0 = .5 * G * FALL * FALL;
  const cbAt = t => { if (t < LAND - FALL) return { y: Y0, on: false }; if (t < LAND) { const u = LAND - t; return { y: .5 * G * u * u, on: true }; }
    const b = t - LAND, B = .16; if (b < B) { const v = G * B / 2; return { y: v * b - .5 * G * b * b, on: true }; } return { y: 0, on: true }; };
  SFX.push({ t: CUT, kind: 'room', world: 'desk81', until: tEnd + 1 }, { t: LAND, kind: 'thud', gain: 1 }, { t: LAND + .16, kind: 'thud', gain: .25 });
  // split-flap: each module rolls through glyphs and stops in reading order; big row lands on "14%"
  const FL = s03.flaps, CHARS = ' 0123456789%+.AERGV';
  const target = [...'14%+', ...'1981AVERAGE'];
  const plan = target.map((ch, i) => { const big = i < 4; const stop = big ? t14 - .02 + i * .07 : t14 + .45 + (i - 4) * .06; const n = big ? 9 + i * 2 : 6 + (i % 3);
    const start = stop - n * .075; const seq = []; const r = rng(100 + i); for (let q = 0; q < n; q++) seq.push(CHARS[Math.floor(r() * CHARS.length)]); seq.push(ch); return { start, stop, seq, n }; });
  plan.forEach(p => { for (let q = 0; q <= p.n; q++) SFX.push({ t: p.start + q * .075, kind: 'clack', gain: .35 + .1 * (q === p.n) }); });
  const flapAt = (i, t) => { const p = plan[i]; if (t < p.start) return { c: ' ', k: 0, prev: null }; const q = Math.min(p.n, Math.floor((t - p.start) / .075)); const ph = ((t - p.start) / .075) - q;
    return { c: p.seq[q], k: q < p.n ? 0 : 0, prev: q > 0 ? p.seq[q - 1] : ' ', kk: q <= p.n ? clamp(1 - ph * 1.6) : 0 }; };
  
  const shotD = {
    id: 'desk', t0: CUT, t1: 1e9, world: wd,
    frame(t) {
      const cam = dcam(t);
      g81.userData.setLevel(.55 + (t - CUT) * .003, t); ghost.userData.setLevel(.45 + (t - CUT) * .003, t);
      const c = cbAt(t); s03.cb.position.set(CB0.x, CB0.y + c.y, CB0.z); s03.cb.visible = c.on || t > LAND;
      s03.cbPad.material.opacity = clamp(1 - c.y / 3) * (s03.cb.visible ? 1 : 0);
      // buyer: breathing, then a lean in as the book lands and a slow sit-back on "share of household income"
      const aP = 1 - ease(ramp(t, CUT, CUT + .5));
      if (aP > .001) PH.draw([{ n: 'p_heritage_1982', v: vHer(t), filter: FH }], { f: Math.round(t * 30), grain: .2, vig: .34, alpha: aP }); else PH.hide();
      FL.forEach((f, i) => { const s = flapAt(i, t); f.userData.setChar(s.c, s.kk, s.prev); });
      const a = sm(t, tInModel - .1, tInModel + .9); ghostMats.forEach(m => m.opacity = m.userData.op0 * a); ghost.visible = a > .01;
      // the 1981 glass sits out of focus at the frame edge on the house: a sharp clearcoat sparkled under the lamp (QC pop at 40.4 s);
      // soften it from 40.0 s (the chunk boundary, so earlier frames are unchanged) until the camera turns to the glasses
      const soft = sm(t, 40.0, 40.3) * (1 - sm(t, tInModel - .9, tInModel - .4));
      g81Mats.forEach(m => { m.clearcoatRoughness = lerp(m.userData.ccr0, .35, soft); m.specularIntensity = lerp(m.userData.si0, .35, soft); m.envMapIntensity = lerp(m.userData.env0, m.userData.env0 * .5, soft); });
      // the sparkle was a highlight on the out-of-focus glass that bloom smeared into a haze over the upper bulb on some
      // frames (QC: it went away with bloom off), so bloom fades out from 40.0 s
      wd.post.bloom.strength = .2 * (1 - sm(t, 40.0, 40.3));
      const ek = Math.sin(Math.PI * ramp(t, CUT - .75, CUT + .45)) * 1.2; slipD.U.uD.value = lerp(-2, 12, ramp(t, CUT - .75, CUT + .45)) - 2.0; slipD.U.uK.value = 0;   // 7B: no edge sweep (the desk enters from a photograph)
      const d = (x, y, z) => cam.p.distanceTo(V(x, y, z));
      let focus; if (t < tHeavy - .6) focus = lerp(d(2.6, 7.3, 4.4), d(1.6, 7.9, 1.2), ease(ramp(t, CUT, tHeavy - .6))); else if (t < tE04) focus = d(1.6, 7.9, 1.2);
      else if (t < tInModel) focus = lerp(d(-3.6, 23, -15.3), d(6.4, 8.3, 3.2), ease(ramp(t, tGo, tHouse + .3))); else focus = lerp(d(6.4, 8.3, 3.2), d(X81, top + 3, Z), ease(ramp(t, tInModel, tMore - .2)));
      return { cam, dof: { focus, aperture: lerp(.0004, .0008, ramp(t, tGo, tHouse + .3)) }, shadow: t > LAND - FALL - .05 && t < LAND + .5 || t < CUT + .05 || (t > tE04 && t < tShare + 1.3) };
    },
    ov(t) {
      let h = t < CUT + .5 ? srcHer(1 - ease(ramp(t, CUT, CUT + .4))) : '';
      // badges and credits by beat
      const B = t < tE04 + .2 ? [['IL'], 'Calculated: 20% down, 30-year fixed at the year’s average rate (FHFA MIRS); Census CPS ASEC H-5', CUT + .3, tE04 + .2]
        : t < tE042 + .4 ? [['M'], 'FHFA, Monthly Interest Rate Survey, Table 10', tE04 + .2, tE042 + .4]
        : t < tInModel - .2 ? [['M'], 'Census Bureau: New Residential Sales; CPS ASEC H-5', tE042 + .4, tInModel - .2]
        : [['MD', 'C'], 'Model: 20% down ÷ 10% of median household income a year', tInModel - .2, 1e9];
      const a = vis(t, B[2], B[3] - .35);
      h += badges(B[0], a) + credit(B[1], a);
      // year chip (s03a "1981"), then the payment card builds row by row
      const chipA = vis(t, CUT + .25, tE04 + .2);
      if (chipA > .001) {
        const r81 = ease(ramp(t, tHeavy + .25, tHeavy + 1.05)), r25 = ease(ramp(t, t2025 - .05, t2025 + .75)), cA = vis(t, tHeavy + .05);
        const row = (y, v, k, col, txt) => `<div style="display:flex;align-items:center;gap:18px;margin-top:14px;opacity:${clamp(k * 3)}"><span style="font:700 34px Inter;color:#2b1e12;width:92px">${y}</span>
          <span style="position:relative;display:inline-block;width:380px;height:34px;background:rgba(60,45,30,.12);border-radius:4px"><span style="position:absolute;left:0;top:0;bottom:0;width:${380 * v / 50 * k}px;background:${col};border-radius:4px"></span></span>
          <span style="font:800 44px Fraunces;color:#2b1e12;width:110px;text-align:right">${txt}</span></div>`;
        h += `<div class="card" style="right:96px;top:150px;width:560px;padding:18px 26px 20px;opacity:${chipA};background:rgba(246,236,214,.86)">
          <div style="font:800 64px/1 Fraunces;color:#7a3f12">1981</div>
          ${cA < .001 ? '' : `<div style="overflow:hidden;max-height:${cA * 400}px;opacity:${cA}"><div style="font:600 30px/1.25 Inter;color:#2b1e12;margin-top:10px">Monthly payment, <span style="${HL(ease(ramp(t, W1('c0_04.1', 'as') + .05, tShare + .4)))}">share of</span><br><span style="${HL(ease(ramp(t, tShare + .35, W1('c0_04.1', 'income') + .45)))}">median household income</span></div>
          ${row('1981', 41, r81, '#b0573c', '41%')}${row('2025', 28, r25, '#6b7684', '28%')}
          <div style="font:600 26px/1.2 Inter;color:#6a4a2a;margin-top:14px">Illustration, not observed payments</div></div>`}</div>`;
      }
      // the house price card: 2025 for comparison, under the paperweight's own tag, on "less of their income"
      const hA = vis(t, tLess - .1, tMore - .05);   // held until the bracket takes over (pacing: ~9 words need ~3.5 s)
      if (hA > .001) {
        h += `<div class="lbl" style="left:96px;top:${190 + 10 * (1 - hA)}px;opacity:${hA};background:rgba(246,236,214,.84);backdrop-filter:blur(8px);padding:10px 18px;border-radius:10px;color:#2b1e12">
          <div style="font:600 30px Inter;color:#6a4a2a">price in years of income</div><div style="font:800 46px Fraunces">1981 · 3.6</div><div style="font:800 46px Fraunces;color:#5b6676">2025 · 4.8</div></div>`; }
      // the two glasses' labels (s03e: '7.2 vs 9.5 years'): 1981 on "model", the 2025 ghost's with it
      const gA = vis(t, tInModel + .1), gB = vis(t, tInModel + .95);   // the 2025 tag waits for the camera to settle (it clipped at frame left mid-move)
      if (gA > .001) { const q1 = proj(wd, [X81 + H81 * .62, top + H81 * .42, Z]), q2 = proj(wd, [X25 - H25 * .52, top + H25 * .22, Z]);
        const tagc = (q, a, txt, col, bg, al) => `<div class="lbl" style="left:${q.x}px;top:${q.y + 10 * (1 - a)}px;transform:translate(${al},-50%);opacity:${a};font:700 40px Inter;color:${col};background:${bg};padding:8px 18px;border-radius:8px;white-space:nowrap">${txt}</div>`;
        h += tagc(q1, gA, '1981 · 7.2 yrs', '#3a2414', 'rgba(243,234,214,.92)', '0') + tagc(q2, gB, '2025 · 9.5 yrs', '#4c5866', 'rgba(243,240,232,.80)', '-100%'); }
      // the bracket: draws between the two glass tops from "more", label complete by "sooner"
      const bk = ease(ramp(t, tMore - .2, tSooner + .1)), bl = vis(t, tMore - .15);   // label on "more": ~2.2 s to read before the cut
      if (bk > .001) { const A = proj(wd, [X25 - H25 * .42, top + H25, Z]), Bp = proj(wd, [X25 - H25 * .42, top + H81, Z]), C81 = proj(wd, [X81 + H81 * .3, top + H81, Z]);
        const bx = A.x - 40, L1 = Math.abs(Bp.y - A.y) + 52;
        h += `<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><g stroke="#2b1e12" stroke-width="5" fill="none" stroke-linecap="round">
          <path d="M${bx} ${A.y} h-26 V${Bp.y} h26" stroke-dasharray="${L1}" stroke-dashoffset="${L1 * (1 - bk)}"/><path d="M${bx - 26} ${(A.y + Bp.y) / 2} h-22" opacity="${bk}"/>
          <path d="M${bx + 6} ${Bp.y} H${C81.x}" stroke-dasharray="4 12" stroke-width="3" opacity="${.7 * bk}"/></g></svg>
          <div class="lbl" style="left:${Math.max(96, bx - 512)}px;top:${(A.y + Bp.y) / 2 - 52 + 10 * (1 - bl)}px;width:440px;text-align:right;color:#2b1e12;background:rgba(246,236,214,.80);backdrop-filter:blur(8px);padding:8px 16px;border-radius:10px;opacity:${bl}">more than<br>2 years sooner</div>`; }
      return h;
    },
  };
  window.SFX = SFX;
  return { shots: [shotPA, shotK, shotPB, shotD] };
}
