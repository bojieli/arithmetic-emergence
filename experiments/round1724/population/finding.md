# A clock that remembers its amplitude

[The ordering counterexample](../../round1716/margin/finding.md) rules out a single shared monotone function of the first averaged sensor phase for the two tested pulse orders. On those same records the worst sensor rate error fell from 950.33 to 379.02 ppm when the readout also tracked the power in both directions of rotation. These are exploratory results on two coarse directions.

## What the observer measures

For each rhythm separately, form the two rotating components from the complex displacement and its measured velocity. Average the forward phase, the logarithm of total power and the fraction of power rotating backwards over 49 observations spanning 24 simulation units. For the sensor this costs 16 units of delay, including four for the velocity estimate. Use the averaged phase to look up a baseline age and both expected power measurements on a single undisturbed trajectory. Call the two differences from the expected values d and b.

The final reading is the baseline age plus a linear combination of d, b and their two cumulative integrals with respect to baseline age. The integrals start at the first scored reading. Each rhythm uses its own observations. Pulse labels and the analytic lapse are used in evaluation, with no pulse label input to this readout. The estimator assumes the standing family, half-unit recording cadence and a shared launch convention.

## What was fitted

The reference template (`../../round1722/frozen/template.bin`) comes from unforced coarse 4401 only. The four coefficients per rhythm and site were trained on six undisturbed directions and the two signs of the F pulse at 12000 on 4401. Earlier measurements guided the model choice. The original fit using only 4401 missed 500 ppm on the 4405 sensor, reaching 534.97 ppm. Adding the five undisturbed histories reduced the worst sensor error across those six directions to 389.89 ppm.

## What was tested

Worst absolute or differential error in ppm over all recorded intervals of at least 600 simulation units, from 1204 through 19176, relative to the analytic incident lapse. All rows use h=.5 and dt=.125. The noisy column takes the maximum over both uniform noise levels after permutation and reconstruction.

| Histories | Directions | Core | Sensor | Noisy sensor |
|---|---:|---:|---:|---:|
| Single pulse at 12000, both shapes and signs | 4401, 4404–4408 | 402.40 | 389.89 | 389.84 |
| Opposite pulses at both spacings, both orders | 4401, 4407 | 440.56 | 379.02 | 379.07 |
| Isolated later pulses, both signs | 4401 | 277.15 | 298.90 | 298.90 |

Clean scores (`snapshot.txt`) and noisy scores (`../../round1725/noisy/snapshot.txt`) continue to update as more runs finish. The table describes only the records listed. These tests do not establish convergence under grid refinement, precision for shorter intervals, or agreement under arbitrary disturbances. [Earlier arrivals](../../round1726/early/protocol.md) test the frozen rule prospectively.
