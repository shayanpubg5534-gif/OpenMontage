// K15 · s15b · w13 the same lot from the same locked tripod, 2025. Figures on the builder's chalkboard (diegetic).
import { setup, done } from './lib.js';
import { buildLot } from './s15.js';
const S = await setup({ fov: 30, exposure: 1.0, envIntensity: .35 });
await buildLot(S, { year: 2025 });
await done(S, 'k15', { badges: ['M'], credit: 'Census Bureau, New Residential Construction' });
