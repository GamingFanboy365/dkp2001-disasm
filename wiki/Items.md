# Items

Racers pick up **items** from item balloons over the courses and use them with B. A racer carries up to three; holding B for a little over a second cycles through them, and a short press uses the one in front. The HUD shows the front item's icon.

The build's icons are named `wpn_` followed by the first two letters of each word of the item's name; only two full names appear in the code, **Grip Grab** and **Clasp Grasp**.

## The items

| # | Icon | Looks like | What it does in the build |
|---|---|---|---|
| 1 | `wpn_pepo` | a peanut marked "5" | a burst of 5 shots straight ahead |
| 2 | `wpn_wash` | a peanut marked "10" | a burst of 10 shots straight ahead |
| 3 | `wpn_memi` | a watermelon | drops a melon where the plane is (`melon`), a hazard others can fly into |
| 4 | `wpn_mame` | a fruit bomb with a trail of sparks | launches a `mango` in the plane's direction of flight |
| 5 | `wpn_hoba` | a green rocket | fires a rocket that can hit another plane |
| 6 | `wpn_chba` | a red rocket | fires a `chain_rocket`, a second rocket type with its own code |
| 7 | `wpn_bubo` | a green twin-exhaust booster | a speed boost |
| 8 | `wpn_babl` | a red twin-exhaust booster | a longer speed boost |
| 9 | `wpn_grgr` | a green magnet | **Grip Grab**: launches a grabbing object from the plane, with a looping pulse sound |
| 10 | `wpn_clgr` | a red magnet | **Clasp Grasp**: launches the very same object as Grip Grab. The build does have a separate Clasp Grasp object (`weapon_clasp_grasp`), but its functions are empty stubs and nothing creates it. |
| 11 | `wpn_baba` | a blue burst | nothing |
| 12 | `wpn_sisc` | a red burst | nothing |
| 13 | (`wpn_chance`, a question mark) | | nothing; the HUD shows the pilot's special icon instead |
| 14 | | | nothing; the HUD shows the pilot's special icon |

The green and red versions of the rockets, boosters and magnets pair up as weak and strong, much as *Diddy Kong Racing*'s balloon items levelled up.

**The grab's sound can get stuck.** A launched grab plays a looping pulse until it ends, and stops the sound itself when it ends the usual way. It doesn't when it gives up after about ten seconds of chasing a plane it can't reach, or when the race is left while it is still out: the pulse then plays on, over the rest of the race or over the title screen, until another race starts.

## Being hit

Every weapon that hits a plane does the same thing to it. A plane struck by a shot, a rocket of either kind, a melon or a mango is thrown into a tumble, with a burst of stars and a cry from its pilot. A plane that is already tumbling can't be hit by shots until it recovers. Nothing is counted: the build has no damage and no score for hits, which is one reason its [Dog Fights](Dog_Fights.md) have no rules.

## Where items come from

Items come from pickups floating over the course, of four kinds (object types 27–30):

| Pickup | Gives | Placed |
|---|---|---|
| a blue balloon with a "?" | a random item from 1 to 10 | 82, on eleven courses |
| a red ball marked "DK" | item 13, a special item | one on each of the six finished races |
| a green ball with a face (`chance`) | item 14, a special item | 11, on seven courses |
| nothing visible (no graphic) | nothing | never placed |

A pickup comes back about 1.4 seconds after it's taken.

## Special items

Items 13 and 14 are the pilots' **special items**. Each pilot has an icon for one, and the HUD shows it when the item is in front, but using it does nothing in this build.

| Pilot | Icon | Shows |
|---|---|---|
| [Cranky Kong](Cranky_Kong.md) | `wpn_bobl` | Cranky's face and a bone |
| [Diddy Kong](Diddy_Kong.md) | `wpn_popi` | Diddy's face, a red-and-white cone and a spark |
| [Krunch](Krunch.md) | `wpn_wiwe` | a "10 TON" weight |
| [K. Rool](K._Rool.md) | `wpn_prpa` | K. Rool with a padlock |
| [Dixie Kong](Dixie_Kong.md) | `wpn_chci` | Dixie's face and a small bird |
| [Donkey Kong](Donkey_Kong.md) | `wpn_boro` | a blank green tile, not yet drawn |

In the build as it stands, most pilots are shown the wrong icon. The icon table has seven entries in the order of the [character select](Character_select.md)'s seven slots (Cranky, the cut pilot's slot, Diddy, Donkey Kong, Krunch, K. Rool, Dixie), where it should follow the game's own numbering of its six pilots. So Diddy gets Cranky's face, Krunch gets Diddy's, K. Rool the blank tile, Dixie the weight and Donkey Kong K. Rool's padlock; only Cranky gets his own. The cut pilot's slot simply repeats Cranky's icon.

## Unused icons

The sprite table also holds item icons no item uses:

- `wpn_chance`: a question mark, presumably for a random item;
- `wpn_blbo`: a pair of googly eyes;
- `wpn_babu`: a whirlwind on a green checkerboard;
- `wpn_swsw`: a plain green tile;
- eight blank placeholders: `wpn_hiha`, `wpn_flfl`, `wpn_lodo`, `wpn_wiwo`, `wpn_crco`, `wpn_shdi`, `wpn_rodr`, `wpn_rere`.

## See also

- [Course objects](Course_objects.md)

---
*Categories: Gameplay · Items* · [Home](Home.md)
