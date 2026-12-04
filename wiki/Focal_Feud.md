# Focal Feud

*Focal Feud* is a dogfight arena in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 17 |
| **Internal name** | `lake_01` |
| **Debug menu entry** | Lake 01 |
| **Theme** | Lake |
| **Menu slot** | D-4: course 4 of [Dog Fights](Dog_Fights.md) |
| **Ground** | drawn map (730 different metatiles) |
| **Start positions** | 4 |
| **HUD course map** | finished, but never shown |
| **Menu picture** | `focal_feud` |

## Overview

Focal Feud has a drawn map with 4 start positions and a three-point stub route.

Objects placed on it:

- 4 pieces of scenery
- 1 animated tide
- 5 nest points (`NEST_POINT`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- A finished HUD course map for it is in the sprite table, but the HUD code has no case for this course.

- Started from the menus, the original build hangs here. A menu start first shows an [overview](Title_screen_and_menus.md#course-overview) of the course from a touring camera, and this course has no tour: the game reads other data as one, more than its list of camera stops can hold, and overwrites its own memory.

## The arena

The ground is a green island in a blue sea, nearly cut in two by a river that winds in from the right-hand side, with a wooden bridge across the river's mouth. Four big tree stumps and a scattering of small ones, bushes and stones are painted on the grass.

| Object | Where |
|---|---|
| 4 start positions | over the sea at the four corners of the map |
| 5 nest points (`NEST_POINT`) | one close to each of the four start positions, and one at the exact centre of the map |
| 4 trees (`LAKE_TREE`), 1 tide | around the shore |

So each plane was to start in its own corner with a nest close by, and a fifth nest stood in the middle. The nest point is a type with no code, and it is placed nowhere else, so what the nests were for isn't recorded. [Hatch Match](Hatch_Match.md), a [Battle](Battle.md) arena on the farm, has the same plan with a different object type: a nest in each corner, and a nest in the middle where its eggs appear.

The start positions are unfinished, as on [Classic Variation](Classic_Variation.md): all four carry the player's number, so the three computer planes get none and begin at the map's edge.

## The map

The HUD course map that the build never shows draws the island in white, with its four lighter stretches of grass in pale grey and the river as a dark line. It marks four spots with a dark dot.

The dots are the four big tree stumps painted on the ground, one on each of the lighter stretches: top left, top right, bottom left, and on the right-hand peninsula below the bridge. No object stands on any of them. The nest points are out by the corners instead. One is 23 units from the top right stump and one 55 from the top left, but the bottom left stump's nearest is 126 units away, and the peninsula's stump has none anywhere near it.

So the map and the object list disagree about where the arena's four points are. The map may record an earlier plan, with a nest on each stump, before the nest points were set beside the starting corners; the build doesn't say.

## The picture

The menu picture (`focal_feud`) shows Donkey Kong in the foreground, looking up in alarm with shots bursting all around him, while three planes come at him out of the sky: Diddy's, K. Rool's and Krunch's. It is three against one.

## The name

The name goes back to the older Dog Fights screen, which nothing reaches ([Dog Fights](Dog_Fights.md)): it is one of only two dogfights named there, and its icon there is a plane's black silhouette in the middle of a red and white target. With the picture, that suggests a fight in which everyone goes for one plane, though the nest in the middle of the map is a focal point of another kind.

## Navigation

| Previous | Dog Fights | Next |
|---|---|---|
| [Classic Variation](Classic_Variation.md) | [Dog Fights](Dog_Fights.md) | — |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Lake courses · Dog Fights* · [Home](Home.md)
