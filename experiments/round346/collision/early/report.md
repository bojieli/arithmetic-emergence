# Earlier impact exposes a first-order response

A shorter neutral sheet arrives earlier, allowing a longer time for the incident field to leave the measurement region. The rest packet still uses the ordinary even spectrum, and the receiver follows the measured charge first moment. The charged detector explicitly rejects direct neutral input. It can still respond to changes in the charged field created by the collision. Readings cover t=15 through 18.5. See [the protocol](protocol.md) and [the previous coast](../coast/report.md).

**Twenty shots passed the stricter physical screens. No clock passed any of their timing tests.** This outcome holds for both the central site and 5×5 tile, with either the center phase or the phase of the axial profile projection. All four observers fail the endpoint test and all 700 positive elapsed-time readings apiece. The observers share the same trajectories and should not be counted as independent repetitions.

## Selection accounting

Five pairs (d,L) were tested, namely (2,40), (2,60), (4,40), (4,50), (6,36). Each contributed four controls, including a zero-coupling pulse and a matched stationary launch, and eight signed impacts. Every zero-coupling charged field archive agrees byte for byte with its pulse-off counterpart. All 40 active records passed the concentration and drift criteria and the original one-percent isolation screen. The table reports the additional requirements.

| Coupling | Absolute pulse amplitude | Shots | Neutral bound below .001 | Resolved kinetic delay | Both |
|---|---:|---:|---:|---:|---:|
| .032 | .10 | 10 | 10 | 0 | 0 |
| .30 | .05 | 10 | 0 | 10 | 0 |
| .30 | .10 | 10 | 10 | 10 | 10 |
| .30 | .20 | 10 | 10 | 10 | 10 |

In the 20 eligible records the maximum normalized neutral diagnostic was .000814 or smaller, steady mean speed magnitude was .00214–.00465, and relative RMS speed variation was 4.58–7.57%. The minimum paired fraction was .56658 or higher. Both axial profile overlaps stayed above .99969. Charge drift was below 3.78×10⁻¹⁵. The kinetic age signal predicted from measured velocities was 6.64×10⁻⁶ to 3.14×10⁻⁵. Changing from 10-point to six-point interpolation altered final ages by at most 2.78×10⁻¹⁰. In the closest case the absolute profile-delay ratio error exceeded 13.64, compared with the 0.05 tolerance. The neutral diagnostic bounds a field norm, not a phase error. This experiment cannot certify that the residual is too weak to affect timing.

## Sign test

A purely kinetic delay for smooth responses from rest has no first-order term in signed incident amplitude. The odd component Tₒ(a)=[T(a)−T(−a)]/2 isolates direct effects that are otherwise lost in sign averaging. For a nonzero linear component, |Tₒ(a/2)/Tₒ(a)| tends to 1/2. A leading cubic term gives 1/8. The [derivation and forecast](odd.md) preceded the earlier-impact runs. These five finite-grid comparisons test the scaling at the two weak amplitudes.

| d, L | Odd measured center ratio | Odd profile ratio | Odd kinetic prediction ratio |
|---|---:|---:|---:|
| 2, 40 | .49925 | .49115 | .12349 |
| 2, 60 | .49926 | .49085 | .12629 |
| 4, 40 | .50047 | .49775 | .12570 |
| 4, 50 | .50049 | .49753 | .12595 |
| 6, 36 | .50073 | .49977 | .12585 |

These values use the tile and compare .05 with .10 at coupling .30. The .05 shots failed the strict isolation criterion, so this comparison alone cannot identify a response of an isolated clock. An exploratory repeat using only the eligible .10 and .20 shots gives .47771–.50061 for the tile center, .38085–.48731 for its profile and .11512–.13153 for the odd kinetic term. The point results are very similar. The response is consistent with a first-order phase disturbance rather than the odd part of kinetic time dilation. Finite amplitudes cannot establish a derivative at zero or determine whether the disturbance arose during impact or from a residual field.

An alternative is to average opposite incident signs before dividing by the corresponding mean kinetic prediction. All ten eligible pairs fail for all four observers. For example the .10 tile-center ratio changes from 1.339 at d2 L40 to −2.191 at d4 L40. The axial profile ratios change from 3.459 to −1.138. Sign averaging does not recover a universal clock here. Together, these measurements show a concrete obstruction to inferring timing solely from large shape overlap, spatial retention or the underlying graph arithmetic.

## Replay

Run `python3 evaluate.py`, `python3 odd.py` and `python3 strict.py` here. In the parent directory run `python3 assess.py early`. Files results.json and pairs.json retain the two physical detectors and both phase readouts. The [portable replay](portable/README.md) covers all d2 L40 records in standard Python. The full CUDA source early.cu writes the tile and point lines alternately at each observation. The initial spectrum and input-file generator are unchanged from the coast branch. Hardware queue assignments changed in progress to balance device availability. The launch order and assignment do not enter the deterministic analysis.
