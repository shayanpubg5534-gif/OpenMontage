// Phase 7B · T7 hybrid · One paycheck, then two: c1_08.1 to c1_09.2 on the locked Revision 5.1 narration.
// The Phase 7 payroll window and its cartoon workers are replaced by real people at work in the period, shown as what
// they are: documentary photographs, labelled with their real date, archive and the tag "illustrative" (they are not
// the model's earners; STANDARD §3G.5). The model's figures arrive on a new device, a punched time card, stamped on the
// narrated numbers. 1) Sanitation workers, 1971 (U.S. News & World Report collection, Library of Congress): full frame,
// then the photograph settles back into a print on a dark table and the men's time card slides in beside it.
// 2) A secretary in Charleston, West Virginia, April 1974 (DOCUMERICA, National Archives): the same move for the
// women's card. 3) "Under one roof": the photographs leave; the two cards meet and a roof line is drawn over them,
// not over the people. 4) "The household from the opening": a match into the 2025 kitchen of the opening (Phase 7
// world, unchanged), where the second pay statement drops on "two".
import { THREE, world, postChain, camPath, liveSand, ease, out3, sm, ramp, clamp, lerp, V, vis, badges, wfind, K } from '../../phase7/anim/rt.js';
import { buildK08 } from '../../phase7/anim/w08.js';
import * as PH from './ph.js';

const SFX = [];
const Wd = (k, w, n = 0) => wfind(k, w, n);

export default async function () {
  await PH.load(['p_sanitation_1971', 'p_secretary_1974']);
  const tSingle = Wd('c1_08.1', 'single'), tMed = Wd('c1_08.2', 'median'), tDoubled = Wd('c1_08.2', 'doubled');
  const t52 = Wd('c1_08.2', '5.2'), t11 = Wd('c1_08.2', '11'), tHalf = Wd('c1_08.2', 'half'), tE2 = K('c1_08.2').e;
  const tWoman = Wd('c1_08.3', 'woman'), tFT = Wd('c1_08.3', 'full-time'), t88 = Wd('c1_08.3', '8.8'), t14 = Wd('c1_08.3', '14'), tE3 = K('c1_08.3').e;
  const tSo = K('c1_09.1').s, tPay = Wd('c1_09.1', 'paychecks'), tRoof = Wd('c1_09.1', 'roof'), tHouse = Wd('c1_09.1', 'household');
  const tTwo = Wd('c1_09.2', 'two');
  const X1 = tE2 + .35;            // dissolve from the 1971 photograph to the 1974 photograph (181.6 to 182.2)
  const P3 = tE3 + .5;             // the photographs leave, the cards meet (192.5)
  const CUTK = tHouse - .02;       // match into the 2025 kitchen

  // ── the photographs: full frame, then a print on the table (span > 1 = the print is smaller than the frame) ──
  const BG = '#1b1814', FILT1 = 'contrast(1.06) brightness(.97)', FILT2 = 'saturate(.92) contrast(1.03)';
  const v1a = { u: .52, v: .52, span: .94 }, v1b = { u: .60, v: .50, span: .80 }, v1c = { u: .735, v: .5, span: 1.62 };
  const v2a = { u: .50, v: .36, span: .62 }, v2b = { u: .50, v: .40, span: .74 }, v2c = { u: 1.25, v: .5, span: 3.25 };
  const view1 = t => t < tMed - .2 ? PH.move(v1a, v1b, ease(ramp(t, 170.0, tMed - .2))) : PH.move(v1b, v1c, ease(ramp(t, tMed - .2, tMed + 1.1)));
  const view2 = t => t < tFT - .2 ? PH.move(v2a, v2b, ease(ramp(t, X1, tFT - .2))) : PH.move(v2b, v2c, ease(ramp(t, tFT - .2, tFT + 1.1)));
  const frameAmt = (t, a) => 2.2 * ease(ramp(t, a - .2, a + 1.1));    // the paper border grows in as the print settles
  SFX.push({ t: 170.0, kind: 'room', world: 'payhall', until: CUTK, gain: .55 });
  SFX.push({ t: tMed - .1, kind: 'paper', dur: .8, gain: .55 }, { t: tFT - .1, kind: 'paper', dur: .8, gain: .55 });
  for (const s of [t52, t11, t88, t14]) SFX.push({ t: s - .02, kind: 'stamp', gain: 1 });
  SFX.push({ t: P3, kind: 'paper', dur: .9, gain: .5 }, { t: tRoof - .25, kind: 'pencil', dur: 1.0 });

  const photoShot = {
    id: 'photos', t0: 0, t1: CUTK, world: null,
    frame(t, f) {
      const L = [];
      const a1 = 1 - ease(ramp(t, X1, X1 + .6)), a2 = ease(ramp(t, X1, X1 + .6)) * (1 - ease(ramp(t, P3, P3 + .8)));
      if (a1 > .001) L.push({ n: 'p_sanitation_1971', v: view1(t), a: a1, filter: FILT1, frame: frameAmt(t, tMed) });
      if (a2 > .001) L.push({ n: 'p_secretary_1974', v: view2(t), a: a2, filter: FILT2, frame: frameAmt(t, tFT) });
      PH.draw(L, { f, grain: t < X1 + .3 ? .26 : .18, vig: .42, weave: .6, bg: BG });
      return {};
    },
    ov(t) {
      let h = '';
      // source labels: kind, place, real date, archive; "illustrative" (not the model's earners)
      const l1 = vis(t, 170.2, X1 - .1), l2 = vis(t, X1 + .5, P3 - .1);
      if (l1 > .001) h += PH.srcBadge('PH', 'Photograph · 1971', l1, PH.tagBadge('IL', 'Illustrative · not the earner in the model')) + PH.srcCredit('Marion S. Trikosko · U.S. News &amp; World Report Collection, Library of Congress', l1);
      if (l2 > .001) h += PH.srcBadge('PH', 'Photograph · Charleston, W.Va. · April 1974', l2, PH.tagBadge('IL', 'Illustrative · not the earner in the model')) + PH.srcCredit('Jack Corn · DOCUMERICA (EPA) · National Archives', l2);
      // the time cards
      const C1 = { who: 'MEN', line: 'median full-time, year-round pay', y: [['1970', '5.2', t52], ['2025', '11.5', t11]], foot: t => vis(t, tHalf + .15) };
      const C2 = { who: 'WOMEN', line: 'median full-time, year-round pay, her own', y: [['1970', '8.8', t88], ['2025', '13.7', t14]], foot: t => vis(t, t14 + .9), note: 'narrated as “nearly 14”' };
      const inA = (t, a) => out3(ramp(t, a, a + .75));
      if (t < P3) {
        if (t < X1 + .6) { const k = inA(t, tMed + .1) * (1 - ease(ramp(t, X1, X1 + .5))); if (k > .001) h += card(C1, t, 1215 + 900 * (1 - inA(t, tMed + .1)), 170, k, -1.2); }
        if (t > X1) { const k = inA(t, tFT + .1); if (k > .001) h += card(C2, t, 880 + 1100 * (1 - k), 170, k, 1.0); }
      } else {
        // under one roof: both cards on the table, side by side; the roof line is drawn over the cards on "roof"
        const m = ease(ramp(t, P3, P3 + 1.0)), aOut = 1 - ease(ramp(t, CUTK - .55, CUTK));
        // a slow push towards the roof line keeps the composition alive through "under one roof... household"
        const push = 1 + .075 * ease(ramp(t, P3 + .4, CUTK + .2));
        let g = card(C1, 1e9, lerp(-700, 300, m), 250, aOut, -1.2, .82) + card(C2, 1e9, lerp(880, 1000, m), 250, aOut, 1.0, .82);
        const r = ease(ramp(t, tRoof - .25, tRoof + .75)), L = 2 * Math.hypot(650, 146);
        if (r > .001) g += `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;opacity:${aOut}"><path d="M262 238 L912 92 L1562 238" fill="none" stroke="#efe2c4" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - r)}"/></svg>`;
        h += `<div style="position:absolute;left:0;top:0;width:1920px;height:1080px;transform:scale(${push.toFixed(4)});transform-origin:912px 330px">${g}</div>`;
        h += PH.srcBadge('MD', 'Model · one earner per card', vis(t, P3 + .3) * aOut);
      }
      return h;
    },
  };
  // a punched time card (an object, not a panel): manila stock, printed rules, typed entries, stamped figures
  function card(C, t, x, y, a, rot, sc = 1) {
    const stamp = (s, at) => { const k = clamp((t - at) / .14), o = t < at ? 0 : 1; const sz = 1 + .5 * (1 - out3(k));
      return `<span style="display:inline-block;font:800 92px/1 Fraunces;color:#4a2f7a;opacity:${(.88 * o).toFixed(3)};transform:rotate(-4deg) scale(${sz.toFixed(3)});transform-origin:left center;text-shadow:0 0 1px #4a2f7a;mix-blend-mode:multiply;letter-spacing:-.01em">${s}<span style="font:800 40px Inter;margin-left:10px">YRS</span></span>`; };
    const rows = C.y.map(([yr, v, at]) => `<div style="display:flex;align-items:center;height:132px;border-top:2px solid rgba(90,60,30,.28)"><span style="font:700 46px 'Courier New',monospace;color:#3a2a1a;width:160px">${yr}</span>${stamp(v, at)}</div>`).join('');
    const ft = C.foot(t);
    return `<div style="position:absolute;left:${x}px;top:${y}px;width:640px;transform:rotate(${rot}deg) scale(${sc});transform-origin:top left;opacity:${a.toFixed(3)};background:#e8d9b2;
      background-image:repeating-linear-gradient(90deg,rgba(120,80,40,.06) 0 2px,transparent 2px 160px),linear-gradient(#efe3c2,#e2d1a5);border-radius:6px;box-shadow:0 18px 40px rgba(0,0,0,.45);padding:26px 34px 22px">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font:800 34px Inter;letter-spacing:.18em;color:#3a2a1a">TIME CARD</span><span style="width:26px;height:26px;border-radius:50%;background:${'#1b1814'};box-shadow:inset 0 2px 3px rgba(0,0,0,.6)"></span></div>
      <div style="font:700 40px 'Courier New',monospace;color:#2a1e12;margin-top:14px">${C.who}</div>
      <div style="font:600 27px/1.25 Inter;color:#4a3826;margin:6px 0 14px">${C.line}</div>
      <div style="font:600 24px Inter;letter-spacing:.06em;color:#6a5236;margin-bottom:6px">YEARS TO SAVE A 20% DOWN PAYMENT · MODEL</div>
      ${rows}
      <div style="border-top:2px solid rgba(90,60,30,.28);padding-top:12px;opacity:${ft.toFixed(3)}"><div style="font:700 30px Inter;color:#7a2f1a">one earner · not household income</div>
      ${C.note ? `<div style="font:600 24px Inter;color:#6a5236;margin-top:4px">13.7 years, ${C.note}</div>` : ''}
      <div style="font:500 22px/1.3 Inter;color:#6a5236;margin-top:6px">Census Bureau, CPS ASEC Table P-38 · model as in the opening</div></div></div>`;
  }

  // ───────────────────────────── the 2025 kitchen, "It has two." (Phase 7 world, unchanged) ─────────────────────────────
  const wk = await world({ fov: 34, exposure: .9, envIntensity: .34 });
  const S2 = { scene: wk.scene, camera: wk.camera, renderer: wk.renderer };
  const k8 = buildK08(S2);
  liveSand(k8.glass, { seed: 3 });
  postChain(wk, { ao: 1, aoRadius: .5, dof: { focus: 13.6, aperture: .0007, maxblur: .006 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });
  const s2p = k8.s2.position.clone(), s2r = k8.s2.rotation.clone();
  const LANDK = tTwo + .02, FALLK = 1.05;
  const paperAt = t => { const u = clamp((LANDK - t) / FALLK); const sway = Math.sin(u * Math.PI * 1.6) * u;
    return { y: 6.4 * u * (1 + .25 * u), x: .9 * sway, rz: .28 * sway, rx: .16 * Math.sin(u * Math.PI * 2.2) * u, on: t > LANDK - FALLK }; };
  SFX.push({ t: CUTK, kind: 'room', world: 'kitchen25', until: 1e9 }, { t: LANDK - FALLK, kind: 'paper', dur: FALLK }, { t: LANDK, kind: 'paperland', gain: .7 });
  const sc = new THREE.Box3().setFromObject(k8.s1).getCenter(new THREE.Vector3());
  const KC0 = { p: [sc.x, 10.6, sc.z + 1.5], l: [sc.x, 0, sc.z], fov: 30 };
  const K08c = { p: [-.4, 8.2, 11.6], l: [-.1, .1, -.2], fov: 34 };
  const camK = camPath([{ t: CUTK, ...KC0 }, { t: CUTK + 1.0, p: [sc.x + .3, 9.4, sc.z + 1.8], l: [sc.x + .5, 0, sc.z - .2], fov: 31 }, { t: tTwo - 1.25, ...K08c }], { in: false });
  const camK2 = camPath([{ t: tTwo - 1.25, ...K08c }, { t: tTwo + 1.6, p: [-.4, 8.0, 11.2], l: [-.1, .1, -.2], fov: 34 }], { in: false });
  const shotK = {
    id: 'kitchen', t0: CUTK, t1: 1e9, world: wk,
    frame(t, f) {
      const cam = t < tTwo - 1.25 ? camK(t) : camK2(t);
      k8.glass.userData.setLevel(.42 + (t - CUTK) * .002, t);
      const p = paperAt(t); k8.s2.visible = p.on;
      k8.s2.position.set(s2p.x + p.x, s2p.y + p.y, s2p.z); k8.s2.rotation.set(s2r.x + p.rx, s2r.y, s2r.z + p.rz);
      const d = (x, y, z) => cam.p.distanceTo(V(x, y, z));
      PH.hide();
      return { cam, dof: { focus: lerp(d(-2.1, 0, .2), d(0, 0, 0), ease(ramp(t, CUTK + .3, tTwo - 1.2))), aperture: .0007 }, shadow: (t > LANDK - FALLK - .05 && t < LANDK + .1) || t < CUTK + .05 };
    },
    ov(t) {
      // the roof composition dissolves into the kitchen (the overlay fades over the first 0.6 s)
      const a = 1 - ease(ramp(t, CUTK, CUTK + .6));
      let h = '';
      if (a > .001) h += `<div style="position:absolute;inset:0;background:#1b1814;opacity:${a.toFixed(3)}"></div>`;
      return h + badges(['IL'], vis(t, CUTK + .4));
    },
  };
  window.SFX = SFX;
  return { shots: [photoShot, shotK] };
}
