# Farm Attract

*Farm Attract* is a course in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 25 |
| **Internal name** | `farm_05` |
| **Debug menu entry** | none (not in the debug menu) |
| **Theme** | Farm |
| **Menu slot** | R1-2: course 2 of [Sleepy Shores](Sleepy_Shores.md) |
| **Ground** | drawn map (742 different metatiles) |
| **Start positions** | 4 |
| **HUD course map** | none |
| **Menu picture** | question-mark placeholder |

## Overview

Farm Attract is not a race. It has a drawn farm, four start positions and a camera tour of the map, and nothing else: no start hoop, no pylons, no pickups and no routes for computer racers.

## Notes

- It is the only course missing from the [debug menu](Debug_menu.md); it can be reached as the second course of Sleepy Shores in [Clock Race](Clock_Race.md), where its name is listed with the question-mark placeholder picture.
- Despite the name, the build's attract demo doesn't use it (below).

## The course

The ground is a farm laid out round a small pond. The pond sits in the middle inside a ring of dirt path, and four paths lead away from the ring like the arms of a crossroads. Between them are six fields: a big yellow one at the top left and a dark red one at the top right, a ploughed plot of seedlings on the left, an orange field at the bottom left and a purple one beside it, and a large vegetable plot at the bottom right.

The four start positions aren't a row, as they are on a race. They are scattered over the left-hand side of the map, all facing up it: one in the yellow field, one on a path, one on the ploughed plot and one, the player's, by the left-hand edge.

## The camera tour

A course's route data normally holds the computer racers' routes, and on a finished race a camera path after them, which the front-end plays as a fly-in before the race ([Racing](Racing.md)). Farm Attract's holds only a camera path, six times over: five identical copies where the racing routes should be, and a sixth that starts one stop earlier.

The path is a clockwise circuit of the whole farm in 14 stops. It starts low on the left-hand side, 35 units up, climbs to 115 units along the top of the map, comes down the right-hand side to 50, and climbs to 115 again along the bottom before dropping back to where it began. The fly-ins of the five races that have one stay between 5 and 53 units up, so this camera looks down on the farm from more than twice their height.

Started from Clock Race, the course plays this tour as its fly-in. Then a race begins with nothing to race for. The HUD shows a place number and no map, and the three computer planes, reading the camera path as if it were a racing route, wander over the left-hand side of the map and out past its top edge.

## The name

"Attract" is the usual word for the demonstration a game plays by itself when left alone. The build has one, started from the title screen, but it picks among five of the finished races and never uses this course ([Title screen and menus](Title_screen_and_menus.md)).

The code singles the course out once. When a course is started from the menus, its name is shown in big letters over the fly-in, except for level 25: Farm Attract's tour plays with nothing written over it. What the tour was made to be shown behind, the build doesn't say.

## Navigation

| Previous | Sleepy Shores | Next |
|---|---|---|
| [Bounty Beach](Bounty_Beach.md) | [Sleepy Shores](Sleepy_Shores.md) | [Jet Set Jungle](Jet_Set_Jungle.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Farm courses · Sleepy Shores* · [Home](Home.md)
