# Working notes

What we've learned about how the game works, the decisions made, and the plan. Kept so the
project doesn't depend on anyone's memory of past sessions. Symbol names are in
`maps/symbols.txt`; struct and field offsets below are byte offsets.

## Decisions (from the project's owner)

- **Two patches.** `dkp2001_fixes.ips`: bug fixes and content the build already has (`FIXES`).
  `dkp2001_updates.ips`: the same plus our own new work (`UPDATES`). Each applies to the
  original ROM on its own. Neither moves or copies Rare's data: the updates build leaves every
  original byte where it was (only our hooks change it) and makes its versions of Rare's tables
  (Rusty's rows added) and pylon-free races in RAM at boot (`updates/code/tables.s`).
- **CC0.** The repository is CC0 and holds only our work: no disassembly text (it's generated
  from the owner's ELF; `edits/` keeps our changes to it), no Rare bytes in the published
  patches, no mGBA source (`tools/romtest/trace_hooks.py` adds our hook lines).
- **Rare's assets are never modified**: no edits, recolours or redraws. They may be used as they
  are, by reference. New work is our own and lives in `updates/` (see `updates/README.md`).
- **Nothing copied** from elsewhere; no new drawings of Nintendo's characters. Original assets
  must match the game's look (its palettes, shading rules, detail) without imitating its art.
- **Accuracy first.** Restorations only where the build itself is complete and shows the intent;
  anything that's our design is labelled as such. Don't present guesses as Rare's intent.
- **No ROM, ELF or extracted assets in the repo**, and no mention of outside wiki pages the owner
  pointed us to. Patched ROMs are sent to the owner directly, never committed.
- **Boot:** the game boots through its own logos to the title; the debug menu is on L+R.
- **Rare-style humour** is welcome in the updates patch (credits, tips), kept to its own corner.
- Wanted: a complete version of the game. Plan below.

## Engine

**Main loop** (`AgbMain`, main.c): reads keys (`sys_joycnt` held, `sys_joytrg` pressed; A 1,
B 2, Select 4, Start 8, Right 0x10, Left 0x20, Up 0x40, Down 0x80, R 0x100, L 0x200),
reads the tilt sensor, then calls `sys_mode` (a function pointer: `logo_process`, `title`,
`menu_process` (debug menu), `game_process`, ...). `sys_flags` (0x03003398) holds global flags:
0x100 = race started from the front-end, 0x40 = the computer flies the player's plane (attract
demo), 0x20/0x80/0x04 race-state bits.

**Front-ends.** Two of them:
- the old hand-written one (`src/title/*.s`): `title` dispatches on `TITLE_STATE` through
  `state_jt`: 2 game-type carousel, 3 zoom, 4 character select, 5 story mode, 6 dogfight
  select, 7 level select, 8 controls. Uses `LOCAL_MEM` (0x020000ec) as shared scratch.
- the C one (`src/menu/*.c`): course and story lists. `menu_main_state`: 7 starts the chosen
  race (`game_init`), 8 hands back to the old character select. `virtual_mode` /
  `current_mode`: 0 Racing, 1 Stories, 2 Dog Fights, 3 Battles, 4 Clock Race (5 Options in
  the carousel). These stay set during a race; nothing outside the menu reads them except our
  code.
- `select_indices` (one row of 6 per world or story, `level - 1`): rows 0-3 the mode lists,
  4-8 the five Racing worlds (4 courses each), 9-11 the three stories (4 courses each).
  `select_strings`: course names by level, then world names (42-46) and story names (47-49).
- Character select slots (after `FIX "charsel"`): 0 Cranky, 1 Diddy, 2 Kong, 3 Krash,
  4 K. Rool, 5 Dixie, 6 Redneck (unreachable). Game character numbers: 0 Cranky, 1 Diddy,
  2 Krunch, 3 K. Rool, 4 Dixie, 5 Kong. `setup_player_data` maps a character to its sprite set
  (`tab_sprites` 5, 1, 4, 6, 2, 3).

**Courses.** `tab_levels[level]`, 9 words: level palette, level tiles (`__chr_*_lvl`), sky
tiles, ground map (`__map_*_gnd`), level map (`__map_*_lvl`), sky map, sky gradient
(`__pal_grad_sky_*`), object list (`obj_*`), AI network (`__net_*`). Levels 1-41 (no 0).
Tiles are 4x4 metatiles (`__frs_dkp`) over the tile bank (`__chr_dkp`). World positions are
8.8 fixed point; maps are about 1024 units across.

**AI network** (`__net_*`): hword route count N, then N hword offsets (bytes, from the network
start) to routes. A route is an hword point count, then 8-byte points: hword flags (bit 1 is
tested when skipping points), x, y, z in whole units (`ai_steer` reads point i at
route + 2 + 8i). Computer player n follows route n (fixed to fall back to route 0). A six-route
network's last route is instead the front-end camera fly-in path, in 12-byte records (an hword,
then x, y, z, two angles; `campan_load2`).

**Objects.** Each object (from `obj_new`, free list `object_free_list`, next at +4): +0 hword
flags, +2 hword type (1 player, 2 computer player), +32/+36/+40 x/y/z (8.8), +44/+48/+52
velocity, +60 heading (16-bit angle; forward is (sin, cos) in x, z), +76 pointer to its
level-object record, +80 flags (bit 3 armed), +84 player number, +104 speed, +130 character
(after `setup_player_data`), +134/+136/+138 weapon stack, +140 weapon count, +164 race
progress, +168/+172 route point and lap. `players[0..3]` (0x02003b04); player 0 is the human.

**Race monitor** (`monitor`, 0x02003b18): +80 state (0 intro, 1 GET READY, 2 GO, 3 racing,
4 finished, 5 retired), +84 strikes allowed (3), +85 laps (3), +86+p laps done, +94+p pylon
strikes (the dogfight's hits), +106+p place, +131 show-the-strike-counter timer, +136 the
player's place shown by the HUD, +140 end timer (then object 75 returns to the front-end).
Laps come from `act_starthoop` (`race_complete_lap`), strikes from `act_pylon`
(`race_fail_player` on the third).

**Course objects** (record data at the object's +76; angles: a byte b gives heading
(128 - b) << 8, so b = 0 faces -z, 64 +x, 128 +z, 192 -x; forward for heading h is
(sin h, cos h) in (x, z)):
- `start_pos` (types 4, 35): byte 0 player slot 0-3, byte 1 heading. The plane starts about
  570 units *behind* the marker and flies in during the intro, reaching it around GO, so the
  run-up must be clear. The marker object is then freed.
- `starthoop` (5): byte 0 = travel direction (128 - b). A lap counts when a plane crosses the
  hoop's line from behind to in front within about 64 units sideways (no height check). On a
  lap, pylons not yet taken become strikes (`race_complete_lap`).
- `pylon` (52-56): byte 0 the pass ray A, byte 1 its order (pylons are taken in order:
  only pylon `monitor+98+p` is live), byte 2 the strike ray B (normally A + 128), byte 3
  sprite flip (0 = flipped). A pass or strike happens when the bearing from the pylon to the
  plane crosses that ray (within 90 degrees of it). Third strike fails the race.
  `monitor+128` counts pylons.
- `powerup`: no data; the type is the kind. 27 random weapon 1-10, 29 weapon 13, 30 weapon
  14, 28 nothing. Respawns after about 1.4 s.
- `banana` (32): no data; +1 banana. `turbo` (31): byte 0 scale; boost 4 on touch.
- `booster` (57): byte 0 direction; boosts a plane heading within about 56 degrees of it.
  `groundboost` (63): the same, only below 8 units high.
- `directional_arrow` (76): byte 0 HUD arrow 0-4; invisible trigger, human only.
- `static` (33 no collision; 15, 49, 50, 66, 87-90, 94 solid): byte 0 scale, times 4 into the
  sprite's scale where 256 is full size (0 gives 48); the sprite is the type's `tab_types` entry.
- **Place** = laps, then pylons resolved, then distance to the next pylon. The computer
  players' `+164` progress is from their route and only used to aim weapons.

**Controls** (`plr_ctrl`, 16 bytes per player): +0 buttons (1 accelerate, 2 fire, 0x300 hard
turn), +8 stick x, +12 stick y. Computer players fill it in `ai_steer` / `ai_think`.

**Weapons**: ids 1-10 from powerups (`react_powerup`: random 1-10), 13 and 14 from special
powerups; `move_player`'s switch fires them. `ai_think` knows 1-8.

**Sprites**: `tab_sprites`, 8-byte entries (pointer, then palette etc.). Read entries from the
ROM, not by counting `.word` lines in `data/rodata.s` (entry 0 has no pointer). Notable: 99-114
HUD course maps, 121 GO, 122 GET READY, 123 FINISH, 124 RETIRE.

**Sound**: `audio_new_fx(id, ...)`; ids are the `SFX_*` names in `maps/symbols.txt`
(e.g. 55 `SFX_MISS`, 60 `SFX_CRANKY_LOVELY`). Tunes (`tune_list`): 0 beach, 1 snow, 2 lava,
3 menu, 4 bayou, 5 haunted, 6 castle.

**Story mode** (old front-end, `title_story.s`): `krool_story_info` -> stage list
(`krool_stage0`; 4 bytes per stage: text command, scene command; 0xFFFF starts a game);
`krool_text_page_N` text in the small font's encoding (`tools/story_text.py`). Only K. Rool's
Gold has story data.

## Front-end, HUD and sound tables

These are verified against the code and data. The wiki (`wiki/`) describes them for readers.

- **Debug menu** (`menu.c`): rows `menu_entries` Level / Player / Blend. Level is
  `level_entries` (40 names), mapped through `level_index`: Haunted 00-03 are levels 30-33, before
  Jungle 34-37 and Swamp 26-29, and level 25 (Farm Attract) has no entry. Player is `CHAR_SELECTED`
  0-5, shown as a digit. Blend steps `sys_flags` bits 4-5 (`+= 16, & 63`), whose values are named
  by `blend_entries` Off/Alpha/Up/Down; the race code uses those bits too. A/B step the value
  (wrapping), Up/Down pick the row, START calls `game_init`.
- **Difficulty labels** (`difficulty_strings`): NOVICE, PRO PILOT, VETERAN, ACE, MASTER, picked by
  the entry's position in the list for modes 0, 2 and 3; Clock Race (mode 4) always prints NOVICE.
  Headings (`mode_strings`): SELECT WORLD / STORY / DOGFIGHT / BATTLE.
- **Menu pictures** (`D_084d7920`, by level): 1 crab_beach, 2 fishbeach, 3 beach_barricade,
  5 magma_mainland, 8 snowballsnapshot (Frosty Lake), 9 dawn_duel, 12 krools_darktower,
  16 peaceful_passage, 17 focal_feud, 20 chickenrun, 21 hatch_match, 30 small_haunted (Whisper
  Woods, which no menu lists, so never shown), 31 hair_raising_rescue, 34 grubgrab,
  35 jungle_dogfight, 38 fly_like_the_wind, 39 wasteland_wipeout; everything else not_used.
- **Award coins** (`D_084d7af0`): qmark, gold, silver, bronze, scroll4, scroll5, hand. Only hand is
  shown: `state_level_get_award` is a stub.
- **Course names in two languages.** `select_strings` is `char*[2][50]`, indexed by
  `current_language`, which `menu_main` sets from `language`, a ROM constant 0. The second set has
  Japanese names, in the menus' Japanese font (`menu_bright_text_japanese`), for five levels only:
  1 ?くわくビーチ (character 0x2e is blank in the font), 5 マグマだいち, 8 ひえびえレイク,
  20 チキンチェイス, 30 ささやきのもり. The rest repeat the English names.
- **HUD course maps** (`init_hud_map` cases): levels 1, 2, 3, 5, 8, 9 (Snow 00's map), 12 (a
  blank), 16, 20, 21, 30, 31.
- **Title screen:** `plot_e3_stuff` (fe_title.s) sets up `e3_frames` and then `rare_frames`, but
  calls `sprite_plot` only once, for the Rare logo, so the E3 logo is never drawn.
  `animate_diddy_plane` cycles `diddytitle0`-`2`. The Options screen (`title_control.s`) loads
  `tournament_background` (a beach with a START banner); so does the unused `title_levsel.s`.
- **Lap display:** on a new lap `act_hud_status` sets the HUD flag sprite (22 `hud_flaga`, 23
  `hud_flagb`) and plays LAP2 / FINAL_LAP; on the final lap it also scales the tempo by 14/16. The
  `lap2`, `finallap` and `1st` banner sprites in `tab_sprites` are never shown.
- **Items:** holding B for about 75 frames rotates the three-item stack. A start boost is checked
  for each of the four planes: A held 1-9 frames when the race starts gives `player_boost(.., 3)`,
  10-19 frames gives boost 0. Weapons 9 and 10 both make a grip grab (type 12; state `+80`, timer `+84`, target `+88`,
  parent `+92`, sound handle `+104`: it loops PULSE6 until `audio_halt_fx`, which only the exit at
  act_weapon.c:947 calls; the 600-frame time-out at :1127 and the react function don't); type 13
  (`weapon_clasp_grasp`) has stub functions (its act just frees it) and nothing creates it.
  Weapons 11-14 do nothing; for 13 and 14 the HUD shows `tab_character_weapons[character]`. The
  original's table is in character-select slot order (bobl, bobl, popi, boro, wiwe, prpa, chci
  for Cranky, Redneck, Diddy, Kong, Krash, K. Rool, Dixie), so by character number only Cranky
  got his own; `special-icons` reorders it (bobl, popi, wiwe, prpa, chci, boro, bobl).
- **Pickups** (`init_powerup` / `react_powerup`): type 27 sprite 86 `ballon` (blue "?"), random
  item 1-10; type 29 sprite 85 `dkbubble` (red DK ball), item 13; type 30 sprite 84 `chance` (green
  face), item 14; type 28 no sprite, nothing, never placed. Placements: 82 / 6 / 11.
- **Object type and class names:** `maps/symbols.txt` has the developers' enum values, `OBJ_*`
  (1-99, `OBJ_NUM` 100) and `CLASS_*` (1-60). `tab_types[type]` = {class, sprite}; a type with
  class 0 is never created (`huts` gives 46 and 48 type 47's class). `wiki/Object_types.md` lists
  them with placements. The race
  monitor (type 60) makes the HUD (37-43; no 41 on levels 3, 12 and 16); level 21 runs
  `FARM_EGG_MONITOR` (73) and level 31 `HAPPY_SOUL_MONITOR` (78) instead, each with its own HUD.
- **Happy-soul game** (level 31, works): monitor +84 clock (10800 frames), +88/+89 souls out /
  max (10), +90/+91 carried / max (5), +92 the ghost's score, +94 the player's. A soul
  (`act_happy_soul`): states 0 appearing, 1 waiting, 2 circling its carrier, 3 flying into
  the well or the soul eater. The soul eater (82) hunts waiting souls. `act_happy_soul_monitor`
  is a three-step countdown on `+84` (`+80` the step): 160 frames' hold, the 10800-frame game,
  then 300 frames more (play continues) and it makes the race's fade-out object (75) and
  switches itself off; the game returns to the main menu with no result (confirmed in a full
  run). Level 32 has the soul points and a well but gets the race monitor (60), whose `+88` and
  `+89` are both 0, so its generators make no souls.
- **Egg game** (level 21, partial): `init_farm_egg_monitor` makes HUD parts 38, 37 and 74 and
  holds play for 160 frames (`+84`), then sets the racing bits in `sys_flags`; `+88`/`+89` eggs
  out / max (7). Three generators (71) make one egg (72) each. `react_farm_egg`: the human
  player (type 1 only) without bit 19 (0x80000) in `+80` takes the egg (state 1, `+84` carrier,
  bit 19 set). `act_farm_egg`: state 1 follows the carrier while bit 19 is set, else state 2
  (falls, lands at y 0x500, state 0, hittable again). `move_player` (plane.c:538): a short B
  press while carrying clears bit 19 (drops the egg) instead of firing. Nest points (70) and
  `act_farm_egg_hud` are empty; the HUD's digits are constants (4 2 / 2 4 1 3).
- **Swamp and jungle tasks** (`act_swamp.c`, `act_jungle.c`: one template, same line numbers):
  each init sets a sprite, a scale and a hit cylinder; every act and react is empty, so the
  objects are drawn and inert. Sprites: frog point 39 `swamp_frog_on_pad`, gun 40
  `swamp_goo_gun_mon` (many facings), target beast 42 `swamp_target_mon_jump`, lily pad none;
  grub hole 44 `jungel_worm_jump` (animates), crow point 25 (`ghost`, borrowed, at height 20),
  royal bird 30 (`evilghost`, borrowed). Unused: 38 `swamp_frog_hanging`, 41
  `swamp_target_mon_hit`. Grub Grab's menu picture shows the plan (grub, big bird, crowned
  chick in a nest, Dixie).
- **Beach Barricade** (level 3; `act_beach.c`, the same template): the beach gun (45, class
  6 with no act: `act_beach_gun` is unreferenced) gets sprite 8 `gunhut` (16 facings), scale 60
  and a hit cylinder; its react is empty. It stands at (512, 512), the prize point at
  (512, 5, 420), crate points at (152, 152), (824, 664), (376, 936), (624, 392), the nasty bird
  at (512, 10, 48). `init_race_monitor` leaves HUD_POSITION (41) out on levels 3, 12 and 16.
- **Dark Tower as Rare laid it out** (level 12, `obj_keep_00`; no classes, no sprites): records
  are a type only. `KEEP_K_MECHAHEAD` at (512, 15, 512) on the central machine platform;
  `KEEP_PILLAR` at (400|624, 400|624), the platform's corner blocks; `KEEP_K_MISSILE` at
  (252, 404), (252, 620), (404, 252), (404, 772), (620, 252), (620, 772), (772, 404),
  (772, 620), the green tube pads; `KEEP_FLAME` at (64|960, 512) and (512, 64|960), the
  grilles; `KEEP_K_SWITCH` at (152|872, 152|872), the blue burst pads; `KEEP_K_POWERPOINT` at
  (24|1000, 24|1000), the red gems with cables; start at (624, 928). The menu picture
  `krools_darktower` shows the mecha head between pillars firing missiles. Our Dark Tower
  (updates) reuses these spots for its own objects.
- **Peaceful Passage** (level 16, `obj_lake_00`): placeholder ground ("S1-3"), but the objects
  fit `__spr_hud_map_lake_00` (three islands, a cross on the long one), which `init_hud_map`
  shows: `LAKE_GUN` (34, no class) at (512, 864) on the cross, five `LAKE_TREE`s around it,
  `LAKE_WIGWAM` (48) at (784, 144) on the round island, six pickups on the islands, three
  `START_POS` at (38, 549), (992, 64), (992, 864), all slot 0 (the player uses the first; the
  computer planes get none and start at x 0). The menu picture shows a lake monster, diving
  birds and Diddy; none of those has an object or a sprite. With `huts`, the wigwam now stands
  at its spot on the placeholder water.
- **Cranky Panky** (level 22, `obj_farm_02` inline in rodata): one `START_POS` at (512, 904),
  one three-point route, the "S1-4" placeholder; no objects, picture, HUD map or level-specific
  code. Nothing else in the ROM refers to the task.
- **Farm Feud** (level 23, `obj_farm_03`): `START_POS` slot 0 at (768, 0, 960) heading 0; slots
  1-5 at (144, 144), (96, 128), (128, 96), (48, 112), (112, 48), all y 20 and heading byte
  0x60 (0x2000, towards the centre): one against five. `PRIZE_POINT` at (512, 5, 512) and
  `GUN_UPGRADE_1` at (512, 15, 512), over the pond; eight `FARM_TREE`s; a network with zero
  routes. `__spr_hud_map_farm_03` is farm_00's map with "1/3" on it (no `init_hud_map` case).
- **Object types with no placements** (but code): 18 keep mine (state countdown, react only
  asserts), 31 turbo (sprite 89, the star; boost on touch, plays STAR_COLLECT), 44 bouncing bomb (falls, damped bounce,
  frees itself), 47 beach hut, 51 bonus item (the star too, or sprite 84 on level 16; rises,
  times out; on any touch frees itself, with a sound for the player; gives nothing). Code
  (`obj_new`) creates only types 7-12, 37-43, 72, 74, 75, 77, 79 and 81, none of these.
  `act_beacon.c` has no class at all.
- **Lava flame** (type 64, `react_lava_flame`, only on Lava 00, seven of them): a plane touching it
  gets +96 in +112 (upward push, added to y and decayed by 16 a frame in `plane.c`) and -80 speed
  (+104). The clamp for negative speed writes 0 to the *flame's* +104 (`r5`), not the plane's, so
  a plane slower than 80 goes backwards (fixed: `flame-clamp`).
- **Sprite-table entries nothing sets** (25 of 125; `tools/const_args.py sprites`): 26 pumpkin,
  27 skull, 38 swamp_frog_hanging, 41 swamp_target_mon_hit, 45 candy_head, twelve item icons
  (56 swsw, 59 hiha, 60 flfl, 61 lodo, 62 wiwo, 76 blbo, 77 crco, 78 shdi, 79 babu, 80 rodr,
  81 rere, 82 chance), 95 1st, 96 finallap, 97 logocoin, 98 lap2, and the HUD maps 100, 106,
  111 and 114. Sprite 50 `ghost_head` is used: the happy-soul HUD shows it opposite the
  player's head.
- **Tilt** (`sys_tilt.s`, ARM, in IWRAM): reads a two-axis accelerometer at 0x0E008000 (bytes
  at +0x200/+0x300 for x, +0x400/+0x500 for y, the high bytes masked to 7 bits), then writes 0x55
  to +0 and 0xAA to +0x100 to start the next sample. `AgbMain` reads it every frame into
  `sys_xcnt` / `sys_ycnt`. The Options calibration stores `sys_xmid` / `sys_ymid`. In a race with
  tilt on (`sys_flags & 8`), Select re-centres, and steering is the offset from the centre / 4
  (`sys_flags & 0x200` reverses it). **Tested** in mGBA with its tilt sensor forced on
  (`TILT=` in `tools/romtest`), in the original ROM: Options > TILT MOTION sets `sys_flags & 8`
  and the A press stores the centre; in a race the x axis steers (a reading below the centre
  turns the same way as RIGHT on the pad), the y axis climbs and dives (level: height 43;
  -80: down to about 4; +80: up to about 69), Select re-centres mid-race, and the D-pad no
  longer steers. No emulator faults. The sensor shares 0x0E00xxxx with save RAM, so a cartridge
  with SRAM reads its save data at 0x200-0x500 as tilt; the updates patch's best-times table
  sits at 0x1000 for that reason (FIXES.md, `best-times`).
- **Sound ids** used in code or tables (49 of 105; `tools/const_args.py sfx`): `player_voice_fx[6][16]` (per character:
  power-up, three happy, hit, two random hits, then zero fill); the character select's
  `sel_char_sounds` (on picking) and `sel_char_sounds2` (on moving), in the old slot order Cranky,
  Diddy, Kong, Krash, K. Rool, Dixie; `menu_mode.c`'s two six-entry tables `D_084d7edc` /
  `D_084d7ee8`; and 21 constants (the HUD's GET_READY, GO, LAP2, FINAL_LAP and FINISH set the id
  and branch to one shared call). Never named: all farm, egg, bunny, ghostie, happy-soul,
  pumpkin, bone, tree and mushroom sounds, and others (56 in all; see
  `wiki/Sound_effects.md`). KROOL_FURIOUS2 and SHOOT2 are played only by the unused logo code.
- **Music:** seven songs share one instrument set (`vgroup0`); their first header byte is the
  track count (8, 6, 7, 7, 5, 6, 6).

- **K. Rool's Gold's story script** (`title_story.s`, `data/data.s`). `STORY_STAGE` indexes
  4-byte entries from `krool_stage0`, and the later parts simply follow it in ROM, each part
  followed by its three fail scenes: `krool_stage1` at 50, `krool_stage2` 77, `krool_stage3` 105,
  `krool_end_stage` 133. An
  entry is a text word (bit 0 clear text, bit 1 keep it, else page = high byte) and a scene word:
  bit 0 set = cut scene (bits 1-5 picture from `krool_frames`, 9-13 overlay, 6-8 transition flags), clear =
  map (bits 1-4 which places are already grown, 5-7 action: 1 extend the path, 2-5 grow place
  0-3, 0 wait for A; bits 8-10 path already drawn, through `krool_path_len` 3/5/7). `0xFFFF`
  starts a game, always with `game_level` 1. Every test's part ends that way; the three fail
  scenes per test (text pages 0x19-0x1e, 0x2b-0x30, 0x3e-0x43, 0x51-0x56) are reached by
  nothing. Guardian pictures by part: red (12), green (11), blue (8), yellow (14) for Nikiki,
  Nakaka, Nukuku, Nokoko.
- **The Stories list** (menu_mode.c:372-387): highlighting a story sets `current_character =
  story_planes[i]` and plays `D_084d7ee8[character]` (six sound numbers), so the cursor plane
  is the story's pilot; `virtual_mode` 9-11 (the three story pages of Clock Race) do the same,
  which is why Clock Race flies King of Kongs' tasks as Krunch in the original whoever was
  picked (tested: Hair Raising Rescue from Clock Race, `players[0]+130` = 2). The picture is the
  question mark for all three stories. `menu_mode_get_level` (menu_mode.c:509): mode 1 starts
  `select_indices[9 + current_select][0] + 1`, always the first task. Task pictures: 3, 31,
  16 / 34, 12 / 38 have one, the other six the question mark.
- **The story's map**: `krool_loc_sprs` = `keep_grow`, `haunted_woods_02`, `beach_grow`,
  `genie_lamp_anim` (12 frames each) at `krool_locations` (134,8) (180,8) (160,42) (200,42);
  `krool_path` is seven 4-byte pieces (frame, flip, x, y) drawn with `line_frames`. The last two
  sprites have an opaque blue background. Seen by poking `STORY_STAGE` (0x020000e8) to 36, 63, 91
  and 119 in the fixed build's story and pressing A.
- **Three plans for the four tests.** Map: keep, haunted tree, palm island, lamp. Text: Crackpot
  Keep (keys, mines, grille; Fire Stone), Whisper Woods (rescue Keepers from Giant Ghosts; Earth),
  "Crystal Coast" (destroy the allies, snow mounds; Ice), Bounty Beach (the Magic Man's lamps,
  huts; Sun). Menu: Lava 01, Desert 00, Snow 02, Beach 03, which are the four stones' elements
  in order. Pieces that exist: `KEEP_MINE` (sprite 93 `mine`, waits 90 ticks, rises 64/256 a tick
  for 80, then idles; empty react; `PAL_MINE2` used by nothing and not in the sprite's colour
  order), the names `KEEP_GRILL` / `KEEP_KEYHOLE`; Lava 01's four start positions, four
  `GUN_UPGRADE_1` over `LAVA_FIREBALL_ARC`s at the corners and a `PRIZE_POINT` on the lake's
  island; the hut's shot check (`act_beachhut`: `ptcl_hit` sets state 1, then source lines 73-93
  produce no code) and `ANI_HUT_SHOT` / `ANI_WIGWAM` / `ANI_IGLOO`; the genie on `KroolBG`.
  `fly_like_the_wind` shows a Kremling's plane racing a goggled bird past an air booster.
  Level 14's ground carries a different arrangement of Dark Tower's arena pieces.

- **The old front-end's own course screens** (unreached; `english_table` in `data/data.s`, big-font
  codes 0-25 A-Z, 0xfe space, 0x25 hyphen). `title_levsel.s`: heading text 19 SELECT LEVEL,
  small-font "Free Fly" over text 20 ICY OUTPOST, "Pylon racing" over 21-24 BOUNTY BEACH,
  FROSTY LAKE, MAGMA MAINLAND, CRISS-CROSS COVE; level table `L_0800511c` = 9, 1, 8, 5, 2; then
  `init_controlsel`. `title_dogfight.s` serves `GAME_MODE` 2 and 3: six 50x50 icons
  (`fight_frames` / `battle_frames`, 3x2 at `icon_rest_poss`), names at text 7+n (DEADLY
  DOGFIGHT, FOCAL FEUD, then 0x23 placeholders) or 13+n (BASE BATTLE, SWAMP SHOWDOWN, HATCH
  MATCH, placeholders); A/START scatters the icons, a second press starts `game_level` 3.
  `go_to_dogfight_mode` (fe_title.s) now calls `init_charsel`, and a dead `bl init_levsel` sits
  after `start_game` in title_charsel.s.
- **Dog Fights arenas' data.** Jungle 01: one `START_POS` (488, 0, 920), inline list. Snow 01:
  slots 0-3 at (744,20,728) (760,15,712) (776,10,696) (792,15,680), heading byte 224; gun
  upgrades at (496,8,840) (824,8,344) (248,8,240), each midway between two `SNOW_TREE_B`; five
  18-point routes, one clockwise lap of the lake. Keep 01: four `START_POS` at the edge
  midpoints, all slot 0 heading 0. Lake 01: four at the corners, all slot 0 heading 0;
  `NEST_POINT`s at (912,104) (872,944) (88,848) (176,128), one by each start, and (512,512).
  Lava 01's four are slots 0-3 facing the centre (headings 0, 128, 192, 64). With every start in
  slot 0 the computer planes get none (`dogfight-opponents` in FIXES.md).
- **Dog Fights in play (original build).** No arena has a pickup (types 27-30), and
  `move_player` (plane.c:506) skips the fire button while `+140` (weapon count) is 0, so
  nothing can be fired. Hits elsewhere: `player_crash` (from `react_player`, types 1 and 2)
  quarters `+104` and pushes the planes apart; `ptcl_hit` in `move_player` (skipped in state
  `+120` == 6) and the melon, mango and both rockets call `player_tumble` (state 6, the
  pilot's voice, a burst of particles). Nothing counts hits. On Jungle 01, Keep 01 and Lake 01
  the computer planes start at (0, 4, 209), follow the stub route and by frame 2400 are all
  at speed 0 on the ground with `+80` bit 0 set, e.g. (138,1,578) (-196,1,-246) (-292,1,28).
- **Jungle 01 and Jungle 03 are one courtyard**: 58% of the two level maps' pixels are
  identical, everywhere Jungle 01 has no decoration, maze lines included. Jungle 03 has blank
  squares at the corners and no overgrowth, ruins or gold blocks.
- **Keep 01's channel** is an arch open at the bottom, not a loop: eight pools (two on the top
  stretch, three down each side), a branch from the top's middle down to a ring pool in the
  central basin, and a dry stem up to the rock at the top edge.
- **Lake 01's HUD map** (`__spr_hud_map_lake_01`, sprite 106, never set): dots at map pixels
  (55,7) (13,9) (51,29) (12,51), which are the four big painted stumps at (913,127) (228,147)
  (833,468) (212,827), not the `NEST_POINT`s (nearest 23, 55, 478 and 126 units away).
- **Battle arenas' data.** Farm 01: starts at x 88-112 (slots 1, 2, 3, 0), z 920, heading 248,
  over the bottom-left nest; `FARM_NESTPOINT` data byte 0 at (952,952), 1 (72,72), 2 (952,64),
  3 (72,952), unread (`init_farm_nestpoint` sets `+0` to 1; act and react are empty); egg
  generators at (525,535) (512,510) (538,511); balloons at the edge midpoints; its route is
  (96,904) (8,664) (72,88) (408,16) (528,504) (376,912). Haunted 02: starts 224 from the well
  at (512,512), slots 0 below, 1 above, 2 right, 3 left; soul points are Haunted 01's (20
  identical, 15 moved 8 units, 3 new, 6 dropped); same island with the well moved and four
  bays. Swamp 01: starts at x 464-560 (slots 2, 0, 1, 3), z 832; `SWAMP_TARGET_BEAST` data
  byte 0-3 at the same x, z 32, unread; eight `SWAMP_HOOP_POINT`s, z 488-904. Desert 01: one
  start (504,0,912), inline list; four sand clearings near (517,131) (124,511) (897,504)
  (517,891). Menu pictures: `hatch_match` three eggs in a nest; `wasteland_wipeout` clay huts
  with smoking horns under a swarm.
- **Stub routes are three points**, not one: each of the 29 stub networks is one route with a
  point count of 3, a triangle across the map, followed by a fourth point repeating the first.
  Farm 01 has one six-point route stored the same way.
- **Clock Race's list** (`menu_mode_get_num_selects`: `select_counts[4] << 3` = 32): eight pages
  of four, the five worlds then the three stories, the page's name in small letters above.
  Turning from page 6 (King of Kongs) to page 7 faults the original build (`story-pilots` in
  FIXES.md), so 24 entries can be reached. The list font draws no digits ("BEACH RACE 2" shows
  as BEACH RACE, and Battle's "GHOST GRASP 2" as GHOST GRASP). Nothing outside the menus reads `GAME_MODE`, so the mode times nothing.
- **List backdrops** (`D_084d7aa8`/`ac0`/`ad8`, menu_background.c, indexed by `GAME_MODE`):
  0 `background_hanger`, 1 `background_study`, 2 `background_dogfight`,
  3 `background_tournament_small`, 4 `background_time`, 5 dogfight again.
- **Attract demo** (`demo_check`, fe_title.s): `LOCAL_MEM+0x2c` is set to 0x708 (1800 frames) by
  `init_title` and by Left/Right on the mode carousel; at 0 it sets `sys_flags |= 0x40`,
  `game_level = level_list[rand & 28]` (1, 8, 5, 30, 1, 8, 5, 20), `CHAR_SELECTED = rand & 7`
  (6 flies as Diddy, 7 as Krunch) and calls `game_init`. In `game_process` (game.c:320) any of
  keys 0x30f (A, B, Select, Start, R, L) clears 0x40 and ends the race. Level 25 is not in the
  list; the only code that names it is game.c:157, which skips the course-name banner of the
  menus' preview for it.
- **Farm Attract's network is six camera paths**, not routes: five identical 14-record paths
  (12-byte records) and a sixth rotated by one record, a clockwise tour of the map at heights
  35-115 (the races' fly-ins stay between 5 and 53). The AI reads them as 8-byte points, so
  the three computer planes wander the left of the map and past its top edge. Four starts,
  all heading 0: (64,544) slot 0, (128,416) 1, (288,192) 2, (288,576) 3.
- **Race layouts.** Laps by route 0: Bounty Beach 2723, Magma Mainland 2456, Frosty Lake 2468,
  Chicken Chase 2879, Whisper Woods 2868; Beach Race 2 is 2914 from pylon to pylon (its route
  is unrelated). All run clockwise except Magma Mainland. The pylon's flip byte (data byte 3)
  is 1 where the pylon stands on the left of the racing line: all nine on Magma Mainland
  (inside an anticlockwise lap), one on each of the four clockwise loops (the outside), and
  pylons 0, 5, 6, 7, 9, 10 on Beach Race 2's figure of eight. Start rows are 10/14/10 apart,
  heights 5/13/13/5, slots 1, 0, 2, 3 on the two beaches, lava and snow and 0, 1, 2, 3 on
  farm and haunted. The highest booster is Magma Mainland's (y 30); Chicken Chase has one at 28.
- **Leftovers on the ground.** Beach Race 2's lagoon (x 490-760, z 510-770) holds the island's
  tile pieces: a ring of the surf edge tiles, three rings of the sand edge tiles, loose sand
  and growth squares and a diagonal boardwalk piece. Placeholders with sky artwork parked on
  them: Swoop Swamp (canopy, treeline, trunks, vines), Haunted Race 2, Keep Race 2, Farm
  Race 2, Snow Race 2 and Peaceful Passage; Jet Set Jungle has a strip of drawn ground and Fly
  Like the Wind a few sand edge tiles. These are the placeholders with 53 or more metatiles.
- **Menu pictures of the races**: `crab_beach` Diddy over a beach with a big red crab;
  `fishbeach` a wooden plane over a jetty with leaping green fish; `magma_mainland` Krunch
  chased by K. Rool through flames; `snowballsnapshot` (Frosty Lake's) Cranky passing a START
  banner among giant snowballs; `chickenrun` Krunch over a giant cockerel; `small_haunted`
  Cranky in a graveyard of white ghosts. Coins: thumbs-up on blue, question mark over a sky,
  gold/silver/bronze cups on red/green/blue, scrolls numbered 4 and 5 on red.
- **Pilots' planes in the menu pictures**: K. Rool's is green with a black-and-yellow striped
  nose, Krunch's yellow, Diddy's blue and red, DK's white and blue. `jungle_dogfight` K. Rool;
  `dawn_duel` Diddy over K. Rool's and Krunch's wrecks; `focal_feud` DK attacked by the other
  three; `fly_like_the_wind` K. Rool racing a bird.

## Resolved: slow on DS Lite (GBARunner3), fine on a GBA

The owner found Bounty Beach slow on a DS Lite running GBARunner3 (from a DSpico), and then found
the game plays fine on a real GBA with an EZ-Flash Omega: the slowness is GBARunner3's, not the
game's, so nothing more is needed for it. Along the way, `light-mixing` and `ptcl-idle` cut the
race frame's load at GBA speed (Bounty Beach 171 to 151 scanlines of 228, 224 to 214 at worst).
For anyone who wants it faster under DS-side emulators: a build with no race music
(`EXTRA_DEFSYM=TEST_SILENT_RACES`) was still slow there, and every race frame has 229
interrupts (an HBlank IRQ on every line, `irq_hblank_background`), an HBlank DMA rewriting 64
bytes of display registers (0x04000008-0x04000047) on every line, writes to BLDALPHA on every
line, and about 210 DMA3 transfers (`tools/romtest/perf.c`, `PERF_IO`): cheap on a GBA, likely
costly to emulate.

## Patch mechanics

- Fixes go next to the code they replace, under `.ifdef FIXES` (updates: `.ifdef UPDATES`),
  tagged `FIX "<id>"`, same size where possible (`.fill`).
- New code goes in the `.fixes` section at the end of the ROM (`asm/fixes.s`,
  `updates/code/*.s`). The ROM end is out of BL range, so it's reached through small
  trampolines (`ldr rX, 1f; bx rX; .word target+1`) placed in the dead space of the 222 skipped
  assert blocks (`fix_assert_*`); a free one is just a `b` and a `.fill`.
- Same-size data changes (tables, pointers) go in `data/*.s` under `.ifdef FIXES`.
- After any change: `make compare` (original byte-identical), `make patch`, and the tests.

## Testing

- `tools/romtest/romtest`: headless mGBA. `PROBLEMS=1` lists emulator faults, `RAM_OUT`
  (+ `RAM_VIDEO`) dumps memory, `AUDIO_OUT` records sound, `POKE` writes memory, `--ppm`
  screenshots. See `tools/romtest/README.md`.
- `tools/reloc_test.py tools/romtest/romtest [--fixed|--updated]`: relocation test.
- The patched builds boot into the logos: scripts written for the debug menu press L+R on the
  Nintendo logo first and shift everything 100 frames (as `reloc_test.py` does). The original
  writes to ROM at boot (AGBPrint's port, newlib's stdio state); the patched builds don't
  (`no-rom-writes`).
- `tools/tests/checks.py` holds the regular checks: every track from the debug menu with faults
  reported; the 20 front-end race starts (5 modes x 4); the 32 Clock Race courses; races run to
  the finish with the computer flying (`POKE` `sys_flags |= 0x40` before GO); the character
  picks; the stories; the dogfight endings. Copy the ROM somewhere first if a rebuild might run
  at the same time.

## Plan for the updates patch

1. **Course audit**: done, `COURSES.md` (`tools/course_audit.py`). 6 finished races, 12 built
   arenas/tasks, 4 drawn but empty, 18 placeholders whose ground is stamped with their menu
   slot (R = Racing world-course, S = story-course).
2. **Course tools**: decode the object lists fully; a level editor (layout, objects, routes).
3. **Computer racers on every course**: proper AI routes for the 29 stub and 3 empty networks.
4. **Finish the unfinished courses**: layouts for the 18 placeholders (our design, from the
   tile bank by reference), objects so every course can be completed. The owner wants the
   placeholder course names (Lava Race 2, Desert Race 2, ...) changed in the updates patch when
   we build them; not before.
5. **Clock Race** (timer, best times; needs save support) and **Battles** rules.
6. **K. Rool's Gold's later chapters**: task rules, and the task result fed back into the story.
7. Original graphics and music as needed; credits with Rare-style humour.

**Race flow** (researched for the cups):
- Menu start (`menu_main` state 7, menu_main.c:248): `game_level`, `sys_flags |= 0x100`,
  `sys_oam_start = 16`, `sys_mode = game_init`. 0x100 = the *preview*: camera fly-in and the
  course name (`plot_big_text(buf, 120, 136)` via `__ptr_plot_big_text`, game.c:157-165;
  big font: A-Z 0-25, digits 41-50, space 254, end 255; no `/`). A/Start: game.c:326 clears
  0x100 and calls `game_init` again = the race. B: back to the menu.
- **The preview's camera path** (`campan_load2`, camera_pan.c:142): `network + (u16 at +12)` is
  taken as a path: s16 count, then count + 3 records of 12 bytes (3, x, y, z, pitch, yaw) copied
  into `pts` (0x0200c4c8, 32 x 28 bytes; `num_pts` follows it at 0x0200c848), `looping` = 1. Real
  paths end with their first three records again. +12 is the sixth route's offset only on the six
  six-route networks (levels 1, 5, 8, 20, 25, 30: counts 13, 12, 11, 11, 14, 12). On a one-route
  network it is the first point's z, on a five-route one (Beach 01, Snow 01) the first route's
  point count, on an empty one 0. Tested on the original from the menus (32 courses can be
  started): 5 real; 11 garbage paths that play and then start normally on A (`num_pts`: Beach
  Barricade 23, Hair Raising Rescue 3, Peaceful Passage 11, Cranky Panky 17, Jet Set Jungle 3,
  Swamp Race 2 4, Lake Race 2 18, Farm Race 2 17, Dawn Duel 8, Swamp Showdown 4, and Hatch Match,
  which reads 183 and overruns `pts` but carried on); 16 hang (all read more than 32). Beach
  Barricade's z is 768: 0x25dd50 + 768 = 0x25e050, offset 576 into Magma Mainland's network
  (0x25de10), inside its racer routes.
- Racing plays only the world's first course (`menu_mode_get_level`, menu_mode.c:503).
- End: state 4/5, +140 = 384 frames, then `act_fader` (object 75) sets `sys_flags` bit 1,
  `game_process` (game.c:342-357) calls `bg_done` and `init_title` (carousel, GAME_MODE 0).
  Clock Race too; its list index is `local_level` (0-31), reset by `menu_main_init`.
- Places: `calculate_race_positions` (laps, pylons, distance) -> monitor +106+p, +136.
  No finishing order is kept; computer laps keep counting after the finish.
- Lap banners: sprites 22/23 (`act_hud_position`), unused 95 "1ST", 96 "FINAL LAP",
  98 "LAP 2". HUD digits: 117 `hud_digits`, 118 `hud_nums` (0-9 and ':'). No race clock;
  `setup_timer` (act_haunted.c:255) draws M:SS with `hud_nums`. `sys_counter` 0x0300339c.
- Unused award coins per course: `levels` (0x0200df50), `state_level_get_award` (stub).

**Rare's music style in this build** (from the seven race tunes' note data; a guide for ours):
- Brisk (107-165 bpm); short intros (0-4 bars, the loop starting at bar 2-4); long loops of
  32-62 bars, built from 8-bar sections that come back varied.
- Modal keys (dorian, mixolydian, minor); vamp harmony: the bass holds the tonic for bars at
  a time, moving by half-step or to IV/V for colour, rather than functional chord cycles.
- Thin harmony (1-3 notes at once) over busy staccato 16th ostinatos/arpeggios (12-18 notes a
  bar); leads sparser (2-7 notes a bar), often long notes.
- Harmonised doubling: a line copied in parallel 3rds/6ths on a second track of the same
  instrument (the beach tune's pianos). Pan (CC 10) is in the data but the driver ignores it.
- Expression: modulation (CC 1, vibrato) and pitch bends on leads: a swell up and back on a
  long note, a fall at a phrase end (bend centre 8192, 0-16383, as low byte then high byte);
  wide velocities (accents, ghost notes on hats); volume swells (CC 7) on pads.
- The driver's controllers: 1, 7, 102/103 (loop), 126/127 (mono/poly); 8 voices with effects.

**Rare's idiom, measured (tools/rare_idiom.py).** The owner heard our first tunes as "too
Windows 95 chiptune-y": long held notes with vibrato and legato strings over busy
sixteenth arpeggios. Rare's parts are the opposite: notes of 1-2 sixteenths in syncopated
3+3+2 rhythms, each with its own velocity; chords as stabs (three-note program 30 hits,
two-note program 18 jabs, on steps 0 2 6 7 9 10 12 in the menu tune); melodies doubled a
third below on a second track of the same instrument (the beach tune's two pianos,
program 1); little sustain (a short program 19 counter-line; the castle tune's quiet
program 41 sixteenths); the kick on every beat at full velocity, a soft snare on the
off-beats. Every tune of ours except the jungle theme was rewritten this way, each in the
palette of the Rare tune nearest its mood: fanfares and the cup-won anthem in the menu
tune's (18, 30, 19), RESULTS in the beach tune's pianos (1, 3), the runner-up in the castle
tune's (7, 41, 27, 40), BEST TIMES in the bayou tune's, played softly (28, 30, 24).

**Laying out a course** (`tools/course_build.py`, learned on Temple Tangle): a pylon's
pass and strike tests are rays of unlimited length from the pylon, checked only by the
racer's bearing. So a strike ray that points across another part of the course gives
strikes there while the pylon is live (from the previous pylon until it's passed). The
builder picks each strike ray clear of every racer's bearing over that stretch, checks each
AI route (and wider drifting lines) passes every pylon once and never strikes it, and keeps
solid scenery off the line and out of the 570-unit start run-up. Pylons 40+ units off the line.

**ai_steer reads one point past a route.** A segment's end is point i + 1 with no wrap, so
the last segment ends at whatever 8 bytes follow the route (in our layout, the next route's
header: a point near the map's top-left corner). Rare's courses survive it; ours with walls
didn't (every racer flew into the corner after the start line). `course_build.py` writes
the route's first point again after it, uncounted. Also: pure pursuit on a 48-unit circle;
very short segments are avoided. Object-list coordinates are unsigned (0-65535).

**Music** (`audio.S`, `src/audio/inf_inc.c`): a song (`Songinf`) is {track count, ticks per
beat (384), tracks, program map, sample list}; the race tunes all use `vgroup0` (programs 1-43
melodic, roughly General MIDI numbering, 127 the drum kit with GM drum keys: 36 kick,
38 snare, 39 clap, 41/43/45 toms, 42/44/46 hats, 51/59 ride, 54 tambourine, 55 splash,
57 crash, 65 timbale, 67/68 agogo, 80/81 triangle). Track bytes: 0 tempo, 1-4 delay, 5 note
on, 6 off, 7 controller (7 volume, 10 pan, 102 loop point, 103 loop back), 8 program,
11 end. The driver mixes 8 channels shared with sound effects. `audio_tune_list_ref`
(RAM) points at the song list, set at start-up; the updates build points it at ours.
The owner asked: no arrangement of existing DK music; every tune ours from scratch.

**Later, from the owner:**
- A finishing fanfare: one for 1st, variations for 2nd and 3rd, another for 4th (done:
  `finish-fanfares`, tunes 11-14).
- A race timer that counts up, and a positions/ranking system (results).
- Racing mode: a world is a cup of its four courses in the Clock Race list's order. After
  each race: the fanfare, the rankings, then the next course; after the fourth, the final
  results over a background of ours. The intro shows "RACE 1 OF 4", "RACE 2 OF 4",
  "RACE 3 OF 4", then "FINAL RACE" centred at the top in the course-name font, only in Racing mode. The lap on screen (done:
  LAP 1, LAP 2, FINAL LAP; the owner chose text over 1/3 marks on the map; top left under the
  timer, since the item box and banana counter use the bottom left). The
  rankings can reuse Rare's small racer icons (the menus' *small* character pictures, or the
  in-race *_head sprites), by reference.
- **Cups (done, `updates/code/cup.s`)**: RESULTS after every race (that race's order, head, time,
  points earned 10/6/3/1); after the fourth race's RESULTS, FINAL RESULTS (ranked by cup
  points, showing total points and total time) over our background
  (`updates/art/cup_results/paint.py`, Rare's menu-background style: bright, rendered; the
  owner wants more detail), then the world list. Points AND times, as in Mario Kart and
  Banjo-Pilot. Cup state at 0x0203ff00.
- **Race timer (next)**: counts up from GO in Racing and Clock Race; shown top left with
  Rare's small yellow `hud_digits` (sprite 117, 8x16, no separator) plus our own ' and "
  marks in the same style: 1'23"45. Each racer's time recorded when its third lap ends;
  unfinished racers at the end get an estimate from their progress. Big `hud_nums` (118,
  16x24 with ':') is the other digit set.
- Clock Race becomes time trials: best time per course (needs saving), opponents kept;
  finishing a course returns to the course list where it was chosen. The owner's design:
  after a Clock Race, a chart of the course's top 5 times with three-letter initials
  entered for a new one, and the Clock Race course list showing "BEST TIME" (done:
  `best-times`; the owner asked for a jungle background with a parked plane of our own,
  diagonal-front, and a chill jungle reggae; big font for the title only).
- Temple Tangle's HUD course map (new art) and an original jungle tune (none in the build;
  the jungle courses borrow the bayou theme). The tune list skips 007; nothing of it survives.
- An original farmer character (a farm animal, our own design) for the unused seventh
  character-select slot that was Redneck Kong's; Rare's Redneck sprite stays in the ROM. It
  needs a full in-race sprite set. Candy Kong's figure is part of Rare's sepia backdrop and
  can't be painted out; our art would sit over that slot instead. The owner's idea for that
  art: the farmer holding up a sign ("Victory" or similar), a nod to the slot's history.
  The sign is only for the character select screen, not in races. He needs a racer head
  icon of ours for the rankings (Candy's head sprite, 45, stays unused, untouched). The farmer is a new
  animal character, not a Kong.
  Decided: he is **RUSTY**, a rooster farmer (rust-red feathers, cream chest, dark sickle
  tail, a straw hat with his comb through it, one-strap denim overalls with a patch, a wheat
  stalk in his beak). Owner: his sprites must match the six Rare racers in detail and
  proportion (same sizes, frame counts, angles, colour depth). Every mode's character
  select is to show the highlighted racer's name.
- Placeholder courses get new names one at a time, only when each is built.
- No blue pylons on any course in the updates patch: every race gets hidden checkpoints and
  invisible walls along its track, as Temple Tangle has. For Rare's finished races the
  racing line can come from their own AI route 0, and their grounds already show the track
  (islands, lava, snow); each course's track width needs fitting to its ground.

Open questions: the Stories crash the owner saw (not reproduced on mGBA; on hold);
whether K. Rool's Gold's first task should be its first course (Classic Dogfight) or the
Crackpot Keep task its text describes.
