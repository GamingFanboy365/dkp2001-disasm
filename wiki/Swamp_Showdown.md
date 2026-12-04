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

Swamp Showdown has a drawn map with 4 start positions and a three-point stub route.

Objects placed on it:

- 4 target beasts
- 16 pieces of scenery
- 8 hoop points (`SWAMP_HOOP_POINT`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- A Battle arena with four **target beasts**: red creatures with antennae and a target painted on the belly (`swamp_target_mon_jump`). They stand in a tight row at one edge of the arena, are drawn, and do nothing: their routines for acting and for being touched are empty.
- A second set of graphics for them that nothing uses shows one being hit and bowled over (`swamp_target_mon_hit`), so they were to be shot at. The eight hoop points spread around the arena have no code at all.

## The arena

The ground is dark swamp water edged with banks of bright green growth, with lily pads, water lilies and a line of stepping stones painted on the open water. It is laid out as a shooting range, with the planes at one end and the targets at the other:

| Object | Where |
|---|---|
| 4 start positions | a row near the bottom of the map, facing up it, each at a different height |
| 4 target beasts (`SWAMP_TARGET_BEAST`) | a tight row at the top edge, among four mud islets painted in a row there |
| 8 hoop points (`SWAMP_HOOP_POINT`) | spread over the open water in the middle and lower part of the map, around the start row |
| 16 trees (`SWAMP_TREE`) | around the edges, and along the band of growth that crosses the map between the two rows |

The two rows line up exactly: each start position has a target beast straight ahead of it, 800 units away at the far end of the map. Each beast's record carries a number, 0 to 3 from left to right, which looks like one target for each pilot. The beast's set-up routine never reads it.

The start positions are numbered for four planes, with the player second from the left.

The name "hoop point" suggests hoops to fly through, like a race's start hoop, but the type has no code and no graphic of its own. The icon the older front-end's Battle screen had for Swamp Showdown shows the target beast with planes in the sky above it ([Battle](Battle.md)).

In the build the arena starts as an ordinary race, with "GET READY" and a place indicator. Its route for computer planes is the three-point stub that the unfinished courses share.

- Started from the menus, the original build shows a nonsense [overview](Title_screen_and_menus.md#course-overview) here. The course has no camera tour, so the game reads other data as one, 4 camera stops' worth, and the camera moves between meaningless positions until A or Start begins play, which then starts normally.

## Navigation

| Previous | Battle | Next |
|---|---|---|
| [Ghost Grasp 2](Ghost_Grasp_2.md) | [Battle](Battle.md) | [Wasteland Wipe Out](Wasteland_Wipe_Out.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Swamp courses · Battle* · [Home](Home.md)
