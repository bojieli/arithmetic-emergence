# R1090 · A recurring angular perturbation around a forming core

Both [preregistered comparisons](protocol.md) pass. The degree-three oscillation seen in [R1087](../../round1087/angular/report.md) persists with another internal polarization and with the absorbing layer moved outward. Two oscillatory components in the exterior field explain most of the observed recurrence. Their frequencies and radial sign patterns support a bound-wave interpretation in the approximately inverse-radius scalar field of the core. The exterior treatment still matters, particularly for translation.

## Recurrence and prediction

All runs use the selected R654 Gaussian at nominal energy 14 and uniform weights. At t = 30,000 a small angular disturbance is introduced through the linearized equations. Degree three has initial reduced radial shape proportional to r⁴ exp(−r²/1250). The independent polarization changes the displacement and velocity vectors within the 14-dimensional lowest massive graph eigenspace. Temporal step 0.2 is fixed. The reference has radial spacing 2, outer radius 800 and damping from 400 to 800.

[Scoring](score.py) fits an intercept, trend and one sinusoid to the squared phase-space norm inside radius 100, normalized by its value at angular launch. Intervals exclude the right endpoint. Full fits use 40–150 thousand units, early fits 40–100 thousand and late fits 100–150 thousand. The three errors are late RMS errors with the period fixed at 9,421. They respectively use all R1087 full-interval coefficients, coefficients fitted only to that run’s early interval, and its early mean. The first is a transfer sensitivity check using overlapping times on the reference trajectory.

| Case | Full period | Full R² | Late period | Reference RMS | Early fit RMS | Mean RMS | Late / early amplitude at 100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| R1087 | 9,421 | .829 | 9,415 | .0091 | .0115 | .0363 | .945 |
| New polarization | 9,422 | .831 | 9,413 | .0096 | .0120 | .0377 | .941 |
| Absorption 800–1,200 | 9,350 | .623 | 9,467 | .0318 | .0305 | .0458 | .978 |
| Quarter damping | 9,426 | .826 | 9,455 | .0119 | .0138 | .0353 | .979 |
| Spacing 1 | 9,421 | .828 | 9,415 | .0092 | .0114 | .0360 | .946 |

Both primary runs satisfy the 3% full-period, .60 R² and 5% late-period criteria. The early fits beat their respective means. The wide case clears the variance threshold narrowly. Its core median energy inside 100 changes from 11.359 to 11.424. The median amplitude ratios comparing 130–150 thousand with 40–60 thousand at radii 50, 100 and 300 span .876–1.009 across the new runs. These tests sample a small set of linear initial disturbances.

The degree-one translation control retains a displacement cosine above .998 throughout 30–70 thousand. The ratio of median amplitudes inside radius 100 over 65–70 and 30–35 thousand improves from .255 to .524 when the absorber moves outward, still far from one. Alignment alone can hide strong attenuation. The tapered perturbation and absorbing boundary limit any interpretation as exact translational symmetry.

## Two exterior frequencies

The [spectral prediction](hydrogen.md) was motivated by the previously measured R1087 period and frozen before reading the wave projections. For graph eigenvalue μ = .1727457514 and approximate scalar tail m = 1 − Q/r with Q = 11.35/(4π), the exterior reduced radial operator is

    −d²/dr² + ℓ(ℓ+1)/r² + μ(1−Q/r)².

The Coulomb solution uses L = √((ℓ+½)² + μQ²) − ½, n = L + 1 + j and ω² = μ − (μQ/n)². Applying the leapfrog frequency map 2 asin(dt ω/2)/dt gives .413929 and .414582 for ℓ = 3 and j = 0,1, both below the discrete continuum threshold .415747. Their predicted beat period is 9,623. This approximation neglects the finite core, angular coupling through its internal field and time variation in the tail.

The [spectral analysis](spectrum.py) uses signed reduced-field projections onto the initial displacement polarization sampled every 2 units. It finds the strongest two peaks of the Hann-windowed power summed over radii 80 and 120 on 40–150 thousand, searching the full positive-frequency range. The beat column uses 2π divided by their separation. The last column is the smaller of two absolute complex cosines between the measured four-radius Fourier vector and the predicted Coulomb radial functions.

| Case | Lower ω | Upper ω | Beat period | Minimum shape cosine |
|---|---:|---:|---:|---:|
| New polarization | .413907 | .414574 | 9,420 | .99977 |
| Absorption 800–1,200 | .413903 | .414574 | 9,370 | .99964 |
| Quarter damping | .413874 | .414541 | 9,424 | .99963 |
| Spacing 1 | .413909 | .414575 | 9,431 | .99961 |

Both lines fall within .000056 of prediction in every case, inside the .00025 target. The theoretical period differs from the fitted modulation by under 3%. The inferred beat differs from the fitted modulation by under .22%. Frequency digits identify fitted peak locations. The finite-window frequency spacing is about .000057, and zero padding adds no independent resolution.

At radii 40, 80, 120, 160 the new polarization gives real Fourier ratios (.272, 1, 1.088, .729) and (.361, 1, .282, −.845), each referenced to its own radius-80 phase. Only the upper component reverses sign, as predicted, in all four runs. The projected background instead peaks near .41065 and .40690. Moving the boundary out reveals additional weaker peaks near the predicted higher levels, an exploratory observation. Four samples cannot establish the complete radial eigenbasis. The known recurrence informed the proposed mechanism, and both the core and polarizations come from a restricted preparation. No inference of generic nonlinear stability, permanence, or unbounded-domain trapping follows.

## Numerical audit

The original score stopped at a bitwise comparison of background energies between two separately compiled executables. R1090 parameterizes the damping profile and adds wave projections. Both builds use fast floating-point optimization and print 12 significant digits. The first mismatch at t = 6,050 precedes the angular launch. Across 3,001 samples there are 237, 3 and 4 differing entries for energies inside 50, 100 and 150, each by at most one unit of the last printed digit. The largest absolute discrepancy is 1.00000008 × 10⁻¹⁰. A [same-executable check](check.sh) with the original polarization reproduces the second run’s background exactly through 31,000, including 1,000 units after the angular launch. Together these checks support cross-build roundoff. They do not identify a specific compiler instruction.

The revised comparison retains exact timestamps, reports the differences and uses absolute tolerance 1.1 × 10⁻¹⁰ with zero relative tolerance. This adjustment followed inspection of the failed assertion. No period, amplitude or prediction criterion changed. Frozen hashes verify. The fast wave readout at angular launch precedes initialization and is excluded by the 40,000 lower cutoff.

Run score.py and spectrum.py with NumPy and SciPy from this directory. The archived logs are recurrence (`results.log`), spectra (`spectrum.log`), numerical audit (`validation.log`) and predicted levels (`hydrogen.log`). The [launcher](launch.sh) rebuilds the CPU executable and trajectories.
