# Crackpot Keep

*Crackpot Keep* is a race in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 14 |
| **Internal name** | `keep_02` |
| **Debug menu entry** | Keep 02 |
| **Theme** | Keep |
| **Menu slot** | R3-4: course 4 of [Western Wastes](Western_Wastes.md) |
| **Ground** | placeholder (188 different metatiles) |
| **Start positions** | 1 |
| **HUD course map** | none |
| **Menu picture** | question-mark placeholder |

## Overview

Crackpot Keep has no real course. Its ground is a placeholder: a plain fill in the keep world's colours with its menu slot, "R3-4", painted across it in large letters. Like the 17 other placeholder courses, it has a single start position and a stub route for computer racers, so nothing can be done here but fly around.

## Notes

- Its placeholder ground has the code "R3-4" and, unlike the others, pieces of [Dark Tower](Dark_Tower.md)'s arena on it: the machine platform, eight launch pads and several cabled pads, in a different arrangement from Dark Tower's own and set to one side, with the placeholder lettering painted over the rest.
- It is in the Racing mode's menu as the last course of its third world.

## The key test

[K. Rool's Gold](K._Rool's_Gold.md)'s story text sets the first Guardian's test here, and the keep is the first place on that story's map. As the Guardian Nikiki tells it, the Fire Stone is locked under a grille in the middle of the keep, and the player has to collect four keys before time runs out while avoiding the mines around them. His tips add that only the light-coloured mines can be shot, that the keys rise one at a time, and that the map shows where the next will come up.

The developers' names for three object types match: `KEEP_MINE`, `KEEP_GRILL` and `KEEP_KEYHOLE` ([Object types](Object_types.md)). The grille and the keyhole are names only, and nothing is called a key.

**The mine** is the one part that was made. Its graphic is a grey metal ball with angry red eyes that sprouts long blue spikes, and its code makes it wait a moment, rise 20 units out of the ground, and then stay there. Nothing happens when a plane touches it, and no course places one, here or anywhere else. The build has two mine palettes, as the tip about light-coloured mines would need, but the second (`mine2`, in reds and pale blues) is used by nothing and doesn't fit the mine's drawing.

## Other notes

- Started from the menus, the original build hangs here. A menu start first shows an [overview](Title_screen_and_menus.md#course-overview) of the course from a touring camera, and this course has no tour: the game reads other data as one, more than its list of camera stops can hold, and overwrites its own memory.

## Navigation

| Previous | Western Wastes | Next |
|---|---|---|
| [Swamp Race 2](Swamp_Race_2.md) | [Western Wastes](Western_Wastes.md) | — |

## See also

- [Course list](Course_list.md)
- [Placeholder courses](Placeholder_courses.md)

---
*Categories: Courses · Keep courses · Western Wastes · Placeholder courses* · [Home](Home.md)
