# Swamp Showdown

*Swamp Showdown* is a battle arena in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 27 |
| **Internal name** | `swamp_01` |
| **Debug menu entry** | Swamp 01 |
| **Theme** | Swamp |
| **Menu slot** | B-3: course 3 of [Battle](Battle.md) |
| **Ground** | drawn map (530 different metatiles) |
| **Start positions** | 4 |
| **HUD course map** | none |
| **Menu picture** | question-mark placeholder |

## Overview

Swamp Showdown has a drawn map with 4 start positions and a one-point stub route.

Objects placed on it:

- 4 target beasts
- 16 pieces of scenery
- 8 hoop points (`SWAMP_HOOP_POINT`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- A Battle arena with four **target beasts**: red creatures with antennae and a target painted on the belly (`swamp_target_mon_jump`). They stand in a tight row at one edge of the arena, are drawn, and do nothing: their routines for acting and for being touched are empty.
- A second set of graphics for them that nothing uses shows one being hit and bowled over (`swamp_target_mon_hit`), so they were to be shot at. The eight hoop points spread around the arena have no code at all.

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## Navigation

| Previous | Battle | Next |
|---|---|---|
| [Ghost Grasp 2](Ghost_Grasp_2.md) | [Battle](Battle.md) | [Wasteland Wipe Out](Wasteland_Wipe_Out.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Swamp courses · Battle* · [Home](Home.md)
