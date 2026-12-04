# Unused content

The 2001 build carries a great deal that can't be seen by playing it. This page gathers it. For the evidence behind each entry (code reachability and test coverage), see the repository's [UNUSED.md](../UNUSED.md).

## Boot sequence and title

- **The finished boot sequence.** A Nintendo logo screen (with a 2001 copyright), a Rare logo screen with planes flying over it, and a four-part intro animation are all in the ROM, but the build boots into the [debug menu](Debug_menu.md) instead.
- **An E3 logo** is set up by the title screen's logo routine but never drawn ([Title screen and menus](Title_screen_and_menus.md)).
- **Japanese text**: Japanese fonts, Japanese names for five courses, and a Japanese tilt-calibration prompt, all switched off by a fixed language setting.

## Characters

- **Twelve-pilot character select graphics**: rotating planes and portraits for Diddy, Dixie, Donkey Kong, Funky, Cranky and K. Rool, and for six [Super Mario characters](Super_Mario_characters.md): Mario, Peach, Bowser, Wario, Toad and Yoshi. A select picture of **Princess Daisy** appears nowhere else.
- **[Funky Kong](Funky_Kong.md)**: a rotating plane and portrait, and a pencil group sketch (`twit_bunch`) with him and his surfboard.
- **[Redneck Kong](Redneck_Kong.md)**: his colour cut-out is still on the [character select](Character_select.md), over the figure of [Candy Kong](Candy_Kong.md), whose head picture (`candy_head`) is also unused.
- **[Donkey Kong](Donkey_Kong.md)** has a complete set of race sprites, voices and items, but can't be picked from the select screen and flies as Cranky Kong.
- **Pilots' special items**: each pilot has an icon for a personal item, and two kinds of pickup give them, but the items do nothing, and the icon table is in the wrong order, so most pilots are shown another pilot's icon ([Items](Items.md)).

## Stories

- **The whole of [K. Rool's Gold](K._Rool's_Gold.md)**: about 2,200 words of story text, with its cut-scene pictures, the four [Guardians of the Gate](Guardians_of_the_Gate.md) and their podiums, and a story-mode engine with maps and paths. None of it is shown: [Stories](Stories.md) just starts a course.
- The story's map: a keep, a haunted tree, a palm-tree island and a genie's lamp (`keep_grow`, `haunted_woods_02`, `beach_grow`, `genie_lamp_anim`), each growing as its test is given, joined by a dashed red path. They don't match the four courses the Stories menu lists.
- The story's backdrop (`KroolBG`), with the only genie drawn in the build.
- A second mine palette (`mine2`) that no sprite uses.

## Courses

- **Eighteen [placeholder courses](Placeholder_courses.md)**, each with its menu slot painted across its ground.
- **[Whisper Woods](Whisper_Woods.md)**, a finished race in no menu slot.
- **[Farm Attract](Farm_Attract.md)**: a drawn farm with a high camera tour and no race. The build's attract demo doesn't use it.
- **Artists' leftovers on the ground**: the tile pieces [Beach Race 2](Beach_Race_2.md)'s island was built from, still parked in its lagoon, and pieces of sky artwork parked on several [placeholder courses](Placeholder_courses.md).
- **Course maps** for Classic Dogfight, Focal Feud and Ghost Grasp 2 that the HUD never shows; Dawn Duel shows Frosty Lake's map instead of its own.
- **A menu picture**: `small_haunted`, Whisper Woods' picture, which no menu shows because no menu lists the course ([Course list](Course_list.md)).
- **Planned objects** that exist only as names and placements: Dark Tower's "K mecha-head" with its missiles, switches and power points, challenge coins on Bounty Beach, a nasty bird and crates on Beach Barricade, gun upgrades, prize points, fireball arcs and hoops ([Object types](Object_types.md)).
- **Objects**: a beach hut that would show a hut, a wigwam or an **igloo**, depending on the course (four are placed, but never created); a keep mine, a bouncing bomb, two kinds of collectable gold star (the bonus item and the turbo star) and a beacon ([Course objects](Course_objects.md)).
- **Sprites nothing shows**: a pumpkin and a skull, a frog hanging by its arms and the target beast's "hit" animation (for the swamp tasks, whose code is only stubs), and a spinning coin with Rare's "R" logo (`logocoin`).
- **Palettes** for a test level, a test sky and a "valley" world that doesn't exist, and a sky palette for each of the ten themes, unused in favour of gradient skies.

## Items

- The **Clasp Grasp** has an object of its own, but item 10 launches a Grip Grab instead.
- Items 11 and 12 do nothing, and the item icons include a dozen that no item uses ([Items](Items.md)).
- **LAP 2**, **FINAL LAP** and **1ST** banners are in the sprite table, but the HUD shows lap flags instead.

## Awards

- **Award coins**: a question-mark coin, gold, silver and bronze cups, and two scrolls numbered 4 and 5. The menus always show the thumbs-up coin, because the function that should give a course's award is a stub, as are all the functions for saving progress ([Title screen and menus](Title_screen_and_menus.md)).

## Sound

- **Six of the seven tunes** are never played: races are silent ([Music](Music.md)).
- **56 of the 105 sound effects** are never played, including every farm and happy-soul sound ([Sound effects](Sound_effects.md)).

## Code

- A **link-cable test** (`multi.c`) for passing data between two consoles (see [Battle](Battle.md)).
- A **camera-path editor** for laying out the courses' camera fly-ins, reached by holding Select while starting a course from the front-end.
- **Debug tools** that remain switched on: the [debug menu](Debug_menu.md), a CPU-time meter drawn as a row of stars and circles along the bottom of the race screen, and 222 assertions that stop the game when they fail.

---
*Categories: Unused content* · [Home](Home.md)
