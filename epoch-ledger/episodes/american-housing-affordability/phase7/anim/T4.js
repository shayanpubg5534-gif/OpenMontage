// T4 · Construction: c5_02.1 to c5_02.4 (s15b, K13 to K15) on the real Revision 5.1 narration.
// One lot, one locked tripod, twenty years. 2005: hard noon, a framing crew tilts the front wall up on "builders" and
// the figures are chalked on the lot's board. "By 2011": time runs. The crew is gone, the frame comes apart stud by
// stud, the deck is lifted, the dumpster empties and rusts, weeds take the slab, the light goes to overcast. "In 2025":
// time runs again. The weeds are cut, the deck is relaid, the walls go back up and are wrapped, trusses are set and one
// carpenter is on site under a clear morning sun. The board is wiped and rechalked at each year; the 2025 gap to the
// 2005 peak is underlined on "peak". Figures: Census Bureau, New Residential Construction (single-family starts).
import { THREE, world, postChain, camPath, ease, out3, sm, ramp, clamp, lerp, V, vis, badges, credit, wfind, K, settle } from './rt.js';
import { buildW15 } from './w15.js';

const SFX = [];
const Wd = (k, w, n = 0) => wfind(k, w, n);
const C = c => new THREE.Color(c);
const hex = (a, b, k) => '#' + C(a).lerp(C(b), k).getHexString();

export default async function () {
  const w = await world({ fov: 30, exposure: 1.0, envIntensity: .35 });
  w.camera.far = 3000; w.camera.near = .5;
  const B = await buildW15({ scene: w.scene, camera: w.camera, renderer: w.renderer });
  postChain(w, { ao: .9, aoRadius: 3, vignette: .26, bloom: .05, threshold: 1.0 });

  // ── timing ──
  const t0 = 657.5, t05 = Wd('c5_02.2', '2005'), tBuild = Wd('c5_02.2', 'builders'), t17 = Wd('c5_02.2', '1.7'), tSF = Wd('c5_02.2', 'single-family');
  const tBy = K('c5_02.3').s, tAfter = Wd('c5_02.3', 'after'), tThree = Wd('c5_02.3', 'three-quarters'), t430 = Wd('c5_02.3', '430,000');
  const tIn = K('c5_02.4').s, t940 = Wd('c5_02.4', '940,000'), t45 = Wd('c5_02.4', '45%'), tPeak = Wd('c5_02.4', 'peak');
  const TL1a = tBy + .05, TL1b = tAfter + 1.15, TL2a = tIn + .05, TL2b = t940 - .15;
  const TILT0 = tBuild - .15, TILT1 = tBuild + 1.45;
  const u1 = t => ramp(t, TL1a, TL1b), u2 = t => ramp(t, TL2a, TL2b);

  // the three years' light and colour (from the approved K13 to K15 frames)
  const P = {
    y05: { dir: [-.15, -1, -.35], col: '#fff6e6', I: 4.2, hs: '#bcd6f2', hg: '#8a7a60', hI: .9, fog: '#c9dbea', sky: ['#4f86c6', '#9fc3e6', '#dfeaf2'], lawn: [1, 1, 1], leaf: '#3f6131', k: .8 },
    y11: { dir: [.3, -1, -.2], col: '#d9dde0', I: .55, hs: '#c9ced3', hg: '#6c6a5e', hI: 2.0, fog: '#b6babc', sky: ['#8d949b', '#a9aeb2', '#c4c6c6'], lawn: [1.12, .92, 1.25], leaf: '#4c5a36', k: .9 },
    y25: { dir: [1, -.42, -.35], col: '#ffd9ab', I: 3.6, hs: '#cfe0f0', hg: '#8f7f66', hI: .75, fog: '#e0dccf', sky: ['#7fa6cf', '#c7d6df', '#f1dcc0'], lawn: [1.08, 1.06, 1.1], leaf: '#3f6131', k: 1.15 } };
  const mix = (a, b, k) => ({ dir: a.dir.map((v, i) => lerp(v, b.dir[i], k)), col: hex(a.col, b.col, k), I: lerp(a.I, b.I, k), hs: hex(a.hs, b.hs, k), hg: hex(a.hg, b.hg, k), hI: lerp(a.hI, b.hI, k),
    fog: hex(a.fog, b.fog, k), sky: a.sky.map((c, i) => hex(c, b.sky[i], k)), lawn: a.lawn.map((v, i) => lerp(v, b.lawn[i], k)), leaf: hex(a.leaf, b.leaf, k), k: lerp(a.k, b.k, k) });
  let skyKey = '';
  const light = t => { const a = ease(u1(t)), b = ease(u2(t)); const L = b > 0 ? mix(P.y11, P.y25, b) : mix(P.y05, P.y11, a);
    // the time-lapse: the sun wheels round once per year and dims at each 'night'
    const inTL1 = t > TL1a && t < TL1b, inTL2 = t > TL2a && t < TL2b, cyc = inTL1 ? 6 * u1(t) : inTL2 ? 10 * u2(t) : 0;
    const d = V(...L.dir).normalize(); let night = 1;
    if (inTL1 || inTL2) { d.applyAxisAngle(V(0, 1, 0), cyc * Math.PI * 2); night = .35 + .65 * Math.abs(Math.cos(cyc * Math.PI)); }
    B.sun.position.copy(B.sun.target.position).sub(d.multiplyScalar(220)); B.sun.color.set(L.col); B.sun.intensity = L.I * night;
    B.hemi.color.set(L.hs); B.hemi.groundColor.set(L.hg); B.hemi.intensity = L.hI * (.7 + .3 * night);
    B.scene.fog.color.set(L.fog); B.lawnM.color.setRGB(...L.lawn); B.leafM.color.set(L.leaf); B.crown.scale.setScalar(L.k);
    const sk = L.sky.join() + (night * 20 | 0); if (sk !== skyKey) { skyKey = sk; const dim = c => hex(c, '#3a4150', (1 - night) * .55); B.setSky([[0, dim(L.sky[0])], [.6, dim(L.sky[1])], [1, dim(L.sky[2])]]); }
    return inTL1 || inTL2; };

  // ── the board: chalked on the words, wiped at the start of each time-lapse ──
  const L05 = [{ t: '2005', s: 170, w: 800 }, { t: '1.72 million', s: 150, w: 700 }, { t: 'the comparison year', s: 84, w: 600, c: '#d9dccf' }];
  const L11 = [{ t: '2011', s: 170, w: 800 }, { t: '431,000', s: 150, w: 700 }, { t: '−75% vs 2005', s: 96, w: 700, c: '#f0c9a0' }];
  const L25 = [{ t: '2025', s: 170, w: 800 }, { t: '940,000', s: 150, w: 700 }, { t: '−45% vs 2005 · not a target', s: 84, w: 700, c: '#f0c9a0' }];
  const W05 = [t05 + .05, t17 + .05, tSF + .2], W11 = [TL1b - .25, t430 + .05, tThree + .05], W25 = [TL2b - .1, t940 + .1, t45 + .05];
  const wr = (lines, at, t) => lines.map((L, i) => ({ ...L, p: +clamp((t - at[i]) / (.25 + L.t.length * .045)).toFixed(2) }));
  const boardState = t => {
    if (t < TL1a) return { lines: wr(L05, W05, t) };
    if (t < TL2a) return { old: L05, erase: +ramp(t, TL1a, TL1a + .7).toFixed(2), lines: wr(L11, W11, t) };
    return { old: L11, erase: +ramp(t, TL2a, TL2a + .7).toFixed(2), lines: wr(L25, W25, t), under: +ease(ramp(t, tPeak - .45, tPeak + .3)).toFixed(2) };
  };

  SFX.push({ t: t0, kind: 'room', world: 'site_day', until: TL1a }, { t: TILT0 + .2, kind: 'creak', dur: 1.3 }, { t: TILT1 - .05, kind: 'thud', gain: .7 },
    { t: TL1a, kind: 'timelapse', dur: TL1b - TL1a }, { t: TL1a, kind: 'erase', dur: .7 }, { t: TL1b, kind: 'room', world: 'wind_overcast', until: TL2a },
    { t: TL2a, kind: 'timelapse', dur: TL2b - TL2a }, { t: TL2a, kind: 'erase', dur: .7 }, { t: TL2b, kind: 'room', world: 'site_morning', until: 1e9 },
    { t: tPeak - .45, kind: 'chalk', dur: .7, gain: .7 });
  for (const [L, at] of [[L05, W05], [L11, W11], [L25, W25]]) L.forEach((l, i) => SFX.push({ t: at[i], kind: 'chalk', dur: .25 + l.t.length * .045, gain: .6 }));

  const [cA, cB, cC, cD] = B.crew;
  // two of the 2005 crew hold the ends of the front wall (clear of its swing); the others work on
  cA.position.set(-27.6, 4, 27.5); cB.position.set(35.6, 4, 27.2);
  const base = new Map(); for (const p of [cA, cB, cC, cD, B.carp]) base.set(p, p.scale.clone());
  const breath = (p, t, s) => { const b = base.get(p); p.scale.set(b.x, b.y * (1 + .006 * Math.sin(t * 1.9 + s)), b.z); };
  const carpAt = [[12, 4, 18], [-22, 4, -8], [30, 4, 8], [-6, 4, 22], [-4, 0, 44]];
  const crownRot = B.crown.rotation.clone();

  // the locked tripod; before the first figure the camera settles into it ("Start with the bust. In 2005,")
  const LOCK = { p: [30, 30, 178], l: [-25, 15, 14], fov: 30 };
  const cam = camPath([{ t: t0, p: [48, 42, 226], l: [-25, 15, 14], fov: 30 }, { t: TILT0 - .25, ...LOCK }]);
  // motivated detail: the chalkboard in a medium shot with that year's lot behind it, a slow push while the year's
  // figures are chalked (QC: the locked wide held still for 4 to 5 s at each year while the narration read the numbers)
  const BP = [[-30, 27, 140], [-28.5, 26.4, 133]], BL = [[-14, 20, 60], [-14, 20.2, 60]];
  const DBG = new URLSearchParams(location.search).get('camdbg');
  const boardCam = (a, b) => camPath([{ t: a, p: BP[0], l: BL[0], fov: 30 }, { t: b, p: BP[1], l: BL[1], fov: 30 }]);
  const CUTS = [['lot_settle', t0, TILT1 + .1, cam], ['board_2005', TILT1 + .1, TL1a - .1, boardCam(TILT1 + .1, TL1a - .1)],
    ['lot_2011', TL1a - .1, tThree - .2, cam], ['board_2011', tThree - .2, TL2a - .1, boardCam(tThree - .2, TL2a - .1)],
    ['lot_2025', TL2a - .1, t45 - .5, cam], ['board_2025', t45 - .5, Wd('c5_02.4', 'below') - .05, boardCam(t45 - .5, Wd('c5_02.4', 'below') - .05)],
    ['lot_end', Wd('c5_02.4', 'below') - .05, 1e9, cam]];
  const content = {
    frame(t) {
      const inTL = light(t), a = u1(t), b = u2(t), y11 = t >= TL1a, y25 = t >= TL2a;
      // 2005: the front wall tilts up from the deck and settles; two crew lean into it
      const k = out3(ramp(t, TILT0, TILT1)); B.piv.rotation.x = -.95 * (1 - k) + .012 * Math.sin((t - TILT1) * 9) * Math.exp(-Math.max(0, t - TILT1) * 5) * (t > TILT1);
      const lean = .05 * Math.sin(Math.PI * ramp(t, TILT0, TILT1 + .2)); cA.rotation.z = -lean; cB.rotation.z = lean;
      const crewOn = !y11 || a < .04; for (const p of B.crew) p.visible = crewOn; [cA, cB, cC, cD].forEach((p, i) => breath(p, t, i));
      B.vis(B.truck05, !y11 || a < .12); B.brace.visible = !y11 || a < .3;
      // 2005 → 2011: the frame comes apart, the deck is lifted, weeds take the slab
      if (!y25) {
        B.front05.userData.set(1 - ramp(a, .1, .38)); B.left.userData.set(1 - ramp(a, .18, .46)); B.back.userData.set(1 - ramp(a, .26, .55));
        B.stack05.forEach((s, i) => s.visible = a < .1 + (5 - i) * .06); B.horses.visible = a < .34; B.vis(B.gang05, a < .3); B.lad05.visible = a < .38; B.hose.visible = a < .24;
        B.setDeck(1 - ramp(a, .45, .7)); B.rebar.visible = a > .62;
        B.dump.userData.fill.visible = a < .5; B.dump.userData.m.color.set(hex('#2f6a8a', '#6b6255', ramp(a, .45, 1))); B.vis(B.dump, true);
        B.tufts.forEach(g => { const s = ease(ramp(a, .55 + .3 * g.userData.d, .75 + .25 * g.userData.d)); g.scale.set(Math.max(.001, s), Math.max(.001, s), Math.max(.001, s)); g.visible = s > .002; });
        B.puddle.material.opacity = ramp(a, .7, .9) * .95; B.silt.visible = a > .66; B.tarp.visible = a > .8;
        for (const o of [B.right, B.front25]) o.userData.set(0); for (const o of [B.wrapB, B.wrapL, B.wrapF, ...B.trusses, ...B.stack25]) o.visible = false;
        B.vis(B.truck25, false); B.vis(B.gang25, false); B.lad25.visible = false; B.carp.visible = false;
      } else {
        // 2011 → 2025: the weeds are cut, the deck is relaid, the walls go back up and are wrapped, trusses are set
        B.tufts.forEach(g => { const s = 1 - ease(ramp(b, .04 + .26 * g.userData.d, .12 + .26 * g.userData.d)); g.scale.set(Math.max(.001, s), Math.max(.001, s), Math.max(.001, s)); g.visible = s > .002; });
        B.tarp.visible = b < .1; B.silt.visible = b < .15; B.puddle.material.opacity = (1 - ramp(b, .05, .25)) * .95; B.vis(B.dump, b < .2); B.dump.userData.fill.visible = false;
        B.setDeck(ramp(b, .2, .42)); B.rebar.visible = b < .26;
        B.back.userData.set(ramp(b, .36, .6)); B.left.userData.set(ramp(b, .42, .66)); B.right.userData.set(ramp(b, .5, .74)); B.front25.userData.set(ramp(b, .56, .8));
        B.front05.userData.set(0);
        B.wrapB.scale.x = Math.max(.001, ease(ramp(b, .64, .8))); B.wrapL.scale.x = Math.max(.001, ease(ramp(b, .7, .85))); B.wrapF.scale.x = Math.max(.001, ease(ramp(b, .78, .9)));
        B.wrapB.visible = b > .64; B.wrapL.visible = b > .7; B.wrapF.visible = b > .78;
        B.trusses.forEach((tr, i) => tr.visible = b > .8 + i * .03); B.stack25.forEach(s => s.visible = b > .3);
        B.vis(B.truck25, b > .25); B.vis(B.gang25, b > .3); B.lad25.visible = b > .6;
        // the carpenter, in time-lapse jumps around the site, then on the walk at the front of the lot
        const ci = b < .4 ? -1 : Math.min(carpAt.length - 1, Math.floor(ramp(b, .4, .97) * carpAt.length)); B.carp.visible = ci >= 0;
        if (ci >= 0) B.carp.position.set(...carpAt[ci]); breath(B.carp, t, 7);
        B.stack05.forEach(s => s.visible = false); B.horses.visible = false; B.vis(B.gang05, false); B.lad05.visible = false; B.hose.visible = false;
      }
      // the wind: weeds and the silt fence move in 2011, the crown sways a little in every year
      if (y11 && !y25 || b < .3) { const wnd = y25 ? 1 - ramp(b, 0, .3) : 1; for (const g of B.tufts) if (g.visible) g.rotation.z = Math.sin(t * 2.3 + g.userData.ph) * .09 * wnd; B.sagFence(t * wnd); }
      B.crown.rotation.z = crownRot.z + Math.sin(t * .9) * .012; B.crown.rotation.x = crownRot.x + Math.sin(t * .7 + 1) * .01;
      B.board.userData.draw(boardState(t));
      const still = (t < TILT0 - .05) || (t > TILT1 + .6 && t < TL1a - .02) || (t > TL2b + .05);
      return { dof: null, shadow: !still || t < t0 + .05 };
    },
    ov(t) {
      // one introduction at a time before the narration starts: badges, then the header, then the source line
      let h = badges(['M', 'IL'], vis(t, t0 + .2)) + credit('Census Bureau, New Residential Construction', vis(t, t0 + 1.8));
      const hA = vis(t, t0 + .9);
      if (hA > .001) h += `<div class="lbl" style="left:72px;top:176px;opacity:${hA};font:700 42px/1.15 Inter;color:#1d2430;background:rgba(250,246,238,.9);padding:10px 18px;border-radius:10px">U.S. single-family housing starts<div style="font:600 30px/1.3 Inter;color:#4a5560">per year · 2005 is the comparison point</div></div>`;
      // the years running during each time-lapse
      const chip = (y0, y1, u, a2) => { if (a2 <= .001) return ''; const yr = Math.min(y1, y0 + Math.floor(u * (y1 - y0 + .999)));
        return `<div class="card" style="right:96px;top:120px;width:420px;padding:16px 24px 18px;opacity:${a2};background:rgba(250,246,238,.9)">
          <div style="display:flex;align-items:baseline;justify-content:space-between;font:800 60px/1 Fraunces;color:#2b1e12"><span>${yr}</span><span style="font:700 34px Inter;color:#9a9286">→ ${y1}</span></div>
          <div style="height:8px;background:rgba(60,45,30,.12);border-radius:4px;margin-top:12px"><div style="height:8px;width:${100 * u}%;background:#a8741a;border-radius:4px"></div></div></div>`; };
      h += chip(2005, 2011, u1(t), vis(t, TL1a - .25, TL1b + .2)) + chip(2011, 2025, u2(t), vis(t, TL2a - .25, TL2b + .2));
      return h;
    },
  };
  const dbgCam = DBG ? (() => { const v = DBG.split(',').map(Number); return { p: V(v[0], v[1], v[2]), l: V(v[3], v[4], v[5]), fov: v[6] || 30, roll: 0 }; })() : null;
  const shots = CUTS.map(([id, a, b, cp], i) => ({ id, t0: i ? a : 0, t1: b, world: w, ov: content.ov,
    frame(t) { const r = content.frame(t); return { ...r, cam: dbgCam || cp(t) }; } }));
  window.SFX = SFX;
  return { shots };
}
