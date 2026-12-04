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

- The race HUD shows Frosty Lake's course map here: the sprite table's slot for this course points at Frosty Lake's map instead of its own (`__spr_hud_map_snow_01`, which is in the build). Its own map is the lake's three-armed outline in white, with the ice shelves in grey.
- No plane can fire here, or on any Dog Fights arena: there are no item pickups, and the gun upgrades don't appear ([Dog Fights](Dog_Fights.md)).

- Started from the menus, the original build shows a nonsense [overview](Title_screen_and_menus.md#course-overview) here. The course has no camera tour, so the game reads other data as one, 8 camera stops' worth, and the camera moves between meaningless positions until A or Start begins play, which then starts normally.

## The arena

A wide, dark lake with three rounded arms fills the middle of the map, with pale shelves of ice along two of its shores and snow all around. This is the only arena that is properly set up for four planes:

| Object | Where |
|---|---|
| 4 start positions | a diagonal row over the lake's lower right arm, numbered for the player and three computer planes, all facing the same way (up and to the left on the map), at heights of 10 to 20 units |
| 3 gun upgrades (`GUN_UPGRADE_1`) | one on each of the three necks of land between the lake's arms, 8 units up, each exactly between two trees |
| 11 trees (`SNOW_TREE_B`) | six flanking the gun upgrades in pairs, five around the edges |

Each gun upgrade was to hang in a gap between two trees, to be threaded for the prize. The type has no code, so only the trees appear.

The five routes for computer planes are all the same clockwise lap of the lake, differing a little in line and height. So the computer planes simply circle the lake like racers.

## Icy Outpost

The older front-end has a level-select screen that nothing reaches any more ([Title screen and menus](Title_screen_and_menus.md)). Under the heading "Free Fly" it lists one course, **Icy Outpost**, and that entry starts this level. So before it was a dogfight arena called Dawn Duel, this was a course for flying around freely, and the row of start positions and the lap for computer planes may date from then.

## The picture

The menu picture (`dawn_duel`) shows the duel won. Under a purple dawn sky and snowy fir trees, Diddy Kong flies past in his red and blue plane, punching the air, while K. Rool sits dazed in the wreck of his green plane in the snow, smoke rising, with Krunch's yellow plane nose-down beside him.

## Navigation

| Previous | Dog Fights | Next |
|---|---|---|
| [Classic Dogfight (Jungle 01)](Classic_Dogfight_(Jungle_01).md) | [Dog Fights](Dog_Fights.md) | [Classic Variation](Classic_Variation.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Snow courses · Dog Fights* · [Home](Home.md)
