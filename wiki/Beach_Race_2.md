# Beach Race 2

*Beach Race 2* is a race in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 2 |
| **Internal name** | `beach_01` |
| **Debug menu entry** | Beach 01 |
| **Theme** | Beach |
| **Menu slot** | R1-4: course 4 of [Sleepy Shores](Sleepy_Shores.md) |
| **Ground** | drawn map (546 different metatiles) |
| **Start positions** | 4 |
| **Laps / pylons** | start hoop, 11 pylons |
| **HUD course map** | shown |
| **Menu picture** | `fishbeach` |

## Overview

Beach Race 2 is a finished race: a drawn map with a start hoop, 11 pylons to pass in order, four start positions, and five 16-point racing routes, and no camera fly-in path.

Objects placed on it:

- 9 bananas
- 10 item balloons
- 1 booster
- 3 ground boost pads
- 9 direction-arrow triggers
- 9 pieces of scenery
- 1 animated tide
- 2 beach huts (`BEACH_HUT`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- Its eleven pylons lay out a figure-of-eight course across the island and its bridges, but the computer racers' route is an unrelated loop round the outside that doesn't start at the start hoop, so the course was never finished for computer racers.
- The older front-end's unused level select lists this course, under "Pylon Racing", as **Criss-Cross Cove**, a name that fits its figure of eight ([Title screen and menus](Title_screen_and_menus.md)). The newer menus have only the placeholder "BEACH RACE 2".
- It has no camera fly-in path, so starting it from the front-end menus hangs the original build.

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## Navigation

| Previous | Sleepy Shores | Next |
|---|---|---|
| [Jet Set Jungle](Jet_Set_Jungle.md) | [Sleepy Shores](Sleepy_Shores.md) | — |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Beach courses · Sleepy Shores · Finished races* · [Home](Home.md)
