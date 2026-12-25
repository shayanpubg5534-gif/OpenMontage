// K07 · s07d (3:37) · w5 payroll window, seen through the grille. One envelope is one income: a woman on her own median
// full-time, year-round pay. Her glass has grown from 8.8 years (1970, ghost) to 13.7 (2025).
import { setup, done } from './lib.js';
import { buildS07 } from './s07.js';
const S = await setup({ fov: 30, exposure: 1.0, envIntensity: .3 });
const { ledgeY } = await buildS07(S, { who: 'worker_w_easing-1', years: [8.8, 13.7], label: 'women · median full-time, year-round pay' });
S.camera.position.set(-2.5, ledgeY + 9.5, -36); S.camera.lookAt(-2.5, ledgeY + 5.4, 6);
await done(S, 'k07', { badges: ['MD', 'IL'], credit: 'Census Bureau: CPS ASEC Table P-38 · model as in the opening',
  html: `<div class="fig" style="left:470px;top:96px;font-size:104px;color:#f3e6cc;text-shadow:0 2px 6px rgba(0,0,0,.45)">8.8 <span style="font-family:Inter;font-weight:700;font-size:84px">→</span> 13.7<span style="font-size:62px;font-weight:600;margin-left:16px">years</span></div>
<div class="lbl" style="left:474px;top:210px;color:#f3e6cc;text-shadow:0 2px 6px rgba(0,0,0,.45)">women · median full-time, year-round pay</div>` });
