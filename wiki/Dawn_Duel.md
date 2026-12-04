# Dawn Duel

*Dawn Duel* is a dogfight arena in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 9 |
| **Internal name** | `snow_01` |
| **Debug menu entry** | Snow 01 |
| **Theme** | Snow |
| **Menu slot** | D-2: course 2 of [Dog Fights](Dog_Fights.md) |
| **Ground** | drawn map (611 different metatiles) |
| **Start positions** | 4 |
| **HUD course map** | Frosty Lake's map (see Notes) |
| **Menu picture** | `dawn_duel` |

## Overview

Dawn Duel has a drawn map with 4 start positions and five 18-point routes (the only dogfight arena with routes for computer planes).

Objects placed on it:

- 11 pieces of scenery
- 3 gun upgrades (`GUN_UPGRADE_1`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- The race HUD shows Frosty Lake's course map here: the sprite table's slot for this course points at Frosty Lake's map instead of its own (`__spr_hud_map_snow_01`, which is in the build).

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## Navigation

| Previous | Dog Fights | Next |
|---|---|---|
| [Classic Dogfight (Jungle 01)](Classic_Dogfight_(Jungle_01).md) | [Dog Fights](Dog_Fights.md) | [Classic Variation](Classic_Variation.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Snow courses · Dog Fights* · [Home](Home.md)
