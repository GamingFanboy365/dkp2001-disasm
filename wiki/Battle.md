# Battle

**Battle** is the fourth mode on the main menu ("SELECT BATTLE"), with four arenas:

| # | Arena | Slot | Level | Contents |
|---|---|---|---|---|
| 1 | [Hatch Match](Hatch_Match.md) | B-1 | 21 | chickens, egg generators, nests |
| 2 | [Ghost Grasp 2](Ghost_Grasp_2.md) | B-2 | 32 | 38 happy-soul generators, a magic well |
| 3 | [Swamp Showdown](Swamp_Showdown.md) | B-3 | 27 | four target beasts |
| 4 | [Wasteland Wipe Out](Wasteland_Wipe_Out.md) | B-4 | 39 | nothing |

The arenas were evidently built for party games: collecting eggs, gathering souls, shooting targets. [Hatch Match](Hatch_Match.md) has part of an egg game: eggs can be picked up, carried and dropped, but its nests do nothing and its scoreboard is a mock-up. Ghost Grasp 2 is laid out for the soul hunt of [Hair Raising Rescue](Hair_Raising_Rescue.md), whose code works, but starts as an ordinary race without it. Swamp Showdown's target beasts are stubs. Of multiplayer itself the build has only a small link-cable test routine (`multi_test` in `multi.c`), so each arena starts as a one-player race.

## The arenas

| Arena | Ground | Start positions | Laid out as | Menu picture |
|---|---|---|---|---|
| [Hatch Match](Hatch_Match.md) | a farm around a lake, with a walled pen on the lake's island | 4, in a row over one corner nest | eggs appear in a nest in the middle; a numbered nest in each corner | three huge eggs in a nest |
| [Ghost Grasp 2](Ghost_Grasp_2.md) | Hair Raising Rescue's island, with the magic well moved to the centre | 4, in a diamond around the well | 38 soul points all over the island, the well in the middle | question mark |
| [Swamp Showdown](Swamp_Showdown.md) | open swamp water | 4, in a row at the bottom | a shooting range: a numbered target beast straight ahead of each plane, at the far end | question mark |
| [Wasteland Wipe Out](Wasteland_Wipe_Out.md) | desert sand with patches of rock | 1 | four sand clearings, one by each edge; nothing placed | clay huts with smoking horns, under a swarm |

The first three are each laid out for four planes, and all three number their start positions for four, which among the [Dog Fights](Dog_Fights.md) arenas only Dawn Duel does. Hatch Match's nests and Swamp Showdown's target beasts are numbered 0 to 3 as well, one for each pilot, though no code reads the numbers.

Only Hatch Match has rules of its own running, and a route made for its computer planes. The other three start as an ordinary race, with "GET READY" and a place indicator, and have only the three-point stub route of the unfinished courses.

None of the four has a camera tour for the menus' [overview](Title_screen_and_menus.md#course-overview). Started from the menus of the original build, Hatch Match and Swamp Showdown show a nonsense tour and then start normally, and Ghost Grasp 2 and Wasteland Wipe Out hang.

## The older Battle screen

The older front-end's unused Dog Fights screen also served Battle ([Dog Fights](Dog_Fights.md)). It had room for six battles, of which three were named and drawn: **Base Battle** (a green cannon firing up at two planes), **Swamp Showdown** (the swamp's red, pop-eyed target beast, with planes silhouetted in the sky) and **Hatch Match** (three coloured eggs in a nest). The other three were question marks. Base Battle is in no other list. Its cannon recalls the gun hut of [Beach Barricade](Beach_Barricade.md) and the "lake gun" placed on [Peaceful Passage](Peaceful_Passage.md), but nothing says which course it was.

---
*Categories: Modes* · [Home](Home.md)
