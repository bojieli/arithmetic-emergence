# R475 — Native orig cores at matched frequency as the counter grows

**Increasing the modulus fails a monotone stability test.** From p=5 to 7 the measured radiated power increases about 240-fold. It drops again at 11, where the dominant emission carries the integer charge of the incoming pair. At 13, nominally identical frequency allows several distinct profiles and one of the initially quiet cores undergoes a delayed redistribution of energy. Greater protection of the lifted charge in a weak-field expansion does not imply that the object persists.

## Definitions and controls

Use the y,w-independent radial sector of orig and the second counter species. The x-cell size and counter modulus both equal p. Let m₂ be the lowest counter-two gap and divide the entire operator by m₂². Radius and time then use parent Compton units. At p=5 the comparison frequency ω=.9493894864 equals R466's .394591845/m₂. Hold this ratio fixed across primes. This leaves energies and spatial profiles free to differ. A secondary ω=.98 scan is exploratory.

Generalize R466's harmonic balance with X = Σ Aⱼ exp[ij(4πz/p−ωt)], A₋ⱼ=Aⱼ*. The real DC and real fundamental plus complex j=2…N solve the original radial equations, including backreaction, through Newton iteration with the exact Fourier derivative. The imaginary fundamental remains unsolved and the outgoing harmonics continuously carry energy, so these are approximate preparations. No exact periodicity is claimed. Dirichlet fundamental, 1/r DC and discrete outgoing boundary factors for the other harmonics follow R466. No selected state had a channel propagating at the edge but closed in the vacuum. Wave numbers at the edge use the preceding iterate's DC background, frozen during each N solve. At h=.2 doubling the profile radius 160→320 changes predicted power by <.02% in the main four cases. The retained residual is distinct from the imaginary defect and discarded harmonics. check.py compares the convolution to the real-cell force at 64 temporal phases, with worst absolute error 8.9×10⁻¹³ and largest relative directional Jacobian error 1.4×10⁻¹⁰.

The R466 seed was scaled and projected onto each lowest parent eigenvector. This choice reaches the first well at p=11 and a mixed state at p=13. In particular the main p=13 case does not continue the p=11 well label. Changing the seed below exposes other solutions. N=1 retains just the mean and fundamental, suppressing higher harmonics by projection. This agrees with rev at p=5. At larger p even the lifted interaction can generate other harmonics, so N=1 is a preparation control.

## Predicted outward power

| p | N=4 h=.2 | N=6 h=.2 | N=4 h=.1 | N=4 h=.1 imaginary defect | N=4 h=.1 discarded norm |
|---|---:|---:|---:|---:|---:|
| 5 | 5.833e−9 | 5.824e−9 | 5.921e−9 | 2.57e−5 | .00106 |
| 7 | 1.466e−6 | 1.466e−6 | 1.473e−6 | 2.76e−4 | .000265 |
| 11 | 4.483e−8 | 4.365e−8 | 4.599e−8 | 4.35e−5 | .00479 |
| 13 | 2.803e−11 | 2.736e−11 | 3.009e−11 | 1.19e−6 | .00126 |

Power uses (8π/p)jω Σ Im(zα)|r Aⱼα|²/h, where zα is the outgoing ghost multiplier in eigenchannel α. At p=5 the rescaled power agrees with R466's 5.92e−9. The residual norms integrate over the ball with cell averaging, including both Fourier signs. For N=6 h=.2 the discarded norms are 8.2e−6, 2.0e−6, 1.60e−4 and 2.36e−5 respectively. The secondary ω=.98 h=.2,N=4 predictions are 1.31e−15, 7.52e−13, 2.68e−17 and 5.66e−17 in prime order. This very weak radiation is outside demonstrated time-domain sensitivity.

## Unforced real-field test

Evolve all p² real fields under orig using fourth-order radial derivatives of r(X−1), leapfrog and a damping layer r=160…240, with no pin. Launch from harmonic interpolation of h=.1 profiles, continue the DC tail, taper j≥2 smoothly at r=105…145. Measure the integrated outward current at r=80. Time-averaged flux below uses the difference of mean cumulative flux on [1400,1600) and [400,600), divided by 1000. All energy diagnostics are unconditional. Q weights the centered label k by k/2 and therefore need not be conserved.

| p | Etot start | ΔE20 width N=1 → N=4, first 400 | flux dr=.4 dt=.02 | dt=.01 | dr=.2 | absorber work rate dt=.01 |
|---|---:|---:|---:|---:|---:|---:|
| 5 | 7.577 | .317 → .000279 | 6.16e−9 | 5.96e−9 | 6.19e−9 | 5.83e−9 |
| 7 | 6.474 | .173 → .000633 | 1.451e−6 | 1.449e−6 | 1.452e−6 | 1.459e−6 |
| 11 | 5.574 | .305 → .000191 | 4.66e−8 | 4.70e−8 | 4.69e−8 | 4.50e−8 |
| 13 | 7.187 | .171 → .000117 | 7.57e−9 | 6.90e−9 | 7.02e−9 | 4.01e−11 |

N=1 starts have different energies. ΔE20 means full peak-to-peak variation of energy inside 20, without fitting a trend. At p=5,7,11 the dt=.01 E80 loss rates agree with the direct currents to within .13%. Different windows matter. At p=5, [600,800) and [1200,1400) give 5.65e−9 at dt=.01. At p=13 a neutral transient prevents a reliable total emission estimate. The discrepancy with absorbed work is much larger than for the other cases. A field crossing the inner surface can return and need not reach the absorber.

### Which modes actually leave?

channels.cpp resolves the flux by counter DFT of velocity and radial derivative, pairing k with −k. Summing the channels reproduces total current to within 1e−12 absolute. Numbers below are Hann-weighted means on [400,1600), dr=.4, dt=.01. The two leading channels were calculated from j=2,3 before evolution, with centered counter k=2j mod p. FQ is the signed current of Q from the discrete stencil.

| p | predicted dominant channels | measured channel powers | FQ |
|---|---|---|---:|
| 5 | k=−1 | 5.83e−9 | −1.53e−9 |
| 7 | k=−3 | 1.45e−6 | −1.15e−6 |
| 11 | k=4, −5 | 4.08e−8, 3.43e−9 | +4.04e−8 |
| 13 | k=4, 6 | 1.24e−11, 1.47e−11 | +2.46e−11 |

At p=11, k=4 alone carries about 89% of the measured mean energy current. The prediction for that channel is 4.26e−8. At p=13, the respective predicted powers are 1.28e−11 and 1.73e−11. The neutral component alone measures 2.39e−9 there. Agreement in charged channels cannot be extended to a claim about total persistence. The counter DFT detects absolute counter labels, not unique temporal harmonics. Signed flux independently tests the propagation direction and harmonic assignment. For example FQ/P at p=7 agrees with −3/(4ω). The signed current reverses at p=11 exactly where the second harmonic stops wrapping. The residual dQ80/dt+FQ is very window sensitive and is not a reliable absolute charge-loss rate for the quiet runs.

## Multiple branches at fixed modulus

The Harper potential for a=2 has minima near x=0 and x=p/2. Project the corresponding point sources onto the lowest doublet, orthogonalize them, and try each basis state and both equal-weight sums with relative sign ±. The table gives amplitudes of √2 cos(4πz/p−ωt) at the innermost radial point in x=0 and x=floor(p/2). All are h=.2,N=4 solutions at the same ω=.9493894864.

| p | well | x=0 | x=floor(p/2) | Q80 | predicted power |
|---|---|---:|---:|---:|---:|
| 11 | first | .2320 | .0174 | 5.643 | 4.48e−8 |
| 11 | opposite | .1274 | −.1650 | 8.006 | 2.42e−11 |
| 13 | first | .2323 | .0082 | 5.710 | 1.95e−9 |
| 13 | second | .0124 | .2016 | 5.991 | 5.03e−9 |
| 13 | both | .1273 | .1382 | 7.317 | 2.80e−11 |
| 13 | opposite | .1398 | −.1427 | 7.481 | 6.51e−11 |

At 11 the second and same-sign both starts failed continuation at N=2, which does not exclude solutions. The opposite p11 and first, second, same-sign both p13 were also evolved through 2400. The p11 opposite total current is unresolved. The p13 first and second profiles have measured Hann-weighted |k|=4,6 sums of 1.85e−9 and 6.40e−9, respectively, over 400…1600. The first additionally emits in |k|=1 at 1.39e−9, a warning that its radiation cannot be modeled by a single stationary harmonic tower. Other p13 starts are much quieter in |k|=1.

### A delayed event missed by the initial harmonic power

The p13 first-well profile retains nearly constant E20 over the early observation window, then undergoes a large change. Define t50 by the first sampled E20 below half its initial value, sampled every .4. This diagnostic was added after seeing the event and is not a decay constant. Baseline dr=.4, dt=.02, profile h=.2, N=4, damping layer 160…240.

| Variant | t50 | E80 at t=3000 | max absolute energy + absorber work error through t=3000 |
|---|---:|---:|---:|
| baseline | 2356.4 | 3.461 | .000319 |
| halve dt | 2361.2 | 3.183 | .000135 |
| halve dr | 2353.2 | 3.428 | .000321 |
| absorption starts at 320 | 2356.4 | 3.461 | .000319 |
| halve profile h | 2342.4 | 3.348 | .000288 |
| N=6 | 3368.8 | 5.604 | .000189 |

The N=4 onset is reproducible under mesh, step and boundary changes but the post-onset motion is sensitive. At t=3000 the baseline has E20≈2.78 of 5.56, E80≈3.46 of 5.61, and absorber work ≈1.23. Both true outward loss and redistribution inside the sphere contribute. A residual localized structure is possible. At the same time the p13 second-well E20 remains 5.839 and the mixed profile E20 remains above 7.00. Neither is thereby proven stable. The mixed state's two central amplitudes evolve visibly despite small total energy shifts (wellscore.txt).

Retaining six harmonics changes the predicted early power by only 1.3% for this first-well state, from 1.949e−9 to 1.924e−9. It changes the subsequent event time substantially. Measured times to first Q80 deficits relative to each launch are

| N | .0001 | .001 | .01 | .1 | 1 |
|---|---:|---:|---:|---:|---:|
| 4 | 1124.4 | 1526.0 | 1820.4 | 2022.0 | 2126.0 |
| 6 | 1882.0 | 2283.6 | 2579.2 | 2779.6 | 2884.0 |

The delays are 757.6…758.8 through this range, then the subsequent E20 crossing delay differs. The observed event cannot be estimated by accumulating the initial power.

### Is the trigger controlled by preparation?

Blend the initial real fields and velocities as b × N4 + (1−b) × N6, with all physical parameters fixed. To measure the early change before large-amplitude rearrangement, use the first Q80 deficit of .001. A single exponentially growing perturbation with initial amplitude proportional to |b+c| would cross a fixed threshold at

    t(b) = t(1) − ln |(b+c)/(1+c)| / λ.

Fit b=0, .5, 1 only. They give c=.0326447 and λ=.00455939. Three additional exploratory weights b=−.5,.125,.25 cross at 1699.6, 1937.6, 1808.8. Their predicted values are 1699.88, 1938.23, 1810.18. All six had been viewed before choosing this functional form. The fit describes one family of launches. λ is not independently verified as an eigenvalue.

**Frozen prospective test.** I then recorded a tolerance of 100 time units for each of two new weights and no crossing through 3400 for the predicted cancellation weight. The first two pass. The cancellation fails.

| N4 weight b | predicted t | observed t |
|---:|---:|---:|
| −.05 | 2422.2 | 2414.4 |
| −.02 | 2491.6 | 2469.2 |
| −.032644692545315 | none | 2635.6 |

This supports a preparation-dependent growing disturbance. The failure to cancel it exactly leaves several possibilities, including a complex mode amplitude, errors in the fitted zero and nonlinear mode coupling. A tangent or Floquet computation should independently test this mechanism. Neither the fitted delay nor the quiet early power establishes a lifetime.

## Conclusion and replay

The larger counter offers approximate charge protection at weak field, as seen in R460. The existence of outgoing channels, distinct branches and delayed instabilities breaks the inference to monotone improvement in physical persistence. Finite observation and variable preparation both matter. These experiments leave the full internal sector, nonradial perturbations, spontaneous formation, quantum corrections and the large-prime limit open.

Run sh replay.sh in this directory on a CPU host with Python, NumPy, SciPy and g++. It regenerates the experiments in stages using cloudml3:/public-tools/r475 conventions. The scripts write outputs in the current directory, so copy the scripts, sol1.0.npz and C++ sources into a fresh directory first for an independent replay. The included balance.py generalizes R466 via adapt.py. wave.cpp uses the R466 fourth-order evolution structure and an independent real-space force. score.py, chscore.py, wellscore.py, event.py, delay.py and onset.py regenerate the respective summaries from local traces. Main N=4 profiles and both first-well mesh variants are saved locally. Additional profile arrays can be rebuilt or found on cloudml3. In channel files the first line is inherited from the energy solver; actual columns are t, total flux, |k|=0 through floor(p/2) fluxes, signed Q current. The logs record all failed seeds. The high-order N=6 extension ran through t=4400. event.txt compares equal spans through t=3000 and delay.txt includes the extensions.
