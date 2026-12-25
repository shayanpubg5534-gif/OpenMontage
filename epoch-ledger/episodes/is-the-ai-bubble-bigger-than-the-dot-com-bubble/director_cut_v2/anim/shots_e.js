// Sequence E (427.93–431.91 s) · "Even so, it shows the sheer scale of the expansion."
// A dense campus at warm dusk. The outline tower (line-work, a quantity not a building) grows out of the campus from
// "Even so" (428.18) and clears the cloud layer on "scale" (430.12), where the $5.5 trillion label lands with every
// qualifier; the camera tilts up with the rising top and settles on the approved composition.
(() => {
  const { clamp, ease, ease3, ramp, sm, lerp, camPath, V } = AN;
  const S = window.SHOTS;
  S.E = { t0: 427.9333, t1: 431.9, base: 'E', keepLabels: true, clear: 0, kind: 'FORECAST',
    badge: 'ECB FSR Nov 2026 · analysts\' estimates to 2030 · illustration, not to scale',
    labT: [['$5.5 trillion', 430.12]],
    build(w) { const r = w.refs; w.R.localClippingEnabled = true; r.plane = new THREE.Plane(V(0, -1, 0), 0);
      r.towerM.forEach(m => { m.clippingPlanes = [r.plane]; m.needsUpdate = true; });
      r.front = SB.glow(w.S, V(r.tx, 0, r.tz), 0xffe2a0, 1100, 0); r.cranes = w.cranes;
      w.labels.forEach(l => { if (l.html.includes('$5.5')) l.html = l.html.replace('<small>', '<small style="font-size:28px;margin-top:4px">'); });
      w.R.toneMappingExposure = 1.2; SB2.spot(w.S, V(-500, 500, 1200), V(-200, 0, -300), 0xffc8a0, 2.2e6, 3200, .45, .7, false);
      return r; },
    cam: camPath([{ t: 427.9333, p: V(-360, 300, 2350), l: V(0, 240, -400), fov: 56 }, { t: 430.5, p: V(-310, 440, 2140), l: V(0, 790, -400), fov: 56 }, { t: 431.9, p: V(-290, 470, 2060), l: V(0, 840, -400), fov: 56 }], { out: false }),
    update(w, r, t) { const x = ramp(t, 428.25, 430.6), k = x * x * (1.6 - .6 * x), h = 30 + (r.H + 200) * k; r.plane.constant = h;
      r.front.position.set(r.tx, Math.min(h, r.H), r.tz); r.front.material.opacity = .55 * sm(t, 428.25, 428.6) * (1 - sm(t, 430.3, 430.8));
      r.cranes.forEach((c, i) => c.rotation.y += 0); r.cranes[0].rotation.y = .8 + .12 * ramp(t, 427.9, 431.9); r.cranes[1].rotation.y = -.4 - .1 * ramp(t, 427.9, 431.9); } };
})();
