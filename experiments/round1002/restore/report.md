# R1002 · Clock memory after restoring the scalar field

**The raw W−P disagreement persists after restoring the scalar mean.** Its odd part drops 32%, from 3370 to 2293 microtime. The R941 readout shrinks the same gap by 93%, yet its two individual polarities differ from agreement by 2656 and 3134 microtime. None of the five fixed readouts gives a W−P odd gap below 100 microtime on either grid.

## Matched comparison

Use R999's common waveform and peak ±.0031655. Hold the clock coefficients, alignment to the launch k2 vector, unit sampling and the observation interval 2096–2176 fixed. For each initialization and step use its own isolated phase lookup, common isolated W coordinate and shape references. Age shifts are launch-relative means in millionths of a simulation time unit. Reverse the sign of the scalar drive, keeping the initial body fixed. Odd is half the difference of the two age shifts and even their average.

Following [R995](../../round995/radial/control.py), keep nonuniform channel profiles and their physical taper from 80 to 96, then restore the equally weighted mean over 125 channels. The measured initial mean velocity is numerically zero. Use the radial profile to wave radius 400, continue the last value times 400/r and taper smoothly at 2550–2710. The radius coordinate is physical radius divided by .712768189823743. Initial center means relative to vacuum are −.04023 W, −.09818 M and −.10088 P. Their tail coefficients are .8880, 1.4458 and 1.4523 respectively.

Both cases evolve the full 2817-site radial grid through time 2184 with h=1. The previous shrinking-domain stripped scores are reproduced exactly. Carrying the P tail without taper to the last two boundary sites changes no saved center samples for either sign or isolation. See tail control (`tail.txt`). Using stripped W as coordinate for the restored clocks changes any reported signed age by at most 1.91 microtime. The projected phase and corrected increments stay monotone. The minimum normalized launch overlap exceeds .9994. All controls use the same numerical dynamics. Restoration changes launch energy and the initial scalar environment. The nonuniform channels retain their original taper. There is no exact periodic orbit or equal-energy claim.

## Fixed waveform and readouts

|W−P age difference|Raw|R941|Ridge|LS|Minimax|
|---|---:|---:|---:|---:|---:|
|Stripped odd, dt=.0625|3369.6|3475.1|3368.5|3369.1|3368.7|
|Restored tangent, dt=.0625|2292.0|161.9|2826.1|3011.7|2841.9|
|Restored odd, dt=.0625|2293.0|238.6|2826.6|3013.3|2843.0|
|Restored even, dt=.0625|−560.7|−2895.0|−244.7|−402.5|−324.4|
|Restored odd, dt=.04|2308.7|194.0|2820.9|3005.6|2834.5|
|Restored even, dt=.04|−557.4|−2890.2|−245.7|−406.3|−326.5|

The R999 constraints applied to the stripped orbit. At restoration the 15 derivatives cease to vanish. The forward variation (`forward.txt`) predicts W/M/P raw shifts +360.28/−1230.53/−1931.74 and R941 shifts +305.33/−1389.05/+143.47. The P correction therefore contributes +2075.21 to the projected linear response, largely cancelling W−P while leaving M far from W. Nonlinear R941 M is −1389.67. The other four detectors have less than two microtime difference between predicted and nonlinear W−P odd gaps at matched dt. See nonlinear results (`nonlinear.txt`).

## Dependence on when the pulse arrives

After the common waveform comparison I recomputed all six adjoints per restored clock. A generated loop originally changed the number of graph neighbors along with the number of sensitivities. I discarded the invalid run and fixed the loop before using any derivatives. The corrected derivatives (`sensitivity.txt`) agree with independent forward evolution on the common waveform to .000018 microtime, including all 15 feature effects. The stripped replay also matches the archived R987 sweep to .000001.

The isolated records (`isolation.txt`) show much less intrinsic drift after restoration. Standard deviations of phase about a global linear trend for W/M/P are .02537/.03919/.04524 rad stripped and .000705/.000178/.000727 rad restored. Sampling central k2 norms at matching cycle crossings after 155 gives relative SD .711%/3.276%/4.124% stripped and .121%/.039%/.079% restored. These are diagnostics of a closer approach to periodic motion.

![Sensitivity of inferred clock age to arrival time](arrival.svg)

For a separate 552-unit zero-area pulse from R987, vary onset by single units over 155–1259 and hold the age epoch fixed. Each entry shows the SD across 1105 onsets, stripped → restored, in microtime.

|Clock|Raw|R941|Ridge|
|---|---:|---:|---:|
|W|201 → 197|50 → 56|63 → 73|
|M|4497 → 1990|976 → 374|578 → 598|
|P|4964 → 3110|2556 → 335|473 → 430|

The large variation with delay in the original P correction is sensitive to the initial mean. The restored P R941 response still ranges from −657 to +539 and crosses zero nine times. In the separate R994 family of 1557 unit-area probes, raw SD ratios restored/stripped are .857 W, .495 M and .712 P. An exploratory lower bound (`span.txt`) allows any five constant coefficients and any constant target. Minimizing the response span over these translates gives W .801 → .944, M 7.253 → 1.823 and P 3.965 → 1.980 in parts per thousand. LP dual bounds agree to numerical precision. These auxiliary bounds never replace the coefficients in the actual age test.

## Separating the delay of a pulse from the age of its disturbance

The sweep confounds when the pulse starts with how long the detector has had to respond. I ran an additional first-order forward calculation at starts 155, 706 and 1259 for M and P. Each pulse takes 552 time units, with first evaluation at 285 after clearance and last at 365. Each reading still measures the accumulated age since launch.

Using the earliest pulse and moving an 81-frame average over raw projected age from 992–1072 up to 2096–2176 gives three zero crossings for each restored body. M spans −2666 to +3222 and P spans −4628 to +5195. Descriptive single sinusoids account for 97.8% and 97.5% of the variance respectively at periods roughly 680 and 737. The record spans less than two such cycles. These frequencies describe measured transients (`transient.txt`) with a cubic phase inverse, without establishing asymptotic periodicity. They closely match the slow modulation in the independent adjoint delay sweep over compact drives, roughly 692 and 733.

![First variations aligned to clearance](post.svg)

The three-start comparison gives these ranges of mean inferred age in microtime across the three starts. Fixed end uses 2096–2176. Fixed lag uses the 285–365 interval after each pulse clears. Forward measurements (`lag.txt`) and adjoint checks (`lagcheck.txt`) agree within .000002 at fixed end for all five readouts.

|Clock|Preparation|Raw fixed end|Raw fixed lag|R941 fixed lag|Ridge fixed lag|
|---|---|---:|---:|---:|---:|
|M|Stripped|10473|3706|652|79|
|M|Restored|4185|73|20|6|
|P|Stripped|11183|4273|2521|336|
|P|Restored|5295|128|73|11|

For raw age over all 366 samples after clearance, subtract the three-onset mean trajectory at each lag. Divide the RMS deviation by RMS of all three trajectories, without centering each record. This relative discrepancy (`collapse.txt`) fell from 46.20% to 1.22% for M and 48.70% to 1.83% for P. Thus restoring the scalar field gives a much more reproducible response as a function of time since clearance. The response itself still oscillates. Measuring at one common late epoch folds that oscillation into the apparent dependence on launch. This exploratory additional panel covers three starts of one pulse in the first variation only.

## Interpretation

Restoration substantially suppresses the isolated amplitude drift and reduces the optimized translate-family lower bounds for M and P. It does not create a time-independent clock. At a fixed observation epoch the corrected response continues to oscillate with arrival time, especially for P. A zero-area pulse can therefore be hidden from the net incident integral while leaving a history-dependent finite-detector response. The restored initialization is an approximation to a periodic solution using the specified outer tail, and the reported nonlinear ages include the chosen launch phase and fixed observation epoch.


Run `bash round1002/restore/replay.sh` to verify primary comparisons and rescore the delay sweeps. Add `all` to regenerate simulations, forward variations and adjoints. The compact archive retains R1002 kernels, the 1/16 restored histories, matched outputs (`matched.npy`), post-pulse traces (`post.npy`) and frozen scores. Replay uses archived R999 stripped histories, whose age scores agree exactly with the extended grid. Finer-step and temporary forward histories require full replay after space-saving cleanup.
