// Phase 7 time-slip: two eras of the same room share one scene; a time front (a slightly raked plane) sweeps across it.
// Behind the front the older era is drawn, ahead of it the newer one, so the counter, the wall and the glass are rebuilt
// in place rather than dissolved. Surfaces glow faintly where the front is passing (a warm band, like light on the edge
// of a turning page), lights and the room's air (background, fog) change with the sweep, and both eras clip their
// shadows with the same plane so the light in the room is always consistent with what stands in it.
import { THREE } from './rt.js';

// era: a THREE.Group; side +1 = drawn where n·p > d (ahead of the front), -1 = drawn behind it
export function makeSlip(renderer, { normal = [1, 0, .18], glow = '#ffcf7a', width = .45 } = {}) {
  renderer.localClippingEnabled = true;
  const n = new THREE.Vector3(...normal).normalize();
  const U = { uN: { value: n.clone() }, uD: { value: -1e4 }, uW: { value: width }, uK: { value: 0 }, uCol: { value: new THREE.Color(glow) } };
  const planes = { '1': new THREE.Plane(n.clone(), 1e4), '-1': new THREE.Plane(n.clone().negate(), -1e4) };
  const eras = [];
  function patch(m) {
    if (m.userData.slipped) return; m.userData.slipped = true;
    const prev = m.onBeforeCompile;
    m.onBeforeCompile = (sh, r) => { if (prev) prev(sh, r); Object.assign(sh.uniforms, U);
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vSlipW;')
        .replace('#include <project_vertex>', '#include <project_vertex>\nvSlipW = (modelMatrix * vec4(transformed, 1.0)).xyz;');
      if (sh.fragmentShader.includes('#include <emissivemap_fragment>'))
        sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vSlipW; uniform vec3 uN, uCol; uniform float uD, uW, uK;')
          .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n{ float sd = abs(dot(vSlipW, uN) - uD); totalEmissiveRadiance += uCol * uK * exp(-sd / uW) * (0.55 + 0.45 * sin(vSlipW.y * 7.0 + vSlipW.z * 3.0)); }');
      else sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vSlipW;');
    };
    m.customProgramCacheKey = () => 'slip';
    m.needsUpdate = true;
  }
  function addEra(group, side, { clip = true } = {}) {
    const P = planes[String(side)];
    group.traverse(o => { if (o.userData.noSlip) return;
      const mats = o.material ? (Array.isArray(o.material) ? o.material : [o.material]) : [];
      for (const m of mats) { if (m.colorWrite === false) continue; if (clip) { m.clippingPlanes = [P]; m.clipShadows = true; } if (m.isMeshStandardMaterial) patch(m); }
      if (clip && o.customDepthMaterial) { o.customDepthMaterial.clippingPlanes = [P]; o.customDepthMaterial.clipShadows = true; } });
    eras.push({ group, side });
  }
  // d = signed position of the front along n; k = glow strength 0..1
  function set(d, k = 1) { U.uD.value = d; U.uK.value = k; planes['1'].constant = -d; planes['-1'].constant = d; }
  set(-1e4, 0);
  return { addEra, set, n, U };
}
// collect an era's lights (for the light change across the sweep) and its shadow-only window blockers
export function eraLights(group) { const L = [], blockers = []; group.traverse(o => { if (o.isLight) L.push([o, o.intensity]); if (o.isMesh && o.material && o.material.colorWrite === false) blockers.push(o); }); return { L, blockers }; }
