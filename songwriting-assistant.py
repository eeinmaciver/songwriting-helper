# Random tempo between 0 - 300bpm (select min and max)
# Random major/minor key
# Random chord progressions (select number of chords)

import os
import random
from datetime import datetime

bpm_min = 50
bpm_max = 200

# Chord order: I, ii, iii, IV, V, vi, vii dim
major_keys = {
    "A": ["A", "Bm", "C#m", "D", "E", "F#m", "G#dim"],
    "Bb": ["Bb", "Cm", "Dm", "Eb", "F", "Gm", "Adim"],
    "B": ["B", "C#m", "D#m", "E", "F#", "G#m", "A#dim"],
    "C": ["C", "Dm", "Em", "F", "G", "Am", "Bdim"],
    "C#": ["C#", "D#m", "E#m", "F#", "G#", "A#m", "B#dim"],
    "Db": ["Db", "Ebm", "Fm", "Gb", "Ab", "Bbm", "Cdim"],
    "D": ["D", "Em", "F#m", "G", "A", "Bm", "C#dim"],
    "Eb": ["Eb", "Fm", "Gm", "Ab", "Bb", "Cm", "Ddim"],
    "E": ["E", "F#m", "G#m", "A", "B", "C#m", "D#dim"],
    "F": ["F", "Gm", "Am", "Bb", "C", "Dm", "Edim"],
    "F#": ["F#", "G#m", "A#m", "B", "C#", "D#m", "E#dim"],
    "Gb": ["Gb", "Abm", "Bbm", "Cb", "Db", "Ebm", "Fdim"],
    "G": ["G", "Am", "Bm", "C", "D", "Em", "F#dim"],
    "Ab": ["Ab", "Bbm", "Cm", "Db", "Eb", "Fm", "Gdim"],
}

# Natural minor. Chord order: i, ii dim, III, iv, v, VI, VII
minor_keys = {
    "Am": ["Am", "Bdim", "C", "Dm", "Em", "F", "G"],
    "A#m": ["A#m", "B#dim", "C#", "D#m", "E#m", "F#", "G#"],
    "Bbm": ["Bbm", "Cdim", "Db", "Ebm", "Fm", "Gb", "Ab"],
    "Bm": ["Bm", "C#dim", "D", "Em", "F#m", "G", "A"],
    "Cm": ["Cm", "Ddim", "Eb", "Fm", "Gm", "Ab", "Bb"],
    "C#m": ["C#m", "D#dim", "E", "F#m", "G#m", "A", "B"],
    "Dm": ["Dm", "Edim", "F", "Gm", "Am", "Bb", "C"],
    "D#m": ["D#m", "E#dim", "F#", "G#m", "A#m", "B", "C#"],
    "Ebm": ["Ebm", "Fdim", "Gb", "Abm", "Bbm", "Cb", "Db"],
    "Em": ["Em", "F#dim", "G", "Am", "Bm", "C", "D"],
    "Fm": ["Fm", "Gdim", "Ab", "Bbm", "Cm", "Db", "Eb"],
    "F#m": ["F#m", "G#dim", "A", "Bm", "C#m", "D", "E"],
    "Gm": ["Gm", "Adim", "Bb", "Cm", "Dm", "Eb", "F"],
    "G#m": ["G#m", "A#dim", "B", "C#m", "D#m", "E", "F#"],
    "Abm": ["Abm", "Bbdim", "Cb", "Dbm", "Ebm", "Fb", "Gb"],
}

# for i in range(1, 6):
    # bpm = random.randint(bpm_min, bpm_max)
    # major_or_minor = random.choice([major_keys, minor_keys])
    # key, chords = random.choice(list(major_or_minor.items()))
    # progression_1 = random.sample(chords, 4)
    # progression_2 = random.sample(chords, 4)
    # progression_3 = random.sample(chords, 4)
    # progression_4 = random.sample(chords, 4)

    # print("Tempo: ", bpm, "bpm")
    # print("Key: " + key)
    # print("Progression 1: ", progression_1)
    # print("Progression 2: ", progression_2)
    # print("Progression 3: ", progression_3)
    # print("Progression 4: ", progression_4)
    # print("")

filename = f"output/chords_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.txt"

for i in range(1, 6):
    bpm = random.randint(bpm_min, bpm_max)
    major_or_minor = random.choice([major_keys, minor_keys])
    key, chords = random.choice(list(major_or_minor.items()))
    progression_1 = random.sample(chords, 4)
    progression_2 = random.sample(chords, 4)
    progression_3 = random.sample(chords, 4)
    progression_4 = random.sample(chords, 4)

    output = f"""Tempo: {bpm}bpm
Key: {key}
Progression 1: {progression_1}
Progression 2: {progression_2}
Progression 3: {progression_3}
Progression 4: {progression_4}
"""

    print(output)

    with open(filename, "a") as file:
        file.write(output + "\n")