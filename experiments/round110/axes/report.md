# Can nearly universal clocks tell us why space has three dimensions?

**In this family, two clocks agree to 1% in every dimension from two upward. They disagree at higher precision in every finite dimension.** The small discrepancy carries enough information to infer the dimension if we know how the coupling is divided among axes. Change that assumption and a four-dimensional system can reproduce the entire three-dimensional experiment.

## Hold the alternating state fixed

A spatial step in Y adds the X coordinate to a counter modulo five. Short steps have weight κ ≈ 0.208909 and five-site steps have weight one. We multiplied both by 3/d on every axis in d dimensions. This keeps the checkerboard eigenvalue and the [period-eight state](../marginal/protocol.md) fixed. The X,Y twist and the [added energy interaction](../../round107/lapse/report.md) are unchanged.

A weak wave that is constant across the five counter values defines the reference speed c₀. The two other probes oscillate once or twice around these values. Each has a nonzero frequency at rest. We compare their frequency shifts under the same weak, spatially uniform field and their speed dependence near rest. These are linearized waves on a prescribed background.

## What the two clocks measure

Let Φ denote the applied field, γ = .001 the interaction strength and ωᵣ the angular frequency in counter harmonic r. The dimensionless response at rest is

    Rᵣ = −(∂ωᵣ/∂Φ) / (γωᵣ).

A universal rescaling of time requires R₁ = R₂. An [interval calculation](methods.md) proves that for every finite integer d ≥ 2,

    1 < R₁ < R₂ < 1.001479.

The coefficient of squared momentum in ω² should likewise equal c₀² for both probes in a common relativistic dispersion. Dividing by c₀², both coefficients fall between .99 and 1 along X and Y. On every remaining axis both lie between 1 and 1.003. The second harmonic has the larger coefficient in either case. A single rescaling of the axes cannot make the two harmonics coincide.

The moving-clock test is less favorable. At half the neutral speed, all 26 tested probe and direction combinations agreed with an ideal lapse to within .78%. At .68 of that speed, deviations ranged from 2.96% to 4.94%. These finite-speed results cover d = 2, 3, 4, 5, 6, 9 and 12.

## Can the observer infer d from the discrepancy?

The ratio R₂/R₁ cancels the unknown common field amplitude to first order. It decreases strictly with d. In two, three and four dimensions the predicted ratios are 1.000365689, 1.000243426 and 1.000182433. Distinguishing three from four in the worst case requires measuring each fractional shift to about **15 parts per million of that shift**. This is much more demanding than measuring the underlying clock frequency to 15 parts per million.

A decoder given only this ratio identified all 33 simulated cases with d = 2 through 12 and three unreported field strengths. These were noiseless finite differences of paired linear wave equations. The precision bound applies to the ideal weak-field ratio.

## A four-dimensional counterexample

Keep unit weights on X and Y. Split the third axis into two axes with weights ½ each. Prepare the same three-dimensional field on every point with a given sum of the two new coordinates,

    u₄(x,y,w₁,w₂,z) = u₃(x,y,w₁+w₂,z).

Both new axes carry signals. Either positive step increases the sum by one. Their weights add to one. Pointwise nonlinearities and counter averages preserve this relation. Consequently both time slices, the alternating state, all clock responses and the nonlinear multiplication experiment evolve exactly as in three dimensions for as long as the preparation symmetry holds.

The ratio decoder reported three on all three tests of this four-dimensional model. An independent eight-tick simulation of the full nonlinear equations agreed with the lifted three-dimensional field to 1.71 × 10⁻¹³, including a second split of ¼ and ¾. A local impulse that addressed one hidden coordinate separately produced a difference above .020 between two otherwise equivalent receivers in one tick. This ambiguity depends on which states the observer can prepare.

## Does the arithmetic detector distinguish the dimensions?

The [two-write experiment](../../round107/arithmetic/report.md) encodes two residues in separate wave patterns and reads a product from their joint signal. At the original gain and threshold, the normalized models in d = 3, 4, 5, 6, 9 and 12 gave every product at tick two. Reversing the twist reversed each product. Removing the twist returned zero. All omissions stayed silent. A two-dimensional variant also passed, using separate phase-controlled launches in place of a third spatial axis.

The detector lost some signals at d = 13. Lowering the threshold restored them. At d = 14 through 16, the more sensitive detector gave four wrong answers per nonzero twist, as forecast from interference of the two terms in the measured wave. Detector performance depends on wave strength and the chosen readout.

**The model predicts how the observations vary with coupling.** An inference of dimension needs a relationship between coupling and dimension or independent access to the additional directions. Neither approximate clock agreement nor correct modular products forces three dimensions.

[Technical derivation and replay](methods.md) · [Initial plan](protocol.md) · [Detector follow-up](follow.md) · [Ratio follow-up](ratio.md)
