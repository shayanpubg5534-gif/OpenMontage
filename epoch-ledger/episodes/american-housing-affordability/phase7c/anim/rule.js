// Phase 7C · the folding rule. A carpenter's zig-zag rule whose segments are years: ten hinged leaves, each printed
// with twelve month ticks (the half-year tick longer) and its year numeral at the graduation it ends on, as a real rule
// prints its inch numerals. The rule is the cold open's one instrument for the down-payment clock (Phase 7C concept A1,
// approved 2026-12-12): it replaces the hourglasses and the tag card.
//
// Physics of the pose: hinge pins are vertical (the rule lies flat), so a leaf opens by swinging half a turn in the
// plane of the counter about the joint it shares with the last open leaf, carrying the still-folded bundle with it.
// The bundle sits on top of the open leaves and settles one layer down as each swing ends. setOpen(k) is a pure
// function of k (0 = fully folded, n = fully open; fractional k = the swing of leaf floor(k)+1 in progress).
import { THREE, clamp, ease3 } from '../../phase7/anim/rt.js';
import { std, mesh, rng } from '../../phase6b/keyframes/lib.js';

export const STY = {
  // 2025: a yellow-lacquered rule with black graduations and bright steel joints
  y2025: { wood: '#e3b935', side: '#c99c25', ink: '#1a1814', red: '#b52f27', joint: '#cfd3d6', rough: .42, grain: 'rgba(150,100,20,' },
  // 1970 and 1981: natural boxwood with brass joints
  wood: { wood: '#d9b47c', side: '#b98f58', ink: '#20140b', red: '#9e2b24', joint: '#b8914f', rough: .55, grain: 'rgba(120,70,25,' },
  // 1970 and 1981: the white-enamelled wooden rule of the period, black graduations, red year words, brass joints;
  // it stays legible on the harvest-gold laminate and on the walnut desk
  enamel: { wood: '#f1ece0', side: '#d8d0bf', ink: '#17130f', red: '#a82a22', joint: '#b8914f', rough: .38, grain: 'rgba(120,110,90,', grainA: .35 },
};

function faceTex(i, n, st, L, W, seed) {
  const PX = 2048, PY = Math.round(PX * W / L), c = document.createElement('canvas'); c.width = PX; c.height = PY; const g = c.getContext('2d');
  const r = rng(seed + i * 7);
  g.fillStyle = st.wood; g.fillRect(0, 0, PX, PY);
  for (let q = 0; q < 70; q++) { g.strokeStyle = st.grain + ((.05 + r() * .1) * (st.grainA || 1)) + ')'; g.lineWidth = 1 + r() * 3; g.beginPath(); const y = r() * PY; g.moveTo(0, y);
    for (let x = 0; x <= PX; x += 64) g.lineTo(x, y + Math.sin(x / 300 + q) * 4); g.stroke(); }
  g.fillStyle = 'rgba(0,0,0,.18)'; g.fillRect(0, 0, PX, 3); g.fillRect(0, PY - 3, PX, 3);
  // month ticks on both long edges; the half-year tick is the longest, quarters next
  g.fillStyle = st.ink;
  for (let k = 1; k < 12; k++) { const x = k / 12 * PX, len = k === 6 ? .34 : k % 3 === 0 ? .22 : .14, w = k === 6 ? 7 : 5;
    g.fillRect(x - w / 2, 0, w, PY * len); g.fillRect(x - w / 2, PY * (1 - len), w, PY * len); }
  // the year line at the leaf's far end (the joint), and the year numeral just before it, as rules print inches
  g.fillRect(PX - 6, 0, 6, PY * .42); g.fillRect(PX - 6, PY * .58, 6, PY * .42);
  g.font = `800 ${Math.round(PY * .58)}px Inter`; g.textAlign = 'right'; g.textBaseline = 'middle'; g.fillStyle = st.ink;
  g.fillText(String(i), PX - PY * .5, PY * .53);
  if (i === 1) { g.font = `800 ${Math.round(PY * .3)}px Inter`; g.textAlign = 'left'; g.fillStyle = st.red; g.fillText('YEARS', PY * .9, PY * .52); g.fillStyle = st.ink; }
  const T = new THREE.CanvasTexture(c); T.colorSpace = THREE.SRGBColorSpace; T.anisotropy = 16; return T;
}

export function makeRule({ n = 10, L = 1.55, W = .18, T = .042, style = 'y2025', seed = 5 } = {}) {
  const st = STY[style], group = new THREE.Group(), leaves = [];
  const sideM = std({ color: st.side, roughness: st.rough + .1 }), jointM = std({ color: st.joint, metalness: 1, roughness: .3 });
  for (let i = 1; i <= n; i++) {
    const topM = std({ map: faceTex(i, n, st, L, W, seed), roughness: st.rough });
    const geo = new THREE.BoxGeometry(L, T, W); geo.translate(L / 2, 0, 0);
    const leaf = new THREE.Mesh(geo, [sideM, sideM, topM, sideM, sideM, sideM]); leaf.castShadow = leaf.receiveShadow = true;
    // joint: a riveted disc where this leaf meets the one before; the first leaf carries a brass end cap instead
    if (i > 1) { const rv = mesh(new THREE.CylinderGeometry(W * .3, W * .3, T * 1.25, 24), jointM, 0, T * .2, 0, leaf); rv.castShadow = false; }
    else { mesh(new THREE.BoxGeometry(L * .035, T * 1.15, W * 1.06), jointM, L * .0175, 0, 0, leaf); }
    group.add(leaf); leaves.push(leaf);
  }
  // pose: k in [0, n]
  function setOpen(k) {
    k = clamp(k, 0, n); const m = Math.min(n, Math.floor(k + 1e-9)), s = ease3(k - m);
    const phi = Math.PI * (1 - s), dx = Math.cos(phi), dz = Math.sin(phi), lift = T * 1.4 * Math.sin(Math.PI * s), base = T * (1 - s);
    for (let i = 1; i <= n; i++) { const lf = leaves[i - 1];
      if (i <= m) { lf.position.set((i - 1) * L, T / 2, 0); lf.rotation.set(0, 0, 0); continue; }
      const j = i - (m + 1), P = m * L, fwd = j % 2 === 0;
      const ax = fwd ? dx : -dx, az = fwd ? dz : -dz;
      const sx = fwd ? P : P + L * dx, sz = fwd ? 0 : L * dz;
      lf.position.set(sx, T / 2 + base + lift + j * T * 1.02, sz); lf.rotation.set(0, -Math.atan2(az, ax), 0);
    }
  }
  setOpen(n);
  return { group, leaves, setOpen, L, W, T, n, at: x => x * L };
}

// a carpenter's crow's-foot mark in red pencil: a straight stroke across the line of the rule and a V pointing at it
export function makeMark({ color = '#b52f27', len = .9, seed = 3 } = {}) {
  const g = new THREE.Group(), r = rng(seed);
  const m = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: .9, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  const stroke = (x0, z0, x1, z1, w) => { const dx = x1 - x0, dz = z1 - z0, l = Math.hypot(dx, dz);
    const s = new THREE.Mesh(new THREE.PlaneGeometry(l, w), m); s.rotation.x = -Math.PI / 2; s.rotation.z = Math.atan2(-dz, dx) ; s.position.set((x0 + x1) / 2, .004 + r() * .0005, (z0 + z1) / 2); s.renderOrder = 2; g.add(s); return s; };
  stroke(0, -len / 2, 0, len / 2, .035);                 // across the rule (rule runs along x; the stroke along z)
  stroke(-.2, -len / 2 - .32, 0, -len / 2 - .02, .03);   // the V, on the far side, pointing at the stroke
  stroke(.2, -len / 2 - .32, 0, -len / 2 - .02, .03);
  return g;
}
