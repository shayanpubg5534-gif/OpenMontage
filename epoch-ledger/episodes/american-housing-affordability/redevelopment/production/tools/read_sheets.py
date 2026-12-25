"""read_sheets.py VIDEO OUT_PREFIX [STEP] [START] [END]: the whole film as sheets large enough to read every sign, 4 x 4 frames of 640 px to a sheet.

Read them before the native render, on the low-resolution film with its captions and tags, one frame every two seconds; then once more on the finished
file. Look for: a rule, cord or arm through letters; something standing over letters; a bar or number that leaves the frame while it is compared;
a person or sign cut in half where the camera rests. Episode 006 found four such faults only after its master was finished."""
import subprocess
import sys
from PIL import Image, ImageDraw

W, H, C, R = 640, 360, 4, 4


def main():
    v, pre = sys.argv[1:3]
    step, a = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0, float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    b = float(sys.argv[5]) if len(sys.argv) > 5 else float(subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout)
    times = []
    while a < b:
        times.append(a)
        a += step
    for k in range(0, len(times), C * R):
        sheet = Image.new('RGB', (W * C, H * R))
        for i, t in enumerate(times[k:k + C * R]):
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % t, '-i', v, '-frames:v', '1', '-vf', 'scale=%d:%d:flags=lanczos' % (W, H),
                                  '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            if len(raw) < W * H * 3:
                continue
            im = Image.frombytes('RGB', (W, H), raw)
            ImageDraw.Draw(im).text((4, H - 14), '%d:%04.1f' % (t // 60, t % 60), fill=(255, 255, 0))
            sheet.paste(im, (i % C * W, i // C * H))
        name = '%s_%02d.jpg' % (pre, k // (C * R))
        sheet.save(name, quality=80)
        print(name, flush=True)


if __name__ == '__main__':
    main()
