# Hatch Match

*Hatch Match* is a battle arena in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 21 |
| **Internal name** | `farm_01` |
| **Debug menu entry** | Farm 01 |
| **Theme** | Farm |
| **Menu slot** | B-1: course 1 of [Battle](Battle.md) |
| **Ground** | drawn map (849 different metatiles) |
| **Start positions** | 4 |
| **HUD course map** | shown |
| **Menu picture** | `hatch_match` |

## Overview

Hatch Match has a drawn map with 4 start positions and a six-point route.

Objects placed on it:

- 6 chickens
- 3 egg generators
- 4 nests
- 4 item balloons
- 10 pieces of scenery

## Notes

- The first Battle arena, built around eggs: its egg generators, nests and eggs have working code, as do an egg monitor and an egg counter for the HUD.
- It has a HUD of its own: four pilots' heads along the top, each with a number, and a larger counter in the middle. Three eggs wait in the middle of the arena and a nest sits in each corner. In tests, a plane flying into an egg picked it up (the egg changed state), but taking it to each of the four nests did nothing, and none of the HUD's numbers ever changed. Unlike [Hair Raising Rescue](Hair_Raising_Rescue.md)'s soul hunt, the egg game doesn't yet play.

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## Navigation

| Previous | Battle | Next |
|---|---|---|
| — | [Battle](Battle.md) | [Ghost Grasp 2](Ghost_Grasp_2.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Farm courses · Battle* · [Home](Home.md)
