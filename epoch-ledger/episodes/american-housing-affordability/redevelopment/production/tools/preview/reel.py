"""reel.py OUT.mp4 : one before-and-after reel. Each part: a one-second card, the delivered film, then the new render, both full frame with the film's own sound."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H = 2560, 1440
FILM, D, T = '/dev/shm/w/filmC/film.mp4', '/dev/shm/w/fd/', '/dev/shm/w/fd/reel/'
os.makedirs(T, exist_ok=True)
PARTS = [('gate', 21016, 21244, 'Buyers and renters', '11:41 to 11:48'), ('lock', 14811, 15152, 'The homeowner who stays put', '8:13 to 8:25'),
         ('single', 17734, 18184, 'The one-income buyer', '9:51 to 10:06'), ('walk', 1630, 1725, 'The walk past the mailbox', '0:54 to 0:57'),
         ('lamp', 235, 300, 'The fade out of the first shot', '0:08 to 0:10'), ('clock', 17120, 17355, '1987 and 2025, each with its own figure', '9:31 to 9:38')]
def font(px, bold=True):
    return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % ('Bold' if bold else 'Medium'), px)
def label(txt, col, out):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = font(46)
    w = d.textlength(txt, font=f); x, y = 44, H - 44 - 84
    d.rounded_rectangle([x, y, x + w + 56, y + 84], 14, fill=(14, 20, 40, 235)); d.text((x + 28, y + 42), txt, font=f, fill=col, anchor='lm'); im.save(out)
def card(n, a, b, out):
    im = Image.new('RGB', (W, H), (16, 22, 42)); d = ImageDraw.Draw(im)
    d.text((W / 2, H / 2 - 40), a, font=font(104), fill=(246, 240, 224), anchor='mm'); d.text((W / 2, H / 2 + 90), 'Before, then after   ·   ' + b, font=font(56, False), fill=(232, 178, 66), anchor='mm'); im.save(out)
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
V = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30', '-g', '60', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2']
if __name__ == '__main__':
    out = sys.argv[1]; label('BEFORE', (226, 226, 226), T + 'b.png'); label('AFTER', (246, 196, 84), T + 'a.png'); L = []
    for i, (k, a, b, t, w) in enumerate(PARTS):
        n = b - a + 1; s, d = a / 30, n / 30
        card(i, t, w, T + k + '_c.png')
        ff('-loop', '1', '-framerate', '30', '-t', '1.2', '-i', T + k + '_c.png', '-f', 'lavfi', '-t', '1.2', '-i', 'anullsrc=r=48000:cl=stereo', '-shortest', *V, T + k + '_0.mkv')
        au = 'afade=t=in:d=0.04,afade=t=out:st=%.3f:d=0.08' % (d - 0.08)
        ff('-ss', '%.4f' % (s - 1 / 90), '-i', FILM, '-i', T + 'b.png', '-ss', '%.4f' % s, '-t', '%.4f' % d, '-i', FILM, '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto[v];[2:a]%s[a]' % au, '-map', '[v]', '-map', '[a]', '-frames:v', str(n), *V, T + k + '_1.mkv')
        ff('-i', D + {'single': 'single2', 'clock': 'clock2'}.get(k, k) + '.mp4', '-i', T + 'a.png', '-ss', '%.4f' % s, '-t', '%.4f' % d, '-i', FILM, '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto[v];[2:a]%s[a]' % au, '-map', '[v]', '-map', '[a]', '-frames:v', str(n), *V, T + k + '_2.mkv')
        L += [T + '%s_%d.mkv' % (k, j) for j in range(3)]; print(k, n, flush=True)
    open(T + 'l.txt', 'w').write(''.join("file '%s'\n" % p for p in L))
    ff('-f', 'concat', '-safe', '0', '-i', T + 'l.txt', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out)
