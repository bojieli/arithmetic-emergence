# Return signal across three source strengths

The one-way calculation evolves a separate source with varied initial amplitude and retains the same receiver profiles throughout. R911 is rerun with the same source amplitudes. At unit amplitude both histories match R902 and R911 exactly through 720. R840 supplies all observed results. This is a retrospective test.

| Source amplitude | 480–720 one-way excess | After return | 600–720 one-way excess | After return |
|---|---:|---:|---:|---:|
|1|8.248|1.185|12.445|1.038|
|.75|4.713|.721|7.548|1.122|
|.5|2.143|.366|3.544|.693|

All six R36 errors decrease in absolute value. Values in ppm. For 480–720 the return estimates divided by amplitude squared are 7.063, 7.097 and 7.109 ppm, so changing source amplitude alone cannot distinguish the return from other terms proportional to incident intensity.

The improvement holds at all three apertures, for the mass-block phase and at a fixed site. The residual itself depends on where the clock is read. In the shorter 660–720 window the full-strength moving result after correction is +.947 ppm while the fixed result is −5.255 ppm. Approximating the difference using only displacement times smoothed centroid velocity divided by c² gives results that change even in sign with smoothing. Test (`path.log`). See [R917](../../round917/path/report.md) for the field calculation. Reproduce with launch.sh followed by detectors.py and score.py. Scores (`latest.log`).
