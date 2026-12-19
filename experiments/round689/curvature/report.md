# R689 · Time ratios from equal-time field geometry

**The known local acceleration law sufficed to correct clock chirp without measuring velocity or a sampling interval.** All 54 pulse exchanges passed the .01-cycle criterion under each of five irregular sampling patterns. Four new simulations supplied twelve of these exchanges. Removing the force contributions from neighboring axial sites left 21 of 54 exchanges passing per pattern. The measurement assumes access to synchronized nearby fields and the relative coefficients of the acceleration law.

## Local identifiability

Let q(u) be a vector of observed configurations along an ordered path, with any smooth increasing parameter u. F is the corresponding linear projection of the acceleration computed from the *full required spatial stencil*. At a regular point the chain rule gives

    F = q″(u) u̇² + q′(u) ü
    P = I − q′ q′ᵀ / |q′|²
    u̇² = (Pq″ · PF) / |Pq″|² .

The last expression follows by eliminating the unknown tangential acceleration. It gives a unique positive speed for increasing u if Pq″ is nonzero, PF is parallel to Pq″ and the coefficient is positive. With an arbitrary unknown global positive normalization of F, ratios of integrated intervals ∫du/u̇ are unchanged. Local unknown gains on F that vary along the path generally break this result. Without an arrow of traversal, time reversal remains possible. A straight path or a single scalar coordinate gives no normal information here. In a straight segment, integrating the tangential equation can require initial speed or a boundary condition. Sparse finite samples also require a smoothness model or error control.

Here Z is the complex k2 projection of the real X fields at A, q = (Re Z, Im Z), u = θ = arg Z unwrapped in radians and b = log |Z|. Since Z′/Z = b′ + i, the radial equation minus b′ times the imaginary equation gives

    θ̇² = [b′ Im(F/Z) − Re(F/Z)] / [1 + (b′)² − b″] .

The [observer](observer.py) computes b′ and b″ by cubic spline in angle. It trapezoid-integrates the inverse speed over angle and locates the half-duration phase. No ordered index difference acts as a time increment. The sensor's nonlinear construction of θ is used only to parameterize a two-real-dimensional linear projection. Projecting onto the scalar angle alone and taking its acceleration directly from the force would miss velocity-dependent terms.

## Inputs and scoring

The [solver](pulse.cpp) repeats [R685](../../round685/cycles/report.md) with the same physical staggered pulses and native clocks. The new output retains positions alone, plus detector readings for scoring. At each requested A snapshot the observer obtains 25 real fields at each of 19 axial sites, 475 scalars in total. These are the center and offsets ±1,4,5,6,9,10,11,14,16. It uses the known relative seven-hop coefficients, lattice spacing, and projection weights. The powered emitter adds equal momentum to every transverse residue. That kick has zero k2 projection, so the unforced k2 acceleration is still the correct one, including indirect coupling via X.

The transducers still operate on the full evolution, record their phase at transmit center and peak reception and pair the four readings. The A observer receives its two endpoint phase markers and snapshots bracketing the interval. It estimates the A phase to subtract from the B mean for the offset. Scoring compares this with the mean of A's phases simultaneous with B reception and transmission. B's phase cancels from that error. The simulation step and velocity are private to the dynamics and evaluator. Quadratic interpolation of peak events uses equally spaced adjacent detector samples, an apparatus assumption inherited from R685. The observer is not regenerating these triggers from sparse snapshots. Unknown packet width, path length, oscillator period and absolute force normalization are unused.

Protocol and executable inputs were [frozen](freeze.sha256) before replay and holdouts. A random force multiplier spanned 10⁻³ to 10³. The drift condition uses independent random gaps of 1–4 steps over one half and 1–12 over the other, swapping the denser half on alternating seeds. The stress condition raises 12 to 30. The observer has no gaps or timestamps. Every first-fourteen trajectory reproduces the stored R685 neutral A signal and detector tags within the [replay checks](run.py). Cases 14–17 were new. Repeated observations are sensitivity tests, not independent physical trials.

## Measured errors

| Observer and condition | Passed / records | Worst absolute error in cycles |
|---|---:|---:|
| Configuration curvature, varying cadence | 270 / 270 | .005858 |
| Same, new cases alone | 60 / 60 | .005095 |
| Configuration curvature, stress gaps | 270 / 270 | .006237 |
| Configuration curvature, full sampling | 54 / 54 | .005792 |
| Count midpoint, varying cadence | 0 / 270 | 1.866590 |
| Count midpoint, full sampling | 54 / 54 | .005791 |
| Phase midpoint, varying cadence | 105 / 270 | .112926 |
| Curvature with transverse-only force | 105 / 270 | .114188 |

Scores (`scores.csv`) include a check directly targeting clock reconstruction. At A's phase halfway between its send and return readings, elapsed duration as a fraction of total duration differed from the simulated ratio by at most 2.505×10⁻⁵ under drift, 1.582×10⁻⁴ in stress and 1.869×10⁻⁶ with full sampling. Changing the unknown force normalization altered the drift-case midpoint by at most 1.43×10⁻¹⁴ cycles. The smallest dimensionless curvature denominator in clean drift was .833. These trajectories are well conditioned compared with straight motion. Finite turnaround and asymmetric flight still contribute to synchronization error even if the local interval is known exactly.

### Noise and smoothing

Independent Gaussian errors affect the spatial X snapshots only. The exact phase markers are held fixed. Against a prepared carrier deviation of order 10⁻⁵, an absolute error standard deviation of 10⁻¹² passed all 270. At 10⁻¹⁰ the spline estimator rejected ten invalid speed estimates. At 10⁻⁸ every case was invalid. The second derivative amplifies fine-scale measurement noise.

A [post hoc regularization](regularization.md) uses 13-point cubic Savitzky–Golay smoothing on angular knots about 1/64 turn apart. It was fixed (`regular.sha256`) before four further cases 18–21. Across 22 simulations, results (`extra_results.txt`) were 330/330 at zero noise and 10⁻¹⁰. At 10⁻⁸ it passed 313/330 including 59/60 of the new subset, and the worst error was .06665 cycles. At 3×10⁻⁸ it passed 250/330, including 43/60 of the new subset, with six invalid readings. Regularization helps substantially but does not supply a robust noise guarantee.

### Detector audit

To remove the uniform-cadence assumption in the original peak fit, [detector.py](detector.py) fits each neutral peak against the detector's own local phase, using only the bracketing three position readings. Triggering remains by ordered threshold turn. The new scores (`detector.csv`) passed 270/270, with maximum .0058575 cycles and a largest change of 4.90×10⁻⁶ from the original. Mapping the fitted phase back to a simulation index serves the evaluator only. Detector sampling is still dense enough to catch and resolve the peaks.

## Limits and replay

This result derives dimensionless local duration ratios conditional on the acceleration law and ordered configurations. It imports equal-time access across the stencil, sufficiently accurate relative spatial calibration, nonzero path curvature, pulse hardware and a midpoint convention. It does not demonstrate that a distributed observer can acquire simultaneous snapshots without synchronization, that snapshots alone reveal their governing law, or that physical time emerges from the counter graph.

For reproduction run `sh replay.sh` and `sh extra.sh` here, then use the project Python interpreter for `extra_summary.py` and `detector.py`. Set PYTHON to override the default NumPy/SciPy environment. Use the original R685 archives in place for the neutral replay checks. No GPU or network access is required. The all-invalid high-noise row legitimately has no finite summary statistic.
