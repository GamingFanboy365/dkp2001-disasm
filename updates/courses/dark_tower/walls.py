#!/usr/bin/env python3
"""Dark Tower's invisible walls (updates patch, ours): the arena is a square, so the wall
grid (the format of updates/code/walls.s: 64x64 cells of 16 units, 0 open, else 0x80 | the
direction back in, in 128ths of a turn) keeps planes within BOUNDS.

    python3 updates/courses/dark_tower/walls.py   -> walls.bin next to this
"""
import math
import os

BOUNDS = (40, 40, 984, 984)          # x0, z0, x1, z1 in world units: inside Rare's arena


def main():
    x0, z0, x1, z1 = BOUNDS
    grid = bytearray(64 * 64)
    for j in range(64):
        for i in range(64):
            px, pz = 16 * i + 8, 16 * j + 8
            qx, qz = min(max(px, x0), x1), min(max(pz, z0), z1)
            if (qx, qz) != (px, pz):
                h = math.atan2(qx - px, qz - pz) / (2 * math.pi) * 128
                grid[j * 64 + i] = 0x80 | (int(round(h)) & 127)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "walls.bin")
    open(out, "wb").write(grid)


if __name__ == "__main__":
    main()
