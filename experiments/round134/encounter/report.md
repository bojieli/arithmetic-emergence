# Independent input experiment

The algebra fixes how a change in column becomes a phase shift on a row. The magnitude of the received signal is a separate physical question. This experiment removes the joint interacting history used in the traveling calculation. It does not use a bound receiver or measure its elapsed proper time.

## Measurement

See protocol.md for the compact writes. The deviations repeat in the two transverse coordinates and counter. The axial direction is resolved site by site. The background alternation is factored out as in round 131. Multiplying the transformed displacement by ε and the known periodic background factor recovers the physical deviation. The maximum across sites and ticks is monitored before every update. The first two slices reconstructed from separate launches differed from the joint launch by less than 6.0 × 10⁻⁹⁵ in transformed units for all 50 tested preparations.

At each axial position w project the transformed real displacement onto the complex second counter mode ψ. Use R = 2 Σ u conjugate(ψ) / Σ |ψ|² over the 125 transverse and counter entries. The clock observable is C = (ΔX / 20) Σ |R|² exp(−iδw), with the physical center as origin. Z replaces the intensity with the site average. C and Z are complex spatial coefficients. The phase of C is distinct from elapsed oscillator phase. The relative detector divides C by the integrated intensity and multiplies by 20.

## Primary result and follow-ups

* At time 6.4, Z reported 25/25 and C reported 0/25 at both absolute thresholds. Removing the clock preserved the neutral answers. Doubling the length from 40 to 80 preserved the primary decisions in three tested cases. At d=4 the free pulse already caused a false reading. See the independent harmonic calculation in ../audit/report.md.
* With sixfold inputs, absolute C still failed. At the revised relative threshold 10⁻¹² all 25 ordinary and 25 sign-reversed launches passed. Reversing the twist reversed the answers. Adding a phase step to B shifted every tested answer by one. At zero twist four of five gave zero and one was silent. This sensitivity to a phase reference limits the interpretation.
* Rounding each physical field sample at readout to increments of 2⁻⁴⁰ left 32/50 active readings correct and all 16 negative controls triggered. At 44, 48 and 52 fractional bits every active and null reading passed. The evolution and projections used double precision throughout. No stochastic noise model was used.
* Holding the original inputs fixed and changing γ alters the interaction itself. The neutral response is first order because the wave differences drive the mean through one derivative of the coupling energy. The clock responds to that mean through a second interaction. This predicts Z proportional to γ and C proportional to γ² up to free leakage, nonlinear terms and roundoff. At ±0.1 the clock remained silent. At 0.25 the largest complex relative discrepancies from the extrapolated signals were 0.212% and 0.238% respectively. Every product and all 11 omissions passed at the original 10⁻¹² absolute threshold. None reached 10⁻¹⁰ in C at this time.
* With γ=0.25 and symmetric launch distances 5.5, 7 and 9, read at first detection or require three consecutive matching detections. Both procedures gave 25, 25 and 5 successes out of 25 respectively by time 14. All 33 omissions stayed silent. All five answers at distance 9 came from b=0. The disjoint senders need no computed joint history. The detector still uses a supplied origin, synchronized sampling and a global projection.

## Reproduction

Run sh replay.sh from this directory with Python 3, a C++17 compiler and shasum. Raw observations, grouped scores and protocol hashes are included. Hash comparisons check exact reproduction on the original platform. Other floating-point libraries may give different last digits. The protocol hashes are local records with no external timestamp. The 25 input pairs exhaust the chosen finite alphabet and are not statistically independent samples from a larger population.
