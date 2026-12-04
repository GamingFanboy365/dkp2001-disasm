# Clock Race

**Clock Race** is the fifth mode on the main menu, with a gold pocket watch for its icon. Where [Racing](Racing.md) offers five worlds and starts only the first course of each, Clock Race lists single courses: all four of every Racing world, followed by all four tasks of every story.

Nothing about it is timed. The build has no race clock, keeps no times and saves nothing, and once a course has started the game no longer knows which mode it came from, so a Clock Race race is the same race as a Racing one. What the mode has of its own is its list.

## The list

The list keeps Racing's heading, "SELECT WORLD", but it is one long list of 32 courses shown four at a time. Each page is a world or a story, whose name is printed in small letters above the four courses. Up and Down move through the courses, and moving off the end of a page turns to the next.

| Page | Courses |
|---|---|
| [Sleepy Shores](Sleepy_Shores.md) | [Bounty Beach](Bounty_Beach.md), [Farm Attract](Farm_Attract.md), [Jet Set Jungle](Jet_Set_Jungle.md), [Beach Race 2](Beach_Race_2.md) |
| [Kongo Kingdom](Kongo_Kingdom.md) | [Swoop Swamp](Swoop_Swamp.md), [Jungle Race 2](Jungle_Race_2.md), [Magma Mainland](Magma_Mainland.md), [Haunted Race 2](Haunted_Race_2.md) |
| [Western Wastes](Western_Wastes.md) | [Lake Race 1](Lake_Race_1.md), [Lava Race 2](Lava_Race_2.md), [Swamp Race 2](Swamp_Race_2.md), [Crackpot Keep](Crackpot_Keep.md) |
| [Island of Eggs](Island_of_Eggs.md) | [Vulture Valley](Vulture_Valley.md), [Keep Race 2](Keep_Race_2.md), [Lake Race 2](Lake_Race_2.md), [Chicken Chase](Chicken_Chase.md) |
| [Polar Plateau](Polar_Plateau.md) | [Frosty Lake](Frosty_Lake.md), [Farm Race 2](Farm_Race_2.md), [Desert Race 2](Desert_Race_2.md), [Snow Race 2](Snow_Race_2.md) |
| [King of Kongs](King_of_Kongs.md) | [Beach Barricade](Beach_Barricade.md), [Hair Raising Rescue](Hair_Raising_Rescue.md), [Peaceful Passage](Peaceful_Passage.md), [Cranky Panky](Cranky_Panky.md) |
| [Back to the Light](Back_to_the_Light.md) | [Grub Grab](Grub_Grab.md), [Farm Feud](Farm_Feud.md), [Swamp Swoop](Swamp_Swoop.md), [Dark Tower](Dark_Tower.md) |
| [K. Rool's Gold](K._Rool's_Gold.md) | [Classic Dogfight](Classic_Dogfight.md), [Fly Like the Wind](Fly_Like_the_Wind.md), [Snowball Snapshot](Snowball_Snapshot.md), [Flawed Genie'us](Flawed_Genie'us.md) |

Beside the list, as in the other modes, a framed box shows the highlighted course's menu picture, with a difficulty label and an award coin on its corner. The cursor is a small plane.

The screen's backdrop is the mode's own: clock faces and pocket watches drifting in a pale blue sky with chequered flags among them, over a chequered floor. The mode's graphics are filed under "time" and "watch" (`background_time`, `watchicon`). Each mode has one: a hangar for Racing, a study desk for Stories, a dogfight over green hills for Dog Fights and a beach with a "START" banner for Battle ([Title screen and menus](Title_screen_and_menus.md)).

## What can be raced

Of the 20 Racing courses in the list, five are finished races: [Bounty Beach](Bounty_Beach.md), [Beach Race 2](Beach_Race_2.md), [Magma Mainland](Magma_Mainland.md), [Chicken Chase](Chicken_Chase.md) and [Frosty Lake](Frosty_Lake.md). [Farm Attract](Farm_Attract.md) and [Jungle Race 2](Jungle_Race_2.md) have drawn ground and no race, and the other thirteen are [placeholders](Placeholder_courses.md). The sixth finished race, [Whisper Woods](Whisper_Woods.md), is in no world and so is not in the list.

A finished race is three laps for four planes round a start hoop and six to eleven pylons ([Racing](Racing.md)).

## In the build

- **The list can't be followed to its end.** Turning the page from King of Kongs to Back to the Light hangs the original build. It is the fault that hangs the [Stories](Stories.md) list at the same story: the page looks up the story's pilot, and Back to the Light's is a number past the end of the pilot tables. So only the first 24 courses can be reached, and the eight tasks of Back to the Light and K. Rool's Gold can be started only from the [debug menu](Debug_menu.md).
- **Numbers are missing from the names.** The list's font draws no digits, so "BEACH RACE 2" appears as BEACH RACE, and likewise every name that ends in a number. Island of Eggs' page lists KEEP RACE and LAKE RACE, and Western Wastes' has another LAKE RACE, for Lake Race 1.
- The difficulty label shows **NOVICE** on every course: the code prints the first of the five labels regardless of the world.
- The coin is always the thumbs-up "hand" coin. The build also has a question-mark coin, gold, silver and bronze cups and two scrolls numbered 4 and 5, which look like awards for first to fifth place, but the function that should return a course's award is a stub ([Title screen and menus](Title_screen_and_menus.md)).
- There is no clock: races show no timer. (The build can draw a minutes-and-seconds timer, but only the soul game of [Hair Raising Rescue](Hair_Raising_Rescue.md) uses it.)
- A course picked here is first shown as an [overview](Title_screen_and_menus.md#course-overview), a camera tour that few courses have. Of the 24 that can be reached, Bounty Beach, Farm Attract, Magma Mainland, Chicken Chase and Frosty Lake have one. Eight more show a nonsense tour and then start normally (Jet Set Jungle, Swamp Race 2, Lake Race 2, Farm Race 2 and the four tasks of King of Kongs), and the other eleven hang the original build.
- After a race the game returns to the title screen, not to the list.

---
*Categories: Modes* · [Home](Home.md)
