"""Builds the single PDF report of the creative challenge from the Markdown
documents in this folder, with the styleframes and comparison stills embedded.

    python3 build_report.py STILLS_DIR OUT.pdf

STILLS_DIR must hold A_front_walk_1981_2560x1440.png, B_real_street_2560x1440.png,
C_ledger_plate_2560x1440.png and comparison_two_walls_stills.png; C_plate_motion_frames.jpg
is included when present.
Needs pandoc and the pre-installed Chromium (through Playwright).
"""
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')

CSS = """
@font-face{font-family:'Fraunces';src:url('file://%(f)s/Fraunces-600.ttf');font-weight:600}
@font-face{font-family:'Inter';src:url('file://%(f)s/Inter-Regular.otf');font-weight:400}
@font-face{font-family:'Inter';src:url('file://%(f)s/Inter-Medium.otf');font-weight:500}
@font-face{font-family:'Inter';src:url('file://%(f)s/Inter-SemiBold.otf');font-weight:600}
@page{size:A4;margin:17mm 16mm 18mm 16mm}
html{font-family:Inter,sans-serif;font-size:10.4pt;line-height:1.5;color:#1d1b18}
body{margin:0}
h1{font-family:Fraunces,serif;font-weight:600;font-size:25pt;line-height:1.12;margin:0 0 4mm;letter-spacing:-.01em;break-before:page}
h1.first{break-before:auto}
h2{font-family:Fraunces,serif;font-weight:600;font-size:15.5pt;line-height:1.2;margin:8mm 0 2.5mm;break-after:avoid}
h3{font-weight:600;font-size:11.5pt;margin:6mm 0 1.5mm;break-after:avoid}
p{margin:0 0 2.8mm}
ul,ol{margin:0 0 3mm;padding-left:5.2mm}
li{margin:0 0 1.3mm}
blockquote{margin:3mm 0 4mm;padding:2.5mm 5mm;border-left:1.1mm solid #cd3a1e;background:#f5f0e4;font-family:Fraunces,serif;font-size:12pt;line-height:1.4}
blockquote p{margin:0}
table{border-collapse:collapse;width:100%%;margin:2mm 0 5mm;font-size:8.4pt;line-height:1.38}
th{text-align:left;font-weight:600;border-bottom:.35mm solid #1d1b18;padding:1.4mm 1.6mm;vertical-align:bottom}
td{border-bottom:.15mm solid #c9c2b2;padding:1.4mm 1.6mm;vertical-align:top;overflow-wrap:break-word}
td code,td a{overflow-wrap:anywhere}
tr{break-inside:avoid}
code{font-family:'DejaVu Sans Mono',monospace;font-size:8.2pt;background:#f1ece0;padding:0 .8mm;border-radius:.6mm;overflow-wrap:anywhere}
pre{background:#f1ece0;padding:3mm;border-radius:1mm;font-size:7.4pt;line-height:1.4;white-space:pre-wrap;overflow-wrap:anywhere}
pre code{background:none;padding:0;font-size:inherit}
figure{margin:3mm 0 5mm;break-inside:avoid}
figure img{width:100%%;display:block;border:.15mm solid #8d867a}
figcaption{font-size:8.4pt;color:#5a554c;margin-top:1.3mm}
.cover{height:255mm;display:flex;flex-direction:column;justify-content:space-between}
.cover .k{font-weight:600;letter-spacing:.14em;font-size:8.6pt;color:#cd3a1e;text-transform:uppercase}
.cover .t{font-family:Fraunces,serif;font-weight:600;font-size:40pt;line-height:1.04;letter-spacing:-.015em;margin:5mm 0 5mm}
.cover .s{font-size:12.5pt;line-height:1.45;max-width:150mm}
.cover img{width:100%%;border:.15mm solid #8d867a}
.cover .m{font-size:8.8pt;color:#5a554c;line-height:1.5}
.tall img{width:74%%;margin:0 auto}
"""


def small(src, dst, width, quality=88):
    im = Image.open(src).convert('RGB')
    h = int(round(im.height * width / im.width))
    im.resize((width, h), Image.LANCZOS).save(dst, quality=quality)
    return dst


def md_html(text):
    return subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html'], input=text, capture_output=True, text=True, check=True).stdout


def fig(path, caption, cls=''):
    return '\n\n<figure class="%s"><img src="file://%s"><figcaption>%s</figcaption></figure>\n\n' % (cls, path, caption)


def build(stills, out):
    work = tempfile.TemporaryDirectory(prefix='cc_report_', dir=os.path.dirname(os.path.abspath(out)))
    tmp = work.name
    A = small(os.path.join(stills, 'A_front_walk_1981_2560x1440.png'), os.path.join(tmp, 'A.jpg'), 1800)
    B = small(os.path.join(stills, 'B_real_street_2560x1440.png'), os.path.join(tmp, 'B.jpg'), 1800)
    C = small(os.path.join(stills, 'C_ledger_plate_2560x1440.png'), os.path.join(tmp, 'C.jpg'), 1800)
    cmp_src = Image.open(os.path.join(stills, 'comparison_two_walls_stills.png')).convert('RGB')
    # the tall comparison sheet is cut into its rows so each can sit on a page
    top, ch, rowgap, n = 190, 702, 74, 5
    rows = []
    for i in range(n):
        y0 = top + i * (ch + rowgap) - (44 if i == 0 else 6)
        y1 = top + i * (ch + rowgap) + ch + 56
        p = os.path.join(tmp, 'cmp_%d.jpg' % i)
        r = cmp_src.crop((0, y0, cmp_src.width, y1))
        r.resize((1800, int(round(r.height * 1800 / r.width))), Image.LANCZOS).save(p, quality=88)
        rows.append(p)

    audit = open(os.path.join(HERE, 'CREATIVE_AUDIT.md')).read()
    chal = open(os.path.join(HERE, 'CREATIVE_CHALLENGE.md')).read()
    rec = open(os.path.join(HERE, 'PRODUCTION_RECOMMENDATION.md')).read()
    assets = open(os.path.join(HERE, 'ASSETS.md')).read()

    def after_heading(text, heading, extra):
        assert heading in text, heading
        return text.replace(heading, heading + extra, 1)

    chal = after_heading(chal, '### A. The front walk, 1981', fig(A, 'Direction A. Path-traced 3D, 2560×1440 original, reduced here.'))
    chal = after_heading(chal, '### B. On the real street', fig(B, 'Direction B. Photograph: Carol M. Highsmith, Library of Congress. The walls are drawn over the photograph.'))
    chal = after_heading(chal, '### C. The ledger plate', fig(C, 'Direction C. Original two-ink engraved illustration, drawn in code.'))
    cmp_html = ''.join(fig(p, 'Delivered Act 2 on the left, redesign on the right.') for p in rows)
    chal = after_heading(chal, '## Original versus redesign', '\n\n' + cmp_html)
    pm = os.path.join(stills, 'C_plate_motion_frames.jpg')
    if os.path.exists(pm):
        chal = after_heading(chal, '## A second motion test: the plate',
                             fig(small(pm, os.path.join(tmp, 'PM.jpg'), 1800), 'Four moments of the plate motion test, at 352.4, 356.4, 363.4 and 368.4 s of the narration.'))
    # in the report the recommendation follows as a section, so the audit's pointer to its file is dropped
    head, _, last = audit.rstrip().rpartition('\n\n')
    if 'PRODUCTION_RECOMMENDATION.md' in last:
        audit = head + '\n'
    # the reproduction commands are for the repository, not for this report
    chal = chal.split('## Reproducing the frames')[0]

    parts = []
    for i, text in enumerate((audit, chal, rec, assets)):
        h = md_html(text)
        parts.append(h)
    body = '\n'.join(parts)
    cover = ('<div class="cover"><div><div class="k">The Epoch Ledger · Episode 006 · Experimental, separate from production</div>'
             '<div class="t">Creative quality challenge</div>'
             '<div class="s">An honest audit of Act 2, the two-walls passage reimagined three ways, one direction taken to a '
             '20-second motion demonstration, and a production recommendation with measured costs.</div></div>'
             '<img src="file://%s">'
             '<div class="m">Contents: 1. Act 2 creative audit · 2. The challenge: three directions and the motion demonstration · '
             '3. Recommended production approach · 4. Asset and licence register<br>'
             'Delivered with this report: three 2560×1440 styleframes, the 1920×1080 demonstration, a side-by-side comparison video and a stills comparison.</div></div>') % A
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
    print('wrote', out, os.path.getsize(out), 'bytes')


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
