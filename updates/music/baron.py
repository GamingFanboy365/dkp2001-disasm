"""BARON BLACKOUT's theme (updates patch): the boss fight in Dark Tower, from the moment he
flies out of the core (updates/code/darktower.s). The lamps are lit to Rare's own castle
tune; this takes over for the fight.

Written for this project from scratch (melody, bass, chords and drums), not an
arrangement of any existing tune. A villain's march, played the way Rare's race tunes are
(tools/rare_idiom.py, NOTES.md): a piano lead (program 1) in short syncopated notes with
per-note accents, doubled a third below on its repeats; three-note stabs (program 30) on
the 3+3+2 steps; two-note jabs (program 18) answering between them; a quiet
sixteenth shimmer (program 41) as the castle tune has; a pumping contrabass (program 43);
kick on every beat. Never more than eight notes at once (the driver's eight voices). E phrygian (the flat second, F, for his sneer), 144 bpm. A two-bar
intro, then a 32-bar loop: A, A' (doubled), B, A' (doubled).

Build: python3 tools/song_build.py updates/music/baron.py [--midi baron.mid]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
from rare_idiom import TRESILLO, hits, third_below  # noqa: E402

NAME = "baron"
TEMPO = 144

A = ["Em", "F", "Em", "D", "Em", "F", "G", "B"]
B = ["Am", "Em", "F", "B", "Am", "Em", "F", "B"]
INTRO = ["Em", "F"]
LOOP = A + A + B + A

E_PHRYGIAN = [4, 5, 7, 9, 11, 0, 2]
STAB = {"Em": "E4+G4+B4", "F": "F4+A4+C5", "D": "D4+F#4+A4", "G": "D4+G4+B4", "B": "D#4+F#4+B4",
        "Am": "E4+A4+C5"}
JAB = {"Em": "B4+E5", "F": "C5+F5", "D": "A4+D5", "G": "B4+D5", "B": "B4+D#5", "Am": "C5+E5"}
ROOT = {"Em": ("E2", "B1"), "F": ("F2", "C2"), "D": ("D2", "A1"), "G": ("G1", "D2"), "B": ("B1", "F#2"),
        "Am": ("A1", "E2")}
JABS = "..x....x.x...x.."                 # answering between the stabs (never on a stab step)
KIT = {36: "x...x...x...x...", 38: "....o.......o...", 42: "x.x.x.x.x.x.x.x."}
KIT_FILL = {36: "x...x...x...x...", 38: "....o.....o.oxox", 42: "x.x.x.x.x.x.....", 45: "..........x.....",
            43: "............x..."}
SHIMMER = {"Em": "E5 B5", "F": "F5 C6", "D": "D5 A5", "G": "G5 D6", "B": "B4 F#5", "Am": "A5 E6"}


def bass(ch):
    """Pumping eighths on the root with a fifth and an octave pickup."""
    r, f = ROOT[ch]
    up = r[:-1] + str(int(r[-1]) + 1)
    return f"{r}:1:122 r:1 {r}:1:96 r:1 {r}:1:118 r:1 {f}:1:100 r:1 {r}:1:120 r:1 {r}:1:94 r:1 {up}:1:110 r:1 {f}:1:98 r:1"


def shimmer(ch):
    """The castle tune's quiet sixteenth shimmer, only between the stabs (the driver has
    eight voices: the arrangement never asks for more than eight notes at once)."""
    a, b = SHIMMER[ch].split()
    out = []
    for k in range(16):
        if k % 2 and TRESILLO[k] == ".":
            out.append(f"{a if k % 4 == 1 else b}:1:{48}")
        else:
            out.append("r:1")
    return " ".join(out)


MEL_A = [
    "E5:1:118 r:1 E5:1:92 G5:1:104 r:2 F5:2:112 E5:1:96 r:1 B4:2:104 E5:2:110 r:2",
    "F5:2:116 A5:1:100 r:1 G5:1:96 F5:1:90 r:2 E5:2:110 F5:1:94 r:1 C5:4:104",
    "E5:1:118 r:1 B5:1:106 r:1 A5:2:112 G5:1:94 r:1 F5:2:108 E5:1:92 r:1 G5:2:104 E5:2:100",
    "D5:2:114 F#5:1:98 A5:1:104 r:2 G5:1:96 F#5:1:92 r:2 D5:6:108",
    "E5:1:118 r:1 E5:1:92 G5:1:104 r:2 B5:2:114 A5:1:96 r:1 G5:2:106 E5:2:102 r:2",
    "F5:2:116 A5:1:100 r:1 C6:1:108 A5:1:94 r:2 F5:2:110 E5:1:94 r:1 F5:4:104",
    "G5:1:118 r:1 B5:1:104 r:1 D6:2:114 B5:1:96 r:1 G5:2:108 F5:1:92 r:1 G5:2:104 B5:2:106",
    "B5:2:120 A5:1:100 F#5:1:98 r:2 D#5:1:96 F#5:1:100 r:2 B4:6:110",
]
MEL_B = [
    "A5:1:118 r:1 C6:1:104 r:1 E6:2:116 D6:1:96 r:1 C6:2:108 A5:1:94 r:1 E5:2:102 A5:2:106",
    "G5:2:114 E5:1:96 B4:1:92 r:2 E5:1:98 G5:1:102 r:2 B5:6:112",
    "A5:1:118 r:1 F5:1:100 r:1 C6:2:114 A5:1:96 r:1 F5:2:106 A5:1:94 r:1 C6:2:108 F6:2:116",
    "D#6:2:120 B5:1:102 F#5:1:96 r:2 D#5:1:94 F#5:1:100 r:2 B5:6:112",
    "A5:1:118 r:1 C6:1:104 r:1 E6:2:116 D6:1:96 r:1 C6:2:108 B5:1:94 r:1 A5:2:104 C6:2:108",
    "B5:2:114 G5:1:96 E5:1:94 r:2 G5:1:100 B5:1:104 r:2 E6:6:116",
    "F6:1:120 r:1 E6:1:104 r:1 C6:2:112 A5:1:96 r:1 F5:2:106 E5:1:92 r:1 F5:2:102 A5:2:108",
    "B5:2:120 F#5:1:100 D#5:1:96 r:2 B4:1:94 D#5:1:100 r:2 F#5:2:110 B5:4:118",
]

TRACKS = [
    {"channel": 0, "program": 1, "volume": 118, "velocity": 104, "gate": 0.7,
     "intro": [None, None], "loop": MEL_A + MEL_A + MEL_B + MEL_A},
    {"channel": 5, "program": 1, "volume": 96, "velocity": 92, "gate": 0.7,
     "intro": [None, None],
     "loop": [None] * 8 + [third_below(b, E_PHRYGIAN) for b in MEL_A] + [None] * 8
             + [third_below(b, E_PHRYGIAN) for b in MEL_A]},
    {"channel": 1, "program": 30, "volume": 84, "velocity": 96,
     "intro": [hits(STAB["Em"], TRESILLO, 110, 84), hits(STAB["F"], TRESILLO, 110, 84)],
     "loop": [hits(STAB[c], TRESILLO, 108, 82) for c in LOOP]},
    {"channel": 6, "program": 18, "volume": 78, "velocity": 90,
     "intro": [None, None],
     "loop": [None] * 8 + [hits(JAB[c], JABS, 100, 78) for c in A] + [hits(JAB[c], JABS, 100, 78) for c in B]
             + [hits(JAB[c], JABS, 100, 78) for c in A]},
    {"channel": 4, "program": 41, "volume": 56, "velocity": 48,
     "intro": [shimmer("Em"), shimmer("F")], "loop": [shimmer(c) for c in LOOP]},
    {"channel": 3, "program": 43, "volume": 122, "velocity": 116, "gate": 0.8,
     "intro": [bass("Em"), bass("F")], "loop": [bass(c) for c in LOOP]},
    {"channel": 2, "program": 127, "volume": 98, "velocity": 104, "gate": 1.0,
     "intro": [KIT, KIT_FILL],
     "loop": ([KIT] * 7 + [KIT_FILL]) * 4},
]
