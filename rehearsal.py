"""Offline pitch and rhythm checks for ensemble rehearsal."""
import argparse
from fractions import Fraction
import math
import re
from typing import NamedTuple

PITCH_CLASSES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
NATURAL = {k: PITCH_CLASSES.index(k) for k in "CDEFGAB"}
REST_BEATS = {"quarter": Fraction(1), "eighth": Fraction(1, 2),
              "sixteenth": Fraction(1, 4), "dotted-quarter": Fraction(3, 2)}


def rest_timing(values, bpm):
    """Return exact onset beats, total quarter beats and elapsed seconds for printed rests."""
    tempo = Fraction(str(bpm))
    if tempo <= 0 or not values:
        raise ValueError("Supply a positive quarter-note tempo and at least one rest")
    onsets = []
    total = Fraction(0)
    for value in values:
        if value not in REST_BEATS:
            raise ValueError(f"Unknown rest duration: {value}")
        onsets.append(total)
        total += REST_BEATS[value]
    return onsets, total, total * 60 / tempo


class TremoloPhrase(NamedTuple):
    strikes_per_second: float
    right_strikes: int
    left_strikes: int
    next_hand: str


def tremolo(bpm, strikes_per_beat, beats, start="right"):
    """Count alternating hammer strikes on a steady quarter-note pulse."""
    if not math.isfinite(bpm) or bpm <= 0:
        raise ValueError("Tempo must be a positive finite number of quarter notes per minute")
    if type(strikes_per_beat) is not int or strikes_per_beat not in (2, 3, 4, 6):
        raise ValueError("Use 2, 3, 4 or 6 equally spaced strikes per quarter note")
    if type(beats) is not int or beats <= 0:
        raise ValueError("Phrase length must be a positive whole number of quarter notes")
    if start not in ("right", "left"):
        raise ValueError("Start with the right or left hand")
    total = beats * strikes_per_beat
    pairs, extra = divmod(total, 2)
    other = "left" if start == "right" else "right"
    return TremoloPhrase(bpm * (strikes_per_beat / 60),
                         pairs + (extra if start == "right" else 0),
                         pairs + (extra if start == "left" else 0),
                         other if extra else start)


def unison(first, second):
    """Return beat frequency in Hz and signed cents from first to second."""
    if any(not math.isfinite(x) or x <= 0 for x in (first, second)):
        raise ValueError("Both readings must be positive finite frequencies in hertz")
    return abs(second - first), 1200 * (math.log2(second) - math.log2(first))


def pitch_number(note):
    match = re.fullmatch(r"([A-G])([#b]?)(-?[0-9]+)", note)
    if not match:
        raise ValueError("Use a scientific pitch such as D4, Bb3 or F#5")
    name, accidental, octave = match.groups()
    return 12 * (int(octave) + 1) + NATURAL[name] + {"b": -1, "#": 1, "": 0}[accidental]


def transpose(note, sound_of_c4, reverse=False):
    """Translate from written to sounding pitch or invert the part's declared interval."""
    shift = pitch_number(sound_of_c4) - pitch_number("C4")
    target = pitch_number(note) + (-shift if reverse else shift)
    return PITCH_CLASSES[target % 12] + str(target // 12 - 1)


def jianpu_pitch(tonic, token):
    """Spell a major-scale degree relative to unmarked 1. Use + or - for octave dots."""
    base = pitch_number(tonic)
    match = re.fullmatch(r"([1-7])(\+*|-*)", token)
    if not match:
        raise ValueError("Use a degree 1–7 followed by octave marks of the same sign, e.g. 3 or 6-")
    degree = int(match[1]) - 1
    octaves = match[2].count("+") - match[2].count("-")
    letters = "CDEFGAB"
    register, index = divmod(letters.index(tonic[0]) + degree, 7)
    octave = int(tonic[1:].lstrip("#b")) + register + octaves
    letter = letters[index]
    target = base + (0, 2, 4, 5, 7, 9, 11)[degree] + 12 * octaves
    alteration = target - pitch_number(letter + str(octave))
    accidental = "#" * alteration if alteration >= 0 else "b" * -alteration
    return f"{letter}{accidental}{octave}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    beats = sub.add_parser("unison", help="Compare two isolated string readings in Hz")
    beats.add_argument("first", type=float)
    beats.add_argument("second", type=float)
    rhythm = sub.add_parser("tremolo", help="Count alternating yangqin strikes over a measured phrase")
    rhythm.add_argument("bpm", type=float, help="Quarter notes per minute")
    rhythm.add_argument("strikes_per_beat", type=int, choices=(2, 3, 4, 6))
    rhythm.add_argument("--beats", type=int, default=2, help="Quarter notes in the phrase (default 2)")
    rhythm.add_argument("--start", choices=("right", "left"), default="right")
    part = sub.add_parser("transpose", help="Translate one note using the part's written C4")
    part.add_argument("note")
    part.add_argument("--c4-sounds", required=True)
    part.add_argument("--reverse", action="store_true")
    numbered = sub.add_parser("jianpu", help="Spell a series of major-key scale degrees")
    numbered.add_argument("--tonic", required=True, help="Scientific pitch of unmarked 1, e.g. F4")
    numbered.add_argument("degrees", nargs="+", help="1–7, optionally followed by + or - octave marks")
    rests = sub.add_parser("rests", help="Count an ordered group of printed jianpu rests")
    rests.add_argument("--bpm", required=True, help="Quarter notes per minute, e.g. 90 or 72.5")
    rests.add_argument("values", choices=REST_BEATS, nargs="+")
    args = parser.parse_args()
    try:
        if args.mode == "unison":
            beat, cents = unison(args.first, args.second)
            print(f"{beat:.3f} beats/s, {cents:+.2f} cents")
        elif args.mode == "tremolo":
            phrase = tremolo(args.bpm, args.strikes_per_beat, args.beats, args.start)
            print(f"{phrase.strikes_per_second:g} strikes/s, {phrase.strikes_per_second / 2:g} per hand/s over continued alternation")
            print(f"{args.beats} beats: right {phrase.right_strikes}, left {phrase.left_strikes}; next beat starts {phrase.next_hand}")
        elif args.mode == "transpose":
            print(transpose(args.note, args.c4_sounds, args.reverse))
        elif args.mode == "rests":
            onsets, total, elapsed = rest_timing(args.values, args.bpm)
            print("Rest onsets in quarter beats:", " ".join(map(str, onsets)))
            print(f"Quarter beats: {total}\nDuration (s): {elapsed}")
        else:
            print(" ".join(jianpu_pitch(args.tonic, token) for token in args.degrees))
    except (ValueError, ZeroDivisionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
