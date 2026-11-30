# updates/

Everything in this folder is **new work made for this project**, for the updates patch
(`patches/dkp2001_updates.ips`), and like the rest of the repository it is
dedicated to the public domain under CC0 (`LICENSE`). None of it comes from the original game, Rare or Nintendo.
It was written by Claude (an AI) at the direction of the project's owner.

The rest of the repository is the disassembly of Rare's 2001 build (`asm/`, `data/`) and the
fixes patch (`asm/fixes.s`), which only repairs and restores what that build already contains.
This folder is kept separate so it's always clear what is theirs and what is ours.

## Rules

- **Rare's assets are never modified.** Their graphics, music, sound and text are used, if at
  all, by reference from the player's own ROM, exactly as they are. Nothing here copies, edits,
  recolours or redraws them.
- **Nothing copied from anywhere else**, and no new drawings of Nintendo's characters.
- **Original assets follow the game's look**: built from the colours of the palettes they sit
  in, drawn to the same rules as the surrounding art (shading ramps, light direction, detail),
  and checked in in-game screenshots next to the originals. Each keeps its editable source
  next to it.
- **Labelled as ours.** Anything here is our design, not a reconstruction of what Rare meant.
  `FIXES.md` lists it under "New behaviour (updates patch only)".

## Layout

| Folder | What goes there |
|---|---|
| `code/` | New game code, assembled only with `UPDATES` (after `asm/fixes.s`, in the same `.fixes` section at the end of the ROM). It reaches the game through small hooks in `asm/src`, each tagged `FIX "<id>"` and wrapped in `.ifdef UPDATES`. |
| `courses/` | New course data: layouts, object placements, AI routes. |
| `art/` | Original graphics, with their source images. |
| `music/` | Original music and sounds, with their sources. |
| `text/` | New text: credits, tips. |

## Contents

| File | What |
|---|---|
| `text/course_names.s` | New course names: level 37 is **Temple Tangle**. |
| `art/temple_tangle/` | Temple Tangle's course picture: `paint.py` paints it (no source images), and writes `picture.png`, `tiles.bin` and `palette.bin`. `art/pictures.s` puts it in the ROM. |
| `courses/temple_tangle.py` | Temple Tangle's race: racing line, hidden checkpoints, pickups, scenery, walls, HUD map, and its ground (`temple_tangle_ground.s`, made with `--ground` from your ROM: a map of Rare's metatiles, arranged by us). `tools/course_build.py` turns it into `temple_tangle.s` (the game's object-list and AI-network formats); the Makefile reruns it when the `.py` changes. |
| `music/jungle.py` | The jungle theme: an original tune, built by `tools/song_build.py` into `jungle.s`. `music/tune_list.s` is the song list with it added (tune 7). |
| `art/cup_results/` | The results backgrounds: `paint.py` paints them (no source images) into `race/` (RESULTS: a finish-line beach) and `final/` (FINAL RESULTS: a trophy room) and `best/` (BEST TIMES: a jungle clearing with our plane, `plane3d.py`), with tiles, map and palette. |
| `art/time_marks.bin` | The timer's ' and " marks (ours), drawn in the style of Rare's HUD digits. |
| `art/lap_marks.py` (`.bin`) | The lap text's letters L A P F I N (ours), in the same style: LAP 1, LAP 2, FINAL LAP. |
| `code/cup.s` | Cups for Racing (four races, standings, final results) and the Clock Race return (`cups` in `FIXES.md`). |
| `code/best.s` | Clock Race best times: the save, the BEST TIMES chart, the course list's BEST TIME line (`best-times` in `FIXES.md`). |
| `code/racers.s` | Racer names on the character select, and Rusty, the seventh racer (`racer-names` in `FIXES.md`). |
| `code/darktower.s` | Dark Tower's task (FIXES.md `dark-tower`): the lamps, turrets, dark sockets, cables, core, gloom orbs and Baron Blackout, as object classes for Rare's object types 19-26. |
| `art/darktower/` | Dark Tower's props (ours): `build_props.py` models and renders the lamp, turret, dark socket, cable spark, core and gloom orb into `NAME.bin` / `NAME_pal.bin`; `props.png` shows every frame. `darktower.s` puts them in the ROM. |
| `art/boss/` | Baron Blackout and the Snuffer (ours): `model.py` (the 3D model, on Rusty's renderer), `build_boss.py` (65 angles x 3 sizes into `boss.bin`, `boss_pal.bin`, `boss.png`). |
| `courses/dark_tower/walls.py` | Dark Tower's walls: a square inside the arena (`walls.bin`). |
| `music/baron.py` | Baron Blackout's theme (tune 16), from when he comes out of the core. |
| `art/rusty/` | Rusty (ours): `model.py` (him and his plane as a small 3D model), `build_sprite.py` (his in-race sprite, 65 angles x 3 sizes), `build_head.py` (his racer icon), `build_cutout.py` (the select screen: him with his VICTORY sign, in colour and in sepia), `build_small.py` (his course-menu picture), `rusty.s`. |
| `sound/rusty/` | Rusty's voice (ours, synthesised): `voice.py` writes the samples; `rusty_voice.s` adds them as effects 105-112. |
| `music/results.py`, `final_results.py`, `final_results_runner_up.py` | The results screens' tunes: RESULTS (reggae), FINAL RESULTS won (victory anthem) and not won (a gentler tune). |
| `music/fanfare_1st.py` ... `fanfare_4th.py` | The finish fanfares (played once): 1st; 2nd and 3rd, variations of it; 4th (or retiring), a different tune. |
| `music/best_times.py` | The BEST TIMES chart's tune: a chill jungle reggae. |
| `code/walls.s` | Invisible walls along a course's track (`course-walls` in `FIXES.md`). |
| `code/dogfight.s` | Dog Fights (and K. Rool's Gold's fight): opponents that hunt the player, weapons for everyone, three lives each, the place indicator as a score, and the endings. See `dogfight-opponents` and `dogfight-scoring` in `FIXES.md`. |

## Building

```bash
make updated
```

```bash
make patch
```

`make updated` builds `build_updated/dkp.gba` (fixes plus this folder); `make patch` writes both
patches.
