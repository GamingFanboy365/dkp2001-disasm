# Donkey Kong

| | |
|---|---|
| **Character number** | 5 |
| **Race sprite** | `__spr_kongframesshort` |
| **Head icon** | yes, three sizes |
| **Select highlight** | `clr_kong` |
| **Course-menu picture** | `kongsmall` |
| **Voice clips** | `HEY`, `COOL`, `OK`, `YEAH`, `DISGUST1`, `BIGHIT`, `MEDHIT` |
| **Special-item icon** | a blank green tile (`wpn_boro`), not yet drawn; the build's icon table would give him K. Rool's instead ([Items](Items.md)) |
| **Story** | none |

**Donkey Kong** has a complete plane sprite, voice and graphics, but the 2001 build never lets him fly. His graphics are named "kong" and his head icon "donkey".

## In the build

- In the original [character select](Character_select.md) the cursor never reaches him: pressing right stops one slot short.
- Even when chosen (in the [debug menu](Debug_menu.md), "Player 5"), he doesn't fly: the race code works out the pilot as the character number modulo 5, so Donkey Kong (5) becomes Cranky Kong (0). Every other per-character table has a row for him, and his race sprites work.
- Every character's voice table ends with Donkey Kong's `SFX_DK_HEY` as its last entry.

## See also

- [Characters](Characters.md)

---
*Categories: Characters · Pilots* · [Home](Home.md)
