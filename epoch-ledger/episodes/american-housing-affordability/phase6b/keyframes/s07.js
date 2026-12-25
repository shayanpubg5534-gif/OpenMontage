// w5: the payroll window. A wood counter and brass grille, a punch clock and a cork board on the hall wall.
// Camera inside the pay booth, looking out through the grille: warm practical lamp inside, cool daylight in the
// hall where the worker stands (the grille splits the two). Units: 1 = 10 cm; floor y = 0; grille plane z = 0.
import { THREE, hourglass, placeGlass, paperTex, paper, contact, sunLight, std, phys, mesh, box, rbox, tex, rng, noiseTex, woodTex, peep } from './lib.js';

export async function buildS07(S, { who = 'worker_m_resting-1', winX = 0, years = [5.2, 11.5], label = 'men · median full-time, year-round pay' } = {}) {
  const { scene } = S, r = rng(7);
  scene.background = new THREE.Color('#b9c7d1'); scene.fog = new THREE.Fog('#c3cfd8', 40, 110);
  const oak = woodTex('#9a6a3c', { seed: 6, rep: [3, 1], dark: [50, 28, 10] });
  const brass = std({ color: '#c39a4c', metalness: 1, roughness: .28 });
  // hall floor (pale linoleum squares), hall walls (cream plaster over oak wainscot), tall windows far back
  const lino = tex(512, 512, (c, w, h) => { for (let y = 0; y < h; y += 64) for (let x = 0; x < w; x += 64) { c.fillStyle = (x + y) % 128 ? '#cfc7b4' : '#b9b09a'; c.fillRect(x, y, 64, 64); } }, [20, 20]);
  mesh(new THREE.PlaneGeometry(200, 120).rotateX(-Math.PI / 2), std({ map: lino, roughness: .6 }), 0, 0, 40, scene);
  const plaster = std({ map: noiseTex('#e6e0d2', { n: 9000, amp: 8, rep: [8, 4] }), roughness: .95 });
  mesh(new THREE.PlaneGeometry(200, 40), plaster, 0, 20, 60, scene).rotation.y = Math.PI;
  for (let x = -60; x <= 60; x += 24) { const wv = mesh(new THREE.PlaneGeometry(14, 22), std({ color: '#eaf3ff', emissive: '#dcecff', emissiveIntensity: 1.1 }), x, 18, 59.8, scene); wv.rotation.y = Math.PI; wv.castShadow = false; }
  // hall wall behind the worker: punch clock and a cork board, at the side (x = ±), on the plane z = 30
  const hallW = mesh(new THREE.PlaneGeometry(200, 40), plaster, 0, 20, 34, scene); hallW.rotation.y = Math.PI; scene.remove(hallW);
  mesh(new THREE.PlaneGeometry(200, 60).rotateX(Math.PI / 2), std({ color: '#e9e3d4', roughness: .95 }), 0, 40, 20, scene);
  // the booth front: oak counter, panelled base, brass grille with an arched head, pass-through slot
  const ledgeY = 10.5;
  rbox(60, .8, 5, .1, phys({ map: oak, roughness: .35, clearcoat: .5 }), 0, ledgeY, 0, scene);
  box(60, ledgeY, .6, std({ map: oak, roughness: .5 }), 0, ledgeY / 2, 2.2, scene);
  for (let x = -27; x <= 27; x += 6) box(4.6, 7, .2, std({ map: oak, roughness: .45 }), x, ledgeY / 2, 2.6, scene);
  // inside counter (clerk side) at the same height, deeper, with a blotter
  rbox(60, .8, 10, .1, phys({ map: woodTex('#7a5030', { seed: 8, rep: [3, 1] }), roughness: .4, clearcoat: .3 }), 0, ledgeY, -7, scene);
  // three pay windows (the active one at winX), oak posts between them, an oak frieze above
  // a period teller grille: brass diamond lattice with an arched pass-through opening (alpha-cut, casts its shadow)
  const lat = tex(768, 1024, (c, w, h) => { c.fillStyle = '#000'; c.fillRect(0, 0, w, h); c.strokeStyle = '#fff'; c.lineWidth = 9;
    for (let k = -h; k < w + h; k += 70) { c.beginPath(); c.moveTo(k, 0); c.lineTo(k + h, h); c.stroke(); c.beginPath(); c.moveTo(k, h); c.lineTo(k + h, 0); c.stroke(); }
    c.fillStyle = '#000'; const ow = w * .56, ox = (w - ow) / 2, top = h * .34; c.beginPath(); c.moveTo(ox, h); c.lineTo(ox, top + ow / 2); c.arc(w / 2, top + ow / 2, ow / 2, Math.PI, 0); c.lineTo(ox + ow, h); c.fill();
    c.strokeStyle = '#fff'; c.lineWidth = 22; c.beginPath(); c.moveTo(ox, h); c.lineTo(ox, top + ow / 2); c.arc(w / 2, top + ow / 2, ow / 2, Math.PI, 0); c.lineTo(ox + ow, h); c.stroke();
    c.lineWidth = 30; c.strokeRect(0, 0, w, h); }, null, false);
  const latM = std({ color: '#c39a4c', metalness: 1, roughness: .3, alphaMap: lat, alphaTest: .5, side: THREE.DoubleSide });
  const grille = (cx) => { const g = new THREE.Group(); const pl = mesh(new THREE.PlaneGeometry(11.6, 10), latM, 0, ledgeY + .4 + 5, 0, g);
    pl.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, alphaMap: lat, alphaTest: .5 });
    box(11.9, .4, .5, brass, 0, ledgeY + .5, 0, g); box(11.9, .4, .5, brass, 0, ledgeY + 10.4, 0, g);
    g.position.x = cx; scene.add(g); };
  const C = [winX - 16, winX, winX + 16];
  for (const c of C) { grille(c); for (const s2 of [-1, 1]) box(1.4, 10.6, 1.6, std({ map: oak, roughness: .45 }), c + s2 * 6.6, ledgeY + 5.3, 0, scene); }
  for (let i = 0; i < 2; i++) box(1.8, 10.6, .8, std({ map: oak, roughness: .5 }), (C[i] + C[i + 1]) / 2, ledgeY + 5.3, 0, scene);
  // a deep oak frieze above the windows (inside face), with a moulding
  box(90, 14, 1.0, std({ map: woodTex('#5a3a20', { seed: 12, rep: [4, 1], dark: [30, 16, 6] }), roughness: .5 }), winX, ledgeY + 17.7, -.2, scene);
  box(90, .6, 1.6, std({ map: oak, roughness: .4 }), winX, ledgeY + 10.8, -.2, scene);
  // the worker in the hall, facing into the booth (towards camera); cool daylight from the hall windows behind
  const P = await peep(who, 17.0, { light: { side: -1, rim: .45, tint: '#ffd8a8', tintA: .08 }, glow: S.workerGlow ?? .06, tint: S.workerTint || null });
  P.rotation.y = Math.PI + (S.workerRY || 0); P.position.set(winX + (S.workerX ?? 1.2), 0, S.workerZ ?? 7.5); scene.add(P);
  // the queue further down the hall, softer in depth
  const Q = await peep('carp2_resting-1', 17.2, { tint: '#d9e0e6' }); Q.rotation.y = Math.PI; Q.position.set(...(S.queue ? S.queue[0] : [winX - 15, 0, 24])); scene.add(Q);
  const Q2 = await peep('clerk_blazer-4', 16.6, { tint: '#d9e0e6', flip: true }); Q2.rotation.y = Math.PI; Q2.position.set(...(S.queue ? S.queue[1] : [winX - 22, 0, 27])); scene.add(Q2);
  // hall wall details seen through the grille: punch clock and cork board with pay notices
  const clock = new THREE.Group(); rbox(5, 7, 2, .3, std({ color: '#5a6a6a', metalness: .4, roughness: .4 }), 0, 0, 0, clock);
  const dial = tex(256, 256, (c, w) => { c.fillStyle = '#f4f0e6'; c.beginPath(); c.arc(w / 2, w / 2, w / 2 - 6, 0, 7); c.fill(); c.strokeStyle = '#222'; c.lineWidth = 4;
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; c.beginPath(); c.moveTo(w / 2 + Math.cos(a) * 100, w / 2 + Math.sin(a) * 100); c.lineTo(w / 2 + Math.cos(a) * 116, w / 2 + Math.sin(a) * 116); c.stroke(); }
    c.lineWidth = 8; c.beginPath(); c.moveTo(w / 2, w / 2); c.lineTo(w / 2 + 50, w / 2 - 50); c.moveTo(w / 2, w / 2); c.lineTo(w / 2, w / 2 - 90); c.stroke(); });
  mesh(new THREE.CircleGeometry(1.9, 40), std({ map: dial, roughness: .4 }), 0, 1.4, -1.02, clock).rotation.y = Math.PI;
  clock.position.set(winX + 12, 15, 33); scene.add(clock);
  const cork = tex(512, 384, (c, w, h) => { c.fillStyle = '#b98a58'; c.fillRect(0, 0, w, h); for (let i = 0; i < 4000; i++) { c.fillStyle = `rgba(${r() < .5 ? '90,60,30' : '220,180,130'},.3)`; c.fillRect(r() * w, r() * h, 2, 2); }
    for (const [x, y, ww, hh, col] of [[40, 40, 150, 190, '#f4f0e4'], [220, 30, 130, 100, '#f7e7a8'], [220, 160, 150, 180, '#eef2f6'], [390, 60, 90, 120, '#f4f0e4']]) { c.fillStyle = col; c.fillRect(x, y, ww, hh);
      c.fillStyle = 'rgba(40,40,40,.4)'; for (let l = 0; l < hh - 40; l += 18) c.fillRect(x + 12, y + 24 + l, ww - 24 - (l % 36), 5); c.fillStyle = '#b23'; c.beginPath(); c.arc(x + ww / 2, y + 8, 6, 0, 7); c.fill(); } });
  const cb = mesh(new THREE.PlaneGeometry(12, 9), std({ map: cork, roughness: .9 }), winX - 10, 16, 33, scene); cb.rotation.y = Math.PI;
  // 6B hall wall: tall steel-framed windows let the morning sun into the hall in shafts; a bench and pendant lamps
  const WX = [-46, -28, 28, 46], wy0 = 5, wy1 = 27, ww = 9;
  const segs = []; let x0 = -100; for (const wx of WX) { segs.push([x0, wx - ww / 2]); x0 = wx + ww / 2; } segs.push([x0, 100]);
  for (const [a, b] of segs) mesh(new THREE.PlaneGeometry(b - a, 40), plaster, winX + (a + b) / 2, 20, 33.2, scene).rotation.y = Math.PI;
  const frameM = std({ color: '#3a4046', metalness: .6, roughness: .45 });
  for (const wx of WX) { mesh(new THREE.PlaneGeometry(ww, wy0), plaster, winX + wx, wy0 / 2, 33.2, scene).rotation.y = Math.PI;
    mesh(new THREE.PlaneGeometry(ww, 40 - wy1), plaster, winX + wx, (wy1 + 40) / 2, 33.2, scene).rotation.y = Math.PI;
    for (const fx of [-ww / 2, 0, ww / 2]) box(.35, wy1 - wy0, .5, frameM, winX + wx + fx, (wy0 + wy1) / 2, 33.2, scene);
    for (let fy = wy0; fy <= wy1 + .01; fy += (wy1 - wy0) / 4) box(ww, .3, .5, frameM, winX + wx, fy, 33.2, scene);
    const sky = mesh(new THREE.PlaneGeometry(ww * 1.6, (wy1 - wy0) * 1.4), new THREE.MeshBasicMaterial({ color: '#eef5ff' }), winX + wx, (wy0 + wy1) / 2, 40, scene); sky.rotation.y = Math.PI; sky.castShadow = sky.receiveShadow = false; }
  const bench = new THREE.Group(); rbox(14, .6, 3, .1, std({ map: oak, roughness: .5 }), 0, 4.4, 0, bench);
  for (const bx of [-6, 6]) box(.5, 4.2, 2.6, std({ color: '#2e3236', metalness: .6, roughness: .4 }), bx, 2.1, 0, bench);
  bench.position.set(winX - 2, 0, 30.5); scene.add(bench); contact(15, 4, .45, scene, winX - 2, .01, 30.5);
  for (const px of [-24, 0, 24]) { mesh(new THREE.CylinderGeometry(.06, .06, 8, 6), frameM, winX + px, 36, 18, scene);
    const sh = mesh(new THREE.SphereGeometry(1.6, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2), std({ color: '#f4f0e4', emissive: '#ffe9c2', emissiveIntensity: .9, side: THREE.DoubleSide }), winX + px, 31.4, 18, scene); sh.castShadow = false; }
  // on the ledge, inside the grille: his pay envelope (one income) passing through the slot
  const env = tex(900, 520, (c, w, h) => { c.fillStyle = '#d8b676'; c.fillRect(0, 0, w, h); for (let i = 0; i < 6000; i++) { c.fillStyle = `rgba(${r() < .5 ? '120,90,40' : '250,230,180'},.12)`; c.fillRect(r() * w, r() * h, 2, 1); }
    c.strokeStyle = 'rgba(90,60,20,.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 0); c.lineTo(w / 2, h * .55); c.lineTo(w, 0); c.stroke();
    c.fillStyle = '#3a2a14'; c.font = '700 64px Inter'; c.textAlign = 'center'; c.fillText('PAY', w / 2, h * .82); });
  const E = rbox(5.2, .12, 3.0, .04, std({ map: env, roughness: .85 }), winX - .2, ledgeY + .46, -.6, scene); E.rotation.y = Math.PI + .1;
  E.material = [std({ color: '#c9a666' }), std({ color: '#c9a666' }), std({ map: env, roughness: .85 }), std({ color: '#c9a666' }), std({ color: '#c9a666' }), std({ color: '#c9a666' })];
  contact(6, 3.6, .35, scene, winX - .2, ledgeY + .41, -.6);
  // his clock on the inside counter: the 2025 glass full height, with a ghost of the 1970 glass beside it
  const k = 1.15, Hn = 3.4 * years[1] / 9.5 * k, Ho = 3.4 * years[0] / 9.5 * k;
  scene.add(placeGlass(hourglass({ level: .9, style: 'ash2025', seed: 4 }), Hn, winX - 8.6, ledgeY + .4, -5.0, .2)); contact(2.8, 2.8, .45, scene, winX - 8.6, ledgeY + .42, -5.0);
  scene.add(placeGlass(hourglass({ level: .9, style: 'teak1970', seed: 5, ghost: 1 }), Ho, winX - 12.2, ledgeY + .4, -4.6, .2));
  // light: cool daylight from the hall windows (behind the worker), warm practical lamp inside the booth
  sunLight(scene, { dir: [.3, -.55, -1], color: '#e6eefb', intensity: 3.4, aim: [winX, 6, 14], span: 60, map: 4096 });
  scene.add(new THREE.HemisphereLight('#d3e0ec', '#7a6a58', .55));
  const lampShade = mesh(new THREE.ConeGeometry(1.5, 1.5, 32, 1, true), std({ color: '#2f5a44', roughness: .4, side: THREE.DoubleSide, emissive: '#1a3a2a', emissiveIntensity: .2 }), winX + 9.5, ledgeY + 5.4, -7.5, scene); lampShade.castShadow = false;
  mesh(new THREE.CylinderGeometry(.1, .1, 4.4, 10), brass, winX + 9.5, ledgeY + 2.6, -7.5, scene); mesh(new THREE.CylinderGeometry(1.0, 1.2, .4, 24), brass, winX + 9.5, ledgeY + .6, -7.5, scene);
  const bulb = new THREE.PointLight('#ffb867', 70, 30, 1.6); bulb.position.set(winX + 9.5, ledgeY + 4.6, -7.5); bulb.castShadow = true; bulb.shadow.mapSize.set(1024, 1024); scene.add(bulb);
  const warmFill = new THREE.SpotLight("#ffc98a", 12, 40, .7, .8, 1.8); warmFill.position.set(winX + 3, ledgeY + 12, -12); warmFill.target.position.set(winX - 3, ledgeY, 0); scene.add(warmFill, warmFill.target);
  return { ledgeY, Hn, Ho, P, E };
}

// 6B figure block for the paycheck pair: both years named under their numbers, the pay series named, and the
// qualifier that this is one earner's pay, not a household's income. Same block, same place in K06 and K07.
export function payFig(a, b, who, { left = 96, top = 150 } = {}) {
  const col = (n, y) => `<span style="display:inline-flex;flex-direction:column;align-items:center">${n}<span style="font:600 34px/1 Inter;color:#d9c9a8;letter-spacing:.04em;margin-top:6px">${y}</span></span>`;
  return `<div style="position:absolute;left:${left}px;top:${top}px;background:rgba(24,20,18,.62);backdrop-filter:blur(10px);border-radius:16px;padding:22px 30px 24px">
<div class="fig" style="position:static;font-size:110px;color:#f6e7c8;display:flex;align-items:flex-start;gap:22px">${col(a, '1970')}<span style="font-family:Inter;font-weight:700;font-size:72px;margin-top:22px">→</span>${col(b, '2025')}<span style="font-size:60px;font-weight:600;margin-top:40px">years</span></div>
<div class="lbl" style="position:static;color:#f6efe2;margin-top:14px">${who} · median full-time, year-round pay</div>
<div class="lbl" style="position:static;color:#f2c66d;margin-top:6px">one earner · not household income</div></div>`;
}
