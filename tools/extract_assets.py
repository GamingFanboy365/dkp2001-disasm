#!/usr/bin/env python3
"""Extract every asset of Diddy Kong Pilot (2001) to standard file formats.

    python3 tools/extract_assets.py ROM_OR_ELF OUTDIR [--symbols maps/symbols.txt] [--assets assets]

Reads your own copy of the game (baserom.gba, or the debug ELF it was built
from) and writes the assets OUTSIDE this repository, into OUTDIR (it refuses a
directory inside the repository: the extracted files are the game's own data
and must not be committed). Everything is at native resolution: one game pixel
is one image pixel, nothing is scaled.

OUTDIR/
  sprites/ingame/<sprite>/<name>/       in-game sprites (__spr_*): every frame of every level of
                                        detail as <name>_fNNN.png, all frames on one canvas so they
                                        line up, plus <name>_sheet.png (16 frames per row) and .pal
  sprites/frontend/<sprite>/            title/menu sprites, composed from their OAM pieces, every
                                        frame (<sprite>_NN.png, aligned), a sheet, and .pal
  fonts/<font>/                         each font: glyph_NNN.png, <font>_sheet.png, glyphs.csv
                                        (code, character, advance width), .pal
  heads/<name>_N.png                    the 32x32 character heads (unreferenced placeholder art)
  backgrounds/<name>.png                title/menu/story backgrounds from their tilemaps, at the full
                                        map size; the course menu's racer pictures as their two
                                        256-colour affine layers (<name>_layer0/1.png); 15-bit
                                        bitmaps as RGB PNG
  levels/<map>.png                      each course's level map, distant ground and sky strip
  tilesets/<chr>.png                    each course's 8x8 tile set (and the shared tile bank)
  palettes/<name>.png, <name>.pal       every palette as a swatch (8x8 per colour) and JASC .pal
  sound/vgroupN/pNNN.wav                every sound sample, 8-bit mono at its own rate, with its
                                        loop point in a 'smpl' chunk
  music/<song>.mid                      every song as a standard MIDI file
  text/krool_story.txt                  the unused K. Rool story text (also _raw with line breaks)
  text/animations.txt                   the in-game animation sequences (__ani_*), decoded
  raw/<name>.bin                        every data block that is not a picture or a sound (course
                                        object lists, AI networks, sound driver tables...), as is
  index.csv                             every file written: kind, name, ROM address, size, file,
                                        source symbols, note (for raw blocks: why it is raw)
  summary.txt                           counts per category and the coverage of the data blocks

ROM_OR_ELF is your baserom.gba (or the debug ELF; its loadable segments are
used). Symbols come from maps/symbols.txt. If the repository's assets/
directory exists (tools/dkp_split.py --assets-only), every file in it is
cross-checked against what was written, and summary.txt says which were
converted and which went to raw/.

Python 3 with Pillow and numpy.
"""
import csv
import hashlib
import os
import re
import struct
import sys
from collections import Counter, defaultdict

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import export_preview as ep  # noqa: E402
import gfx  # noqa: E402
import story_text  # noqa: E402

ROM_BASE = 0x08000000
ROM_SHA1 = "6a76def610829ac1502afb58740e38b5e6926b3d"
# Data regions (front-end sprites linked after audio.S; .rodata + .data).
DATA_RANGES = [(0x08017730, 0x0805886C), (0x0805E6D0, 0x084D8644)]
MIN_BLOCK = 64  # smaller pieces stay inline in data/*.s, as in tools/dkp_split.py
GREY = ep.GREY
MONO = [(0, 0, 0)] + [(248, 248, 248)] * 15


# ------------------------------------------------------------------ input

def load_rom(path):
    """The ROM image: a .gba as is, or an ELF's loadable segments placed at
    their load addresses (what objcopy -O binary gives)."""
    d = open(path, "rb").read()
    if d[:4] != b"\x7fELF":
        return d
    phoff, = struct.unpack_from("<I", d, 0x1C)
    phentsize, phnum = struct.unpack_from("<HH", d, 0x2A)
    segs = []
    for k in range(phnum):
        typ, off, vaddr, paddr, filesz = struct.unpack_from("<5I", d, phoff + k * phentsize)
        if typ == 1 and filesz and ROM_BASE <= paddr < ROM_BASE + 0x2000000:
            segs.append((paddr - ROM_BASE, d[off:off + filesz]))
    if not segs:
        sys.exit(f"{path}: no ROM segments in this ELF")
    out = bytearray(max(a + len(b) for a, b in segs))
    for a, b in segs:
        out[a:a + len(b)] = b
    return bytes(out)


# ------------------------------------------------------------------ images

def tiles_array(data, bpp):
    """Tile data -> uint8 array (n, 8, 8) of palette indices."""
    a = np.frombuffer(bytes(data), np.uint8)
    if bpp == 8:
        n = len(a) // 64
        return a[:n * 64].reshape(n, 8, 8).copy()
    n = len(a) // 32
    a = a[:n * 32].reshape(n, 8, 4)
    t = np.empty((n, 8, 8), np.uint8)
    t[:, :, 0::2] = a & 15
    t[:, :, 1::2] = a >> 4
    return t


def tile_sheet(tiles, cols=16):
    n = len(tiles)
    rows = max(1, (n + cols - 1) // cols)
    t = np.zeros((rows * cols, 8, 8), np.uint8)
    t[:n] = tiles
    return t.reshape(rows, cols, 8, 8).transpose(0, 2, 1, 3).reshape(rows * 8, cols * 8)


def glyphs_from_tiles(tiles, gw, gh):
    """Group consecutive tiles into glyphs of gw x gh tiles (1D sprite order)."""
    per = gw * gh
    n = len(tiles) // per
    return [tiles[k * per:(k + 1) * per].reshape(gh, gw, 8, 8).transpose(0, 2, 1, 3).reshape(gh * 8, gw * 8)
            for k in range(n)]


def grid(images, cols=16):
    """Same-size images in a grid, no gaps."""
    h, w = images[0].shape
    rows = (len(images) + cols - 1) // cols
    out = np.zeros((rows * h, cols * w), np.uint8)
    for k, im in enumerate(images):
        out[(k // cols) * h:(k // cols + 1) * h, (k % cols) * w:(k % cols + 1) * w] = im
    return out


def canvas_box(canvases):
    pts = [p for c in canvases for p in c.px]
    if not pts:
        return None
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return min(xs), min(ys), max(xs) - min(xs) + 1, max(ys) - min(ys) + 1


def canvas_array(c, box):
    x0, y0, w, h = box
    a = np.zeros((h, w), np.uint8)
    for (x, y), v in c.px.items():
        a[y - y0, x - x0] = v
    return a


def write_png(path, arr, pal, transparent=False):
    """Indexed PNG carrying the game's palette (index 0 transparent if asked)."""
    pal = list(pal or GREY)
    need = int(arr.max()) + 1 if arr.size else 1
    if len(pal) < need:
        pal = pal + [(0, 0, 0)] * (need - len(pal))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im = Image.fromarray(np.ascontiguousarray(arr, dtype=np.uint8), "P")
    im.putpalette([v for c in pal[:256] for v in c])
    if transparent:
        im.save(path, transparency=0, optimize=False)
    else:
        im.save(path)


def write_pal(path, pal):
    if pal:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", newline="\r\n") as f:
            f.write(f"JASC-PAL\n0100\n{len(pal)}\n" + "".join(f"{r} {g} {b}\n" for r, g, b in pal))


# ------------------------------------------------------------------ bookkeeping

class Index:
    def __init__(self, rom, out):
        self.rom, self.out = rom, out
        self.rows = []
        self.used = set()       # addresses of symbols whose bytes went into some output
        self.why = {}           # symbol -> reason, for blocks deliberately not rendered

    def use(self, *names):
        for n in names:
            if n in self.rom.sym:
                self.used.add(self.rom.sym[n])

    def covers(self, name):
        return self.rom.sym.get(name) in self.used

    def use_addr(self, a):
        """Mark the symbol whose block contains address a."""
        import bisect
        i = bisect.bisect_right(self.rom.sorted, a) - 1
        if i >= 0:
            self.used.add(self.rom.sorted[i])

    def add(self, category, kind, path, name, sources=(), note=""):
        sources = [s for s in sources if s]
        self.use(*sources)
        first = next((s for s in sources if s in self.rom.sym), None)
        addr = f"{self.rom.sym[first]:08x}" if first else ""
        size = self.rom.size(first) if first else ""
        self.rows.append(dict(category=category, kind=kind, name=name, rom_address=addr, size=size,
                              file=os.path.relpath(path, self.out), sources=" ".join(sources), note=note))


def data_blocks(rom):
    """(address, name, size) of every symbol-led block of >= MIN_BLOCK bytes in
    the ROM's data regions: the same blocks tools/dkp_split.py puts in assets/."""
    out = []
    for a in rom.sorted:
        if any(lo <= a < hi for lo, hi in DATA_RANGES):
            n = rom.addr[a]
            s = rom.size(n)
            if s >= MIN_BLOCK:
                out.append((a, n, s))
    return out


# ------------------------------------------------------------------ sprites

def ingame(rom, out, ix):
    table = ep.sprite_palettes(rom)
    n = 0
    for name in sorted(s for s in rom.sym if s.startswith("__spr_")):
        short = name[6:]
        try:
            got = ep.ingame_sprite_frames(rom, name, table)
        except (IndexError, KeyError, struct.error):
            got = None
        if got is None:
            ix.why[name] = "not a sprite header the renderer understands"
            continue
        frames, pal, palname = got
        box = canvas_box(frames)
        if box is None:
            ix.why[name] = "sprite with no pixel data (an empty placeholder)"
            continue
        base = re.sub(r"_0[12]$", "", short)
        group = base if "__spr_" + base in rom.sym else short
        d = os.path.join(out, "sprites", "ingame", group, short)
        arrs = [canvas_array(c, box) for c in frames]
        lod = {"_01": " (smaller level of detail)", "_02": " (smallest level of detail)"}.get(short[-3:], "") \
            if group != short else ""
        for k, a in enumerate(arrs):
            p = os.path.join(d, f"{short}_f{k:03d}.png")
            write_png(p, a, pal, transparent=True)
            ix.add("ingame_sprite", "png", p, f"{short} frame {k}", [name, palname],
                   f"{box[2]}x{box[3]}, origin at ({-box[0]},{-box[1]}){lod}")
            n += 1
        p = os.path.join(d, f"{short}_sheet.png")
        write_png(p, grid(arrs, min(16, len(arrs))), pal, transparent=True)
        ix.add("ingame_sprite_sheet", "png", p, short, [name, palname], f"{len(arrs)} frames, {box[2]}x{box[3]} each")
        if palname:
            write_pal(os.path.join(d, palname.lstrip("_") + ".pal"), pal)
    return n


FONT_CHARS = {"select_screen_text2_char_0", "smallfont_char_0", "bright_text_char_0"}


def frontend(rom, out, ix):
    groups = defaultdict(list)
    for fr in ep.frontend_frames(rom, max_count=256):
        if fr["cname"] in FONT_CHARS:
            continue
        groups[fr["base"]].append(fr)
    n = 0
    for base, frs in sorted(groups.items()):
        box = canvas_box([f["canvas"] for f in frs])
        if box is None:
            continue
        d = os.path.join(out, "sprites", "frontend", base)
        names = Counter()
        arrs = []
        for fr in sorted(frs, key=lambda f: (f["index"], f["record"])):
            a = canvas_array(fr["canvas"], box)
            k = names[fr["index"]]
            names[fr["index"]] += 1
            stem = f"{base}_{fr['index']:02d}" + ("" if not k else chr(ord("a") + k))
            p = os.path.join(d, stem + ".png")
            write_png(p, a, fr["pal"], transparent=True)
            info = rom.addr.get(fr["info"])
            ix.add("frontend_sprite", "png", p, stem, [fr["cname"], info, fr["owner"], fr["palname"]],
                   f"{box[2]}x{box[3]}" + (f"; another layout of {base}_{fr['index']:02d}" if k else ""))
            arrs.append((a, fr["pal"]))
            if fr["palname"]:
                write_pal(os.path.join(d, fr["palname"].lstrip("_") + ".pal"), fr["pal"])
            n += 1
        if len(arrs) > 1:
            p = os.path.join(d, f"{base}_sheet.png")
            write_png(p, grid([a for a, _ in arrs], min(8, len(arrs))), arrs[0][1], transparent=True)
            ix.add("frontend_sprite_sheet", "png", p, base, [frs[0]["cname"]], f"{len(arrs)} frames, {box[2]}x{box[3]} each")
    # Tile blocks no frame record points at: shown as plain tile sheets.
    seen = {f["char"] for frs in groups.values() for f in frs} | {rom.sym[c] for c in FONT_CHARS if c in rom.sym}
    for name in sorted(s for s in rom.sym if re.search(r"_char_\d+$", s)):
        a = rom.sym[name]
        if a in seen or a in ix.used or rom.addr[a] != name or rom.size(name) < 32 or \
                not any(lo <= a < hi for lo, hi in DATA_RANGES):
            continue
        base = re.sub(r"_char_\d+$", "", name)
        sib = groups.get(base)
        bpp = 4
        pal = palname = None
        if sib:
            pal, palname = sib[0]["pal"], sib[0]["palname"]
            bpp = 8 if rom.u8(sib[0]["info"] + 4) & 0x20 else 4
        p = os.path.join(out, "sprites", "frontend", base, name + "_tiles.png")
        write_png(p, tile_sheet(tiles_array(rom.b(a, rom.size(name)), bpp), 4), pal, transparent=True)
        ix.add("frontend_sprite", "png", p, name, [name, palname],
               "tiles no frame record uses, shown as a plain 8x8 tile sheet")
        n += 1
    return n


# ------------------------------------------------------------------ fonts

def font_labels_story():
    lab = {c: chr(65 + c) for c in range(26)}
    lab.update({0x20 + c: chr(97 + c) for c in range(26)})
    lab.update({k: v for k, v in story_text.PUNCT.items() if v != " "})
    return lab


def fonts(rom, out, ix):
    def sizes(sym, n):
        return list(rom.b(rom.sym[sym], n)) if sym in rom.sym else []

    big = {k: chr(65 + k) for k in range(26)}
    big.update({41 + k: str(k) for k in range(10)})
    story = font_labels_story()
    spec = [
        # name, data symbol, byte offset, bytes, bpp, glyph w, h (tiles), palette, labels, widths, note
        ("big_font", "bigfont_data", 0, None, 4, 2, 2, "bigfont_plt", big, sizes("big_font_sizes", 51),
         "title front-end big font (bigfont.s), 16x16 sprites"),
        ("big_font_japanese", "jap_bigfont_data", 0, None, 4, 2, 2, "jap_bigfont_plt", {}, [],
         "Japanese counterpart of the big font"),
        ("small_font", "smallfont_data", 0, None, 4, 1, 1, "smallfont_plt", story, sizes("small_font_sizes", 113),
         "title front-end small font (smallfont.s); codes as in tools/story_text.py"),
        ("menu_small_font", "smallfont_char_0", 0, None, 8, 1, 1, "__pal_select_screen_text2", story, [],
         "menu small font, 256-colour sprite tiles (colours 222-223 of the menu's sprite palette)"),
        ("menu_text", "select_screen_text2_char_0", 0, 51 * 256, 8, 2, 2, "__pal_select_screen_text2", big, [],
         "course menu lettering (menu_text.c), 16x16 256-colour; same letters as the big font"),
        ("menu_text_narrow", "select_screen_text2_char_0", 51 * 256, 51 * 128, 8, 1, 2,
         "__pal_select_screen_text2", big, [],
         "course menu lettering, 8x16 256-colour (second half of select_screen_text2_char_0)"),
        ("menu_bright_text", "bright_text_char_0", 0, None, 4, 1, 2, "__pal_bright_text", big, [],
         "course menu lettering, 8x16; __pal_dark_text is its dimmed palette"),
        ("menu_bright_text_japanese", "jap_bright_text_data", 0, None, 4, 1, 2, "jap_bright_text_plt", {}, [],
         "Japanese counterpart of the bright text; jap_dark_text_plt is its dimmed palette"),
        ("debug_ascii", "chr_ascii", 2, 224 * 32, 4, 1, 1, None, {c: chr(c) for c in range(33, 127)}, [],
         "debug-print font, tile n = ASCII code n (no palette in the ROM: shown white on black)"),
    ]
    n = 0
    for name, sym, off, nbytes, bpp, gw, gh, palsym, labels, widths, note in spec:
        if sym not in rom.sym:
            continue
        size = nbytes or rom.size(sym) - off
        per = gw * gh * 8 * bpp
        size -= size % per
        if sym == "smallfont_char_0" and "smallfont_info_0" in rom.sym:
            size = min(size, rom.size("smallfont_info_0") // 12 * per)
        glyphs = glyphs_from_tiles(tiles_array(rom.b(rom.sym[sym] + off, size), bpp), gw, gh)
        pal = rom.palette(palsym) if palsym else MONO
        if name == "menu_small_font" and pal:
            # menu_text.c copies the two colours at 0x08167120 to sprite colours
            # 222-223 and halves the first one's BGR555 value.
            c0, c1 = rom.u16(0x08167120), rom.u16(0x08167122)
            pal = list(pal)
            pal[222], pal[223] = gfx.gba_rgb(c0 >> 1), gfx.gba_rgb(c1)
            ix.use_addr(0x08167120)
        d = os.path.join(out, "fonts", name)
        for k, g in enumerate(glyphs):
            p = os.path.join(d, f"glyph_{k:03d}.png")
            write_png(p, g, pal, transparent=True)
            ix.add("font_glyph", "png", p, f"{name} glyph {k}", [sym, palsym])
        p = os.path.join(d, f"{name}_sheet.png")
        write_png(p, grid(glyphs, 16), pal, transparent=True)
        ix.add("font", "png", p, name, [sym, palsym], f"{len(glyphs)} glyphs of {gw * 8}x{gh * 8}; {note}")
        with open(os.path.join(d, "glyphs.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["code", "character", "advance_width", "file"])
            for k in range(len(glyphs)):
                w.writerow([k, labels.get(k, ""), widths[k] if k < len(widths) else "", f"glyph_{k:03d}.png"])
        ix.add("font", "csv", os.path.join(d, "glyphs.csv"), name + " glyph table", [sym])
        if palsym:
            write_pal(os.path.join(d, palsym.lstrip("_") + ".pal"), pal)
        for extra in ("__pal_dark_text",) if name == "menu_bright_text" else \
                ("jap_dark_text_plt",) if name == "menu_bright_text_japanese" else ():
            write_pal(os.path.join(d, extra.lstrip("_") + ".pal"), rom.palette(extra))
            ix.use(extra)
        ix.use("big_font_sizes", "small_font_sizes", sym.replace("_char_", "_info_"), sym.replace("_char_0", "_frames"))
        n += 1
    return n


# The heads (bowser_data ... qmark_data) are not referenced by any code; the
# palette bank of Heads_plt each one uses was matched by eye.
HEAD_BANKS = {"bowser": 4, "dixie": 8, "donky": 3, "funky": 7, "kranky": 3, "mario": 2, "peach": 1,
              "toad": 9, "wario": 1, "yoshi": 5, "diddy": 0, "krool": 4, "qmark": 6}


def heads(rom, out, ix):
    pal = rom.palette("Heads_plt")
    n = 0
    for who, bank in HEAD_BANKS.items():
        sym = who + "_data"
        if sym not in rom.sym:
            continue
        data = rom.b(rom.sym[sym], rom.size(sym))
        frames = glyphs_from_tiles(tiles_array(data, 4), 4, 4)
        for k, f in enumerate(frames):
            a = np.where(f > 0, f + bank * 16, 0).astype(np.uint8)
            p = os.path.join(out, "heads", f"{who}_{k}.png")
            write_png(p, a, pal, transparent=False)
            ix.add("head", "png", p, f"{who} head {k}", [sym, "Heads_plt"],
                   f"32x32, palette bank {bank} of Heads_plt (unreferenced placeholder art)")
            n += 1
    write_pal(os.path.join(out, "heads", "Heads_plt.pal"), pal)
    return n


# ------------------------------------------------------------------ backgrounds

def render_text_bg(rom, chars, map_addr, mw, mh, bpp):
    tiles = tiles_array(chars, bpp)
    out = np.zeros((mh * 8, mw * 8), np.uint8)
    for ty in range(mh):
        for tx in range(mw):
            e = rom.u16(map_addr + 2 * (ty * mw + tx))
            t = e & 0x3FF
            px = tiles[t] if t < len(tiles) else np.zeros((8, 8), np.uint8)
            if e & 0x400:
                px = px[:, ::-1]
            if e & 0x800:
                px = px[::-1, :]
            if bpp == 4:  # colour 0 of every bank is the backdrop, colour 0
                px = np.where(px > 0, px + (e >> 12) * 16, 0)
            out[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = px
    return out.astype(np.uint8)


def render_affine_bg(rom, chars, map_addr, mw, mh, row_stride=None):
    tiles = tiles_array(chars, 8)
    out = np.zeros((mh * 8, mw * 8), np.uint8)
    for ty in range(mh):
        for tx in range(mw):
            t = rom.u8(map_addr + ty * (row_stride or mw) + tx)
            if t < len(tiles):
                out[ty * 8:ty * 8 + 8, tx * 8:tx * 8 + 8] = tiles[t]
    return out


def backgrounds(rom, out, ix):
    n = 0
    d = os.path.join(out, "backgrounds")
    # The course menu's racer pictures (menu_plane.c): two 256-colour affine
    # layers each, w x h tiles of one byte; all share diddysmall1's size.
    planes = set()
    if "maps" in rom.sym and "diddysmall1_map_size_x" in rom.sym:
        mw = rom.u16(rom.sym["diddysmall1_map_size_x"])
        mh = rom.u16(rom.sym["diddysmall1_map_size_y"])
        for k in range(6):
            m = rom.addr.get(rom.u32(rom.sym["maps"] + 4 * k), "")
            if m.endswith("_map"):
                planes.add(m[:-4])
    for name in sorted(rom.sym):
        if not name.endswith("_chars") or name[:-6] + "_map" not in rom.sym:
            continue
        base = name[:-6]
        chars = rom.b(rom.sym[name], rom.size(name))
        count = rom.u32(rom.sym[base + "_num_chars"]) if base + "_num_chars" in rom.sym else 0
        bpp = 8 if count and len(chars) // max(count, 1) >= 64 else 4
        pal = ep.bg_palette(rom, base)
        palsym = next((s for s in (base + "_plt", "__pal_" + base, re.sub(r"\d+$", "", base) + "_plt")
                       if s in rom.sym), None)
        srcs = [name, base + "_map", base + "_num_chars", base + "_map_size_x", base + "_map_size_y", palsym]
        if base.startswith("diddytitle"):
            srcs += ["__pal_beach_scene", "diddytitle_plt"]
        ma = rom.sym[base + "_map"]
        if base in planes:
            half = mw // 2 * mh * 2  # bytes per layer
            for L in range(2):
                a = render_affine_bg(rom, chars, ma + L * half, mw, mh)
                p = os.path.join(d, f"{base}_layer{L}.png")
                write_png(p, a, pal, transparent=True)
                ix.add("background", "png", p, f"{base} layer {L}", srcs,
                       f"course-menu racer picture, affine 256-colour layer {L} of 2 ({mw * 8}x{mh * 8})")
                n += 1
        elif base + "_map_size_x" not in rom.sym and rom.size(base + "_map") == 4096 and bpp == 8:
            a = render_affine_bg(rom, chars, ma, 64, 64)
            p = os.path.join(d, base + ".png")
            write_png(p, a, pal, transparent=True)
            ix.add("background", "png", p, base, srcs, "title screen affine layer, 64x64 tiles (512x512)")
            n += 1
        else:
            if base + "_map_size_x" in rom.sym:
                mw2, mh2 = rom.u16(rom.sym[base + "_map_size_x"]), rom.u16(rom.sym[base + "_map_size_y"])
            else:
                entries = rom.size(base + "_map") // 2
                mw2 = 32 if entries % 32 == 0 else 30
                mh2 = min(entries // mw2, 32)
            a = render_text_bg(rom, chars, ma, mw2, mh2, bpp)
            p = os.path.join(d, base + ".png")
            write_png(p, a, pal, transparent=False)
            ix.add("background", "png", p, base, srcs, f"{mw2}x{mh2} tiles, {bpp}bpp")
            n += 1
        write_pal(os.path.join(d, base + ".pal"), pal)
    for name in sorted(rom.sym):
        if name.endswith("_image") and rom.size(name) == 240 * 160 * 2:
            p = os.path.join(d, name + ".png")
            os.makedirs(d, exist_ok=True)
            gfx.bitmap_to_png(rom.b(rom.sym[name], 240 * 160 * 2), 240, p)
            ix.add("background", "png", p, name, [name], "240x160 15-bit bitmap (RGB PNG)")
            n += 1
    return n


# ------------------------------------------------------------------ courses

def levels(rom, out, ix):
    tab, frs = rom.sym["tab_levels"], rom.sym["__frs_dkp"]
    chr_pal = {}
    done, done_chr = set(), set()
    n = 0
    for k in range(1, 64):
        e = tab + 36 * k
        ptrs = [rom.u32(e + 4 * i) for i in range(6)]
        if not all(p in rom.addr for p in ptrs):
            break
        pal_lvl, chr_lvl, chr_sky, map_gnd, map_lvl, map_sky = ptrs
        pal = gfx.palette_from_bin(rom.b(pal_lvl, 512))
        palname = rom.addr[pal_lvl]
        chr_pal.setdefault(chr_lvl, pal_lvl)
        chr_pal.setdefault(chr_sky, pal_lvl)
        for map_addr, chr_addr, what in ((map_lvl, chr_lvl, "level map"), (map_gnd, chr_lvl, "distant ground"),
                                        (map_sky, chr_sky, "sky strip")):
            if map_addr in done:
                continue
            done.add(map_addr)
            rows = ep.level_map(rom, map_addr, frs, ep.level_tiles(rom, chr_addr, None), pal)
            if not rows:
                continue
            name = rom.addr[map_addr].lstrip("_").replace("map_", "", 1)
            p = os.path.join(out, "levels", name + ".png")
            write_png(p, np.array(rows, np.uint8), pal)
            ix.add("level", "png", p, name, [rom.addr[map_addr], rom.addr[chr_addr], "__frs_dkp", "__chr_dkp", palname],
                   f"{what} for level {k}, {len(rows[0])}x{len(rows)}")
            write_pal(os.path.join(out, "levels", palname.lstrip("_") + ".pal"), pal)
            n += 1
    # Maps outside tab_levels: the title/menu beach scene (menu.c, fe_title.s) is
    # an ordinary 256-colour text background: map = u16 width, u16 height, then
    # u16 entries; tiles = u16 count, then 8bpp tiles.
    for m in sorted(s for s in rom.sym if s.startswith("__map_") and rom.sym[s] not in done):
        stem = m[6:]
        c, pl = "__chr_" + stem, "__pal_" + stem
        ma = rom.sym[m]
        w, h = rom.u16(ma), rom.u16(ma + 2)
        if c not in rom.sym or pl not in rom.sym or not (0 < w <= 64 and 0 < h <= 64) or \
                rom.size(m) < 4 + 2 * w * h:
            ix.why[m] = "course map not used by any level in tab_levels"
            continue
        ca = rom.sym[c]
        chars = rom.b(ca + 2, rom.u16(ca) * 64)
        pal = rom.palette(pl)
        p = os.path.join(out, "backgrounds", stem + ".png")
        write_png(p, render_text_bg(rom, chars, ma + 4, w, h, 8), pal)
        ix.add("background", "png", p, stem, [m, c, pl], f"{w}x{h} tiles, 8bpp (title and menu backdrop)")
        write_pal(os.path.join(out, "backgrounds", stem + ".pal"), pal)
        chr_pal[ca] = rom.sym[pl]
        done_chr.add(ca)

    # Tile sets: each __chr_* is a list of tiles taken from the shared bank __chr_dkp.
    t = 0
    for name in sorted(s for s in rom.sym if s.startswith("__chr_") and s != "__chr_dkp"):
        a = rom.sym[name]
        if a in done_chr:
            continue
        try:
            data = ep.level_tiles(rom, a, None)
        except (IndexError, struct.error):
            continue
        palsym = rom.addr.get(chr_pal.get(a))
        pal = rom.palette(palsym) if palsym else GREY
        p = os.path.join(out, "tilesets", name.lstrip("_").replace("chr_", "", 1) + ".png")
        write_png(p, tile_sheet(tiles_array(data, 8)), pal)
        ix.add("tileset", "png", p, name, [name, "__chr_dkp", palsym], f"{len(data) // 64} 8x8 tiles, 256 colours")
        t += 1
    if "__chr_dkp" in rom.sym:
        a = rom.sym["__chr_dkp"]
        tiles = tiles_array(rom.b(a + 2, rom.size("__chr_dkp") - 2), 8)
        pal = rom.palette("__pal_beach_lvl")
        p = os.path.join(out, "tilesets", "dkp_tile_bank.png")
        write_png(p, tile_sheet(tiles, 32), pal)
        ix.add("tileset", "png", p, "__chr_dkp", ["__chr_dkp", "__pal_beach_lvl"],
               f"the shared bank of {len(tiles)} course tiles; each course shows its own with its own "
               "palette (shown here with the beach palette)")
        t += 1
    return n, t


# ------------------------------------------------------------------ palettes, sound, music, text

def palettes(rom, out, ix):
    n = 0
    for name in sorted(rom.sym):
        if not (name.startswith("__pal_") or name.endswith("_plt")) or not rom.ok(rom.sym[name]):
            continue
        pal = rom.palette(name)
        if not pal:
            continue
        cols = 16
        rows = (len(pal) + cols - 1) // cols
        sw = np.zeros((rows * 8, cols * 8, 3), np.uint8)
        for k, c in enumerate(pal):
            sw[(k // cols) * 8:(k // cols) * 8 + 8, (k % cols) * 8:(k % cols) * 8 + 8] = c
        p = os.path.join(out, "palettes", name.lstrip("_") + ".png")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        Image.fromarray(sw, "RGB").save(p)
        ix.add("palette", "png", p, name, [name], f"{len(pal)} colours, swatch of 8x8 cells")
        write_pal(p[:-4] + ".pal", pal)
        ix.add("palette", "pal", p[:-4] + ".pal", name, [name], "JASC-PAL")
        n += 1
    return n


def sounds(rom, out, ix):
    n = 0
    for name in sorted(s for s in rom.sym if re.match(r"^vgroup\d+_p\d+_smp$", s)):
        a, data = rom.sym[name], rom.b(rom.sym[name], rom.size(name))
        inf = name[:-4] + "_inf"
        rate, loop = 11025, None
        if inf in rom.sym and rom.u32(rom.sym[inf] + 0x10) == a:
            rate = rom.u32(rom.sym[inf] + 8) or rate
            lp = rom.u32(rom.sym[inf] + 0x14)
            loop = lp if lp < len(data) else None
        g, s = re.match(r"^(vgroup\d+)_(p\d+)_smp$", name).groups()
        p = os.path.join(out, "sound", g, s + ".wav")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        gfx.sample_to_wav(data, rate, p, loop)
        ix.add("sound", "wav", p, name, [name], f"{rate} Hz, {len(data)} samples" +
               (f", loops from {loop}" if loop is not None else ""))
        n += 1
    return n


def music(rom, out, ix):
    if "tune_list" not in rom.sym:
        return 0
    n = 0
    tl = rom.sym["tune_list"]
    for k in range(rom.size("tune_list") // 4):
        song = rom.u32(tl + 4 * k)
        if song not in rom.addr:
            continue
        midi = ep.song_to_midi(rom, song)
        if midi is None:
            continue
        name = rom.addr[song]
        ntr, trks = rom.u32(song), rom.u32(song + 8)
        srcs = [name, rom.addr.get(trks)] + [rom.addr.get(rom.u32(trks + 4 * i)) for i in range(ntr)]
        p = os.path.join(out, "music", name + ".mid")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(midi)
        ix.add("music", "mid", p, name, srcs, f"tune {k}, {ntr} tracks; General MIDI instruments stand in for "
               "the game's own samples (sound/)")
        n += 1
    return n


def story(rom, out, ix):
    pages = {int(n.rsplit("_", 1)[1]): a for n, a in rom.sym.items() if re.match(r"^krool_text_page_\d+$", n)}
    if not pages:
        return 0
    d = rom.d
    ptrs = set()
    for a in pages.values():
        for q in struct.unpack_from("<9I", d, a - ROM_BASE):
            if ROM_BASE <= q < ROM_BASE + len(d):
                ptrs.add(q)
    start = min(ptrs) - ROM_BASE
    end = d.index(b"\0", max(ptrs) - ROM_BASE)
    for q in ptrs:
        ix.use_addr(q)
    n = 0
    for raw in (False, True):
        out_ = []
        for c in d[start:end]:
            if c <= 0x19:
                out_.append(chr(65 + c))
            elif 0x20 <= c <= 0x39:
                out_.append(chr(97 + c - 0x20))
            elif c in story_text.PUNCT:
                out_.append(story_text.PUNCT[c])
            elif c == 0xFF:
                out_.append("\n" if raw else " ")
            elif c == 0:
                out_.append("\n\n")
            elif c in story_text.SPEAKERS:
                nm = story_text.SPEAKERS[c]
                out_.append(f"\n\n{nm}: " if nm else "\n\n")
            else:
                out_.append(f"<{c:02X}>")
        text = "".join(out_)
        if not raw:
            text = "\n".join(" ".join(line.split()) for line in text.split("\n"))
        while "\n\n\n" in text:
            text = text.replace("\n\n\n", "\n\n")
        p = os.path.join(out, "text", "krool_story_raw.txt" if raw else "krool_story.txt")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            f.write(text.strip() + "\n")
        ix.add("text", "txt", p, "K. Rool story text" + (" (original line breaks)" if raw else ""),
               ["krool_text"] + [f"krool_text_page_{k}" for k in sorted(pages)],
               f"{start + ROM_BASE:08x}-{end + ROM_BASE:08x}; unused story mode (title_story.s)")
        n += 1
    return n


def animations(rom, out, ix):
    names = sorted((s for s in rom.sym if s.startswith("__ani_")), key=lambda s: rom.sym[s])
    if not names:
        return 0
    lines = ["# In-game animation sequences (__ani_*), decoded.",
             "# FF 01 d: show each frame for d ticks; FF 00 o: jump back (o = signed byte offset);",
             "# FF nn x: another command (not decoded); any other byte is a frame number of the sprite.",
             "# The bytes as stored follow each line.", ""]
    for name in names:
        a = rom.sym[name]
        b = rom.b(a, min(rom.size(name), 64))
        ops, i = [], 0
        while i < len(b):
            if b[i] == 0xFF and i + 1 < len(b):
                op = b[i + 1]
                if op == 0x00 and i + 2 < len(b):
                    ops.append(f"loop({struct.unpack('b', b[i + 2:i + 3])[0]})")
                    break
                arg = b[i + 2] if i + 2 < len(b) else 0
                ops.append(f"delay={arg}" if op == 1 else f"cmd{op:02x}({arg})")
                i += 3
            else:
                ops.append(str(b[i]))
                i += 1
        lines.append(f"{name[6:]:<16} {a:08x}  " + " ".join(ops) + f"    [{rom.b(a, rom.size(name)).hex(' ')}]")
    p = os.path.join(out, "text", "animations.txt")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write("\n".join(lines) + "\n")
    ix.add("text", "txt", p, "animation sequences", names, f"{len(names)} sequences")
    return len(names)


# ------------------------------------------------------------------ raw blocks

def raw_reason(n):
    rules = [
        (r"^__net_", "AI route network (game data)"),
        (r"^obj_", "course object list (game data)"),
        (r"^__map_", "course map not used by any level"),
        (r"^(vgroup\d+_p\d+_inf|vgroup\d+_samplist|vgroup\d+_vmap|v\d+_t\d+_keysplit|v\d+_rhythm_set|"
         r"three_.*_(tune_\d+|trks)|audio_)", "sound driver instrument/sample table (the samples are in sound/)"),
        (r"^(tab_|sin_tab|cos_tab|frx|fry|__mprec|zeroes|__malloc)", "lookup table used by code"),
        (r"^krool_", "story-mode script data (title_story.s)"),
        (r"_info(_\d+)?$|_frames$", "sprite OAM layout not reached from any frame table"),
        (r"_char(_\d+)?(\.\d+)?$", "sprite tiles not reached from any frame table"),
        (r"^(asciiMap|kernelMap|oam_templates|english_table|select_strings|select_indices|level_index|"
         r"level_entries|start_pan_|player_voice_fx|boost_stars|pals|impure_data)", "game data table"),
    ]
    for pat, why in rules:
        if re.search(pat, n):
            return why
    return "unidentified data (no known picture or sound format)"


def write_raw(rom, out, ix, blocks):
    n = 0
    for a, name, size in blocks:
        if a in ix.used:
            continue
        why = ix.why.get(name) or raw_reason(name)
        p = os.path.join(out, "raw", re.sub(r"[^\w.-]", "_", name) + ".bin")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as f:
            f.write(rom.b(a, size))
        ix.rows.append(dict(category="raw", kind="bin", name=name, rom_address=f"{a:08x}", size=size,
                            file=os.path.relpath(p, out), sources=name, note=why))
        n += 1
    return n


def asset_symbol(rel, rom):
    """assets/ path (as written by tools/dkp_split.py) -> the symbol that owns it."""
    rel = re.sub(r"(\.\d+)?\.(bin|pal|wav|4bpp\.png|8bpp\.png|rgb555\.png)$", "", rel)
    stem = os.path.basename(rel)
    cands = []
    m = re.match(r"^sound/samples/(vgroup\d+)/(p\d+)$", rel)
    if m:
        cands.append(f"{m.group(1)}_{m.group(2)}_smp")
    m = re.match(r"^sound/music/(\w+)/(trk\d+)$", rel)
    if m:
        cands.append(f"three_{m.group(1)}_{m.group(2)}")
    for top, pre in (("sprites/", "__spr_"), ("palettes/", "__pal_"), ("backgrounds/tiles/", "__chr_"),
                     ("backgrounds/maps/", "__map_"), ("ai_networks/", "__net_"), ("animations/", "__ani_"),
                     ("backgrounds/", "__frs_")):
        if rel.startswith(top):
            cands.append(pre + stem)
    cands.append(stem)
    return next((c for c in cands if c in rom.sym), None)


# ------------------------------------------------------------------ main

def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rom", help="your baserom.gba, or the debug ELF")
    ap.add_argument("outdir", help="new or empty directory outside the repository")
    ap.add_argument("--symbols", default=os.path.join(REPO, "maps", "symbols.txt"))
    ap.add_argument("--assets", default=os.path.join(REPO, "assets"),
                    help="assets/ from tools/dkp_split.py, for the cross-check (optional)")
    a = ap.parse_args()
    src, symbols, assets = a.rom, a.symbols, a.assets
    out = os.path.abspath(a.outdir)
    if os.path.realpath(out) == os.path.realpath(REPO) or \
            os.path.realpath(out).startswith(os.path.realpath(REPO) + os.sep):
        sys.exit(f"{out}: inside the repository. Extracted assets are the game's own data; "
                 "write them somewhere outside it.")
    if os.path.exists(out) and os.listdir(out):
        sys.exit(f"{out}: not empty; give a new or empty directory")
    data = load_rom(src)
    sha = hashlib.sha1(data).hexdigest()
    if sha != ROM_SHA1:
        print(f"warning: this ROM's SHA-1 is {sha}, not the base game's {ROM_SHA1}; "
              "the symbols may not match it", file=sys.stderr)
    rom = ep.Rom(data, symbols)
    os.makedirs(out, exist_ok=True)
    ix = Index(rom, out)

    ingame(rom, out, ix)
    frontend(rom, out, ix)
    fonts(rom, out, ix)
    heads(rom, out, ix)
    backgrounds(rom, out, ix)
    levels(rom, out, ix)
    palettes(rom, out, ix)
    sounds(rom, out, ix)
    music(rom, out, ix)
    story(rom, out, ix)
    animations(rom, out, ix)
    blocks = data_blocks(rom)
    write_raw(rom, out, ix, blocks)

    with open(os.path.join(out, "index.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, ["category", "kind", "name", "rom_address", "size", "file", "sources", "note"])
        w.writeheader()
        for r in sorted(ix.rows, key=lambda r: (r["category"], r["file"])):
            w.writerow(r)

    conv = [b for b in blocks if b[0] in ix.used]
    raw = [b for b in blocks if b[0] not in ix.used]
    kinds = Counter(r["kind"] for r in ix.rows)
    lines = ["Diddy Kong Pilot (2001) asset extraction", f"source: {os.path.basename(src)} (SHA-1 {sha})", "",
             "Files written, by category:"] + \
            [f"  {k:<26} {v}" for k, v in sorted(Counter(r["category"] for r in ix.rows).items())] + \
            ["", "Files by type:"] + [f"  {k:<26} {v}" for k, v in sorted(kinds.items())] + \
            ["", f"Data blocks (>= {MIN_BLOCK} bytes, symbol-led): {len(blocks)}, "
                 f"{sum(b[2] for b in blocks)} bytes",
             f"  converted to images/sound/music/text: {len(conv)} ({sum(b[2] for b in conv)} bytes)",
             f"  written as raw .bin: {len(raw)} ({sum(b[2] for b in raw)} bytes)"]
    why = Counter(r["note"] for r in ix.rows if r["category"] == "raw")
    lines += ["", "Raw blocks by reason:"] + [f"  {v:4}  {k}" for k, v in why.most_common()]
    if os.path.isdir(assets):
        res = Counter()
        unmapped = []
        rawset = {b[1] for b in raw}
        for root, _, files in os.walk(assets):
            for fn in files:
                rel = os.path.relpath(os.path.join(root, fn), assets)
                s = asset_symbol(rel.replace(os.sep, "/"), rom)
                if s is None:
                    unmapped.append(rel)
                    res["no matching symbol"] += 1
                elif ix.covers(s):
                    res["converted"] += 1
                elif s in rawset:
                    res["raw"] += 1
                else:
                    res["inside another block"] += 1
        lines += ["", f"Cross-check against {assets}: {sum(res.values())} files"] + \
                 [f"  {k:<22} {v}" for k, v in res.most_common()] + [f"    {u}" for u in unmapped]
    text = "\n".join(lines) + "\n"
    with open(os.path.join(out, "summary.txt"), "w") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
