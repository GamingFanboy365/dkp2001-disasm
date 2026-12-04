# Diddy Kong Pilot (2001 build)

*Diddy Kong Pilot* is a plane-racing game for the Game Boy Advance that Rare developed in 2000–2002 as a follow-up to *Diddy Kong Racing*. It was never released under that name. This article is about the **2001 build**: a development version dated around the middle of 2001 that survives as a debug ROM with its symbols, and that this repository disassembles.

| | |
|---|---|
| **Developer** | Rare (then trading as Rareware) |
| **Platform** | Game Boy Advance |
| **Genre** | Racing (planes), with story tasks, dogfights and battles |
| **Status** | Unreleased; reworked into *Banjo-Pilot* (2005) |
| **ROM header** | title `DK-PILOT`, maker code `01`, game code `RARE` |
| **Japanese title** | ディディーコングパイロット (*Didī Kongu Pairotto*) |

## Overview

Up to four planes, each flown by a Kong or a Kremling, race over flat courses drawn with the GBA's scaling and rotation hardware, the same "Mode 7" style of ground used by the Super NES's racers. A race is three laps of a course marked by a start hoop and a series of pylons that must be passed on the correct side, in order. Racers collect bananas and pick up items from balloons hovering over the course, and booster pads give a burst of speed.

The build is far from finished. It boots into a [debug menu](Debug_menu.md) rather than its title screen, only six of its 41 courses are finished races, most modes start a course but have no rules, and races are silent although the music for them is in the ROM. What it does contain, besides the playable races, is a large amount of half-built and abandoned material: a story mode with complete text for one story, character graphics from an earlier cast that included Mario characters, menus for modes that don't work yet, and placeholder courses that record where each unfinished course was meant to go.

## Modes

The main menu offers six modes ([Title screen and menus](Title_screen_and_menus.md)):

| Mode | In the build |
|---|---|
| [Racing](Racing.md) | Pick a pilot and one of five worlds; starts the world's first course. |
| [Stories](Stories.md) | Three stories, each a chain of four tasks for one pilot; only the first task is started. One task, [Hair Raising Rescue](Hair_Raising_Rescue.md), has working rules; the rest have none. |
| [Dog Fights](Dog_Fights.md) | Four arenas; they start like a race, with no rules for a fight. |
| [Battle](Battle.md) | Four arenas built for multiplayer games; mostly empty. |
| [Clock Race](Clock_Race.md) | One list of the single courses of every world and story; the original build can reach the first 24 of its 32. Nothing is timed. |
| [Options](Options.md) | Steering by the control pad or by tilting the console. |

## Characters

Six pilots fly in races: [Diddy Kong](Diddy_Kong.md), [Dixie Kong](Dixie_Kong.md), [Donkey Kong](Donkey_Kong.md), [Cranky Kong](Cranky_Kong.md), [Krunch](Krunch.md) and [K. Rool](K._Rool.md). The [character select](Character_select.md) also shows [Candy Kong](Candy_Kong.md), who has no plane, and still holds a highlight for a cut character fans call [Redneck Kong](Redneck_Kong.md). See [Characters](Characters.md).

## Worlds and courses

The menus group the courses into five Racing worlds of four courses each ([Sleepy Shores](Sleepy_Shores.md), [Kongo Kingdom](Kongo_Kingdom.md), [Western Wastes](Western_Wastes.md), [Island of Eggs](Island_of_Eggs.md), [Polar Plateau](Polar_Plateau.md)), three stories of four tasks, four dogfight arenas and four battle arenas: 40 slots in all. The build's 41st course, [Whisper Woods](Whisper_Woods.md), is a finished race with no slot. Internally every course belongs to one of ten themes: Beach, Lava, Snow, Keep, Lake, Farm, Swamp, Haunted, Jungle and Desert. See the [Course list](Course_list.md).

## History

*(From public reports and the developers' own statements, not from the build.)*

The game was first shown at E3 in May 2001 and again at Nintendo Space World in August 2001, where it was said to be about 65% complete. An earlier version, recorded around Space World 2000, had a twelve-character cast mixing Donkey Kong and Super Mario characters ([Super Mario characters](Super_Mario_characters.md)). Release lists in late 2001 gave Japan February 2002 and North America 4 March 2002.

Footage of this version was released by a former Rare employee in 2011, labelled 07/09/2001: in the British day/month order Rare used, 9 July 2001. The ROM itself became public in January 2013.

In early 2002 Nintendo declined to publish the game; one criticism reported later was that there was little point in flying up and down over flat levels. In September 2002 Microsoft bought Rare, and the game was reworked with Rare's own characters, finally released in 2005 as *Banjo-Pilot*. Magma Mainland's map survives in *Banjo-Pilot* as part of a background. See [Development history](Development_history.md).

## About this build

- The ROM is a debug build with full symbols and source file names, which is why the developers' own names for courses, characters, graphics and code are known.
- It boots straight into the [debug menu](Debug_menu.md). The finished boot sequence (Nintendo logo, Rare logo, intro animation, title screen) is in the ROM but never called.
- The Nintendo logo screen carries a 2001 copyright.

## See also

- [Unused content](Unused_content.md)
- [Development history](Development_history.md)

---
*Categories: Games* · [Home](Home.md)
