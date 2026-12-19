# Which modular products survive when short links vanish?

**At fixed tick two the original encodings lose all nontrivial products in the limit. A different placement on nine counters keeps every residue readable.** The difference follows from which two links carry the waves, and whether their action on the counter remains invertible. The placement, modular inverse and receiver aperture are supplied by the experimenter.

## What stays fixed

Use the [positive bond law](../../round114/arithmetic/report.md) with time step h=.2, τ=h², γ=.001, saturation g(S)=S/√(1+S²), and the same undriven checker. Change both the Laplacian and its bond energies consistently to short weight K=κ₀ ε² and fifth weight H=1+κ₀−K, with κ₀=.20890894205034952. The maximum checker eigenvalue C=12(K+H) stays fixed. The initial checker amplitude remains 84.79318771573914, its first update has magnitude V=35.20998364864988. Counter index z is reduced modulo p. Each Y edge of length r changes z by rqx. P denotes the counter average.

The [five-state launch](../../round107/arithmetic/report.md) at e=10 has separations 10,6,2,−2,−6 for second operands b=0 through 4. The [composite launch](../../round109/composite/report.md) at e=12 has separation d=2, or d=10 in the new experiment. Its first input on y=8, x=a modulo p is e f(z) cos(4θ) with f(z)=1_{z=0}−1/p. Its second on y=8+d at every x is e cos(5θ+bδz), δ=2π/p, θ=2πw/80. Neither sender uses the other's input.

The observable is the counter average summed over x,y, with the same normalization as the earlier experiments. The composite code applies paired axial differences to remove single-input signals and undoes their known frequency response. Both measured magnitudes must exceed 10⁻¹⁰. All main cases observe ticks 0,1,2. Extended tests score the first activation, including mistakes.

## Why the separation controls the limit

At ε=0 every surviving generator changes y by a multiple of five or leaves y unchanged. All tested y periods are multiples of five. Even the nonlinear and counter-average operations preserve this decomposition. When d is not divisible by five the two launches live in disjoint systems forever. Their separate contributions have zero projection onto the two target harmonics by the single-input translation symmetries. This obstruction holds at every observation time in exact arithmetic. At any fixed finite tick the finite-dimensional update is continuous in ε, so sufficiently small ε must also defeat a fixed positive threshold for these contacts.

For the five-state code the cubic contact contribution scales as Σ kᵣ² k_{d−r} over admissible two-step paths. This gives H³ for b=0, KH(K+H) for b=1,4, and K³ for b=2,3. At b=0 the product is always zero. The extra coupling can also affect bin one at order e⁴ through a term with only two edge weights. These powers describe the leading local cubic, not uniform asymptotics of the full observed amplitudes.

For the composite code with b≠0 both first-frame incoming amplitudes at the contact have factor τ e W, with W=K for d=2 and H for d=10. Write z relative to the first arrival. The other wave has phase bδ(z+dqa). The local force has third derivative −.2/V². At the two target bins, the relevant cubic is the first input squared times the second. Its counter weight follows from

    P[f(z)² exp(i bδz)] = (p−2)/p².

The axial cosine product contributes 1/4 and there are 20 selected columns. Thus the predicted local cubic terms are

    A = τ⁴ e³ W³ (p−2)/(2 p² V²),
    Z₃ ≈ −A exp(−i dqabδ),    Z₁₃ ≈ −A exp(i dqabδ).

This estimate omits higher powers and the feedback correction. The contact cubic scales as ε⁶ on short links. On fifth links its limit is positive. For p=9 with the original d=2 the predicted magnitude fell from 1.406 × 10⁻⁹ at ε=1 to 2.196 × 10⁻¹¹ at ε=1/2 and 3.432 × 10⁻¹³ at ε=1/4. The largest relative complex errors there were .0211%, .139% and 2.45%. At ε=1/8 the predicted 5.36 × 10⁻¹⁵ is too small for reliable relative estimates with this solver. The neutral b=0 second input changes the first reciprocal update and is tested separately from the forecast.

## Decoding the fifth-step signal

The phase Φ=13 arg(−Z₃)−3 arg(−Z₁₃) has predicted value −16dqabδ modulo 2π. The receiver rounds Φ/δ and multiplies by (−16d)⁻¹ modulo p, or uses 2Φ with (−32d)⁻¹ to cancel real sign reversals. Going from d=2 to 10 therefore needs one additional known factor 5⁻¹. Neither decoder receives a or b.

* At p=5 the original detector passed 25/25 at ε=1 and 5/25 at zero, all b=0. The others were blank. At ε=1/4 the two-short probes fell below threshold, while both mixed and pure fifth-step probes remained readable.
* At p=9 with d=2 both decoders passed 81/81 at ε=1 and received 81 blanks at zero. At ε=1/2 only the two b=0 probes out of ten active probes crossed threshold. At ε=1/4 none did.
* At p=9 with d=10 both decoders passed 81/81 at each endpoint and 10/10 at each of the five intermediate settings. At zero the weakest charged harmonic was 2.725 × 10⁻⁷ and the maximum complex relative error from the cubic forecast was .0399%. All ten reversed-twist outputs gave the negative products. Each endpoint had 19 silent omission tests at q=1. No main acquisition produced a premature activation or triggered on an omission.

For p=15 the factor five has no inverse. At ε=0 shifting x by six preserves the checker and changes every surviving Y shift by 30q, zero modulo 15. This maps a=1 to 7 and 13 and leaves the complete summed observable unchanged for all times. Profiles for b=1,2,3,5 differed by at most 7.81 × 10⁻¹⁸ under these shifts. The twelve readings agree with **5qab modulo 15**, which only determines qab modulo three. This is an exact ambiguity for the stated receiver. An observer separately given the launch coordinates would have additional information.

## Extra time and matched y periods

The original d=2 run used Y=20. The d=10 run used Y=40 to avoid two opposite paths of length ten. A [second study](timing.md) repeated d=2 with Y=40. At ε=0 all ten active probes remained blank through tick 16. The decomposition proof applies to both sizes.

At ε=1/8 with p=9 and d=2 all 81 active inputs first gave the correct answer at tick three. At p=5 the 15 pairs with a fifth edge read correctly on tick two and the other ten on tick three. At ε=1/32 all 81 nine-state cases and the ten two-short five-state cases remained silent through tick six. At ε=1/128, 1/512, 1/2048, 1/8192 the sampled ten original nine-state launches per setting remained silent through tick 16. All 70 timing omissions stayed silent. These tests leave time horizons growing with 1/ε unresolved.

The surviving calculation at ε=0 occurs inside a disconnected family of sublattices. It uses coherent microscopic waves and a global sum at a supplied period. This establishes a modular computation for one preparation in the same family of rules. It does not establish that macroscopic observers can perform this measurement or that the limiting space is connected.

## Replay

Run `sh replay.sh` to score the saved records or `sh replay.sh --fresh` to rebuild and simulate with C++17 and Python 3. Each binary stores little-endian binary64 profiles ordered by the case generators in acquire.py or timing.py, with n samples per tick from launch through the requested horizon. In results.json and timing.json fields o and d are first tick and decoded output for ordinary and doubled angle. Both fields use the original rule at p=5. At p=15 the stored target is the projected class 5qab. The simulations are deterministic. The holdout periods and probes share code and should not be treated as independent random samples.
