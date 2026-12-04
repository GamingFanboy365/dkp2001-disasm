# Course objects

Every course is a ground map plus a list of **objects**, each with a type, a position and a few bytes of settings. These are the object types the build places or has code for. Types with no code at all are listed at the end.

## Race objects

| Object | What it does |
|---|---|
| **Start position** | Where a racer starts. The plane actually begins well behind it and flies in during the countdown, reaching it at GO. |
| **Start hoop** | The start/finish line. A lap counts when a plane crosses it in the right direction, close enough to the hoop. |
| **Pylon** | Must be passed in order, on its correct side. Passing on the wrong side, or not at all before the next lap, is a strike; a third strike retires the racer. |
| **Banana** | Collected for the banana count. |
| **Item pickup** | A blue "?" balloon gives a random item; a red "DK" ball and a green ball with a face give a pilot's special item ([Items](Items.md)). Each comes back about 1.4 s later. |
| **Booster** | A speed boost for a plane heading roughly the way it points (within about 56 degrees). |
| **Ground boost** | The same, but only for a plane flying low. |
| **Direction-arrow trigger** | An invisible marker that shows a turn arrow on the player's HUD. |
| **Scenery** | Palm trees, fir trees, snowy trees, farm trees, dead trees, swamp trees and stone pillars; most are solid. |
| **Lava flame** | Only on [Magma Mainland](Magma_Mainland.md) (seven of them). Flying into one throws the plane upward and cuts its speed. If that would leave the speed below zero, the code means to stop the plane, but it zeroes the flame's own speed field instead. |
| **Tide** | Animates a course's water. |

## Story and battle objects

| Object | Where | Code |
|---|---|---|
| Beach gun | [Beach Barricade](Beach_Barricade.md) | drawn only (a gun hut) |
| Chickens, rabbits, jumping vegetables | [Chicken Chase](Chicken_Chase.md) | yes |
| Egg generators, nests, eggs, egg monitor, egg HUD | [Hatch Match](Hatch_Match.md) | eggs: yes (pick up, carry, drop); nests and HUD: none |
| Ghosts | [Whisper Woods](Whisper_Woods.md) | basic |
| Happy-soul generators, happy souls, the [soul eater](Soul_eater.md), magic well, soul counter | [Hair Raising Rescue](Hair_Raising_Rescue.md) (a working game), [Ghost Grasp 2](Ghost_Grasp_2.md) (placed only) | yes |
| Grub holes, crow points, the royal bird | [Grub Grab](Grub_Grab.md) | drawn only (the crow and royal bird with borrowed ghost graphics) |
| Frog points, swamp gun, lily pad | [Swamp Swoop](Swamp_Swoop.md) | drawn only (the lily pad not even that) |
| Target beasts | [Swamp Showdown](Swamp_Showdown.md) | drawn only |

## Objects with code that no course places

- **Beach hut**: shows a hut on the two beach races, a wigwam on the first two lake courses and an **igloo** on the first two snow courses. Huts and a wigwam *are* placed, but under type numbers the type table gives no class, so they never appear ([Object types](Object_types.md)).
- **Turbo star** (the developers' `turbo`): a spinning gold star. Touching it gives a speed boost, whichever way the plane is heading, with a "star collect" sound.
- **Keep mine**: a grey ball with red eyes and blue spikes. It waits a moment, rises 20 units out of the ground and stays there, and does nothing when a plane touches it. It belongs to the key test of [K. Rool's Gold](K._Rool's_Gold.md) ([Crackpot Keep](Crackpot_Keep.md)).
- **Bouncing bomb**: falls, bounces lower each time and disappears once it settles; it too ignores planes.
- **Bonus item**: the same gold star (on [Peaceful Passage](Peaceful_Passage.md)'s level, the green face of the special-item pickup instead), rising from where it starts and gone after a moment. Anything that flies into it makes it vanish, with the "star collect" sound if it is the player, and it gives nothing.
- **Beacon**: its source file (`act_beacon.c`) survives, but its three functions only check their arguments, and nothing in the build refers to them.

## Objects without code

Seventeen types are placed on courses but have no class in the build, so the game never creates them: Dark Tower's six (flames, pillars and the parts of a "K mecha-head"), prize points, gun upgrades, crate points, a nasty bird, a lake gun, nest points, challenge coins, fireball arcs, hoop points, and the beach hut and wigwam. The developers' names for all 99 types, with where each is placed, are on [Object types](Object_types.md).

---
*Categories: Gameplay* · [Home](Home.md)
