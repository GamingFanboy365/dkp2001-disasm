# Title screen and menus

The 2001 build has two front-ends side by side. The older one is hand-written assembly (`src/title/`): it draws the title screen, the mode menu, the [character select](Character_select.md) and the Options screen. The newer one is written in C (`src/menu/`) and draws the lists of worlds, stories and courses. The build itself boots into the [debug menu](Debug_menu.md); the front-end is reached by quitting a race from the pause menu.

## Title screen and mode menu

The title screen is also the mode menu. Over a beach backdrop, the "DIDDY KONG PILOT" logo with its wings sits at the top. Diddy's plane hovers to the right, its propeller spinning (three frames, `diddytitle0`–`2`), and Rare's logo is in the bottom-left corner. Left and right turn a carousel of six mode icons in the middle, each with its name below:

| Mode | Icon | Icon graphic |
|---|---|---|
| [Racing](Racing.md) | a chequered flag with a gold trophy | `touricon` |
| [Stories](Stories.md) | an open book | `bookicon` |
| [Dog Fights](Dog_Fights.md) | a cartoon fight in a cloud of dust, with planes | `dogicon` |
| [Battle](Battle.md) | a wooden crate full of items | `multiicon` |
| [Clock Race](Clock_Race.md) | a gold pocket watch with "DK" on its face | `watchicon` |
| [Options](Options.md) | a piece of plane machinery | `optionicon` |

`touricon` is short for "tournament", Racing's earlier name. Picking a mode zooms in on Diddy's plane before the next screen.

## Attract demo

Left alone, the title screen starts a demonstration race. A counter is set to 30 seconds when the screen opens and again each time the carousel is turned; when it runs out, the game picks a course and a pilot at random and starts a race in which the computer flies the player's plane as well as the other three.

- **The course** comes from a list of eight entries: [Bounty Beach](Bounty_Beach.md), [Frosty Lake](Frosty_Lake.md) and [Magma Mainland](Magma_Mainland.md) twice each, and [Whisper Woods](Whisper_Woods.md) and [Chicken Chase](Chicken_Chase.md) once each. So the demo is the one way to see Whisper Woods without the [debug menu](Debug_menu.md). [Beach Race 2](Beach_Race_2.md), whose routes for computer racers were never finished, isn't in the list.
- **The pilot** is a number from 0 to 7. The build has six pilots, numbered 0 to 5 ([Characters](Characters.md)); 6 flies as Diddy Kong and 7 as Krunch, so those two turn up twice as often as the rest.
- The race looks like any other, with "GET READY", the place number and the course map.
- A, B, L, R, Start or Select ends the demo and returns to the title screen.

[Farm Attract](Farm_Attract.md), in spite of its name, has no part in it.

## Rare's logo

The routine that draws Rare's logo is called `plot_e3_stuff`. It also sets up a second small logo, the **E3** show logo (`e3`), but never draws it, most likely a leftover from the game's showing at E3 2001.

## Course lists

After the character select, the newer front-end lists what the mode offers under a heading: "SELECT WORLD" (Racing and Clock Race), "SELECT STORY", "SELECT DOGFIGHT" or "SELECT BATTLE". Beside the list, a framed box shows the highlighted entry's picture (see [Course list](Course_list.md); most courses have only a question-mark placeholder), its difficulty label and an award coin.

The difficulty labels are NOVICE, PRO PILOT, VETERAN, ACE and MASTER, given by position in the list, so the five Racing worlds run from NOVICE to MASTER. In Clock Race every course shows NOVICE.

The coin is always the thumbs-up "hand" coin, a hand on blue with a silver rim. The build has six more, which look like a set of awards for a course's best result, but the function that should give a course's award is an empty stub:

| Coin | Design |
|---|---|
| Question mark | a question mark over a sky scene, with a silver rim |
| Gold, silver, bronze | a cup in that metal, on red, green and blue |
| Two scrolls | a scroll with the number 4 or 5, on red |

Three cups and scrolls numbered 4 and 5 make five places, with the question mark presumably for a course not yet played.

**Backdrops.** Each mode's list has a backdrop of its own:

| Mode | Backdrop | Graphic |
|---|---|---|
| Racing | a hangar, with a plane with a striped nose and a blackboard on an easel | `background_hanger` |
| Stories | a desk with books, scrolls, a candle, a quill, a magnifying glass and photographs | `background_study` |
| Dog Fights | planes fighting over green hills and mountains | `background_dogfight` |
| Battle | a beach with a "START" banner between two palms | `background_tournament_small` |
| Clock Race | clock faces, pocket watches and chequered flags over a chequered floor | `background_time` |

**The list font has no digits.** Names that end in a number lose it: "BEACH RACE 2" is listed as BEACH RACE, and "LAKE RACE 1" and "LAKE RACE 2" are both LAKE RACE. Most of the names affected are the placeholders in [Clock Race](Clock_Race.md)'s list, but the Battle list has one too: [Ghost Grasp 2](Ghost_Grasp_2.md) is listed as GHOST GRASP.

## Course overview

Picking a course from a list doesn't start play at once. The game first loads the course as an **overview**: a camera tours it along a path of its own while the course's name stands across the bottom of the screen in the big font. The tour repeats until a button is pressed: A or Start begins play, and B goes back to the list.

The tour is a list of camera stops, each a position and two angles, kept as the sixth list in the course's route data, normally after the five computer racers' routes. It ends with its first three stops again, so that the tour joins up, and the game reads three more stops than the list's count says. Only six courses have one:

| Course | Stops (before the repeats) |
|---|---|
| [Bounty Beach](Bounty_Beach.md) | 13 |
| [Magma Mainland](Magma_Mainland.md) | 12 |
| [Frosty Lake](Frosty_Lake.md) | 11 |
| [Chicken Chase](Chicken_Chase.md) | 11 |
| [Farm Attract](Farm_Attract.md) | 14 |
| [Whisper Woods](Whisper_Woods.md) | 12 |

Whisper Woods is in none of the lists, so its tour is never shown. [Farm Attract](Farm_Attract.md)'s is the one tour shown without the course's name.

**Every other course's overview is broken.** The game never checks that a course has a tour. Where the route data has fewer than six lists, the place in its header that would point to the sixth is part of the first route instead (its number of points, or a coordinate of its first point), and the game follows that number to whatever data lies there and reads it as camera stops. The stops go into a list with room for 32. Tested on the original build, the 32 courses the menus can start divide like this:

| What happens | Courses |
|---|---|
| A real overview (5) | Bounty Beach, Magma Mainland, Frosty Lake, Chicken Chase, Farm Attract |
| A nonsense overview (11): the camera moves between meaningless positions and angles until A or Start begins play, which then starts normally | [Beach Barricade](Beach_Barricade.md), [Hair Raising Rescue](Hair_Raising_Rescue.md), [Peaceful Passage](Peaceful_Passage.md), [Cranky Panky](Cranky_Panky.md), [Jet Set Jungle](Jet_Set_Jungle.md), [Swamp Race 2](Swamp_Race_2.md), [Lake Race 2](Lake_Race_2.md), [Farm Race 2](Farm_Race_2.md), [Dawn Duel](Dawn_Duel.md), [Swamp Showdown](Swamp_Showdown.md), [Hatch Match](Hatch_Match.md) |
| The game hangs (16): more than 32 stops are read, and the extra ones overwrite the game's own memory | [Beach Race 2](Beach_Race_2.md), [Swoop Swamp](Swoop_Swamp.md), [Jungle Race 2](Jungle_Race_2.md), [Haunted Race 2](Haunted_Race_2.md), [Lake Race 1](Lake_Race_1.md), [Lava Race 2](Lava_Race_2.md), [Crackpot Keep](Crackpot_Keep.md), [Vulture Valley](Vulture_Valley.md), [Keep Race 2](Keep_Race_2.md), [Desert Race 2](Desert_Race_2.md), [Snow Race 2](Snow_Race_2.md), [Classic Dogfight (Jungle 01)](Classic_Dogfight_(Jungle_01).md), [Classic Variation](Classic_Variation.md), [Focal Feud](Focal_Feud.md), [Ghost Grasp 2](Ghost_Grasp_2.md), [Wasteland Wipe Out](Wasteland_Wipe_Out.md) |

Hatch Match is the odd one of the middle group: it reads 183 stops, far more than the list holds, yet in a test the game carried on. The other ten read between 3 and 23 stops.

[Beach Barricade](Beach_Barricade.md) shows what a nonsense overview looks like. Its route data has one route, whose first point has the coordinate 768. Taken as a place to look, that lands in the middle of Magma Mainland's racing routes, which come next in the ROM, and 23 stops are read from them. The camera moves through sea drawn as bands of stripes, a flat blue screen and sky with no ground, with a real view of the islands now and then.

## Options screen

"CHOOSE CONTROL METHOD" offers D-PAD and TILT MOTION. Its backdrop is a beach with a banner reading "START" strung between two palms (`tournament_background`), so START shows through behind the menu text. The same backdrop is loaded by an older level-select screen that is never used (below).

## The older screens

Before the C front-end's lists, the assembly front-end had screens of its own for choosing a course. Their code and text are still in the ROM, but nothing reaches them: the steps that led to them now lead to the newer lists.

**Level select** (`title_levsel.s`). Under the heading "SELECT LEVEL" it lists five courses in two groups, and then goes on to the control-method screen:

| Group | Name | Starts |
|---|---|---|
| Free Fly | ICY OUTPOST | level 9, now the arena [Dawn Duel](Dawn_Duel.md) |
| Pylon Racing | BOUNTY BEACH | level 1, [Bounty Beach](Bounty_Beach.md) |
| Pylon Racing | FROSTY LAKE | level 8, [Frosty Lake](Frosty_Lake.md) |
| Pylon Racing | MAGMA MAINLAND | level 5, [Magma Mainland](Magma_Mainland.md) |
| Pylon Racing | CRISS-CROSS COVE | level 2, now [Beach Race 2](Beach_Race_2.md) |

Two of the names are found nowhere else in the build. Icy Outpost is the snow course that became a dogfight arena, and Criss-Cross Cove is the second beach course, whose pylons do lay out a figure of eight; in the newer menus it has only the placeholder name "BEACH RACE 2".

**Dog Fights and Battle select** (`title_dogfight.s`). Six icons in two rows of three, with names for two dogfights (Deadly Dogfight, Focal Feud) and three battles (Base Battle, Swamp Showdown, Hatch Match) and question marks for the rest. See [Dog Fights](Dog_Fights.md).

## Pause menu

In a race, START opens "PAUSE OPTIONS": CONTINUE, RESTART and QUIT. QUIT leaves for the front-end.

## Japanese text

The menus were written to be translated. The course names come in two sets, chosen by a `language` setting, and the menu code has Japanese versions of its fonts. In this build `language` is fixed at 0 (English), and the second set gives Japanese names for only five courses, with the English names everywhere else:

| Course | Japanese name |
|---|---|
| [Bounty Beach](Bounty_Beach.md) | ?くわくビーチ (the first character is blank in the font; most likely わくわくビーチ, *Wakuwaku Bīchi*) |
| [Magma Mainland](Magma_Mainland.md) | マグマだいち (*Maguma Daichi*) |
| [Frosty Lake](Frosty_Lake.md) | ひえびえレイク (*Hiebie Reiku*) |
| [Chicken Chase](Chicken_Chase.md) | チキンチェイス (*Chikin Cheisu*) |
| [Whisper Woods](Whisper_Woods.md) | ささやきのもり (*Sasayaki no Mori*) |

These are five of the six finished races. The Options screen's Japanese calibration prompt (`jap_warning`) is also in the ROM, unused.

## The finished boot sequence

The Nintendo logo screen, the Rare logo screen with planes flying over it, and a four-part intro animation are all in the ROM, but nothing calls them. See [Unused content](Unused_content.md).

## See also

- [Character select](Character_select.md)
- [Debug menu](Debug_menu.md)

---
*Categories: Menus* · [Home](Home.md)
