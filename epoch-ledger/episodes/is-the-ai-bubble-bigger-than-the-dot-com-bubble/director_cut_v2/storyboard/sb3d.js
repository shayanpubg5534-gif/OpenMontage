// Director's cut V2 storyboard engine: the plate studio's models (production/studio3d.js) placed in live perspective
// worlds (the valley at night, the same valley at dawn, a dusk railway), lit, fogged and framed by a camera per shot.
// One page renders one still: sb.html#<shot>. Labels are HTML, projected from world anchors. Storyboard only: the
// animation will reuse this world, so the stills show what the camera can actually do.
(() => {
  const { MODELS, M } = ST3;
  let sd = 1; const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647); const seed = s => { sd = s; };
  const V = (x, y, z) => new THREE.Vector3(x, y, z);
  const canv = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };
  const tex = (c, srgb = true) => { const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const std = (c, r = .8, m = 0, x = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...x });
  const GLOW = tex(canv(128, 128, (g, w) => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.18, 'rgba(255,255,255,.55)'); r.addColorStop(.5, 'rgba(255,255,255,.12)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, w, w); }));
  const CLOUD = tex(canv(256, 256, (g, w) => { for (let i = 0; i < 70; i++) { const x = 40 + rnd() * 176, y = 70 + rnd() * 110, r = 18 + rnd() * 46, gr = g.createRadialGradient(x, y, 0, x, y, r);
    gr.addColorStop(0, 'rgba(255,255,255,.22)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, w); } }));
  const DETAIL = (() => { seed(77); const t = tex(canv(512, 512, (g, w) => { g.fillStyle = '#d8d8d8'; g.fillRect(0, 0, w, w); for (let i = 0; i < 9000; i++) { const v = 150 + rnd() * 105 | 0; g.fillStyle = `rgba(${v},${v},${v},.35)`; g.fillRect(rnd() * w, rnd() * w, 1 + rnd() * 5, 1 + rnd() * 3); }
    for (let i = 0; i < 60; i++) { g.strokeStyle = `rgba(90,90,90,${.1 + rnd() * .15})`; g.lineWidth = 1 + rnd() * 2; g.beginPath(); let x = rnd() * w, y = rnd() * w; g.moveTo(x, y); for (let k = 0; k < 8; k++) { x += (rnd() - .5) * 60; y += (rnd() - .5) * 60; g.lineTo(x, y); } g.stroke(); } })); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(70, 70); return t; })();
  const glow = (par, p, col, s, op = 1) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: GLOW, color: col, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false, fog: false }));
    m.position.copy(p); m.scale.set(s, s, 1); par.add(m); return m; };
  const place = (par, name, o, x, y, z, rot = 0, s = 1) => { const g = new THREE.Group(); const info = MODELS[name](g, o || {}) || {}; g.position.set(x, y, z); g.rotation.y = rot; g.scale.setScalar(s); par.add(g); g.userData.info = info; return g; };

  // ── presets: night (Act 2), dawn (finale), dusk (railway) ───────────────────────────────────────────────────────
  const PRE = {
    night: { sky: [[0, '#02040a'], [.55, '#0a1226'], [.82, '#1a2846'], [1, '#2a3550']], fog: 0x0e1626, fogD: .00022, hemi: [0x5a6e9e, 0x0a0c12, .55], moon: [0xa8bcff, 1.1], exp: 1.0, ground: [0x141a22, 0x1c2430] },
    dawn: { sky: [[0, '#1c2a52'], [.45, '#5a5a86'], [.7, '#d88a7a'], [.86, '#f4b27a'], [1, '#ffd9a0']], fog: 0xc09a8c, fogD: .00026, hemi: [0xffd2b0, 0x2a2430, .9], moon: [0xffc890, 2.6], exp: 1.05, ground: [0x2a2a2a, 0x3a3428] },
    dusk: { sky: [[0, '#0a1230'], [.45, '#2a2c5e'], [.72, '#8a5a7a'], [.88, '#e0866a'], [1, '#ffc890']], skyMap: [.13, .3], fog: 0x6a4a5a, fogD: .00009, hemi: [0xb09ac0, 0x201820, 1.0], moon: [0xffb88a, 2.2], exp: 1.05, ground: [0x2a2228, 0x3a3034], field: 0x2e2a24 },
  };

  function makeWorld(preset, W, H) {
    const P = PRE[preset];
    const cv = document.getElementById('c');
    const R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, preserveDrawingBuffer: true });
    R.setPixelRatio(window.devicePixelRatio || 1); R.setSize(W, H, false); cv.style.width = W + 'px'; cv.style.height = H + 'px';
    R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = P.exp;
    R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
    const S = new THREE.Scene(); S.fog = new THREE.FogExp2(P.fog, P.fogD);
    const pm = new THREE.PMREMGenerator(R), es = new THREE.Scene();
    es.add(new THREE.Mesh(new THREE.BoxGeometry(100, 100, 100), new THREE.MeshBasicMaterial({ color: preset === 'night' ? 0x0b1222 : 0x4a3a40, side: THREE.BackSide })));
    [[0xcfe0ff, 0, 40, 0, 60, 10], [0x7aa0e0, -40, 10, -30, 30, 20], [0xffe2b8, 30, 20, 40, 20, 14]].forEach(([c, x, y, z, ww, hh]) => {
      const m = new THREE.Mesh(new THREE.PlaneGeometry(ww, hh), new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m); });
    S.environment = pm.fromScene(es, .04).texture;
    // sky dome
    const skyT = tex(canv(8, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); P.sky.forEach(([o, c]) => gr.addColorStop(o, c)); g.fillStyle = gr; g.fillRect(0, 0, w, h); }));
    const dome = new THREE.Mesh(new THREE.SphereGeometry(40000, 32, 24, 0, Math.PI * 2, 0, Math.PI / 2 + .25), new THREE.MeshBasicMaterial({ map: skyT, side: THREE.BackSide, fog: false, depthWrite: false }));
    const [s0, s1] = P.skyMap || [.4, .6]; dome.geometry.attributes.uv.array.forEach((v, i, a) => { if (i % 2) a[i] = Math.min(1, Math.max(0, (a[i] - s0) / s1)); }); S.add(dome);
    if (preset === 'night') { seed(3); const n = 900, pos = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const th = rnd() * Math.PI * 2, ph = .08 + rnd() * 1.3, r = 38000;
      pos.set([r * Math.cos(th) * Math.cos(ph), r * Math.sin(ph), r * Math.sin(th) * Math.cos(ph)], i * 3); }
      const gs = new THREE.BufferGeometry(); gs.setAttribute('position', new THREE.BufferAttribute(pos, 3));
      S.add(new THREE.Points(gs, new THREE.PointsMaterial({ color: 0xcfd8ff, size: 2.2, sizeAttenuation: false, fog: false, transparent: true, opacity: .8 }))); }
    if (preset === 'night') { const mn = new THREE.Sprite(new THREE.SpriteMaterial({ map: GLOW, color: 0xe8eeff, fog: false, depthWrite: false, blending: THREE.AdditiveBlending })); mn.position.set(-9000, 7000, -30000); mn.scale.set(2600, 2600, 1); S.add(mn);
      const md = new THREE.Mesh(new THREE.CircleGeometry(520, 48), new THREE.MeshBasicMaterial({ color: 0xf4f2ea, fog: false })); md.position.copy(mn.position); md.lookAt(0, 0, 0); S.add(md);
      const rim = new THREE.DirectionalLight(0x8aa4e0, .9); rim.position.set(-9000, 7000, -30000); S.add(rim); }
    S.add(new THREE.HemisphereLight(P.hemi[0], P.hemi[1], P.hemi[2]));
    const moon = new THREE.DirectionalLight(P.moon[0], P.moon[1]); moon.castShadow = true; moon.shadow.mapSize.set(4096, 4096); moon.shadow.bias = -.0003; moon.shadow.normalBias = .6; S.add(moon, moon.target);
    return { R, S, P, moon, W, H, preset, labels: [], bg: [] };
  }
  // keyed shadow frustum around the camera's subject
  function aimShadow(w, target, span, dir) { const d = (dir || V(-.5, .9, .35)).normalize(); w.moon.position.copy(target).addScaledVector(d, span * 3); w.moon.target.position.copy(target);
    const c = w.moon.shadow.camera; c.left = c.bottom = -span; c.right = c.top = span; c.near = 1; c.far = span * 8; c.updateProjectionMatrix(); }

  // ── terrain: a valley rising upstream (−z), ridges either side, pads flattened under the sites ─────────────────
  const n2 = (x, z) => Math.sin(x * .0021 + z * .0013) * .6 + Math.sin(x * .0057 - z * .0041) * .3 + Math.sin(x * .013 + z * .011) * .1;
  const axisX = z => 160 * Math.sin(z / 900);
  function valleyH(x, z, pads) {
    const floor = Math.max(0, -z) * .017, d = Math.abs(x - axisX(z));
    const rk = Math.min(1, Math.max(0, (d - 520) / 1500)); let h = floor + Math.pow(rk, 1.6) * 1100 + n2(x, z) * (14 + Math.min(1, d / 900) * 120) + rk * (Math.abs(n2(x * 3.1, z * 2.7)) * 160 + n2(x * 7, z * 6) * 40);
    for (const p of pads) { const k = Math.max(0, 1 - Math.max(0, Math.hypot(x - p[0], z - p[2]) - p[3]) / 260); h = h * (1 - k * k * (3 - 2 * k)) + p[1] * k * k * (3 - 2 * k); }
    return h;
  }
  function terrain(w, pads, o = {}) {
    const size = o.size || 16000, seg = o.seg || 320;
    const geo = new THREE.PlaneGeometry(size, size, seg, seg); geo.rotateX(-Math.PI / 2);
    const p = geo.attributes.position, col = new Float32Array(p.count * 3), c0 = new THREE.Color(w.P.ground[0]), c1 = new THREE.Color(w.P.ground[1]), cc = new THREE.Color();
    for (let i = 0; i < p.count; i++) { const x = p.getX(i) + (o.cx || 0), z = p.getZ(i) + (o.cz || -1400); let h = valleyH(x, z, pads);
      if (o.mesa) { h = Math.min(h, 160 + h * .25); const r = Math.hypot((x - o.mesa[0]) / o.mesa[2], (z - o.mesa[1]) / o.mesa[3]) + n2(x * 3, z * 3) * .015; if (r > 1) h -= Math.min(1, (r - 1) * 40) * 900 + (r - 1) * 400; }
      p.setXYZ(i, x, h, z); const cliff = o.mesa && h < -40; const dd = Math.abs(x - axisX(z)), fld = dd < 700 ? (((Math.floor(x / 140) * 7 + Math.floor(z / 190) * 13) % 5) / 5) : .5; cc.copy(c0).lerp(c1, .5 + .5 * n2(x * 4, z * 4)); cc.lerp(new THREE.Color(w.P.field || 0x1e2a24), dd < 700 ? .35 * fld : 0); if (h > 500) cc.lerp(new THREE.Color(w.P.rock || 0x2a3040), Math.min(1, (h - 500) / 500) * .6); if (cliff) cc.setHSL(.07, .18, .16 + .05 * Math.sin(h * .05)); col.set([cc.r, cc.g, cc.b], i * 3); }
    geo.setAttribute('color', new THREE.BufferAttribute(col, 3)); geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .95, metalness: 0, map: DETAIL })); m.receiveShadow = true; w.S.add(m); return m;
  }
  function conifer() { const parts = [[new THREE.CylinderGeometry(1.1, 1.6, 9, 6), 4.5], [new THREE.ConeGeometry(10, 18, 9), 15], [new THREE.ConeGeometry(8, 15, 9), 24], [new THREE.ConeGeometry(5.5, 13, 9), 32], [new THREE.ConeGeometry(3, 9, 8), 39]];
    const pos = [], col = []; const trunk = new THREE.Color(0x2a1e16), leaf = new THREE.Color(0xffffff);
    parts.forEach(([g, y], k) => { g.translate(0, y, 0); const q = g.toNonIndexed().attributes.position; for (let i = 0; i < q.count; i++) { pos.push(q.getX(i) * (1 + (k ? Math.sin(i * 1.7) * .08 : 0)), q.getY(i), q.getZ(i) * (1 + (k ? Math.cos(i * 2.3) * .08 : 0))); const c = k ? leaf.clone().multiplyScalar(.82 + .18 * (q.getY(i) - y + 9) / 18) : trunk; col.push(c.r, c.g, c.b); } });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.computeVertexNormals(); return g; }
  function forest(w, pads, n, avoid) { seed(41); const geo = conifer(); const mat = std(0xffffff, .88, 0, { vertexColors: true });
    const im = new THREE.InstancedMesh(geo, mat, n); const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3(); let k = 0;
    for (let i = 0; i < n * 3 && k < n; i++) { const z = 900 - rnd() * 4400, x = axisX(z) + (rnd() - .5) * 2600; if (avoid(x, z)) continue; const h = valleyH(x, z, pads); if (h > 900) continue;
      const s = .7 + rnd() * .9; sc.set(s, s * (.8 + rnd() * .5), s); q.setFromAxisAngle(V(0, 1, 0), rnd() * 6.28); m4.compose(V(x, h - 1, z), q, sc); im.setColorAt(k, new THREE.Color(w.P.tree || 0x13211c).offsetHSL((rnd() - .5) * .05, (rnd() - .5) * .1, (rnd() - .5) * .05)); im.setMatrixAt(k++, m4); }
    im.count = k; im.userData.trees = true; im.castShadow = true; im.receiveShadow = true; w.S.add(im); }
  // a road (dark ribbon, dashed centre line) along a curve laid on the terrain
  function road(w, curve, pads, width = 22, n = 600) {
    const pts = curve.getSpacedPoints(n), pos = [], uv = [], idx = [];
    pts.forEach((q, i) => { const t = curve.getTangentAt(i / n), nx = -t.z, nz = t.x, l = Math.hypot(nx, nz) || 1;
      for (const s of [-1, 1]) { const x = q.x + s * nx / l * width / 2, z = q.z + s * nz / l * width / 2; pos.push(x, valleyH(x, z, pads) + .8, z); uv.push(s < 0 ? 0 : 1, i * 2); }
      if (i) { const a = (i - 1) * 2; idx.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
    const t = tex(canv(64, 64, (c, W, H) => { c.fillStyle = '#20242a'; c.fillRect(0, 0, W, H); c.fillStyle = '#d8c070'; c.fillRect(30, 0, 4, 34); c.fillStyle = '#9aa0a8'; c.fillRect(2, 0, 2, H); c.fillRect(W - 4, 0, 2, H); }));
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    const m = new THREE.Mesh(g, std(0xffffff, .55, .1, { map: t, emissive: 0x2a2418, emissiveMap: t, emissiveIntensity: .35 })); m.receiveShadow = true; w.S.add(m);
    return pts;
  }
  // a glowing conduit along a curve (money, fibre, funding) with pulses
  function conduit(w, curve, col, r, pulses, o = {}) {
    const mat = new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: o.op ?? .9, fog: o.fog ?? true });
    const m = new THREE.Mesh(new THREE.TubeGeometry(curve, 400, r, 8, !!o.closed), mat); w.S.add(m);
    for (let i = 0; i < pulses; i++) { const u = (i + (o.phase || 0)) / pulses; glow(w.S, curve.getPointAt(u % 1), col, r * (o.gs || 14) * (.6 + .5 * Math.sin(i * 1.7)), o.gop ?? .8); }
    return m;
  }
  function lamps(w, pts, pads, step, col = 0xffb060) { for (let i = 0; i < pts.length; i += step) { const q = pts[i]; const h = valleyH(q.x + 16, q.z, pads);
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(.5, .6, 16, 6), M.dark); pole.position.set(q.x + 16, h + 8, q.z); w.S.add(pole); glow(w.S, V(q.x + 16, h + 16.5, q.z), col, 26, .9); } }
  function truck(par, x, y, z, rot, col = 0xc89a3a, s = 1) { const g = new THREE.Group(); const b = std(col, .5, .3), d = std(0x1a1d22, .6, .2);
    const bx = (w, h, dd, px, py, pz, m) => { const k = new THREE.Mesh(new THREE.BoxGeometry(w, h, dd), m); k.position.set(px, py, pz); k.castShadow = k.receiveShadow = true; g.add(k); };
    bx(30, 12, 11, -4, 9, 0, b); bx(10, 9, 10.6, 16, 7.5, 0, std(0xd8dce0, .4, .4)); bx(.4, 4, 8, 21.2, 9, 0, std(0x1a2432, .1, .6, { emissive: 0x334455, emissiveIntensity: .4 }));
    for (const wx of [-14, 2, 16]) for (const wz of [-5.6, 5.6]) { const wh = new THREE.Mesh(new THREE.CylinderGeometry(2.6, 2.6, 1.6, 14), d); wh.rotation.x = Math.PI / 2; wh.position.set(wx, 2.6, wz); g.add(wh); }
    glow(g, V(21.6, 5, 3.6), 0xfff0d0, 9, .9); glow(g, V(21.6, 5, -3.6), 0xfff0d0, 9, .9); glow(g, V(-19.2, 5, 0), 0xff4030, 6, .7);
    g.position.set(x, y, z); g.rotation.y = rot; g.scale.setScalar(s); par.add(g); return g; }
  function mist(w, y, x0, z0, size, op, n = 14, col = 0xaab8d8) { seed(11); for (let i = 0; i < n; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshBasicMaterial({ map: CLOUD, color: col, transparent: true, opacity: op, depthWrite: false }));
    m.rotation.x = -Math.PI / 2; m.rotation.z = rnd() * 6; m.position.set(x0 + (rnd() - .5) * size * 2.2, y + rnd() * 30, z0 + (rnd() - .5) * size * 2.2); w.S.add(m); } }
  function scatterLights(w, pads, cx, cz, rx, rz, n, cols, s = 7) { seed(cx + cz); for (let i = 0; i < n; i++) { const a = rnd() * 6.283, r = Math.sqrt(rnd()); const x = cx + Math.cos(a) * rx * r, z = cz + Math.sin(a) * rz * r;
    glow(w.S, V(x, valleyH(x, z, pads) + 3, z), cols[i % cols.length], s * (.6 + rnd()), .75); } }
  function label(w, p, html, cls = 'plabel', st = '') { w.labels.push({ p, html, cls, st }); }

  // ── the valley (Act 2): fab upstream, cloud company, developer, town at the mouth ───────────────────────────────
  const SITE = { town: [0, 0, 0, 330], dev: [-300, 14, -900, 330], cloud: [260, 26, -1700, 360], fab: [-140, 42, -2600, 360] }; const SS = 1.5;
  function valley(w, o = {}) {
    const pads = Object.values(SITE).concat(o.extraPads || []);
    terrain(w, pads, o);
    const g = {};
    g.town = place(w.S, 'town', { lit: o.townLit ?? .75 }, 0, 0, 0, 0, 1.3);
    seed(7); const hs = []; for (let gx = -6; gx <= 6; gx++) for (let gz = -2; gz <= 4; gz++) { const x = gx * 120 + (rnd() - .5) * 40, z = gz * 110 + 60 + (rnd() - .5) * 30; if (Math.abs(x) < 260 && Math.abs(z - 20) < 170) continue; if (Math.abs(x - 20) < 40) continue; if (rnd() < .78) hs.push([x, z]); }
    g.houses = hs.slice(0, o.houses ?? 90).map(([x, z], i) => place(w.S, i % 5 ? 'house' : 'office2000', { lit: .7, seed: i + 3 }, x, valleyH(x, z, pads), z, (rnd() - .5) * .3, i % 5 ? 1.05 : .62));
    forest(w, pads, o.trees ?? 2600, (x, z) => Object.values(SITE).some(s => Math.hypot(x - s[0], z - s[2]) < s[3] + 40) || Math.abs(x - axisX(z) - 20) < 90 || (z > -350 && Math.abs(x) < 820));
    g.dev = place(w.S, 'dev', {}, SITE.dev[0], SITE.dev[1], SITE.dev[2], .25, SS);
    g.cloud = place(w.S, 'cloud', {}, SITE.cloud[0], SITE.cloud[1], SITE.cloud[2], -.2, SS);
    g.fab = place(w.S, 'fab', {}, SITE.fab[0], SITE.fab[1], SITE.fab[2], .15, SS);
    // the road, downstream from the fab to the town
    const rc = new THREE.CatmullRomCurve3([V(-140, 0, -2440), V(-20, 0, -2200), V(140, 0, -1880), V(250, 0, -1560), V(120, 0, -1300), V(-180, 0, -1060), V(-240, 0, -760), V(-120, 0, -420), V(-20, 0, -140), V(0, 0, 120), V(40, 0, 600)]);
    g.road = road(w, rc, pads); lamps(w, g.road, pads, 14);
    g.roadCurve = rc;
    // site work lights (sodium) and a soft pool of light under each
    const pl = (x, y, z, c, i, dist) => { const L = new THREE.PointLight(c, i, dist, 2); L.position.set(x, y, z); w.S.add(L); return L; };
    for (const k of ['fab', 'cloud', 'dev']) { const [x, y, z] = SITE[k]; pl(x + 60, y + 120, z + 200, 0xffb466, 9e4, 900); glow(w.S, V(x, y + 40, z + 120), 0xffb466, 260, .16); }
    pl(0, 120, 120, 0xffc890, 1.4e5, 1100);
    // money: gold light running up the valley from the town to each stage
    if (o.money !== false) { const mc = new THREE.CatmullRomCurve3([V(30, 46, 60), V(-60, 46, -300), V(-200, 52, -620), V(-300, 70, -860), V(-120, 70, -1250), V(220, 74, -1600), V(250, 80, -1760), V(120, 90, -2180), V(-120, 96, -2520)]);
      g.money = conduit(w, mc, 0xffc24a, 2.4, o.moneyPulses ?? 46, { gs: 12, gop: 1 }); g.moneyCurve = mc; }
    if (o.trucks !== false) { [[.14, 1], [.33, 0], [.52, 1], [.71, 0], [.86, 1]].forEach(([u, d], i) => { const q = rc.getPointAt(u), t = rc.getTangentAt(u);
      truck(w.S, q.x, valleyH(q.x, q.z, pads) + .5, q.z, Math.atan2(-t.z, t.x) + (d ? Math.PI : 0), i % 2 ? 0x8a9ab0 : 0xc89a3a); }); }
    // pylons along the east ridge and farm lights on the slopes, for scale and depth
    for (let k = 0; k < 7; k++) { const z = 200 - k * 520, x = axisX(z) + 760; place(w.S, 'pylon', { h: 120 }, x, valleyH(x, z, pads), z, .1, 1.1); }
    scatterLights(w, pads, -900, -900, 300, 1400, 40, [0xffd9a0, 0xffe8c8]); scatterLights(w, pads, 1000, -1500, 300, 1500, 36, [0xffd9a0]);
    scatterLights(w, pads, 0, 150, 760, 300, o.townGlow ?? 220, [0xffd9a0, 0xffe2b0, 0xcfe6ff], 6);
    mist(w, 30, 0, -1200, 900, o.mistOp ?? .07, 18, w.preset === 'night' ? 0x8a9ac0 : 0xffd8c0);
    g.pads = pads;
    return g;
  }

  // ── shots ───────────────────────────────────────────────────────────────────────────────────────────────────────
  const SH = {};
  const cam = (w, pos, look, fov = 35) => { const c = new THREE.PerspectiveCamera(fov, w.W / w.H, 2, 80000); c.position.copy(pos); c.lookAt(look); w.cam = c; return c; };
  const at = (k, dy = 0, dz = 0, dx = 0) => V(SITE[k][0] + dx, SITE[k][1] + dy, SITE[k][2] + dz);

  // A1 · 448.3 "imagine a simplified AI economy": the survey map tilting into the world
  SH.A1 = w => { const g = valley(w, { money: false, trucks: false, mistOp: .03 });
    // survey grid and pegs: the map the world grows out of
    const grid = new THREE.GridHelper(4400, 44, 0x6a8ac0, 0x34486a); grid.position.set(0, 160, -1300); grid.material.transparent = true; grid.material.opacity = .22; grid.material.fog = false; w.S.add(grid);
    for (const k of ['town', 'dev', 'cloud', 'fab']) { const p = at(k, 0); const ring = new THREE.Mesh(new THREE.RingGeometry(230, 238, 64), new THREE.MeshBasicMaterial({ color: 0xe8d8a8, transparent: true, opacity: .55, side: THREE.DoubleSide, fog: false }));
      ring.rotation.x = -Math.PI / 2; ring.position.set(p.x, p.y + 6, p.z); w.S.add(ring); }
    label(w, at('fab', 150), 'chip maker<small>fictional</small>'); label(w, at('cloud', 110), 'cloud company<small>fictional</small>');
    label(w, at('dev', 230), 'AI developer<small>fictional</small>'); label(w, at('town', 140), 'businesses &amp; customers');
    aimShadow(w, V(0, 0, -1300), 2600, V(-.3, 1, .2)); w.S.fog.density = .00003; w.R.toneMappingExposure = 2.3; grid.material.opacity = .4; aimShadow(w, V(0, 0, -1300), 2600, V(-.9, .45, .2)); w.moon.intensity = 2.2;
    return cam(w, V(1500, 3300, 1300), V(-60, 0, -1500), 40); };

  // A2 · 455.1 "A semiconductor manufacturer produces advanced computing chips": low at the fab's loading bay
  SH.A2 = w => { const g = valley(w, { mistOp: .05, money: false }); const [fx, fy, fz] = SITE.fab;
    const crate = std(0x8a6a40, .8, 0), wrap = std(0xb8c4d0, .3, .2, { transparent: true, opacity: .85 });
    for (let k = 0; k < 6; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(14, 10, 14), k % 2 ? crate : wrap); b.position.set(fx - 40 + (k % 3) * 18, fy + 5 + Math.floor(k / 3) * 10, fz + 130); b.castShadow = b.receiveShadow = true; w.S.add(b); }
    const wet = new THREE.Mesh(new THREE.PlaneGeometry(420, 160), std(0x0e1116, .12, .6)); wet.rotation.x = -Math.PI / 2; wet.position.set(fx, fy + .3, fz + 150); wet.receiveShadow = true; w.S.add(wet);
    const L = new THREE.SpotLight(0xffd6a0, 4e5, 700, .7, .5, 2); L.position.set(fx - 30, fy + 70, fz + 110); L.target.position.set(fx - 20, fy, fz + 140); L.castShadow = true; w.S.add(L, L.target);
    glow(w.S, V(fx - 30, fy + 70, fz + 110), 0xffd6a0, 90, .9); 
    truck(w.S, fx + 50, fy, fz + 150, Math.PI * .9);
    label(w, V(fx - 30, fy + 40, fz + 128), 'chips, ready to ship', 'note', 'font-size:30px');
    aimShadow(w, V(fx, fy, fz + 120), 300);
    return cam(w, V(fx + 300, fy + 12, fz + 470), V(fx - 60, fy + 60, fz + 40), 36); };

  // A3 · 460.1 "A cloud computing company purchases those chips and installs them": tracking alongside the truck, long lens
  SH.A3 = w => { const g = valley(w, { trucks: false, mistOp: .05, money: false }); const u = .08, q = g.roadCurve.getPointAt(u), t = g.roadCurve.getTangentAt(u);
    const y = valleyH(q.x, q.z, g.pads); const tr = truck(w.S, q.x, y + .5, q.z, Math.atan2(-t.z, t.x), 0xc89a3a, 1.3);
    // chips on the flatbed: the same crates as the fab
    let side = V(-t.z, 0, t.x).normalize(); if (valleyH(q.x + side.x * 300, q.z + side.z * 300, g.pads) > valleyH(q.x - side.x * 300, q.z - side.z * 300, g.pads)) side.negate();
    label(w, V(q.x, y + 30, q.z), 'chips', 'note', 'font-size:30px');
    label(w, at('cloud', 110), 'cloud company<small>buys the chips, installs them in its halls</small>');
    aimShadow(w, q, 500);
    const fwd = t.clone().normalize(); w.clear = 0; return cam(w, V(q.x - fwd.x * 150 + side.x * 40, y + 85, q.z - fwd.z * 150 + side.z * 40), V(q.x + fwd.x * 330, y + 10, q.z + fwd.z * 330), 44); };

  // A4 · 474.8 "Finally, businesses and individual customers pay to use the resulting AI services": the town, the valley behind
  SH.A4 = w => { const g = valley(w, { townGlow: 320, mistOp: .08 });
    // first money rising from the homes
    seed(21); for (let i = 0; i < 40; i++) { const x = (rnd() - .5) * 900, z = 100 + (rnd() - .5) * 500; glow(w.S, V(x, valleyH(x, z, g.pads) + 20 + rnd() * 60, z), 0xffc24a, 10 + rnd() * 8, .85); }
    label(w, V(-430, 60, 330), 'businesses &amp; customers<small>pay to use AI services</small>');
    aimShadow(w, V(0, 0, -100), 900);
    return cam(w, V(180, 210, 980), V(-80, 60, -900), 42); };

  // A5 · 486.2 "only the final customers bring in new revenue from outside… funding, not sales": the one diagram angle
  SH.A5 = w => { const g = valley(w, { mistOp: .03 });
    // the industry's boundary: a surveyed dashed line around the chip maker, the cloud company and the developer
    const pts = []; for (let i = 0; i <= 120; i++) { const a = i / 120 * Math.PI * 2, x = -60 + Math.cos(a) * 760, z = -1760 + Math.sin(a) * 1180; pts.push(V(x, valleyH(x, z, g.pads) + 6, z)); }
    const bl = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineDashedMaterial({ color: 0xf2ead8, dashSize: 26, gapSize: 18, fog: false })); bl.computeLineDistances(); w.S.add(bl);
    // the gate: where customers' money crosses in
    const gate = at('town', 0, -580, -60); glow(w.S, V(gate.x, valleyH(gate.x, gate.z, g.pads) + 50, gate.z), 0xffc24a, 220, .5);
    // funding: a blue pipe over the west ridge into the developer and the cloud company
    const fc = new THREE.CatmullRomCurve3([V(-1900, 900, -1500), V(-1100, 520, -1250), V(-560, 200, -1050), V(-330, 90, -920)]);
    conduit(w, fc, 0x6ab4ff, 3, 12, { gs: 8, gop: .7 });
    const fc2 = new THREE.CatmullRomCurve3([V(-1100, 520, -1250), V(-300, 330, -1550), V(180, 120, -1690)]); conduit(w, fc2, 0x6ab4ff, 3, 8, { gs: 8, gop: .7 });
    label(w, V(gate.x, valleyH(gate.x, gate.z, g.pads) + 90, gate.z), 'new money, from outside<small>only customers\' payments are sales</small>', 'plabel', 'border-color:#ffc24a');
    label(w, V(-1100, 560, -1250), 'investors &amp; lenders<small>funding, not sales</small>', 'plabel', 'border-color:#6ab4ff');
    label(w, V(720, 40, -1500), 'the industry', 'note', 'font-size:28px;color:#f2ead8');
    label(w, at('fab', 150), 'chip maker', 'plabel', 'font-size:24px'); label(w, at('cloud', 110), 'cloud company', 'plabel', 'font-size:24px'); label(w, at('dev', 230), 'AI developer', 'plabel', 'font-size:24px');
    aimShadow(w, V(0, 0, -1300), 2600, V(-.9, .5, .2)); w.S.fog.density = .00005; w.R.toneMappingExposure = 1.8;
    return cam(w, V(1500, 2700, 1100), V(-120, 0, -1350), 40); };

  // A6 · 510.95 "AI developers attract more customers": low angle on the tower, a crane adding floors, gold arriving
  SH.A6 = w => { const g = valley(w, { townGlow: 300, mistOp: .05 }); const [x, y, z] = SITE.dev;
    place(w.S, 'crane', {}, x + 40, y + 150, z - 10, .25, 1);
    seed(5); for (let i = 0; i < 26; i++) glow(w.S, V(x - 120 + i * 9, y + 40 + Math.sin(i) * 8, z + 260 - i * 6), 0xffc24a, 12, .9);
    label(w, V(x - 30, y + 230, z + 10), 'AI developer<small>more customers</small>');
    aimShadow(w, V(x, y, z), 400);
    return cam(w, V(x + 260, y + 12, z + 380), V(x - 10, y + 120, z), 44); };

  // A7 · 524.8 "a chip manufacturer investing one billion dollars in an AI developer, in exchange for shares": the marked billion
  SH.A7 = w => { const g = valley(w, { mistOp: .04, trucks: false }); const [fx, fy, fz] = SITE.fab; const bx = fx + 20, bz = fz + 160;
    const fg = new THREE.Group(); w.S.add(fg);
    const pal = new THREE.Mesh(new THREE.BoxGeometry(34, 3, 22), std(0x8a6a40, .8, 0)); pal.position.set(bx + 2, fy + 20.5, bz); pal.castShadow = pal.receiveShadow = true; fg.add(pal); const plinth = new THREE.Mesh(new THREE.BoxGeometry(60, 19, 40), std(0x3a3e46, .7, .2)); plinth.position.set(bx + 2, fy + 9.5, bz); plinth.castShadow = plinth.receiveShadow = true; fg.add(plinth);
    // the bundle: banded bricks, the gold stripe that marks the chip maker's own money
    const note = std(0xd8ccb0, .7, 0), band = std(0xffc24a, .35, .5, { emissive: 0x8a5a10, emissiveIntensity: .6 });
    for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) for (let k = 0; k < 2; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(9, 4, 5), note); b.position.set(bx - 6 + i * 9.4, fy + 24 + k * 4.2, bz - 3 + j * 5.4); b.castShadow = true; fg.add(b); }
    for (const dx of [-8, 10]) { const s = new THREE.Mesh(new THREE.BoxGeometry(2.2, 9, 11.4), band); s.position.set(bx + dx, fy + 26, bz); fg.add(s); }
    const L = new THREE.SpotLight(0xffe2b0, 3e5, 400, .5, .6, 2); L.position.set(bx - 60, fy + 90, bz + 60); L.target.position.set(bx, fy + 24, bz); L.castShadow = true; w.S.add(L, L.target);
    w.fg = fg;   // sharp layer; the world behind renders softened (rack focus)
    label(w, V(bx, fy + 40, bz), '$1 billion<small>investment, not a sale</small>', 'plabel', 'border-color:#ffc24a');
    w.cards = `<div class="ledger" style="left:1250px;top:150px;width:560px"><div class="lh">CHIP MAKER · BOOKS</div><div class="lr"><span>investment in shares<i>an asset, not revenue</i></span><b>$1B</b></div><div class="lr"><span>revenue from chip sales</span><b>$0</b></div></div>
      <div class="ledger" style="left:1250px;top:470px;width:560px"><div class="lh">AI DEVELOPER · BOOKS</div><div class="lr"><span>cash from investor<i>in exchange for shares</i></span><b>$1B</b></div></div>`;
    aimShadow(w, V(bx, fy, bz), 200);
    return cam(w, V(bx + 52, fy + 30, bz + 70), V(bx - 2, fy + 26, bz - 2), 30); };

  // A8 · 540.7 "The computing provider then purchases more chips from the original manufacturer": the loop, from above
  SH.A8 = w => { const g = valley(w, { money: false, townGlow: 120, mistOp: .05 });
    const loop = new THREE.CatmullRomCurve3([at('fab', 120, 120), at('dev', 220, 40, 60), at('cloud', 120, 60), at('fab', 120, 120)].map((p, i) => p), true, 'catmullrom', .6);
    conduit(w, loop, 0xffc24a, 4, 26, { closed: true, gs: 9, gop: .95 });
    const tk = loop.getPointAt(.36); glow(w.S, tk, 0xfff0c0, 120, 1); label(w, tk.clone().add(V(0, 30, 0)), 'the marked billion<small>part comes back as chip sales</small>', 'plabel', 'border-color:#ffc24a');
    const thin = new THREE.CatmullRomCurve3([V(30, 46, 60), V(-120, 60, -400), at('dev', 60, 120)]); conduit(w, thin, 0xffc24a, .8, 5, { gs: 10, gop: .5, op: .5 });
    label(w, at('town', 90), 'paying customers', 'plabel', 'font-size:24px;opacity:.85');
    label(w, at('fab', 160), 'chip maker', 'plabel', 'font-size:24px'); label(w, at('cloud', 130), 'cloud company', 'plabel', 'font-size:24px'); label(w, at('dev', 250), 'AI developer', 'plabel', 'font-size:24px');
    aimShadow(w, V(-60, 0, -1700), 1400, V(-.9, .5, .2)); w.R.toneMappingExposure = 1.5;
    return cam(w, V(-1500, 1500, -300), V(-20, 40, -1800), 40); };

  // A9 · 570.6 "if the developer struggles, the chip maker can lose twice": the tower goes dark; the fab, far upstream, marked
  SH.A9 = w => { const g = valley(w, { money: false, townGlow: 140, mistOp: .06 });
    g.dev.traverse(o => { if (o.material) (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => { if (m.emissiveIntensity !== undefined) m.emissiveIntensity *= .05; }); });
    const [x, y, z] = SITE.dev;
    label(w, V(x - 10, y + 210, z + 20), 'AI developer<small>struggles</small>', 'plabel', 'border-color:#d0503a');
    label(w, at('fab', 150), 'chip maker<small>loses twice</small>', 'plabel', 'border-color:#d0503a');
    w.cards = `<div style="position:absolute;left:0;top:0" id="marks"></div>`;
    w.after = (P) => { const p = P(at('fab', 150)); return `<div style="position:absolute;left:${p.x - 150}px;top:${p.y + 20}px;display:flex;flex-direction:column;gap:10px">
      <div class="note" style="position:relative;color:#ff8a70;font-size:28px">✗ on its investment</div><div class="note" style="position:relative;color:#ff8a70;font-size:28px">✗ on the orders it expected</div></div>`; };
    aimShadow(w, V(x, y, z), 500);
    return cam(w, V(x + 380, y + 10, z + 470), V(x + 40, y + 140, z - 700), 46); };

  // A10 · 674.3–694.8 "…external economic value…" / "…expectations can change frighteningly quickly": the mesa on its pillars
  SH.A10 = w => { const g = valley(w, { mesa: [-60, -1250, 1300, 1900], size: 9000, seg: 260, cz: -1250, mistOp: .04 });
    // the rock beneath the valley floor
    seed(9); const rock = new THREE.CylinderGeometry(1, .62, 1, 64, 6); const rp = rock.attributes.position;
    for (let i = 0; i < rp.count; i++) { const k = 1 + n2(rp.getX(i) * 900, rp.getY(i) * 900 + rp.getZ(i) * 700) * .08; rp.setX(i, rp.getX(i) * k); rp.setZ(i, rp.getZ(i) * k); } rock.computeVertexNormals();
    const rm = new THREE.Mesh(rock, std(0x4a4038, .95, 0)); rm.scale.set(1300, 900, 1900); rm.position.set(-60, -470, -1250); rm.receiveShadow = true; w.S.add(rm);
    // pillars: one solid, lit from the town (paying customers); the others scaffolds (expectations); one buckles
    const solid = new THREE.Mesh(new THREE.CylinderGeometry(150, 190, 2400, 24), std(0x8a7a5a, .7, .1, { emissive: 0x5a3a10, emissiveIntensity: .35 })); solid.position.set(0, -2100, -200); w.S.add(solid);
    glow(w.S, V(0, -1100, -60), 0xffc24a, 700, .25);
    const scaf = (x, z, lean) => { const grp = new THREE.Group(); const mat = new THREE.LineBasicMaterial({ color: 0xc8d4e8, transparent: true, opacity: .65 });
      const H = 2400, r = 140, pts = []; for (let k = 0; k <= 12; k++) { const y = -k * H / 12; for (let a = 0; a < 4; a++) { const t = a * Math.PI / 2, t2 = (a + 1) * Math.PI / 2;
        pts.push(V(Math.cos(t) * r, y, Math.sin(t) * r), V(Math.cos(t2) * r, y, Math.sin(t2) * r)); if (k < 12) pts.push(V(Math.cos(t) * r, y, Math.sin(t) * r), V(Math.cos(t2) * r, y - H / 12, Math.sin(t2) * r), V(Math.cos(t) * r, y, Math.sin(t) * r), V(Math.cos(t) * r, y - H / 12, Math.sin(t) * r)); } }
      for (let i = 0; i < pts.length; i += 2) { const a = pts[i], b = pts[i + 1], L = a.distanceTo(b); const bm = new THREE.Mesh(new THREE.BoxGeometry(9, L, 9), std(0x9aa8c0, .5, .6, { emissive: 0x1a2438, emissiveIntensity: .6 })); bm.position.copy(a).add(b).multiplyScalar(.5); bm.quaternion.setFromUnitVectors(V(0, 1, 0), b.clone().sub(a).normalize()); grp.add(bm); } grp.position.set(x, -900, z); grp.rotation.z = lean; w.S.add(grp); return grp; };
    scaf(-700, -1600, 0); scaf(500, -2200, .02); scaf(-300, -2700, -.16);
    // cloud sea far below
    for (let i = 0; i < 26; i++) { const m = new THREE.Mesh(new THREE.PlaneGeometry(3600, 3600), new THREE.MeshBasicMaterial({ map: CLOUD, color: 0x8a98bc, transparent: true, opacity: .35, depthWrite: false }));
      m.rotation.x = -Math.PI / 2; m.rotation.z = rnd() * 6; m.position.set((rnd() - .5) * 12000, -2700 + rnd() * 120, -1250 + (rnd() - .5) * 12000); m.material.opacity = .6; m.material.color.set(0xb0bede); w.S.add(m); }
    w.S.fog.density = .00005; w.R.toneMappingExposure = 1.6;
    const up = new THREE.DirectionalLight(0x8a9ac8, 1.6); up.position.set(4000, -2000, 3000); w.S.add(up); const warm = new THREE.PointLight(0xffb060, 6e6, 3000, 2); warm.position.set(0, -800, 300); w.S.add(warm);
    for (const k of ['town', 'dev', 'cloud', 'fab']) glow(w.S, at(k, 200), 0xffc890, 900, .35);
    label(w, V(80, -2250, -60), 'paying customers<small>external economic value</small>', 'plabel', 'border-color:#ffc24a;margin-left:-250px');
    label(w, V(-700, -2450, -1600), 'expectations', 'plabel', 'border-color:#c8d4e8;margin-left:170px;margin-top:90px');
    label(w, V(500, -2050, -2200), 'expectations<small>one gives way</small>', 'plabel', 'border-color:#d0503a;margin-left:150px;margin-top:-40px');
    aimShadow(w, V(-60, 0, -1250), 2600);
    w.clear = 0; return cam(w, V(5400, -1750, 4500), V(-150, -1150, -1300), 42); };

  // E · 428.2 "Even so, it shows the sheer scale of the expansion": the $5.5T outline rises beside the halls
  SH.E = w => { const pads = [[0, 0, 0, 1200]]; terrain(w, pads, { cz: 0 });
    for (const [x, z, r] of [[-260, -120, .1], [-260, 160, .1], [140, -380, -.3], [-560, -420, .2], [180, 220, -.2]]) place(w.S, 'dchall', {}, x, 0, z, r, 1.1);
    place(w.S, 'chiller', {}, 120, 0, 60, .2, 1); place(w.S, 'crane', {}, -420, 0, -160, .8, 1.2);
    // the outline tower: hatched faces, gold edges, far taller than the campus
    const H = 5200, T = new THREE.BoxGeometry(520, H, 520); T.translate(0, H / 2, 0);
    const hatch = tex(canv(256, 256, (g, W) => { g.strokeStyle = 'rgba(255,200,90,.55)'; g.lineWidth = 3; for (let k = -W; k < 2 * W; k += 22) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k + W, W); g.stroke(); } }));
    hatch.wrapS = hatch.wrapT = THREE.RepeatWrapping; hatch.repeat.set(2, 20);
    const tw = new THREE.Mesh(T, new THREE.MeshBasicMaterial({ map: hatch, transparent: true, opacity: .55, depthWrite: false, side: THREE.DoubleSide, fog: true })); tw.position.set(380, 0, -80); w.S.add(tw);
    const ed = new THREE.LineSegments(new THREE.EdgesGeometry(T), new THREE.LineBasicMaterial({ color: 0xffc24a })); ed.position.copy(tw.position); w.S.add(ed);
    for (let k = 1; k < 26; k++) { const r = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.PlaneGeometry(520, 520)), new THREE.LineBasicMaterial({ color: 0xffc24a, transparent: true, opacity: .25 })); r.rotation.x = Math.PI / 2; r.position.set(380, k * 200, -80); w.S.add(r); }
    seed(4); for (let i = 0; i < 18; i++) { const c = new THREE.Sprite(new THREE.SpriteMaterial({ map: CLOUD, color: 0x9aa8c8, transparent: true, opacity: .55, depthWrite: false })); c.position.set(380 + (rnd() - .5) * 2400, 2400 + rnd() * 1600, -80 + (rnd() - .5) * 2000); c.scale.set(1400, 900, 1); w.S.add(c); }
    const L = new THREE.PointLight(0xffb466, 2e5, 1400, 2); L.position.set(-100, 200, 300); w.S.add(L);
    label(w, V(380, 1150, -80), '$5.5 trillion<small>FORECAST · capital spending to 2030, seven companies · not money spent</small>', 'plabel', 'border-color:#ffc24a;font-size:44px');
    aimShadow(w, V(-100, 0, 0), 700);
    w.clear = 0; return cam(w, V(-560, 70, 1350), V(260, 640, -100), 60); };

  // ── dawn (finale) ───────────────────────────────────────────────────────────────────────────────────────────────
  function sun(w, p, s) { glow(w.S, p, 0xfff0d0, s, 1); glow(w.S, p, 0xffb070, s * 3.2, .55); glow(w.S, p, 0xff8a60, s * 7, .25); }
  function birds(w, cx, cy, n, s) { seed(17); let h = ''; for (let i = 0; i < n; i++) { const x = cx + (rnd() - .5) * 420, y = cy + (rnd() - .5) * 120, k = s * (.6 + rnd() * .6);
    h += `<path d="M${x - 9 * k},${y} q${5 * k},${-6 * k} ${9 * k},0 q${4 * k},${-6 * k} ${9 * k},0" fill="none" stroke="#2a1e22" stroke-width="${2.2 * k}" stroke-linecap="round"/>`; } return h; }
  function pageMesh(w, p, rot, s, curl = 0) { const g = new THREE.PlaneGeometry(2.6, 1, 32, 16); const q = g.attributes.position;
    for (let i = 0; i < q.count; i++) { const x = q.getX(i), y = q.getY(i); q.setZ(i, curl * Math.pow(Math.max(0, x + y * .4 + .1), 2)); } g.computeVertexNormals();
    const t = window.__PAGE;
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: t, roughness: .85, side: THREE.DoubleSide })); m.position.copy(p); m.rotation.set(...rot); m.scale.set(s, s, s); m.castShadow = true; w.S.add(m); return m; }
  SH.D2 = w => { const g = valley(w, { money: false, townGlow: 60, mistOp: .14 }); sun(w, V(-5200, 380, -16000), 1400);
    aimShadow(w, V(0, 0, -900), 1800, V(-.3, .22, -1));
    const pg = pageMesh(w, V(330, 560, 820), [-.9, .45, .35], 150, .25); w.fg = null;
    w.svg = birds(w, 1250, 300, 9, 1.4);
    return cam(w, V(420, 640, 1100), V(-200, 120, -1600), 44); };
  SH.D3 = w => { const g = valley(w, { money: false, townGlow: 40, mistOp: .16 }); sun(w, V(-3800, 620, -16000), 1700);
    aimShadow(w, V(0, 0, -1200), 2600, V(-.3, .25, -1)); pageMesh(w, V(-60, 220, -200), [-1.2, .2, .8], 40, .2);
    w.svg = birds(w, 1450, 420, 7, 1.2);
    w.title = true;
    return cam(w, V(900, 2300, 2400), V(-300, 300, -2600), 40); };

  // ── the railway (dusk): one junction, two lines ─────────────────────────────────────────────────────────────────
  function rails(w, curve, n, rust) { const pts = curve.getSpacedPoints(n), sl = std(rust ? 0x3a2a20 : 0x2e2a26, .9, 0), st = rust ? std(0x6a4030, .7, .4) : std(0xb8c0c8, .25, .9);
    const bal = []; pts.forEach((q, i) => { if (i % 2) return; const t = curve.getTangentAt(i / n), a = Math.atan2(t.x, t.z);
      const s = new THREE.Mesh(new THREE.BoxGeometry(16, 1, 2.2), sl); s.position.set(q.x, .5, q.z); s.rotation.y = a; s.receiveShadow = true; w.S.add(s); });
    for (const off of [-4.5, 4.5]) { const c = new THREE.CatmullRomCurve3(pts.map((q, i) => { const t = curve.getTangentAt(i / n), nx = t.z, nz = -t.x; return V(q.x + nx * off, 1.6, q.z + nz * off); }));
      const m = new THREE.Mesh(new THREE.TubeGeometry(c, n, .45, 6), st); w.S.add(m); }
    const bc = new THREE.Mesh(new THREE.TubeGeometry(curve, n, 11, 6), std(rust ? 0x3e3630 : 0x45403a, .95, 0)); bc.scale.y = .08; w.S.add(bc); }
  function railway(w) { const flat = [[0, 0, 0, 40000]]; terrain(w, flat, { size: 30000, seg: 120, cz: -6000 });
    const L = new THREE.CatmullRomCurve3([V(0, 0, 400), V(0, 0, -200), V(-120, 0, -900), V(-700, 0, -2600), V(-1900, 0, -7000)]);
    const Rr = new THREE.CatmullRomCurve3([V(0, 0, -200), V(140, 0, -900), V(800, 0, -2600), V(2300, 0, -7400)]);
    rails(w, L, 900, false); rails(w, Rr, 900, true);
    for (const [c, side] of [[L, -1], [Rr, 1]]) for (let i = 1; i < 40; i++) { const q = c.getPointAt(i / 40); if (side > 0 && i > 12 && i < 17) continue; const p = new THREE.Mesh(new THREE.CylinderGeometry(.9, 1.1, 46, 6), std(0x2a2018, .9, 0)); p.position.set(q.x + side * 30, 23, q.z); p.castShadow = true; w.S.add(p); const x = new THREE.Mesh(new THREE.BoxGeometry(14, 1.2, 1.2), std(0x2a2018, .9, 0)); x.position.set(q.x + side * 30, 42, q.z); w.S.add(x); }
    // the busy city on the left horizon; a dark station on the right
    seed(12); for (let i = 0; i < 260; i++) { const x = -2400 + (rnd() - .5) * 3400, z = -7600 - rnd() * 1800; glow(w.S, V(x, 6 + rnd() * 140 * rnd(), z), [0xffd9a0, 0xffe8c8, 0xcfe6ff][i % 3], 26 + rnd() * 30, .8); }
    for (let k = 0; k < 9; k++) place(w.S, 'office2000', { lit: .85, seed: k }, -2000 + (k - 4) * 260 + rnd() * 80, 0, -7300 - rnd() * 500, rnd(), 1.4);
    glow(w.S, V(-2000, 200, -7800), 0xffb070, 3800, .22);
    return { L, R: Rr }; }
  SH.B1 = w => { const r = railway(w); const q = r.L.getPointAt(.16), t = r.L.getTangentAt(.16);
    const tr = place(w.S, 'train', { n: 4, full: .95, notrack: true }, q.x, 2, q.z, Math.atan2(-t.z, t.x) + Math.PI, 1);
    glow(w.S, V(-1900, 30, -7000), 0xffd9a0, 900, .3);
    label(w, V(-1900, 420, -7600), 'productive cities<small>busy trains, long-term returns</small>', 'plabel', 'border-color:#ffc24a;font-size:28px');
    label(w, V(2200, 260, -7300), 'insufficient demand', 'plabel', 'font-size:28px;opacity:.85');
    aimShadow(w, V(0, 0, -600), 900, V(-.6, .35, -.7));
    return cam(w, V(8, 6, 330), V(-70, 20, -1300), 36); };
  SH.B2 = w => { const r = railway(w); const q = r.R.getPointAt(.5), t = r.R.getTangentAt(.5);
    place(w.S, 'train', { n: 3, full: 0, rust: 1, notrack: true }, q.x, 2, q.z, Math.atan2(-t.z, t.x) + Math.PI, 1);
    // the station: a short platform, a canopy and one lamp
    const pq = r.R.getPointAt(.62); const pf = new THREE.Mesh(new THREE.BoxGeometry(40, 6, 260), std(0x4a4440, .9, 0)); pf.position.set(pq.x + 40, 3, pq.z); pf.rotation.y = -.35; w.S.add(pf);
    const cn = new THREE.Mesh(new THREE.BoxGeometry(46, 2, 120), std(0x2a2628, .7, .2)); cn.position.set(pq.x + 46, 34, pq.z); cn.rotation.y = -.35; w.S.add(cn);
    glow(w.S, V(pq.x + 40, 30, pq.z + 40), 0xffc890, 40, .5);
    label(w, V(pq.x + 40, 70, pq.z), 'too few passengers<small>a financial disaster</small>', 'plabel', 'border-color:#d0503a;font-size:28px');
    aimShadow(w, q, 600, V(-.6, .3, -.7));
    const c2 = r.R.getPointAt(.36); w.clear = 0; return cam(w, V(c2.x - 40, 9, c2.z + 60), V(pq.x + 20, 16, pq.z), 24); };

  window.SB = { makeWorld, SH, PRE, V, std, tex, canv, glow, place, valley, terrain, valleyH, forest, road, lamps, conduit, mist, rails, label, cam, at, aimShadow, sun, birds, pageMesh,
    SITE, SS, CLOUD, GLOW, DETAIL, n2, axisX, seed: s => seed(s), rnd: () => rnd(), MODELS, M };
  // ── page entry ──────────────────────────────────────────────────────────────────────────────────────────────────
  window.renderShot = async (id, W = 1920, H = 1080) => {
    if (document.body.dataset.page) { const im = new Image(); im.src = document.body.dataset.page; await im.decode(); window.__PAGE = new THREE.Texture(im); __PAGE.colorSpace = THREE.SRGBColorSpace; __PAGE.needsUpdate = true; }
    const preset = SH[id].preset || (id === 'D2' || id === 'D3' ? 'dawn' : id[0] === 'B' ? 'dusk' : 'night');
    const w = makeWorld(preset, W, H); const c = SH[id](w);
    w.S.traverse(o => { if (!o.userData.trees) return; const m4 = new THREE.Matrix4(), p = new THREE.Vector3(), z = new THREE.Matrix4().makeScale(0, 0, 0);
      for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, m4); p.setFromMatrixPosition(m4); if (Math.hypot(p.x - c.position.x, p.z - c.position.z) < (w.clear ?? 480)) o.setMatrixAt(i, z); } o.instanceMatrix.needsUpdate = true; });
    const cv = document.getElementById('c');
    if (w.fg) {   // rack focus: the world softened, the subject sharp
      const out = document.getElementById('o'); out.width = cv.width; out.height = cv.height; out.style.width = W + 'px'; out.style.height = H + 'px'; const o = out.getContext('2d');
      w.fg.visible = false; w.R.render(w.S, c); o.filter = 'blur(7px)'; o.drawImage(cv, 0, 0); o.filter = 'none';
      w.fg.visible = true; const keep = []; w.S.children.forEach(ch => { if (ch !== w.fg && !ch.isLight) { keep.push([ch, ch.visible]); ch.visible = false; } });
      w.R.setClearColor(0, 0); w.R.setClearAlpha(0); const bg = w.S.background; w.S.background = null; w.R.render(w.S, c); o.drawImage(cv, 0, 0);
      keep.forEach(([ch, v]) => ch.visible = v); cv.style.display = 'none'; out.style.display = 'block';
    } else w.R.render(w.S, c);
    const P = p => { const v = p.clone().project(c); return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H, z: v.z }; };
    const L = document.getElementById('labels');
    L.innerHTML = w.labels.map(l => { const q = P(l.p); return q.z < 1 ? `<div class="${l.cls}" style="left:${q.x.toFixed(0)}px;top:${q.y.toFixed(0)}px;${l.cls === 'note' ? 'transform:translate(-50%,-100%);' : ''}${l.st}">${l.html}</div>` : ''; }).join('')
      + (w.cards || '') + (w.after ? w.after(P) : '') + (w.svg ? `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0">${w.svg}</svg>` : '')
      + (w.title ? `<div style="position:absolute;left:0;right:0;top:300px;text-align:center;color:#fff6e4;text-shadow:0 4px 30px rgba(90,40,20,.6)"><div style="font:800 132px Fraunces">The Epoch Ledger</div><div style="font:500 38px Inter;letter-spacing:.06em;margin-top:18px">Understanding the past. Decoding the present.</div></div>` : '');
    window.__done = true;
  };
})();
