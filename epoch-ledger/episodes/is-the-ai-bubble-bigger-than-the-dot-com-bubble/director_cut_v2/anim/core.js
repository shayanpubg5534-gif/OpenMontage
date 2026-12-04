// Director's cut V2 animation core: one page = one shot. The storyboard world (sb3d.js + sb3d_r2.js) is built once,
// then every frame is a pure function of absolute narration time t (seconds): seek-safe, so any frame can be rendered
// alone and chunks can render in parallel. Labels, cards and captions are HTML over the WebGL canvas.
(() => {
  const { SH, V, SITE } = SB;
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };                       // smoothstep
  const ease3 = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2; };
  const ramp = (t, a, b) => clamp((t - a) / (b - a));                                    // linear 0→1 over [a,b]
  const sm = (t, a, b) => ease((t - a) / (b - a));                                       // eased 0→1 over [a,b]
  const lerp = (a, b, k) => a + (b - a) * k;
  const lerpV = (a, b, k) => a.clone().lerp(b, k);
  // camera path through keyframes [{t, p, l, fov}]: positions and aims on centripetal splines, so the camera never stops
  // at an inner key; eased in at the first key and out at the last unless o.in / o.out are false (a cut on motion)
  function camPath(keys, o = {}) { const n = keys.length; const sp = n > 2 ? new THREE.CatmullRomCurve3(keys.map(k => k.p), false, 'centripetal') : null, sl = n > 2 ? new THREE.CatmullRomCurve3(keys.map(k => k.l), false, 'centripetal') : null;
    return t => { let i = 0; while (i < n - 2 && t > keys[i + 1].t) i++; const a = keys[i], b = keys[i + 1]; let k = clamp((t - a.t) / (b.t - a.t));
      const first = i === 0 && o.in !== false, last = i === n - 2 && o.out !== false;
      if (first && last) k = (1 - Math.cos(Math.PI * k)) / 2; else if (first) k = 1 - Math.cos(k * Math.PI / 2); else if (last) k = Math.sin(k * Math.PI / 2);
      const u = (i + k) / (n - 1);
      return { p: sp ? sp.getPoint(u) : lerpV(a.p, b.p, k), l: sl ? sl.getPoint(u) : lerpV(a.l, b.l, k), fov: lerp(a.fov ?? 40, b.fov ?? a.fov ?? 40, k), roll: lerp(a.roll || 0, b.roll || 0, k) }; }; }
  // a curve that grows from u0 to u(t): tube rebuilt into a pre-sized buffer by drawRange
  function growTube(S, curve, col, r, o = {}) { const seg = o.seg || 300, rad = o.rad || 8;
    const g = new THREE.TubeGeometry(curve, seg, r, rad, false); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: o.op ?? .92, fog: o.fog ?? true, depthWrite: o.dw ?? true }));
    m.frustumCulled = false; S.add(m); const per = rad * 6; const tot = g.index.count;
    const head = SB.glow(S, curve.getPointAt(0), col, o.head ?? r * 16, 0);
    m.set = (u, u0 = 0) => { u = clamp(u); u0 = clamp(u0); const a = Math.floor(u0 * seg) * per, b = Math.floor(u * seg) * per; g.setDrawRange(a, Math.max(0, Math.min(tot, b) - a)); m.visible = b > a;
      head.position.copy(curve.getPointAt(u)); head.material.opacity = (u > 0.002 && u < .998) ? (o.headOp ?? 1) : 0; };
    m.head = head; m.set(0); return m; }
  // pulses travelling along a curve (money in motion): sprites, speed in curve-fractions per second; only u ≤ u1 shown
  function pulses(S, curve, col, n, size, op = .9) { const a = []; for (let i = 0; i < n; i++) a.push(SB.glow(S, curve.getPointAt(0), col, size, 0));
    return { set(t, speed, vis = 1, u1 = 1) { a.forEach((s, i) => { const u = ((i / n + t * speed) % 1 + 1) % 1; s.visible = vis > 0 && u <= u1; if (!s.visible) return;
      s.position.copy(curve.getPointAt(u)); s.material.opacity = op * vis * Math.min(1, u / .04, (1 - u) / .04); }); } }; }
  // a dashed line that draws itself: short cylinders, every other one
  function dashGrow(S, curve, col, r, n = 70, op = .9) { const pts = curve.getSpacedPoints(n), segs = [];
    for (let i = 0; i < n; i += 2) { const a = pts[i], b = pts[i + 1]; const m = new THREE.Mesh(new THREE.CylinderGeometry(r, r, a.distanceTo(b), 8), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op }));
      m.position.copy(a).add(b).multiplyScalar(.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), b.clone().sub(a).normalize()); S.add(m); segs.push([m, i / n]); }
    return { segs, set(u, o = 1) { segs.forEach(([m, k]) => { m.visible = k < u && o > 0; m.material.opacity = op * o; }); } }; }
  // a truck on the valley road at arc-length fraction u; wheels turn with distance travelled
  function onRoad(tk, g, u, s = 1, back = false) { const rc = g.roadCurve, q = rc.getPointAt(u), t = rc.getTangentAt(u);
    tk.position.set(q.x, SB.valleyH(q.x, q.z, g.pads) + .6, q.z); tk.rotation.y = Math.atan2(-t.z, t.x) + (back ? Math.PI : 0); return q; }
  function roll(tk, dist, s = 1) { (tk.userData.wheels || []).forEach(wg => { wg.rotation.z = -dist / s / 2.5; }); }
  // ── captions: Remotion CaptionOverlay parity (kit/captions.py) ─────────────────────────────────────────────────
  const ecapSpring = t => { const k = 120, c = 18, w0 = Math.sqrt(k), z = c / (2 * w0), wd = w0 * Math.sqrt(1 - z * z); return t <= 0 ? 0 : 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + (z * w0 / wd) * Math.sin(wd * t)); };
  function captions(t) { const host = document.getElementById('cap'); const CP = window.CAPS || [];
    const pg = CP.find(p => t >= p.s && t < p.s + p.d);
    if (!pg) { host.innerHTML = ''; host.dataset.id = ''; return; }
    if (host.dataset.id !== String(pg.i)) { host.dataset.id = pg.i; host.innerHTML = `<div class="box"><span class="txt">${pg.w.map(w => `<span class="w">${w[2]}</span>`).join(' ')}</span></div>`; }
    const lt = t - pg.s, e = ecapSpring(lt), ms = pg.ms + lt * 1000, box = host.firstChild;
    box.style.opacity = e; box.style.transform = `translateY(${20 * (1 - e)}px)`;
    box.querySelectorAll('.w').forEach((s, i) => { const w = pg.w[i], act = w[0] <= ms && w[1] > ms, past = w[1] <= ms;
      s.style.color = act ? '#f2c66d' : past ? '#F8FAFC' : '#F8FAFC99'; s.style.textShadow = act ? '0 0 20px #f2c66d66, 0 2px 4px rgba(0,0,0,0.5)' : '0 2px 4px rgba(0,0,0,0.5)'; }); }

  // ── labels: projected world anchors with timed fades (in over .45 s with a 10 px rise, out over .35 s) ─────────
  function drawLabels(w, t, c) { const W = w.W, H = w.H; const P = p => { const v = p.clone().project(c); return { x: (v.x + 1) / 2 * W, y: (1 - v.y) / 2 * H, z: v.z }; };
    const html = w.labels.map(l => { const a = l.t0 === undefined ? 1 : sm(t, l.t0, l.t0 + .45) * (l.t1 === undefined ? 1 : 1 - sm(t, l.t1, l.t1 + .35)); if (a <= .001) return '';
      const q = P(typeof l.p === 'function' ? l.p(t) : l.p); if (q.z >= 1) return ''; const rise = 10 * (1 - a);
      return `<div class="${l.cls}" style="left:${q.x.toFixed(1)}px;top:${(q.y + rise).toFixed(1)}px;opacity:${a.toFixed(3)};${l.cls === 'note' ? 'transform:translate(-50%,-100%);' : ''}${l.st}">${typeof l.html === 'function' ? l.html(t) : l.html}</div>`; }).join('');
    document.getElementById('labels').innerHTML = html + (w.overlay ? w.overlay(t, P) : ''); }

  // trees cleared around the whole camera path, not one position
  function clearTrees(w, pts, r) { w.S.traverse(o => { if (!o.userData.trees) return; const m4 = new THREE.Matrix4(), p = new THREE.Vector3(), z = new THREE.Matrix4().makeScale(0, 0, 0);
    for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, m4); p.setFromMatrixPosition(m4); if (pts.some(c => Math.hypot(p.x - c.x, p.z - c.z) < r)) o.setMatrixAt(i, z); } o.instanceMatrix.needsUpdate = true; }); }

  let W0, cur;
  window.AN = { clamp, ease, ease3, ramp, sm, lerp, lerpV, camPath, growTube, pulses, dashGrow, onRoad, roll, V };
  window.SHOTS = window.SHOTS || {};
  // build the shot: base storyboard world (optional) + the shot's animation rig
  const KC = { EXPLAINER: '#1f7a78', FORECAST: '#d4a24c', ESTIMATE: '#1f7a78', RECREATION: '#8a6fb0', DATA: '#1f7a78' };
  const badgeHTML = (kind, text) => kind ? `<b style="background:${KC[kind]}">${kind}</b><span>${text}</span>` : '';
  // badges that change within a shot: D.badges = [[t, kind, text], …]; the old one fades out over .3 s, the new one in over .35 s
  function badgeAt(D, t) { const el = document.getElementById('badge'); const B = D.badges; let i = 0; while (i < B.length - 1 && t >= B[i + 1][0]) i++;
    const nx = B[i + 1], out = nx ? sm(t, nx[0] - .3, nx[0]) : 0, inn = i > 0 ? sm(t, B[i][0], B[i][0] + .35) : 1;
    if (el.dataset.i !== String(i)) { el.dataset.i = i; el.innerHTML = badgeHTML(B[i][1], B[i][2]); }
    el.style.display = B[i][1] ? '' : 'none'; el.style.opacity = (inn * (1 - out)).toFixed(3); }
  // an HTML shot (no 3D world): D.html; build(w) makes its DOM and returns the rig, update(w, rig, t) poses it
  async function setupHTML(D) { const w = { labels: [], html: true }; w.rig = await D.build(w); W0 = w; cur = D; window.__W = w;
    if (!D.badges) { const kind = D.kind ?? 'EXPLAINER'; document.getElementById('badge').innerHTML = badgeHTML(kind, D.badge || ''); }
    window.__ready = true; }
  window.setup = async (id) => { const D = SHOTS[id]; if (D.html) return setupHTML(D); const preset = D.preset || SH[D.base]?.preset || 'night';
    const w = SB.makeWorld(preset, 1920, 1080); w.labels = []; const c0 = D.base ? SH[D.base](w) : null; w.cam = c0 || new THREE.PerspectiveCamera(40, 16 / 9, 2, 80000);
    if (D.keepLabels !== true) w.labels = []; else w.labels.forEach(l => { const k = (D.labT || []).find(([s]) => l.html.includes(s)); if (k) { l.t0 = k[1]; l.t1 = k[2]; } });
    w.rig = D.build ? await D.build(w, c0) : {}; if (!w.cp) w.cp = D.cam;
    if (D.clear !== 0) { const pts = []; for (let t = D.t0; t <= D.t1; t += .25) pts.push(w.cp(t).p); clearTrees(w, pts, D.clear ?? 300); }
    if (D.staticShadow) { w.R.shadowMap.autoUpdate = false; w.R.shadowMap.needsUpdate = true; }
    const kind = D.kind ?? 'EXPLAINER';
    document.getElementById('badge').innerHTML = kind ? `<b style="background:${KC[kind]}">${kind}</b><span>${D.badge || 'A simplified model · fictional companies'}</span>` : ''; document.getElementById('badge').style.display = kind ? '' : 'none';
    W0 = w; cur = D; window.__W = w; window.__ready = true; };
  window.frame = async (t) => { const w = W0, D = cur;
    if (D.badges) badgeAt(D, t);
    if (w.html) { D.update(w, w.rig, t); captions(t); document.getElementById('fade').style.opacity = D.fade ? D.fade(t) : 0; await new Promise(r => requestAnimationFrame(() => r())); return true; }
    const c = w.cam; const k = w.cp(t);
    c.position.copy(k.p); c.fov = k.fov; c.aspect = 16 / 9; c.up.set(0, 1, 0); c.lookAt(k.l); if (k.roll) c.rotateZ(k.roll); c.updateProjectionMatrix(); c.updateMatrixWorld();
    if (D.update) D.update(w, w.rig, t, c);
    if (w.fg) { const cv = document.getElementById('c'), out = document.getElementById('o'); out.width = cv.width; out.height = cv.height; out.style.width = '1920px'; out.style.height = '1080px'; out.style.display = 'block'; cv.style.display = 'none';
      const o = out.getContext('2d'); const blur = w.blur ?? 7; w.fg.visible = false; w.R.render(w.S, c); o.filter = `blur(${blur}px)`; o.drawImage(cv, 0, 0); o.filter = 'none';
      w.fg.visible = true; const keep = []; w.S.children.forEach(ch => { if (ch !== w.fg && !ch.isLight) { keep.push([ch, ch.visible]); ch.visible = false; } });
      const cc = new THREE.Color(); w.R.getClearColor(cc); const ca = w.R.getClearAlpha(); w.R.setClearColor(0, 0); w.R.setClearAlpha(0); w.R.render(w.S, c); o.drawImage(cv, 0, 0); w.R.setClearColor(cc, ca); keep.forEach(([ch, v]) => ch.visible = v); }
    else if (!(D.skip && D.skip(t))) w.R.render(w.S, c);
    if (w.post) w.post(t);
    drawLabels(w, t, c); captions(t);
    const fade = D.fade ? D.fade(t) : 0; document.getElementById('fade').style.opacity = fade;
    await new Promise(r => requestAnimationFrame(() => r())); return true; };
})();
