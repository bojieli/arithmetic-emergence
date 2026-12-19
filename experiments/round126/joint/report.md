# Does the sixth-power restoring term change arithmetic or clock response?

**No primary detection decision changed in the comparison with the quartic potential.** This includes the blanks. The neutral channel read every scheduled product by reduced time .8, while modulation of the clock phase was still below threshold then. At t=3.2 every product was readable from either clock modulation at normalized precision 10⁻¹². These weak launches barely distinguish the two restoring potentials.

## One change in the free evolution

We repeated the [R125 joint experiment](../../round125/joint/report.md). Both arithmetic inputs share the first counter harmonic, and a rotating probe occupies the second harmonic of the same scalar field. Two solver implementations were used, one evolving the real field directly and one evolving the neutral component, two complex counter pairs and the small clock departure from free motion. The scalar runs included both writes alone, both with the clock, either omitted, and the interaction turned off.

With P the counter average, L the graph Laplacian, T=I−L/C and physical deviation u=εr, set S=TPu and s=TP r. Replace Σ S⁴/4 by Σ S⁶/6. The normalized restoring acceleration becomes

    −ε⁴ T(s⁵)

in place of −ε² T(s³). The bond interaction γ=.001 and all initial data, observation times and decoding rules are unchanged. A separate uniform normalized displacement .1 at ε=1/8 gave a first-step correction −9.7656258 × 10⁻¹¹ relative to no restoring potential. This agrees with −.04 ε⁴(.1)⁵ within 8.1 × 10⁻¹⁸. All 706 real-field trajectories remained inside the affine interval, with maximum physical deviation below .301.

## Outcomes and limitations

Each primary time included 100 ordinary products, 25 reversed-twist results and 25 zero-twist results. The neutral detector doubles the phase of the first axial harmonic of the counter average. The clock detectors use that same rule on the axial variation of the relative projected clock phase or normalized projected intensity. They use a shared spatial orientation and phase convention.

* At t=.8 the neutral channel gave 150/150 both with and without the clock, at 10⁻¹² and 10⁻¹⁰. At 10⁻¹² the clock phase channel was silent on all 150 and intensity recovered 90.
* At t=3.2 both clock detectors recovered 150/150 at 10⁻¹². At 10⁻¹⁰ they returned 30/150 from phase and 90/150 from intensity. At t=6.4, ten intensity readings were again blank at 10⁻¹².
* No main decision changed between potentials at either threshold at any of the five scheduled times. The 282 joint null records per sample remained below threshold in all three channels. Counts at different times reuse trajectories.

The average clock shift, measured relative to a clock-only trajectory, remained between about −1.25 and −.59 × 10⁻⁹ radians at t=3.2. Across the active cases the maximum quartic-to-sextic change in the modal solver was 4.65 × 10⁻²¹ radians then, rising to 3.73 × 10⁻¹⁸ at t=6.4. The much larger differences in the direct scalar subtraction, up to 2.54 × 10⁻¹⁵ and 4.94 × 10⁻¹⁴, are sensitive to roundoff. The sextic and zero-restoring modal controls produced identical measured outputs in binary64. This does not imply identical equations or long-time behavior.

## Why the difference is so small

All primary launches have zero initial counter mean. At fixed finite time the generated neutral component starts at order γ. The quartic and sextic restoring accelerations therefore first contribute at orders γ³ and γ⁵. Coupling a resulting neutral correction back into the charged clock brings one further power of γ. The clock differences from zero local potential can thus begin at γ⁴ and γ⁶, while the leading clock response itself starts at γ².

To estimate what direct subtraction cannot resolve, the [follow-up](leading.md) propagated those leading terms separately. Let s₁ be the filtered first-order neutral solution driven by the free intensities of **both** counter pairs. For potential degree p+1, propagate the linear neutral response to −ε^(p−1) T(s₁^p), filter it by T, then feed it into the linear charged probe equation. Compute the phase correction in the joint and clock-only settings before taking their difference.

For a=2, all five b, ε=1 and 1/8 at t=3.2 and 6.4, this quartic approximation agreed with the measured modal quartic-minus-zero change within 1.19% across twenty cases. At the later sample the worst difference was below .030%. The corresponding sixth-power prediction ranged from 4.97 × 10⁻³⁵ to 1.38 × 10⁻²⁸ radians across those cases. These are perturbative estimates. The nonlinear subtraction did not resolve them. The experiment therefore gives little leverage for selecting a restoring law, especially at larger mean displacement or longer time.

## Replay

Use `sh replay.sh` to rerun analysis and the leading-response calculation, or `sh replay.sh --fresh` to regenerate the scalar and modal trajectories first. Python 3 and C++17 suffice. compare.py verifies the two prior JSON files under ../../round125/joint against recorded checksums. The primary archive uses the R125 layout. The modal archive adds a third block per launch with no local potential after the exact and leading-response blocks. In compare.log indices 1 through 5 denote t=.4,.8,1.6,3.2,6.4. Each accuracy or changes row lists neutral, phase and intensity outcomes at 10⁻¹² followed by 10⁻¹⁰ per channel. The [main protocol](protocol.md) records the comparisons.
