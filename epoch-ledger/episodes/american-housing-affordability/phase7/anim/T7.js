// T7 · One paycheck, then two: c1_08.1 to c1_09.2 (s07b to s07e) on the real Revision 5.1 narration.
// Two worlds. (1) The payroll window (K06/K07 set), seen from inside the booth. A brass deal drawer carries one pay
// envelope out under the grille on "single". Each worker's clock stands on the inside counter at its 1970 size; on the
// 2025 figure a small time front runs along that stretch of counter, and behind it the 1970 glass is left as a ghost
// while the 2025 glass stands at its own height beside it (glass height encodes years, as in the opening). The camera
// slides to the next window for the woman's pay, then pulls back to both windows: two single-paycheck clocks.
// (2) The 2025 kitchen (K08), reached by a graphic match on "household": her envelope becomes a printed pay statement,
// and on "It has two." the second statement drops onto the mat beside the first.
import { THREE, world, postChain, camPath, liveSand, ease, out3, sm, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, K, breathe, settle } from './rt.js';
import { buildS07 } from './w07.js';
import { buildK08 } from './w08.js';
import { hourglass, placeGlass, contact, std, rbox, box, mesh, peep } from '../../phase6b/keyframes/lib.js';
import { makeSlip } from './slip.js';

const SFX = [];
const Wd = (k, w, n = 0) => wfind(k, w, n);

export default async function () {
  // ───────────────────────────── world 1: the payroll window ─────────────────────────────
  const wp = await world({ fov: 33, exposure: .95, envIntensity: .3 });
  const S = { scene: wp.scene, camera: wp.camera, renderer: wp.renderer };
  const { ledgeY, P: man, E: env1, brass } = await buildS07(S, { who: 'worker_m_resting-1', winX: 0, years: [5.2, 11.5] });
  const X2 = 16;  // the woman's window
  const woman = await peep('worker_w_easing-1', 16.6, { light: { side: -1, rim: .45, tint: '#ffd8a8', tintA: .08 }, glow: .06 });
  woman.rotation.y = Math.PI; woman.position.set(X2 + 1.0, 0, 7.5); wp.scene.add(woman);
  const env2 = env1.clone(); env2.material = env1.material; wp.scene.add(env2);
  // deal drawers: a shallow brass tray in a slot under each grille, pushed out from the clerk's side
  const tray = (x) => { const g = new THREE.Group(); rbox(6.4, .22, 4.2, .06, brass, 0, 0, 0, g); for (const s of [-1, 1]) box(.18, .5, 4.2, brass, s * 3.1, .2, 0, g);
    box(6.4, .5, .18, brass, 0, .2, -2.05, g); g.position.set(x, ledgeY + .52, -3.0); wp.scene.add(g); return g; };
  const T1d = tray(0), T2d = tray(X2);
  const placeEnv = (E, Tr, x) => { E.position.set(x - .1, ledgeY + .74, Tr.position.z + .1); E.rotation.set(0, Math.PI + .06, 0); E.scale.setScalar(1.0); };
  // a second practical lamp for the woman's window (the booth lamp in the set stands between the two windows)
  const lamp2 = new THREE.PointLight('#ffb867', 38, 26, 1.6); lamp2.position.set(X2 + 9.5, ledgeY + 4.6, -7.5); wp.scene.add(lamp2);

  // each worker's clock: era 1970 (the 1970 glass, solid) / era 2025 (that glass as a ghost + the 2025 glass)
  const k = 1.15, hgt = y => 3.4 * y / 9.5 * k;
  function clocks(x, y70, y25, seed, side = -1) {  // side -1: the clocks stand to the window's screen-right (−x), +1 screen-left
    const g70 = new THREE.Group(), g25 = new THREE.Group(); wp.scene.add(g70, g25);
    const A = [x + side * 12.2, -4.6], B = [x + side * 8.6, -5.0];
    const a70 = placeGlass(hourglass({ level: .5, style: 'teak1970', seed }), hgt(y70), A[0], ledgeY + .4, A[1], .2); g70.add(a70); contact(hgt(y70) * .62, hgt(y70) * .62, .45, g70, A[0], ledgeY + .42, A[1]);
    const a25g = placeGlass(hourglass({ level: .5, style: 'teak1970', seed, ghost: 1 }), hgt(y70), A[0], ledgeY + .4, A[1], .2); g25.add(a25g);
    const b25 = placeGlass(hourglass({ level: .5, style: 'ash2025', seed: seed + 1 }), hgt(y25), B[0], ledgeY + .4, B[1], .2); g25.add(b25); contact(hgt(y25) * .6, hgt(y25) * .6, .45, g25, B[0], ledgeY + .42, B[1]);
    liveSand(a70, { seed }); liveSand(a25g, { seed }); liveSand(b25, { seed: seed + 1 });
    const sl = makeSlip(wp.renderer, { normal: [-1, 0, .2], glow: '#ffc56e', width: .45 });
    sl.addEra(g70, 1); sl.addEra(g25, -1);
    const n = sl.n, d = (p) => n.dot(V(p[0], 0, p[1]));
    return { a70, a25g, b25, sl, A, B, dA: d(A), dB: d(B), top70: ledgeY + .4 + hgt(y70), top25: ledgeY + .4 + hgt(y25) };
  }
  const C1 = clocks(0, 5.2, 11.5, 4, -1), C2 = clocks(X2, 8.8, 13.7, 8, 1);
  postChain(wp, { ao: 1, aoRadius: 1.2, bloom: .06, radius: .4, threshold: 1.0, dof: { focus: 25, aperture: .0004, maxblur: .006 }, vignette: .36, split: ['#3a4a5e', '#ffcf94', .06] });

  // ── timing (from the words) ──
  const tSingle = Wd('c1_08.1', 'single'), tClock = Wd('c1_08.1', 'clock'), tMan = Wd('c1_08.2', 'man'), tMed = Wd('c1_08.2', 'median');
  const t52 = Wd('c1_08.2', '5.2'), t11 = Wd('c1_08.2', '11'), tHalf = Wd('c1_08.2', 'half'), tE2 = K('c1_08.2').e;
  const tWoman = Wd('c1_08.3', 'woman'), tOwn = Wd('c1_08.3', 'own'), tFT = Wd('c1_08.3', 'full-time'), t88 = Wd('c1_08.3', '8.8'), t1970 = Wd('c1_08.3', '1970'), t14 = Wd('c1_08.3', '14'), t2025 = Wd('c1_08.3', '2025'), tE3 = K('c1_08.3').e;
  const tSo = K('c1_09.1').s, tRoof = Wd('c1_09.1', 'roof'), tAnswer = Wd('c1_09.1', 'answer'), tHouse = Wd('c1_09.1', 'household'), tE91 = K('c1_09.1').e;
  const tIt = K('c1_09.2').s, tTwo = Wd('c1_09.2', 'two');
  const CUTK = tHouse - .02;                       // graphic match: envelope → pay statement
  const INS = tAnswer + .55;                       // cut to the overhead insert of her envelope

  // drawers: out on "single" (his) and on "own" (hers); eased out with a small damped settle, never a bounce
  const DR0 = -3.0, DR1 = 1.9;
  const drawer = (t, t0) => lerp(DR0, DR1, out3(ramp(t, t0, t0 + .95)) * .985 + .015 * settle(t, t0 + .95, .35));
  const tD1 = tSingle - .05, tD2 = tOwn - .1;
  SFX.push({ t: 170.0, kind: 'room', world: 'payhall', until: CUTK }, { t: tD1, kind: 'drawer', dur: 1.0 }, { t: tD2, kind: 'drawer', dur: 1.0, gain: .8 });
  // the two time fronts: across the man's counter on "11", the woman's on "14"; each takes 1.3 s
  const SL1 = t11 - .55, SL2 = t14 - .55, SLD = 1.3;
  const front = (C, t, t0) => lerp(Math.min(C.dA, C.dB) - 3.4, Math.max(C.dA, C.dB) + 3.2, ease(ramp(t, t0, t0 + SLD)));
  SFX.push({ t: SL1, kind: 'slip', dur: SLD, gain: .6 }, { t: SL2, kind: 'slip', dur: SLD, gain: .6 });

  // ── cameras: inside the booth over the clerk's side; a slide between windows; a pull back to both windows ──
  const L = ledgeY;
  const A0 = { p: [-2.6, L + 7.2, -25], l: [-1.0, L + 4.6, 6], fov: 34 };          // wide, the hall through the grille
  const A1 = { p: [-3.4, L + 6.4, -21.5], l: [-2.6, L + 4.2, 4], fov: 33 };         // settle on the drawer and the man
  const A2 = { p: [2.2, L + 6.0, -25], l: [-4.6, L + 3.5, 0], fov: 33 };          // the glasses at right, the man at left
  const A3 = { p: [2.0, L + 5.8, -23.6], l: [-4.8, L + 3.5, 0], fov: 32 };
  const B0 = { p: [X2 - 2.2, L + 6.0, -25], l: [X2 + 4.6, L + 4.3, 0], fov: 33 };   // mirrored at her window
  const B1 = { p: [X2 - 2.0, L + 5.8, -23.6], l: [X2 + 4.8, L + 4.3, 0], fov: 32 };
  const CW = { p: [8.0, L + 12.5, -52], l: [8.0, L + 3.6, 4], fov: 34 };
  const CW2 = { p: [8.0, L + 12.2, -50.4], l: [8.0, L + 3.6, 4], fov: 34 };
  const segs = [
    [170.0, camPath([{ t: 170.0, ...A0 }, { t: tSingle + 1.2, ...A1 }])],
    [tSingle + 1.2, camPath([{ t: tSingle + 1.2, ...A1 }, { t: tClock + 1.3, ...A2 }])],
    [tClock + 1.3, camPath([{ t: tClock + 1.3, ...A2 }, { t: tE2 + .15, ...A3 }])],
    [tE2 + .15, camPath([{ t: tE2 + .15, ...A3 }, { t: tWoman + .95, ...B0 }])],
    [tWoman + .95, camPath([{ t: tWoman + .95, ...B0 }, { t: tE3 + .4, ...B1 }])],
    [tE3 + .4, camPath([{ t: tE3 + .4, ...B1 }, { t: tRoof + .4, ...CW }])],
    [tRoof + .4, camPath([{ t: tRoof + .4, ...CW }, { t: INS, ...CW2 }], { in: false })],
  ];
  const pcam = t => { let i = 0; while (i < segs.length - 1 && t >= segs[i + 1][0]) i++; const c = segs[i][1](t); c.p.add(breathe(t, .03, 5)); return c; };
  // overhead insert of her envelope on the drawer (hall side), pushing in slowly; the kitchen opens on the same framing
  const INSC = (t) => { const k2 = ease(ramp(t, INS, CUTK)); return { p: V(X2 - .1, L + 7.6 - .9 * k2, DR1 + .1 - 1.4), l: V(X2 - .1, L + .7, DR1 + .1), fov: 30, roll: 0 }; };

  const rMan = man.rotation.x, rWo = woman.rotation.x;
  const shotP = {
    id: 'payroll', t0: 0, t1: CUTK, world: wp,
    frame(t) {
      const ins = t >= INS;
      const cam = ins ? INSC(t) : pcam(t);
      T1d.position.z = drawer(t, tD1); T2d.position.z = drawer(t, tD2); placeEnv(env1, T1d, 0); placeEnv(env2, T2d, X2);
      // sand runs in every glass (height encodes years; the flow is only the clock running)
      for (const [C, s] of [[C1, .46], [C2, .52]]) { const lv = s + (t - 170) * .002; C.a70.userData.setLevel(lv, t); C.a25g.userData.setLevel(lv, t); C.b25.userData.setLevel(lv - .05, t); }
      // the time fronts
      for (const [C, t0] of [[C1, SL1], [C2, SL2]]) { const d = front(C, t, t0); const kk = Math.sin(Math.PI * ramp(t, t0, t0 + SLD)) * 1.1; C.sl.set(t < t0 ? -1e4 : d, kk); if (t >= t0 + SLD) C.sl.set(1e4, 0); }
      // the workers: breathing, a small lean toward the window as the drawer reaches them, then upright
      const lean = (t0) => .025 * sm(t, t0 + .5, t0 + 1.3) - .02 * sm(t, t0 + 3.5, t0 + 5);
      man.rotation.x = rMan - lean(tD1); woman.rotation.x = rWo - lean(tD2);
      man.scale.y = 1 + .004 * Math.sin(t * 1.5); woman.scale.y = 1 + .004 * Math.sin(t * 1.4 + 1);
      const d = (x, y, z) => cam.p.distanceTo(V(x, y, z));
      let focus, ap = .0004;
      if (ins) { focus = d(X2, L + .7, DR1); ap = .0006; }
      else if (t < tClock - .2) focus = lerp(d(-1, L + 4, 6), d(0, L + .7, 1.2), ease(ramp(t, tSingle, tSingle + 1)));
      else if (t < tE2 + .15) focus = lerp(d(0, L + .7, 1.2), d(C1.B[0], L + 2.4, C1.B[1]), ease(ramp(t, tClock - .2, tClock + .9)));
      else if (t < tE3 + .4) focus = d(C2.B[0], L + 2.6, C2.B[1]);
      else focus = lerp(d(C2.B[0], L + 2.6, C2.B[1]), d(8, L + 3, -2), ease(ramp(t, tE3 + .4, tRoof)));
      const moving = (t > tD1 - .1 && t < tD1 + 1.5) || (t > tD2 - .1 && t < tD2 + 1.5) || (t > SL1 && t < SL1 + SLD + .1) || (t > SL2 && t < SL2 + SLD + .1) || Math.abs(t - INS) < .05;
      return { cam, dof: { focus, aperture: ap }, shadow: moving || t < 170.05 };
    },
    ov(t) {
      let h = '';
      const ins = t >= INS;
      const a = vis(t, 170.3, CUTK - .4) * (ins ? .0 : 1);
      h += badges(['MD', 'IL'], vis(t, 170.3, INS - .3)) + credit('Census Bureau: CPS ASEC Table P-38 · model as in the opening', vis(t, 170.3, INS - .3));
      // figure card: the same block for both workers, each line revealed on its words; the card grows with its lines (no empty box while waiting for a number)
      const man1 = t < tE2 + .5;
      const tw = man1 ? [tMed, t52, t11, tHalf + .2] : [tFT, t88, t14, t2025 + .2];
      const vals = man1 ? ['5.2', '11.5', 'men'] : ['8.8', '13.7', 'women'];
      const cardA = man1 ? vis(t, tMed - .1, tE2 + .35) : vis(t, tFT - .1, tE3 + 1.2);
      if (cardA > .001 && a > .001) {
        const lA = vis(t, tw[0] - .1), aA = vis(t, tw[1] - .05), bA = vis(t, tw[2] - .05), qA = vis(t, tw[3]);
        const col = (n, y, o) => `<span style="display:inline-flex;flex-direction:column;align-items:center;opacity:${o};transform:translateY(${12 * (1 - o)}px)">${n}<span style="font:600 34px/1 Inter;color:#d9c9a8;letter-spacing:.04em;margin-top:6px">${y}</span></span>`;
        h += `<div style="position:absolute;right:96px;top:150px;width:720px;box-sizing:border-box;opacity:${cardA * a};background:rgba(24,20,18,.84);backdrop-filter:blur(10px);border-radius:16px;padding:20px 30px 24px">
          <div style="opacity:${lA}"><div class="lbl" style="position:static;color:#f6efe2;font:800 40px Inter">${vals[2][0].toUpperCase() + vals[2].slice(1)}</div><div class="lbl" style="position:static;color:#e6dccb;font-size:32px;margin-top:4px">median full-time, year-round pay</div></div>
          <div class="fig" style="position:static;font-size:104px;color:#f6e7c8;display:flex;align-items:flex-start;gap:22px;margin-top:${14 * aA}px;height:${150 * aA}px;overflow:hidden">${col(vals[0], '1970', aA)}
            <span style="font-family:Inter;font-weight:700;font-size:66px;margin-top:20px;opacity:${bA}">→</span>${col(vals[1], '2025', bA)}<span style="font-size:56px;font-weight:600;margin-top:38px;opacity:${aA}">years</span></div>
          <div class="lbl" style="position:static;color:#f2c66d;font-size:34px;margin-top:${8 * qA}px;max-height:${50 * qA}px;overflow:hidden;opacity:${qA}">one earner · not household income</div></div>`;
      }
      // the wide: both 2025 glasses labelled, so "two clocks, one paycheck each" reads before the cut
      const wA = vis(t, tE3 + 1.3, INS - .25);
      if (wA > .001) { const tag = (C, txt) => { const q = proj(wp, [C.B[0], C.top25 + .6, C.B[1]]);
          return `<div class="lbl" style="left:${q.x}px;top:${q.y - 20}px;transform:translate(-50%,-100%);opacity:${wA};font:700 34px Inter;color:#f6efe2;background:rgba(24,20,18,.66);padding:8px 16px;border-radius:8px;white-space:nowrap">${txt}</div>`; };
        h += tag(C1, 'one paycheck · 11.5 yrs') + tag(C2, 'one paycheck · 13.7 yrs'); }
      return h;
    },
  };

  // ───────────────────────────── world 2: the 2025 kitchen, "It has two." ─────────────────────────────
  const wk = await world({ fov: 34, exposure: .9, envIntensity: .34 });
  const S2 = { scene: wk.scene, camera: wk.camera, renderer: wk.renderer };
  const k8 = buildK08(S2);
  liveSand(k8.glass, { seed: 3 });
  postChain(wk, { ao: 1, aoRadius: .5, dof: { focus: 13.6, aperture: .0007, maxblur: .006 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });
  const s2p = k8.s2.position.clone(), s2r = k8.s2.rotation.clone();
  // the second statement: dropped from just above the frame, it falls slowly (paper: drag, not gravity), sways once
  // and settles flat on the mat on "two."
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
    frame(t) {
      const cam = t < tTwo - 1.25 ? camK(t) : camK2(t);
      k8.glass.userData.setLevel(.42 + (t - CUTK) * .002, t);
      const p = paperAt(t); k8.s2.visible = p.on;
      k8.s2.position.set(s2p.x + p.x, s2p.y + p.y, s2p.z); k8.s2.rotation.set(s2r.x + p.rx, s2r.y, s2r.z + p.rz);
      const d = (x, y, z) => cam.p.distanceTo(V(x, y, z));
      return { cam, dof: { focus: lerp(d(-2.1, 0, .2), d(0, 0, 0), ease(ramp(t, CUTK + .3, tTwo - 1.2))), aperture: .0007 }, shadow: (t > LANDK - FALLK - .05 && t < LANDK + .1) || t < CUTK + .05 };
    },
    ov(t) {
      // "It has two.": illustration badge only; the narration carries the line, no extra text
      return badges(['IL'], vis(t, CUTK + .2));
    },
  };
  window.SFX = SFX;
  return { shots: [shotP, shotK] };
}
