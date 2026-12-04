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

Focal Feud has a drawn map with 4 start positions and a one-point stub route.

Objects placed on it:

- 4 pieces of scenery
- 1 animated tide
- 5 nest points (`NEST_POINT`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- A finished HUD course map for it is in the sprite table, but the HUD code has no case for this course.

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## Navigation

| Previous | Dog Fights | Next |
|---|---|---|
| [Classic Variation](Classic_Variation.md) | [Dog Fights](Dog_Fights.md) | — |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Lake courses · Dog Fights* · [Home](Home.md)
