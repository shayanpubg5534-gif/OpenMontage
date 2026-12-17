"""A circa-1981 American ranch house, modelled board by board for direction A.

Illustrative only: a generic period house, not a real address. Lap siding,
three-tab shingles, aluminium-era windows with shutters, a projecting
front-gable garage, stoop with a wrought-iron post, gutters, a roof antenna.
Front faces -Y. All dimensions in metres.
"""
from ellib import *

TILT = -0.075          # lap of each siding board
EXPO = 0.118           # siding exposure (about 4 5/8 in)
PITCH = 4 / 12.0


def siding(name, p0, p1, z0, z1, mat, openings=(), ztop=None, col=None, board_t=0.013):
    """Lap siding on the wall from p0 to p1 (left to right seen from outside).
    openings: (s0, s1, z0, z1) holes in wall coordinates.
    ztop(s): optional upper limit for gables."""
    p0 = Vector((p0[0], p0[1], 0))
    p1 = Vector((p1[0], p1[1], 0))
    Lw = (p1 - p0).length
    u = (p1 - p0).normalized()
    n = Vector((u.y, -u.x, 0))
    rz = math.atan2(u.y, u.x)
    items = []
    z = z0
    r = 0
    rng = random.Random(hash(name) & 0xffff)
    while z < z1 - 1e-4:
        h = min(EXPO, z1 - z)
        zc = z + h / 2
        if ztop is None:
            spans = [(0.0, Lw)]
        else:
            # span where the gable is higher than the board centre
            xs = [i * Lw / 200 for i in range(201)]
            ok = [x for x in xs if ztop(x) >= zc]
            spans = [(min(ok), max(ok))] if ok else []
        for (a, b_) in spans:
            cuts = [(a, b_)]
            for (s0, s1, oz0, oz1) in openings:
                if zc > oz0 and zc < oz1:
                    nc = []
                    for (c0, c1) in cuts:
                        if s1 <= c0 or s0 >= c1:
                            nc.append((c0, c1))
                        else:
                            if s0 > c0:
                                nc.append((c0, s0))
                            if s1 < c1:
                                nc.append((s1, c1))
                    cuts = nc
            for (c0, c1) in cuts:
                # real boards come in lengths; break long runs with butt joints
                x = c0
                while x < c1 - 1e-4:
                    seg = min(c1 - x, rng.uniform(2.6, 4.8)) if (c1 - c0) > 4.9 else (c1 - x)
                    if c1 - (x + seg) < 0.5:
                        seg = c1 - x
                    cx = x + seg / 2
                    c = p0 + u * cx + n * (board_t * 0.5 + 0.004)
                    items.append((c.x, c.y, zc, seg - 0.0015, board_t, h + 0.022, rz, TILT))
                    x += seg
        z += EXPO
        r += 1
    return boxes(name, items, mat, col=col)


def shingles(name, O, a, s, La, Ls, mat, col=None, expo=0.142, tabw=0.305, clip=None, seed=1):
    """Three-tab shingles on a roof plane. O: eave start point on the roof
    surface, a: unit vector along the eave, s: unit vector up the slope."""
    a = Vector(a).normalized()
    s = Vector(s).normalized()
    nrm = a.cross(s).normalized()
    if nrm.z < 0:
        nrm = -nrm
    rng = random.Random(seed)
    items = []
    rows = int(Ls / expo)
    for r in range(rows):
        off = (r % 2) * 0.5 * tabw + ((r // 2) % 2) * 0.17 * tabw
        n_t = int(La / tabw) + 2
        for i in range(-1, n_t):
            x0 = i * tabw + off
            x1 = x0 + tabw - 0.006
            x0c, x1c = max(x0, 0.0), min(x1, La)
            if x1c - x0c < 0.03:
                continue
            c = Vector(O) + a * ((x0c + x1c) / 2) + s * ((r + 0.5) * expo) + nrm * (0.006 + rng.uniform(0, 0.0015))
            if clip and not clip(c):
                continue
            M = frame(c, a, s, nrm) @ Euler((-0.05 + rng.uniform(-.006, .006), rng.uniform(-.004, .004), rng.uniform(-.004, .004))).to_matrix().to_4x4()
            items.append((M, (x1c - x0c, expo + 0.035, 0.0065)))
    return boxes_m(name, items, mat, col=col)


def roof_slab(name, O, a, s, La, Ls, mat, col=None, t=0.06):
    a = Vector(a).normalized()
    s = Vector(s).normalized()
    nrm = a.cross(s).normalized()
    if nrm.z < 0:
        nrm = -nrm
    c = Vector(O) + a * (La / 2) + s * (Ls / 2) - nrm * (t / 2)
    return boxes_m(name, [(frame(c, a, s, nrm), (La, Ls, t))], mat, col=col)


def window(name, p0, u, s_c, sill, w, h, mats, col=None, kind='slider', shutters=True, lit=0.0, curtains=True):
    """Window on a wall whose base line starts at p0 with unit direction u."""
    u = Vector((u[0], u[1], 0)).normalized()
    n = Vector((u.y, -u.x, 0))
    rz = math.atan2(u.y, u.x)
    P0 = Vector((p0[0], p0[1], 0))

    def at(s, d, z):
        v = P0 + u * s + n * d
        return (v.x, v.y, z)
    trim, glassm, dark, shut, curtain = mats['trim'], mats['glass'], mats['dark'], mats['shutter'], mats['curtain']
    items = []
    cw = 0.085
    # casing
    items.append((*at(s_c, 0.018, sill + h + cw / 2), w + 2 * cw, 0.03, cw, rz))
    items.append((*at(s_c - w / 2 - cw / 2, 0.018, sill + h / 2), cw, 0.03, h, rz))
    items.append((*at(s_c + w / 2 + cw / 2, 0.018, sill + h / 2), cw, 0.03, h, rz))
    items.append((*at(s_c, 0.03, sill - 0.025), w + 2 * cw + 0.05, 0.07, 0.05, rz))       # sill
    items.append((*at(s_c, 0.012, sill - 0.085), w + 2 * cw, 0.02, 0.07, rz))             # apron
    # sash frame
    fw = 0.045
    items.append((*at(s_c, -0.02, sill + h - fw / 2), w, 0.05, fw, rz))
    items.append((*at(s_c, -0.02, sill + fw / 2), w, 0.05, fw, rz))
    items.append((*at(s_c - w / 2 + fw / 2, -0.02, sill + h / 2), fw, 0.05, h, rz))
    items.append((*at(s_c + w / 2 - fw / 2, -0.02, sill + h / 2), fw, 0.05, h, rz))
    if kind == 'picture':
        for sx in (-w * 0.27, w * 0.27):
            items.append((*at(s_c + sx, -0.02, sill + h / 2), fw, 0.05, h, rz))
        for sx in (-w * 0.385, w * 0.385):
            items.append((*at(s_c + sx, -0.025, sill + h * 0.5), w * 0.23 - fw, 0.04, 0.035, rz))
    elif kind == 'slider':
        items.append((*at(s_c, -0.02, sill + h / 2), fw, 0.05, h, rz))
    elif kind == 'hung':
        items.append((*at(s_c, -0.025, sill + h * 0.5), w, 0.04, 0.04, rz))
    boxes(name + '_trim', items, trim, bevel=0.003, col=col)
    # glass
    g0, g1 = at(s_c - w / 2, -0.035, sill), at(s_c + w / 2, -0.035, sill)
    quad(name + '_glass', [g0, g1, (g1[0], g1[1], sill + h), (g0[0], g0[1], sill + h)], glassm, col=col)
    # room behind: dark box, curtains, optional lamp glow
    depth = 0.9
    c = at(s_c, -depth / 2 - 0.06, sill + h / 2)
    rm = boxes(name + '_room', [(*c, w + 0.3, depth, h + 0.3, rz)], dark, col=col)
    # flip normals inward is unnecessary for a dark diffuse box; open the street side
    bm = bmesh.new()
    bm.from_mesh(rm.data)
    front = min(bm.faces, key=lambda f: (Vector(f.calc_center_median()) - Vector(at(s_c, 0, sill + h / 2))).length)
    bmesh.ops.delete(bm, geom=[front], context='FACES')
    bm.to_mesh(rm.data)
    bm.free()
    if curtains:
        # sheer panel across the opening: lets light through, hides the dark room
        s0, s1 = at(s_c - w / 2, -0.07, sill), at(s_c + w / 2, -0.07, sill)
        quad(name + '_sheer', [s0, s1, (s1[0], s1[1], sill + h), (s0[0], s0[1], sill + h)], mats['sheer'], col=col)
        cit = []
        folds = 9
        for side in (-1, 1):
            for k in range(folds):
                cx = s_c + side * (w / 2 - 0.05 - k * (w * 0.2 / folds))
                cit.append((*at(cx, -0.09 - 0.012 * (k % 2), sill + h / 2), w * 0.2 / folds + 0.004, 0.012, h, rz))
        boxes(name + '_curt', cit, curtain, col=col)
        # valance
        boxes(name + '_val', [(*at(s_c, -0.085, sill + h - 0.11), w, 0.03, 0.22, rz)], curtain, col=col)
    if lit > 0:
        lm = emit_mat(name + '_lamp', (1.0, 0.62, 0.28), lit)
        lc = at(s_c + w * 0.18, -0.55, sill + h * 0.42)
        o = cyl(name + '_shade', 0.13, 0.2, lc, lm, verts=16, col=col, r2=0.09)
        o.visible_shadow = False
    if shutters:
        sw = min(0.36, w * 0.28)
        for side in (-1, 1):
            sc = s_c + side * (w / 2 + cw + sw / 2 + 0.01)
            sit = []
            sit.append((*at(sc - sw / 2 + 0.025, 0.022, sill + h / 2), 0.05, 0.028, h + 0.06, rz))
            sit.append((*at(sc + sw / 2 - 0.025, 0.022, sill + h / 2), 0.05, 0.028, h + 0.06, rz))
            for zz in (sill - 0.005, sill + h / 2, sill + h + 0.005):
                sit.append((*at(sc, 0.022, zz), sw, 0.028, 0.06, rz))
            nl = int((h - 0.1) / 0.034)
            for k in range(nl):
                zz = sill + 0.05 + (k + 0.5) * (h - 0.1) / nl
                if abs(zz - (sill + h / 2)) < 0.04:
                    continue
                sit.append((*at(sc, 0.016, zz), sw - 0.09, 0.008, 0.036, rz, -0.6))
            boxes(f'{name}_shut{side}', sit, shut, col=col)


def build(origin=(0, 9.5, 0), col=None, palette=None, detail=True, mirror=False, lit=0.0, seed=5, antenna=True):
    """Builds the house with its front wall at origin.y. Returns a dict of key objects."""
    ox, oy, oz = origin
    col = col or collection('house')
    pal = dict(siding='#7f909a', trim='#e7e1d2', shutter='#2c3640', door='#6a231d', roof='#4b423b',
               garage='#e2dccd', found='#8f8b82')
    if palette:
        pal.update(palette)
    NOISE = os.environ.get('EL_TEX', '/home/user/OpenMontage/projects/american-housing-affordability/creative_challenge/work/tex') + '/noise_pack.png'

    def painted(name, hexc, rough=0.55, grain=40.0, bump=0.12, dirt=0.25):
        """Painted wood: slight grain relief and uneven weathering from the noise pack."""
        m, nt, b = new_mat(name)
        tc = N(nt, 'ShaderNodeTexCoord')
        mp = N(nt, 'ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (0.35, 0.35, 0.35 * 6)
        L(nt, tc.outputs['Object'], mp.inputs['Vector'])
        t = N(nt, 'ShaderNodeTexImage')
        t.image = img(NOISE, True)
        t.projection = 'BOX'
        t.projection_blend = 0.2
        L(nt, mp.outputs['Vector'], t.inputs['Vector'])
        sp = N(nt, 'ShaderNodeSeparateColor')
        L(nt, t.outputs['Color'], sp.inputs[0])
        cr = N(nt, 'ShaderNodeValToRGB')
        cr.color_ramp.elements[0].position = 0.2
        cr.color_ramp.elements[0].color = (1 - dirt, 1 - dirt, 1 - dirt * 1.1, 1)
        cr.color_ramp.elements[1].position = 0.75
        cr.color_ramp.elements[1].color = (1.04, 1.04, 1.04, 1)
        L(nt, sp.outputs[0], cr.inputs['Fac'])
        mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
        mx.inputs['Factor'].default_value = 1.0
        mx.inputs['A'].default_value = rgb(hexc)
        L(nt, cr.outputs['Color'], mx.inputs['B'])
        L(nt, mx.outputs['Result'], b.inputs['Base Color'])
        b.inputs['Roughness'].default_value = rough
        mp2 = N(nt, 'ShaderNodeMapping')
        mp2.inputs['Scale'].default_value = (1.2, grain, grain)
        L(nt, tc.outputs['Object'], mp2.inputs['Vector'])
        t2 = N(nt, 'ShaderNodeTexImage')
        t2.image = img(NOISE, True)
        t2.projection = 'BOX'
        L(nt, mp2.outputs['Vector'], t2.inputs['Vector'])
        sp2 = N(nt, 'ShaderNodeSeparateColor')
        L(nt, t2.outputs['Color'], sp2.inputs[0])
        bp = N(nt, 'ShaderNodeBump', Strength=bump, Distance=0.002)
        L(nt, sp2.outputs[1], bp.inputs['Height'])
        L(nt, bp.outputs['Normal'], b.inputs['Normal'])
        return m

    M = dict(
        siding=painted('h_siding', pal['siding'], 0.6, dirt=0.22),
        trim=painted('h_trim', pal['trim'], 0.5, dirt=0.15),
        shutter=painted('h_shutter', pal['shutter'], 0.5, dirt=0.1),
        door=painted('h_door', pal['door'], 0.38, dirt=0.1),
        garage=painted('h_garage', pal['garage'], 0.5, dirt=0.18),
        glass=glass_mat('h_glass'),
        dark=simple_mat('h_dark', (0.035, 0.03, 0.028), 0.9),
        curtain=simple_mat('h_curtain', rgb('#d8cdb6'), 0.85),
        sheer=sheer_mat('h_sheer'),
        metal=simple_mat('h_metal', (0.78, 0.78, 0.76), 0.35, 0.9),
        iron=simple_mat('h_iron', (0.02, 0.02, 0.022), 0.45, 0.6),
        brass=simple_mat('h_brass', rgb('#b08a3c'), 0.3, 1.0),
        gutter=painted('h_gutter', pal['trim'], 0.4, dirt=0.2),
    )
    M['found'] = tex_mat('h_found', 'concrete_pavement', size=2.0, tint=rgb(pal['found']), tint_fac=0.5)
    # roof: granular shingle surface
    rm, nt, b = new_mat('h_roof')
    tc = N(nt, 'ShaderNodeTexCoord')
    mp = N(nt, 'ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1.7, 1.7, 1.7)
    L(nt, tc.outputs['Object'], mp.inputs['Vector'])
    t = N(nt, 'ShaderNodeTexImage')
    t.image = img(NOISE, True)
    t.projection = 'BOX'
    L(nt, mp.outputs['Vector'], t.inputs['Vector'])
    sp = N(nt, 'ShaderNodeSeparateColor')
    L(nt, t.outputs['Color'], sp.inputs[0])
    cr = N(nt, 'ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position = 0.15
    cr.color_ramp.elements[0].color = rgb('#33302c')
    cr.color_ramp.elements[1].position = 0.85
    cr.color_ramp.elements[1].color = rgb(pal['roof'])
    e = cr.color_ramp.elements.new(0.55)
    e.color = rgb('#5a4d42')
    L(nt, sp.outputs[0], cr.inputs['Fac'])
    mp2 = N(nt, 'ShaderNodeMapping')
    mp2.inputs['Scale'].default_value = (22, 22, 22)
    L(nt, tc.outputs['Object'], mp2.inputs['Vector'])
    t2 = N(nt, 'ShaderNodeTexImage')
    t2.image = img(NOISE, True)
    t2.projection = 'BOX'
    L(nt, mp2.outputs['Vector'], t2.inputs['Vector'])
    sp2 = N(nt, 'ShaderNodeSeparateColor')
    L(nt, t2.outputs['Color'], sp2.inputs[0])
    cr2 = N(nt, 'ShaderNodeValToRGB')
    cr2.color_ramp.elements[0].position = 0.25
    cr2.color_ramp.elements[0].color = (0.7, 0.7, 0.7, 1)
    cr2.color_ramp.elements[1].position = 0.8
    cr2.color_ramp.elements[1].color = (1.15, 1.15, 1.15, 1)
    L(nt, sp2.outputs[1], cr2.inputs['Fac'])
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 1.0
    L(nt, cr.outputs['Color'], mx.inputs['A'])
    L(nt, cr2.outputs['Color'], mx.inputs['B'])
    L(nt, mx.outputs['Result'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.92
    bp = N(nt, 'ShaderNodeBump', Strength=0.7, Distance=0.003)
    L(nt, sp2.outputs[1], bp.inputs['Height'])
    L(nt, bp.outputs['Normal'], b.inputs['Normal'])
    M['roof'] = rm

    # ---------------- plan
    X0, X1 = -8.4, 4.6           # main wing
    GX0, GX1 = 4.6, 10.0         # garage wing
    GY = -1.8                    # garage front, relative to main front
    DEPTH = 8.0
    WALL = 2.75
    F = 0.28                     # foundation height showing
    sx = -1.0 if mirror else 1.0

    def X(x):
        return ox + sx * x

    def Y(y):
        return oy + y

    def seg(xa, xb):
        """wall base points left-to-right as seen from the street"""
        a, b_ = (X(xa), X(xb))
        return (min(a, b_), max(a, b_))

    # ---------------- shells (block light, give the walls thickness)
    box('h_shell_main', (X1 - X0, DEPTH, WALL), (X((X0 + X1) / 2), Y(DEPTH / 2 + 0.02), WALL / 2), M['dark'], col=col)
    box('h_shell_gar', (GX1 - GX0, DEPTH + abs(GY) - 0.04, WALL), (X((GX0 + GX1) / 2), Y((DEPTH + GY) / 2 + 0.02), WALL / 2), M['dark'], col=col)
    # foundation
    box('h_found_main', (X1 - X0 + 0.02, 0.1, F), (X((X0 + X1) / 2), Y(-0.01), F / 2), M['found'], col=col)
    box('h_found_gar', (GX1 - GX0 + 0.02, 0.1, F * 0.5), (X((GX0 + GX1) / 2), Y(GY - 0.01), F * 0.25), M['found'], col=col)
    box('h_found_gside', (0.1, abs(GY), F), (X(GX0) - sx * 0.01, Y(GY / 2), F / 2), M['found'], col=col)

    # ---------------- openings on the main front wall (s measured from the wall's left end)
    a, b_ = seg(X0, X1)
    Lm = b_ - a

    def sm(x):                      # plan x -> wall coordinate
        return X(x) - a
    door_x, door_w, door_h = 0.0, 0.92, 2.04
    wins = [(-4.3, 0.72, 2.5, 1.42, 'picture'), (-7.1, 1.0, 1.3, 1.1, 'slider'), (2.6, 1.05, 1.2, 1.05, 'slider')]
    opens = [(sm(door_x) - door_w / 2 - 0.09, sm(door_x) + door_w / 2 + 0.09, F, F + door_h + 0.09)]
    for (wx, sill, w, h, k) in wins:
        opens.append((sm(wx) - w / 2 - 0.085, sm(wx) + w / 2 + 0.085, sill - 0.12, sill + h + 0.085))
    siding('h_sid_main', (a, Y(0)), (b_, Y(0)), F, WALL, M['siding'], openings=opens, col=col)
    for i, (wx, sill, w, h, k) in enumerate(wins):
        window(f'h_win{i}', (a, Y(0)), (1, 0), sm(wx), sill, w, h, M, col=col, kind=k, lit=lit if i == 0 else 0.0)
    # corner boards and frieze
    tr = []
    for xx in (X0, X1):
        tr.append((X(xx) + sx * (0.05 if xx == X0 else -0.05), Y(-0.02), (F + WALL) / 2, 0.1, 0.03, WALL - F))
    tr.append((X((X0 + X1) / 2), Y(-0.022), WALL - 0.07, X1 - X0, 0.028, 0.14))
    boxes('h_trim_main', tr, M['trim'], bevel=0.003, col=col)

    # ---------------- gable end wall (left) and the garage's outer side wall
    def end_top(s):
        return WALL + (DEPTH / 2 - abs(s - DEPTH / 2)) * PITCH + 0.03
    siding('h_sid_endL', (X(X0), Y(DEPTH)), (X(X0), Y(0)), F, WALL + DEPTH / 2 * PITCH + 0.1, M['siding'], ztop=end_top, col=col,
           openings=[(DEPTH - 2.6 - 0.69, DEPTH - 2.6 + 0.69, 1.0 - 0.12, 2.1 + 0.085)])
    window('h_win_end', (X(X0), Y(DEPTH)), (0, -1), DEPTH - 2.6, 1.0, 1.2, 1.1, M, col=col, kind='slider')
    gw_s, gw_sill, gw_w, gw_h = 3.4, 1.22, 0.9, 0.72       # small garage side window
    siding('h_sid_gout', (X(GX1), Y(GY)), (X(GX1), Y(DEPTH)), F * 0.5, WALL, M['siding'], col=col,
           openings=[(gw_s - gw_w / 2 - 0.085, gw_s + gw_w / 2 + 0.085, gw_sill - 0.12, gw_sill + gw_h + 0.085)])
    window('h_win_gar', (X(GX1), Y(GY)), (0, 1), gw_s, gw_sill, gw_w, gw_h, M, col=col, kind='slider', shutters=False)
    # corner board, electric meter with its service conduit, foundation strip on the garage side
    boxes('h_gside_trim', [
        (X(GX1) + 0.012, Y(GY) + 0.05, (F * 0.5 + WALL) / 2, 0.03, 0.1, WALL - F * 0.5),
        (X(GX1) + 0.012, Y(DEPTH) - 0.05, (F * 0.5 + WALL) / 2, 0.03, 0.1, WALL - F * 0.5),
    ], M['trim'], bevel=0.003, col=col)
    boxes('h_gside_meter', [
        (X(GX1) + 0.07, Y(GY) + 1.35, 1.45, 0.11, 0.26, 0.38),
        (X(GX1) + 0.05, Y(GY) + 1.35, 2.2, 0.045, 0.045, 1.1),
        (X(GX1) + 0.05, Y(GY) + 1.35, 0.85, 0.035, 0.035, 0.85),
    ], M['found'], bevel=0.008, col=col)
    box('h_found_gout', (0.1, DEPTH - GY, F * 0.5), (X(GX1) + 0.01, Y((DEPTH + GY) / 2), F * 0.25), M['found'], col=col)
    for sgn, ya, yb in ((1, -0.5, DEPTH / 2), (-1, DEPTH + 0.5, DEPTH / 2)):
        c0 = Vector((X(X0) - 0.46, Y(ya), WALL - 0.5 * PITCH + 0.0))
        c1 = Vector((X(X0) - 0.46, Y(yb), WALL + DEPTH / 2 * PITCH + 0.02))
        d = c1 - c0
        ang = math.atan2(d.z, abs(d.y))
        box(f'h_rakeL{sgn}', (0.028, d.length + 0.06, 0.17), (c0 + c1) / 2, M['trim'], bevel=0.003, rot=(ang * sgn, 0, 0), col=col)

    # ---------------- front door: six-panel slab, casing, threshold, hardware
    dx = X(door_x)
    dz = F
    it = [(dx, Y(-0.03), dz + door_h / 2, door_w, 0.045, door_h)]
    for (px, pz, pw, ph) in [(-0.2, 1.62, 0.3, 0.52), (0.2, 1.62, 0.3, 0.52), (-0.2, 0.98, 0.3, 0.56), (0.2, 0.98, 0.3, 0.56), (-0.2, 0.36, 0.3, 0.46), (0.2, 0.36, 0.3, 0.46)]:
        it.append((dx + px, Y(-0.056), dz + pz, pw, 0.02, ph))
    boxes('h_door', it, M['door'], bevel=0.006, col=col)
    cz = []
    cz.append((dx, Y(-0.02), dz + door_h + 0.045, door_w + 0.2, 0.035, 0.1))
    for side in (-1, 1):
        cz.append((dx + side * (door_w / 2 + 0.05), Y(-0.02), dz + door_h / 2, 0.1, 0.035, door_h))
    boxes('h_door_casing', cz, M['trim'], bevel=0.003, col=col)
    box('h_thresh', (door_w + 0.2, 0.14, 0.03), (dx, Y(-0.06), dz + 0.005), M['metal'], col=col)
    cyl('h_knob', 0.03, 0.05, (dx + sx * 0.36, Y(-0.085), dz + 0.98), M['brass'], rot=(math.pi / 2, 0, 0), col=col)
    cyl('h_dead', 0.022, 0.03, (dx + sx * 0.36, Y(-0.07), dz + 1.12), M['brass'], rot=(math.pi / 2, 0, 0), col=col)
    box('h_knocker', (0.06, 0.02, 0.12), (dx, Y(-0.07), dz + 1.5), M['brass'], bevel=0.004, col=col)
    # doorbell and house number plate
    box('h_bell', (0.03, 0.012, 0.07), (dx + sx * (door_w / 2 + 0.2), Y(-0.022), dz + 1.2), M['trim'], col=col)

    # porch light (lantern) beside the door
    lx = dx - sx * (door_w / 2 + 0.33)
    box('h_lamp_plate', (0.1, 0.02, 0.16), (lx, Y(-0.03), dz + 1.78), M['iron'], col=col)
    box('h_lamp_body', (0.13, 0.13, 0.2), (lx, Y(-0.12), dz + 1.78), glass_mat('h_lampglass', (1, 0.9, 0.7), 0.25), col=col)
    box('h_lamp_cap', (0.17, 0.17, 0.03), (lx, Y(-0.12), dz + 1.9), M['iron'], col=col)
    box('h_lamp_base', (0.15, 0.15, 0.02), (lx, Y(-0.12), dz + 1.675), M['iron'], col=col)
    bulb = cyl('h_bulb', 0.028, 0.08, (lx, Y(-0.12), dz + 1.78), emit_mat('h_bulb', (1.0, 0.72, 0.38), 60.0 if lit > 0 else 2.0), verts=12, col=col)

    # ---------------- stoop, steps, post, railing
    st = tex_mat('h_stoop', 'concrete_pavement', size=2.4, val=1.05)
    box('h_stoop', (2.5, 1.25, F - 0.02), (dx - sx * 0.05, Y(-0.625), (F - 0.02) / 2), st, bevel=0.012, col=col)
    box('h_step', (2.5, 0.32, (F - 0.02) / 2), (dx - sx * 0.05, Y(-1.25 - 0.16), (F - 0.02) / 4), st, bevel=0.012, col=col)
    # wrought-iron post and railing on the open (left) side
    px = dx - sx * 1.2
    post_items = []
    for (ddx, ddy) in ((-.03, -.03), (.03, -.03), (-.03, .03), (.03, .03)):
        post_items.append((px + ddx, Y(-1.13) + ddy, F + (2.28 - F) / 2, 0.014, 0.014, 2.28 - F))
    for k in range(9):
        zz = F + 0.25 + k * 0.22
        post_items.append((px, Y(-1.13), zz, 0.085, 0.085, 0.01))
    rail = []
    for zz in (F + 0.85, F + 0.12):
        rail.append((px, Y(-0.58), zz, 0.03, 1.1, 0.022))
    for k in range(9):
        rail.append((px, Y(-0.1 - k * 0.12), F + 0.485, 0.012, 0.012, 0.73))
    boxes('h_post', post_items + rail, M['iron'], col=col)

    # ---------------- porch roof beam (the eave extends over the stoop)
    eave_over = 0.5
    porch_out = 1.2
    # ---------------- main roof
    z_at = lambda y: WALL + (y) * PITCH        # roof surface height above the wall line (y measured into the house)
    ridge_y = DEPTH / 2
    ridge_z = WALL + ridge_y * PITCH
    sl = Vector((0, 1, PITCH)).normalized()
    Ls_front = math.hypot(ridge_y + eave_over, (ridge_y + eave_over) * PITCH)
    xa, xb = seg(X0 - 0.45, X1 + 0.02)
    O = (xa, Y(-eave_over), WALL - eave_over * PITCH + 0.07)
    roof_slab('h_roof_f', O, (1, 0, 0), sl, xb - xa, Ls_front, M['dark'], col=col)
    shingles('h_shing_f', O, (1, 0, 0), sl, xb - xa, Ls_front + 0.05, M['roof'], col=col, seed=seed)
    slb = Vector((0, -1, PITCH)).normalized()
    Ob = (xa, Y(DEPTH + eave_over), WALL - eave_over * PITCH + 0.07)
    roof_slab('h_roof_b', Ob, (1, 0, 0), slb, xb - xa, Ls_front, M['roof'], col=col)
    # porch extension: same slope continued down over the stoop
    pxa, pxb = seg(-1.45, 1.5)
    Op = (pxa, Y(-porch_out), WALL - porch_out * PITCH + 0.07)
    Lp = math.hypot(porch_out - eave_over, (porch_out - eave_over) * PITCH) + 0.02
    roof_slab('h_roof_p', Op, (1, 0, 0), sl, pxb - pxa, Lp, M['dark'], col=col, t=0.09)
    shingles('h_shing_p', Op, (1, 0, 0), sl, pxb - pxa, Lp, M['roof'], col=col, seed=seed + 1)
    # porch soffit and beam
    box('h_porch_beam', (pxb - pxa, 0.09, 0.16), ((pxa + pxb) / 2, Y(-porch_out + 0.06), WALL - porch_out * PITCH - 0.045), M['trim'], bevel=0.004, col=col)
    # ridge cap
    rc = []
    n_rc = int((xb - xa) / 0.2)
    for i in range(n_rc):
        rc.append((xa + (i + 0.5) * (xb - xa) / n_rc, Y(ridge_y), ridge_z + 0.085, 0.215, 0.3, 0.018))
    boxes('h_ridge', rc, M['roof'], col=col)
    # fascia, gutter, downspouts
    fz = WALL - eave_over * PITCH + 0.01
    box('h_fascia', (xb - xa, 0.025, 0.16), ((xa + xb) / 2, Y(-eave_over - 0.01), fz - 0.03), M['trim'], bevel=0.003, col=col)
    box('h_soffit', (xb - xa, eave_over, 0.015), ((xa + xb) / 2, Y(-eave_over / 2), WALL - eave_over * PITCH - 0.02), M['trim'], col=col)
    gx0, gx1 = seg(X0 - 0.45, -1.5)
    gz = fz - 0.035
    g = []
    g.append(((gx0 + gx1) / 2, Y(-eave_over - 0.075), gz - 0.035, gx1 - gx0, 0.1, 0.008))
    g.append(((gx0 + gx1) / 2, Y(-eave_over - 0.125), gz, gx1 - gx0, 0.008, 0.085))
    g.append(((gx0 + gx1) / 2, Y(-eave_over - 0.027), gz, gx1 - gx0, 0.008, 0.085))
    dsx = X(X0) + sx * 0.12
    g.append((dsx, Y(-0.055), (gz - 0.1 + 0.3) / 2, 0.075, 0.055, gz - 0.1 - 0.3))
    g.append((dsx, Y(-eave_over / 2 - 0.07), gz - 0.12, 0.07, eave_over - 0.02, 0.055))
    g.append((dsx, Y(-0.14), 0.27, 0.07, 0.22, 0.055))
    boxes('h_gutter', g, M['gutter'], bevel=0.003, col=col)
    # gable-end rake on the visible (left) end
    # plumbing vents and antenna
    cyl('h_vent1', 0.04, 0.4, (X(-2.2), Y(ridge_y - 1.2), z_at(ridge_y - 1.2) + 0.2), M['metal'], col=col)
    cyl('h_vent2', 0.05, 0.3, (X(2.1), Y(ridge_y - 0.6), z_at(ridge_y - 0.6) + 0.15), M['metal'], col=col)
    if antenna:
        ax_, ay_ = X(-5.6), Y(ridge_y)
        an = [(ax_, ay_, ridge_z + 1.3, 0.03, 0.03, 2.6)]
        an.append((ax_, ay_, ridge_z + 2.45, 1.7, 0.02, 0.02))
        for k in range(9):
            ex = ax_ - 0.8 + k * 0.2
            an.append((ex, ay_, ridge_z + 2.45, 0.008, 1.3 - k * 0.1, 0.008))
        an.append((ax_ + 0.2, ay_, ridge_z + 2.05, 0.9, 0.012, 0.012))
        for k in range(4):
            an.append((ax_ - 0.2 + k * 0.27, ay_, ridge_z + 2.05, 0.008, 0.5, 0.008))
        boxes('h_antenna', an, M['metal'], col=col)

    # ---------------- garage wing
    ga, gb = seg(GX0, GX1)
    Lg = gb - ga
    gcx = (ga + gb) / 2
    gd_w, gd_h = 4.88, 2.13
    gop = [(Lg / 2 - gd_w / 2 - 0.1, Lg / 2 + gd_w / 2 + 0.1, 0.0, gd_h + 0.1)]
    gpk = WALL + (Lg / 2) * PITCH

    def gz_top(s):
        return WALL + (Lg / 2 - abs(s - Lg / 2)) * PITCH + 0.02
    siding('h_sid_gar', (ga, Y(GY)), (gb, Y(GY)), F * 0.5, gpk + 0.1, M['siding'], openings=gop + [(Lg / 2 - 0.3, Lg / 2 + 0.3, WALL + 0.25, WALL + 0.75)], ztop=gz_top, col=col)
    # gable vent
    gv = [(gcx, Y(GY - 0.02), WALL + 0.5, 0.62, 0.03, 0.06), (gcx, Y(GY - 0.02), WALL + 0.25 + 0.03, 0.62, 0.03, 0.06), (gcx, Y(GY - 0.02), WALL + 0.75 - 0.03, 0.62, 0.03, 0.06)]
    for side in (-1, 1):
        gv.append((gcx + side * 0.29, Y(GY - 0.02), WALL + 0.5, 0.05, 0.03, 0.5))
    for k in range(10):
        gv.append((gcx, Y(GY - 0.012), WALL + 0.3 + k * 0.044, 0.54, 0.008, 0.046, 0, -0.6))
    boxes('h_gvent', gv, M['trim'], col=col)
    box('h_gvent_back', (0.56, 0.01, 0.46), (gcx, Y(GY + 0.005), WALL + 0.5), M['dark'], col=col)
    # garage side wall facing the stoop (left side of the wing)
    side_a = (X(GX0), Y(0)) if not mirror else (X(GX0), Y(GY))
    side_b = (X(GX0), Y(GY)) if not mirror else (X(GX0), Y(0))
    siding('h_sid_gside', side_a, side_b, F, WALL, M['siding'], col=col)
    # garage corner boards and door casing
    gt = []
    for xx in (ga + 0.05, gb - 0.05):
        gt.append((xx, Y(GY - 0.02), (WALL) / 2 + 0.07, 0.1, 0.03, WALL - 0.14))
    gt.append((gcx, Y(GY - 0.02), gd_h + 0.06, gd_w + 0.24, 0.035, 0.12))
    for side in (-1, 1):
        gt.append((gcx + side * (gd_w / 2 + 0.06), Y(GY - 0.02), gd_h / 2, 0.12, 0.035, gd_h))
    boxes('h_trim_gar', gt, M['trim'], bevel=0.003, col=col)
    # sectional door: four sections of eight raised panels
    gd = [(gcx, Y(GY + 0.03), gd_h / 2, gd_w, 0.04, gd_h)]
    for r in range(4):
        zz = (r + 0.5) * gd_h / 4
        gd.append((gcx, Y(GY + 0.012), (r) * gd_h / 4 + 0.004, gd_w, 0.012, 0.008))
        for c in range(8):
            cx = gcx - gd_w / 2 + (c + 0.5) * gd_w / 8
            gd.append((cx, Y(GY + 0.004), zz, gd_w / 8 - 0.12, 0.018, gd_h / 4 - 0.14))
    boxes('h_gdoor', gd, M['garage'], bevel=0.004, col=col)
    box('h_ghandle', (0.16, 0.03, 0.03), (gcx, Y(GY - 0.02), 0.55), M['metal'], col=col)
    # garage roof: front-facing gable, ridge along Y
    g_over = 0.4
    ridge_gz = WALL + (Lg / 2) * PITCH
    Lsg = math.hypot(Lg / 2 + g_over, (Lg / 2 + g_over) * PITCH)
    y_front = Y(GY - 0.45)
    y_len = abs(GY) + 0.45 + ridge_y + 0.3
    for side, tag in ((1, 'l'), (-1, 'r')):
        ex = ga - g_over if side == 1 else gb + g_over
        slg = Vector((side, 0, PITCH)).normalized()
        Og = (ex, y_front, WALL - g_over * PITCH + 0.07)
        if side == 1:
            roof_slab('h_groof_' + tag, Og, (0, 1, 0), slg, y_len, Lsg, M['dark'], col=col)
            shingles('h_gshing_' + tag, Og, (0, 1, 0), slg, y_len, Lsg + 0.03, M['roof'], col=col, seed=seed + 3)
        else:
            Og2 = (ex, y_front + y_len, WALL - g_over * PITCH + 0.07)
            roof_slab('h_groof_' + tag, Og2, (0, -1, 0), slg, y_len, Lsg, M['dark'], col=col)
            shingles('h_gshing_' + tag, Og2, (0, -1, 0), slg, y_len, Lsg + 0.03, M['roof'], col=col, seed=seed + 4)
    rcg = []
    n_rc = int(y_len / 0.2)
    for i in range(n_rc):
        rcg.append((gcx, y_front + (i + 0.5) * y_len / n_rc, ridge_gz + 0.085, 0.3, 0.215, 0.018))
    boxes('h_gridge', rcg, M['roof'], col=col)
    # rake boards on the front gable
    for side in (-1, 1):
        c0 = Vector((gcx + side * (Lg / 2 + g_over), y_front - 0.012, WALL - g_over * PITCH + 0.0))
        c1 = Vector((gcx, y_front - 0.012, ridge_gz + 0.02))
        mid = (c0 + c1) / 2
        d = (c1 - c0)
        ang = math.atan2(d.z, d.x)
        o = box(f'h_rake{side}', (d.length + 0.06, 0.028, 0.17), mid, M['trim'], bevel=0.003, rot=(0, -ang, 0), col=col)
    # carriage lights beside the garage door
    for side in (-1, 1):
        cxg = gcx + side * (gd_w / 2 + 0.3)
        box(f'h_glamp{side}', (0.11, 0.1, 0.19), (cxg, Y(GY - 0.08), 1.85), glass_mat(f'h_glg{side}', (1, 0.9, 0.7), 0.3), col=col)
        box(f'h_glampc{side}', (0.15, 0.14, 0.03), (cxg, Y(GY - 0.08), 1.96), M['iron'], col=col)
        cyl(f'h_gbulb{side}', 0.025, 0.07, (cxg, Y(GY - 0.08), 1.85), emit_mat(f'h_gb{side}', (1.0, 0.72, 0.38), 40.0 if lit > 0 else 1.5), verts=10, col=col)
    return dict(col=col, mats=M, door=(dx, Y(0)), garage_x=(ga, gb), garage_y=Y(GY), bulb=bulb)
