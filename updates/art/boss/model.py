"""Baron Blackout and the Snuffer: Dark Tower's boss as a small 3D model (updates patch;
original design, ours).

Baron Blackout is a pudgy, grumpy bat who can't stand light: dark purple fur, big ears with
pink insides, a pale lilac muzzle, yellow eyes under heavy brows, two small fangs, a gold
monocle, a little black top hat with a red band and a red cape collar. He flies the Snuffer:
an iron flying machine shaped like a candle snuffer's bell, its wide mouth forward and
glowing violet inside (it puts lights out), with brass bands and rivets, bat-wing sails and a
brass pusher propeller. Rendered with Rusty's renderer (updates/art/rusty/model.py) so he is
lit and edged as the racers are.

    build(propeller_spin=True, phase=0) -> Mesh;  render / sprite as in the Rusty model

The nose (the bell's mouth) is +x, up is +y.
"""
import math
import os
import sys

import numpy as np

import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "rusty_model", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rusty", "model.py"))
rm = importlib.util.module_from_spec(_spec)              # the shared renderer and shapes
_spec.loader.exec_module(rm)

FUR = (112, 64, 150)
FUR_LIGHT = (150, 100, 186)
FUR_DARK = (70, 40, 100)
MUZZLE = (214, 186, 232)
EAR_IN = (240, 150, 190)
EYE = (255, 224, 60)
PUPIL = (24, 18, 30)
FANG = (250, 250, 246)
BROW = (54, 30, 76)
HAT = (36, 34, 44)
HAT_BAND = (210, 40, 48)
CAPE = (196, 36, 48)
GOLD = (250, 204, 64)
IRON = (82, 84, 100)
IRON_DARK = (52, 52, 66)
BRASS = (222, 170, 62)
GLOW = (176, 96, 255)
GLOW_DEEP = (96, 36, 170)
MEMBRANE = (92, 52, 124)
BONE = (150, 110, 176)

FOCUS = (-0.6, 1.9, 0.0)                     # the model's middle, for render(focus=...)


def rot_z(a):
    return [[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]


def rot_y(a):
    return [[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]


def add_bat(m, c):
    """The Baron, sitting in the cockpit; c is the middle of his head."""
    c = np.array(c, float)
    # body and cape collar
    rm.ellipsoid(m, c + (-0.3, -1.55, 0), (1.05, 1.0, 1.1), FUR, segs=(20, 12),
                 colour_fn=lambda u: FUR_LIGHT if u[0] > 0.55 and u[1] > -0.3 else FUR)
    rm.loft(m, [(c[0] - 1.0, c[1] - 0.75, 0.25, 1.15), (c[0] - 0.4, c[1] - 0.8, 0.32, 1.25),
                (c[0] + 0.35, c[1] - 0.85, 0.22, 1.05)], lambda x, a: CAPE, segs=18)
    # head
    rm.ellipsoid(m, c, (1.05, 0.95, 1.0), FUR, segs=(24, 16),
                 colour_fn=lambda u: FUR_LIGHT if u[1] > 0.5 else FUR)
    rm.ellipsoid(m, c + (0.75, -0.3, 0), (0.55, 0.42, 0.62), MUZZLE, segs=(16, 10))
    rm.ellipsoid(m, c + (1.25, -0.18, 0), (0.16, 0.12, 0.2), FUR_DARK, segs=(10, 6))     # nose
    for z in (0.17, -0.17):                                                                # fangs
        start = len(m.tris)
        rm.loft(m, [(c[0] + 1.02, c[1] - 0.52, 0.08, 0.07), (c[0] + 1.06, c[1] - 0.78, 0.01, 0.01)],
                lambda x, a: FANG, segs=6)
        for t in m.tris[start:]:
            t[0][:, 2] += z
    # eyes: yellow with dark pupils, heavy brows; a gold monocle on his right eye
    for z, mono in ((0.38, False), (-0.38, True)):
        rm.ellipsoid(m, c + (0.78, 0.22, z), (0.2, 0.26, 0.2), EYE, segs=(12, 8))
        rm.ellipsoid(m, c + (0.94, 0.2, z * 1.05), (0.07, 0.13, 0.09), PUPIL, segs=(8, 6))
        rm.ellipsoid(m, c + (0.86, 0.5, z), (0.24, 0.07, 0.24), BROW, segs=(10, 6),
                     rot=rot_z(-0.35 if z > 0 else -0.35))
        if mono:
            rm.disc(m, c + (0.99, 0.22, z), (1, 0, 0.15), 0.27, GOLD, segs=16, inner=0.21)
    # ears: tall, pointed, pink inside, a little splayed
    for z in (0.62, -0.62):
        side = 1 if z > 0 else -1
        start = len(m.tris)
        rm.loft(m, [(c[0] - 0.2, c[1] + 0.55, 0.18, 0.42), (c[0] - 0.25, c[1] + 1.25, 0.12, 0.3),
                    (c[0] - 0.35, c[1] + 1.85, 0.02, 0.04)],
                lambda x, a: EAR_IN if math.cos(a) > 0.55 else FUR, segs=12)
        for t in m.tris[start:]:
            t[0][:, 2] += z + side * (t[0][:, 1] - c[1] - 0.55) * 0.35
    # top hat between the ears
    hc = c + (-0.15, 0.9, 0)
    rm.disc(m, hc, (0, 1, 0), 0.8, HAT, segs=18)
    rm.cylinder(m, hc + (0, 0.02, 0), hc + (0, 0.28, 0), 0.47, HAT_BAND, segs=16)     # the band
    rm.cylinder(m, hc + (0, 0.28, 0), hc + (0, 1.05, 0), 0.46, HAT, segs=16)          # the crown
    rm.disc(m, hc + (0, 1.05, 0), (0, 1, 0), 0.46, HAT, segs=16)
    # his little wing-hands on the cockpit rim
    for z in (1.1, -1.1):
        rm.ellipsoid(m, c + (0.45, -1.45, z), (0.55, 0.22, 0.28), FUR_DARK, segs=(10, 6), rot=rot_z(-0.3))


def add_sail(m, root_x, side):
    """A bat-wing sail: membrane panels between bony fingers, scalloped trailing edge."""
    fingers = [(1.6, 1.0), (0.4, 0.9), (-0.9, 0.4), (-2.2, -0.4)]   # (x at tip, rise at tip)
    root = np.array([root_x, 0.9, side * 1.9])
    tips = [np.array([root_x + dx, 1.4 + rise, side * (6.4 - 0.5 * abs(dx))]) for dx, rise in fingers]
    elbow = np.array([root_x + 1.0, 2.2, side * 3.4])
    for t in tips:
        rm.cylinder(m, elbow, t, 0.09, BONE, segs=6)
    rm.cylinder(m, root, elbow, 0.14, BONE, segs=8)
    for a, b in zip(tips, tips[1:]):
        mid = (a + b) / 2 + np.array([0.15, -0.25, -side * 0.35])       # the scallop between
        for tri in ((elbow, a, mid), (elbow, mid, b)):
            n = np.cross(tri[1] - tri[0], tri[2] - tri[0])
            n = n / (np.linalg.norm(n) or 1)
            m.add(list(tri), [n] * 3, MEMBRANE)
            m.add(list(tri)[::-1], [-n] * 3, MEMBRANE)
    back = np.array([root_x - 2.0, 0.7, side * 2.0])
    for tri in ((root, elbow, tips[-1]), (root, tips[0], elbow), (root, tips[-1], back)):
        n = np.cross(tri[1] - tri[0], tri[2] - tri[0])
        n = n / (np.linalg.norm(n) or 1)
        m.add(list(tri), [n] * 3, MEMBRANE)
        m.add(list(tri)[::-1], [-n] * 3, MEMBRANE)


def build(propeller_spin=True, phase=0):
    m = rm.Mesh()

    # the Snuffer's bell: iron, flaring to a wide mouth at the front, brass bands
    def bell(x, a):
        if abs(x - 2.95) < 0.18 or abs(x - 0.2) < 0.14 or abs(x + 2.4) < 0.12:
            return BRASS
        return IRON if math.sin(a) > -0.35 else IRON_DARK
    rm.loft(m, [(-3.6, 0.2, 0.35, 0.35), (-3.0, 0.2, 0.95, 0.95), (-1.8, 0.15, 1.4, 1.4),
                (-0.4, 0.1, 1.6, 1.6), (1.0, 0.05, 1.8, 1.8), (2.3, 0.0, 2.15, 2.15),
                (3.0, 0.0, 2.45, 2.45), (3.15, 0.0, 2.45, 2.45)], bell, segs=32)
    # the mouth: a glowing violet hollow (unlit, so it glows in the shade too)
    rm.disc(m, (3.16, 0.0, 0), (1, 0, 0), 2.25, GLOW, segs=32, lit=False,
            ring=lambda k: GLOW if k % 2 else (196, 128, 255))
    rm.disc(m, (3.17, 0.0, 0), (1, 0, 0), 1.35, GLOW_DEEP, segs=24, lit=False)
    # rivets round the brass band at the mouth
    for k in range(16):
        a = 2 * math.pi * k / 16
        rm.ellipsoid(m, (2.95, 2.48 * math.sin(a), 2.48 * math.cos(a)), (0.12, 0.12, 0.12), BRASS, segs=(6, 4))
    # the snuffer's handle as a tail boom, with a curl, and the pusher propeller
    rm.loft(m, [(-3.6, 0.25, 0.22, 0.22), (-5.2, 0.55, 0.2, 0.2), (-5.9, 0.9, 0.22, 0.22)],
            lambda x, a: BRASS, segs=10)
    rm.ellipsoid(m, (-6.05, 0.95, 0), (0.35, 0.35, 0.35), BRASS, segs=(10, 6))
    if propeller_spin:
        rm.disc(m, (-6.3, 0.95, 0), (1, 0, 0), 1.15, (236, 232, 220), segs=32, inner=0.3, lit=False,
                ring=lambda k: (200, 150, 60) if (k + phase) % 8 in (0, 1) else (240, 236, 226))
    # a tail fin shaped like a candle flame, upside down (snuffed): iron with a brass edge
    rm.loft(m, [(-5.0, 1.3, 0.7, 0.1), (-4.4, 1.5, 0.95, 0.12), (-3.9, 1.2, 0.5, 0.1)],
            lambda x, a: IRON if x > -4.9 else BRASS, segs=12)
    # bat-wing sails
    for side in (1, -1):
        add_sail(m, -0.6, side)
    # cockpit: a brass rim on top of the bell, the Baron in it
    rm.disc(m, (-0.6, 1.72, 0), (0, 1, 0), 1.45, BRASS, segs=24, inner=1.1)
    bat = rm.Mesh()
    add_bat(bat, (-0.5, 3.6, 0.0))
    seat = np.array([-0.6, 1.6, 0.0])
    for v, n, col, lit in bat.tris:                     # the Baron a third bigger
        m.add((v - seat) * 1.35 + seat, n, col, lit)
    return m


def render(view, size=256, scale=None, mesh=None):
    return rm.render(view, size, scale=scale or size / 15.0, mesh=mesh or build(), focus=FOCUS)


def sprite(view, px=64, oversample=4, mesh=None):
    big = render(view, px * oversample, mesh=mesh)
    return _sprite(big, px)


def _sprite(big, px):
    from PIL import Image
    small = big.resize((px, px), Image.LANCZOS)
    a = np.asarray(small).astype(float)
    mask = a[..., 3] > 110
    rgb = np.clip(a[..., :3] / np.maximum(a[..., 3:4] / 255.0, 1e-3), 0, 255)
    edge = mask & ~(np.roll(mask, 1, 0) & np.roll(mask, -1, 0) & np.roll(mask, 1, 1) & np.roll(mask, -1, 1))
    rgb[edge] *= 0.55
    out = np.zeros((px, px, 4), np.uint8)
    out[..., :3] = rgb.astype(np.uint8)
    out[..., 3] = mask * 255
    return Image.fromarray(out, "RGBA")
