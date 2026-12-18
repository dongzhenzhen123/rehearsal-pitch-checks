import unittest
from fractions import Fraction
from rehearsal import jianpu_pitch, pitch_number, rest_timing, transpose, tremolo, unison


class RehearsalChecks(unittest.TestCase):
    def test_printed_rests_keep_their_onsets(self):
        self.assertEqual(rest_timing(["eighth"] * 3, 90),
                         ([0, Fraction(1, 2), 1], Fraction(3, 2), 1))
        self.assertEqual(rest_timing(["dotted-quarter"], 90), ([0], Fraction(3, 2), 1))
        self.assertEqual(rest_timing(["quarter", "sixteenth"], "72.5")[-1], Fraction(30, 29))
        for values, tempo in [([], 90), (["eighth"], 0), (["quarter"], "nan"), (["triplet"], 72)]:
            with self.assertRaises(ValueError):
                rest_timing(values, tempo)

    def test_even_tremolo_matches_worked_rate(self):
        phrase = tremolo(96, 4, 3)
        self.assertAlmostEqual(phrase.strikes_per_second, 6.4)
        self.assertEqual((phrase.right_strikes, phrase.left_strikes, phrase.next_hand), (6, 6, "right"))

    def test_triplet_hands_across_the_phrase_boundary(self):
        self.assertEqual(tremolo(60, 3, 1, "right"), (3, 2, 1, "left"))
        self.assertEqual(tremolo(60, 3, 1, "left"), (3, 1, 2, "right"))
        self.assertEqual(tremolo(60, 3, 2, "left"), (3, 3, 3, "left"))
        self.assertAlmostEqual(tremolo(72.5, 6, 1).strikes_per_second, 7.25)

    def test_tremolo_inputs(self):
        for invalid in ((0, 4, 2), (-80, 4, 2), (float("nan"), 3, 1),
                        (float("inf"), 3, 1), (80, 5, 2), (80, 3.0, 1),
                        (80, 4, 0), (80, 4, 2.5), (80, 2, 1, "both")):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                tremolo(*invalid)

    def test_numbered_notation(self):
        cases = [("D4", "3", "F#4"), ("F4", "4", "Bb4"), ("Bb3", "6", "G4"),
                 ("G4", "4", "C5"), ("C4", "1--", "C2"), ("B3", "7+", "A#5"),
                 ("C#4", "7", "B#4"), ("Gb4", "4", "Cb5"), ("F#-1", "7", "E#0")]
        for tonic, token, expected in cases:
            with self.subTest(tonic=tonic, token=token):
                self.assertEqual(jianpu_pitch(tonic, token), expected)
        for invalid in ("0", "8", "3+-", "3.5", "#3"):
            with self.assertRaises(ValueError):
                jianpu_pitch("C4", invalid)

    def test_reversing_readings(self):
        hz, cents = unison(440, 442)
        self.assertEqual(hz, 2)
        self.assertAlmostEqual(cents, 7.85, places=2)
        self.assertEqual(unison(442, 440), (hz, -cents))
        self.assertEqual(unison(440, 440), (0, 0))
        for bad in (0, -2, float("inf"), float("nan")):
            with self.assertRaises(ValueError):
                unison(440, bad)

    def test_score_convention(self):
        self.assertEqual(transpose("G4", "D4"), "A4")
        self.assertEqual(transpose("C4", "Bb3"), "A#3")
        self.assertEqual(transpose("B4", "D4"), "C#5")
        self.assertEqual(transpose("A4", "D4", reverse=True), "G4")
        for spelling in ("E#4", "Cb4", "Db3", "A-1"):
            self.assertEqual(pitch_number(transpose(transpose(spelling, "Bb3"), "Bb3", True)),
                             pitch_number(spelling))
        with self.assertRaises(ValueError):
            transpose("H4", "D4")


if __name__ == "__main__":
    unittest.main()
