# Debug menu

The **debug menu** is what the 2001 build boots into: a plain text menu (`menu.c`) for starting any course directly, in place of the logos and title screen the finished game would have shown first. The front-end, with its title screen and mode menus, is reached only by starting a race here and choosing QUIT from the pause menu.

## Rows

| Row | Values | What it sets |
|---|---|---|
| **Level** | 40 course names, written as the developers' internal names: "Beach 00" to "Beach 03", "Lava 00" to "Lava 02", "Snow 00" to "Snow 03", "Keep 00" to "Keep 03", "Lake 00" to "Lake 03", "Farm 00" to "Farm 04", "Haunted 00" to "Haunted 03", "Jungle 00" to "Jungle 03", "Swamp 00" to "Swamp 03", "Desert 00" to "Desert 03" | the course to start |
| **Player** | a number from 0 to 5 | the pilot: 0 Cranky Kong, 1 Diddy Kong, 2 Krunch, 3 K. Rool, 4 Dixie Kong, 5 Donkey Kong |
| **Blend** | Off, Alpha, Up, Down | a setting kept in two bits of the game's global flags |

Up and Down move between the rows, A steps the current row's value forward and B steps it back, wrapping round at either end. START begins the chosen course.

## Notes

- The Level list doesn't follow the level numbers. A separate table maps each entry to its level, and it puts the Haunted courses (levels 30–33) before Jungle (34–37) and Swamp (26–29). The debug names don't match the menus' course names either: see the [Course list](Course_list.md) for both.
- One course can't be picked: **level 25**, [Farm Attract](Farm_Attract.md), has no entry. "Farm 04" is level 24.
- Player 5 picks Donkey Kong, but a race takes the character number modulo 5, so he flies as Cranky Kong ([Donkey Kong](Donkey_Kong.md)).
- Blend's four names match the Game Boy Advance's colour-blending modes (alpha blending, brightening, darkening). The game uses those same two bits of its global flags for its own race state, so it isn't clear the setting still does anything once a race is running.

## See also

- [Course list](Course_list.md)
- [Title screen and menus](Title_screen_and_menus.md)

---
*Categories: Menus · Debug* · [Home](Home.md)
