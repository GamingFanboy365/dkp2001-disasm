# Back to the Light

**Back to the Light** is the second story in the [Stories](Stories.md) mode, flown by [Dixie Kong](Dixie_Kong.md). Its slot code is S2. Its four tasks are also the seventh page of the [Clock Race](Clock_Race.md) list.

It is the only story whose four tasks all have a drawn map. None of it plays, and in the original build none of it can be reached from the menus.

## The tasks

| # | Task | Slot | World | Ground | Menu picture | What was made for it |
|---|---|---|---|---|---|---|
| 1 | [Grub Grab](Grub_Grab.md) | S2-1 | Jungle | drawn | yes | 14 grub holes whose grubs pop up, 13 crow points and a "royal bird" on a stone temple, the last two with borrowed graphics; none of them acts |
| 2 | [Farm Feud](Farm_Feud.md) | S2-2 | Farm | drawn | none | Six start positions, one plane against five, with a prize point and a gun upgrade over a pond in the middle; no code |
| 3 | [Swamp Swoop](Swamp_Swoop.md) | S2-3 | Swamp | drawn | none | 25 frogs, a goo-gun swamp monster on a mud island and a lily pad; none of them acts |
| 4 | [Dark Tower](Dark_Tower.md) | S2-4 | Keep | drawn | yes | 25 objects that exist only as names, each on a feature painted into the map for it: a mechanical head of K. Rool, pillars, missiles, flames, switches and power points |

So the story runs from the jungle through the farm and the swamp to K. Rool's keep.

## What the pictures show

- **Grub Grab:** a pink grub pokes out of the ground with a large orange-breasted bird standing over it, Dixie Kong flies past in her plane, and a small crowned chick sits in a nest on a tree stump.
- **Dark Tower** ("K. Rool's Dark Tower"): a giant mechanical head of K. Rool, with goggles on top, set between tall blue pillars in a dark hall, with red-and-yellow missiles flying out from it and a small red plane below.

## The story

No story text or cut scenes for Back to the Light are in the build. The older front-end's story mode holds data for [K. Rool's Gold](K._Rool's_Gold.md) alone.

What is left is the title, the task names and the layouts. They point to a story that ends in a fight with a machine of K. Rool's in his keep, with K. Rool as the enemy; in [K. Rool's Gold](K._Rool's_Gold.md) he is the pilot. One sound effect that nothing plays is named `LIGHT_ON_OFF`, which may belong to Dark Tower, given the story's name. What "the light" was isn't recorded.

## In the build

- **It can't be picked in the original build.** Each story's pilot is stored in the character select's slot order and read as a character number. Dixie's slot number, 6, is past the end of every pilot table, so highlighting the story in the Stories list hangs the game, and so does turning to its page in Clock Race ([Stories](Stories.md)). Its tasks can be started only from the debug menu.
- There Grub Grab, Swamp Swoop and Dark Tower start like a race with nothing to race for. Farm Feud hangs: its fifth start position fails a check made for four racers.
- Dark Tower's HUD has no place indicator, and its course map is a blank.
- The sprite table has a HUD map filed under Farm Feud's name that is [Chicken Chase](Chicken_Chase.md)'s map with "1/3" stamped in the middle ([Farm Feud](Farm_Feud.md)).

---
*Categories: Stories* · [Home](Home.md)
