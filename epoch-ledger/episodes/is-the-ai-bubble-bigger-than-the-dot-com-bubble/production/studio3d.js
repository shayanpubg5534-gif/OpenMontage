// Plate studio: detailed Three.js models of the documentary's physical things, rendered once to transparent PNG plates.
// The camera is an exact isometric orthographic view, matching act2.Iso: model units are iso units, iso (x, y, z) is
// three (x, z, y); at zoom Z one unit along x moves .866·Z px right and .5·Z px down, one unit of height 1·Z px up.
// So Python places a plate with the same Iso arithmetic it already uses for flows, labels and anchors.
// Original models (no real company's buildings, products, logos or branding). Generic, period-appropriate designs.
window.ST3 = (() => {
  const K = Math.sqrt(1.5);                         // px per unit at zoom 1 (iso .866 = K·cos45)
  let sd = 7;
  const rnd = () => ((sd = (sd * 16807) % 2147483647) / 2147483647);
  const seed = s => { sd = s; };

  // ── canvas textures ────────────────────────────────────────────────────────────────────────────────────────────
  const canv = (w, h, draw) => { const c = document.createElement('canvas'); c.width = Math.max(4, Math.round(w)); c.height = Math.max(4, Math.round(h)); draw(c.getContext('2d'), c.width, c.height); return c; };
  const T = (c, srgb = true) => { const t = new THREE.CanvasTexture(c); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const PX = 6;                                     // texture px per unit
  const noise = (g, w, h, a, n = 1) => { for (let i = 0; i < w * h * .02 * n; i++) { g.fillStyle = `rgba(${rnd() < .5 ? '0,0,0' : '255,255,255'},${a * rnd()})`; g.fillRect(rnd() * w, rnd() * h, 1 + rnd() * 2, 1 + rnd() * 2); } };

  // facades: draw(g, w, h, s) with s = px per unit; returns { map, emissiveMap? }
  const FAC = {
    clad: (o) => (g, w, h, s) => { g.fillStyle = o.col || '#6b7788'; g.fillRect(0, 0, w, h);
      for (let x = 0; x < w; x += 3.2 * s) { g.fillStyle = 'rgba(255,255,255,.10)'; g.fillRect(x, 0, .8 * s, h); g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(x + 1.6 * s, 0, .6 * s, h); }
      for (let y = h; y > 0; y -= (o.joint || 24) * s) { g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, y - .5 * s, w, .7 * s); }
      g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, h - 2.5 * s, w, 2.5 * s); noise(g, w, h, .08); },
    louvre: (o) => (g, w, h, s) => { g.fillStyle = o.col || '#4a5464'; g.fillRect(0, 0, w, h);
      const bay = (o.bay || 36) * s, top = (o.top || 8) * s, bot = (o.bot || 6) * s;
      for (let x = 2 * s; x + bay * .9 < w + 1; x += bay) { g.fillStyle = '#20262f'; g.fillRect(x, top, bay - 4 * s, h - top - bot);
        for (let y = top + 1.2 * s; y < h - bot - s; y += 2.2 * s) { g.fillStyle = '#7c8797'; g.fillRect(x + s * .6, y, bay - 5.2 * s, .9 * s); g.fillStyle = '#11151b'; g.fillRect(x + s * .6, y + .9 * s, bay - 5.2 * s, .5 * s); } }
      g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(0, top - s, w, .7 * s); noise(g, w, h, .06); },
    curtain: (o) => {                                // glass curtain wall; lit floors (emissive twin)
      const f = (g, w, h, s, em) => { g.fillStyle = em ? '#000' : (o.glass || '#1c3048'); g.fillRect(0, 0, w, h);
        const fh = (o.floor || 14) * s, cw = (o.col || 8) * s, lit = o.lit === undefined ? .6 : o.lit;
        let r = 0; for (let y = h - (o.base || 0) * s; y > (o.cap || 0) * s; y -= fh, r++) { const fr = rnd(); for (let x = 0, c = 0; x < w; x += cw, c++) {
          const on = .6 * fr + .4 * rnd() < lit, c1 = rnd(), c2 = rnd(); if (em) { if (on) { g.fillStyle = c1 < .85 ? (o.warm || '#ffd9a0') : '#cfe6ff'; g.globalAlpha = .45 + .35 * c2; g.fillRect(x + .6 * s, y - fh + 2.6 * s, cw - 1.2 * s, fh - 3.6 * s); g.globalAlpha = 1; } }
          else { const gr = g.createLinearGradient(x, y - fh, x + cw, y); gr.addColorStop(0, on ? '#3a4a5e' : '#24344a'); gr.addColorStop(1, on ? '#2a3a4e' : '#162436'); g.fillStyle = gr; g.fillRect(x + .5 * s, y - fh + 2.4 * s, cw - s, fh - 3.2 * s); } } }
        if (!em) { g.fillStyle = o.frame || '#a9b3c0'; for (let y = h - (o.base || 0) * s; y > 0; y -= fh) g.fillRect(0, y - 1.4 * s, w, 1.4 * s); for (let x = 0; x < w; x += cw) g.fillRect(x, 0, .5 * s, h);
          if (o.base) { g.fillStyle = o.baseCol || '#3a3f48'; g.fillRect(0, h - o.base * s, w, o.base * s); }
          if (o.cap) { g.fillStyle = o.capCol || '#9aa3ae'; g.fillRect(0, 0, w, o.cap * s); }
          const sh = g.createLinearGradient(0, 0, w, 0); sh.addColorStop(0, 'rgba(255,255,255,.10)'); sh.addColorStop(.5, 'rgba(255,255,255,0)'); sh.addColorStop(1, 'rgba(255,255,255,.06)'); g.fillStyle = sh; g.fillRect(0, 0, w, h); } };
      return [f, (g, w, h, s) => f(g, w, h, s, true)]; },
    brick: (o) => {
      const f = (g, w, h, s, em) => { const ss = sd; g.fillStyle = em ? '#000' : (o.col || '#7a4434'); g.fillRect(0, 0, w, h);
        if (!em) { for (let y = 0, r = 0; y < h; y += 1.1 * s, r++) for (let x = (r % 2) * 1.2 * s; x < w; x += 2.4 * s) { g.fillStyle = `rgba(${rnd() < .5 ? '0,0,0' : '255,220,200'},${.05 + .08 * rnd()})`; g.fillRect(x, y, 2.2 * s, s); }
          g.fillStyle = 'rgba(30,18,14,.25)'; for (let y = 0; y < h; y += 1.1 * s) g.fillRect(0, y, w, .15 * s); }
        const fh = (o.floor || 14) * s, ww = (o.ww || 6) * s, pitch = (o.pitch || 11) * s;
        for (let y = h - (o.base || 4) * s, r = 0; y - fh > (o.cap || 4) * s - 1; y -= fh, r++) for (let x = pitch / 2 - ww / 2 + (o.off || 0) * s; x + ww < w; x += pitch) {
          const on = rnd() < (o.lit === undefined ? .6 : o.lit), c2 = rnd();
          if (em) { if (on) { g.fillStyle = o.warm || '#ffd79a'; g.globalAlpha = .6 + .4 * c2; g.fillRect(x + .4 * s, y - fh + 3.4 * s, ww - .8 * s, fh - 6.2 * s); g.globalAlpha = 1; } }
          else { g.fillStyle = '#d8d0c4'; g.fillRect(x - .5 * s, y - fh + 2.8 * s, ww + s, fh - 5 * s); g.fillStyle = on ? '#3a4656' : '#1a2230'; g.fillRect(x + .3 * s, y - fh + 3.3 * s, ww - .6 * s, fh - 6 * s);
            g.fillStyle = '#d8d0c4'; g.fillRect(x + ww / 2 - .2 * s, y - fh + 3.3 * s, .4 * s, fh - 6 * s); g.fillStyle = '#c9bfae'; g.fillRect(x - .8 * s, y - 2.6 * s, ww + 1.6 * s, .9 * s); } }
        if (!em && o.cap) { g.fillStyle = o.capCol || '#c9bfae'; g.fillRect(0, 0, w, 1.6 * s); }
        sd = ss + 1; };
      return [f, (g, w, h, s) => f(g, w, h, s, true)]; },
    ribbon: (o) => {                                 // clad wall with a horizontal glazed band (a fab's amber-lit clean-room gallery)
      const f = (g, w, h, s, em) => { if (!em) FAC.clad(o)(g, w, h, s); else { g.fillStyle = '#000'; g.fillRect(0, 0, w, h); }
        const y0 = h - (o.y1 || 40) * s, bh = ((o.y1 || 40) - (o.y0 || 22)) * s;
        if (em) { const gr = g.createLinearGradient(0, y0, 0, y0 + bh); gr.addColorStop(0, o.light || '#ffc24a'); gr.addColorStop(1, '#c27a18'); g.fillStyle = gr; g.globalAlpha = .9; g.fillRect(0, y0, w, bh); g.globalAlpha = 1;
          g.fillStyle = '#000'; for (let x = 4 * s; x < w; x += (7 + rnd() * 9) * s) { const tw = (3 + rnd() * 4) * s, th = (6 + rnd() * 8) * s; g.fillRect(x, y0 + bh - th, tw, th); } }
        else { g.fillStyle = '#2a2010'; g.fillRect(0, y0, w, bh); g.fillStyle = '#c9ced6'; for (let x = 0; x < w; x += 9 * s) g.fillRect(x, y0, .5 * s, bh); g.fillRect(0, y0 - .8 * s, w, .8 * s); g.fillRect(0, y0 + bh, w, .8 * s); } };
      return [f, (g, w, h, s) => f(g, w, h, s, true)]; },
    shop: (o) => {                                   // storefront: lit display glazing, door, sign band (no text)
      const f = (g, w, h, s, em) => { g.fillStyle = em ? '#000' : (o.col || '#c9b89a'); g.fillRect(0, 0, w, h);
        const sh = (o.sh || 22) * s, y0 = h - sh;
        if (em) { const gr = g.createLinearGradient(0, y0, 0, h); gr.addColorStop(0, '#ffe7b8'); gr.addColorStop(1, '#ffb45a'); g.fillStyle = gr; g.globalAlpha = .85; g.fillRect(2 * s, y0 + 3 * s, w - 4 * s, sh - 5 * s); g.globalAlpha = 1;
          for (let x = 4 * s; x < w - 4 * s; x += 5 * s) { g.fillStyle = '#000'; g.fillRect(x, h - 2 - (4 + rnd() * 6) * s, 2.6 * s, (4 + rnd() * 6) * s); }
          if (o.upper) for (let x = 5 * s; x + 5 * s < w; x += 11 * s) if (rnd() < .6) { g.fillStyle = '#ffd79a'; g.fillRect(x, y0 - 13 * s, 5 * s, 7 * s); } }
        else { g.fillStyle = '#2a3442'; g.fillRect(2 * s, y0 + 3 * s, w - 4 * s, sh - 5 * s); g.fillStyle = '#e8e2d6'; for (let x = 2 * s; x < w; x += 12 * s) g.fillRect(x, y0 + 3 * s, .6 * s, sh - 5 * s);
          g.fillStyle = o.band || '#2e6a5a'; g.fillRect(0, y0 - 1 * s, w, 3.6 * s);
          if (o.upper) for (let x = 5 * s; x + 5 * s < w; x += 11 * s) { g.fillStyle = '#e8e2d6'; g.fillRect(x - .4 * s, y0 - 13.4 * s, 5.8 * s, 7.8 * s); g.fillStyle = '#26303c'; g.fillRect(x, y0 - 13 * s, 5 * s, 7 * s); }
          noise(g, w, h, .05); } };
      return [f, (g, w, h, s) => f(g, w, h, s, true)]; },
    house: (o) => {
      const f = (g, w, h, s, em) => { g.fillStyle = em ? '#000' : (o.col || '#c8b49a'); g.fillRect(0, 0, w, h);
        if (!em) for (let y = 0; y < h; y += 1.6 * s) { g.fillStyle = 'rgba(0,0,0,.09)'; g.fillRect(0, y, w, .3 * s); }
        const n = Math.max(1, Math.floor(w / (11 * s)));
        for (let i = 0; i < n; i++) for (const yy of (o.two ? [h - 9 * s, h - 20 * s] : [h - 9 * s])) { const x = (i + .5) * w / n - 2.5 * s, on = rnd() < (o.lit === undefined ? .55 : o.lit);
          if (em) { if (on) { g.fillStyle = '#ffcf87'; g.fillRect(x + .4 * s, yy - 5 * s, 4.2 * s, 4.6 * s); } }
          else { g.fillStyle = '#f2ece2'; g.fillRect(x - .4 * s, yy - 5.4 * s, 5.8 * s, 5.8 * s); g.fillStyle = on ? '#4a4030' : '#232a36'; g.fillRect(x + .4 * s, yy - 5 * s, 4.2 * s, 4.6 * s); } }
        if (o.door && !em) { g.fillStyle = '#5a3a2a'; g.fillRect(w * .5 - 2 * s, h - 8 * s, 4 * s, 8 * s); } };
      return [f, (g, w, h, s) => f(g, w, h, s, true)]; },
    plain: (o) => (g, w, h, s) => { g.fillStyle = o.col || '#777'; g.fillRect(0, 0, w, h); noise(g, w, h, o.n || .07); },
    roof: (o) => (g, w, h, s) => { g.fillStyle = o.col || '#3a4049'; g.fillRect(0, 0, w, h); noise(g, w, h, .12, 2);
      g.strokeStyle = 'rgba(255,255,255,.06)'; g.lineWidth = .4 * s; for (let x = 0; x < w; x += 10 * s) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, h); g.stroke(); } },
    pad: (o) => (g, w, h, s) => { g.fillStyle = o.col || '#4a505a'; g.fillRect(0, 0, w, h); noise(g, w, h, .1, 2);
      g.strokeStyle = o.line || 'rgba(255,230,150,.45)'; g.lineWidth = .7 * s; g.setLineDash([3 * s, 3 * s]); if (o.lines) for (const [x0, y0, x1, y1] of o.lines) { g.beginPath(); g.moveTo(x0 * s, y0 * s); g.lineTo(x1 * s, y1 * s); g.stroke(); } },
    grille: (o) => (g, w, h, s) => { g.fillStyle = o.col || '#2a2f37'; g.fillRect(0, 0, w, h); g.fillStyle = '#0c0f13';
      for (let y = s; y < h - s; y += 1.4 * s) for (let x = s; x < w - s; x += 1.4 * s) { g.beginPath(); g.arc(x, y, .45 * s, 0, 7); g.fill(); } },
  };
  // material from a facade generator sized to a face of (w × h) units
  const faceMat = (gen, w, h, opt = {}) => {
    const s = Math.min(PX, 3600 / Math.max(w, h));
    const [fm, fe] = Array.isArray(gen) ? gen : [gen, null];
    const ss = sd; const map = T(canv(w * s, h * s, (g, W, H) => fm(g, W, H, s)));
    let em = null; if (fe) { sd = ss; em = T(canv(w * s, h * s, (g, W, H) => fe(g, W, H, s))); }
    const m = new THREE.MeshStandardMaterial({ map, roughness: opt.rough ?? .7, metalness: opt.metal ?? .15 });
    if (em) { m.emissiveMap = em; m.emissive = new THREE.Color(0xffffff); m.emissiveIntensity = opt.ei ?? 1.6; }
    return m;
  };

  // ── materials ──────────────────────────────────────────────────────────────────────────────────────────────────
  const std = (c, r = .6, m = .2, extra = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...extra });
  const M = {
    concrete: std(0x9a9c9e, .92, 0), conc2: std(0x7c8088, .9, 0), steel: std(0xa9b1bb, .38, .85), dark: std(0x2b3038, .6, .4),
    white: std(0xd9dde2, .55, .1), roofU: std(0xb7bec7, .5, .5), fan: std(0x1a1d22, .5, .6), blue: std(0x2f7fd8, .35, .3), red: std(0xd8503a, .35, .3),
    pipe: std(0xc7ccd3, .3, .8), yellow: std(0xe0b020, .5, .2), glass: std(0x2a4664, .08, .6, { transparent: false }),
    amber: new THREE.MeshStandardMaterial({ color: 0x3a2a10, emissive: 0xffb43a, emissiveIntensity: 1.4 }),
    teal: new THREE.MeshStandardMaterial({ color: 0x0e2a28, emissive: 0x2fe0c0, emissiveIntensity: 1.6 }),
    ledG: new THREE.MeshBasicMaterial({ color: 0x3cff8a }), ledB: new THREE.MeshBasicMaterial({ color: 0x4aa8ff }), ledA: new THREE.MeshBasicMaterial({ color: 0xffb030 }),
    grass: std(0x2f4a36, .95, 0), asphalt: std(0x30353c, .95, 0), wood: std(0x8a6038, .8, 0), card: std(0xc49a5a, .85, 0),
    tank: std(0xe6e9ec, .3, .6), rust: std(0x7a4a30, .8, .2), insul: std(0x7a5a3a, .4, .1, { color: 0x8a5030 }), cop: std(0xb87444, .3, .9),
  };

  // ── geometry helpers (iso coordinates: x, y on the ground, z up) ─────────────────────────────────────────────
  const sh = m => { m.castShadow = m.receiveShadow = true; return m; };
  // block occupying [x,x+w]×[y,y+d]×[z,z+h]; faces: {r: +x face (d×h), l: +y face (w×h), t: top (w×d), o: other}
  function blk(par, x, y, z, w, d, h, f = {}) {
    const o = f.o || M.dark;
    const pick = (k, a, b) => (typeof f[k] === 'function' ? f[k](a, b) : f[k]) || o;
    const mats = [pick('r', d, h), pick('b', d, h), pick('t', w, d), o, pick('l', w, h), pick('bk', w, h)];
    const m = sh(new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mats)); m.position.set(x + w / 2, z + h / 2, y + d / 2); par.add(m); return m;
  }
  const box = (par, x, y, z, w, d, h, mat) => blk(par, x, y, z, w, d, h, { o: mat });
  function cyl(par, x, y, z, r, h, mat, seg = 24, r2) { const m = sh(new THREE.Mesh(new THREE.CylinderGeometry(r2 ?? r, r, h, seg), mat)); m.position.set(x, z + h / 2, y); par.add(m); return m; }
  function hcyl(par, x, y, z, r, len, axis, mat, seg = 20) { const m = sh(new THREE.Mesh(new THREE.CylinderGeometry(r, r, len, seg), mat));
    if (axis === 'x') { m.rotation.z = Math.PI / 2; m.position.set(x + len / 2, z, y); } else { m.rotation.x = Math.PI / 2; m.position.set(x, z, y + len / 2); } par.add(m); return m; }
  function tube(par, pts, r, mat, seg = 64) { const c = new THREE.CatmullRomCurve3(pts.map(([x, y, z]) => new THREE.Vector3(x, z, y)), false, 'catmullrom', .05);
    const m = sh(new THREE.Mesh(new THREE.TubeGeometry(c, seg, r, 12), mat)); par.add(m); return m; }
  function pipe(par, pts, r, mat) {                 // straight runs with elbows: a polyline of iso points
    for (let i = 0; i < pts.length - 1; i++) { const a = new THREE.Vector3(pts[i][0], pts[i][2], pts[i][1]), b = new THREE.Vector3(pts[i + 1][0], pts[i + 1][2], pts[i + 1][1]);
      const L = a.distanceTo(b); const m = sh(new THREE.Mesh(new THREE.CylinderGeometry(r, r, L, 16), mat)); m.position.copy(a).add(b).multiplyScalar(.5);
      m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); par.add(m);
      const j = sh(new THREE.Mesh(new THREE.SphereGeometry(r * 1.18, 16, 12), mat)); j.position.copy(b); par.add(j);
      if (i === 0) { const j0 = j.clone(); j0.position.copy(a); par.add(j0); } } }
  function beam(par, a, b, r, mat) { const A = new THREE.Vector3(a[0], a[2], a[1]), B = new THREE.Vector3(b[0], b[2], b[1]);
    const m = sh(new THREE.Mesh(new THREE.BoxGeometry(r, A.distanceTo(B), r), mat)); m.position.copy(A).add(B).multiplyScalar(.5);
    m.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize()); par.add(m); return m; }
  // rooftop fan unit (condenser / exhaust fan): a housing with a dark fan disc and a grille ring
  function fanUnit(par, x, y, z, s = 6) { box(par, x - s, y - s, z, 2 * s, 2 * s, s * .5, M.roofU);
    cyl(par, x, y, z + s * .5, s * .78, .4, M.fan, 28); const ring = sh(new THREE.Mesh(new THREE.TorusGeometry(s * .8, s * .08, 8, 28), M.steel)); ring.rotation.x = Math.PI / 2; ring.position.set(x, z + s * .5 + .4, y); par.add(ring);
    const hub = cyl(par, x, y, z + s * .5, s * .16, .8, M.steel, 12); return hub; }
  function parapet(par, x, y, z, w, d, h = 2.4, mat = M.white) { box(par, x, y, z, w, 1, h, mat); box(par, x, y + d - 1, z, w, 1, h, mat); box(par, x, y, z, 1, d, h, mat); box(par, x + w - 1, y, z, 1, d, h, mat); }
  function fence(par, x0, y0, x1, y1, h = 6, step = 8) { const L = Math.hypot(x1 - x0, y1 - y0), n = Math.max(1, Math.round(L / step));
    for (let i = 0; i <= n; i++) { const x = x0 + (x1 - x0) * i / n, y = y0 + (y1 - y0) * i / n; cyl(par, x, y, 0, .35, h, M.steel, 6); }
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(L, h), new THREE.MeshStandardMaterial({ color: 0x9aa3ad, transparent: true, opacity: .22, side: THREE.DoubleSide, metalness: .6, roughness: .5 }));
    mesh.position.set((x0 + x1) / 2, h / 2, (y0 + y1) / 2); mesh.rotation.y = -Math.atan2(y1 - y0, x1 - x0); par.add(mesh); }
  function pad(par, x, y, w, d, opt = {}) { return blk(par, x, y, -1.5, w, d, 1.5, { t: faceMat(FAC.pad({ col: '#353a43', ...opt, col: opt.col ? opt.col : '#353a43' }), w, d, { rough: .95 }), o: std(0x262a31, .9, 0) }); }
  function tree(par, x, y, s = 1) { cyl(par, x, y, 0, .7 * s, 5 * s, M.wood, 8); const c = sh(new THREE.Mesh(new THREE.IcosahedronGeometry(4.2 * s, 1), std(0x2e5a3c, .9, 0, { flatShading: true }))); c.position.set(x, 8 * s, y); par.add(c); }
  function car(par, x, y, rot = 0, col = 0x8a9ab0) { const g = new THREE.Group(); const b = std(col, .35, .5);
    box(g, -4.2, -2, .8, 8.4, 4, 2.2, b); box(g, -2.4, -1.8, 3, 4.6, 3.6, 1.8, std(0x1a2230, .1, .6)); g.position.set(x, 0, y); g.rotation.y = rot; par.add(g); }

  // ── models ─────────────────────────────────────────────────────────────────────────────────────────────────────
  const MODELS = {};

  // chip maker: a semiconductor fab. Long clad clean-room building (amber-lit lithography gallery), a stepped roof of
  // make-up air handlers and exhaust fans, scrubber stacks, a bulk-gas yard with tanks and a pipe rack, a glazed office
  // block, and a wafer emblem on the façade (a generic chip: package, die, pins; no brand).
  MODELS.fab = (S, o) => {
    seed(31);
    pad(S, -150, -86, 300, 176, { lines: [[10, 160, 290, 160]] });
    // clean-room block
    blk(S, -120, -70, 0, 230, 132, 58, { r: (a, b) => faceMat(FAC.clad({ col: '#d4d9df', joint: 20 }), a, b, { metal: .35, rough: .5 }),
      l: (a, b) => faceMat(FAC.ribbon({ col: '#d4d9df', joint: 20, y0: 14, y1: 30 }), a, b, { metal: .35, rough: .5, ei: 1.9 }), t: (a, b) => faceMat(FAC.roof({ col: '#5d646e' }), a, b) });
    // sub-fab plinth band (dark) along the front
    box(S, -121, 61.6, 0, 232, .8, 10, M.dark);
    // upper interstitial level: air handlers in a long penthouse with louvres
    blk(S, -100, -52, 58, 170, 70, 18, { r: (a, b) => faceMat(FAC.louvre({ col: '#aeb6c0', bay: 16, top: 3, bot: 3 }), a, b, { metal: .4 }),
      l: (a, b) => faceMat(FAC.louvre({ col: '#aeb6c0', bay: 16, top: 3, bot: 3 }), a, b, { metal: .4 }), t: (a, b) => faceMat(FAC.roof({ col: '#6a717b' }), a, b) });
    for (let i = 0; i < 6; i++) for (let j = 0; j < 2; j++) fanUnit(S, -88 + i * 28, -38 + j * 36, 76, 6.4);
    // exhaust scrubber stacks with bands
    for (const [x, y, h] of [[84, -48, 64], [100, -48, 52], [84, -24, 46]]) { cyl(S, x, y, 58, 5.2, h, M.white, 28); for (let k = 1; k < h / 12; k++) cyl(S, x, y, 58 + k * 12, 5.6, 1.2, M.steel, 28); cyl(S, x, y, 58 + h, 5.6, 1.4, M.dark, 28); }
    // glazed office / entrance block at the front-right
    blk(S, 110, 0, 0, 34, 58, 44, { r: (a, b) => faceMat(FAC.curtain({ floor: 11, col: 6, lit: .7, base: 4, cap: 3 }), a, b, { rough: .15, metal: .5, ei: 1.3 }),
      l: (a, b) => faceMat(FAC.curtain({ floor: 11, col: 6, lit: .7, base: 4, cap: 3 }), a, b, { rough: .15, metal: .5, ei: 1.3 }), t: (a, b) => faceMat(FAC.roof({}), a, b) });
    box(S, 108, -2, 44, 38, 62, 2, M.white);
    // bulk-gas yard: vertical cryogenic tanks + horizontal tube trailer, a pipe rack into the fab
    for (let k = 0; k < 3; k++) { cyl(S, -142 + k * 0, -50 + k * 22, 0, 6, 34, M.tank, 28); const cap = sh(new THREE.Mesh(new THREE.SphereGeometry(6, 24, 12, 0, 6.3, 0, 1.57), M.tank)); cap.position.set(-142, 34, -50 + k * 22); S.add(cap);
      for (const dy of [-4, 4]) cyl(S, -142 + dy, -50 + k * 22 + dy, 0, .5, 8, M.steel, 6); }
    for (let k = 0; k < 4; k++) { box(S, -134 + 0, 26 + k * 0, 0, 0, 0, 0, M.steel); }
    hcyl(S, -150, 34, 5, 4, 26, 'x', M.tank); hcyl(S, -150, 44, 5, 4, 26, 'x', M.tank); box(S, -150, 30, 0, 26, 18, 1.4, M.dark);
    for (let k = 0; k < 5; k++) { box(S, -134 + 0, -60 + k * 20, 0, 1.2, 1.2, 24, M.steel); box(S, -126, -60 + k * 20, 0, 1.2, 1.2, 24, M.steel); }
    box(S, -134, -60, 24, 9, 82, 1.2, M.steel);
    for (const [c, dz] of [[M.pipe, 26.4], [M.yellow, 28.6], [M.blue, 26.4]]) hcyl(S, -130 + (dz === 28.6 ? 0 : (c === M.blue ? 3 : -3)), -62, dz, .9, 84, 'y', c, 12);
    // the chip emblem on the long façade (a generic package: substrate, die, pins)
    const em = new THREE.Group(); em.position.set(-14, 40, 62.3); S.add(em);
    const sub = sh(new THREE.Mesh(new THREE.BoxGeometry(18, 18, .8), std(0x1f5a46, .5, .3))); em.add(sub);
    const die = sh(new THREE.Mesh(new THREE.BoxGeometry(9, 9, 1), std(0x9aa8bc, .2, .9))); die.position.z = .7; em.add(die);
    for (let i = -3; i <= 3; i++) for (const s of [-1, 1]) { const p1 = new THREE.Mesh(new THREE.BoxGeometry(1, 3, .6), M.cop); p1.position.set(i * 2.4, s * 10.4, 0); em.add(p1);
      const p2 = new THREE.Mesh(new THREE.BoxGeometry(3, 1, .6), M.cop); p2.position.set(s * 10.4, i * 2.4, 0); em.add(p2); }
    // trucks & cars at the loading side, trees by the office
    car(S, 130, 74, 0, 0x6a7a90); car(S, 130, 82, 0, 0xb0b8c4); tree(S, 150, 10, 1); tree(S, 150, 36, .9);
    return { box: [-152, -88, 0, 304, 180, 140] };
  };

  // cloud company: a hyperscale data-centre campus. Two long windowless halls with louvred walls and rooftop
  // condenser arrays; a generator yard (containerised gensets with exhaust stacks) and an evaporative cooling block;
  // an entrance building; a security fence.
  function dcHall(S, x, y, w, d, h, opt = {}) {
    blk(S, x, y, 0, w, d, h, { r: (a, b) => faceMat(FAC.louvre({ col: opt.col || '#c3c9d1', bay: 18, top: 4, bot: 5 }), a, b, { metal: .35, rough: .55 }),
      l: (a, b) => faceMat(FAC.clad({ col: opt.col || '#c3c9d1', joint: 18 }), a, b, { metal: .35, rough: .55 }), t: (a, b) => faceMat(FAC.roof({ col: '#4e555f' }), a, b) });
    box(S, x + .2, y + d - 2, 0, w - .4, 2.2, 3, M.dark);
    for (let i = 0; i < Math.floor((w - 8) / 15); i++) for (let j = 0; j < Math.floor((d - 8) / 15); j++) fanUnit(S, x + 10 + i * 15, y + 10 + j * 15, h, 5);
    if (opt.stripe !== false) box(S, x, y + d, h * .55, w, .4, 1.6, M.teal);   // the lit status band along the front
  }
  MODELS.cloud = (S, o) => {
    seed(53);
    pad(S, -156, -92, 312, 186, { lines: [[0, 172, 312, 172]] });
    dcHall(S, -140, -78, 200, 58, 40); dcHall(S, -140, -6, 200, 58, 40);
    // generator yard behind a screen wall: 6 gensets (containers with radiators) and exhaust stacks
    for (let k = 0; k < 6; k++) { const gx = 72 + (k % 2) * 30, gy = -76 + Math.floor(k / 2) * 34;
      blk(S, gx, gy, 0, 24, 12, 12, { r: (a, b) => faceMat(FAC.grille({ col: '#d8dce0' }), a, b, { metal: .3 }), l: (a, b) => faceMat(FAC.clad({ col: '#e4e6e8', joint: 6 }), a, b), t: M.roofU });
      cyl(S, gx + 20, gy + 6, 12, 1.4, 10, M.dark, 12); }
    // evaporative cooling block (stack of cells with fans)
    blk(S, 60, 34, 0, 64, 20, 20, { r: (a, b) => faceMat(FAC.louvre({ col: '#8fa0b4', bay: 10, top: 2, bot: 2 }), a, b), l: (a, b) => faceMat(FAC.louvre({ col: '#8fa0b4', bay: 10, top: 2, bot: 2 }), a, b), t: M.roofU });
    for (let k = 0; k < 4; k++) fanUnit(S, 68 + k * 16, 44, 20, 6.5);
    pipe(S, [[60, 44, 10], [56, 44, 10], [56, 30, 10], [56, 30, 30], [40, 30, 30], [40, 26, 30]], 1.3, M.blue);
    pipe(S, [[60, 48, 14], [53, 48, 14], [53, 36, 14], [53, 36, 33], [30, 36, 33], [30, 26, 33]], 1.3, M.red);
    // entrance building, glazed
    blk(S, -150, 58, 0, 40, 24, 18, { r: (a, b) => faceMat(FAC.curtain({ floor: 9, col: 5, lit: .8, base: 2, cap: 2 }), a, b, { rough: .15, metal: .5 }),
      l: (a, b) => faceMat(FAC.curtain({ floor: 9, col: 5, lit: .8, base: 2, cap: 2 }), a, b, { rough: .15, metal: .5 }), t: M.roofU });
    fence(S, -156, 92, 150, 92, 6, 10); fence(S, 150, -92, 150, 92, 6, 10);
    car(S, -96, 76, 0, 0x8a9ab0); car(S, -84, 76, 0, 0xd0d4da);
    return { box: [-158, -94, 0, 316, 190, 70] };
  };

  // AI developer: a modern compute-and-research campus. A glazed office tower (lit floors), a windowless compute annex
  // with a teal-lit liquid-cooling plant (dry coolers, manifolds) and a rooftop antenna mast.
  MODELS.dev = (S, o) => {
    seed(77);
    pad(S, -100, -84, 200, 172);
    // compute annex at the back
    blk(S, -86, -76, 0, 112, 70, 46, { r: (a, b) => faceMat(FAC.louvre({ col: '#2f3540', bay: 14, top: 4, bot: 4 }), a, b, { metal: .5, rough: .45 }),
      l: (a, b) => faceMat(FAC.clad({ col: '#353c48', joint: 12 }), a, b, { metal: .5, rough: .45 }), t: (a, b) => faceMat(FAC.roof({ col: '#3a404a' }), a, b) });
    box(S, -86, -6.2, 18, 112, .5, 2, M.teal); box(S, -86, -6.2, 30, 112, .5, 2, M.teal);
    for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) fanUnit(S, -74 + i * 20, -64 + j * 22, 46, 5.4);
    // liquid-cooling plant beside the annex: dry coolers + manifold pipes into the annex
    for (let k = 0; k < 3; k++) { blk(S, 34, -76 + k * 22, 0, 30, 16, 10, { r: (a, b) => faceMat(FAC.grille({ col: '#c8ccd2' }), a, b), l: (a, b) => faceMat(FAC.grille({ col: '#c8ccd2' }), a, b), t: M.roofU });
      fanUnit(S, 42, -68 + k * 22, 10, 4.6); fanUnit(S, 56, -68 + k * 22, 10, 4.6); }
    pipe(S, [[34, -70, 6], [30, -70, 6], [30, -70, 24], [26, -70, 24]], 1.4, M.blue);
    pipe(S, [[34, -62, 8], [31, -62, 8], [31, -62, 28], [26, -62, 28]], 1.4, M.red);
    // the tower: glass, set back crown, lit floors
    const cw = (a, b) => faceMat(FAC.curtain({ floor: 12, col: 6, lit: .78, base: 6, cap: 4, glass: '#1a2c44', warm: '#ffe2b0' }), a, b, { rough: .12, metal: .6, ei: 1.5 });
    blk(S, -60, 0, 0, 92, 70, 150, { r: cw, l: cw, t: (a, b) => faceMat(FAC.roof({ col: '#4a525c' }), a, b) });
    blk(S, -50, 10, 150, 72, 50, 14, { r: (a, b) => faceMat(FAC.louvre({ col: '#9aa4b0', bay: 12, top: 2, bot: 2 }), a, b), l: (a, b) => faceMat(FAC.louvre({ col: '#9aa4b0', bay: 12, top: 2, bot: 2 }), a, b), t: M.roofU });
    box(S, -62, -2, 150, 96, 74, 1.6, M.white);
    // fins on the glass (vertical sunshades) for depth
    for (let x = -58; x < 32; x += 12) box(S, x, 70, 6, 1, 3, 144, M.white);
    for (let y = 4; y < 70; y += 12) box(S, 32, y, 6, 3, 1, 144, M.white);
    cyl(S, -20, 36, 164, .9, 30, M.steel, 8); for (const z of [176, 186]) hcyl(S, -26, 36, z, .4, 12, 'x', M.steel, 6);
    // canopy entrance + trees
    box(S, -40, 70, 14, 40, 12, 1.4, M.white); for (const x of [-38, -2]) cyl(S, x, 80, 0, .6, 14, M.steel, 8);
    tree(S, 60, 40); tree(S, 72, 66, .9); tree(S, 46, 74, .8);
    return { box: [-102, -86, 0, 204, 176, 200] };
  };

  // businesses & customers: a small high street. An office building, a shop with a lit display and awning, a café, two
  // houses with pitched roofs; and the consumer devices are a separate plate ('devices').
  function gable(S, x, y, w, d, h, rh, wall, roofCol) {
    blk(S, x, y, 0, w, d, h, { r: wall(d, h), l: wall(w, h), t: M.dark });
    const shape = new THREE.Shape(); shape.moveTo(-d / 2 - 1.2, 0); shape.lineTo(d / 2 + 1.2, 0); shape.lineTo(0, rh); shape.lineTo(-d / 2 - 1.2, 0);
    const geo = new THREE.ExtrudeGeometry(shape, { depth: w + 2.4, bevelEnabled: false }); const m = sh(new THREE.Mesh(geo, [std(roofCol, .8, .1), std(roofCol, .8, .1)]));
    m.rotation.y = Math.PI / 2; m.position.set(x - 1.2, h, y + d / 2); S.add(m);
    const tri = new THREE.Shape(); tri.moveTo(-d / 2, 0); tri.lineTo(d / 2, 0); tri.lineTo(0, rh - 1); tri.lineTo(-d / 2, 0);
    const end = sh(new THREE.Mesh(new THREE.ShapeGeometry(tri), wall(d, h))); end.rotation.y = Math.PI / 2; end.position.set(x + w + .05, h, y + d / 2); S.add(end);
    cyl(S, x + w * .3, y + d * .3, h + rh * .3, 1.4, rh * .9, std(0x8a4a3a, .8, 0), 8);
  }
  MODELS.town = (S, o) => {
    seed(101);
    const lit = o.lit ?? .6;
    pad(S, -176, -100, 352, 150, { lines: [[0, 129, 352, 129]] });
    // street (front) with kerb
    box(S, -176, 18, 0, 352, 22, .3, M.asphalt);
    // office building (left-back)
    const ow = (a, b) => faceMat(FAC.curtain({ floor: 11, col: 7, lit, base: 4, cap: 3, glass: '#20344c' }), a, b, { rough: .15, metal: .5, ei: 1.4 });
    blk(S, -160, -90, 0, 70, 56, 88, { r: ow, l: ow, t: (a, b) => faceMat(FAC.roof({}), a, b) }); box(S, -162, -92, 88, 74, 60, 2, M.white);
    fanUnit(S, -140, -70, 90, 5); fanUnit(S, -116, -70, 90, 5);
    // shop with display window and awning (centre)
    const sw = (a, b) => faceMat(FAC.shop({ col: '#d9cdb4', band: '#2e6a5a', upper: true }), a, b, { ei: 1.6 });
    blk(S, -78, -30, 0, 58, 40, 36, { r: sw, l: sw, t: M.dark }); box(S, -80, -32, 36, 62, 44, 2, std(0xe8e2d6, .7, 0));
    const aw = sh(new THREE.Mesh(new THREE.BoxGeometry(56, .6, 7), std(0x2e8a6a, .7, 0))); aw.position.set(-49, 21, 13.5); aw.rotation.x = .35; S.add(aw);
    // café (centre-right), lower, with its own awning (striped)
    const cw = (a, b) => faceMat(FAC.shop({ col: '#b8664a', band: '#e8b64c' }), a, b, { ei: 1.5 });
    blk(S, -12, -22, 0, 44, 32, 26, { r: cw, l: cw, t: M.dark }); box(S, -14, -24, 26, 48, 36, 1.6, std(0xe8e2d6, .7, 0));
    const aw2 = sh(new THREE.Mesh(new THREE.BoxGeometry(42, .6, 6), std(0xd8b04a, .7, 0))); aw2.position.set(10, 17, 13); aw2.rotation.x = .35; S.add(aw2);
    for (const x of [0, 12, 24]) { cyl(S, x, 28, 0, .3, 5, M.steel, 6); cyl(S, x, 28, 5, 3, .4, M.white, 16); }
    // two houses (right)
    gable(S, 44, -60, 40, 34, 22, 14, (a, b) => faceMat(FAC.house({ col: '#cdb89a', two: true, door: true, lit }), a, b), 0x5a3a32);
    gable(S, 96, -40, 40, 34, 22, 14, (a, b) => faceMat(FAC.house({ col: '#a8b8c4', two: true, door: true, lit }), a, b), 0x3a4452);
    // trees, street lamps, parked cars
    for (const [x, y, s] of [[-170, 6, 1], [36, 6, .9], [150, 8, 1], [-92, -70, .8]]) tree(S, x, y, s);
    for (const x of [-120, -30, 70, 140]) { cyl(S, x, 16, 0, .4, 14, M.dark, 6); box(S, x - 2, 15, 14, 4, 2, .8, std(0xfff0c0, .3, 0, { emissive: 0xffe0a0, emissiveIntensity: 1.2 })); }
    car(S, -140, 30, 0, 0xb04a3a); car(S, -20, 32, 0, 0x4a6a9a); car(S, 110, 30, 0, 0xd8dce0);
    return { box: [-178, -102, 0, 356, 204, 110] };
  };

  // consumer devices, editorial scale: a laptop and a phone, screens lit (an AI chat window, generic UI)
  MODELS.devices = (S, o) => {
    seed(5);
    const ui = (w, h, kind) => T(canv(w * 8, h * 8, (g, W, H) => { g.fillStyle = '#f4f6f9'; g.fillRect(0, 0, W, H); g.fillStyle = '#20283a'; g.fillRect(0, 0, W, H * .1);
      const n = kind === 'phone' ? 4 : 5; for (let i = 0; i < n; i++) { const me = i % 2 === 1, bw = W * (me ? .5 : .72), x = me ? W - bw - W * .06 : W * .06, y = H * (.16 + i * .16);
        g.fillStyle = me ? '#2f7fd8' : '#e2e7ee'; g.beginPath(); g.roundRect(x, y, bw, H * .11, 10); g.fill();
        g.fillStyle = me ? 'rgba(255,255,255,.8)' : 'rgba(30,40,60,.45)'; for (let l = 0; l < 2; l++) g.fillRect(x + 12, y + 12 + l * 16, bw * (.7 - .25 * l) - 24, 7); }
      g.fillStyle = '#e2e7ee'; g.beginPath(); g.roundRect(W * .06, H * .88, W * .88, H * .08, 14); g.fill(); }));
    const scr = (w, h, k) => new THREE.MeshStandardMaterial({ map: ui(w, h, k), emissiveMap: ui(w, h, k), emissive: 0xffffff, emissiveIntensity: .75, roughness: .2 });
    const alu = std(0xb9c0c9, .32, .85);
    // laptop: base with keyboard, open lid
    const L = new THREE.Group(); S.add(L);
    const kb = T(canv(320, 220, (g, W, H) => { g.fillStyle = '#aeb5be'; g.fillRect(0, 0, W, H); g.fillStyle = '#1e2228'; for (let r = 0; r < 5; r++) for (let c = 0; c < 13; c++) g.fillRect(14 + c * 22.6, 12 + r * 22, 19, 18);
      g.fillStyle = '#9ca3ad'; g.fillRect(W * .35, H * .66, W * .3, H * .28); }));
    const base = sh(new THREE.Mesh(new THREE.BoxGeometry(46, 1.6, 32), [alu, alu, std(0xffffff, .4, .6, { map: kb }), alu, alu, alu])); base.position.set(0, .8, 0); L.add(base);
    const lid = new THREE.Group(); lid.position.set(0, 1.6, -16); lid.rotation.x = -.28; L.add(lid);
    const lb = sh(new THREE.Mesh(new THREE.BoxGeometry(46, 30, 1.1), [alu, alu, alu, alu, std(0x0b0d12, .2, .5), alu])); lb.position.set(0, 15, 0); lid.add(lb);
    const sc = new THREE.Mesh(new THREE.PlaneGeometry(42, 26), scr(42, 26, 'laptop')); sc.position.set(0, 15.5, .6); lid.add(sc);
    L.position.set(-14, 0, 0);
    // phone, standing slightly angled beside it
    const P = new THREE.Group(); S.add(P); P.position.set(30, 0, 8); P.rotation.y = -.25;
    const pb = sh(new THREE.Mesh(new THREE.BoxGeometry(9, 19, 1), std(0x1b1e24, .3, .6))); pb.position.set(0, 9.6, 0); P.add(pb); pb.rotation.x = -.18;
    const ps = new THREE.Mesh(new THREE.PlaneGeometry(8, 17), scr(8, 17, 'phone')); ps.position.set(0, 9.6, .52); ps.rotation.x = -.18; P.add(ps); ps.position.z = .52 + 9.6 * Math.sin(-.18) * -0;
    box(S, 24, 3, 0, 12, 10, .6, std(0x2a2e36, .6, .3));
    return { box: [-40, -20, 0, 84, 40, 40] };
  };

  // ── a single server rack (42U), individual 1U/2U servers with vented bezels and LEDs; door off. Cold-aisle side is +y.
  MODELS.rack = (S, o) => {
    seed(o.seed || 3);
    const w = 60, d = 50, h = 110;
    const frm = std(0x3a414c, .5, .35); box(S, 0, 0, 0, 2.5, d, h, frm); box(S, w - 2.5, 0, 0, 2.5, d, h, frm); box(S, 0, 0, h - 3, w, d, 3, frm); box(S, 0, 0, 0, w, d, 3, M.fan);
    blk(S, 2.5, 0, 3, w - 5, 1, h - 6, { o: M.dark });
    const face = (u, kind) => T(canv(512, Math.round(512 * (u * 2.4) / (w - 5)), (g, W, H) => {
      g.fillStyle = kind === 'sw' ? '#3a3f48' : '#4a505a'; g.fillRect(0, 0, W, H); g.fillStyle = '#8a929e'; g.fillRect(0, 0, 26, H); g.fillRect(W - 26, 0, 26, H);
      if (kind === 'sw') { for (let i = 0; i < 24; i++) { const x = 60 + i * 17; g.fillStyle = '#8d939c'; g.fillRect(x, H * .2, 14, H * .55); g.fillStyle = '#050607'; g.fillRect(x + 2, H * .26, 10, H * .4); } }
      else { g.fillStyle = '#0b0c0f'; for (let y = 6; y < H - 6; y += 7) for (let x = 40 + ((y / 7) % 2) * 3.5; x < W - 120; x += 7) { g.beginPath(); g.arc(x, y, 2.3, 0, 7); g.fill(); }
        g.fillStyle = '#d9dce2'; g.fillRect(W - 100, H * .3, 50, H * .2); g.fillStyle = 'rgba(255,255,255,.18)'; g.fillRect(30, 0, W - 60, 3); for (let k = 0; k < u; k++) { g.fillStyle = '#16181c'; g.fillRect(W - 112, 4 + k * H / u, 8, H / u - 8); } }
      g.fillStyle = 'rgba(255,255,255,.12)'; g.fillRect(0, 0, W, 2); g.fillStyle = 'rgba(0,0,0,.55)'; g.fillRect(0, H - 3, W, 3); }));
    let z = 6;
    const plan = o.plan || ['pw', 'pw', 'c', 'c', 'c', 'c', 'c', 'c', 'sw', 'sw', 'c', 'c', 'c', 'c', 'c', 'c', 'c', 'sw', 'c', 'c', 'c', 'c', 'pw'];
    for (const k of plan) {
      const u = k === 'sw' ? 1.6 : k === 'pw' ? 4.6 : 4.4, kind = k === 'sw' ? 'sw' : 'srv';
      const fm = new THREE.MeshStandardMaterial({ map: face(u / 2.4, kind), roughness: .55, metalness: .15 });
      blk(S, 3, 2, z, w - 6, d - 3, u - .25, { l: fm, o: M.dark });
      // LEDs: 2 per server at the right of the bezel (+y face)
      const led = rnd() < .88 ? M.ledG : (rnd() < .5 ? M.ledB : M.ledA);
      const l1 = new THREE.Mesh(new THREE.BoxGeometry(1.8, 1.1, .4), led); l1.position.set(w - 9, z + u * .55, d + .05); S.add(l1);
      if (kind === 'srv') { const l2 = new THREE.Mesh(new THREE.BoxGeometry(1.8, 1.1, .4), M.ledB); l2.position.set(w - 12, z + u * .55, d + .05); S.add(l2); }
      else for (let i = 0; i < 6; i++) { const l3 = new THREE.Mesh(new THREE.BoxGeometry(.6, .4, .3), rnd() < .8 ? M.ledG : M.ledA); l3.position.set(9 + i * 3.4, z + u * .9, d + .05); S.add(l3); }
      z += u;
    }
    // cable management at the right post, blue fibre bundles
    for (let k = 0; k < 4; k++) tube(S, [[w - 12 + k, d + .2, 40 + k * 6], [w - 4, d + 1.5, 46 + k * 6], [w - 3, d + 1.2, 90]], .45, k % 2 ? M.blue : M.dark, 24);
    // top: cable tray stub
    box(S, 8, 8, h, w - 16, 10, 2, M.yellow);
    return { box: [0, 0, 0, w, d, h + 2], anchors: { top: [w / 2, d / 2, h], front: [w / 2, d, h / 2] } };
  };

  // a data hall in cutaway (floor + back walls), raised perforated floor, overhead busway and yellow cable trays
  MODELS.hall = (S, o) => {
    const W = o.w || 620, D = o.d || 420;
    seed(9);
    blk(S, 0, 0, -10, W, D, 10, { t: (a, b) => faceMat((g, w, h, s) => { g.fillStyle = '#596270'; g.fillRect(0, 0, w, h);
      for (let x = 0; x < w; x += 12 * s) for (let y = 0; y < h; y += 12 * s) { g.fillStyle = ((x + y) / (12 * s)) % 3 === 0 ? '#4c5563' : '#566070'; g.fillRect(x + .4 * s, y + .4 * s, 11.2 * s, 11.2 * s);
        if (((x / (12 * s)) | 0) % 2 === 0) { g.fillStyle = 'rgba(0,0,0,.35)'; for (let i = 1; i < 6; i++) for (let j = 1; j < 6; j++) g.fillRect(x + i * 2 * s, y + j * 2 * s, .6 * s, .6 * s); } } }, a, b, { rough: .8 }),
      r: M.conc2, l: M.conc2, o: M.conc2 });
    // back walls (-y and -x), low, with clad texture so the hall reads as a building in cutaway
    blk(S, 0, -6, 0, W, 6, o.wh || 130, { l: (a, b) => faceMat(FAC.clad({ col: '#56627a', joint: 30 }), a, b, { metal: .4 }), t: M.white, o: M.dark });
    blk(S, -6, -6, 0, 6, D + 6, o.wh || 130, { r: (a, b) => faceMat(FAC.clad({ col: '#4a556a', joint: 30 }), a, b, { metal: .4 }), t: M.white, o: M.dark });
    // wall lights
    for (let x = 40; x < W; x += 120) box(S, x, -.6, 120, 30, .6, 2, new THREE.MeshBasicMaterial({ color: 0xeef4ff }));
    return { box: [-6, -6, -10, W + 6, D + 6, (o.wh || 130) + 10] };
  };

  // chiller plant: an air-cooled chiller (fan deck, coils, compressors) with supply (blue) and return (red) headers
  MODELS.chiller = (S, o) => {
    seed(13);
    const w = 150, d = 130, h = 70;
    box(S, -4, -4, 0, w + 8, d + 8, 3, M.conc2);
    blk(S, 0, 0, 3, w, d, h - 12, { r: (a, b) => faceMat(FAC.grille({ col: '#c9ced4' }), a, b, { metal: .5 }), l: (a, b) => faceMat(FAC.louvre({ col: '#c9ced4', bay: 25, top: 4, bot: 18 }), a, b, { metal: .5 }), t: M.roofU });
    for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) fanUnit(S, 25 + i * 50, 32 + j * 64, h - 9, 17);
    // compressor bay with access panels on the front
    for (let k = 0; k < 4; k++) box(S, 10 + k * 34, d - 1, 6, 28, 1.5, 14, M.white);
    // headers out of the left end, rising (anchors give the coolant path in Python)
    pipe(S, [[0, 40, 18], [-30, 40, 18], [-30, 40, 60]], 5, M.blue);
    pipe(S, [[0, 90, 24], [-18, 90, 24], [-18, 90, 64]], 5, M.red);
    for (const [y, c] of [[40, M.blue], [90, M.red]]) { const v = new THREE.Mesh(new THREE.TorusGeometry(5, 1.6, 8, 20), M.steel); v.position.set(-14, 21, y); v.rotation.y = Math.PI / 2; S.add(v); }
    // pumps on a skid
    for (const y of [30, 50, 80, 100]) { box(S, -46, y - 5, 0, 12, 10, 3, M.dark); hcyl(S, -44, y, 8, 4, 9, 'x', M.blue, 16); }
    return { box: [-50, -4, 0, w + 54, d + 8, h + 4], anchors: { sup: [-30, 40, 60], ret: [-18, 90, 64] } };
  };

  // transmission pylon: a lattice steel tower, three cross-arms, insulator strings; conductors attach at the strings
  MODELS.pylon = (S, o) => {
    const H = o.h || 150, B = 18, T0 = 4, st = M.steel, r = .9;
    const legs = [[-1, -1], [1, -1], [1, 1], [-1, 1]];
    const at = (z) => { const f = B - (B - T0) * Math.pow(z / H, .75); return f; };
    const P = (i, z) => [legs[i][0] * at(z), legs[i][1] * at(z), z];
    const levels = []; for (let z = 0; z <= H * .82; z += H / 14) levels.push(z);
    for (let i = 0; i < 4; i++) beam(S, P(i, 0), P(i, H * .82), r * 1.4, st);
    for (let k = 0; k < levels.length - 1; k++) for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; beam(S, P(i, levels[k]), P(j, levels[k + 1]), r, st); beam(S, P(j, levels[k]), P(i, levels[k + 1]), r, st); beam(S, P(i, levels[k + 1]), P(j, levels[k + 1]), r, st); }
    // peak
    const top = [0, 0, H]; for (let i = 0; i < 4; i++) beam(S, P(i, H * .82), top, r, st);
    // cross-arms at three heights, along x; insulator strings hang from the tips
    const arms = [], ARM = [[.6, 30], [.72, 24], [.82, 18]];
    for (const [f, L] of ARM) { const z = H * f, a = at(z);
      for (const sgn of [-1, 1]) { beam(S, [sgn * a, -a, z], [sgn * (a + L), 0, z], r, st); beam(S, [sgn * a, a, z], [sgn * (a + L), 0, z], r, st);
        beam(S, [sgn * a, -a, z + 7], [sgn * (a + L), 0, z], r, st); beam(S, [sgn * a, a, z + 7], [sgn * (a + L), 0, z], r, st);
        const tip = [sgn * (a + L - 1), 0, z]; for (let k = 0; k < 6; k++) cyl(S, tip[0], tip[1], z - 2 - k * 1.6, 1.4, .7, std(0x9fc4d8, .2, .1), 14);
        arms.push([tip[0], tip[1], z - 11]); } }
    // footings
    for (let i = 0; i < 4; i++) box(S, legs[i][0] * B - 2, legs[i][1] * B - 2, 0, 4, 4, 2, M.concrete);
    return { box: [-B - 34, -B, 0, 2 * (B + 34), 2 * B, H], anchors: { arms } };
  };

  // substation: two power transformers (radiator banks, bushings), a steel gantry with busbars, breakers, gravel yard, fence
  MODELS.substation = (S, o) => {
    seed(17);
    pad(S, -60, -50, 120, 100, { col: '#4a4943' });
    for (const [x, y] of [[-40, -30], [6, -30]]) {
      blk(S, x, y, 0, 30, 22, 20, { o: std(0x6e7a6a, .6, .4) });
      for (let k = 0; k < 7; k++) box(S, x + 2 + k * 4, y + 22, 2, 1.6, 6, 15, std(0x5e6a5c, .6, .4));
      box(S, x - 6, y + 2, 2, 6, 18, 15, std(0x5e6a5c, .6, .4));
      for (let k = 0; k < 3; k++) { cyl(S, x + 7 + k * 8, y + 8, 20, 1.4, 12, std(0x8a5236, .4, .1), 14); cyl(S, x + 7 + k * 8, y + 8, 32, .6, 4, M.steel, 8); }
      hcyl(S, x + 2, y + 4, 26, 3, 14, 'y', M.white, 16);
    }
    // gantry
    for (const x of [-50, 50]) { beam(S, [x, -44, 0], [x, -44, 44], 2, M.steel); beam(S, [x, -20, 0], [x, -20, 44], 2, M.steel); }
    beam(S, [-50, -44, 44], [50, -44, 44], 2, M.steel); beam(S, [-50, -20, 44], [50, -20, 44], 2, M.steel);
    for (let k = 0; k < 3; k++) beam(S, [-50, -38 + k * 8, 40], [50, -38 + k * 8, 40], .8, M.cop);
    // breakers
    for (let k = 0; k < 3; k++) { box(S, -30 + k * 24, 16, 0, 8, 8, 10, M.dark); cyl(S, -26 + k * 24, 20, 10, 1.2, 14, std(0x8a5236, .4, .1), 12); }
    fence(S, -60, 50, 60, 50, 7, 10); fence(S, 60, -50, 60, 50, 7, 10);
    return { box: [-62, -52, 0, 124, 104, 48], anchors: { in: [0, -32, 44] } };
  };


  // ── helpers for the later models ──
  // sawtooth (north-light) roof bay: vertical glazed face toward -x, slope down to +x; extruded along y
  function tooth(par, x, y, z, w, d, h, roofMat, glassMat) {
    const sp = new THREE.Shape(); sp.moveTo(0, 0); sp.lineTo(w, 0); sp.lineTo(w, h); sp.lineTo(0, 0);
    const m = sh(new THREE.Mesh(new THREE.ExtrudeGeometry(sp, { depth: d, bevelEnabled: false }), [roofMat, roofMat])); m.position.set(x, z, y); par.add(m);
    const gl = new THREE.Mesh(new THREE.PlaneGeometry(d - 2, h - 1.4), glassMat); gl.rotation.y = Math.PI / 2; gl.position.set(x + w + .05, z + h / 2, y + d / 2); par.add(gl); }
  // a drum microwave antenna (radome facing direction ang, radians in the ground plane) on a short arm
  function drum(par, x, y, z, r, ang) { const g = new THREE.Group(); g.position.set(x, z, y); g.rotation.y = ang; par.add(g);
    const b = sh(new THREE.Mesh(new THREE.CylinderGeometry(r, r, r * .7, 24), M.white)); b.rotation.z = Math.PI / 2; g.add(b);
    const f = new THREE.Mesh(new THREE.CircleGeometry(r * .96, 24), std(0xf0f0ea, .6, 0)); f.rotation.y = Math.PI / 2; f.position.x = r * .36; g.add(f); return g; }
  // a parabolic dish on a mast
  function dish(par, x, y, z, r, ang, tilt = .15) { const g = new THREE.Group(); g.position.set(x, z, y); g.rotation.y = ang; par.add(g);
    const d = sh(new THREE.Mesh(new THREE.SphereGeometry(r * 1.4, 24, 8, 0, Math.PI * 2, 0, .8), std(0xe8eaec, .45, .2, { side: THREE.DoubleSide })));
    d.rotation.z = -Math.PI / 2 + tilt; d.position.x = -r * .9; g.add(d);
    const arm = sh(new THREE.Mesh(new THREE.CylinderGeometry(r * .05, r * .05, r * 1.2, 6), M.steel)); arm.rotation.z = Math.PI / 2; arm.position.x = r * .15; g.add(arm); return g; }

  // data-centre hall unit (the cloud company's building type, used for campuses and construction sites).
  // opts.frame: 1 = finished; <1 = under construction (steel frame, slab, partial cladding)
  MODELS.dchall = (S, o) => {
    seed(o.seed || 61);
    const w = o.w || 130, d = o.d || 120, h = o.h || 60, fr = o.frame ?? 1;
    if (fr >= 1) {
      blk(S, 0, 0, 0, w, d, h, { r: (a, b) => faceMat(FAC.louvre({ col: '#c3c9d1', bay: 16, top: 4, bot: 5 }), a, b, { metal: .35, rough: .55 }),
        l: (a, b) => faceMat(FAC.clad({ col: '#c3c9d1', joint: 16 }), a, b, { metal: .35, rough: .55 }), t: (a, b) => faceMat(FAC.roof({ col: '#4e555f' }), a, b) });
      box(S, 0, d, h * .55, w, .4, 1.6, M.teal);
      const nx = Math.max(1, Math.floor((w - 8) / 16)), ny = Math.max(1, Math.floor((d - 8) / 16));
      for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) fanUnit(S, 8 + (i + .5) * (w - 16) / nx, 8 + (j + .5) * (d - 16) / ny, h, 5);
      // two generator containers at the +x end
      for (let k = 0; k < 2; k++) { blk(S, w + 4, 10 + k * 26, 0, 12, 20, 10, { r: (a, b) => faceMat(FAC.grille({ col: '#d8dce0' }), a, b), l: (a, b) => faceMat(FAC.clad({ col: '#e4e6e8', joint: 6 }), a, b), t: M.roofU });
        cyl(S, w + 10, 26 + k * 26, 10, 1.2, 8, M.dark, 10); }
      return { box: [0, 0, 0, w + 18, d, h + 6] };
    }
    // construction: slab, columns, perimeter beams, a part-clad wall, a stack of panels
    box(S, -2, -2, 0, w + 4, d + 4, 2, M.concrete);
    const cols = 5, rows = 4, hh = h * Math.min(1, .35 + fr);
    for (let i = 0; i <= cols; i++) for (let j = 0; j <= rows; j++) box(S, i * w / cols - 1, j * d / rows - 1, 2, 2, 2, hh, M.yellow);
    for (let i = 0; i <= cols; i++) box(S, i * w / cols - .8, 0, hh, 1.6, d, 2, M.steel);
    for (let j = 0; j <= rows; j++) box(S, 0, j * d / rows - .8, hh, w, 1.6, 2, M.steel);
    blk(S, 0, d - 1, 2, w * fr, 1, hh - 2, { l: (a, b) => faceMat(FAC.clad({ col: '#c3c9d1', joint: 16 }), a, b, { metal: .35 }), o: M.white });
    for (let k = 0; k < 5; k++) box(S, w + 6, 8, k * 1.4, 20, 34, 1.2, k % 2 ? M.white : std(0xb8c0ca, .5, .4));
    return { box: [-2, -2, 0, w + 30, d + 4, hh + 4] };
  };

  // tower crane: lattice mast, slewing unit and cab, jib with trolley and hook, counter-jib with concrete counterweights
  MODELS.crane = (S, o) => {
    const H = o.h || 260, J = o.jib || 200, C = 50, m = 5, Y = M.yellow;
    for (const [x, y] of [[-m, -m], [m, -m], [m, m], [-m, m]]) beam(S, [x, y, 0], [x, y, H], 1.4, Y);
    for (let z = 0; z < H; z += 10) { for (const [a, b] of [[[-m, -m], [m, -m]], [[m, -m], [m, m]], [[m, m], [-m, m]], [[-m, m], [-m, -m]]]) { beam(S, [...a, z], [...b, z + 10], .7, Y); beam(S, [...a, z + 10], [...b, z + 10], .7, Y); } }
    box(S, -8, -8, 0, 16, 16, 3, M.concrete);
    box(S, -7, -7, H, 14, 14, 6, Y); box(S, -6, 6, H + 2, 10, 8, 9, std(0xe8e2d6, .5, .2)); box(S, -5, 13.6, H + 4, 8, .4, 5, std(0x2a3a52, .1, .6));
    cyl(S, 0, 0, H + 6, 1.6, 34, Y, 8);
    // jib along +x (triangular lattice), counter-jib along -x
    const jb = (x0, x1, z0, step) => { for (let x = x0; x < x1; x += step) { beam(S, [x, -3, z0], [x + step, -3, z0], .9, Y); beam(S, [x, 3, z0], [x + step, 3, z0], .9, Y); beam(S, [x, 0, z0 + 6], [x + step, 0, z0 + 6], .9, Y);
      beam(S, [x, -3, z0], [x + step / 2, 0, z0 + 6], .5, Y); beam(S, [x + step, 3, z0], [x + step / 2, 0, z0 + 6], .5, Y); } };
    jb(6, J, H + 8, 10); jb(-C, -6, H + 8, 10);
    beam(S, [0, 0, H + 40], [J * .7, 0, H + 14], .5, M.steel); beam(S, [0, 0, H + 40], [-C + 4, 0, H + 14], .5, M.steel);
    for (let k = 0; k < 4; k++) box(S, -C + 2 + k * 5, -5, H + 2, 4.6, 10, 7, M.concrete);
    const tx = J * .8; box(S, tx - 3, -3, H + 5, 6, 6, 3, M.dark); beam(S, [tx, 0, H + 5], [tx, 0, H - 70], .3, M.dark); box(S, tx - 2, -2, H - 76, 4, 4, 6, std(0xd8402a, .5, .2));
    return { box: [-C - 4, -10, 0, J + C + 8, 20, H + 44], anchors: { hook: [tx, 0, H - 76], top: [0, 0, H] } };
  };

  // a large company headquarters (big tech, generic): podium + tower of glass with fins
  MODELS.hq = (S, o) => {
    seed(141);
    const cw = (a, b) => faceMat(FAC.curtain({ floor: 12, col: 7, lit: .7, base: 3, cap: 2, glass: '#1c3048' }), a, b, { rough: .12, metal: .6, ei: 1.3 });
    pad(S, -10, -10, 180, 160);
    blk(S, 0, 0, 0, 160, 140, 34, { r: cw, l: cw, t: (a, b) => faceMat(FAC.roof({ col: '#4a525c' }), a, b) });
    box(S, -2, -2, 34, 164, 144, 2, M.white);
    blk(S, 30, 20, 36, 100, 90, 134, { r: cw, l: cw, t: M.roofU });
    for (let x = 34; x < 130; x += 12) box(S, x, 110, 40, 1, 3, 128, M.white);
    for (let y = 24; y < 110; y += 12) box(S, 130, y, 40, 3, 1, 128, M.white);
    for (let i = 0; i < 3; i++) fanUnit(S, 50 + i * 30, 60, 170, 6);
    tree(S, 150, 150); tree(S, 10, 150, .9);
    return { box: [-12, -12, 0, 184, 164, 182] };
  };

  // the telecom equipment maker, c. 2000 (generic; no brand): a brick-and-glass headquarters, a manufacturing hall with
  // a north-light sawtooth roof, a loading dock with trucks and wrapped equipment cabinets, and a lattice radio-test tower
  MODELS.telecom = (S, o) => {
    seed(171);
    pad(S, -150, -86, 300, 176, { lines: [[0, 160, 300, 160]] });
    // manufacturing hall (sawtooth)
    blk(S, -130, -74, 0, 190, 120, 34, { r: (a, b) => faceMat(FAC.brick({ col: '#7e4a36', floor: 34, ww: 10, pitch: 18, lit: .5, base: 6, cap: 6 }), a, b, { ei: 1.2 }),
      l: (a, b) => faceMat(FAC.brick({ col: '#7e4a36', floor: 34, ww: 10, pitch: 18, lit: .5, base: 6, cap: 6 }), a, b, { ei: 1.2 }), t: M.dark });
    const rf = std(0x6a7078, .6, .4), gl = new THREE.MeshStandardMaterial({ color: 0x2a3a4e, emissive: 0xffd9a0, emissiveIntensity: .55, roughness: .2 });
    for (let k = 0; k < 9; k++) tooth(S, -130 + k * 21.1, -74, 34, 21.1, 120, 14, rf, gl);
    // loading dock: roller doors on the front face, a canopy, trucks
    for (let k = 0; k < 5; k++) box(S, -116 + k * 30, 45.6, 0, 20, .6, 18, std(0x8a929c, .5, .5));
    box(S, -124, 46, 20, 150, 10, 1.4, M.white);
    const truck = (x, y) => { box(S, x, y, 1, 18, 9, 11, M.white); box(S, x + 18.5, y + .5, 1, 6, 8, 8, std(0xc0392b, .45, .3)); box(S, x + 20, y + .4, 6, 4, 8.2, 2.4, std(0x1a2230, .1, .6)); for (const dx of [3, 13, 21]) { hcyl(S, x + dx, y - .2, 1.6, 1.6, 9.4, 'y', M.fan, 12); } };
    truck(-108, 58); truck(-60, 58);
    // pallets of wrapped equipment cabinets
    for (let k = 0; k < 6; k++) { const x = -20 + (k % 3) * 12, y = 52 + Math.floor(k / 3) * 12; box(S, x, y, 0, 9, 9, 1.2, M.wood);
      box(S, x + .5, y + .5, 1.2, 8, 8, 16, std(0x9aa4b0, .25, .2, { transparent: true, opacity: .92 })); box(S, x + 1, y + 8.6, 4, 7, .3, 10, std(0x3a4250, .5, .5)); }
    // headquarters: four floors, brick with dark ribbon glazing, a glass entrance atrium
    const hqf = (a, b) => faceMat(FAC.brick({ col: '#8a5640', floor: 13, ww: 9, pitch: 11, lit: .65, base: 5, cap: 4 }), a, b, { ei: 1.3 });
    blk(S, 70, -60, 0, 70, 100, 56, { r: hqf, l: hqf, t: (a, b) => faceMat(FAC.roof({}), a, b) }); parapet(S, 70, -60, 56, 70, 100, 2.4, std(0xc9bfae, .8, 0));
    const at = (a, b) => faceMat(FAC.curtain({ floor: 14, col: 5, lit: .8, base: 0, cap: 0, glass: '#2a4058' }), a, b, { rough: .1, metal: .5 });
    blk(S, 140, -10, 0, 12, 30, 40, { r: at, l: at, t: M.white });
    fanUnit(S, 90, -40, 56, 5); fanUnit(S, 116, -40, 56, 5);
    // radio test tower with drum antennas
    const H = 120, mm = 4; for (const [x, y] of [[-mm, -mm], [mm, -mm], [mm, mm], [-mm, mm]]) beam(S, [-140 + x, -60 + y, 0], [-140 + x * .5, -60 + y * .5, H], 1, M.white);
    for (let z = 0; z < H; z += 12) { const f = 1 - z / H * .5, f2 = 1 - (z + 12) / H * .5; beam(S, [-140 - mm * f, -60 - mm * f, z], [-140 + mm * f2, -60 - mm * f2, z + 12], .5, std(0xd8402a, .5, .2)); beam(S, [-140 + mm * f, -60 + mm * f, z], [-140 - mm * f2, -60 + mm * f2, z + 12], .5, M.white); }
    drum(S, -136, -56, 90, 4, -.6); drum(S, -144, -58, 104, 3.4, .5); drum(S, -138, -62, 76, 3.4, 2.4);
    car(S, 120, 66, 0, 0x5a6a80); car(S, 132, 66, 0, 0x9aa4b0); tree(S, 150, 50); tree(S, 60, 66, .9);
    return { box: [-152, -88, 0, 304, 180, 130] };
  };

  // a small office building leased by a start-up telecom carrier, c. 2000: rooftop fixed-wireless antennas (dishes on
  // short masts) and an equipment shelter. opts: floors, col, lit (0 = closed, dark), seed
  MODELS.clec = (S, o) => {
    seed(o.seed || 201);
    const fl = o.floors || 3, h = fl * 13 + 4, w = o.w || 90, d = o.d || 70, lit = o.lit ?? .7;
    pad(S, -8, -8, w + 16, d + 22);
    const wall = (a, b) => (o.glass ? faceMat(FAC.curtain({ floor: 13, col: 8, lit, base: 4, cap: 0, glass: '#22384e' }), a, b, { rough: .15, metal: .5, ei: 1.3 })
      : faceMat(FAC.brick({ col: o.col || '#9a7a5a', floor: 13, ww: 7, pitch: 11, lit, base: 4, cap: 0 }), a, b, { ei: 1.3 }));
    blk(S, 0, 0, 0, w, d, h, { r: wall, l: wall, t: (a, b) => faceMat(FAC.roof({}), a, b) }); parapet(S, 0, 0, h, w, d, 2.2, std(0xc9c2b4, .8, 0));
    box(S, w * .3, d - .2, 0, 14, 4, 9, std(0x2a3442, .2, .5)); box(S, w * .3 - 2, d, 9, 18, 6, 1, M.white);
    box(S, 10, 10, h, 22, 16, 9, std(0xd8dce0, .6, .2));
    for (const [x, y, a] of [[w - 12, 12, -.4], [w - 14, d - 14, .5], [w * .5, 8, -1.2]]) { cyl(S, x, y, h, .7, 14, M.steel, 8); dish(S, x, y, h + 12, 3.6, a); }
    cyl(S, 40, 20, h, .5, 24, M.steel, 6);
    car(S, w + 2, d + 6, 0, 0x7a8aa0);
    return { box: [-10, -10, 0, w + 20, d + 26, h + 34] };
  };

  // a dot-com era office building (Act 1): stone base, blue-green glass, entrance canopy, a blank rooftop sign frame.
  // opts.lit: fraction of windows lit; with the same seed, lowering it only turns windows off (states crossfade)
  MODELS.office2000 = (S, o) => {
    seed(o.seed || 251);
    const lit = o.lit ?? .85, w = 120, d = 80, h = 104;
    pad(S, -10, -10, w + 20, d + 34);
    const cw = (a, b) => faceMat(FAC.curtain({ floor: 14, col: 8, lit, base: 12, cap: 4, glass: '#1d3a48', frame: '#c4ccd4', baseCol: '#8a8478', warm: '#ffe0a8' }), a, b, { rough: .12, metal: .55, ei: 1.5 });
    blk(S, 0, 0, 0, w, d, h, { r: cw, l: cw, t: (a, b) => faceMat(FAC.roof({}), a, b) }); box(S, -1.5, -1.5, h, w + 3, d + 3, 2.4, std(0xc9c2b4, .7, .1));
    // entrance: glass doors + canopy on the +y face
    box(S, w * .42, d - .1, 0, 22, .8, 10, std(0x1a2a38, .1, .6)); box(S, w * .4, d, 11, 28, 10, 1.4, M.white);
    for (const x of [w * .4 + 1, w * .4 + 27]) cyl(S, x, d + 9, 0, .5, 11, M.steel, 8);
    // rooftop: sign frame (blank, no brand), plant
    for (const x of [20, 60]) box(S, x, d - 8, h + 2.4, 1.2, 1.2, 14, M.steel); box(S, 16, d - 8, h + 10, 48, 1.4, 12, std(0x2a3442, .5, .3));
    fanUnit(S, 90, 20, h + 2.4, 6); box(S, 70, 40, h + 2.4, 16, 12, 8, std(0xc9ced4, .6, .3));
    tree(S, w + 6, d + 10); tree(S, -4, d + 14, .9); car(S, 20, d + 18, 0, 0x5a6a80); car(S, 40, d + 18, 0, 0xb04a3a);
    return { box: [-12, -12, 0, w + 24, d + 36, h + 30], anchors: { door: [w * .4 + 14, d, 10] } };
  };


  // a single small building for the growing high street: house (gable) or corner shop
  MODELS.house = (S, o) => {
    seed(o.seed || 300);
    pad(S, -4, -4, 68, 70);
    if (o.shop) { const sw = (a, b) => faceMat(FAC.shop({ col: o.col || '#d9cdb4', band: o.band || '#7a3a5a', upper: true }), a, b, { ei: 1.5 });
      blk(S, 0, 0, 0, 60, 46, 34, { r: sw, l: sw, t: M.dark }); box(S, -2, -2, 34, 64, 50, 1.8, std(0xe8e2d6, .7, 0));
      const aw = sh(new THREE.Mesh(new THREE.BoxGeometry(56, .6, 6), std(o.aw || 0x7a3a5a, .7, 0))); aw.position.set(30, 20, 49); aw.rotation.x = .35; S.add(aw); }
    else gable(S, 0, 0, 56, 40, 22, 14, (a, b) => faceMat(FAC.house({ col: o.col || '#cdb89a', two: true, door: true, lit: .6 }), a, b), o.roof || 0x5a3a32);
    tree(S, 62, 58, .8);
    return { box: [-6, -6, 0, 76, 76, 50] };
  };

  // a processor on its board (generic accelerator; no brand): PCB with traces, VRM inductors and capacitors, an
  // organic substrate, a silicon die with a 4×4 grid of compute tiles (lit by the shot in SVG), four HBM stacks
  MODELS.processor = (S, o) => {
    seed(19);
    const pcb = T(canv(1400, 1400, (g, W, H) => { g.fillStyle = '#0f3a2a'; g.fillRect(0, 0, W, H); g.strokeStyle = 'rgba(210,180,100,.45)'; g.lineWidth = 2.2;
      for (let i = 0; i < 520; i++) { const x = Math.round(rnd() * 70) * 20, y = Math.round(rnd() * 70) * 20, L = 40 + rnd() * 220; g.beginPath(); g.moveTo(x, y);
        if (rnd() < .5) { g.lineTo(x + L, y); g.lineTo(x + L + 20, y + 20); } else { g.lineTo(x, y + L); g.lineTo(x + 20, y + L + 20); } g.stroke(); }
      g.fillStyle = '#d8b860'; for (let i = 0; i < 300; i++) { g.beginPath(); g.arc(rnd() * W, rnd() * H, 3, 0, 7); g.fill(); }
      g.fillStyle = 'rgba(255,255,255,.75)'; g.font = 'bold 26px monospace'; for (let i = 0; i < 12; i++) g.fillText(['C' , 'R', 'L', 'U'][i % 4] + Math.floor(rnd() * 900), rnd() * W, rnd() * H); }));
    blk(S, -40, -40, 0, 420, 420, 6, { t: new THREE.MeshStandardMaterial({ map: pcb, roughness: .5, metalness: .2 }), o: std(0x0c2a1e, .6, .1) });
    for (const [x, y] of [[-25, -25], [365, -25], [-25, 365], [365, 365]]) cyl(S, x, y, 6, 6, .4, M.steel, 20);
    // VRM: inductors (grey cubes with a dot) and capacitor cans along two edges
    for (let k = 0; k < 9; k++) { box(S, -26, 10 + k * 36, 6, 18, 18, 10, std(0x4a4e56, .5, .5)); cyl(S, 0, 19 + k * 36, 6, 4.4, 12, std(0x8a8f98, .3, .8), 18); cyl(S, 0, 19 + k * 36, 18, 4.4, .6, std(0x2a2e36, .5, .3), 18);
      box(S, 10 + k * 36, -26, 6, 18, 18, 10, std(0x4a4e56, .5, .5)); cyl(S, 19 + k * 36, 0, 6, 4.4, 12, std(0x8a8f98, .3, .8), 18); }
    for (let k = 0; k < 24; k++) box(S, 300 + (k % 6) * 10, 300 + Math.floor(k / 6) * 12, 6, 6, 3, 2, std(0xc9a46a, .5, .3));
    // connectors on the far edge
    box(S, 60, 372, 6, 220, 10, 8, std(0x1a1d22, .5, .3)); for (let k = 0; k < 40; k++) box(S, 64 + k * 5.4, 371, 9, 2.6, 1, 4, M.cop);
    // substrate + die + HBM
    blk(S, 60, 60, 6, 220, 220, 6, { t: std(0x6a4a2a, .55, .15), o: std(0x4a3420, .6, .1) });
    for (let k = 0; k < 60; k++) box(S, 64 + (k % 30) * 7, k < 30 ? 64 : 270, 12, 3, 4, 1.2, std(0xc9a46a, .5, .3));
    const die = T(canv(1024, 1024, (g, W, H) => { g.fillStyle = '#2a3446'; g.fillRect(0, 0, W, H);
      for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { const x = 12 + i * 250, y = 12 + j * 250; const gr = g.createLinearGradient(x, y, x + 226, y + 226); gr.addColorStop(0, '#5a6a8a'); gr.addColorStop(1, '#3a4660'); g.fillStyle = gr; g.fillRect(x, y, 226, 226);
        g.strokeStyle = 'rgba(160,190,230,.35)'; g.lineWidth = 2; for (let k = 1; k < 8; k++) { g.beginPath(); g.moveTo(x + k * 28, y + 6); g.lineTo(x + k * 28, y + 220); g.stroke(); g.beginPath(); g.moveTo(x + 6, y + k * 28); g.lineTo(x + 220, y + k * 28); g.stroke(); }
        g.fillStyle = 'rgba(200,220,255,.25)'; g.fillRect(x + 20, y + 20, 80, 60); }
      const sh = g.createLinearGradient(0, 0, W, H); sh.addColorStop(0, 'rgba(255,255,255,.18)'); sh.addColorStop(.5, 'rgba(255,255,255,0)'); sh.addColorStop(1, 'rgba(255,255,255,.08)'); g.fillStyle = sh; g.fillRect(0, 0, W, H); }));
    blk(S, 88, 88, 12, 164, 164, 3, { t: new THREE.MeshStandardMaterial({ map: die, roughness: .18, metalness: .7 }), o: std(0x8a96a8, .2, .8) });
    for (const [x, y, w, d] of [[64, 96, 20, 66], [64, 178, 20, 66], [256, 96, 20, 66], [256, 178, 20, 66]]) {
      blk(S, x, y, 12, w, d, 6, { t: std(0x9aa3ae, .25, .85), o: std(0x5a6270, .3, .7) }); for (let k = 1; k < 5; k++) box(S, x - .1, y + d, 12 + k * 1.2, w + .2, .1, .15, M.dark); }
    return { box: [-42, -42, 0, 424, 424, 30], anchors: { die: [88, 88, 15] } };
  };
  // a lender (generic bank; no brand): a stone hall on a stepped podium, a portico of columns on the +y face with an
  // entablature and pediment, tall lit windows on the +x side, a flat roof with plant. opts.lit 0..1 (windows)
  MODELS.bank = (S, o) => {
    seed(o.seed || 77);
    const stone = std(0xd8d0c0, .8, 0), stone2 = std(0xc4baa6, .85, 0);
    const wall = (a, b) => faceMat(FAC.brick({ col: '#cfc6b4', floor: 30, ww: 8, pitch: 16, base: 6, cap: 6, lit: o.lit ?? .75, warm: '#ffe2a8' }), a, b, { ei: 1.4 });
    pad(S, -14, -14, 148, 150);
    for (let k = 0; k < 3; k++) box(S, -6 + k * 2, -6 + k * 2, k * 2, 132 - k * 4, 134 - k * 4, 2, k % 2 ? stone2 : stone);
    blk(S, 6, 6, 6, 108, 84, 62, { r: wall, l: wall, t: M.roofU });
    box(S, 4, 4, 68, 112, 88, 4, stone); box(S, 2, 2, 72, 116, 92, 2.4, stone2);
    // portico on the +y face: 6 columns with bases and capitals, entablature, pediment
    const y0 = 92, y1 = 118;
    for (let i = 0; i < 6; i++) { const x = 14 + i * 18.4; cyl(S, x, y1 - 5, 6, 3.6, 2, stone2, 20); cyl(S, x, y1 - 5, 8, 2.9, 54, stone, 20, 2.6); box(S, x - 4, y1 - 9, 62, 8, 8, 2.4, stone2); }
    box(S, 6, y0, 64.4, 108, y1 - y0, 7, stone); box(S, 4, y0 - 2, 71.4, 112, y1 - y0 + 4, 2, stone2);
    const tri = new THREE.Shape(); tri.moveTo(0, 0); tri.lineTo(112, 0); tri.lineTo(56, 18); tri.lineTo(0, 0);
    const ped = sh(new THREE.Mesh(new THREE.ExtrudeGeometry(tri, { depth: y1 - y0 + 4, bevelEnabled: false }), [stone, stone2])); ped.position.set(4, 73.4, y0 - 2); S.add(ped);
    // doors behind the columns
    const door = new THREE.Mesh(new THREE.PlaneGeometry(16, 30), new THREE.MeshStandardMaterial({ color: 0x3a2a1a, emissive: 0xffc070, emissiveIntensity: .35 * (o.lit ?? .75) }));
    door.position.set(60, 21, 90.05); S.add(door);
    for (let i = 0; i < 3; i++) fanUnit(S, 30 + i * 28, 40, 74.4, 5);
    tree(S, -8, 128, .9); tree(S, 130, 128, .9);
    return { box: [-16, -16, 0, 152, 154, 96], anchors: { door: [60, 120, 4], roof: [60, 45, 92] } };
  };

  // a passenger train (generic, no livery): a locomotive and opts.n carriages on a short length of track along +x.
  // opts.full 0..1 lights the carriage windows (a busy line) or leaves them dark; opts.rust weathers the stock.
  MODELS.train = (S, o) => {
    seed(o.seed || 9);
    const n = o.n ?? 3, L = 46, gap = 2, len = 40 + n * (L + gap), rust = o.rust || 0;
    // track: ballast, sleepers, two rails
    const tx0 = -n * (L + gap) - 10, tl = n * (L + gap) + 62;
    if (!o.notrack) { box(S, tx0, -6, -1, tl, 22, 1.4, std(rust ? 0x5a5048 : 0x6a6660, .95, 0));
      for (let x = tx0 + 2; x < tx0 + tl - 2; x += 4) box(S, x, -3, .4, 1.6, 16, .9, std(rust ? 0x4a3628 : 0x3e3a36, .9, 0));
      for (const y of [1, 9]) box(S, tx0, y, 1.3, tl, .9, 1.1, rust ? M.rust : M.steel); }
    const body = std(rust ? 0x6e6458 : (o.col || 0x2f5a8a), .45, .35), roof = std(rust ? 0x5a4a3a : 0xb8bfc8, .5, .5), band = std(rust ? 0x6a5040 : 0xe8e2d6, .5, .1);
    const glass = (lit) => new THREE.MeshStandardMaterial({ color: 0x1a2432, roughness: .15, metalness: .5, emissive: lit ? 0xffd9a0 : 0x000000, emissiveIntensity: lit ? 1.1 : 0 });
    // locomotive
    blk(S, 0, 0, 2.4, 38, 10, 12, { o: body }); box(S, 0, 0, 14.4, 38, 10, 1.4, roof);
    const nose = sh(new THREE.Mesh(new THREE.CylinderGeometry(5, 5, 10, 16, 1, false, 0, Math.PI), body)); nose.rotation.x = Math.PI / 2; nose.rotation.z = -Math.PI / 2; nose.position.set(38, 8.4, 5); S.add(nose);
    box(S, 30, -.05, 9, 7, .2, 4, glass(true)); box(S, 0, 10.05, 6, 38, .3, 1.4, band); box(S, 0, -.35, 6, 38, .3, 1.4, band);
    for (let x = 4; x < 28; x += 6) box(S, x, -.08, 10, 3.6, .2, 2.4, M.fan);
    // carriages
    for (let k = 0; k < n; k++) { const x0 = -(k + 1) * (L + gap);
      blk(S, x0, 0, 2.4, L, 10, 12.4, { o: body }); box(S, x0 + .6, .4, 14.8, L - 1.2, 9.2, 1.6, roof); box(S, x0, 10.05, 6, L, .3, 1.2, band); box(S, x0, -.35, 6, L, .3, 1.2, band);
      for (let w = 0; w < 7; w++) { const lit = rnd() < (o.full ?? .8); const gx = x0 + 3 + w * 6.2; box(S, gx, 10.08, 8, 4.6, .2, 4, glass(lit)); box(S, gx, -.28, 8, 4.6, .2, 4, glass(lit)); }
      for (const wx of [x0 + 6, x0 + L - 6]) for (const y of [1, 9]) hcyl(S, wx, y - .6, 2.6, 2.2, 1.2, 'y', M.dark, 16); }
    for (const wx of [6, 30]) for (const y of [1, 9]) hcyl(S, wx, y - .6, 2.6, 2.2, 1.2, 'y', M.dark, 16);
    return { box: [tx0 - 2, -8, 0, tl + 4, 26, 20] };
  };

  return { K, MODELS, M, seed };
})();

// ── page entry: build a model, frame it with the exact iso camera and render once ───────────────────────────────────
window.renderPlate = (name, opts, view) => {
  const { w, h, ox, oy, zoom } = view;
  const cv = document.getElementById('c');
  const R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, alpha: true, preserveDrawingBuffer: true });
  R.setPixelRatio(window.devicePixelRatio || 1); R.setSize(w, h, false); cv.style.width = w + 'px'; cv.style.height = h + 'px';
  R.setClearColor(0x000000, 0); R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = opts.exposure || 1.05;
  R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  const S = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(R), es = new THREE.Scene();
  es.add(new THREE.Mesh(new THREE.BoxGeometry(100, 100, 100), new THREE.MeshBasicMaterial({ color: 0x0b1222, side: THREE.BackSide })));
  [[0xcfe0ff, 0, 40, 0, 60, 10], [0x7aa0e0, -40, 10, -30, 30, 20], [0xffe2b8, 30, 20, 40, 20, 14]].forEach(([c, x, y, z, ww, hh]) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(ww, hh), new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); es.add(m); });
  S.environment = pm.fromScene(es, .04).texture;
  const info = ST3.MODELS[name](S, opts) || {};
  const [bx, by, bz, bw, bd, bh] = info.box || [-200, -200, 0, 400, 400, 200];
  const cx = bx + bw / 2, cz = by + bd / 2, span = Math.max(bw, bd, bh) * 1.6;
  // lights: cool hemisphere fill, warm key from the upper left (iso +y side, as act2.Iso shades), blue rim from behind
  S.add(new THREE.HemisphereLight(0xb8ccff, 0x1a1f2a, opts.hemi ?? 1.1));
  const key = new THREE.DirectionalLight(0xfff1dc, opts.key ?? 3.2); key.position.set(cx - .55 * span, span * 1.25, cz + .9 * span); key.target.position.set(cx, 0, cz);
  key.castShadow = true; key.shadow.mapSize.set(4096, 4096); const sc = key.shadow.camera; sc.left = -span; sc.right = span; sc.top = span; sc.bottom = -span; sc.near = 1; sc.far = span * 5;
  key.shadow.bias = -.0004; key.shadow.normalBias = .4; key.shadow.radius = 3; S.add(key, key.target);
  const rim = new THREE.DirectionalLight(0x8fb4ff, opts.rim ?? 1.6); rim.position.set(cx - span, span * .6, cz - span); S.add(rim);
  const fill = new THREE.DirectionalLight(0xc8d6ff, opts.fill ?? .55); fill.position.set(cx + span, span * .5, cz + .2 * span); S.add(fill);
  // shadow catcher on the ground: contact shadows on a transparent plate
  if (opts.ground !== false) { const g = new THREE.Mesh(new THREE.PlaneGeometry(span * 4, span * 4), new THREE.ShadowMaterial({ opacity: opts.shadow ?? .55 }));
    g.rotation.x = -Math.PI / 2; g.position.set(cx, -.05, cz); g.receiveShadow = true; S.add(g); }
  // exact isometric orthographic camera: world origin at pixel (ox, oy), zoom·K px per unit
  const k = ST3.K * zoom;
  const cam = new THREE.OrthographicCamera(-ox / k, (w - ox) / k, oy / k, -(h - oy) / k, -5000, 5000);
  cam.position.set(1000, 1000, 1000); cam.up.set(0, 1, 0); cam.lookAt(0, 0, 0); cam.updateProjectionMatrix();
  R.render(S, cam);
  window.__done = true;
};
