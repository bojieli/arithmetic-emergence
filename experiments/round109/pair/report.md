# Can a second packet detect the self-generated field?

**A small phase shift is detectable in this simulation.** The cleanest early signal comes from the finite range of the new interaction. At later times a predicted neutral contribution can be isolated by control runs, while direct packet overlap dominates the raw signal. This experiment establishes neither a long-range force nor acceleration of a stable body.

## Setup and prediction

Use the [R107 interaction](../../round107/source/report.md) with the full force in both sectors. There is no external drive or neutral compensator. The two initial slices add a compact charged packet of harmonic 1 to the checkerboard and another of harmonic 2 at distance d along W. Both Gaussian widths are .5, truncated beyond radius 1.2. Both use the resting lower cell shapes and previous-slice Floquet phases of R104. Each microscopic step is .2 in space and time. The primary amplitudes are 1 and .1, the separation 4 and the periodic cube has 50 sites per visible axis. We also vary sign, phase, scale, box and separation.

The detector sums the harmonic-2 complex projection weighted by its real magnetic cell inside radius .65 about the initial probe center. At each coupling g in {−.001,0,.001} and source setting, take half the difference of opposite probe signs to reject source-only leakage. Let F(g) be that complex readout with the source present minus the readout without it. Define the phase shift separately by minus the argument of the source-on to source-off ratio. The physical positive-coupling contrast is F(.001). A second diagnostic isolates the part even in coupling,

    E = [F(.001)+F(−.001)]/2 − F(0).

This combination requires three separate dynamics. It is useful for testing the mechanism. A single receiver has access only to the response in the dynamics it inhabits.

Let L be the positive Laplacian, P the counter mean, Q = I−P, D = I−L/C. Denote the tangent acceleration operator by H_n = −L + f′(U_n). Propagate source a and probe b separately with H. Then propagate two additional fields with zero initial data,

    δ² m = H m + D P(a La)
    δ² v = H v + Q[(D m)Lb + L((D m)b)].

The predicted E is .001² times the detector projection of v. The two angular harmonics have zero cross mean at quadratic order, so m is produced by a alone. The probe's analogous field acts on a in harmonic 1 and drops out of the harmonic-2 detector at this order. Charged feedback on the checkerboard vanishes at linear order. The predicted path is the full term proportional to g² times source amplitude squared times probe amplitude. The forward prediction uses the same stencil but no nonlinear trajectory measurements. In the nonlinear runs the full gradient is evaluated at every tick, and both packets evolve freely.

## Early signal and causal reach

At separation 4 the source center lies 20 micro steps away. The initial support extends 6 steps and the detector extends 3 along W. A charged wave using stride-five links needs at least three ticks to cross the remaining 11 steps. The added coupling spans up to two links per tick. A periodic image cannot reach the aperture in two ticks in the primary box, since the opposite path has 30−6−3 = 21 steps. The code records conservative lower bounds on image arrival, not measured arrival times.

At tick 2 the linear source leakage at the aperture is exactly zero. The leading contribution can be identified directly. At tick 1 the source writes dt² g D P(a₀ La₀) into the neutral field. Applying D again extends its reach, and the L((D m)b) term couples this field at the nearest probe sites into the detector. Its leading detector response is proportional to dt⁴ g² L[(D² P(a₀ La₀)) b₁]. This explanation requires neither an established static field nor a long propagation time. The two tangent packets already have a small overlap somewhere outside the aperture at tick 2.

The primary predicted complex magnitude at tick 2 is 9.4181 × 10⁻¹⁴. The observed E magnitude is 9.3926 × 10⁻¹⁴ with complex residual 2.59 × 10⁻¹⁶. To move farther above subtraction error, three follow-up trials use amplitudes 5 and .5 over four ticks. At tick 2 in the 60-site box the positive-coupling phase is 6.02696 × 10⁻¹³ radians, compared with the leading prediction 6.02719 × 10⁻¹³. The zero-coupling contrast is zero. Reversing the source gives 6.02750 × 10⁻¹³. Increasing the box to 80 gives the same value as the original positive launch. The measured magnitude increases close to 125-fold, as expected under a fivefold rescaling of a cubic term.

## Later signals and contamination

All seven 24-tick comparisons pass the preregistered 10% relative time-series error criterion for E. The largest norm of the complex residual divided by the prediction norm is 2.15 × 10⁻⁶. Agreement is a consistency check for the perturbative decomposition. Both calculations use the same geometry and floating-point stencil.

At tick 24 in the primary case the positive-coupling source-on phase shift is −2.158 × 10⁻⁷ radians, while the γ = 0 control gives −2.077 × 10⁻⁷. Reversing the source changes the positive-coupling phase to +1.918 × 10⁻⁷. The even phase combination remains −8.001 × 10⁻⁹ for both, as predicted. Halving both amplitudes reduces this phase to −2.000 × 10⁻⁹. At separations 3 and 5 the corresponding terminal values are −2.406 × 10⁻⁸ and −1.718 × 10⁻⁹ in different boxes. These are transient aperture phases and cannot be fit to a static force law.

For each tangent packet compute the square root of the counter-summed squared field at each visible site. The normalized inner product of those two nonnegative spatial profiles rises from zero to .000468 at tick 2, .0458 at tick 8 and .618 at tick 24. At tick 24 the aperture contains 1.43% of the source field norm and 8.82% of the probe norm, measured as square roots of local to global squared amplitudes. The predicted interaction is then much smaller than the zero-coupling signal in time-series norm. The earliest possible periodic image effect through the full coupling is tick 3 for the 50-site box. Increasing to 60 changes the terminal even phase to −7.747 × 10⁻⁹, about 3.2%. No infinite-volume or late-time convergence is claimed.

## Replay

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. The Python standard library calls a temporary C++17 executable. Each nonlinear raw.txt row records case, source switch, probe sign, coupling sign, tick, and detector real and imaginary parts. Rows with probe sign zero record the tangent detector, predicted complex coefficient before multiplying by g², overlap, source leakage, probe retention and aperture neutral mean before multiplying by g. The score function writes results.json. Use `python3 -c 'import run; run.score()'` to reanalyze saved data. Cases 7–9 are follow-up numerical resolution controls. All detector phases are differential. This experiment did not estimate a change of trajectory or demonstrate a universal sign for the raw response.
