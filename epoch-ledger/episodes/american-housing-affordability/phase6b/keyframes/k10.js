// K10 · s10b (6:33) · w8 1981: the porch wall stands tall, the gate wall low; chalk marks each at its own 1981 height.
// The buyer couple has stepped over the gate wall and stopped at the porch wall; the mason waits by his pallet.
import { setup, done } from './lib.js';
import { buildS10 } from './s10.js';
const S = await setup({ fov: 32, exposure: .95, envIntensity: .4 });
await buildS10(S, { gateH: 4.5, porchH: 15, chalk: true, people: true, pw: 16 });
S.camera.position.set(-12, 40, 80); S.camera.lookAt(0, 5.5, 14);
await done(S, 'k10', { badges: ['C'], html: `<div class="lbl" style="left:72px;top:124px;font:600 36px/1.2 Inter;color:#26303c;background:rgba(250,246,238,.9);padding:8px 16px;border-radius:8px">each wall compared only with itself<br><span style="color:#5f6b7a">heights not comparable between walls</span></div>` },
  { ao: .9, aoRadius: 2.2, aoScale: 1, vignette: .26, split: ['#4a5e78', '#ffe0b0', .05] });
