# romtest

Runs a ROM headlessly in [mGBA](https://mgba.io) with scripted button presses and prints a hash
of the screen every N frames. Two ROMs that behave identically print identical hashes. That's
how the relocation test (`tools/reloc_test.py`) checks shifted builds, and how bug fixes can be
checked for side effects.

```
romtest ROM FRAMES EVERY [--ppm PREFIX] [FRAME:KEY[:HOLD] ...]
```

- `KEY` is `A B SELECT START RIGHT LEFT UP DOWN R L`, held for `HOLD` frames (default 6).
- `--ppm PREFIX` also saves each checkpoint as `PREFIX_<frame>.ppm`.
- `RAM_OUT=file` in the environment dumps EWRAM (256 KiB) then IWRAM (32 KiB) after the last frame;
  with `RAM_VIDEO` also set, palette RAM, VRAM and OAM follow.
- `POKE="FRAME:ADDR=VALUE,FRAME:ADDR|VALUE"` writes (`=`) or ORs (`|`) a 32-bit word into memory
  just before that frame (hex address and value). For example `POKE="250:03003398|40"` sets
  `sys_flags` bit 0x40 before a race starts, so the computer flies the player's plane.
- `TILT="FRAME:DX:DY,..."` gives the cartridge mGBA's tilt sensor (the two-axis accelerometer at
  0x0E008000, as on Nintendo's tilt cartridge) and, from each `FRAME` on, reports `DX`, `DY`
  (signed) away from its resting reading 0x3A0. The sensor shares the save-RAM address range, so
  with `TILT` the cartridge has no save RAM. Example: choose TILT MOTION in Options, then
  `TILT="1:0:0,4700:-80:0"` leans the console from frame 4700 (see `wiki/Options.md`).
- `SAV_IN=file` loads that save file before the game starts (the file itself isn't written to);
  with `RAM_SRAM` the save RAM after the run is in the `RAM_OUT` dump.
- Up to 4096 key presses can be given.
- The last line, `stores-to-rom N`, counts writes the game made to ROM addresses.

Example: boot the debug menu, start Beach 00, and hold A to fly.

```bash
./romtest ../../baserom.gba 1500 100 200:START 500:A:900
```

## Building

mGBA is built as a static library with every frontend and optional dependency turned off. You
need mGBA source, `cmake`, `ninja` and a C compiler:

```bash
cmake -G Ninja -S path/to/mgba -B path/to/mgba/build -DCMAKE_BUILD_TYPE=Release -DBUILD_QT=OFF -DBUILD_SDL=OFF -DBUILD_STATIC=ON -DBUILD_SHARED=OFF -DBUILD_GL=OFF -DBUILD_GLES2=OFF -DBUILD_GLES3=OFF -DUSE_FFMPEG=OFF -DUSE_LIBZIP=OFF -DUSE_MINIZIP=OFF -DUSE_PNG=OFF -DUSE_SQLITE3=OFF -DUSE_LUA=OFF -DUSE_ELF=OFF -DUSE_EPOXY=OFF -DUSE_DISCORD_RPC=OFF -DUSE_EDITLINE=OFF -DUSE_LZMA=OFF -DUSE_ZLIB=OFF -DENABLE_SCRIPTING=OFF -DM_CORE_GB=OFF -DBUILD_LTO=OFF
```

```bash
ninja -C path/to/mgba/build
```

```bash
make -C tools/romtest MGBA_SRC=path/to/mgba MGBA_BUILD=path/to/mgba/build
```

The Makefile copies the exact `-D` defines libmgba was built with. Without them `struct mCore`
has a different layout and the program crashes on its first call.

## Execution coverage (`cover`)

`cover.c` is romtest plus an execution hook. It ORs every executed instruction address
(ROM and IWRAM code) into the bitmap file `$COVER`, so many runs accumulate into one picture.
That's how [UNUSED.md](../../UNUSED.md) tells code that ran from code that never did. It needs
three small hooks in mGBA (instruction execution, loads and stores):

```bash
python3 tools/romtest/trace_hooks.py path/to/mgba
```

```bash
ninja -C path/to/mgba/build
```

Then build `cover` like romtest, with `cover.c` instead of `romtest.c`, and run it with
`COVER=coverage.bin`.

`perf.c` uses the same hooks to profile frames `PERF_FROM`..`PERF_TO`: instructions per frame
(all, and in the sound driver), I/O register writes by block, and with `PERF_WAIT=080063bc`
(the main loop's wait for VBlank) the scanlines each frame uses out of 228. `PERF_HIST=file`
writes the sound driver's executions per address, `PERF_IO=file` the writes per I/O register. The hooks are null unless a program sets them, so the patched library
behaves exactly like the original.
