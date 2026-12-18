"""Builds the single PDF of the redevelopment proposal from the Markdown documents in this folder, with the styleframes
embedded, and a contact sheet of all the styleframes.

    python3 build_proposal.py STILLS_DIR OUT.pdf

STILLS_DIR holds the 2560x1440 styleframes (S1 to S3, T1 to T4). A frame that is missing is left out, so the script can
run before every frame is finished. Needs pandoc and the pre-installed Chromium (through Playwright).
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')

FRAMES = [
    ('S1', 'S1_the_walk_2560x1440.png', 'The walk', 'Cold open. Paper theater, drawn in code.'),
    ('T1', 'T1_sheet_of_one_hundred_2560x1440.png', 'The sheet of one hundred', 'Chapter 2. Flat lay, path traced.'),
    ('S2', 'S2_night_town_2560x1440.png', 'The cheap loans are still out there', 'Chapter 3. Night town, drawn in code.'),
    ('T2', 'T2_pop_up_bust_2560x1440.png', 'The bust', 'Chapter 5. Pop-up book, path traced.'),
    ('S3', 'S3_blueprint_2560x1440.png', 'It isn\'t the same house', 'Chapter 1. Cyanotype drawing on the lamp, drawn in code.'),
    ('T3', 'T3_record_under_glass_2560x1440.png', 'The record under glass', 'Chapter 2. Authentic photographs as film, path traced.'),
    ('S4', 'S4_who_they_were_2560x1440.png', 'Who they were', 'Chapter 2. Authentic statute pages with paper figures, drawn in code.'),
    ('T4', 'T4_eighteen_against_ten_2560x1440.png', 'Eighteen against ten', 'Chapter 6. Two adding-machine tapes, path traced.'),
]

CSS = """
@font-face{font-family:'Fraunces';src:url('file://%(f)s/Fraunces-600.ttf');font-weight:600}
@font-face{font-family:'Inter';src:url('file://%(f)s/Inter-Regular.otf');font-weight:400}
@font-face{font-family:'Inter';src:url('file://%(f)s/Inter-Medium.otf');font-weight:500}
@font-face{font-family:'Inter';src:url('file://%(f)s/Inter-SemiBold.otf');font-weight:600}
@page{size:A4;margin:17mm 16mm 18mm 16mm}
html{font-family:Inter,sans-serif;font-size:10.3pt;line-height:1.5;color:#1d1b18}
body{margin:0}
h1{font-family:Fraunces,serif;font-weight:600;font-size:25pt;line-height:1.12;margin:0 0 4mm;letter-spacing:-.01em;break-before:page}
h2{font-family:Fraunces,serif;font-weight:600;font-size:15pt;line-height:1.2;margin:7.5mm 0 2.5mm;break-after:avoid}
h3{font-weight:600;font-size:11.2pt;margin:5.5mm 0 1.2mm;break-after:avoid}
p{margin:0 0 2.7mm}
ul,ol{margin:0 0 3mm;padding-left:5.2mm}
li{margin:0 0 1.2mm}
table{border-collapse:collapse;width:100%%;margin:2mm 0 5mm;font-size:8.3pt;line-height:1.38}
th{text-align:left;font-weight:600;border-bottom:.35mm solid #1d1b18;padding:1.4mm 1.6mm;vertical-align:bottom}
td{border-bottom:.15mm solid #c9c2b2;padding:1.4mm 1.6mm;vertical-align:top;overflow-wrap:break-word}
td code,td a{overflow-wrap:anywhere}
tr{break-inside:avoid}
code{font-family:'DejaVu Sans Mono',monospace;font-size:8.1pt;background:#f1ece0;padding:0 .8mm;border-radius:.6mm;overflow-wrap:anywhere}
figure{margin:3mm 0 5mm;break-inside:avoid}
figure img{width:100%%;display:block;border:.15mm solid #8d867a}
figcaption{font-size:8.3pt;color:#5a554c;margin-top:1.3mm}
.cover{height:255mm;display:flex;flex-direction:column;justify-content:space-between}
.cover .k{font-weight:600;letter-spacing:.14em;font-size:8.6pt;color:#0a7678;text-transform:uppercase}
.cover .t{font-family:Fraunces,serif;font-weight:600;font-size:44pt;line-height:1.02;letter-spacing:-.015em;margin:5mm 0 5mm}
.cover .s{font-size:12.4pt;line-height:1.45;max-width:158mm}
.cover img{width:100%%;border:.15mm solid #8d867a}
.cover .m{font-size:8.8pt;color:#5a554c;line-height:1.5}
"""


def small(src, dst, width, quality=90):
    im = Image.open(src).convert('RGB')
    h = int(round(im.height * width / im.width))
    im.resize((width, h), Image.LANCZOS).save(dst, quality=quality)
    return dst


def md_html(text):
    return subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html'], input=text, capture_output=True, text=True, check=True).stdout


def fig(path, caption):
    return '\n\n<figure><img src="file://%s"><figcaption>%s</figcaption></figure>\n\n' % (path, caption)


def contact_sheet(stills, out, have):
    """All the styleframes on one sheet, labelled, for a first look."""
    cw, ch, gap, pad, lab = 1180, 664, 26, 44, 62
    cols = 2
    rows = -(-len(have) // cols)
    W = pad * 2 + cols * cw + (cols - 1) * gap
    H = pad * 2 + rows * (ch + lab) + (rows - 1) * gap + 96
    sheet = Image.new('RGB', (W, H), (18, 17, 16))
    d = ImageDraw.Draw(sheet)
    ft = ImageFont.truetype(os.path.join(FONTS, 'Fraunces-600.ttf'), 46)
    fl = ImageFont.truetype(os.path.join(FONTS, 'Inter-SemiBold.otf'), 25)
    fs = ImageFont.truetype(os.path.join(FONTS, 'Inter-Regular.otf'), 23)
    d.text((pad, pad - 6), 'The light table: styleframes', font=ft, fill=(244, 236, 220))
    y0 = pad + 96
    for i, (key, fn, title, note) in enumerate(have):
        x = pad + (i % cols) * (cw + gap)
        y = y0 + (i // cols) * (ch + lab + gap)
        im = Image.open(os.path.join(stills, fn)).convert('RGB').resize((cw, ch), Image.LANCZOS)
        sheet.paste(im, (x, y))
        d.text((x, y + ch + 14), '%s  %s' % (key, title), font=fl, fill=(244, 236, 220))
        tw = d.textlength('%s  %s' % (key, title), font=fl)
        d.text((x + tw + 22, y + ch + 15), note, font=fs, fill=(170, 164, 150))
    sheet.save(out, quality=90)
    return out


def build(stills, out):
    work = tempfile.TemporaryDirectory(prefix='rd_report_', dir=os.path.dirname(os.path.abspath(out)))
    tmp = work.name
    have = [f for f in FRAMES if os.path.exists(os.path.join(stills, f[1]))]
    img = {key: small(os.path.join(stills, fn), os.path.join(tmp, key + '.jpg'), 1900) for key, fn, _, _ in have}
    sheet = contact_sheet(stills, os.path.join(stills, 'contact_sheet.jpg'), have)
    sheet_small = small(sheet, os.path.join(tmp, 'sheet.jpg'), 1900)

    def read(name):
        return open(os.path.join(HERE, name)).read()

    def after_heading(text, heading, extra):
        assert heading in text, heading
        return text.replace(heading, heading + extra, 1)

    vision = read('01_CREATIVE_VISION.md')
    plan = read('02_SEQUENCE_PLAN.md')
    frames = read('03_STYLEFRAMES.md')
    flow = read('04_PRODUCTION_WORKFLOW.md')
    honest = read('05_HONEST_ASSESSMENT.md')
    assets = read('ASSETS.md')

    vision = after_heading(vision, '## Five ways of looking at one table', fig(sheet_small, 'The eight styleframes. Each is shown at full width in section 3.'))
    for key, fn, title, note in have:
        for line in frames.splitlines():
            if line.startswith('### %s.' % key):
                frames = after_heading(frames, line, fig(img[key], '%s. %s 2560x1440 original, reduced here.' % (key, note)))
                break

    body = '\n'.join(md_html(t) for t in (vision, plan, frames, flow, honest, assets))
    cover = ('<div class="cover"><div><div class="k">The Epoch Ledger · Episode 006 · Redevelopment proposal · Separate from every existing production</div>'
             '<div class="t">The light table</div>'
             '<div class="s">A house is bought on paper, so this film is made from paper: one table, one lamp, and the whole '
             'argument built in front of the viewer. A complete creative vision for "Why Buying a House in America Got So Hard", '
             'with the locked narration and every verified figure unchanged.</div></div>'
             '<img src="file://%s">'
             '<div class="m">Contents: 1. Creative vision · 2. Sequence-by-sequence redevelopment plan · 3. Styleframes · '
             '4. Production workflow, rendering estimates and storage strategy · 5. Honest assessment · 6. Asset and license register<br>'
             'No production has started. Delivered with this document: eight 2560x1440 styleframes and a contact sheet.</div></div>') % img.get('S1', sheet_small)
    html = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s</body></html>' % (CSS % {'f': FONTS}, cover, body)
    hp = os.path.join(tmp, 'report.html')
    open(hp, 'w').write(html)
    js = os.path.join(tmp, 'pdf.js')
    open(js, 'w').write(
        "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
        "await p.goto('file://%s');await p.evaluate(()=>document.fonts.ready);"
        "await p.pdf({path:'%s',format:'A4',printBackground:true,preferCSSPageSize:true});await b.close();})();" % (hp, out))
    env = dict(os.environ, NODE_PATH='/opt/node-tools/node_modules')
    subprocess.run(['node', js], check=True, env=env)
    work.cleanup()
    print('wrote', out, os.path.getsize(out), 'bytes;', len(have), 'styleframes')


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
