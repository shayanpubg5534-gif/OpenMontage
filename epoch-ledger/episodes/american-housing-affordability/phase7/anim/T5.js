// T5 · The ending: c6_05.1 to c6_06.4 (s18a, s18i) on the real Revision 5.1 narration, plus a held final image.
// The evening counter (K16): three glasses, 5.4 / 7.2 / 9.5 modeled years, and a paper PRICE tag lying still beside the
// 2025 glass. "it assumes that while you save, prices wait for you": the camera settles on the glass and the still tag.
// "They didn't.": a match cut on the 2025 glass into the hallway (K17), where the same tag hangs from the knob of a door
// standing at the 10x mark; the door and its wall slide away down the hall to the 18x mark, the tag swinging, and a
// chalk ghost frame stays where it stood. Income unrolls to the ghost frame on "tenfold"; the price ribbon unrolls to the
// door on "18 times over"; the floor between them lights on "That gap"; 5.4 → 9.5 on its words; the image holds.
import { THREE, world, postChain, camPath, liveSand, ease, ease3, out3, sm, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, K, breathe, settle } from './rt.js';
import { buildK16 } from './w16.js';
import { buildK17, START, FULL, L10, ZD } from './w17.js';

const SFX = [];
const Wd = (k, w, n = 0) => wfind(k, w, n);

export default async function () {
  const wk = await world({ fov: 30, exposure: .82, envIntensity: .14 });
  const k16 = buildK16({ scene: wk.scene, camera: wk.camera, renderer: wk.renderer });
  postChain(wk, { bloom: .3, radius: .45, threshold: .9, ao: .9, aoRadius: .6, dof: { focus: 23, aperture: .0006, maxblur: .006 }, vignette: .4, split: ['#3a3a6a', '#ffc27a', .07] });
  for (const [yr, g] of Object.entries(k16.glasses)) liveSand(g, { seed: +yr % 11 });

  const wh = await world({ fov: 34, exposure: .8, envIntensity: .14 }); wh.camera.far = 600;
  const H = buildK17({ scene: wh.scene, camera: wh.camera, renderer: wh.renderer });
  postChain(wh, { bloom: .3, radius: .45, threshold: .88, ao: .9, aoRadius: 2, dof: { focus: 40, aperture: .0004, maxblur: .006 }, vignette: .42, split: ['#34406a', '#ffc27a', .07] });
  liveSand(H.glass, { seed: 3 });

  // ── timing ──
  const t0 = 939.2, tClock = Wd('c6_05.1', 'clock'), tGen = Wd('c6_05.1', 'generous'), tAssume = Wd('c6_05.1', 'assumes'), tPrices = Wd('c6_05.1', 'prices'), tWait = Wd('c6_05.1', 'wait'), tE51 = K('c6_05.1').e;
  const tThey = K('c6_06.1').s, tDidnt = Wd('c6_06.1', "didn't"), t1970 = Wd('c6_06.2', '1970'), t2025 = Wd('c6_06.2', '2025'), tMed = Wd('c6_06.2', 'median'), tRose = Wd('c6_06.2', 'rose'), tTen = Wd('c6_06.2', 'tenfold');
  const tPrice = Wd('c6_06.3', 'price'), tRose2 = Wd('c6_06.3', 'rose'), t18 = Wd('c6_06.3', '18'), tOver = Wd('c6_06.3', 'over');
  const tGap = Wd('c6_06.4', 'gap'), t18b = Wd('c6_06.4', '18'), t10 = Wd('c6_06.4', '10'), t54 = Wd('c6_06.4', '5.4'), tNine = Wd('c6_06.4', 'nine'), tEnd = K('c6_06.4').e, T1 = 970.267;
  const CUT = tThey - .1;                                         // the match cut on the 2025 glass
  const R0 = tThey + .2, R1 = tThey + 1.75;                       // the door recedes
  const zDoor0 = START - L10 - 1.2, zDoor = t => lerp(zDoor0, ZD, ease3(ramp(t, R0, R1)));
  const I0 = Wd('c6_06.2', 'household') - .05, I1 = tTen + .1, P0 = tRose2 - .05, P1 = tOver + .05;   // ribbons unroll on "household income rose … tenfold" (QC: a 2 s hold before "rose") / "rose … over"

  SFX.push({ t: t0, kind: 'room', world: 'kitchen_evening', until: CUT }, { t: CUT, kind: 'cut_soft' }, { t: CUT, kind: 'room', world: 'hall', until: 1e9 },
    { t: R0, kind: 'slide_far', dur: R1 - R0 }, { t: R1 - .05, kind: 'thud_far', gain: .5 }, { t: R1, kind: 'tag_swing', dur: 1.4, gain: .4 },
    { t: I0, kind: 'unroll', dur: I1 - I0 }, { t: P0, kind: 'unroll', dur: P1 - P0 }, { t: tGap - .05, kind: 'glow', dur: .6, gain: .4 });

  // ── kitchen cameras: K16, a settle onto the 2025 glass and the still tag, a close push on the glass ──
  const g25 = k16.glasses[2025].position;
  const A0 = { p: [-.6, 5.6, 21.5], l: [-.5, 2.6, -1], fov: 30 }, A1 = { p: [2.6, 5.0, 17.5], l: [3.2, 2.4, -1], fov: 30 };
  const A2 = { p: [12.2, 5.0, 15.8], l: [8.2, 1.7, .4], fov: 30 }, A3 = { p: [10.41, 3.17, 10.53], l: [8.54, 2.51, .71], fov: 30 };   // A3 matches B0
  const camK = camPath([{ t: t0, ...A0 }, { t: tAssume, ...A1 }, { t: tPrices + .2, ...A2 }, { t: CUT, ...A3 }]);
  // ── hall cameras: the matching close-up on the hall glass (left third), the door at the 10x mark beyond; a pull back to
  //    the K17 axis, a slow push through the ribbons, a final crane back to the held image ──
  const gl = H.glass.position;
  const B0 = { p: [-2.8, 11.45, 8.3], l: [-4.67, 10.79, -1.52], fov: 30 };   // the hall glass where the kitchen glass was
  const B1 = { p: [-.6, 11.4, 22], l: [0, 9.6, -60], fov: 34 }, B2 = { p: [0, 11, 26], l: [0, 9.5, ZD], fov: 34 };
  const B3 = { p: [0, 10.4, 18.5], l: [0, 8.6, ZD], fov: 34 }, B4 = { p: [.4, 12.4, 29], l: [0, 9.2, ZD], fov: 34 }, B5 = { p: [.3, 12.2, 27.6], l: [0, 9.2, ZD], fov: 34 };
  const camH = camPath([{ t: CUT, ...B0 }, { t: R1 + .3, ...B1 }, { t: t2025 + .2, ...B2 }, { t: tGap - .2, ...B3 }, { t: tNine + .4, ...B4 }, { t: T1, ...B5 }]);
  const kitchen = {
    id: 'counter', t0: 0, t1: CUT, world: wk,
    frame(t) { const c = camK(t); c.p.add(breathe(t, .02, 5));
      for (const [yr, g] of Object.entries(k16.glasses)) g.userData.setLevel(.35 + (t - t0) * .004 * (yr === '2025' ? 1 : .8), t);
      const focus = lerp(c.p.distanceTo(V(0, 2.4, -1.6)), c.p.distanceTo(V(g25.x, 2.4, g25.z)), ease(ramp(t, tAssume, tPrices)));
      return { cam: c, dof: { focus, aperture: lerp(.0006, .0011, ramp(t, tPrices, CUT)), maxblur: .008 }, shadow: t < t0 + .05 }; },
    ov(t) {
      let h = badges(['MD'], vis(t, t0 + .2), true) + credit('Model: 20% down ÷ 10% of median household income a year<br>same model each year · not observed savings', vis(t, t0 + 1.3), true);   // the source line (with the card's qualifiers) follows the card
      const a = vis(t, t0 + .05, tAssume - .32);   // one card at a time: gone before "the model assumes" takes its slot (no crossfade of two texts)
      if (a > .001) h += `<div class="lbl" style="left:72px;top:124px;opacity:${a};font:700 42px/1.2 Inter;color:#f6efe2;background:rgba(24,22,30,.6);backdrop-filter:blur(8px);padding:12px 20px;border-radius:10px">modeled years to save<br>a 20% down payment</div>`;
      // the model's assumption, stated on its words
      const b = vis(t, tAssume + .1);
      if (b > .001) h += `<div class="lbl" style="left:72px;top:124px;opacity:${b};font:700 42px/1.2 Inter;color:#f6efe2;background:rgba(24,22,30,.66);padding:12px 20px;border-radius:10px;transition:none">the model assumes<div style="font:700 40px/1.2 Inter;color:#f2c66d;opacity:${vis(t, tPrices)}">prices wait while you save</div></div>`;
      return h; },
  };
  const hall = {
    id: 'hall', t0: CUT, t1: 1e9, world: wh,
    frame(t) { const c = camH(t);
      H.end.position.z = zDoor(t);
      // the tag swings as the door stops, then settles (a damped pendulum)
      const s = t - R1; H.tagPiv.rotation.x = s > 0 ? -.32 * Math.exp(-s * 1.6) * Math.cos(s * 6.2) : -.08 * Math.sin(Math.PI * ramp(t, R0, R1));
      H.tagPiv.rotation.z = s > 0 ? .06 * Math.exp(-s * 1.8) * Math.sin(s * 5.1) : 0;
      H.gm.opacity = .85 * sm(t, R0 + .35, R1 + .2);
      H.inc.userData.set(L10 * ease3(ramp(t, I0, I1))); H.price.userData.set(FULL * ease3(ramp(t, P0, P1)));
      H.gap.scale.z = FULL - L10; H.gapM.opacity = .55 * sm(t, tGap - .1, tGap + .35) * (1 - .45 * sm(t, t54, t54 + .8));
      H.glass.userData.setLevel(.5 + (t - CUT) * .004, t);
      // focus: the hall glass, then the door (rack on the recession), then the door end of the hall
      const dGlass = c.p.distanceTo(gl), dDoor = c.p.distanceTo(V(0, 10, zDoor(t)));
      const focus = lerp(dGlass, dDoor, ease(ramp(t, CUT + .15, R0 + .5)));
      return { cam: c, dof: { focus, aperture: lerp(.0011, .0004, ramp(t, CUT, R1 + .4)), maxblur: .008 }, shadow: t < CUT + .05 || (t > R0 - .05 && t < R1 + 2) || (t > I0 - .05 && t < P1 + .1) }; },
    ov(t) {
      // the Data and Model chips fade in on their words and the heading glides down ahead of each (QC: both used to snap)
      const aM = vis(t, tMed - .3), aMD = vis(t, t54 - .3);
      let h = badges(['C', 'M', 'MD'].filter(b => (b !== 'M' || aM > .001) && (b !== 'MD' || aMD > .001)), vis(t, CUT + .3), true);
      { let n = 0; h = h.replace(/<div class="bdg dark">/g, m => { const op = [1, aM, aMD][n++]; return op < .999 ? `<div class="bdg dark" style="opacity:${op.toFixed(3)}">` : m; }); }
      h += credit(t < t54 - .3 ? 'Census Bureau: CPS ASEC H-5; New Residential Sales' : 'Census Bureau: CPS ASEC H-5; New Residential Sales<br>Model: 20% down ÷ 10% of median household income a year', vis(t, tMed - .2), true);
      // heading for the comparison
      const hA = vis(t, t1970 - .1);
      if (hA > .001) h += `<div class="lbl" style="left:72px;top:${124 + 52 * sm(t, tMed - .6, tMed - .3) + 52 * sm(t, t54 - .65, t54 - .35)}px;transform:scale(${1 - .15 * sm(t, t54 - .65, t54 - .35)});transform-origin:0 0;opacity:${hA};font:800 46px/1.1 Fraunces;color:#f6f1e7;background:rgba(20,22,30,.62);padding:10px 18px;border-radius:10px">1970 <span style="opacity:${vis(t, t2025 - .1)}">→ 2025</span><div style="font:600 28px/1.3 Inter;color:#d9cdb8">medians · nominal dollars</div></div>`;
      // labels at the ribbon tips (as K17), revealed on their words
      const ix = proj(wh, [2.6, 0, START - L10]), px = proj(wh, [-2.6, 0, START - FULL + .3]);
      const lab = (q, dx, dy, txt, sub, col, al, a2) => a2 > .001 ? `<svg width="1920" height="1080" style="position:absolute;left:0;top:0;opacity:${a2}"><path d="M${q.x + dx} ${q.y + dy} L${q.x} ${q.y - 6}" stroke="${col}" stroke-width="4"/></svg>
        <div class="lbl" style="left:${q.x + dx}px;top:${q.y + dy}px;transform:translate(${al === 'r' ? '-100%' : '0'},-100%);opacity:${a2};color:#f6f1e7;background:${col};padding:8px 16px;border-radius:8px;white-space:nowrap;font:700 40px/1.15 Inter">${txt}<div style="font:600 30px Inter;opacity:.9">${sub}</div></div>` : '';
      h += lab(ix, 70, -150, 'household income ×10', 'median · 1970–2025', 'rgba(31,110,106,.92)', 'l', vis(t, tTen - .05));
      h += lab(px, -50, -330, 'new home price ×18', 'median · 1970–2025', 'rgba(150,62,44,.92)', 'r', vis(t, t18 - .05));
      // the gap, named on the floor between the tips
      const gq = proj(wh, [0, .2, START - (L10 + FULL) / 2]), gA = vis(t, tGap - .05);
      if (gA > .001) h += `<div class="lbl" style="left:${gq.x}px;top:${gq.y + 18}px;transform:translate(-50%,0);opacity:${gA};font:800 36px Inter;color:#2b1e12;background:rgba(242,198,109,.94);padding:6px 16px;border-radius:8px;white-space:nowrap">the gap · <span style="opacity:${vis(t, t18b - .05)}">18</span> <span style="opacity:${vis(t, t10 - .1)}">against 10</span></div>`;
      // the outcome: 5.4 → 9.5 modeled years
      const fA = vis(t, t54 - .05);
      if (fA > .001) h += `<div class="fig" style="left:1250px;top:330px;opacity:${fA};font-size:96px;color:#f2c66d;background:rgba(20,22,30,.72);padding:14px 22px 12px;border-radius:10px">5.4<span style="display:inline-block;vertical-align:bottom;white-space:nowrap;overflow:hidden;max-width:${330 * ease(ramp(t, tNine - .1, tNine + .4))}px;opacity:${vis(t, tNine - .05)}">&nbsp;→ 9.5</span><span style="font:600 44px Inter;color:#f6f1e7;margin-left:16px">years</span><div style="font:600 30px/1.2 Inter;color:#d9cdb8;margin-top:8px">modeled · 1970 → 2025</div></div>`;
      const nA = vis(t, tTen + .3);
      if (nA > .001) h += `<div style="position:absolute;left:72px;bottom:180px;opacity:${nA};font:600 30px Inter;color:#e9e2d4;background:rgba(20,22,30,.6);padding:8px 14px;border-radius:8px">ribbons: ratio of the two changes only · not to scale</div>`;
      return h; },
  };
  window.SFX = SFX;
  return { shots: [kitchen, hall] };
}
