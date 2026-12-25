// K04 · s03c (0:39) · w3 1981 loan desk. Tilt up: the split-flap board reads 14%+ over the 1981 buyer.
import { setup, done } from './lib.js';
import { buildS03 } from './s03.js';
const S = await setup({ fov: 36, exposure: 1.0, envIntensity: .3 });
await buildS03(S);
S.camera.position.set(.4, 15.0, 30); S.camera.lookAt(-.4, 15.2, -10);
await done(S, 'k04', { badges: ['M', 'IL'], credit: 'FHFA, Monthly Interest Rate Survey, Table 10' });
