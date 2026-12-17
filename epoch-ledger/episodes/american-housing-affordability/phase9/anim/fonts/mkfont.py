"""Convert Fraunces 800 (OFL 1.1, no Reserved Font Name; packaging/fonts) to a three.js typeface JSON for the Act 2
cast, bronze and stamped numerals. Glyph outlines are copied unchanged; only the container format differs.
    python3 mkfont.py  → fraunces800.typeface.json (beside this script)"""
import json
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[2] / 'packaging' / 'fonts' / 'fraunces-latin-800-normal.woff2'
CHARS = '0123456789.,%+-–→≈·:/ ' + 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
r = lambda v: round(v, 1) if v != int(v) else int(v)

class P(BasePen):
    def __init__(s, gs): super().__init__(gs); s.o = []
    def _moveTo(s, p): s.o += ['m', r(p[0]), r(p[1])]
    def _lineTo(s, p): s.o += ['l', r(p[0]), r(p[1])]
    def _qCurveToOne(s, c, p): s.o += ['q', r(p[0]), r(p[1]), r(c[0]), r(c[1])]
    def _curveToOne(s, c1, c2, p): s.o += ['b', r(p[0]), r(p[1]), r(c1[0]), r(c1[1]), r(c2[0]), r(c2[1])]
    def _closePath(s): s.o += ['z']

f = TTFont(str(SRC)); gs = f.getGlyphSet(); cmap = f.getBestCmap(); hm = f['hmtx']
glyphs = {}
for ch in CHARS:
    g = cmap.get(ord(ch))
    if not g: continue
    pen = P(gs); gs[g].draw(pen)
    xs = [v for i, v in enumerate(pen.o) if isinstance(v, (int, float))][0::2] or [0]
    glyphs[ch] = {'ha': hm[g][0], 'x_min': min(xs), 'x_max': max(xs), 'o': ' '.join(str(v) for v in pen.o)}
h = f['head']
out = {'glyphs': glyphs, 'familyName': 'Fraunces', 'ascender': f['hhea'].ascent, 'descender': f['hhea'].descent,
       'underlinePosition': f['post'].underlinePosition, 'underlineThickness': f['post'].underlineThickness,
       'boundingBox': {'xMin': h.xMin, 'yMin': h.yMin, 'xMax': h.xMax, 'yMax': h.yMax}, 'resolution': h.unitsPerEm,
       'original_font_information': {'license': 'SIL Open Font License 1.1', 'copyright': 'Copyright 2020 The Fraunces Project Authors',
                                     'source': 'packaging/fonts/fraunces-latin-800-normal.woff2'}, 'cssFontWeight': 'bold', 'cssFontStyle': 'normal'}
(HERE / 'fraunces800.typeface.json').write_text(json.dumps(out, separators=(',', ':')))
print(len(glyphs), 'glyphs', sorted(set(CHARS) - set(glyphs)))
