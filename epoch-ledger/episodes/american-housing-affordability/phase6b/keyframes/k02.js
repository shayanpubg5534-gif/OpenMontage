// K02 · s01a (0:08) · the motivated pull back that reveals the down-payment jar; the tag stays in frame.
// 6B: the jar is heavier, lidded and labelled to camera; the camera arcs a little right so the jar reads as the goal.
import { setup, done } from './lib.js';
import { buildS01 } from './s01.js';
const S = await setup({ fov: 30, exposure: .9, envIntensity: .32 });
const cam = [2.6, 3.0, 20.5];
buildS01(S, { jarFace: Math.atan2(cam[0] - 7.7, cam[2] + 1.2) });
S.camera.position.set(...cam); S.camera.lookAt(2.3, 2.75, -1);
const plate = new URLSearchParams(location.search).get('plate');
await done(S, 'k02', plate ? { nocap: true } : { badges: ['MD', 'C'], credit: 'Census Bureau: CPS ASEC H-5; New Residential Sales',
  html: `<div class="fig" style="left:96px;top:180px;font-size:132px;color:#a96c12;background:rgba(248,244,236,.72);backdrop-filter:blur(14px);padding:20px 28px 18px;border-radius:14px">9.5<span style="font-size:66px;font-weight:600;color:#2a3140;margin-left:18px">years</span>
  <div style="font:600 36px/1.25 Inter;color:#2a3140;margin-top:10px">modeled · to save a 20% down payment</div></div>` },
  { ao: .9, aoRadius: .5, dof: { focus: 21.5, aperture: .0005, maxblur: .005 }, vignette: .3, split: ['#5a6b8a', '#f0d6a8', .05] });
