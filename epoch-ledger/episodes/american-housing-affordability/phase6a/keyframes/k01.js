// K01 · s01a frame 1 (0:01) · w1 2025 kitchen, 7 a.m. The hourglass wears its complete model tag from the first frame.
import { setup, done } from './lib.js';
import { buildS01 } from './s01.js';
const S = await setup({ fov: 30, exposure: 1.0, envIntensity: .3 });
buildS01(S);
S.camera.position.set(.3, 2.2, 12.5); S.camera.lookAt(.3, 1.2, -1);
await done(S, 'k01', { badges: ['MD', 'C'], credit: 'Census Bureau: CPS ASEC H-5; New Residential Sales',
  html: `<div class="fig" style="left:1110px;top:120px;font-size:170px;color:#b8791a;text-shadow:0 3px 0 rgba(255,255,255,.35)">9.5<span style="font-size:84px;font-weight:600;color:#2a3140;margin-left:22px">years</span></div>` });
