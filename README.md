# Diddy Kong Pilot (2001) disassembly

A disassembly of the 2001 Rare build of *Diddy Kong Pilot* for the Game Boy Advance
(ROM header `DK-PILOT`, maker `01`, game code `RARE`), produced from an unstripped debug ELF.

This repo contains **no ROM, no ELF, no game assets** (graphics, sound, level data) **and no
disassembly text**: the disassembly is generated on your machine from your own copy of the
ELF, and only our tools, our edits to the generated sources (`edits/`), our fixes and our new
content are here. All of that is dedicated to the public domain under CC0 (see
[Licence](#licence)).

For the game itself (its characters, courses, modes, items, music and leftovers), see the wiki
in [`wiki/`](wiki/Home.md), written from the build's own code and data.

## Patching your game

There are two patches (list in [FIXES.md](FIXES.md)):

- **`patches/dkp2001_fixes.ips`, the fixed game.** Boots like a finished game (Nintendo and
  Rare logos, the intro animation, then the title; L+R opens the debug menu), fixes the hangs and
  crashes found so far,
  plays the unused course music in the races, fixes the character select (you fly who you pick,
  Donkey Kong included), and makes all three Stories playable (K. Rool's Gold with its
  illustrated story, which never ran in this build). Only bug fixes and content the build
  already has.
- **`patches/dkp2001_updates.ips`, the fixed game plus updates.** Everything above, plus new
  design that isn't in the build: Dog Fights (and K. Rool's Gold's dogfight) get opponents that
  hunt you, weapons, three lives each and an ending; Rusty, a seventh racer; races with hidden
  checkpoints and invisible walls instead of pylons; cups, race times, Clock Race best times,
  new music and more (FIXES.md).

Each patch contains only the bytes it changes (no unchanged byte of the original) and none of
the game's data: where the updates need Rare's data (their races, their tables with Rusty
added), the game builds it in RAM at boot from your ROM. Each applies to the original ROM on
its own, so you need your own copy of the 2001 ELF:

1. Make a ROM from the ELF (Python 3, nothing else needed):

   ```bash
   python3 tools/elf2gba.py Diddy_Kong_Pilot_2001.elf dkp2001.gba
   ```

   Its sha1 should be `6a76def610829ac1502afb58740e38b5e6926b3d`.
2. Apply one of the patches with any IPS patcher (Floating IPS, Lunar IPS, the Rom Patcher JS
   website), or with:

   ```bash
   python3 tools/make_ips.py apply dkp2001.gba patches/dkp2001_fixes.ips dkp2001_fixed.gba
   ```

   ```bash
   python3 tools/make_ips.py apply dkp2001.gba patches/dkp2001_updates.ips dkp2001_updated.gba
   ```

   The results' sha1s are in `patches/dkp2001_fixed.sha1` and `patches/dkp2001_updated.sha1`.

## What the ELF gives us

The ELF is a debug build with nearly everything a disassembly needs:

| Info | Source in ELF | Used for |
|---|---|---|
| ~42k symbols (functions, globals, local labels, constants) | `.symtab` | names in listings, `maps/symbols.txt` |
| Address range of every C file | `.debug_aranges` | splitting code into modules |
| Line numbers for every C instruction | `.debug_line` | `@ src/file.c:123` annotations |
| Address of every hand-written `.s` file | `.stab` N_SO | splitting assembly modules |
| ROM address of every included graphics file (`.spr`, `.pal`, `.map`, `.hex`) | `.stab` N_SOL | `maps/assets.txt` |
| Compiler | DWARF producer | `GNU C 2.9-arm-000512` (Nintendo SDK GCC) |

The source tree had about 60 C files (game logic, actors, menus) under `src/`, hand-written
ARM/Thumb assembly for the title screens (`src/title/*.s`) and the sound driver
(`src/audio/code/audio.S`), plus newlib and libgcc.

`objcopy` of the ELF's loadable sections gives a 5,080,644-byte ROM with a valid header checksum:

```
sha1 6a76def610829ac1502afb58740e38b5e6926b3d  baserom.gba
```

## Building

Requirements: `arm-none-eabi-binutils`, `make`, Python 3, `pyelftools`.

```bash
sudo apt-get install binutils-arm-none-eabi make
```

```bash
pip install pyelftools
```

First make the disassembly and the assets from your own ELF. This splits it (code into
`asm/src` and `asm/lib`, data into `data/`, maps into `maps/`, `rom.s`, assets into `assets/`,
and `baserom.gba`), keeps that untouched output in `.pristine/`, and applies our edits from
`edits/`. None of these are committed:

```bash
python3 tools/disasm_edits.py setup path/to/Diddy_Kong_Pilot_2001.elf
```

Then build and check that the rebuilt ROM is byte-identical:

```bash
make compare
```

Expected output: `build/dkp.gba: OK` (sha1 `6a76def610829ac1502afb58740e38b5e6926b3d`).

The generated sources are edited in place (the bug fixes in [FIXES.md](FIXES.md) hook into
them), but what's committed is `edits/`: after changing `asm/src`, `asm/lib`, `data/` or
`rom.s`, record your changes with

```bash
python3 tools/disasm_edits.py save
```

and commit `edits/`. An edit file names the lines it replaces by position and checksum and
holds only new lines; a line equal to one of the original is a reference to it, and bytes of
the game written out as data are references to their ROM address, filled in from your ROM.
`python3 tools/disasm_edits.py check` confirms `edits/` reproduces your sources, and `apply`
rebuilds them from `.pristine/` and `edits/`. New code goes outside the generated folders
(`asm/fixes.s`, `updates/`).

### Just want a playable .gba?

`tools/elf2gba.py` converts the ELF straight to a ROM. It uses only the Python standard library,
with no ARM toolchain needed:

```bash
python3 tools/elf2gba.py Diddy_Kong_Pilot_2001.elf dkp2001.gba
```

## Extracting the game's assets

`tools/extract_assets.py` writes every asset of the base game from your own copy
of it to standard formats, at native resolution (one game pixel = one image pixel):

```bash
python3 tools/extract_assets.py baserom.gba ~/dkp_assets
```

(The debug ELF works as input too.) The output directory must be new or empty and
outside this repository: the files are the game's own data and must not be committed.
It needs Python 3 with Pillow and numpy.

You get:
- `sprites/ingame/`: every in-game sprite, every frame of every level of detail
  (aligned frames plus a sheet)
- `sprites/frontend/`: the title and menu sprites and animations
- `fonts/`: each font as glyphs plus a sheet and a glyph table
- `backgrounds/`: title, menu and story screens, including the course menu's racer
  pictures as their two affine layers
- `levels/` and `tilesets/`: each course's level map, distant ground, sky and tile set
- `heads/`: the unused character heads
- `palettes/`: every palette as a swatch PNG and a JASC `.pal`
- `sound/` and `music/`: every sample as WAV and every song as MIDI
- `text/`: the unused K. Rool story text and the animation sequences

Images are indexed PNGs carrying the game's palette (sprites with colour 0
transparent). Data that is not a picture or sound (course object lists, AI routes,
sound-driver tables, lookup tables) is copied as is to `raw/`. `index.csv` lists
every file with its ROM address, size and source symbols, and gives the reason
for each raw block. `summary.txt` has the counts and, if `assets/` exists, a
cross-check against it.

## Layout

```
Generated from your ELF by tools/disasm_edits.py setup (not in git):
rom.s              top-level file: includes every module in ROM order
asm/src/...        one assembly file per original source file (C modules are named foo.c.s)
asm/lib/...        newlib / libgcc
data/text_sprites.s front-end sprite data that was linked into .text after the sound driver
data/rodata.s      .rodata: labels, pointers, small tables and strings inline; the rest from assets/
data/data.s        .data: same
data/bss.s         .bss (EWRAM) and .bss32 (IWRAM), labelled
assets/            every larger block of data as its own file
maps/modules.txt   address range -> source file, for all code
maps/assets.txt    ROM address -> original asset filename
maps/symbols.txt   nm -n -S output of the original ELF
.pristine/         the splitter's untouched output, which edits/ applies to

In git (ours, CC0):
edits/             our changes to the generated sources (tools/disasm_edits.py)
asm/fixes.s        the fixes build's new code
updates/           the updates build's new code, art, music, sound, courses and text
ld_script.ld       section layout (flows; .text32 runs from IWRAM at 0x03000000)
tools/disasm_edits.py makes the disassembly (setup) and records our edits to it (save)
tools/dkp_split.py generator for asm/, data/, assets/, maps/, rom.s
tools/gfx.py       PNG / PAL / WAV <-> binary converters (used by the build; stdlib only)
tools/dwarf2.py    reader for this ELF's DWARF 2 (types, structs, variables)
tools/export_preview.py  renders sprites/backgrounds/palettes to viewable PNGs
tools/extract_assets.py  every asset of the game, at native resolution (see above)
tools/elf2gba.py   standalone ELF -> .gba converter
tools/romtest/     headless mGBA runner (screen hashes, screenshots, RAM/audio dumps, coverage)
tools/reloc_test.py   relocation test (shifted builds played in mGBA)
tools/tests/checks.py play-through checks: faults on every track, front-end starts, Clock Race,
                      finishes, character picks, stories, dogfights
tools/story_text.py   prints the unused K. Rool story text from your ROM
tools/course_audit.py what each course contains: map, slot, objects, AI routes (COURSES.md)
tools/course_build.py builds a course's objects and AI routes from a description (updates/courses/)
tools/song_build.py   builds a tune for the sound driver from a description (updates/music/)
tools/reachability.py static reachability: what can never run or be shown (UNUSED.md)
tools/const_args.py  which sound effects are ever played, which sprites are ever set (UNUSED.md)
tools/make_ips.py  IPS patch create/apply
UNUSED.md          everything in the build that normal play can't reach
COURSES.md         the 41 courses: finished, arenas, and the 18 placeholders with their slot codes
NOTES.md           working notes: engine facts, decisions, the plan
FIXES.md           bug fixes in the patch
wiki/              articles on the build's own content (start at wiki/Home.md)
```

## Status: complete

The disassembly is complete:

- **Byte-identical:** `make compare` rebuilds the original ROM from source.
- **Fully mapped:** every byte of the ROM is in a named source file: code in `asm/` under its
  original file names, labels and pointers in `data/`, and assets, all generated from your ELF.
- **Relocatable:** every stored address is symbolic, including the sound driver's pc-relative
  jumps and jump tables. Proven by playing shifted builds (see the relocation test).
- **Code and data separated:**

  | Part | Bytes |
  |---|---|
  | Instructions, with Rare's function names and C source lines | 98,452 |
  | Typed data (literal pools, jump tables, lookup tables, strings) | 21,333 |
  | Alignment padding | 256 |
  | Deliberate `0xEFFF` error traps | 458 |

  No undecodable raw words are left. Data that hid in Rare's hand-written assembly (title-screen
  tables, the sound driver's pitch, decay and vibrato tables, its command tables and error
  messages, `test_path`) was found using emulator execution coverage plus static reference
  analysis, and is written as data.

What's left is optional:

- **Generic label names:** jump targets and unnamed data are `L_xxxxxxxx` / `D_xxxxxxxx`.
- **Editable formats:** in-game sprites, levels and music can be viewed but not yet edited as
  images or MIDI.
- **C decompilation.**

## Pointers are symbolic

Code and data can be edited and moved. Every address the game stores is written as a symbol,
never as a number:

```asm
	ldr	r2, _0800632c	@ =__text32_lma
	...
_0800632c:
	.word __text32_lma
```

```asm
tab_classes:  @ 0816acac
	.byte 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
	.word init_player+1
	.word act_player+1
```

- **Literal-pool loads** are emitted as `ldr rX, _<addr>`, so the assembler computes the offset;
  the comment shows the loaded value.
- **Pool words, jump tables and data pointers** are written as `label`, `label+offset` or
  `label+1` (for Thumb function pointers).
- **Data in `.rodata`/`.data`**: a word counts as a pointer if it points exactly at a named symbol
  or function. It also counts if it sits in a pointer table: a one-word object, or an object that
  is mostly pointers. Finally, it counts if it is a field that most objects of its family hold at
  the same offset (e.g. every `__chr_*` tile set starts with a pointer to `__chr_dkp`). Tile,
  sample and music data that only *look* like addresses stay as bytes.
- **The linker script** has no fixed addresses after `.boot`. Sections flow one after another, so
  an unmodified build lands on the original addresses, and anything that grows pushes what follows.

### Relocation test

`make compare` only shows the labels land on the original addresses. To show nothing still
depends on a hard-coded address, build with padding inserted and play the game:

```bash
make shifted SHIFT_CODE=0x1000
```

```bash
make shifted SHIFT_DATA=0x1000
```

```bash
python3 tools/reloc_test.py tools/romtest/romtest
```

`reloc_test.py` first plays a front-end tour: it quits a race into the title screen, cycles every
game mode, every character and the world list, then starts a race. It then starts each of the 40
tracks from the debug menu. Each run uses the same inputs on the original and both shifted ROMs,
and the screen is compared every 25–50 frames. Result: the **front-end is identical, and 40/40
tracks pass**. 39 tracks are identical, and Jungle 03 differs only because of an original-game
out-of-bounds read (below), whose result depends on which bytes follow the track's data.

## Assets

Every byte of the ROM lives in a named source file: code in `asm/`, labels and pointers in `data/`,
and every data block of 64 bytes or more in `assets/`, named after its symbol. `assets/` holds the
game's own graphics and sound, so it isn't committed; `tools/disasm_edits.py setup` makes it from your ELF. Title-screen files
keep the names recorded in the debug info (`src/title/gfx/game_mode_icons/bookicon.spr` →
`assets/title/gfx/game_mode_icons/bookicon/`). There are 1,838 asset files; 98% of the data bytes
are in them.

Where the format is known, assets are stored in editable formats and converted back at build time
(`tools/gfx.py`, into `build/assets/`). Every conversion is checked to give back the exact bytes:

| Format | Files | What |
|---|---|---|
| `*.8bpp.png`, `*.4bpp.png` | 776 | Tile sheets: title/menu sprites (bit depth and width from each sprite's OAM pieces), menu and title backgrounds. Indexed PNG; the pixel values are what the game uses, and the embedded palette is for viewing. |
| `*.rgb555.png` | 1 | The 16-bit full-screen bitmap (`CharSelect_image`). |
| `*.pal` | 114 | JASC palettes, 16 or 256 colours. |
| `*.wav` | 187 | Instrument samples: 8-bit signed PCM, at the rate from their `Sampinf` record, with the loop point in a `smpl` chunk. |
| `*.bin` | 761 | Formats not yet converted: in-game sprites (run-length compressed 4bpp, see below), level tile banks and maps, music sequences, sprite layout records, tables. |

Editing rules: keep PNGs indexed (palette mode) with the same width/height multiple of 8, and keep
WAVs 8-bit mono. A bigger or smaller asset is fine, because pointers are symbolic and everything
after it moves.

To look at everything as the game draws it, run:

```bash
python3 tools/export_preview.py baserom.gba maps/symbols.txt preview
```

This renders composed sprite frames, every in-game sprite (decoded), menu/title backgrounds from
their tilemaps, every level's course, distant ground and sky, palette swatches, and the songs as
MIDI files.

### Formats worked out so far

- **Front-end sprites** (`*_frames`, `*_info_N`, `*_char_N`, `*_plt`). A frame record is 16 bytes:
  tile pointer, size in words, piece count, info pointer. Each info piece is 12 bytes: relative y
  and x, OAM attr0/attr1 high bytes (shape, size, 8bpp, flips), the tile advance, and w/h.
- **In-game sprites** (`__spr_*`, `__spr_*_01`, `_02`). These are a chain of resolution levels,
  and the game picks one by distance (`spr_draw`). Level header: +0 offset of the tile-block table,
  +4 level length in 16-byte units, +14 per-frame offsets to piece lists. A piece list is a u16
  count followed by 6-byte OAM pieces. A tile block is a u16 tile count, then a run-length stream
  of u16 control words: bit 7 set copies `(c&0x7f)+1` halfwords, clear repeats byte `c>>8`. A
  zero word ends it (`spr_update_vram`).
- **Menu backgrounds** (`<name>_plt`, `_num_chars`, `_chars`, `_map_size_x/y`, `_map`). 8bpp tiles
  with u16 map entries. `diddytitle*` are 64×64 rotation backgrounds with byte-sized map entries.
- **Levels** (`tab_levels`, 9 words per level: palette, ground tiles, sky tiles, distant-ground
  map, course map, sky map, sky gradient, object placements, AI network). See `bg_init` in
  `background.c`; the display is mode 2, with two rotating/scaling layers.
  - Tile sets (`__chr_<level>_lvl`, `__chr_<level>_sky`) are a pointer to the shared bank
    `__chr_dkp` (a u16 count, then 5,196 8bpp tiles), a u16 count (≤ 256), and u16 bank indices.
  - Maps (`__map_<level>_lvl|gnd|sky`) are a u16 width and height in metatiles, then u16 metatile
    numbers. A metatile is 4×4 tiles: 8 u16 in `__frs_dkp`, each holding two 1-byte tile numbers.
    `_lvl` is the 128×128-tile (1024×1024 px) course the 3D floor is drawn from.
- **Music** (`tune_list` → `Songinf {tracks, ppqn, track pointers, vmap, samplist}`). Tracks use
  the sound driver's own opcodes (`midi_commands` in `audio.S`):
  - 0: tempo (3 bytes, µs per quarter note)
  - 1–4: delay (1–4 byte ticks)
  - 5/6: note on/off (channel, note, velocity)
  - 7: controller
  - 8: program change
  - 9: channel pressure
  - 10: pitch wheel
  - 11: end of track
  `export_preview.py` writes them out as standard MIDI files.

## Bug fixes

See [FIXES.md](FIXES.md): `make fixed` builds the fixed ROM and `make patch` makes an IPS patch.

## Bugs found so far

Found by playing every track and the front-end in mGBA with `tools/romtest` reporting
emulator-detected faults (illegal instructions, unmapped memory), plus reading the code. Fixed in
the patch (see [FIXES.md](FIXES.md)):

- **Farm 03 (Farm Feud) hangs on a black screen.** Its course has six start positions for four racers, and
  the "idx < 4" assert traps.
- **Doesn't start outside an emulator** (reported on a DS Lite under GBARunner3). At boot the
  debug print code writes to the cartridge bus (Rare's debugger port at 0x09FE2FFE, and
  newlib's stdio state, which was linked into ROM). Emulators and mask ROMs ignore those writes;
  flash chips take them as commands. The fixed ROM makes none, starts there, and plays on a real
  GBA from an EZ-Flash Omega.
- **Pilots are shown each other's special-item icons**: the icon table is in the character
  select's slot order, like the two tables below. Only Cranky had his own.
- **The huts never appear**: three courses place a hut or a wigwam, and the hut code works, but
  the type table gives its class to the wrong number. Restored.
- **A slow plane that touches a lava flame flies backwards**: the code that should stop it at
  zero speed zeroes the flame's speed instead.
- **Failed asserts hang the game** (223 sites). They print through AGBPrint on corrupted stdio
  state, then execute the undefined instruction `0xEFFF`.
- **Grip grab weapon reads through null pointers** once its target or parent is gone.
- **Computer players read past the AI network** on the 29 courses whose network has one route.
  On Jungle 03 they steered by a text-pointer table.
- **The races are silent**, though the ROM has six course themes and final-lap speed-up code.
  The fixed build plays each world's theme.
- **Races started from the front-end hang** on most courses, Dog Fights included. The camera
  fly-in is read from the course's AI network, and only six courses have one; on the others a
  garbage path of hundreds of points overruns a 32-point buffer and wrecks RAM.
- **Stars and circles along the bottom of the screen** in races are the developers' CPU-time
  meter, drawn straight into OAM. The fixed build hides it.
- **The sound driver writes a stopped channel's state through the wrong register**, so a music
  note whose one-shot sample ends early keeps playing past the end of the sample. The race music
  is what triggers it.
- **The stories have the wrong pilots, and highlighting "Back to the Light" hangs**: the story
  table uses the character select's slot numbers (Diddy, Dixie, K. Rool) where the game expects
  character numbers, so the stories flew Krunch, a nonexistent character 6 (garbage sound and
  sprite, then a hang) and Cranky. K. Rool's Gold, below it, couldn't be reached at all.
- **The game boots into its debug menu**, though its Nintendo and Rare logo screens and intro
  animation are complete and lead to the title. The patches boot through them, and L+R opens
  the debug menu.
- **Four courses show no map or the wrong one in the race HUD**, though their maps are finished
  and in the sprite table. Wired in.
- **The character select picks the wrong pilot** (screen slots used as character numbers; only
  Cranky is right), never offers Donkey Kong (races only allow five characters, though his
  sprites work), and draws its colour highlights 7 pixels off the sepia figures. Fixed; the
  Redneck Kong cut-out over Candy Kong's spot is left unselectable, since neither has race data.
- **Race positions come out wrong**: the code that ranks the four racers each frame swaps two
  of them by copying one over the other, so one racer is counted twice and another dropped
  (positions like 4th, 2nd, 1st, 1st; in 29 of 180 samples across four courses, and for most
  of a Chicken Chase race). Your own position on the HUD could be wrong (2nd when you were 3rd). Fixed.
- **The old story mode is broken in four places** (it never ran): a stray overlay pointer, a
  sprite routine that unbalances the stack, and two uses of clobbered registers. Fixed, the
  patch plays K. Rool's Gold's story from the Stories menu.

New in the patch, not a fix: **Dog Fights has opponents** that start ahead of you, hunt you and
fire weapons at you, and **a fight to the finish**: three lives each, RETIRE when you're shot
down, FINISH when all three opponents are (see FIXES.md). K. Rool's Gold, a dogfight course, plays
the same way. It's new design; the build has no dogfight game to restore.

Not fixed (no data to fix them with):

- **Unfinished tracks.** 18 of the 41 courses have placeholder ground stamped with their menu
  slot ("R3-2" and so on; see `COURSES.md`). Beach 03, Farm 03 and Haunted 01 have no AI network
  at all.
- **No dogfight game.** Dog Fights starts an ordinary race on an arena course; no code outside
  the menu knows which mode was chosen. The patch adds a dogfight of its own design.

## Status / roadmap

- [x] Rebuild ROM from ELF, map every code byte to its original source file
- [x] Annotated per-module listings with symbols, line numbers, pools, and jump tables
- [x] Asset map with original filenames
- [x] Reassemblable source with `make compare` producing a byte-identical ROM
- [x] Standalone Python ELF -> .gba converter
- [x] Data/code separation everywhere (sound driver tables, title-screen tables, test_path)
- [x] Unused content documented (UNUSED.md)
- [x] Symbolic pointers in code and data, flowing linker layout, relocation test 40/40
- [x] Headless mGBA test harness (`tools/romtest`)
- [x] Split all data into named asset files, extracted from your own ELF (not committed)
- [x] Editable formats for sprites/backgrounds (PNG), palettes (.pal), samples (.wav)
- [x] Front-end sprite data that was hidden in the audio.S code range is now data, with symbolic
      pointers; tables inside hand-written title asm are now symbolic too
- [x] Decode level graphics (rendered by `export_preview.py`) and music (exported as MIDI)
- [ ] Editable formats for level maps and music (round-trip through the build)
- [ ] Editable format for in-game sprites (needs an encoder that reproduces the original RLE)
- [ ] Matching decompilation of the C modules. The compiler is the same GCC 2.9 lineage
      `agbcc` derives from, and line tables give the source line for every instruction.
- [x] Bug-fix build (`make fixed`) and IPS patch (`patches/`, `make patch`): 16 fixes so far,
      including music in the races and playable Stories with K. Rool's Gold's story, plus a
      dogfight for Dog Fights; see FIXES.md
- [ ] More fixes: AI networks for the tracks that have none

## Licence

Everything in this repository is our own work, dedicated to the public domain under
[CC0 1.0 Universal](LICENSE): use, copy, change and share it for any purpose, with no
permission or credit needed.

That covers only what is here. *Diddy Kong Pilot*, its code, data, graphics, sound, text and
names are Rare's and Nintendo's, and this repository contains none of them: the disassembly,
assets and ROM are made on your machine from your own copy of the game, and the patches hold
only our bytes (the updates build makes what it needs of Rare's data in RAM, from the player's
own ROM; its tables refer to Rare's data by address). CC0 grants no rights in
their work. Names of the game's functions, files and characters appear in our tools and notes
only to refer to them. As CC0 itself says, no trademark or patent rights are waived or
licensed.

mGBA, which `tools/romtest` builds against, is under its own licence (MPL 2.0) and isn't
included; `tools/romtest/trace_hooks.py` adds our hook lines to your copy of its source.
