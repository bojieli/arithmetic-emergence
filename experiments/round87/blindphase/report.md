# Reading a product without supplied frequency labels

A detector that receives measurements of a single field inferred the spatial wave number and the product modulo five together. In the final test it passed 330/330 noiseless checks on six previously untested periods. The result depended on the scale covered by the detector. At fixed sample count, observing every other site worked better than observing consecutive sites.

The detector knows the orientation, approximate frequency band, the 1:2 relation of two neutral harmonics, the expected sign and phase convention, and an approximate amplitude relation. It assumes access to a counter average and measurements at fixed spacing. It receives no exact frequency, site index, elapsed time, box size, operand, input amplitude or second trajectory. It estimates the two **output** frequencies. It does not identify the four incoming modes individually.

## What the detector sees

Keep the [same-field reference](../../round86/selfreference/report.md). Four coherent waves are prepared on the alternating background. One carries the phase from the rectangular loop. Two neutral outputs have axial momenta q and 2q with q = 2π/N on the N-site ring. When the product is p modulo five, the calibrated sign gives

    arg[−Z₁² conjugate(Z₂)] ≈ −2πp/5.

The quantity is insensitive to the origin for exact Fourier components. The present detector operates on finite sections of the wave. Imperfect recovery of either harmonic can change the answer.

One frame contains 129 axial column means. Each mean averages five adjacent x values, two adjacent y values, five counters and eight ticks. Thus 51,600 scalar observations enter a frame. The monitored interval is shorter than one wavelength, and the final experiment samples every second column, spanning 256 axial steps. This is approximately 37% of the shortest ring and 11% of the longest. No physical sensor network or latency for communicating those readings is modeled.

The detector applies a centered nine-sample moving average eight times. The surviving 65 filtered samples are reduced to nine values spaced eight sample intervals apart. At each candidate k it fits four real coefficients of

    y(w) ≈ Re[Z₁ exp(ikw) + Z₂ exp(2ikw)].

The frequency search takes 121 logarithmically spaced candidates from .002 to .03 radians per sensor spacing and refines an interior minimum by a quadratic interpolation in log k. These limits reflect the scale of the previous experiments. The detector cannot infer an arbitrary wavelength. The filtering similarly depends on the nuisance frequencies lying outside the low band.

For an immediate phase reading, each fitted amplitude must exceed 10⁻¹¹. The first sequential estimator requires three consecutive readings in the same class, each with phase error below π/10 from its class center, relative root-mean-square residual below .001, k in [.0025,.028], and largest divided by smallest k below 1.10. The first accepted class is scored. The reference time T is the predicted first half-cycle of the second neutral harmonic and is used for scoring and limiting the observation period. It is withheld from the sequential estimator.

## First test and failure of the missing-wave controls

The initial protocol selected nine periods 368 through 1636 using linear phase mismatch, without running the nonlinear field. A common amplitude parameter cycled through .012, .020 and .030. At N = 948 we tested all three amplitudes. Each setting has five phases and eleven sites. These 605 observations share 55 trajectories.

A frame chosen nearest T recovered all 605 products but met a 5% wave-number tolerance in 596. Sequential acquisition recovered 596 products with 576 simultaneous frequency successes. Some spatial profiles allow a product to survive a poor frequency estimate. More seriously, at N = 948 the sequential detector activated 61 times in 220 controls with one incoming wave omitted. The remaining sinusoid can be represented at either k or 2k, while small errors in the other fitted component can still cross threshold.

## Pooling observations and checking the amplitude ratio

The second protocol was set after these failures. A shared value of k minimizes the sum of the residual powers over all frames received to that point. Each frame still has its own four coefficients. For deciding the product we use the latest coefficients at that shared k. We tighten the maximum frequency ratio over three frames to 1.05.

There is an extra test if both neutral waves are driven with approximately equal effective strength. A stationary force switched on at zero displacement gives an oscillator amplitude proportional to (1 − cos ωt)/ω². For a second oscillator with double frequency and equal force, this predicts

    |Z₂|/|Z₁| ≈ (1 − cos 2ωt) / [4(1 − cos ωt)] = cos²(ωt/2).

We require the observed ratio in [.35,.82] for all three readings. The formula motivates a range of values. It is an approximation because the internal waves have finite phase mismatch, and finite windows and filtering change the amplitudes. This test adds a prior on the preparation. A legitimate unequal source could fail it.

Six further periods 442, 618, 834, 982, 1202 and 1382 were tested with amplitude cycling and a hidden starting delay up to roughly T/3 plus a fractional frame. Of 330 sites and product settings, the first estimator got 328 products and 321 simultaneous frequency checks. The shared-frequency method without the amplitude test got 329 products and 323 simultaneous checks. With the amplitude test, the detector got 329 products and 328 simultaneous checks. The omissions at N = 982 produced 72/220, 52/220 and 0/220 false activations, respectively. The remaining classification error at N = 1382 and a further wave-number error at 1202 motivated the next test.

## Why the size of the sensor matters

At fixed aperture radius R, two low-frequency sinusoids can be hard to separate when kR is small. For any k′ = c k with fixed positive c, the four coefficients at k′ and 2k′ can reproduce the value and the first three derivatives of a two-component signal at the center. The cosine coefficients determine its value and second derivative through independent rows proportional to (1,1) and (1,4). The sine coefficients determine its first and third derivatives using (1,2) and (1,8). All four equations are invertible. The Taylor expansion of the difference therefore starts at order (kR)⁴ or higher for bounded gains and fixed c. A detector with noise on that scale can confuse two distinct wave numbers in a single frame. This argument allows arbitrary sinusoidal gains and says less about histories whose amplitudes are constrained.

For a paired comparison we selected six new periods 692, 1094, 1416, 1744, 2144 and 2398, fixed the common launch amplitude at .020 and reused each trajectory for both sensors. The number of samples, estimation procedure and dimensionless search band were identical. Spacing was one or two microscopic sites. The true wave number in radians per sample is correspondingly q or 2q. The detector was not told the spacing. This change also alters aliasing and the physical frequency range covered by the search. The selected cubic nuisance frequencies remain separated after folding.

* **Unit spacing.** Of 330 decisions, 326 gave the correct product and 323 also met the wave-number tolerance. The worst relative frequency error was 24.96% or less.
* **Double spacing.** All 330 products passed with worst wave-number error below .445%. Decisions arrived by tick 117 at N = 692 and by 368 at N = 2398. Every decision preceded its reference T. Neither detector activated on any of the 220 omissions at N = 1094.

## Noise and scope

Each scalar sample receives an independent pseudorandom sign error in the observation model. The implementation directly generates the sum of 400 such signs per column and frame from a seeded generator, preserving the same sign draws across strengths. The standard deviation of the column mean error is the scalar error divided by 20. These errors do not enter the physical evolution. The background peak is near 85, while the simulated deviations are evolved separately and the full field is reconstructed in double precision.

For the double spacing, at individual error ±10⁻¹³ all 330 passed both criteria, with worst frequency error 2.27% or less. At ±10⁻¹¹ the detector gave 321 correct products, eight wrong, one silence and 287 joint successes. Unit spacing gave 239 correct products and 131 joint successes at this strength. At ±10⁻¹⁰ the wider detector gave 280 correct products, 12 wrong and 38 silent, with 180 joint successes and 49 late decisions. Neither spacing produced any omission trigger at any tested noise level. A fixed set of noise draws and correlated measurements at eleven sites do not provide independent error-rate estimates.

The result is conditional inference within a prepared family. Wider sampling can improve inference under a known spectral separation. It can also create aliases in another family. Neither autonomous clock formation nor a general reconstruction of the microscopic law follows.

## Reproduction

Run `sh replay.sh` in this directory using Python 3 and a C++17 compiler. The three protocols are protocol.md, joint.md and spacing.md in order. The corresponding Python analyses write results.json, joint.json and spacing.json. Their programs compile the simulation self.cpp and the separate detector sensor.cpp or joint.cpp. The latter receives a stream of anonymous frames with all-zero separators to reset histories. The classification and confidence code uses only inferred amplitudes, phase, k and residual. The simulation harness supplies ground truth separately for scoring. In summary.txt, active counts every decision, correct counts matching products, k5 refers to frequency within 5% and joint requires both criteria. For omission controls only active and total are relevant. SHA checks are sensitive to machine and compiler differences.

