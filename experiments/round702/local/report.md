# R702 · How much time can one location recover?

**A single local history cannot identify elapsed-time ratios for all native solutions.** An exact pair of solutions below gives identical untimed local records indefinitely and differs by .02317 in a within-cycle fraction. Both solve the same law. A restricted positive result survives removal of all spatial neighbors. A clock formed from the five central labels at a single location corrected pulse timing in all 18 exchanges of six mixed-mode configurations, under five different irregular sampling patterns. Same-mode clocks failed half the records.

## An exact obstruction, including the original law

Take the [R689 axial sector](../../round689/curvature/report.md) independent of all transverse and central labels, on a periodic ring with length in sites divisible by 20. Any fixed detector at n=0 sees the same value on all five z labels. Let m = (73920−2464+2016)/625000, the sum of odd hop weights divided by 625000. Substitution into the full nonlinear force gives two invariant subspaces.

| Hidden repeating pattern | Scalar equation at n=0 |
|---|---|
| (v, −v) | v″ + 64v/(300h²) = 0 |
| (v, 0, −v, 0) | v″ + 28v/(300h²) + m v³ = 0 |

In the first pattern X² is constant across the lattice. In the second, odd hops from a nonzero site land on zeros, and opposite contributions at the zero sites cancel. The nonlinear term is therefore exactly cubic at nonzero sites. The spatially alternating pattern need not resemble a prepared Gaussian packet.

Choose the same amplitude a, beginning at an increasing zero crossing. Both motions alternate monotonically between ±a. Matching the same local value on corresponding monotone branches constructs an increasing reparameterization of the entire record. At turning points the two quadratic extrema have nonzero curvature, so the matching extends smoothly. No number of observed turns distinguishes them without cadence information. The test uses a time ratio to exclude a mere constant change of units.

For the second pattern, writing v=a sin θ gives the elapsed element

    dt = dθ / sqrt(28/(300h²) + m a²(1 + sin² θ)/2).

Integrate to π/6 and divide by the integral to π/2. With h=1 and a=1 the time fraction from zero to half height relative to zero to peak is .356504 versus 1/3 for the harmonic record. No single estimate can attain .01 absolute accuracy for both. [Direct stencil checks and quadrature](proof.py) include h=.25 as well.

**Positive fields near vacuum.** The same issue occurs on monotone arcs with every site positive. Start period-two fields at 1±ε at rest. At one site observe descent from 1+.98ε to 1 through 1+.49ε. At h=.25 and ε=10⁻⁵ the first fraction of elapsed time is .626338. Uniform spatial data with constant velocity give an exact affine solution with the same local endpoints over the same total interval and fraction .5. Both local paths are strictly decreasing, and hence indistinguishable as untimed ordered values. In the ε→0 limit the alternating perturbation is harmonic, giving the fraction (acos .49 − acos .98)/(π/2 − acos .98). Numerical results (`proof.txt`) use the nonlinear two-site reduction. This second example applies to a finite window.

These counterexamples rule out a general estimator based on single-location values, including the case of one raw counter. They do not imply ambiguity after enforcing a specific packet preparation, statistically known sampling or extra communication experiments.

## Restricted recovery from a dispersing clock

The [frozen test](freeze.sha256) uses only X at fixed n=x=y=0 at A and the corresponding location at B. The five z labels are assumed co-located and jointly readable. They are internal labels under this interpretation. If every group node counts as a separate location, this is a five-node detector. There is no positive result here for one scalar channel alone.

At A form Z = Σ_z (X_z−1) exp(−4πiz/5) and p = unwrapped arg Z in cycles. For an initially Gaussian, freely dispersing one-dimensional weak clock the leading complex envelope at its center is proportional to (1−iτ)^−1/2, where τ is elapsed time divided by the dispersion scale. Hence |Z/Z₀|² ≈ (1+τ²)^−1/2 and excess phase is atan(τ)/(4π). The [local estimator](run.py) uses

    c = p − acos(min(1, |Z/Z₀|²))/(4π).

With the initial amplitude recorded, c is expected to advance approximately uniformly. No neighboring fields, calibrated gain, packet width, frequency, distance, velocity or time interval enter this formula. It assumes positive elapsed time since preparation and the sign and shape of Gaussian dispersion. It is not an identity of the nonlinear field law. An overlapping clock of the same mode contaminates the local amplitude and phase. A different central mode separates at linear order.

The observer takes the arithmetic mean of corrected c at A launch and A return, locates the corresponding crossing on its ordered record and reads the actual phase there. Scoring compares it with the mean A phase simultaneous with B receive and transmit. Subtracting either from the same B mean gives the corresponding offset. This assigns the R685 midpoint for one exchange. We also compute the fraction of total A duration elapsed at the midpoint in uncorrected phase, directly comparing the two interval models.

## Trials

The first-stage scores (`results.txt`) cover 14 existing R685 configurations and four new pairs at D=51,55,63,73 with B in either the same or a different central mode. At each end the first stage leaves the old transverse projection in the physical trigger. Local measurements use five labels for detection and phase, with a second analysis using original markers. Each configuration has three exchanges. Five resamplings use unknown gaps of 1–4 evolution steps over one half and 1–12 over the other, alternating the denser half. New mixed cases pass 60/60 versus raw phase 40/60. Same-mode cases pass 30/60 both before and after correction. On all 14 earlier controls local correction passes 140/210 versus 90/210 raw. No extra isolated B experiment was needed for these comparisons.

The [second stage](local_drive.md) changed the **physical trigger itself** to the local five labels at each end. The neutral mean detects threshold turns. The local k2 phase at A and k2 or k1 at B controls drive progress over 2.6 cycles, centered at +1.3. A quadratic fit in local phase refines each peak. The actuator still applies a neutral impulse distributed across five neighboring axial sites as in R679. Its finite support and power are assumed. The detector no longer reads those sites. Added holdouts are D=47 and 69 with both mode choices.

| Local detector and local trigger | Corrected within .01 cycles | Raw phase | Counting samples | Worst corrected error |
|---|---:|---:|---:|---:|
| Mixed, prior four | 60/60 | 40/60 | 0/60 | .005875 |
| Mixed, fresh two | 30/30 | 20/30 | 0/30 | .004620 |
| Same, prior four | 30/60 | 30/60 | 0/60 | .089680 |
| Same, fresh two | 15/30 | 10/30 | 0/30 | .042088 |

The direct duration fraction (`local_results.txt`) had worst error .000364 for mixed modes and .012462 for same modes. Adding independent noise σ=10⁻⁸ to X at A in stored estimator snapshots, including the initial reading, kept mixed-mode 90/90 and same-mode 45/90. No local-drive corrected trace reversed in the tested windows. The noise experiment keeps the original transducer signals and event markers. Repeated samples are sensitivity checks. They are not additional physical exchanges.

## Remaining inputs and replay

These results require a co-located counter basis, known mode labels and assumed preparation, a steady detector response, resolving the peaks and turns, and later association of the four event readings. The transducers use dense ordered observations. Sampling changes test the duration estimator after the physical apparatus has generated the events. The midpoint convention still assumes reciprocal propagation. Simultaneity is used by the evaluator only for comparing the two endpoints. The result does not derive causal order or establish a universal clock.

Run `sh replay.sh` and `sh local.sh` followed by the project Python interpreter on `drive_summary.py`. Set PYTHON to a NumPy/SciPy interpreter if needed. All generation is local CPU. Raw estimator scores (`scores.csv`) and local actuator scores (`local.csv`) are compact. The solver regenerates full fields as needed.
