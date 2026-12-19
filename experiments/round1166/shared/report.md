# Can two different waves agree on the same moving trajectory?

**The choice of trajectory changes whether the equal-width pair meets a 500 ppm tolerance at half speed.** Across more than eleven million overlapping intervals the worst difference fell from 1494 ppm on a straight trajectory to 396 ppm along the path inferred from the higher frequency wave. Using the lower frequency wave to define the path instead gave 671 ppm. The arithmetic mean of both paths gave 460 ppm. Our forecast that the mean would fail was wrong.

Each field evolves separately. We sample both solutions at exactly the same times and positions, calibrating each from its own rest history. The detector steering uses the [R1143](../../round1143/recenter/report.md) delayed intensity estimate. An initial phase gradient estimates speed, then a tapered spatial aperture extending 160 units on each side supplies corrections with a 480-unit delay. We check that the steering samples can reach the detector in time at unit signal speed. Phase samples use eight axial sites, with a 14-unit allowance for delivery. Combining two simulated trajectories is an offline comparison. The experiment assumes synchronized launches, access to the spatial signal and no interaction between the clocks.

## Peak absolute difference in ppm

L denotes the lower frequency wave, W the higher one. Both start at width 70. Percentages denote the weight given to W in an average of steering positions. The straight reference uses the same end time as the other columns. We use all integer endpoints from 2000 through 7986 separated by at least 1000 units of accumulated proper time, calculated from successive detector positions. Grid spacing is h and the solver time step is .05.

| Speed | h | Straight | L only | 50% W | 75% W | W only |
|---|---:|---:|---:|---:|---:|---:|
| .5 | .5 | 1494.27 | 671.32 | 460.30 | 396.79 | 396.20 |
| .5 | 2/3 | 1377.98 | 609.09 | 409.74 | 386.05 | 387.26 |
| .3 | .5 | 447.07 | 230.42 | 161.60 | 143.12 | 142.58 |
| .3 | 2/3 | 439.71 | 223.28 | 155.46 | 138.34 | 140.00 |

At half speed on the equal-weight path, the individual errors against path duration reached 23.69 ppm for L and 470.34 ppm for W. A third wave S at W's frequency with width divided by the golden ratio reached 38.26 ppm. The W versus S gap reached 437.64 ppm and S versus L reached 28.01 ppm. Every one of these six comparisons stayed below 500 ppm across 11,674,651 eligible intervals. The direct W versus L gap over the whole span was 93.64 ppm. The longest interval alone gives an incomplete picture.

The [first test](protocol.md) used W steering, already known to improve the individual W reading. The [transfer](transfer.md) checked alternatives after seeing those results. The [fixed-path contradiction](../../round1146/common/spatial-results.md) for monotone calibration remains applicable on that path. Moving the measurement point changes both the signal read and the duration being tested. No discrepancy here establishes a universal law or an obstruction for all possible clock designs. At the second grid the half-speed test (`transfer.5.log`) confirmed the predictions for L and W steering. The equal-weight path also passed, with peak discrepancy 409.74 ppm. [Time refinement](joint.md) remains pending.

Run the following with the R408 Python environment in this directory. Data archives contain the axial field within 36 nodes on either side of the nominal sample and the steering positions. Extraction scripts need the original remote field arrays. No remote access is required for the scores. The h=.5 rest traces from R1141 and R1147 match the nominal R1137 and R1138 records and are reused for speed .3.

    python score.py >score.log
    python mean.py >mean.log
    python transfer.py half >transferhalf.log
    python transfer.py .3 >transfer.3.log
    python transfer.py .5 >transfer.5.log

Individual and pair results (`score.log`) · Path averages (`mean.log`) · Lower speed (`transferhalf.log`) · Second grid (`transfer.3.log`).
