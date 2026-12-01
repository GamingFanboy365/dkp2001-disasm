# Clock Race

**Clock Race** is the fifth mode on the main menu. Its "SELECT WORLD" list holds every Racing world and every story, and each can be opened to pick any of its four courses, so it is the menus' only way to reach most courses (the [debug menu](Debug_menu.md) reaches all but one).

Each course shows its menu picture (most use a question-mark placeholder; see the [Course list](Course_list.md)), a pilot picture, and a coin for the player's best result.

## In the build

- The difficulty label shows **NOVICE** on every course: the code prints the first of the five labels regardless of the world.
- The coin is always the thumbs-up "hand" coin. The build also has a question-mark coin, gold, silver and bronze coins and two "scroll" coins for the awards, but the function that should return a course's award is a stub.
- There is no clock: races show no timer. (The build can draw a minutes-and-seconds timer, but only the happy-soul counter of Hair Raising Rescue and Ghost Grasp 2 uses it.)
- Courses with no camera fly-in path often hang the original build when started from here.

---
*Categories: Modes* · [Home](Home.md)
