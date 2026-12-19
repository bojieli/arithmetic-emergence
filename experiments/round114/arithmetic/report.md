# Positive local source and arithmetic readout

The bond prescription guarantees a nonnegative integrated source and preserves the weak multiplication signal. The original decoder still failed 15 of 437 baseline products. We isolated two failure modes. A phase measurement insensitive to real signs fixed the first on new amplitudes. A choice of period that excludes particular aliases fixed the second on selected stronger probes. These interventions change what can be read from a prepared field. They give no evidence that the theory selects a particular encoding or period.

## A change of density with measurable consequences

Write P for the counter average, w = (I−P)u, L for the positive Laplacian with edge weights K, C = 12(1+κ), T = I−L/C and S = TPu. Keep γ = .001 and squared step τ = .04. Let g(S) equal S or S/√(1+S²). Relative to the [site experiment](../../round113/saturation/report.md), change the energy density to

    Mᵢ = P[wᵢ(Lw)ᵢ − ½L(w²)ᵢ] = ½P Σⱼ Kᵢⱼ(wᵢ−wⱼ)².
    E = −γ Σᵢ g(Sᵢ) Mᵢ.
    a = γ [T(g′(S)M) + g(S)Lw + L(g(S)w) − w Lg(S)].

The added divergence in M sums to zero, but a varying g weights it unequally. Differentiating the added term in E gives the final term in a. A directional finite difference of the explicit edge energy at step .0001 agreed within relative error 8.82 × 10⁻¹¹. The pure checker and its linearization are unchanged since S = w = 0 there.

The last three terms have zero counter mean. The total extra source is γ Σ g′(S)M ≥ 0. On the field giving −.00130385 with saturated site coupling, the saturated bond coupling gives +.02186739. Both linear prescriptions give +.3562994. In check.json the two source numbers after the saturation flag are the measured bond result and the site comparison. Positivity does not establish a universal gravitational force.

## When both launches have zero counter mean

We repeated the [five-state](../../round107/arithmetic/report.md) and [odd composite](../../round109/composite/report.md) launches and two-tick detectors. In the latter, the first operand a selects a counter impulse plane at y = 8 and x = a modulo p. The second operand b sets a counter cosine on y = 10. The axial waves have indices 4 and 5 and the receiver measures bins 3 and 13. Both must exceed 10⁻¹⁰. The five-state case uses bins 1 and 2.

For all five-state launches and the composite cases with b ≠ 0, both bond laws give identical first updates. Their second neutral updates differ by

    ΔPu₂ = τγ T[(g′(S₁)−1)M₁]

evaluated on the linear-coupling first frame with g the saturated function. The largest absolute discrepancy in the projected identity was below 2.78 × 10⁻¹⁴ in the baseline and 1.94 × 10⁻¹² overall. The degree-six term cannot reach the measured harmonics by the same frequency selection as for the site experiment. L preserves axial frequency. Doubling amplitude e from .25 to .5 gave log₂ ratios of 7.0008 and 7.0001 for p = 5 and 7.0018 and 7.0018 for p = 9. These small differences come from directly computing the correction.

Both laws recovered all 404 such baseline products. Across both launch types, all 91 baseline omissions and 60 further omissions per law were silent.

## A neutral second input can reverse one real coefficient

For b = 0 in the composite launch, S already changes at launch. The new term −w Lg(S) creates a mixed charged displacement on y = 8 opposite to the one at y = 9. Expanding the quadratic bond density on these two planes gives the cubic forecast in [the protocol](protocol.md). After dividing by e³(p−1)/p² the predicted coefficients are +4.00418 × 10⁻¹⁰ and +5.29211 × 10⁻¹⁰ at N = 80. At p = 9, e = 2 the maximum relative error was 4.66 × 10⁻⁶ with linear coupling and **5.235%** with saturation. The latter missed the planned 5% target.

At e = 12 the saturated p = 9 coefficients were both negative. At p = 15 they were −43.93 and +99.64 in units of 10⁻¹⁰. Reversing one sign shifts the original invariant by π. The original decoder recovered 437/437 baseline products with linear coupling and 422/437 with saturation. All 15 losses were p = 15, b = 0.

For twist q and δ = 2π/p, the expected phase is

    Φ = 13 arg(−Z₃) − 3 arg(−Z₁₃) = −32qabδ    (mod 2π)

when the reference signs hold. A sign change adds a multiple of π. Using 2Φ eliminates the ambiguity and −64q is invertible modulo odd p for q = ±1. This halves the allowed angular error. In [new tests](hold.md) at p = 9, e = 9,10 and p = 15, e = 11,13, the doubled decoder recovered 32/32 saturated products versus 23/32 conventionally.

## Period controls a different error

At p = 9 and e = 24 or 40 the original detector passed only one of five nonzero-b checks per amplitude under either law. The bond between y = 8 and 9 followed by T introduces a neutral term on y = 10 proportional to e² cos²(4θ). It interacts with the large second input through the logarithmic force. With nonzero b a neutral harmonic of the second input has order k divisible by p/gcd(p,b). At first order in this imprint, possible frequencies are 5k and 5k±8. For N divisible by 40, matching ±3 or ±13 modulo N requires k ≡ ±1 modulo N/5. At p = 9, three divides k, excluding these matches at N = 120 while permitting them at 80. More generally N = 40 times the product of distinct prime factors of odd p excludes this channel for every nonzero b. Higher powers and singular behavior near a zero crossing require separate analysis.

We compared e = 22,24,30,40,48 with five charged pairs per amplitude. For saturation at N = 80, the original decoder passed 14/25 and the doubled decoder 12/25. At N = 120 both passed 25/25. The peak y = 10 logarithmic contribution fell from 5.243 × 10⁻⁹ to 2.62 × 10⁻¹⁶. The entire plane fell from 5.245 × 10⁻⁹ to 6.66 × 10⁻¹². Removing that plane from the N = 80 readout also restored 25/25 conventional decisions. This last diagnostic requires known launch geometry. Changing period also changes wavelength. There were no early activations or false positives in the follow-up, with 42 omission tests per law.

## Limits and replication

At p = 5 and e = 54,100,200 the linear and saturated laws passed respectively 21,13,17 and 21,13,25 of 25 cases. For p = 9 and e = 200 the five charged probes yielded 1/5 and 4/5. Twelve stress tests per law ran for up to 128 ticks. With linear coupling three crossed 10¹² at ticks 43,78,35 for p = 5 at e = 200 and p = 9 at e = 100,200 with operands (1,1). Saturated deviations stayed below 522. This supplies a finite-time check, with no general stability conclusion.

Run `sh replay.sh` for archived profiles or `sh replay.sh --fresh` to recompute. The primary data format follows R113. In hold.bin each law has six axial profiles per launch in hold.py order, for frames 0,1,2, the y = 10 contribution, its logarithmic part and the projected correction input. Both fresh and archived replays check hashes. Numerical counts describe deterministic designs and share the update implementation.
