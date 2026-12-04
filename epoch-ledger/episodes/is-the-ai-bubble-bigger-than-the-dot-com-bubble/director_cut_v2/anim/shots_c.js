// Sequence C — "The Night Map": how losses spread (767.00–813.80 s). An aerial night view of a fictional region: a
// data-centre campus (the borrower), a bank district (the lender), neighbourhoods (households, pension funds) and
// shopping streets. Debt: a payment pulse that keeps its rhythm whatever demand does. Shares: rings that shrink and
// lines that let go, a soft wide dimming. Default: the campus goes dark, a red pulse reaches the bank, its credit
// lines retract one by one and a wave of dimming spreads. Every frame is a pure function of narration time t.
(() => {
  const { V, ramp, sm, lerp, clamp, camPath, growTube } = AN; const S = window.SHOTS;
  const BANK = V(0, 0, 0), CAMP = V(3400, 0, -2000);
  const NB = [V(-3600, 0, -2400), V(-2800, 0, 2300), V(900, 0, 2900), V(4300, 0, 1700), V(-5200, 0, 300), V(1600, 0, -4200)];
  const PAY = [768.93, 770.97, 772.55, 774.37, 775.67, 777.21, 778.58, 780.50];   // "payment due": a pulse lands on each beat
  let sd = 7; const rnd = () => { sd = (sd * 16807) % 2147483647; return (sd - 1) / 2147483646; };
  const sub = (t, a, txt) => `<small style="opacity:${sm(t, a, a + .45).toFixed(3)}">${txt}</small>`;
  const bump = (x, a, b) => sm(x, 0, a) * (1 - sm(x, a, b));

  S.C = { t0: 767.0, t1: 813.8, preset: 'night', clear: 0, kind: 'EXPLAINER', badge: 'A simplified model · fictional region',
    build(w) { const SC = w.S; SC.fog.density = .000025; w.R.toneMappingExposure = 1.0;
      // ground and the river: a dark ribbon catching a little moonlight
      const gm = new THREE.Mesh(new THREE.PlaneGeometry(40000, 40000), new THREE.MeshStandardMaterial({ color: 0x0c0f15, roughness: 1, map: SB.DETAIL })); gm.rotation.x = -Math.PI / 2; SC.add(gm);
      const river = new THREE.CatmullRomCurve3([V(-9000, 0, -600), V(-4200, 0, 800), V(-1300, 0, 1250), V(1800, 0, 700), V(4200, 0, -300), V(9000, 0, 300)]);
      { const n = 400, pos = [], idx = []; for (let i = 0; i <= n; i++) { const u = i / n, p = river.getPointAt(u), tg = river.getTangentAt(u), nx = -tg.z, nz = tg.x, wd = 110 + 40 * Math.sin(u * 17);
          pos.push(p.x + nx * wd, 1.5, p.z + nz * wd, p.x - nx * wd, 1.5, p.z - nz * wd); if (i < n) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }
        const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
        SC.add(new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: 0x05080e, roughness: .25, metalness: .3, side: THREE.DoubleSide }))); }
      const rp = river.getSpacedPoints(300); const nearRiver = (x, z) => rp.some(q => (q.x - x) ** 2 + (q.z - z) ** 2 < 170 * 170);
      // the lights: one point cloud, every light tagged with its kind and its distance from the bank
      const P = [], C = [], K = [], DB = [], PH = [], SZ = [];
      const add = (x, z, col, kind, sz) => { if (kind !== 1 && nearRiver(x, z)) return; P.push(x, 3, z); C.push(...col); K.push(kind); DB.push(Math.hypot(x - BANK.x, z - BANK.z)); PH.push(rnd()); SZ.push(sz); };
      const WARM = [1, .86, .62], SOD = [1, .66, .34], WHITE = [1, .95, .85], COOL = [.62, .82, 1], SHOP = [1, .8, .72];
      const district = (c, R, kind, dens, cols, sz) => { const a = rnd() * 1.2, ca = Math.cos(a), sa = Math.sin(a);
        for (let gx = -R; gx <= R; gx += 95) for (let s = -R; s <= R; s += 24) for (const [u, v] of [[gx, s], [s, gx]]) { const r = Math.hypot(u, v) / R; if (r > 1 || rnd() > dens * Math.exp(-r * r * 2.2)) continue;
          add(c.x + u * ca - v * sa + (rnd() - .5) * 8, c.z + u * sa + v * ca + (rnd() - .5) * 8, cols[(rnd() * cols.length) | 0], kind, sz * (.8 + rnd() * .5)); } };
      district(BANK, 1100, 0, .95, [WARM, WHITE, WHITE, [1, .8, .45]], 20);
      NB.forEach(c => district(c, 1350 + rnd() * 400, 2, 1.0, [SOD, SOD, WARM, WHITE], 20));
      [V(-6800, 0, -3400), V(6600, 0, -3600), V(-6400, 0, 3600), V(6200, 0, 4200), V(-1200, 0, -4600), V(3200, 0, 4800), V(-4600, 0, 4900), V(7400, 0, 300)].forEach(c => district(c, 700 + rnd() * 300, 2, .9, [SOD, WARM], 18));
      for (let i = 0; i < 3500; i++) add((rnd() - .5) * 17000, (rnd() - .5) * 12000, rnd() < .7 ? SOD : WARM, 2, 15);   // farms and lanes
      // shopping streets: one bright straight street through each neighbourhood
      const shops = NB.map(c => { const a = rnd() * 3.14, dx = Math.cos(a), dz = Math.sin(a); for (let s = -520; s <= 520; s += 9) for (const o of [-14, 14]) add(c.x + dx * s - dz * o, c.z + dz * s + dx * o, SHOP, 3, 19 + rnd() * 6); return c.clone().add(V(dx * 520, 0, dz * 520)); });
      // highways between districts: sodium chains
      const hw = [[BANK, CAMP], ...NB.map(c => [BANK, c]), [NB[0], NB[4]], [NB[1], NB[2]], [NB[2], NB[3]], [NB[3], CAMP], [NB[5], CAMP], [NB[0], NB[5]]];
      hw.forEach(([a, b]) => { const m = a.clone().lerp(b, .5).add(V((rnd() - .5) * 700, 0, (rnd() - .5) * 700)); const cv = new THREE.QuadraticBezierCurve3(a, m, b); const n = Math.round(cv.getLength() / 30);
        for (let i = 0; i <= n; i++) { const p = cv.getPointAt(i / n); for (const o of [-9, 9]) add(p.x + o, p.z + o * .3, SOD, 4, 13); } });
      // the data-centre campus: long halls outlined in cool light, roof rows
      for (let h = 0; h < 8; h++) { const x0 = CAMP.x - 700 + (h % 4) * 360, z0 = CAMP.z - 260 + Math.floor(h / 4) * 300;
        for (let s = 0; s <= 300; s += 14) { add(x0 + s, z0, COOL, 1, 17); add(x0 + s, z0 + 150, COOL, 1, 17); } for (let s = 0; s <= 150; s += 14) { add(x0, z0 + s, COOL, 1, 17); add(x0 + 300, z0 + s, COOL, 1, 17); }
        for (let r = 30; r < 150; r += 40) for (let s = 20; s < 290; s += 30) add(x0 + s, z0 + r, [.8, .9, 1], 1, 12); }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3));
      g.setAttribute('kind', new THREE.Float32BufferAttribute(K, 1)); g.setAttribute('dB', new THREE.Float32BufferAttribute(DB, 1)); g.setAttribute('ph', new THREE.Float32BufferAttribute(PH, 1)); g.setAttribute('sz', new THREE.Float32BufferAttribute(SZ, 1));
      const U = { uT: { value: 0 }, uCampus: { value: 1 }, uShop: { value: 0 }, uHome: { value: 0 }, uWave: { value: -1 }, uPix: { value: 1000 } };
      const pm = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
        vertexShader: `attribute vec3 color; attribute float kind; attribute float dB; attribute float ph; attribute float sz; uniform float uT, uCampus, uShop, uHome, uWave, uPix; varying vec3 vC;
          void main() { vec4 mv = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * mv; float b = 1.;
            if (kind == 1.) b *= uCampus; if (kind == 3.) b *= 1. - uShop; if (kind == 2.) b *= 1. - uHome;
            b *= 1. - .62 * smoothstep(uWave, uWave - 600., dB) * step(0., uWave);
            b *= .9 + .1 * sin(uT * 2.3 + ph * 6.283); vC = color * b * 1.3; gl_PointSize = max(3.4, sz * 1.25 * uPix / -mv.z); }`,
        fragmentShader: `varying vec3 vC; void main() { float d = length(gl_PointCoord - .5) * 2.; float a = exp(-d * d * 3.5) * (1. - smoothstep(.8, 1., d)); gl_FragColor = vec4(vC * a, 1.); }` });
      const pts = new THREE.Points(g, pm); pts.frustumCulled = false; SC.add(pts);
      // light pollution: soft glows over the districts
      const gBank = SB.glow(SC, V(0, 40, 0), 0xffc890, 3200, .22), gCamp = SB.glow(SC, V(CAMP.x, 40, CAMP.z), 0x9cc8ff, 2600, .3);
      NB.forEach(c => SB.glow(SC, V(c.x, 30, c.z), 0xffb070, 2300, .12));
      const flash = SB.glow(SC, V(0, 60, 0), 0xffe0a0, 1400, 0), flashR = SB.glow(SC, V(0, 60, 0), 0xff4030, 2000, 0);
      // debt: the payment line, campus → bank, and its pulses
      const payC = new THREE.CatmullRomCurve3([V(CAMP.x, 20, CAMP.z), V(1700, 420, -1000), V(0, 20, 0)]);
      const pay = growTube(SC, payC, 0xf2c66d, 9, { op: .6, head: 120 }); const packets = PAY.map(() => SB.glow(SC, V(), 0xffe2a0, 260, 0));
      const red = SB.glow(SC, V(), 0xff3a2a, 420, 0);
      // shares: rings round scattered households, their return lines to the company
      const homes = []; for (let i = 0; i < 12; i++) { const c = NB[i % NB.length]; homes.push(V(c.x + (rnd() - .5) * 1300, 6, c.z + (rnd() - .5) * 1300)); }
      const rings = homes.map(h => { const m = new THREE.Mesh(new THREE.RingGeometry(150, 178, 56), new THREE.MeshBasicMaterial({ color: 0x6fd3c8, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.copy(h); SC.add(m); return m; });
      const ret = homes.map(h => growTube(SC, new THREE.CatmullRomCurve3([h.clone().setY(10), h.clone().lerp(CAMP, .5).setY(300), V(CAMP.x, 12, CAMP.z)]), 0x6fd3c8, 4, { op: .5, head: 50 }));
      // the bank's thin credit lines to businesses across the map
      const biz = shops.concat(NB.map(c => c.clone().add(V(300, 0, -250))), [V(-1500, 0, -900), V(2200, 0, 1300)]);
      const credit = biz.map(b => growTube(SC, new THREE.CatmullRomCurve3([V(0, 14, 0), BANK.clone().lerp(b, .5).setY(180), b.clone().setY(10)]), 0xffd28a, 3.2, { op: .42, head: 40 }));
      // a thin cloud layer drifting between camera and map
      const clouds = []; for (let i = 0; i < 9; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: SB.CLOUD, color: 0xa8b4d0, transparent: true, opacity: .055, depthWrite: false }));
        s.position.set(-6000 + i * 1500, 1100 + (i % 3) * 260, -3000 + ((i * 1700) % 6000)); s.scale.set(2600, 1500, 1); SC.add(s); clouds.push([s, s.position.x]); }
      // labels on their words
      const L = (p, html, t0, t1, st = '') => w.labels.push({ p, html, cls: 'plabel', st: 'font-size:30px;' + st, t0, t1 });
      L(V(CAMP.x, 60, CAMP.z + 330), 'data-centre campus<small>the borrower</small>', 767.4, undefined, 'border-color:#9cc8ff');
      L(V(0, 60, -520), 'bank district<small>the lender</small>', 769.3, undefined, 'border-color:#ffc24a');
      L(V(1700, 470, -1000), t => 'payment due' + sub(t, 778.58, 'interest, every quarter'), 768.5, 781.3, 'border-color:#f2c66d;font-size:26px');
      L(V(NB[1].x, 60, NB[1].z - 700), t => 'shareholders' + sub(t, 789.87, 'cannot demand their money back'), 783.0, 791.9, 'border-color:#6fd3c8');
      L(V(NB[1].x, 60, NB[1].z - 700), t => 'pension funds &amp; households' + sub(t, 797.69, 'spend less as savings fall'), 793.8, 802.3, 'border-color:#6fd3c8');
      L(V(NB[2].x, 60, NB[2].z - 1150), 'shopping streets', 797.9, 802.3, 'border-color:#ff9f8a;font-size:26px');
      L(V(CAMP.x - 760, 60, CAMP.z + 150), 'default', 805.5, undefined, 'border-color:#d0503a;color:#ffb0a0');
      L(V(0, 60, 520), 'lending cut back', 809.3, undefined, 'border-color:#d0503a');
      return { U, pay, packets, red, flash, flashR, rings, ret, credit, clouds, gCamp, gBank, payC }; },
    cam: camPath([
      { t: 767.0, p: V(3400, 1300, -1420), l: V(3400, 0, -2000), fov: 40 }, { t: 770.4, p: V(1720, 3000, 360), l: V(1700, 0, -1000), fov: 40 },
      { t: 780.9, p: V(1600, 3150, 470), l: V(1650, 0, -950), fov: 40 }, { t: 783.4, p: V(0, 6700, 3000), l: V(0, 0, 0), fov: 40 },
      { t: 791.5, p: V(-300, 6900, 3300), l: V(-300, 0, 200), fov: 40 }, { t: 798.6, p: V(-700, 6000, 3300), l: V(-600, 0, 600), fov: 40 },
      { t: 804.7, p: V(1700, 3300, 500), l: V(1700, 0, -1000), fov: 40 }, { t: 808.4, p: V(1300, 3550, 900), l: V(1300, 0, -700), fov: 40 },
      { t: 810.7, p: V(300, 6900, 3100), l: V(300, 0, 0), fov: 40 }, { t: 813.8, p: V(250, 7200, 3250), l: V(250, 0, 0), fov: 40 }]),
    update(w, r, t, cam) { const U = r.U; U.uT.value = t; U.uPix.value = w.R.getDrawingBufferSize(new THREE.Vector2()).y / 2 / Math.tan(cam.fov / 2 * Math.PI / 180);
      // debt: the line draws, then a pulse arrives on every beat, demand or no demand
      r.pay.set(sm(t, 767.6, 768.7)); let fl = 0;
      r.packets.forEach((p, i) => { const b = PAY[i], u = ramp(t, b - 1.0, b); p.material.opacity = u > 0 && u < 1 ? .95 : 0; p.position.copy(r.payC.getPointAt(sm(u, 0, 1) * .98 + .01)); fl += bump(t - b, .08, .45); });
      r.flash.material.opacity = .55 * clamp(fl);
      const payOp = .6 - .35 * sm(t, 781.4, 782.6) + .3 * sm(t, 804.6, 805.4); r.pay.material.opacity = payOp;
      r.pay.material.color.setHex(0xf2c66d).lerp(new THREE.Color(0xff4a3a), sm(t, 805.3, 805.9));
      r.gCamp.material.opacity = .3 - .22 * sm(t, 773.1, 774.6) - .08 * sm(t, 805.0, 805.6);      // "customer demand weakens": the campus glow fades
      // shares: rings appear, shrink as the price falls; return lines let go
      r.rings.forEach((m, i) => { const a = sm(t, 782.3 + i * .08, 782.8 + i * .08), s = lerp(1, .5, sm(t, 785.4 + i * .14, 786.4 + i * .14));
        m.scale.setScalar(Math.max(.01, a * s)); m.material.opacity = .85 * a * lerp(1, .55, sm(t, 785.4, 787.6)) * (1 - sm(t, 801.5, 803.0)); });
      r.ret.forEach((m, i) => { const gr = sm(t, 782.6 + i * .08, 783.3 + i * .08), br = sm(t, 789.9 + i * .1, 790.9 + i * .1); m.set(gr * (1 - br)); m.material.opacity = .5 * (1 - br); m.head.material.opacity *= (1 - br); });
      // the wider economy: shopping streets dim, softly, everywhere; households a little
      U.uShop.value = .45 * sm(t, 797.7, 799.8); U.uHome.value = .18 * sm(t, 798.0, 800.6) + .06 * sm(t, 800.5, 802.2);
      // the bank's credit lines: drawn as the map widens; cut back one by one after the default
      r.credit.forEach((m, i) => { const gr = sm(t, 793.0 + i * .12, 793.8 + i * .12), cut = sm(t, 809.28 + i * .11, 809.75 + i * .11); m.set(gr * (1 - cut)); m.material.opacity = .42 * (1 - .6 * cut); });
      // default: the campus goes dark (a falter, then out); a red pulse runs to the bank; dimming spreads from the bank
      U.uCampus.value = 1 - .7 * sm(t, 805.1, 805.2) + .35 * bump(t - 805.25, .05, .12) - .3 * sm(t, 805.35, 805.6);
      const ru = sm(t, 805.6, 807.94); r.red.material.opacity = ru > 0 && ru < 1 ? .95 : 0; r.red.position.copy(r.payC.getPointAt(ru * .98 + .01));
      r.flashR.material.opacity = .6 * bump(t - 807.94, .1, .8);
      U.uWave.value = t < 809.4 ? -1 : lerp(0, 7600, sm(t, 809.4, 812.9));
      r.gBank.material.opacity = .22 * (1 - .5 * sm(t, 809.4, 811.0));
      r.clouds.forEach(([s, x0]) => { s.position.x = x0 + (t - 767) * 28; }); } };
})();
