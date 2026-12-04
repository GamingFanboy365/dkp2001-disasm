# Hair Raising Rescue

*Hair Raising Rescue* is a story task in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 31 |
| **Internal name** | `haunted_01` |
| **Debug menu entry** | Haunted 01 |
| **Theme** | Haunted |
| **Menu slot** | S1-2: course 2 of [King of Kongs](King_of_Kongs.md) |
| **Ground** | drawn map (522 different metatiles) |
| **Start positions** | 4 |
| **HUD course map** | shown |
| **Menu picture** | `hair_raising_rescue` |

## Overview

Hair Raising Rescue has a drawn map with 4 start positions and no AI routes at all.

Objects placed on it:

- 41 happy soul generators
- 1 magic well
- 1 [soul eater](Soul_eater.md)
- 2 item balloons
- 14 pieces of scenery
- 1 prize point (`PRIZE_POINT`): placed, but the build never creates it ([Object types](Object_types.md))

## Notes

- The one story task whose rules work. Up to ten happy souls wait around the course at a time, appearing at 41 marked points. The player collects them by flying into them, carries up to five at once (they circle the plane) and scores by taking them to the magic well. The [soul eater](Soul_eater.md) hunts the same souls, and every one it reaches is a point for the ghost.
- **What the picture shows.** Its menu picture (`hair_raising_rescue`) has a huge pale ghost with a jagged black mouth looming out of purple cloud over a small, frightened white ghost that clings to a brown wooden shape. A castle glows in the distance under a night sky, and a small red plane flies overhead.
- Its HUD is its own: the player's head and score at the top left, a ghost's head and score at the top right, and a clock counting down from 3:00 between them.
- The task ends without a result. The clock flashes through its last seconds and disappears at 0:00. Play carries on for five more seconds, souls still counting, and then the screen fades out and the game goes back to the main menu. No winner is declared.

- Started from the menus, the original build shows a nonsense [overview](Title_screen_and_menus.md#course-overview) here. The course has no camera tour, so the game reads other data as one, 3 camera stops' worth, and the camera moves between meaningless positions until A or Start begins play, which then starts normally.

## Navigation

| Previous | King of Kongs | Next |
|---|---|---|
| [Beach Barricade](Beach_Barricade.md) | [King of Kongs](King_of_Kongs.md) | [Peaceful Passage](Peaceful_Passage.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Haunted courses · King of Kongs* · [Home](Home.md)
