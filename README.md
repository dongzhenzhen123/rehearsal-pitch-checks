# Rehearsal pitch checks

Compare isolated yangqin strings, count alternating hammer strikes, transpose a suona part or read a line of numbered notation. Each command runs offline with Python 3.8+ and the standard library.

| Command | Output | Interpretation |
|---|---|---|
| `python rehearsal.py unison 440 442` | `2.000 beats/s, +7.85 cents` | The second reading is sharp relative to the first |
| `python rehearsal.py tremolo 60 3 --beats 3 --start left` | 3 strikes/s, left 5, right 4 | The next beat starts with the right hand |
| `python rehearsal.py transpose G4 --c4-sounds D4` | `A4` | Written C4 sounds D4, so written G4 sounds A4 |
| `python rehearsal.py transpose A4 --c4-sounds D4 --reverse` | `G4` | Sounding A4 must be written G4 under that convention |
| `python rehearsal.py jianpu --tonic F4 1 4 6- 1+` | `F4 Bb4 D4 F5` | Read four major-key degrees with unmarked 1 at F4 |

**Yangqin.** Compare two fundamentals from the same unison course with the same tuner reference. The predicted beat rate is the absolute difference in hertz. The signed interval is 1200 × log2(second / first). Octave harmonics and different speaking lengths can make a reading unsuitable. Confirm which strings are paired on the instrument's course chart. [Interactive unison course calculator](https://chineseinstrumentguide.com/resources/practical-guides/yangqin-unison-course-beat-rate-and-cents-calculator.html)

**Measured tremolo.** At quarter note = 96 with four strikes per beat, both hands together play 96 × 4 / 60 = 6.4 strikes per second. Each hand averages 3.2 over continued alternation. For three beats of triplets starting on the left, count `L R L | R L R | L R L`. The phrase contains five left strikes and four right strikes. Keep alternating across the barline. Use the pulse and subdivision written in the part or agreed at rehearsal. [Interactive yangqin tremolo worksheet](https://chineseinstrumentguide.com/resources/practical-guides/yangqin-tremolo-strokes-per-second-at-a-rehearsal-tempo.html)

**Suona.** Read the interval from the part or the arranger. Pass the sounding pitch of written C4, including its octave. Inputs accept a single sharp or flat. The output uses an enharmonic sharp spelling in scientific pitch notation. A written B4 on a part whose C4 sounds D4 crosses the octave and sounds C#5. [Interactive written and concert pitch checker](https://chineseinstrumentguide.com/resources/practical-guides/suona-written-note-to-concert-pitch-transposition-checker.html)

Run `python -m unittest -v test_rehearsal` for sign, octave, spelling, alternating-hand counts and invalid-input checks. MIT licensed.

**Jianpu.** Set the tonic and its octave from the key header and register of the part. Type one degree per argument. Each trailing `+` means one dot above, and each trailing `-` means one dot below. The result preserves the diatonic letter, including B♯ in C♯ major, and increments the scientific octave at C. This mode reads major-key pitches with no inline accidentals, rests or duration marks. [Interactive scale-degree and octave worksheet](https://chineseinstrumentguide.com/resources/practical-guides/jianpu-scale-degree-to-staff-pitch-converter-by-key.html)

**Counting silent beats.** Run `python rehearsal.py rests --bpm 90 eighth eighth eighth` for three single-underlined zeros. The rests begin at 0, ½ and 1 quarter beat and occupy exactly one second together. One dotted quarter lasts the same second with just one onset. Enter each printed rest in order using `quarter`, `eighth`, `sixteenth` or `dotted-quarter`, and restart the count at a barline when rehearsing by bar. [Interactive rest-duration calculator](https://chineseinstrumentguide.com/resources/practical-guides/jianpu-rest-zeros-to-staff-rests-duration-calculator.html)
