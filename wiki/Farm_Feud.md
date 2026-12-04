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

Farm Feud has a drawn map with 6 start positions and no AI routes at all.

Objects placed on it:

- 8 pieces of scenery
- 1 prize point (`PRIZE_POINT`) and 1 gun upgrade (`GUN_UPGRADE_1`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- It has six start positions, but a race has only four racers: the start-position code checks for that, and starting the course traps the original build on a black screen.
- The sprite table has a HUD map for it, but it is a placeholder (Chicken Chase's map with "1/3" stamped on it) and the HUD code has no case for this course.

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## Navigation

| Previous | Back to the Light | Next |
|---|---|---|
| [Grub Grab](Grub_Grab.md) | [Back to the Light](Back_to_the_Light.md) | [Swamp Swoop](Swamp_Swoop.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Farm courses · Back to the Light* · [Home](Home.md)
