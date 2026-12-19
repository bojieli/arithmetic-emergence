# R1254 | Half-period spacing suppresses the clock error

**The prospective cancellation worked in the reduced feedback model.** With two same-sign cycles 360 units apart, each clock and their difference pass the 500 ppm interval and .05 age tests through time 3072 on both meshes. Keeping the same total imposed shift and spacing the cycles by 720 units restores a large residual. This is a delayed response of the chosen equilibrium to scalar forcing. It does not establish the same response in the full graph dynamics.

## Prediction checked on new launches

R1250 (`../../round1250/susceptibility/cancel.csv`) predicted the late sign-odd response by adding two delayed copies of half the response to a single cycle. A component of angular frequency Ω is multiplied by exp(−iΩd/2) cos(Ωd/2) for spacing d. Thus a mode of period 720 is suppressed by spacing 360. The impulse shapes and the comparison windows were [frozen](protocol.md) before the delayed runs. Spacing zero repeats the known [R1253](../../round1253/late) case.

Late endpoints are 1200…3072. The table reports maximum absolute 32-unit rates in ppm for the ordinary, central and central-minus-ordinary sign-odd age errors, h=.25, forward rotation. RMS is for ordinary age.

|Spacing|Predicted ppm|Measured ppm|Predicted RMS|Measured RMS|
|---:|---|---|---:|---:|
|0|551.14 / 277.03 / 574.32|550.40 / 275.85 / 574.28|.036289|.036145|
|360|74.70 / 97.27 / 167.35|74.72 / 97.21 / 167.26|.002873|.002871|
|720|493.06 / 196.49 / 405.97|492.41 / 196.09 / 405.91|.036499|.036414|

The 360 spacing cuts late ordinary RMS by a factor of 12.59 against zero spacing. Peak ordinary and central odd age errors are .005787 and .007826 versus .005760 and .007856 predicted. The complete odd trajectories differ from the predicted ones by at most .000055 age units across modes and pair. The largest 32-unit rate discrepancies on matching endpoints are .315, .361 and .510 ppm. Forecast comparison (`comparison.csv`) · Trajectory checks (`waveform.csv`)

On the coarser h=.5 grid the nonlinear 360 results are 74.95, 97.34 and 167.57 ppm, but that grid's own tangent prediction gives 73.98, 116.45 and 177.87. The corresponding trajectory discrepancy reaches 56.38 ppm. The close quantitative agreement on the finer grid does not hold at both resolutions.

## Actual clocks, each sign separately

Signed worst errors over all intervals with predicted duration at least 32, through time 3072 at h=.25. Age columns combine individual and pair values in the same order. Thresholds apply throughout. End errors alone can hide failures.

|Spacing|Sign|Peak ppm, ordinary / central / pair|Peak absolute age errors|Final signed errors|
|---:|---|---|---|---|
|0|+|+574.8 / +282.4 / −594.3|.09934 / .06700 / .05715|+.09934 / +.06700 / −.03235|
|0|−|+534.8 / +303.1 / +554.8|.10085 / .06552 / .06111|+.01826 / +.02826 / +.01000|
|360|+|−211.8 / −131.2 / +173.2|.01462 / .01028 / .01458|+.00833 / +.00216 / −.00617|
|360|−|+218.5 / +139.4 / −161.4|.01612 / .01187 / .01255|+.00213 / +.00654 / +.00442|
|720|+|+511.0 / +209.0 / −416.5|.08434 / .05395 / .04436|+.08434 / +.05395 / −.03040|
|720|−|+498.2 / +205.3 / −403.1|.08716 / .05135 / .04848|+.00437 / +.01686 / +.01250|

The negative 720 case passes the interval test but fails the age test. For spacing 360 the sign-even contributions have maximum absolute ages .00540 and .00450, comparable to the residual sign-odd values. The delayed test passes on the actual trajectories as well as on their half difference. The primary h=.5 360 worst rate is 218.32 ppm and maximum age .01631. The raw detector also passes the 360 test, at most 220.06 ppm and .01642 age across both meshes. All scores (`scores.csv`)

For the 360 spacing the minimum signal magnitude exceeds .981 of launch on both meshes, with positive phase steps below .199 radians. The smallest fraction of nonneutral energy in radius 24 is .72047 relative to launch and .72720 relative to current nonneutral energy. Relative energy drift is below 1.6×10⁻⁸. Checks (`checks.csv`)

## Setup and validation

Use the R1251 five-field executable source with [R1249](../../round1249/exact/report.md) radial profiles and the R1253 numerical scheme, dt=h/4. Write S(t) for the unit quintic ramp over 96 and D(t)=∫[S(t−112)−S(t−368)]dt starting before both edges. For sign σ=±1 set F(t)=.01σ[D(t)+D(t−d)]. Prepare the spherical scalar wave by adding c F(r/c)/(2r) to the neutral field and c F′(r/c)/(2r) to its velocity. No external forcing follows launch. Predicted age is T=t+F(t). All delays give final T−t=±5.12. Continue the equilibrium mean depletion as C/r beyond the tabulated 1024 and set charged tails to zero. The unperturbed reference runs to 3104 on each mesh.

At radius h, define q from cosine minus i times the sine projection. Use (q+i q̇/m)/2 for forward rotation and q for raw. Invert the matched unforced negative unwrapped phase by monotone piecewise cubic interpolation with no extrapolation. Subtract T. Combine signs after calibration. Half differences are odd, half sums even. Mode indices 0,1,2 mean ordinary, central and central minus ordinary. The column peak32 uses exactly 32 laboratory units and is compared with R1250 only after both cycles. The full signed rate test uses actual predicted duration.

A secant at least 65 predicted units long splits into two shorter eligible secants since the observation gap is below .511. The original slope is a weighted average, so checking lags 62 through 134 samples suffices. An independent enumeration (`all_intervals.csv`) checked all 18,492,321 positive and 18,490,834 negative intervals for spacing 360 on each mesh. Peaks agree within 3×10⁻¹⁴ ppm.

Repeating both moving and reference histories to 3200 on h=.5 increases the outer radius from c times the previous duration plus 86 to c·3200+86, rounded to mesh. Extending the rest alone changes no recorded age. Extending both changes ages by less than 10⁻¹². Lag-zero fields reproduce R1253 within 8×10⁻¹³ across logged columns. Domain checks (`domain.csv`)

Run `bash replay.sh` for stored data and checks. `SOLVE=1 bash replay.sh` also rebuilds the five-field executable and fills missing records. Replay log (`replay.log`) · [Launch code](run.py) · [Scoring](score.py)
