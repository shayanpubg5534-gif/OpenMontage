// K06 · s07b (3:24) · w5 payroll window, seen through the grille. One envelope is one income: a man on the median
// full-time, year-round pay. His glass has grown from 5.2 years (1970, ghost) to 11.5 (2025).
import { setup, done } from './lib.js';
import { buildS07 } from './s07.js';
const S = await setup({ fov: 30, exposure: 1.0, envIntensity: .3 });
const { ledgeY } = await buildS07(S, { who: 'worker_m_resting-1', years: [5.2, 11.5], label: 'men · median full-time, year-round pay' });
S.camera.position.set(-2.5, ledgeY + 9.5, -36); S.camera.lookAt(-2.5, ledgeY + 5.4, 6);
await done(S, 'k06', { badges: ['MD', 'IL'], credit: 'Census Bureau: CPS ASEC Table P-38 · model as in the opening',
  html: `<div class="fig" style="left:470px;top:96px;font-size:104px;color:#f3e6cc;text-shadow:0 2px 6px rgba(0,0,0,.45)">5.2 <span style="font-family:Inter;font-weight:700;font-size:84px">→</span> 11.5<span style="font-size:62px;font-weight:600;margin-left:16px">years</span></div>
<div class="lbl" style="left:474px;top:210px;color:#f3e6cc;text-shadow:0 2px 6px rgba(0,0,0,.45)">men · median full-time, year-round pay</div>` });
