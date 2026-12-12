"""Paired stills: the same narration moments from Phase 7B (left) and Phase 7C (right), one row per moment.
A moment past the end of the 7B clip shows a blank left cell (the 7B T4 test stopped at 683.8 s)."""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw, ImageFont
pb, pc, out, T = sys.argv[1:5]
# moments in seconds from the clip start, chosen on narration words (phase7/anim/data/timing.json)
M = {"T1": [1.5, 6.0, 9.5, 15.0, 19.0, 23.5, 26.0, 30.5, 38.0, 46.0],
     "T4": [1.0, 5.5, 7.6, 12.4, 15.5, 21.0, 24.6, 32.4, 40.3, 49.0, 62.0]}[T]
dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
DB = dur(pb)
W, H = 960, 540; f = ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf", 26)
sheet = Image.new("RGB", (2 * W + 80, len(M) * (H + 10) + 60), (18, 18, 18)); d = ImageDraw.Draw(sheet)
d.text((10, 16), "Phase 7B", font=f, fill=(230, 230, 230)); d.text((W + 80, 16), "Phase 7C", font=f, fill=(230, 230, 230))
with tempfile.TemporaryDirectory() as tmp:
    for i, t in enumerate(M):
        for j, src in enumerate((pb, pc)):
            if j == 0 and t > DB - .05:
                d.text((W // 2 - 120, 60 + i * (H + 10) + H // 2), "(7B test had ended)", font=f, fill=(150, 150, 150)); continue
            fn = os.path.join(tmp, f"{i}_{j}.png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", f"scale={W}:{H}", fn], check=True)
            sheet.paste(Image.open(fn), (j * (W + 80), 60 + i * (H + 10)))
        d.text((W + 8, 60 + i * (H + 10) + 4), f"{t:g}s", font=f, fill=(200, 200, 120))
sheet.save(out, quality=88)
