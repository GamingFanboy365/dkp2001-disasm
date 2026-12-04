# Classic Dogfight

*Classic Dogfight* is a story task in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 6 |
| **Internal name** | `lava_01` |
| **Debug menu entry** | Lava 01 |
| **Theme** | Lava |
| **Menu slot** | S3-1: course 1 of [K. Rool's Gold](K._Rool's_Gold.md) |
| **Ground** | drawn map (630 different metatiles) |
| **Start positions** | 4 |
| **HUD course map** | finished, but never shown |
| **Menu picture** | question-mark placeholder |

## Overview

Classic Dogfight has a drawn map with 4 start positions and a three-point stub route.

Objects placed on it:

- 1 prize point (`PRIZE_POINT`), 4 gun upgrades (`GUN_UPGRADE_1`) and 4 fireball arcs (`LAVA_FIREBALL_ARC`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- The first task of [K. Rool's Gold](K._Rool's_Gold.md). It shares its name with the first Dog Fights arena ([Classic Dogfight (Jungle 01)](Classic_Dogfight_(Jungle_01).md)).
- A finished HUD course map for it is in the sprite table, but the HUD code has no case for this course, so no map is shown.

- The menus of the original build can't start this course: the Stories and Clock Race lists both hang at Back to the Light, before reaching it ([Stories](Stories.md)). It has no camera tour for the menus' [overview](Title_screen_and_menus.md#course-overview).

## The arena

The ground is a wide ring of dark rock around a lake of lava, with more lava outside it and glowing hot spots dotted over the rock. Everything on it is laid out evenly around the ring:

| Object | Where |
|---|---|
| 4 start positions | at the top, bottom, left and right of the ring, 15 units up, numbered for four planes, each facing the middle |
| 4 gun upgrades (`GUN_UPGRADE_1`) | at the ring's four outer corners, each over the strip of lava between the ring and a small islet of rock |
| 4 fireball arcs (`LAVA_FIREBALL_ARC`) | on the same four spots as the gun upgrades, at ground level |
| 1 prize point (`PRIZE_POINT`) | on a small island of its own in the lake |

So the four planes start facing one another across the lake, each gun upgrade was to hang over a gap that fireballs leap across, and the prize waits in the middle. None of these three types has any code, so the build creates none of them: the course starts like a race between four planes with nothing to race for.

## In the story

This is the first course the menu lists for [K. Rool's Gold](K._Rool's_Gold.md), but the story's text puts its first test somewhere else, collecting keys in [Crackpot Keep](Crackpot_Keep.md). A fight is the story's *third* test, set by the Guardian Nukuku: destroy every one of the "allies" who guard the prize, to find out where the prize really is. That is the kind of task this arena is laid out for (four planes, gun upgrades, and a prize point out of reach in the lake), although the text gives that test a snowy setting. The lava suits the first test's prize, the Fire Stone.

## Navigation

| Previous | K. Rool's Gold | Next |
|---|---|---|
| — | [K. Rool's Gold](K._Rool's_Gold.md) | [Fly Like the Wind](Fly_Like_the_Wind.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Lava courses · K. Rool's Gold* · [Home](Home.md)
