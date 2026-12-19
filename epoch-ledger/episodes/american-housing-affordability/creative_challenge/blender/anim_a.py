"""Direction A in motion. The whole scene is a function of narration time, so
any frame can be rendered on its own and a stopped render can resume.

    python anim_a.py --frames 0 600 --out DIR --res 1920 1080 --spp 12
    python anim_a.py --frames 0 600 --step 6 --out DIR --res 480 270 --spp 2 --lite   (previz)
    python anim_a.py --at 366.2 --still out.png --res 2560 1440 --spp 128

Narration (locked, 350.40 to 370.40 s):
  350.42 Think of two walls every buyer has to get past:
  353.74 the money to get in, 355.18 and the payment to stay in.
  357.07 Compared with 2025, 359.77 the 1981 buyer faced
  362.75 a higher payment wall 363.87 and a lower entry wall.
  366.35 By 2025, 369.05 that had reversed.
"""
import sys, os, argparse, time, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ellib import *
import walls
import scene_a
from scene_a import E81, E25, P81, P25, ENTRY_X, PAY_X, PAY_Y

T0, T1, FPS = 350.40, 370.40, 30
CUT1, CUT2 = 200, 478            # first frames of shots 2 and 3 (357.07 s and 366.33 s)
W = walls.W
Z_E81 = E81 * walls.P + walls.CAP
Z_E25 = E25 * walls.P + walls.CAP
Z_P81 = P81 * walls.P + walls.CAP
Z_P25 = P25 * walls.P + walls.CAP


def c01(x):
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def seg(t, a, b):
    return c01((t - a) / (b - a))


def smooth(x):
    return x * x * (3 - 2 * x)


def eout(x, p=2.4):
    return 1 - (1 - x) ** p


def lerp(a, b, f):
    return a + (b - a) * f


def vlerp(a, b, f):
    return tuple(lerp(x, y, f) for x, y in zip(a, b))


def glide(x, k=0.55):
    """Ease that never quite stops, so a cut lands on a camera still in motion."""
    return lerp(x, smooth(x), k)


# ------------------------------------------------------------------ events
EV = dict(
    entry_build=(351.30, 354.55), entry_cap=(354.55, 355.05),
    pay_build=(353.35, 356.45), pay_cap=(356.45, 356.95),
    line_e=(357.25, 358.25), line_p=(357.75, 358.75),
    ptr_e25=(358.15, 358.95), ptr_p25=(358.65, 359.45),
    ptr_p81=(360.60, 361.40), ptr_e81=(364.30, 365.10),
    caps_off=(366.50, 367.00), swap=(367.00, 369.15), caps_on=(369.15, 369.65),
    grow=(366.60, 369.70),
)


def wall_state(t):
    """(entry courses, entry cap, entry settle, pay courses, pay cap, pay settle)"""
    a, b = EV['entry_build']
    ec = E81 * eout(seg(t, a, b), 1.35)
    ecap = seg(t, *EV['entry_cap'])
    a, b = EV['pay_build']
    pc = P81 * eout(seg(t, a, b), 1.35)
    pcap = seg(t, *EV['pay_cap'])
    es = 7.0 if (0 < ec < E81 or 0 < ecap < 1) else 0.0
    ps = 7.0 if (0 < pc < P81 or 0 < pcap < 1) else 0.0
    if t >= EV['caps_off'][0]:
        off = seg(t, *EV['caps_off'])
        on = seg(t, *EV['caps_on'])
        sw = smooth(seg(t, *EV['swap']))
        ec = lerp(E81, E25, sw)
        pc = lerp(P81, P25, sw)
        ecap = pcap = (1 - off) if on <= 0 else on
        moving = 0 < sw < 1 or 0 < ecap < 1
        es = ps = 7.0 if moving else 0.0
    return ec, ecap, es, pc, pcap, ps


def year_at(t):
    """Year shown by the counter during the last shot."""
    return 1981 + (2025 - 1981) * smooth(seg(t, *EV['swap']))


# ------------------------------------------------------------------ cameras
def late(u, a=0.50, b=0.90, early=0.16):
    """Slow drift, then the main move between a and b, then settle."""
    if u < a:
        return early * (u / a)
    if u < b:
        return early + (0.97 - early) * smooth((u - a) / (b - a))
    return 0.97 + 0.03 * ((u - b) / (1 - b))


def cam_state(f):
    """(location, target, lens, fstop, focus distance) for frame f."""
    t = T0 + f / FPS
    if f < CUT1:
        # the buyers' view from the street lifts to show both walls across the walk
        x = glide(f / (CUT1 - 1), 0.6)
        loc = vlerp((10.6, -13.4, 1.62), (10.2, -11.0, 2.45), x)
        tgt = vlerp((1.4, 2.4, 1.6), (0.8, 3.2, 1.1), x)
        return loc, tgt, lerp(40, 44, x), 5.6, None
    if f < CUT2:
        # at the payment wall's story pole, then back and across to the entry wall's,
        # pulling focus from the far pole to the near one
        u = (f - CUT1) / (CUT2 - 1 - CUT1)
        x = late(u, a=0.67, b=0.925, early=0.14)
        p0, pc, p1 = (4.75, -0.9, 1.32), (4.6, -5.2, 1.5), (1.55, -4.7, 1.58)
        loc = tuple((1 - x) ** 2 * a0 + 2 * x * (1 - x) * a1 + x * x * a2 for a0, a1, a2 in zip(p0, pc, p1))
        tgt = vlerp((3.3, 4.6, 1.52), (1.0, 0.0, 1.50), smooth(c01((x - 0.25) / 0.75)))
        rack = smooth(seg(t, 363.6, 364.6))
        far = (Vector((PAY_X + W - 0.2, PAY_Y, 1.8)) - Vector(loc)).length
        near = (Vector((ENTRY_X + W - 0.2, 0.0, 1.6)) - Vector(loc)).length
        return loc, tgt, lerp(42, 40, x), 2.0, lerp(far, near, rack)
    # the same street, forty-four years on
    x = glide((f - CUT2) / (599 - CUT2), 0.5)
    loc = vlerp((10.0, -11.2, 2.45), (9.6, -10.5, 2.3), x)
    tgt = vlerp((0.7, 3.0, 1.1), (0.6, 3.0, 1.15), x)
    return loc, tgt, 44, 5.6, None


class Anim:
    def __init__(self, st):
        self.st = st
        self.cam = camera('cam_anim', (0, -10, 2), (0, 0, 1), lens=46, fstop=5.6)
        bpy.context.scene.camera = self.cam
        self.line_e, self.line_p = st['lines']
        self.flags_e = [fl for fl in st['flags'] if fl[0].name.startswith('line_e')]
        self.flags_p = [fl for fl in st['flags'] if fl[0].name.startswith('line_p')]
        self.x0, self.x1 = 0.12, W - 0.2
        self.sap0 = tuple(st['sapling'].scale) if 'sapling' in st else None
        self.couple = st['couple'][0]
        self.couple_rot = self.couple.rotation_euler.z
        near = [st.get('sapling'), st.get('street_tree')]
        self.sway = [s for s in st.get('sway', []) if s[0] in near]

    def _line(self, line, flags, t, a, b):
        f = eout(seg(t, a, b), 1.8)
        vis = f > 0.002
        line.hide_render = line.hide_viewport = not vis
        line.scale.x = max(f, 0.001)
        line.location.x = self.x0 * (1 - max(f, 0.001))
        reach = self.x0 + (self.x1 - self.x0) * f
        for fl in flags:
            o = fl[0]
            on = vis and reach >= o.location.x
            o.hide_render = o.hide_viewport = not on
        return f

    def _ptr(self, o, z, t, a, b, z0=2.36):
        f = seg(t, a, b)
        o_vis = f > 0
        o.hide_render = o.hide_viewport = not o_vis
        clip = bpy.data.objects.get(o.name + '_clip')
        if clip:
            clip.hide_render = clip.hide_viewport = not o_vis
        # slides along the pole from z0, overshoots a touch and settles on its mark
        e = eout(f, 3.0)
        over = -1.0 if z0 > z else 1.0
        zz = lerp(z0, z, e) + 0.035 * math.sin(f * math.pi) * (1 - f) * 2.0 * over
        o.location.z = zz
        if clip:
            clip.location.z = zz

    def apply(self, f):
        st = self.st
        t = T0 + f / FPS
        ec, ecap, es, pc, pcap, ps = wall_state(t)
        st['entry'].set_state(ec, ecap, settle=es)
        st['pay'].set_state(pc, pcap, settle=ps)
        self._line(self.line_e, self.flags_e, t, *EV['line_e'])
        self._line(self.line_p, self.flags_p, t, *EV['line_p'])
        walls.flutter(st['flags'], t, wind=0.75 + 0.35 * math.sin(0.9 * t) + 0.15 * math.sin(2.3 * t + 1.0))
        P = st['pointers']
        self._ptr(P['e25'], Z_E25, t, *EV['ptr_e25'])
        self._ptr(P['p25'], Z_P25, t, *EV['ptr_p25'])
        self._ptr(P['p81'], Z_P81, t, *EV['ptr_p81'])
        # the 1981 entry mark sits below the 2025 one, so its tag comes up from the foot of the pole
        # and never crosses the tag already on it
        self._ptr(P['e81'], Z_E81, t, *EV['ptr_e81'], z0=0.12)
        # wind in the trees
        for o, base, amp, ph in self.sway:
            a = amp * (0.7 + 0.3 * math.sin(0.5 * t + ph))
            o.rotation_euler = (base[0] + a * math.sin(1.15 * t + ph), base[1] + a * 0.8 * math.sin(0.93 * t + 1.7 * ph), base[2])
        # forty-four years: the staked sapling becomes a tree, the light moves on
        g = smooth(seg(t, *EV['grow']))
        if self.sap0:
            k = lerp(1.0, 2.5, g)
            st['sapling'].scale = tuple(s * k for s in self.sap0)
            if 'stake' in st:
                hide = g > 0.35
                st['stake'].hide_render = st['stake'].hide_viewport = hide
        st['sky'].sun_rotation = math.radians(scene_a.SUN_ROT + 7.0 * g)
        st['sky'].sun_elevation = math.radians(scene_a.SUN_ELEV - 1.5 * g)
        # the buyers shift their weight a little
        self.couple.rotation_euler.z = self.couple_rot + 0.012 * math.sin(0.8 * t)
        loc, tgt, lens, fstop, focus = cam_state(f)
        look(self.cam, loc, tgt)
        cd = self.cam.data
        cd.lens = lens
        cd.dof.use_dof = True
        cd.dof.aperture_fstop = fstop
        cd.dof.focus_distance = focus if focus else (Vector(tgt) - Vector(loc)).length
        bpy.context.view_layer.update()
        return t

    def meta(self, f):
        S = bpy.context.scene
        t = T0 + f / FPS
        ec, ecap, es, pc, pcap, ps = wall_state(t)
        A = dict(self.st['anchors'])
        A['entry_now'] = (ENTRY_X + W - 0.2, 0.0, ec * walls.P + (walls.CAP if ecap >= 1 else 0))
        A['pay_now'] = (PAY_X + W - 0.2, PAY_Y, pc * walls.P + (walls.CAP if pcap >= 1 else 0))
        return dict(frame=f, t=round(t, 4), year=round(year_at(t), 3), entry_courses=round(ec, 3), pay_courses=round(pc, 3),
                    shot=1 if f < CUT1 else 2 if f < CUT2 else 3, anchors=scene_a.project(S, self.cam, A))


def add_depth_output(S, out_dir):
    """Write camera distance (0 to 80 m as 0 to 1) beside each frame. The
    finishing pass uses it to steady the far tree line without touching the
    foreground."""
    S.view_layers[0].use_pass_z = True
    nt = S.node_tree
    rl = [n for n in nt.nodes if n.type == 'R_LAYERS'][0]
    mr = nt.nodes.new('CompositorNodeMapRange')
    mr.inputs['From Min'].default_value = 0.0
    mr.inputs['From Max'].default_value = 80.0
    mr.inputs['To Min'].default_value = 0.0
    mr.inputs['To Max'].default_value = 1.0
    mr.use_clamp = True
    nt.links.new(rl.outputs['Depth'], mr.inputs['Value'])
    fo = nt.nodes.new('CompositorNodeOutputFile')
    fo.base_path = out_dir
    fo.format.file_format = 'PNG'
    fo.format.color_mode = 'BW'
    fo.format.color_depth = '8'
    fo.format.compression = 60
    fo.file_slots[0].path = 'z_'
    fo.file_slots[0].save_as_render = False
    nt.links.new(mr.outputs[0], fo.inputs[0])


def fast_settings(S, spp, final=False):
    C = S.cycles
    C.samples = spp
    C.use_adaptive_sampling = final
    C.adaptive_threshold = 0.012
    C.max_bounces = 6 if final else 4
    C.diffuse_bounces = 3 if final else 2
    C.glossy_bounces = 3 if final else 2
    C.transparent_max_bounces = 16 if final else 8
    C.denoising_prefilter = 'ACCURATE' if final else 'FAST'


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--frames', nargs=2, type=int)
    ap.add_argument('--step', type=int, default=1)
    ap.add_argument('--list', help='comma separated frame numbers instead of a range')
    ap.add_argument('--out')
    ap.add_argument('--at', type=float)
    ap.add_argument('--frame', type=int)
    ap.add_argument('--still')
    ap.add_argument('--res', nargs=2, type=int, default=[1920, 1080])
    ap.add_argument('--spp', type=int, default=12)
    ap.add_argument('--lite', action='store_true')
    ap.add_argument('--final', action='store_true')
    ap.add_argument('--seed', type=int)
    ap.add_argument('--adaptive', type=float, help='adaptive sampling threshold (spp becomes the maximum)')
    ap.add_argument('--minspp', type=int, default=6)
    ap.add_argument('--spp2', type=int, help='samples for the close shot (frames %d to %d)' % (CUT1, CUT2 - 1))
    ap.add_argument('--budget', type=float, default=1e9, help='stop after this many seconds (resume by running again)')
    a = ap.parse_args(sys.argv[1:])
    t0 = time.time()
    S = reset(spp=a.spp, res=tuple(a.res))
    st = scene_a.build(lite=a.lite, year=1981)
    an = Anim(st)
    fast_settings(S, a.spp, final=a.final)
    if a.adaptive:
        S.cycles.use_adaptive_sampling = True
        S.cycles.adaptive_threshold = a.adaptive
        S.cycles.adaptive_min_samples = a.minspp
    print('BUILD %.1fs objects=%d' % (time.time() - t0, len(bpy.data.objects)), flush=True)
    if a.still:
        f = a.frame if a.frame is not None else int(round((a.at - T0) * FPS))
        an.apply(f)
        S.cycles.seed = 7
        t1 = time.time()
        render(a.still, an.cam)
        json.dump(an.meta(f), open(os.path.splitext(a.still)[0] + '.json', 'w'), indent=1)
        print('RENDER f%d %.1fs' % (f, time.time() - t1), flush=True)
    else:
        os.makedirs(a.out, exist_ok=True)
        S.render.image_settings.file_format = 'JPEG'
        S.render.image_settings.quality = 96
        add_depth_output(S, a.out)
        done = 0
        frames = [int(x) for x in a.list.split(',')] if a.list else range(a.frames[0], a.frames[1], a.step)
        for f in frames:
            path = os.path.join(a.out, 'f_%04d.jpg' % f)
            if os.path.exists(path) and os.path.exists(path[:-4] + '.json'):
                continue
            if time.time() - t0 > a.budget:
                print('BUDGET reached at frame', f, flush=True)
                break
            an.apply(f)
            S.cycles.seed = 11 if a.seed is None else a.seed      # fixed: the sample pattern does not change between frames
            S.frame_current = f
            S.cycles.samples = a.spp2 if (a.spp2 and CUT1 <= f < CUT2) else a.spp
            t1 = time.time()
            S.render.filepath = path
            bpy.ops.render.render(write_still=True)
            json.dump(an.meta(f), open(path[:-4] + '.json', 'w'))
            done += 1
            print('FRAME %d %.1fs' % (f, time.time() - t1), flush=True)
        print('DONE %d frames in %.0fs' % (done, time.time() - t0), flush=True)
