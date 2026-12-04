# Hatch Match

*Hatch Match* is a battle arena in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 21 |
| **Internal name** | `farm_01` |
| **Debug menu entry** | Farm 01 |
| **Theme** | Farm |
| **Menu slot** | B-1: course 1 of [Battle](Battle.md) |
| **Ground** | drawn map (849 different metatiles) |
| **Start positions** | 4 |
| **HUD course map** | shown |
| **Menu picture** | `hatch_match` |

## Overview

Hatch Match has a drawn map with 4 start positions and a six-point route.

Objects placed on it:

- 6 chickens
- 3 egg generators
- 4 nests
- 4 item balloons
- 10 pieces of scenery

## Notes

- The first Battle arena, built around eggs. The developers' names for its objects are egg generators, eggs and "nest points", with an egg monitor and an egg HUD.

## The egg game

Part of an egg game is here, enough to see how it was meant to go:

- **Eggs.** Three eggs are made when the arena starts, in the middle of the map, one at each of three generators.
- **Carrying.** The player picks an egg up by flying into it, one at a time, and it then trails the plane. Only the player can: the three computer pilots ignore the eggs.
- **Dropping.** A tap of B drops the egg instead of using an item. It falls, settles on the ground where it lands and can be picked up again.
- **Nests.** One nest sits in each corner of the arena, four in all, as many as there are pilots. They have no code: nothing happens when an egg is brought to one.
- **The HUD** shows four pilots' heads with a number beside each and a larger "42" in the middle. None of them is a live count or a clock: they are fixed digits placed when the HUD is set up (2, 4, 1 and 3 beside the heads), and the HUD's update routine is empty. It is a mock-up of a scoreboard.
- **Chickens.** Six chickens hop about near their home spots and are solid to planes. They have nothing to do with the eggs.
- **The start.** Play begins 160 frames after the arena loads, with no GET READY or GO, and nothing ever ends it.

So eggs can be carried about and put down, but not scored. Five sound effects that nothing plays hint at the rest: `EGG_SET`, `EGG_SAFE`, `EGG_SWIPE`, `EGG_LAND_CRINKLE` and `EGGSPLODE` ([Sound effects](Sound_effects.md)). Going by those names, eggs were to be set safely in a nest, swiped from other pilots, and to crack or burst on landing. Gaps in the source line numbers where the egg lands show code taken out there.

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## Navigation

| Previous | Battle | Next |
|---|---|---|
| — | [Battle](Battle.md) | [Ghost Grasp 2](Ghost_Grasp_2.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Farm courses · Battle* · [Home](Home.md)
