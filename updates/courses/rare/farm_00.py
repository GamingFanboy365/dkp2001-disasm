"""CHICKEN CHASE (level 20), updates patch: Rare's race without pylons.

tools/course_convert.py builds it from your ROM's extracted assets at build time: every
object Rare placed is kept except the pylons, which become hidden checkpoints, and
invisible walls follow the track (Rare's AI route 0) TRACK_HALF_WIDTH either side.

Just before the finish the track forks round a grassy island: Rare's routes take the left
(lower) branch, so BRANCHES keeps the right (upper) one open too, from the field's top-left
opening to where it rejoins the track; the hidden checkpoints are checked against it.
"""
NAME = "farm_00"
LEVEL = 20
TRACK_HALF_WIDTH = 64
BRANCHES = [
    (40, [(700, 846), (600, 846), (505, 858), (400, 835), (320, 815), (257, 807), (200, 805), (147, 808), (120, 773),
          (100, 740), (80, 707), (76, 670), (82, 646)]),
]
