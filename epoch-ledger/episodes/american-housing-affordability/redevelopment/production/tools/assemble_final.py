#!/usr/bin/env python3
"""The final film, 0 to 987.7 s (29,631 frames, native 2560 x 1440, 30 fps): the approved Dec 23 version.

    assemble_final.py run [--only PART,...] [--frames N]   the pass; waits for pieces that are still being rendered
    assemble_final.py srt | plan | join                     captions only | where every piece comes from | the join script

The same pass as tools/assemble_film.py (one decode, two encodes, segments checked, join-tested, backed up), with:
  0:00 to 3:41   Section A's verified chunks, six of them rendered again with the enhanced couple (finalC/1440p/section_a)
  3:41 to 6:27   Chapter 2's verified chunks, fifteen rendered again for the corrected cuts (finalC/1440p/chapter_2)
  6:27 to 16:28  the street pieces (street/render.py, finalC/1440p/street); their captions and tags are already drawn
  captions, tags the readable setting everywhere: the approved size, brighter upcoming words, a darker plate
  sound          the final mix (street/sound/final.py), FLAC in the master
  color          assemble_film.py's encoders took RGB without naming a matrix: ffmpeg then converts with BT.601 while the
                 file says BT.709, and the earlier masters were a little off (a mean of 2 levels, reds most). The pieces
                 themselves are right. Here every conversion names BT.709, so the film has the colors that were drawn.
A piece still missing from the recovery manifest is waited for, so the pass can run while the last scenes render. A local
street piece is removed only after the master segment made from it is backed up and verified, and only when its own backup
is verified (the user's storage rule of Dec 20); a NAME.vaulted note stays in its place.
"""
import json
import os
import subprocess
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), 'street')]
import assemble_film as F                                    # noqa: E402
import render as R                                           # noqa: E402

OLD = F.chunks()                                             # the verified chunks of the Dec 22 master
VC = 'ep006-housing/redevelopment/finalC'
F.N = 29631
TAKE = os.environ.get('FILM_TAKE', '')                       # '_b': a part assembled again (backups are never overwritten)
VD = 'ep006-housing/redevelopment/finalD'                      # December 25: the approved refinement; everything before it stays in finalC
F.VM, F.VR = VD + '/master_1440p' + TAKE, VD + '/review_1080p' + TAKE
EDGE = {'c5': (19446, 25788), 'c6': (25789, 29630)}             # chapter 6 now opens on its first new scene
F.PARTS = [(n, *EDGE.get(n, (a, b)), t.replace('16:06', '16:28')) for n, a, b, t in F.PARTS]
F.captions.READABLE = F.tags.READABLE = True
A_NEW, B_NEW = {13, 14, 15, 48, 49, 50}, {3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 27, 30, 32, 38}
STREET0, PIECE = 11618, 210
WORK = os.path.join(F.common.PJ, 'redevelopment')
L_A, L_B = os.path.join(WORK, 'section_a', 'work', '2560x1440'), os.path.join(WORK, 'section_b', 'work', '2560x1440')
A_AGAIN = {13, 14}                      # drawn once more on Dec 23: his nape no longer shows under his jaw as he looks up
L_A2 = os.environ.get('SECTION_A_B', '/dev/shm/w/fin/section_a_b/work/2560x1440')
A_THIRD = {14, 15}                      # and the close shot again: his hair one shade up, against the black of the eave
L_A3 = os.environ.get('SECTION_A_C', '/dev/shm/w/fin/section_a_c/work/2560x1440')
L_S = os.environ.get('STREET_DIR', '/dev/shm/w/fin/street')
STREET_AGAIN = {'pay_04_08.mp4', 'pay_05_08.mp4'}          # Dec 23: the income sign clear of the house and door; "17 and a half" on one page
L_S2 = os.environ.get('STREET_DIR_B', '/dev/shm/w/fin/street_b')
# Dec 23, last redraw (tools/redrawn.json): no holes where tree limbs fork, and Chapter 1 and 2 labels that fit and read
REDRAWN = json.load(open(os.path.join(HERE, 'redrawn.json')))
L_LAST = {'section_a': ('/1440p/section_a_d/', os.environ.get('SECTION_A_D', '/dev/shm/w/fin/section_a_d/work/2560x1440')),
          'section_a_e': ('/1440p/section_a_e/', os.environ.get('SECTION_A_E', '/dev/shm/w/fin/section_a_e/work/2560x1440')),
          'section_a_f': ('/1440p/section_a_f/', os.environ.get('SECTION_A_F', '/dev/shm/w/fin/section_a_f/work/2560x1440')),   # Dec 24: 5.4 YEARS clear of the clock's arm
          'chapter_2': ('/1440p/chapter_2_b/', os.environ.get('CHAPTER_2_B', '/dev/shm/w/fin/chapter_2_b/work/2560x1440')),
          'chapter_2_c': ('/1440p/chapter_2_c/', os.environ.get('CHAPTER_2_C', '/dev/shm/w/fin/chapter_2_c/work/2560x1440')),
          'chapter_2_d': ('/1440p/chapter_2_d/', os.environ.get('CHAPTER_2_D', '/dev/shm/w/fin/chapter_2_d/work/2560x1440')),   # Dec 24: the October 1979 card, its words below the red rule; the 14% bar whole
          'street': ('/1440p/street_c/', os.environ.get('STREET_DIR_C', '/dev/shm/w/fin/street_c')),
          'street_d': ('/1440p/street_d/', os.environ.get('STREET_DIR_D', '/dev/shm/w/fin/street_d')),   # Dec 24: the 28% board was missing for one frame at 15:17
          'street_e': ('/1440p/street_e/', os.environ.get('STREET_DIR_E', '/dev/shm/w/fin/street_e'))}   # Dec 24: nobody cut in half at the right edge, 15:25 to 15:30
# December 25: the people of Chapters 1 to 6 on the couple's skeleton, figures that leave with their year, joined caption pages
DEC25 = REDRAWN['dec25']
L_D = os.environ.get('DEC25_DIR', '/dev/shm/w/fin_d')
D25 = {'a': ('/1440p/section_a/', os.path.join(L_D, 'section_a/work/2560x1440')), 'b': ('/1440p/chapter_2/', os.path.join(L_D, 'section_b/work/2560x1440')), 's': ('/1440p/street/', os.path.join(L_D, 'street'))}
# and second takes of the same day, found while the first were inspected: signs that vanished in one frame now lift away
DEC25_B = REDRAWN['dec25_b']
L_D2 = os.environ.get('DEC25_DIR_B', '/dev/shm/w/fin_d2')
D25B = {'a': ('/1440p/section_a_b/', os.path.join(L_D2, 'section_a/work/2560x1440')), 'b': ('/1440p/chapter_2_b/', os.path.join(L_D2, 'section_b/work/2560x1440')), 's': ('/1440p/street_b/', os.path.join(L_D2, 'street'))}
# a third take: the leaves at 12:43 dissolve
DEC25_C = REDRAWN['dec25_c']
DEC25_D = REDRAWN['dec25_d']
D25D = {'s': ('/1440p/street_d/', os.path.join(os.environ.get('DEC25_DIR_D', '/dev/shm/w/fin_d4'), 'street'))}
# the narration correction of 12:56 (Revision 5.3): two pieces whose captions and sign follow the new line
DEC25_E = REDRAWN['dec25_e']
VE = VD.replace('/finalD', '/finalE')
D25E = {'s': ('/1440p/street/', os.path.join(os.environ.get('DEC25_DIR_E', '/dev/shm/w/filmE/new'), 'street'))}
D25C = {'s': ('/1440p/street_c/', os.path.join(os.environ.get('DEC25_DIR_C', '/dev/shm/w/fin_d3'), 'street'))}
SIGN = [(968.15, 970.25, 'This is The Epoch Ledger.'), (970.79, 973.95, 'Understanding the past. Decoding the present.')]


def chunks():
    out = []
    for a, n, rel, loc in OLD:
        if a >= STREET0:
            break
        name = os.path.basename(rel)
        if a < F.A_N and a // F.A_CHUNK in A_NEW:
            rel, loc = VC + '/1440p/section_a/' + name, os.path.join(L_A, name)
            if a // F.A_CHUNK in A_AGAIN:
                rel, loc = VC + '/1440p/section_a_b/' + name, os.path.join(L_A2, name)
            if a // F.A_CHUNK in A_THIRD:
                rel, loc = VC + '/1440p/section_a_c/' + name, os.path.join(L_A3, name)
        elif a >= F.B_FIRST and (a - F.B_FIRST) // F.B_CHUNK in B_NEW:
            rel, loc = VC + '/1440p/chapter_2/' + name, os.path.join(L_B, name)
        ca, cb = a // F.A_CHUNK if a < F.A_N else -1, (a - F.B_FIRST) // F.B_CHUNK if a >= F.B_FIRST else -1
        for part, c in (('section_a', ca), ('section_a_e', ca), ('section_a_f', ca), ('chapter_2', cb), ('chapter_2_c', cb), ('chapter_2_d', cb)):
            if c in REDRAWN[part]:
                rel, loc = VC + L_LAST[part][0] + name, os.path.join(L_LAST[part][1], name)
        for k, c in (('a', ca), ('b', cb)):
            if c in DEC25[k]:
                rel, loc = VD + D25[k][0] + name, os.path.join(D25[k][1], name)
            if c in DEC25_B[k]:
                rel, loc = VD + D25B[k][0] + name, os.path.join(D25B[k][1], name)
        out.append((a, min(n, STREET0 - a), rel, loc))
    for name, _, f0, f1 in R.PARTS:
        n = f1 - f0 + 1
        k = max(1, round(n / PIECE))
        for i in range(k):
            x, y = R.split(n, i, k)
            p = '%s_%02d_%02d.mp4' % (name, i, k)
            fo, lo = ('/1440p/street_b/', L_S2) if p in STREET_AGAIN else ('/1440p/street/', L_S)
            for part in ('street', 'street_d', 'street_e'):
                fo, lo = L_LAST[part] if p in REDRAWN[part] else (fo, lo)
            new = p in DEC25['s'] or p in DEC25_B['s'] or p in DEC25_D['s']
            fo, lo = D25D['s'] if p in DEC25_D['s'] else D25C['s'] if p in DEC25_C['s'] else D25B['s'] if p in DEC25_B['s'] else D25['s'] if new else (fo, lo)
            if p in DEC25_E['s']:
                fo, lo = D25E['s']
            out.append((f0 + x, y - x, (VE if p in DEC25_E['s'] else VD if new else VC) + fo + p, os.path.join(lo, p)))
    assert all(p[0] + p[1] == q[0] for p, q in zip(out, out[1:])) and out[-1][0] + out[-1][1] == F.N
    return out


class Fetcher(F.Fetcher):
    def _get(self, it):
        said = False
        while not self.man.get('files', self.man).get(it[2], {}).get('verified'):
            if not said:
                F.say('waiting for', it[2])
                said = True
            time.sleep(30)
            try:
                self.man = F.manifest()
            except (OSError, ValueError):                    # being written this moment
                pass
        return super()._get(it)


TRUE = 'scale=in_color_matrix=bt709:in_range=tv:out_range=pc:flags=bicubic+accurate_rnd+full_chroma_int+full_chroma_inp,format=rgb24'
B709 = ':out_color_matrix=bt709:out_range=tv:flags=%s+accurate_rnd+full_chroma_int+full_chroma_inp,format=yuv420p'
_popen = subprocess.Popen


def _true709(args, **kw):
    """The two encoders of assemble_film.py, given an explicit BT.709 conversion (they are the only ones fed raw RGB)."""
    a = list(args)
    if a[0] == 'ffmpeg' and 'rawvideo' in a and 'libx264' in a:
        if '-vf' in a:
            i = a.index('-vf') + 1
            assert a[i] == 'scale=1920:1080:flags=lanczos', a[i]
            a[i] = 'scale=1920:1080' + B709 % 'lanczos'
        else:
            i = a.index('-c:v')
            a[i:i] = ['-vf', 'scale=in_range=pc' + B709 % 'bicubic']
        a[a.index('-pix_fmt', a.index('-c:v')):a.index('-pix_fmt', a.index('-c:v')) + 2] = ['-pix_fmt', 'yuv420p', '-color_range', 'tv']
    return _popen(a, **kw)


F.subprocess = type('S', (), {k: getattr(subprocess, k) for k in dir(subprocess) if not k.startswith('__')})
F.subprocess.Popen = staticmethod(_true709)
F.PRESET = 'medium'


def frames(items):
    fe = Fetcher(items)
    fe.start()
    fb = F.W * F.H * 3
    for i, (a, n, rel, _) in enumerate(items):
        path, temp = fe.take(i)
        dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-vf', TRUE, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        k = 0
        try:
            while k < n:
                buf = dec.stdout.read(fb)
                if len(buf) < fb:
                    break
                yield a + k, np.frombuffer(buf, np.uint8).reshape(F.H, F.W, 3)
                k += 1
            more = len(dec.stdout.read(fb)) == fb
        finally:
            if dec.poll() is None:
                dec.kill()
            dec.wait()
        assert k == n and (not more or a + n == STREET0), (rel, k, n, more)
        if temp:
            os.remove(path)                                  # a restored copy; the verified one stays in the repository


def draw_job(f, buf):
    return buf if f >= STREET0 else F.draw(np.frombuffer(buf, np.uint8).reshape(F.H, F.W, 3), f).tobytes()


class Shelf(F.Shelf):
    def one(self, s, path, nf):
        super().one(s, path, nf)
        if self.dry:
            return
        man = F.manifest()
        man = man.get('files', man)
        done = [F.seg_name(x) for p in F.PARTS for x in F.segments_of(p)]
        have = self.prog.d['segments']
        ends = [(x[2], x[3]) for p in F.PARTS for x in F.segments_of(p) if F.seg_name(x) in have]
        assert len(done) == len(set(done))
        for a, n, rel, loc in ALL:
            if a < STREET0 or not os.path.exists(loc):
                continue
            left = [f for f in (a, a + n - 1) if not any(u <= f < v for u, v in ends)]
            e = man.get(rel, {})
            if left or not e.get('verified') or os.path.getsize(loc) != e['bytes'] or F.sha256(loc) != e['sha256']:
                continue
            json.dump({'vault': rel, 'sha256': e['sha256'], 'bytes': e['bytes'], 'removed': time.strftime('%F %T')}, open(loc + '.vaulted', 'w'))
            os.remove(loc)
            F.say('  used and backed up, local copy removed: ' + os.path.basename(loc))


def srt():
    pages = F.captions.pages
    F.captions.pages = lambda: pages() + [{'s': a, 'd': b - a, 'w': [[0, 0, w] for w in t.split()]} for a, b, t in SIGN]
    F.srt()
    F.captions.pages = pages


F.chunks, F.frames, F._draw_job, F.Shelf = chunks, frames, draw_job, Shelf
ALL = chunks()

if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'run':
        F.run(sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None,
              int(sys.argv[sys.argv.index('--frames') + 1]) if '--frames' in sys.argv else None)
    elif cmd == 'srt':
        srt()
    elif cmd == 'join':
        F.write_join()
        p = os.path.join(F.OUT, 'MASTER_SEGMENTS.json')
        d = json.load(open(p))
        d['audio'] = 'FLAC 48 kHz, the final mix (finalE/sound/EP006_film_mix.flac)'
        json.dump(d, open(p, 'w'), indent=1)
    elif cmd == 'plan':
        for c in ALL:
            print(c[0], c[1], c[2], 'local' if os.path.exists(c[3] or '') else '')
