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

The routine that draws Rare's logo is called `plot_e3_stuff`. It also sets up a second small logo, the **E3** show logo (`e3`), but never draws it, most likely a leftover from the game's showing at E3 2001.

## Course lists

After the character select, the newer front-end lists what the mode offers under a heading: "SELECT WORLD" (Racing and Clock Race), "SELECT STORY", "SELECT DOGFIGHT" or "SELECT BATTLE". Beside the list, a framed box shows the highlighted entry's picture (see [Course list](Course_list.md); most courses have only a question-mark placeholder), its difficulty label and an award coin.

The difficulty labels are NOVICE, PRO PILOT, VETERAN, ACE and MASTER, given by position in the list, so the five Racing worlds run from NOVICE to MASTER. In Clock Race every course shows NOVICE.

The coin is always the thumbs-up "hand" coin. The build also has a question-mark coin, gold, silver and bronze coins and two "scroll" coins, presumably for best results, but the function that should give a course's award is an empty stub.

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
