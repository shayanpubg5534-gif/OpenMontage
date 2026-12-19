#!/usr/bin/env python3
"""Phase 6B review sheets from the 2560x1440 key frames.
    python3 sheets.py <6A frames dir> <6B frames dir> <plates dir> <out dir>
Writes: beforeafter_<seq>.png (6A left, 6B right), sheet_all.png (all 17), sheet_<seq>.png,
era_transition_k02_k03.png (K02 2025 and K03 1970 plates, rendered with ?plate=1 so no overlay or caption, joined at a light seam: a still of the planned time-slip),
mobile_portrait.png and mobile_landscape.png (true phone size at 3 px per dp)."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

HERE = Path(__file__).resolve().parent
A, B6, PL, OUT = map(Path, sys.argv[1:5]); OUT.mkdir(parents=True, exist_ok=True)
F = json.loads((HERE / "frames.json").read_text())
FB = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', s)
FM = lambda s: ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', s)
BG = (24, 27, 34); INK = (240, 236, 228); DIM = (170, 176, 188); GOLD = (226, 190, 110)
SEQ = {'q0': 'q0 · Cold open, the clock (test T1 runs 0:00–0:53)', 'retention': 'Retention-risk sequence · one paycheck, then two (test T7)',
       'q2c': 'q2c · The two walls', 'q3b': 'q3b · The cul-de-sac of rate flags', 'q5': 'q5 · One lot, one tripod, twenty years',
       'q6': 'q6 · Resetting the clock'}
SUB = 'Episode 006 · Phase 6B refined key frames · 2560×1440 production renderer stills · captions from Revision 5.1 (timing provisional)'
img = lambda d, i, w: Image.open(d / f"{i}.png").convert('RGB').resize((w, w * 9 // 16), Image.LANCZOS)

def sheet(frames, title, cols, tw, name):
    th = tw * 9 // 16; pad = 36; lab = 74; rows = (len(frames) + cols - 1) // cols
    W = pad + cols * (tw + pad); H = 140 + rows * (th + lab + pad) + 20
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((pad, 40), title, font=FB(46), fill=INK); d.text((pad, 96), SUB, font=FM(24), fill=DIM)
    for i, f in enumerate(frames):
        x = pad + (i % cols) * (tw + pad); y = 140 + (i // cols) * (th + lab + pad)
        im.paste(img(B6, f['id'], tw), (x, y))
        d.text((x, y + th + 12), f"{f['id'].upper()} · {f['shot']} · {f['t']}", font=FB(28), fill=INK)
        d.text((x, y + th + 46), f['title'], font=FM(24), fill=DIM)
    im.save(OUT / f'{name}.png', optimize=True); print(name, im.size)

def before_after(frames, title, name):
    tw = 1180; th = tw * 9 // 16; pad = 36; lab = 56
    W = pad + 2 * (tw + pad); H = 190 + len(frames) * (th + lab + pad)
    im = Image.new('RGB', (W, H), BG); d = ImageDraw.Draw(im)
    d.text((pad, 36), f'Before / after · {title}', font=FB(46), fill=INK)
    d.text((pad, 96), 'Left: Phase 6A (preserved, unchanged). Right: Phase 6B refinement. Same 2560×1440 renderer and pinned engines.', font=FM(26), fill=DIM)
    d.text((pad, 140), 'PHASE 6A', font=FB(30), fill=DIM); d.text((pad * 2 + tw, 140), 'PHASE 6B', font=FB(30), fill=GOLD)
    for r, f in enumerate(frames):
        y = 190 + r * (th + lab + pad)
        im.paste(img(A, f['id'], tw), (pad, y)); im.paste(img(B6, f['id'], tw), (pad * 2 + tw, y))
        d.text((pad, y + th + 12), f"{f['id'].upper()} · {f['shot']} · {f['t']} · {f['title']}", font=FB(28), fill=INK)
    im.save(OUT / f'{name}.png', optimize=True); print(name, im.size)

def era_transition():
    a = Image.open(PL / 'k02.png').convert('RGB'); b = Image.open(PL / 'k03.png').convert('RGB')
    W, H = a.size; m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    # a slanted seam: 1970 enters from the right like light moving across the same counter
    d.polygon([(int(W * .56), 0), (W, 0), (W, H), (int(W * .44), H)], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(28)); out = Image.composite(b, a, m)
    glow = Image.new('L', (W, H), 0); g = ImageDraw.Draw(glow)
    g.line([(int(W * .56), 0), (int(W * .44), H)], fill=255, width=26); glow = glow.filter(ImageFilter.GaussianBlur(34))
    warm = Image.new('RGB', (W, H), (255, 236, 200)); out = Image.composite(warm, out, glow.point(lambda v: int(v * .55)))
    dd = ImageDraw.Draw(out)
    for x, t in ((90, '2025'), (W - 90, '1970')):
        w = dd.textlength(t, font=FB(64)); bx = x if t == '2025' else x - w - 56
        dd.rounded_rectangle((bx, H - 190, bx + w + 56, H - 96), 18, fill=(18, 22, 30)); dd.text((bx + 28, H - 182), t, font=FB(64), fill=INK)
    out.save(OUT / 'era_transition_k02_k03.png', optimize=True); print('era_transition', out.size)

D = 3  # px per dp (xxhdpi)
def phone_portrait(fid):
    w, h = 360 * D, 760 * D; im = Image.new('RGB', (w + 60, h + 60), (12, 12, 14)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w + 59, h + 59), 90, fill=(30, 30, 34)); scr = Image.new('RGB', (w, h), (15, 15, 15)); sd = ImageDraw.Draw(scr)
    scr.paste(img(B6, fid, w), (0, 28 * D)); y = 28 * D + w * 9 // 16 + 16 * D
    for ww in [300, 220, 0, 330, 300, 280, 0, 330, 300]:
        if ww: sd.rounded_rectangle((16 * D, y, (16 + ww) * D, y + 10 * D), 5 * D, fill=(48, 48, 52))
        y += 22 * D
    im.paste(scr, (30, 30)); return im
def phone_landscape(fid):
    w, h = 780 * D, 360 * D; im = Image.new('RGB', (w + 60, h + 60), (12, 12, 14)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w + 59, h + 59), 90, fill=(30, 30, 34)); scr = Image.new('RGB', (w, h), (0, 0, 0))
    scr.paste(img(B6, fid, 640 * D), ((w - 640 * D) // 2, 0)); im.paste(scr, (30, 30)); return im
def mobile():
    P = ['k01', 'k05', 'k06', 'k12', 'k15', 'k17']; ph = [phone_portrait(f) for f in P]; pw, phh = ph[0].size
    s = Image.new('RGB', (40 + 3 * (pw + 40), 200 + 2 * (phh + 90)), BG); d = ImageDraw.Draw(s)
    d.text((40, 40), 'Mobile check · portrait, 360 dp wide (3 px per dp, true phone size) · Phase 6B', font=FB(64), fill=INK)
    d.text((40, 120), 'Video 360 × 203 dp (layout px × 0.1875): caption 8.6 dp; label and qualifier text 5.6 to 8.3 dp (30 to 44 px, nothing essential below 30); badges 5.6 dp; credits 4.9 dp. Full citations also go in the description.', font=FM(40), fill=DIM)
    for i, (f, p) in enumerate(zip(P, ph)):
        x = 40 + (i % 3) * (pw + 40); y = 200 + (i // 3) * (phh + 90); s.paste(p, (x, y)); d.text((x, y + phh + 16), f.upper(), font=FB(48), fill=INK)
    s.save(OUT / 'mobile_portrait.png', optimize=True)
    L = ['k02', 'k09', 'k13', 'k16']; lp = [phone_landscape(f) for f in L]; lw, lh = lp[0].size
    s = Image.new('RGB', (40 + 2 * (lw + 40), 200 + 2 * (lh + 90)), BG); d = ImageDraw.Draw(s)
    d.text((40, 40), 'Mobile check · landscape, 360 dp tall (video 640 × 360 dp, 3 px per dp) · Phase 6B', font=FB(64), fill=INK)
    d.text((40, 120), 'Layout px × 0.333: caption 15.3 dp; label and qualifier text 10 to 14.7 dp; badges 10 dp; credits 8.7 dp.', font=FM(40), fill=DIM)
    for i, (f, p) in enumerate(zip(L, lp)):
        x = 40 + (i % 2) * (lw + 40); y = 200 + (i // 2) * (lh + 90); s.paste(p, (x, y)); d.text((x, y + lh + 16), f.upper(), font=FB(48), fill=INK)
    s.save(OUT / 'mobile_landscape.png', optimize=True); print('mobile ok')

for k, v in SEQ.items():
    fr = [f for f in F if f['seq'] == k]
    sheet(fr, v, min(len(fr), 3 if len(fr) != 2 else 2), 1100 if len(fr) <= 3 else 820, f'sheet_{k}')
    before_after(fr, v, f'beforeafter_{k}')
sheet(F, 'All 17 key frames · Phase 6B · environment, palette and light variety (STANDARD §3F)', 4, 620, 'sheet_all')
era_transition(); mobile()
