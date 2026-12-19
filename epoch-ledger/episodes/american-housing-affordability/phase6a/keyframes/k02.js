// K02 · s01a (0:08) · the motivated 15% pull back that reveals the down-payment jar; the tag stays in frame.
import { setup, done } from './lib.js';
import { buildS01 } from './s01.js';
const S = await setup({ fov: 30, exposure: 1.0, envIntensity: .3 });
buildS01(S);
S.camera.position.set(1.7, 2.6, 16.6); S.camera.lookAt(1.7, 1.35, -1);
await done(S, 'k02', { badges: ['MD', 'C'], credit: 'Census Bureau: CPS ASEC H-5; New Residential Sales',
  html: `<div class="fig" style="left:1060px;top:118px;font-size:150px;color:#a96c12;background:rgba(250,246,238,.86);padding:16px 26px 8px;border-radius:12px">9.5<span style="font-size:74px;font-weight:600;color:#2a3140;margin-left:20px">years</span></div>` });
