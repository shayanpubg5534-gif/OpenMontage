#!/usr/bin/env python3
"""Join the rendered passes of a pilot, lay the sound under them, and write the one viewing copy.

    assemble.py opening|sheet [Mbit/s]

The passes are rendered at high quality into memory-backed storage (/dev/shm), because the disk is nearly full.
This script reads them in film order, checks every pass has the frames it should, and encodes the single file that
is kept on disk and backed up: H.264 in two passes at a fixed size, AAC sound, the locked narration untouched in
the mix. Nothing is deleted; the passes stay where they are until the machine is reclaimed.

The sheet is different: its path-traced chunks cost hours, so the renderer encodes each one at the viewing bit rate
and keeps it on disk. Those chunks are joined as they are, without a second encode, and every decoded picture of the
joined file is compared with the chunk it came from.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common                      # noqa: E402

JOBS = {
    'opening': {
        'dir': '/dev/shm/pl_open',
        # (file, frames in the file, first and last of its frames to use), in film order. Frames 743 to 748 were rendered
        # again after the shutter was kept from straddling the cut at frame 743, so the long pass is used up to 742.
        'passes': [('table_lamp.mp4', 133, 0, 132), ('street2_0133_0440.mp4', 308, 0, 307), ('street2_0441_0748.mp4', 308, 0, 301), ('street2_0743_0748.mp4', 6, 0, 5),
                   ('street2_0749_1055.mp4', 307, 0, 306), ('table_heritage.mp4', 102, 0, 101), ('street2_1158_1484.mp4', 327, 0, 326),
                   ('street2_1485_1811.mp4', 327, 0, 326), ('table_title.mp4', 88, 0, 87)],
        'frames': 1900, 'sound': '/dev/shm/pl_snd/opening/mix.wav', 'out': 'EP006_pilot_A_opening_60s.mp4', 'mbit': 13.5,
        'title': 'Pilot A: the opening (0:00 to 1:03)'},
    'sheet': {
        # the renderer keeps each finished two-second chunk on disk, already encoded at the viewing bit rate
        'dir': os.path.join(common.OUT, 'work', 'sheet_chunks'),
        'join': [('sheet_%02d.mp4' % c, 60) for c in range(10)],
        'frames': 600, 'sound': '/dev/shm/pl_snd/sheet/mix.wav', 'out': 'EP006_pilot_B_sheet_of_one_hundred.mp4', 'mbit': 13.5,
        'title': 'Pilot B: the sheet of one hundred (4:34 to 4:54)'},
}


def count(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries', 'stream=nb_read_packets,width,height,r_frame_rate',
                        '-of', 'json', path], capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)['streams'][0]
    return int(s['nb_read_packets']), s['width'], s['height'], s['r_frame_rate']


def hashes(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:v:0', '-f', 'framemd5', '-'], capture_output=True, text=True, check=True)
    return [ln.split(',')[-1].strip() for ln in r.stdout.splitlines() if ln and not ln.startswith('#')]


def join(job):
    lines, want_hashes = [], []
    for name, want in job['join']:
        p = os.path.join(job['dir'], name)
        n, w, h, fps = count(p)
        assert (n, w, h, fps) == (want, common.W, common.H, '%d/1' % common.FPS), (name, n, w, h, fps, want)
        lines.append("file '%s'\n" % p)
        want_hashes += hashes(p)
    assert len(want_hashes) == job['frames'], len(want_hashes)
    os.makedirs('/dev/shm/pl_sheet', exist_ok=True)
    lst = '/dev/shm/pl_sheet/chunks.txt'
    with open(lst, 'w') as f:
        f.writelines(lines)
    out = os.path.join(common.OUT, job['out'])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-i', job['sound'], '-map', '0:v:0', '-map', '1:a:0',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart',
                    '-metadata', 'title=' + job['title'], out + '.part.mp4'], check=True)
    os.replace(out + '.part.mp4', out)
    n, w, h, fps = count(out)
    print('%s  %d frames  %dx%d  %s fps  %.1f MB' % (out, n, w, h, fps, os.path.getsize(out) / 1e6))
    assert n == job['frames']
    got = hashes(out)
    assert got == want_hashes, 'the joined file does not decode to the same pictures as its chunks'
    print('all %d decoded pictures match their chunks' % len(got))


def main():
    job = JOBS[sys.argv[1]]
    if 'join' in job:
        return join(job)
    mbit = float(sys.argv[2]) if len(sys.argv) > 2 else job['mbit']
    total, src, parts = 0, [], []
    for i, (name, want, a, b) in enumerate(job['passes']):
        p = os.path.join(job['dir'], name)
        n, w, h, fps = count(p)
        assert (n, w, h, fps) == (want, common.W, common.H, '%d/1' % common.FPS), (name, n, w, h, fps, want)
        total += b - a + 1
        src += ['-i', p]
        parts.append('[%d:v]trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS[v%d]' % (i, a, b + 1, i))
    assert total == job['frames'], total
    k = len(job['passes'])
    graph = ';'.join(parts) + ';' + ''.join('[v%d]' % i for i in range(k)) + 'concat=n=%d:v=1:a=0,fps=%d[v]' % (k, common.FPS)
    os.makedirs(common.OUT, exist_ok=True)
    out = os.path.join(common.OUT, job['out'])
    log = os.path.join(job['dir'], 'x264_2pass')
    v = ['-c:v', 'libx264', '-preset', 'slow', '-b:v', '%dk' % round(mbit * 1000), '-pix_fmt', 'yuv420p', '-profile:v', 'high',
         '-g', '60', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-passlogfile', log]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-filter_complex', graph, '-map', '[v]', *v, '-pass', '1', '-an', '-f', 'null', '/dev/null'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *src, '-i', job['sound'], '-filter_complex', graph, '-map', '[v]', '-map', '%d:a:0' % k, *v, '-pass', '2',
                    '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', '-metadata', 'title=' + job['title'], out + '.part.mp4'], check=True)
    os.replace(out + '.part.mp4', out)
    n, w, h, fps = count(out)
    print('%s  %d frames  %dx%d  %s fps  %.1f MB' % (out, n, w, h, fps, os.path.getsize(out) / 1e6))
    assert n == job['frames']


if __name__ == '__main__':
    main()
