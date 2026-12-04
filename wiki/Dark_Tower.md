# Dark Tower

*Dark Tower* is a story task in the 2001 build of [Diddy Kong Pilot](Diddy_Kong_Pilot_(2001_build).md).

| | |
|---|---|
| **Level number** | 12 |
| **Internal name** | `keep_00` |
| **Debug menu entry** | Keep 00 |
| **Theme** | Keep |
| **Menu slot** | S2-4: course 4 of [Back to the Light](Back_to_the_Light.md) |
| **Ground** | drawn map (269 different metatiles) |
| **Start positions** | 1 |
| **HUD course map** | a blank placeholder |
| **Menu picture** | `krools_darktower` |

## Overview

Dark Tower has a drawn map with 1 start position and a one-point stub route.

Objects placed on it:

- 4 flames (`KEEP_FLAME`), 4 K power points (`KEEP_K_POWERPOINT`), 4 K switches (`KEEP_K_SWITCH`), 8 K missiles (`KEEP_K_MISSILE`), 1 K mecha-head (`KEEP_K_MECHAHEAD`) and 4 pillars (`KEEP_PILLAR`): placed, but the build never creates them ([Object types](Object_types.md))

## Notes

- The last task of [Back to the Light](Back_to_the_Light.md). The arena is a square machine-like courtyard: circuit-board plating, red cables running to a large central machine, hazard-striped pads and a ring of stone path. Its 25 objects sit on spots drawn for them, but none of their types has code, so the game doesn't even create them.
- The developers' names for those objects say what the task was to be: a `KEEP_K_MECHAHEAD` at the centre, with four `KEEP_K_POWERPOINT`s, four `KEEP_K_SWITCH`es, eight `KEEP_K_MISSILE`s, four `KEEP_FLAME`s and four `KEEP_PILLAR`s around it. Going by them, it was a fight against a mechanical head of K. Rool ([Object types](Object_types.md)).
- Its menu picture's asset is named `krools_darktower` ("K. Rool's Dark Tower").

- Started from the front-end menus (rather than the debug menu), the original build often hangs here: the front-end start plays a camera fly-in read from the course's routes, and this course has no fly-in path.

## Navigation

| Previous | Back to the Light | Next |
|---|---|---|
| [Swamp Swoop](Swamp_Swoop.md) | [Back to the Light](Back_to_the_Light.md) | — |

## See also

- [Course list](Course_list.md)

---
*Categories: Courses · Keep courses · Back to the Light* · [Home](Home.md)
