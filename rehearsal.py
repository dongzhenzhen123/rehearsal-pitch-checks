"""Offline unison and transposition calculations for ensemble rehearsal."""
import argparse
import math
import re

PITCH_CLASSES = ("C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B")
NATURAL = {k: PITCH_CLASSES.index(k) for k in "CDEFGAB"}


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    beats = sub.add_parser("unison", help="Compare two isolated string readings in Hz")
    beats.add_argument("first", type=float)
    beats.add_argument("second", type=float)
    part = sub.add_parser("transpose", help="Translate one note using the part's written C4")
    part.add_argument("note")
    part.add_argument("--c4-sounds", required=True)
    part.add_argument("--reverse", action="store_true")
    args = parser.parse_args()
    try:
        if args.mode == "unison":
            beat, cents = unison(args.first, args.second)
            print(f"{beat:.3f} beats/s, {cents:+.2f} cents")
        else:
            print(transpose(args.note, args.c4_sounds, args.reverse))
    except ValueError as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
