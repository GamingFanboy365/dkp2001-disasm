# Battle

**Battle** is the fourth mode on the main menu ("SELECT BATTLE"), with four arenas:

| # | Arena | Slot | Level | Contents |
|---|---|---|---|---|
| 1 | [Hatch Match](Hatch_Match.md) | B-1 | 21 | chickens, egg generators, nests |
| 2 | [Ghost Grasp 2](Ghost_Grasp_2.md) | B-2 | 32 | 38 happy-soul generators, a magic well |
| 3 | [Swamp Showdown](Swamp_Showdown.md) | B-3 | 27 | four target beasts |
| 4 | [Wasteland Wipe Out](Wasteland_Wipe_Out.md) | B-4 | 39 | nothing |

The arenas were evidently built for party games: collecting eggs, gathering souls, shooting targets. [Hatch Match](Hatch_Match.md) has part of an egg game: eggs can be picked up, carried and dropped, but its nests have no code and its scoreboard is a mock-up. Ghost Grasp 2 is laid out for the soul hunt of [Hair Raising Rescue](Hair_Raising_Rescue.md), whose code works, but starts as an ordinary race without it. Swamp Showdown's target beasts are stubs. Of multiplayer itself the build has only a small link-cable test routine (`multi_test` in `multi.c`), so each arena starts as a one-player race.

---
*Categories: Modes* · [Home](Home.md)
