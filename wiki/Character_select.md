# Character select

The **character select** ("SELECT CHARACTER") comes after the mode on the main menu, before the course lists. It belongs to the older of the build's two front-ends, the hand-written assembly one (`title_charsel.s`).

## The screen

The backdrop is a sepia group picture of the cast (`the_gang`) standing in front of a hangar. Moving left and right picks a pilot. The picked pilot is shown in colour by laying a colour cut-out of that figure (`clr_*`) over the sepia one, and a small arrow marked "1", for player one, points at them. No text names the pilots.

Left to right, the screen has seven slots:

| Slot | Cut-out | Figure on the backdrop |
|---|---|---|
| 0 | `clr_cranky` | [Cranky Kong](Cranky_Kong.md) |
| 1 | `clr_red` | [Candy Kong](Candy_Kong.md) (the cut-out is of the cut [Redneck Kong](Redneck_Kong.md)) |
| 2 | `clr_diddy` | [Diddy Kong](Diddy_Kong.md) |
| 3 | `clr_kong` | [Donkey Kong](Donkey_Kong.md) |
| 4 | `clr_krash` | [Krunch](Krunch.md) |
| 5 | `clr_krool` | [K. Rool](K._Rool.md) |
| 6 | `clr_dixie` | [Dixie Kong](Dixie_Kong.md) |

The voice tables give each pilot two clips: one plays as the cursor reaches them and another when they are picked. Cranky says "thank you" when picked and "lovely" when highlighted; Diddy chatters happily and laughs; K. Rool says "yeah" and laughs; Dixie says "wahey" and "yeh"; Krunch and Donkey Kong have one of their happy sounds each. (The names are those of the [sound effects](Sound_effects.md).)

## In the build

The screen doesn't work as intended:

- **Wrong pilots.** The slot number is passed on as the character number, but the rest of the game numbers characters differently (Cranky 0, Diddy 1, Krunch 2, K. Rool 3, Dixie 4, Donkey Kong 5). Only Cranky flies as himself: Diddy flies as Krunch, Krunch as Dixie, K. Rool as Cranky and Dixie as Diddy.
- **Wrong voices.** The two voice tables have six entries, in the order Cranky, Diddy, Donkey Kong, Krunch, K. Rool, Dixie: the order from before slot 1 was added. So from Candy's slot on, each slot plays the next entry along: Candy's plays Diddy's voice, Diddy's plays Donkey Kong's, and so on, and Dixie's reads past the end of the table.
- **Candy and Redneck Kong.** The backdrop was redrawn with Candy Kong in slot 1, but the cut-out there is still the old one of Redneck Kong, the hillbilly pilot dropped in 2001. Neither has a plane or any race data.
- **Donkey Kong out of reach.** Moving right never reaches his slot. Even when he is picked, through the [debug menu](Debug_menu.md), a race flies him as Cranky Kong, although his race sprites are complete.
- **Misplaced highlights.** Every cut-out is drawn 7 pixels right of and 1 pixel below the figure it covers. Cranky's cut-out is an older, hunched pose that doesn't fit his figure at all.

## Leftovers

The same front-end holds the graphics of an earlier, much larger character select, none of which the build uses: a 32-frame rotating plane for each of twelve pilots (`*sel`), "front" portraits of the same cast, and a few one-off pictures, `diddyselect`, `peachselect` and `daisyselect`. The twelve were Diddy, Dixie, Donkey Kong, Funky, Cranky and K. Rool, with Mario, Peach, Bowser, Wario, Toad and Yoshi ([Super Mario characters](Super_Mario_characters.md)). There is also `twit_bunch`, a pencil sketch of a group picture with [Funky Kong](Funky_Kong.md) and his surfboard.

## See also

- [Characters](Characters.md)
- [Title screen and menus](Title_screen_and_menus.md)

---
*Categories: Menus · Characters* · [Home](Home.md)
