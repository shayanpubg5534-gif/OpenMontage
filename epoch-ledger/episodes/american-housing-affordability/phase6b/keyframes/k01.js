// K01 · s01a frame 1 (0:01) · w1 2025 kitchen, 7 a.m. The hourglass wears its complete model tag from the first frame.
// 6B: a low, close hero angle on the glass, shallow focus, the tag in the focal plane; the figure says what 9.5 is.
import { setup, done } from './lib.js';
import { buildS01 } from './s01.js';
const S = await setup({ fov: 28, exposure: .9, envIntensity: .32 });
buildS01(S);
S.camera.position.set(-.2, 1.2, 12.6); S.camera.lookAt(-.4, 2.05, -1); S.camera.updateProjectionMatrix();
const plate = new URLSearchParams(location.search).get('plate');
await done(S, 'k01', plate ? {} : { badges: ['MD', 'C'], credit: 'Census Bureau: CPS ASEC H-5; New Residential Sales',
  html: `<div class="fig" style="right:96px;top:130px;text-align:right;font-size:180px;color:#b0700f;background:rgba(248,244,236,.72);backdrop-filter:blur(14px);padding:26px 34px 24px;border-radius:16px;box-shadow:0 8px 30px rgba(40,40,50,.12)">9.5<span style="font-size:92px;font-weight:600;color:#2a3140;margin-left:22px">years</span>
  <div style="font:600 40px/1.25 Inter;color:#2a3140;margin-top:14px;letter-spacing:0">modeled time to save<br>a 20% down payment</div></div>` },
  { ao: .9, aoRadius: .5, dof: { focus: 12.5, aperture: .0007, maxblur: .006 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });
