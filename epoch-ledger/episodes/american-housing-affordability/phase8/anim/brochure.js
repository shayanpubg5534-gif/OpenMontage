// Phase 8 · the 1981 lender's brochure (sequence C; it returns in J, M and Q). An original illustration in the print
// language of its year, not an archival document: two inks (a brick red and a navy) printed as halftone screens on
// cream stock, overprinting where they cross, with a slight misregistration of the red plate. No lender's name, logo or
// real document is imitated; the film labels it "Illustration" whenever it is on screen.
//
// The picture is one duplex in elevation. Its two doors are the film's two households. State (all 0..1 unless noted):
//   band   thickness of the "monthly payment" banner over the roofs (1 = the heavy 1981 payment)
//   lift   how far the left unit has been raised on its foundation (0 = two risers, 1 = eight risers)
//   lblPay / lblIn / lblLow    printing-in of the three labels (the payment, the money to get in, hardly moved)
//   tag    the blank paper tag on the right-hand door (0 = absent, 1 = hanging), sway = its swing in radians
// draw(ctx, state) paints the whole board (BW × BH, 16:9) into ctx; board(state) returns a cached canvas of it.
export const BW = 3000, BH = 1688;
const RED = [200, 70, 46], BLUE = [32, 58, 92], PAPER = '#efe5cf';
const G = 1400, RISE = 26, FAC = 440, ROOF = 240;

// ── halftone screens: one dot pattern per ink, tint and angle (cached) ──
const PAT = new Map();
function screen(ctx, ink, tint, angle) {
  const key = ink.join() + tint.toFixed(2) + angle;
  let p = PAT.get(key);
  if (!p) {
    const s = 16, c = document.createElement('canvas'); c.width = c.height = s; const g = c.getContext('2d');
    if (tint >= .97) { g.fillStyle = `rgb(${ink})`; g.fillRect(0, 0, s, s); }
    else { const r = s * Math.sqrt(tint / Math.PI); g.fillStyle = `rgb(${ink})`;
      for (const [x, y] of [[0, 0], [s, 0], [0, s], [s, s], [s / 2, s / 2]]) { g.beginPath(); g.arc(x, y, r * .72, 0, 7); g.fill(); } }
    p = { c, a: angle }; PAT.set(key, p);
  }
  const pat = ctx.createPattern(p.c, 'repeat'); pat.setTransform(new DOMMatrix().rotate(p.a)); return pat;
}
const RS = (ctx, t) => (ctx.fillStyle = screen(ctx, RED, t, 15));
const BS = (ctx, t) => (ctx.fillStyle = screen(ctx, BLUE, t, 75));
const circles = (ctx, cs) => { ctx.beginPath(); for (const [x, y, r] of cs) { ctx.moveTo(x + r, y); ctx.arc(x, y, r, 0, 6.2832); } ctx.fill(); };
const poly = (ctx, pts) => { ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath(); };

// paper: cream stock with fibres and a faint mottle (seeded, cached)
let PAPERC = null;
function paperCanvas() {
  if (PAPERC) return PAPERC;
  const c = document.createElement('canvas'); c.width = BW; c.height = BH; const g = c.getContext('2d');
  g.fillStyle = PAPER; g.fillRect(0, 0, BW, BH);
  let s = 77; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 2600; i++) { g.strokeStyle = `rgba(120,95,60,${.03 + r() * .05})`; g.lineWidth = 1 + r(); const x = r() * BW, y = r() * BH, a = r() * 6.28, l = 8 + r() * 26;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
  for (let i = 0; i < 90; i++) { const x = r() * BW, y = r() * BH, rr = 120 + r() * 380, gr = g.createRadialGradient(x, y, 0, x, y, rr);
    gr.addColorStop(0, `rgba(150,120,80,${.025 + r() * .03})`); gr.addColorStop(1, 'rgba(150,120,80,0)'); g.fillStyle = gr; g.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); }
  PAPERC = c; return c;
}

// geometry shared by both plates and the knockouts
function geo(S) {
  const nL = 2 + 6 * S.lift;                                  // risers to the left door (fractional while rising)
  const u = (x0, x1, door, wins, n) => { const base = G - n * RISE, top = base - FAC, apex = top - ROOF;
    return { x0, x1, door, wins, n, base, top, apex, eave: top + 14 }; };
  const L = u(650, 1500, 1080, [800, 1350], nL), Rr = u(1500, 2350, 1710, [1990, 2200], 2);
  // payment banner: a shallow arch clear of both apexes, tails hanging past the eaves
  const th = 34 + 96 * S.band, peak = Math.min(L.apex, Rr.apex) - 70 - th * .35, yE = peak + 190;
  return { L, R: Rr, units: [L, Rr], th, peak, yE, ctrl: 2 * peak - yE };
}
const arcY = (g, x) => { const t = (x - 560) / 1880; return (1 - t) * (1 - t) * g.yE + 2 * t * (1 - t) * g.ctrl + t * t * g.yE; };

function bannerPath(ctx, g, off) {
  ctx.beginPath(); ctx.moveTo(560, g.yE + off); ctx.quadraticCurveTo(1500, g.ctrl + off, 2440, g.yE + off);
}

function plate(ctx, ink, S) {
  const g = geo(S);
  if (ink === 'red') {
    // sun, sky wash
    RS(ctx, .4); ctx.beginPath(); ctx.arc(2660, 560, 130, 0, 7); ctx.fill();
    RS(ctx, .07); ctx.fillRect(120, 330, 2760, G - 330);
    for (const u of g.units) {
      // brick facade, the door's shutters on the windows
      RS(ctx, .42); ctx.fillRect(u.x0, u.top, u.x1 - u.x0, FAC);
      for (const wx of u.wins) { RS(ctx, .78); ctx.fillRect(wx - 112, u.top + 92, 30, 196); ctx.fillRect(wx + 82, u.top + 92, 30, 196); }
      // the stoop: brick risers from grade to the threshold, a little wider at the foot
      const n = Math.max(1, Math.round(u.n)), h = G - u.base;
      for (let i = 0; i < n; i++) { const rh = h / n, w = 180 + i * 18, y = u.base + i * rh; RS(ctx, .72); ctx.fillRect(u.door + 70 - w / 2, y, w, rh + .5); }
    }
    // the red overprint on the trees (warm shadow side)
    RS(ctx, .22); circles(ctx, [[430, 1010, 150], [340, 1100, 120]]);
    RS(ctx, .2); circles(ctx, [[2600, 1250, 100]]);
    // masthead's second line; the label for the entry
    RS(ctx, 1); ctx.font = '600 56px Inter'; ctx.fillText('a guide for first-time buyers  ·  1981', 214, 290);
    if (S.lblIn > .001) { ctx.globalAlpha = S.lblIn; ctx.font = '800 80px Inter'; ctx.textAlign = 'right'; ctx.fillText('the money to get in', 1000, G + 108);
      ctx.textAlign = 'left'; ctx.globalAlpha = 1; }
    // the tag's string
    if (S.tag > .001) { const u = g.R; ctx.save(); ctx.globalAlpha = S.tag; ctx.translate(u.door + 118, u.base - 150); ctx.rotate(S.sway || 0);
      ctx.strokeStyle = `rgb(${RED})`; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, 56); ctx.stroke(); ctx.restore(); }
  } else {
    // border rules, masthead
    ctx.fillStyle = `rgb(${BLUE})`; ctx.fillRect(80, 70, BW - 160, 8); ctx.fillRect(80, BH - 78, BW - 160, 8);
    ctx.font = '800 150px Fraunces'; ctx.fillText('Your new home', 200, 225);
    // lawn
    BS(ctx, .2); ctx.fillRect(120, G, 2760, 170);
    // trees: navy canopies, trunks
    BS(ctx, .55); circles(ctx, [[400, 980, 170], [300, 1090, 130], [500, 1100, 130]]);
    BS(ctx, 1); ctx.fillRect(388, 1120, 26, G - 1120);
    BS(ctx, .5); circles(ctx, [[2580, 1270, 110], [2690, 1300, 90]]);
    for (const u of g.units) {
      // foundation: grey-blue block from the sill to grade (it is what rises)
      BS(ctx, .3); ctx.fillRect(u.x0, u.base, u.x1 - u.x0, G - u.base);
      // roof with overhang, shadow under the eave
      BS(ctx, .72); poly(ctx, [[u.x0 - 60, u.eave], [(u.x0 + u.x1) / 2, u.apex], [u.x1 + 60, u.eave]]); ctx.fill();
      BS(ctx, .32); ctx.fillRect(u.x0, u.top, u.x1 - u.x0, 34);
      // windows with sills
      for (const wx of u.wins) { BS(ctx, .86); ctx.fillRect(wx - 75, u.top + 96, 150, 188); BS(ctx, 1); ctx.fillRect(wx - 90, u.top + 284, 180, 12); }
      // trim, the door and its lamp
      BS(ctx, 1); ctx.fillRect(u.x0, u.top - 4, u.x1 - u.x0, 8); ctx.fillRect(u.x0, u.base - 4, u.x1 - u.x0, 8);
      BS(ctx, .92); ctx.fillRect(u.door, u.base - 300, 140, 300);
      BS(ctx, 1); ctx.fillRect(u.door - 14, u.base - 316, 168, 14); ctx.fillRect(u.door + 158, u.base - 262, 16, 34);
      // tread nosings on the stoop
      const n = Math.max(1, Math.round(u.n)), h = G - u.base;
      for (let i = 0; i < n; i++) { const w = 180 + i * 18, y = u.base + i * h / n; ctx.fillRect(u.door + 70 - w / 2 - 6, y - 3, w + 12, 6); }
    }
    BS(ctx, 1); ctx.fillRect(1496, g.L.top - 4, 8, G - g.L.top + 4);   // party wall
    // the payment banner: an arch over both roofs with folded tails
    BS(ctx, 1); bannerPath(ctx, g, 0); ctx.lineTo(2440, g.yE + g.th); ctx.quadraticCurveTo(1500, g.ctrl + g.th, 560, g.yE + g.th); ctx.closePath(); ctx.fill();
    BS(ctx, .62); const tl = (x, d) => { const y = g.yE + 26; poly(ctx, [[x, y], [x + d * 150, y], [x + d * 118, y + g.th / 2], [x + d * 150, y + g.th], [x, y + g.th]]); ctx.fill(); };
    tl(560, -1); tl(2440, 1);
    if (S.lblPay > .001) { ctx.globalAlpha = S.lblPay; ctx.font = '800 84px Inter'; ctx.textAlign = 'center'; ctx.fillStyle = `rgb(${BLUE})`; ctx.fillText('the monthly payment', 1500, g.peak - 34); ctx.textAlign = 'left'; ctx.globalAlpha = 1; }
    if (S.lblLow > .001) { ctx.globalAlpha = S.lblLow; ctx.font = '800 80px Inter'; ctx.fillStyle = `rgb(${BLUE})`; ctx.fillText('hardly moved', 1930, G + 108); ctx.globalAlpha = 1; }
  }
}

// paper showing through: mullions, roof courses, brick coursing, door panels, the walks, the banner stitch, the tag
function knockouts(ctx, S) {
  const g = geo(S);
  ctx.fillStyle = PAPER;
  for (const u of g.units) {
    ctx.save(); poly(ctx, [[u.x0 - 60, u.eave], [(u.x0 + u.x1) / 2, u.apex], [u.x1 + 60, u.eave]]); ctx.clip(); ctx.globalAlpha = .75;
    for (let y = u.apex + 30; y < u.eave; y += 30) ctx.fillRect(u.x0 - 60, y, u.x1 - u.x0 + 120, 4); ctx.restore();
    ctx.save(); ctx.globalAlpha = .35; for (let y = u.top + 60; y < u.base - 6; y += 26) ctx.fillRect(u.x0 + 4, y, u.x1 - u.x0 - 8, 3); ctx.restore();
    for (const wx of u.wins) { ctx.fillRect(wx - 4, u.top + 96, 8, 188); ctx.fillRect(wx - 75, u.top + 186, 150, 8); }
    ctx.globalAlpha = .9; ctx.lineWidth = 5; ctx.strokeStyle = PAPER; ctx.strokeRect(u.door + 24, u.base - 270, 92, 100); ctx.strokeRect(u.door + 24, u.base - 150, 92, 120); ctx.globalAlpha = 1;
    ctx.beginPath(); ctx.arc(u.door + 118, u.base - 150, 10, 0, 7); ctx.fill();
    ctx.globalAlpha = .85; poly(ctx, [[u.door + 10, G], [u.door + 130, G], [u.door + 170, G + 170], [u.door - 30, G + 170]]); ctx.fill(); ctx.globalAlpha = 1;
  }
  ctx.save(); ctx.setLineDash([18, 12]); ctx.strokeStyle = PAPER; ctx.lineWidth = 4; ctx.globalAlpha = .8;
  bannerPath(ctx, g, 12); ctx.stroke(); bannerPath(ctx, g, g.th - 12); ctx.stroke(); ctx.restore();
  if (S.tag > .001) { const u = g.R; ctx.save(); ctx.globalAlpha = S.tag; ctx.translate(u.door + 118, u.base - 150); ctx.rotate(S.sway || 0);
    ctx.fillStyle = '#f7f0de'; ctx.strokeStyle = `rgba(${BLUE},.9)`; ctx.lineWidth = 4; ctx.beginPath(); ctx.roundRect(-44, 56, 88, 124, 8); ctx.fill(); ctx.stroke();
    ctx.beginPath(); ctx.arc(0, 78, 9, 0, 7); ctx.stroke(); ctx.restore(); }
}

export function draw(ctx, S) {
  ctx.save(); ctx.globalCompositeOperation = 'source-over'; ctx.drawImage(paperCanvas(), 0, 0);
  ctx.globalCompositeOperation = 'multiply';
  plate(ctx, 'blue', S);
  ctx.save(); ctx.translate(5, 3); plate(ctx, 'red', S); ctx.restore();   // the red plate a hair off register
  ctx.globalCompositeOperation = 'source-over'; knockouts(ctx, S);
  ctx.restore();
}
const BC = document.createElement('canvas'); BC.width = BW; BC.height = BH; const BX = BC.getContext('2d');
let LASTKEY = '';
export function board(S) { const key = JSON.stringify(S, (k, v) => typeof v === 'number' ? +v.toFixed(4) : v); if (key !== LASTKEY) { LASTKEY = key; draw(BX, S); } return BC; }
export const STATE0 = { band: 1, lift: 0, lblPay: 0, lblIn: 0, lblLow: 0, tag: 0, sway: 0 };
// where things are on the board (for cameras that frame them): the doors at grade, the banner's peak
export const SPOT = { doorL: [1150, 1300], doorR: [1780, 1300], peak: [1500, 400] };
