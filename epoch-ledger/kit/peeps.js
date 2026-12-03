/* Epoch Ledger production character layer: Open Peeps 2.5D people inside HyperFrames scenes.
 *
 * Promoted from the P10 fast compositor (charlab/p10/compose.mjs) and the P10 cut-out rig (charlab/p10/rig.mjs) under
 * PRODUCTION_AUDIT.md action A1. The artist's drawing is never redrawn or warped: each character is rasterised ONCE into
 * bitmap layers (contact/cast shadow, body, one head per expression, one per rig piece) at the size it is shown, with
 * the scene's light baked in; per frame only CSS transforms and visibility change, so a 1440p render stays fast.
 *
 * Build side: kit/peeps.py composes the identity (P12 continuity rules) and writes each character's spec.
 *
 *   Peeps.add('dale99', {svg, rig, host: '#q01a .stage', x: 820, y: 900, height: 520, facing: 'right',
 *                        faces: [[t, 'Calm'], ...], blinks: [[t0, t1], ...], nods: [[t, dur, amp?], ...],
 *                        tilts: [[t0, t1, deg], ...], shifts: [[t, dur, deg], ...], joints: {fore: [[t, deg], ...]},
 *                        path: [[t, x, y], ...], light: {side: 1, shadow: .26, rim: .3, tint, tintA, shade}, shadow: true,
 *                        zoom: 1.25})
 *   extras: unit (px per root unit, instead of height: one artist scale for everyone in a set), walk {stride, bob, rock}
 *           (a step cycle from the distance the path travels), gear {hat: {fill}, vest: {over, fill}} (safety gear drawn
 *           in the artist's line weight), props [{svg (root units), joint?, show: [[t0, t1]], moves: [[t, dx, dy, deg]], z}]
 *   Peeps.at(id, [x, y], joint?)   a root-unit point (a hand) → design px in the host, at the current frame (cables, tools)
 *   Peeps.onFrame(fn)               fn(t) after every character is posed (effects that follow a hand)
 *   Peeps.bind(tl, duration)       one timeline tween drives every character (deterministic under seek)
 *   Peeps.ready()                   rasterise everything, then window.__elReady('peeps') (kit.assemble ready_gate)
 *
 * Times are timeline seconds. `x, y` is the foot point and `height` the foot-to-head-top size in design pixels
 * (1920x1080 canvas) inside `host`; `zoom` is the largest camera zoom the shot applies, so layers stay sharp.
 * Original implementation (rigSVG, the lighting filter and the motion model are carried over from P10 unchanged).
 */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const ss = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); };
  const kf = (K, t, d = 0) => { if (!K || !K.length) return d; if (t <= K[0][0]) return K[0][1];
    for (let i = 1; i < K.length; i++) if (t < K[i][0]) { const u = ss((t - K[i - 1][0]) / (K[i][0] - K[i - 1][0])); return K[i - 1][1] + (K[i][1] - K[i - 1][1]) * u; }
    return K[K.length - 1][1]; };
  const kf2 = (K, t) => { if (t <= K[0][0]) return [K[0][1], K[0][2]];
    for (let i = 1; i < K.length; i++) if (t < K[i][0]) { const u = ss((t - K[i - 1][0]) / (K[i][0] - K[i - 1][0]));
      return [K[i - 1][1] + (K[i][1] - K[i - 1][1]) * u, K[i - 1][2] + (K[i][2] - K[i - 1][2]) * u]; }
    const L = K[K.length - 1]; return [L[1], L[2]]; };
  const load = src => new Promise((r, e) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => e(new Error('image load failed')); i.src = src; });
  const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; };

  // P10 cut-out rig (charlab/p10/rig.mjs, unchanged): pieces of the drawing rotate rigidly about joints
  function rigSVG(svg, spec, id) {
    const open = svg.match(/^<svg[^>]*>/)[0], inner = svg.slice(open.length, svg.lastIndexOf('</svg>'));
    const P = pts => pts.map(p => p.join(',')).join(' ');
    const kids = pid => spec.filter(s => (s.parent || null) === pid);
    const defs = [`<g id="${id}_src">${inner}</g>`];
    const maskOf = (mid, cuts) => cuts.length ? (defs.push(`<mask id="${mid}" maskUnits="userSpaceOnUse" x="-1e4" y="-1e4" width="3e4" height="3e4">` +
      `<rect x="-1e4" y="-1e4" width="3e4" height="3e4" fill="#fff"/>${cuts.map(c => `<polygon points="${P(c.cut)}" fill="#000"/>`).join('')}</mask>`), ` mask="url(#${mid})"`) : '';
    const piece = s => {
      defs.push(`<mask id="${id}_cp_${s.id}" maskUnits="userSpaceOnUse" x="-1e4" y="-1e4" width="3e4" height="3e4"><polygon points="${P(s.clip)}" fill="#fff"/></mask>`);
      const ch = kids(s.id);
      return `<g data-joint="${s.id}" data-pivot="${s.pivot.join(',')}">` + ch.filter(c => c.z === 'under').map(piece).join('') +
        `<g mask="url(#${id}_cp_${s.id})"><g${maskOf(`${id}_m_${s.id}`, ch)}><use href="#${id}_src"/></g></g>` + ch.filter(c => c.z !== 'under').map(piece).join('') + '</g>';
    };
    const top = kids(null);
    const body = `<g data-joint="body"${maskOf(`${id}_m_body`, top)}><use href="#${id}_src"/></g>`;
    const discs = spec.filter(s => s.disc).map(s => `<circle class="rig-disc" cx="${s.pivot[0]}" cy="${s.pivot[1]}" r="${s.disc.r}" fill="${s.disc.fill}" stroke="${s.disc.stroke || '#1e1b19'}" stroke-width="${s.disc.width || 10}"/>`).join('');
    const holes = spec.filter(s => s.hole).map(s => `<polygon class="rig-hole" points="${P(s.cut)}" fill="${s.hole}"/>`).join('');
    const out = discs + holes + top.filter(s => s.z === 'under').map(piece).join('') + body + top.filter(s => s.z !== 'under').map(piece).join('');
    const caps = spec.flatMap(s => s.caps || []).map(([x, y, r]) => `<circle class="rig-cap" cx="${x}" cy="${y}" r="${r}" fill="#1e1b19"/>`).join('');
    return `${open}<defs>${defs.join('')}</defs>${out}${caps}</svg>`;
  }

  async function raster(svgText, box, k) {
    const [x0, y0, w, h] = box;
    const s = svgText.replace(/^<svg([^>]*?) viewBox="[^"]*"/, '<svg$1').replace(/^<svg/, '<svg viewBox="' + [x0, y0, w, h].join(' ') + '" width="' + Math.round(w * k) + '" height="' + Math.round(h * k) + '"');
    const im = await load('data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(s))));
    const cv = canvas(w * k, h * k); cv.getContext('2d').drawImage(im, 0, 0, cv.width, cv.height); return cv;
  }
  const place = (el, x, y, w, h) => { el.style.position = 'absolute'; el.style.display = 'block'; el.style.left = x + 'px'; el.style.top = y + 'px';
    el.style.width = w + 'px'; el.style.height = h + 'px'; return el; };

  // P10 window light (unchanged): form shadow away from the light, a warm rim towards it, an ambient tint; ink never lit
  function lightFilter(L, lx, u) {
    return '<filter id="lt" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">' +
      '<feOffset in="SourceAlpha" dx="' + (-14 * lx * u) + '" dy="' + (4 * u) + '" result="o"/><feComposite in="SourceAlpha" in2="o" operator="out" result="b"/><feGaussianBlur in="b" stdDeviation="' + 3 * u + '" result="b2"/>' +
      '<feComposite in="b2" in2="SourceAlpha" operator="in" result="b3"/><feFlood flood-color="' + L.shade + '" flood-opacity="' + L.shadow + '"/><feComposite in2="b3" operator="in" result="sh"/>' +
      '<feOffset in="SourceAlpha" dx="' + (5 * lx * u) + '" dy="' + (8 * u) + '" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="c"/><feGaussianBlur in="c" stdDeviation="' + 2 * u + '" result="c2"/>' +
      '<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.2 2.4 0.4 0 -0.75" result="lum"/>' +
      '<feComposite in="c2" in2="lum" operator="in" result="c3"/><feFlood flood-color="#ffe6bd" flood-opacity="' + L.rim + '"/><feComposite in2="c3" operator="in" result="rim"/>' +
      '<feFlood flood-color="' + L.tint + '" flood-opacity="' + L.tintA + '"/><feComposite in2="SourceAlpha" operator="in" result="amb"/>' +
      '<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="amb"/><feMergeNode in="sh"/><feMergeNode in="rim"/></feMerge></filter>';
  }

  const specs = {}, C = {};
  let stageZoom = 1;

  async function build(id, c) {
    const host = typeof c.host === 'string' ? document.querySelector(c.host) : c.host;
    if (!host) throw new Error('host not found: ' + c.host);
    const pieces = c.rig || [];
    // measure the plain drawing in root units: foot, neck, head top, extent (P10)
    const tmp = document.createElement('div'); tmp.style.cssText = 'position:absolute;left:-99999px;top:0'; tmp.innerHTML = c.svg; document.body.appendChild(tmp);
    const ts = tmp.querySelector('svg'), tvb = ts.viewBox.baseVal; ts.setAttribute('width', tvb.width); ts.setAttribute('height', tvb.height);
    const m0 = ts.getCTM().inverse(), pt = (el, x, y) => { const p = new DOMPoint(x, y).matrixTransform(m0.multiply(el.getCTM())); return [p.x, p.y]; };
    const BE = ts.querySelector('#BODY'), HE = ts.querySelector('#Head') || ts.querySelector('#HEAD');
    const bb = BE.getBBox(), hb = HE.getBBox(), rg = ts.querySelector('g'), rb = rg.getBBox();     // measured before any gear,
    const foot = pt(BE, bb.x + bb.width * 0.5, bb.y + bb.height), neck = pt(HE, hb.x + hb.width * .45, hb.y + hb.height * .93), top = pt(HE, hb.x, hb.y)[1];
    const r0 = pt(rg, rb.x, rb.y), r1 = pt(rg, rb.x + rb.width, rb.y + rb.height);                     // so a hat never rescales a person
    if (c.gear) wear(ts, BE, HE, m0, c.gear);
    const svgSrc = c.gear ? new XMLSerializer().serializeToString(ts).replace(/ width="[^"]*" height="[^"]*"/, '') : c.svg;
    const svg = pieces.length ? rigSVG(svgSrc, pieces, 'r_' + id) : svgSrc;
    tmp.remove();
    const s = c.unit || c.height / (foot[1] - top), flip = c.facing === 'left' ? -1 : 1;
    const k = s * (c.zoom || 1.25) * stageZoom * (window.devicePixelRatio || 1);
    const mg = (r1[0] - r0[0]) * 0.18, box = [r0[0] - mg, r0[1] - mg, r1[0] - r0[0] + 2 * mg, r1[1] - r0[1] + 2 * mg];
    const lx = (c.light && c.light.side != null ? c.light.side : 1) * flip, u = 1.5;
    const L = { shadow: .26, rim: .30, tint: '#f3d9b0', tintA: .07, shade: '#2a170d', ...(c.light || {}) };
    const LIGHT = lightFilter(L, lx, u);
    const base = new DOMParser().parseFromString(svg, 'image/svg+xml').documentElement;
    const variant = (mod, lit = true) => { const d = base.cloneNode(true); const src = pieces.length ? d.querySelector('defs > g') : d.querySelector('g'); mod(d, src);
      if (lit) { const df = document.createElementNS(NS, 'defs'); df.innerHTML = LIGHT; d.insertBefore(df, d.firstChild); const g = document.createElementNS(NS, 'g'); g.setAttribute('filter', 'url(#lt)');
        [...src.childNodes].forEach(n => g.appendChild(n)); src.appendChild(g); }
      return new XMLSerializer().serializeToString(d); };
    const hide = el => el && el.setAttribute('display', 'none');
    const headOf = src => src.querySelector('#Head') || src.querySelector('#HEAD');
    const ch = document.createElement('div'); ch.className = 'peep'; ch.dataset.peep = id;
    ch.style.cssText = 'position:absolute;left:0;top:0;width:1px;height:1px;transform-origin:0 0;pointer-events:none;z-index:' + (c.z || 0);
    host.appendChild(ch);
    const layer = async (mod, lit = true) => place(await raster(variant(mod, lit), box, k), box[0], box[1], box[2], box[3]);
    if (c.shadow !== false) ch.appendChild(await layer(d => { const g = document.createElementNS(NS, 'g');
      g.innerHTML = '<defs><filter id="sil" x="-50%" y="-50%" width="200%" height="200%"><feColorMatrix in="SourceAlpha" type="matrix" values="0 0 0 0 .08  0 0 0 0 .05  0 0 0 0 .03  0 0 0 .22 0"/><feGaussianBlur stdDeviation="' + 9 * u + '"/></filter>' +
        '<radialGradient id="ct"><stop offset="0" stop-color="#140c06" stop-opacity=".55"/><stop offset="1" stop-color="#140c06" stop-opacity="0"/></radialGradient></defs>';
      const cast = document.createElementNS(NS, 'g'); cast.setAttribute('filter', 'url(#sil)');
      cast.setAttribute('transform', 'translate(' + foot[0] + ' ' + foot[1] + ') matrix(1 0 ' + (-0.35 * lx) + ' -0.14 0 0) translate(' + (-foot[0]) + ' ' + (-foot[1]) + ')');
      [...d.childNodes].filter(n => n.nodeName !== 'defs').forEach(n => cast.appendChild(n)); g.appendChild(cast);
      const w = (r1[0] - r0[0]) * .42; g.insertAdjacentHTML('afterbegin', '<ellipse cx="' + foot[0] + '" cy="' + foot[1] + '" rx="' + w + '" ry="' + w * .17 + '" fill="url(#ct)"/>'); d.appendChild(g); }, false));
    const keepOnly = (d, keep) => { const kj = d.querySelector('[data-joint="' + keep + '"]');
      d.querySelectorAll('[data-joint]').forEach(n => { if (n !== kj && !n.contains(kj) && !kj.contains(n)) n.remove(); });
      d.querySelectorAll('[data-joint]').forEach(n => { if (n !== kj && n.contains(kj)) [...n.children].forEach(q => { if (!q.contains(kj) && q !== kj) q.remove(); }); });
      kj.removeAttribute('transform'); kj.querySelectorAll('[data-joint]').forEach(n => n.remove());
      d.querySelectorAll('.rig-cap').forEach(n => n.remove()); if (keep !== 'body') d.querySelectorAll('.rig-disc,.rig-hole').forEach(n => n.remove()); };
    const JP = {};
    const pieceLayer = async sp => { const el = await layer((d, src) => { keepOnly(d, sp.id); hide(headOf(src)); });
      const wrap = document.createElement('div'); place(wrap, 0, 0, 1, 1); wrap.style.transformOrigin = sp.pivot[0] + 'px ' + sp.pivot[1] + 'px'; wrap.appendChild(el); JP[sp.id] = wrap;
      for (const kid of pieces.filter(q => q.parent === sp.id)) wrap.appendChild(await pieceLayer(kid)); return wrap; };
    for (const sp of pieces.filter(q => !q.parent && q.z === 'under')) ch.appendChild(await pieceLayer(sp));
    const body = await layer((d, src) => { if (pieces.length) keepOnly(d, 'body'); hide(headOf(src)); }); ch.appendChild(body);
    for (const sp of pieces.filter(q => !q.parent && q.z !== 'under')) ch.appendChild(await pieceLayer(sp));
    if (pieces.some(q => q.caps)) ch.appendChild(await layer(d => { d.querySelectorAll('[data-joint],.rig-disc,.rig-hole').forEach(n => n.remove()); }, false));
    const heads = {}, faces = c.faces && c.faces.length ? c.faces : [[0, 'Calm']];
    for (const f of [...new Set(faces.map(x => x[1]).concat(['Eyes Closed']))]) {
      const el = await layer((d, src) => { if (pieces.length) { keepOnly(d, 'body'); d.querySelectorAll('.rig-disc,.rig-hole').forEach(n => n.remove()); } hide(src.querySelector('#BODY'));
        const fs = src.querySelectorAll('[data-face]'); if (fs.length && ![...fs].some(g => g.getAttribute('data-face') === f)) throw new Error(id + ': no face "' + f + '" in its drawing');
        fs.forEach(g => g.setAttribute('style', 'display:' + (g.getAttribute('data-face') === f ? 'inline' : 'none'))); });
      el.style.transformOrigin = (neck[0] - box[0]) + 'px ' + (neck[1] - box[1]) + 'px'; el.style.visibility = 'hidden'; ch.appendChild(el); heads[f] = el; }
    body.style.transformOrigin = (foot[0] - box[0]) + 'px ' + (foot[1] - box[1]) + 'px';
    // held props: drawn in the character's own root units, lit like it, carried by a joint (or the body)
    const props = [];
    for (const [i, pr] of (c.props || []).entries()) {
      const pb = pr.box || box, open = svg.match(/^<svg[^>]*>/)[0];
      const ptxt = open + '<defs>' + LIGHT + '</defs><g' + (pr.lit === false ? '' : ' filter="url(#lt)"') + '>' + pr.svg + '</g></svg>';
      const el = place(await raster(ptxt, pb, k), pb[0], pb[1], pb[2], pb[3]);
      const wrap = document.createElement('div'); place(wrap, 0, 0, 1, 1); wrap.appendChild(el);
      const host2 = pr.joint && JP[pr.joint] ? JP[pr.joint] : ch;
      if (pr.z === 'under') host2.insertBefore(wrap, host2 === ch ? body : host2.firstChild); else host2.appendChild(wrap);
      props.push({ wrap, pr });
    }
    C[id] = { c: { ...c, faces }, ch, body, heads, P: JP, foot, neck, s, flip, phase: id.length * 1.7, shown: [], props, pieces, st: {} };
  }

  function faceAt(c, t) {
    if ((c.blinks || []).some(([a, b]) => t >= a && t < b)) return ['Eyes Closed', null];
    let cur = c.faces[0][1], prev = null, since = 99;
    for (const [ft, f] of c.faces) if (t >= ft) { prev = cur; cur = f; since = t - ft; }
    return since < 0.1 && prev && prev !== cur ? [cur, [prev, 1 - since / 0.1]] : [cur, null];
  }
  function headAngle(c, t) {
    let a = 0;
    for (const [t0, t1, deg] of c.tilts || []) a += deg * ss((t - t0) / 0.6) * (1 - ss((t - (t1 - 0.6)) / 0.6));
    for (const [tn, d, amp = 6.5] of c.nods || []) { const u = (t - tn) / d; if (u > 0 && u < 1) a += amp * Math.sin(Math.PI * u) * (1 - 0.35 * u); }
    return a;
  }
  function sway(c, t, ph) { let a = 0.3 * Math.sin(2 * Math.PI * t / 5.3 + ph); for (const [ts, d, deg] of c.shifts || []) a += deg * ss((t - ts) / d); return a; }

  function frame(t) {
    for (const X of Object.values(C)) {
      const c = X.c, br = Math.sin(2 * Math.PI * t / 3.7 + X.phase), sw = sway(c, t, X.phase);
      let [x, y] = c.path && c.path.length ? kf2(c.path, t) : [c.x, c.y], rock = 0;
      if (c.walk && c.path && c.path.length > 1) {        // a step cycle from the distance actually travelled: the body rises
        const d = travelled(c.path, t), ph = Math.PI * d / (c.walk.stride || 0.32 * c.height);   // over each stride
        y -= (c.walk.bob != null ? c.walk.bob : 0.018 * c.height) * Math.abs(Math.sin(ph)); rock = (c.walk.rock != null ? c.walk.rock : 1.2) * Math.sin(ph); }
      const rot = (sw + rock) * X.flip;
      X.ch.style.transform = 'translate(' + x + 'px,' + y + 'px) rotate(' + rot + 'deg) scale(' + X.flip * X.s + ',' + X.s + ') translate(' + (-X.foot[0]) + 'px,' + (-X.foot[1]) + 'px)';
      X.st = { t, x, y, rot };
      X.body.style.transform = 'scale(1,' + (1 + 0.006 * br) + ')';
      X.shown.forEach(e => { e.style.visibility = 'hidden'; e.style.opacity = 1; }); X.shown = [];
      const lift = -(X.foot[1] - X.neck[1]) * 0.006 * br, ha = headAngle(c, t), [fc, dis] = faceAt(c, t);
      for (const [nm, op] of [[fc, 1]].concat(dis ? [[dis[0], dis[1]]] : [])) { const e = X.heads[nm]; if (!e) continue;
        e.style.visibility = 'inherit'; e.style.opacity = op; e.style.transform = 'translate(0px,' + lift + 'px) rotate(' + ha + 'deg)'; X.shown.push(e); }
      if (c.joints) for (const [j, K] of Object.entries(c.joints)) if (X.P[j]) X.P[j].style.transform = 'rotate(' + kf(K, t) + 'deg)';
      for (const { wrap, pr } of X.props) {
        const on = !pr.show || pr.show.some(([a, b]) => t >= a && t < b); wrap.style.visibility = on ? 'inherit' : 'hidden';
        if (on && pr.moves) { const K = pr.moves, dx = kf(K.map(m => [m[0], m[1]]), t), dy = kf(K.map(m => [m[0], m[2]]), t), r = kf(K.map(m => [m[0], m[3] || 0]), t);
          const o = pr.origin || [0, 0]; wrap.style.transformOrigin = o[0] + 'px ' + o[1] + 'px'; wrap.style.transform = 'translate(' + dx + 'px,' + dy + 'px) rotate(' + r + 'deg)'; } }
    }
    for (const fn of hooks) fn(t);
  }
  // cumulative distance along a keyframed path up to time t (for the step cycle)
  function travelled(K, t) { let d = 0, p = kf2(K, K[0][0]); const t1 = Math.min(t, K[K.length - 1][0]);
    for (let u = K[0][0] + 1 / 30; u <= t1 + 1e-6; u += 1 / 30) { const q = kf2(K, u); d += Math.hypot(q[0] - p[0], q[1] - p[1]); p = q; } return d; }
  // a root-unit point of a character (optionally on a joint) → design px in its host, at the last frame drawn
  function at(id, p, joint) {
    const X = C[id]; if (!X) return [0, 0]; let [x, y] = p;
    for (let j = joint; j; ) { const sp = X.pieces.find(q => q.id === j); if (!sp) break; const a = kf((X.c.joints || {})[j], X.st.t) * Math.PI / 180;
      const dx = x - sp.pivot[0], dy = y - sp.pivot[1]; x = sp.pivot[0] + dx * Math.cos(a) - dy * Math.sin(a); y = sp.pivot[1] + dx * Math.sin(a) + dy * Math.cos(a); j = sp.parent; }
    const u = (x - X.foot[0]) * X.flip * X.s, v = (y - X.foot[1]) * X.s, r = X.st.rot * Math.PI / 180;
    return [X.st.x + u * Math.cos(r) - v * Math.sin(r), X.st.y + u * Math.sin(r) + v * Math.cos(r)];
  }
  const hooks = [];

  // occupational safety gear, drawn onto the artist's figure in its own line weight before it is rasterised, so it is
  // lit, shadowed and carried by the head and body exactly like the drawing (hard hat on the head; hi-vis vest clipped
  // to the top garment's own shape, sleeves left uncovered)
  function wear(ts, BE, HE, m0, g) {
    const rootOf = el => m0.multiply(el.getCTM()), FE = ts.querySelector('#FACE'), inkW = g.ink || 12, INK = '#1e1b19';
    const mk = (parent, html) => { const n = document.createElementNS(NS, 'g'); n.innerHTML = html; parent.appendChild(n); return n; };
    if (g.hat) {
      const L = HE.getCTM().inverse().multiply(FE.getCTM()), fb = FE.getBBox(), hb = HE.getBBox();
      const a = new DOMPoint(fb.x, fb.y).matrixTransform(L), b = new DOMPoint(fb.x + fb.width, fb.y + fb.height).matrixTransform(L);
      const fw = b.x - a.x, cx = a.x + fw * (g.hat.cx != null ? g.hat.cx : .22), hw = Math.max(fw * 1.02, Math.min(hb.width * .49, fw * (g.hat.maxw || 1.32))) * (g.hat.scale || 1);
      const by = a.y - fw * (g.hat.lift != null ? g.hat.lift : .06), top = by - hw * (g.hat.tall || .98), f = g.hat.fill || '#f2c230';
      const dome = `M${cx - hw} ${by} C${cx - hw} ${top + .3 * (by - top)} ${cx - .6 * hw} ${top} ${cx} ${top} C${cx + .6 * hw} ${top} ${cx + hw} ${top + .3 * (by - top)} ${cx + hw} ${by} Z`;
      const brim = `M${cx - hw * 1.08} ${by - hw * .05} H${cx + hw * 1.42} Q${cx + hw * 1.5} ${by + hw * .06} ${cx + hw * 1.38} ${by + hw * .1} H${cx - hw * 1.08} Q${cx - hw * 1.16} ${by + hw * .02} ${cx - hw * 1.08} ${by - hw * .05} Z`;
      mk(HE, `<path d="${dome}" fill="${f}" stroke="${INK}" stroke-width="${inkW}" stroke-linejoin="round"/>` +
        `<path d="M${cx + hw * .1} ${top + 4} Q${cx + hw * .16} ${(top + by) / 2} ${cx + hw * .12} ${by - 6}" stroke="${INK}" stroke-width="${inkW * .6}" fill="none" stroke-linecap="round"/>` +
        `<path d="M${cx - hw * .62} ${top + (by - top) * .34} Q${cx - hw * .4} ${top + (by - top) * .12} ${cx - hw * .08} ${top + (by - top) * .08}" stroke="#fff" stroke-width="${inkW * 1.3}" fill="none" opacity=".55" stroke-linecap="round"/>` +
        `<path d="${brim}" fill="${f}" stroke="${INK}" stroke-width="${inkW}" stroke-linejoin="round"/>` + (g.hat.badge ? `<circle cx="${cx + hw * .55}" cy="${by - (by - top) * .38}" r="${hw * .12}" fill="${g.hat.badge}" stroke="${INK}" stroke-width="${inkW * .5}"/>` : ''));
    }
    if (g.vest) {
      const want = String(g.vest.over).toLowerCase(), paths = [...BE.querySelectorAll('path')].filter(p => (p.getAttribute('fill') || '').toLowerCase() === want);
      if (!paths.length) throw new Error('vest: no garment of colour ' + want + ' on the body');
      const fb = FE.getBBox(), F = rootOf(FE), fa = new DOMPoint(fb.x, fb.y).matrixTransform(F), fz = new DOMPoint(fb.x + fb.width, fb.y + fb.height).matrixTransform(F);
      const fw = fz.x - fa.x, cx = fa.x + fw * (g.vest.cx != null ? g.vest.cx : .05), hw = fw * (g.vest.half || 1.0), V = g.vest;
      for (const p of paths) {
        const R = rootOf(p.parentNode), pb = p.getBBox(), q = [[pb.x, pb.y], [pb.x + pb.width, pb.y + pb.height]].map(([x, y]) => new DOMPoint(x, y).matrixTransform(R));
        const y0 = Math.min(q[0].y, q[1].y), y1 = Math.max(q[0].y, q[1].y), H = y1 - y0, inv = R.inverse(), cid = 'vest' + Math.random().toString(36).slice(2, 8);
        const m = `matrix(${inv.a} ${inv.b} ${inv.c} ${inv.d} ${inv.e} ${inv.f})`, vy = y0 + H * (V.neck || .3);
        const shape = `M${cx - hw} ${y0 - 40} H${cx - hw * .34} L${cx} ${vy} L${cx + hw * .34} ${y0 - 40} H${cx + hw} V${y1 + 40} H${cx - hw} Z`;
        const band = yy => `<rect x="${cx - hw - 20}" y="${yy}" width="${2 * hw + 40}" height="${H * .075}" fill="#d9dcd6" stroke="${INK}" stroke-width="${inkW * .5}"/>`;
        const n = document.createElementNS(NS, 'g');
        n.innerHTML = `<clipPath id="${cid}"><path d="${p.getAttribute('d')}"${p.getAttribute('transform') ? ` transform="${p.getAttribute('transform')}"` : ''}/></clipPath>` +
          `<g clip-path="url(#${cid})"><g transform="${m}"><path d="${shape}" fill="${V.fill || '#cfe03a'}" stroke="${INK}" stroke-width="${inkW}" stroke-linejoin="round"/>` +
          band(y0 + H * .56) + band(y0 + H * .74) + `</g></g>`;
        p.after(n);
      }
    }
  }

  window.Peeps = {
    add(id, spec) { if (specs[id]) throw new Error('duplicate character id ' + id); specs[id] = spec; },
    at, onFrame(fn) { hooks.push(fn); },
    bind(tl, duration) { tl.to({}, { duration, ease: 'none', onUpdate() { frame(tl.time()); } }, 0); },
    frame,
    async ready(gate = 'peeps') {
      try {
        stageZoom = (document.documentElement.clientWidth || 1920) / 1920;
        for (const [id, c] of Object.entries(specs)) await build(id, c);
        frame(0);
        if (window.__elReady) window.__elReady(gate); else (window.__elPending = window.__elPending || []).push(gate);
      } catch (e) {
        if (window.__elFail) window.__elFail(gate, String(e && e.message || e)); else throw e;
      }
    },
    _rigSVG: rigSVG,
  };
})();
