// K10 · s10b (6:33) · w8 1981: the porch wall stands tall, the gate wall low; chalk marks each at its own 1981 height.
// The buyer couple has stepped over the gate wall and stopped at the porch wall; the mason waits by his pallet.
import { setup, done } from './lib.js';
import { buildS10 } from './s10.js';
const S = await setup({ fov: 32, exposure: 1.0, envIntensity: .4 });
await buildS10(S, { gateH: 4.5, porchH: 15, chalk: true, people: true, pw: 16 });
S.camera.position.set(-14, 19, 76); S.camera.lookAt(-1, 5, 14);
await done(S, 'k10', { badges: ['C'], html: `<div class="lbl" style="left:72px;top:118px;font:600 30px Inter;color:#26303c;background:rgba(250,246,238,.85);padding:6px 12px;border-radius:6px">each wall compared only with itself</div>` });
