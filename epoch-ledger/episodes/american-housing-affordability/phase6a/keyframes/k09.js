// K09 · s10a (6:25) · w8 the two walls, after the crane up over the gate wall: the path, the gate wall (getting in)
// and the porch wall (staying in), plaques the same size on each. Concept, not to scale.
import { setup, done } from './lib.js';
import { buildS10 } from './s10.js';
const S = await setup({ fov: 32, exposure: 1.0, envIntensity: .4 });
await buildS10(S, { gateH: 8, porchH: 9 });
S.camera.position.set(-48, 16, 60); S.camera.lookAt(-2, 7, 15);
await done(S, 'k09', { badges: ['C'], html: `<div class="lbl" style="left:72px;top:118px;font:600 30px Inter;color:#26303c;background:rgba(250,246,238,.85);padding:6px 12px;border-radius:6px">each wall compared only with itself</div>` });
