# Dog Fights

**Dog Fights** is the third mode on the main menu ("SELECT DOGFIGHT"). It lists four arenas:

| # | Arena | Slot | Level |
|---|---|---|---|
| 1 | [Classic Dogfight (Jungle 01)](Classic_Dogfight_(Jungle_01).md) | D-1 | 35 |
| 2 | [Dawn Duel](Dawn_Duel.md) | D-2 | 9 |
| 3 | [Classic Variation](Classic_Variation.md) | D-3 | 13 |
| 4 | [Focal Feud](Focal_Feud.md) | D-4 | 17 |

## The arenas

| Arena | Ground | Start positions | Placed on it | Menu picture |
|---|---|---|---|---|
| [Classic Dogfight (Jungle 01)](Classic_Dogfight_(Jungle_01).md) | a ruined temple courtyard | 1 | nothing | K. Rool flying through jungle ruins |
| [Dawn Duel](Dawn_Duel.md) | snow around a three-lobed lake | 4, in a row, numbered for four planes | 11 trees; 3 gun upgrades, each between two trees | Diddy flying over K. Rool's and Krunch's crashed planes |
| [Classic Variation](Classic_Variation.md) | a keep courtyard with water channels | 4, one at the middle of each edge, none assigned | nothing | question mark |
| [Focal Feud](Focal_Feud.md) | a green island with a river and a bridge | 4, one in each corner, none assigned | 5 nest points, 4 trees, a tide | Donkey Kong under fire from three planes |

Only Dawn Duel is set up for four planes. On Classic Variation and Focal Feud all four start positions carry the player's number, so the three computer planes get none and begin at the map's edge. Gun upgrades and nest points are types with no code ([Object types](Object_types.md)), so nothing an arena places beyond scenery ever appears.

## In the build

The build has no dogfight rules. Picking an arena starts an ordinary race there, with "GET READY", a place indicator and the pylon counter; with no start hoop or pylons it never ends. None of the arenas has a camera tour for the menus' [overview](Title_screen_and_menus.md#course-overview): started from the menus, three of them hang the original build, and Dawn Duel shows a nonsense tour and then starts normally. Only Dawn Duel has routes for computer planes (five 18-point routes, all the same lap around its lake); the others have only the three-point stub route of the unfinished courses.

The arenas' labels follow the same difficulty tiers as the Racing worlds (NOVICE, PRO PILOT, VETERAN, ACE).

**Nothing can be fired.** A plane has no gun of its own. The fire button only uses [items](Items.md), and does nothing while none is carried. Items come from pickups, and not one of the four arenas has a pickup on it. So in a dogfight, as the build stands, no plane can shoot at another. The only things on any arena to do with guns are Dawn Duel's three gun upgrades, and those never appear.

**What planes can do to each other** is in the game all the same, and works on the races, where item balloons are placed:

- Two planes that touch are pushed apart, and the bump cuts a plane's speed to a quarter.
- A plane hit by a shot, a rocket, a melon or a mango is thrown into a tumble, with a burst of stars and a cry from its pilot.

Nothing counts either of them. There is no damage, no score and no way to be shot down.

**The computer planes** give the player little to fight. On Dawn Duel they have start positions and a lap, and keep circling the lake. On the other three arenas they have neither. They begin in a heap at the left-hand edge of the map and scatter along the stub route, and in a test run all three had come down and stopped within about forty seconds, one inside the arena and two beyond its edge. They never took off again.

## The older Dog Fights screen

The older, assembly-language front-end still has its own screen for this mode (`title_dogfight.s`), which nothing reaches any more: the mode menu's "go to dogfight mode" step now leads to the character select and the newer lists. The screen served both Dog Fights and [Battle](Battle.md). It shows six square icons in two rows of three over the character select's backdrop, with the highlighted one's name in the big font, and its text table has six names for each mode:

| | Dog Fights | Icon | Battle | Icon |
|---|---|---|---|---|
| 1 | DEADLY DOGFIGHT | a pilot in a red flying helmet and goggles, in a yellow plane, with planes silhouetted against the clouds | BASE BATTLE | a green cannon firing up at two planes |
| 2 | FOCAL FEUD | a plane's black silhouette in the middle of a red and white target | SWAMP SHOWDOWN | the swamp's red, pop-eyed target beast, with planes silhouetted in the sky |
| 3 | *(placeholder)* | question mark | HATCH MATCH | three coloured eggs in a nest |
| 4–6 | *(placeholder)* | question mark | *(placeholder)* | question mark |

So when that screen was made, six dogfights and six battles were planned and only two and three had been named. Focal Feud, Swamp Showdown and Hatch Match are still in the menus. "Deadly Dogfight" and "Base Battle" are in no other list; the menus' first dogfight is called Classic Dogfight.

Choosing anything on the old screen starts level 3 (a placeholder: every icon leads to the same course).

---
*Categories: Modes* · [Home](Home.md)
