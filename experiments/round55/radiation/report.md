# Can the early motion of the localized clock predict its later rate?

The [initial-data test](../../round53/independent/report.md) found a discrepancy for steep phase gradients. A small energy fraction moved backward while the central oscillation traveled faster than the total energy centroid. Here we test whether a short observation of the localized clock resolves that discrepancy.

## Protocol and model

The [internal plan](plan.md) preceded these data. For each of ten new tilt strengths from 0.28 to 0.92 we ran X and W slabs at H=1/8 and 1/16. Each pair had a matched stationary reference. The higher-strength subset comprises the six tilts of at least 0.61. Results are deterministic, with closely related parameters and shared controls.

The slab rule is the [five-residue logarithmic wave](../../round52/clock/report.md) with ordinary differences weighted by 0.25, five-step differences weighted by $1/H^2$, tick and microscopic spacing H/5, circumference 160 and nominal $c^2=1+0.01H^2$. The initial Gaussian envelope multiplies carrier and first-residue tag. At longitudinal coordinate z we set the carrier angle to $-Kz/c$ and shift the tag angle by the same amount. Field and velocity use cosine and negative sine of those angles with fixed oscillator scales as in the earlier tilt test. Neither a Lorentz factor nor a moving trajectory is supplied at launch.

The core center is the energy barycenter within 12 units of the circular center. We retain both the field and centered temporal derivative of the neutral component for the carrier phase. The tag phase is the argument of the first residue Fourier coefficient of the field. Both are interpolated at the core center on the same microscopic X branch. We test full histories for phase resolution, amplitude, motion, localization and separation per the plan. This screening can exclude a failed clock even if its fitted slope happens to match.

We first ran to time 40 only. Over 20–40 we measured the least-squares center velocity v and the mean core energy divided by the corresponding rest mean, denoted R. The early predictor uses
$$
p=\sqrt{1-v^2/c^2},\qquad A^2(1.2-0.2\log A)/1.2=pR .
$$
We use the solution near A=1. The isolated clock approximation evolves the 25 internal field values according to
$$
Q''=0.25\Delta_{jr}Q+(-1.1+0.1\log Q^2)Q .
$$
The internal X step increments j, and Y increments r by j, both modulo five. Use neutral initial amplitude A and the unchanged central tag at amplitude 0.01. Predict the two phases at time $pt$. The modeled fixed-site carrier derivative contains the extra factor $1/p$ at a moving envelope peak. A constant phase offset for each channel minimizes error over 20–40. It cannot change a slope. We then froze the predicted phase sequences for 60–240 under SHA-256 `664b875a7bea2f7ae31c16fafd9c84ab8092528db118cfff12af7e50c42db722` before running the full histories. The reruns must reproduce every recorded prefix value.

The comparison labeled initial uses only launch energy and momentum for its slope, following the earlier predictor. Its phase offset is still aligned in the early window for RMS comparison. Static assigns the core energy to a stationary clock. Mass-only estimates its rest energy while omitting slowing. Speed-only keeps amplitude one and slows the clock. Total uses the early speed with whole-packet energy. Extrapolation simply continues each early phase slope. The retrospective full-history diagnostic uses the same oscillator with velocity and core energy estimated through 240. It has access to future data and does not constitute a forecast or a rigorous bound.

## Held-out results

**All 40 moving pairs passed, including all 24 stronger cases.** Each readout had to remain usable throughout the simulation and both late slopes had to be within 0.1% of prediction and closer than coordinate-time rest. Mean absolute relative error was 0.0146% for the carrier and 0.0189% for the tag. Worst errors were 0.0471% and 0.0588%. Mean RMS phase errors were 0.0367 and 0.0542 radians. The largest change of any forecast slope on halving the internal integration step was below 0.000009% relative.

The initial-only comparison passed 8 of 40 and none of the 24 stronger cases. The mean absolute errors were about 0.805% and 0.809%. Neither version without slowing passed any pair. Speed alone passed 18, and speed with total energy passed 38. Replacing total energy with core energy reduced mean absolute error from 0.0572% to 0.0146% on the carrier and from 0.0541% to 0.0189% on the tag. The linear phase extrapolation passed none, although it had the same early phase history. This particular short fit is sensitive to modulation over incomplete periods. The full-history oscillator diagnostic passed all 40 with mean errors 0.0172% and 0.0189%. Because the measured velocity and energy can vary, retrospective averaging need not yield the most accurate forecast.

The early and late fitted speeds differed by less than 0.0004. Late speeds ranged from 0.2426 to 0.6358. The energy fraction beyond the core averaged 0.014% to 2.344% across the late windows. Its largest instantaneous value was 2.773%. At K=0.92 on X with H=1/16, this fraction averaged 2.477% early and 2.344% late. The early core speed of 0.63557 predicted the late 0.63577. Using initial data alone overestimated the two clock rates, with observed-to-predicted relative errors of −2.70% and −2.73%. The early core forecast reduced them to −0.0083% and −0.0117%.

The minimum fractions within radius five were 94.49% for carrier energy and 90.30% for tag weight. The largest observed center separation was 1.980, close to the rejection threshold of two. Peak relative variation of the total energy diagnostic was below 0.0092%. Energy outside the core can include both radiation and extended parts of the clock. These diagnostics alone do not distinguish every component. The short periodic box allows this energy to return.

## Whole-packet tracking

The frozen total-energy comparison still used the speed of the localized core. In a [post hoc control](whole.md) using the circular centroid of the entire energy for both speed and energy, 12 of 40 pairs met the two-rate threshold. Mean absolute errors were 0.192% and 0.197%. Keeping local energy but using whole motion gave 8 passes. Across all trials the early whole-centroid speed missed the late core speed by 0.00345 on average, compared to 0.000130 using the early local motion. In this setup the choice of velocity matters more than the smaller correction from subtracting external energy.

## Longer-box check and limits

After the primary test we repeated tilts 0.72 and 0.92 on both meshes and axes with circumference increased from 160 to 640. [The larger-box plan](long/plan.md) again separated early and late acquisitions. The local forecast passed all eight pairs with mean absolute errors 0.0253% and 0.0250%. The initial-only and whole-motion predictions passed none. At the steeper tilt on X with H=1/16 the external energy averaged 2.53% late. The core moved at 0.63553 compared with a forecast of 0.63556. The favorable outcome therefore survives this change of circumference at the tested strengths. These eight cases reuse previously examined launch parameters.

Changing the phase gradient alone can correlate motion, energy and deformation. The results concern a single neutral launch amplitude, a specific rule with a common leading propagation speed, two phases of one field and symmetry-reduced slabs. The local energy diagnostic and Lorentz conversion are supplied by the observer. These calculations establish a conditional forecasting result, with no inference that an arbitrary physical clock or particle obeys this model. See [reproduction instructions](replay.md).
