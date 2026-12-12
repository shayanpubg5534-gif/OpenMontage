// K06 · s07b (3:24) · w5 payroll window. One envelope is one income: a man on the median full-time, year-round pay.
// His glass has grown from 5.2 years (1970, ghost) to 11.5 (2025). 6B: inside the booth over the clerk's shoulder,
// the envelope is mid-slide through the pass-through slot towards him; the hall behind him has sun shafts and a queue.
import { setup, done } from './lib.js';
import { buildS07, payFig } from './s07.js';
const S = await setup({ fov: 33, exposure: .95, envIntensity: .3 });
const { ledgeY, E } = await buildS07(S, { who: 'worker_m_resting-1', years: [5.2, 11.5] });
E.position.set(1.4, E.position.y + .05, -1.0); E.rotation.set(-.12, Math.PI - .3, 0); E.scale.setScalar(1.25);
S.camera.position.set(-3.5, ledgeY + 6.2, -21); S.camera.lookAt(-.8, ledgeY + 4.6, 6);
await done(S, 'k06', { badges: ['MD', 'IL'], credit: 'Census Bureau: CPS ASEC Table P-38 · model as in the opening', html: payFig('5.2', '11.5', 'men', { left: 1020, top: 128 }) },
  { ao: 1, aoRadius: 1.2, bloom: .15, radius: .4, threshold: .95, dof: { focus: 25, aperture: .0004, maxblur: .006 }, vignette: .36, split: ['#3a4a5e', '#ffcf94', .06] });
