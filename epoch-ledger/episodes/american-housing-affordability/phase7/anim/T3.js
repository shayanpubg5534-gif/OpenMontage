// T3 · The cul-de-sac of rate flags: c3_06.1 to c3_08.2 (s12a to s12g) on the real Revision 5.1 narration.
// Two worlds at dusk. (1) The 2021 buyer's porch (K11): the teal flag on her mailbox, the for-sale sign she has not used,
// the payment slip for "same balance, 3% vs 6%", and a macro of her deadbolt for "lock-in". (2) The street of 30
// houses (K12), each ≈ 1/30 of outstanding mortgages: the flags rise to the FHFA NMDB bands for end of 2021 (19 teal,
// 9 sand, 2 coral), flip to mid-2026 (15, 8, 7), carry ghosted for-sale signs for the inferred layer, and the coral
// flags are picked out for "loosening". Every count comes from research/data/derived/fhfa_nmdb_outstanding_national_quarterly.csv.
import { THREE, world, postChain, camPath, ease, out3, sm, ramp, clamp, lerp, V, vis, badges, credit, proj, wfind, K, breathe, settle } from './rt.js';
import { buildK11 } from './w11.js';
import { buildK12 } from './w12.js';
import { mailbox, BAND } from '../../phase6b/keyframes/s12.js';
import { std, mesh, box, rbox, paperTex, paper, contact, rng, tex } from '../../phase6b/keyframes/lib.js';

const SFX = [];
const Wd = (k, w, n = 0) => wfind(k, w, n);
// FHFA NMDB, national, share of outstanding loans by rate band (percent)
const NMDB = { '2021Q4': { lt4: 24.3 + 39.9, b46: 20.7 + 7.3, ge6: 7.8 }, '2026Q2': { lt4: 19.2 + 29.9, b46: 16.5 + 12.0, ge6: 22.5 } };
const houses = s => { const t = Math.round(s.lt4 * .3), c = Math.round(s.ge6 * .3); return { teal: t, sand: 30 - t - c, coral: c }; };

export default async function () {
  // ───────────────────────────── world 1: the porch ─────────────────────────────
  const wp = await world({ fov: 30, exposure: 1.0, envIntensity: .2 });
  const k11 = await buildK11({ scene: wp.scene, camera: wp.camera, renderer: wp.renderer });
  const sc = wp.scene;
  // the for-sale sign she has not put out: a yard sign leaning against the wall under her front window
  const sign = new THREE.Group();
  const sT = paperTex(1000, 700, [{ t: 'FOR', size: 180, weight: 800, color: '#b23a2e', align: 'center' }, { t: 'SALE', size: 230, weight: 800, color: '#b23a2e', align: 'center', gap: -10 }],
    { bg: '#f4f1ea', pad: 40, valign: 'middle', border: '#b23a2e', seed: 4 });
  const pnl = paper(sT, 8.4, 5.9, { curl: 0 }); pnl.position.set(0, 7.4, 0); sign.add(pnl);
  for (const x of [-3.2, 3.2]) box(.3, 7.4, .3, std({ color: '#d9d6cf', metalness: .5, roughness: .4 }), x, 3.7, -.1, sign);
  sign.scale.setScalar(.6); sign.position.set(-16.6, 3.0, 1.6); sign.rotation.set(-.13, .14, 0); sc.add(sign); contact(5.4, 1.2, .5, sc, -16.6, 3.04, 1.8);
  // the deadbolt (macro set, built beside the house out of the street shots): her door's edge, the jamb, a brass
  // cylinder whose keyway turns, and the bolt crossing the gap into the strike
  const DB = new THREE.Group(); DB.position.set(260, 14, 0); sc.add(DB);
  box(9, 16, .8, std({ color: '#2f4a58', roughness: .45 }), -4.8, 0, 0, DB);
  box(2.6, 16, 1.6, k11.trim, 1.6, 0, -.2, DB);
  const brass = std({ color: '#c9a24a', metalness: .95, roughness: .22 });
  mesh(new THREE.CylinderGeometry(1.25, 1.25, .5, 40).rotateX(Math.PI / 2), brass, -2.2, 1.2, .55, DB);
  const plug = new THREE.Group(); plug.position.set(-2.2, 1.2, .82); DB.add(plug);
  mesh(new THREE.CylinderGeometry(.62, .62, .12, 32).rotateX(Math.PI / 2), std({ color: '#b08a3a', metalness: .95, roughness: .3 }), 0, 0, 0, plug);
  box(.14, .9, .14, std({ color: '#1c1a16', roughness: .9 }), 0, -.05, .05, plug);
  const bolt = mesh(new THREE.CylinderGeometry(.42, .42, 2.6, 24).rotateZ(Math.PI / 2), brass, -1.0, 1.2, .1, DB);
  box(.9, 2.0, .08, brass, .7, 1.2, .64, DB);  // strike plate on the jamb face
  const dbL = new THREE.PointLight('#ffb25e', 60, 30, 2); dbL.position.set(262, 22, 9); sc.add(dbL);
  box(40, 40, 1, std({ color: '#7f9396', roughness: .85 }), 260, 14, -2.2, sc);
  postChain(wp, { bloom: .3, radius: .45, threshold: .9, ao: .9, aoRadius: 1.4, dof: { focus: 50, aperture: .0003, maxblur: .006 }, vignette: .38, split: ['#30305a', '#ffc27a', .07] });

  // ───────────────────────────── world 2: the street of 30 ─────────────────────────────
  const ws = await world({ fov: 12, exposure: 1.32, envIntensity: .3 });
  const k12 = buildK12({ scene: ws.scene, camera: ws.camera, renderer: ws.renderer }); ws.camera.far = 6000;
  postChain(ws, { ao: .8, aoRadius: 3, vignette: .22, bloom: .2, radius: .4, threshold: .92 });
  const { lots } = k12;
  // flag maps per band (taken from sample mailboxes so the patterns are the approved 6B ones)
  const MAP = {}; for (const k of ['teal', 'sand', 'coral']) { const m = mailbox(k, 1); MAP[k] = m.children[m.children.length - 1].material.map; }
  // re-rig each flag on a pivot so it can be raised (swing up in its own plane) and flipped (turn over on its staff)
  lots.forEach(L => { const fl = L.flag, m = L.mb, h = fl.geometry.parameters.height;
    const pv = new THREE.Group(); pv.position.copy(fl.position).add(V(0, -h / 2, 0)); pv.rotation.y = fl.rotation.y; m.add(pv);
    const sw = new THREE.Group(); pv.add(sw); const spin = new THREE.Group(); sw.add(spin);
    m.remove(fl); fl.position.set(0, h / 2, 0); fl.rotation.set(0, 0, 0); spin.add(fl); L.sw = sw; L.spin = spin;
    fl.material = fl.material.clone(); L.mat = fl.material; });
  // bands: 2021Q4 from the Ledger (K12's deterministic spread), then mid-2026: four teal and one sand turn coral
  const H21 = houses(NMDB['2021Q4']), H26 = houses(NMDB['2026Q2']);
  const b21 = k12.order.slice(), b26 = b21.slice();
  const vis21 = lots.map((L, i) => i).filter(i => lots[i].z > 30);   // prefer houses on the stem, in clear view
  const tealIdx = vis21.filter(i => b21[i] === 'teal'), sandIdx = vis21.filter(i => b21[i] === 'sand');
  const flips = [tealIdx[1], tealIdx[4], tealIdx[6], tealIdx[9], sandIdx[2]]; flips.forEach(i => b26[i] = 'coral');
  const cnt = b => ({ teal: b.filter(x => x === 'teal').length, sand: b.filter(x => x === 'sand').length, coral: b.filter(x => x === 'coral').length });
  const c21 = cnt(b21), c26 = cnt(b26);
  if (JSON.stringify(c21) !== JSON.stringify(H21) || JSON.stringify(c26) !== JSON.stringify(H26)) throw new Error('flag counts do not match the Ledger: ' + JSON.stringify({ c21, H21, c26, H26 }));
  window.FLAGCHECK = { c21, H21, c26, H26 };

  // ── timing ──
  const tCheap = Wd('c3_06.1', 'cheap'), tE61 = K('c3_06.1').e;
  const tEnd21 = Wd('c3_06.2', 'end'), t23 = Wd('c3_06.2', 'two-thirds'), tUnder = Wd('c3_06.2', 'under'), tE62 = K('c3_06.2').e;
  const tMid = Wd('c3_06.3', 'mid-2026'), tHalf = Wd('c3_06.3', 'half'), tNew = Wd('c3_06.3', 'new'), t61 = Wd('c3_06.3', '6.1'), tE63 = K('c3_06.3').e;
  const tTrade = K('c3_07.1').s, t3 = Wd('c3_07.1', '3%'), t6 = Wd('c3_07.1', '6%'), tFar = Wd('c3_07.1', 'far'), tStay = Wd('c3_07.1', 'stay'), tE71 = K('c3_07.1').e;
  const tEcon = K('c3_07.2').s, tLock = Wd('c3_07.2', 'lock-in'), tE72 = K('c3_07.2').e;
  const tWhen = K('c3_07.3').s, tFewer = Wd('c3_07.3', 'fewer'), tFewer2 = Wd('c3_07.3', 'fewer', 1), tE73 = K('c3_07.3').e;
  const tGap = Wd('c3_07.4', 'gap'), tHow = Wd('c3_07.4', 'how'), tInf = Wd('c3_07.4', 'inferred'), tE74 = K('c3_07.4').e;
  const tLoos = Wd('c3_08.1', 'loosening'), tShare = Wd('c3_08.2', 'share'), t6p = Wd('c3_08.2', '6%'), tTripled = Wd('c3_08.2', 'tripled'), tOne = Wd('c3_08.2', 'one'), tE82 = K('c3_08.2').e;
  const CUT1 = tE61 + .35, CUT2 = tTrade - .25, CUT3 = tEcon - .1, CUT4 = tWhen - .15;
  SFX.push({ t: 471.1, kind: 'room', world: 'dusk_porch', until: CUT1 }, { t: CUT1, kind: 'room', world: 'dusk_street', until: CUT2 }, { t: CUT2, kind: 'room', world: 'dusk_porch', until: CUT4 },
    { t: CUT4, kind: 'room', world: 'dusk_street', until: 1e9 }, { t: tLock - .02, kind: 'deadbolt', gain: 1 });

  // ── porch shots ──
  const PA0 = { p: [19, 9.0, 72], l: [-4, 14.5, 4], fov: 30 }, PA1 = { p: [16.4, 9.6, 63], l: [-4, 15.5, 4], fov: 30 };
  const PC0 = { p: [4, 10.4, 49], l: [0, 10.3, 8], fov: 33 }, PC1 = { p: [3.4, 10.5, 46.5], l: [-.4, 10.5, 8], fov: 33 };
  const DB0 = { p: [255.2, 16.8, 13.5], l: [258.4, 15.2, .2], fov: 26 }, DB1 = { p: [255.6, 16.6, 12.4], l: [258.5, 15.2, .2], fov: 26 };
  const camA = camPath([{ t: 471.1, ...PA0 }, { t: CUT1, ...PA1 }], { out: false });
  const camC = camPath([{ t: CUT2, ...PC0 }, { t: CUT3, ...PC1 }]);
  const camD = camPath([{ t: CUT3, ...DB0 }, { t: CUT4, ...DB1 }]);
  const rP = k11.P.rotation.y;
  const shotP = {
    id: 'porch', t0: 0, t1: CUT1, world: wp,
    frame(t) { const c = camA(t); c.p.add(breathe(t, .04, 2)); const d = (x, y, z) => c.p.distanceTo(V(x, y, z));
      // rack: the mailbox's teal flag in the foreground, then the porch
      const f = lerp(d(14.5, 12, 40), d(-8, 14, 6), ease(ramp(t, tCheap, tE61 - .3)));
      return { cam: c, dof: { focus: f, aperture: .0005 }, shadow: t < 471.15 }; },
    ov: t => badges(['IL'], vis(t, 471.3), true),
  };
  const shotC = {
    id: 'porch2', t0: CUT2, t1: CUT3, world: wp,
    frame(t) { const c = camC(t); c.p.add(breathe(t, .04, 4)); const d = (x, y, z) => c.p.distanceTo(V(x, y, z));
      // the owner's small turn away from the sign on "stay put" (a pose beat, no travel)
      k11.P.rotation.y = rP + .10 * sm(t, tStay - .2, tStay + .6);
      const f = t < tStay - .3 ? d(11.2, 9, 12) : lerp(d(11.2, 9, 12), d(-10, 12, 6), ease(ramp(t, tStay - .3, tStay + .5)));
      return { cam: c, dof: { focus: f, aperture: .0006 }, shadow: t < CUT2 + .05 || (t > tStay - .2 && t < tStay + .65) }; },
    ov(t) { let h = badges(['MD'], vis(t, CUT2 + .2), true) + credit('Calculated: the same balance, 30-year fixed, principal and interest only', vis(t, CUT2 + .2), true);
      // the payment slip: two bars for the same balance (P&I per month at 3% and 6%, 30 years: 6% is 1.42× 3%)
      const pm = r => { const i = r / 1200; return i / (1 - Math.pow(1 + i, -360)); }, k6 = pm(6) / pm(3);
      const a3 = ease(ramp(t, t3 - .05, t3 + .6)), a6 = ease(ramp(t, t6 - .05, t6 + .7)), aF = vis(t, tFar - .05);
      const cA = vis(t, t3 - .2);
      if (cA > .001) h += `<div class="card" style="right:96px;top:150px;width:700px;padding:20px 28px 22px;opacity:${cA};background:rgba(16,18,34,.72);color:#f4f1ea">
        <div style="font:700 36px/1.2 Inter">Same balance · monthly payment</div><div style="font:500 28px/1.2 Inter;color:#cfc9e6;margin-top:4px">30-year fixed, principal and interest</div>
        ${[['3%', 1, a3, BAND.teal], ['6%', k6, a6, BAND.coral]].map(([r, v, k, col]) => `<div style="display:flex;align-items:center;gap:18px;margin-top:16px;opacity:${clamp(k * 3)}"><span style="font:800 44px Inter;width:90px">${r}</span>
          <span style="display:inline-block;height:40px;width:${360 * v * k}px;background:${col};border-radius:4px"></span></div>`).join('')}
        <div style="font:800 40px Inter;color:#f2c66d;margin-top:14px;opacity:${aF}">about ${Math.round((k6 - 1) * 100)}% more each month</div></div>`;
      return h; },
  };
  const shotD = {
    id: 'deadbolt', t0: CUT3, t1: CUT4, world: wp,
    frame(t) { const c = camD(t); const k = out3(ramp(t, tLock - .02, tLock + .2));
      bolt.position.x = -1.0 + 1.55 * k; plug.rotation.z = -Math.PI / 2 * k;
      return { cam: c, dof: { focus: c.p.distanceTo(V(258.6, 15.2, .6)), aperture: .0012, maxblur: .008 }, shadow: t < CUT3 + .05 || (t > tLock - .05 && t < tLock + .25) }; },
    ov(t) { const a = vis(t, tLock + .12); const q = proj(wp, [256.2, 15.2, .6]);
      return a > .001 ? `<div class="lbl" style="left:${q.x}px;top:${q.y}px;transform:translate(-100%,-50%) translateX(${-16 * (1 - a)}px);opacity:${a};font:800 92px Fraunces;color:#f6e7c8;text-shadow:0 4px 18px rgba(0,0,0,.5)">lock-in</div>` : ''; },
  };

  // ── street shots: crane from street level up to the counting view; locked; slow orbit ──
  const LK = V(6, 0, 86), dir = V(300, 330, 260).sub(LK).normalize();
  const right = new THREE.Vector3().crossVectors(dir.clone().negate(), V(0, 1, 0)).normalize();
  const IH = 118;
  const tgt = LK.clone().add(right.clone().multiplyScalar(.13 * 2 * IH * 16 / 9));
  const D = 1500, isoP = tgt.clone().add(dir.clone().multiplyScalar(D)), FOV = 2 * Math.atan(IH / D) * 180 / Math.PI;
  const ISO = { p: isoP.toArray(), l: tgt.toArray(), fov: FOV };
  const orbit = (a) => { const o = isoP.clone().sub(tgt).applyAxisAngle(V(0, 1, 0), a); return { p: tgt.clone().add(o).toArray(), l: tgt.toArray(), fov: FOV }; };
  const S0 = { p: [10, 24, 262], l: [0, 14, 120], fov: 40 }, S1 = { p: [180, 260, 520], l: tgt.toArray(), fov: 22 };
  const camB = camPath([{ t: CUT1, ...S0 }, { t: CUT1 + 1.6, ...S1 }, { t: t23 - .15, ...ISO }], { in: false });
  const camF = camPath([{ t: tLoos - .3, ...ISO }, { t: tE82 + .8, ...orbit(-.17) }]);
  // the count is held in one framing but not frozen: a slow 12% push across both sentences (flags stay comparable)
  const camH = camPath([{ t: t23 - .15, ...ISO }, { t: CUT2, ...ISO, fov: FOV * .88 }], { in: false, out: false });
  // "When owners stay put": push in to the stem so the signs and buyers read; drift; pull back for "the rate gap is measured"
  const near = (x, y, z, D, fov) => ({ p: V(x, y, z).add(dir.clone().multiplyScalar(D)).toArray(), l: [x, y, z], fov });
  const CL = near(-6, 4, 152, 600, 14), CL2 = near(-4, 4, 138, 560, 14);
  const tSale = Wd('c3_07.3', 'sale');
  const camW1 = camPath([{ t: CUT4, ...ISO }, { t: tFewer + .25, ...CL }]);
  const camW2 = camPath([{ t: tFewer + .25, ...CL }, { t: tGap - .6, ...CL2 }], { in: false, out: false });
  const camW3 = camPath([{ t: tGap - .6, ...CL2 }, { t: tGap + .7, ...ISO }]);
  const ISOc = camPath([{ t: 0, ...ISO }]);
  const scam = t => (t < t23 - .15 ? camB(t) : t <= CUT2 ? camH(t) : t < CUT4 ? ISOc(t) : t < tFewer + .25 ? camW1(t) : t < tGap - .6 ? camW2(t) : t < tLoos - .3 ? camW3(t) : camF(t));
  // flags: rise in a wave from the near end of the street as the crane tops out; flip to mid-2026 on "about half"
  const order = lots.map((L, i) => i).sort((a, b) => lots[b].z - lots[a].z);
  const tRise = i => CUT1 + 1.2 + order.indexOf(i) * .045;
  const tFlip = flips.map((_, j) => tHalf - .25 + j * .16);
  const NB = new THREE.Color('#8a8f9c');
  const DBG = new URLSearchParams(location.search).get('camdbg');
  const DBGC = DBG ? (() => { const v = DBG.split(',').map(Number); return { p: V(v[0], v[1], v[2]), l: V(v[3], v[4], v[5]), fov: v[6] || 30, roll: 0 }; })() : null;
  const shotS = (id, t0, t1) => ({
    id, t0, t1, world: ws,
    frame(t) {
      const c = DBGC || scam(t), dist = c.p.distanceTo(c.l); ws.scene.fog.near = dist * .92 + 60; ws.scene.fog.far = dist * 2.1 + 380;
      lots.forEach((L, i) => {
        const ru = out3(ramp(t, tRise(i), tRise(i) + .4)); L.sw.scale.set(.35 + .65 * ru, Math.max(.001, ru), 1); L.sw.visible = ru > .001;
        const j = flips.indexOf(i); let band = b21[i], sp = 0;
        if (j >= 0) { const u = ramp(t, tFlip[j], tFlip[j] + .45); sp = Math.PI * ease(u); band = u >= .5 ? b26[i] : b21[i]; }
        L.spin.rotation.y = sp; L.mat.map = L.mat.emissiveMap = MAP[band];
        // emphasis: the teal flags on "two-thirds" and "half"; the coral ones for "loosening"; everything else dims
        const hiT = Math.max(sm(t, t23, t23 + .3) * (1 - sm(t, tUnder + .6, tUnder + 1.2)), sm(t, tHalf, tHalf + .3) * (1 - sm(t, tHalf + 1.6, tHalf + 2.2)));
        const hiC = sm(t, tLoos - .1, tLoos + .4);
        const cur = t < tFlip[0] ? b21[i] : b26[i];
        const on = (cur === 'teal' && hiT > 0) ? 1 + .9 * hiT : (cur === 'coral' && hiC > 0) ? 1 + 1.1 * hiC : 1;
        const dim = (hiT > .01 && cur !== 'teal') ? 1 - .55 * hiT : (hiC > .01 && cur !== 'coral') ? 1 - .6 * hiC : 1;
        L.mat.emissiveIntensity = .25 * on * dim + (on > 1 ? .35 * (on - 1) : 0); L.mat.color.setScalar(dim); L.mat.needsUpdate = true;
        // the ghosted for-sale signs, in front of every teal house (inferred layer: no count is implied)
        if (L.ghost) { const g0 = tFewer + (i % 7) * .08, gu = cur === 'teal' ? out3(ramp(t, g0, g0 + .5)) * (1 - sm(t, tLoos - .3, tLoos + .2)) : 0;
          L.ghost.material.opacity = .42 * gu; L.ghost.scale.set(1, Math.max(.001, gu), 1); L.ghost.visible = gu > .001; }
      });
      const gone = 1 - sm(t, tLoos - .3, tLoos + .2);
      LIST.forEach((S, k) => { const u = out3(ramp(t, tSale - .3 + k * .25, tSale + .15 + k * .25)) * gone; S.g.scale.set(1.25, 1.25 * Math.max(.001, u), 1.25); S.g.visible = u > .001; });
      TOK.forEach((T, k) => { const a0 = Wd('c3_07.3', 'buyers') - .2 + k * .07, pop = out3(ramp(t, a0, a0 + .3)) * gone, w = ease(ramp(t, a0 + .1, a0 + 1.9));
        const x = lerp(T.s.x, T.e.x, w), z = lerp(T.s.z, T.e.z, w), bob = .45 * Math.abs(Math.sin(w * Math.PI * 5)) * (w > 0 && w < 1 ? 1 : 0);
        T.g.position.set(x, bob, z); T.g.scale.setScalar(1.45 * Math.max(.001, pop)); T.g.visible = pop > .001; T.blob.position.set(x, .12, z); T.blob.material.opacity = .4 * pop; T.blob.visible = pop > .001; });
      return { cam: c, shadow: (t > CUT1 + 1.1 && t < CUT1 + 3.2) || Math.abs(t - t0) < .05 || (t > tFlip[0] - .05 && t < tFlip[4] + .5) };
    },
    ov(t) { return streetOv(t); },
  });
  // ghost signs: translucent, dashed-outline yard signs (inferred, not measured)
  const gT = tex(512, 360, (c, w, h) => { c.fillStyle = 'rgba(244,241,234,.9)'; c.fillRect(0, 0, w, h); c.setLineDash([24, 16]); c.strokeStyle = '#b23a2e'; c.lineWidth = 16; c.strokeRect(14, 14, w - 28, h - 28);
    c.fillStyle = '#b23a2e'; c.font = '800 96px Inter'; c.textAlign = 'center'; c.fillText('FOR', w / 2, 150); c.fillText('SALE', w / 2, 260); });
  lots.forEach(L => { const f = V(0, 0, 22).applyAxisAngle(V(0, 1, 0), L.ry), sd = V(-6, 0, 0).applyAxisAngle(V(0, 1, 0), L.ry);
    const g = mesh(new THREE.PlaneGeometry(15, 10.5).translate(0, 5.25 + 3, 0), new THREE.MeshBasicMaterial({ map: gT, transparent: true, opacity: 0, depthWrite: false, side: THREE.DoubleSide }), L.x + f.x + sd.x, 0, L.z + f.z + sd.z, ws.scene);
    g.rotation.y = 1.02; g.castShadow = false; g.renderOrder = 6; L.ghost = g; L.sgn = V(L.x + f.x + sd.x, 0, L.z + f.z + sd.z); L.f = f; });
  // the homes that do come up for sale: two solid yard signs (an illustration of "fewer listings", no count implied),
  // on houses that are not teal in mid-2026, on opposite sides of the stem in the close framing
  const lT = tex(512, 360, (c, w, h) => { c.fillStyle = '#f6f1e6'; c.fillRect(0, 0, w, h); c.strokeStyle = '#b23a2e'; c.lineWidth = 20; c.strokeRect(10, 10, w - 20, h - 20);
    c.fillStyle = '#b23a2e'; c.font = '800 104px Inter'; c.textAlign = 'center'; c.fillText('FOR', w / 2, 160); c.fillText('SALE', w / 2, 278); });
  const pick = side => lots.map((L, i) => i).filter(i => b26[i] !== 'teal' && Math.sign(lots[i].x) === side && lots[i].z > 110 && lots[i].z < 200).sort((a, b) => Math.abs(lots[a].z - 150) - Math.abs(lots[b].z - 150))[0];
  const LIST = [pick(-1), pick(1)].filter(i => i !== undefined).map(i => { const L = lots[i], g = new THREE.Group(); g.position.copy(L.sgn); ws.scene.add(g);
    mesh(new THREE.PlaneGeometry(15, 10.5).translate(0, 5.25 + 3.4, 0), new THREE.MeshStandardMaterial({ map: lT, emissiveMap: lT, emissive: '#ffffff', emissiveIntensity: .6, roughness: .8, side: THREE.DoubleSide }), 0, 0, 0, g).rotation.y = 1.02;
    box(.6, 3.6, .6, std({ color: '#3a2e26' }), 0, 1.8, 0, g); g.visible = false; return { g, L }; });
  // buyers: small game-board tokens walking in from the street and crowding the two signs
  const tokM = [new THREE.MeshStandardMaterial({ color: '#efe6d2', emissive: '#efe6d2', emissiveIntensity: .25, roughness: .6 }), new THREE.MeshStandardMaterial({ color: '#d8c7a6', emissive: '#d8c7a6', emissiveIntensity: .22, roughness: .6 })];
  const blobT = tex(64, 64, (c, w, h) => { const gr = c.createRadialGradient(32, 32, 2, 32, 32, 31); gr.addColorStop(0, 'rgba(0,0,0,1)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = gr; c.fillRect(0, 0, w, h); });
  const TOK = []; const R = rng(41);
  LIST.forEach((S, k) => { for (let j = 0; j < 6; j++) { const g = new THREE.Group(), m = tokM[(j + k) % 2];
      mesh(new THREE.CylinderGeometry(1.0, 1.5, 4.2, 18), m, 0, 2.1, 0, g); mesh(new THREE.SphereGeometry(1.2, 18, 12), m, 0, 5.3, 0, g); ws.scene.add(g); g.visible = false;
      const toward = S.L.f.clone().normalize(), side = new THREE.Vector3(-toward.z, 0, toward.x);
      const e = S.L.sgn.clone().add(toward.clone().multiplyScalar(5 + 3.2 * (j % 2) + R() * 1.2)).add(side.clone().multiplyScalar((j - 2.5) * 3.1 + (R() - .5)));
      const s0 = V((R() - .5) * 14, 0, S.L.z + (j < 3 ? 1 : -1) * (40 + R() * 40));
      const blob = mesh(new THREE.PlaneGeometry(4.4, 4.4).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: blobT, transparent: true, opacity: 0, depthWrite: false }), 0, .12, 0, ws.scene);
      TOK.push({ g, s: s0, e, blob }); } });
  LIST.forEach((S, k) => SFX.push({ t: tSale - .3 + k * .25 + .12, kind: 'thud_far', gain: .8 }));

  const chip = (k, txt) => `<div style="display:flex;align-items:center;gap:12px;margin-top:8px"><span style="display:inline-block;width:40px;height:26px;border-radius:4px;background:${BAND[k]};${k === 'sand' ? 'background-image:repeating-linear-gradient(135deg,rgba(60,40,10,.7) 0 6px,transparent 6px 13px)' : k === 'coral' ? 'background-image:radial-gradient(circle,#fff 3px,transparent 3.5px);background-size:12px 12px' : ''}"></span><span>${txt}</span></div>`;
  function streetOv(t) {
    let h = '';
    const inf = t >= tHow - .1 && t < tLoos + .45;   // the inferred layer is named from "how many", so the qualifier reads for ~3.5 s
    h += badges(inf ? ['M', 'I', 'IL'] : ['M', 'IL'], vis(t, CUT1 + .3), true) + credit('FHFA, National Mortgage Database (outstanding loans)', vis(t, CUT1 + .3), true);
    const box2 = (inner, a, top = 150) => a > .001 ? `<div style="position:absolute;left:1240px;top:${top}px;width:584px;box-sizing:border-box;opacity:${a};background:rgba(16,18,34,.74);backdrop-filter:blur(8px);border-radius:16px;padding:20px 26px;color:#f4f1ea">${inner}</div>` : '';
    // 2021 → mid-2026 card (s12b), each line on its words
    const cA = vis(t, t23 - .1, tE63 + .4);
    if (cA > .001) { const m = t >= tHalf - .45; const v = m ? NMDB['2026Q2'].lt4 : NMDB['2021Q4'].lt4, n = m ? c26.teal : c21.teal;
      // 2021 lines spread over the sentence (7.0 / 7.9 / 9.2 / 11.5 s) so the houses line reads for ~5 s; the card turns to mid-2026 with the flags
      const l1 = vis(t, m ? tHalf - .05 : t23 - .1), l2 = vis(t, m ? tHalf + .3 : Wd('c3_06.2', 'outstanding') - .1), l3 = vis(t, m ? tHalf + .8 : Wd('c3_06.2', 'carried') - .1), lg = vis(t, tE62 - .2) * (1 - sm(t, Wd('c3_06.3', 'end') - .35, Wd('c3_06.3', 'end') + .05));   // the legend folds away as the rate board arrives (6.6 s on screen), so the phone sees one block of figures at a time
      const sw = m ? sm(t, tHalf - .45, tHalf - .15) : 1 - sm(t, tHalf - .75, tHalf - .45);
      h += box2(`<div style="opacity:${sw}"><div style="font:600 30px Inter;color:#cfc9e6;letter-spacing:.04em">${m ? 'MID-2026' : 'END OF 2021'}</div>
        <div class="fig" style="position:static;font-size:100px;margin-top:6px;opacity:${l1};max-height:${l1 * 110}px;overflow:hidden">${m ? 'about half' : Math.round(v) + '%'}</div>
        <div style="font:600 34px/1.25 Inter;margin-top:6px;opacity:${l2};max-height:${l2 * 90}px;overflow:hidden">of outstanding mortgages<br>under 4%${m ? ` (${v.toFixed(0)}%)` : ''}</div>
        <div style="font:700 36px/1.2 Inter;margin-top:12px;opacity:${l3};max-height:${l3 * 50}px;overflow:hidden">${n} of 30 houses ≈ ${Math.round(n / 30 * 100)}%</div>
        <div style="font:600 30px/1.2 Inter;color:#d9c2a0;margin-top:4px;opacity:${l3};max-height:${l3 * 40}px;overflow:hidden">each house ≈ 1/30 · rounded</div></div>
        <div style="font:600 30px/1.2 Inter;margin-top:12px;opacity:${lg};max-height:${lg * 140}px;overflow:hidden">${chip('teal', 'under 4%')}${chip('sand', '4% to under 6%')}${chip('coral', '6% or higher')}</div>`, cA);
    }
    // the rate board (s12b end): new purchase loans vs the average outstanding loan; returns as "measured: the rate gap"
    const rA = vis(t, tNew - .1, tE63 + .4), gA = vis(t, tGap - .15, tLoos - .3);
    const rate = (lab, a2) => `<div style="font:700 30px/1.2 Inter;color:#f2c66d;opacity:${a2}">${lab}</div>
      <div style="display:flex;gap:30px;margin-top:10px"><div><div class="fig" style="position:static;font-size:84px;color:#f0a090">6.1%</div><div style="font:600 28px/1.2 Inter">new purchase loans<br>Q4 2025</div></div>
      <div><div class="fig" style="position:static;font-size:84px;color:#9fd6cf">4.4%</div><div style="font:600 28px/1.2 Inter">average outstanding<br>mid-2026</div></div></div>`;
    if (rA > .001) h += box2(rate('', 1) + '', rA * vis(t, Wd('c3_06.3', 'end') - .1), 668);   // on "at the end of 2025": 4.7 s to read before the cut (was 2.5 s from "6.1")
    if (gA > .001) h += box2(rate('MEASURED · THE RATE GAP', 1), gA, 150);
    // the inferred layer label: translucent card, dashed border
    const iA = vis(t, tHow - .1, tLoos + .45);
    if (iA > .001) h += `<div style="position:absolute;left:1240px;top:540px;width:584px;box-sizing:border-box;opacity:${iA};border:4px dashed rgba(240,160,144,.9);background:rgba(16,18,34,.42);border-radius:16px;padding:18px 26px;color:#f4f1ea">
      <div style="font:700 30px/1.2 Inter;color:#f0a090">INFERRED · FEWER LISTINGS</div><div style="font:600 30px/1.25 Inter;margin-top:8px">ghost signs: homes kept<br>off the market<br>how many is not measured</div></div>`;
    // loosening (s12g): 6%+ share 7.8% → 22.5%; houses 2 → 7
    const lA = vis(t, tShare - .1);
    if (lA > .001) { const k2 = vis(t, tTripled - .1), k3 = vis(t, tOne - .1);
      h += box2(`<div style="font:600 30px Inter;color:#cfc9e6;letter-spacing:.04em">LOANS AT 6% OR MORE</div>
        <div class="fig" style="position:static;font-size:92px;margin-top:8px;display:flex;align-items:baseline;gap:18px"><span style="color:#cfc9e6;font-size:72px">${NMDB['2021Q4'].ge6}%</span><span style="font:700 52px Inter;opacity:${k2}">→</span><span style="color:#f0a090;opacity:${k2}">${NMDB['2026Q2'].ge6}%</span></div>
        <div style="font:600 30px/1.2 Inter;margin-top:4px;display:flex;gap:64px"><span>end of 2021</span><span style="opacity:${k2}">mid-2026</span></div>
        <div style="font:700 36px/1.2 Inter;margin-top:14px;opacity:${k3}">${c21.coral} → ${c26.coral} of 30 houses · more than 1 in 5</div>`, lA);
    }
    return h;
  }
  const sB = shotS('street', CUT1, CUT2), sE = shotS('street2', CUT4, 1e9);
  window.SFX = SFX;
  return { shots: [shotP, sB, shotC, shotD, sE] };
}
