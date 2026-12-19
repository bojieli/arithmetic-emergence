# A focused three-dimensional clock can pass both endpoint tests

At the chosen focus time, a single launch design kept over half of the physical intensity and charge inside a radius-four ball while recovering **95.76–96.19% of the relativistic delay** along its measured charge center. A second observer traveling on a line specified at launch registered 99.87–100.19% of its own predicted delay. Both passed at the held-out wave numbers .15 and .20 as well as the screening value .10.

This result depends on the observation time. At k = .20 the measured-center clock recovered approximately 75% of the predicted delay by time 5, 115% by time 15 and 96% by time 30. The earlier discrepancies matter even though its largest cumulative error relative to total path time was under .5%. This is a designed transient focus. The experiment leaves continuous proper-time tracking and binding open.

## How the two tests compete

In the [R146 launch](../../round146/focus/protocol.md), broad momentum support allows a smaller spatial focus. The [R148 timing study](../../round148/age/report.md) found that a narrower spectrum brought the accumulated phase delay closer to the path prediction. We tested whether these requirements can be met by the same freely propagating clock. We used the original d = 8 affine lattice with five magnetic bands and a fixed transverse tile profile. Its step in time and space is .025. There is no nonlinear binding potential in this calculation.

Each coordinate contributes one independent initial Fourier amplitude

    exp[−(p − k)²/(4s²)] exp[i 30 √(μ² + c²p²) + i ℓp].

The intensity spectrum has standard deviation s before truncation. The parameter μ specifies the initial focusing phase. It does not change the mass or the evolution rule. The two transverse coordinates have k = ℓ = 0. Along the motion use ℓ = 30 c² k [1/√(m² + c²k²) − 1/√(μ² + c²k²)] with the common clock gap m. Canonical momentum initially equals −.90i times the amplitude everywhere. Each parameter set includes a rest launch prepared with the same widths and chirps.

We first measured at k = .10, reserving .15 and .20 for the selected launches. The original isotropic baseline had already been examined at these speeds. With s = .18,.20,.22,.24,.26,.28,.30,.35,.40 and μ = .55,.65,.75,.85,.95 applied equally to all axes, **none of 45 settings passed both criteria** at k = .10. For the measured center, eight settings passed the delay ratio and twelve passed enclosure. Even the upper enclosure bounds ruled out joint success among those eight. This finite search does not prove impossibility throughout the isotropic family.

After that screen we allowed the transverse and axial spectra to differ while keeping the preparation separable. We tried transverse (s,μ) pairs (.30,.65), (.35,.70) and (.40,.75) and all axial combinations of s = .12,.16,.20,.24 with μ = .70,.80,.90. Of these 36 launches, three passed for the measured center, nine passed for the line specified at launch and two passed for both.

The ranking used the smaller of two margins. One margin is the smallest lower enclosure bound across rest and moving cases minus .50. The other is .05 minus the absolute departure of the recovered delay fraction from one. We also required monotone angles, subluminal displacements and a maximum cumulative age discrepancy of at most 1% of final path time. The joint rank takes the worse observer margin. The frozen selections (`heldjobs.json`) were recorded before computing either held speed for these settings.

## The winning preparation

The launch selected for both paths used transverse s = .30, μ = .65 and axial s = .20, μ = .90. The narrower axial spectrum limited phase dispersion along the direction of travel. Wider transverse spectra helped keep the ball populated. This provides a counterexample to a strict tradeoff at focus within the tested family.

At L = 120 and Fourier indices −24 through 24 per dimension, the measured-center results at k = .10, .15 and .20 were respectively

* Recovered delay fractions .9592, .9605 and .9618.
* Physical intensity lower bounds .5254, .5231 and .5193.
* Physical charge lower bounds .5536, .5450 and .5333.

For the observer following the launch-based prediction the corresponding results were

* Recovered delay fractions 1.0018, 1.0012 and 1.0000.
* Physical intensity lower bounds .5228, .5181 and .5130.
* Physical charge lower bounds .5517, .5415 and .5292.

We repeated the held launches with L = 120 and cutoff index 36, then L = 180 and cutoff 36. The latter retains the original physical cutoff with finer momentum sampling. Across all three numerical settings the worst lower bounds on intensity and charge were .51849 and .53223 at the measured center, and .51294 and .52917 on the predicted line. The maximum cumulative age discrepancies divided by final path time were below .481% and .349%, respectively. All phases increased throughout the measurement.

A separate predicted-path optimum used axial s = .24 with the other three parameters unchanged. Its concentration was higher, but measured-center recovery fell below .95 for some launches. The original isotropic optimum (.24,.75) reached only about .92–.93 of the delay at the held speeds. The held data (`held.json`) retain both comparisons.

## What the paths and bounds measure

The first observer uses the circular first moment of the projected signed charge, measured from the evolving field. This needs a global sum at each sample. The second follows the [R146 initial-current prescription](../../round146/focus/prediction.md). Its initial position is the negative spectral average of the derivative of the imposed axial phase. It then moves at c²k/.90, using no timing measurements or later field data to determine position.

These are distinct paths. At k = .20 the first ends at −2.741 and the second at −3.902 for the original resolution. The second observer does not track the measured center to high accuracy. Its better clock ratio concerns its own trajectory. Both trajectories use the field's phase at their respective axial positions. Both use a matched stationary clock to infer age.

For the radius-four enclosure we use the R146 physical bounds in [ball.cpp](ball.cpp). The sphere is centered at the nearest axial site at time 30. We project the five-band solution onto the fixed 5 × 5 tile mode. A tile reaches at most √8 sites from its center, so an inner sphere of radius 157 sites supplies fully enclosed tiles and an outer radius of 163 includes all intersecting tiles. The physical radius is 160 sites. Orthogonality gives a lower intensity bound from inner tiles. Parseval supplies total intensity and momentum norms, including the omitted transverse components. For charge, the possible cross product of residual amplitude and momentum is bounded by their norm product. We also bound the contribution of partly enclosed tiles by Cauchy–Schwarz. This gives a conservative interval for physical canonical charge, which can have local negative contributions. All reported lower bounds use the full three-dimensional field.

## Timing away from focus

We integrate √(1−v²/c²) on successive .1 path displacements. The indicated age comes from inversion of each preparation's rest angle. We divide laboratory time minus indicated age by laboratory time minus the integrated path prediction. The intermediate checkpoints (`checkpoints.json`) show significant changes in this ratio at k = .20.

* At times 5, 15, 20 and 30 the measured-center fractions are .749, 1.152, 1.110 and .962.
* At the same times the predicted-line fractions are .576, 1.101, 1.145 and 1.000.

The small denominator at early times amplifies discrepancies. Nevertheless the variation at times 15 and 20 confirms that endpoint accuracy cannot be extended to the entire flight.

As a calibration-independent check, we directly compared unwrapped phase increments across all six pairs formed from rest and the three moving launches, interpolating at common ages from 0 through 28. On the measured-center paths the rms discrepancy was .27888 radians at equal laboratory time, .02291 at equal relativistic age and .02490 at equal age under 1−v²/(2c²). On the predicted lines these were .21331, .02049 and .02233 radians. Here the exact relation performs slightly better than the leading approximation. The small difference in deterministic traces is insufficient to resolve a universal clock law.

In a further extrapolation the same launch met both endpoint tests at k = .25 at the original resolution. At .30 the lower bound on charge fell to .4990 at the measured center and .4981 on the predicted path. The corresponding upper bounds exceed .55. Thus this conservative test cannot decide whether half the charge remained.

## Reproduction

Run `sh replay.sh` here with Python 3, a C++17 compiler and system LAPACK. It checks the source generation, repeats both screens, repeats selection and verifies the held tests and timing traces. Use `sh replay.sh --score` to rerun selection and checkpoint scoring on stored results. The [initial protocol](protocol.md), [anisotropic extension](anisotropic.md) and [time diagnostic](checkpoints.md) document which comparisons were added after seeing earlier results. The isotropic screen (`screen.json`), anisotropic screen (`axis.json`), held results (`held.json`) and extrapolation (`stress.json`) use s and mu for axial parameters and sx and mx for transverse parameters.
