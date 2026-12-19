// K07 · s07d (3:37) · w5 payroll window. One envelope is one income: a woman on her own median full-time,
// year-round pay. Her glass has grown from 8.8 years (1970, ghost) to 13.7 (2025). 6B: the reverse angle. We are
// in the hall now; she has collected her envelope and turns from the window with it in hand, the booth's warm lamp
// and the two glasses behind the grille, the sun shafts across the floor. Same figure block, same place as K06.
import { THREE, setup, done, rbox, std, tex, rng } from './lib.js';
import { buildS07, payFig } from './s07.js';
const S = await setup({ fov: 44, exposure: .88, envIntensity: .3 });
S.workerRY = -Math.PI - .2; S.workerX = -1.0; S.workerZ = 4.2; S.workerGlow = 0; S.workerTint = '#e2dcd4'; S.queue = [[-60, 0, 3.6], [-70, 0, 5]];
const { ledgeY, E, P } = await buildS07(S, { who: 'worker_w_easing-1', years: [8.8, 13.7] });
E.visible = false;
// her envelope, held at her left hand (drawing point measured on the cut-out), slightly behind the fingers
const r = rng(3), env = tex(600, 360, (c, w, h) => { c.fillStyle = '#d8b676'; c.fillRect(0, 0, w, h); for (let i = 0; i < 3000; i++) { c.fillStyle = `rgba(${r() < .5 ? '120,90,40' : '250,230,180'},.12)`; c.fillRect(r() * w, r() * h, 2, 1); }
  c.strokeStyle = 'rgba(90,60,20,.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 0); c.lineTo(w / 2, h * .55); c.lineTo(w, 0); c.stroke();
  c.fillStyle = '#3a2a14'; c.font = '700 54px Inter'; c.textAlign = 'center'; c.fillText('PAY', w / 2, h * .84); });
const hand = P.userData.at(378, 1690);
const held = rbox(3.0, 1.8, .06, .03, std({ map: env, roughness: .85 }), hand.x + .2, hand.y - 1.05, .05); held.rotation.z = -.18; P.add(held);
S.camera.position.set(-6, 10.5, 32.4); S.camera.lookAt(4.2, 7.9, 2); S.camera.updateProjectionMatrix();
await done(S, 'k07', { badges: ['MD', 'IL'], credit: 'Census Bureau: CPS ASEC Table P-38 · model as in the opening', html: payFig('8.8', '13.7', 'women', { left: 1020, top: 128 }) },
  { ao: 1, aoRadius: 1.2, bloom: .2, radius: .5, threshold: .92, dof: { focus: 29, aperture: .0005, maxblur: .006 }, vignette: .36, split: ['#3a4a5e', '#ffcf94', .06] });
