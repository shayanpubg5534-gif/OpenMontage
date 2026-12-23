"""Trees with closed joints. Import this module and every dio.Tree draws them.

frames/dio.py (locked) draws a trunk as one path: a four-sided limb, then a circle at its end. The two are wound in
opposite directions, so where they overlap they cancel, and the sky shows through a small hole at every fork. At a reduced
size the holes read as knots; on a full-size frame they are plainly a fault (found December 23, 2026).
Here the same code runs with its circles wound to match the limbs. Same limbs, same leaves, same sway.

General rule: shapes that overlap inside one path must be wound the same way, or be drawn one by one.
"""
import types

import dio
import skia


class _Path(skia.Path):
    def addCircle(self, x, y, r):
        return super().addCircle(x, y, r, skia.PathDirection.kCCW)


class _Skia:
    """skia, but for the direction of circles."""
    Path = _Path

    def __getattr__(self, name):
        return getattr(skia, name)


if not hasattr(dio.Tree, 'open_paths'):
    dio.Tree.open_paths = f = dio.Tree.paths                     # as first drawn, for comparison
    dio.Tree.paths = types.FunctionType(f.__code__, dict(f.__globals__, skia=_Skia()), 'paths', f.__defaults__)
