# R866 · Can the local clock measure acceleration?

**With dense sampling and a time reference, the radius-24 tracker recovers signed acceleration to within .72% for both kicks in both windows.** Its path differs appreciably from the original axis tracker. When intervals are irregular, even a scorer given the true timestamps reaches 2% acceleration accuracy on only 22–47 of 100 masks. Whole-cycle counting survives much better. A phase-coordinate check requiring no timestamps gives a plausible response scale but is too variable on individual irregular records.

## Transfer without tuning

The [protocol](protocol.md) fixes [R839](../../round839/local/score.py) tracking and [R810](../../round810/local/detector.py) learned counting, applied to all eight W archives from R847 and R855. The launch location is supplied. At each retained observation, compute the variance across 125 labels in an axial interval of radius 24 around the previous position, tapering over the last four units. Update once with its weighted mean and interpolate the field using six neighboring taps. Accumulate principal angles of the most recent pair after removing each vector's mean and projecting both onto the top two directions learned from the last eight observations. The dense and sparse tracker and plane updates use no timestamp, frequency, graph or velocity. Spatial coordinates, the aperture, ordering, simultaneous channel values, channel correspondence and initial position are supplied. Interpolation uses the stored axial bank. All local paths stayed inside the available aperture.

### Rate and position

The original R839 comparison requires a maximum position difference below 1 relative to the original axis mass tracker over 0–240 and R796 moving/rest phase ratio change below .003 over 40–200. The two strongest kicks fail both. At their own measured speeds, local clock ratios remain close to the R855 prediction. As R847 demonstrated, changing the sampling path changes the phase rate too.

| Kick | Max position difference vs axis | vs K55 | Local v | R796 ratio change vs axis | Local learned ratio | Learned minus predicted |
|---|---:|---:|---:|---:|---:|---:|
| .25 | .600 | .589 | .282833 | −.000480 | .918013 | −.000094 |
| .40 | 1.271 | 1.114 | .405451 | −.005565 | .822849 | −.000071 |
| .48 | 2.541 | 1.760 | .455543 | −.013756 | .769574 | −.000172 |

For .48 the axis, K55 and R24 speeds are .443477, .457693 and .455543. K55 is the R855 nonneutral displacement-plus-kinetic volume centroid at radius 55. The R24 path is closer to K55 in this velocity comparison. No conserved center is identified here. Position and fit checks (`dense.csv`) and rates (`rates.csv`)

### Dense signed response

Apply the original R855 fit to the local observations. For each observable, difference opposite applied gradients ±.0003 and divide by .0006. Compare measured acceleration per gradient against v²−u² and quadratic phase coefficient per gradient against ω₀ v sqrt(1−v²/u²) with u=.713625356. Here v and rest angular rate ω₀ are estimated on the same detector as the moving phase. All errors are relative. The plane variant uses its own twice-rate harmonic terms. The **regression** has external timestamps even though the local tracker and counter do not.

| Kick | Window | Axis accel. | K55 accel. | R24 accel. | R24 Hilbert phase | R24 learned accel. | R24 learned phase |
|---|---|---:|---:|---:|---:|---:|---:|
|.40|40–200|−2.688%|+.058%|+.609%|+.127%|+.609%|+.753%|
|.40|60–180|−1.444%|+1.992%|+.081%|−3.174%|+.086%|+.518%|
|.48|40–200|−5.577%|+.705%|+.702%|+4.582%|+.713%|+.499%|
|.48|60–180|−7.890%|+1.545%|−.624%|−1.639%|−.615%|+.062%|

Each R24 result meets 2% acceleration, 5% phase and .003 rate tolerances. Dropping harmonic nuisance terms leaves the maximum local acceleration error below .80%. The two high-kick zero-gradient projected retention fractions from R847 are only .830 and .781. These are responses of a local readout of evolving fields. No stable travelling body or physical sensor following that path is demonstrated. R855 fits (`responses.csv`) and learned fits (`plane.csv`)

## Irregular observations

Use R839 seed 839 and 100 masks for each endpoint. Integer gaps are uniform from 1 through 5, with the endpoint retained. Thin the spatial observations **before** updating the center. Compare with each dense R796 reference registered at the first retained index ≥40. Registration is external scoring. Across all eight histories there are 800 comparisons for each endpoint. There are zero π drift excursions for every reference.

| Dense reference | Max drift to 200 / 240, rad | Whole count errors at 200 / 240 |
|---|---:|---:|
| Axis mass | 1.648 / 1.735 | 83 / 107 |
| K55 | .698 / .877 | 11 / 0 |
| R24 | .840 / .803 | 1 / 0 |

These compare different moving paths as well as clocks. With the same masks across gradient signs and the retained timestamps supplied only to the scorer, acceleration is sensitive to sampling, even though every local rate check passes. The following use the masks ending at 240.

| Kick | Window | Median acceleration error | 5th to 95th percentile | Acceleration passes | Phase passes |
|---|---|---:|---:|---:|---:|
|.40|40–200|+.41%|−4.73 to +5.25%|47|100|
|.40|60–180|+.65%|−10.39 to +8.73%|22|87|
|.48|40–200|+1.74%|−4.94 to +7.30%|36|99|
|.48|60–180|−.29%|−13.66 to +10.26%|26|75|

These fractions reflect masks on the same histories, not independent experiments. A phase or position error can remain small in absolute terms yet dominate a second-order coefficient estimated by subtracting two close trajectories. Summary (`summary.txt`) and timestamped mask scores (`masks.csv`)

## Can phase replace supplied time?

In an [exploratory secondary test](intrinsic.md), fit position directly against the local accumulated phase φ. Let s=dx/dφ and A be the signed derivative of d²x/dφ² with respect to the imposed gradient g at zero. The proposed joint motion and clock laws imply, to leading order,

    d²x/dφ² = (x''−s φ'')/(φ')²
    x'' = g(v²−u²),   φ' = ω₀r,   φ'' = 2gω₀vr,   r²=1−(v/u)²
    H = −A − 2s² = (u/ω₀)².

The left side can be measured from positions and local readings alone with known launch registration and signed gradient. It is a squared length per radian squared. The right side uses independent speed and rest calibration, giving 3.07788. This comparison tests a combination of the two proposed responses. It cannot separately recover x'' with respect to external time or separate u from ω₀.

Over 14–62 rad from launch, plain dense quadratic fits give H=2.9844 and 3.1988 for .40 and .48. Corresponding **curvature** errors are −1.55% and +1.65%. On irregular masks, median H is 3.089 and 3.104, but only 19 and 22 out of 100 meet the 2% curvature scale. Dense tracking and counting followed by thinning gives 46 and 67 passes, showing that the sequential observer contributes to the loss. The 20–56 rad interval gives just 6 and 12 passes with fully sparse inputs.

As a further sensitivity test, linearly interpolate each signed position trajectory to the same 0.1-rad phase grid before fitting. The dense H values become 3.0845 and 3.1967. Sparse curvature passes rise to 30 and 27. Neither this interpolation nor monotone cubic interpolation makes individual irregular estimates reliable. Direct fits (`intrinsic.txt`), common-phase fits (`matched.txt`). Inferring physical acceleration from arbitrary order alone remains underdetermined since time reparameterization changes x'' without changing the ordered observations.

## Replay

Run `sh round866/local/replay.sh` from project root. [Primary analysis](assess.py) imports the frozen R839, R810 and R855 methods. [Phase-coordinate fitting](intrinsic.py) and [phase-grid sensitivity](resample.py) are separate from the original criteria.
