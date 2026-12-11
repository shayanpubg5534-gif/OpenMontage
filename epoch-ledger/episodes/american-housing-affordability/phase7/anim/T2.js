// T2 · The two walls: c2_09.1 to c2_09.3 (s10a, s10b) on the real Revision 5.1 narration.
// One world (K09/K10 set). A crane rises over the low gate wall (getting in) to find the tall porch wall (staying in)
// behind it. On "higher payment wall" and "lower entry wall" a chalk mark is drawn on each wall's story pole at its
// 1981 height. On "By 2025" the camera is locked and the day runs as a time-lapse: the mason takes courses off the porch
// wall and lays courses on the gate wall, the sun crosses, the 1981 couple are gone and a 2025 couple waits outside the
// gate. The 1981 marks never move; 2025 marks are drawn at the new heights. Concept, not to scale: each wall is
// compared only with itself.
import { THREE, world, postChain, camPath, ease, sm, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, K, breathe, out3 } from './rt.js';
import { buildW10 } from './w10.js';

const SFX = [];
const Wd = (k, w, n = 0) => wfind(k, w, n);

export default async function () {
  const w = await world({ fov: 32, exposure: .95, envIntensity: .4 });
  const S = { scene: w.scene, camera: w.camera, renderer: w.renderer };
  const B = await buildW10(S, { people: true, pw: 16 });
  postChain(w, { ao: .9, aoRadius: 2.2, aoScale: 1, dof: { focus: 60, aperture: .00012, maxblur: .004 }, vignette: .26, split: ['#4a5e78', '#ffe0b0', .05] });
  const { crew } = B;

  // ── timing ──
  const tGet = Wd('c2_09.1', 'money'), tStay = Wd('c2_09.1', 'payment'), tE1 = K('c2_09.1').e;
  const tComp = K('c2_09.2').s, t1981 = Wd('c2_09.2', '1981'), tHigher = Wd('c2_09.2', 'higher'), tLower = Wd('c2_09.2', 'lower'), tE2 = K('c2_09.2').e;
  const tBy = K('c2_09.3').s, tRev = Wd('c2_09.3', 'reversed'), tE3 = K('c2_09.3').e;
  // wall heights in courses (concept, not to scale): porch 15 → 9 stone courses, gate 9 → 21 brick courses
  const P81 = 15, P25 = 9, G81 = 9, G25 = 21;
  const TL0 = tBy + .12, TL1 = tRev - .35;   // the time-lapse completes as "reversed" is said (the film cuts to the series caution ~1.4 s later)                     // the time-lapse runs from "By" to "reversed"
  // the mason's order of work: one porch course off for every two gate courses on (18 steps)
  const steps = []; { let p = 0, g = 0; while (p < P81 - P25 || g < G25 - G81) { if (p < P81 - P25 && (g >= 2 * (p + 1) || g >= G25 - G81)) steps.push('p'), p++; else steps.push('g'), g++; } }
  const NS = steps.length, stepAt = t => Math.floor(clamp((t - TL0) / (TL1 - TL0)) * NS + 1e-6);
  const state = t => { const n = t < TL0 ? 0 : Math.min(NS, stepAt(t)); let p = 0, g = 0; for (let i = 0; i < n; i++) steps[i] === 'p' ? p++ : g++; return { n, p: P81 - p, g: G81 + g }; };
  const tMk81P = tHigher + .05, tMk81G = tLower + .05, tMk25 = TL1 + .12;
  SFX.push({ t: 349.9, kind: 'room', world: 'street_day', until: 1e9 }, { t: tMk81P, kind: 'chalk', dur: .5 }, { t: tMk81G, kind: 'chalk', dur: .5 },
    { t: TL0, kind: 'timelapse', dur: TL1 - TL0 }, { t: tMk25, kind: 'chalk', dur: .5, gain: .8 }, { t: tMk25 + .25, kind: 'chalk', dur: .5, gain: .8 });
  for (let i = 0; i < NS; i++) SFX.push({ t: TL0 + (i + .5) * (TL1 - TL0) / NS, kind: 'brick', gain: .25 });

  const mk = { p81: B.mark(B.poleP, B.porch.top(P81), '#f6f4ee'), g81: B.mark(B.poleG, B.gateW.top(G81), '#f6f4ee'),
    p25: B.mark(B.poleP, B.porch.top(P25), '#f2c94c'), g25: B.mark(B.poleG, B.gateW.top(G25), '#f2c94c') };

  // ── camera: crane up over the gate wall, a slow push, a boom up to the locked time-lapse frame ──
  const C0 = { p: [-20, 3.2, 62], l: [-10, 6.2, 27], fov: 32 }, C1 = { p: [-27, 9.5, 59], l: [-7, 5.6, 20], fov: 32 }, C2 = { p: [-40, 16, 66], l: [-2, 7, 15], fov: 32 };
  const C3 = { p: [-31, 14.5, 57], l: [-1, 7, 15], fov: 32 }, LOCK = { p: [-12, 33, 84], l: [3, 6.8, 16], fov: 32 };
  const cams = [[349.8, camPath([{ t: 349.8, ...C0 }, { t: tGet - .1, ...C1 }, { t: tE1 + .1, ...C2 }])],
    [tE1 + .1, camPath([{ t: tE1 + .1, ...C2 }, { t: t1981 + 1.6, ...C3 }])],
    [t1981 + 1.6, camPath([{ t: t1981 + 1.6, ...C3 }, { t: TL0 - .2, ...LOCK }])],
    [TL0 - .2, camPath([{ t: TL0 - .2, ...LOCK }])]];
  const cam = t => { let i = 0; while (i < cams.length - 1 && t >= cams[i + 1][0]) i++; const c = cams[i][1](t); if (t < TL0 - .3) c.p.add(breathe(t, .05, 3)); return c; };

  // the sun: a clear late morning; during the time-lapse it crosses the sky (azimuth sweep), shadows follow
  const sun = B.sun, sOff = sun.position.clone().sub(sun.target.position), sI = sun.intensity;
  const a = { a: crew.a.position.clone(), b: crew.b.position.clone(), m: crew.m.position.clone() };
  const shot = {
    id: 'walls', t0: 0, t1: 1e9, world: w,
    frame(t) {
      const c = cam(t), st = state(t);
      B.porch.set(st.p); B.gateW.set(st.g); B.setGate(B.gateW.top(st.g));
      const u = ramp(t, TL0, TL1), inTL = t >= TL0 && t < TL1;
      const ang = inTL ? lerp(-.75, .75, u) : (t >= TL1 ? 0 : 0);
      const o = sOff.clone().applyAxisAngle(V(0, 1, 0), ang); o.y = sOff.y * (1 - .25 * Math.sin(Math.PI * u) * (inTL ? 1 : 0)); sun.position.copy(sun.target.position).add(o);
      sun.intensity = sI * (inTL ? (.85 + .15 * Math.cos(Math.PI * 2 * u)) : 1);
      // people: the 1981 couple stand on the path (past the low gate, stopped at the porch wall); in the time-lapse
      // they are gone; the 2025 couple wait on the sidewalk outside the raised gate wall
      const c81 = t < TL0 + .25, c25 = t >= TL1 - .35;
      crew.a.visible = crew.b.visible = c81 || c25;
      if (c81) { crew.a.position.copy(a.a); crew.b.position.copy(a.b); } else { crew.a.position.set(-5.6, 0, 32.2); crew.b.position.set(.4, 0, 31.9); }
      // the mason: by his pallet, then in the time-lapse he is at whichever wall the current course is on
      crew.m.visible = true; crew.m2.visible = false; crew.m.position.copy(a.m);
      if (inTL) { const i = Math.min(NS - 1, stepAt(t)), onP = steps[i] === 'p', x = [8, 12, 4, 14, 10, 6][i % 6];
        const M = i % 2 ? crew.m2 : crew.m; crew.m.visible = false; M.visible = true; M.position.set(onP ? x : x + 8, 0, onP ? 12.6 : 24.2); }
      // chalk marks on the story poles (a stroke across the pole, drawn left to right)
      mk.p81.scale.x = out3(ramp(t, tMk81P, tMk81P + .35)); mk.g81.scale.x = out3(ramp(t, tMk81G, tMk81G + .35));
      mk.p25.scale.x = out3(ramp(t, tMk25, tMk25 + .35)); mk.g25.scale.x = out3(ramp(t, tMk25 + .25, tMk25 + .6));
      const d = (x, y, z) => c.p.distanceTo(V(x, y, z));
      const focus = t < tGet ? d(-13, 3, 27) : lerp(d(-13, 3, 27), d(2, 6, 17), ease(ramp(t, tGet, tE1)));
      return { cam: c, dof: { focus, aperture: t < tE1 ? .00025 : .00012 }, shadow: t < 349.85 || inTL || Math.abs(t - TL1) < .05 || Math.abs(t - (TL0 + .25)) < .05 || (t > TL1 - .4 && t < TL1 - .3) };
    },
    ov(t) {
      let h = badges(['C'], vis(t, 350.1));
      // the two walls named on their words (the plaques say the same; these are sized for a phone)
      const tg = (p, a2, txt, al = '-50%') => a2 > .001 ? `<div class="lbl" style="left:${p.x}px;top:${p.y}px;transform:translate(${al},-100%);opacity:${a2};font:700 38px/1.15 Inter;color:#1f2a33;background:rgba(250,246,238,.92);padding:10px 18px;border-radius:10px;white-space:nowrap;box-shadow:0 4px 16px rgba(0,0,0,.15)">${txt}</div>` : '';
      h += tg(proj(w, [-17.5, B.gateW.top(G81) + 1.2, 28]), vis(t, tGet - .15, tComp + .4), 'getting in · <span style="color:#a0604a">the down payment</span>');
      h += tg(proj(w, [3, B.porch.top(P81) + 1.0, 9]), vis(t, tStay - .15, tComp + .4), 'staying in · <span style="color:#6b6f72">the monthly payment</span>');
      // the honesty note, under the badge, for the whole comparison
      const nA = vis(t, tComp - .1);
      if (nA > .001) h += `<div class="lbl" style="left:72px;top:118px;opacity:${nA};font:600 32px/1.25 Inter;color:#26303c;background:rgba(250,246,238,.9);padding:8px 16px;border-radius:8px">each wall compared only with itself<br><span style="color:#5f6b7a">heights not comparable between walls</span></div>`;
      // year chip: 1981, then 1981 → 2025 filling through the time-lapse, then 2025
      const yA = vis(t, t1981 - .1);
      if (yA > .001) { const u = ramp(t, TL0, TL1), wE = ease(ramp(t, TL0 - .1, TL0 + .45));   // the card opens to make room for "→ 2025" only when the time-lapse starts
        h += `<div class="card" style="left:72px;top:236px;width:${(170 + 250 * wE).toFixed(1)}px;overflow:hidden;padding:16px 24px 18px;opacity:${yA};background:rgba(250,246,238,.9)">
          <div style="width:420px;display:flex;align-items:baseline;justify-content:space-between;font:800 60px/1 Fraunces;color:#2b1e12"><span style="color:${u >= 1 ? '#9a9286' : '#2b1e12'}">1981</span>
          <span style="font:700 40px Inter;color:#9a9286;opacity:${t >= TL0 ? 1 : 0}">→</span><span style="color:#a8741a;opacity:${t >= TL0 ? .25 + .75 * (u >= 1) : 0}">2025</span></div>
          <div style="width:420px;height:8px;background:rgba(60,45,30,.12);border-radius:4px;margin-top:12px;opacity:${t >= TL0 ? 1 : 0}"><div style="height:8px;width:${100 * u}%;background:#a8741a;border-radius:4px"></div></div></div>`; }
      // the marks named beside the poles
      const ml = (pole, y, txt, col, a2) => { if (a2 <= .001) return ''; const q = proj(w, [pole.position.x + .6, y, pole.position.z]);
        return `<div class="lbl" style="left:${q.x + 14}px;top:${q.y}px;transform:translateY(-50%);opacity:${a2};font:800 34px Inter;color:${col};background:rgba(30,34,40,.72);padding:4px 12px;border-radius:6px">${txt}</div>`; };
      h += ml(B.poleP, B.porch.top(P81), '1981', '#f6f4ee', vis(t, tMk81P + .2)) + ml(B.poleG, B.gateW.top(G81), '1981', '#f6f4ee', vis(t, tMk81G + .2));
      h += ml(B.poleP, B.porch.top(P25), '2025', '#f2c94c', vis(t, tMk25 + .1)) + ml(B.poleG, B.gateW.top(G25), '2025', '#f2c94c', vis(t, tMk25 + .35));
      return h;
    },
  };
  window.SFX = SFX;
  return { shots: [shot] };
}
