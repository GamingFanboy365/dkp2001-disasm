#!/usr/bin/env python3
"""Our changes to the disassembly, kept apart from it. Python standard library only.

The disassembly (asm/src, asm/lib, data, maps, rom.s) is made on your machine from your own
copy of the 2001 ELF by tools/dkp_split.py. It is Rare's and Nintendo's program written out
as assembly, so it isn't in this repository. What is here is edits/: our changes to it (the
FIX hooks, rom.s's includes, tidy-ups), one .edit file per changed source file. An edit file
names the lines it replaces by position and checksum and holds only our new lines; a new
line that is the same as a line of the original is written as a reference to that line
("=N"), so no text of the original is stored.

    python3 tools/disasm_edits.py setup path/to/Diddy_Kong_Pilot_2001.elf
        split the ELF, keep that untouched copy in .pristine/, write asm/src, asm/lib, data,
        maps, rom.s, assets/ and baserom.gba into the repository, then apply edits/
    python3 tools/disasm_edits.py save
        after changing asm/, data/ or rom.s: rewrite edits/ from the difference between
        them and .pristine/ (commit edits/, not the sources)
    python3 tools/disasm_edits.py apply
        overwrite asm/src, asm/lib, data, maps and rom.s with .pristine/ plus edits/
        (discards changes you haven't saved)
    python3 tools/disasm_edits.py check
        fail if edits/ doesn't reproduce the sources exactly

Edit file format: "base SHA1" (of the original file), then hunks. "@@ LINE COUNT HASH"
replaces COUNT original lines starting at LINE (1-based; COUNT 0 inserts before LINE),
HASH being the first 12 hex digits of the SHA-1 of the replaced lines ("-" when none). The
hunk's lines follow: "+text" a line of ours, "=N" original line N, "%KIND ADDR COUNT" the
game's bytes at ROM address ADDR written out again (w: COUNT lines of ".word 0x...";
h / b: one ".hword" / ".byte" line of COUNT values; s: an .asciz string). Lines starting
"#" are comments.
"""
import difflib
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRISTINE = os.path.join(REPO, ".pristine")
EDITS = os.path.join(REPO, "edits")
GENERATED = ["asm/src", "asm/lib", "data", "maps", "rom.s"]   # made by dkp_split.py
BASEROM = os.path.join(REPO, "baserom.gba")                   # made by setup from your ELF
ROM = 0x08000000

# Lines that spell out bytes of the game (data the splitter decoded as instructions, which
# we wrote out as data again): in edit files these are "%KIND ADDR COUNT" and are made
# again from your ROM, so the bytes themselves aren't stored.
DATA_LINE = re.compile(r"^\t\.(word|hword|byte)\t(0x[0-9a-f]+(, 0x[0-9a-f]+)*)$")
STR_LINE = re.compile(r'^\t\.asciz\t"(.*)"$')
HINT = re.compile(r"(?:@ |\[)(08[0-9a-f]{6})\b")
SIZE = {"word": 4, "hword": 2, "byte": 1}
ESC = {"\n": "\\n", '"': '\\"', "\\": "\\\\", "\t": "\\t"}


def esc(b):
    return "".join(ESC.get(c, c) for c in b.decode("latin-1"))


def unesc(s):
    out, i = [], 0
    back = {v[1]: k for k, v in ESC.items()}
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s) and s[i + 1] in back:
            out.append(back[s[i + 1]])
            i += 2
        else:
            out.append(s[i])
            i += 1
    return "".join(out).encode("latin-1")


def data_text(rom, kind, addr, count):
    """The line(s) a %KIND ADDR COUNT reference stands for."""
    o = addr - ROM
    if kind == "s":
        end = rom.index(b"\0", o)
        return [('\t.asciz\t"' + esc(rom[o:end]) + '"').encode()]
    if kind == "w":                               # COUNT lines of one .word each
        return [b"\t.word\t0x%08x" % int.from_bytes(rom[o + 4 * k:o + 4 * k + 4], "little")
                for k in range(count)]
    n = {"h": 2, "b": 1}[kind]                    # one line of COUNT values
    vals = [int.from_bytes(rom[o + n * k:o + n * k + n], "little") for k in range(count)]
    fmt = "0x%04x" if n == 2 else "0x%02x"
    return [(("\t.hword\t" if n == 2 else "\t.byte\t") + ", ".join(fmt % v for v in vals)).encode()]


def as_bytes(line):
    """(kind, bytes, count) for a line that spells out bytes, else None."""
    t = line.decode("latin-1")
    m = DATA_LINE.match(t)
    if m:
        kind, vals = m.group(1), [int(v, 16) for v in m.group(2).split(", ")]
        if kind == "word" and len(vals) != 1:
            return None
        return ({"word": "w", "hword": "h", "byte": "b"}[kind],
                b"".join(v.to_bytes(SIZE[kind], "little") for v in vals), len(vals))
    m = STR_LINE.match(t)
    if m:
        return ("s", unesc(m.group(1)) + b"\0", 1)
    return None


def sha1(b):
    return hashlib.sha1(b).hexdigest()


def generated_files(root):
    out = []
    for g in GENERATED:
        p = os.path.join(root, g)
        if os.path.isfile(p):
            out.append(g)
        for d, _, fs in os.walk(p):
            for f in fs:
                out.append(os.path.relpath(os.path.join(d, f), root))
    return sorted(out)


def lines_of(path):
    with open(path, "rb") as f:
        return f.read().split(b"\n")       # the last item is what follows the last newline


def hint_before(orig, i):
    """The ROM address of the nearest line at or before line i that gives one."""
    for k in range(min(i, len(orig) - 1), -1, -1):
        m = HINT.search(orig[k].decode("latin-1"))
        if m:
            return int(m.group(1), 16)
    return None


def find_data(rom, body, start):
    """Lines of `body` that spell out bytes found in the ROM just after `start`:
    {index: (kind, addr, count, number of lines)}."""
    refs, k, at = {}, 0, start
    while k < len(body):
        b = as_bytes(body[k])
        if not b:
            k += 1
            continue
        kind, data, count = b
        j = k + 1
        if kind == "w":                           # a run of .word lines is one reference
            while j < len(body) and (n := as_bytes(body[j])) and n[0] == "w":
                data += n[1]
                j += 1
        o = rom.find(data, at - ROM, at - ROM + 0x2000)
        if len(data) >= 4 and o >= 0:
            count = j - k if kind == "w" else count
            if data_text(rom, kind, ROM + o, count) == body[k:j]:
                refs[k] = (kind, ROM + o, count, j - k)
                at = ROM + o + len(data)
        k = j
    return refs


def make_edit(orig, new, rom):
    """The edit file (bytes) turning lines `orig` into lines `new`."""
    where = {}
    for k, ln in enumerate(orig):
        where.setdefault(ln, []).append(k)
    out = [b"base " + sha1(b"\n".join(orig)).encode()]
    sm = difflib.SequenceMatcher(None, orig, new, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        gone = b"\n".join(orig[i1:i2])
        out.append(b"@@ %d %d %s" % (i1 + 1, i2 - i1, sha1(gone)[:12].encode() if i2 > i1 else b"-"))
        body = new[j1:j2]
        hint = hint_before(orig, i1)
        refs = find_data(rom, body, hint) if hint else {}
        k = 0
        while k < len(body):
            ln = body[k]
            if k in refs:
                kind, addr, count, nlines = refs[k]
                out.append(b"%%%s %08x %d" % (kind.encode(), addr, count))
                k += nlines
                continue
            if ln in where:                                   # nearest copy of the line
                n = min(where[ln], key=lambda n: abs(n - i1))
                out.append(b"=%d" % (n + 1))
            else:
                out.append(b"+" + ln)
            k += 1
    return b"\n".join(out) + b"\n"


def apply_edit(orig, edit, name, rom):
    rows = edit.split(b"\n")
    if not rows[0].startswith(b"base "):
        raise SystemExit(f"{name}: no base line")
    if rows[0][5:].decode() != sha1(b"\n".join(orig)):
        raise SystemExit(f"{name}: the original file isn't the one these edits were made from"
                         " (is your ELF the 2001 debug build? see dkp.sha1)")
    hunks = []
    for r in rows[1:]:
        if r.startswith(b"@@ "):
            _, a, n, h = r.split(b" ")
            hunks.append((int(a) - 1, int(n), h.decode(), []))
        elif r.startswith(b"+"):
            hunks[-1][3].append(r[1:])
        elif r.startswith(b"="):
            hunks[-1][3].append(orig[int(r[1:]) - 1])
        elif r.startswith(b"%"):
            kind, addr, count = r[1:].split(b" ")
            hunks[-1][3].extend(data_text(rom, kind.decode(), int(addr, 16), int(count)))
        elif r and not r.startswith(b"#"):
            raise SystemExit(f"{name}: bad line {r[:40]!r}")
    out, at = [], 0
    for a, n, h, body in hunks:
        gone = b"\n".join(orig[a:a + n])
        if n and sha1(gone)[:12] != h:
            raise SystemExit(f"{name}: hunk at line {a + 1} doesn't match the original")
        out += orig[at:a] + body
        at = a + n
    return out + orig[at:]


def edit_path(rel):
    return os.path.join(EDITS, rel + ".edit")


def read_rom():
    if not os.path.exists(BASEROM):
        raise SystemExit("baserom.gba is missing: run setup first")
    with open(BASEROM, "rb") as f:
        return f.read()


def save():
    if not os.path.isdir(PRISTINE):
        raise SystemExit(".pristine/ is missing: run setup first")
    rom = read_rom()
    keep = set()
    for rel in generated_files(PRISTINE):
        orig, new = lines_of(os.path.join(PRISTINE, rel)), lines_of(os.path.join(REPO, rel))
        if orig == new:
            continue
        p = edit_path(rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(make_edit(orig, new, rom))
        keep.add(os.path.abspath(p))
    extra = set(generated_files(REPO)) - set(generated_files(PRISTINE))
    if extra:
        raise SystemExit("new files in generated folders (put new code outside them, e.g. "
                         "asm/fixes.s or updates/): " + ", ".join(sorted(extra)))
    for d, _, fs in os.walk(EDITS):
        for f in fs:
            if os.path.abspath(os.path.join(d, f)) not in keep:
                os.remove(os.path.join(d, f))
    print(f"edits/: {len(keep)} files")


def rebuilt(rel, rom):
    orig = lines_of(os.path.join(PRISTINE, rel))
    p = edit_path(rel)
    if not os.path.exists(p):
        return orig
    with open(p, "rb") as f:
        return apply_edit(orig, f.read(), rel, rom)


def apply():
    if not os.path.isdir(PRISTINE):
        raise SystemExit(".pristine/ is missing: run setup first")
    for g in GENERATED:
        p = os.path.join(REPO, g)
        if os.path.isdir(p):
            shutil.rmtree(p)
        elif os.path.exists(p):
            os.remove(p)
    names = generated_files(PRISTINE)
    rom = read_rom()
    for rel in names:
        dst = os.path.join(REPO, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        with open(dst, "wb") as f:
            f.write(b"\n".join(rebuilt(rel, rom)))
    orphans = [os.path.relpath(os.path.join(d, f), EDITS)[:-5] for d, _, fs in os.walk(EDITS)
               for f in fs if f.endswith(".edit")]
    missing = [o for o in orphans if o not in names]
    if missing:
        raise SystemExit("edits for files the split didn't make: " + ", ".join(missing))
    print(f"{len(names)} files written, {len(orphans)} with our edits")


def check():
    rom = read_rom()
    bad = [rel for rel in generated_files(PRISTINE) if rebuilt(rel, rom) != lines_of(os.path.join(REPO, rel))]
    if bad:
        raise SystemExit("edits/ doesn't match: " + ", ".join(bad) + " (run save)")
    print("edits/ reproduces the sources")


def setup(elf):
    tmp = tempfile.mkdtemp(prefix="dkp_split_")
    try:
        subprocess.run([sys.executable, os.path.join(REPO, "tools/dkp_split.py"), elf, tmp], check=True)
        if os.path.isdir(PRISTINE):
            shutil.rmtree(PRISTINE)
        os.makedirs(PRISTINE)
        for g in GENERATED:
            src = os.path.join(tmp, g)
            if os.path.isdir(src):
                shutil.copytree(src, os.path.join(PRISTINE, g))
            else:
                os.makedirs(os.path.dirname(os.path.join(PRISTINE, g)), exist_ok=True)
                shutil.copy(src, os.path.join(PRISTINE, g))
        shutil.rmtree(os.path.join(REPO, "assets"), ignore_errors=True)
        shutil.copytree(os.path.join(tmp, "assets"), os.path.join(REPO, "assets"))
        shutil.copy(os.path.join(tmp, "baserom.gba"), REPO)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    apply()


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "setup" and len(sys.argv) == 3:
        setup(sys.argv[2])
    elif cmd in ("save", "apply", "check") and len(sys.argv) == 2:
        globals()[cmd]()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
