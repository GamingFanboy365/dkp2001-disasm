# Farm Feud

*Farm Feud* is a story task in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 23 |
| **Internal name** | `farm_03` |
| **Debug menu entry** | Farm 03 |
| **Theme** | Farm |
| **Menu slot** | S2-2: course 2 of [Back to the Light](Back_to_the_Light.md) |
| **Ground** | drawn map (749 different metatiles) |
| **Start positions** | 6 |
| **HUD course map** | placeholder, never shown |
| **Menu picture** | question-mark placeholder |

## Overview

Farm Feud has a drawn map, six start positions and no routes at all for computer racers.

Objects placed on it:

- 6 start positions
- 8 farm trees
- 1 prize point (`PRIZE_POINT`) and 1 gun upgrade (`GUN_UPGRADE_1`): placed, but the build never creates them ([Object types](Object_types.md))

## The planned task

The second task of [Back to the Light](Back_to_the_Light.md), whose pilot is [Dixie Kong](Dixie_Kong.md). It has no menu picture and no code of its own, but its layout says a good deal.

**The map** is a patchwork of farmland: large crop fields in yellow, red, orange and magenta, a ploughed plot inside a stone wall, a vegetable garden, and dirt tracks meeting at a small pond in the middle.

**The start positions** are for one plane against five:

| Racer slot | Where | Height |
|---|---|---|
| 0 (the player) | alone, at the far end of the vegetable garden | on the ground |
| 1, 2, 3, 4 and 5 | together in a tight formation over the yellow field, in the opposite corner, all pointing at the middle of the map | 20 units up |

**The centre** of the map, over the pond, has the task's prize point, with a gun upgrade directly above it. Gun upgrades are placed on only two other courses, [Classic Dogfight](Classic_Dogfight.md) and [Dawn Duel](Dawn_Duel.md).

A lone plane, five opponents starting together in the air, a gun upgrade to fight over, and no race routes: with the name, it reads as a dogfight of one against five. The game only ever has four planes, though, so the layout was made for something the race code can't do.

## Notes

- **It hangs the build.** The start-position code checks that a slot is one of the four racers', and the fifth start position fails that check, so starting the course traps the original build on a black screen.
- The sprite table has a HUD map under this course's name, but it is [Chicken Chase](Chicken_Chase.md)'s map with "1/3" stamped in the middle, and the HUD code has no case for this course. It looks like a mock-up of a lap counter shown inside the course map, which screenshots from Space World 2001 are said to have had ([Development history](Development_history.md)).
- The menus of the original build can't start this course: the Stories and Clock Race lists both hang at Back to the Light, before reaching it ([Stories](Stories.md)). It has no camera tour for the menus' [overview](Title_screen_and_menus.md#course-overview).

## Navigation

| Previous | Back to the Light | Next |
|---|---|---|
| [Grub Grab](Grub_Grab.md) | [Back to the Light](Back_to_the_Light.md) | [Swamp Swoop](Swamp_Swoop.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Farm courses · Back to the Light* · [Home](Home.md)
