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

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## The arena

The ground is a green island in a blue sea, nearly cut in two by a river that winds in from the right-hand side, with a wooden bridge across the river's mouth. Four big tree stumps and a scattering of small ones, bushes and stones are painted on the grass.

| Object | Where |
|---|---|
| 4 start positions | over the sea at the four corners of the map |
| 5 nest points (`NEST_POINT`) | one close to each of the four start positions, and one at the exact centre of the map |
| 4 trees (`LAKE_TREE`), 1 tide | around the shore |

So each plane was to start in its own corner with a nest close by, and a fifth nest stood in the middle. The nest point is a type with no code, and it is placed nowhere else, so what the nests were for isn't recorded. [Hatch Match](Hatch_Match.md), a [Battle](Battle.md) arena on the farm, has the same plan with a different object type: a nest in each corner, and a nest in the middle where its eggs appear.

The start positions are unfinished, as on [Classic Variation](Classic_Variation.md): all four carry the player's number, so the three computer planes get none and begin at the map's edge.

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
