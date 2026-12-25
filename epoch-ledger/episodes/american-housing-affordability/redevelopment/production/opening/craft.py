"""Physical objects for the light table (Section A, December 2026): the glass, paper, ink, brass and steel.

Shared by the opening's table shots (table_shots.py, seen from straight above), the down-payment clock (clock.py,
filmed low over the glass) and chapter 1's low table (ch1/lowtable.py). Builder D's overhead blueprint can use the
same glass: see "The glass" below.

The light table is glass lit from below: a diffuser with a little cloud in it, a hot core under the lamp that falls
off towards the frame, the lamp's tubes faintly showing through, a polished edge that pipes light and glows (a little
green, as float glass does), a wooden frame in shadow, dust and fingerprints that catch the light, and the room
reflected in the glass: a window on the left whose sheen slides as the camera moves, stronger at grazing angles
(Fresnel). Things that stand on the glass (pins, the stamp, the clock's bezel and dome, flip tabs, houses, bundles)
are lit by that glass from below and by the dim room from above; metal and glass reflect the same room.

Everything is drawn with Skia. Flat things are drawn under the camera's homography of the table plane, twice: what
they let through of the lamp below (T) and what they give back of the light above (C). Standing things are drawn
into their own layer with their own light (meshes with a colour per vertex, or flat cards under the homography of
their own plane) and laid over the table.

    The glass (any camera that sees the table plane):
        Glass(glass_rect).draw_through(c) / draw_over(c)    diffuser, dust, fingerprints, frame (table coordinates)
        Glass.light(T, C, cov, cam, look)                   lamp x fall-off x what the table lets through, the light
                                                            from above, the glowing edge, the sheen of the room
    LowTable(W, H).render(f, t, cam, flat, standing, look) -> uint8 frame (bloom, film curve, grain, depth of field)
"""
import math
import os
import sys

import numpy as np
import skia
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
RD = os.path.dirname(PROD)
for _p in (RD, PROD, HERE):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import lightbox as lb                      # noqa: E402
import rd                                  # noqa: E402

ss, ramp, lerp, clamp, eout, ein = lb.ss, lb.ramp, lb.lerp, lb.clamp, lb.eout, lb.ein

# ---- colour -------------------------------------------------------------------------------------------------------
_cv = np.arange(256, dtype=np.float64) / 255.0
SRGB = np.where(_cv <= 0.04045, _cv / 12.92, ((_cv + 0.055) / 1.055) ** 2.4).astype(np.float32)   # 8 bit -> linear


def enc(v):
    """Linear 0..1 -> sRGB-encoded 0..1."""
    v = min(max(float(v), 0.0), 1.0)
    return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055


def enc_np(v):
    v = np.clip(v, 0.0, 1.0)
    return np.where(v <= 0.0031308, 12.92 * v, 1.055 * np.power(v, 1 / 2.4) - 0.055)


def lin4(r, g, b, a=1.0):
    """A Skia colour from linear light."""
    return skia.Color4f(enc(r), enc(g), enc(b), a)


def s4(rgb255, a=1.0):
    """A Skia colour from sRGB 0..255."""
    return skia.Color4f(rgb255[0] / 255.0, rgb255[1] / 255.0, rgb255[2] / 255.0, a)


def fill(color4f, blend=None, aa=True):
    p = skia.Paint(AntiAlias=aa)
    p.setColor4f(color4f)
    if blend is not None:
        p.setBlendMode(blend)
    return p


def stroke(color4f, width, cap=None):
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=width)
    p.setColor4f(color4f)
    if cap is not None:
        p.setStrokeCap(cap)
    return p


def soft(color4f, sigma):
    p = fill(color4f)
    if sigma > 0.05:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, sigma))
    return p


def mixc(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def poly(pts, close=True):
    p = skia.Path()
    for i, (x, y) in enumerate(pts):
        p.moveTo(float(x), float(y)) if i == 0 else p.lineTo(float(x), float(y))
    if close:
        p.close()
    return p


def read_lin(surface):
    """(linear rgb, alpha) of a surface. RGB is premultiplied as Skia keeps it."""
    a = surface.toarray(colorType=skia.kRGBA_8888_ColorType)
    return SRGB[a[..., :3]], a[..., 3].astype(np.float32) * np.float32(1 / 255.0)


# ---- the light of the eras (linear) ---------------------------------------------------------------------------------
LAMP_NEUTRAL = (1.00, 0.90, 0.76)
ERA = {'neutral': LAMP_NEUTRAL,
       '1970': (1.00, 0.78, 0.40),
       '1981': (1.00, 0.62, 0.30),
       '2025': (0.46, 0.92, 0.90)}
INK = {'1970': (122, 104, 20), '1981': (190, 92, 18), '2025': (10, 118, 120), 'neutral': (40, 36, 32)}


def era_lamp(mix):
    """mix: [(era, weight), ...] -> linear rgb of the lamp."""
    tot = sum(w for _, w in mix) or 1.0
    out = [0.0, 0.0, 0.0]
    for e, w in mix:
        for i in range(3):
            out[i] += ERA[e][i] * w / tot
    return tuple(out)


# =====================================================================================================================
# Cameras
# =====================================================================================================================
class Cam:
    """A pinhole camera. E eye, r right, u up, f forward (unit vectors), F focal length in pixels."""

    def __init__(self, W, H, E, r, u, f, F, cy=None):
        self.W, self.H = W, H
        self.cy = H / 2.0 if cy is None else float(cy)   # principal point row (H / 2 unless the frame is lifted)
        self.E = np.asarray(E, np.float64)
        self.r, self.u, self.f = (np.asarray(v, np.float64) for v in (r, u, f))
        self.F = float(F)
        self.Hm = self._plane_h(np.zeros(3), np.array((1.0, 0, 0)), np.array((0, 1.0, 0)))
        self.Hi = np.linalg.inv(self.Hm)

    @classmethod
    def look(cls, W, H, eye, target, lens, target_z=0.0):
        """The low camera of clock.py: eye (x, y, z), looking at (tx, ty, target_z); lens in frame widths."""
        E = np.array(eye, np.float64)
        f = np.array((target[0], target[1], target_z)) - E
        f /= np.linalg.norm(f)
        r = np.cross(np.array((0.0, 0.0, 1.0)), f)
        r /= np.linalg.norm(r)
        u = np.cross(f, r)
        return cls(W, H, E, r, u, f, lens * W)

    def lifted(self, s, dy=0.0):
        """The same view drawn smaller by s about the top edge and moved up by dy frame heights: a scene point at screen
        row y lands on s * y - dy * H (columns scale about the centre). Clears the caption band without a new camera."""
        return Cam(self.W, self.H, self.E, self.r, self.u, self.f, self.F * s, cy=s * self.cy - dy * self.H)

    @classmethod
    def overhead(cls, W, H, cx, cy, zpx, hfov=40.0):
        """Straight down at the table: (x, y) -> (W/2 + zpx (x - cx), H/2 + zpx (y - cy)); y runs down the screen."""
        F = W / (2.0 * math.tan(math.radians(hfov) / 2))
        Dz = F / zpx
        return cls(W, H, (cx, cy, Dz), (1.0, 0, 0), (0, -1.0, 0), (0, 0, -1.0), F)

    def _plane_h(self, O, U, V):
        F, W2, H2 = self.F, self.W / 2.0, self.cy
        r, u, f = self.r, self.u, self.f
        d = O - self.E
        return np.array([[F * (r @ U) + W2 * (f @ U), F * (r @ V) + W2 * (f @ V), F * (r @ d) + W2 * (f @ d)],
                         [-F * (u @ U) + H2 * (f @ U), -F * (u @ V) + H2 * (f @ V), -F * (u @ d) + H2 * (f @ d)],
                         [f @ U, f @ V, f @ d]])

    @staticmethod
    def _sk(h):
        h = h / h[2, 2]
        m = skia.Matrix()
        m.setAll(*[float(v) for v in h.ravel()])
        return m

    def matrix(self):
        """Table coordinates (z = 0) -> screen."""
        return self._sk(self.Hm)

    def plane_matrix(self, O, U, V):
        """Local (a, b) -> screen for the 3D point O + a U + b V."""
        return self._sk(self._plane_h(np.asarray(O, np.float64), np.asarray(U, np.float64), np.asarray(V, np.float64)))

    def proj(self, x, y, z=0.0):
        d = np.array((x, y, z), np.float64) - self.E
        zc = d @ self.f
        return self.W / 2.0 + self.F * (d @ self.r) / zc, self.cy - self.F * (d @ self.u) / zc, zc

    def proj_np(self, P):
        d = np.asarray(P, np.float64) - self.E
        zc = d @ self.f
        zc = np.where(np.abs(zc) < 1e-6, 1e-6, zc)
        return np.stack([self.W / 2.0 + self.F * (d @ self.r) / zc, self.cy - self.F * (d @ self.u) / zc], -1), zc

    def plane(self, step=1):
        """Table coordinates and distance along the lens axis of every pixel (sampled every `step` pixels)."""
        ys, xs = np.mgrid[0:self.H:step, 0:self.W:step].astype(np.float64)
        xs += 0.5 * step
        ys += 0.5 * step
        Hi = self.Hi
        q0 = Hi[0, 0] * xs + Hi[0, 1] * ys + Hi[0, 2]
        q1 = Hi[1, 0] * xs + Hi[1, 1] * ys + Hi[1, 2]
        q2 = Hi[2, 0] * xs + Hi[2, 1] * ys + Hi[2, 2]
        ok = q2 > 1e-9
        q2s = np.where(ok, q2, 1.0)
        X, Y = q0 / q2s, q1 / q2s
        Z = self.f[0] * (X - self.E[0]) + self.f[1] * (Y - self.E[1]) + self.f[2] * (0 - self.E[2])
        far = ~ok | (Z > 9000) | (Z < 0)
        Z = np.where(far, 9000.0, Z)
        return X.astype(np.float32), Y.astype(np.float32), Z.astype(np.float32), far

    def mm_per_px(self, depth):
        return depth / self.F


# =====================================================================================================================
# The room, as metal and glass see it
# =====================================================================================================================
class Env:
    """What a ray from a point sees: the lit glass below, the dark wooden frame, the dim room and one window.

    glass: (x0, y0, x1, y1) of the lit glass; glow(X, Y) -> (N, 3) linear radiance of the glass seen from above.
    Units are the table's (mm on the low table); `unit` scales the room for other units. win_at places the window:
    (axis, position, (a0, a1), (b0, b1), panes) with axis 'y' (a wall facing the table: a = x, b = height) or
    'z' (a skylight: a = x, b = y). The default is a tall four-pane window in the wall behind and to the left."""

    WIN = ('y', -2700.0, (-2300.0, -250.0), (650.0, 2250.0), (-1270.0, 1450.0))

    def __init__(self, glass, glow, unit=1.0, window=1.0, room=(0.010, 0.008, 0.006), win_rgb=(1.0, 0.93, 0.82), win_at=None):
        self.glass, self.glow, self.k = glass, glow, unit
        self.win = window
        self.room = np.asarray(room, np.float32)
        self.win_rgb = np.asarray(win_rgb, np.float32)
        self.win_at = win_at or self.WIN

    def radiance(self, P, D):
        P = np.asarray(P, np.float64)
        D = np.asarray(D, np.float64)
        out = np.zeros((len(P), 3), np.float32)
        k = self.k
        down = D[:, 2] < -1e-4
        if down.any():
            s = -P[down, 2] / D[down, 2]
            X = P[down, 0] + s * D[down, 0]
            Y = P[down, 1] + s * D[down, 1]
            g = self.glass
            inside = (X > g[0]) & (X < g[2]) & (Y > g[1]) & (Y < g[3])
            rad = np.zeros((len(X), 3), np.float32)
            if inside.any():
                rad[inside] = self.glow(X[inside].astype(np.float32), Y[inside].astype(np.float32))
            rad[~inside] = self.room * 1.6
            out[down] = rad
        up = ~down
        if up.any():
            Du = D[up]
            Pu = P[up]
            r = np.tile(self.room, (len(Du), 1))
            r += (np.clip(Du[:, 2], 0, 1) ** 2)[:, None] * self.room * 1.5          # the ceiling a little lighter
            if self.win > 0:
                ax, pos, (a0, a1), (b0, b1), bars = self.win_at
                i = 1 if ax == 'y' else 2
                ia, ib = (0, 2) if ax == 'y' else (0, 1)
                pos *= k
                ok = (Du[:, i] * (pos - Pu[:, i])) > 1e-6
                if ok.any():
                    s = (pos - Pu[ok, i]) / Du[ok, i]
                    ha = Pu[ok, ia] + s * Du[ok, ia]
                    hb = Pu[ok, ib] + s * Du[ok, ib]
                    e = 160.0 * k
                    a = np.clip((ha - a0 * k + e) / (2 * e), 0, 1) * np.clip((a1 * k - ha + e) / (2 * e), 0, 1)
                    a *= np.clip((hb - b0 * k + e) / (2 * e), 0, 1) * np.clip((b1 * k - hb + e) / (2 * e), 0, 1)
                    if bars:
                        a *= 1.0 - 0.85 * np.exp(-((ha - bars[0] * k) / (26 * k)) ** 2) - 0.85 * np.exp(-((hb - bars[1] * k) / (26 * k)) ** 2)
                    r[ok] += np.clip(a, 0, 1)[:, None] * self.win_rgb * np.float32(self.win)
            out[up] = r
        return out


def reflect(D, N):
    return D - 2.0 * np.sum(D * N, axis=1, keepdims=True) * N


def schlick(cos, f0):
    c = np.clip(1.0 - cos, 0.0, 1.0)
    return f0 + (1.0 - f0) * c ** 5


class Mat:
    """A material. kind: 'metal' (brass, steel), 'gloss' (lacquer, polished wood: diffuse with a clear coat),
    'matte' (paper, rubber), 'glass' (only what it reflects; the alpha is its reflectance)."""

    def __init__(self, kind, rgb, rough=0.0, coat=0.04, tex=None):
        self.kind, self.rgb, self.rough, self.coat, self.tex = kind, np.asarray(rgb, np.float32), rough, coat, tex


BRASS = Mat('metal', (0.94, 0.70, 0.34), rough=0.10)
BRASS_DULL = Mat('metal', (0.80, 0.58, 0.28), rough=0.22)
STEEL = Mat('metal', (0.66, 0.66, 0.68), rough=0.06)
WALNUT = Mat('gloss', (0.30, 0.15, 0.075), coat=0.06)
WALNUT_DARK = Mat('gloss', (0.085, 0.045, 0.025), coat=0.05)
MAPLE = Mat('gloss', (0.50, 0.33, 0.17), coat=0.035)
RUBBER = Mat('matte', (0.42, 0.04, 0.03))
BLACK_LACQUER = Mat('gloss', (0.012, 0.011, 0.010), coat=0.05)
GLASS = Mat('glass', (1.0, 1.0, 1.0))
_JIT = np.array([[0.0, 0.0, 0.0], [1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0]], np.float64)


class Light:
    """The light of a moment: the room (env), the light from above (key: direction towards it and colour), and the
    lamp's glow under the glass for things standing on it."""

    def __init__(self, env, key_dir=(-0.62, -0.30, 0.72), key_rgb=(0.30, 0.25, 0.19), room=(0.020, 0.017, 0.013)):
        self.env = env
        k = np.asarray(key_dir, np.float64)
        self.key_dir = k / np.linalg.norm(k)
        self.key_rgb = np.asarray(key_rgb, np.float32)
        self.room = np.asarray(room, np.float32)


def shade(mat, P, N, E, light, albedo=None):
    """Radiance (N, 3) linear and alpha (N,) of points P with normals N seen from the eye E."""
    V = E[None, :] - P
    V /= np.linalg.norm(V, axis=1, keepdims=True) + 1e-9
    cosv = np.clip(np.sum(N * V, axis=1), 0.0, 1.0)
    D = -V
    R = reflect(D, N)
    env = light.env
    if mat.kind == 'metal':
        if mat.rough > 0:
            acc = np.zeros((len(P), 3), np.float32)
            t1 = np.cross(R, np.array((0.0, 0.0, 1.0)))
            t1 /= np.linalg.norm(t1, axis=1, keepdims=True) + 1e-9
            t2 = np.cross(R, t1)
            for j in _JIT:
                Rj = R + mat.rough * (j[0] * t1 + j[1] * t2)
                Rj /= np.linalg.norm(Rj, axis=1, keepdims=True)
                acc += env.radiance(P + N * 0.5, Rj)
            rad = acc / len(_JIT)
        else:
            rad = env.radiance(P + N * 0.5, R)
        F = mat.rgb[None, :] + (1 - mat.rgb[None, :]) * ((1 - cosv) ** 5)[:, None]
        return (rad * F).astype(np.float32), np.ones(len(P), np.float32)
    if mat.kind == 'glass':
        F = schlick(cosv, 0.045)
        rad = env.radiance(P + N * 0.5, R)
        return (rad * F[:, None]).astype(np.float32), np.clip(F * 1.0, 0, 1).astype(np.float32)
    alb = mat.rgb[None, :] if albedo is None else albedo
    nk = np.clip(N @ light.key_dir, 0.0, 1.0)
    # the glass below: a surface facing down sees all of it, one facing up none
    Pg = P.copy()
    Pg[:, 2] = 0.0
    glow = env.glow(Pg[:, 0].astype(np.float32), Pg[:, 1].astype(np.float32)) if len(P) else np.zeros((0, 3), np.float32)
    gl = env.glass
    ing = (P[:, 0] > gl[0]) & (P[:, 0] < gl[2]) & (P[:, 1] > gl[1]) & (P[:, 1] < gl[3])
    glow = glow * ing[:, None]
    seen = np.clip(0.5 - 0.5 * N[:, 2], 0.0, 1.0)
    irr = light.key_rgb[None, :] * nk[:, None] + glow * (0.55 * seen)[:, None] + light.room[None, :] * (0.6 + 0.4 * N[:, 2:3].clip(0, 1))
    rad = alb * irr
    if mat.kind == 'gloss':
        F = schlick(cosv, mat.coat)
        rad = rad * (1 - F[:, None]) + env.radiance(P + N * 0.5, R) * F[:, None]
    return rad.astype(np.float32), np.ones(len(P), np.float32)


# =====================================================================================================================
# Meshes
# =====================================================================================================================
class Mesh:
    def __init__(self, V, N, T, mat, smooth=True, convex=True):
        self.V, self.N, self.T, self.mat, self.smooth, self.convex = V, N, T, mat, smooth, convex

    def moved(self, R=None, t=(0, 0, 0), s=1.0):
        V = self.V * s
        N = self.N
        if R is not None:
            V = V @ R.T
            N = N @ R.T
        return Mesh(V + np.asarray(t, np.float64), N, self.T, self.mat, self.smooth, self.convex)


def rot_z(deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])


def rot_x(deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return np.array([[1.0, 0, 0], [0, c, -s], [0, s, c]])


def rot_y(deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1.0, 0], [-s, 0, c]])


def lathe(profile, seg, mat, a0=0.0, a1=360.0, convex=True):
    """Turned shape about the z axis. profile: [(radius, z), ...] from bottom to top. Smooth normals from the profile."""
    pr = np.asarray(profile, np.float64)
    n = len(pr)
    # profile normals (2D, outward): perpendicular to the tangent
    tang = np.zeros_like(pr)
    tang[1:-1] = pr[2:] - pr[:-2]
    tang[0] = pr[1] - pr[0]
    tang[-1] = pr[-1] - pr[-2]
    tang /= np.linalg.norm(tang, axis=1, keepdims=True) + 1e-12
    nr, nz = tang[:, 1], -tang[:, 0]
    full = abs(a1 - a0) >= 359.999
    m = seg if full else seg + 1
    ang = np.radians(a0 + (a1 - a0) * np.arange(m) / seg)
    ca, sa = np.cos(ang), np.sin(ang)
    V = np.zeros((n, m, 3))
    N = np.zeros((n, m, 3))
    V[:, :, 0] = pr[:, 0:1] * ca[None, :]
    V[:, :, 1] = pr[:, 0:1] * sa[None, :]
    V[:, :, 2] = pr[:, 1:2]
    N[:, :, 0] = nr[:, None] * ca[None, :]
    N[:, :, 1] = nr[:, None] * sa[None, :]
    N[:, :, 2] = nz[:, None]
    tris = []
    for i in range(n - 1):
        for j in range(seg):
            j2 = (j + 1) % m if full else j + 1
            a, b, c, d = i * m + j, i * m + j2, (i + 1) * m + j2, (i + 1) * m + j
            tris.append((a, b, c))
            tris.append((a, c, d))
    return Mesh(V.reshape(-1, 3), N.reshape(-1, 3), np.asarray(tris, np.int64), mat, True, convex)


def box(x0, y0, z0, x1, y1, z1, mat, bevel=0.0):
    """A box with flat faces (vertices are not shared). bevel: a chamfer on the top edges."""
    faces = []
    b = bevel
    top = [(x0 + b, y0 + b, z1), (x1 - b, y0 + b, z1), (x1 - b, y1 - b, z1), (x0 + b, y1 - b, z1)]
    faces.append((top, (0, 0, 1)))
    zt = z1 - b
    faces.append(([(x0, y1, z0), (x1, y1, z0), (x1, y1, zt), (x0, y1, zt)], (0, 1, 0)))
    faces.append(([(x1, y0, z0), (x0, y0, z0), (x0, y0, zt), (x1, y0, zt)], (0, -1, 0)))
    faces.append(([(x1, y1, z0), (x1, y0, z0), (x1, y0, zt), (x1, y1, zt)], (1, 0, 0)))
    faces.append(([(x0, y0, z0), (x0, y1, z0), (x0, y1, zt), (x0, y0, zt)], (-1, 0, 0)))
    if b > 0:
        s = 0.7071
        faces.append(([(x0, y1, zt), (x1, y1, zt), (x1 - b, y1 - b, z1), (x0 + b, y1 - b, z1)], (0, s, s)))
        faces.append(([(x1, y0, zt), (x0, y0, zt), (x0 + b, y0 + b, z1), (x1 - b, y0 + b, z1)], (0, -s, s)))
        faces.append(([(x1, y1, zt), (x1, y0, zt), (x1 - b, y0 + b, z1), (x1 - b, y1 - b, z1)], (s, 0, s)))
        faces.append(([(x0, y0, zt), (x0, y1, zt), (x0 + b, y1 - b, z1), (x0 + b, y0 + b, z1)], (-s, 0, s)))
    V, N, T = [], [], []
    for pts, nrm in faces:
        k = len(V)
        V.extend(pts)
        N.extend([nrm] * 4)
        T.append((k, k + 1, k + 2))
        T.append((k, k + 2, k + 3))
    return Mesh(np.asarray(V, np.float64), np.asarray(N, np.float64), np.asarray(T, np.int64), mat, False, True)


def _argb(rgb_lin, alpha):
    e = (enc_np(rgb_lin) * 255 + 0.5).astype(np.int64)
    a = (np.clip(alpha, 0, 1) * 255 + 0.5).astype(np.int64)
    return (a << 24) | (e[:, 0] << 16) | (e[:, 1] << 8) | e[:, 2]


def argb4(v):
    v = int(v) & 0xFFFFFFFF
    return skia.Color4f(((v >> 16) & 255) / 255.0, ((v >> 8) & 255) / 255.0, (v & 255) / 255.0, ((v >> 24) & 255) / 255.0)


def _hull(pts):
    pts = sorted(set((round(float(x), 2), round(float(y), 2)) for x, y in pts))
    if len(pts) < 3:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]


def draw_mesh(c, cam, mesh, light, depth_code=None, gain=1.0, cull=True, underlay=True, albedo_fn=None, alpha=1.0):
    """Draw a mesh into canvas c (screen space). depth_code: draw a flat silhouette of that colour instead (for the
    depth map). Returns the mean depth."""
    P = mesh.V
    S, dep = cam.proj_np(P)
    if (dep <= 1.0).any():
        return None
    T = mesh.T
    if cull:
        a, b, cc = S[T[:, 0]], S[T[:, 1]], S[T[:, 2]]
        area = (b[:, 0] - a[:, 0]) * (cc[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (cc[:, 0] - a[:, 0])
        Nf = mesh.N[T].mean(axis=1)
        Cf = P[T].mean(axis=1)
        facing = np.sum(Nf * (cam.E[None, :] - Cf), axis=1) > 0
        T = T[facing & (np.abs(area) > 1e-6)]
    if len(T) == 0:
        return float(dep.mean())
    order = np.argsort(-dep[T].mean(axis=1))
    T = T[order]
    used = np.unique(T)
    if depth_code is not None:
        cols = np.full(len(P), depth_code, np.int64)
    else:
        rgb = np.zeros((len(P), 3), np.float32)
        al = np.ones(len(P), np.float32)
        alb = albedo_fn(P[used]) if albedo_fn is not None else None
        r_, a_ = shade(mesh.mat, P[used], mesh.N[used], cam.E, light, alb)
        rgb[used] = r_ * np.float32(gain)
        al[used] = a_ * alpha
        cols = _argb(rgb, al)
    pts = [skia.Point(float(x), float(y)) for x, y in S]
    if underlay and mesh.convex:
        hull = _hull(S[used])
        if len(hull) >= 3:
            if depth_code is not None:
                c.drawPath(poly(hull), fill(argb4(depth_code)))
            else:
                ec = cols[used][np.argsort(cols[used] & 0xFFFFFF)[len(used) // 2]]
                p = fill(argb4(ec))
                c.drawPath(poly(hull), p)
    v = skia.Vertices.MakeCopy(skia.Vertices.kTriangles_VertexMode, pts, None, [int(x) & 0xFFFFFFFF for x in cols], [int(i) for i in T.ravel()])
    c.drawVertices(v, skia.Paint(), skia.BlendMode.kDst)
    return float(dep[used].mean())


# =====================================================================================================================
# Textures, made once
# =====================================================================================================================
def _cloud(rng, n, k):
    a = rng.standard_normal((max(1, n // k), max(1, n // k))).astype(np.float32)
    a = np.asarray(Image.fromarray(np.tile(a, (3, 3)), 'F').resize((3 * n, 3 * n), Image.BICUBIC))[n:2 * n, n:2 * n]
    return a / (a.std() + 1e-6)


def _gblur(a, sigma, wrap=True):
    """Separable gaussian blur of a 2D float array (numpy only)."""
    if sigma < 0.2:
        return a
    r = int(3 * sigma + 0.5)
    k = np.exp(-np.arange(-r, r + 1) ** 2 / (2.0 * sigma * sigma)).astype(np.float32)
    k /= k.sum()
    out = a.astype(np.float32)
    for ax in (0, 1):
        acc = np.zeros_like(out)
        for i, w in enumerate(k):
            sh = i - r
            if wrap:
                acc += w * np.roll(out, sh, ax)
            else:
                pad = [(0, 0), (0, 0)]
                pad[ax] = (r, r)
                acc += w * np.take(np.pad(out, pad, mode='edge'), range(r - sh, r - sh + out.shape[ax]), axis=ax)
        out = acc
    return out


def _rgba(v, rgb=None):
    v = np.clip(v, 0, 1)
    u8 = (v * 255 + 0.5).astype(np.uint8)
    if rgb is None:
        return skia.Image.fromarray(np.ascontiguousarray(np.dstack([u8, u8, u8, np.full_like(u8, 255)])))
    return skia.Image.fromarray(np.ascontiguousarray(np.dstack([np.full_like(u8, rgb[0]), np.full_like(u8, rgb[1]), np.full_like(u8, rgb[2]), u8])))


_TEX = {}


def diffuser_image(n=512, seed=5):
    """Opal diffuser glass as the lamp shines through it: a slow cloud, a finer mottle and grain. Encoded, tileable."""
    key = ('diff', n, seed)
    if key not in _TEX:
        rng = np.random.default_rng(seed)
        v = 0.955 + 0.020 * _cloud(rng, n, 64) + 0.010 * _cloud(rng, n, 16) + 0.006 * _cloud(rng, n, 4) + 0.006 * rng.standard_normal((n, n)).astype(np.float32)
        _TEX[key] = _rgba(enc_np(np.clip(v, 0, 1)))
    return _TEX[key]


def ink_image(n=256, seed=7):
    """The texture of printed ink: alpha 0.72..1 with a few pale specks. White, alpha carries it."""
    key = ('ink', n, seed)
    if key not in _TEX:
        rng = np.random.default_rng(seed)
        v = 0.93 + 0.05 * _cloud(rng, n, 16) + 0.04 * _cloud(rng, n, 2)
        sp = rng.random((n, n)) < 0.004
        v = np.where(sp, v - 0.35, v)
        v = _gblur(np.clip(v, 0, 1), 0.6)
        _TEX[key] = _rgba(np.clip(v, 0.55, 1.0), (255, 255, 255))
    return _TEX[key]


def broken_ink_image(seed, w=256, h=128, pressure=0.85):
    """Where a rubber stamp's ink did not take: alpha 1 = no ink. Every impression is different (seed), and one side
    is pressed harder than the other (pressure, 0..1)."""
    key = ('broken', seed, w, h, round(pressure, 3))
    if key not in _TEX:
        rng = np.random.default_rng(1000 + seed)
        n = max(w, h)
        c1 = _cloud(rng, n, 24)[:h, :w]
        c2 = _cloud(rng, n, 6)[:h, :w]
        c3 = _cloud(rng, n, 2)[:h, :w]
        side = np.linspace(-1, 1, w, dtype=np.float32)[None, :] * rng.uniform(-1, 1) + np.linspace(-1, 1, h, dtype=np.float32)[:, None] * rng.uniform(-0.6, 0.6)
        v = 0.55 * c1 + 0.35 * c2 + 0.30 * c3 + 0.9 * side - 2.3 * pressure + 0.9
        hole = np.clip((v - 0.15) / 0.35, 0, 1)
        speck = (rng.random((h, w)) < 0.010).astype(np.float32)
        hole = np.clip(hole + speck * 0.9, 0, 1)
        hole = _gblur(hole, 0.7, wrap=False)
        _TEX[key] = _rgba(hole, (255, 255, 255))
    return _TEX[key]


def wood_image(n=512, seed=9):
    """Straight walnut grain with a few cathedral arches; encoded grey (multiply by the wood colour)."""
    key = ('wood', n, seed)
    if key not in _TEX:
        rng = np.random.default_rng(seed)
        y = np.linspace(0, 1, n, dtype=np.float32)[:, None]
        x = np.linspace(0, 1, n, dtype=np.float32)[None, :]
        warp = 0.035 * _cloud(rng, n, 128) + 0.010 * _cloud(rng, n, 32)
        ph = (y + warp + 0.02 * np.sin(2 * np.pi * (x * 2 + 0.3))) * 46.0
        rings = 0.5 + 0.5 * np.sin(2 * np.pi * ph)
        fine = _cloud(rng, n, 2) * 0.05
        streak = rng.standard_normal((n, n // 32)).astype(np.float32)
        streak = np.asarray(Image.fromarray(streak, 'F').resize((n, n), Image.BICUBIC)) * 0.05
        v = 0.78 + 0.16 * rings ** 2.0 + fine + streak
        _TEX[key] = _rgba(enc_np(np.clip(v, 0, 1)))
    return _TEX[key]


def fingerprint_picture(spots, unit=1.0, tone=1.0, alpha=0.10, seed=3):
    """Fingerprints on the glass: whorls of ridges about 0.9 mm apart, faded at their edges. spots: [(x, y, deg)]."""
    rng = np.random.default_rng(seed)
    rec = skia.PictureRecorder()
    c = rec.beginRecording(skia.Rect.MakeLTRB(-1e5, -1e5, 1e5, 1e5))
    for x, y, deg in spots:
        c.save()
        c.translate(x, y)
        c.rotate(deg)
        c.scale(unit, unit)
        sx, sy = rng.uniform(7.0, 9.0), rng.uniform(9.5, 12.0)
        c.saveLayer(None, None)
        ridge = stroke(skia.Color4f(tone, tone, tone, 1.0), 0.42)
        ox, oy = rng.uniform(-1.5, 1.5), rng.uniform(-2.0, 1.0)
        k = 0
        r = 0.9
        while r < 13.5:
            path = skia.Path()
            m = 72
            ph = rng.uniform(0, 2 * math.pi)
            for i in range(m + 1):
                th = 2 * math.pi * i / m
                wob = 1.0 + 0.04 * math.sin(3 * th + ph) + 0.02 * math.sin(7 * th + 2 * ph)
                px = ox * (1 - r / 14) + r * wob * math.cos(th) * sx / 9.0
                py = oy * (1 - r / 14) + r * wob * math.sin(th) * sy / 9.0
                path.moveTo(px, py) if i == 0 else path.lineTo(px, py)
            gap = skia.DashPathEffect.Make([rng.uniform(6, 18), rng.uniform(0.6, 2.5)], rng.uniform(0, 10))
            ridge.setPathEffect(gap)
            c.drawPath(path, ridge)
            r += 0.9 * rng.uniform(0.9, 1.1)
            k += 1
        # fade at the edges of the print, and a smudge where the finger slid
        fade = skia.Paint(AntiAlias=True)
        fade.setShader(skia.GradientShader.MakeRadial((0, 0), 13.0, [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 1)], [0.0, 0.45, 1.0]))
        fade.setBlendMode(skia.BlendMode.kDstOut)
        c.drawRect(skia.Rect.MakeLTRB(-20, -20, 20, 20), fade)
        c.restore()
        c.restore()
    pic = rec.finishRecordingAsPicture()
    return pic, alpha


def dust_picture(seed, area, n, hairs, big=1.4, tone=0.0, alpha=(0.15, 0.5), unit=1.0):
    """Specks and fibres lying on the glass (table units). tone 0: dark against the lamp; tone ~0.8: catching the
    light from above."""
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = area
    rec = skia.PictureRecorder()
    c = rec.beginRecording(skia.Rect.MakeLTRB(x0 - 50, y0 - 50, x1 + 50, y1 + 50))
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        r = (0.18 + big * rng.uniform(0, 1) ** 3.2) * unit
        a = rng.uniform(*alpha)
        c.drawCircle(x, y, r, fill(skia.Color4f(tone, tone, tone, a)))
    for _ in range(hairs):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        ln, ang, bend = rng.uniform(5, 26) * unit, rng.uniform(0, math.pi), rng.uniform(-0.9, 0.9)
        a = rng.uniform(alpha[0], alpha[1]) * 0.8
        p = skia.Path()
        p.moveTo(x, y)
        p.quadTo(x + math.cos(ang + bend) * ln / 2, y + math.sin(ang + bend) * ln / 2, x + math.cos(ang) * ln, y + math.sin(ang) * ln)
        c.drawPath(p, stroke(skia.Color4f(tone, tone, tone, a), rng.uniform(0.18, 0.40) * unit))
    return rec.finishRecordingAsPicture()


def image_paint(img, tile, rgb=None, blend=None, alpha=1.0, rot=0.0):
    """A paint that repeats an image, tile = table units per repeat; rgb (encoded 0..1) multiplies it."""
    m = skia.Matrix()
    m.setScale(tile / img.width(), tile / img.width())
    if rot:
        m.postRotate(rot)
    sh = img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), m)
    if rgb is not None:
        sh = skia.Shaders.Blend(skia.BlendMode.kModulate, skia.Shaders.Color(skia.Color4f(rgb[0], rgb[1], rgb[2], 1.0)), sh)
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    if alpha < 1.0:
        p.setAlphaf(alpha)
    if blend is not None:
        p.setBlendMode(blend)
    return p


def ink_paint(color4f, tile=40.0, seed=7):
    """Printed ink: the colour, with the ink's own texture in its alpha."""
    img = ink_image(256, seed)
    m = skia.Matrix()
    m.setScale(tile / 256.0, tile / 256.0)
    tex = img.makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), m)
    sh = skia.Shaders.Blend(skia.BlendMode.kDstIn, skia.Shaders.Color(color4f), tex)
    p = skia.Paint(AntiAlias=True)
    p.setShader(sh)
    return p


# =====================================================================================================================
# The glass
# =====================================================================================================================
GLASS_LOW = (-780.0, -460.0, 780.0, 500.0)          # the low table's glass, in mm (clock.py, ch1/lowtable.py)
PRINTS_LOW = [(-700, 420, 20), (-655, 398, -10), (705, -395, 160), (-60, 455, 5), (610, 430, -25), (-735, -330, 80),
              (250, -430, 175), (735, 120, 95), (-420, -440, 170), (420, 470, -5)]


def rect_dist(X, Y, r):
    """(distance inside the rectangle to its nearest edge, distance outside it), both >= 0."""
    x0, y0, x1, y1 = r
    din = np.minimum(np.minimum(X - x0, x1 - X), np.minimum(Y - y0, y1 - Y))
    dx = np.maximum(np.maximum(x0 - X, X - x1), 0)
    dy = np.maximum(np.maximum(y0 - Y, Y - y1), 0)
    return np.maximum(din, 0), np.hypot(dx, dy)


class Glass:
    """A light table's glass and its frame, in table units (`unit` = table units per mm).

    draw_through(c) and draw_over(c) draw the table itself into the two passes (the canvas already carries the
    table-to-screen matrix); light() turns the two passes into light. Builder D: Glass(rect, unit).draw_through /
    draw_over, then light(...) with a Look, is the whole glass; Look.overhead() for a camera straight above."""

    def __init__(self, rect, unit=1.0, prints=None, seed=77, n_dust=320, frame=True):
        self.rect, self.unit, self.frame = rect, unit, frame
        u = unit
        self.diff = image_paint(diffuser_image(), 300.0 * u)
        area = (rect[0], rect[1], rect[2], rect[3])
        self.dustT = dust_picture(seed, area, n_dust, n_dust // 10, big=0.9, tone=0.0, alpha=(0.12, 0.40), unit=u)
        self.dustC = dust_picture(seed, area, n_dust, n_dust // 10, big=0.9, tone=0.80, alpha=(0.15, 0.45), unit=u)
        prints = PRINTS_LOW if prints is None else prints
        self.fpC, _ = fingerprint_picture(prints, u, tone=0.92, seed=seed)
        self.fpT, _ = fingerprint_picture(prints, u, tone=0.0, seed=seed)
        self.wood = image_paint(wood_image(), 820.0 * u, rgb=(enc(0.050), enc(0.030), enc(0.018)))

    def _wood_path(self):
        out = skia.Path()
        x0, y0, x1, y1 = self.rect
        w, h = x1 - x0, y1 - y0
        out.addRect(skia.Rect.MakeLTRB(x0 - 0.6 * w, y0 - 1.6 * h, x1 + 0.6 * w, y1 + 0.35 * h))   # large, but not behind the lens
        g = skia.Path()
        g.addRect(skia.Rect.MakeLTRB(*self.rect))
        return skia.Op(out, g, skia.PathOp.kDifference_PathOp)

    def draw_through(self, c):
        c.drawPaint(self.diff)
        if self.frame:
            c.drawPath(self._wood_path(), fill(skia.Color4f(0, 0, 0, 1)))
        c.drawPicture(self.dustT)
        c.saveLayer(None, fill(skia.Color4f(0, 0, 0, 0.02)))
        c.drawPicture(self.fpT)
        c.restore()

    def draw_over(self, c):
        u = self.unit
        if self.frame:
            c.drawPath(self._wood_path(), self.wood)
            r = skia.Rect.MakeLTRB(*self.rect)
            c.drawRect(r.makeOutset(1.6 * u, 1.6 * u), stroke(skia.Color4f(0, 0, 0, 0.95), 3.2 * u))     # the rabbet, in shadow
            c.drawRect(r.makeOutset(5.5 * u, 5.5 * u), stroke(lin4(0.30, 0.20, 0.12, 0.55), 1.2 * u))    # the frame's arris
        c.drawPicture(self.dustC)
        c.saveLayer(None, fill(skia.Color4f(0, 0, 0, 0.05)))
        c.drawPicture(self.fpC)
        c.restore()

    def fall(self, X, Y, look):
        x, y, r0, p = look.core
        r2 = ((X - np.float32(x)) ** 2 + ((Y - np.float32(y)) * np.float32(look.squash)) ** 2) * np.float32(1.0 / (r0 * r0))
        q = 1.0 + r2 * r2
        f = q ** np.float32(-p)
        if look.tubes > 0:
            per = look.tube_period
            f *= 1.0 + np.float32(look.tubes) * np.cos(np.float32(2 * np.pi / per) * (X - np.float32(look.tube_phase)))
        return f

    def glow_fn(self, look):
        """Radiance of the bare glass seen from above, for reflections and for things standing on it."""
        lamp = np.asarray(look.lamp, np.float32) * np.float32(look.gain * 0.95)

        def g(X, Y):
            return self.fall(X, Y, look)[:, None] * lamp[None, :]
        return g

    def env(self, look):
        return Env(self.rect, self.glow_fn(look), unit=self.unit, window=look.window, room=look.room_rgb, win_at=look.win_at)

    def light(self, T, C, cov, X, Y, Z, far, cam, look):
        lamp = np.asarray(look.lamp, np.float32) * np.float32(look.gain)
        fall = self.fall(X, Y, look)
        fall[far] = 0.0
        L = T * (fall[..., None] * lamp)
        rake = look.rake(X).astype(np.float32)
        rake[far] = 0.08
        L += C * (rake[..., None] * np.asarray(look.amb, np.float32))
        if self.frame and look.edge > 0:
            din, dout = rect_dist(X, Y, self.rect)
            mmpp = np.maximum(Z, 1.0) / np.float32(cam.F)
            w = np.maximum(np.float32(1.1 * self.unit), mmpp * np.float32(0.9))
            inside = (dout <= 0)
            rim = np.where(inside, np.exp(-din / w) * (np.float32(1.1 * self.unit) / w), 0.0).astype(np.float32)
            rim += np.where(inside, 0.10 * np.exp(-din / np.float32(20.0 * self.unit)), 0.0).astype(np.float32)
            lip = np.where(~inside & (dout > 3.2 * self.unit), 0.07 * np.exp(-(dout - 3.2 * self.unit) / np.float32(9.0 * self.unit)), 0.0).astype(np.float32)
            ef = self.fall(np.clip(X, self.rect[0], self.rect[2]), np.clip(Y, self.rect[1], self.rect[3]), look)
            tint = np.asarray((0.80, 1.0, 0.88), np.float32)
            em = (rim * np.float32(look.edge * 1.6) * (1.0 - cov))[..., None] * (lamp * tint) + lip[..., None] * lamp
            L += em * (0.35 + 0.65 * ef)[..., None]
        if look.window > 0:
            L += self.sheen(cam, look) * (1.0 - cov)[..., None]
        if far.any():
            yy = np.linspace(0, 1, cam.H, dtype=np.float32)[:, None]
            L += (far * (0.010 + 0.012 * (1 - yy)))[..., None] * np.asarray((1.0, 0.8, 0.6), np.float32) * np.float32(look.dark)
        return L

    def sheen(self, cam, look, step=4):
        """The room reflected in the glass (Fresnel), computed coarse and enlarged: it is smooth."""
        return sheen_map(cam, look.window, look.win_at, self.unit, look.room_rgb, look.dark, step)


def sheen_map(cam, window, win_at=None, unit=1.0, room=(0.010, 0.008, 0.006), dark=1.0, step=4, f0=0.045, blur=0.0):
    """What a glossy table top reflects of the room at every pixel (linear, (H, W, 3)): the window's sheen, which
    slides as the camera moves. For a camera straight above, pass a skylight: win_at = ('z', height, (x0, x1), (y0, y1), None)."""
    X, Y, Z, far = cam.plane(step)
    h, w = X.shape
    P = np.stack([X.ravel(), Y.ravel(), np.zeros(X.size, np.float32)], 1).astype(np.float64)
    D = P - cam.E[None, :]
    D /= np.linalg.norm(D, axis=1, keepdims=True)
    R = D.copy()
    R[:, 2] = -R[:, 2]
    env = Env((0, 0, 0, 0), lambda a, b: np.zeros((len(a), 3), np.float32), unit=unit, window=window, room=room, win_at=win_at)
    rad = env.radiance(P, R)
    F = schlick(np.abs(D[:, 2]), f0)
    s = (rad * F[:, None]).reshape(h, w, 3).astype(np.float32)
    s[far.reshape(h, w)] = 0
    if blur > 0:                                                   # a diffuser is not a mirror: the reflection is soft
        s = np.dstack([_gblur(np.ascontiguousarray(s[..., i]), blur / step, wrap=False) for i in range(3)])
    up = np.dstack([np.asarray(Image.fromarray(np.ascontiguousarray(s[..., i]), 'F').resize((cam.W, cam.H), Image.BILINEAR)) for i in range(3)])
    return up * np.float32(dark)


class Look:
    """The light of one frame on the table."""

    def __init__(self, lamp=LAMP_NEUTRAL, gain=0.90, core=(20.0, 40.0, 400.0, 1.15), squash=1.15, tubes=0.06, tube_period=210.0,
                 tube_phase=0.0, amb=(1.00, 0.86, 0.66), amb_gain=0.62, edge=1.0, window=3.5, dark=1.0,
                 room_rgb=(0.010, 0.008, 0.006), win_at=None, rake=None):
        self.lamp, self.gain, self.core, self.squash = lamp, gain * dark, core, squash
        self.tubes, self.tube_period, self.tube_phase = tubes, tube_period, tube_phase
        self.amb = tuple(v * amb_gain * dark for v in amb)
        self.edge, self.window, self.dark = edge, window * dark, dark
        self.room_rgb = tuple(v * dark for v in room_rgb)
        self.win_at = win_at
        self._rake = rake

    def rake(self, X):
        if self._rake is not None:
            return self._rake(X)
        return 0.30 + 0.30 * np.clip((X + 900.0) / 1800.0, 0, 1) * (1 - np.clip((X - 600) / 900, 0, 1))


# =====================================================================================================================
# Paper
# =====================================================================================================================
def paper(c, kit, shape, through, stock, unit=1.0, tile=300.0, grain=0.6, deckle=0.0, seed=1, edge=1.0, curl=None,
          shadow=0.40, lift=0.0, light=(-0.55, -0.83)):
    """A sheet of paper lying on the glass, drawn into the current pass. shape: a path in the canvas's coordinates.

    through: True for what it lets through of the lamp (stock is then its transmission, encoded), False for what it
    gives back of the light from above (stock is its colour, encoded). Its cut edges are thinner, so they glow against
    the lamp, and they catch the light from above; deckle roughens them. curl: ((dx, dy), amount): the side that
    lifts a little off the glass (lighter from above, a softer, wider shadow under it). lift: the whole sheet is that
    far above the glass (table units): its shadow spreads and moves away."""
    u = unit
    pe = None
    if deckle > 0:
        pe = skia.DiscretePathEffect.Make(2.2 * u, deckle * u, seed)
    b = shape.computeTightBounds()
    if shadow > 0:
        off = (1.2 + 0.5 * lift) * u, (2.0 + 0.8 * lift) * u
        sh = soft(skia.Color4f(0, 0, 0, shadow * (0.75 if through else 1.0) / (1.0 + 0.05 * lift)), (2.2 + 0.6 * lift) * u)
        if pe is not None:
            sh.setPathEffect(pe)
        c.save()
        c.translate(*off)
        c.drawPath(shape, sh)
        c.restore()
        if curl is not None:
            (dx, dy), amt = curl
            cx, cy = (b.left() + b.right()) / 2 + dx * b.width() * 0.42, (b.top() + b.bottom()) / 2 + dy * b.height() * 0.42
            c.drawCircle(cx + 3 * u * amt + off[0], cy + 5 * u * amt + off[1], max(b.width(), b.height()) * 0.22, soft(skia.Color4f(0, 0, 0, 0.10 * amt), 9 * u))
        if not through and lift < 4:
            ct = soft(skia.Color4f(0, 0, 0, 0.45), 0.7 * u)                        # contact: where paper meets glass
            if pe is not None:
                ct.setPathEffect(pe)
            c.save()
            c.translate(0.35 * u, 0.6 * u)
            c.drawPath(shape, ct)
            c.restore()
    body = kit.paper(stock, tile, None, grain)
    if pe is not None:
        body = skia.Paint(body)
        body.setPathEffect(pe)
    c.drawPath(shape, body)
    c.save()
    c.clipPath(shape, skia.ClipOp.kIntersect, True)
    if through:
        if edge > 0:
            e = stroke(skia.Color4f(1, 1, 1, 0.22 * edge), 3.0 * u)
            e.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9 * u))
            e.setBlendMode(skia.BlendMode.kScreen)
            if pe is not None:
                e.setPathEffect(pe)
            c.drawPath(shape, e)
        if curl is not None:
            (dx, dy), amt = curl
            g = skia.Paint(AntiAlias=True)
            p0 = ((b.left() + b.right()) / 2 + dx * b.width() * 0.15, (b.top() + b.bottom()) / 2 + dy * b.height() * 0.15)
            p1 = ((b.left() + b.right()) / 2 + dx * b.width() * 0.5, (b.top() + b.bottom()) / 2 + dy * b.height() * 0.5)
            g.setShader(skia.GradientShader.MakeLinear([p0, p1], [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.16 * amt)]))
            c.drawRect(b.makeOutset(4, 4), g)
    else:
        if edge > 0:
            L = math.hypot(*light)
            lx, ly = light[0] / L, light[1] / L
            cx, cy = (b.left() + b.right()) / 2, (b.top() + b.bottom()) / 2
            R = max(b.width(), b.height()) / 2
            g = stroke(skia.Color4f(1, 1, 1, 1), 2.0 * u)
            g.setShader(skia.GradientShader.MakeLinear([(cx + lx * R, cy + ly * R), (cx - lx * R, cy - ly * R)],
                                                       [skia.Color4f(1.0, 0.98, 0.94, 0.60 * edge), skia.Color4f(1.0, 0.98, 0.94, 0.10 * edge)]))
            if pe is not None:
                g.setPathEffect(pe)
            c.drawPath(shape, g)
        if curl is not None:
            (dx, dy), amt = curl
            g = skia.Paint(AntiAlias=True)
            p0 = ((b.left() + b.right()) / 2 + dx * b.width() * 0.10, (b.top() + b.bottom()) / 2 + dy * b.height() * 0.10)
            p1 = ((b.left() + b.right()) / 2 + dx * b.width() * 0.5, (b.top() + b.bottom()) / 2 + dy * b.height() * 0.5)
            g.setShader(skia.GradientShader.MakeLinear([p0, p1], [skia.Color4f(1, 1, 1, 0), skia.Color4f(1, 0.98, 0.94, 0.20 * amt)]))
            c.drawRect(b.makeOutset(4, 4), g)
    c.restore()


def rect_path(x0, y0, x1, y1, r=0.0):
    p = skia.Path()
    if r > 0:
        p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), r, r))
    else:
        p.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    return p


def impression(c, paths, color4f, seed, pressure=0.85, bounds=(-66, -28, 66, 28), double=0.0):
    """A rubber stamp's impression: the shapes in ink, broken where the ink did not take (different every time),
    heavier on the side pressed harder. double: a faint second edge where the stamp rocked."""
    x0, y0, x1, y1 = bounds
    c.saveLayer(None, None)
    p = fill(color4f)
    for sh in paths:
        c.drawPath(sh, p)
    if double > 0:
        c.save()
        c.translate(double * 0.8, -double * 0.5)
        q = fill(skia.Color4f(color4f.fR, color4f.fG, color4f.fB, color4f.fA * 0.25))
        for sh in paths:
            c.drawPath(sh, q)
        c.restore()
    img = broken_ink_image(seed, 256, 112, pressure)
    m = skia.Matrix()
    m.setRectToRect(skia.Rect.MakeWH(img.width(), img.height()), skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.Matrix.kFill_ScaleToFit)
    hp = skia.Paint(AntiAlias=True)
    hp.setShader(img.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, skia.SamplingOptions(skia.FilterMode.kLinear), m))
    hp.setBlendMode(skia.BlendMode.kDstOut)
    c.drawRect(skia.Rect.MakeLTRB(x0 - 4, y0 - 4, x1 + 4, y1 + 4), hp)
    c.restore()


# =====================================================================================================================
# Things that stand on the glass
# =====================================================================================================================
class Item:
    """Something standing on the glass. draw(c, cam, light) into the standing layer (screen space); depth(c, cam, code)
    its silhouette for the depth map; shadow(c, through) onto the table (table coordinates); key: distance for sorting."""

    def __init__(self, key, draw, depth=None, shadow=None):
        self.key, self.draw, self.depth, self.shadow = key, draw, depth, shadow


def mesh_item(cam, meshes, at=None, shadow=None, gain=1.0, albedo_fns=None):
    """An Item made of meshes drawn in the given order (bottom to top)."""
    pts = np.concatenate([m.V for m in meshes])
    key = float(np.linalg.norm(pts.mean(0) - cam.E)) if at is None else float(np.linalg.norm(np.asarray(at) - cam.E))

    def draw(c, cam, light):
        for i, m in enumerate(meshes):
            draw_mesh(c, cam, m, light, gain=gain, albedo_fn=None if albedo_fns is None else albedo_fns[i])

    def depth(c, cam, code):
        for m in meshes:
            if m.mat.kind != 'glass':
                draw_mesh(c, cam, m, None, depth_code=code)
    return Item(key, draw, depth, shadow)


_DMIN, _DMAX = 120.0, 8000.0


def depth_code(d):
    q = (1.0 / max(d, 1.0) - 1.0 / _DMAX) / (1.0 / _DMIN - 1.0 / _DMAX)
    v = int(clamp(q) * 255 + 0.5)
    return (255 << 24) | (v << 16) | (v << 8) | v


def depth_decode(q8):
    q = q8.astype(np.float32) / 255.0
    return 1.0 / (q * (1.0 / _DMIN - 1.0 / _DMAX) + 1.0 / _DMAX)


class LowTable:
    """The renderer of the low table: glass, flat things in two passes, standing things, lens.

    flat(c, through): draws everything lying on the glass (table coordinates already set on c).
    items: [Item]. look: Look. Returns uint8 (H, W, 3)."""

    def __init__(self, W=1920, H=1080, glass=GLASS_LOW, prints=None):
        import table_shots as ts
        self.W, self.H = W, H
        self.st = lb.Stage(W, H)
        self.kit = ts._kit(self.st)
        self.glass = Glass(glass, 1.0, prints)
        info = skia.ImageInfo.MakeN32Premul(W, H)
        self.sS = skia.Surface.MakeRaster(info)
        self.sD = skia.Surface.MakeRaster(info)
        self.bloom = (0.85, 0.62)
        self.exposure = 1.55
        self.grain = 0.014

    def light(self, cam, flat, items, look, key_dir=(-0.45, -0.62, 0.64)):
        kit = self.kit
        M = cam.matrix()
        c = kit.sT.getCanvas()
        c.resetMatrix()
        c.clear(skia.ColorWHITE)
        c.setMatrix(M)
        self.glass.draw_through(c)
        flat(c, True)
        for it in items:
            if it.shadow is not None:
                it.shadow(c, True)
        a = kit.sT.toarray(colorType=skia.kRGBA_8888_ColorType)
        T = SRGB[a[..., :3]]
        c = kit.sC.getCanvas()
        c.resetMatrix()
        c.clear(skia.Color4f(0, 0, 0, 0))
        c.setMatrix(M)
        self.glass.draw_over(c)
        flat(c, False)
        for it in items:
            if it.shadow is not None:
                it.shadow(c, False)
        C, cov = read_lin(kit.sC)
        X, Y, Z, far = cam.plane(1)
        L = self.glass.light(T, C, cov, X, Y, Z, far, cam, look)
        if items:
            env = self.glass.env(look)
            lt = Light(env, key_dir=key_dir, key_rgb=tuple(0.95 * v for v in look.amb), room=tuple(3.0 * v for v in look.room_rgb))
            order = sorted(items, key=lambda it: -it.key)
            c = self.sS.getCanvas()
            c.resetMatrix()
            c.clear(skia.Color4f(0, 0, 0, 0))
            for it in order:
                it.draw(c, cam, lt)
            K, A = read_lin(self.sS)
            L *= (1.0 - A)[..., None]
            L += K
            c = self.sD.getCanvas()
            c.resetMatrix()
            c.clear(skia.Color4f(0, 0, 0, 0))
            for it in order:
                if it.depth is not None:
                    it.depth(c, cam, depth_code(it.key))
            d = self.sD.toarray(colorType=skia.kRGBA_8888_ColorType)
            m = d[..., 3] > 127
            if m.any():
                Z = np.where(m, depth_decode(d[..., 0]), Z)
        self._Z = Z
        return L

    def finish(self, L, f, focus):
        self.st.bloom(L, *self.bloom)
        img = self.st.develop(L, frame=f, grain=self.grain, exposure=self.exposure)
        return dof(img, self._Z, focus, self.W)

    def render(self, f, cam, flat, items, look, focus):
        return self.finish(self.light(cam, flat, items, look), f, focus)


def dof(img, Z, fz, W):
    """Shallow focus: blur grows with the distance in front of or behind the focused plane."""
    coc = np.abs(1.0 / np.maximum(Z, 1.0) - 1.0 / fz) * fz
    k = W / 1920.0
    s1 = np.clip(coc / 0.35, 0, 1)
    s2 = np.clip((coc - 0.35) / 0.65, 0, 1)
    im = Image.fromarray(img)
    b1 = np.asarray(im.filter(ImageFilter.GaussianBlur(3.0 * k)), np.float32)
    b2 = np.asarray(im.filter(ImageFilter.GaussianBlur(9.0 * k)), np.float32)
    a = img.astype(np.float32)
    out = a + (b1 - a) * s1[..., None]
    out = out + (b2 - out) * s2[..., None]
    return (out + 0.5).astype(np.uint8)


def focus_dist(cam, target):
    d = np.array((target[0], target[1], 0.0)) - cam.E
    return float(d @ cam.f)


# ---- pins -------------------------------------------------------------------------------------------------------------
_PIN_HEAD = [(0.9, 0.0), (6.0, 0.25), (8.6, 1.2), (9.6, 2.6), (9.4, 4.4), (8.4, 6.2), (6.6, 7.9), (4.2, 9.0), (2.0, 9.6), (0.0, 9.8)]
_MESH = {}


def _pin_meshes(seg=28):
    if 'pin' not in _MESH:
        head = lathe(_PIN_HEAD, seg, BRASS)
        needle = lathe([(0.0, -24.0), (0.45, -22.5), (0.55, -10.0), (0.6, 0.5)], 8, STEEL)
        _MESH['pin'] = (head, needle)
    return _MESH['pin']


def pin_item(cam, x, y, h, key_xy=(0.70, 0.97), scale=1.0, shadow=True):
    """A brass dress pin standing in the paper at (x, y); h: how far it still is above the paper (mm)."""
    head, needle = _pin_meshes()
    R = None
    z = h + 0.6
    parts = []
    if h > 0.5:
        nd = needle.moved(R, (x, y, z), scale)
        keep = nd.V[:, 2] >= -0.01
        if keep.any():
            V = nd.V.copy()
            V[:, 2] = np.maximum(V[:, 2], 0.0)
            parts.append(Mesh(V, nd.N, nd.T, nd.mat, True, True))
    parts.append(head.moved(R, (x, y, z), scale))

    def sh(c, through, x=x, y=y, h=h):
        k = (h + 5.0) * 0.9
        sx, sy = x + key_xy[0] * k, y + key_xy[1] * k
        a = (0.30 if through else 0.55) / (1.0 + h / 30.0)
        c.drawOval(skia.Rect.MakeLTRB(sx - 9.5 * scale, sy - 8.0 * scale, sx + 9.5 * scale, sy + 8.0 * scale), soft(skia.Color4f(0, 0, 0, a), (1.6 + 0.10 * h) * scale))
        if h > 0.5:
            p = stroke(skia.Color4f(0, 0, 0, a * 0.8), 1.1 * scale)
            p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.6 + 0.05 * h))
            c.drawLine(x, y, sx, sy, p)
        else:
            c.drawCircle(x + 0.5, y + 0.8, 3.0 * scale, soft(skia.Color4f(0, 0, 0, 0.45 if not through else 0.25), 1.2))
    return mesh_item(cam, parts, at=(x, y, z + 5), shadow=sh if shadow else None)


# ---- the rubber stamp -------------------------------------------------------------------------------------------------
_HANDLE = [(9.6, 36.0), (8.2, 38.5), (7.3, 43.0), (7.5, 49.0), (9.3, 55.0), (13.2, 61.0), (17.2, 66.5), (19.2, 71.5),
           (19.4, 75.0), (18.4, 79.5), (15.6, 84.0), (11.2, 87.6), (5.8, 89.6), (0.0, 90.2)]
_FERRULE = [(9.9, 23.6), (10.6, 24.4), (10.7, 26.0), (11.3, 27.0), (10.7, 28.0), (10.7, 33.2), (11.3, 34.2), (10.6, 35.3), (9.6, 36.2)]


def _wood_rings(P, base, k=0.55, ph=0.3):
    z = P[:, 2]
    r = np.hypot(P[:, 0], P[:, 1])
    v = 0.82 + 0.30 * np.sin(z * k + 0.08 * r + ph) ** 2 + 0.05 * np.sin(z * 3.1 + 1.0)
    return np.asarray(base, np.float32)[None, :] * v[:, None].astype(np.float32)


def stamp_item(cam, x, y, h, deg=0.0, scale=1.0, ink=(0.55, 0.03, 0.02), wet=1.0):
    """A rubber stamp with a turned walnut handle, a brass ferrule and a maple block; h: height of its rubber face
    above the paper (mm); deg: turn about its axis."""
    if 'stamp' not in _MESH:
        handle = lathe(_HANDLE, 32, WALNUT)
        ferrule = lathe(_FERRULE, 32, BRASS)
        block = box(-56, -24, 3.6, 56, 24, 23.8, MAPLE, bevel=2.4)
        rubber = box(-55, -23, 0.0, 55, 23, 3.6, Mat('gloss', ink, coat=0.05 * wet + 0.02))
        _MESH['stamp'] = (rubber, block, ferrule, handle)
    rubber, block, ferrule, handle = _MESH['stamp']
    R = rot_z(deg)
    t = (x, y, h)
    parts = [m.moved(R, t, scale) for m in (rubber, block, ferrule, handle)]
    Rw = R
    base_h = np.asarray(WALNUT.rgb)
    base_b = np.asarray(MAPLE.rgb)

    def alb_handle(P, t=t):
        Q = (P - np.asarray(t)[None, :]) / scale
        return _wood_rings(Q, base_h, 0.62, 0.4)

    def alb_block(P, t=t):
        Q = ((P - np.asarray(t)[None, :]) @ Rw) / scale
        v = 0.86 + 0.20 * np.sin(Q[:, 1] * 0.45 + 0.25 * np.sin(Q[:, 0] * 0.05)) ** 2
        return base_b[None, :] * v[:, None].astype(np.float32)

    def sh(c, through, x=x, y=y, h=h):
        k = 0.9 * (h + 40.0)
        ox, oy = 0.70 * k * 0.6, 0.97 * k * 0.6
        a = (0.28 if through else 0.50) / (1.0 + h / 60.0)
        c.save()
        c.translate(x + ox * 0.4, y + oy * 0.4)
        c.rotate(deg)
        c.scale(scale, scale)
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-58, -26, 58, 26), 6, 6), soft(skia.Color4f(0, 0, 0, a), 4.0 + 0.12 * h))
        c.restore()
        c.drawCircle(x + ox, y + oy, 20 * scale, soft(skia.Color4f(0, 0, 0, a * 0.6), 8 + 0.1 * h))
    item = mesh_item(cam, parts, at=(x, y, h + 40), shadow=sh, albedo_fns=[None, alb_block, None, alb_handle])
    return item


# ---- the clock: brass bezel, domed glass, rivet ---------------------------------------------------------------------------
def clock_items(cam, cx, cy, R, rivet_deg=0.0, dx=0.0, dy=0.0, shadow=True, dome=True, dome_h=0.0):
    """The down-payment clock's bezel (split into a far and a near half), its domed glass and the hand's rivet."""
    show_dome = bool(dome)
    prof = [(R + 21.5, 0.4), (R + 21.2, 3.5), (R + 20.0, 8.0), (R + 17.0, 11.8), (R + 12.5, 13.6), (R + 7.5, 13.0),
            (R + 3.0, 10.2), (R + 0.6, 7.0), (R - 1.2, 5.4), (R - 2.4, 4.6)]
    az = math.degrees(math.atan2(cam.E[1] - cy, cam.E[0] - cx))
    keyb = ('bezel', R)
    if keyb not in _MESH:
        _MESH[keyb] = {}
    far = lathe(prof, 60, BRASS, az + 90, az + 270, convex=False)
    near = lathe(prof, 60, BRASS, az - 90, az + 90, convex=False)
    hdome = 22.0
    Rp = R - 1.0
    Rs = (Rp * Rp + hdome * hdome) / (2 * hdome)
    arc = []
    for i in range(13):
        r = Rp * (1 - i / 12.0)
        z = 5.2 + (math.sqrt(max(0.0, Rs * Rs - r * r)) - (Rs - hdome))
        arc.append((r, z))
    dome_m = lathe(arc, 64, GLASS)
    rivet = lathe([(9.5, 0.0), (10.0, 1.4), (8.8, 3.6), (6.2, 5.2), (3.0, 6.0), (0.0, 6.2)], 24, BRASS)
    t = (cx + dx, cy + dy, 0.0)
    far, near, rivet = far.moved(None, t), near.moved(None, t), rivet.moved(None, (cx + dx, cy + dy, 0.6))
    dome = dome_m.moved(None, (cx + dx, cy + dy, dome_h))

    def draw(c, cam, light):
        draw_mesh(c, cam, far, light, underlay=False)
        draw_mesh(c, cam, rivet, light)
        if show_dome and dome_h > 20:
            draw_mesh(c, cam, near, light, underlay=False)
        if show_dome:
            draw_mesh(c, cam, dome, light, underlay=False, cull=True)
        if not (show_dome and dome_h > 20):
            draw_mesh(c, cam, near, light, underlay=False)

    def depth(c, cam, code):
        draw_mesh(c, cam, far, None, depth_code=code, underlay=False)
        draw_mesh(c, cam, near, None, depth_code=code, underlay=False)

    def sh(c, through):
        x, y = cx + dx, cy + dy
        a = 0.35 if through else 0.60
        c.drawCircle(x + 6, y + 9, R + 20, stroke(skia.Color4f(0, 0, 0, a), 14.0))
        p = stroke(skia.Color4f(0, 0, 0, a * 0.8), 10.0)
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 7.0))
        c.drawCircle(x + 10, y + 14, R + 24, p)
    key = float(np.linalg.norm(np.array((cx + dx, cy + dy, 10.0)) - cam.E))
    return Item(key, draw, depth, sh if shadow else None)
