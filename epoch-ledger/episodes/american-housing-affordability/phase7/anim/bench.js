// render-cost benchmark: the approved K02 kitchen with the full 6B chain, the camera drifting
import { world, postChain, camPath, liveSand } from './rt.js';
import { buildS01 } from '../../phase6b/keyframes/s01.js';
export default async function () {
  const w = await world({ fov: 30, exposure: .9, envIntensity: .32 });
  const S = { scene: w.scene, camera: w.camera, renderer: w.renderer };
  const { glass } = buildS01(S, { jarFace: Math.atan2(2.6 - 7.7, 20.5 + 1.2) }); liveSand(glass);
  const q = new URLSearchParams(location.search).get('o') || '';
  if (q.includes('s')) { w.renderer.shadowMap.autoUpdate = false; w.renderer.shadowMap.needsUpdate = true; }
  postChain(w, { ao: q.includes('a') ? 0 : .9, aoRadius: .5, dof: q.includes('d') ? null : { focus: 21.5, aperture: .0005, maxblur: .005 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });
  const cp = camPath([{ t: 0, p: [2.6, 3, 20.5], l: [2.3, 2.75, -1], fov: 30 }, { t: 2, p: [2.2, 3, 19.5], l: [2.3, 2.75, -1], fov: 30 }]);
  return { shots: [{ t0: 0, t1: 99, world: w, frame: (t) => { glass.userData.setLevel(.3 + t * .05, t); return { cam: cp(t) }; } }] };
}
