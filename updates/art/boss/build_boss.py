#!/usr/bin/env python3
"""Baron Blackout in the Snuffer as an in-game sprite (updates patch; ours): the model
(model.py) from the 65 angles the game draws planes from, at three levels of detail, in the
racers' sprite format, exactly as Rusty's plane is made (updates/art/rusty/build_sprite.py).

    python3 updates/art/boss/build_boss.py

writes boss.bin (64/32/16 pixels), boss_pal.bin (16 colours, 0 transparent) and boss.png
(the 65 full-size frames, to look at).
"""
import importlib.util
import os
import struct
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model  # noqa: E402  (the boss's model)

_spec = importlib.util.spec_from_file_location(
    "rusty_build_sprite", os.path.join(HERE, "..", "rusty", "build_sprite.py"))
bs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bs)

SEEDS = [
    (30, 22, 40),                                          # the dark edge, pupils, hat
    (52, 52, 66), (86, 88, 104), (140, 142, 160),          # iron: shade, body, light
    (70, 40, 100), (112, 64, 150), (160, 110, 196),        # fur: shade, body, light
    (214, 186, 232),                                       # muzzle
    (196, 36, 48),                                         # cape, hat band
    (222, 170, 62), (250, 214, 100),                       # brass, gold
    (100, 40, 176), (186, 120, 255),                       # the mouth's glow
    (255, 224, 60),                                        # eyes
    (240, 236, 226),                                       # propeller, fangs
]
LEVELS = ((64, 3, 32), (32, 2, 16), (16, 1, 8))


def main():
    mesh = model.build()
    renders = {px: [model.sprite(bs.view_of(f), px=px, mesh=mesh) for f in range(65)] for px, _, _ in LEVELS}
    bs.SEEDS = SEEDS
    pal = bs.palette(renders[64])
    data = bytearray()
    for k, (px, code, radius) in enumerate(LEVELS):
        idx = [bs.index_frame(im, pal) for im in renders[px]]
        data += bs.level(idx, code, radius, k == len(LEVELS) - 1)
    open(os.path.join(HERE, "boss.bin"), "wb").write(data)
    gba = bytearray(2)
    for r, g, b in pal:
        gba += struct.pack("<H", (r >> 3) | (g >> 3) << 5 | (b >> 3) << 10)
    open(os.path.join(HERE, "boss_pal.bin"), "wb").write(gba)
    sheet = Image.new("RGBA", (65 * 64, 64), (60, 70, 80, 255))
    for f, im in enumerate(renders[64]):
        sheet.alpha_composite(im, (f * 64, 0))
    sheet.convert("RGB").save(os.path.join(HERE, "boss.png"))
    print(f"boss.bin {len(data)} bytes; palette {len(gba)} bytes")


if __name__ == "__main__":
    main()
