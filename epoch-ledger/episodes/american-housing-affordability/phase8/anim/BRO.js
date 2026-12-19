// Phase 8 · C · The door (49.6 to 63.2 s). The camera has pushed from the 1981 loan desk into the brochure lying on it
// (the push is the last move of KD.js); this module holds the brochure full frame, as print, and lets the print itself
// act on the narration:
//   "from the monthly payment"        the payment ribbon over both roofs prints its label, then thins
//   "toward the door itself"          the camera moves to the left-hand door; that unit is raised on its foundation,
//                                     one riser at a time, until the flight to its door is six steps high
//   "the money it takes to get in"    the label prints at the foot of the flight
//   "And for one kind of household"   the camera slides along the print to the right-hand door: its two steps never
//                                     changed; on "that door" a blank paper tag swings on its knob (answered in M)
//   pause                             the camera pulls back to the whole sheet and the episode's title is set over it
import { ease, ease3, ramp, clamp, lerp, sm, vis, badges, wfind, K } from '../../phase7/anim/rt.js';
import * as BR from './brochure.js';

const SFX = [];
const W1 = (k, w, n = 0) => wfind(k, w, n);
const CV = document.getElementById('ph'), X = CV.getContext('2d'), FW = CV.width, FH = CV.height;
// grain tiles (seeded), as in the archival layer
const GR = []; { let s = 4242; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let k = 0; k < 6; k++) { const c = document.createElement('canvas'); c.width = 1280; c.height = 720; const g = c.getContext('2d'), d = g.createImageData(1280, 720);
    for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (r() + r() + r() - 1.5) * 60; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); GR.push(c); } }

// view: centre (u, v in board units 0..1) and span (share of the board's width across the frame)
export function show(S, v, f, o = {}) {
  const bc = BR.board(S), s = FW / (v.span * BR.BW), w = BR.BW * s, h = BR.BH * s, x = FW / 2 - v.u * w, y = FH / 2 - v.v * h;
  CV.style.opacity = o.alpha ?? 1; X.save(); X.fillStyle = '#2a2018'; X.fillRect(0, 0, FW, FH);
  X.drawImage(bc, x, y, w, h);
  // the sheet lies under a desk lamp: a warm fall-off from upper left
  X.globalCompositeOperation = 'multiply'; const lg = X.createRadialGradient(FW * .28, FH * .1, FH * .2, FW * .5, FH * .6, FW * .85);
  lg.addColorStop(0, '#fffaf0'); lg.addColorStop(1, `rgb(${o.dim ?? 214},${(o.dim ?? 214) - 10},${(o.dim ?? 214) - 30})`); X.fillStyle = lg; X.fillRect(0, 0, FW, FH);
  if (o.night) { X.globalCompositeOperation = 'source-over'; X.fillStyle = `rgba(18,14,10,${o.night})`; X.fillRect(0, 0, FW, FH); }
  X.globalCompositeOperation = 'overlay'; X.globalAlpha = .1; X.drawImage(GR[f % GR.length], 0, 0, FW, FH);
  X.restore();
}

export default async function () {
  await document.fonts.load('800 180px Fraunces'); await document.fonts.load('800 92px Inter'); await document.fonts.load('600 64px Inter');
  const t0 = K('c0_06.1').s, HB = W1('c0_06.1', 'from') - .1;   // handoff from the desk push
  const tMonthly = W1('c0_06.1', 'monthly'), tToward = W1('c0_06.1', 'toward'), tDoor = W1('c0_06.1', 'door'), tMoney = W1('c0_06.1', 'money'), tIn = W1('c0_06.1', 'in.');
  const tAnd = K('c0_07.1').s, tThat = W1('c0_07.1', 'that'), tHardly = W1('c0_07.1', 'hardly'), tYears = W1('c0_07.1', 'years.'), tE = K('c0_07.1').e, tNext = K('c1_01.1').s;
  const END = tNext - .3;
  // the left unit rises riser by riser between "door" and "in."; each riser is an eased 0.28 s step
  const L0 = tDoor - .1, L1 = tIn + .05, NR = 6;
  const lift = t => { let v = 0; for (let i = 0; i < NR; i++) { const a = L0 + (L1 - L0 - .28) * i / (NR - 1); v += ease(ramp(t, a, a + .28)); } return v / NR; };
  for (let i = 0; i < NR; i++) SFX.push({ t: L0 + (L1 - L0 - .28) * i / (NR - 1) + .2, kind: 'stamp', gain: .35 });
  const state = t => ({ band: 1 - .72 * ease(ramp(t, tMonthly + .55, tToward + .5)), lift: lift(t),
    lblPay: ease(ramp(t, tMonthly - .1, tMonthly + .5)), lblIn: ease(ramp(t, tMoney - .05, tMoney + .5)) * (1 - ease(ramp(t, tAnd + .1, tAnd + .7)) * (1 - ease(ramp(t, tE + 1.3, tE + 2.4)))), lblLow: ease(ramp(t, tHardly - .05, tHardly + .45)),
    tag: ease(ramp(t, tThat - .1, tThat + .3)), sway: t < tThat ? 0 : .16 * Math.exp(-(t - tThat) * .8) * Math.sin((t - tThat) * 5.2) });
  // views: whole sheet (the desk push lands here) → the roofs → the left door and its flight → slide to the right door →
  // whole sheet for the title
  const VR2 = { u: .62, v: .745, span: .52 }, V0 = { u: .5, v: .5, span: 1 }, VROOF = { u: .5, v: .56, span: .72 }, VLEFT = { u: .317, v: .705, span: .58 }, VRIGHT = { u: .54, v: .7, span: .62 }, VALL = { u: .5, v: .5, span: 1.05 };
  const mv = (A, B2, k) => ({ u: lerp(A.u, B2.u, k), v: lerp(A.v, B2.v, k), span: lerp(A.span, B2.span, k) });
  const view = t => {
    if (t < tToward - .2) return mv(V0, VROOF, ease3(ramp(t, HB, tMonthly + .4)));
    if (t < tAnd - .1) return mv(VROOF, VLEFT, ease3(ramp(t, tToward - .2, tDoor + .5)));
    if (t < tE + .3) return mv(mv(VLEFT, VRIGHT, ease3(ramp(t, tAnd - .1, tAnd + 1.4))), VR2, ease(ramp(t, tAnd + .9, tE + .3)));
    return mv(VR2, VALL, ease3(ramp(t, tE + .3, tE + 2.4)));
  };
  SFX.push({ t: HB, kind: 'room', world: 'desk81', until: END + .4, gain: .8 }, { t: tToward - .2, kind: 'whoosh', dur: tDoor + .7 - tToward, gain: .18 },
    { t: tAnd - .1, kind: 'whoosh', dur: 1.5, gain: .18 }, { t: tE + .3, kind: 'whoosh', dur: 2.1, gain: .14 }, { t: tThat + .05, kind: 'paper', gain: .5 });
  const TITLE0 = tE + .1;
  const shot = { id: 'brochure', t0: HB, t1: END, world: null,
    frame(t, f) { show(state(t), view(t), f, { dim: lerp(214, 150, ease(ramp(t, TITLE0, TITLE0 + 1.2))), night: .5 * ease(ramp(t, TITLE0, TITLE0 + 1.4)) }); return {}; },
    ov(t) {
      let h = badges(['IL'], vis(t, HB + .2));
      const a = vis(t, TITLE0 + .2);
      if (a > .001) h += `<div style="position:absolute;left:0;right:0;top:${380 + 14 * (1 - a)}px;text-align:center;opacity:${a}">
        <div style="font:800 104px/1.06 Fraunces;color:#f4ead4;text-shadow:0 4px 30px rgba(10,8,6,.55)">Why Buying a House<br>in America Got So Hard</div></div>`;
      return h;
    } };
  window.SFX = SFX;
  return { shots: [shot] };
}
