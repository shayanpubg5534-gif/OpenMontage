"""Card figures seen from the front: the two-paycheck couple on their porch.

The same jointed cut-paper people as the styleframe's figures seen from behind (frames/s1_the_walk.figure_back), with
the same coats, so the couple can be recognised when they come back at 3:20 and in chapter 4. Seen from the front
they get a face: a skin oval, hair cut over it, two dark eyes and a sliver of nose. `look` (-1 to 1) slides the eyes
and nose across the face and turns the hair with them, which is how a paper puppet turns its head. `lift` raises a
shoulder and an arm a little (a breath, a shift of weight).
"""
import skia

from theater import poly


def figure_front(d, x, z, h, kind, lean=0.0, look=0.0, lift=0.0, y0=0.0):
    """[(path, colour255)] back to front, and brads, for a figure standing at (x, y0, z), h metres tall."""
    s = d.scale(z)
    bx, by = d.proj(x, y0, z)

    def pt(u, v):
        return bx + (u + lean * v) * s, by - v * s

    def shape(pts):
        return poly([pt(*q) for q in pts])

    k = h / 1.80
    parts, brads = [], []
    if kind == 'man':
        coat, legs, skin, hair, shoe = (38, 52, 62), (24, 30, 38), (150, 112, 88), (24, 20, 18), (16, 14, 14)
        for sx in (-1, 1):
            parts.append((shape([(sx * 0.03 * k, 0.92 * k), (sx * 0.20 * k, 0.92 * k), (sx * 0.19 * k, 0.07 * k), (sx * 0.06 * k, 0.07 * k)]), legs))
            parts.append((shape([(sx * 0.03 * k, 0.08 * k), (sx * 0.21 * k, 0.08 * k), (sx * 0.24 * k, 0.0), (sx * 0.02 * k, 0.0)]), shoe))
        body = [(-0.25 * k, 1.50 * k), (0.25 * k, 1.50 * k), (0.27 * k, 1.40 * k), (0.235 * k, 0.86 * k), (-0.235 * k, 0.86 * k), (-0.27 * k, 1.40 * k)]
        parts.append((shape(body), coat))
        parts.append((shape([(-0.07 * k, 1.50 * k), (0.07 * k, 1.50 * k), (0.0, 1.30 * k)]), (196, 200, 196)))          # shirt collar
        parts.append((shape([(-0.012 * k, 1.47 * k), (0.012 * k, 1.47 * k), (0.004 * k, 0.88 * k), (-0.004 * k, 0.88 * k)]), (22, 30, 38)))   # the coat's seam
        armw, armt = 0.33, 1.42
    else:
        coat, legs, skin, hair, shoe = (150, 52, 40), (30, 26, 30), (132, 96, 76), (52, 30, 18), (20, 14, 14)
        for sx in (-1, 1):
            parts.append((shape([(sx * 0.03 * k, 0.60 * k), (sx * 0.125 * k, 0.60 * k), (sx * 0.105 * k, 0.07 * k), (sx * 0.04 * k, 0.07 * k)]), legs))
            parts.append((shape([(sx * 0.02 * k, 0.075 * k), (sx * 0.12 * k, 0.075 * k), (sx * 0.135 * k, 0.0), (sx * 0.02 * k, 0.0)]), shoe))
        body = [(-0.205 * k, 1.50 * k), (0.205 * k, 1.50 * k), (0.215 * k, 1.36 * k), (0.185 * k, 1.12 * k), (0.30 * k, 0.56 * k), (-0.30 * k, 0.56 * k), (-0.185 * k, 1.12 * k), (-0.215 * k, 1.36 * k)]
        parts.append((shape(body), coat))
        parts.append((shape([(-0.20 * k, 1.13 * k), (0.20 * k, 1.13 * k), (0.205 * k, 1.085 * k), (-0.205 * k, 1.085 * k)]), tuple(int(c * 0.6) for c in coat)))
        for i in range(3):                                                                                              # buttons
            cx, cy = pt(0.0, (1.38 - 0.11 * i) * k)
            b = skia.Path()
            b.addCircle(cx, cy, 0.012 * k * s)
            parts.append((b, (60, 24, 18)))
        armw, armt = 0.285, 1.42
    for sx in (-1, 1):
        up = lift if sx > 0 else 0.0
        top = armt + 0.03 * up
        parts.append((shape([(sx * (armw - 0.11) * k, (top + 0.05) * k), (sx * armw * k, top * k), (sx * (armw + 0.015) * k, (0.86 + 0.02 * up) * k), (sx * (armw - 0.085) * k, (0.86 + 0.02 * up) * k)]),
                      tuple(int(c * 0.86) for c in coat)))
        parts.append((shape([(sx * (armw - 0.075) * k, (0.88 + 0.02 * up) * k), (sx * (armw + 0.01) * k, (0.88 + 0.02 * up) * k), (sx * armw * k, (0.77 + 0.02 * up) * k), (sx * (armw - 0.065) * k, (0.77 + 0.02 * up) * k)]), skin))
        brads.append(pt(sx * (armw - 0.055) * k, (top - 0.02) * k))
    # neck and head
    parts.append((shape([(-0.05 * k, 1.58 * k), (0.05 * k, 1.58 * k), (0.06 * k, 1.49 * k), (-0.06 * k, 1.49 * k)]), tuple(int(c * 0.8) for c in skin)))
    hw, hh, hc = (0.098, 0.118, 1.685) if kind == 'man' else (0.10, 0.118, 1.69)
    cx, cy = pt(0.0, hc * k)
    head = skia.Path()
    head.addOval(skia.Rect.MakeXYWH(cx - hw * k * s, cy - hh * k * s, 2 * hw * k * s, 2 * hh * k * s))
    if kind != 'man':                                                                                                    # the bob, behind the face
        parts.append((shape([(-0.125 * k + look * 0.02 * k, 1.74 * k), (0.125 * k + look * 0.02 * k, 1.74 * k), (0.14 * k, 1.50 * k), (0.05 * k, 1.47 * k), (-0.05 * k, 1.47 * k), (-0.14 * k, 1.50 * k)]), hair))
    parts.append((head, skin))
    # hair over the crown, parted towards where the face turns
    lx = look * 0.035
    if kind == 'man':
        cap = [(-0.103 * k, 1.70 * k), (-0.095 * k, 1.765 * k), (-0.05 * k, 1.80 * k), (0.03 * k, 1.808 * k), (0.085 * k, 1.785 * k), (0.104 * k, 1.72 * k),
               ((0.06 + lx) * k, 1.75 * k), ((-0.02 + lx) * k, 1.758 * k), (-0.08 * k, 1.735 * k)]
    else:
        cap = [(-0.12 * k, 1.62 * k), (-0.108 * k, 1.76 * k), (-0.05 * k, 1.805 * k), (0.04 * k, 1.81 * k), (0.10 * k, 1.78 * k), (0.12 * k, 1.62 * k),
               (0.085 * k, 1.70 * k), ((0.03 + lx) * k, 1.745 * k), ((-0.05 + lx) * k, 1.74 * k), (-0.09 * k, 1.69 * k)]
    parts.append((shape(cap), hair))
    # the face: eyes and a sliver of nose, slid towards the look
    fx = look * 0.045
    eye = skia.Path()
    for ex_ in (-0.036, 0.036):
        ex, ey = pt((ex_ + fx) * k, (hc + 0.012) * k)
        eye.addOval(skia.Rect.MakeXYWH(ex - 0.011 * k * s, ey - 0.008 * k * s, 0.022 * k * s, 0.016 * k * s))
    parts.append((eye, (22, 16, 14)))
    nose = shape([((fx + 0.006 * (1 if look >= 0 else -1)) * k, (hc - 0.005) * k), ((fx + 0.026 * (1 if look >= 0 else -1)) * k, (hc - 0.045) * k), (fx * k, (hc - 0.05) * k)])
    parts.append((nose, tuple(int(c * 0.72) for c in skin)))
    return parts, brads
