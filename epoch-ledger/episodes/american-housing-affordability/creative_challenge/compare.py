"""Original versus redesign, for the two-walls passage (350.40 to 370.40 s).

    python3 compare.py stills ACT2_review.mp4 FRAMES_DIR OUT.png
    python3 compare.py video  ACT2_review_1080p.mp4 DEMO.mp4 OUT.mp4

The delivered Act 2 review files are only read. The act starts at film time
220.5667 s (frame 6617), so narration time t is at t - 220.5667 s in them.
"""
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import finish_a

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, 'fonts')
ACT0 = 6617 / 30.0
T0, FPS = 350.40, 30
BG = (16, 15, 14)
CREAM = (244, 236, 218)
ORANGE = (255, 122, 58)
DIM = (168, 160, 146)

# five moments, each named by the words being spoken
BEATS = [
    (352.20, '"…every buyer has to get past"'),
    (355.90, '"…and the payment to stay in"'),
    (361.50, '"…the 1981 buyer faced a higher payment wall"'),
    (365.20, '"…and a lower entry wall"'),
    (369.90, '"By 2025, that had reversed"'),
]


def font(name, px):
    return ImageFont.truetype(os.path.join(FONTS, name), int(round(px)))


def grab(video, t, size):
    """One frame of the delivered act at narration time t."""
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, 'f.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.4f' % (t - ACT0), '-i', video, '-frames:v', '1', p], check=True)
        return Image.open(p).convert('RGB').resize(size, Image.LANCZOS)


def stills(original, frames_dir, out):
    cw, ch, gap, mx, top, rowgap = 1248, 702, 24, 20, 190, 74
    W = mx * 2 + cw * 2 + gap
    H = top + len(BEATS) * (ch + rowgap) + 40
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    d.text((mx, 34), 'The two walls', font=font('Fraunces-600.ttf', 64), fill=CREAM)
    d.text((mx + 2, 112), 'Narration 350.4 to 370.4 s. Left: the delivered Act 2. Right: the redesign (direction A), frames from the motion demonstration.',
           font=font('Inter-Regular.otf', 24), fill=DIM)
    d.text((mx, top - 38), 'DELIVERED ACT 2', font=font('Inter-SemiBold.otf', 22), fill=DIM)
    d.text((mx + cw + gap, top - 38), 'REDESIGN', font=font('Inter-SemiBold.otf', 22), fill=ORANGE)
    for i, (t, words) in enumerate(BEATS):
        y = top + i * (ch + rowgap)
        im.paste(grab(original, t, (cw, ch)), (mx, y))
        f = int(round((t - T0) * FPS))
        import json
        meta = json.load(open(os.path.join(frames_dir, 'f_%04d.json' % f)))
        raw = Image.open(os.path.join(frames_dir, 'f_%04d.jpg' % f)).convert('RGB')
        new = finish_a.finish(raw, meta['t'], meta['shot'], meta['year'], seed=f, grain=0.010)
        im.paste(new.resize((cw, ch), Image.LANCZOS), (mx + cw + gap, y))
        d.text((mx, y + ch + 12), '%.1f s   %s' % (t, words), font=font('Inter-Medium.otf', 24), fill=CREAM)
    im.save(out)
    print('wrote', out, im.size)


def video(original, demo, out):
    pw, ph, gut = 944, 531, 16
    x0, x1, y = 8, 8 + pw + gut, 300
    bg = Image.new('RGB', (1920, 1080), BG)
    d = ImageDraw.Draw(bg)
    d.text((x0 + 4, 92), 'The two walls', font=font('Fraunces-600.ttf', 58), fill=CREAM)
    d.text((x0 + 6, 168), 'Narration 350.4 to 370.4 s, the same locked recording under both pictures', font=font('Inter-Regular.otf', 24), fill=DIM)
    d.text((x0 + 4, y - 40), 'DELIVERED ACT 2', font=font('Inter-SemiBold.otf', 22), fill=DIM)
    d.text((x1 + 4, y - 40), 'REDESIGN, DIRECTION A', font=font('Inter-SemiBold.otf', 22), fill=ORANGE)
    d.text((x0 + 4, y + ph + 22), 'As delivered for review (three.js rasterizer)', font=font('Inter-Regular.otf', 22), fill=DIM)
    d.text((x1 + 4, y + ph + 22), 'Path traced, 1920×1080 source shown at half size', font=font('Inter-Regular.otf', 22), fill=DIM)
    with tempfile.TemporaryDirectory() as tmp:
        bgp = os.path.join(tmp, 'bg.png')
        bg.save(bgp)
        f0 = int(round((T0 - ACT0) * FPS))
        n = 600
        fc = ('[0:v]trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS,scale=%d:%d:flags=lanczos[a];'
              '[1:v]scale=%d:%d:flags=lanczos[b];'
              '[2:v][a]overlay=%d:%d[x];[x][b]overlay=%d:%d,format=yuv420p[v]') % (f0, f0 + n, pw, ph, pw, ph, x0, y, x1, y)
        cmd = ['ffmpeg', '-y', '-v', 'error', '-i', original, '-i', demo, '-loop', '1', '-framerate', '30', '-i', bgp,
               '-filter_complex', fc, '-map', '[v]', '-map', '1:a', '-frames:v', str(n), '-r', '30',
               '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
               '-c:a', 'copy', '-movflags', '+faststart', '-shortest', out]
        subprocess.run(cmd, check=True)
    print('wrote', out)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        stills(sys.argv[2], sys.argv[3], sys.argv[4])
    elif mode == 'video':
        video(sys.argv[2], sys.argv[3], sys.argv[4])
