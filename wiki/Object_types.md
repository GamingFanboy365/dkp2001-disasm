# Object types

Everything on a course, and most of what is on screen in a race, is an **object** with a numbered type. The build's debug symbols keep the developers' own name for every one of its 99 types (`OBJ_...`), including the types nothing was ever written for, so they show what was planned as well as what was built. This page lists them all. For what the working ones do, see [Course objects](Course_objects.md).

- **Code** is the name of the type's class (its set of routines), or *none* where the type table gives it no class. A type with no class is never created, even where a course places it.
- **Placed** counts the type in the 41 courses' object lists. *by the game* marks types the game creates itself.

| No. | Developers' name | Code | Placed | Notes |
|---|---|---|---|---|
| 1 | `PLAYER` | `PLAYER` | by the game | the player's plane |
| 2 | `COMP_PLAYER` | `COMP_PLAYER` | by the game | a computer-flown plane |
| 3 | `CAMERA` | `CAMERA` | by the game | the camera |
| 4 | `START_POS` | `START_POS` | 73 on 21 courses | a racer's start position |
| 5 | `START_HOOP` | `START_HOOP` | 6 on 6 courses | the start/finish hoop |
| 6 | `PRIZE_POINT` | *none* | 5 on 5 courses | one on each of five story tasks |
| 7 | `MELON` | `MELON` | by the game | the melon a racer drops (item 3) |
| 8 | `MANGO` | `MANGO` | by the game | the mango a racer launches (item 4) |
| 9 | `CANNON` | `CANNON` | by the game | the gun firing items 1 and 2 |
| 10 | `ROCKET` | `ROCKET` | by the game | the rocket (item 5) |
| 11 | `CHAIN_ROCKET` | `CHAIN_ROCKET` | by the game | the chain rocket (item 6) |
| 12 | `GRIP_GRAB` | `GRIP_GRAB` | by the game | the Grip Grab (items 9 and 10) |
| 13 | `CLASP_GRASP` | `CLASP_GRASP` | nowhere | the Clasp Grasp: stub code, never created |
| 14 | `GUN_UPGRADE_1` | *none* | 8 on 3 courses | on three arenas |
| 15 | `BEACH_PALMTREE` | `TREE` | 30 on 3 courses | scenery |
| 16 | `BEACH_CRATE_POINT` | *none* | 4 on [Beach Barricade](Beach_Barricade.md) |  |
| 17 | `BEACH_NASTYBIRD` | *none* | 1 on [Beach Barricade](Beach_Barricade.md) | placed 10 units off the ground |
| 18 | `KEEP_MINE` | `MINE` | nowhere | a spiked mine that rises out of the ground; ignores planes |
| 19 | `KEEP_GRILL` | *none* | nowhere | a name only |
| 20 | `KEEP_KEYHOLE` | *none* | nowhere | a name only |
| 21 | `KEEP_FLAME` | *none* | 4 on [Dark Tower](Dark_Tower.md) |  |
| 22 | `KEEP_K_POWERPOINT` | *none* | 4 on [Dark Tower](Dark_Tower.md) |  |
| 23 | `KEEP_K_SWITCH` | *none* | 4 on [Dark Tower](Dark_Tower.md) |  |
| 24 | `KEEP_K_MISSILE` | *none* | 8 on [Dark Tower](Dark_Tower.md) |  |
| 25 | `KEEP_K_MECHAHEAD` | *none* | 1 on [Dark Tower](Dark_Tower.md) | by its name, a mechanical head of K. Rool |
| 26 | `KEEP_PILLAR` | *none* | 4 on [Dark Tower](Dark_Tower.md) |  |
| 27 | `POWER_GENERAL` | `POWERUP` | 82 on 11 courses | the blue "?" balloon: a random item |
| 28 | `POWER_POINT` | `POWERUP` | nowhere | a pickup with no graphic that gives nothing |
| 29 | `POWER_CHARACTER` | `POWERUP` | 6 on 6 courses | the red DK ball: the pilot's special item |
| 30 | `POWER_CHANCE` | `POWERUP` | 11 on 7 courses | the green face: the pilot's special item |
| 31 | `BONUS_STAR` | `AIR_TURBO` | nowhere | a gold star that gives a speed boost |
| 32 | `BONUS_BANANA` | `BANANA` | 80 on 6 courses | a banana |
| 33 | `LAKE_TREE` | `STATIC` | 5 on [Peaceful Passage](Peaceful_Passage.md), 4 on [Focal Feud](Focal_Feud.md) | scenery (fir trees) |
| 34 | `LAKE_GUN` | *none* | 1 on [Peaceful Passage](Peaceful_Passage.md) | on the spot the HUD map marks with a cross |
| 35 | `GUN_POINT` | `START_POS` | nowhere | borrows the start position's code; placed nowhere |
| 36 | `NEST_POINT` | *none* | 5 on [Focal Feud](Focal_Feud.md) | one beside each start corner and one in the centre |
| 37 | `HUD_MAP` | `HUD_MAP` | by the game | HUD: course map |
| 38 | `HUD_WEAPON` | `HUD_WEAPON` | by the game | HUD: item icons |
| 39 | `HUD_COUNTER` | `HUD_COUNTER` | by the game | HUD: counter |
| 40 | `HUD_DIRECTION` | `HUD_DIRECTION` | by the game | HUD: turn arrow |
| 41 | `HUD_POSITION` | `HUD_POSITION` | by the game | HUD: place |
| 42 | `HUD_STATUS` | `HUD_STATUS` | by the game | HUD: banners |
| 43 | `HUD_BANANA` | `HUD_BANANA` | by the game | HUD: banana count |
| 44 | `BOUNCING_BOMB` | `BOUNCING_BOMB` | nowhere | a bomb that bounces to a stop; ignores planes |
| 45 | `BEACH_GUN` | `BEACH_GUN` | 1 on [Beach Barricade](Beach_Barricade.md) | drawn (a gun hut), but does nothing |
| 46 | `BEACH_HUT` | *none* | 2 on [Beach Race 2](Beach_Race_2.md), 1 on [Bounty Beach](Bounty_Beach.md) | placed on both beach races, but the type has no class: see below |
| 47 | `SNOW_IGLOO` | `BEACH_HUT` | nowhere | has the hut's code, but is placed nowhere: see below |
| 48 | `LAKE_WIGWAM` | *none* | 1 on [Peaceful Passage](Peaceful_Passage.md) | placed on Peaceful Passage, but the type has no class: see below |
| 49 | `SNOW_TREE_A` | `TREE` | nowhere | scenery |
| 50 | `SNOW_TREE_B` | `TREE` | 11 on [Dawn Duel](Dawn_Duel.md), 10 on [Frosty Lake](Frosty_Lake.md) | scenery |
| 51 | `BONUSITEM` | `BONUSITEM` | nowhere | a star that rises and vanishes; gives nothing |
| 52 | `BEACH_PYLON` | `PYLON` | 11 on [Beach Race 2](Beach_Race_2.md), 6 on [Bounty Beach](Bounty_Beach.md) | pylon |
| 53 | `SNOW_PYLON` | `PYLON` | 6 on [Frosty Lake](Frosty_Lake.md) | pylon |
| 54 | `LAVA_PYLON` | `PYLON` | 9 on [Magma Mainland](Magma_Mainland.md) | pylon |
| 55 | `FARM_PYLON` | `PYLON` | 7 on [Chicken Chase](Chicken_Chase.md) | pylon |
| 56 | `HAUNTED_PYLON` | `PYLON` | 6 on [Whisper Woods](Whisper_Woods.md) | pylon |
| 57 | `AIR_BOOSTER` | `AIR_BOOSTER` | 11 on 7 courses | the booster: boosts a plane heading its way |
| 58 | `BEACH_ROCK` | *none* | nowhere | a name only |
| 59 | `CHALLENGE_COIN` | *none* | 6 on [Bounty Beach](Bounty_Beach.md) |  |
| 60 | `RACE_MONITOR` | `RACE_MONITOR` | by the game | runs a race: laps, strikes, places |
| 61 | `BEACH_TIDE` | `TIDE_ANIM` | 3 on 3 courses | animates the sea |
| 62 | `LAKE_TIDE` | `TIDE_ANIM` | 1 on [Peaceful Passage](Peaceful_Passage.md), 1 on [Focal Feud](Focal_Feud.md) | animates the lake |
| 63 | `GROUND_BOOST_PAD` | `GROUND_BOOST_PAD` | 9 on 4 courses | a boost pad that works only at low height |
| 64 | `LAVA_FLAME` | `LAVA_FLAME` | 7 on [Magma Mainland](Magma_Mainland.md) | Magma Mainland's flames |
| 65 | `LAVA_FIREBALL_ARC` | *none* | 4 on [Classic Dogfight](Classic_Dogfight.md) |  |
| 66 | `FARM_TREE` | `TREE` | 32 on 3 courses | scenery |
| 67 | `FARM_CHICKEN` | `FARM_CHICKEN` | 6 on [Hatch Match](Hatch_Match.md), 5 on [Chicken Chase](Chicken_Chase.md) | Chicken Chase and Hatch Match |
| 68 | `FARM_BUNNY` | `FARM_BUNNY` | 3 on [Chicken Chase](Chicken_Chase.md) | Chicken Chase |
| 69 | `FARM_VEGETABLE` | `FARM_JUMPING_VEGETABLE` | 7 on [Chicken Chase](Chicken_Chase.md) | Chicken Chase |
| 70 | `FARM_NESTPOINT` | `FARM_NESTPOINT` | 4 on [Hatch Match](Hatch_Match.md) | a nest in each corner of Hatch Match, numbered 0 to 3; does nothing |
| 71 | `FARM_EGG_GENERATOR` | `FARM_EGG_GENERATOR` | 3 on [Hatch Match](Hatch_Match.md) | makes eggs on Hatch Match |
| 72 | `FARM_EGG` | `FARM_EGG` | by the game | an egg |
| 73 | `FARM_EGG_MONITOR` | `FARM_EGG_MONITOR` | by the game | runs Hatch Match's egg game |
| 74 | `FARM_EGG_HUD` | `FARM_EGG_HUD` | by the game | Hatch Match's HUD |
| 75 | `FADER` | `FADER` | by the game | the fade-out at the end of a race |
| 76 | `DIRECTIONAL_ARROW` | `DIRECTIONAL_ARROW` | 36 on 5 courses | invisible; shows a turn arrow on the HUD |
| 77 | `PAUSE` | `PAUSE` | by the game | the pause menu |
| 78 | `HAPPY_SOUL_MONITOR` | `HAPPY_SOUL_MONITOR` | by the game | runs Hair Raising Rescue's soul game |
| 79 | `HAPPY_SOUL_HUD` | `HAPPY_SOUL_HUD` | by the game | Hair Raising Rescue's HUD |
| 80 | `HAUNTED_SOUL_GENERATOR` | `HAPPY_SOUL_GENERATOR` | 41 on [Hair Raising Rescue](Hair_Raising_Rescue.md), 38 on [Ghost Grasp 2](Ghost_Grasp_2.md) | a point where happy souls appear |
| 81 | `HAPPY_SOUL` | `HAPPY_SOUL` | by the game | a happy soul |
| 82 | `HAUNTED_GHOST_SOULEATER` | `SOUL_EATER` | 1 on [Hair Raising Rescue](Hair_Raising_Rescue.md) | the [soul eater](Soul_eater.md) |
| 83 | `HAUNTED_WELL_CENTRE` | `MAGIC_WELL` | 1 on [Hair Raising Rescue](Hair_Raising_Rescue.md), 1 on [Ghost Grasp 2](Ghost_Grasp_2.md) | the magic well |
| 84 | `HAUNTED_GHOST` | `HAUNTED_GHOST` | nowhere | a ghost; shares the race ghost's code |
| 85 | `HAUNTED_RACE_GHOST` | `HAUNTED_GHOST` | 5 on [Whisper Woods](Whisper_Woods.md) | Whisper Woods' ghosts |
| 86 | `HAUNTED_MUSHROOM` | `HAUNTED_GHOST` | nowhere | shares the ghosts' code, which gives it a mushroom sprite; placed nowhere |
| 87 | `HAUNTED_JUMPING_TREE` | `TREE` | 2 on [Whisper Woods](Whisper_Woods.md) | scenery; two on Whisper Woods |
| 88 | `HAUNTED_TREE` | `TREE` | 40 on 3 courses | scenery |
| 89 | `JUNGLE_TREE` | `TREE` | 13 on [Grub Grab](Grub_Grab.md) | scenery |
| 90 | `JUNGLE_STONEPILLAR` | `TREE` | 4 on [Grub Grab](Grub_Grab.md) | scenery |
| 91 | `JUNGLE_GRUBHOLE` | `JUNGLE_GRUBHOLE` | 14 on [Grub Grab](Grub_Grab.md) | drawn (a worm popping up), but does nothing |
| 92 | `JUNGLE_CROW_POINT` | `JUNGLE_CROWPOINT` | 13 on [Grub Grab](Grub_Grab.md) | drawn with a borrowed ghost graphic; does nothing |
| 93 | `JUNGLE_ROYAL_BIRD` | `JUNGLE_ROYALBIRD` | 1 on [Grub Grab](Grub_Grab.md) | drawn with the soul eater's graphic; does nothing |
| 94 | `SWAMP_TREE` | `TREE` | 16 on [Swamp Swoop](Swamp_Swoop.md), 16 on [Swamp Showdown](Swamp_Showdown.md) | scenery |
| 95 | `SWAMP_FROG_POINT` | `SWAMP_FROGPOINT` | 25 on [Swamp Swoop](Swamp_Swoop.md) | drawn (a frog on a lily pad), but does nothing |
| 96 | `SWAMP_GUN` | `SWAMP_GUN` | 1 on [Swamp Swoop](Swamp_Swoop.md) | drawn (a "goo gun" monster), but does nothing |
| 97 | `SWAMP_HOOP_POINT` | *none* | 8 on [Swamp Showdown](Swamp_Showdown.md) | around the start row |
| 98 | `SWAMP_TARGET_BEAST` | `SWAMP_TARGETBEAST` | 4 on [Swamp Showdown](Swamp_Showdown.md) | drawn, but does nothing; a row numbered 0 to 3, one straight ahead of each start position |
| 99 | `SWAMP_LILLIEPAD` | `SWAMP_LILLIEPAD` | 1 on [Swamp Swoop](Swamp_Swoop.md) | no graphic; does nothing |

## What the names show

- **Dark Tower's boss.** Types 21 to 26 are all placed on [Dark Tower](Dark_Tower.md) and nowhere else: four flames, four "K power points", four "K switches", eight "K missiles", four pillars and one `KEEP_K_MECHAHEAD`. Going by the names, the last task of [Back to the Light](Back_to_the_Light.md) was to be a fight against a mechanical head of K. Rool, with missiles, switches and power points. The course's menu picture, `krools_darktower`, shows exactly that: a giant mechanical K. Rool head between pillars, firing missiles. None of the six has any code or graphics.
- **Crackpot Keep's keys.** The other Keep types are a mine (with code and a graphic, placed nowhere), a grill and a keyhole (names only). They match the first test of [K. Rool's Gold](K._Rool's_Gold.md), which the story's text sets in [Crackpot Keep](Crackpot_Keep.md): four keys to collect among mines, for a stone locked under a grille.
- **Prize points.** One `PRIZE_POINT` is placed on each of five story tasks (Beach Barricade, Farm Feud, Hair Raising Rescue, Grub Grab and Classic Dogfight) and on nothing else.
- **Gun upgrades.** `GUN_UPGRADE_1` is placed on three courses, all named for fighting: Classic Dogfight, Dawn Duel and Farm Feud. On [Dawn Duel](Dawn_Duel.md) each hangs in the gap between two trees, and on [Classic Dogfight](Classic_Dogfight.md) each is over a fireball arc.
- **One each.** The [Battle](Battle.md) arenas number their objects for four pilots. Hatch Match's four nests and Swamp Showdown's four target beasts each carry a number from 0 to 3 in their records, as start positions do, but no code reads it.
- **Challenge coins.** Bounty Beach, the first race, has six `CHALLENGE_COIN`s around it, the only ones in the build. (*Diddy Kong Racing* had a Silver Coin Challenge, in which a racer had to collect eight coins around a course and win.)
- **Beach Barricade** was to have crates and a "nasty bird"; **Classic Dogfight** arcs of fireballs; **Swamp Showdown** hoops; **Peaceful Passage** a gun, on an island its HUD map still shows.
- **Whisper Woods' leftovers.** `HAUNTED_MUSHROOM` and `HAUNTED_JUMPING_TREE` match sound effects nothing plays (a mushroom being hit, a tree wobbling and laughing). The mushroom has a sprite but is placed nowhere; the jumping tree is in the build only as ordinary scenery.
- **Three kinds of pickup.** The developers called the common balloon `POWER_GENERAL`, the red DK ball `POWER_CHARACTER` and the green face `POWER_CHANCE` ([Items](Items.md)).

## The huts

Types 46, 47 and 48 are `BEACH_HUT`, `SNOW_IGLOO` and `LAKE_WIGWAM`. The hut's code draws the right one for the course it is on: a hut on the two beach races, a wigwam on the first two lake courses, an igloo on the first two snow courses. The courses' object lists agree with it: a beach hut is placed on [Bounty Beach](Bounty_Beach.md), two on [Beach Race 2](Beach_Race_2.md), and a wigwam on [Peaceful Passage](Peaceful_Passage.md).

But the type table gives the hut's class only to type 47, the igloo, which no course places. Types 46 and 48 have no class, so the four huts that are placed are never created, and none of the three is ever seen.

The hut's code checks whether it has been shot and, if so, marks it as shot; about twenty lines of the source after that produce no code (they were commented out or switched off), so nothing more happens. The animation table has an animation for each of the three (`hut_shot`, `wigwam`, `igloo`), in which the building squashes and stretches; each of the three is drawn with a pair of eyes. [K. Rool's Gold](K._Rool's_Gold.md)'s story text has tips about shooting huts for extras and about snow mounds hiding power-ups.

## See also

- [Course objects](Course_objects.md)
- [Unused content](Unused_content.md)

---
*Categories: Gameplay · Course objects* · [Home](Home.md)
