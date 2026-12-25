"""Shared by both pilots: where things are, the locked narration's timing, the footer line for video, the encoder.

The pilots are 1920x1080 at 30 frames a second. Times are film times in seconds on the locked narration (Rev 5.2).
Frames are piped straight into the encoder; no frame sequence is written to disk.
"""
import json
import os
import subprocess

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
RD = os.path.dirname(HERE)                                   # production/ sits in redevelopment/ like pilot/ does
EP = os.path.dirname(RD)                                     # the episode folder
ROOT = os.path.abspath(os.path.join(EP, '..', '..', '..'))   # the repository
FONTS = os.path.join(RD, 'fonts')
PJ = os.path.join(ROOT, 'projects', 'american-housing-affordability')
OUT = os.path.join(PJ, 'redevelopment', 'opening_r1')        # finished passes of the revised opening, git-ignored, backed up to the renders repository
WORK = os.path.join(OUT, 'work')
PHOTOS = os.path.join(PJ, 'phase7b', 'work', 'use')          # registered working copies of the authentic photographs
NARRATION = os.path.join(PJ, 'phase7', 'hyperframes_r52', 'narration.wav')   # the locked recording
TIMING = os.path.join(EP, 'redevelopment', 'production', 'narration_r53', 'data', 'timing.json')
SCRIPT = os.path.join(EP, 'phase8', 'narration_r52', 'script.json')

FPS = 30
W, H = 1920, 1080
OPENING = (0.0, 88.0)                 # the revised opening: frames 0..2639 of the film
NFRAMES = 2640
NARR_END = 84.50                      # the narration is cut here with a short fade; the score carries the rest

F_LABEL = os.path.join(FONTS, 'Inter-Medium.otf')
F_LABEL_B = os.path.join(FONTS, 'Inter-SemiBold.otf')


def timing():
    """{line id: {'s': start, 'e': end, 'w': [[start, end, word], ...]}} from the locked narration."""
    return json.load(open(TIMING))


def word(line, n, tm=None):
    """Start time of the n-th word (0-based) of a narration line."""
    return (tm or timing())[line]['w'][n][0]


_fonts = {}


def _font(path, px):
    if (path, px) not in _fonts:
        _fonts[(path, px)] = ImageFont.truetype(path, px)
    return _fonts[(path, px)]


def footer(arr, tags, note, alpha=1.0, shade=0.42):
    """The one quiet line at the foot of the frame, for video: what kind of image this is, the qualifier, the source.

    arr: uint8 (H, W, 3). tags e.g. 'MODEL'. alpha fades the line in and out. Type is 27 px at 1080p, so the line
    can still be read when the video plays on a phone held sideways."""
    if alpha <= 0.004 or not (tags or note):
        return arr
    im = Image.fromarray(arr)
    w, h = im.size
    k = w / 1920.0
    band = int(132 * k)
    grad = Image.new('L', (1, band))
    for i in range(band):
        grad.putpixel((0, i), int(255 * shade * alpha * (i / (band - 1)) ** 1.5))
    im.paste(Image.new('RGB', (w, band), (8, 7, 6)), (0, h - band), grad.resize((w, band)))
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    fb, fm = _font(F_LABEL_B, int(27 * k)), _font(F_LABEL, int(27 * k))
    x, y = int(56 * k), h - int(62 * k)
    c1 = (246, 238, 222, int(255 * 0.90 * alpha))
    for ch in tags.upper():
        d.text((x, y), ch, font=fb, fill=c1)
        x += d.textlength(ch, font=fb) + 2.8 * k
    if note:
        d.text((x + int(20 * k), y), note, font=fm, fill=(246, 238, 222, int(255 * 0.80 * alpha)))
    return __import__('numpy').asarray(Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'))


class Encoder:
    """Raw RGB frames in, one H.264 file out. fps is the rate the frames are written at."""

    def __init__(self, path, w=W, h=H, fps=FPS, crf=14, preset='slow'):
        self.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (w, h), '-r', str(fps), '-i', '-',
                                   '-c:v', 'libx264', '-preset', preset, '-crf', str(crf), '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                                   '-colorspace', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-movflags', '+faststart', path], stdin=subprocess.PIPE)

    def write(self, arr):
        self.p.stdin.write(arr.tobytes())

    def close(self):
        self.p.stdin.close()
        return self.p.wait()
