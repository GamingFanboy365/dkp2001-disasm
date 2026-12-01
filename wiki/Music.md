# Music

The 2001 build has **seven pieces of music**, all MIDI-style sequences played by Rare's own sound driver on one shared set of sampled instruments. Their internal names are numbered 001 to 008, with no 007:

| No. | Internal name | Tracks | In the build |
|---|---|---|---|
| 001 | `three_beach_tune_001` | 8 | never played |
| 002 | `three_snow_tune_002` | 6 | never played |
| 003 | `three_lava_tune_003` | 7 | never played |
| 004 | `three_menu_tune_004` | 7 | the front-end theme |
| 005 | `three_bayou_tune_005` | 5 | never played |
| 006 | `three_haunted_tune_006` | 6 | never played |
| 008 | `three_castle_tune_008` | 6 | never played |

The six non-menu tunes are named after course themes: beach, snow, lava, bayou (the swamp courses), haunted and castle (presumably the Keep courses). Nothing of a tune 007 survives, and the jungle, lake, farm and desert themes have no music.

## In the build

- **Races are silent.** The front-end plays the menu theme, and starting a course stops it; nothing starts a course theme, so only sound effects are heard in a race. The six course themes are listed in the driver's song table but never played.
- **Final-lap speed-up.** The HUD code speeds the music up by about 14% when the final lap starts, a feature that can't be heard while nothing is playing.
- The sound driver reports its errors by name through the debugger's print channel (for example, a song with more than 16 tracks or a tune number past the end of the list).

## See also

- [Sound effects](Sound_effects.md)
- [Unused content](Unused_content.md)

---
*Categories: Sound* · [Home](Home.md)
