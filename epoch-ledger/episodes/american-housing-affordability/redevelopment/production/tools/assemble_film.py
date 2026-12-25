#!/usr/bin/env python3
"""The film, 0 to 966.5 s (28,995 frames, native 2560 x 1440, 30 fps): from the verified 1440p chunks to the captioned
master and the phone copy, in one streaming pass.

    assemble_film.py run [--only PART,...] [--frames N]   the pass (resumable: parts and segments already done are skipped)
    assemble_film.py srt                                  captions only -> OUT/EP006_captions.srt and .vtt
    assemble_film.py plan                                 print where every chunk comes from

Why one pass, in pieces. A captioned master of the whole film at Section A's encoding (CRF 14) would be about 9 GB and
the machine's memory (files in /dev/shm count against it) cannot hold it beside the chunks it is made from. So:
  * chunks (243: Section A's 56, chapters 2 to 6's 187) are restored from the private renders repository just in time,
    two ahead, decoded once and removed (the verified copies stay in the repository);
  * every frame gets its tags (tags.py; chapters 2 to 6's from section_b.TAGS) and its caption (captions.py, 52 px at
    1920) drawn at 2560 x 1440, then feeds two encoders at once:
      the master, x264 slow CRF 16 (transparent at 1440p; Section A's r1 master used 14, which would not fit), with the
      film mix as FLAC, cut into segments of about a minute inside each chapter. Each segment is checked (frames, size,
      samples), joined to the one before by stream copy as a test, backed up and verified in the renders repository, and
      only then removed here. The segments join losslessly into one file: join_master.sh (written beside them);
      the phone copy, 1920 x 1080 (Lanczos), x264 slow, about 3 Mbps, AAC 192k, one file per chapter so each stays under
      90 MB (the delivery limit);
  * nothing is encoded twice and no intermediate master exists.

Chunk sources (verified entries of the recovery manifest):
  Section A: the 16 chunks rendered after the final fixes (finalA/1440p_fin/chunks), chunk 25 (finalA/1440p_r2/
  chunks_fix), the other r2 chunks (finalA/1440p_r2/chunks), and r1's for the rest (finalA/1440p/chunks), as listed in
  SECTION_A_STATUS.md; chapters 2 to 6: finalB/1440p_r2/chunks for the 115 chunks in B_BAND (caption-band lifts),
  finalB/1440p/chunks for the rest.
"""
import hashlib
import json
import math
import os
import queue
import subprocess
import sys
import threading
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
for p in (PROD, os.path.join(PROD, 'b'), os.path.join(PROD, 'opening'), os.path.join(PROD, 'ch1'), os.path.dirname(PROD)):
    if p not in sys.path:
        sys.path.insert(0, p)
import captions                    # noqa: E402
import common                      # noqa: E402
import section_b                   # noqa: E402
import tags                        # noqa: E402

W, H, FPS = 2560, 1440, 30
SPF = 48000 // FPS                 # audio samples per frame (1600)
N = 28995                          # 0 .. 28994 (966.47 s); the film is 966.5 s
A_N, A_CHUNK = 6626, 120
B_FIRST, B_CHUNK = section_b.FIRST, section_b.CHUNK
OUT = os.environ.get('FILM_OUT', '/dev/shm/w/film')
TMP = os.path.join(OUT, '_chunks')
MIX = os.environ.get('FILM_MIX', '/dev/shm/w/sound_b/mix/film_mix.flac')
VAULT = os.path.join(PROD, 'tools', 'vault.py')
MANIFEST = '/dev/shm/w/vault_manifest.json'
VA = 'ep006-housing/redevelopment/finalA'
VB = 'ep006-housing/redevelopment/finalB'
SUFFIX = os.environ.get('FILM_VAULT_SUFFIX', '')      # '_r2': the pass with chained caption pages (Dec 21)
VM = VB + '/master_1440p' + SUFFIX
VR = VB + '/review_1080p' + SUFFIX
A_LOCAL = os.path.join(common.PJ, 'redevelopment', 'section_a', 'work', '2560x1440')
FIN = {27, 28, 35, 36, 37, 38, 39, 40, 41, 42, 50, 51, 52, 53, 54, 55}
FIX = {25}
# Dec 21 Section A pass: the stacks' tabs (OF INCOME, lit from the glass) and the ingredients' wide a step left:
# finalA/1440p_r3/chunks; these take precedence over every earlier Section A folder
A_R3 = {37, 38, 39, 40, 41, 42, 50, 51, 52, 53, 54, 55}
R2_CHANGED = {2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 25, 26, 27, 28, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48,
              50, 51, 52, 53, 54, 55}
# chapters 2 to 6, rendered again with the caption-band lifts (b/lifts.json, commit a723581): finalB/1440p_r2/chunks
B_BAND = {7, 8, 9, 10, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 50, 51, 52, 53, 54, 55, 56, 57, 58, 62, 63, 64, 65, 66, 67, 68, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 147, 148, 149, 150, 151, 152, 153, 154, 155, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179}
# rendered again after that (commit after a6c2336): no in-between camera at the cuts (stage.cut_hold) and the lifts at
# 3:56 to 4:03 (the slips' label and the coupons): finalB/1440p_r3/chunks; these take precedence over B_BAND
B_CUT = {3, 4, 5, 10, 13, 25, 27, 30, 32, 38, 47, 50, 55, 58, 62, 68, 74, 76, 87, 89, 92, 96, 99, 105, 109, 115, 124, 129, 150, 155, 156, 158, 162, 177, 179, 181, 185}
# Dec 21: chunk 25 again, the gap frame at 5:24.20 holding the old shot's items (b/c2.py HOLD_ITEMS_AT): finalB/1440p_r4
B_R4 = {25}
# Dec 21: chunk 25 once more, the camera eased further back as AMONG THE LOWEST IN THIS DATA lands (b/lifts.json, a
# row eased from the shot's 0.93): finalB/1440p_r5; takes precedence over B_R4
B_R5 = {25}
CRF, PRESET = 16, 'slow'
CAP_PX = 52
SEG_FRAMES = int(os.environ.get('FILM_SEG_FRAMES', 1800))   # about a minute
COLOR = ['-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709']
PARTS = [('a', 0, A_N - 1, 'the opening and chapter 1 (0:00 to 3:41)')] + \
        [(m, a, b, t) for (a, b, m), t in zip(section_b.CHAPTERS, ('chapter 2 (3:41 to 6:27)', 'chapter 3 (6:27 to 9:11)',
                                                                   'chapter 4 (9:11 to 10:48)', 'chapter 5 (10:48 to 14:20)',
                                                                   'chapter 6 (14:20 to 16:06)'))]
GiB = 1 << 30

# the film's tags: Section A's (tags.TAGS) then chapters 2 to 6's, with their grades
tags.TAGS = list(tags.TAGS) + [t for t in section_b.TAGS if t not in tags.TAGS]
tags.GRADE.update({k: v for k, v in section_b.GRADE.items() if k not in tags.GRADE})
captions.LAST, captions._P = 1e9, None


def say(*a):
    print(time.strftime('%H:%M:%S'), *a, flush=True)


def headroom():
    try:
        rel = [l.split(':')[2].strip() for l in open('/proc/self/cgroup') if ':memory:' in l][0]
        cg = '/sys/fs/cgroup/memory' + rel
        lim = int(open(cg + '/memory.limit_in_bytes').read())
        st = dict(l.split() for l in open(cg + '/memory.stat'))
        return lim - int(st['total_rss']) - int(st['total_shmem'])
    except (OSError, IndexError, KeyError, ValueError):
        return None


# ---- chunks ---------------------------------------------------------------------------------------------------------------
def chunks():
    """[(first film frame, frames, vault path, local working copy or None)] in film order."""
    out = []
    for c in range((A_N + A_CHUNK - 1) // A_CHUNK):
        a = c * A_CHUNK
        name = 'chunk_%04d.mp4' % a
        if c in A_R3:
            rel = VA + '/1440p_r3/chunks/' + name
        elif c in FIN:
            rel = VA + '/1440p_fin/chunks/' + name
        elif c in FIX:
            rel = VA + '/1440p_r2/chunks_fix/' + name
        elif c in R2_CHANGED:
            rel = VA + '/1440p_r2/chunks/' + name
        else:
            rel = VA + '/1440p/chunks/' + name
        out.append((a, min(A_CHUNK, A_N - a), rel, os.path.join(A_LOCAL, name)))
    for c in range((section_b.N + B_CHUNK - 1) // B_CHUNK):
        a = B_FIRST + c * B_CHUNK
        out.append((a, min(B_CHUNK, section_b.LAST + 1 - a),
                    VB + ('/1440p_r5/chunks/' if c in B_R5 else '/1440p_r4/chunks/' if c in B_R4 else '/1440p_r3/chunks/' if c in B_CUT else '/1440p_r2/chunks/' if c in B_BAND else '/1440p/chunks/')
                    + 'chunk_%04d.mp4' % (c * B_CHUNK), None))
    assert out[-1][0] + out[-1][1] == N and sum(x[1] for x in out) == N
    return out


def manifest():
    return json.load(open(MANIFEST))


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def entry(man, rel):
    files = man.get('files', man)
    e = files.get(rel)
    assert e and e.get('verified', True), 'no verified backup for ' + rel
    return e


class Fetcher:
    """Restores chunks two ahead in a thread; a local working copy is used instead when its SHA-256 matches the backup."""

    def __init__(self, items):
        self.man = manifest()
        self.items = items
        self.q = {}
        self.lock = threading.Lock()
        self.ready = threading.Condition(self.lock)
        os.makedirs(TMP, exist_ok=True)

    def _get(self, it):
        a, n, rel, local = it
        e = entry(self.man, rel)
        if local and os.path.exists(local) and os.path.getsize(local) == e['bytes'] and sha256(local) == e['sha256']:
            return local, False
        dst = os.path.join(TMP, rel.replace('/', '_'))
        if not (os.path.exists(dst) and sha256(dst) == e['sha256']):
            for attempt in range(4):
                r = subprocess.run([sys.executable, VAULT, 'restore', rel, dst], capture_output=True, text=True)
                if r.returncode == 0:
                    break
                time.sleep(10 * (attempt + 1))
            else:
                raise RuntimeError('restore failed: %s\n%s' % (rel, r.stderr[-2000:]))
        return dst, True

    def start(self):
        def run():
            for i, it in enumerate(self.items):
                with self.lock:
                    while len(self.q) >= 2:                      # two waiting; more would fill the memory disk
                        self.ready.wait()
                try:
                    res = self._get(it)
                except Exception as ex:                      # noqa: BLE001
                    res = ex
                with self.lock:
                    self.q[i] = res
                    self.ready.notify_all()
        threading.Thread(target=run, daemon=True).start()

    def take(self, i):
        with self.lock:
            while i not in self.q:
                self.ready.wait()
            res = self.q.pop(i)
            self.ready.notify_all()
        if isinstance(res, Exception):
            raise res
        return res


def frames(items):
    """(film frame, rgb24 array) for every frame of items, in order."""
    fe = Fetcher(items)
    fe.start()
    fb = W * H * 3
    for i, (a, n, rel, local) in enumerate(items):
        path, temp = fe.take(i)
        dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        k = 0
        try:
            while True:
                buf = dec.stdout.read(fb)
                if len(buf) < fb:
                    break
                yield a + k, np.frombuffer(buf, np.uint8).reshape(H, W, 3)
                k += 1
        finally:
            if dec.poll() is None:                           # left early (the part ends inside this chunk)
                dec.kill()
            dec.wait()
        assert k == n, (rel, k, n)
        if temp:
            os.remove(path)                                  # a restored copy; the verified one stays in the repository


# ---- encoders -------------------------------------------------------------------------------------------------------------
def audio_args(f0, f1):
    return ['-i', MIX, '-af', 'atrim=start_sample=%d:end_sample=%d,asetpts=PTS-STARTPTS' % (f0 * SPF, f1 * SPF)]


RAW = ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-']


def master_encoder(path, f0, f1, title):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', *RAW, *audio_args(f0, f1), '-map', '0:v:0', '-map', '1:a:0',
                             '-c:v', 'libx264', '-preset', PRESET, '-crf', str(CRF), '-pix_fmt', 'yuv420p', *COLOR,
                             '-c:a', 'flac', '-ar', '48000', '-metadata', 'title=' + title, path], stdin=subprocess.PIPE)


def review_kbps(nf):
    return int(min(3000, (88e6 * 8 / (nf / FPS) - 192e3) / 1000 * 0.95))


def review_encoder(path, f0, f1, title):
    kb = review_kbps(f1 - f0)
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', *RAW, *audio_args(f0, f1), '-map', '0:v:0', '-map', '1:a:0',
                             '-vf', 'scale=1920:1080:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-tune', 'film',
                             '-b:v', '%dk' % kb, '-maxrate', '%dk' % int(kb * 2.0), '-bufsize', '%dk' % int(kb * 4),
                             '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.1', '-g', '60', *COLOR,
                             '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-metadata', 'title=' + title,
                             path], stdin=subprocess.PIPE)


def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-show_entries',
                        'stream=codec_type,codec_name,width,height,r_frame_rate,nb_read_packets,sample_rate,channels,duration_ts:format=duration,size',
                        '-of', 'json', p], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def check_video(p, nf, w, h):
    d = probe(p)
    v = [s for s in d['streams'] if s['codec_type'] == 'video'][0]
    a = [s for s in d['streams'] if s['codec_type'] == 'audio'][0]
    got = (int(v['nb_read_packets']), v['width'], v['height'], v['r_frame_rate'])
    assert got == (nf, w, h, '30/1'), (p, got)
    adur = float(d['format']['duration'])
    assert abs(adur - nf / FPS) < 0.05, (p, adur, nf / FPS)
    return {'frames': nf, 'width': w, 'height': h, 'fps': 30, 'audio': a['codec_name'], 'duration_s': round(adur, 3),
            'bytes': int(d['format']['size'])}


# ---- segments: back up, test the join, remove ------------------------------------------------------------------------------
def segments_of(part):
    name, a, b, _ = part
    nf = b - a + 1
    k = max(1, round(nf / SEG_FRAMES))
    cuts = [a + round(i * nf / k) for i in range(k + 1)]
    return [(name, j, cuts[j], cuts[j + 1]) for j in range(k)]


def seg_name(s):
    return 'EP006_master_1440p_%s_%02d_f%05d-%05d.mkv' % (s[0], s[1], s[2], s[3] - 1)


class Prog:
    def __init__(self):
        self.path = os.path.join(OUT, 'progress.json')
        self.d = json.load(open(self.path)) if os.path.exists(self.path) else {'segments': {}, 'parts': {}}

    def save(self):
        json.dump(self.d, open(self.path + '.tmp', 'w'), indent=1)
        os.replace(self.path + '.tmp', self.path)


def vault_put(local, rel, msg, meta):
    for attempt in range(4):
        r = subprocess.run([sys.executable, VAULT, 'put', local, rel, '-m', msg, '--meta', json.dumps(meta)], capture_output=True, text=True)
        if r.returncode == 0 and subprocess.run([sys.executable, VAULT, 'has', rel]).returncode == 0:
            return
        say('vault put failed (attempt %d): %s' % (attempt + 1, (r.stdout + r.stderr)[-600:]))
        time.sleep(20 * (attempt + 1))
    raise RuntimeError('backup failed: ' + rel)


class Shelf:
    """Finished segments: checked, joined to the previous one as a test, backed up, then removed (one thread, in order)."""

    def __init__(self, prog, dry=False):
        self.prog = prog
        self.dry = dry                                       # a test: check and join-test only; nothing backed up or removed
        self.q = queue.Queue()
        self.prev = None
        self.err = None
        self.t = threading.Thread(target=self.run, daemon=True)
        self.t.start()

    def run(self):
        while True:
            item = self.q.get()
            if item is None:
                break
            try:
                self.one(*item)
            except Exception as ex:                          # noqa: BLE001
                self.err = ex
                say('SEGMENT FAILED', ex)
                break

    def one(self, s, path, nf):
        info = check_video(path, nf, W, H)
        info['sha256'] = sha256(path)
        if self.prev and os.path.exists(self.prev):
            lst = path + '.pair.txt'
            open(lst, 'w').write("file '%s'\nfile '%s'\n" % (self.prev, path))
            r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-map', '0:v', '-c', 'copy', '-f', 'null', '-'],
                               capture_output=True, text=True)
            os.remove(lst)
            assert r.returncode == 0 and not r.stderr.strip(), ('join test', self.prev, path, r.stderr[-500:])
            info['join_test_with_previous'] = 'ok'
        if self.dry:
            self.prev = path
            say('test segment %s: %s' % (os.path.basename(path), info))
            return
        rel = VM + '/' + os.path.basename(path)
        vault_put(path, rel, 'EP006 film master 1440p: %s' % os.path.basename(path),
                  {'frames': [s[2], s[3] - 1], 'crf': CRF, 'note': 'captioned master segment; join with join_master.sh'})
        info['vault'] = rel
        self.prog.d['segments'][os.path.basename(path)] = info
        self.prog.save()
        if self.prev and os.path.exists(self.prev):
            os.remove(self.prev)                             # verified in the repository (put checks blob SHA-1 and size)
        self.prev = path
        say('segment %s: %d frames, %.0f MB, backed up and verified' % (os.path.basename(path), info['frames'], info['bytes'] / 1e6))

    def finish(self):
        self.q.put(None)
        self.t.join()
        if self.err:
            raise self.err
        if not self.dry and self.prev and os.path.exists(self.prev) and os.path.basename(self.prev) in self.prog.d['segments']:
            os.remove(self.prev)


# ---- the pass -------------------------------------------------------------------------------------------------------------
def draw(a, f):
    t = f / FPS
    return np.ascontiguousarray(captions.draw(tags.draw(a, t), t, CAP_PX))


def _draw_job(f, buf):
    return draw(np.frombuffer(buf, np.uint8).reshape(H, W, 3), f).tobytes()


def drawn(gen, workers=int(os.environ.get('FILM_DRAW_WORKERS', 3)), depth=8):
    """(f, captioned frame bytes) in order: tags and captions drawn by a pool of processes, at most `depth` frames in
    flight (the pool's own feeder would read the whole film ahead)."""
    import collections
    import multiprocessing as mp
    pool = mp.get_context('fork').Pool(workers)
    dq = collections.deque()
    try:
        for f, arr in gen:
            dq.append((f, pool.apply_async(_draw_job, (f, arr.tobytes()))))
            if len(dq) >= depth:
                g, r = dq.popleft()
                yield g, r.get()
        while dq:
            g, r = dq.popleft()
            yield g, r.get()
    finally:
        pool.terminate()


def adopt(s, prog, limit):
    """A segment finished and backed up by a pass that was stopped before it was written down: taken over, not encoded again."""
    p = os.path.join(OUT, seg_name(s))
    if limit or seg_name(s) in prog.d['segments'] or not os.path.exists(p):
        return
    e = manifest()
    e = e.get('files', e).get(VM + '/' + seg_name(s), {})
    info = check_video(p, s[3] - s[2], W, H)
    info['sha256'] = sha256(p)
    if not e.get('verified') or e.get('sha256') != info['sha256'] or e.get('bytes') != info['bytes']:
        return
    info['vault'] = VM + '/' + seg_name(s)
    prog.d['segments'][seg_name(s)] = info
    prog.save()
    say('segment %s: taken over from the earlier pass (backed up, checksum equal)' % seg_name(s))


def kill_children():
    import multiprocessing as mp
    for c in mp.active_children():
        c.kill()


def run(only=None, limit=None):
    os.makedirs(OUT, exist_ok=True)
    prog = Prog()
    shelf = Shelf(prog, dry=bool(limit))
    allc = chunks()
    t_all = time.time()
    for part in PARTS:
        name, a, b, label = part
        if only and name not in only:
            continue
        b1 = b + 1 if not limit else min(b + 1, a + limit)
        segs = [s for s in segments_of(part) if s[2] < b1]
        rev = os.path.join(OUT, 'EP006_review_1080p_%s.mp4' % name)
        for s in segs:
            adopt(s, prog, limit)
        todo_segs = [s for s in segs if seg_name(s) not in prog.d['segments']]
        rev_done = name in prog.d['parts'] and os.path.exists(rev) and not limit or os.environ.get('FILM_REVIEW') == '0'      # '0': no phone copies, and only the segments that are missing are read
        if rev_done and not todo_segs:
            say('part %s: done' % name)
            continue
        room = headroom()
        say('part %s: frames %d to %d, %d segments to encode, review %s, headroom %s' % (
            name, a, b1 - 1, len(todo_segs), 'done' if rev_done else 'to encode', 'unknown' if room is None else '%.2f GiB' % (room / GiB)))
        items = [c for c in allc if c[0] + c[1] > a and c[0] < b1]
        if rev_done:
            items = [c for c in items if any(c[0] + c[1] > s[2] and c[0] < s[3] for s in todo_segs)]
        renc = None if rev_done else review_encoder(rev + '.part.mp4', a, b1, 'The Epoch Ledger, Episode 006: Why buying a house in America got so hard, %s, phone review copy' % label)
        menc, cur = None, None
        t0, n = time.time(), 0

        def wanted():
            for f, arr in frames(items):
                if f < a:
                    continue
                if f >= b1:
                    return
                if rev_done and not any(s[2] <= f < s[3] for s in todo_segs):
                    continue
                yield f, arr
        for f, img in drawn(wanted()):
            s = next(x for x in segs if x[2] <= f < x[3])
            if s is not cur:
                if menc:
                    menc.stdin.close()
                    assert menc.wait() == 0
                    os.replace(cur_part, cur_path)
                    shelf.q.put((cur, cur_path, min(cur[3], b1) - cur[2]))
                cur, menc = s, None
                if s in todo_segs:
                    cur_path = os.path.join(OUT, seg_name(s))
                    cur_part = cur_path + '.part.mkv'
                    menc = master_encoder(cur_part, s[2], min(s[3], b1), 'The Epoch Ledger, Episode 006, captioned master, native 2560x1440 30 fps, frames %d to %d' % (s[2], s[3] - 1))
            if not menc and not renc:
                continue
            if menc:
                menc.stdin.write(img)
            if renc:
                renc.stdin.write(img)
            n += 1
            if n % 60 == 0:
                room = headroom()
                if room is not None and room < 0.7 * GiB:          # most often a segment's backup, which needs room twice its size
                    say('  part %s: %.2f GiB left at frame %d, waiting for room' % (name, room / GiB, f))
                    end = time.time() + 1500
                    while room < 1.2 * GiB and time.time() < end:
                        time.sleep(5)
                        room = headroom()
                if room is not None and room < 0.6 * GiB:
                    for e in (menc, renc):
                        if e:
                            e.kill()
                    say('memory headroom fell to %.2f GiB at frame %d: stopped; run again to resume' % (room / GiB, f))
                    kill_children()
                    os._exit(3)                                # the drawing pool can hang in terminate() while its feeder is blocked
            if n % 900 == 0:
                say('  part %s: frame %d, %.2f fps' % (name, f, n / (time.time() - t0)))
            if shelf.err:
                raise shelf.err
        if menc:
            menc.stdin.close()
            assert menc.wait() == 0
            os.replace(cur_part, cur_path)
            shelf.q.put((cur, cur_path, min(cur[3], b1) - cur[2]))
        if renc:
            renc.stdin.close()
            assert renc.wait() == 0
            os.replace(rev + '.part.mp4', rev)
            info = check_video(rev, b1 - a, 1920, 1080)
            info['sha256'] = sha256(rev)
            assert info['bytes'] < 90e6, info
            if not limit:
                vault_put(rev, VR + '/' + os.path.basename(rev), 'EP006 phone review copy, %s' % label, {'frames': [a, b1 - 1]})
                info['vault'] = VR + '/' + os.path.basename(rev)
            prog.d['parts'][name] = info
            prog.save()
            say('review %s: %.1f MB, %d frames, %.0f s' % (name, info['bytes'] / 1e6, info['frames'], time.time() - t0))
    shelf.finish()
    say('pass finished in %.0f s' % (time.time() - t_all))
    if not limit and all(seg_name(s) in prog.d['segments'] for p in PARTS for s in segments_of(p)):      # only once every part is in
        write_join()


def write_join():
    prog = Prog()
    segs = [seg_name(s) for p in PARTS for s in segments_of(p)]
    missing = [s for s in segs if s not in prog.d['segments']]
    assert not missing, missing
    total = sum(prog.d['segments'][s]['frames'] for s in segs)
    assert total == N, total
    lines = ['#!/bin/bash', '# Joins the captioned 1440p master of EP006 from its %d segments (stream copy, nothing re-encoded).' % len(segs),
             '# Restore the segments first, then run this in their folder:'] + \
            ['#   python3 tools/vault.py restore %s %s' % (prog.d['segments'][s].get('vault', VM + '/' + s), s) for s in segs] + [
             'set -e', 'cat > segments.txt <<EOF'] + ["file '%s'" % s for s in segs] + [
             'EOF', 'ffmpeg -v error -f concat -safe 0 -i segments.txt -map 0 -c copy EP006_film_1440p_master.mkv',
             'ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets,width,height -of csv=p=0 EP006_film_1440p_master.mkv',
             'echo "expected: 2560,1440,%d"' % N]
    p = os.path.join(OUT, 'join_master.sh')
    open(p, 'w').write('\n'.join(lines) + '\n')
    json.dump({'segments': [dict(prog.d['segments'][s], name=s) for s in segs], 'frames': total, 'crf': CRF, 'preset': PRESET,
               'audio': 'FLAC 48 kHz, the film mix (sound_b/mix/film_mix.flac)'}, open(os.path.join(OUT, 'MASTER_SEGMENTS.json'), 'w'), indent=1)
    say('join_master.sh and MASTER_SEGMENTS.json written: %d segments, %d frames' % (len(segs), total))


def srt():
    os.makedirs(OUT, exist_ok=True)
    P = captions.pages()

    def ts(x, sep):
        ms = int(round(x * 1000))
        return '%02d:%02d:%02d%s%03d' % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, sep, ms % 1000)
    s, v = [], ['WEBVTT', '']
    for i, p in enumerate(P, 1):
        txt = ' '.join(w[2] for w in p['w'])
        a, b = p['s'], min([p['s'] + p['d'], N / FPS] + ([P[i]['s']] if i < len(P) else []))   # a cue ends before the next begins
        s += [str(i), '%s --> %s' % (ts(a, ','), ts(b, ',')), txt, '']
        v += ['%s --> %s' % (ts(a, '.'), ts(b, '.')), txt, '']
    open(os.path.join(OUT, 'EP006_captions.srt'), 'w').write('\n'.join(s))
    open(os.path.join(OUT, 'EP006_captions.vtt'), 'w').write('\n'.join(v))
    print('%d caption pages, %d words' % (len(P), sum(len(p['w']) for p in P)))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'run':
        only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
        lim = int(sys.argv[sys.argv.index('--frames') + 1]) if '--frames' in sys.argv else None
        run(only, lim)
    elif cmd == 'srt':
        srt()
    elif cmd == 'plan':
        for c in chunks():
            print(c[0], c[1], c[2], 'local' if c[3] and os.path.exists(c[3]) else '')
    elif cmd == 'join':
        write_join()
