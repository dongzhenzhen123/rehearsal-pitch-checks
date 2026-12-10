# Rehearsal pitch checks

Two offline calculations for a rehearsal room. Compare the two isolated strings of a yangqin course intended to sound in unison, or translate a suona part's written pitch using the interval specified by the arranger. Runs with Python 3.8+ and the standard library.

| Command | Output | Interpretation |
|---|---|---|
| `python rehearsal.py unison 440 442` | `2.000 beats/s, +7.85 cents` | The second reading is sharp relative to the first |
| `python rehearsal.py transpose G4 --c4-sounds D4` | `A4` | Written C4 sounds D4, so written G4 sounds A4 |
| `python rehearsal.py transpose A4 --c4-sounds D4 --reverse` | `G4` | Sounding A4 must be written G4 under that convention |

**Yangqin.** Compare two fundamentals from the same unison course with the same tuner reference. The predicted beat rate is the absolute difference in hertz. The signed interval is 1200 × log2(second / first). Octave harmonics and different speaking lengths can make a reading unsuitable. Confirm which strings are paired on the instrument's course chart. [Interactive unison course calculator](https://chineseinstrumentguide.com/resources/practical-guides/yangqin-unison-course-beat-rate-and-cents-calculator.html)

**Suona.** Read the interval from the part or the arranger. Pass the sounding pitch of written C4, including its octave. Inputs accept a single sharp or flat. The output uses an enharmonic sharp spelling in scientific pitch notation. A written B4 on a part whose C4 sounds D4 crosses the octave and sounds C#5. [Interactive written and concert pitch checker](https://chineseinstrumentguide.com/resources/practical-guides/suona-written-note-to-concert-pitch-transposition-checker.html)

Run `python -m unittest -v test_rehearsal` for sign, octave, spelling and invalid-input checks. MIT licensed.
