# Stories

**Stories** is the second mode on the main menu ("SELECT STORY"). Each story is a chain of four tasks for one pilot, set on courses with their own objects, and was meant to be told between tasks with pictures and text.

| Story | Pilot | Tasks |
|---|---|---|
| [King of Kongs](King_of_Kongs.md) | [Diddy Kong](Diddy_Kong.md) | Beach Barricade, Hair Raising Rescue, Peaceful Passage, Cranky Panky |
| [Back to the Light](Back_to_the_Light.md) | [Dixie Kong](Dixie_Kong.md) | Grub Grab, Farm Feud, Swamp Swoop, Dark Tower |
| [K. Rool's Gold](K._Rool's_Gold.md) | [K. Rool](K._Rool.md) | Classic Dogfight, Fly Like the Wind, Snowball Snapshot, Flawed Genie'us |

## In the build

- Picking a story just starts its first task's course, like a race. None of the three first tasks has rules.
- The list's cursor is a pilot's plane, as in the other lists, but here it changes to the highlighted story's pilot, and a sound for that pilot plays as it changes. In the original build the pilot is the wrong one (see below), so King of Kongs has Krunch's plane for a cursor. No story has a picture of its own: the box beside the list shows the question mark.
- [Beach Barricade](Beach_Barricade.md), the only task the menu of the original build can start, opens on a nonsense [overview](Title_screen_and_menus.md#course-overview): the course has no camera tour, and the game reads one out of another course's routes.
- Each story's pilot is stored in the character select's slot order, but the race code reads it as a character number, so the stories fly the wrong pilots: King of Kongs flies Krunch, K. Rool's Gold flies Cranky Kong, and Back to the Light's value is past the end of the character tables. Highlighting Back to the Light hangs the game, so K. Rool's Gold, below it in the list, can't be reached either.
- The storytelling itself is in an older, assembly-language part of the front-end that nothing calls: a story map with a path between places, cut-scene pictures and paged text. Only K. Rool's Gold has its story data and text. The map's pieces include a beach and a keep that grow into view, a haunted wood and a genie's lamp.
- The menu has no step from one task to the next: picking a story always starts its first task. The other tasks can be started only from [Clock Race](Clock_Race.md), whose last three pages are the three stories (in the original build only King of Kongs' page can be reached), or from the debug menu.
- Six of the twelve tasks have a menu picture of their own: three of King of Kongs', two of Back to the Light's and one of K. Rool's Gold's.
- Of the twelve tasks, five are [placeholder courses](Placeholder_courses.md). [Hair Raising Rescue](Hair_Raising_Rescue.md), King of Kongs' second task, is the one task that plays: its souls, magic well, [soul eater](Soul_eater.md), scores and clock all work, though it ends without declaring a winner. The other tasks' objects are stubs or have no code.

---
*Categories: Modes · Stories* · [Home](Home.md)
