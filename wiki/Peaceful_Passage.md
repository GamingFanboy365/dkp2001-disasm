# Peaceful Passage

*Peaceful Passage* is a story task in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 16 |
| **Internal name** | `lake_00` |
| **Debug menu entry** | Lake 00 |
| **Theme** | Lake |
| **Menu slot** | S1-3: course 3 of [King of Kongs](King_of_Kongs.md) |
| **Ground** | placeholder (62 different metatiles) |
| **Start positions** | 3 |
| **HUD course map** | shown |
| **Menu picture** | `peaceful_passage` |

## Overview

Peaceful Passage has no finished ground. What the build draws is a placeholder: a plain fill in the lake world's colours with its menu slot, "S1-3", painted across it in large letters. But unlike the other placeholder courses, the task was laid out: it has objects, a finished menu picture and a HUD course map of a real layout.

Objects placed on it:

- 3 start positions
- 6 item pickups (5 balloons and 1 green "chance" ball)
- 5 fir trees (`LAKE_TREE`)
- 1 animated tide
- 1 lake gun (`LAKE_GUN`) and 1 wigwam (`LAKE_WIGWAM`): placed, but the build never creates them ([Object types](Object_types.md))

## The planned task

**The picture.** The menu picture (`peaceful_passage`) shows a lake with a friendly green lake monster swimming across it, large black-and-white birds swooping down with their talons out, another bird perched on a post in the water, and [Diddy Kong](Diddy_Kong.md), the story's pilot, flying overhead. With the name, it suggests seeing the monster safely across the lake.

**The map.** The ground was never drawn, or didn't survive, but the HUD's course map for this level did, and the game shows it: three islands in a lake, with grey lines beside them that look like jetties. One is small, on one side; one is round, in a corner; and one is long and curved, along the opposite side, with a cross marked in the middle of it.

**The objects fit the map, not the placeholder.** Laid over the HUD map, every object lands on the layout it shows:

| Object | Where on the HUD map |
|---|---|
| The lake gun | exactly on the cross on the long island, with the five fir trees in a small arc around it |
| The wigwam | on the round island |
| The 6 pickups | all on the islands: four along the long one, one on each of the others |
| The 3 start positions | out on the water, at the edges of the map |

So the task was designed against a real map of three islands, with a gun emplacement in a ring of trees on one of them. Nothing was written for it: the gun has no code, the picture's monster and birds have no objects and no graphics in the game, and the course starts like a race with nothing to race for.

## Notes

- All three start positions are marked for the same racer, the player, who starts from the one at the edge of the map. The three computer planes have no start position and begin in a heap at one edge of the map.
- The HUD has no place indicator here, as on [Beach Barricade](Beach_Barricade.md) and [Dark Tower](Dark_Tower.md): the race set-up leaves it out on these three story tasks.
- The next lake course, [Focal Feud](Focal_Feud.md), has five "nest points" (`NEST_POINT`) with no code, which may belong with the picture's birds.
- Two objects have looks of their own on this level: the hut's code draws a wigwam here, and the unused bonus item would be the green "chance" ball instead of a star ([Course objects](Course_objects.md)).
- **Left on the ground.** Pieces of scenery are parked in the bottom right corner of the placeholder, flat on the ground: a skyline of blue mountains under white cloud, two green headlands, and thin strips of the same shoreline. They are drawn side-on, as a horizon is, so they look like artwork for the lake's sky kept here for the time being.
- Started from the menus, the original build shows a nonsense [overview](Title_screen_and_menus.md#course-overview) here. The course has no camera tour, so the game reads other data as one, 11 camera stops' worth, and the camera moves between meaningless positions until A or Start begins play, which then starts normally.

## Navigation

| Previous | King of Kongs | Next |
|---|---|---|
| [Hair Raising Rescue](Hair_Raising_Rescue.md) | [King of Kongs](King_of_Kongs.md) | [Cranky Panky](Cranky_Panky.md) |

## See also

- [Course list](Course_list.md)
- [Placeholder courses](Placeholder_courses.md)

---
*Categories: Courses · Lake courses · King of Kongs · Placeholder courses* · [Home](Home.md)
