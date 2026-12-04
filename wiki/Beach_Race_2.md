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

- Started from the menus, the original build hangs here. A menu start first shows an [overview](Title_screen_and_menus.md#course-overview) of the course from a touring camera, and this course has no tour: the game reads other data as one, more than its list of camera stops can hold, and overwrites its own memory.

## The course

The ground is one big island shaped like a hook around a lagoon, with a clump of jungle in its top left corner. The hook's two arms are joined across the bottom of the map by a long wooden boardwalk, which runs out over the sea and calls at a small islet on the way. The chequered start line is painted across the right-hand arm.

The lap starts up the right-hand arm and takes in eleven pylons, about 2,900 units from pylon to pylon:

| Pylons | Where |
|---|---|
| 1 | the head of the lagoon, where the right-hand arm joins the body of the island |
| 2, 3 | across the middle of the island to the foot of the jungle clump |
| 4, 5 | either side of the jungle clump's top: the lap goes up its left side and across the top |
| 6 | on the left-hand arm, reached by coming back down across the lap's own path between pylons 2 and 3 |
| 7 | the start of the boardwalk |
| 8 to 11 | along the boardwalk, past the islet and up to the right-hand arm |

The loop round the jungle is what makes the course a figure of eight.

| Object | Where |
|---|---|
| 1 booster | in the middle of the island beside the jungle, pointing down the left-hand arm |
| 3 ground boost pads | in the middle of the island, on the left-hand arm, and on the right-hand arm where the boardwalk comes ashore |
| The DK ball | over the boardwalk's bottom stretch |
| 2 chance faces | by the islet, and on the right-hand arm just before the start line |
| 2 beach huts | on the right-hand arm and on the left-hand arm; neither appears ([Object types](Object_types.md)) |

The four start positions are a row across the hoop, as on [Bounty Beach](Bounty_Beach.md), with the player's second from the left.

**Leftovers in the lagoon.** The pieces the island was built from are still parked on the map, out in the lagoon where no part of the lap goes: a ring made of the shore's edge and corner pieces in the green, white and red of the shallows, with a green block in its middle; two rings of the sand's edge pieces and a smaller third; three loose squares of sand with palm fronds; a square of jungle with more scraps of sand beside it; and one diagonal piece of boardwalk. They are part of the ground, so a plane that flies over the lagoon sees them. The HUD map leaves them out.

## The picture

The menu picture (`fishbeach`) shows an ape pilot in a wooden plane flying low over a jetty while two big green fish leap out of the sea beneath it. A start hoop with an orange banner stands in the water behind them.

## Navigation

| Previous | Sleepy Shores | Next |
|---|---|---|
| [Jet Set Jungle](Jet_Set_Jungle.md) | [Sleepy Shores](Sleepy_Shores.md) | — |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Beach courses · Sleepy Shores · Finished races* · [Home](Home.md)
