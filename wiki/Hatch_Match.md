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

## The arena

The ground is farmland around a lake, and the lake has an island. On the island is a square sandy pen inside a stone wall, with a nest of sticks painted in the middle of it. Four larger round nests are painted in the four corners of the map. Two wooden bridges cross the water, one from the island to the right-hand shore and one over an arm of the lake near the top left corner. Red fields are painted at the top right and yellow ones at the bottom right.

Almost everything placed on the map sits on something painted for it:

| Object | Where | What is painted there |
|---|---|---|
| 3 egg generators (`FARM_EGG_GENERATOR`) | close together at the centre of the pen | the central nest |
| 6 chickens (`FARM_CHICKEN`) | inside the pen | sand |
| 4 nest points (`FARM_NESTPOINT`) | the four corners of the map | a big round nest each |
| 4 item balloons | the middle of each edge | a small patch of sand; the right-hand one is at the end of the island's bridge |
| 10 trees (`FARM_TREE`) | on the island and around the shores | a brown patch of earth each |
| 4 start positions | a short row facing up the map | the bottom left nest |

So eggs appear in the nest in the middle and there is a nest in each corner to take them to. Each nest point's record carries a number, and the four are all different: 0 at the bottom right, 1 at the top left, 2 at the top right and 3 at the bottom left. That looks like one nest for each of the four pilots, but the nest's set-up routine never reads the number, and all four planes start together over nest 3 rather than each at its own.

The start positions are numbered for four planes, as on [Dawn Duel](Dawn_Duel.md), with the player at the right-hand end of the row.

The same plan appears on [Focal Feud](Focal_Feud.md), a lake arena in [Dog Fights](Dog_Fights.md): a nest point in each corner and a fifth in the middle. Those are a different object type, with no code at all.

**The route.** Hatch Match is the only Battle arena with a route made for it: six points, from the start row up the left-hand edge to the top left nest, along the top edge, down to the central nest and back by the bottom edge. The computer planes set off along it but don't keep to it. In a test run with the player left idle, two flew off the map past the top left corner and stopped there, and the third flew to and fro along the top edge.

**The HUD map** shows the lake, its island and both bridges, and marks the five nests with dots: a large one in the middle and one in each corner.

## The picture

The menu picture (`hatch_match`) shows three huge eggs in a nest of sticks under apple trees: one blue with yellow spots, one yellow with green spots and one red with green. A black bird flies overhead. The older front-end's Battle screen, which nothing reaches, had an icon of three coloured eggs in a nest too ([Battle](Battle.md)).

## The egg game

Part of an egg game is here, enough to see how it was meant to go:

- **Eggs.** Three eggs are made when the arena starts, in the middle of the map, one at each of three generators.
- **Carrying.** The player picks an egg up by flying into it, one at a time, and it then trails the plane. Only the player can: the three computer pilots ignore the eggs.
- **Dropping.** A tap of B drops the egg instead of using an item. It falls, settles on the ground where it lands and can be picked up again.
- **Nests.** One nest sits in each corner of the arena, four in all, as many as there are pilots. Their set-up routine only sets a flag, and their routines for acting and for being touched are empty: nothing happens when an egg is brought to one.
- **The HUD** shows four pilots' heads with a number beside each and a larger "42" in the middle. None of them is a live count or a clock: they are fixed digits placed when the HUD is set up (2, 4, 1 and 3 beside the heads), and the HUD's update routine is empty. It is a mock-up of a scoreboard.
- **Chickens.** Six chickens hop about near their home spots and are solid to planes. They have nothing to do with the eggs.
- **The start.** Play begins 160 frames after the arena loads, with no GET READY or GO, and nothing ever ends it.

So eggs can be carried about and put down, but not scored. Five sound effects that nothing plays hint at the rest: `EGG_SET`, `EGG_SAFE`, `EGG_SWIPE`, `EGG_LAND_CRINKLE` and `EGGSPLODE` ([Sound effects](Sound_effects.md)). Going by those names, eggs were to be set safely in a nest, swiped from other pilots, and to crack or burst on landing. Gaps in the source line numbers where the egg lands show code taken out there.

- Started from the menus, the original build shows a nonsense [overview](Title_screen_and_menus.md#course-overview) here. The course has no camera tour, so the game reads other data as one: 183 camera stops, far more than the 32 its list can hold. On most courses that hangs the game; here, in a test, it carried on, the camera moving between meaningless positions until A or Start began play, which then started normally.

## Navigation

| Previous | Battle | Next |
|---|---|---|
| — | [Battle](Battle.md) | [Ghost Grasp 2](Ghost_Grasp_2.md) |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Farm courses · Battle* · [Home](Home.md)
