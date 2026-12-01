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
| 9 | `wpn_grgr` | a green magnet | **Grip Grab**: launches a grabbing object from the plane |
| 10 | `wpn_clgr` | a red magnet | **Clasp Grasp**: launches the very same object as Grip Grab. The build does have a separate Clasp Grasp object (`weapon_clasp_grasp`), but its functions are empty stubs and nothing creates it. |
| 11 | `wpn_baba` | a blue burst | nothing |
| 12 | `wpn_sisc` | a red burst | nothing |
| 13 | (`wpn_chance`, a question mark) | | nothing; the HUD shows the pilot's special icon instead |
| 14 | | | nothing; the HUD shows the pilot's special icon |

The green and red versions of the rockets, boosters and magnets pair up as weak and strong, much as *Diddy Kong Racing*'s balloon items levelled up.

## Where items come from

Item balloons come in four kinds (object types 27–30). The common kind gives a random item from 1 to 10; one gives nothing; and two give items 13 and 14, the **special items**. Those show a per-pilot icon on the HUD, but using one does nothing. The icons don't match their pilots: Cranky and Diddy both get Cranky's face, Krunch gets Diddy's face, K. Rool a blank green tile, Dixie a "10 TON" weight, Donkey Kong a Kremling with a padlock, and a seventh slot (no pilot) Dixie's face. A balloon comes back about 1.4 seconds after it's taken.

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
