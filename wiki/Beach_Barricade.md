# Beach Barricade

*Beach Barricade* is a story task in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 3 |
| **Internal name** | `beach_02` |
| **Debug menu entry** | Beach 02 |
| **Theme** | Beach |
| **Menu slot** | S1-1: course 1 of [King of Kongs](King_of_Kongs.md) |
| **Ground** | drawn map (288 different metatiles) |
| **Start positions** | 1 |
| **HUD course map** | shown |
| **Menu picture** | `beach_barricade` |

## Overview

Beach Barricade has a drawn map with 1 start position and a three-point stub route.

Objects placed on it:

- 1 beach gun
- 11 pieces of scenery
- 1 animated tide
- 1 prize point (`PRIZE_POINT`), 4 crate points (`BEACH_CRATE_POINT`) and 1 nasty bird (`BEACH_NASTYBIRD`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- The first task of [King of Kongs](King_of_Kongs.md), so it is the course the Stories mode starts for that story.
- **What the picture shows.** Its menu picture (`beach_barricade`) is a gun emplacement on a small island with a palm tree, its big barrel firing into the sky.
- **What is there.** A map of sand islands joined by wooden jetties, with the task's objects laid out around its centre:
  - The **beach gun** stands at the exact centre of the map: a round yellow hut with a thatched roof and a cannon barrel (`gunhut`). It is drawn from 16 angles, as if to turn and aim. It is set up and drawn, but its routines for acting and for being touched are empty: it never turns or fires, and planes fly straight through it.
  - The **prize point** is right beside the gun.
  - Four **crate points** are spread around the map, and a **nasty bird** sits at one edge, 10 units off the ground. None of the three has any code, so nothing appears at those spots.
- The HUD has no place indicator here, as on [Dark Tower](Dark_Tower.md) and [Peaceful Passage](Peaceful_Passage.md): the race set-up leaves it out on these three story tasks. Otherwise the course starts and plays as a race with nothing to race for.
- The name, the picture and the objects point to a gun defending the island, with crates and a hostile bird involved somehow. What the player had to do isn't recorded anywhere in the build, and no rules exist.

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## Navigation

| Previous | King of Kongs | Next |
|---|---|---|
| — | [King of Kongs](King_of_Kongs.md) | [Hair Raising Rescue](Hair_Raising_Rescue.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Beach courses · King of Kongs* · [Home](Home.md)
