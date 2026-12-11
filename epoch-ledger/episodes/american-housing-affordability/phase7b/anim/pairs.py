"""Paired stills: the same narration moments from Phase 7 (left) and Phase 7B (right), one row per moment."""
import subprocess, sys, tempfile, os
from PIL import Image, ImageDraw, ImageFont
p7, p7b, out, T = sys.argv[1:5]
# moments in seconds from the clip start, chosen on narration words (see data/timing.json)
M = {"T1": [1.5, 6.0, 12.0, 19.6, 22.6, 25.0, 26.5, 30.5, 38.0, 46.0],
     "T7": [1.0, 5.4, 9.0, 12.6, 16.5, 21.0, 24.5, 27.0, 30.0, 32.5],
     "T4": [1.0, 3.5, 6.0, 9.0, 13.0, 15.8, 18.5, 21.5, 23.6, 25.8]}[T]
W, H = 960, 540; f = ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf", 26)
sheet = Image.new("RGB", (2 * W + 80, len(M) * (H + 10) + 60), (18, 18, 18)); d = ImageDraw.Draw(sheet)
d.text((10, 16), "Phase 7", font=f, fill=(230, 230, 230)); d.text((W + 80, 16), "Phase 7B", font=f, fill=(230, 230, 230))
with tempfile.TemporaryDirectory() as tmp:
    for i, t in enumerate(M):
        for j, src in enumerate((p7, p7b)):
            fn = os.path.join(tmp, f"{i}_{j}.png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", f"scale={W}:{H}", fn], check=True)
            sheet.paste(Image.open(fn), (j * (W + 80), 60 + i * (H + 10)))
        d.text((W + 8, 60 + i * (H + 10) + 4), f"{t:g}s", font=f, fill=(200, 200, 120))
sheet.save(out, quality=88)
