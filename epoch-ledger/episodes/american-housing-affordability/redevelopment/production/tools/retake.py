"""retake.py PART SEGMENT WHY [TAKE] [--later]: after a part is finished, encode one of its master segments again (only its own pieces are read), then make the
part's phone copy again from the finished master segments, restored from their backups and checked. New backups go to master_1440p_TAKE and
review_1080p_TAKE (d unless given; a part retaken again needs the next letter); the earlier ones stay. Resumes.
--later leaves the phone copy to the next retake of the same part; with FILM_REVIEW=0 (a pass without phone copies) there is none.
Used on Dec 23 for:
    a 0    the source tag of 9.10 s on one line, clear of the middle household's sign
    c2 2   the "newer series" label at 6:18 whole in the frame and clear of the caption
    c6 0   (Dec 24) the 28% board at 15:17 was missing for one frame between going dark and folding away
    a 0 e  (Dec 24) 5.4 YEARS at 0:22 clear of the arm of the clock sign
    c2 0 e (Dec 24) the words of the October 1979 card at 4:14 below its red rule
    c2 2 e (Dec 24) the 14% bar at 6:22 whole in the frame
    c6 1 e (Dec 24) nobody cut in half at the right edge, 15:25 to 15:30
    c3 0 b (Dec 25, finalD) the 20.5% board leaves before "In 2021" is spoken, 6:43
    c5 2 b (Dec 25, finalD) one wording of the source line for the 32 owners, 12:57 to 13:11"""
import json
import os
import subprocess
import sys
import time

LATER = '--later' in sys.argv or os.environ.get('FILM_REVIEW') == '0'
sys.argv = [v for v in sys.argv if v != '--later']
TAKE = sys.argv[4] if len(sys.argv) > 4 else 'd'
os.environ['FILM_TAKE'] = '_' + TAKE
os.environ.setdefault('FILM_DRAW_WORKERS', '4')
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
sys.path.insert(0, P + 'tools')
import assemble_final as A                                   # noqa: E402
F = A.F
NAME, K, WHY = sys.argv[1], int(sys.argv[2]), sys.argv[3]
PR = F.OUT + '/progress.json'
part = next(p for p in F.PARTS if p[0] == NAME)
a, b = part[1], part[2] + 1
segs = F.segments_of(part)
seg = segs[K]
SEG, rev, KEY = F.seg_name(seg), F.OUT + '/EP006_review_1080p_%s.mp4' % NAME, NAME + (' second take' if TAKE == 'd' else ' take %s, segment %d' % (TAKE, K))


def save(d):
    json.dump(d, open(PR + '.tmp', 'w'), indent=1)
    os.replace(PR + '.tmp', PR)


d = json.load(open(PR))
sup = d.setdefault('superseded', {})
if KEY not in sup:
    sup[KEY] = {'why': WHY, 'segments': {SEG: d['segments'].pop(SEG)}, 'parts': {NAME: d.get('parts', {}).get(NAME)}}
    save(d)
if SEG not in d['segments']:
    F.chunks = lambda: [c for c in A.ALL if c[0] + c[1] > seg[2] and c[0] < seg[3]]
    assert os.environ.get('FILM_REVIEW') == '0' or (os.path.exists(rev) and NAME in d['parts'])        # so the phone copy is not begun here
    F.run([NAME])
d = json.load(open(PR))
assert d['segments'][SEG]['vault'].endswith('master_1440p_%s/%s' % (TAKE, SEG))
if not LATER and not d['parts'][NAME]['vault'].startswith(F.VR):
    out, n, fb = rev + '.part.mp4', 0, F.W * F.H * 3
    enc = F.review_encoder(out, a, b, 'The Epoch Ledger, Episode 006: Why buying a house in America got so hard, %s, phone review copy' % part[3])
    for s in segs:
        r = d['segments'][F.seg_name(s)]
        tmp = os.path.join(os.environ.get('TMPDIR', '/dev/shm/w/tmp'), F.seg_name(s))
        subprocess.run([sys.executable, P + 'tools/vault.py', 'restore', r['vault'], tmp], check=True, capture_output=True)
        assert F.sha256(tmp) == r['sha256']
        dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', tmp, '-vf', A.TRUE, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        k = 0
        while True:
            buf = dec.stdout.read(fb)
            if len(buf) < fb:
                break
            enc.stdin.write(buf)
            k += 1
        assert dec.wait() == 0 and k == s[3] - s[2], (k, s)
        n += k
        os.remove(tmp)                                       # the restored copy; the verified one stays in the repository
        F.say('phone copy: frame', a + n)
    enc.stdin.close()
    assert enc.wait() == 0 and n == b - a
    info = F.check_video(out, b - a, 1920, 1080)
    info['sha256'] = F.sha256(out)
    assert info['bytes'] < 90e6
    old = F.OUT + '/superseded/' + time.strftime('%m%d_%H%M_') + os.path.basename(rev)
    os.makedirs(os.path.dirname(old), exist_ok=True)
    assert not os.path.exists(old)
    os.replace(rev, old)
    os.replace(out, rev)
    info['vault'] = F.VR + '/' + os.path.basename(rev)
    F.vault_put(rev, info['vault'], 'EP006 phone review copy, %s' % part[3], {'frames': [a, b - 1]})
    d['parts'][NAME] = info
    save(d)
F.say('RETAKE DONE', NAME, K)
