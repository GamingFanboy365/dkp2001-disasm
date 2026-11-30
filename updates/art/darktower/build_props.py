#!/usr/bin/env python3
"""Dark Tower's props (updates patch; original designs, ours): small 3D models rendered with
Rusty's renderer (updates/art/rusty/model.py) into the game's sprite format, as the racers'
sprites are (updates/art/rusty/build_sprite.py). Drawn to the standard of Rare's own level
objects (the gun hut, the pumpkin, the mine): each fills its 64-pixel frame, has its own
16-colour palette, rounded shading with a highlight, surface detail (panel seams, rivets,
hazard stripes like the ground's pads) and, where it suits, a face.

    python3 updates/art/darktower/build_props.py

writes, next to this script, NAME.bin (three levels of detail, 64/32/16 pixels; the orb
16/8) and NAME_pal.bin for each prop, and props.png (every frame, to look at):
  lamp     frame 0 dark (smoky violet glass), 1 lit (glowing gold)
  turret   frame 0 watching (an angry red eye), 1 stunned (eye out, sparks, smoke)
  socket   frame 0 idle (a small gloom with mean eyes), 1 about to snuff a lamp (big, crackling)
  spark    frames 0 and 1 a cable end sparking, 2 fizzled (a wisp of smoke)
  core     frame 0 sealed (a dark crystal in an iron cage), 1 open (the cage open, empty)
  orb      the gloom orb the turrets and the Baron fire (with eyes)
"""
import importlib.util
import math
import os
import struct

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
RUSTY = os.path.join(HERE, "..", "rusty")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


rm = _load("rusty_model", os.path.join(RUSTY, "model.py"))
bs = _load("rusty_build_sprite", os.path.join(RUSTY, "build_sprite.py"))

IRON_D, IRON, IRON_L = (58, 60, 78), (112, 116, 138), (176, 180, 200)
VIO_D, VIO, VIO_L = (60, 26, 104), (126, 66, 196), (198, 156, 255)
AMBER, GOLD, PALE = (226, 120, 20), (255, 206, 50), (255, 252, 214)
BRASS, BRASS_L, BRASS_D = (212, 160, 56), (250, 220, 120), (140, 92, 30)
RED = (232, 40, 44)
HAZARD_Y, HAZARD_K = (250, 206, 40), (34, 30, 36)
SMOKE = (150, 142, 164)
CABLE, CABLE_D = (206, 36, 40), (120, 20, 26)
PUPIL = (20, 14, 24)

VIEW = (24, 180)                  # a little above, from the front: a billboard


def lathe(m, profile, colour_fn, segs=24, lit=True):
    """A surface of revolution about y: profile is [(y, radius), ...] bottom to top;
    colour_fn(y, angle, k) gives each facet's colour (k = profile index)."""
    P, N, C = [], [], []
    for k, (y, r) in enumerate(profile):
        ya, ra = profile[max(k - 1, 0)]
        yb, rb = profile[min(k + 1, len(profile) - 1)]
        dy, dr = yb - ya, rb - ra
        nr, ny = dy, -dr                                  # normal in the (r, y) plane
        ln = math.hypot(nr, ny) or 1
        nr, ny = nr / ln, ny / ln
        rp, rn, rc = [], [], []
        for j in range(segs):
            a = 2 * math.pi * j / segs
            ca, sa = math.cos(a), math.sin(a)
            rp.append(np.array([r * ca, y, r * sa]))
            rn.append(np.array([nr * ca, ny, nr * sa]))
            rc.append(colour_fn(y, a, k))
        P.append(rp), N.append(rn), C.append(rc)
    rm._grid(m, P, N, C, lit=lit)
    for k, sgn in ((0, -1), (len(profile) - 1, 1)):      # caps
        y, r = profile[k]
        if r < 1e-6:
            continue
        c = np.array([0, y, 0.0])
        n = np.array([0, sgn, 0.0])
        for j in range(segs):
            j2 = (j + 1) % segs
            tri = [c, P[k][j], P[k][j2]] if sgn < 0 else [c, P[k][j2], P[k][j]]
            m.add(tri, [n] * 3, C[k][j], lit)


def emissive(m, colours):
    """The mesh with every triangle of the given colours unlit (lights glow)."""
    out = rm.Mesh()
    for v, n, col, l in m.tris:
        out.add(v, n, col, l and col not in colours)
    return out


def hazard(n):
    return lambda y, a, k: HAZARD_Y if (int((a / (2 * math.pi)) * n) % 2) else HAZARD_K


def eyes(m, centre, spread, size, iris, lid):
    """Two mean eyes looking out along +x from `centre`, under slanted brows."""
    cx, cy, cz = centre
    for s in (1, -1):
        z = cz + s * spread
        rm.ellipsoid(m, (cx, cy, z), (size * 0.45, size, size * 0.8), iris, segs=(10, 8))
        rm.ellipsoid(m, (cx + size * 0.35, cy - size * 0.1, z - s * size * 0.15),
                     (size * 0.2, size * 0.45, size * 0.35), PUPIL, segs=(8, 6))
        t = s * 0.45
        rot = [[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]]
        rm.ellipsoid(m, (cx + size * 0.2, cy + size * 0.95, z), (size * 0.35, size * 0.22, size * 1.05),
                     lid, rot=rot, segs=(8, 6))


# ---------------------------------------------------------------- the props
def lamp(lit):
    m = rm.Mesh()
    lathe(m, [(0, 2.3), (0.45, 2.3), (0.55, 2.0), (0.9, 1.9)],
          lambda y, a, k: hazard(12)(y, a, k) if k < 2 else IRON_D, segs=24)
    lathe(m, [(0.9, 0.85), (1.3, 0.6), (3.8, 0.5), (4.2, 0.62)],              # fluted iron post
          lambda y, a, k: IRON_L if math.cos(a * 8) > 0.6 else (IRON if math.cos(a * 8) > -0.4 else IRON_D), segs=24)
    lathe(m, [(1.1, 0.95), (1.4, 0.95)], lambda y, a, k: BRASS, segs=16)
    lathe(m, [(4.1, 1.35), (4.3, 1.5), (4.6, 1.3)],
          lambda y, a, k: BRASS_L if math.cos(a - 2.2) > 0.4 else BRASS, segs=20)
    if lit:
        gl = lambda y, a, k: (PALE if (y > 6.1 and math.cos(a - 2.4) > 0.0) or abs(y - 5.8) < 0.6
                              else (GOLD if y > 5.0 else AMBER))
    else:
        gl = lambda y, a, k: ((150, 128, 186) if (math.cos(a - 2.4) > 0.75 and 5.2 < y < 6.8)
                              else ((92, 70, 128) if y > 5.4 else (66, 48, 96)))
    lathe(m, [(4.6, 1.0), (5.0, 1.6), (5.9, 1.85), (6.8, 1.6), (7.2, 1.1)], gl, segs=24)
    for k in range(6):                                    # cage ribs
        a = k * math.pi / 3 + math.pi / 6
        pts = [(1.25 * math.cos(a), 4.6, 1.25 * math.sin(a)), (1.95 * math.cos(a), 5.9, 1.95 * math.sin(a)),
               (1.2 * math.cos(a), 7.2, 1.2 * math.sin(a))]
        rm.cylinder(m, pts[0], pts[1], 0.13, BRASS, segs=6)
        rm.cylinder(m, pts[1], pts[2], 0.13, BRASS, segs=6)
    lathe(m, [(7.1, 1.5), (7.4, 1.6), (7.9, 1.2), (8.4, 0.6), (8.7, 0.25), (9.0, 0.0)],
          lambda y, a, k: BRASS_L if math.cos(a - 2.2) > 0.5 else (BRASS if y > 7.3 else BRASS_D), segs=24)
    rm.ellipsoid(m, (0, 9.15, 0), (0.32, 0.32, 0.32), BRASS_L, segs=(8, 6))
    if lit:
        return emissive(m, (PALE, GOLD, AMBER)), GOLD
    return m, None


def turret(stunned):
    m = rm.Mesh()
    lathe(m, [(0, 3.3), (0.6, 3.3), (0.75, 3.0), (1.1, 2.9)],
          lambda y, a, k: hazard(16)(y, a, k) if k < 2 else IRON_D, segs=32)

    def dome(y, a, k):
        if abs(math.sin(a * 4)) < 0.12 or abs(y - 2.2) < 0.12:               # panel seams
            return IRON_D
        if math.cos(a - 2.3) > 0.55 and y > 2.6:
            return IRON_L
        return IRON
    lathe(m, [(1.1, 3.0), (1.6, 3.0), (2.4, 2.85), (3.2, 2.45), (3.9, 1.8), (4.35, 1.0), (4.55, 0.0)], dome, segs=32)
    for k in range(12):                                    # rivets
        a = 2 * math.pi * k / 12
        rm.ellipsoid(m, (3.0 * math.cos(a), 1.75, 3.0 * math.sin(a)), (0.2, 0.2, 0.2), BRASS_L, segs=(6, 4))
    rm.cylinder(m, (2.0, 2.0, 0), (4.6, 2.1, 0), 0.62, IRON_D, segs=14)       # barrel toward us
    rm.cylinder(m, (4.3, 2.1, 0), (4.9, 2.12, 0), 0.8, BRASS, segs=14)
    rm.disc(m, (4.92, 2.12, 0), (1, 0, 0), 0.8, BRASS_D, segs=14, inner=0.45)
    rm.disc(m, (4.93, 2.12, 0), (1, 0, 0), 0.45, PUPIL, segs=12)
    eye_col = (70, 54, 64) if stunned else RED                                 # one big angry eye
    rm.ellipsoid(m, (2.55, 3.25, 0), (0.6, 0.62, 1.05), eye_col, segs=(14, 10))
    if not stunned:
        rm.ellipsoid(m, (3.0, 3.2, 0), (0.25, 0.32, 0.38), (255, 200, 190), segs=(8, 6))
    rot = [[math.cos(-0.35), -math.sin(-0.35), 0], [math.sin(-0.35), math.cos(-0.35), 0], [0, 0, 1]]
    rm.ellipsoid(m, (2.45, 3.85, 0), (0.75, 0.3, 1.35), IRON_D, rot=rot, segs=(10, 6))  # its lid
    if stunned:                                            # sparks and a puff of smoke
        for k in range(7):
            a = k * math.pi / 3.5 + 0.2
            p0 = np.array([2.3, 4.2 + 0.3 * math.sin(a), 1.1 * math.cos(a)])
            p1 = p0 + [0.5, 1.1 * abs(math.sin(a)) + 0.4, 1.2 * math.cos(a)]
            rm.cylinder(m, p0, p1, 0.1, GOLD if k % 2 else PALE, segs=4)
        for j, (y, r) in enumerate(((5.0, 0.6), (5.8, 0.75))):
            rm.ellipsoid(m, (0.5, y, 0.6 * (j - 0.5)), (r, r * 0.8, r), SMOKE, segs=(10, 6))
        return emissive(m, (GOLD, PALE)), None
    return emissive(m, (RED, (255, 200, 190))), None


def gloom(m, centre, r, active):
    """A little ball of darkness with mean yellow eyes (the sockets' and the orb's)."""
    cx, cy, cz = centre
    rm.ellipsoid(m, centre, (r, r, r), VIO, segs=(20, 14),
                 colour_fn=lambda u: VIO_L if (u[1] > 0.45 and u[0] < 0.25) else (VIO if u[1] > -0.35 else VIO_D))
    eyes(m, (cx + r * 0.78, cy + r * 0.12, cz), r * 0.4, r * 0.32, GOLD, VIO_D)
    if active:
        for k in range(6):
            a = k * math.pi / 3 + 0.25
            p0 = np.array([cx + r * 0.2 * math.cos(a), cy + r * 0.85 * math.sin(a), cz + r * 0.9 * math.cos(a)])
            mid = p0 + [0.3, r * 0.5 * math.sin(a) + 0.2, r * 0.55 * math.cos(a)]
            p1 = mid + [0.1, r * 0.45 * math.sin(2 * a), r * 0.5 * math.cos(a)]
            rm.cylinder(m, p0, mid, 0.09, VIO_L, segs=4)
            rm.cylinder(m, mid, p1, 0.07, PALE, segs=4)


def socket(active):
    m = rm.Mesh()
    hexr = [(2.6 * math.cos(k * math.pi / 3), 2.6 * math.sin(k * math.pi / 3)) for k in range(6)]
    lathe(m, [(0, 2.7), (0.5, 2.7), (0.7, 2.2)], lambda y, a, k: IRON_D, segs=6)
    for k in range(6):                                     # brass hex rim with violet studs
        (x0, z0), (x1, z1) = hexr[k], hexr[(k + 1) % 6]
        rm.cylinder(m, (x0, 0.75, z0), (x1, 0.75, z1), 0.32, BRASS if k % 2 else BRASS_L, segs=8)
        rm.ellipsoid(m, (x0, 0.95, z0), (0.36, 0.3, 0.36), VIO_L, segs=(8, 6))
    r = 1.9 if active else 1.35
    gloom(m, (0, 1.0 + r, 0), r, active)
    return emissive(m, (VIO_L, PALE, GOLD) if active else (GOLD,)), None


def spark(k):
    m = rm.Mesh()
    lathe(m, [(0, 1.3), (0.5, 1.3), (0.7, 1.0)], lambda y, a, j: IRON_D, segs=12)
    rm.cylinder(m, (-1.5, 0.9, 0.0), (0.0, 1.0, 0.0), 0.75, CABLE, segs=12)        # the cable's end
    lathe(m, [(0.7, 0.95), (1.1, 1.05), (1.5, 0.95)],
          lambda y, a, j: BRASS_L if math.cos(a - 2.2) > 0.4 else BRASS, segs=14)
    rm.ellipsoid(m, (0, 1.55, 0), (0.7, 0.4, 0.7), CABLE_D, segs=(10, 6))
    if k < 2:
        rng = np.random.default_rng(11 + k)
        for j in range(10):
            a = rng.uniform(0, 2 * math.pi)
            e = rng.uniform(0.25, 1.3)
            d = np.array([math.cos(a) * math.cos(e), math.sin(e), math.sin(a) * math.cos(e)])
            p0 = np.array([0, 1.8, 0])
            p1 = p0 + d * rng.uniform(1.6, 3.0)
            mid = (p0 + p1) / 2 + rng.normal(0, 0.3, 3)
            col = GOLD if j % 3 else PALE
            rm.cylinder(m, p0, mid, 0.11, col, segs=4)
            rm.cylinder(m, mid, p1, 0.08, col, segs=4)
        rm.ellipsoid(m, (0, 1.85, 0), (0.45, 0.45, 0.45), PALE, segs=(8, 6))
    else:
        for j, (y, r) in enumerate(((2.2, 0.5), (3.0, 0.65), (3.9, 0.55))):
            rm.ellipsoid(m, (0.3 * math.sin(j * 2), y, 0.2 * j), (r, r * 0.8, r), SMOKE, segs=(10, 6))
    return emissive(m, (GOLD, PALE)), None


def core(open_):
    m = rm.Mesh()
    lathe(m, [(0, 3.9), (0.6, 3.9), (0.8, 3.5), (1.1, 3.4)],
          lambda y, a, k: hazard(16)(y, a, k) if k < 2 else IRON_D, segs=8)
    lathe(m, [(1.1, 3.1), (1.4, 3.1), (1.6, 2.8)],
          lambda y, a, k: BRASS_L if math.cos(a - 2.2) > 0.4 else BRASS, segs=8)
    if not open_:                                          # the crystal: faceted, glowing within
        top, mid, bot = np.array([0, 8.4, 0]), 5.0, 1.6
        pts = [np.array([2.0 * math.cos(k * math.pi / 4), mid + 0.4 * (k % 2), 2.0 * math.sin(k * math.pi / 4)])
               for k in range(8)]
        for k in range(8):
            a, b = pts[k], pts[(k + 1) % 8]
            facet = VIO_L if k in (3, 4) else (VIO if k % 2 else (96, 48, 160))
            for tri, shade in (((top, a, b), facet), ((np.array([0, bot, 0]), b, a), VIO_D)):
                n = np.cross(tri[1] - tri[0], tri[2] - tri[0])
                n = n / (np.linalg.norm(n) or 1)
                if (shade != VIO_D and n[1] < 0) or (shade == VIO_D and n[1] > 0):
                    n = -n
                m.add(list(tri), [n] * 3, shade)
        rm.ellipsoid(m, (1.2, 5.6, 0.2), (0.25, 0.9, 0.25), PALE, segs=(6, 6))       # a glint
    for k in range(8):                                     # cage bars
        a = k * math.pi / 4 + math.pi / 8
        lean = 1.0 if open_ else 0.0
        p0 = (3.0 * math.cos(a), 1.5, 3.0 * math.sin(a))
        p1 = ((3.0 + lean * 1.8) * math.cos(a), 7.6 - lean * 1.2, (3.0 + lean * 1.8) * math.sin(a))
        rm.cylinder(m, p0, p1, 0.24, IRON_L if math.cos(a - 2.3) > 0 else IRON, segs=6)
        if not open_:
            rm.cylinder(m, p1, (0, 9.3, 0), 0.22, IRON_L, segs=6)
    if not open_:
        lathe(m, [(7.4, 3.15), (7.8, 3.15)], lambda y, a, k: BRASS, segs=16)
        rm.ellipsoid(m, (0, 9.45, 0), (0.6, 0.5, 0.6), BRASS_L, segs=(10, 6))
    return emissive(m, (PALE, VIO_L, VIO, (96, 48, 160))), None


def orb():
    m = rm.Mesh()
    gloom(m, (0, 0, 0), 1.0, False)
    return emissive(m, (GOLD,)), None


# ---------------------------------------------------------------- rendering
def render(mesh, px, focus, span, halo=None):
    over = 4
    big = rm.render(VIEW, px * over, scale=px * over / span, mesh=mesh, focus=focus)
    small = big.resize((px, px), Image.LANCZOS)
    a = np.asarray(small).astype(float)
    mask = a[..., 3] > 110
    rgb = np.clip(a[..., :3] / np.maximum(a[..., 3:4] / 255.0, 1e-3), 0, 255)
    edge = mask & ~(np.roll(mask, 1, 0) & np.roll(mask, -1, 0) & np.roll(mask, 1, 1) & np.roll(mask, -1, 1))
    rgb[edge] *= 0.5
    out = np.zeros((px, px, 4), np.uint8)
    out[..., :3] = rgb.astype(np.uint8)
    out[..., 3] = mask * 255
    if halo is not None:                                   # a lit lamp's glow: a halo and rays
        lit = np.all(np.abs(out[..., :3].astype(int) - halo) < 60, axis=-1) & mask
        if lit.any():
            ys, xs = np.nonzero(lit)
            cy, cx = ys.mean(), xs.mean()
            yy, xx = np.mgrid[0:px, 0:px]
            d = np.hypot(yy - cy, xx - cx)
            ang = np.arctan2(yy - cy, xx - cx)
            rays = (np.cos(ang * 8) > 0.55) & (d < px * 0.36) & (d > px * 0.12)
            ring = d < px * 0.2
            add = (rays | ring) & ~mask
            out[add, :3] = np.where(ring[add][:, None], np.array(PALE), np.array(GOLD))
            out[add, 3] = 255
    return Image.fromarray(out, "RGBA")


def palette(images, keep=()):
    """15 colours (index 0 is transparent) for one prop: its accent colours `keep` (an eye,
    a glow, hazard yellow: small areas a plain median cut would lose), then a median cut of
    the rest of its pixels."""
    px = np.concatenate([np.asarray(im)[..., :3][np.asarray(im)[..., 3] > 0] for im in images]).astype(int)
    keep = [np.array(c) for c in keep]
    rest = px
    for c in keep:
        rest = rest[np.abs(rest - c).sum(1) > 60]
    strip = Image.fromarray(rest.astype(np.uint8).reshape(1, -1, 3), "RGB")
    n = 15 - len(keep)
    q = strip.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    pal = np.array(q.getpalette()[:3 * n]).reshape(n, 3)
    return np.vstack([np.array(keep).reshape(-1, 3), pal]).astype(int)


PROPS = [   # name, frames, focus, span (model units across the frame), sizes, accents kept
    ("lamp", [lambda: lamp(False), lambda: lamp(True)], (0, 4.6, 0), 9.6, (64, 32, 16),
     (GOLD, PALE, HAZARD_Y)),
    ("turret", [lambda: turret(False), lambda: turret(True)], (0.8, 2.9, 0), 10.0, (64, 32, 16),
     (RED, (255, 200, 190), HAZARD_Y, GOLD)),
    ("socket", [lambda: socket(False), lambda: socket(True)], (0, 2.4, 0), 7.4, (64, 32, 16),
     (GOLD, VIO_L, PALE)),
    ("spark", [lambda: spark(0), lambda: spark(1), lambda: spark(2)], (-0.2, 2.2, 0), 6.6, (64, 32, 16),
     (GOLD, PALE, CABLE)),
    ("core", [lambda: core(False), lambda: core(True)], (0, 4.8, 0), 10.2, (64, 32, 16),
     (VIO_L, PALE, HAZARD_Y)),
    ("orb", [orb], (0, 0, 0), 2.4, (16, 8), (GOLD,)),
]
CODES = {64: (3, 32), 32: (2, 16), 16: (1, 8), 8: (0, 4)}


def main():
    sheet_items = []
    for name, builders, focus, span, sizes, keep in PROPS:
        meshes = [b() for b in builders]
        frames = {px: [render(mm, px, focus, span, h) for mm, h in meshes] for px in sizes}
        pal = palette([im for ims in frames.values() for im in ims], keep)
        data = bytearray()
        for k, px in enumerate(sizes):
            code, radius = CODES[px]
            idx = [bs.index_frame(im, pal) for im in frames[px]]
            data += bs.level(idx, code, radius, k == len(sizes) - 1)
            if k == 0:
                sheet_items += [(i, pal) for i in idx]
        open(os.path.join(HERE, name + ".bin"), "wb").write(data)
        gba = bytearray(2)
        for r, g, b in pal:
            gba += struct.pack("<H", (r >> 3) | (g >> 3) << 5 | (b >> 3) << 10)
        open(os.path.join(HERE, name + "_pal.bin"), "wb").write(gba)
        print(f"{name}.bin {len(data)} bytes, {len(builders)} frames")
    w = sum(i.shape[1] for i, _ in sheet_items)
    sheet = Image.new("RGB", (w, 64), (60, 70, 80))
    x = 0
    for idx, pal in sheet_items:
        cols = [(60, 70, 80)] + [tuple(int(v) for v in c) for c in pal]
        h, wd = idx.shape
        pic = Image.new("RGB", (wd, h))
        pic.putdata([cols[v] for v in idx.flatten()])
        sheet.paste(pic, (x, 64 - h))
        x += wd
    sheet.resize((sheet.width * 2, 128), Image.NEAREST).save(os.path.join(HERE, "props.png"))


if __name__ == "__main__":
    main()
