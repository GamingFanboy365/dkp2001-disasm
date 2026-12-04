# Soul eater

| | |
|---|---|
| **Developers' names** | object type `HAUNTED_GHOST_SOULEATER` (82), class `SOUL_EATER`, sprite `evilghost` |
| **Appears on** | [Hair Raising Rescue](Hair_Raising_Rescue.md), once |
| **Sound** | `EVIL_LAUGH` |
| **Code** | complete (`act_haunted.c`) |

The **soul eater** is the opponent of [Hair Raising Rescue](Hair_Raising_Rescue.md), the second task of the story [King of Kongs](King_of_Kongs.md): a ghost that hunts the same happy souls the player is trying to save. The build never names it on screen. "Soul eater" is what the code calls it, and its graphic is called "evil ghost". It is one of the few story characters in the build that works.

## Appearance

A large pale-blue ghost with two horn-like arms raised over its head, red eyes and a wide open mouth full of fangs. It is drawn from many angles. It is much bigger than the task's other ghosts: the small smiling happy souls, and the round white ghosts of [Whisper Woods](Whisper_Woods.md).

## Behaviour

- **Hunting.** It looks through the happy souls that are waiting to be collected, picks one, turns towards it and flies at it, quickly building up speed.
- **Eating.** A soul it reaches is drawn into it and disappears, and the score beside the ghost's head on the HUD goes up by one. Another soul then appears somewhere else on the course, so there are always up to ten about.
- **Laughing.** While it hunts, it lets out an evil laugh every 10 to 21 seconds.
- **Bumping.** A plane that flies into it collides with it, as with any solid object. Its code reacts to nothing else, so nothing the player does stops it.

Left alone, it takes a soul about every six seconds: in a full three-minute run with the player doing nothing, the ghost's score reached 31.

## The contest

The task's HUD puts the two sides opposite each other: the player's head and score at the top left, a ghost's head (`ghost_head`) and score at the top right, and a clock counting down from 3:00 between them. The player scores by collecting happy souls, up to five at a time, which then circle the plane, and carrying them to the magic well. The soul eater scores by getting to souls first.

The contest ends without a result. The clock flashes through its last seconds and disappears at 0:00, play carries on for five more seconds with souls still counting, and then the screen fades out and the game goes back to the main menu. The two scores are never compared and no winner is declared: the rules are complete, but the result was never written.

## See also

- [Hair Raising Rescue](Hair_Raising_Rescue.md)
- [Course objects](Course_objects.md)
- [Stories](Stories.md)

---
*Categories: Characters · Course objects* · [Home](Home.md)
