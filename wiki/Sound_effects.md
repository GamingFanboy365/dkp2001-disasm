# Sound effects

The 2001 build has **105 sound effects**, numbered 0–104. The debug symbols give each one a name (`SFX_...`), so the developers' own descriptions are known. Each pilot has a set of voice clips. The rest are announcer calls, menu sounds, weapons and effects for particular courses.

## Voices

| Pilot | Clips (by name) |
|---|---|
| [Donkey Kong](Donkey_Kong.md) (`DK_`) | HEY, COOL, OK, YEAH, DISGUST1, BIGHIT, MEDHIT |
| [Dixie Kong](Dixie_Kong.md) (`DX_`) | WAHEY, THRILL, YEH, YEAHEAH, MEDHIT, SMLHIT, HUFFY |
| [Diddy Kong](Diddy_Kong.md) (`DDR_`) | WOOHOO, HAHA, HAPPYCHAT1, TRIUMPHANT, BIGHIT, OW, HEY |
| [Krunch](Krunch.md) (`KREM_`, for Kremling) | HAPPY1, HAPPY3, HAHAR, HAHAR2, SAD1, BIGHIT, HEY |
| [K. Rool](K._Rool.md) (`KROOL_`) | YEAH, AHAHA, TRIUMPHANT, ATTACK, FURIOUS2, MEDHIT, SMLHIT |
| [Cranky Kong](Cranky_Kong.md) (`CRANKY_`) | HIT, ANGRY, ANNOYED, THANKYOU, LOVELY, HAPPY3, HAPPY4 |

In a race, each pilot has seven voice slots: one for picking up an item, three happy clips, one for being hit and two more for random hits. Cranky's three happy clips are all ANNOYED, and all three of Krunch's hit clips are BIGHIT. The [character select](Character_select.md) and the course menus play two more clips per pilot.

## Other effects

| Group | Names |
|---|---|
| Announcer | GET_READY, GO, LAP2, FINAL_LAP, FINISH |
| Race | BANANA_COLLECT, STAR_COLLECT, NEW_LAP, MISS, POSGAIN_LOSS, PWRUP, CREATE_PWRUP, SPEED_BOOST3, BLAST_BOOST |
| Menus | MENU_FWD, MENU_BCKWD |
| Planes | PLANE_SWOOP, PLANE_LOOP, PLANE_SPUTTER |
| Weapons | SHOOT1–3, FIRE, MELON_DROP, MELON_MINE_SPLAT, PULSE6, CMDY_IMPACT, FRAZZLE, CHAIN_RATTLE, LOCK_CLUNK |
| Farm | CHICKEN_HIT2, CHICKEN_CLUCK2A/B, BUNNY_LAUGH, BUNNY_HIT, VEG_POPUP, VEG_FLUTTER_DROP, FARM_TREE_HIT, EGG_SET, EGGSPLODE, EGG_LAND_CRINKLE, EGG_SWIPE, EGG_SAFE |
| Haunted | GHOSTIE_MOVE, GHOSTIE_HIT, GHOST_FLEXI, EVIL_LAUGH, HAPPYSOUL_WEE, HAPPYSOUL_HELP, HAPPYSOUL_THANKYOU, BONES, BONE_BUMP_FAST, PUMPKIN_POPUP, PUMPKIN_DROP |
| Scenery | TREE_WOBBLE, TREE_LAUGH3A/B/C, MSHROOM_HIT, LIGHT_ON_OFF, BOUNCE, CHEW |
| Placeholder | UNUSED (number 78) |

## Sounds no code plays

49 of the 105 effects are named somewhere in the build's code or sound tables. The other **56 are never played**:

- every **farm sound** (chickens, bunnies, vegetables, the farm tree, eggs), although [Chicken Chase](Chicken_Chase.md)'s chickens, rabbits and vegetables and [Hatch Match](Hatch_Match.md)'s eggs have code;
- the **happy souls'** "wee", "help" and "thank you", although [Hair Raising Rescue](Hair_Raising_Rescue.md)'s happy souls have code, and the ghosts' own sounds (only EVIL_LAUGH, from [Whisper Woods](Whisper_Woods.md)' ghosts, is used);
- **pumpkin**, **bone**, **tree** (a wobble and three laughs), **mushroom** and **light switch** sounds for objects the build doesn't have: compare the unused pumpkin and skull sprites ([Unused content](Unused_content.md));
- race and weapon sounds: NEW_LAP, POSGAIN_LOSS, PWRUP, CREATE_PWRUP, BLAST_BOOST, SHOOT1, FIRE, CMDY_IMPACT, FRAZZLE, CHAIN_RATTLE, LOCK_CLUNK, PLANE_LOOP, PLANE_SPUTTER, BOUNCE, CHEW and the placeholder UNUSED;
- eleven voice clips: DK_OK, DK_DISGUST1, DX_YEAHEAH, DDR_TRIUMPHANT, DDR_BIGHIT, KREM_HAHAR2, KREM_SAD1, KREM_HEY, KROOL_ATTACK, CRANKY_HAPPY3 and CRANKY_HAPPY4.

All five announcer calls are played: GET_READY and GO with their graphics at the start, LAP2 and FINAL_LAP as the laps turn over, and FINISH at the end.

Two of the 49, KROOL_FURIOUS2 and SHOOT2, are played only by the unused Rare logo screen, so they are never heard either.

Boosters play SPEED_BOOST3. STAR_COLLECT belongs to the two star objects that no course places, the turbo star and the bonus item ([Course objects](Course_objects.md)).

## See also

- [Music](Music.md)

---
*Categories: Sound* · [Home](Home.md)
