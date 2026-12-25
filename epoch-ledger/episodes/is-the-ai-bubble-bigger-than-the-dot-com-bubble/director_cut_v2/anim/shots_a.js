// Sequence A shots (448.0–578.2 s, 627.4–639.1 s, 674.1–694.8 s). Times are absolute narration seconds; every action
// is keyed to the word that names it (word start times from artifacts/caption_phrases.json, noted beside each key).
(() => {
  const { clamp, ease, ease3, ramp, sm, lerp, lerpV, camPath, growTube, pulses, dashGrow, onRoad, roll, V } = AN;
  const { SITE, at, valley, valleyH, glow, place, std, seed, rnd, conduit, aimShadow } = SB;
  const { truck2, box, spot, ptl } = SB2;
  const L = (w, p, html, t0, t1, cls = 'plabel', st = '') => { w.labels.push({ p, html, t0, t1, cls, st }); };
  const sub = (t, a, txt) => `<small style="opacity:${sm(t, a, a + .45).toFixed(3)}">${txt}</small>`;   // a label's second line, faded in on its word
  const S = window.SHOTS;
  const MONEY = () => new THREE.CatmullRomCurve3([V(30, 46, 60), V(-60, 46, -300), V(-200, 52, -620), V(-300, 70, -860), V(-120, 70, -1250), V(220, 74, -1600), V(250, 80, -1760), V(120, 90, -2180), V(-120, 96, -2520)]);
  const FUND1 = () => new THREE.CatmullRomCurve3([V(-1900, 900, -1500), V(-1100, 520, -1250), V(-560, 200, -1050), V(-330, 90, -920)]);
  const FUND2 = () => new THREE.CatmullRomCurve3([V(-1100, 520, -1250), V(-300, 330, -1550), V(180, 120, -1690)]);
  const CAP = () => new THREE.CatmullRomCurve3([at('cloud', 70, 30), V(20, 250, -1330), at('dev', 165, 35)]);
  const arc = (a, b, lift) => new THREE.CatmullRomCurve3([a, a.clone().lerp(b, .5).add(V(0, lift, 0)), b]);
  const matsOf = g => { const out = []; g.traverse(o => { if (o.material) (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => { if (!out.some(d => d.m === m)) out.push({ m, e0: m.emissiveIntensity, c0: m.color ? m.color.clone() : null }); }); }); return out; };
  const siteLabels = (w, t0, st = 'font-size:24px', t1) => { L(w, at('fab', 160), 'chip maker', t0, t1, 'plabel', st); L(w, at('cloud', 130), 'cloud company', t0 + .2, t1, 'plabel', st); L(w, at('dev', 250), 'AI developer', t0 + .4, t1, 'plabel', st); };

  // ── A1 · 448.03–455.0 · "To understand the financial risks, imagine a simplified artificial intelligence economy."
  // The camera settles from altitude onto the survey; grid and site rings are surveyed in on "simplified" (451.81);
  // the four parties are named in turn through "artificial intelligence economy" (452.3–454.4).
  S.A1 = { t0: 448.0333, t1: 455.0, base: 'A1', keepLabels: true, staticShadow: true, clear: 0,
    labT: [['chip maker', 452.35], ['cloud company', 452.85], ['AI developer', 453.35], ['businesses', 453.9]],
    build(w) { const r = { rings: [] }; w.S.traverse(o => { if (o.type === 'GridHelper') r.grid = o; if (o.geometry && o.geometry.type === 'RingGeometry') r.rings.push(o); });
      w.labels.forEach(l => { if (l.html.includes('businesses')) l.st += 'margin-top:-70px;margin-left:-60px'; }); return r; },
    cam: camPath([{ t: 448.0333, p: V(700, 6900, 3300), l: V(-60, 0, -1700), fov: 40 }, { t: 451.8, p: V(1250, 4500, 2000), l: V(-60, 0, -1580), fov: 40 }, { t: 455.6, p: V(1520, 3260, 1270), l: V(-60, 0, -1500), fov: 40 }], { out: false }),
    update(w, r, t) { r.grid.material.opacity = .45 * sm(t, 451.6, 452.6); r.grid.scale.setScalar(.92 + .08 * sm(t, 451.6, 452.8));
      r.rings.forEach((g, i) => { const k = sm(t, 451.9 + i * .18, 452.6 + i * .18); g.scale.setScalar(Math.max(.001, .4 + .6 * k)); g.material.opacity = .55 * k; }); } };

  // ── A2 · 455.0–460.0 · "A semiconductor manufacturer produces advanced computing chips."
  // The fab's shipping dock. The forklift brings the last pallet across the apron; the trailer doors swing shut (457.5);
  // the truck pulls away from the dock on "computing chips" (458.4–460), wheels turning; the chips are labelled on "chips" (459.0).
  S.A2 = { t0: 455.0, t1: 460.0, base: 'A2', keepLabels: true, clear: 260,
    labT: [['chip maker', 455.45]],
    build(w) { const r = w.refs; w.labels = w.labels.filter(l => !l.html.includes('ready to ship'));
      r.doors = r.truck.children.filter(o => o.isGroup && Math.abs(Math.abs(o.rotation.y) - 1.75) < .01); r.doors.forEach(d => d.userData.r0 = d.rotation.y);
      r.z0 = r.truck.position.z; r.pal = r.fork.children[r.fork.children.length - 1]; r.py0 = r.pal.position.y;
      L(w, () => r.truck.localToWorld(V(-6, 19, 0)), 'chips, ready to ship', 458.95, undefined, 'plabel', 'border-color:#ffc24a;transform:translate(-50%,-100%)');
      return r; },
    cam: (() => { const F = []; return t => { const r = SHOTS.A2._r; return r.cp(t); }; })(),
    update(w, r, t) {
      // forklift: (76, 93) → its stop by the dock (62.5, 82), turning as it goes; forks raise on arrival
      const k = ease3(ramp(t, 455.0, 457.1)); const p0 = V(77, 0, 94), p1 = V(62.5, 0, 82); r.fork.position.copy(p0.clone().lerp(p1, k));
      r.fork.rotation.y = lerp(2.46, Math.PI / 2 + .25, sm(t, 456.4, 457.3)); r.pal.position.y = r.py0 + .5 * sm(t, 457.1, 457.7);
      r.doors.forEach(d => { d.rotation.y = d.userData.r0 * (1 - ease3(ramp(t, 457.3, 458.2))); });
      const tt = Math.max(0, t - 458.35), d = 4.6 * tt * tt; r.truck.position.z = r.z0 + d; roll(r.truck, d, .43); } };
  { const D = S.A2; const b = D.build; D.build = (w, c) => { const r = b(w, c); const LW = p => r.L.localToWorld(p.clone());
      r.cp = camPath([{ t: 455.0, p: LW(V(91, 4.2, 113)), l: LW(V(50, 8, 74)), fov: 44 }, { t: 457.6, p: LW(V(85, 3.6, 107)), l: LW(V(45, 8.6, 74)), fov: 44 }, { t: 460.0, p: LW(V(81, 3.3, 103)), l: LW(V(44, 8.4, 84)), fov: 44 }], { out: false });
      D._r = r; w.cp = r.cp; return r; }; }

  // ── A3 · 460.0–463.6 · "A cloud computing company purchases those"
  // The same truck on the valley road, tracked from behind; the cloud company's campus opens up ahead; named on "cloud" (460.35).
  S.A3 = { t0: 460.0, t1: 463.6, base: 'A3', keepLabels: true, clear: 170,
    labT: [['cloud company', 460.35]],
    build(w) { const r = w.refs; w.labels = w.labels.filter(l => !l.html.startsWith('chips')); r.len = r.g.roadCurve.getLength();
      L(w, () => r.truck.localToWorld(V(-4, 23, 0)), 'chips', 461.65, undefined, 'plabel', 'border-color:#ffc24a;transform:translate(-50%,-100%)');
      r.u = t => .112 + (t - 460) * 38 / r.len;
      r.cam = t => { const g = r.g, u = r.u(t), q = g.roadCurve.getPointAt(u), tg = g.roadCurve.getTangentAt(u).normalize(), y = valleyH(q.x, q.z, g.pads);
        let side = V(-tg.z, 0, tg.x); if (valleyH(q.x + side.x * 200, q.z + side.z * 200, g.pads) > valleyH(q.x - side.x * 200, q.z - side.z * 200, g.pads)) side.negate();
        const k = sm(t, 460.0, 463.6), back = lerp(64, 86, k), sd = lerp(24, 34, k), up = lerp(20, 34, k);
        const look = q.clone().addScaledVector(tg, 140).lerp(at('cloud', 0), lerp(.26, .4, k)); look.y = y + lerp(14, 26, k);
        return { p: V(q.x - tg.x * back + side.x * sd, y + up, q.z - tg.z * back + side.z * sd), l: look, fov: 42 }; };
      w.cp = r.cam; return r; },
    cam: t => ({ p: V(0, 0, 0), l: V(0, 0, -1), fov: 42 }),
    update(w, r, t) { const u = r.u(t); onRoad(r.truck, r.g, u); roll(r.truck, (u - .112) * r.len); } };

  // ── A3b · 463.6–466.6 · "chips and installs them inside a data centre."
  // Inside the hall. On "installs" (463.71) the chips leave the crate one by one and arc into the sockets of the server
  // sled; on "data centre" (465.45) they are labelled installed and the sled slides home into its rack.
  S.A3b = { t0: 463.6, t1: 466.6, base: 'A3b', keepLabels: false, clear: 0, preset: 'hall',
    build(w) { const r = w.refs; w.S.updateMatrixWorld(true);
      r.crateChips = r.cart.children.filter(o => o.geometry && o.geometry.parameters && Math.abs(o.geometry.parameters.width - .9) < .01 && Math.abs(o.geometry.parameters.height - .12) < .01);
      r.crateChips.forEach(o => o.visible = false); r.sx0 = r.sled.position.x;
      r.fly = r.chips.map((c, k) => { const src = r.crateChips[k] || r.crateChips[0]; const a = r.sled.worldToLocal(r.cart.localToWorld(src.position.clone())); return { c, a, b: c.position.clone() }; });
      L(w, () => r.sled.localToWorld(V(0, 3.6, -1)), 'chips, installed<small>in the cloud company\'s data centre</small>', 465.45, undefined, 'plabel', 'border-color:#ffc24a');
      return r; },
    cam: camPath([{ t: 463.6, p: V(-3.2, 15.2, 1.8), l: V(5.6, 9.0, -13.6), fov: 44 }, { t: 465.5, p: V(-1.6, 14.6, -1.2), l: V(6.2, 9.6, -13.2), fov: 42 }, { t: 466.6, p: V(-1.0, 14.2, -2.4), l: V(8.0, 10.2, -12.8), fov: 42 }], { out: false }),
    update(w, r, t) { r.fly.forEach(({ c, a, b }, k) => { const t0 = 463.75 + k * .27, x = ease3(ramp(t, t0, t0 + .55));
        c.position.copy(a).lerp(b, x); c.position.y += Math.sin(Math.PI * x) * 3.2; c.scale.setScalar(lerp(.53, 1, x)); c.rotation.y = (1 - x) * .9; });
      r.sled.position.x = r.sx0 + 8.3 * ease3(ramp(t, 465.65, 466.55)); } };

  // ── A3c · 466.6–474.7 · "An AI developer rents computing capacity from that cloud company to train and operate its models."
  // Aerial, from the cloud campus down the valley to the developer's tower. The capacity line grows from cloud to
  // developer on "rents" (468.06); capacity flows along it; the tower's training glow pulses through "train … models".
  S.A3c = { t0: 466.6, t1: 474.7, staticShadow: true, clear: 0,
    build(w) { const g = valley(w, { money: false, trucks: false, mistOp: .04 }); const r = { g };
      r.cap = growTube(w.S, CAP(), 0xa8dcff, 3.2, { head: 70 }); r.capP = pulses(w.S, CAP(), 0xe0f4ff, 10, 34, .95);
      r.train = glow(w.S, at('dev', 120, 40), 0x9fd8ff, 260, 0);
      L(w, at('cloud', 120), 'cloud company', 466.8); L(w, at('dev', 250), t => 'AI developer' + sub(t, 471.4, 'trains and runs its models'), 467.42);
      L(w, CAP().getPointAt(.5).add(V(0, 26, 0)), 'computing capacity<small>rented from the cloud company</small>', 469.2, undefined, 'plabel', 'border-color:#a8dcff');
      aimShadow(w, V(0, 0, -1300), 1200, V(-.6, .8, .3)); w.R.toneMappingExposure = 1.6; w.S.fog.density = .00006; w.moon.intensity = 1.8; return r; },
    cam: camPath([{ t: 466.6, p: V(940, 720, -2060), l: V(160, 60, -1620), fov: 40 }, { t: 469.6, p: V(760, 860, -1120), l: V(-10, 110, -1310), fov: 40 }, { t: 474.7, p: V(330, 560, -380), l: V(-250, 120, -930), fov: 40 }], { out: false }),
    update(w, r, t) { const u = ease3(ramp(t, 468.0, 469.6)); r.cap.set(u); r.capP.set(t, .32, sm(t, 469.4, 470.0));
      r.train.material.opacity = sm(t, 471.2, 471.9) * (.35 + .2 * Math.sin((t - 471.2) * 4.2)); } };

  // ── A4 · 474.7–486.0 · "Finally, businesses and individual customers pay to use the resulting AI services. Money moves
  // through the system, supporting revenue at every stage." The town: payments rise from the homes on "pay" (477.5),
  // services come down the valley on "services" (479.92); then the gold line runs up the valley from the town on
  // "Money moves" (481.3), the camera craning up behind it, revenue marked at each stage as the line arrives (483.8–485.0).
  S.A4 = { t0: 474.7, t1: 486.0, staticShadow: true, clear: 300,
    build(w) { const g = valley(w, { townGlow: 320, mistOp: .08, money: false }); const r = { g }; const mc = MONEY(); r.mc = mc;
      r.money = growTube(w.S, mc, 0xffc24a, 2.4, { head: 60 }); r.mp = pulses(w.S, mc, 0xffd27a, 46, 30, 1);
      seed(21); r.up = []; for (let i = 0; i < 40; i++) { const x = (rnd() - .5) * 900, z = 100 + (rnd() - .5) * 500, y0 = valleyH(x, z, g.pads) + 14; r.up.push({ s: glow(w.S, V(x, y0, z), 0xffc24a, 20 + rnd() * 12, 0), a: V(x, y0, z), h: 40 + rnd() * 60, d: rnd() * .8 }); }
      const svc = new THREE.CatmullRomCurve3([V(-240, 150, -760), V(-150, 120, -360), V(-40, 90, -60), V(0, 40, 140)]); r.svc = pulses(w.S, svc, 0xcfeaff, 16, 26, .95);
      L(w, V(-215, 70, 300), t => 'businesses &amp; customers' + sub(t, 477.4, 'pay to use AI services'), 475.56);
      L(w, V(-160, 150, -420), 'AI services', 479.85, 481.6, 'note', 'font-size:28px;color:#cfeaff');
      const st = [['dev', 483.83, 230], ['cloud', 484.71, 130], ['fab', 485.01, 150]]; st.forEach(([k, t0, dy]) => L(w, at(k, dy), 'revenue', t0, undefined, 'plabel', 'border-color:#ffc24a;font-size:22px'));
      aimShadow(w, V(0, 0, -100), 900); return r; },
    cam: camPath([{ t: 474.7, p: V(200, 220, 1010), l: V(-80, 60, -900), fov: 42 }, { t: 481.3, p: V(140, 200, 860), l: V(-90, 70, -900), fov: 42 }, { t: 483.9, p: V(460, 640, 820), l: V(-150, 40, -1150), fov: 42 }, { t: 486.0, p: V(860, 1300, 820), l: V(-100, 0, -1420), fov: 41 }], { out: false }),
    update(w, r, t) { r.up.forEach(({ s, a, h, d }) => { const k = ease3(ramp(t, 477.3 + d, 478.9 + d)); s.position.copy(a).add(V(0, h * k, 0)).lerp(V(30, 46, 60), ease(ramp(t, 478.6 + d, 479.8 + d)));
        s.material.opacity = .9 * sm(t, 477.3 + d, 477.6 + d) * (1 - sm(t, 479.4 + d, 479.9 + d)); });
      r.svc.set(t, .45, sm(t, 479.8, 480.2) * (1 - sm(t, 481.6, 482.2)));
      const u = t < 483.83 ? .375 * ease3(ramp(t, 481.4, 483.83)) * 1 : t < 484.71 ? lerp(.375, .75, ramp(t, 483.83, 484.71)) : lerp(.75, 1, ease(ramp(t, 484.71, 485.1)));
      r.money.set(u); r.mp.set(t, .055, sm(t, 481.6, 482.2), u); } };

  // ── A5 · 486.0–503.2 · "In this simplified chain, only the final customers bring in new revenue from outside. Investors
  // and lenders can also put money in, but that is funding, not sales. When customer demand expands, the entire network
  // can benefit." Overhead: the industry's boundary is drawn on "chain" (486.99); the gate where customers' money enters
  // glows on "outside" (490.97); funding pipes grow over the ridge on "Investors" (492.89), "funding, not sales" (496.17);
  // then demand expands (499.0): the town brightens, the money line thickens, every site brightens on "benefit" (502.15).
  S.A5 = { t0: 486.0, t1: 503.2, staticShadow: true, clear: 0,
    build(w) { const g = valley(w, { mistOp: .03, money: false }); const r = { g }; const mc = MONEY();
      conduit(w, mc, 0xffc24a, 2.4, 0); r.mp = pulses(w.S, mc, 0xffd27a, 46, 30, 1); r.fat = new THREE.Mesh(new THREE.TubeGeometry(mc, 300, 6, 10), new THREE.MeshBasicMaterial({ color: 0xffc24a, transparent: true, opacity: 0, depthWrite: false })); w.S.add(r.fat);
      const pts = []; for (let i = 0; i <= 240; i++) { const a = i / 240 * Math.PI * 2, x = -60 + Math.cos(a) * 760, z = -1760 + Math.sin(a) * 1180; pts.push(V(x, valleyH(x, z, g.pads) + 6, z)); }
      r.bl = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineDashedMaterial({ color: 0xf2ead8, dashSize: 26, gapSize: 18, fog: false, transparent: true })); r.bl.computeLineDistances(); w.S.add(r.bl);
      const gate = at('town', 0, -580, -60), gy = valleyH(gate.x, gate.z, g.pads); r.gate = glow(w.S, V(gate.x, gy + 50, gate.z), 0xffc24a, 220, 0);
      r.f1 = growTube(w.S, FUND1(), 0x6ab4ff, 3, { head: 50 }); r.f2 = growTube(w.S, FUND2(), 0x6ab4ff, 3, { head: 50 }); r.p1 = pulses(w.S, FUND1(), 0x9ccfff, 10, 24); r.p2 = pulses(w.S, FUND2(), 0x9ccfff, 8, 24);
      seed(31); r.town = []; for (let i = 0; i < 160; i++) { const a = rnd() * 6.283, rr = Math.sqrt(rnd()), x = Math.cos(a) * 760 * rr, z = 150 + Math.sin(a) * 300 * rr; r.town.push(glow(w.S, V(x, valleyH(x, z, g.pads) + 4, z), [0xffd9a0, 0xffe2b0][i % 2], 7 + rnd() * 5, 0)); }
      r.sites = ['fab', 'cloud', 'dev'].map(k => glow(w.S, at(k, 60), 0xffc890, 520, 0));
      siteLabels(w, 486.3); L(w, V(720, 40, -1500), 'the industry', 487.6, undefined, 'note', 'font-size:28px;color:#f2ead8');
      L(w, V(gate.x, gy + 90, gate.z), t => 'new money, from outside' + sub(t, 491.3, 'only customers\' payments are sales'), 490.9, 498.6, 'plabel', 'border-color:#ffc24a');
      L(w, V(-1100, 560, -1250), t => 'investors &amp; lenders' + sub(t, 496.17, 'funding, not sales'), 492.89, 498.6, 'plabel', 'border-color:#6ab4ff');
      aimShadow(w, V(0, 0, -1300), 2600, V(-.9, .5, .2)); w.S.fog.density = .00005; w.R.toneMappingExposure = 1.8; return r; },
    cam: camPath([{ t: 486.0, p: V(1560, 2760, 1160), l: V(-120, 0, -1350), fov: 40 }, { t: 492.5, p: V(1390, 2720, 1290), l: V(-130, 0, -1340), fov: 40 }, { t: 498.4, p: V(1130, 2600, 1400), l: V(-140, 0, -1300), fov: 40 }, { t: 503.2, p: V(640, 1240, 1060), l: V(-110, 0, -1050), fov: 40 }], { out: false }),
    update(w, r, t) { r.mp.set(t, lerp(.03, .055, sm(t, 499.3, 500.6))); r.bl.geometry.setDrawRange(0, Math.floor(241 * ease(ramp(t, 486.9, 488.4)))); r.bl.material.opacity = 1 - .5 * sm(t, 498.6, 499.4);
      r.gate.material.opacity = .55 * sm(t, 490.4, 491.2) * (1 - .6 * sm(t, 498.6, 499.6));
      r.f1.set(ease3(ramp(t, 492.89, 494.6))); r.f2.set(ease3(ramp(t, 493.5, 495.2))); r.p1.set(t, .12, sm(t, 494.4, 495.0)); r.p2.set(t, .14, sm(t, 495.0, 495.6));
      const dem = sm(t, 499.0, 500.4); r.town.forEach((s, i) => s.material.opacity = .85 * sm(t, 499.0 + (i % 20) * .05, 499.6 + (i % 20) * .05)); r.fat.material.opacity = .28 * sm(t, 499.5, 500.8);
      r.sites.forEach((s, i) => s.material.opacity = .32 * sm(t, 501.9 + i * .12, 502.7 + i * .12)); } };

  // ── G · 503.2–510.8 · "Chip manufacturers sell more processors. Cloud companies rent more computing capacity."
  // Aerial: a convoy leaves the fab down the valley road ("sell" 504.37); the camera travels on to the cloud campus,
  // where the halls light up bank by bank and the capacity line to the developer thickens ("rent more" 507.83–509.35).
  S.G = { t0: 503.2, t1: 510.8, clear: 0,
    build(w) { const g = valley(w, { money: false, trucks: false, mistOp: .04 }); const r = { g }; r.len = g.roadCurve.getLength();
      conduit(w, MONEY(), 0xffc24a, 2.4, 0, { op: .7 }); r.mp = pulses(w.S, MONEY(), 0xffd27a, 46, 30, 1);
      r.cap = growTube(w.S, CAP(), 0xa8dcff, 3.2, { head: 0 }); r.cap.set(1); r.capP = pulses(w.S, CAP(), 0xe0f4ff, 10, 34, .95);
      r.capFat = new THREE.Mesh(new THREE.TubeGeometry(CAP(), 200, 7.5, 10), new THREE.MeshBasicMaterial({ color: 0xa8dcff, transparent: true, opacity: 0, depthWrite: false })); w.S.add(r.capFat);
      r.trucks = [0, 1, 2, 3].map(i => truck2(w.S, 0, 0, 0, 0, { s: 1, shadow: false, spotI: 5e4, cab: [0x8e2a22, 0x2a4a6a, 0x8e2a22, 0x3a5a3a][i] }));
      SB2.campusLights(w, 'cloud'); const [cx, cy, cz] = SITE.cloud; r.banks = [];
      for (let row = 0; row < 6; row++) for (let k = 0; k < 7; k++) { const lx = -170 + k * 56, lz = -120 + row * 48, a = -.2, x = cx + lx * Math.cos(a) + lz * Math.sin(a), z = cz - lx * Math.sin(a) + lz * Math.cos(a); r.banks.push([glow(w.S, V(x, cy + 95, z), 0xbfe6ff, 46, 0), row]); }
      L(w, V(-150, 70, -2420), t => 'chip maker' + sub(t, 504.37, 'sells more processors'), 503.31, undefined, 'plabel', 'border-color:#ffc24a');
      L(w, at('cloud', 120), t => 'cloud company' + sub(t, 507.83, 'rents out more capacity'), 506.91);
      aimShadow(w, V(60, 0, -2100), 900, V(-.5, .8, .3)); w.R.toneMappingExposure = 1.5; w.S.fog.density = .00006; w.moon.intensity = 1.8; return r; },
    cam: camPath([{ t: 503.2, p: V(-560, 360, -2180), l: V(-60, 30, -2330), fov: 40 }, { t: 505.6, p: V(-400, 420, -2120), l: V(0, 30, -2200), fov: 40 }, { t: 507.8, p: V(-60, 680, -2000), l: V(210, 30, -1800), fov: 40 }, { t: 510.8, p: V(700, 600, -1330), l: V(250, 30, -1720), fov: 40 }], { out: false }),
    update(w, r, t) { r.mp.set(t, .055); r.trucks.forEach((tk, i) => { const d = (t - 503.2) * 36, u = .006 + i * .03 + d / r.len; onRoad(tk, r.g, Math.min(.98, u)); roll(tk, d); });
      r.banks.forEach(([s, row]) => s.material.opacity = .8 * sm(t, 507.9 + row * .28, 508.4 + row * .28));
      r.capFat.material.opacity = .3 * sm(t, 508.2, 509.4); r.capP.set(t, lerp(.32, .55, sm(t, 508.2, 509.4))); } };

  // ── A6 · 510.8–518.5 · "AI developers attract more customers. And investors anticipate higher future profits."
  // Low on the developer's tower: payments arrive along the road and the tower lights up ("attract more customers"
  // 512.07–513.15); then the camera tilts up to the west ridge, where the investors' funding pipe brightens ("investors"
  // 514.64, "higher future profits" 516.38–517.26).
  S.A6 = { t0: 510.8, t1: 518.5, clear: 320,
    build(w) { const g = valley(w, { townGlow: 300, mistOp: .05, money: false }); const r = { g }; const [x, y, z] = SITE.dev;
      conduit(w, MONEY(), 0xffc24a, 2.4, 0, { op: .8 }); r.mp = pulses(w.S, MONEY(), 0xffd27a, 46, 30, 1);
      r.crane = place(w.S, 'crane', {}, x + 40, y + 150, z - 10, .25, 1);
      r.dm = matsOf(g.dev); r.dm.forEach(d => { if (d.e0 !== undefined) d.m.emissiveIntensity = d.e0 * .4; });
      const pay = new THREE.CatmullRomCurve3([V(x - 260, y + 30, z + 360), V(x - 120, y + 40, z + 260), V(x - 30, y + 50, z + 120)]); r.pay = pulses(w.S, pay, 0xffc24a, 18, 14, .95);
      r.f1 = growTube(w.S, FUND1(), 0x6ab4ff, 3, { head: 0 }); r.f1.set(1); r.f1.material.opacity = .35; r.p1 = pulses(w.S, FUND1(), 0x9ccfff, 12, 26);
      r.ffat = new THREE.Mesh(new THREE.TubeGeometry(FUND1(), 200, 8, 10), new THREE.MeshBasicMaterial({ color: 0x6ab4ff, transparent: true, opacity: 0, depthWrite: false })); w.S.add(r.ffat);
      L(w, V(x - 30, y + 230, z + 10), t => 'AI developer' + sub(t, 512.07, 'more customers'), 511.2);
      L(w, V(-1100, 560, -1250), t => 'investors' + sub(t, 516.38, 'expect higher future profits'), 514.64, undefined, 'plabel', 'border-color:#6ab4ff');
      aimShadow(w, V(x, y, z), 420); return r; },
    cam: (() => { const [x, y, z] = SITE.dev; return camPath([{ t: 510.8, p: V(x + 230, y + 10, z + 340), l: V(x - 10, y + 110, z), fov: 44 }, { t: 514.3, p: V(x + 275, y + 18, z + 410), l: V(x - 20, y + 150, z), fov: 44 }, { t: 518.5, p: V(x + 420, y + 175, z + 570), l: V(-1000, 430, -1240), fov: 46 }], { out: false }); })(),
    update(w, r, t) { r.mp.set(t, .055); r.pay.set(t, .3, 1); const k = sm(t, 511.6, 513.4); r.dm.forEach(d => { if (d.e0 !== undefined) d.m.emissiveIntensity = d.e0 * lerp(.4, 1.15, k); });
      r.crane.rotation.y = .25 + .35 * ramp(t, 510.8, 518.5);
      const f = sm(t, 514.6, 516.0); r.f1.material.opacity = lerp(.35, .95, f); r.ffat.material.opacity = .25 * f; r.p1.set(t, lerp(.08, .2, f), lerp(.4, 1, f)); } };

  // ── F · 518.5–524.7 · "But what happens when businesses within this ecosystem also finance one another?"
  // High over the valley; the light turns colder; dashed lines draw between the three companies on "finance one another" (522.69–524.11).
  S.F = { t0: 518.5, t1: 524.7, staticShadow: true, clear: 0,
    build(w) { const g = valley(w, { money: false, townGlow: 140, mistOp: .06 }); const r = { g };
      r.money = conduit(w, MONEY(), 0xffc24a, 2.4, 0, { op: .55 }); r.mp = pulses(w.S, MONEY(), 0xffd27a, 46, 26, .8);
      const A = at('fab', 120, 120), B = at('dev', 220, 40, 60), C = at('cloud', 120, 60);
      r.d = [arc(A, B, 160), arc(B, C, 160), arc(C, A, 160)].map(c => dashGrow(w.S, c, 0xf2ead8, 3, 70, .9));
      siteLabels(w, 519.87); r.moon0 = w.moon.color.clone(); r.e0 = 1.5;
      aimShadow(w, V(-60, 0, -1700), 1400, V(-.9, .5, .2)); w.R.toneMappingExposure = 1.5; return r; },
    cam: camPath([{ t: 518.5, p: V(-1180, 1240, -40), l: V(-20, 40, -1780), fov: 40 }, { t: 524.7, p: V(-1480, 1480, -280), l: V(-20, 40, -1800), fov: 40 }], { out: false }),
    update(w, r, t) { const c = sm(t, 519.2, 522.4); w.moon.color.copy(r.moon0).lerp(new THREE.Color(0x8aa0d0), c); w.R.toneMappingExposure = lerp(1.5, 1.3, c); w.S.fog.density = lerp(.00005, .00008, c);
      r.money.material.opacity = lerp(.55, .3, c); r.mp.set(t, .05, lerp(1, .5, c));
      r.d.forEach((d, i) => d.set(ease(ramp(t, 522.69 + i * .45, 523.35 + i * .45)))); } };

  // ── A7 · 524.7–535.3 · "Imagine a chip manufacturer investing $1 billion in an AI developer, in exchange for shares.
  // That is an investment, not a sale." Close on the marked billion (rack focus). The figure counts up to "$1 billion"
  // (526.45–527.59); the books open; on "exchange for shares" (530.55) the cash slides away to the developer and a share
  // certificate slides in; the ledger rows land on their words; "not a sale" (534.05) sets chip-sale revenue at $0.
  S.A7 = { t0: 524.7, t1: 535.3, base: 'A7', keepLabels: false, clear: 0,
    badge: 'The marked billion · the stripe marks the chip maker\'s own money',
    build(w, c) { const fg = w.fg; const [fx, fy, fz] = SITE.fab; const bx = fx + 20, bz = fz + 160; const r = { c0: c.position.clone(), l0: V(bx + 1, fy + 27, bz - 1) };
      r.blk = new THREE.Group(); fg.add(r.blk); fg.children.slice().forEach(m => { if (m === r.blk) return; const p = m.geometry && m.geometry.parameters; if (p && p.width === 60) return; r.blk.add(m); });
      const cert = SB2.T(1024, 720, (g, W, H) => { g.fillStyle = '#efe6cf'; g.fillRect(0, 0, W, H); g.strokeStyle = '#3e5a48'; g.lineWidth = 14; g.strokeRect(22, 22, W - 44, H - 44); g.lineWidth = 3; g.strokeRect(48, 48, W - 96, H - 96);
        for (let k = 0; k < 30; k++) { g.strokeStyle = `rgba(62,90,72,${.08 + (k % 3) * .03})`; g.lineWidth = 1.5; g.beginPath(); for (let x = 60; x <= W - 60; x += 6) g.lineTo(x, 120 + Math.sin(x * .025 + k * .5) * (10 + k)); g.stroke(); }
        g.fillStyle = '#2a3a30'; g.textAlign = 'center'; g.font = 'bold 66px DejaVu Serif'; g.fillText('SHARE CERTIFICATE', W / 2, 250); g.font = 'bold 54px DejaVu Serif'; g.fillText('AI DEVELOPER', W / 2, 350);
        g.font = 'italic 30px DejaVu Serif'; g.fillText('a fictional company', W / 2, 395); g.font = '34px DejaVu Serif'; g.fillText('shares issued to', W / 2, 480); g.font = 'bold 44px DejaVu Serif'; g.fillText('CHIP MAKER', W / 2, 535);
        g.fillStyle = '#c8902a'; g.beginPath(); g.arc(W - 150, H - 140, 62, 0, 6.3); g.fill(); g.fillStyle = '#efe6cf'; g.font = 'bold 26px DejaVu Sans'; g.fillText('SEAL', W - 150, H - 130); });
      r.cert = new THREE.Group(); fg.add(r.cert); const sheet = box(r.cert, 24, .35, 16.9, 0, 0, 0, [std(0xe8dcc0), std(0xe8dcc0), std(0xffffff, .7, 0, { map: cert }), std(0xd8ccb0), std(0xe8dcc0), std(0xe8dcc0)]);
      r.cert.position.set(bx + 2, fy + 19.25, bz); r.cert.rotation.y = .12; r.certP = r.cert.position.clone();
      r.right = V(66, 0, -46).normalize();
      L(w, t => r.blk.localToWorld(V(bx, fy + 40, bz)), t => { const k = ease(ramp(t, 526.45, 527.59)); return k >= 1 ? '$1 billion' : '$' + Math.round(1e9 * k).toLocaleString('en-US'); }, 526.3, 530.7, 'plabel', 'border-color:#ffc24a;font-size:34px');
      L(w, () => r.cert.localToWorld(V(0, 14, 0)), t => 'shares in the AI developer' + sub(t, 533.13, 'an investment, not a sale'), 531.5, undefined, 'plabel', 'border-color:#ffc24a');
      w.overlay = t => { const row = (a, h) => `opacity:${sm(t, a, a + .4).toFixed(3)};transform:translateX(${(18 * (1 - sm(t, a, a + .4))).toFixed(1)}px);max-height:${(90 * sm(t, a - .1, a + .3)).toFixed(1)}px;overflow:hidden;${sm(t, a - .1, a + .3) < .01 ? 'padding-top:0;padding-bottom:0;border:0;' : ''}`;
        const card = (a) => `opacity:${sm(t, a, a + .45).toFixed(3)};transform:translateY(${(14 * (1 - sm(t, a, a + .45))).toFixed(1)}px)`;
        return `<div class="ledger" style="left:1250px;top:150px;width:560px;${card(528.6)}"><div class="lh">CHIP MAKER · BOOKS</div><div class="lr" style="${row(531.41)}"><span>investment in shares<i style="opacity:${sm(t, 533.13, 533.5).toFixed(3)}">an asset, not revenue</i></span><b>$1B</b></div><div class="lr" style="${row(534.05)}"><span>revenue from chip sales</span><b>$0</b></div></div>
          <div class="ledger" style="left:1250px;top:470px;width:560px;${card(529.41)}"><div class="lh">AI DEVELOPER · BOOKS</div><div class="lr" style="${row(530.55)}"><span>cash from investor<i>in exchange for shares</i></span><b>$1B</b></div></div>`; };
      return r; },
    cam: t => { const r = SHOTS.A7._r; return r.cp(t); },
    update(w, r, t) { const out = ease3(ramp(t, 530.45, 531.35)); r.blk.position.copy(r.right).multiplyScalar(80 * out).add(V(0, 3 * Math.sin(Math.PI * out), 0)); r.blk.visible = out < .999;
      const inn = ease3(ramp(t, 530.85, 531.7)); r.cert.position.copy(r.certP).addScaledVector(r.right, -60 * (1 - inn)); r.cert.visible = inn > .001; } };
  { const D = S.A7; const b = D.build; D.build = (w, c) => { const r = b(w, c); const p = r.c0, l = r.l0;
      r.cp = camPath([{ t: 524.7, p: p.clone().add(V(12, 6, 16)), l: l.clone().add(V(0, -1, 0)), fov: 30 }, { t: 529.0, p: p.clone().add(V(2, 1, 3)), l: l.clone(), fov: 30 }, { t: 535.3, p: p.clone().add(V(-5, -1.5, -7)), l: l.clone().add(V(-1, -1.5, 0)), fov: 30 }], { out: false });
      D._r = r; w.cp = r.cp; return r; }; }

  // ── A8 · 535.3–570.5 (and S2 · 627.4–639.1) · the loop, from above.
  // "That developer uses part of its funding to purchase computing services" — the marked money goes developer → cloud
  // (538.40–539.34). "The computing provider then purchases more chips from the original manufacturer" — cloud → chip
  // maker (542.48–545.0). "Each of these sales is genuine revenue" — both legs ticked (547.89). "But part of the money …
  // began as the chip maker's own investment" — the dashed investment leg draws from the chip maker to the developer
  // (551.65–553.9). "Each company may benefit" — the sites pulse (556.61). Then the camera pulls out to take in the town:
  // a thick loop of financing beside a thin thread from paying customers (564.25, 566.99).
  function loopRig(w, reprise) { const g = valley(w, { money: false, townGlow: 120, mistOp: .05 }); const r = { g };
    const A = at('fab', 120, 120), B = at('dev', 220, 40, 60), C = at('cloud', 120, 60);
    r.inv = arc(A, B, 140); r.svcC = arc(B, C, 140); r.chpC = arc(C, A, 140);
    r.svc = growTube(w.S, r.svcC, 0xffc24a, 4, { head: 0 }); r.chp = growTube(w.S, r.chpC, 0xffc24a, 4, { head: 0 }); r.invD = dashGrow(w.S, r.inv, 0xffc24a, 3.4, 70, .95);
    r.loopP = [r.inv, r.svcC, r.chpC].map(c => pulses(w.S, c, 0xffe2a0, 9, 40, 1));
    r.token = glow(w.S, B, 0xfff0c0, 120, 0); r.ring = glow(w.S, B, 0xffc24a, 230, 0);
    r.sites = ['fab', 'cloud', 'dev'].map(k => glow(w.S, at(k, 60), 0xffc890, 480, 0));
    r.thin = growTube(w.S, new THREE.CatmullRomCurve3([V(30, 46, 60), V(-120, 60, -400), at('dev', 60, 120)]), 0xffc24a, .9, { head: 30, op: .7 });
    r.svcOut = growTube(w.S, new THREE.CatmullRomCurve3([at('dev', 60, 120), V(-160, 90, -400), V(10, 50, 80)]), 0xbfe6ff, 2, { head: 40 });
    aimShadow(w, V(-60, 0, -1700), 1400, V(-.9, .5, .2)); w.R.toneMappingExposure = 1.5; return r; }
  S.A8 = { t0: 535.3, t1: 570.5, staticShadow: true, clear: 0, badge: 'The marked billion · the stripe marks the chip maker\'s own money',
    build(w) { const r = loopRig(w); siteLabels(w, 535.4);
      L(w, r.svcC.getPointAt(.5).add(V(0, 40, 0)), t => 'pays for computing services' + sub(t, 547.89, '✓ a sale · genuine revenue'), 538.4, 559.8, 'plabel', 'border-color:#ffc24a;font-size:22px;margin-left:150px;margin-top:40px');
      L(w, r.chpC.getPointAt(.5).add(V(0, 40, 0)), t => 'pays for more chips' + sub(t, 547.89, '✓ a sale · genuine revenue'), 543.38, 559.8, 'plabel', 'border-color:#ffc24a;font-size:22px;margin-left:40px;margin-top:40px');
      L(w, r.inv.getPointAt(.55).add(V(0, 40, 0)), t => 'the chip maker\'s investment' + sub(t, 553.27, 'its own money, coming back as chip sales'), 551.65, 559.8, 'plabel', 'border-color:#ffc24a;font-size:22px;margin-left:-300px;margin-top:10px');
      L(w, at('town', 90), 'paying customers', 564.25, undefined, 'plabel', 'border-color:#ffc24a;font-size:24px');
      L(w, V(-60, 330, -1750), 'financing from within the industry', 566.99, undefined, 'plabel', 'border-color:#f2ead8;font-size:24px');
      return r; },
    cam: (() => { const Cc = V(-60, 40, -1750), R = 1640, P = (deg, h) => V(Cc.x + R * Math.cos(deg * Math.PI / 180), h, Cc.z + R * Math.sin(deg * Math.PI / 180));
      return camPath([{ t: 535.3, p: P(136, 1420), l: V(-80, 40, -1680), fov: 42 }, { t: 547.0, p: P(124, 1460), l: V(-80, 40, -1680), fov: 42 }, { t: 559.6, p: P(112, 1500), l: V(-80, 40, -1660), fov: 42 },
        { t: 564.0, p: V(-950, 2500, 1300), l: V(-110, 0, -1150), fov: 40 }, { t: 570.5, p: V(-860, 2380, 1180), l: V(-110, 0, -1180), fov: 40 }], { out: false }); })(),
    update(w, r, t) { const s = ease3(ramp(t, 538.3, 539.7)), c = ease3(ramp(t, 542.45, 544.9)), d = ease(ramp(t, 551.65, 553.6));
      r.svc.set(s); r.chp.set(c); r.invD.set(d);
      // the marked money: at the developer, then along each purchase as it is named; it ends at the chip maker
      const tp = t < 538.3 ? r.svcC.getPointAt(0) : t < 539.7 ? r.svcC.getPointAt(s) : t < 542.45 ? r.svcC.getPointAt(1) : r.chpC.getPointAt(c);
      r.token.position.copy(tp); r.ring.position.copy(tp); const hl = sm(t, 553.0, 553.6) * (1 - sm(t, 556.0, 557.0));
      r.token.material.opacity = sm(t, 535.4, 536.0) * (1 - sm(t, 555.0, 556.0)); r.ring.material.opacity = (.35 + .45 * hl) * r.token.material.opacity; r.ring.scale.setScalar(230 * (1 + .4 * hl * (.6 + .4 * Math.sin(t * 7))));
      const all = sm(t, 554.4, 555.4); r.loopP.forEach(p => p.set(t, .11, all));
      r.sites.forEach((x, i) => x.material.opacity = .4 * sm(t, 556.4 + i * .1, 556.9 + i * .1) * (1 - .55 * sm(t, 558.4, 559.4)) * (.85 + .15 * Math.sin((t - 556.4) * 5)));
      r.thin.set(ease(ramp(t, 563.6, 565.0))); } };
  S.S2 = { t0: 627.4333, t1: 639.0667, staticShadow: true, clear: 0,
    build(w) { const r = loopRig(w, true); r.svc.set(1); r.chp.set(1); r.invD.set(1); r.thin.set(1); siteLabels(w, 627.6);
      L(w, V(10, 120, 80), 'useful technologies', 637.27, undefined, 'plabel', 'border-color:#bfe6ff;font-size:24px'); return r; },
    cam: camPath([{ t: 627.4333, p: V(-1550, 1150, -760), l: V(-60, 60, -1500), fov: 40 }, { t: 633.9, p: V(-1450, 1300, -150), l: V(-60, 40, -1400), fov: 40 }, { t: 639.0667, p: V(-1300, 1500, 450), l: V(-60, 20, -1250), fov: 40 }], { out: false }),
    update(w, r, t) { r.loopP.forEach(p => p.set(t, .1, 1)); r.svcOut.set(ease3(ramp(t, 636.6, 637.9))); } };

  // ── A9 · 570.5–578.17 · "And if the developer struggles, the chip maker can lose twice: on its investment, and on the
  // orders it expected." The developer's tower goes dark on "struggles" (571.38); the chip maker is named (572.50);
  // loss 1 on "investment" (574.98): the gold line of its investment breaks at the tower; loss 2 on "orders" (576.48):
  // the dock with the orders it expected falls dark.
  S.A9 = { t0: 570.5, t1: 578.1667, base: 'A9', keepLabels: false, staticShadow: true, clear: 300,
    build(w) { const r = w.refs; r.devM.forEach(d => { if (d.e0 !== undefined) d.m.emissiveIntensity = d.e0; if (d.c0) d.m.color.copy(d.c0); });
      const pts = r.pts; for (let i = 63; i < 70; i++) { const a = pts[i], b = pts[i + 1]; const seg = new THREE.Mesh(new THREE.CylinderGeometry(3, 3, a.distanceTo(b), 8), new THREE.MeshBasicMaterial({ color: 0xffc24a, transparent: true, opacity: .9 }));
        seg.position.copy(a).add(b).multiplyScalar(.5); seg.quaternion.setFromUnitVectors(V(0, 1, 0), b.clone().sub(a).normalize()); w.S.add(seg); r.segs.push({ seg, i, gap: true }); }
      r.segs.forEach(s => { s.c0 = s.seg.material.color.clone(); if (s.i >= 62) { s.seg.material.color.set(0xffc24a); s.seg.material.opacity = .9; } });
      r.gap.material.opacity = 0; w.S.traverse(o => { if (o.isSpotLight && o.color.getHex() === 0xffd2a0) { r.dock = o; r.dockI = o.intensity; } });
      r.lastLit.forEach(s => s.material.opacity = 0);
      const [x, y, z] = SITE.dev; L(w, V(x - 10, y + 250, z + 20), t => 'AI developer' + sub(t, 571.38, 'struggles'), 570.7, undefined, 'plabel', 'border-color:#d0503a');
      L(w, at('fab', 230), t => 'chip maker' + sub(t, 573.6, 'can lose twice'), 572.5, undefined, 'plabel', 'border-color:#d0503a');
      const [fx, fy, fz] = SITE.fab; w.g = null;
      w.overlay = (t, P) => { const a = P(pts[66]); const b = P(r.dockP); const op = (a0) => `opacity:${sm(t, a0, a0 + .45).toFixed(3)};transform:translateY(${(12 * (1 - sm(t, a0, a0 + .45))).toFixed(1)}px)`;
        const card = (x, y, n, tt, s, a0) => `<div style="position:absolute;left:${x}px;top:${y}px;width:330px;background:rgba(20,16,20,.86);border:2px solid #d0503a;border-radius:8px;padding:12px 16px;color:#fff;font:700 28px Inter;${op(a0)}">
          <span style="display:inline-block;width:38px;height:38px;border-radius:50%;background:#d0503a;text-align:center;line-height:38px;margin-right:10px">${n}</span>✗ ${tt}<div style="font:500 19px Inter;color:#f0c8b8;margin-top:6px">${s}</div></div>`;
        const l1 = sm(t, 574.5, 574.95), l2 = sm(t, 576.3, 576.75);
        return card(150, 250, 1, 'on its investment', 'its stake in the developer loses value', 574.55) + card(b.x - 170, b.y + 70, 2, 'on the orders it expected', 'chips it expected to sell to the industry', 576.3)
          + `<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><line x1="480" y1="300" x2="${lerp(480, a.x, l1)}" y2="${lerp(300, a.y, l1)}" stroke="#d0503a" stroke-width="3" opacity="${l1 > 0 ? 1 : 0}"/><line x1="${b.x}" y1="${b.y + 70}" x2="${b.x}" y2="${lerp(b.y + 70, b.y, l2)}" stroke="#d0503a" stroke-width="3" opacity="${l2 > 0 ? 1 : 0}"/></svg>`; };
      return r; },
    cam: camPath([{ t: 570.5, p: V(-670, 108, -170), l: V(-200, 138, -1500), fov: 38 }, { t: 578.1667, p: V(-600, 118, -290), l: V(-200, 142, -1500), fov: 38 }], { out: false }),
    update(w, r, t) { const k = sm(t, 571.3, 572.6); r.devM.forEach(d => { if (d.e0 !== undefined) d.m.emissiveIntensity = d.e0 * lerp(1, .06, k); if (d.c0) d.m.color.copy(d.c0).multiplyScalar(lerp(1, .16, k)); });
      r.lastLit.forEach((s, i) => s.material.opacity = .7 * sm(t, 571.6 + i * .06, 571.9 + i * .06) * (1 - sm(t, 572.0 + i * .22, 572.3 + i * .22) * (i % 3 ? 1 : .0)));
      const b = sm(t, 574.55, 575.1); r.segs.forEach(s => { if (s.gap) s.seg.material.opacity = .9 * (1 - b); else if (s.i >= 62) { s.seg.material.color.set(0xffc24a).lerp(s.c0, b); s.seg.material.opacity = lerp(.9, .315, b); } });
      r.gap.material.opacity = .8 * sm(t, 574.6, 575.0); if (r.dock) r.dock.intensity = r.dockI * lerp(1, .3, sm(t, 576.3, 577.3)); } };
  { const D = S.A9; const b = D.build; D.build = (w, c) => { const r = b(w, c); w.S.traverse(o => { if (o.isGroup && o.userData.info && o.position.x === SITE.fab[0] && o.position.z === SITE.fab[2]) { o.updateMatrixWorld(true); r.dockP = o.localToWorld(V(54, 4, 86)); } }); if (!r.dockP) r.dockP = at('fab', 4, 120); return r; }; }

  // ── A10 · 674.1–694.77 · "In the end, the entire investment chain must generate enough external economic value to
  // support the money being invested. Otherwise, the system becomes increasingly dependent on expectations about the
  // future. And expectations can change frighteningly quickly." The platform: the camera starts on the industry on
  // the deck ("entire investment chain" 675.26), descends the pillar to the town ("external economic value" 678.34),
  // pulls back to the whole structure ("support" 680.80); the scaffolds light as "expectations" (686.91); one buckles on
  // "frighteningly quickly" (691.73–692.59) and the deck holds on the pillar.
  S.A10 = { t0: 674.1, t1: 694.7667, base: 'A10', keepLabels: true, clear: 0, badge: 'A simplified model · metaphor, not to scale',
    labT: [['the AI industry', 675.26], ['paying customers', 678.34], ['expectations<small>one', 686.91], ['expectations', 686.91]],
    build(w) { const r = w.refs; w.labels.forEach(l => { if (l.html.includes('one gives way')) { l.html = t => 'expectations' + sub(t, 692.0, 'one gives way'); } else if (l.html === 'expectations') l.t0 = 687.2; });
      r.buckle(0); r.lat0 = r.lat.emissiveIntensity; return r; },
    cam: camPath([{ t: 674.1, p: V(760, 1210, 760), l: V(-80, 1010, -260), fov: 40 }, { t: 677.3, p: V(820, 1000, 1020), l: V(-40, 880, -160), fov: 40 }, { t: 679.6, p: V(640, 260, 1500), l: V(0, 170, 220), fov: 40 },
      { t: 683.0, p: V(1650, 1300, 2820), l: V(-60, 640, -150), fov: 40 }, { t: 689.6, p: V(1560, 1200, 2620), l: V(0, 590, -150), fov: 40 }, { t: 694.7667, p: V(1560, 1080, 2420), l: V(200, 600, -100), fov: 41 }], { out: false }),
    update(w, r, t) { r.lat.emissiveIntensity = r.lat0 * lerp(1, 2.6, sm(t, 685.6, 687.4));
      const x = ramp(t, 691.65, 692.75), b = ease3(x) + (t > 692.75 ? .06 * Math.exp(-(t - 692.75) * 4) * Math.sin((t - 692.75) * 16) : 0); r.buckle(clamp(b, 0, 1.08));
      r.deck.rotation.z = -.0035 * sm(t, 691.9, 692.7) + .0012 * Math.exp(-Math.max(0, t - 692.7) * 3) * Math.sin(Math.max(0, t - 692.7) * 12) * (t > 692.7 ? 1 : 0); } };
})();
