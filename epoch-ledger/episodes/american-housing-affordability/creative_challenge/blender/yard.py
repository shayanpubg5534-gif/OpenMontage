"""The street, yard, planting and set dressing around the two walls
(direction A). Coordinates: +X right along the street, +Y toward the house,
Z up; the lot's front walk runs along X = 0."""
from ellib import *
import house
import walls

TEX = os.environ.get('EL_TEX', '/home/user/OpenMontage/projects/american-housing-affordability/creative_challenge/work/tex')
HOUSE_Y = 9.5
DRIVE = (4.9, 9.7)
STREET_Z = -0.15


def _variants(asset, key='', exclude=()):
    A = load_asset(asset)
    return [o for k, o in sorted(A.items()) if key in k and not any(e in k for e in exclude) and o.type == 'MESH']


def per_object_tint(mat, amount=0.12):
    """Multiply base colour by a small per-object random factor (slab to slab variation)."""
    nt = mat.node_tree
    b = nt.nodes['Principled BSDF']
    src = b.inputs['Base Color'].links[0].from_socket
    oi = N(nt, 'ShaderNodeObjectInfo')
    mr = N(nt, 'ShaderNodeMapRange')
    mr.inputs['To Min'].default_value = 1 - amount
    mr.inputs['To Max'].default_value = 1 + amount * 0.5
    L(nt, oi.outputs['Random'], mr.inputs['Value'])
    mx = N(nt, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY')
    mx.inputs['Factor'].default_value = 1.0
    L(nt, src, mx.inputs['A'])
    L(nt, mr.outputs[0], mx.inputs['B'])
    L(nt, mx.outputs['Result'], b.inputs['Base Color'])
    return mat


def slabs(name, x0, x1, y0, y1, nx, ny, mat, col, z=0.02, t=0.1, gap=0.009, seed=0, tilt=0.004):
    rng = random.Random(seed)
    dx, dy = (x1 - x0) / nx, (y1 - y0) / ny
    me = box_mesh(name, dx - gap, dy - gap, t, bevel=0.006, seg=2)
    me.materials.append(mat)
    out = []
    for i in range(nx):
        for j in range(ny):
            o = bpy.data.objects.new(f'{name}_{i}_{j}', me)
            o.location = (x0 + (i + 0.5) * dx, y0 + (j + 0.5) * dy, z - t / 2 + rng.uniform(-0.004, 0.003))
            o.rotation_euler = (rng.uniform(-tilt, tilt), rng.uniform(-tilt, tilt), 0)
            link(o, col)
            out.append(o)
    return out


def build(lite=False, year=1981):
    col = collection('site')
    out = {}
    # ------------------------------------------------------------ materials
    lawn_m = tex_mat('lawn', 'leafy_grass', size=2.3, tint=rgb('#47601f'), tint_fac=0.62, vary=0.22)
    lawn_far = tex_mat('lawn_far', 'leafy_grass', size=3.1, tint=rgb('#4f6624'), tint_fac=0.6, vary=0.3, rot=0.7)
    asphalt = tex_mat('asphalt', 'asphalt_02', size=3.4, val=0.82, vary=0.15)
    conc = per_object_tint(concrete_mat('conc_walk', '#b7b1a4'))
    conc_d = per_object_tint(concrete_mat('conc_drive', '#aaa498', stain=0.45))
    curb_m = concrete_mat('conc_curb', '#a59f93', stain=0.4)
    mulch = simple_mat('mulch', rgb('#32241a'), 0.95, bump_scale=70, bump=0.9, noise_col=0.7)
    wood = tex_mat('wood_post', 'rough_wood', size=0.7, sat=0.75, val=0.85)
    white = simple_mat('white_paint', rgb('#e9e5d8'), 0.5, bump_scale=30, bump=0.05)
    black = simple_mat('black_paint', (0.02, 0.02, 0.022), 0.4)
    metal = simple_mat('galv', (0.6, 0.6, 0.6), 0.4, 0.9)
    red = simple_mat('red_paint', rgb('#a3231c'), 0.45)

    # ------------------------------------------------------------ ground
    plane('ground_all', -90, -0.7, 90, 110, z=-0.03, mat=lawn_far, col=col)
    # the base under the planting strip stops at the driveway, so it does not cover the sloped apron
    plane('ground_strip_a', -90, -3.06, DRIVE[0] - 0.3, -0.6, z=-0.025, mat=lawn_far, col=col)
    plane('ground_strip_b', DRIVE[1] + 0.3, -3.06, 90, -0.6, z=-0.025, mat=lawn_far, col=col)
    plane('ground_strip_c', DRIVE[0] - 0.3, -1.9, DRIVE[1] + 0.3, -0.6, z=-0.025, mat=lawn_far, col=col)
    plane('ground_far', -90, -60, 90, -16, z=-0.05, mat=lawn_far, col=col)
    L1 = plane('lawn_L', -14.0, -0.6, -0.6, HOUSE_Y, z=0.0, mat=lawn_m, col=col, sub=3)
    L2 = plane('lawn_R', 0.6, -0.6, DRIVE[0], HOUSE_Y - 1.8, z=0.0, mat=lawn_m, col=col, sub=2)
    L3 = plane('lawn_RR', DRIVE[1], -0.6, 14.0, HOUSE_Y + 1.0, z=0.0, mat=lawn_m, col=col, sub=2)
    S1 = plane('strip_a', -40, -3.05, DRIVE[0] - 0.3, -1.9, z=0.0, mat=lawn_m, col=col, sub=2)
    S2 = plane('strip_b', DRIVE[1] + 0.3, -3.05, 40, -1.9, z=0.0, mat=lawn_m, col=col, sub=2)
    N1 = plane('lawn_NL', -45, -0.6, -14.0, 14, z=0.0, mat=lawn_far, col=col)
    N2 = plane('lawn_NR', 14.0, -0.6, 45, 14, z=0.0, mat=lawn_far, col=col)
    # street, gutter, curb
    plane('street', -90, -16, 90, -3.2, z=STREET_Z, mat=asphalt, col=col)
    box('gutter', (180, 0.45, 0.05), (0, -3.425, STREET_Z), curb_m, col=col)
    box('curb_a', (DRIVE[0] - 0.3 + 90, 0.16, 0.2), ((DRIVE[0] - 0.3 - 90) / 2, -3.12, -0.1), curb_m, bevel=0.02, col=col)
    box('curb_b', (90 - DRIVE[1] - 0.3, 0.16, 0.2), ((90 + DRIVE[1] + 0.3) / 2, -3.12, -0.1), curb_m, bevel=0.02, col=col)
    # curb returns up both sides of the driveway cut; the apron rises through them toward the sidewalk
    for nm, x in (('curb_ret_a', DRIVE[0] - 0.22), ('curb_ret_b', DRIVE[1] + 0.22)):
        box(nm, (0.16, 1.3, 0.2), (x, -2.55, -0.1), curb_m, bevel=0.02, col=col)
    # driveway apron (sloped) and driveway slabs
    ap_len = math.hypot(1.3, 0.17)
    box('apron', (DRIVE[1] - DRIVE[0] + 0.8, ap_len, 0.1), ((DRIVE[0] + DRIVE[1]) / 2, -2.55, -0.065 - 0.05), conc_d,
        rot=(math.atan2(0.17, 1.3), 0, 0), col=col)
    slabs('drive', DRIVE[0], DRIVE[1], -0.6, HOUSE_Y - 1.8, 2, 3, conc_d, col, seed=4, tilt=0.002)
    # sidewalk along the street, front walk to the stoop
    slabs('sidewalk', -40.5, 40.5, -1.9, -0.6, 54, 1, conc, col, seed=1)
    slabs('walk', -0.6, 0.6, -0.6, HOUSE_Y - 1.57, 1, 7, conc, col, seed=2)

    # ------------------------------------------------------------ house and neighbours
    out['house'] = house.build(origin=(0, HOUSE_Y, 0), lit=1.0 if year == 1981 else 1.0)
    if not lite:
        house.build(origin=(-26.5, HOUSE_Y + 1.2, 0), col=collection('house_NL'), seed=11, antenna=True,
                    palette=dict(siding='#b9a57a', trim='#efe9da', shutter='#4a2f23', door='#3b4a33', roof='#5a4a3c'))
        house.build(origin=(27.5, HOUSE_Y - 0.6, 0), col=collection('house_NR'), seed=17, antenna=False,
                    palette=dict(siding='#a9b0a1', trim='#ece7da', shutter='#33402f', door='#2f2f38', roof='#3f3b38'))
    # planting beds
    box('bed_L', (6.9, 1.1, 0.06), (-4.95, HOUSE_Y - 0.55, 0.02), mulch, bevel=0.02, col=col)
    box('bed_R', (3.2, 1.5, 0.06), (2.95, HOUSE_Y - 0.78, 0.02), mulch, bevel=0.02, col=col)

    # ------------------------------------------------------------ planting
    veg = collection('veg')
    out['sway'] = []          # (object, base rotation, amplitude, phase) for wind

    def put(src, loc, rz, sc, amp=0.004):
        o = place(src, loc, rz, sc, col=veg)
        out['sway'].append((o, tuple(o.rotation_euler), amp, random.random() * 6.28))
        return o
    rng = random.Random(7)
    sh = _variants('searsia_lucida')
    sb = _variants('shrub_02')
    for i, x in enumerate([-8.0, -6.6, -5.5, -2.9, -1.9]):
        s = sh[i % len(sh)]
        put(s, (x, HOUSE_Y - 0.55 + rng.uniform(-.1, .1), 0.04), rng.uniform(0, 6.28), rng.uniform(0.42, 0.56))
    for i, x in enumerate([-4.9, -4.0, -3.5]):
        put(sb[i % len(sb)], (x, HOUSE_Y - 0.6, 0.04), rng.uniform(0, 6.28), 0.3)
    for i, x in enumerate([1.9, 3.0, 4.0]):
        put(sh[(i + 3) % len(sh)], (x, HOUSE_Y - 0.7 + rng.uniform(-.2, .2), 0.04), rng.uniform(0, 6.28), rng.uniform(0.4, 0.5))
    gz = _variants('flower_gazania')
    for i in range(7):
        put(gz[i % len(gz)], (-1.55 + rng.uniform(-.25, .25), HOUSE_Y - 1.35 + rng.uniform(-.25, .25), 0.03), rng.uniform(0, 6.28), rng.uniform(0.8, 1.2), amp=0.02)
    if not lite:
        tree = _variants('tree_small_02')[0]
        itree = _variants('island_tree_02')[0]
        # young yard tree (staked) and a mature street tree that throws dappled light across the lawn
        sap_scale = 0.62 if year == 1981 else 1.55
        out['sapling'] = put(tree, (-9.6, 3.4, 0), 1.2, sap_scale, amp=0.006)
        out['stake'] = box('stake', (0.045, 0.045, 1.7), (-9.38, 3.36, 0.85), wood, col=veg)
        out['street_tree'] = put(tree, (11.6, -2.45, 0), 4.1, 1.5, amp=0.005)
        # tree line behind the houses
        for (x, y, sc, rz, src) in [] if os.environ.get('EL_NOTREE') else [(-19, 23, 2.6, 0.3, itree), (-9, 26, 2.3, 2.0, tree), (-1.5, 24, 3.0, 4.0, itree), (7, 27, 2.5, 5.1, tree),
                                    (15, 23, 2.8, 1.1, itree), (24, 26, 2.4, 3.3, tree), (-30, 25, 2.7, 0.9, tree), (33, 24, 3.0, 2.2, itree),
                                    (-40, 22, 2.5, 4.4, itree), (43, 26, 2.6, 5.5, tree), (-14, 31, 3.1, 1.7, tree), (19, 32, 3.2, 0.2, tree)]:
            put(src, (x, y, 0), rz, sc, amp=0.003)
        # lawn: mown turf scattered as instances, a few taller clumps and weeds where a mower misses
        turf = _variants('grass_bermuda_01', 'medium') + _variants('grass_bermuda_01', 'small')
        clump = _variants('grass_medium_01', 'tiny') + _variants('grass_medium_01', 'small')
        for i, (srf, dens) in enumerate([] if os.environ.get('EL_NOTURF') else [(L1, 330), (L2, 330), (S1, 260), (S2, 200), (L3, 160)]):
            scatter(f'turf{i}', srf, turf, dens, seed=i, scale=(0.75, 1.35), tilt=0.2)
        for i, srf in enumerate([L1, L2, S1]):
            scatter(f'clump{i}', srf, clump, 1.6, seed=40 + i, scale=(0.35, 0.6), tilt=0.1)
        dn = _variants('dandelion_01')
        scatter('dandelion', L1, dn, 0.12, seed=77, scale=(0.8, 1.2), tilt=0.1)
        scatter('dandelion2', S1, dn, 0.25, seed=78, scale=(0.8, 1.2), tilt=0.1)

    # ------------------------------------------------------------ set dressing
    props = collection('props')
    # curbside mailbox
    mx_, my_ = -1.75, -2.7
    box('mb_post', (0.09, 0.09, 1.1), (mx_, my_, 0.55), wood, bevel=0.004, col=props)
    box('mb_arm', (0.09, 0.5, 0.07), (mx_, my_ - 0.12, 1.07), wood, bevel=0.004, col=props)
    box('mb_body', (0.17, 0.48, 0.12), (mx_, my_ - 0.14, 1.165), metal, bevel=0.006, col=props)
    cyl('mb_top', 0.085, 0.48, (mx_, my_ - 0.14, 1.225), metal, rot=(math.pi / 2, 0, 0), col=props)
    box('mb_flag', (0.012, 0.2, 0.05), (mx_ + 0.095, my_ - 0.06, 1.3), red, col=props)
    # for-sale sign on a post and arm
    fx, fy = -7.4, 0.9
    box('fs_post', (0.09, 0.09, 1.95), (fx, fy, 0.975), white, bevel=0.004, col=props)
    box('fs_arm', (0.95, 0.07, 0.07), (fx + 0.43, fy, 1.86), white, bevel=0.004, col=props)
    m, nt, b = new_mat('fs_board')
    t = N(nt, 'ShaderNodeTexImage')
    t.image = img(TEX + '/for_sale.png')
    L(nt, t.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.4
    sign = bpy.data.objects.new('fs_sign', None)
    sign.location = (fx + 0.5, fy, 1.8)
    link(sign, props)
    for yy, flip in ((-0.012, False), (0.012, True)):
        pts = [(-0.38, yy, -0.62), (0.38, yy, -0.62), (0.38, yy, -0.1), (-0.38, yy, -0.1)]
        if flip:
            pts = [pts[1], pts[0], pts[3], pts[2]]
        q = quad('fs_face', pts, m, col=props)
        q.parent = sign
    bb = box('fs_core', (0.76, 0.02, 0.52), (0, 0, -0.36), white, col=props)
    bb.parent = sign
    for sxx in (-0.3, 0.3):
        c = cyl('fs_chain', 0.004, 0.1, (sxx, 0, -0.05), metal, verts=6, col=props)
        c.parent = sign
    sign.rotation_euler = (0, 0, math.radians(-12))
    out['sale_sign'] = sign
    if not lite:
        # fire hydrant, covered car, hose reel, pot on the stoop, mason's materials
        hy = load_asset('fire_hydrant')
        for k, o in hy.items():
            if 'aged' not in k:
                place(o, (-4.2 + o.location.x, -2.5 + o.location.y, o.location.z), 0.6, 1.0, col=props, rot=tuple(o.rotation_euler))
        car = load_asset('covered_car')
        for k, o in car.items():
            place(o, (7.5 + o.location.x, 4.4 + o.location.y, 0.02 + o.location.z), 0, 1.0, col=props, rot=tuple(o.rotation_euler))
        hose = load_asset('garden_hose_wall_mounted_01')
        for k, o in hose.items():
            place(o, (3.7 + o.location.x, HOUSE_Y - 0.03 + o.location.y, 0.95 + o.location.z), 0, 1.0, col=props, rot=tuple(o.rotation_euler))
        pot = load_asset('potted_plant_02')
        for k, o in pot.items():
            place(o, (-0.95 + o.location.x, HOUSE_Y - 0.95 + o.location.y, 0.26 + o.location.z), 0, 0.8, col=props, rot=tuple(o.rotation_euler))
        bag = _variants('cement_bag')[0]
        for i, (bx, by, bz, rz) in enumerate([(-5.25, 4.25, 0.0, 0.3), (-5.2, 4.3, 0.18, 0.5), (-5.9, 4.0, 0.0, 1.4)]):
            place(bag, (bx, by, bz), rz, 1.0, col=props)
    # utility poles and lines along the rear lot line
    pole_m = tex_mat('pole_wood', 'rough_wood', size=1.4, sat=0.6, val=0.55)
    wire_m = simple_mat('wire', (0.015, 0.015, 0.015), 0.5)
    tops = []
    for px in (-17.0, 13.0, 43.0, -47.0):
        py = 20.5
        cyl('pole', 0.15, 9.6, (px, py, 4.8), pole_m, verts=14, col=props, r2=0.1)
        box('pole_arm', (2.3, 0.1, 0.12), (px, py - 0.1, 8.9), pole_m, col=props)
        for dxx in (-1.0, 0.0, 1.0):
            cyl('pole_ins', 0.04, 0.14, (px + dxx, py - 0.1, 9.03), simple_mat('ins', (0.35, 0.25, 0.2), 0.2), verts=8, col=props)
        tops.append((px, py - 0.1, 9.1))
    tops.sort()
    for a, b_ in zip(tops[:-1], tops[1:]):
        for dxx in (-1.0, 0.0, 1.0):
            pts = []
            for i in range(21):
                u = i / 20
                pts.append((a[0] + dxx + (b_[0] - a[0]) * u, a[1], a[2] - 0.55 * 4 * u * (1 - u)))
            tube('wire', pts, 0.012, wire_m, col=props, res=2)
        pts = [(a[0] + (b_[0] - a[0]) * i / 20, a[1], 7.6 - 0.7 * 4 * (i / 20) * (1 - i / 20)) for i in range(21)]
        tube('wire_low', pts, 0.02, wire_m, col=props, res=2)
    return out
