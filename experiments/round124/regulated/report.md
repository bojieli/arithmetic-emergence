# Arithmetic with the box-dependent neutral mass

At the planned observation time the original disjoint detector recovered **475/475** products with the first regulator and **465/475** with the second, using normalized precision 10⁻¹². All ten blanks involved a neutral second write in the smallest physical box. A new preparation using two charged waves recovered those products. The absolute physical signal still shrinks on refinement, and many tests failed at fixed physical precision.

## The rule and the preparation

Use the exact [25-counter embedding](../../round121/lift/report.md) with the quadratic potential from the [neutral-mass study](../../round122/infrared/report.md). The graph has unit edges of weight K=κ₀ε² and fifth steps of weight H=1+κ₀−K with κ₀=.20890894205034952. A Y step of length r shifts counter z by rqx. Write L for the positive weighted Laplacian, C=12(K+H), P for the counter mean and T=I−L/C. The change to the affine bond dynamics is

    ΔV = ½ μ² ‖TPu‖²,       Δacceleration = −μ² T² P u,
    D = K+25H,              μ² = c² D/N².

We tested c=0, 1 and c*=1.94576685434 in cubes of side N divisible by 50. The mass term preserves the repeated five-residue subspace because both L and P do. It annihilates the alternating carrier. The neutral linear stiffness at spatial eigenvalue λ is λ+μ²(1−λ/C)². Pure charged waves have no direct linear mass shift. They still interact with neutral modes nonlinearly.

The actual deviations are ε times the recorded normalized values. The previous and current normalized initial data on the five-residue tile are

    A = .1 1{x=a, y=0, z=0},
    B = .1 1{y=2} cos[δ(bz+W)],     δ=2π/5.

Here a,b run from zero to four. The counter frequency b on the tile is 5b on the 25-counter graph. These are disjoint supports even for b=0. No reference wave is present. The time step is h=.2, γ=.001, and the physical peak throughout all 2,502 primary records was at most .1. The affine range extends to one.

Let F(k,l) denote the mean of the normalized field times exp[−iδ(kx+lW)] over all coordinates. The detector needs X=F(1,0) and Y=F(1,1) above threshold. It doubles the phase of Y conjugate(X), rounds in fifths of a turn and multiplies by 4⁻¹ modulo five. The same shear and reflection as in R121 still give the product qab when the factors are nonzero. They commute with the new operator. A known W phase is required. The question is whether the magnitudes survive.

## Two different limits

Reduced time is t=εhn and reduced box side is ℓ=εN. On the tile, all fifth-edge differences vanish. All short gradients therefore carry K and the squared neutral mass divided by ε² is c²D/ℓ². Increasing N at fixed ε weakens that term. Refining ε at fixed ℓ leaves it finite. Repeating the same tile across the box does not introduce any additional independent wave modes. These experiments isolate the effect of the specified mass term. They do not test propagation through an expanding nonrepeating universe.

**Fixed ε=1/8.** Increasing N from 50 to 1,600 in doublings, the largest complex shift in Y relative to c=0 fell from 1.58 × 10⁻¹¹ to 1.63 × 10⁻¹⁴ for c=1 and from 5.06 × 10⁻¹¹ to 6.18 × 10⁻¹⁴ for c*. The last doubling reduced both shifts by a factor close to four. At fixed tick count the recurrence is smooth in μ² in the affine interval. Its leading perturbation is therefore O(N⁻²). For a=b=0 and N=50 the normalized mean at t=.8 was .0008002 without the regulator, .0006049 at c=1 and .0001448 at c*. This comparison tracks a short transient, not a static equilibrium.

**Fixed ℓ.** We tested ℓ=50 over eight dyadic scales down to ε=1/128, ℓ=6.25 over five scales down to 1/128, and ℓ=.78125 at 1/64 and 1/128. At ε=1/128 the weakest |Y| at c* was 9.50 × 10⁻¹¹, 5.08 × 10⁻¹¹ and 2.19 × 10⁻¹⁴ respectively. Their physical values were 7.42 × 10⁻¹³, 3.97 × 10⁻¹³ and 1.71 × 10⁻¹⁶. The smallest number is a floating-point estimate of a suppressed signal. No phase decision relies on resolving it.

## Detection and failures

The [primary protocol](protocol.md) fixes t=.8. After counting overlapping settings only once there were 19 distinct pairs of ε,N, each with 25 operand pairs per coefficient at q=1.

* At normalized threshold 10⁻¹², c=0 and c=1 each returned 475/475. The c* detector returned 465/475. The ten failures were blanks for b=0 on the two smallest-side runs. No active label was misidentified.
* At normalized 10⁻¹⁰, the same three counts were 265, 230 and 195. At physical 10⁻¹² they were 400, 375 and 370. At physical 10⁻¹⁰ each coefficient gave only 25/475.
* At the two twist-control settings, reversed and zero twist each gave all 150 expected outputs at normalized 10⁻¹² across the three laws. All 627 omission records and 150 zero-interaction controls remained silent.
* At the separately scheduled t=1.6, both regulators returned all 425 pairs having ℓ≥6.25 at normalized 10⁻¹⁰. On the smallest side c* returned only 30/50 even at normalized 10⁻¹². A longer observation did not universally improve detection.

The second write for b=0 is purely neutral. Both of its interactions with the neutral component of A and the subsequent propagation of the output can depend on μ. For b≠0 the initial cross term instead involves shared charged modes. The new test below changes the former channel while preserving the geometry.

## A follow-up using two nonzero charges

The [second protocol](split.md) replaces only B by

    .05 1{y=2} [cos δ(jz+W) + cos δ(kz+2W)],

with j=k=3b modulo five for b≠0 and (j,k)=(1,4) for b=0. Thus j+k=b modulo five and neither input frequency is zero. The second writer uses only b. The maximum launch remains .1, although the distribution of energy across modes changes.

For each charged input separately, the phase from the two-row displacement is 2qajδ or 2qakδ. The receiver doubles the phase of F(1,1) F(1,2) conjugate(F(1,0))² and uses the same inverse four. This addition of phases is a leading prediction. The two waves can interact, so the exact single-wave symmetry does not by itself prove the answer.

Across five settings and both positive coefficients at q=1, this detector returned 250/250 at normalized 10⁻¹². All 100 reversed or zero twist readings passed and 204 omission and zero-coupling tests remained blank. The maximum doubled-angle discrepancy was below .000153 radians. At ℓ=.78125 and c*, the weakest required normalized magnitude was 2.974, 2.972 and 2.971 in units of 10⁻¹² for ε=1/64, 1/128 and 1/256. The previous b=0 ten blanks were recovered. At normalized 10⁻¹⁰ all 250 main tests failed. At physical 10⁻¹² only 50/250 passed, all at ℓ=12.5 and ε=1/16. The change fixes a specific loss of normalized contrast with additional preparation and readout requirements.

## Verification and replay

A neutral plane wave with indices (1,2,1) on the five-residue tile verified the one-tick shift −h²μ²(1−λ/C)² times the initial displacement within 9.29 × 10⁻¹⁸ absolute error. Replacing the square by a single factor would have erred by up to 1.27 × 10⁻⁵. The corresponding charged probe had exactly zero measured linear change. A direct 50 by 10 by 10 cover with 25 counters, replicated to N=50, agreed with the tile through eight steps within 6.94 × 10⁻¹⁷ per normalized entry for both coefficients and two operand pairs. These checks use shared update code.

Run `sh replay.sh` to score archived profiles and rebuild the checks, or `sh replay.sh --fresh` to recompute all trajectories with C++17 and Python 3. The two binary archives follow acquire.py and split.py respectively. Each launch stores four scheduled samples in little-endian binary64, each containing the peak physical deviation so far followed by 25 normalized x,W profile entries. JSON fields low, high, plow and phigh denote the two normalized and two physical decisions, respectively.
