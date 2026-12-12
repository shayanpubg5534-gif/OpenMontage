// Director's cut V2 storyboard, revision 2: the shots the director sent back (A2, A3, A3b, A7, A9, A10, E, B1, B2, D2, D3).
// Built on the engine in sb3d.js (window.SB). The approved shots (A1, A4–A6, A8, B3–B5, D1) are unchanged here.
(() => {
  const { SH, PRE, V, std, tex, canv, glow, place, valley, terrain, valleyH, label, cam, at, aimShadow, sun, pageMesh, SITE, CLOUD, n2, seed, rnd, conduit, mist, MODELS, M } = SB;

  // ── extra looks: lighting and colour change with the beat, not one navy night throughout ─────────────────────────
  PRE.hall = { sky: [[0, '#05080c'], [1, '#0a1016']], fog: 0x0a141c, fogD: .0035, hemi: [0xcfe6ff, 0x101418, .9], moon: [0xe8f4ff, 1.4], exp: 1.15, ground: [0x222830, 0x2a3038] };
  PRE.twilight = { sky: [[0, '#08121e'], [.5, '#1a2c40'], [.78, '#3e5266'], [.9, '#9a7a68'], [1, '#e4a878']], skyMap: [.13, .3], fog: 0x34404e, fogD: .00008, hemi: [0x9ab0c8, 0x1a1a20, .9], moon: [0xffc89a, 1.6], exp: 1.1, ground: [0x2a2e2a, 0x3a3e34], tree: 0x18261e };
  PRE.duskWarm = { sky: [[0, '#101a3a'], [.42, '#3a3466'], [.66, '#a0587a'], [.82, '#f08a5a'], [1, '#ffd08a']], skyMap: [.13, .3], fog: 0x7a5060, fogD: .00007, hemi: [0xc0a0b8, 0x201820, 1.0], moon: [0xffb070, 2.4], exp: 1.08, ground: [0x2e2a2c, 0x3e3830], tree: 0x1a241c };
  PRE.duskCold = { sky: [[0, '#0c1420'], [.5, '#1e2a3a'], [.78, '#465462'], [.92, '#7a7a80'], [1, '#a09088']], skyMap: [.13, .3], fog: 0x3a4450, fogD: .00012, hemi: [0x8a9cb0, 0x14161a, .75], moon: [0xc8d0e0, 1.0], exp: 1.05, ground: [0x26292a, 0x323430], tree: 0x16201c };

  const box = (par, w, h, d, x, y, z, m, cast = true) => { const k = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); k.position.set(x, y, z); k.castShadow = cast; k.receiveShadow = true; par.add(k); return k; };
  const cyl = (par, r1, r2, h, x, y, z, m, seg = 16) => { const k = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg), m); k.position.set(x, y, z); k.castShadow = k.receiveShadow = true; par.add(k); return k; };
  const emis = (c, i = 2) => new THREE.MeshStandardMaterial({ color: 0x000000, emissive: c, emissiveIntensity: i, roughness: .4 });
  const spot = (par, p, t, col, I, dist, ang, pen = .5, shadow = false) => { const L = new THREE.SpotLight(col, I, dist, ang, pen, 2); L.position.copy(p); L.target.position.copy(t); L.castShadow = shadow; if (shadow) { L.shadow.mapSize.set(2048, 2048); L.shadow.bias = -.0004; } par.add(L, L.target); return L; };
  const ptl = (par, p, col, I, dist) => { const L = new THREE.PointLight(col, I, dist, 2); L.position.copy(p); par.add(L); return L; };
  const beam = (par, p, dir, len, r, col, op) => { const g = new THREE.ConeGeometry(r, len, 24, 1, true); g.translate(0, -len / 2, 0);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }));
    m.position.copy(p); m.quaternion.setFromUnitVectors(V(0, -1, 0), dir.clone().normalize()); par.add(m); return m; };

  // ── textures ─────────────────────────────────────────────────────────────────────────────────────────────────
  const T = (w, h, f, rep) => { const t = tex(canv(w, h, f)); if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; };
  const chipIcon = (g, x, y, s, body = '#1c2a3a', die = '#c8a050') => { g.fillStyle = body; g.fillRect(x, y, s, s); g.fillStyle = die; g.fillRect(x + s * .25, y + s * .25, s * .5, s * .5);
    for (let i = 0; i < 5; i++) { const o = s * (.12 + i * .19); g.fillStyle = body; g.fillRect(x + o, y - s * .14, s * .08, s * .14); g.fillRect(x + o, y + s, s * .08, s * .14); g.fillRect(x - s * .14, y + o, s * .14, s * .08); g.fillRect(x + s, y + o, s * .14, s * .08); } };
  const CRATE = T(256, 256, (g, W) => { g.fillStyle = '#26344a'; g.fillRect(0, 0, W, W); for (let y = 0; y < W; y += 16) { g.fillStyle = 'rgba(255,255,255,.07)'; g.fillRect(0, y, W, 3); }
    g.fillStyle = '#ece6d6'; g.fillRect(34, 66, 188, 124); chipIcon(g, 56, 92, 52); g.fillStyle = '#1c2a3a'; g.font = 'bold 22px DejaVu Sans'; g.fillText('CHIPS', 128, 114);
    g.font = '13px DejaVu Sans'; g.fillText('HANDLE WITH', 128, 138); g.fillText('CARE', 128, 155); g.fillStyle = '#f2c66d'; g.fillRect(34, 176, 188, 14);
    g.strokeStyle = 'rgba(0,0,0,.55)'; g.lineWidth = 8; g.strokeRect(4, 4, W - 8, W - 8); });
  const crateMat = std(0xffffff, .55, .1, { map: CRATE });
  const TRAILER = T(1024, 384, (g, W, H) => { g.fillStyle = '#e8e6e0'; g.fillRect(0, 0, W, H); for (let x = 0; x < W; x += 14) { g.fillStyle = 'rgba(0,0,0,.07)'; g.fillRect(x, 0, 3, H); g.fillStyle = 'rgba(255,255,255,.5)'; g.fillRect(x + 4, 0, 2, H); }
    g.fillStyle = '#2a3040'; g.fillRect(0, H - 34, W, 34); g.fillStyle = '#c8a050'; g.fillRect(0, H - 46, W, 10);
    chipIcon(g, 380, 120, 92, '#26344a'); g.fillStyle = '#26344a'; g.font = 'bold 58px DejaVu Sans'; g.fillText('SEMICONDUCTORS', 510, 168); g.font = '30px DejaVu Sans'; g.fillText('FRAGILE · KEEP DRY · HANDLE WITH CARE', 512, 214);
    g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(0, 0, W, 6); });
  const HUB = T(64, 64, (g, W) => { g.fillStyle = '#1a1a1c'; g.beginPath(); g.arc(32, 32, 31, 0, 6.3); g.fill(); g.fillStyle = '#c8ccd2'; g.beginPath(); g.arc(32, 32, 22, 0, 6.3); g.fill();
    g.fillStyle = '#3a3c40'; for (let k = 0; k < 6; k++) { const a = k / 6 * 6.283; g.beginPath(); g.arc(32 + Math.cos(a) * 13, 32 + Math.sin(a) * 13, 3.2, 0, 6.3); g.fill(); } g.fillStyle = '#e8b030'; g.fillRect(30, 4, 4, 9); g.fillStyle = '#8a8e94'; g.beginPath(); g.arc(32, 32, 6, 0, 6.3); g.fill(); });
  const hubMat = new THREE.MeshStandardMaterial({ map: HUB, roughness: .4, metalness: .6 });
  const GRILLE = T(64, 64, (g, W) => { g.fillStyle = '#1a1c20'; g.fillRect(0, 0, W, W); for (let y = 4; y < W; y += 9) { g.fillStyle = '#c8ccd2'; g.fillRect(2, y, W - 4, 4); } });
  const NOTE = T(512, 218, (g, W, H) => {   // a generic banknote: no real currency, country, portrait or issuer
    g.fillStyle = '#b9c9a6'; g.fillRect(0, 0, W, H); seed(5);
    for (let k = 0; k < 46; k++) { g.strokeStyle = `rgba(${60 + k % 3 * 20},${100 + k % 5 * 10},${80},.28)`; g.lineWidth = 1; g.beginPath(); for (let x = 0; x <= W; x += 4) g.lineTo(x, H / 2 + Math.sin(x * .03 + k * .4) * (20 + k * 1.6)); g.stroke(); }
    g.strokeStyle = '#3e5a48'; g.lineWidth = 6; g.strokeRect(10, 10, W - 20, H - 20); g.lineWidth = 2; g.strokeRect(22, 22, W - 44, H - 44);
    g.fillStyle = 'rgba(230,236,220,.85)'; g.beginPath(); g.ellipse(W / 2, H / 2, 70, 72, 0, 0, 6.3); g.fill(); g.strokeStyle = '#3e5a48'; g.lineWidth = 3; g.stroke();
    g.fillStyle = '#3e5a48'; g.font = 'bold 58px DejaVu Serif'; g.textAlign = 'center'; g.fillText('100', W / 2, H / 2 + 20); g.font = 'bold 34px DejaVu Serif'; g.fillText('100', 64, 58); g.fillText('100', W - 64, H - 34); g.fillText('100', W - 64, 58); g.fillText('100', 64, H - 34); });
  const NOTE_EDGE = T(256, 64, (g, W, H) => { g.fillStyle = '#c2ccb0'; g.fillRect(0, 0, W, H); for (let y = 0; y < H; y += 2) { g.fillStyle = `rgba(80,90,70,${.12 + (y % 6 === 0 ? .14 : 0)})`; g.fillRect(0, y, W, 1); } });
  const STRAP = T(128, 64, (g, W, H) => { g.fillStyle = '#e2b24a'; g.fillRect(0, 0, W, H); g.fillStyle = '#7a5410'; g.font = 'bold 22px DejaVu Sans'; g.textAlign = 'center'; g.fillText('$10,000', W / 2, H / 2 + 8); g.fillStyle = 'rgba(255,255,255,.25)'; g.fillRect(0, 4, W, 3); });
  const CONC = T(256, 256, (g, W) => { g.fillStyle = '#9a948a'; g.fillRect(0, 0, W, W); seed(8); for (let i = 0; i < 4000; i++) { const v = 110 + rnd() * 80 | 0; g.fillStyle = `rgba(${v},${v - 4},${v - 10},.25)`; g.fillRect(rnd() * W, rnd() * W, 2, 2); }
    for (let y = 0; y < W; y += 64) { g.fillStyle = 'rgba(40,36,30,.35)'; g.fillRect(0, y, W, 2); } for (let x = 0; x < W; x += 128) { g.fillStyle = 'rgba(40,36,30,.25)'; g.fillRect(x, 0, 2, W); }
    for (const [x, y] of [[32, 32], [96, 32], [32, 96], [96, 96]]) { g.fillStyle = 'rgba(40,36,30,.4)'; g.beginPath(); g.arc(x, y, 3, 0, 6.3); g.fill(); } });

  // ── a proper truck: cab, windscreen, grille, bumper, headlights, mirrors, tanks, dual wheels, corrugated trailer ─────
  // local units: length along +x (front), ~44 long, 8.4 wide, 18 high; wheels sit on y = 0.
  function truck2(par, x, y, z, rot, o = {}) {
    const g = new THREE.Group(); const on = o.lights !== false;
    const cabC = std(o.cab ?? 0x8e2a22, .32, .45), chrome = std(0xdfe4ea, .16, .95), dark = std(0x17191d, .7, .25), rub = std(0x0d0d0f, .92, 0), glass = std(0x0c1420, .04, .9);
    const B = (w, h, d, px, py, pz, m) => box(g, w, h, d, px, py, pz, m);
    B(46, 1.6, 5.2, -3, 4.3, 0, dark);                                   // chassis rails
    B(8.6, 6.6, 8.2, 17.2, 8.6, 0, cabC); B(7.4, 4.6, 8.2, 16.4, 14.2, 0, cabC);
    const fr = B(5.6, 2.4, 8.0, 15.0, 17.4, 0, cabC); fr.rotation.z = .22;   // roof fairing
    const ws = B(.3, 3.8, 7.5, 20.25, 14.1, 0, glass); ws.rotation.z = .16;
    for (const s of [-1, 1]) { B(3.8, 2.8, .15, 16.4, 14.6, s * 4.13, glass); B(1.6, 6.6, .2, 12.8, 8.6, s * 4.1, dark);   // side windows, step
      B(.4, 2.6, .8, 19.6, 14.6, s * 5.2, dark); B(1.8, .3, .3, 19.0, 15.7, s * 4.7, dark);   // mirrors
      const ft = new THREE.Mesh(new THREE.CylinderGeometry(1.4, 1.4, 4.8, 18), chrome); ft.rotation.z = Math.PI / 2; ft.position.set(12.8, 4.4, s * 3.7); ft.castShadow = true; g.add(ft);
      B(.5, 1.1, 1.9, 21.5, 7.3, s * 3.2, new THREE.MeshStandardMaterial({ color: 0xffffff, emissive: on ? 0xfff2da : 0x222222, emissiveIntensity: on ? 3 : 1 }));
      if (on) glow(g, V(22.2, 7.3, s * 3.2), 0xfff0d6, 10, .95);
      B(.3, .8, 1.2, -22.25, 6.4, s * 3.4, new THREE.MeshStandardMaterial({ color: 0x400000, emissive: 0xff2010, emissiveIntensity: on ? 2.4 : .3 })); if (on) glow(g, V(-22.7, 6.4, s * 3.4), 0xff3020, 6, .8);
      for (let k = 0; k < 5; k++) B(.7, .45, .15, -19 + k * 7.4, 6.4, s * 4.28, new THREE.MeshStandardMaterial({ color: 0x402000, emissive: 0xff9a30, emissiveIntensity: on ? 2 : .2 }));
      B(1.8, 2.4, .2, 11.2, 2.6, s * 4.1, dark); B(1.8, 2.4, .2, -11, 2.6, s * 4.1, dark); }   // mud flaps
    B(.35, 4.4, 5.4, 21.45, 8.8, 0, std(0xffffff, .3, .8, { map: GRILLE })); B(1.4, 1.7, 8.7, 21.3, 5.1, 0, chrome);
    // trailer: corrugated box with the chip decal on both sides; rear doors
    const tw = std(0xffffff, .5, .2, { map: TRAILER }), te = std(0xd8d6d0, .5, .25);
    B(33, 12.6, 8.4, -5.5, 12.1, 0, [te, te, std(0xc8c8c4, .6, .2), dark, tw, tw]);
    if (o.open) { for (const s of [-1, 1]) { const d = new THREE.Group(); d.position.set(-22, 12.1, s * 4.2); g.add(d); const p = box(d, .3, 12.4, 4.2, 0, 0, -s * 2.1, te); d.rotation.y = s * 1.75; }
      box(g, .1, 12, 8, -21.8, 12.1, 0, emis(0xffe2b0, .25), false); const ins = ptl(g, V(-19, 15, 0), 0xffe0b0, 900, 40);
      for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) for (let k = 0; k < 2; k++) box(g, 2.6, 2.2, 2.6, -20.4 + i * 2.8, 7.2 + k * 2.3, -1.4 + j * 2.8, crateMat); }
    else box(g, .3, 12.4, 8.4, -22.1, 12.1, 0, te);
    const wheels = []; g.userData.wheels = wheels;
    const wheel = (wx, wz, dual) => { const wg = new THREE.Group(); wg.position.set(wx, 2.5, wz); g.add(wg); wheels.push(wg); const sg = Math.sign(wz);
      for (const dz of dual ? [-.8, .8] : [0]) { const t = new THREE.Mesh(new THREE.CylinderGeometry(2.5, 2.5, 1.4, 22), rub); t.rotation.x = Math.PI / 2; t.position.set(0, 0, dz * sg); t.castShadow = true; wg.add(t);
        const h = new THREE.Mesh(new THREE.CylinderGeometry(1.25, 1.25, 1.46, 16), chrome); h.rotation.x = Math.PI / 2; h.position.copy(t.position); wg.add(h); }
      const cap = new THREE.Mesh(new THREE.CircleGeometry(1.7, 20), hubMat); cap.position.set(0, 0, sg * ((dual ? .8 : 0) + .74)); if (sg < 0) cap.rotation.y = Math.PI; wg.add(cap); };
    for (const s of [-1, 1]) { wheel(17.4, s * 3.4, false); wheel(7.4, s * 3.1, true); wheel(3.8, s * 3.1, true); wheel(-14, s * 3.1, true); wheel(-17.6, s * 3.1, true); }
    if (on && o.beams !== false) { for (const s of [-1, 1]) beam(g, V(22.4, 7.3, s * 3.2), V(1, -.06, s * .04), 120, 22, 0xfff2d8, .045);
      spot(g, V(22, 8, 0), V(120, -4, 0), 0xfff0d6, o.spotI ?? 6e4, 420, .42, .6, !!o.shadow); }
    g.position.set(x, y, z); g.rotation.y = rot; g.scale.setScalar(o.s ?? 1); par.add(g); return g;
  }
  // a pallet of chip crates, shrink-wrapped; local footprint 1.2 × 1.0 (fab units), height ~1.5
  function chipPallet(par, x, y, z, rot = 0, s = 1) { const g = new THREE.Group();
    box(g, 1.2, .14, 1.0, 0, .07, 0, std(0x9a7a50, .85, 0));
    for (let i = 0; i < 2; i++) for (let j = 0; j < 2; j++) for (let k = 0; k < 3; k++) box(g, .56, .4, .46, -.3 + i * .6, .36 + k * .42, -.24 + j * .5, crateMat);
    box(g, 1.24, 1.32, 1.04, 0, .8, 0, std(0xe8f0ff, .12, 0, { transparent: true, opacity: .16, depthWrite: false }), false);
    g.position.set(x, y, z); g.rotation.y = rot; g.scale.setScalar(s); par.add(g); return g; }
  function forklift(par, x, y, z, rot, s = 1) { const g = new THREE.Group(); const yel = std(0xe0a020, .45, .3), dk = std(0x1a1c20, .7, .3);
    box(g, 1.8, .9, 1.1, 0, .75, 0, yel); box(g, .7, .5, 1.0, -.7, 1.45, 0, dk); box(g, .1, 2.2, .1, -.5, 2.0, .45, dk); box(g, .1, 2.2, .1, -.5, 2.0, -.45, dk); box(g, 1.3, .08, 1.0, -.1, 3.1, 0, dk);
    box(g, .1, 2.6, .12, 1.0, 1.4, .3, dk); box(g, .1, 2.6, .12, 1.0, 1.4, -.3, dk); box(g, 1.1, .06, .14, 1.55, .32, .25, dk); box(g, 1.1, .06, .14, 1.55, .32, -.25, dk);
    for (const [wx, wz] of [[.6, .55], [.6, -.55], [-.6, .55], [-.6, -.55]]) { const t = cyl(g, .3, .3, .22, wx, .3, wz, dk, 14); t.rotation.x = Math.PI / 2; }
    glow(g, V(1.0, 1.4, 0), 0xffb040, .9, .9); chipPallet(g, 1.6, .38, 0, 0, .9);
    g.position.set(x, y, z); g.rotation.y = rot; g.scale.setScalar(s); par.add(g); return g; }

  // ── A2 · 457.0 "produces advanced computing chips": the fab's shipping dock, chips leaving the building ─────────────
  SH.A2 = w => { const g = valley(w, { mistOp: .04, money: false, trucks: false }); const F = g.fab; F.updateMatrixWorld(true);
    const L = new THREE.Group(); F.add(L); F.updateMatrixWorld(true);   // dock in the fab's own (model) units; the fab sits at scale 1.5
    const panel = T(256, 128, (c, W, H) => { c.fillStyle = '#b9c0c8'; c.fillRect(0, 0, W, H); for (let x = 0; x < W; x += 32) { c.fillStyle = 'rgba(0,0,0,.18)'; c.fillRect(x, 0, 2, H); } c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(0, H - 10, W, 10); }, [8, 1]);
    box(L, 96, 10, 14, 54, 5, 69, std(0xffffff, .55, .3, { map: panel }));                       // shipping annex
    box(L, 98, .8, 16, 54, 10.4, 69, std(0x5a6068, .6, .4));                                       // parapet
    box(L, 92, .5, 5, 54, 7.4, 78.4, std(0x2a2e34, .5, .5));                                       // canopy over the doors
    const slats = T(64, 64, (c, W) => { c.fillStyle = '#9aa2ac'; c.fillRect(0, 0, W, W); for (let y = 0; y < W; y += 6) { c.fillStyle = 'rgba(0,0,0,.25)'; c.fillRect(0, y, W, 1.5); } });
    const doors = [14, 30, 46, 62, 78, 94];
    doors.forEach((dx, i) => { const open = i === 2 || i === 3;
      box(L, 4.6, 5.6, .3, dx, 4.0, 76.1, open ? emis(0xffd6a0, .55) : std(0xffffff, .5, .5, { map: slats }));
      box(L, 5.4, .5, .4, dx, 7.0, 76.2, std(0x30343a, .6, .3));                                  // header
      for (const s of [-1, 1]) box(L, .5, .8, .5, dx + s * 2.7, 1.6, 76.4, std(0x101012, .9, 0)); // bumpers
      box(L, 5.0, 1.2, 1.2, dx, .6, 76.6, std(0x2a2c30, .7, .3));                                 // dock leveller
      const lp = L.localToWorld(V(dx, 7.0, 78.6)); glow(w.S, lp, 0xeaf2ff, 5, .9);
      if (open) { const p = L.localToWorld(V(dx, 4, 74)); ptl(w.S, p, 0xffd6a0, 5e3, 60); } });
    const hz = T(128, 16, (c, W, H) => { for (let x = -H; x < W; x += 16) { c.fillStyle = '#f2c020'; c.beginPath(); c.moveTo(x, H); c.lineTo(x + 8, 0); c.lineTo(x + 16, 0); c.lineTo(x + 8, H); c.fill(); } c.globalCompositeOperation = 'destination-over'; c.fillStyle = '#16161a'; c.fillRect(0, 0, W, H); }, [12, 1]);
    box(L, 92, .25, .3, 54, 1.25, 77.3, std(0xffffff, .6, .1, { map: hz }));                     // striped dock edge
    // apron: wet asphalt with painted bays
    const ap = T(512, 256, (c, W, H) => { c.fillStyle = '#16191e'; c.fillRect(0, 0, W, H); seed(3); for (let i = 0; i < 3000; i++) { c.fillStyle = `rgba(255,255,255,${rnd() * .05})`; c.fillRect(rnd() * W, rnd() * H, 2, 2); }
      c.fillStyle = 'rgba(242,198,90,.75)'; for (let x = 10; x < W; x += 85) c.fillRect(x, 0, 4, H * .7); c.fillRect(0, H * .7, W, 4); });
    const apron = new THREE.Mesh(new THREE.PlaneGeometry(110, 60), std(0xffffff, .14, .55, { map: ap })); apron.rotation.x = -Math.PI / 2; apron.position.set(54, .06, 107); apron.receiveShadow = true; L.add(apron);
    // the shipment: a truck backed onto door 3, crates going aboard; pallets waiting at door 4
    const tk2 = truck2(L, 46, 0, 76.9 + 9.6, -Math.PI / 2, { s: .43, open: true, beams: false, cab: 0x2a4a6a });
    const fk2 = forklift(L, 62.5, 0, 82, Math.PI / 2 + .25, 1.25); w.refs = { L, truck: tk2, fork: fk2 };
    for (let k = 0; k < 4; k++) chipPallet(L, 70 + (k % 2) * 1.6, 1.25, 72.5 + Math.floor(k / 2) * 1.4, 0, 1.25);
    for (let k = 0; k < 3; k++) chipPallet(L, 23 + k * 1.7, 0, 84, .1 * k, 1.25);
    // yellow bollards and a light mast
    for (let k = 0; k < 7; k++) cyl(L, .25, .25, 1.4, 8 + k * 16, .7, 79.2, std(0xe0b020, .4, .2), 10);
    cyl(L, .3, .4, 22, 104, 11, 92, std(0x6a7078, .5, .6)); const mh = L.localToWorld(V(104, 22, 92)); glow(w.S, mh, 0xffc070, 18, .9);
    spot(w.S, mh, L.localToWorld(V(60, 0, 86)), 0xffc070, 1.2e5, 260, .7, .6, false);
    spot(w.S, L.localToWorld(V(46, 7.2, 80)), L.localToWorld(V(46, 0, 88)), 0xeaf2ff, 3e4, 80, .9, .5, true);
    spot(w.S, L.localToWorld(V(70, 7.2, 80)), L.localToWorld(V(68, 0, 86)), 0xeaf2ff, 2.4e4, 80, .9, .5, false);
    // signage (generic, no branding)
    const sign = T(512, 96, (c, W, H) => { c.fillStyle = '#1e2a3a'; c.fillRect(0, 0, W, H); c.fillStyle = '#f2ead8'; c.font = 'bold 44px DejaVu Sans'; c.fillText('SHIPPING · DOCKS 1–6', 22, 62); });
    box(L, 26, 2.4, .3, 54, 9.0, 76.3, std(0xffffff, .5, .2, { map: sign, emissive: 0xffffff, emissiveMap: sign, emissiveIntensity: .35 }));
    const pAnchor = L.localToWorld(V(64.5, 4.6, 82));
    label(w, pAnchor, 'chips, ready to ship', 'note', 'font-size:30px');
    label(w, L.localToWorld(V(20, 40, 62)), 'chip maker<small>the fab: chips made, packed and shipped</small>', 'plabel', 'border-color:#ffc24a;margin-top:110px;margin-left:120px');
    aimShadow(w, L.localToWorld(V(50, 0, 80)), 160, V(-.4, .9, .5)); w.moon.intensity = 1.1; w.R.toneMappingExposure = .95; w.S.fog.density = .00012;
    w.clear = 260;
    return cam(w, L.localToWorld(V(84, 3.4, 106)), L.localToWorld(V(44, 9, 72)), 44); };

  // road furniture along part of the road: guard rail, reflector posts, lamp arms with light pools
  function roadDetail(w, g, u0, u1, nLit) { const rc = g.roadCurve, n = 120;
    const rail = std(0xb8bec6, .35, .8), post = std(0x3a3e44, .6, .4);
    let lit = 0;
    for (let i = 0; i <= n; i++) { const u = u0 + (u1 - u0) * i / n, q = rc.getPointAt(u), t = rc.getTangentAt(u), sd = V(-t.z, 0, t.x).normalize();
      for (const s of [-1, 1]) { const p = q.clone().addScaledVector(sd, s * 15); const h = valleyH(p.x, p.z, g.pads);
        if (i % 2 === 0) box(w.S, .6, 3, .6, p.x, h + 1.5, p.z, post);
        if (i < n) { const q2 = rc.getPointAt(u0 + (u1 - u0) * (i + 1) / n).addScaledVector(sd, s * 15); const L = p.distanceTo(q2); const r = box(w.S, L, 1, .3, (p.x + q2.x) / 2, h + 2.6, (p.z + q2.z) / 2, rail); r.rotation.y = Math.atan2(-(q2.z - p.z), q2.x - p.x); }
        if (i % 4 === 0) glow(w.S, V(p.x, h + 2.4, p.z), s > 0 ? 0xffffff : 0xffb040, 2.2, .9); }
      if (i % 12 === 6) { const p = q.clone().addScaledVector(sd, 17), h = valleyH(p.x, p.z, g.pads);
        cyl(w.S, .5, .7, 26, p.x, h + 13, p.z, post, 8); const hd = q.clone().addScaledVector(sd, 8); box(w.S, 9, .6, .6, (p.x + hd.x) / 2, h + 26, (p.z + hd.z) / 2, post).rotation.y = Math.atan2(-sd.z, sd.x);
        const head = V(hd.x, h + 25.5, hd.z); glow(w.S, head, 0xffc888, 12, .95); if (lit++ < nLit) spot(w.S, head, V(hd.x, h, hd.z), 0xffc888, 1.6e4, 90, 1.0, .7, false); } } }
  function campusLights(w, k) { const [x, y, z] = SITE[k];
    for (const [dx, dz] of [[-300, 260], [300, 260], [-300, -200], [320, -180]]) { const p = V(x + dx, y + 60, z + dz); cyl(w.S, 1.2, 1.6, 60, p.x, y + 30, p.z, std(0x6a7078, .5, .6), 8); glow(w.S, p, 0xe8f2ff, 40, .95);
      spot(w.S, p, V(x, y, z), 0xe8f2ff, 4e5, 900, .55, .6, false); } }

  // ── A3 · 461.0 "A cloud computing company purchases those": the truck on the valley road, the campus ahead ───────────
  SH.A3 = w => { const g = valley(w, { trucks: false, mistOp: .05, money: false }); const rc = g.roadCurve, u = .135, q = rc.getPointAt(u), t = rc.getTangentAt(u).normalize();
    const y = valleyH(q.x, q.z, g.pads);
    const tk3 = truck2(w.S, q.x, y + .6, q.z, Math.atan2(-t.z, t.x), { s: 1, shadow: true, spotI: 9e4 }); w.refs = { truck: tk3, g };
    roadDetail(w, g, .07, .30, 6); campusLights(w, 'cloud');
    // the gate: gatehouse, barrier, lit canopy at the road's turn into the campus
    const gp = rc.getPointAt(.235), gt = rc.getTangentAt(.235), gs = V(-gt.z, 0, gt.x).normalize(), gh = valleyH(gp.x, gp.z, g.pads), gx = gp.clone().addScaledVector(gs, 34);
    box(w.S, 14, 10, 12, gx.x, gh + 5, gx.z, std(0xd8dce0, .5, .3)); box(w.S, 26, 1.2, 20, gx.x, gh + 11, gx.z, std(0x2a2e34, .5, .4)); glow(w.S, V(gx.x, gh + 10, gx.z), 0xeaf2ff, 40, .9);
    ptl(w.S, V(gx.x, gh + 14, gx.z), 0xeaf2ff, 3e4, 160);
    label(w, V(q.x, y + 26, q.z), 'chips', 'note', 'font-size:30px');
    label(w, at('cloud', 120), 'cloud company<small>buys the chips, installs them in its data centre</small>');
    aimShadow(w, q, 260, V(-.5, .9, .3)); w.moon.intensity = 1.5; w.R.toneMappingExposure = 1.35; w.S.fog.density = .00011;
    const side = V(-t.z, 0, t.x); if (valleyH(q.x + side.x * 200, q.z + side.z * 200, g.pads) > valleyH(q.x - side.x * 200, q.z - side.z * 200, g.pads)) side.negate();
    w.clear = 160;
    const look = q.clone().addScaledVector(t, 140).lerp(at('cloud', 0), .45); look.y = y + 18;
    return cam(w, V(q.x - t.x * 70 + side.x * 26, y + 24, q.z - t.z * 70 + side.z * 26), look, 42); };

  // ── A3b · 463.6 "chips and installs them inside a": inside the data hall, a server sled out, the crate beside it ─────
  SH.A3b = w => { const S = w.S;
    const tiles = T(256, 256, (c, W) => { c.fillStyle = '#5a6068'; c.fillRect(0, 0, W, W); c.fillStyle = '#6a7078'; c.fillRect(4, 4, W - 8, W - 8); c.fillStyle = 'rgba(0,0,0,.35)';
      for (let i = 0; i < 12; i++) for (let j = 0; j < 12; j++) { c.beginPath(); c.arc(30 + i * 17, 30 + j * 17, 4, 0, 6.3); c.fill(); } }, [16, 40]);
    const fl = new THREE.Mesh(new THREE.PlaneGeometry(96, 240), std(0xffffff, .35, .4, { map: tiles })); fl.rotation.x = -Math.PI / 2; fl.position.set(0, .05, -90); fl.receiveShadow = true; S.add(fl);
    const room = new THREE.Mesh(new THREE.BoxGeometry(96, 46, 240), std(0x1e2228, .85, .1, { side: THREE.BackSide })); room.position.set(0, 23, -90); room.receiveShadow = true; S.add(room);
    // rack fronts: server units with status LEDs (emissive twin)
    const rf = (em) => canv(128, 512, (c, W, H) => { seed(em ? 2 : 2); c.fillStyle = em ? '#000' : '#15181c'; c.fillRect(0, 0, W, H);
      for (let y = 14; y < H - 14; y += 17) { if (!em) { c.fillStyle = '#23272d'; c.fillRect(8, y, W - 16, 14); c.fillStyle = '#0c0e10'; for (let x = 14; x < W - 40; x += 6) c.fillRect(x, y + 3, 3, 8); }
        const a = rnd(); c.fillStyle = a < .7 ? '#38d0ff' : a < .9 ? '#40ff90' : '#ffffff'; c.fillRect(W - 30, y + 5, 4, 4); if (rnd() < .6) c.fillRect(W - 22, y + 5, 4, 4); } });
    const rackMat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: .4, metalness: .6, map: tex(rf(false)), emissive: 0xffffff, emissiveMap: tex(rf(true)), emissiveIntensity: 1.4 });
    const endP = T(128, 512, (c, W, H) => { c.fillStyle = '#3a4048'; c.fillRect(0, 0, W, H); c.fillStyle = '#4a525c'; c.fillRect(8, 8, W - 16, H - 16); c.fillStyle = '#58c8ff'; c.fillRect(0, 0, 6, H);  });
    const rackSide = std(0x2a3038, .45, .6), rackEnd = std(0xffffff, .5, .4, { map: endP, emissive: 0x0a1a24, emissiveIntensity: .4 });
    for (const side of [-1, 1]) for (let k = 0; k < 24; k++) { const z = -6 - k * 6.3, x = side * 10; if (side > 0 && k === 1) continue;
      const e = k === 0 ? rackEnd : rackSide; const mats = side < 0 ? [rackMat, rackSide, rackSide, rackSide, e, rackSide] : [rackSide, rackMat, rackSide, rackSide, e, rackSide];
      box(S, 11, 22, 6, x + side * 5.5, 11, z, mats); }
    // the open rack (right row, second position): door swung, a server sled pulled out with the new chips
    const rx = 15.5, rz = -12.3; box(S, 11, 22, .4, rx, 11, rz - 3.1, rackSide); box(S, 11, 22, .4, rx, 11, rz + 3.1, rackSide); box(S, 1, 22, 6, rx + 5, 11, rz, std(0x0c0e10, .6, .3));
    for (let y = 1.5; y < 21; y += 1.9) if (Math.abs(y - 11) > 1.2) box(S, 9.6, 1.6, 5.6, rx + .4, y, rz, rackMat);
    const door = new THREE.Group(); door.position.set(rx - 5.5, 11, rz + 3); door.rotation.y = 1.9; S.add(door); box(door, .3, 22, 6, 0, 0, -3, std(0x1a1e24, .2, .7, { transparent: true, opacity: .55 }));
    const sled = new THREE.Group(); sled.position.set(rx - 9.5, 11, rz); S.add(sled); box(sled, 13, .5, 5.4, 0, 0, 0, std(0x2a2e34, .4, .7));
    box(sled, 12, .14, 5.0, 0, .32, 0, std(0x1f5a46, .5, .2));                                  // board
    const chips = []; for (let i = 0; i < 4; i++) for (let j = 0; j < 2; j++) { const cx = -4.2 + i * 2.8, cz = -1.2 + j * 2.4; const cg = new THREE.Group(); cg.position.set(cx, .48, cz); sled.add(cg); box(cg, 1.7, .18, 1.7, 0, 0, 0, std(0x2a3a2a, .4, .3)); box(cg, 1.0, .1, 1.0, 0, .14, 0, std(0xc8a050, .25, .9, { emissive: 0x6a4a10, emissiveIntensity: .4 }));
      if (j === 0 && i < 2) for (let f = 0; f < 7; f++) box(sled, 1.6, .9, .1, cx, 1.1, cz - .7 + f * .23, std(0xb8c0c8, .3, .9)); else chips.push(cg); }   // two still fitted with heatsinks
    w.refs = { sled, chips, rx, rz };
    glow(S, V(rx - 9.5, 13.5, rz), 0xbfe8ff, 6, .5); spot(S, V(rx - 14, 26, rz + 8), V(rx - 9.5, 11, rz), 0xffffff, 6e3, 40, .45, .6, true);
    // the crate from the truck, on a cart, lid off: the same chips
    const cart = new THREE.Group(); cart.position.set(4.5, 0, -15); cart.rotation.y = -.35; S.add(cart); w.refs.cart = cart; box(cart, 6, .4, 4, 0, 5, 0, std(0x8a9098, .4, .7)); box(cart, 6, .3, 4, 0, 1.2, 0, std(0x8a9098, .4, .7));
    for (const [x, z] of [[-2.8, -1.8], [2.8, -1.8], [-2.8, 1.8], [2.8, 1.8]]) { box(cart, .3, 5, .3, x, 3, z, std(0x8a9098, .4, .7)); cyl(cart, .4, .4, .3, x, .4, z, std(0x111111, .8, 0), 10).rotation.x = Math.PI / 2; }
    box(cart, 4.2, 2.6, 3.0, -.4, 6.5, 0, crateMat); const lid = box(cart, 4.3, .3, 3.1, 1.2, 8.3, .4, crateMat); lid.rotation.z = -.5;
    for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) box(cart, .9, .12, .9, -1.6 + i * 1.2, 7.85, -.6 + j * 1.2, std(0x222a22, .4, .3));
    // overhead: containment roof, fibre trays, light strips
    box(S, 20, .2, 160, 0, 24, -80, std(0xd8e8ff, .1, .1, { transparent: true, opacity: .1, depthWrite: false }), false);
    for (const s of [-1, 1]) { box(S, 3, 1, 160, s * 14, 27, -80, std(0xe0b020, .5, .2)); box(S, 2, 2, 160, s * 22, 30, -80, std(0x6a7078, .5, .6)); }
    for (let k = 0; k < 9; k++) { box(S, 14, .3, 2, 0, 33, -4 - k * 18, emis(0xe8f4ff, 2.2), false); if (k < 4) ptl(S, V(0, 30, -4 - k * 18), 0xe0eeff, 1.2e3, 70); }
    spot(S, V(-2, 30, -2), V(8, 6, -14), 0xf0f6ff, 9e3, 70, .6, .6, true);
    ptl(S, V(4, 6, -8), 0x58c8ff, 140, 30);
    label(w, V(rx - 9.5, 14.6, rz - 1), 'chips, installed<small>in the cloud company\'s data centre</small>', 'plabel', 'border-color:#ffc24a');
    w.moon.intensity = 0; aimShadow(w, V(5, 0, -20), 40); w.R.toneMappingExposure = 1.2; w.clear = 0;
    return cam(w, V(-4, 13, 10), V(6, 8.5, -16), 48); };
  SH.A3b.preset = 'hall';

  // ── A7 · 526.5 "Imagine a chip manufacturer investing $1 billion": real-looking banded bundles of notes ─────────────
  const SHOT_A7_OLD = SH.A7;
  SH.A7 = w => { const c = SHOT_A7_OLD(w); const fg = w.fg; const [fx, fy, fz] = SITE.fab; const bx = fx + 20, bz = fz + 160;
    // drop the old bricks and bands (all small boxes above the pallet), keep pallet and plinth
    fg.children.slice().forEach(m => { if (m.geometry && m.geometry.parameters && m.geometry.parameters.width < 12) fg.remove(m); });
    const noteTop = std(0xffffff, .62, 0, { map: NOTE }), edgeL = std(0xffffff, .8, 0, { map: NOTE_EDGE }), strap = std(0xffffff, .45, .1, { map: STRAP, emissive: 0x6a4a08, emissiveIntensity: .25 });
    const bundle = (x, y, z, ry = 0) => { const b = new THREE.Group(); box(b, 6.4, 1.15, 2.75, 0, 0, 0, [edgeL, edgeL, noteTop, edgeL, edgeL, edgeL]); box(b, 1.1, 1.22, 2.82, 0, 0, 0, strap); b.position.set(x, y, z); b.rotation.y = ry; fg.add(b); return b; };
    // a strapped block: 4 × 5 bundles, 6 layers (the marked billion is a representation, not a count)
    for (let i = 0; i < 4; i++) for (let j = 0; j < 5; j++) for (let k = 0; k < 6; k++) bundle(bx - 9.6 + i * 6.5, fy + 22.6 + k * 1.2, bz - 5.6 + j * 2.8);
    for (const [x, z, ry, k] of [[-5, -2, .15, 0], [2, 1.5, -.25, 0], [-1, 0, .6, 1]]) bundle(bx + x, fy + 29.8 + k * 1.15, bz + z, ry);
    // one bundle opened and fanned at the front edge, so the notes read as notes
    for (let i = 0; i < 6; i++) { const n = new THREE.Mesh(new THREE.BoxGeometry(6.4, .05, 2.75), [edgeL, edgeL, noteTop, edgeL, edgeL, edgeL]); n.position.set(bx + 8.5 + i * .25, fy + 29.25 + i * .06, bz + 6 - i * .1); n.rotation.y = -.5 + i * .14; n.castShadow = true; fg.add(n); }
    // gold corner straps around the whole block: the stripe that marks the chip maker's own money
    for (const z of [bz - 4, bz + 4]) box(fg, 27, .3, .5, bx - .1, fy + 29.35, z, strap);
    w.S.traverse(o => { if (o.isSpotLight) o.intensity *= .45; }); w.R.toneMappingExposure = .9;
    c.position.add(V(-6, 16, -4)); c.lookAt(V(bx + 1, fy + 27, bz - 1)); return c; };

  // ── A9 · 576.0 "and on the orders it expected": the developer's tower dark; the chip maker's dock idle ───────────────
  SH.A9 = w => { const g = valley(w, { money: false, townGlow: 140, mistOp: .04, trucks: false });
    const devM = []; g.dev.traverse(o => { if (o.material) (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => { if (devM.some(d => d.m === m)) return; devM.push({ m, e0: m.emissiveIntensity, c0: m.color ? m.color.clone() : null }); if (m.emissiveIntensity !== undefined) m.emissiveIntensity *= .06; if (m.color) m.color.multiplyScalar(.35); }); });
    const segs = []; w.refs = { devM, segs };
    const [x, y, z] = SITE.dev, [fx, fy, fz] = SITE.fab;
    // a few windows still burning, high up
    seed(6); w.refs.lastLit = []; for (let i = 0; i < 7; i++) w.refs.lastLit.push(glow(w.S, V(x - 40 + rnd() * 90, y + 90 + rnd() * 120, z + 52), 0xffd9a0, 10, .7));
    // loss 1: the investment. The gold line of the marked billion from the fab to the tower, broken and fading at the tower
    const inv = new THREE.CatmullRomCurve3([at('fab', 110, 90), V(-60, 170, -1900), V(-250, 190, -1250), V(-300, 185, -1000)]);
    const pts = inv.getSpacedPoints(80); for (let i = 0; i < 80; i++) { if (i > 62 && i < 70) continue; const a = pts[i], b = pts[i + 1], k = i < 62 ? 1 : .35;
      const seg = new THREE.Mesh(new THREE.CylinderGeometry(3, 3, a.distanceTo(b), 8), new THREE.MeshBasicMaterial({ color: i < 62 ? 0xffc24a : 0xd0503a, transparent: true, opacity: .9 * k }));
      seg.position.copy(a).add(b).multiplyScalar(.5); seg.quaternion.setFromUnitVectors(V(0, 1, 0), b.clone().sub(a).normalize()); w.S.add(seg); segs.push({ seg, i }); }
    w.refs.gap = glow(w.S, pts[66], 0xff5030, 90, .8); w.refs.pts = pts; w.refs.inv = inv;
    // loss 2: the orders. Trucks parked dark at the dock, pallets that will not ship
    const F = g.fab; for (let k = 0; k < 3; k++) truck2(F, 24 + k * 14, 0, 92, -Math.PI / 2, { s: .43, lights: false });
    for (let k = 0; k < 10; k++) chipPallet(F, 60 + (k % 5) * 1.8, 0, 84 + Math.floor(k / 5) * 1.6, 0, 1.25);
    F.updateMatrixWorld(true); const dock = F.localToWorld(V(54, 4, 86));
    spot(w.S, F.localToWorld(V(60, 30, 120)), dock, 0xffd2a0, 2e5, 300, .6, .6, false); glow(w.S, F.localToWorld(V(60, 30, 120)), 0xffd2a0, 30, .9);
    // a lit foreground: the road and its lamps
    roadDetail(w, g, .56, .74, 4);
    label(w, V(x - 10, y + 250, z + 20), 'AI developer<small>struggles</small>', 'plabel', 'border-color:#d0503a');
    label(w, at('fab', 230), 'chip maker', 'plabel', 'border-color:#d0503a');
    w.after = P => { const a = P(pts[66]), b = P(dock);
      const card = (p, n, t, s, dx, dy) => `<div style="position:absolute;left:${p.x === null ? dx : p.x + dx}px;top:${p.y === null ? dy : p.y + dy}px;width:330px;background:rgba(20,16,20,.86);border:2px solid #d0503a;border-radius:8px;padding:12px 16px;color:#fff;font:700 28px Inter">
        <span style="display:inline-block;width:38px;height:38px;border-radius:50%;background:#d0503a;text-align:center;line-height:38px;margin-right:10px">${n}</span>✗ ${t}<div style="font:500 19px Inter;color:#f0c8b8;margin-top:6px">${s}</div></div>`;
      return card({ x: null, y: null }, 1, 'on its investment', 'its stake in the developer loses value', 150, 250) + card(b, 2, 'on the orders it expected', 'chips it expected to sell to the industry', -170, 70)
        + `<svg width="1920" height="1080" style="position:absolute;left:0;top:0"><line x1="480" y1="300" x2="${a.x}" y2="${a.y}" stroke="#d0503a" stroke-width="3"/><line x1="${b.x}" y1="${b.y + 70}" x2="${b.x}" y2="${b.y}" stroke="#d0503a" stroke-width="3"/></svg>`; };
    aimShadow(w, V(-250, 0, -1600), 1300, V(-.5, .7, .4)); w.moon.intensity = 1.9; w.R.toneMappingExposure = 1.55; w.S.fog.density = .00009;
    w.clear = 300;
    return cam(w, V(-620, 115, -250), V(-200, 140, -1500), 38); };

  // ── A10 · 692.0 "And expectations can change frighteningly quickly": a built platform on one pillar and scaffolds ─────
  SH.A10 = w => { const S = w.S;
    const pads = [[0, 0, 0, 3000]]; terrain(w, pads, { cz: 0, size: 24000, seg: 200 });
    // the town at the pillar's foot: paying customers
    place(S, 'town', { lit: .9 }, 0, 0, 470, 0, 1.6); seed(12); for (let i = 0; i < 70; i++) { const a = .2 + rnd() * 2.7, r = 520 + rnd() * 700; place(S, i % 6 ? 'house' : 'office2000', { lit: .8, seed: i }, Math.cos(a) * r, 0, 200 + Math.sin(a) * r * .7, rnd() * 6, i % 6 ? 1.1 : .7); }
    for (let i = 0; i < 260; i++) { const a = rnd() * 6.28, r = 300 + rnd() * 1300; glow(S, V(Math.cos(a) * r, 4, 200 + Math.sin(a) * r * .7), 0xffd9a0, 7 + rnd() * 6, .75); }
    // the pillar: cast concrete, formwork joints, flared foot and capital, warm light from the town
    const conc = std(0xffffff, .85, 0, { map: CONC }); CONC.repeat.set(6, 10);
    const pil = cyl(S, 120, 150, 900, 0, 450, 0, conc, 48); cyl(S, 200, 240, 40, 0, 20, 0, conc, 48); cyl(S, 170, 125, 60, 0, 905, 0, conc, 48);
    spot(S, V(0, 40, 520), V(0, 500, 0), 0xffc070, 2.4e6, 1600, .5, .6, false); ptl(S, V(0, 200, 300), 0xffb060, 4e5, 900);
    // the platform: concrete deck on steel girders, railings, the AI industry on top
    const deck = new THREE.Group(); deck.position.set(-80, 960, -260); S.add(deck);
    box(deck, 1700, 36, 1000, 0, 0, 0, std(0x8a8a86, .8, .1, { map: CONC }));
    const steel = std(0x5a6470, .45, .75);
    for (let k = -4; k <= 4; k++) box(deck, 1700, 40, 16, 0, -36, k * 115, steel);
    for (let k = -7; k <= 7; k++) box(deck, 14, 30, 1000, k * 115, -34, 0, steel);
    for (const s of [-1, 1]) { box(deck, 1700, 3, 3, 0, 40, s * 498, steel); for (let k = -42; k <= 42; k++) box(deck, 2, 22, 2, k * 20, 29, s * 498, steel); }
    place(deck, 'fab', {}, -420, 18, -120, .1, 1.3); place(deck, 'cloud', {}, 180, 18, -200, -.15, 1.3); place(deck, 'dev', {}, 520, 18, 220, .2, 1.3);
    for (const [px, pz] of [[-420, -100], [180, -180], [520, 240]]) glow(S, V(-80 + px, 1080, -260 + pz), 0xffc890, 260, .3);
    // expectations: slender lattice scaffolds; one buckles at mid-height, the deck still held by the pillar
    const lat = std(0x9aa8bc, .4, .7, { emissive: 0x1a2232, emissiveIntensity: .5 });
    const member = (par, a, b, r = 3.2) => { const m = new THREE.Mesh(new THREE.BoxGeometry(r, a.distanceTo(b), r), lat); m.position.copy(a).add(b).multiplyScalar(.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), b.clone().sub(a).normalize()); m.castShadow = true; par.add(m); };
    w.refs = { deck, lat, pil };
    const tower = (cx, cz, buckle) => { const R = 34, H = 900, N = 18, G = new THREE.Group(); G.position.set(cx, 0, cz); S.add(G); let bk = 1;
      const off = y => { if (!buckle) return 0; const t = y / H; return Math.max(0, 1 - Math.abs(t - .46) / .2) ** 2 * 70 * bk; };   // a kink, not a fall
      const P = (a, y) => V(Math.cos(a) * R + off(y), y, Math.sin(a) * R + off(y) * .3);
      const mem = []; const add = (ea, eb, r, popped) => { const m = new THREE.Mesh(new THREE.BoxGeometry(r, 1, r), lat); m.castShadow = true; G.add(m); mem.push({ m, ea, eb, popped }); };
      for (let k = 0; k < N; k++) { const y0 = k * H / N, y1 = (k + 1) * H / N; for (let c = 0; c < 4; c++) { const a = c * Math.PI / 2 + .785, a2 = a + Math.PI / 2;
        add([a, y0], [a, y1], 3.2); add([a, y1], [a2, y1], 2.2); add([a, y0], [a2, y1], 1.8, buckle && (k === 8 || k === 9) && c % 2); } }
      let hangM = null, red = null; if (buckle) { hangM = new THREE.Mesh(new THREE.BoxGeometry(1.8, 1, 1.8), lat); G.add(hangM); red = glow(S, V(cx + 90, .46 * H, cz), 0xd0503a, 120, .35); }
      const set = b => { bk = b; for (const e of mem) { const A = P(...e.ea), B = P(...e.eb); e.m.position.copy(A).add(B).multiplyScalar(.5); e.m.quaternion.setFromUnitVectors(V(0, 1, 0), B.clone().sub(A).normalize()); e.m.scale.y = A.distanceTo(B); e.m.visible = !(e.popped && b > .45); }
        if (hangM) { const hang = V(off(.46 * H) + R, .44 * H, 0), end = hang.clone().add(V(16, -60, 10)); hangM.position.copy(hang).add(end).multiplyScalar(.5); hangM.quaternion.setFromUnitVectors(V(0, 1, 0), end.clone().sub(hang).normalize()); hangM.scale.y = hang.distanceTo(end); hangM.visible = b > .45; red.material.opacity = .35 * Math.min(1, b * 1.5); } };
      set(1); if (buckle) w.refs.buckle = set;
      box(G, 120, 10, 120, 0, H + 5, 0, steel); };
    tower(-760, -560, false); tower(620, -620, false); tower(-720, 160, false); tower(640, 110, true);
    // twilight: cold sky, warm industry; low mist over the plain
    mist(w, 30, 0, 0, 2400, .08, 14, 0xc0c8d8);
    S.fog.density = .00006; w.R.toneMappingExposure = 1.35; aimShadow(w, V(0, 400, -100), 1600, V(.5, .55, .65)); w.moon.intensity = 2.2;
    label(w, V(0, 300, 160), 'paying customers<small>external economic value</small>', 'plabel', 'border-color:#ffc24a;margin-left:-380px');
    label(w, V(-720, 640, 160), 'expectations', 'plabel', 'border-color:#c8d4e8;margin-left:-40px');
    label(w, V(700, 470, 110), 'expectations<small>one gives way</small>', 'plabel', 'border-color:#d0503a;margin-left:40px');
    label(w, V(-80, 1330, -260), 'the AI industry<small style="display:block;font:500 18px Inter">chip maker · cloud company · AI developer</small>', 'note', 'font-size:28px;color:#f2ead8;text-align:center');
    w.clear = 0; return cam(w, V(1700, 1350, 2900), V(-60, 640, -150), 40); };
  SH.A10.preset = 'twilight';

  // ── E · 430.2 "it shows the sheer scale of": a dense campus at dusk; the outline tower stands over it ─────────────────
  SH.E = w => { const S = w.S; const pads = [[0, 0, 0, 1600]]; terrain(w, pads, { cz: 0 });
    seed(4); for (let i = 0; i < 6; i++) for (let j = 0; j < 3; j++) if (!(i === 3 && j === 1)) place(S, 'dchall', {}, -1000 + i * 330, 0, -760 + j * 300, .05, 1.1);
    for (let i = 0; i < 6; i++) place(S, 'chiller', {}, 520 + (i % 3) * 120, 0, -560 + Math.floor(i / 3) * 140, .05, .9);
    w.cranes = [place(S, 'crane', {}, -1100, 0, 120, .8, 1.3), place(S, 'crane', {}, 640, 0, 160, -.4, 1.1)];
    for (let k = 0; k < 6; k++) place(S, 'pylon', { h: 140 }, 900 + k * 40, 0, 600 - k * 420, .1, 1.2);
    // substation yard: transformers in a fenced gravel bed
    for (let i = 0; i < 4; i++) { box(S, 40, 36, 30, 760 + i * 70, 18, 260, std(0x6a7078, .5, .6)); for (let k = 0; k < 6; k++) box(S, 44, 26, 2, 760 + i * 70, 18, 244 + k * 6, std(0x4a5058, .5, .6)); }
    // a hall under construction: bare steel frame
    const st = std(0x8a9098, .5, .7); for (let i = 0; i < 6; i++) for (const z of [60, 220]) cyl(S, 3, 3, 70, -860 + i * 50, 35, z, st, 6); for (const z of [60, 220]) box(S, 260, 4, 4, -735, 70, z, st); for (let i = 0; i < 6; i++) box(S, 4, 4, 160, -860 + i * 50, 70, 140, st);
    // perimeter road and floodlights
    for (let k = 0; k < 16; k++) { const x = -1200 + k * 160; glow(S, V(x, 40, 520), 0xffd2a0, 30, .9); cyl(S, 1, 1.4, 40, x, 20, 520, st, 6); }
    for (const [x, z] of [[-1000, -900], [200, -900], [-1000, 400], [400, 420]]) spot(S, V(x, 120, z), V(-200, 0, -300), 0xe8f2ff, 6e5, 1600, .6, .6, false);
    // the outline tower: hatched faces, bright gold edges, floor rings; it thins into cloud, so it reads as an idea
    const H = 5200, Tg = new THREE.BoxGeometry(560, H, 560); Tg.translate(0, H / 2, 0); const tx = 120, tz = -360;
    const hatch = T(256, 256, (g, W) => { g.strokeStyle = 'rgba(255,200,90,.75)'; g.lineWidth = 4; for (let k = -W; k < 2 * W; k += 20) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k + W, W); g.stroke(); } }, [2, 20]);
    const tw = new THREE.Mesh(Tg, new THREE.MeshBasicMaterial({ map: hatch, transparent: true, opacity: .5, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending })); tw.position.set(tx, 0, tz); S.add(tw); const towerM = [tw.material]; w.refs = { towerM, tx, tz, H };
    const eg = new THREE.EdgesGeometry(Tg), ep = eg.attributes.position; for (let i = 0; i < ep.count; i += 2) { const a = V(ep.getX(i), ep.getY(i), ep.getZ(i)).add(V(tx, 0, tz)), b = V(ep.getX(i + 1), ep.getY(i + 1), ep.getZ(i + 1)).add(V(tx, 0, tz));
      const m = new THREE.Mesh(new THREE.CylinderGeometry(5, 5, a.distanceTo(b), 8), new THREE.MeshBasicMaterial({ color: 0xffc24a })); m.position.copy(a).add(b).multiplyScalar(.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), b.clone().sub(a).normalize()); S.add(m); towerM.push(m.material); }
    for (let k = 1; k < 30; k++) { const r = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.PlaneGeometry(560, 560)), new THREE.LineBasicMaterial({ color: 0xffc24a, transparent: true, opacity: .5 - k * .012 })); r.rotation.x = Math.PI / 2; r.position.set(tx, k * 180, tz); S.add(r); towerM.push(r.material); }
    glow(S, V(tx, 30, tz), 0xffc24a, 900, .35); ptl(S, V(tx, 60, tz), 0xffb040, 8e5, 900);
    for (let i = 0; i < 26; i++) { const c = new THREE.Sprite(new THREE.SpriteMaterial({ map: CLOUD, color: 0xe8b8a8, transparent: true, opacity: .7, depthWrite: false })); c.position.set(tx + (rnd() - .5) * 3200, 2600 + rnd() * 1400, tz + (rnd() - .5) * 1800); c.scale.set(1600 + rnd() * 1200, 700 + rnd() * 400, 1); S.add(c); }
    label(w, V(tx, 1500, tz), '$5.5 trillion<small>FORECAST · capital spending to 2030, seven companies · not money spent</small>', 'plabel', 'border-color:#ffc24a;font-size:44px');
    aimShadow(w, V(-200, 0, -200), 1400, V(-.6, .35, -.7)); w.moon.intensity = 2.0; S.fog.density = .00006;
    w.clear = 0; return cam(w, V(-300, 460, 2100), V(0, 820, -400), 56); };
  SH.E.preset = 'duskWarm';

  // ── the railway, rebuilt: ballast, timber sleepers, steel rails, signals, telegraph wires; steam trains ─────────────
  const WOOD = T(64, 16, (g, W, H) => { g.fillStyle = '#4a3a2c'; g.fillRect(0, 0, W, H); for (let y = 2; y < H; y += 3) { g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(0, y, W, 1); } });
  const BALLAST = T(128, 128, (g, W) => { g.fillStyle = '#5a5650'; g.fillRect(0, 0, W, W); seed(9); for (let i = 0; i < 1600; i++) { const v = 60 + rnd() * 90 | 0; g.fillStyle = `rgb(${v},${v - 2},${v - 6})`; g.fillRect(rnd() * W, rnd() * W, 2 + rnd() * 3, 2 + rnd() * 3); } }, [1, 60]);
  function track(w, curve, n, o = {}) { const pts = curve.getSpacedPoints(n);
    // ballast bed: a trapezoid ribbon
    const pos = [], uv = [], idx = []; pts.forEach((q, i) => { const t = curve.getTangentAt(i / n), nx = t.z, nz = -t.x; [[-13, 0], [-8, 2.2], [8, 2.2], [13, 0]].forEach(([o2, y], j) => { pos.push(q.x + nx * o2, y, q.z + nz * o2); uv.push(j / 3, i * .5); });
      if (i) for (let j = 0; j < 3; j++) { const a = (i - 1) * 4 + j, b = i * 4 + j; idx.push(a, b, a + 1, a + 1, b, b + 1); } });
    const bg = new THREE.BufferGeometry(); bg.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); bg.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); bg.setIndex(idx); bg.computeVertexNormals();
    const bm = new THREE.Mesh(bg, std(o.rust ? 0x9a8a78 : 0xffffff, .95, 0, { map: BALLAST, side: THREE.DoubleSide })); bm.receiveShadow = true; w.S.add(bm);
    // sleepers (instanced)
    const sg = new THREE.BoxGeometry(14, .9, 1.8); const im = new THREE.InstancedMesh(sg, std(0xffffff, .9, 0, { map: WOOD, color: o.rust ? 0x9a8a80 : 0xffffff }), n + 1); const m4 = new THREE.Matrix4(), qq = new THREE.Quaternion();
    pts.forEach((q, i) => { const t = curve.getTangentAt(i / n); qq.setFromAxisAngle(V(0, 1, 0), Math.atan2(t.x, t.z)); m4.compose(V(q.x, 2.4, q.z), qq, V(1, 1, 1)); im.setMatrixAt(i, m4); }); im.receiveShadow = true; w.S.add(im);
    // rails: head, web and foot along the curve
    const railM = o.rust ? std(0x6a4030, .7, .4) : std(0xc8d0d8, .2, .95);
    for (const off of [-3.6, 3.6]) { const c = new THREE.CatmullRomCurve3(pts.map((q, i) => { const t = curve.getTangentAt(i / n); return V(q.x + t.z * off, 3.4, q.z - t.x * off); }));
      const m = new THREE.Mesh(new THREE.TubeGeometry(c, n * 2, .42, 6), railM); w.S.add(m);
      const f = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(c.points.map(p => V(p.x, 2.95, p.z))), n * 2, .55, 4), std(0x3a3430, .7, .4)); f.scale.y = 1; w.S.add(f); }
    // weeds through an unused line
    if (o.weeds) { seed(31); const wg = new THREE.ConeGeometry(.9, 3, 5); const wim = new THREE.InstancedMesh(wg, std(0x4a5a34, .9, 0), o.weeds); for (let k = 0; k < o.weeds; k++) { const u = rnd(), q = curve.getPointAt(u), t = curve.getTangentAt(u), s = (rnd() - .5) * 22;
      m4.compose(V(q.x + t.z * s, 2.6, q.z - t.x * s), qq.setFromAxisAngle(V(0, 1, 0), rnd() * 6), V(1, .6 + rnd(), 1)); wim.setMatrixAt(k, m4); } w.S.add(wim); }
    return pts; }
  function telegraph(w, curve, side, n, from = 0, to = 1) { const tops = []; for (let i = 0; i <= n; i++) { const u = Math.min(1, from + (to - from) * i / n), q = curve.getPointAt(u), t = curve.getTangentAt(u); const p = V(q.x + t.z * side * 30, 0, q.z - t.x * side * 30);
      cyl(w.S, .9, 1.2, 44, p.x, 22, p.z, std(0x3a2c20, .9, 0), 6); box(w.S, 12, .8, .8, p.x, 42, p.z, std(0x3a2c20, .9, 0)).rotation.y = Math.atan2(t.x, t.z) + Math.PI / 2; tops.push(p); }
    const wm = new THREE.LineBasicMaterial({ color: 0x1a1410, transparent: true, opacity: .7 });
    for (let i = 0; i < tops.length - 1; i++) for (const dy of [41.5, 39]) { const a = tops[i], b = tops[i + 1], ps = []; for (let k = 0; k <= 12; k++) { const s = k / 12; ps.push(V(a.x + (b.x - a.x) * s, dy - Math.sin(s * Math.PI) * 3, a.z + (b.z - a.z) * s)); } w.S.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(ps), wm)); } }
  function semaphore(w, p, rot, clear) { cyl(w.S, .8, 1, 50, p.x, 25, p.z, std(0x2a2a2c, .6, .4), 8); const arm = box(w.S, 12, 2, .6, p.x + 6, 46, p.z, std(0xb82a20, .5, .1)); arm.rotation.z = clear ? .7 : 0;
    glow(w.S, V(p.x, 44, p.z + 1), clear ? 0x40ff80 : 0xff3020, 14, .95); }
  // a steam train: locomotive (boiler, smokebox, chimney, dome, cab, driving wheels, rods), tender, coaches
  function steamTrain(par, x, y, z, rot, o = {}) { const g = new THREE.Group(); const lit = o.lit ?? .9, cold = !!o.cold;
    const bodyC = std(o.col ?? 0x1e3a2c, .35, .55), blk = std(0x141416, .55, .5), brass = std(0xc8a050, .25, .9), red = std(0x8a2018, .5, .2);
    const boiler = cyl(g, 4.6, 4.6, 26, 9, 11, 0, bodyC, 24); boiler.rotation.z = Math.PI / 2;
    const sb = cyl(g, 4.9, 4.9, 5, 24, 11, 0, blk, 24); sb.rotation.z = Math.PI / 2; const door = cyl(g, 3.6, 3.6, .6, 26.6, 11, 0, blk, 24); door.rotation.z = Math.PI / 2;
    for (const bx of [0, 8, 16]) { const b = cyl(g, 4.75, 4.75, .5, bx, 11, 0, brass, 24); b.rotation.z = Math.PI / 2; }
    cyl(g, 1.5, 1.9, 6, 23, 18, 0, blk, 16); cyl(g, 2.1, 2.1, 1, 23, 21.2, 0, blk, 16); cyl(g, 1.8, 2.2, 3, 12, 16.6, 0, brass, 16);
    box(g, 9, 11, 9.6, -7, 13, 0, bodyC); box(g, 10.4, .8, 10.6, -7, 18.8, 0, blk); for (const s of [-1, 1]) box(g, 3.6, 3.4, .2, -6, 15, s * 4.85, std(0x101010, .1, .5, { emissive: cold ? 0 : 0xff9a40, emissiveIntensity: 1.2 }));
    box(g, 40, 1.2, 9.4, 6, 6.2, 0, blk); box(g, 1.4, 3, 10, 27.4, 5.6, 0, red); for (const s of [-1, 1]) cyl(g, .8, .8, 2.4, 28.6, 5.6, s * 3.4, std(0x202022, .4, .8), 10).rotation.z = Math.PI / 2;
    for (const s of [-1, 1]) { for (const wx of [-4, 4, 12]) { const d = cyl(g, 3.6, 3.6, .9, wx, 3.6, s * 4.0, red, 22); d.rotation.x = Math.PI / 2; const h = cyl(g, 1.0, 1.0, 1.0, wx, 3.6, s * 4.1, blk, 10); h.rotation.x = Math.PI / 2; }
      box(g, 17, .7, .5, 4, 3.4, s * 4.7, std(0xb8c0c8, .2, .9)); const lw = cyl(g, 1.8, 1.8, .8, 21, 1.9, s * 3.8, blk, 14); lw.rotation.x = Math.PI / 2;
      const cy = cyl(g, 1.8, 1.8, 6, 21, 5, s * 4.2, blk, 14); cy.rotation.z = Math.PI / 2; }
    if (!cold) { glow(g, V(28.2, 13, 0), 0xfff2d0, 14, .95); beam(g, V(28.4, 13, 0), V(1, -.03, 0), 160, 26, 0xfff2d8, .04); }
    // tender
    box(g, 16, 9, 9.4, -20, 9.6, 0, bodyC); box(g, 15, 2, 8.4, -20, 14.4, 0, std(0x0c0c0e, .95, 0)); for (const s of [-1, 1]) for (const wx of [-25, -15]) { const d = cyl(g, 2.2, 2.2, .8, wx, 2.2, s * 3.9, blk, 16); d.rotation.x = Math.PI / 2; }
    // coaches
    const coach = std(o.coach ?? 0x6a2a24, .45, .2), cream = std(o.cream ?? 0xe0d4b8, .5, .1);
    for (let k = 0; k < (o.n ?? 4); k++) { const x0 = -40 - k * 33; box(g, 31, 6, 9.4, x0, 8, 0, coach); box(g, 31, 5, 9.4, x0, 13.5, 0, cream);
      const rf = cyl(g, 5, 5, 31, x0, 15, 0, std(0x3a3a3c, .6, .3), 18); rf.rotation.z = Math.PI / 2; rf.scale.set(1, 1, .45);
      for (let wnd = 0; wnd < 7; wnd++) { const on = !cold && rnd() < lit; for (const s of [-1, 1]) box(g, 2.8, 3, .2, x0 - 12 + wnd * 4, 13.6, s * 4.75, new THREE.MeshStandardMaterial({ color: 0x141820, roughness: .1, metalness: .5, emissive: on ? 0xffc880 : 0, emissiveIntensity: on ? 1.6 : 0 })); }
      for (const s of [-1, 1]) for (const wx of [x0 - 11, x0 - 8, x0 + 8, x0 + 11]) { const d = cyl(g, 1.8, 1.8, .7, wx, 1.8, s * 3.9, blk, 14); d.rotation.x = Math.PI / 2; } }
    // steam: a plume from the chimney, trailing back, warm underneath
    if (o.steam !== false && !cold) { seed(19); for (let i = 0; i < 26; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: CLOUD, color: i < 6 ? 0xfff2e0 : 0xd8c8c0, transparent: true, opacity: .75 - i * .02, depthWrite: false }));
      s.position.set(23 - i * 7, 26 + i * 2.6 + rnd() * 4, (rnd() - .5) * 8); s.scale.set(16 + i * 3.4, 12 + i * 2.6, 1); g.add(s); } }
    g.position.set(x, y, z); g.rotation.y = rot; g.scale.setScalar(o.s ?? 1); par.add(g); return g; }
  // a lit city at the end of the productive line: a great train shed, warehouses, offices, chimneys
  function city(w, cx, cz) { const S = w.S; seed(23);
    const shed = cyl(S, 90, 90, 260, cx, 0, cz, std(0x2a2a2e, .6, .3, { emissive: 0xffb060, emissiveIntensity: .25 }), 32); shed.rotation.x = Math.PI / 2; shed.scale.set(1, 1, .6);
    box(S, 190, 70, 30, cx, 35, cz + 130, std(0x7a4a34, .8, 0)); glow(S, V(cx, 50, cz + 150), 0xffd090, 220, .5); ptl(S, V(cx, 60, cz + 200), 0xffc070, 8e4, 500);
    for (let i = 0; i < 60; i++) { const x = cx + (rnd() - .5) * 2000, z = cz - 60 - rnd() * 700; if (Math.abs(x - cx) < 120 && z > cz - 200) continue; const tall = rnd() < .35;
      place(S, tall ? 'office2000' : 'house', { lit: .9, seed: i }, x, 0, z, rnd() * .4, tall ? 1.2 + rnd() * .8 : 2.2); }
    for (let i = 0; i < 9; i++) { const x = cx + (rnd() - .5) * 1600, z = cz - 200 - rnd() * 500; cyl(S, 6, 9, 120, x, 60, z, std(0x5a3a2c, .9, 0), 10);
      for (let k = 0; k < 6; k++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: CLOUD, color: 0xc8b0a8, transparent: true, opacity: .5 - k * .06, depthWrite: false })); s.position.set(x + k * 30, 140 + k * 26, z); s.scale.set(80 + k * 30, 60 + k * 20, 1); S.add(s); } }
    for (let i = 0; i < 500; i++) glow(S, V(cx + (rnd() - .5) * 2200, 4 + rnd() * 90 * rnd(), cz - rnd() * 900), [0xffd9a0, 0xffe8c8, 0xffc070][i % 3], 10 + rnd() * 14, .85);
    glow(S, V(cx, 260, cz - 300), 0xffb070, 2600, .2); }
  function railway2(w) { const flat = [[0, 0, 0, 40000]]; terrain(w, flat, { size: 30000, seg: 160, cz: -6000 });
    const L = new THREE.CatmullRomCurve3([V(0, 0, 500), V(0, 0, -200), V(-110, 0, -900), V(-520, 0, -2000), V(-900, 0, -3200)]);
    const R = new THREE.CatmullRomCurve3([V(0, 0, -200), V(140, 0, -900), V(800, 0, -2600), V(2300, 0, -7400)]);
    return { L, R }; }

  // ── B1 · 1047.5 "A railway connecting productive cities may": the busy line, lit city ahead ───────────────────────────
  SH.B1 = w => { const r = railway2(w); track(w, r.L, 700); track(w, r.R, 900, { rust: true, weeds: 400 });
    telegraph(w, r.L, -1, 12, .2, 1); semaphore(w, V(-40, 0, -360), 0, true); semaphore(w, V(44, 0, -380), 0, false);
    city(w, -1000, -3500);
    for (let i = 0; i < 40; i++) { const z = -400 - i * 80; glow(w.S, V(-260 - i * 12 + (i % 3) * 40, 3, z), 0xffd9a0, 8, .7); }   // farms and lamps along the line
    const q = r.L.getPointAt(.105), t = r.L.getTangentAt(.105); const tr = steamTrain(w.S, q.x, 0, q.z, Math.atan2(-t.z, t.x) + Math.PI, { n: 5, lit: .95 }); w.refs = { L: r.L, R: r.R, tr };
    seed(3); for (let i = 0; i < 160; i++) { const x = -1800 + rnd() * 1400, z = -400 - rnd() * 2600; if (Math.abs(x - r.L.getPointAt(Math.min(1, Math.max(0, (-z - 200) / 3000))).x) < 60) continue; place(w.S, 'house', { lit: .6, seed: i }, x, 0, z, rnd() * 6, 1.4); }
    label(w, V(-1000, 360, -3600), 'productive cities<small>busy trains, long-term returns</small>', 'plabel', 'border-color:#ffc24a;font-size:28px');
    aimShadow(w, V(-60, 0, -500), 700, V(-.5, .35, -.8)); w.moon.intensity = 2.4;
    w.clear = 0; return cam(w, V(60, 26, 340), V(-230, 30, -1500), 38); };
  SH.B1.preset = 'duskWarm';

  // ── B2 · 1059.6 "insufficient demand may become a financial disaster": the underused station ───────────────────────────
  SH.B2 = w => { const r = railway2(w); track(w, r.R, 900, { rust: true, weeds: 700 }); track(w, r.L, 700);
    telegraph(w, r.R, 1, 14, .05, .7);
    const u = .46, pq = r.R.getPointAt(u), pt = r.R.getTangentAt(u).normalize(), pn = V(pt.z, 0, -pt.x), ang = Math.atan2(pt.x, pt.z);
    // platform: stone edge, cracked surface with weeds, two lamps (one out), a bench, an empty nameboard, a small station house
    const P0 = pq.clone().addScaledVector(pn, 24);
    const pf = box(w.S, 24, 6, 300, P0.x, 3, P0.z, std(0x6a6460, .9, 0, { map: CONC })); pf.rotation.y = ang; const edge = box(w.S, 2, 6.4, 300, pq.x + pn.x * 12.5, 3.2, pq.z + pn.z * 12.5, std(0xc8c0b0, .8, 0)); edge.rotation.y = ang;
    const H0 = pq.clone().addScaledVector(pn, 52).addScaledVector(pt, 30); const hs = new THREE.Group(); hs.position.copy(H0); hs.rotation.y = ang; w.S.add(hs);
    box(hs, 30, 18, 60, 0, 9, 0, std(0x7a5444, .85, 0)); const roof = box(hs, 34, 2, 64, 0, 22, 0, std(0x2a2628, .7, .2)); roof.scale.y = 1;
    const rp = box(hs, 26, 12, 64, 0, 24, 0, std(0x2e2a2c, .7, .2)); rp.rotation.z = .785; rp.scale.set(.75, .75, 1);
    box(hs, .3, 5, 4, -15.2, 9, -10, new THREE.MeshStandardMaterial({ color: 0x141820, emissive: 0xffc070, emissiveIntensity: 1.2 })); for (const dz of [8, 22]) box(hs, .3, 5, 4, -15.2, 9, dz, std(0x101418, .1, .5));
    const lampAt = (s, on) => { const p = pq.clone().addScaledVector(pn, 20).addScaledVector(pt, s); cyl(w.S, .5, .7, 22, p.x, 17, p.z, std(0x1a1a1c, .6, .4), 8); box(w.S, 2.4, 3, 2.4, p.x, 29, p.z, new THREE.MeshStandardMaterial({ color: 0x202020, emissive: on ? 0xffc070 : 0, emissiveIntensity: 2 }));
      if (on) { glow(w.S, V(p.x, 29, p.z), 0xffc070, 26, .9); spot(w.S, V(p.x, 30, p.z), V(p.x, 0, p.z), 0xffc070, 1.2e4, 70, .9, .7, true); } };
    lampAt(-50, false); lampAt(10, true); lampAt(70, false);
    const bench = pq.clone().addScaledVector(pn, 26).addScaledVector(pt, 18); const bg = new THREE.Group(); bg.position.copy(bench); bg.position.y = 6; bg.rotation.y = ang; w.S.add(bg); box(bg, 3, .6, 12, 0, 3, 0, std(0x4a3a2c, .9, 0)); box(bg, .6, 4, 12, 1.4, 5, 0, std(0x4a3a2c, .9, 0));
    const nb = pq.clone().addScaledVector(pn, 22).addScaledVector(pt, -22); const ng = new THREE.Group(); ng.position.copy(nb); ng.rotation.y = ang + Math.PI / 2; w.S.add(ng); box(ng, 22, 5, .6, 0, 19, 0, std(0x2a3a5a, .7, .1)); for (const s of [-1, 1]) cyl(ng, .4, .4, 17, s * 9, 8.5, 0, std(0x1a1a1c, .6, .4), 6);
    // the train: a short one, standing cold, coaches dark
    const q = r.R.getPointAt(.465), t = r.R.getTangentAt(.465); steamTrain(w.S, q.x, 0, q.z, Math.atan2(-t.z, t.x) + Math.PI, { n: 2, cold: true, col: 0x3a3430, coach: 0x4a3a34, cream: 0x8a8478 });
    // empty country to the horizon: no lights, cold mist
    mist(w, 6, 900, -2600, 1400, .14, 16, 0xa8b0bc);
    label(w, V(P0.x, 46, P0.z), 'too few passengers<small>a financial disaster</small>', 'plabel', 'border-color:#d0503a;font-size:28px');
    aimShadow(w, pq, 300, V(-.4, .4, -.8)); w.moon.intensity = 2.0; w.R.toneMappingExposure = 1.45;
    const c2 = r.R.getPointAt(.435).addScaledVector(pn, -34); w.clear = 0; return cam(w, V(c2.x, 13, c2.z), V(pq.x + pn.x * 20, 16, pq.z + pn.z * 20).addScaledVector(pt, 40), 40); };
  SH.B2.preset = 'duskCold';

  // ── D2/D3 polish: the page as a sheet that bends in the air; light shafts; real birds ─────────────────────────────────
  function sheet(w, p, s, bend, rot) { const g = new THREE.PlaneGeometry(2.6, 1, 48, 20); const q = g.attributes.position;
    for (let i = 0; i < q.count; i++) { const x = q.getX(i), y = q.getY(i); q.setZ(i, bend * (Math.sin(x * 1.2) * .22 + Math.pow(Math.max(0, x - .4), 2) * .35 + Math.pow(Math.max(0, y - .1), 2) * .2 * Math.max(0, x))); } g.computeVertexNormals();
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: window.__PAGE, roughness: .8, side: THREE.DoubleSide, emissive: 0xffe8c8, emissiveMap: window.__PAGE, emissiveIntensity: .22 }));
    m.position.copy(p); m.rotation.set(...rot); m.scale.setScalar(s); m.castShadow = true; w.S.add(m); return m; }
  function birds2(cx, cy, n, s, sd = 17) { seed(sd); let h = ''; for (let i = 0; i < n; i++) { const x = cx + (i - n / 2) * 46 * s + (rnd() - .5) * 40 * s, y = cy + Math.abs(i - n / 2) * 16 * s + (rnd() - .5) * 30 * s, k = s * (.55 + rnd() * .6), ph = rnd();
      const up = ph < .5; const wy = up ? -11 * k : 6 * k;   // wings up or down: a flock mid-flap
      h += `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)})" fill="#2a1c20" opacity="${(.7 + .3 * k / s).toFixed(2)}"><ellipse cx="0" cy="0" rx="${(4.2 * k).toFixed(1)}" ry="${(1.6 * k).toFixed(1)}"/>`
        + `<path d="M${-1 * k},0 Q${-7 * k},${wy * .8} ${-15 * k},${wy} Q${-8 * k},${wy * .2 + 1.5 * k} ${-1 * k},${1.2 * k} Z"/><path d="M${1 * k},0 Q${7 * k},${wy * .8} ${15 * k},${wy} Q${8 * k},${wy * .2 + 1.5 * k} ${1 * k},${1.2 * k} Z"/>`
        + `<path d="M${4 * k},${-.6 * k} l${2.6 * k},${-.4 * k} l${-1.6 * k},${1.4 * k} Z"/></g>`; } return h; }
  const rays = (P, sp, op) => { const p = P(sp); return `<div style="position:absolute;inset:0;mix-blend-mode:screen;opacity:${op};background:repeating-conic-gradient(from 0deg at ${p.x.toFixed(0)}px ${p.y.toFixed(0)}px,rgba(255,214,160,.0) 0deg,rgba(255,214,160,.22) 2deg,rgba(255,214,160,0) 5deg,rgba(255,214,160,0) 9deg);-webkit-mask-image:radial-gradient(circle at ${p.x.toFixed(0)}px ${p.y.toFixed(0)}px,#000 0,rgba(0,0,0,.6) 380px,transparent 1300px)"></div>`
    + `<div style="position:absolute;inset:0;background:radial-gradient(circle at ${p.x.toFixed(0)}px ${p.y.toFixed(0)}px,rgba(255,200,140,.35),rgba(255,170,110,.1) 500px,transparent 1100px);mix-blend-mode:screen"></div>`; };
  SH.D2 = w => { const g = valley(w, { money: false, townGlow: 60, mistOp: .16 }); const sp = V(-5200, 380, -16000); sun(w, sp, 1400);
    aimShadow(w, V(0, 0, -900), 1800, V(-.3, .22, -1));
    sheet(w, V(300, 565, 860), 88, .9, [-.62, .38, .16]);
    mist(w, 90, -200, -1400, 1400, .1, 12, 0xffd0b0);
    w.after = P => rays(P, sp, .9);
    w.svg = birds2(1180, 250, 9, 1.5);
    return cam(w, V(420, 640, 1100), V(-200, 120, -1600), 44); };
  SH.D3 = w => { const g = valley(w, { money: false, townGlow: 40, mistOp: .16 }); const sp = V(-3800, 620, -16000); sun(w, sp, 1700);
    aimShadow(w, V(0, 0, -1200), 2600, V(-.3, .25, -1)); sheet(w, V(-60, 260, -200), 34, .7, [-1.0, .2, .6]);
    mist(w, 90, -200, -1400, 1400, .1, 12, 0xffd0b0);
    w.after = P => rays(P, sp, .8);
    w.svg = birds2(1520, 380, 7, 1.15, 23);
    w.title = true;
    return cam(w, V(900, 2300, 2400), V(-300, 300, -2600), 40); };

  // ── B2, revision 3: the unproductive railway, weathered and real (replaces the B2 above) ─────────────────────────────
  const BRICK = T(256, 256, (g, W) => { seed(13); g.fillStyle = '#5a4a40'; g.fillRect(0, 0, W, W);
    for (let r = 0; r < 16; r++) for (let c = -1; c < 9; c++) { const v = rnd(); g.fillStyle = `rgb(${110 + v * 40 | 0},${64 + v * 22 | 0},${50 + v * 16 | 0})`; g.fillRect(c * 32 + (r % 2) * 16 + 1, r * 16 + 1, 30, 14); }
    const gr = g.createLinearGradient(0, 0, 0, W); gr.addColorStop(0, 'rgba(20,20,20,.05)'); gr.addColorStop(1, 'rgba(20,18,16,.45)'); g.fillStyle = gr; g.fillRect(0, 0, W, W);
    for (let i = 0; i < 14; i++) { g.fillStyle = `rgba(30,28,26,${.08 + rnd() * .12})`; g.fillRect(rnd() * W, 0, 3 + rnd() * 6, W * (.3 + rnd() * .7)); } });
  const TILES = T(256, 256, (g, W) => { seed(15); g.fillStyle = '#22262a'; g.fillRect(0, 0, W, W);
    for (let r = 0; r < 12; r++) for (let c = -1; c < 11; c++) { if (rnd() < .04) continue; const v = rnd(); g.fillStyle = `rgb(${58 + v * 26 | 0},${62 + v * 26 | 0},${66 + v * 24 | 0})`; g.fillRect(c * 26 + (r % 2) * 13 + 1, r * 22 + 1, 24, 19); g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(c * 26 + (r % 2) * 13 + 1, r * 22 + 17, 24, 3); }
    for (let i = 0; i < 10; i++) { g.fillStyle = `rgba(90,110,70,${.15 + rnd() * .2})`; g.beginPath(); g.arc(rnd() * W, rnd() * W, 4 + rnd() * 10, 0, 6.3); g.fill(); } });
  const PLANKS = T(128, 128, (g, W) => { seed(21); g.fillStyle = '#1c1a18'; g.fillRect(0, 0, W, W);
    for (let k = 0; k < 4; k++) { const v = rnd(); g.save(); g.translate(W / 2, 18 + k * 31); g.rotate((rnd() - .5) * .12); g.fillStyle = `rgb(${96 + v * 30 | 0},${86 + v * 24 | 0},${70 + v * 20 | 0})`; g.fillRect(-62, -12, 124, 24);
      for (let y = -10; y < 12; y += 4) { g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(-62, y, 124, 1); } g.fillStyle = '#2a2420'; g.fillRect(-56, -2, 4, 4); g.fillRect(52, -2, 4, 4); g.restore(); } });
  const SPOKES = T(128, 128, (g, W) => { g.fillStyle = '#00000000'; g.clearRect(0, 0, W, W); g.fillStyle = '#5a1a14'; g.beginPath(); g.arc(64, 64, 62, 0, 6.3); g.fill();
    g.fillStyle = '#1a1414'; g.beginPath(); g.arc(64, 64, 54, 0, 6.3); g.fill(); g.strokeStyle = '#6a2018'; g.lineWidth = 7; for (let k = 0; k < 14; k++) { const a = k / 14 * 6.283; g.beginPath(); g.moveTo(64, 64); g.lineTo(64 + Math.cos(a) * 56, 64 + Math.sin(a) * 56); g.stroke(); }
    g.fillStyle = '#7a2a20'; g.beginPath(); g.arc(64, 64, 15, 0, 6.3); g.fill(); g.fillStyle = '#9aa0a8'; g.beginPath(); g.arc(64, 64, 6, 0, 6.3); g.fill();
    g.fillStyle = '#3a1210'; g.beginPath(); g.moveTo(64, 64); g.arc(64, 64, 40, 1.9, 2.9); g.fill(); });
  SH.B2 = w => { const S = w.S;
    const R = new THREE.CatmullRomCurve3([V(0, 0, -200), V(140, 0, -900), V(800, 0, -2600), V(2300, 0, -7400)]);
    const L = new THREE.CatmullRomCurve3([V(0, 0, 500), V(0, 0, -200), V(-110, 0, -900), V(-520, 0, -2000), V(-900, 0, -3200)]);
    const u = .46, pq = R.getPointAt(u), pt = R.getTangentAt(u).normalize(), pn = V(pt.z, 0, -pt.x), ang = Math.atan2(pt.x, pt.z);
    // ground: uneven, dry grass and gravel, low hills rising in the distance; flat only under the tracks and the station
    const rp = R.getSpacedPoints(260), lp = L.getSpacedPoints(160), st = pq.clone().addScaledVector(pn, 40);
    const size = 16000, seg = 260, geo = new THREE.PlaneGeometry(size, size, seg, seg); geo.rotateX(-Math.PI / 2); const p = geo.attributes.position, col = new Float32Array(p.count * 3);
    const cGr = new THREE.Color(0x6e6040), cGr2 = new THREE.Color(0x585a3e), cGv = new THREE.Color(0x4a4642), cc = new THREE.Color();
    for (let i = 0; i < p.count; i++) { const x = p.getX(i) + pq.x, z = p.getZ(i) + pq.z; let dT = 1e9; for (const q of rp) { const d = (x - q.x) ** 2 + (z - q.z) ** 2; if (d < dT) dT = d; } for (const q of lp) { const d = (x - q.x) ** 2 + (z - q.z) ** 2; if (d < dT) dT = d; } dT = Math.sqrt(dT);
      const dS = Math.hypot(x - st.x, z - st.z), far = Math.min(1, Math.max(0, (Math.hypot(x - pq.x, z - pq.z) - 2200) / 4500));
      let h = n2(x * .9, z * .9) * 9 + n2(x * 2.6, z * 2.1) * 3 + far * (220 + 260 * (n2(x * .25, z * .3) + .6)) ;
      const k = Math.min(1, Math.max(0, (Math.min(dT, dS - 90) - 18) / 120)); h *= k * k * (3 - 2 * k); h -= .4;
      p.setXYZ(i, x, h, z); const gv = Math.max(0, 1 - (dT - 10) / 40); cc.copy(cGr).lerp(cGr2, .5 + .5 * n2(x * 5, z * 5)).lerp(cGv, gv * .8); if (far > .2) cc.lerp(new THREE.Color(0x4a5048), far * .6); col.set([cc.r, cc.g, cc.b], i * 3); }
    geo.setAttribute('color', new THREE.BufferAttribute(col, 3)); geo.computeVertexNormals();
    const gm = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .95, map: SB.DETAIL })); gm.receiveShadow = true; S.add(gm);
    const ground = (x, z) => { let dT = 1e9; for (const q of rp) { const d = (x - q.x) ** 2 + (z - q.z) ** 2; if (d < dT) dT = d; } return Math.sqrt(dT); };
    // tracks: the unused line rusted, sleepers weathered, weeds through the ballast; the busy line far off to the left
    track(w, R, 900, { rust: true, weeds: 2200 }); track(w, L, 700);
    // dry grass tufts and scrub
    seed(44); const tg = (() => { const pos = []; for (let b = 0; b < 7; b++) { const c = new THREE.ConeGeometry(.16, 1.8 + (b % 3) * .5, 3); c.translate(0, .9, 0); c.rotateZ((b - 3) * .16); c.rotateY(b * .9); c.translate(Math.cos(b) * .3, 0, Math.sin(b) * .3); const q = c.toNonIndexed().attributes.position; for (let i = 0; i < q.count; i++) pos.push(q.getX(i), q.getY(i), q.getZ(i)); }
      const g2 = new THREE.BufferGeometry(); g2.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g2.computeVertexNormals(); return g2; })();
    const tim = new THREE.InstancedMesh(tg, std(0xffffff, .95, 0, { side: THREE.DoubleSide }), 14000), m4 = new THREE.Matrix4(), qq = new THREE.Quaternion(); let n = 0;
    for (let i = 0; i < 30000 && n < 14000; i++) { const a = rnd() * 6.283, r = 20 + Math.pow(rnd(), .8) * 900, x = pq.x + Math.cos(a) * r, z = pq.z + Math.sin(a) * r; const dT = ground(x, z); if (dT < 16 || Math.hypot(x - st.x, z - st.z) < 70) continue;
      const s = .8 + rnd() * 1.0; m4.compose(V(x, 0, z), qq.setFromAxisAngle(V(rnd() - .5, 0, rnd() - .5).normalize(), (rnd() - .5) * .5), V(s, s * (.6 + rnd()), s)); tim.setMatrixAt(n, m4); tim.setColorAt(n, new THREE.Color().setHSL(.1 + rnd() * .05, .22 + rnd() * .18, .26 + rnd() * .14)); n++; }
    tim.count = n; tim.castShadow = true; S.add(tim);
    const bg2 = new THREE.IcosahedronGeometry(5, 1); bg2.scale(1, .55, 1); const bim = new THREE.InstancedMesh(bg2, std(0xffffff, .95, 0, { flatShading: false }), 420); n = 0;
    for (let i = 0; i < 3000 && n < 420; i++) { const a = rnd() * 6.283, r = 60 + rnd() * 1800, x = pq.x + Math.cos(a) * r, z = pq.z + Math.sin(a) * r; if (ground(x, z) < 26 || Math.hypot(x - st.x, z - st.z) < 80) continue;
      const s = .6 + rnd() * 1.4; m4.compose(V(x, 2, z), qq.identity(), V(s, s, s)); bim.setMatrixAt(n, m4); bim.setColorAt(n, new THREE.Color().setHSL(.18 + rnd() * .06, .22, .11 + rnd() * .05)); n++; } bim.count = n; bim.castShadow = true; S.add(bim);
    // platform: weathered concrete, a stone edge, weeds in the cracks
    const P0 = pq.clone().addScaledVector(pn, 24);
    const pf = box(S, 24, 6, 320, P0.x, 3, P0.z, std(0x8a8680, .92, 0, { map: CONC })); pf.rotation.y = ang;
    const ed = box(S, 2.2, 6.5, 320, pq.x + pn.x * 12.5, 3.2, pq.z + pn.z * 12.5, std(0xb8b0a0, .85, 0)); ed.rotation.y = ang;
    // the station house: brick, tiled gable roof, chimney, boarded windows, a closed ticket office, a canopy over the platform
    const H0 = pq.clone().addScaledVector(pn, 52).addScaledVector(pt, 20); const hs = new THREE.Group(); hs.position.copy(H0); hs.position.y = 6; hs.rotation.y = ang; S.add(hs);
    BRICK.repeat.set(3, 2); const brick = std(0xffffff, .9, 0, { map: BRICK }); box(hs, 30, 20, 70, 0, 10, 0, brick);
    const sh = new THREE.Shape(); sh.moveTo(-18, 0); sh.lineTo(0, 13); sh.lineTo(18, 0); sh.lineTo(-18, 0); const rg = new THREE.ExtrudeGeometry(sh, { depth: 76, bevelEnabled: false }); rg.translate(0, 0, -38);
    TILES.repeat.set(.12, .1); const roof = new THREE.Mesh(rg, std(0xffffff, .8, .1, { map: TILES })); roof.position.y = 20; roof.castShadow = roof.receiveShadow = true; hs.add(roof);
    box(hs, 30, .6, 4, 0, 20, 36, brick); box(hs, 5, 12, 5, 8, 30, -22, brick); box(hs, 5.6, 1, 5.6, 8, 36.2, -22, std(0x3a3836, .8, 0));
    const plank = std(0xffffff, .9, 0, { map: PLANKS }); for (const dz of [-24, 22]) { box(hs, .4, 7, 6, -15.2, 11, dz, plank); box(hs, .6, .6, 7, -15.3, 7.2, dz, std(0x8a8478, .8, 0)); }
    box(hs, .4, 11, 6, -15.2, 5.6, 8, plank);   // boarded door
    const tk = T(256, 128, (c, W, H) => { c.fillStyle = '#2a3a52'; c.fillRect(0, 0, W, 40); c.fillStyle = '#d8d0c0'; c.font = 'bold 30px DejaVu Serif'; c.textAlign = 'center'; c.fillText('TICKETS', W / 2, 30);
      c.fillStyle = '#4a4440'; c.fillRect(20, 46, W - 40, H - 52); for (let y = 50; y < H - 6; y += 7) { c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(20, y, W - 40, 2); } c.fillStyle = 'rgba(120,40,30,.6)'; c.fillRect(W / 2 - 50, 70, 100, 30); c.fillStyle = '#e8dcc8'; c.font = 'bold 18px DejaVu Sans'; c.fillText('CLOSED', W / 2, 92); });
    box(hs, .4, 8, 12, -15.25, 10, -8, std(0xffffff, .8, .1, { map: tk }));   // ticket window, shutter down
    box(hs, 16, .8, 70, -23, 17, 0, std(0x30302e, .7, .3)); for (const dz of [-30, -10, 10, 30]) cyl(hs, .5, .5, 11, -30, 11.5, dz, std(0x2a2a2a, .6, .5), 8);   // canopy
    box(hs, .3, 3.5, .3, -15.4, 12, -17, std(0x1a1a1a, .6, .4)); box(hs, .5, 2.5, 2.5, -16, 13.5, -17, new THREE.MeshStandardMaterial({ color: 0x202020, emissive: 0xffc070, emissiveIntensity: .8 }));
    // platform furniture: the one working lamp, two dead ones, an empty bench, a blank nameboard
    const lampRef = {}; const lampAt = (s2, on) => { const q = pq.clone().addScaledVector(pn, 19).addScaledVector(pt, s2); cyl(S, .5, .7, 22, q.x, 17, q.z, std(0x1a1a1c, .6, .4), 8); const hd = box(S, 2.4, 3, 2.4, q.x, 29, q.z, new THREE.MeshStandardMaterial({ color: 0x202020, emissive: on ? 0xffc070 : 0, emissiveIntensity: 2 }));
      if (on) { lampRef.g = glow(S, V(q.x, 29, q.z), 0xffc070, 26, .9); lampRef.s = spot(S, V(q.x, 30, q.z), V(q.x, 0, q.z), 0xffc070, 1.4e4, 80, .9, .7, true); lampRef.m = hd.material; } };
    lampAt(-70, false); lampAt(-10, true); lampAt(60, false);
    const bq = pq.clone().addScaledVector(pn, 27).addScaledVector(pt, 8); const bn = new THREE.Group(); bn.position.set(bq.x, 6, bq.z); bn.rotation.y = ang; S.add(bn);
    const wd = std(0x5a4a38, .9, 0), ir = std(0x1a1a1c, .6, .5); for (const dz of [-5, 5]) { box(bn, 3.2, 2.6, .4, 0, 1.3, dz, ir); box(bn, .4, 5, .4, 1.6, 3.2, dz, ir); }
    for (let k = 0; k < 3; k++) box(bn, 1, .3, 12, -1 + k * 1.05, 2.7, 0, wd); for (let k = 0; k < 2; k++) box(bn, .3, 1, 12, 1.7, 3.8 + k * 1.3, 0, wd);
    const nb = pq.clone().addScaledVector(pn, 21).addScaledVector(pt, -95); const ng = new THREE.Group(); ng.position.set(nb.x, 6, nb.z); ng.rotation.y = ang + Math.PI / 2; S.add(ng); box(ng, 18, 4.4, .6, 0, 13, 0, std(0x34445e, .8, .1)); box(ng, 16.4, 3.0, .7, 0, 13, 0, std(0x7a766e, .9, 0)); for (const s2 of [-1, 1]) cyl(ng, .4, .4, 15, s2 * 10, 7.5, 0, ir, 6);
    // the train: standing cold at the platform; spoked driving wheels, rods, boiler fittings; empty carriages
    const tq = R.getPointAt(.468), tt = R.getTangentAt(.468); const tr = steamTrain(S, tq.x, 0, tq.z, Math.atan2(-tt.z, tt.x) + Math.PI, { n: 2, cold: true, col: 0x2e3a36, coach: 0x4a3a34, cream: 0x9a9284 });
    const spk = new THREE.MeshStandardMaterial({ map: SPOKES, transparent: true, roughness: .6, metalness: .3 });
    for (const s2 of [-1, 1]) { for (const wx of [-4, 4, 12]) { const d = new THREE.Mesh(new THREE.CircleGeometry(3.6, 28), spk); d.position.set(wx, 3.6, s2 * 4.47); if (s2 < 0) d.rotation.y = Math.PI; tr.add(d); cyl(tr, .45, .45, .8, wx + 1.6, 3.6 - 1.2, s2 * 4.9, std(0xb8c0c8, .2, .9), 10).rotation.x = Math.PI / 2; }
      box(tr, 17, .8, .45, 5.6, 2.4, s2 * 5.1, std(0xc8ccd2, .2, .95)); box(tr, 14, .6, .4, 15, 3.4, s2 * 5.0, std(0xa8b0b8, .25, .9)).rotation.z = .08;   // coupling and connecting rods
      box(tr, 22, .3, .3, 9, 14.5, s2 * 4.9, std(0xc8a050, .25, .9)); }   // handrails
    cyl(tr, 1.6, 2.0, 2.6, 4, 16.4, 0, std(0x2e3a36, .35, .55), 16); cyl(tr, .35, .35, 2.4, -1, 17.6, 0, std(0xc8a050, .25, .9), 8); box(tr, 1.2, 1.6, 1.6, 27.6, 14.6, 0, std(0x1a1a1a, .5, .5));
    tr.traverse(o => { if (o.material && o.material.color && o.material.color.getHex() === 0x141820) { o.material = o.material.clone(); o.material.emissive.set(0x7a8aa0); o.material.emissiveIntensity = .22; } });
    const steam = []; seed(52); for (let i = 0; i < 7; i++) { const s3 = new THREE.Sprite(new THREE.SpriteMaterial({ map: CLOUD, color: 0xc8ccd4, transparent: true, opacity: .16 - i * .018, depthWrite: false })); s3.position.set(23 - i * 3, 23 + i * 3, (rnd() - .5) * 6); s3.scale.set(10 + i * 5, 8 + i * 4, 1); tr.add(s3); steam.push(s3); }
    // telegraph line along the unused branch; one pole leaning
    telegraph(w, R, 1, 12, .3, .75);
    // cold air: low mist in the hollows, a pale sky glow behind the hills
    mist(w, 8, pq.x + 600, pq.z - 1600, 1300, .12, 16, 0xb0b8c4);
    const fill = new THREE.DirectionalLight(0x9ab0d0, .9); fill.position.set(pq.x - 400, 300, pq.z + 600); S.add(fill);
    S.fog.density = .00009; w.R.toneMappingExposure = 1.55; aimShadow(w, pq, 260, V(-.35, .45, -.8)); w.moon.intensity = 2.2;
    label(w, tq.clone().add(V(0, 40, 0)), 'too few passengers<small>a financial disaster</small>', 'plabel', 'border-color:#d0503a;font-size:28px;margin-left:40px');
    w.refs = { R, L, pq, pt, pn, lampRef, tr, tq, tim, bim, steam };
    w.clear = 0;
    const cp = pq.clone().addScaledVector(pt, -45).addScaledVector(pn, -40);
    spot(S, cp.clone().add(V(0, 26, 0)).addScaledVector(pt, 40), V(tq.x, 4, tq.z), 0xc0d0ea, 2.2e4, 220, .32, .6, false); const lk = pq.clone().addScaledVector(pt, 52).addScaledVector(pn, 18);
    return cam(w, V(cp.x, 13, cp.z), V(lk.x, 13, lk.z), 40); };
  SH.B2.preset = 'duskCold';
  window.SB2 = { SPOKES, track, steamTrain2: steamTrain, truck2, chipPallet, forklift, roadDetail, campusLights, box, cyl, spot, ptl, beam, emis, T, crateMat, NOTE, STRAP, steamTrain };
})();
