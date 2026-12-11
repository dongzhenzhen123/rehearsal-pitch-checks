import unittest
from rehearsal import jianpu_pitch, pitch_number, transpose, unison


class RehearsalChecks(unittest.TestCase):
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
