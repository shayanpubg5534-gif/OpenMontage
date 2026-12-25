// K04 · s03c (0:39) · w3 1981 loan desk. Tilt up: the split-flap board reads 14%+ over the 1981 buyer.
import { setup, done } from './lib.js';
import { buildS03 } from './s03.js';
const S = await setup({ fov: 38, exposure: .95, envIntensity: .3 }); S.buyerRY = .35;
await buildS03(S);
S.camera.position.set(12, 16.5, 34); S.camera.lookAt(.6, 13.6, -10);
await done(S, 'k04', { badges: ['M', 'IL'], credit: 'FHFA, Monthly Interest Rate Survey, Table 10' }, { ao: 1, aoRadius: 1.2, bloom: .25, radius: .5, threshold: .9, vignette: .34, split: ['#4a5a48', '#ffd9a0', .05] });
