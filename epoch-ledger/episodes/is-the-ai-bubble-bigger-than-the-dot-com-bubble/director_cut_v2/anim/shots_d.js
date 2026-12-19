// Sequence D — "The Page and the Dawn" (1374.52–1394.75 s). D1 the 1999 page on the 2002 newspaper, its corner lifting
// in a shaft of light; D2 one continuous move: the page lifts off the desk, turns to us and becomes a sheet in the air
// over the valley from Sequence A at sunrise; D3 the sheet dissolves into the sun and the series title fades up.
// The desk is HTML (as in the approved D1); the valley is the storyboard world; the sheet is its own pass on top.
(() => {
  const { V, ramp, sm, lerp, clamp, camPath } = AN; const S = window.SHOTS;
  const REC = 'Fictional 1999 brokerage page · Nasdaq fall from daily closes (DATA)';
  const TH = 1381.0;                                   // the CSS page hands over to the 3D sheet, square to camera
  const PG = { cx: 960, cy: 470, w: 1300 };            // …at this screen box
  const D_CSS = `.dk{position:absolute;inset:0;overflow:hidden}
.dk .desk{position:absolute;inset:0;background:radial-gradient(ellipse 70% 60% at 60% 40%,#4a3426,#1a120c 70%,#080504)}
.dk .grain{position:absolute;inset:0;opacity:.35;background:repeating-linear-gradient(93deg,rgba(0,0,0,.18) 0 2px,rgba(0,0,0,0) 2px 9px),repeating-linear-gradient(91deg,rgba(255,220,170,.05) 0 1px,rgba(0,0,0,0) 1px 23px)}
.dk .stage{position:absolute;left:0;top:0;width:1920px;height:1080px;perspective:1800px}
.dk .push{position:absolute;inset:0;transform-origin:960px 540px;transform-style:preserve-3d}
.dk .plane{position:absolute;left:180px;top:90px;width:1580px;transform-style:preserve-3d}
.dk .shaft{position:absolute;inset:0;pointer-events:none;mix-blend-mode:screen}
.dk .vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 120% 90% at 50% 50%,rgba(0,0,0,0) 45%,rgba(0,0,0,.65) 100%)}`;

  // ── the sheet: a page that bends like paper (the storyboard's sheet curve, animated) ─────────────────────────────
  function sheetGeo() { const g = new THREE.PlaneGeometry(2.6, 1, 48, 20); g.userData.base = g.attributes.position.array.slice(); return g; }
  function bendSheet(g, bend, ripple) { const p = g.attributes.position, b = g.userData.base;
    for (let i = 0; i < p.count; i++) { const x = b[i * 3], y = b[i * 3 + 1];
      p.setZ(i, bend * (Math.sin(x * 1.2) * .22 + Math.pow(Math.max(0, x - .4), 2) * .35 + Math.pow(Math.max(0, y - .1), 2) * .2 * Math.max(0, x)) + ripple * Math.sin(x * 2.4 + y * 1.1) * .05); }
    p.needsUpdate = true; g.computeVertexNormals(); }
  // sheet keys in screen terms: [t, centre x, centre y, width px, yaw, pitch, roll, bend]
  const SK = [[TH, PG.cx, PG.cy, PG.w, 0, 0, 0, 0], [1383.4, 650, 600, 1120, .42, -.1, -.1, .9], [1386.0, 720, 520, 980, .34, -.06, -.05, .8], [1388.0, 780, 430, 760, .26, -.1, 0, .7]];
  const FOV = 40, DZ = 10, HT = DZ * Math.tan(FOV / 2 * Math.PI / 180);   // the sheet camera: half-height of view at the sheet's depth
  function sheetPose(t) { let i = 0; while (i < SK.length - 2 && t > SK[i + 1][0]) i++; const a = SK[i], b = SK[i + 1]; const k = clamp((t - a[0]) / (b[0] - a[0]));
    // Hermite through the keys: eased out of the hand-over (zero velocity), Catmull-Rom tangents inside
    const tan = (j, c) => (j <= 0 || j >= SK.length - 1) ? 0 : (SK[j + 1][c] - SK[j - 1][c]) / (SK[j + 1][0] - SK[j - 1][0]);
    const h = b[0] - a[0], k2 = k * k, k3 = k2 * k; const o = [];
    for (let c = 1; c < 8; c++) o.push((2 * k3 - 3 * k2 + 1) * a[c] + (k3 - 2 * k2 + k) * tan(i, c) * h + (-2 * k3 + 3 * k2) * b[c] + (k3 - k2) * (i + 1 === SK.length - 1 ? 0 : tan(i + 1, c)) * h);
    return o; }

  S.D = { t0: 1374.5, t1: 1394.75, preset: 'dawn', kind: 'RECREATION', badge: REC, clear: 260,
    badges: [[0, 'RECREATION', REC], [1389.3, '', '']],
    async build(w) { const A = window.BASSETS; const SC = w.S;
      // the valley from Sequence A, at sunrise
      SB.valley(w, { money: false, townGlow: 50, mistOp: .16 });
      SB.aimShadow(w, V(0, 0, -1100), 2400, V(-.3, .24, -1));
      SB.mist(w, 90, -200, -1400, 1400, .1, 12, 0xffd0b0);
      const sun = [SB.glow(SC, V(0, 0, 0), 0xfff0d0, 1500, 1), SB.glow(SC, V(0, 0, 0), 0xffb070, 4800, .55), SB.glow(SC, V(0, 0, 0), 0xff8a60, 10500, .25)];
      const hemi = []; SC.traverse(o => { if (o.isHemisphereLight) hemi.push([o, o.intensity]); });
      // the sheet, rendered in its own pass over the valley with its own camera (screen-placed)
      const img = new Image(); img.src = A.pageData; await img.decode(); const tex = new THREE.Texture(img); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; tex.needsUpdate = true;
      const S2 = new THREE.Scene(), C2 = new THREE.PerspectiveCamera(FOV, 16 / 9, .1, 100); const geo = sheetGeo();
      const mat = new THREE.MeshStandardMaterial({ map: tex, roughness: .8, side: THREE.DoubleSide, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: .5, transparent: true });
      const sh = new THREE.Mesh(geo, mat); S2.add(sh); S2.add(new THREE.AmbientLight(0xffe6cc, .55)); const key = new THREE.DirectionalLight(0xffd2a0, 1.6); key.position.set(-3, 2, 4); S2.add(key);
      const rim = new THREE.DirectionalLight(0xffb070, 1.2); rim.position.set(-6, 3, -4); S2.add(rim);
      w.post = () => { if (!sh.visible) return; const R = w.R; R.autoClear = false; R.clearDepth(); R.render(S2, C2); R.autoClear = true; };
      // the desk (D1), in HTML over the canvas
      const st = document.createElement('style'); st.textContent = D_CSS; document.head.appendChild(st);
      const root = document.createElement('div'); root.className = 'dk';
      const pageHTML = `<img src="${A.page}" id="pimg" style="position:absolute;left:0;top:0;width:1240px;filter:sepia(.35) brightness(.95)"/>
        <div id="flap" style="position:absolute;left:880px;top:0;width:360px;height:478px;transform-origin:0 50%;background:url(${A.page}) -880px 0/1240px auto;filter:sepia(.35) brightness(1.08)"></div>`;
      root.innerHTML = `<div id="dbg"><div class="desk"></div><div class="grain"></div><div class="stage"><div class="push" id="dpush"><div class="plane" style="transform:rotateX(38deg) rotateZ(-4deg)">
          <img src="${A.paper}" style="position:absolute;left:0;top:0;width:1500px;filter:sepia(.25) brightness(.85);box-shadow:0 40px 90px rgba(0,0,0,.7)"/>
          <div id="pshadow" style="position:absolute;left:180px;top:250px;width:1240px;height:478px;background:rgba(0,0,0,.55);filter:blur(14px)"></div></div></div></div></div>
        <div class="stage" id="pstage"><div class="push" id="ppush"><div class="plane" id="pplane"><div id="page" style="position:absolute;left:180px;top:250px;width:1240px;height:478px;transform-style:preserve-3d;transform-origin:620px 239px">${pageHTML}</div></div></div></div>
        <div class="shaft" id="shaft"></div><div class="vig" id="dvig"></div>`;
      document.body.insertBefore(root, document.getElementById('labels'));
      await Promise.all([...root.querySelectorAll('img')].map(im => im.decode().catch(() => 0)));
      const $ = id => root.querySelector('#' + id);
      // where the page sits when square to camera with no offset → the offset and scale that put it on PG
      $('pplane').style.transform = 'none'; const b0 = $('page').getBoundingClientRect();
      const lift = { dx: PG.cx - (b0.x + b0.width / 2), dy: PG.cy - (b0.y + b0.height / 2), k: PG.w / b0.width };
      // the overlay: light shafts from the sun, birds crossing, the title
      w.overlay = (t, P) => { if (t < 1379.4) return ''; const s = P(w.rig.sunP); const op = sm(t, 1379.6, 1381.2);
        const rays = `<div style="position:absolute;inset:0;mix-blend-mode:screen;opacity:${(.85 * op).toFixed(3)};background:repeating-conic-gradient(from ${(t * .6).toFixed(2)}deg at ${s.x.toFixed(0)}px ${s.y.toFixed(0)}px,rgba(255,214,160,.0) 0deg,rgba(255,214,160,.22) 2deg,rgba(255,214,160,0) 5deg,rgba(255,214,160,0) 9deg);-webkit-mask-image:radial-gradient(circle at ${s.x.toFixed(0)}px ${s.y.toFixed(0)}px,#000 0,rgba(0,0,0,.6) 380px,transparent 1300px)"></div>`
          + `<div style="position:absolute;inset:0;opacity:${op.toFixed(3)};background:radial-gradient(circle at ${s.x.toFixed(0)}px ${s.y.toFixed(0)}px,rgba(255,200,140,.35),rgba(255,170,110,.1) 500px,transparent 1100px);mix-blend-mode:screen"></div>`;
        return rays + `<svg width="1920" height="1080" style="position:absolute;left:0;top:0">${flock(t)}</svg>` + title(t); };
      return { sun, hemi, sh, geo, mat, C2, root, $, lift, sunP: V(), exp0: w.R.toneMappingExposure }; },
    cam: camPath([{ t: 1379.6, p: V(380, 330, 1260), l: V(-250, 420, -1600), fov: 46 }, { t: 1383.4, p: V(420, 640, 1100), l: V(-200, 120, -1600), fov: 44 },
      { t: 1388.0, p: V(620, 1350, 1650), l: V(-260, 220, -2100), fov: 42 }, { t: 1392.7, p: V(900, 2300, 2400), l: V(-300, 300, -2600), fov: 40 }, { t: 1394.75, p: V(918, 2335, 2445), l: V(-300, 300, -2600), fov: 40 }]),
    skip: t => t < 1379.5,
    update(w, r, t, cam) { const $ = r.$;
      // ── sunrise: the sun climbs, the light warms and lifts, smoothly ──
      const sr = sm(t, 1379.5, 1394.75); r.sunP.set(lerp(-5600, -3800, sr), lerp(260, 700, sr), -16000);
      r.sun.forEach((g, i) => { g.position.copy(r.sunP); g.material.opacity = [1, .55, .25][i] * (.75 + .25 * sr); });
      r.hemi.forEach(([h, i0]) => { h.intensity = i0 * (.8 + .3 * sr); }); w.R.toneMappingExposure = r.exp0 * (.86 + .22 * sr);
      // ── D1: the desk; a slow push out from the headline to the page; the corner lifts on "hard way" ──
      const pu = sm(t, 1374.5, 1378.9); const ps = lerp(1.24, 1, pu), px = lerp(260, 0, pu), py = lerp(150, 0, pu);
      const pushT = `translate(${px.toFixed(2)}px,${py.toFixed(2)}px) scale(${ps.toFixed(4)})`; $('dpush').style.transform = pushT; $('ppush').style.transform = pushT;
      const flap = 38 * sm(t, 1377.75, 1378.75) * (1 - sm(t, 1379.0, 1379.9));
      $('flap').style.transform = `rotateY(${(-flap).toFixed(2)}deg) rotateX(${(-6 * flap / 38).toFixed(2)}deg)`; $('flap').style.boxShadow = `-30px 30px 60px rgba(0,0,0,${(.45 * flap / 38).toFixed(3)})`;
      // the light shaft: drifting across the desk, brightening as the corner lifts
      const sa = 30 + 6 * ramp(t, 1374.5, 1379.5), si = .16 + .12 * sm(t, 1377.6, 1378.8) + .2 * sm(t, 1378.9, 1380.4);
      $('shaft').style.background = `linear-gradient(115deg,rgba(255,214,150,0) ${sa.toFixed(1)}%,rgba(255,214,150,${si.toFixed(3)}) ${(sa + 15).toFixed(1)}%,rgba(255,214,150,0) ${(sa + 30).toFixed(1)}%)`;
      // ── the lift: off the desk, up towards us, turning square to camera; the desk falls away into the dawn ──
      const u = sm(t, 1378.95, TH), L = r.lift;
      $('pplane').style.transform = `translate(${(L.dx * u).toFixed(2)}px,${(L.dy * u).toFixed(2)}px) rotateX(${(38 * (1 - u)).toFixed(3)}deg) rotateZ(${(-4 * (1 - u)).toFixed(3)}deg)`;
      $('page').style.transform = `translateZ(${(150 * Math.sin(Math.PI * u)).toFixed(2)}px) scale(${lerp(1, L.k, u).toFixed(4)})`;
      $('pimg').style.filter = `sepia(${lerp(.35, .22, u).toFixed(3)}) brightness(${lerp(.95, 1.04, u).toFixed(3)})`;
      const lifted = sm(t, 1378.95, 1379.6); $('pshadow').style.opacity = (1 - lifted).toFixed(3);
      const fall = sm(t, 1379.4, 1380.9);
      $('dbg').style.opacity = (1 - fall).toFixed(3); $('dbg').style.filter = `blur(${(7 * sm(t, 1379.1, 1380.4)).toFixed(2)}px) brightness(${(1 - .4 * fall).toFixed(3)})`;
      $('dbg').style.transform = `translateY(${(120 * fall).toFixed(1)}px) scale(${(1 - .08 * fall).toFixed(4)})`;
      $('dvig').style.opacity = (1 - fall).toFixed(3); $('shaft').style.opacity = (1 - sm(t, 1380.2, 1381.2)).toFixed(3);
      // hand-over: the CSS page and the 3D sheet coincide at TH; a short cross-fade
      const ho = sm(t, TH - .05, TH + .3); $('pstage').style.opacity = (1 - ho).toFixed(3); $('pstage').style.display = ho >= 1 ? 'none' : '';
      // ── D2/D3: the sheet in the air: drifting, bending like paper, readable; then into the sun ──
      r.sh.visible = t >= TH - .05; if (!r.sh.visible) return;
      let [cx, cy, wd, yaw, pit, rol, bend] = sheetPose(Math.max(t, TH)); const fl = sm(t, TH, TH + 1.2);
      bend += fl * .1 * Math.sin(t * 2.1); rol += fl * .035 * Math.sin(t * 1.3 + .4); yaw += fl * .05 * Math.sin(t * .9); cy += fl * 7 * Math.sin(t * 1.1);
      // after 1388 the sheet rises towards the sun, shrinking and dissolving into its light
      const v = r.sunP.clone().project(cam), sx = (v.x + 1) / 2 * 1920, sy = (1 - v.y) / 2 * 1080; const d = sm(t, 1388.0, 1389.6);
      cx = lerp(cx, sx, d); cy = lerp(cy, sy, d); wd = lerp(wd, 120, d); bend *= 1 - .5 * d;
      bendSheet(r.geo, bend, fl * Math.sin(t * 1.7));
      const s = wd / 1080 * 2 * HT / 2.6;     // width px → world scale at depth DZ
      r.sh.position.set((cx - 960) / 540 * HT, -(cy - 540) / 540 * HT, -DZ); r.sh.scale.setScalar(s); r.sh.rotation.set(pit, yaw, rol);
      r.mat.emissiveIntensity = lerp(.88, .45, sm(t, TH + .3, TH + 2.2)) + 1.2 * sm(t, 1388.3, 1389.4); r.mat.opacity = 1 - sm(t, 1388.9, 1389.6); },
    fade: () => 0 };

  // birds: a loose flock crossing the dawn sky mid-flap, kept clear of the title
  function flock(t) { const a = sm(t, 1380.4, 1381.4) * (1 - sm(t, 1393.8, 1394.7)); if (a <= 0) return ''; let h = '';
    for (let i = 0; i < 9; i++) { const ph = (i * 0.37) % 1, k = 1.2 * (.6 + ((i * 7) % 5) / 8), x = -120 + ((t - 1380) * (62 + i * 4) + i * 140) % 2300, y = 230 + Math.abs(i - 4) * 22 + Math.sin(t * .7 + i) * 10 - (t - 1380) * 6;
      if (y < 40 || y > 1000) continue; const ft = Math.sin(t * 9 + ph * 6.28), wy = lerp(6 * k, -11 * k, (ft + 1) / 2);
      h += `<g transform="translate(${x.toFixed(1)},${y.toFixed(1)})" fill="#2a1c20" opacity="${(a * (.72 + .28 * k / 1.2)).toFixed(3)}"><ellipse cx="0" cy="0" rx="${(4.2 * k).toFixed(1)}" ry="${(1.6 * k).toFixed(1)}"/>`
        + `<path d="M${-1 * k},0 Q${-7 * k},${(wy * .8).toFixed(1)} ${-15 * k},${wy.toFixed(1)} Q${-8 * k},${(wy * .2 + 1.5 * k).toFixed(1)} ${-1 * k},${1.2 * k} Z"/><path d="M${1 * k},0 Q${7 * k},${(wy * .8).toFixed(1)} ${15 * k},${wy.toFixed(1)} Q${8 * k},${(wy * .2 + 1.5 * k).toFixed(1)} ${1 * k},${1.2 * k} Z"/>`
        + `<path d="M${4 * k},${-.6 * k} l${2.6 * k},${-.4 * k} l${-1.6 * k},${1.4 * k} Z"/></g>`; }
    return h; }
  // the series title: an ending card only, on its words ("…The Epoch Ledger." / "Understanding the past." / "Decoding the present.")
  function title(t) { const a = sm(t, 1389.0, 1389.9); if (a <= 0) return ''; const b = sm(t, 1391.1, 1391.6), c = sm(t, 1392.86, 1393.36);
    return `<div style="position:absolute;left:0;right:0;top:300px;text-align:center;color:#fff6e4;text-shadow:0 4px 30px rgba(90,40,20,.6)">
      <div style="font:800 132px Fraunces;opacity:${a.toFixed(3)};transform:translateY(${(14 * (1 - a)).toFixed(1)}px) scale(${(1.03 - .03 * a).toFixed(4)});letter-spacing:${(.02 * (1 - a)).toFixed(3)}em">The Epoch Ledger</div>
      <div style="font:500 38px Inter;letter-spacing:.06em;margin-top:18px"><span style="opacity:${b.toFixed(3)}">Understanding the past.</span> <span style="opacity:${c.toFixed(3)}">Decoding the present.</span></div></div>`; }
})();
