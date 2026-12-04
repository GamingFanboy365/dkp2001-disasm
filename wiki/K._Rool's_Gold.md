# K. Rool's Gold

**K. Rool's Gold** is the third story in the [Stories](Stories.md) mode, flown by [K. Rool](K._Rool.md). Its slot code is S3. It is the only story whose text and cut scenes are in the build.

| # | Task | Slot | Ground |
|---|---|---|---|
| 1 | [Classic Dogfight](Classic_Dogfight.md) | S3-1 | drawn |
| 2 | [Fly Like the Wind](Fly_Like_the_Wind.md) | S3-2 | placeholder |
| 3 | [Snowball Snapshot](Snowball_Snapshot.md) | S3-3 | placeholder |
| 4 | [Flawed Genie'us](Flawed_Genie'us.md) | S3-4 | placeholder |

## Story

*(A summary in our own words. The full text, about 2,200 words over 101 pages, is in the ROM; `tools/story_text.py` prints it from your own copy.)*

Flying low over the treetops in search of mischief, K. Rool comes upon the ruins of an ancient temple. He lands and explores it by torchlight, and deep inside finds a stone tablet painted with symbols. He reads it as a map to Eldorado, the legendary City of Gold. Following its trail, he searches the world over without success, until he spots a tiny island with a huge gate on its far side. He lands by the gate, and four small figures come to meet him: the [Guardians of the Gate](Guardians_of_the_Gate.md), Nikiki, Nakaka, Nukuku and Nokoko. Each sets him a test; winning a test earns one of the magic stones that open the doors. The first test sends him to collect four keys among mines in [Crackpot Keep](Crackpot_Keep.md). When all four stones are won, the doors open on a sea of gold.

## The four tests

Each Guardian sets one test, names the place it happens, and has three tips for when K. Rool comes back beaten. Put in our own words:

| # | Guardian | Stone | Place named | The test | Tips after a failure |
|---|---|---|---|---|---|
| 1 | Nikiki (red) | Fire Stone | [Crackpot Keep](Crackpot_Keep.md) | The stone is locked under a grille in the middle of the keep. Collect four keys before time runs out, steering clear of the mines around them. | Only the light-coloured mines can be shot. With boosters, the outside is safer. The map shows where the next key will rise. |
| 2 | Nakaka (green) | Earth Stone | [Whisper Woods](Whisper_Woods.md) | The "Keepers of the Stone" live in the woods and are being attacked by Giant Ghosts. Land to pick the Keepers up, and rescue them all. | The map shows who to rescue next. A shot stuns a ghost. Three Keepers can be carried at once. |
| 3 | Nukuku (blue) | Ice Stone | "Crystal Coast" | The Guardians' allies guard the prize. Destroy them all to learn where it really is. | Stay low and use cover. Many snow mounds hide power-ups. Use boosters to get behind opponents. |
| 4 | Nokoko (yellow) | Sun Stone | [Bounty Beach](Bounty_Beach.md) | Beat Nokoko's friend, "the Ultimate Magic Man": find the real lamp and shoot it, or be smashed into the ground, and keep away from the "magic stacks", which affect the plane. | Look closely at the lamps' colours. Shoot huts for extras. There is more time to score around the back of the lamps, and boosters help. |

Each stone, once won, is raised by its Guardian on a podium whose front panel shows his colour. No course in the build is called Crystal Coast.

## The story's map

Before each test the story shows a map on a scrap of parchment at the top right of the screen, above the Guardian's words. It has four places, all there from the start as small pictures, and each one swells to a large picture as its test is given:

1. a grey **keep** (`keep_grow`)
2. a bare **haunted tree** with a red mouth (`haunted_woods_02`)
3. a **palm-tree island** (`beach_grow`)
4. a golden **genie's lamp** (`genie_lamp_anim`)

A dashed red line creeps from each place to the next: straight across from the keep to the tree, down to the island, then across to the lamp. The island and the lamp are unfinished: each sits in a solid blue box, where the other two have clear surroundings.

The map can't be seen in the original build, where nothing starts the story. With the fix patch, which plays the story up to its first test, the map appears there with the keep grown.

## Three plans

The build holds three versions of where the four tests happen, and they don't agree:

| # | The story's map | The story's text | The Stories menu |
|---|---|---|---|
| 1 | a keep | Crackpot Keep: keys and mines | [Classic Dogfight](Classic_Dogfight.md), a lava course |
| 2 | a haunted tree | Whisper Woods: rescue the Keepers | [Fly Like the Wind](Fly_Like_the_Wind.md), a desert course |
| 3 | a palm-tree island | "Crystal Coast": destroy the allies, among snow mounds | [Snowball Snapshot](Snowball_Snapshot.md), a snow course |
| 4 | a genie's lamp | Bounty Beach: the Magic Man's lamps | [Flawed Genie'us](Flawed_Genie'us.md), a beach course |

The map and the text agree on the first, second and fourth, and the menu agrees with the text on the last two. For the first two tests the menu goes its own way, and its four courses are a lava, a desert, a snow and a beach course in that order, which matches the Fire, Earth, Ice and Sun Stones. Which of the three came first isn't recorded.

## What exists for each test

None of the four tests can be played, but pieces of each are in the build.

- **Keys and mines.** The developers' names for three object types read like this test's parts list: `KEEP_MINE`, `KEEP_GRILL` and `KEEP_KEYHOLE`. Only the mine has code and a graphic: a grey ball with angry red eyes that sprouts blue spikes. After a short wait it rises 20 units out of the ground and stays there, and nothing happens when a plane touches it. No course places one. There are two mine palettes, which fits the tip about light-coloured mines, but the second (`mine2`) is used by nothing and doesn't fit the mine's drawing. Crackpot Keep itself is a placeholder ([Crackpot Keep](Crackpot_Keep.md)).
- **Rescue in the woods.** [Whisper Woods](Whisper_Woods.md) is a finished race with five ghosts on it, but has no rescue. The one story task that works, [Hair Raising Rescue](Hair_Raising_Rescue.md) in another story, plays much like this test's description: the player gathers happy souls, carries several at once, and a hostile ghost goes after the same souls.
- **Destroying the allies.** [Classic Dogfight](Classic_Dogfight.md), the menu's first course, is laid out for a fight of this kind, with four start positions, four gun upgrades and a prize point on an island of its own, though it is a lava course and not a snowy one. [Snowball Snapshot](Snowball_Snapshot.md), the menu's snow course, is a placeholder. The igloo, a domed hut of ice blocks that no course places, is the nearest thing in the build to a snow mound ([Object types](Object_types.md)).
- **The Magic Man's lamps.** The lamp on the story's map is the only lamp in the build, and the genie on the story's backdrop the only genie: no lamp, genie or "magic stack" exists as a course object. The huts do: [Bounty Beach](Bounty_Beach.md) has a hut placed on it, the hut's code notices when it is shot, and there is an animation called `hut_shot` (the hut squashing and stretching), but the code that would follow the shot was left out, and the build never creates the huts anyway ([Object types](Object_types.md)).

## In the build

- The text is in the old front-end's small font, with a narrator and a speaker portrait for K. Rool and each Guardian. The narrator's words are white and each Guardian's are tinted in its colour: pale red, green, blue and yellow. Cut-scene pictures show the temple, the stone map, the lost island, K. Rool talking and looking, each Guardian in its colour, all four together, and a podium.
- The story screen's backdrop (`KroolBG`) carries the "K. Rool's Gold" title and shows K. Rool sitting on a heap of gold, rubbing his hands, with a compass beside him. Behind him rises a **genie**: a big figure in a purple turban and a blue waistcoat, arms folded, his body trailing away into pale smoke. He is the only genie drawn in the build, and presumably the fourth test's "Ultimate Magic Man". The parchment at the top right is where the pictures and the map are drawn.
- The story is a script in five parts: one for each test and one for the ending. Every test's part ends by starting level 1 ([Bounty Beach](Bounty_Beach.md)), a placeholder, whichever test it is.
- For each of a test's three tips there is a short scene (the Guardian's two pages, then the test again), but nothing chooses between them: no code counts failures or brings a task's result back to the story.
- Nothing in the build starts the story mode at all.

---
*Categories: Stories* · [Home](Home.md)
