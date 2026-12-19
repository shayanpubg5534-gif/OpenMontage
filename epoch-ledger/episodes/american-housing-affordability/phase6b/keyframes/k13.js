// K13 · s15b · w13 the same lot from the same locked tripod, 2005. Figures on the builder's chalkboard (diegetic).
import { setup, done } from './lib.js';
import { buildLot } from './s15.js';
const S = await setup({ fov: 30, exposure: 1.0, envIntensity: .35 });
await buildLot(S, { year: 2005 });
await done(S, 'k13', { badges: ['M'], credit: 'Census Bureau, New Residential Construction',
  html: `<div class="lbl" style="left:72px;top:122px;font:700 42px/1.15 Inter;color:#1d2430;background:rgba(250,246,238,.9);padding:10px 18px;border-radius:10px">U.S. single-family housing starts<div style="font:600 30px/1.3 Inter;color:#4a5560">per year · 2005 is the comparison point</div></div>` },
  { ao: .9, aoRadius: 3, vignette: .28 });
