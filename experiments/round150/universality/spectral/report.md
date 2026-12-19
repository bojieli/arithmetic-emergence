# A uniform scalar field changes the launch response

**A packet can gain outward speed even in a uniform field.** The outward response survives preparation in the exact positive-frequency sector of the free linearized dynamics. Preparing a probe in vacuum and inserting it into a pre-existing field therefore confounds gradient response with a change in temporal mode. A matched control establishes the size of the effect. Whether the temporal mismatch explains it requires a different preparation.

## What was compared

Both experiments use the same dynamical source and microscopic rule as R150/motion. At t=56, insert a probe a distance 30 along +W from the source and evolve eight units without drive. The signed longitudinal velocity V is the spatially integrated current divided by the probe charge. The primary response is

A = [V(64)−V(56)]active − [V(64)−V(56)]vacuum.

Active conditions are the intact source, its neutral projection at insertion, and an independent uniform neutral field set to 6.61258×10⁻⁵ on both initial slices. Extract the probe by reversing its sign in a paired run. Harmonic 1 overlaps the source sector and the extracted charge can change by up to 3.03×10⁻⁸ fractionally. Harmonic 2 is separate. The two lower harmonics have different dispersion relations, so their central momenta are independently calibrated to the same free initial speeds.

The original preparation sets a single predecessor phase. The spectral preparation applies the previous-slice relation R(L) to the entire spatial profile using a degree-128 polynomial. On the scalar grid its maximum discrepancy was 2.08×10⁻¹³ or less. The free lower spectral bounds including grid margins exceeded .207 and .280 for harmonics 1 and 2, above the polynomial cutoff .16. Initial speeds matched their targets to 2.36×10⁻¹¹ or better. Maximum absolute free drift fell from .0581 to 4.78×10⁻⁹. These are deterministic controls in one discretization at γ=.032.

## Direct and differential responses

All pairs below give harmonics 1 and 2 in units of 10⁻⁷. Positive values point away from the source.

* At rest the spectral response was (−3.978, −4.424).
* At +.25c the response was (+2.007, +1.748), and the uniform control gave (+5.932, +5.891). Their difference was (−3.925, −4.143).
* At +.50c the response was (+5.688, +3.296), and the uniform control gave (+8.783, +6.124). Their difference was (−3.095, −2.828).
* At −.25c and −.50c the direct responses were (−9.801, −10.113) and (−12.091, −9.164).

The two spectral responses disagree by 53.2% at +.50c using 2|a−b|/(|a|+|b|). The uniform component is odd in velocity to within 2×10⁻¹⁰ of the reference rest scale, well inside the 1% target. At both nonzero speeds, subtracting the separate uniform control yields inward shifts for each direction, with disagreement below 9.1%. Opposite-speed averaging also yields inward responses at all three speeds with maximum disagreement 10.7% for spectral and 11.8% for original initialization, satisfying the 20% criterion. Agreement after a subtraction or an average does not establish universal inward motion of individual probes. Neither construction measures the response of an isolated body in one realization.

## Does momentum balance depend on the observable?

A checkerboard carrier reverses the signs of odd-step centered differences on its envelope. For the upper harmonic-2 rest probe, the normalized total impulse residual was near 200% for the previous odd differences. Repeating with even differences of strides two and four gave 0.164% and 0.656%. These fall below the 10% target. Across the lower harmonic-2 spectral launches, absolute residuals stayed below 1.19% and 4.88%. The separate channel impulse and integrated force estimates closed within 2.47×10⁻⁸ of the probe impulse across all harmonic-2 cases. The upper launch still responded outward at rest. A stencil with a smaller net residual does not establish exact continuous translation symmetry or repair the upper sign.

## Verification

Run `sh replay.sh` here to check inputs, regenerate polynomial coefficients, score all raw files and compare output hashes. For a score-only archive, retain `portable.sha256` plus its listed paths relative to the repository, then invoke `python3 round150/universality/spectral/portable.py`. This checks input hashes, reruns the reductions in a temporary directory and compares all fields in five JSON products. A fresh GPU run uses `sh launch.sh original` and `sh launch.sh spectral` on GPU 2 in a separate copy.
