# Ghost Grasp 2

*Ghost Grasp 2* is a battle arena in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 32 |
| **Internal name** | `haunted_02` |
| **Debug menu entry** | Haunted 02 |
| **Theme** | Haunted |
| **Menu slot** | B-2: course 2 of [Battle](Battle.md) |
| **Ground** | drawn map (504 different metatiles) |
| **Start positions** | 4 |
| **HUD course map** | finished, but never shown |
| **Menu picture** | question-mark placeholder |

## Overview

Ghost Grasp 2 has a drawn map with 4 start positions and a three-point stub route.

Objects placed on it:

- 38 happy soul generators
- 1 magic well
- 4 item balloons
- 12 pieces of scenery

## Notes

- A Battle arena laid out for [Hair Raising Rescue](Hair_Raising_Rescue.md)'s soul hunt: it has the soul points and a magic well, but no [soul eater](Soul_eater.md). The soul game isn't set up here: the arena starts with the ordinary race HUD, with no scores and no clock.
- The Battle list shows its name as GHOST GRASP: the list's font has no digits ([Title screen and menus](Title_screen_and_menus.md)).
- A HUD course map for it, the island's outline with the star-shaped well in its centre, is in the sprite table, but the HUD code has no case for it.

## The arena

The ground is the island of [Hair Raising Rescue](Hair_Raising_Rescue.md) made over for four planes: the same dark, rocky island in a teal sea, with the magic well moved from the bottom edge to the exact centre and a bay cut into the shore near each of the four corners.

| Object | Where |
|---|---|
| 1 magic well (`HAUNTED_WELL_CENTRE`) | the centre of the map, on the well painted there |
| 4 start positions | a diamond around the well: one above it, one below and one to each side, all the same distance out and all facing up the map |
| 4 item balloons | over the four bays |
| 12 trees (`HAUNTED_TREE`) | four close around the well, eight around the shore |
| 38 happy soul generators (`HAUNTED_SOUL_GENERATOR`) | all over the island |

The start positions are numbered for four planes: the player below the well, then above it, to the right and to the left. Each is set at a different height.

The soul points are Hair Raising Rescue's, lightly edited. Twenty of the 38 are at exactly the same spots as on that course, 15 more are one step of the map's grid (8 units) away from one, and three are new; six of that course's 41 have no counterpart here. What is missing is the [soul eater](Soul_eater.md): here the four pilots were presumably to compete with each other for the souls, each starting as far from the well as the others.

None of it runs. The game chooses a course's rules by its level number, and only Hair Raising Rescue's gets the soul game. Ghost Grasp 2 gets the ordinary race, so no souls ever appear and the well has nothing to take in. Its route for computer planes is the three-point stub that the unfinished courses share.

- Started from the menus, the original build hangs here. A menu start first shows an [overview](Title_screen_and_menus.md#course-overview) of the course from a touring camera, and this course has no tour: the game reads other data as one, more than its list of camera stops can hold, and overwrites its own memory.

## Navigation

| Previous | Battle | Next |
|---|---|---|
| [Hatch Match](Hatch_Match.md) | [Battle](Battle.md) | [Swamp Showdown](Swamp_Showdown.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Haunted courses · Battle* · [Home](Home.md)
