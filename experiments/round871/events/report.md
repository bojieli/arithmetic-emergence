# R871 · Motion indexed by local crossings

**A coordinated three-run experiment can measure signed position curvature against local phase without numerical time labels.** In the frozen follow-up, 200/200 and 198/200 fresh masks met the 2% curvature criterion for kicks .40 and .48. Independent acquisition gave 33/200 at each kick. The original full-cycle primary test failed. The successful variant needs subcycle information, recentering and a common observation schedule. It establishes neither absolute acceleration nor independent synchronization.

## Data and observable

Reuse [R866](../../round866/local/report.md) W axial banks from R847 and R855. Each kick has three runs with imposed gradients 0, +.0003 and −.0003. Begin at the supplied center. At a retained acquisition, use the 125 simultaneous real channels within 24 spatial units of the previous center. Interpolate six axial taps at the new centroid. Remove the channel mean, normalize the launch vector for one axis, then normalize the orthogonal component of the next observation for the other. These two axes stay fixed. Project each observation to a complex number q. Add principal increments arg(qᵢ q*ᵢ₋₁) from zero to obtain signed angle φ. No channel graph, frequency, velocity, time label or elapsed step enters this detector.

A complete cycle crosses the positive real ray from below. Extra sections split a turn into eight. Linear interpolation in observed angle estimates crossing positions between two bracketing observations. Several sections can fall within one gap, so 65 interpolated labels do not give 65 independent samples. The count requires no skipped windings, which ordering alone cannot guarantee. Synthetic checks (`tests.txt`) recover three imposed response scales and illustrate invisibility of an inserted whole turn per gap.

Fit position quadratically against section angle. Let s denote the zero-gradient slope at the middle angle and A the difference between the two signed curvatures divided by .0006. From the joint response hypotheses used in R866, to leading order in gradient g,

    x'' = g(v²−u²),  φ' = ω₀r,  φ'' = 2gω₀vr,  r² = 1−v²/u²
    d²x/dφ² = (x''−s φ'')/(φ')²
    A = −(u/ω₀)² − 2s²
    H = −A−2s².

The measured H uses position, phase and gradient. The scoring reference H₀=3.0778794 comes from the external R866 calibration. Curvature error is −A/(H₀+2s²)−1. Subtracting 2s² amplifies fractional error in H, so a pass on curvature need not yield a 2% H estimate. Only this combination of motion and clock responses is tested. A monotone change of time leaves the measured curves unchanged and generally changes x''.

## Original test and diagnosis

The [primary protocol](protocol.md) used a single variance-centroid update with four-unit edge taper at R24, then whole turns 3–9 and the same 100 masks ending at frame 240 as R866. The strict detector (`summary.txt`) rejected any negative step anywhere. At .40 and .48 it accepted 85 and 21 masks and passed 4 and 2, counting rejects as failures. Even the dense .48 sequence had a reversal. Linear interpolation at the zero of the oriented component also failed. More than 98% of centered channel power remained in the learned plane.

First forward passage (`passage.txt`) subsequently relaxed this gate. Across 300 sparse histories per kick, no full turns were missed or repeated in 3–9 and no reversals occurred inside that band. Direct errors were −10.98% and +11.42% dense, with only 4/100 passes each sparse. Successful cycle counting gives little protection against position error in a second derivative.

Where the three acquisitions correspond index by index, form a first-order fixed-phase difference at each observation,

    D = x₊−x₋ − s(φ₊−φ₋).

Interpolate D at the **zero-gradient** crossings and fit its curvature divided by .0006. This subtracts apparent position change from comparing unequal phases. It assumes the unperturbed position slope is approximately constant over the fit. The strict run allowed a changing local slope. The first-passage and later runs use one zero-gradient midpoint slope. No supplied speed or response scale enters D. Direct controls interpolate signed trajectories separately.

For paired eighth turns over cycles 2–10, sparse R24 yielded 61/100 and 49/100. Tracking dense records first and then thinning gave 100/100 on both, motivating a [recentring test](lag.md). Read the same radius 24 once per retained observation. Within those data, repeat the centroid update six times with radius 16 tapering over the last four units. This changes spatial weighting as well as lag, so the gain cannot be attributed uniquely to either. Exploratory masks (`lag.txt`) gave 100/100 at both kicks, then 100 and 99 on seed 871. The narrower 3–9 window gave 88 and 91, then 79 and 92. The extended window and aperture were selected after inspecting the earlier results.

## Frozen mask check

[Confirmation](confirm.md) fixed the recentered tracker and 65 eighth-turn labels from cycles 2 through 10 before drawing seed 872. Acquisition gaps uniform 1–5 with endpoints retained. The trajectories themselves are reused. Pass criterion ≥90% within 2% on each kick. Values below give the 5th, 50th and 95th percentiles. Detailed scores (`confirm.csv`) and crossing audit (`audit.csv`)

| Kick | Method | Curvature passes /200 | Curvature error (%) | Median H | H passes /200 |
|---|---|---:|---|---:|---:|
| .40 | Paired D | 200 | −.50, +.38, +1.15 | 3.101 | 179 |
| .48 | Paired D | 198 | −.71, +.57, +1.57 | 3.119 | 126 |
| .40 | Direct, shared mask | 172 | −.84, +1.01, +2.54 | 3.138 | 92 |
| .48 | Direct, shared mask | 126 | −1.26, +1.19, +4.58 | 3.164 | 62 |
| .40 | Direct, independent masks | 33 | −19.33, +.70, +21.07 | 3.120 | 17 |
| .48 | Direct, independent masks | 33 | −14.83, +1.49, +17.81 | 3.186 | 12 |

Independent masks use draws j, j+1 and j+2 modulo panel length. This precludes forming simultaneous D. With gaps 1–7, paired passes fell to 96 and 90 per 100, independent to 9 and 4. No repeated or missing section labels or clipped apertures occurred in either panel. Largest observed principal increment was 2.816 rad. Negative steps elsewhere reached −.432 rad, so a globally monotone clock still fails.

The acquisition hardware supplies matched observations, a known launch, spatial coordinates, simultaneous channels, a moving aperture and the signed gradient scale. The final fit uses the full crossing window, although events themselves can be declared on arrival of the second bracketing frame. The two high kicks retain only .830 and .781 of the R847 projected quantity. These are readings on evolving fields. A free-standing material detector, a universal law across preparations and a way to replace independent synchronization remain open.

## Replay

Run `sh round871/events/replay.sh` from project root. Uses the R417 Python environment or the executable specified in PYTHON. Raw histories stay in their original folders. [Primary](crossing.py), [first passage](passage.py), [local iteration](lag.py), [fresh masks](confirm.py).
