# Dark Tower

*Dark Tower* is a story task in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 12 |
| **Internal name** | `keep_00` |
| **Debug menu entry** | Keep 00 |
| **Theme** | Keep |
| **Menu slot** | S2-4: course 4 of [Back to the Light](Back_to_the_Light.md) |
| **Ground** | drawn map (269 different metatiles) |
| **Start positions** | 1 |
| **HUD course map** | a blank placeholder |
| **Menu picture** | `krools_darktower` |

## Overview

Dark Tower has a drawn map with 1 start position and a three-point stub route.

Objects placed on it:

- 4 flames (`KEEP_FLAME`), 4 K power points (`KEEP_K_POWERPOINT`), 4 K switches (`KEEP_K_SWITCH`), 8 K missiles (`KEEP_K_MISSILE`), 1 K mecha-head (`KEEP_K_MECHAHEAD`) and 4 pillars (`KEEP_PILLAR`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- The last task of [Back to the Light](Back_to_the_Light.md), whose pilot is [Dixie Kong](Dixie_Kong.md).
- None of the task's six object types has any code, and no graphics were made for them, so the game creates nothing: the course is an empty castle courtyard that starts like a race with nothing to race for. Its HUD has no place indicator and its course map is a blank.

## The planned fight

Three things in the build agree on what Dark Tower was to be.

**The picture.** The menu picture (`krools_darktower`, "K. Rool's Dark Tower") shows a giant mechanical head of K. Rool, with goggles on top, set between tall blue pillars in a dark hall. Red-and-yellow missiles fly out from it, and a small red plane flies below.

**The names.** The developers' names for the 25 objects are a `KEEP_K_MECHAHEAD`, four `KEEP_PILLAR`s, eight `KEEP_K_MISSILE`s, four `KEEP_FLAME`s, four `KEEP_K_SWITCH`es and four `KEEP_K_POWERPOINT`s ([Object types](Object_types.md)).

**The ground.** Every object sits on a feature painted into the map for it, in a layout that is symmetrical about the centre:

| Object | Where | What is painted there |
|---|---|---|
| The K mecha-head | the exact centre, 15 units off the ground | a large machine platform with a hazard-striped edge and red cables around it |
| 4 pillars | the platform's four corners | a brown block at each corner |
| 8 K missiles | a ring around the platform | a green pad with a round hole, like a launch tube |
| 4 flames | the middle of each edge of the arena | a brown grille |
| 4 K switches | set in from each corner, where the stone path turns | a blue hazard-striped pad with a burst sign |
| 4 K power points | the four far corners | a red gem in a gold hexagon, with a red cable running from it across the corner block |

A square stone path joins the four switch pads, and the single start position is on open floor to one side.

Put together, it looks as though the head was to sit in the middle between its pillars with missiles launching from the eight tubes and flames at the edges of the arena, and the switches and power points in the corners were presumably the player's way of fighting back. How it was to play isn't recorded: there is no code, and no text for this story. One sound effect that nothing plays is named `LIGHT_ON_OFF`, which may belong here, given the story's name.

## Other notes

- The sky is a ring of castle walls with flags marked "K".
- The Keep theme has its own tune, `three_castle_tune_008`, which the build never plays ([Music](Music.md)).

- The menus of the original build can't start this course: the Stories and Clock Race lists both hang at Back to the Light, before reaching it ([Stories](Stories.md)). It has no camera tour for the menus' [overview](Title_screen_and_menus.md#course-overview).

## Navigation

| Previous | Back to the Light | Next |
|---|---|---|
| [Swamp Swoop](Swamp_Swoop.md) | [Back to the Light](Back_to_the_Light.md) | — |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Keep courses · Back to the Light* · [Home](Home.md)
