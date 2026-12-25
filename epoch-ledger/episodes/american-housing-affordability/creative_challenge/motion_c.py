"""Motion test of direction C, "The ledger plate", against the same narration
(350.40 to 370.40 s). A supporting test for the production recommendation; the
chosen motion demonstration of the challenge is direction A.

The plate is the one drawn by direction_c.py. Here its parts are grouped so the
black plate can be engraved on in order, the two walls can rise course by
course, and the vermilion plate can be struck when the narrator reaches 2025.
Nothing pans or zooms: every change happens in the drawing.

    python3 motion_c.py page WORK_DIR                 # writes WORK_DIR/motion.html
    python3 motion_c.py still WORK_DIR T OUT.png      # one finished frame at narration time T
    python3 motion_c.py video WORK_DIR NARRATION_PASSAGE.wav OUT.mp4

Needs the pre-installed Chromium (NODE_PATH=/opt/node-tools/node_modules).
"""
import io
import json
import os
import re
import struct
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import direction_c as dc
from direction_c import P, Layer, WX0, WX1, W1Y, W2Y, TH, E81, E25, P81, P25, COURSE, CAP, FR

HERE = os.path.dirname(os.path.abspath(__file__))
T0, DUR, FPS = 350.40, 20.0, 30
OW, OH = 1920, 1080

# name: (ink, kind, start, end, sweep direction on the sheet, stagger window, keep white fills from the start)
GROUPS = {
    'ground':  ('k', 'draw', 350.45, 352.30, (0.866, -0.5), 0.30, True),
    'house':   ('k', 'draw', 351.00, 355.40, (0.45, -0.89), 0.28, True),
    'sale':    ('k', 'draw', 351.50, 352.50, (0.0, -1.0), 0.55, False),
    'buyers':  ('k', 'draw', 351.25, 352.40, (0.0, -1.0), 0.55, False),
    'dim_e81': ('k', 'draw', 354.65, 355.45, (0.0, -1.0), 0.55, True),
    'dim_p81': ('k', 'draw', 356.30, 357.05, (0.0, -1.0), 0.55, True),
    'key25':   ('v', 'draw', 357.15, 357.80, (1.0, 0.0), 0.60, True),
    'dim_e25': ('v', 'draw', 357.60, 358.90, (0.0, -1.0), 0.55, True),
    'dim_p25': ('v', 'draw', 358.15, 359.50, (0.0, -1.0), 0.55, True),
    'out_p':   ('v', 'draw', 362.00, 363.60, (1.0, 0.0), 1.00, True),
    'out_e':   ('v', 'draw', 364.20, 365.45, (1.0, 0.0), 1.00, True),
    'over':    ('v', 'strike', 366.45, 366.85, None, 1.0, True),
    'note':    ('v', 'write', 368.35, 369.55, None, 1.0, True),
}
# the walls: (first course, last course, cap set)
WALLS = {
    'w1': dict(y=W1Y, h=E81, name='THE MONEY TO GET IN', seed=3, t=(351.30, 354.55, 354.72)),
    'w2': dict(y=W2Y, h=P81, name='THE PAYMENT TO STAY IN', seed=5, t=(352.60, 356.15, 356.32)),
}

SEG = re.compile(r'M(-?[\d.]+) (-?[\d.]+)L(-?[\d.]+) (-?[\d.]+)')
NUM = re.compile(r'-?\d+(?:\.\d+)?')


def run(fn, *a, **k):
    """Run one of the plate's drawing functions; return what it added to each ink."""
    b0, r0 = dc.BL, dc.RD
    dc.BL, dc.RD = Layer(), Layer()
    try:
        fn(*a, **k)
        return dc.BL.s, dc.RD.s
    finally:
        dc.BL, dc.RD = b0, r0


def wall_stage(y, h, name, seed, k, cap):
    """The wall with k courses laid; with its rowlock cap when cap is set."""
    x0, x1 = WX0, WX1
    hb = k * COURSE
    ht = hb + (CAP if cap else 0.0)
    B = dc.BL
    dc.R.seed(900 + seed)
    dc.cast([(x0, y), (x1, y), (x1, y + TH), (x0, y + TH)], ht)
    front = [P(x0, y), P(x1, y), P(x1, y, ht), P(x0, y, ht)]
    B.poly(front, sw=1.9)
    dc.brick_face(B, x0, x1, y, 0.0, hb, tone=0.62, seed=seed)
    if cap:
        B.lines([(P(x0, y, hb), P(x1, y, hb))], sw=1.2)
        cj, x = [], x0 + 0.072
        while x < x1 - 0.01:
            cj.append((P(x, y, hb + 0.006), P(x, y, ht - 0.004)))
            x += 0.072
        B.lines(cj, sw=0.75, op=0.95)
    B.poly([P(x0, y, ht), P(x1, y, ht), P(x1, y + TH, ht), P(x0, y + TH, ht)], sw=1.7)
    if cap:
        tj, x = [], x0 + 0.072
        while x < x1 - 0.01:
            tj.append((P(x, y, ht), P(x, y + TH, ht)))
            x += 0.072
        B.lines(tj, sw=0.6, op=0.8)
    end = [P(x1, y), P(x1, y + TH), P(x1, y + TH, ht), P(x1, y, ht)]
    B.poly(end, sw=1.8)
    B.lines([(P(x1, y, j * COURSE), P(x1, y + TH, j * COURSE)) for j in range(1, k + (1 if cap else 0))], sw=0.8)
    B.lines(dc.hatch(end, 90, 2.5), sw=0.85, op=0.95)
    B.lines(dc.hatch(end, dc.AY, 5.0), sw=0.6, op=0.7)
    # painted lettering shows only on the courses laid so far
    tf = dc.front_tf(x0, y)
    base = -52 if h < 1.6 else -58
    cid = 'c%d_%d_%d' % (seed, k, int(cap))
    B.add('<clipPath id="%s"><polygon points="%s"/></clipPath><g clip-path="url(#%s)">' % (cid, ' '.join('%.1f,%.1f' % p for p in front), cid))
    B.text(250, base, name, 44, 'Big Shoulders', anchor='middle', fill='#fff', stroke='#fff', sw=7.5, tf=tf, ls=2.2, weight=700)
    B.text(250, base, name, 44, 'Big Shoulders', anchor='middle', fill='#fff', stroke='currentColor', sw=2.1, tf=tf, ls=2.2, weight=700)
    B.add('</g>')
    dc.R.seed(700 + seed)
    dc.grass_edge(P(x0, y), P(x1, y))
    dc.grass_edge(P(x1, y), P(x1, y + TH), n=4)
    return (250, base, name, tf)


# ------------------------------------------------------------------ animation mark-up
def tag_attrs(item, extra):
    i = item.index(' ') if ' ' in item.split('>')[0] else item.index('>')
    return item[:i] + ' ' + extra + item[i:]


def animate(items, g, direction, reserve, text_o=0.82):
    """Rewrite a group's items so each stroke can be drawn on in order."""
    dx, dy = direction
    out, raws = [], []

    def raw_o(x, y):
        return x * dx + y * dy

    parsed = []
    for it in items:
        if it.startswith('<path') and 'd="' in it:
            d = it.split('d="', 1)[1].split('"', 1)[0]
            rest = it.split('d="', 1)[1].split('"', 1)[1]
            if 'stroke-dasharray' in it or 'stroke=' not in it:
                nums = [float(v) for v in NUM.findall(d)[:2]]
                parsed.append(('fade', it, raw_o(*nums) if len(nums) == 2 else None))
            elif SEG.sub('', d) == '':
                segs = [tuple(float(v) for v in m) for m in SEG.findall(d)]
                parsed.append(('segs', rest, segs))
            else:
                pts = [float(v) for v in NUM.findall(d)]
                pts = list(zip(pts[0::2], pts[1::2]))
                parsed.append(('pline', (d, rest), pts))
        elif it.startswith('<polygon'):
            pts = [float(v) for v in NUM.findall(it.split('points="', 1)[1].split('"', 1)[0])]
            pts = list(zip(pts[0::2], pts[1::2]))
            parsed.append(('poly', it, pts))
        elif it.startswith('<text'):
            parsed.append(('text', it, None))
        elif it.startswith('<circle') or it.startswith('<rect'):
            nums = [float(v) for v in NUM.findall(it)[:2]]
            parsed.append(('fade', it, raw_o(*nums)))
        else:
            parsed.append(('raw', it, None))
    # range of the sweep over the whole group
    vals = []
    for kind, a, b in parsed:
        if kind == 'segs':
            vals += [raw_o((s[0] + s[2]) / 2, (s[1] + s[3]) / 2) for s in b]
        elif kind in ('pline', 'poly'):
            vals += [raw_o(*p) for p in b]
        elif kind == 'fade' and b is not None:
            vals.append(b)
    lo, hi = (min(vals), max(vals)) if vals else (0.0, 1.0)
    span = (hi - lo) or 1.0

    def norm(v):
        return min(1.0, max(0.0, (v - lo) / span))

    def length(pts, closed=False):
        q = pts + ([pts[0]] if closed else [])
        return sum(((q[i + 1][0] - q[i][0]) ** 2 + (q[i + 1][1] - q[i][1]) ** 2) ** 0.5 for i in range(len(q) - 1))

    for kind, a, b in parsed:
        if kind == 'segs':
            segs = sorted(b, key=lambda s: raw_o((s[0] + s[2]) / 2, (s[1] + s[3]) / 2))
            nb = min(30, max(1, len(segs) // 5))
            for i in range(nb):
                part = segs[i * len(segs) // nb:(i + 1) * len(segs) // nb]
                if not part:
                    continue
                o = sum(norm(raw_o((s[0] + s[2]) / 2, (s[1] + s[3]) / 2)) for s in part) / len(part)
                L = max(((s[2] - s[0]) ** 2 + (s[3] - s[1]) ** 2) ** 0.5 for s in part) + 2.0
                d = ''.join('M%.1f %.1fL%.1f %.1f' % s for s in part)
                out.append('<path class="dr" data-g="%s" data-o="%.3f" data-l="%.1f" stroke-dasharray="%.1f" d="%s"%s' % (g, o, L, L, d, a))
        elif kind == 'pline':
            d, rest = a
            closed = d.endswith('Z')
            o = sum(norm(raw_o(*p)) for p in b) / len(b)
            L = length(b, closed) + 2.0
            fill = rest.split('fill="', 1)[1].split('"', 1)[0] if 'fill="' in rest else 'none'
            if fill == 'none':
                out.append('<path class="dr" data-g="%s" data-o="%.3f" data-l="%.1f" stroke-dasharray="%.1f" d="%s"%s' % (g, o, L, L, d, rest))
            elif fill == '#fff' and reserve:
                out.append('<path d="%s" fill="#fff"/>' % d)
                out.append('<path class="dr" data-g="%s" data-o="%.3f" data-l="%.1f" stroke-dasharray="%.1f" d="%s"%s' % (g, o, L, L, d, rest.replace('fill="#fff"', 'fill="none"', 1)))
            else:
                out.append('<path class="fd" data-g="%s" data-o="%.3f" d="%s"%s' % (g, o, d, rest))
        elif kind == 'poly':
            o = sum(norm(raw_o(*p)) for p in b) / len(b)
            white = 'fill="#fff"' in a
            if white and reserve and 'stroke=' in a:
                pts = ' '.join('%.1f,%.1f' % p for p in b)
                sw = a.split('stroke-width="', 1)[1].split('"', 1)[0]
                L = length(b, True) + 2.0
                d = 'M' + 'L'.join('%.1f %.1f' % p for p in b) + 'Z'
                out.append('<polygon points="%s" fill="#fff"/>' % pts)
                out.append('<path class="dr" data-g="%s" data-o="%.3f" data-l="%.1f" stroke-dasharray="%.1f" d="%s" fill="none" stroke="currentColor" stroke-width="%s" stroke-linejoin="round"/>' % (g, o, L, L, d, sw))
            elif white and reserve:
                out.append(a)
            else:
                out.append(tag_attrs(a, 'class="fd" data-g="%s" data-o="%.3f"' % (g, o)))
        elif kind == 'text':
            out.append(tag_attrs(a, 'class="fd" data-g="%s" data-o="%.3f"' % (g, text_o)))
        elif kind == 'fade':
            out.append(tag_attrs(a, 'class="fd" data-g="%s" data-o="%.3f"' % (g, norm(b) if b is not None else 0.5)))
        else:
            out.append(a)
    return out


# ------------------------------------------------------------------ the page
def build_page():
    x0, x1 = WX0, WX1
    # figures first, so the lawn keeps clear of them (as in direction_c.build)
    specs = {
        'dim_e81': (x0 - 0.42, W1Y, E81, 0.2, 12, '7.2', 'YEARS OF SAVING', '1981', -1, x0),
        'dim_p81': (x0 - 0.42, W2Y, P81, 0.0515 * 5, 9, '41%', 'OF INCOME', '1981', -1, x0),
        'dim_e25': (x1 + 0.5, W1Y, E25, 0.2, 12, '9.5', 'YEARS OF SAVING', '2025', 1, x1),
        'dim_p25': (x1 + 0.5, W2Y, P25, 0.0515 * 5, 9, '28%', 'OF INCOME', '2025', 1, x1),
    }
    G = {}
    for name, a in specs.items():
        L = Layer()
        dc.dim(L, *a)
        G[name] = L.s
    nx, ny = FR[2] - 44, FR[3] - 46
    note = Layer()
    note.text(nx, ny, 'By 2025, the two had reversed.', 45, 'Crimson Pro', anchor='end', style='italic')
    note.lines([((nx - 520, ny - 52), (nx, ny - 52))], sw=1.3)
    note.add(f'<path d="M{nx - 520} {ny - 52}l9 -6l9 6l-9 6Z" fill="currentColor"/>')
    dc.KEEP_OUT.append((nx - 540, ny - 66, nx + 20, ny + 22))
    G['note'] = note.s
    G['ground'] = run(dc.lawn_lines)[0] + run(dc.ground)[0] + run(dc.tufts)[0]
    G['house'] = run(dc.house)[0]
    stages, knock, over = {}, [], []
    for w in ('w2', 'w1'):
        W_ = WALLS[w]
        n = int(round((W_['h'] - CAP) / COURSE))
        W_['n'] = n
        for k in range(1, n + 1):
            stages[(w, k)] = run(wall_stage, W_['y'], W_['h'], W_['name'], W_['seed'], k, False)[0]
        box = {}
        b, _ = run(lambda: box.setdefault('k', wall_stage(W_['y'], W_['h'], W_['name'], W_['seed'], n, True)))
        stages[(w, 'cap')] = b
        dc.RD_KNOCK.append(box['k'])
        h25 = E25 if w == 'w1' else P25
        ov = run(dc.overprint, W_['y'], W_['h'], h25, 13 if w == 'w1' else 15)[1]
        # the outline of the 2025 face is drawn on its own, ahead of the tint
        idx = max(i for i, it in enumerate(ov) if it.startswith('<path') and 'Z"' in it and 'stroke-width="2.4"' in it)
        G['out_e' if w == 'w1' else 'out_p'] = [ov[idx]]
        over += ov[:idx] + ov[idx + 1:]
    G['over'] = over
    G['sale'] = run(dc.for_sale)[0]
    G['buyers'] = run(dc.buyers)[0]
    cart_k, cart_v = run(dc.cartouche)
    G['key25'] = cart_v
    fb, fr = run(dc.frame_and_caption)
    bb, br = run(dc.border)

    def grp(name):
        ink, kind, a, b, direction, win, reserve = GROUPS[name]
        if kind == 'draw':
            return '<g id="g_%s">%s</g>' % (name, ''.join(animate(G[name], name, direction, reserve)))
        if kind == 'strike':
            return '<g id="g_%s" class="strike">%s</g>' % (name, ''.join(G[name]))
        if kind == 'write':
            return ('<clipPath id="wr_%s"><rect id="wrr_%s" x="%d" y="%d" width="0" height="110"/></clipPath><g clip-path="url(#wr_%s)">%s</g>'
                    % (name, name, nx - 545, ny - 70, name, ''.join(G[name])))

    def wall_html(w):
        n = WALLS[w]['n']
        s = ''.join('<g id="%s_%d" style="display:none">%s</g>' % (w, k, ''.join(stages[(w, k)])) for k in range(1, n + 1))
        return s + '<g id="%s_cap" style="display:none">%s</g>' % (w, ''.join(stages[(w, 'cap')]))

    clip0, clip1 = '<g clip-path="url(#frame)">', '</g>'
    black = (clip0 + grp('ground') + grp('house') + wall_html('w2') + wall_html('w1') + grp('sale') + grp('buyers')
             + grp('dim_e81') + grp('dim_p81') + ''.join(cart_k) + clip1 + ''.join(fb) + ''.join(bb))
    red = (clip0 + grp('out_p') + grp('out_e') + grp('over') + grp('note') + grp('dim_e25') + grp('dim_p25')
           + grp('key25') + clip1 + ''.join(fr) + ''.join(br))
    css = dc.html().split('<style>', 1)[1].split('</style>', 1)[0]
    f0, f1, f2, f3 = FR
    cfg = dict(T0=T0, groups={k: dict(kind=v[1], a=v[2], b=v[3], w=v[5]) for k, v in GROUPS.items()},
               walls={w: dict(n=WALLS[w]['n'], t=WALLS[w]['t']) for w in WALLS})
    js = """
const CFG=%s;
const cl=x=>Math.max(0,Math.min(1,x)), sm=x=>{x=cl(x);return x*x*(3-2*x)};
const DR={},FD={};
document.querySelectorAll('.dr').forEach(e=>{(DR[e.dataset.g]=DR[e.dataset.g]||[]).push({e,o:+e.dataset.o,l:+e.dataset.l})});
document.querySelectorAll('.fd').forEach(e=>{const a=e.getAttribute('opacity');(FD[e.dataset.g]=FD[e.dataset.g]||[]).push({e,o:+e.dataset.o,a:a===null?1:+a})});
const last={};let shown={w1:null,w2:null};
window.setT=function(t){
  const sig=[];
  for(const [name,g] of Object.entries(CFG.groups)){
    let p=cl((t-g.a)/(g.b-g.a)); p=Math.round(sm(p)*1000)/1000; sig.push(p);
    if(last[name]===p) continue; last[name]=p;
    if(g.kind==='draw'){
      const w=g.w;
      for(const d of (DR[name]||[])){const q=cl((p-d.o*(1-w))/w); d.e.style.visibility=q<=0?'hidden':'visible'; d.e.style.strokeDashoffset=(d.l*(1-q)).toFixed(2);}
      for(const d of (FD[name]||[])){const q=cl((p-d.o*(1-w))/w); d.e.style.opacity=(d.a*q).toFixed(3);}
    }else if(g.kind==='strike'){
      const e=document.getElementById('g_'+name); const lin=cl((t-g.a)/(g.b-g.a));
      e.style.opacity=cl(lin*2.2).toFixed(3); e.style.transform='translate(0px,'+((1-sm(lin))*-7).toFixed(2)+'px)';
    }else if(g.kind==='write'){
      document.getElementById('wrr_'+name).setAttribute('width',(575*p).toFixed(1));
    }
  }
  for(const [w,c] of Object.entries(CFG.walls)){
    const x=cl((t-c.t[0])/(c.t[1]-c.t[0]));
    let k=Math.floor(c.n*(1-Math.pow(1-x,1.35))+1e-6);
    let id=t>=c.t[2]?w+'_cap':(k>0?w+'_'+k:null); sig.push(id);
    if(shown[w]!==id){ if(shown[w]) document.getElementById(shown[w]).style.display='none'; if(id) document.getElementById(id).style.display='inline'; shown[w]=id; }
  }
  return sig.join(',');
};
window.setT(CFG.T0);
""" % json.dumps(cfg)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}.strike{{will-change:transform}}</style></head><body class="both">'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{dc.W}" height="{dc.H}" viewBox="0 0 {dc.W} {dc.H}">'
            f'<defs><clipPath id="frame"><rect x="{f0}" y="{f1}" width="{f2 - f0}" height="{f3 - f1}"/></clipPath></defs>'
            f'<g id="black">{black}</g><g id="red">{red}</g></svg><script>{js}</script></body></html>')


SNAP_JS = r"""
// Streams the two ink layers of each frame to stdout: [sigLen][sig][len][black png][len][red png]; lengths 0 when nothing changed.
const { chromium } = require('playwright');
(async () => {
  const [html, t0, fps, f0, f1] = [process.argv[2], +process.argv[3], +process.argv[4], +process.argv[5], +process.argv[6]];
  const br = await chromium.launch();
  const p = await br.newPage({ viewport: { width: 2560, height: 1440 }, deviceScaleFactor: 1 });
  await p.goto('file://' + html);
  await p.evaluate(async () => { await document.fonts.ready; });
  await p.waitForTimeout(300);
  const put = b => new Promise(r => { if (process.stdout.write(b)) r(); else process.stdout.once('drain', r); });
  const u32 = n => { const b = Buffer.alloc(4); b.writeUInt32LE(n); return b; };
  let prev = null;
  for (let f = f0; f < f1; f++) {
    const sig = await p.evaluate(t => window.setT(t), t0 + f / fps);
    const sb = Buffer.from(sig);
    await put(u32(sb.length)); await put(sb);
    if (sig === prev) { await put(u32(0)); await put(u32(0)); continue; }
    prev = sig;
    for (const name of ['black', 'red']) {
      await p.evaluate(n => { document.body.className = n; }, name);
      const png = await p.screenshot({ type: 'png' });
      await put(u32(png.length)); await put(png);
    }
  }
  await br.close();
})();
"""


# ------------------------------------------------------------------ printing
class Printer:
    """Paper and two inks at delivery size: the recipe of direction_c.compose."""

    def __init__(self, w=OW, h=OH):
        self.w, self.h = w, h
        s = h / 1440.0
        rng = np.random.default_rng(5)

        def field(sig, amp):
            n = rng.standard_normal((h // 4 + 2, w // 4 + 2)).astype(np.float32)
            im = Image.fromarray(np.clip(n * 40 + 128, 0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(sig * s))
            f = np.asarray(im, dtype=np.float32)
            return (f - f.mean()) / (f.std() + 1e-6) * amp

        self.take_k = 1.0 + field(22, 0.055) + field(1.2, 0.05)
        self.take_v = self.take_k + field(40, 0.05)
        paper = np.empty((h, w, 3), np.float32)
        paper[:] = (239, 230, 208)
        tone = 1.0 + field(90, 0.012) + field(9, 0.008) + rng.standard_normal((h, w)).astype(np.float32) * 0.010
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        tone += 0.0035 * np.sin(yy * (2 * np.pi / (3.2 * s + 0.8))) + 0.004 * (np.abs(((xx + 40 * s) % (172 * s)) - 86 * s) < 1.0)
        fib = Image.new('L', (w, h), 128)
        d = ImageDraw.Draw(fib)
        for _ in range(int(2600 * s * s)):
            x, y = rng.uniform(0, w), rng.uniform(0, h)
            a = rng.uniform(0, np.pi)
            ln = rng.uniform(6, 26) * s
            d.line([(x, y), (x + ln * np.cos(a), y + ln * np.sin(a))], fill=int(128 + rng.choice((-1, 1)) * rng.uniform(5, 13)), width=1)
        tone += (np.asarray(fib.filter(ImageFilter.GaussianBlur(0.6)), dtype=np.float32) - 128) / 255.0 * 0.5
        edge = np.minimum(np.minimum(xx, w - 1 - xx) / (w * 0.5), np.minimum(yy, h - 1 - yy) / (h * 0.5))
        tone *= 0.93 + 0.07 * np.clip(edge * 3.2, 0, 1) ** 0.7
        paper *= tone[..., None]
        paper[..., 2] *= 0.975 + 0.025 * np.clip(edge * 3.2, 0, 1)
        self.paper = paper
        self.K = np.array((27, 24, 22), np.float32) / 255.0
        self.V = np.array((205, 58, 30), np.float32) / 255.0

    def ink(self, png):
        im = Image.open(io.BytesIO(png)).convert('L').resize((self.w, self.h), Image.LANCZOS)
        return 1.0 - np.asarray(im, dtype=np.float32) / 255.0

    @staticmethod
    def _blur(a, r):
        return np.asarray(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255.0

    def base(self, k_png, v_png):
        k, v = self.ink(k_png), self.ink(v_png)
        k = np.clip(0.95 * k + 0.36 * self._blur(k, 0.8), 0, 1)
        v = np.clip(0.92 * v + 0.34 * self._blur(v, 0.8), 0, 1)
        k = np.clip(k * self.take_k, 0, 1) ** 0.80
        v = np.clip(v * self.take_v, 0, 1) ** 0.95
        return self.paper * (1 - v[..., None] * (1 - self.V)) * (1 - k[..., None] * (1 - self.K))

    def finish(self, base, seed):
        g = np.random.default_rng(1000 + seed).standard_normal((self.h, self.w, 1)).astype(np.float32) * 1.1
        return np.clip(base + g, 0, 255).astype(np.uint8)


def stream(work, f0, f1):
    """Yield (frame, signature, black png or None, red png or None)."""
    js = os.path.join(work, 'snap_motion.js')
    open(js, 'w').write(SNAP_JS)
    env = dict(os.environ, NODE_PATH='/opt/node-tools/node_modules')
    pr = subprocess.Popen(['node', js, os.path.join(work, 'motion.html'), str(T0), str(FPS), str(f0), str(f1)], stdout=subprocess.PIPE, env=env)

    def rd(n):
        b = b''
        while len(b) < n:
            c = pr.stdout.read(n - len(b))
            if not c:
                raise SystemExit('snapshot stream ended early')
            b += c
        return b

    for f in range(f0, f1):
        sig = rd(struct.unpack('<I', rd(4))[0]).decode()
        n = struct.unpack('<I', rd(4))[0]
        k = rd(n) if n else None
        n = struct.unpack('<I', rd(4))[0]
        v = rd(n) if n else None
        yield f, sig, k, v
    pr.wait()


if __name__ == '__main__':
    mode, work = sys.argv[1], os.path.abspath(sys.argv[2])
    os.makedirs(work, exist_ok=True)
    if mode == 'page':
        open(os.path.join(work, 'motion.html'), 'w').write(build_page())
        print('wrote', os.path.join(work, 'motion.html'))
    elif mode == 'still':
        t, out = float(sys.argv[3]), sys.argv[4]
        f = int(round((t - T0) * FPS))
        pr = Printer()
        for f_, sig, k, v in stream(work, f, f + 1):
            Image.fromarray(pr.finish(pr.base(k, v), f_)).save(out, quality=93)
        print('wrote', out)
    elif mode == 'video':
        wav, out = sys.argv[3], sys.argv[4]
        n = int(DUR * FPS)
        pr = Printer()
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (OW, OH), '-r', str(FPS), '-i', '-',
                               '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-pix_fmt', 'yuv420p',
                               '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart',
                               '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', out], stdin=subprocess.PIPE)
        base, drawn = None, 0
        for f, sig, k, v in stream(work, 0, n):
            if k is not None:
                base = pr.base(k, v)
                drawn += 1
            ff.stdin.write(pr.finish(base, f).tobytes())
            if f % 60 == 0:
                print('frame', f, 'printed', drawn, flush=True)
        ff.stdin.close()
        ff.wait()
        print('wrote', out, 'frames printed', drawn, 'of', n)
