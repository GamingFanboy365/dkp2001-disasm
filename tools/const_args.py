#!/usr/bin/env python3
"""Which sound effects are ever played, and which sprite-table entries are ever set?

    python3 tools/const_args.py sfx       # sound ids reaching audio_new_fx[_with_dur]
    python3 tools/const_args.py sprites   # sprite numbers reaching the sprite slots

Both are answered from the generated disassembly (asm/src, original build: the .else halves of
our .ifdef blocks) and the ROM's tables. For each call or store the tool searches backwards for
the constant its register holds, through fall-through and through every branch to a label on
the way (so "movs r0, #35; b shared_call" is found). Where the value isn't a constant it lists
the place. For sounds, the tables those places read are added below and anything else shows
up as UNEXPLAINED; for sprites, the places were reviewed by hand (see the comment in sprites()).
Python standard library only.
"""
import collections
import glob
import re
import struct
import sys

LAB = re.compile(r"^([A-Za-z_][A-Za-z_0-9.]*):")
FUNC = re.compile(r"^[A-Za-z_][A-Za-z_0-9]*:\s+@ 0[38]")


def original(path):
    """The file's lines as the original build assembles them."""
    out, st = [], []
    for line in open(path).read().split("\n"):
        t = line.strip()
        if t.startswith(".ifdef"):
            st.append("if")
        elif t.startswith(".ifndef"):
            st.append("ifn")
        elif t == ".else" and st:
            st[-1] = {"if": "else", "ifn": "elsen"}.get(st[-1], st[-1])
        elif t == ".endif" and st:
            st.pop()
        elif all(x in ("else", "ifn") for x in st):
            out.append(line)
    return out


def scan(match, reg, files=None):
    """Constants in `reg` at the instructions `match` picks: ({const: {files}}, [(file, line)])."""
    const, other = collections.defaultdict(set), []
    setc = re.compile(r"^movs?\s+%s, #(\d+)$" % reg)
    clob = re.compile(r"^(adds?|subs?|ldr|ldrb|ldrh|ldrsh|ldrsb|movs?|lsls|lsrs|asrs|ands|orrs|eors|"
                      r"muls|negs|mvns|adcs|sbcs|bics|rors)\s+%s\b" % reg)
    for path in sorted(glob.glob("asm/src/**/*.s", recursive=True)):
        name = path.split("src/", 1)[1]
        if files and not files(name):
            continue
        L = original(path)
        T = [l.split("@")[0].strip() for l in L]
        labels = {m.group(1): i for i, l in enumerate(L) if (m := LAB.match(l))}
        preds = collections.defaultdict(list)
        for i, t in enumerate(T):
            m = re.match(r"^(b[a-z]{0,2})(?:\.n)?\s+([A-Za-z_][A-Za-z_0-9.]*)$", t)
            if m and m.group(1) not in ("bl", "bx", "blx") and m.group(2) in labels:
                preds[labels[m.group(2)]].append(i)

        def isins(t):
            return bool(t) and not t.endswith(":") and not t.startswith(".")

        def jumps(t):
            return bool(re.match(r"^(b|bx)\s", t)) or bool(re.match(r"^pop\s*\{[^}]*pc", t))

        for i, t in enumerate(T):
            if not match(t):
                continue
            seen, work, unknown = set(), [i - 1], False
            while work:
                j = work.pop()
                while j >= 0 and j not in seen:
                    seen.add(j)
                    if LAB.match(L[j]):
                        work.extend(preds.get(j, []))
                        if FUNC.match(L[j]):        # the function's entry: an argument
                            unknown = True
                            break
                        j -= 1
                        continue
                    if isins(T[j]):
                        m = setc.match(T[j])
                        if m:
                            const[int(m.group(1))].add(name)
                            break
                        if clob.match(T[j]) or (reg in ("r0", "r1", "r2", "r3") and re.match(r"^bl\s", T[j])):
                            unknown = True
                            break
                        k = j - 1                   # can control fall into j from above?
                        while k >= 0 and not isins(T[k]) and not LAB.match(L[k]):
                            k -= 1
                        if k >= 0 and isins(T[k]) and jumps(T[k]):
                            break
                    j -= 1
            if unknown:
                other.append((name, i + 1))
    return const, other


def symbols():
    syms = {}
    for line in open("maps/symbols.txt"):
        p = line.split()
        if len(p) >= 3 and re.match(r"^[0-9a-f]{8}$", p[0]):
            syms.setdefault(p[-1], int(p[0], 16))
    return syms


def sfx():
    names = {}
    for line in open("maps/symbols.txt"):
        p = line.split()
        if len(p) >= 3 and p[-1].startswith("SFX_"):
            names[int(p[0], 16)] = p[-1][4:]
    const, other = scan(lambda t: bool(re.match(r"^bl\s+audio_new_fx", t)), "r0")
    rom, syms = open("baserom.gba", "rb").read(), symbols()
    # the tables behind the non-constant calls
    tables = {
        "act_player.c.s": ("player_voice_fx[6][0..6]", {v for c in range(6) for v in struct.unpack_from(
            "<7i", rom, syms["player_voice_fx"] - 0x08000000 + 64 * c)}),
        "title/title_charsel.s": ("sel_char_sounds, sel_char_sounds2", {v for s in ("sel_char_sounds", "sel_char_sounds2")
                                  for v in struct.unpack_from("<6I", rom, syms[s] - 0x08000000)}),
        "menu/menu_mode.c.s": ("D_084d7edc, D_084d7ee8", set(struct.unpack_from("<12h", rom, 0x004d7edc))),
    }
    print("constant ids (%d):" % len(const))
    for k in sorted(const):
        print("  %3d %-18s %s" % (k, names.get(k, "?"), ", ".join(sorted(const[k]))))
    named = set(const)
    print("calls with a table or computed id:")
    for name, line in other:
        what = tables.get(name)
        print("  %s:%d  %s" % (name, line, what[0] if what else "UNEXPLAINED"))
        if what:
            named |= what[1]
    never = [i for i in sorted(names) if i not in named]
    print("%d of %d named; %d never played:" % (len(names) - len(never), len(names), len(never)))
    print("  " + ", ".join(names[i] for i in never))
    logo = {k for k, v in const.items() if v == {"title_logo.c.s"}} - set().union(*(t[1] for t in tables.values()))
    print("only in the unreferenced logo code: " + ", ".join(names[i] for i in sorted(logo)))


def sprites():
    rom, syms = open("baserom.gba", "rb").read(), symbols()
    by_addr = {}
    for line in open("maps/symbols.txt"):
        p = line.split()
        if len(p) >= 3 and p[-1].startswith("__spr_") and re.match(r"^[0-9a-f]{8}$", p[0]):
            by_addr.setdefault(int(p[0], 16), p[-1][6:])
    base = syms["tab_sprites"] - 0x08000000
    count = (syms["tab_palettes"] - syms["tab_sprites"]) // 8
    name = [by_addr.get(struct.unpack_from("<I", rom, base + 8 * i)[0], "?") for i in range(count)]
    game = lambda f: f.startswith("act_") or f.startswith("object")
    used, sources = set(), []
    const, other = scan(lambda t: bool(re.match(r"^bl\s+obj_setup_sprite$", t)), "r1")
    used |= set(const)
    sources.append(("obj_setup_sprite", sorted(const), other))
    direct, direct_other = set(), []
    for r in ("r0", "r1", "r2", "r3", "r4", "r5", "r6", "r7"):
        const, other = scan(lambda t, r=r: bool(re.match(r"^strh\s+%s, \[r[0-7], #10\]$" % r, t)), r, game)
        direct |= set(const)
        direct_other += other
    used |= direct
    sources.append(("stores to a sprite slot's +10 (act_*, object.c)", sorted(direct), direct_other))
    types = open("assets/tables/tab_types.bin", "rb").read()
    t = {struct.unpack_from("<H", types, i + 2)[0] for i in range(0, len(types), 4)}
    used |= t
    sources.append(("tab_types (init_static, object.c)", sorted(t), []))
    tw = syms["tab_weapons"] - 0x08000000
    w = set(struct.unpack_from("<12H", rom, tw + 2)) | set(struct.unpack_from("<7H", rom, syms["tab_character_weapons"] - 0x08000000))
    used |= w
    sources.append(("tab_weapons[1..12], tab_character_weapons (the HUD's item icon)", sorted(w), []))
    L = original("asm/src/act_player.c.s")
    a = next(i for i, l in enumerate(L) if l.startswith("get_player_head:"))
    b = next(i for i in range(a + 1, len(L)) if FUNC.match(L[i]))
    heads = {int(m.group(1)) for l in L[a:b] if (m := re.match(r"\s+movs\s+r0, #(\d+)$", l.split("@")[0].rstrip()))}
    used |= heads
    sources.append(("get_player_head", sorted(heads), []))
    used.add(120)
    sources.append(("ptcl_init (tab_sprites + 960)", [120], []))
    for what, vals, other in sources:
        print("%s: %s" % (what, " ".join(map(str, vals))))
        if other:
            # Reviewed by hand: each is get_player_head's result, a tab_weapons / tab_types entry,
            # obj_setup_sprite's own argument, or 117 / 118 copied through r8-r10.
            print("    not a plain constant at: " + ", ".join("%s:%d" % x for x in other))
    never = [i for i in range(1, count) if i not in used]
    print("%d entries; %d never set:" % (count, len(never)))
    print("  " + ", ".join("%d %s" % (i, name[i]) for i in never))


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] in ("sfx", "sprites"):
        {"sfx": sfx, "sprites": sprites}[sys.argv[1]]()
    else:
        sys.exit(__doc__)
