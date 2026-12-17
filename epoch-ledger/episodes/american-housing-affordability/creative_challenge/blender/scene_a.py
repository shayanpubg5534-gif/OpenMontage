"""Direction A, "The front walk, 1981": two brick walls across a real front
walk, path traced. Builds the scene and renders stills or animation frames.

    python scene_a.py --still out.png --cam hero --res 2560 1440 --spp 256
    python scene_a.py --frames f0 f1 --out DIR --res 1920 1080 --spp 16
"""
import sys, os, argparse, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ellib import *
import walls
import yard as site_mod
import house
import people

TEX = os.environ.get('EL_TEX', '/home/user/OpenMontage/projects/american-housing-affordability/creative_challenge/work/tex')

SUN_ELEV, SUN_ROT = 14.0, 115.0
ENTRY_X, PAY_X, PAY_Y = -4.2, -1.3, 4.6
E81, E25 = 20, 27          # entry wall courses in 1981 and 2025
P81, P25 = 30, 20          # payment wall courses in 1981 and 2025


def build(lite=False, year=1981):
    S = bpy.context.scene
    sk, bg = sky(SUN_ELEV, SUN_ROT, strength=1.0)
    S.view_settings.exposure = -3.25
    S.view_settings.look = 'AgX - Medium High Contrast'
    st = site_mod.build(lite=lite, year=year)
    we = walls.Wall('entry', (ENTRY_X, 0.0, 0), E25, TEX + '/paint_entry.png', seed=1, build_from='left')
    wp = walls.Wall('pay', (PAY_X, PAY_Y, 0), P81, TEX + '/paint_pay.png', seed=2, build_from='right')
    we.set_state(E81 if year == 1981 else E25, 1.0)
    wp.set_state(P81 if year == 1981 else P25, 1.0)
    W = walls.W
    walls.gauge_post('g_entry', we.root, W - 0.2, TEX + '/gauge_years.png', we.col)
    walls.gauge_post('g_pay', wp.root, W - 0.2, TEX + '/gauge_pct.png', wp.col)
    wood = bpy.data.materials['g_entry_wood']
    for wl in (we, wp):
        p = box(wl.name + '_post_l', (0.07, 0.07, 2.58), (0, 0, 0), wood, bevel=0.004, col=wl.col)
        p.parent = wl.root
        p.location = (0.12, -0.045, 1.19)
    z_e25 = E25 * walls.P + walls.CAP
    z_p25 = P25 * walls.P + walls.CAP
    line_e, flags_e = walls.string_line('line_e', we.root, 0.12, W - 0.2, z_e25, we.col, seed=3)
    line_p, flags_p = walls.string_line('line_p', wp.root, 0.12, W - 0.2, z_p25, wp.col, seed=5, y=-0.1)
    gx = W - 0.2 + 0.075
    st['pointers'] = dict(
        e81=walls.pointer_plate('ptr_e81', we.root, gx, E81 * walls.P + walls.CAP, TEX + '/ptr_e81.png', we.col),
        e25=walls.pointer_plate('ptr_e25', we.root, gx, z_e25, TEX + '/ptr_e25.png', we.col),
        p81=walls.pointer_plate('ptr_p81', wp.root, gx, P81 * walls.P + walls.CAP, TEX + '/ptr_p81.png', wp.col),
        p25=walls.pointer_plate('ptr_p25', wp.root, gx, z_p25, TEX + '/ptr_p25.png', wp.col))
    st.update(entry=we, pay=wp, flags=flags_e + flags_p, lines=(line_e, line_p), sky=sk, bg=bg)
    # anchor points for 2D typography (world space)
    st['anchors'] = {
        'entry_top': (ENTRY_X + 1.7, 0.0, E81 * walls.P + walls.CAP),
        'entry_top25': (ENTRY_X + 1.7, 0.0, z_e25),
        'entry_line': (ENTRY_X + 1.2, -0.1, z_e25),
        'pay_top': (PAY_X + 3.6, PAY_Y, P81 * walls.P + walls.CAP),
        'pay_top25': (PAY_X + 3.6, PAY_Y, z_p25),
        'pay_line': (PAY_X + 4.3, PAY_Y - 0.1, z_p25),
        'door': (0.0, site_mod.HOUSE_Y, 2.4),
        'entry_l': (ENTRY_X, 0.0, E81 * walls.P + walls.CAP), 'entry_r': (ENTRY_X + W, 0.0, E81 * walls.P + walls.CAP),
        'entry_base_l': (ENTRY_X, 0.0, 0.0), 'entry_base_r': (ENTRY_X + W, 0.0, 0.0),
        'pay_l': (PAY_X, PAY_Y, P81 * walls.P + walls.CAP), 'pay_r': (PAY_X + W, PAY_Y, P81 * walls.P + walls.CAP),
        'pay_base_l': (PAY_X, PAY_Y, 0.0), 'pay_base_r': (PAY_X + W, PAY_Y, 0.0),
        'ptr_e81': (ENTRY_X + gx + 0.80, -0.09, E81 * walls.P + walls.CAP), 'ptr_e25': (ENTRY_X + gx + 0.80, -0.09, z_e25),
        'ptr_p81': (PAY_X + gx + 0.80, PAY_Y - 0.09, P81 * walls.P + walls.CAP), 'ptr_p25': (PAY_X + gx + 0.80, PAY_Y - 0.09, z_p25),
    }
    # the buyers: unseen, but their evening shadows reach into frame
    st['couple'] = people.couple((9.3, -6.9, yard_street_z()), math.radians(40))
    setup_comp(S)
    return st


def yard_street_z():
    return site_mod.STREET_Z


def setup_comp(S, haze=0.22):
    """Depth haze and a faint glow, done in Blender's compositor so every
    frame gets the same treatment."""
    vl = S.view_layers[0]
    vl.use_pass_mist = True
    S.world.mist_settings.start = 14.0
    S.world.mist_settings.depth = 150.0
    S.world.mist_settings.falloff = 'QUADRATIC'
    S.use_nodes = True
    nt = S.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    rl = nt.nodes.new('CompositorNodeRLayers')
    mx = nt.nodes.new('CompositorNodeMixRGB')
    mx.blend_type = 'MIX'
    mx.inputs[2].default_value = (1.0, 0.78, 0.55, 1)
    mul = nt.nodes.new('CompositorNodeMath')
    mul.operation = 'MULTIPLY'
    mul.inputs[1].default_value = haze
    gl = nt.nodes.new('CompositorNodeGlare')
    gl.glare_type = 'FOG_GLOW'
    gl.quality = 'MEDIUM'
    gl.threshold = 3.0
    gl.size = 7
    gl.mix = -0.85
    out = nt.nodes.new('CompositorNodeComposite')
    nt.links.new(rl.outputs['Mist'], mul.inputs[0])
    nt.links.new(mul.outputs[0], mx.inputs[0])
    nt.links.new(rl.outputs['Image'], mx.inputs[1])
    nt.links.new(mx.outputs[0], gl.inputs[0])
    nt.links.new(gl.outputs[0], out.inputs[0])


CAMS = {
    # name: (location, target, lens, fstop)
    'hero': ((9.8, -13.6, 1.95), (0.5, 3.3, 1.5), 50, 4.0),
    'hero_b': ((7.2, -13.2, 2.3), (0.4, 3.2, 1.25), 45, 4.0),
    'pov': ((0.15, -4.4, 1.58), (0.2, 6.0, 1.25), 32, 5.6),
    'wide': ((13.0, -15.0, 3.2), (0.0, 4.0, 1.4), 40, 5.6),
    'main': ((12.2, -14.8, 2.9), (0.7, 3.6, 1.45), 46, 4.0),
    'top': ((2.0, -6.0, 22.0), (0.0, 4.0, 0.0), 35, None),
}


def make_cam(name):
    loc, tgt, lens, fstop = CAMS[name]
    return camera('cam_' + name, loc, tgt, lens=lens, fstop=fstop)


def project(S, cam, pts):
    from bpy_extras.object_utils import world_to_camera_view
    bpy.context.view_layer.update()
    out = {}
    for k, p in pts.items():
        v = world_to_camera_view(S, cam, Vector(p))
        out[k] = (v.x, 1 - v.y, v.z)
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--still')
    ap.add_argument('--cam', default='hero')
    ap.add_argument('--res', nargs=2, type=int, default=[1280, 720])
    ap.add_argument('--spp', type=int, default=32)
    ap.add_argument('--lite', action='store_true')
    ap.add_argument('--year', type=int, default=1981)
    a = ap.parse_args(sys.argv[1:])
    t0 = time.time()
    S = reset(spp=a.spp, res=tuple(a.res))
    st = build(lite=a.lite, year=a.year)
    print('BUILD %.1fs objects=%d' % (time.time() - t0, len(bpy.data.objects)), flush=True)
    for cn in a.cam.split(','):
        cam = make_cam(cn)
        S.camera = cam
        path = a.still if ',' not in a.cam else a.still.replace('.png', f'_{cn}.png')
        t1 = time.time()
        render(path, cam)
        json.dump(project(S, cam, st['anchors']), open(path.replace('.png', '.json'), 'w'), indent=1)
        print('RENDER %s %.1fs' % (cn, time.time() - t1), flush=True)
