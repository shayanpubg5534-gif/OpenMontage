"""Brick-by-brick walls for direction A. Every brick is its own object so a
wall can be raised or taken down course by course.

Scale (each wall has its own, stated on screen):
  entry wall    20 courses + cap = 7.2 years of saving, 27 + cap = 9.5 years
  payment wall  30 courses + cap = 41 % of income,     20 + cap = 28 %
Heights are whole brick courses and land within 0.3 % of the exact figures.
"""
from ellib import *

P = 0.067          # course module
CAP = 0.102        # rowlock cap module
BL, BW, BH, J = 0.194, 0.092, 0.057, 0.010
MOD = BL + J
NMOD = 27
W = NMOD * MOD - J     # 5.498 m
T = 2 * BW + J         # 0.194 m
HP = W / 4             # painted texture covers z 0..HP


NOISE = os.environ.get('EL_TEX', '/home/user/OpenMontage/projects/american-housing-affordability/creative_challenge/work/tex') + '/noise_pack.png'


def _noise(nt, vec_socket, scale):
    """Box-projected lookup into the tileable noise pack; returns (R, G, B) sockets."""
    mp = N(nt, 'ShaderNodeVectorMath', operation='SCALE')
    mp.inputs['Scale'].default_value = scale
    L(nt, vec_socket, mp.inputs[0])
    t = N(nt, 'ShaderNodeTexImage')
    t.image = img(NOISE, True)
    t.projection = 'BOX'
    t.projection_blend = 0.1
    L(nt, mp.outputs[0], t.inputs['Vector'])
    sp = N(nt, 'ShaderNodeSeparateColor')
    L(nt, t.outputs['Color'], sp.inputs[0])
    return sp.outputs[0], sp.outputs[1], sp.outputs[2]


def _ramp2(nt, sock, p0, c0, p1, c1):
    cr = N(nt, 'ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position = p0
    cr.color_ramp.elements[0].color = c0
    cr.color_ramp.elements[1].position = p1
    cr.color_ramp.elements[1].color = c1
    L(nt, sock, cr.inputs['Fac'])
    return cr.outputs['Color']


def _mul(nt, a, b_, fac=1.0):
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = fac
    L(nt, a, mx.inputs['A'])
    L(nt, b_, mx.inputs['B'])
    return mx.outputs['Result']


def _brick_nodes(nt, b, ref, paint_path, is_mortar=False):
    tc = N(nt, 'ShaderNodeTexCoord')
    tc.object = ref
    geo = N(nt, 'ShaderNodeNewGeometry')
    oi = N(nt, 'ShaderNodeObjectInfo')
    sep = N(nt, 'ShaderNodeSeparateXYZ')
    L(nt, tc.outputs['Object'], sep.inputs[0])
    Pw = tc.outputs['Object']

    if is_mortar:
        Pb = Pw
        base = N(nt, 'ShaderNodeRGB')
        base.outputs[0].default_value = rgb('#9d9588')
        aR, aG, aB = _noise(nt, Pb, 1.1)
        fR, fG, fB = _noise(nt, Pb, 16.0)
        col = _mul(nt, base.outputs[0], _ramp2(nt, aR, 0.3, (0.7, 0.68, 0.64, 1), 0.75, (1.05, 1.03, 1.0, 1)))
    else:
        # per-brick offset so every brick samples a different patch of noise
        comb = N(nt, 'ShaderNodeCombineXYZ')
        for k, mul in enumerate((37.0, 11.3, 23.7)):
            mm = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
            mm.inputs[1].default_value = mul
            L(nt, oi.outputs['Random'], mm.inputs[0])
            L(nt, mm.outputs[0], comb.inputs[k])
        add = N(nt, 'ShaderNodeVectorMath', operation='ADD')
        L(nt, Pw, add.inputs[0])
        L(nt, comb.outputs[0], add.inputs[1])
        Pb = add.outputs[0]
        ramp = N(nt, 'ShaderNodeValToRGB')
        els = ramp.color_ramp.elements
        stops = [(0.0, '#5e2f26'), (0.16, '#713a2b'), (0.32, '#7f4630'), (0.47, '#6a3529'),
                 (0.60, '#875038'), (0.72, '#582c25'), (0.83, '#763f2c'), (0.91, '#3f2925'),
                 (0.96, '#8f6249'), (1.0, '#79412d')]
        els[0].position, els[0].color = stops[0][0], rgb(stops[0][1])
        els[1].position, els[1].color = stops[-1][0], rgb(stops[-1][1])
        for pos, hx in stops[1:-1]:
            e = els.new(pos)
            e.color = rgb(hx)
        L(nt, oi.outputs['Random'], ramp.inputs['Fac'])
        aR, aG, aB = _noise(nt, Pb, 3.2)
        fR, fG, fB = _noise(nt, Pb, 9.0)
        col = _mul(nt, ramp.outputs['Color'], _ramp2(nt, aR, 0.25, (0.6, 0.57, 0.56, 1), 0.8, (1.15, 1.1, 1.06, 1)))
        col = _mul(nt, col, _ramp2(nt, fB, 0.15, (1, 1, 1, 1), 0.6, (0.4, 0.37, 0.36, 1)), 0.8)

    # ground splash: dusty band near grade
    spl = N(nt, 'ShaderNodeMapRange')
    spl.inputs['From Max'].default_value = 0.24
    spl.inputs['To Min'].default_value = 0.6
    spl.inputs['To Max'].default_value = 0.0
    L(nt, sep.outputs['Z'], spl.inputs['Value'])
    sm = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
    L(nt, spl.outputs[0], sm.inputs[0])
    L(nt, aR, sm.inputs[1])
    mx3 = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MIX')
    mx3.inputs['B'].default_value = rgb('#5a4e3f')
    L(nt, sm.outputs[0], mx3.inputs['Factor'])
    L(nt, col, mx3.inputs['A'])
    col = mx3.outputs['Result']

    rough = 0.95 if is_mortar else 0.86
    if paint_path:
        cu = N(nt, 'ShaderNodeMath', operation='DIVIDE')
        cu.inputs[1].default_value = W
        L(nt, sep.outputs['X'], cu.inputs[0])
        cv = N(nt, 'ShaderNodeMath', operation='DIVIDE')
        cv.inputs[1].default_value = HP
        L(nt, sep.outputs['Z'], cv.inputs[0])
        uv = N(nt, 'ShaderNodeCombineXYZ')
        L(nt, cu.outputs[0], uv.inputs[0])
        L(nt, cv.outputs[0], uv.inputs[1])
        pt = N(nt, 'ShaderNodeTexImage')
        pt.image = img(paint_path, True)
        pt.extension = 'CLIP'
        L(nt, uv.outputs[0], pt.inputs['Vector'])
        dot = N(nt, 'ShaderNodeVectorMath', operation='DOT_PRODUCT')
        dot.inputs[1].default_value = (0, -1, 0)
        L(nt, geo.outputs['True Normal'], dot.inputs[0])
        fr = N(nt, 'ShaderNodeMath', operation='GREATER_THAN')
        fr.inputs[1].default_value = 0.6
        L(nt, dot.outputs['Value'], fr.inputs[0])
        wR, wG, wB = _noise(nt, Pw, 1.7)
        wsum = N(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD')
        wsum.inputs[1].default_value = 0.35
        L(nt, fG, wsum.inputs[0])
        L(nt, wR, wsum.inputs[2])
        lo = 0.30 if not is_mortar else 0.44
        wear = _ramp2(nt, wsum.outputs[0], lo, (0, 0, 0, 1), lo + 0.12, (1, 1, 1, 1))
        m1 = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
        L(nt, pt.outputs['Color'], m1.inputs[0])
        L(nt, fr.outputs[0], m1.inputs[1])
        m2 = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
        L(nt, m1.outputs[0], m2.inputs[0])
        L(nt, wear, m2.inputs[1])
        m3 = N(nt, 'ShaderNodeMath', operation='MULTIPLY')
        m3.inputs[1].default_value = 0.92 if not is_mortar else 0.78
        L(nt, m2.outputs[0], m3.inputs[0])
        mxp = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MIX')
        mxp.inputs['B'].default_value = rgb('#e3dcc8')
        L(nt, m3.outputs[0], mxp.inputs['Factor'])
        L(nt, col, mxp.inputs['A'])
        col = mxp.outputs['Result']
        rr = N(nt, 'ShaderNodeMapRange')
        rr.inputs['To Min'].default_value = rough
        rr.inputs['To Max'].default_value = 0.62
        L(nt, m3.outputs[0], rr.inputs['Value'])
        L(nt, rr.outputs[0], b.inputs['Roughness'])
    else:
        b.inputs['Roughness'].default_value = rough
    L(nt, col, b.inputs['Base Color'])
    b.inputs['Specular IOR Level'].default_value = 0.3

    ba = N(nt, 'ShaderNodeMath', operation='MULTIPLY_ADD')
    ba.inputs[1].default_value = 0.6
    L(nt, aR, ba.inputs[0])
    L(nt, fG, ba.inputs[2])
    bp = N(nt, 'ShaderNodeBump', Strength=0.6 if is_mortar else 0.5, Distance=0.004)
    L(nt, ba.outputs[0], bp.inputs['Height'])
    L(nt, bp.outputs['Normal'], b.inputs['Normal'])


def brick_mats(ref, paint_path, tag):
    m, nt, b = new_mat('brick_' + tag)
    _brick_nodes(nt, b, ref, paint_path, False)
    mm, nt2, b2 = new_mat('mortar_' + tag)
    _brick_nodes(nt2, b2, ref, paint_path, True)
    return m, mm


class Wall:
    """A wall of `n_max` possible courses. `set_state(courses, cap)` shows the
    first `courses` courses (fractional values build the next course brick by
    brick from one end) and places the cap course on top when `cap` is 1."""

    def __init__(self, name, origin, n_max, paint_path, seed=1, build_from='left'):
        self.name = name
        self.n_max = n_max
        self.col = collection(name)
        self.root = bpy.data.objects.new(name + '_root', None)
        self.root.location = origin
        link(self.root, self.col)
        self.mat, self.mmat = brick_mats(self.root, paint_path, name)
        rng = random.Random(seed)
        self.rng = rng
        me_s = box_mesh(name + '_stretcher', BL, BW, BH, bevel=0.0022, seg=2)
        me_h = box_mesh(name + '_half', BW, BW, BH, bevel=0.0022, seg=2)
        me_r = box_mesh(name + '_rowlock', BH, BL, BW, bevel=0.0022, seg=2)
        for me in (me_s, me_h, me_r):
            me.materials.append(self.mat)
        self.courses = []     # list of lists of (x_center, object)
        self.beds = []        # mortar slab per course
        for c in range(n_max):
            row = []
            zc = J + c * P + BH / 2
            for wy, par in ((BW / 2, c % 2), (BW + J + BW / 2, (c + 1) % 2)):
                if par == 0:
                    xs = [(i * MOD + BL / 2, me_s) for i in range(NMOD)]
                else:
                    xs = [(BW / 2, me_h)] + [(MOD / 2 + i * MOD + BL / 2, me_s) for i in range(NMOD - 1)] + [(W - BW / 2, me_h)]
                for x, me in xs:
                    o = bpy.data.objects.new(f'{name}_b{c}', me)
                    o.parent = self.root
                    o.location = (x + rng.uniform(-.0012, .0012), wy + rng.uniform(-.0014, .0014), zc + rng.uniform(-.0006, .0006))
                    o.rotation_euler = (rng.uniform(-.004, .004), rng.uniform(-.004, .004), rng.uniform(-.005, .005))
                    link(o, self.col)
                    row.append((x, o))
            row.sort(key=lambda t: t[0], reverse=(build_from == 'right'))
            self.courses.append(row)
            bed = box(f'{name}_bed{c}', (W - 0.012, T - 0.014, P), (0, 0, 0), self.mmat, col=self.col)
            bed.parent = self.root
            bed.location = (W / 2, T / 2, c * P + P / 2)
            self.beds.append(bed)
        # cap course (rowlock): bricks on edge spanning the full thickness
        n = int((W + J) / (BH + J))
        mod = (W + J) / n
        self.cap = []
        for i in range(n):
            o = bpy.data.objects.new(f'{name}_cap', me_r)
            o.parent = self.root
            x = i * mod + BH / 2
            o.location = (x, T / 2 + rng.uniform(-.0015, .0015), 0)
            o.rotation_euler = (rng.uniform(-.004, .004), rng.uniform(-.006, .006), rng.uniform(-.004, .004))
            link(o, self.col)
            self.cap.append((x, o))
        self.cap.sort(key=lambda t: t[0], reverse=(build_from == 'right'))
        self.capbed = box(f'{name}_capbed', (W - 0.012, T - 0.014, CAP - 0.012), (0, 0, 0), self.mmat, col=self.col)
        self.capbed.parent = self.root
        self._state = None
        self._base = {o.name_full: tuple(o.location) for row in self.courses for _, o in row}
        self.set_state(n_max, 1.0)

    def height(self, courses, cap=1.0):
        return courses * P + (CAP if cap >= 1.0 else 0.0)

    def set_state(self, courses, cap=1.0, settle=0.0, lift=0.05):
        """courses: float number of courses present. cap: 0..1 fraction of the
        cap course laid (it sits on the last complete course). settle: how
        many of the most recently laid bricks are still coming down onto
        their bed (0 for a finished wall)."""
        st = (round(courses, 5), round(cap, 5), round(settle, 3))
        if st == self._state:
            return
        self._state = st
        full = int(math.floor(courses + 1e-6))
        frac = courses - full
        for c in range(self.n_max):
            row = self.courses[c]
            n = len(row)
            if c < full:
                kf = float(n)
            elif c == full:
                kf = frac * n
            else:
                kf = 0.0
            k = int(math.ceil(kf - 1e-6))
            for i, (x, o) in enumerate(row):
                hide = i >= k
                if o.hide_render != hide:
                    o.hide_render = hide
                    o.hide_viewport = hide
                bz = self._base[o.name_full][2]
                if not hide and settle > 0 and c == full:
                    d = (kf - i) / settle
                    o.location.z = bz + (lift * (1 - d) ** 2 if d < 1 else 0.0)
                elif o.location.z != bz:
                    o.location.z = bz
            bed = self.beds[c]
            f = max(0.0, min(1.0, (kf - (settle * 0.6 if c == full else 0.0)) / n))
            hide = f <= 0.0
            bed.hide_render = hide
            bed.hide_viewport = hide
            if not hide:
                # the bed grows with the bricks, from the end the course starts at
                bed.scale.x = max(f, 0.001)
                first_x = row[0][0]
                if first_x < W / 2:
                    bed.location.x = (W * f) / 2
                else:
                    bed.location.x = W - (W * f) / 2
        ztop = full * P
        nc = len(self.cap)
        kcf = cap * nc
        kc = int(math.ceil(kcf - 1e-6))
        for i, (x, o) in enumerate(self.cap):
            hide = i >= kc
            o.hide_render = hide
            o.hide_viewport = hide
            z = ztop + J + BW / 2
            if not hide and settle > 0 and cap < 1.0:
                d = (kcf - i) / settle
                z += lift * (1 - d) ** 2 if d < 1 else 0.0
            o.location.z = z
        f = max(0.0, min(1.0, (kcf - (settle * 0.6 if cap < 1.0 else 0.0)) / nc))
        self.capbed.hide_render = f <= 0
        self.capbed.hide_viewport = f <= 0
        if f > 0:
            self.capbed.scale.x = max(f, 0.001)
            first_x = self.cap[0][0]
            self.capbed.location = ((W * f) / 2 if first_x < W / 2 else W - (W * f) / 2, T / 2, ztop + (CAP - 0.012) / 2)


def gauge_post(name, wall_root, x, tex_path, col, height=2.46, flip=False):
    """Timber post with an enamel staff gauge on its street face."""
    wood = tex_mat(name + '_wood', 'rough_wood', size=0.6, sat=0.8, val=0.9)
    post = box(name + '_post', (0.07, 0.07, height + 0.12), (0, 0, 0), wood, bevel=0.004, col=col)
    post.parent = wall_root
    post.location = (x, -0.045, (height + 0.12) / 2 - 0.1)
    m, nt, b = new_mat(name + '_enamel')
    t = N(nt, 'ShaderNodeTexImage')
    t.image = img(tex_path)
    L(nt, t.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.28
    b.inputs['Coat Weight'].default_value = 0.4
    b.inputs['Coat Roughness'].default_value = 0.1
    steel = simple_mat(name + '_steel', (0.82, 0.8, 0.76), 0.35, 0.0)
    board = box(name + '_board', (0.14, 0.006, height), (0, 0, 0), steel, bevel=0.001, col=col)
    board.parent = wall_root
    board.location = (x, -0.084, height / 2)
    face = quad(name + '_face', [(-0.07, 0, 0), (0.07, 0, 0), (0.07, 0, height), (-0.07, 0, height)], m, col=col)
    face.parent = wall_root
    face.location = (x, -0.0875, 0)
    return post


def string_line(name, wall_root, x0, x1, z, col, y=-0.1, sag=0.012, radius=0.0035, color='#ff5a1f', n_flags=5, seed=3):
    """Mason's line stretched between two points, with flagging tape."""
    m, nt, b = new_mat(name + '_line')
    b.inputs['Base Color'].default_value = rgb(color)
    b.inputs['Roughness'].default_value = 0.6
    b.inputs['Emission Color'].default_value = rgb(color)
    b.inputs['Emission Strength'].default_value = 0.35     # fluorescent line reads brighter than its surroundings
    pts = []
    n = 24
    for i in range(n + 1):
        u = i / n
        pts.append((x0 + (x1 - x0) * u, y, z - sag * 4 * u * (1 - u)))
    line = tube(name, pts, radius, m, col=col)
    line.parent = wall_root
    # flagging tape: short ribbons hanging from the line
    rng = random.Random(seed)
    tm, tnt, tb = new_mat(name + '_tape')
    tb.inputs['Base Color'].default_value = rgb(color)
    tb.inputs['Roughness'].default_value = 0.45
    tb.inputs['Emission Color'].default_value = rgb(color)
    tb.inputs['Emission Strength'].default_value = 0.25
    flags = []
    for k in range(n_flags):
        u = (k + 0.5 + rng.uniform(-.2, .2)) / n_flags
        fx = x0 + (x1 - x0) * u
        fz = z - sag * 4 * u * (1 - u)
        bm = bmesh.new()
        segs = 8
        Lr = rng.uniform(0.16, 0.24)
        wv = 0.028
        rows = []
        for s in range(segs + 1):
            zz = -Lr * s / segs
            rows.append((bm.verts.new((-wv / 2, 0, zz)), bm.verts.new((wv / 2, 0, zz))))
        for s in range(segs):
            bm.faces.new((rows[s][0], rows[s][1], rows[s + 1][1], rows[s + 1][0]))
        me = bpy.data.meshes.new(name + '_tape')
        bm.to_mesh(me)
        bm.free()
        me.materials.append(tm)
        o = bpy.data.objects.new(f'{name}_tape{k}', me)
        o.parent = wall_root
        o.location = (fx, y - 0.004, fz)
        link(o, col)
        base = [v.co.copy() for v in me.vertices]
        flags.append((o, base, rng.uniform(0, 6.28), Lr))
    return line, flags


def flutter(flags, t, wind=1.0):
    """Animate flagging tape: a travelling wave that grows toward the free end."""
    for o, base, ph, Lr in flags:
        me = o.data
        for v, b0 in zip(me.vertices, base):
            s = -b0.z / Lr           # 0 at the knot, 1 at the free end
            a = 0.055 * wind * s ** 1.4
            v.co.y = b0.y + a * math.sin(6.0 * t + ph - 5.0 * s) + 0.03 * wind * s
            v.co.x = b0.x + 0.6 * a * math.sin(4.3 * t + 1.7 * ph - 4.0 * s) + 0.05 * wind * s
            v.co.z = b0.z * (1 - 0.06 * wind * s)
        me.update()


def pointer_plate(name, wall_root, x, z, tex_path, col, length=0.80, h=0.16, y=-0.092):
    """Arrow-shaped enamel marker clipped to the gauge at height z, pointing at the scale."""
    bm = bmesh.new()
    pts = [(0, 0, 0), (0.07, 0, -h / 2), (length, 0, -h / 2), (length, 0, h / 2), (0.07, 0, h / 2)]
    vs = [bm.verts.new(p) for p in pts]
    f = bm.faces.new(vs)
    lay = bm.loops.layers.uv.new('UVMap')
    for lp in f.loops:
        lp[lay].uv = (lp.vert.co.x / length, (lp.vert.co.z + h / 2) / h)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    m, nt, b = new_mat(name + '_m')
    t = N(nt, 'ShaderNodeTexImage')
    t.image = img(tex_path)
    t.extension = 'EXTEND'
    L(nt, t.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.35
    me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    o.parent = wall_root
    o.location = (x, y, z)
    link(o, col)
    back = box(name + '_clip', (0.05, 0.02, 0.05), (0, 0, 0), simple_mat(name + '_clipm', (0.1, 0.1, 0.1), 0.5), col=col)
    back.parent = wall_root
    back.location = (x - 0.01, y + 0.012, z)
    return o
