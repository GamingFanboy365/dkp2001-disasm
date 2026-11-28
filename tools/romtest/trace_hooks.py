#!/usr/bin/env python3
"""Add the three trace hooks cover.c needs (instruction execution, loads and stores) to an
mGBA source tree. Python standard library only.

    python3 tools/romtest/trace_hooks.py path/to/mgba

Each hook is a function pointer, null unless a program sets it, called at the top of an
mGBA function: the step functions in src/arm/arm.c and the load/store functions in
src/gba/memory.c. The functions are found by name, and only our lines are added (this file
holds no mGBA source). Running it again on a tree that has the hooks changes nothing.
"""
import os
import re
import sys

LOAD = "\tif (gbaTraceLoad) gbaTraceLoad(address, cpu->gprs[ARM_PC], {});"
STORE = "\tif (gbaTraceStore) gbaTraceStore(address, (uint32_t) value, cpu->gprs[ARM_PC], {});"
EXEC = "\tif (armTraceExec) armTraceExec(cpu->gprs[ARM_PC] - {}, {});"

HOOKS = {
    "src/gba/memory.c": {
        "declare_before": "GBALoad32",
        "declare": ["void (*gbaTraceStore)(uint32_t address, uint32_t value, uint32_t pc, int size) = 0;",
                    "void (*gbaTraceLoad)(uint32_t address, uint32_t pc, int kind) = 0;", ""],
        "calls": {"GBALoad32": LOAD.format(0), "GBALoad16": LOAD.format(2), "GBALoad8": LOAD.format(3),
                  "GBALoadMultiple": LOAD.format(1), "GBAStore32": STORE.format(4),
                  "GBAStore16": STORE.format(2), "GBAStore8": STORE.format(1)},
    },
    "src/arm/arm.c": {
        "declare_before": "ARMStep",
        "declare": ["void (*armTraceExec)(uint32_t pc, int thumb) = 0;", ""],
        "calls": {"ARMStep": EXEC.format(8, 0), "ThumbStep": EXEC.format(4, 1)},
    },
}


def definition(lines, name):
    """The line that opens function `name`'s definition (its signature, ending in "{")."""
    pat = re.compile(r"^[A-Za-z].*\b" + re.escape(name) + r"\(.*\)\s*\{\s*$")
    hits = [k for k, ln in enumerate(lines) if pat.match(ln)]
    if len(hits) != 1:
        raise SystemExit(f"found {len(hits)} definitions of {name}(): is this mGBA's source?")
    return hits[0]


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    for rel, h in HOOKS.items():
        path = os.path.join(sys.argv[1], rel)
        with open(path) as f:
            lines = f.read().split("\n")
        if h["declare"][0] in lines:
            print(f"{rel}: hooks already there")
            continue
        for name, call in h["calls"].items():
            k = definition(lines, name)
            lines.insert(k + 1, call)
        k = definition(lines, h["declare_before"])
        lines[k:k] = h["declare"]
        with open(path, "w") as f:
            f.write("\n".join(lines))
        print(f"{rel}: {len(h['calls'])} hooks added")


if __name__ == "__main__":
    main()
