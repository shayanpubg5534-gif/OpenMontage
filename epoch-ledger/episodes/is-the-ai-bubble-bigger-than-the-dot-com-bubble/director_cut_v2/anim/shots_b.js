// Sequence B — "Written in the Ledger" (1046.21–1099.16 s). B1 the productive railway, B2 the underused station (rev 3),
// BL the ledger (B3–B5): the B2 frame freezes, becomes an engraving on the page, and a pen writes the three verdicts
// letter by letter on the narration's words. Every frame is a pure function of narration time t.
(() => {
  const { V, ramp, sm, lerp, clamp, camPath } = AN; const S = window.SHOTS;
  const sub = (t, a, txt) => `<small style="opacity:${sm(t, a, a + .45).toFixed(3)}">${txt}</small>`;
  const frac = x => x - Math.floor(x); const hash = i => frac(Math.sin(i * 127.1 + 311.7) * 43758.5453);
  const ANALOGY = 'Generic railways · an analogy';
  const EVID = 'The evidence in this film · ECB FSR Nov 2026 · IMF GFSR Oct 2026';
  const EST = 'ECB FSR Nov 2026 (research cited: NBER WP 35865) · internet boom 1.1 %, same source';

  // ── B1 · the productive line: a steam train under way towards us out of the lit city, the camera tracking back with it ──
  const V_TRAIN = 24;                       // units per second along the track
  S.B1 = { t0: 1046.2, t1: 1055.5, base: 'B1', keepLabels: true, clear: 0, kind: 'EXPLAINER', badge: ANALOGY,
    labT: [['productive cities', 1047.52]],
    build(w) { const r = w.refs, tr = r.tr; const len = r.L.getLength();
      w.labels.forEach(l => { if (l.html.includes('productive cities')) l.html = t => 'productive cities' + sub(t, 1053.3, 'busy trains, long-term returns'); });
      // split the coaches off the locomotive so each car follows the curve on its own
      const cars = []; for (let k = 0; k < 5; k++) { const g = new THREE.Group(); g.userData.off = 40 + 33 * k; cars.push(g); w.S.add(g); }
      const puffs = [];
      [...tr.children].forEach(o => { if (o.isSprite) { puffs.push(o); return; } if (o.position.x < -27) { const k = clamp(Math.round((-40 - o.position.x) / 33), 0, 4); o.position.x -= -40 - 33 * k; cars[k].add(o); } });
      // spoked driving wheels with crank pins, turning; coupling rods riding the cranks
      const SP = new THREE.MeshStandardMaterial({ map: SB2.SPOKES, transparent: true, roughness: .6, metalness: .3 }); const piv = [], rods = [];
      for (const s of [-1, 1]) { for (const wx of [-4, 4, 12]) { const p = new THREE.Group(); p.position.set(wx, 3.6, s * 4.47); p.userData.ph = s < 0 ? Math.PI / 2 : 0; tr.add(p); piv.push(p);
          const d = new THREE.Mesh(new THREE.CircleGeometry(3.6, 28), SP); if (s < 0) d.rotation.y = Math.PI; p.add(d);
          const pin = new THREE.Mesh(new THREE.CylinderGeometry(.45, .45, .8, 10), new THREE.MeshStandardMaterial({ color: 0xb8c0c8, roughness: .2, metalness: .9 })); pin.rotation.x = Math.PI / 2; pin.position.set(1.2, 0, s * .3); p.add(pin); } }
      tr.children.forEach(o => { const g = o.geometry; if (g && g.type === 'BoxGeometry' && g.parameters.width === 17 && Math.abs(g.parameters.height - .7) < .01) rods.push(o); });
      // where the still put the engine at 1047.5
      const sStill = .105 * len;
      return { tr, cars, puffs, piv, rods, len, sStill }; },
    cam: camPath([{ t: 1046.2, p: V(48, 25, 300), l: V(-215, 28, -1500), fov: 38 }, { t: 1047.5, p: V(60, 26, 340), l: V(-230, 30, -1500), fov: 38 },
      { t: 1055.5, p: V(98, 34, 470), l: V(-262, 34, -1500), fov: 38 }]),
    update(w, r, t) { const L = w.refs.L; const s = r.sStill - V_TRAIN * (t - 1047.5);
      const put = (g, sa) => { const u = clamp(sa / r.len, 0, 1), q = L.getPointAt(u), tg = L.getTangentAt(u); g.position.set(q.x, 0, q.z); g.rotation.y = Math.atan2(-tg.z, tg.x) + Math.PI; };
      put(r.tr, s); r.cars.forEach(g => put(g, s + g.userData.off));
      const th = -(r.sStill - s) / 3.6;             // wheel turn: distance over radius (forward is local +x)
      r.piv.forEach(p => { p.rotation.z = th + p.userData.ph; });
      r.rods.forEach(o => { const ph = o.position.z < 0 ? Math.PI / 2 : 0; o.position.x = 4 + 1.2 * Math.cos(th + ph); o.position.y = 3.6 + 1.2 * Math.sin(th + ph); });
      // the plume: puffs born at the chimney, trailing back over the coaches, growing and thinning
      r.puffs.forEach((p, i) => { const a = frac(t * .24 + i / r.puffs.length), h = hash(i);
        p.position.set(23 - a * 190, 25 + a * 52 + Math.sin(t * 1.3 + i) * 1.5, (h - .5) * 8 + a * 14);
        const sc = 12 + a * 74; p.scale.set(sc * (1 + h * .3), sc * .78, 1); p.material.opacity = .78 * Math.pow(1 - a, 1.3) * Math.min(1, a * 14);
        p.material.color.setHex(a < .18 ? 0xfff2e0 : 0xd8c8c0); }); } };

  // ── B2 · the underused station (revision 3): a slow push along the empty platform; grass in the wind; the lamp flickers ──
  S.B2 = { t0: 1055.5, t1: 1062.7, base: 'B2', keepLabels: true, clear: 0, kind: 'EXPLAINER', badge: ANALOGY,
    labT: [['too few passengers', 1059.07, 1062.2]],
    build(w) { const r = w.refs; const uT = { value: 0 };
      w.labels.forEach(l => { if (l.html.includes('too few passengers')) l.html = t => 'too few passengers' + sub(t, 1061.65, 'a financial disaster'); });
      // wind in the dry grass and scrub: instance-phased sway, stronger in gusts
      for (const im of [r.tim, r.bim]) { const m = im.material, amp = im === r.tim ? .26 : .05; m.onBeforeCompile = sh => { sh.uniforms.uT = uT;
          sh.vertexShader = 'uniform float uT;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
            float ph = instanceMatrix[3].x * .031 + instanceMatrix[3].z * .027; float gust = .65 + .35 * sin(uT * .7 + instanceMatrix[3].x * .004);
            float sw = (sin(uT * 1.9 + ph) * .6 + sin(uT * 3.3 + ph * 1.7) * .25) * gust; transformed.x += sw * ${amp} * transformed.y; transformed.z += sw * ${amp * .5} * transformed.y;`); };
        m.needsUpdate = true; }
      const L = r.lampRef; r.lamp0 = { e: L.m.emissiveIntensity, g: L.g.material.opacity, s: L.s.intensity };
      const cp = r.pq.clone().addScaledVector(r.pt, -45).addScaledVector(r.pn, -40), lk = r.pq.clone().addScaledVector(r.pt, 52).addScaledVector(r.pn, 18);
      const P = (k, h) => V(cp.x + r.pt.x * k, h, cp.z + r.pt.z * k), Lk = k => V(lk.x + r.pt.x * k, 13, lk.z + r.pt.z * k);
      w.cp = camPath([{ t: 1055.5, p: P(-26, 14.5), l: Lk(-12), fov: 40 }, { t: 1059.6, p: P(0, 13), l: Lk(0), fov: 40 }, { t: 1062.7, p: P(15, 12.4), l: Lk(8), fov: 40 }]);
      return Object.assign(r, { uT }); },
    update(w, r, t) { r.uT.value = t - 1055;
      // the one working lamp falters once, on "insufficient demand"
      const d = 1 - .82 * (sm(t, 1058.55, 1058.6) - sm(t, 1058.65, 1058.71)) - .55 * (sm(t, 1058.77, 1058.81) - sm(t, 1058.84, 1058.93));
      r.lampRef.m.emissiveIntensity = r.lamp0.e * d; r.lampRef.g.material.opacity = r.lamp0.g * d; r.lampRef.s.intensity = r.lamp0.s * d;
      // a faint wisp of steam from the cold engine, rising and thinning
      r.steam.forEach((p, i) => { const a = frac(t * .16 + i / r.steam.length), h = hash(i + 9);
        p.position.set(23 - a * 9 + Math.sin(t * .8 + i) * .8, 23 + a * 26, (h - .5) * 5); const sc = 8 + a * 30; p.scale.set(sc, sc * .8, 1); p.material.opacity = .15 * Math.sin(Math.PI * a); }); } };

  // ── BL · the ledger (B3 → B5) ───────────────────────────────────────────────────────────────────────────────────
  const INK = '#1b2a4a';
  const CSS = `.lg{position:absolute;inset:0;overflow:hidden}
.lg .desk{position:absolute;inset:0;background:radial-gradient(ellipse 60% 55% at 46% 40%,#5a3a22 0%,#2a1a10 55%,#0c0806 100%)}
.lg .grain{position:absolute;inset:0;opacity:.35;background:repeating-linear-gradient(93deg,rgba(0,0,0,.18) 0 2px,rgba(0,0,0,0) 2px 9px),repeating-linear-gradient(91deg,rgba(255,220,170,.05) 0 1px,rgba(0,0,0,0) 1px 23px)}
.lg .stage{position:absolute;left:0;top:0;width:1920px;height:1080px;perspective:2200px;perspective-origin:50% 0%}
.lg .cam{position:absolute;inset:0;transform-origin:960px 0;transform-style:preserve-3d}
.lg .book{position:absolute;left:180px;top:60px;width:1560px;height:1000px;transform-style:preserve-3d}
.lg .cover{position:absolute;inset:-26px -30px;border-radius:10px;background:linear-gradient(160deg,#4a2418,#2a120c 60%,#1a0a06);box-shadow:0 60px 120px rgba(0,0,0,.75)}
.lg .pg{position:absolute;top:0;height:100%;width:780px;background:linear-gradient(90deg,#efe3c6,#f6ecd4 30%,#f3e7cb 85%,#ddcca8);overflow:hidden}
.lg .pg.l{left:0;border-radius:4px 0 0 4px;box-shadow:inset -40px 0 50px -30px rgba(70,40,10,.55)}
.lg .pg.r{left:780px;border-radius:0 4px 4px 0;box-shadow:inset 40px 0 50px -30px rgba(70,40,10,.55);background:linear-gradient(270deg,#efe3c6,#f6ecd4 30%,#f3e7cb 85%,#ddcca8)}
.lg .rule{position:absolute;inset:0;background:repeating-linear-gradient(180deg,rgba(0,0,0,0) 0 63px,rgba(90,120,170,.28) 63px 65px)}
.lg .margin{position:absolute;top:0;bottom:0;width:3px;background:rgba(180,60,50,.45)}
.lg .emb{font:800 30px Fraunces;letter-spacing:.32em;color:#e8dcc0;text-shadow:-1px -1px 0 rgba(255,255,255,.7),1px 1px 1px rgba(80,50,20,.45)}
.lg .gilt{font:800 20px Fraunces;letter-spacing:.3em;background:linear-gradient(180deg,#ffe8a8,#c8902a 55%,#8a5a10);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 1px 0 rgba(0,0,0,.6))}
.lg .ink{position:absolute;font-family:'Liberation Serif';font-style:italic;color:${INK};text-shadow:0 0 .6px ${INK}}
.lg .type{position:absolute;font:600 40px Fraunces;color:#2a2018}
.lg .type span{display:inline-block}
.lg .lamp{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 55% 50% at 38% 30%,rgba(255,210,140,.28),rgba(255,180,90,0) 70%),radial-gradient(ellipse 120% 90% at 50% 50%,rgba(0,0,0,0) 45%,rgba(0,0,0,.6) 100%)}
.lg .full{position:absolute;left:0;top:0;width:1920px;height:1080px}`;

  // charts in ink, drawn on their beats (B5 layout: one row under the engraving)
  const chart1 = () => { const w = 380; return `<svg width="${w}" height="260" style="overflow:visible"><defs><pattern id="ht" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="${INK}" stroke-width="2"/></pattern></defs>
    <line id="c1ax" x1="10" y1="200" x2="${w - 20}" y2="200" stroke="${INK}" stroke-width="2" pathLength="1" stroke-dasharray="1 1"/>
    <g id="c1b0" style="transform-origin:95px 200px"><rect x="50" y="${200 - 156}" width="90" height="156" fill="url(#ht)" stroke="${INK}" stroke-width="2.5" stroke-dasharray="6 4"/></g>
    <g id="c1b1" style="transform-origin:255px 200px"><rect x="210" y="${200 - 57.2}" width="90" height="57.2" fill="${INK}" fill-opacity=".18" stroke="${INK}" stroke-width="2.5"/></g>
    <text id="c1t0" x="95" y="${190 - 156}" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="30" fill="${INK}">&gt;3%</text>
    <text id="c1t1" x="255" y="${190 - 57.2}" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="30" fill="${INK}">1.1%</text>
    <text id="c1l0" x="95" y="228" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="18" fill="${INK}">AI, 2025–32 (est.)</text>
    <text id="c1l1" x="255" y="228" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="18" fill="${INK}">internet, 1996–2003</text>
    <text id="c1f" x="10" y="254" font-family="Inter" font-size="16" fill="${INK}" fill-opacity=".75">investment, % of US output a year · ESTIMATE</text></svg>`; };
  const chart2 = () => { const bars = [[60, 44], [84, 66], [104, 88], [130, 116]].map(([p, e], i) => `<g id="c2b${i}" style="transform-origin:0 170px"><rect x="${30 + i * 58}" y="${170 - p}" width="20" height="${p}" fill="none" stroke="${INK}" stroke-width="2.5"/>
    <rect x="${52 + i * 58}" y="${170 - e}" width="20" height="${e}" fill="${INK}" fill-opacity=".35" stroke="${INK}" stroke-width="2"/></g>`).join('');
    return `<svg width="330" height="220" style="overflow:visible"><line id="c2ax" x1="20" y1="170" x2="280" y2="170" stroke="${INK}" stroke-width="2" pathLength="1" stroke-dasharray="1 1"/>${bars}
    <text id="c2l" x="20" y="198" font-family="Liberation Serif" font-style="italic" font-size="22" fill="${INK}">prices ▯ · earnings ▮ · illustrative</text></svg>`; };
  const chart3 = () => `<svg width="360" height="220" style="overflow:visible"><defs><pattern id="h3" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><line x1="0" y1="0" x2="0" y2="10" stroke="#8a2a20" stroke-width="2"/></pattern></defs>
    <rect id="c3r0" x="20" y="20" width="150" height="70" fill="none" stroke="${INK}" stroke-width="2.5" pathLength="1" stroke-dasharray="1 1"/><text id="c3t0" x="95" y="62" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="24" fill="${INK}">on the books</text>
    <rect id="c3h" x="20" y="104" width="150" height="70" fill="url(#h3)" stroke="none"/><rect id="c3r1" x="20" y="104" width="150" height="70" fill="none" stroke="#8a2a20" stroke-width="2.5" stroke-dasharray="7 5"/><text id="c3t1" x="95" y="196" text-anchor="middle" font-family="Liberation Serif" font-style="italic" font-size="22" fill="#8a2a20">some hard to see</text>
    <path id="c3p" d="M210,60 q30,0 34,40 q4,40 40,44" fill="none" stroke="${INK}" stroke-width="2" pathLength="1" stroke-dasharray="1 1"/><text id="c3t2" x="190" y="30" font-family="Liberation Serif" font-style="italic" font-size="22" fill="${INK}">borrowing</text></svg>`;
  const nib = () => `<svg width="10" height="10" style="position:absolute;left:0;top:0;overflow:visible"><g id="nibg"><path d="M0,0 L-10,-40 Q0,-56 10,-40 Z" fill="#c8a050" stroke="#3a2a10" stroke-width="2"/><path d="M0,0 L0,-34" stroke="#3a2a10" stroke-width="1.5"/>
    <circle cx="0" cy="-30" r="3" fill="#3a2a10"/><rect x="-14" y="-260" width="28" height="210" rx="12" fill="#14100c"/><rect x="-14" y="-110" width="28" height="12" fill="#c8a050"/><rect x="-9" y="-250" width="5" height="190" rx="2.5" fill="rgba(255,230,190,.16)"/></g></svg>`;

  // what the pen writes, and when: [id, page x, y, size, width, bold, pieces [[text, t_start, t_end]]]
  const WR = [
    ['e1a', 70, 200, 34, 440, 0, [['As an investment boom', 1067.15, 1068.25], [' —', 1068.25, 1068.4]]],
    ['e1n', 112, 320, 22, 400, 0, [['measured against the economy,', 1068.45, 1070.1], [' if current plans go ahead', 1071.9, 1073.35]]],
    ['e1v', 110, 254, 52, 600, 1, [['probably bigger', 1070.8, 1071.72]]],
    ['e2a', 70, 405, 34, 440, 0, [['As a bubble in share prices', 1074.3, 1075.6], [' —', 1075.6, 1075.75]]],
    ['e2v', 110, 459, 52, 600, 1, [['the evidence is weaker', 1076.36, 1077.5]]],
    ['e2n', 112, 525, 22, 400, 0, [['today’s leaders earn real profits', 1078.1, 1080.05]]],
    ['e3a', 70, 610, 34, 520, 0, [['As a risk to the financial system', 1081.21, 1082.5], [' —', 1082.5, 1082.65]]],
    ['e3v', 110, 664, 52, 600, 1, [['different', 1083.35, 1083.95]]],
    ['e3n', 112, 730, 22, 400, 0, [['more borrowing,', 1084.9, 1086.3], [' some hard to see', 1086.9, 1087.8], [' · IMF: banks expected', 1088.6, 1091.2], [' to remain broadly resilient', 1091.4, 1092.95]]],
  ];
  const Q = [['Is', 1063.21], ['the', 1063.49], ['AI', 1063.67], ['bubble', 1064.11], ['bigger', 1064.43], ['than', 1064.81], ['the', 1065.47], ['dot-com', 1065.63], ['bubble?', 1066.05]];

  // camera: focus point (stage px) at screen centre, zoom, tilt; keys from the approved stills (B3, B4, B5) and the close-ups between
  // the screen centre's height on the tilted page: perspective 2200 px about the top edge (rotateX brings lower rows towards us)
  const yC = rx => { const a = rx * Math.PI / 180; return 540 * 2200 / (2200 * Math.cos(a) + 540 * Math.sin(a)); };
  const fromTf = (X, Y, s, rx) => [960 - X / s, (yC(rx) - Y) / s, s, rx];
  const CK = [
    [1062.7, 570, 410, 3, 0], [1063.3, 570, 410, 3, 0],                      // the slot fills the frame: the freeze, exactly
    [1065.0, ...fromTf(0, 40, .92, 34)],                                      // B3: the open ledger, the question typeset
    [1066.9, 1245, 372, 1.72, 26], [1073.1, 1252, 388, 1.8, 26],              // B4: close on entry 1 as the pen writes
    [1073.95, 560, 735, 1.45, 28], [1074.45, 566, 740, 1.47, 28],             // entry 1 with its chart (>3 % vs 1.1 %)
    [1075.25, 1250, 588, 1.74, 26], [1079.95, 1256, 602, 1.8, 26],            // entry 2 close
    [1080.75, 1000, 690, 1.55, 27], [1081.05, 1004, 694, 1.56, 27],           // entry 2 with its chart
    [1081.85, 1250, 792, 1.72, 26], [1085.1, 1256, 800, 1.78, 26],            // entry 3 close
    [1085.95, 1110, 800, 1.62, 27], [1088.0, 1118, 806, 1.64, 27],            // entry 3 with its chart (borrowing, some hard to see)
    [1088.9, 1262, 842, 2.0, 25], [1092.95, 1268, 848, 2.05, 25],             // the IMF qualifier, close enough to read on a phone
    [1095.7, ...fromTf(0, -10, .86, 30)],                                     // B5: the whole spread, the blank "Returns:" line
    [1099.2, 962, 652, .895, 30]];
  const HOLD = new Set([0, 1, 18]);
  function camAt(t) { const n = CK.length; let i = 0; while (i < n - 2 && t > CK[i + 1][0]) i++; const a = CK[i], b = CK[i + 1]; const h = b[0] - a[0], k = clamp((t - a[0]) / h);
    const tan = (j, c) => { if (HOLD.has(j) || j === 0 || j === n - 1) return 0; const p = CK[j - 1], q = CK[j + 1]; const lg = c === 3; const f = v => lg ? Math.log(v) : v; return (f(q[c]) - f(p[c])) / (q[0] - p[0]); };
    const out = []; for (let c = 1; c <= 4; c++) { const lg = c === 3, f = v => lg ? Math.log(v) : v; const p0 = f(a[c]), p1 = f(b[c]), m0 = tan(i, c) * h, m1 = tan(i + 1, c) * h;
      const k2 = k * k, k3 = k2 * k; const v = (2 * k3 - 3 * k2 + 1) * p0 + (k3 - 2 * k2 + k) * m0 + (-2 * k3 + 3 * k2) * p1 + (k3 - k2) * m1; out.push(lg ? Math.exp(v) : v); }
    return out; }

  S.BL = { t0: 1062.7, t1: 1099.17, html: true,
    badges: [[0, 'EXPLAINER', ANALOGY], [1063.5, 'EXPLAINER', EVID], [1067.1, 'ESTIMATE', EST], [1074.9, 'EXPLAINER', EVID]],
    async build() { const A = window.BASSETS; const st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
      const root = document.createElement('div'); root.className = 'lg';
      const rows = WR.map(([id, x, y, fs, wd, b, pcs]) => { let html = '', n = 0; pcs.forEach(([tx], pi) => { for (const ch of tx) html += `<span data-p="${pi}" data-i="${n++}">${ch === ' ' ? ' ' : ch}</span>`; });
        return `<div class="ink" id="${id}" style="left:${x}px;top:${y}px;font-size:${fs}px;width:${wd}px;${b ? 'font-weight:700;' : ''}${fs < 30 ? 'line-height:1.3;' : ''}">${html}</div>`; }).join('');
      root.innerHTML = `<div class="desk"></div><div class="grain"></div><div class="stage"><div class="cam" id="lcam"><div class="book">
        <div class="cover"><div class="gilt" style="position:absolute;left:0;right:0;top:-2px;text-align:center;line-height:26px">THE EPOCH LEDGER</div></div>
        <div class="pg l"><div class="rule"></div><div class="margin" style="left:96px"></div>
          <div class="emb" style="position:absolute;left:0;right:0;top:46px;text-align:center">THE EPOCH LEDGER</div>
          <div style="position:absolute;left:70px;top:170px;width:640px;height:360px;outline:2px solid #5a4a30">
            <img src="${A.engr}" class="slotm" style="position:absolute;inset:0;width:640px;height:360px;mix-blend-mode:multiply;opacity:.9"/>
            <img src="${A.engr}" id="slotE" style="position:absolute;inset:0;width:640px;height:360px"/>
            <img src="${A.freeze}" id="slotF" style="position:absolute;inset:0;width:640px;height:360px"/></div>
          <div class="ink" id="engcap" style="left:70px;top:545px;font-size:24px;width:640px">Two railways. One pays its way; one does not. (an analogy)</div>
          <div style="position:absolute;left:10px;top:640px;transform:scale(.8);transform-origin:0 0">${chart1()}</div>
          <div style="position:absolute;left:330px;top:650px;transform:scale(.7);transform-origin:0 0">${chart2()}</div>
          <div style="position:absolute;left:540px;top:650px;transform:scale(.7);transform-origin:0 0">${chart3()}</div></div>
        <div class="pg r"><div class="rule"></div><div class="margin" style="left:46px"></div>
          <div class="type" id="q" style="left:70px;top:70px;width:640px;line-height:1.2">${Q.map(([w]) => `<span>${w}</span>`).join(' ')}</div>
          ${rows}
          <div class="type" id="ret" style="left:70px;top:820px;font-size:40px">Returns:</div>
          <div id="retl" style="position:absolute;left:250px;top:858px;width:480px;border-bottom:3px solid ${INK};opacity:.7;transform-origin:0 0"></div></div>
        <div style="position:absolute;left:777px;top:0;bottom:0;width:6px;background:linear-gradient(90deg,rgba(60,30,10,.5),rgba(255,255,255,.15),rgba(60,30,10,.5))"></div>
        <div id="pen" style="position:absolute;left:0;top:0">${nib()}</div></div></div></div>
        <div class="lamp" id="lamp"></div>
        <div class="full" id="ovF" style="background:url(${A.freeze}) 0 0/1920px 1080px"></div><div class="full" id="ovE" style="background:url(${A.engr}) 0 0/1920px 1080px;opacity:0"></div>`;
      document.body.insertBefore(root, document.getElementById('labels'));
      await Promise.all([...root.querySelectorAll('img')].map(im => im.decode().catch(() => 0))); await document.fonts.ready;
      const vig = [...document.body.children].find(e => e.tagName === 'DIV' && (e.getAttribute('style') || '').includes('radial-gradient(ellipse 75% 70%'));
      // writing geometry: every character's ink position in book px (pen tip at its right edge, on the baseline)
      const $ = id => root.querySelector('#' + id); const book = root.querySelector('.book');
      const off = el => { let x = 0, y = 0; for (let e = el; e && e !== book; e = e.offsetParent) { x += e.offsetLeft; y += e.offsetTop; } return [x, y]; };
      const pieces = []; WR.forEach(([id, , , fs, , , pcs]) => { const el = $(id), sp = [...el.children]; pcs.forEach(([tx, a, b], pi) => { const chars = sp.filter(s => +s.dataset.p === pi);
        const pos = chars.map(s => { const [x, y] = off(s); return [x, y + s.offsetHeight * .8, s.offsetWidth]; }); pieces.push({ a, b, chars, pos, fs }); }); });
      pieces.sort((p, q) => p.a - q.a);
      const retl = $('retl'); const [rx0, ry0] = off(retl);
      return { root, $, pieces, vig, pen: $('pen'), nibg: root.querySelector('#nibg'), cam: $('lcam'), q: [...$('q').children], rest: [rx0 + 6, ry0 + 2] }; },
    update(w, r, t) {
      // camera
      const [fx, fy, s, rx] = camAt(t); const X = -s * (fx - 960), Y = yC(rx) - s * fy;
      r.cam.style.transform = `rotateX(${rx.toFixed(3)}deg) translate(${X.toFixed(2)}px,${Y.toFixed(2)}px) scale(${s.toFixed(4)})`;
      // re-attach the stage so Chrome rasterises it afresh at this frame's zoom (a layer whose transform keeps changing is otherwise held at an old raster scale and goes soft when zoomed)
      const stg = r.cam.parentNode, par = stg.parentNode, nx = stg.nextSibling; par.removeChild(stg); par.insertBefore(stg, nx);
      // the freeze → engraving: hold, desaturate, line-screen; then the picture is the page's own
      // the sharp screen copy of the engraving rides the slot's on-screen box for the first moments of the pull-back, then gives way to the page
      const ovA = 1 - sm(t, 1063.3, 1063.75); r.$('ovF').style.display = t < 1063.3 ? '' : 'none'; r.$('ovE').style.display = ovA > 0 ? '' : 'none';
      if (t >= 1063.3 && ovA > 0) { const b = r.$('slotE').getBoundingClientRect(), e = r.$('ovE').style; e.left = b.x + 'px'; e.top = b.y + 'px'; e.width = b.width + 'px'; e.height = b.height + 'px'; e.backgroundSize = `${b.width}px ${b.height}px`; }
      const ds = sm(t, 1062.78, 1063.12), en = sm(t, 1062.98, 1063.28);
      r.$('ovF').style.filter = `grayscale(${ds.toFixed(3)}) contrast(${(1 + .25 * ds).toFixed(3)}) sepia(${(.25 * ds).toFixed(3)})`; r.$('ovE').style.opacity = (en * ovA).toFixed(3);
      r.$('slotF').style.opacity = 0; r.$('slotE').style.opacity = (1 - sm(t, 1063.3, 1063.9)).toFixed(3);
      if (r.vig) r.vig.style.opacity = (1 - sm(t, 1063.3, 1064.3)).toFixed(3); r.$('lamp').style.opacity = sm(t, 1063.3, 1064.4).toFixed(3);
      r.$('engcap').style.opacity = sm(t, 1064.0, 1064.6).toFixed(3);
      // the question, typeset word by word on the narration
      r.q.forEach((e, i) => { const a = sm(t, Q[i][1] - .06, Q[i][1] + .12); e.style.opacity = a.toFixed(3); e.style.transform = `scale(${(1 + .08 * (1 - a)).toFixed(3)})`; });
      // the pen's writing: characters ink in one by one; the tip rides the newest letter
      let tip = null, lift = 1, active = false;
      r.pieces.forEach(p => { const n = p.chars.length, k = clamp((t - p.a) / (p.b - p.a)) * n;
        p.chars.forEach((c, i) => { const f = clamp(k - i); c.style.opacity = (f > 0 ? .25 + .75 * Math.min(1, f * 1.6) : 0).toFixed(3); });
        if (t >= p.a && t <= p.b) { const i = Math.min(n - 1, Math.floor(k)), f = clamp(k - i), q = p.pos[i]; tip = [q[0] + q[2] * f, q[1] - Math.sin(f * Math.PI) * p.fs * .12]; lift = 0; active = true; } });
      if (!active) { // between pieces: lift, travel to the next start, set down; before the first: enter from the lower right; after the last: rest on the blank line
        const P = r.pieces; let prev = null, next = null; for (const p of P) { if (p.b < t) prev = p; else if (p.a > t && !next) next = p; }
        const endOf = p => { const q = p.pos[p.pos.length - 1]; return [q[0] + q[2], q[1]]; }, startOf = p => [p.pos[0][0], p.pos[0][1]];
        if (!prev) { const e = [1700, 1180]; const k = sm(t, next.a - 1.0, next.a); const s0 = startOf(next); tip = [lerp(e[0], s0[0], k), lerp(e[1], s0[1], k)]; lift = 1 - k * k; }
        else if (!next) { const e0 = endOf(prev), k = sm(t, 1095.7, 1096.75); tip = [lerp(e0[0], r.rest[0], k), lerp(e0[1], r.rest[1], k)]; lift = Math.sin(Math.PI * k) * .9 + (k < .02 ? .25 : 0) * (1 - k) ;
          const settle = sm(t, prev.b, prev.b + .25); lift = Math.max(lift, k < .01 ? settle * .35 : 0); }
        else { const e0 = endOf(prev), s1 = startOf(next), gap = next.a - prev.b, tr = Math.min(gap, .55), k = sm(t, next.a - tr, next.a); const up = sm(t, prev.b, prev.b + Math.min(.2, gap / 3));
          tip = [lerp(e0[0], s1[0], k), lerp(e0[1], s1[1], k)]; lift = Math.max(Math.sin(Math.PI * k), k < .5 ? up * .35 : 0) * Math.min(1, .35 + Math.hypot(s1[0] - e0[0], s1[1] - e0[1]) / 200); } }
      // the pen: a lifted pen rides higher and casts a softer, longer shadow
      const L = clamp(lift); r.pen.style.transform = `translate(${tip[0].toFixed(2)}px,${(tip[1] - 22 * L).toFixed(2)}px)`;
      r.nibg.setAttribute('transform', `rotate(${(34 + 4 * L).toFixed(2)}) scale(${(1.1 + .06 * L).toFixed(3)})`);
      r.pen.style.filter = `drop-shadow(${(10 + 26 * L).toFixed(1)}px ${(12 + 30 * L).toFixed(1)}px ${(5 + 10 * L).toFixed(1)}px rgba(20,10,0,${(.5 - .2 * L).toFixed(2)}))`;
      r.pen.style.opacity = sm(t, 1065.9, 1066.4).toFixed(3);
      // charts in ink on their beats
      const g = (id, v) => { const e = r.$(id); if (e) e.style.opacity = v.toFixed(3); }, grow = (id, v) => { const e = r.$(id); e.style.transform = `scaleY(${Math.max(.001, v).toFixed(4)})`; e.style.opacity = v > 0 ? 1 : 0; };
      const dash = (id, v) => r.$(id).setAttribute('stroke-dashoffset', (1 - clamp(v)).toFixed(4));
      dash('c1ax', ramp(t, 1073.4, 1073.75)); grow('c1b0', sm(t, 1073.6, 1074.1)); grow('c1b1', sm(t, 1073.85, 1074.25)); g('c1t0', sm(t, 1074.0, 1074.25)); g('c1t1', sm(t, 1074.2, 1074.45));
      g('c1l0', sm(t, 1073.7, 1074.0)); g('c1l1', sm(t, 1073.95, 1074.2)); g('c1f', sm(t, 1074.1, 1074.45));
      dash('c2ax', ramp(t, 1080.05, 1080.35)); for (let i = 0; i < 4; i++) grow('c2b' + i, sm(t, 1080.2 + i * .17, 1080.5 + i * .17)); g('c2l', sm(t, 1080.6, 1081.0));
      dash('c3r0', ramp(t, 1085.7, 1086.2)); g('c3t0', sm(t, 1085.95, 1086.25)); dash('c3p', ramp(t, 1086.0, 1086.6)); g('c3t2', sm(t, 1086.05, 1086.4));
      g('c3r1', sm(t, 1087.2, 1087.5)); g('c3h', sm(t, 1087.3, 1087.8) * .9); g('c3t1', sm(t, 1087.4, 1087.75));
      // "Returns:" typeset on its word; the blank line ruled after it
      const ra = sm(t, 1096.8, 1097.0); r.$('ret').style.opacity = ra.toFixed(3); r.$('ret').style.transform = `scale(${(1 + .08 * (1 - ra)).toFixed(3)})`;
      r.$('retl').style.transform = `scaleX(${Math.max(.001, sm(t, 1096.95, 1097.55)).toFixed(4)})`; r.$('retl').style.opacity = t < 1096.95 ? 0 : .7; } };
})();
