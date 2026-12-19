# How far does the amplitude law extend?

The short-window grid now spans 17 odd cycle lengths from 5 to 101. Each has 16 amplitudes and six initial spectra. In the pure launch the empirical power of the fractional change of rotation charge remains close to N−2. In the larger cycles even a tiny population of other modes changes that power.

| Sites | Pure first harmonic | Random modes at one part per million | Range over eight random directions |
|---|---:|---:|---:|
| 5 | 3.0002 | 2.9921 | 2.985–3.016 |
| 11 | 9.0000 | 1.0014 | 1.000–1.004 |
| 31 | 29.0006 | 1.0064 | .996–1.011 |
| 101 | 98.9962 | 1.0042 | .878–1.130 |

The exponent is log base two of the ratio of the two peak fractional changes, using A/64 and A/128 at T=100 and step .025. Each random direction stays fixed when both amplitudes halve. Report the median of the eight exponents. The same pure launch is repeated for each direction. These are synthetic perturbations to the initial Fourier amplitudes, not detector noise. They preserve clockwise rotation. A power near one corresponds to roughly halving the error when the amplitude halves. It still allows extremely small absolute errors.

## What this says about the physics

A pure wave must generate many further harmonics before their indices can reach a multiple of the cycle length. A random admixture seeds some of those harmonics immediately. The leading contribution can then involve just three initial factors. This is consistent with the earlier [two-mode analysis](../../round1162/winding/report.md). Finite-amplitude slopes and phase cancellations need not equal the leading asymptotic power. The data test a classical rotation charge on a prepared odd cycle. They do not show quantization of electric charge or universal conservation.

## Numerical limits

The GPU implementation sums symmetry-breaking torque. All 64 matching earlier CPU controls (`../../round1160/cycles/data.log`) agreed to within 3.3 × 10⁻¹³ relative. The very small variations are inferred by integrating the torque. Direct subtraction of two floating-point charges at these scales would be meaningless. Step sensitivity (`sensitivity.txt`) is much larger for magnitudes than for exponents. For N=101 the peak at A fell from 3.38 × 10⁻⁵⁵ to 4.84 × 10⁻⁵⁶ as the step decreased from .05 to .00625. The near-99 exponent survived. A finite-window amplitude law gives no uniform bound in time or system size.

Raw scoring summary (`snapshot.txt`) · Median of individual slopes (`robust.csv`) · CPU cross-check (`audit.log`) · [Design](protocol.md) · [Operations](README.md). All 947 scheduled batches are present. The robust table requires complete groups and omits censored slopes.

## At ten times the observation time

At 101 sites the median slope from A/64 to A/128 at step .025 changes from 98.996 to 98.914 in the pure preparation. With random modes at relative norm 10⁻⁶, it changes from 1.004 to 1.008. The longer window uses sixteen random directions. At the largest amplitude, the pure peak rises from 6.81 × 10⁻⁵⁶ at time 100 to 2.28 × 10⁻¹¹ at 1000. In that regime larger cycles no longer give a monotonic reduction. Further temporal refinement is needed before interpreting the magnitudes. The [spectral controls](../../round1268/band/report.md) and [direct high precision study](../../round1269/direct/report.md) address distinct sources of uncertainty.

## At one hundred times the observation time

Review of article section 3 after the last run. [The horizon audit](horizon.py) matched the 947 expected filenames and found identical prefixes in every comparison between 10000-unit runs and their shorter counterparts. The full set contains 90,912 trajectories including deterministic repeats. The long subset covers ten sizes from 5 through 51, four random directions and two time steps. It excludes 101 sites.

For a pure wave at A/64 versus A/128, the powers at 10000 stay within .005 of N−2 on both steps. At 31 sites the finer step gives 29.0017. With one part per million of random modes, the median of four individual powers is 1.0088. These results support the wrap-count prediction in the weak regime. The preparatory spectrum matters because three initially populated factors can already wrap once. Per-seed results (`horizon.csv`).

The largest amplitude gives a different history. In the 25-site pure case, the first 100-unit sample reaching 99% of the eventual maximum is the last one. At 41 sites it is 7700 on the finer step. The latter peak increases by a factor of 2.29 on halving the step, despite similar onset times. This precludes a quantitative claim about late-time stability. [R1309](../../round1309/late/protocol.md) varies the spatial grid and time step independently for these sizes and two neighbors. Audit summary (`horizon.txt`).
