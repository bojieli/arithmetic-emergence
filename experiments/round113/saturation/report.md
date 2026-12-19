# Saturating the reciprocal potential preserves weak multiplication, with a sign problem

With γ = .001, replacing S by S/√(1+S²) in the potential preserved every baseline product. It also prevented the three extreme excursions seen in a 128-tick test. The new force can give a **negative** total neutral acceleration on a deliberately chosen field. Saturation alone does not yield a positive source.

## Rule and test

Use the [R107 law](../../round107/arithmetic/report.md) on the same checkerboard with κ = .20890894205034952 and squared time step τ = .04. Let P average over all counters, w = (I−P)u, L be the positive graph Laplacian, C = 12(1+κ), T = I−L/C, S = TPu and M = P(w ⋅ Lw). Compare b(S) = S with b(S) = S/√(1+S²). The additional potential and the corresponding acceleration are

    E = −γ Σ b(S) w ⋅ Lw,
    a = γ [T(b′(S) M) + b(S) Lw + L(b(S) w)].

Products are pointwise. Variation of S gives the first term. The other two terms come from varying w. The saturated derivative is (1+S²)^(−3/2). An independent centered difference of the edge expansion of E agreed with the directional derivative from the three terms to a relative discrepancy below 1.5 × 10⁻¹⁰ at step .0001. Both laws leave the pure checker and its linearization unchanged because S and w vanish there.

We used two launches. The five-counter experiment uses [the separated two-wave code](../../round107/arithmetic/report.md) with base period N and physical axial period 5N. The [composite-counter launch](../../round109/composite/report.md) writes a mean-zero counter impulse at x = a modulo p, y = 8, and a counter cosine of index b at y = 10. In this paragraph a,b are the two operands. For the latter launch the physical period is N. The respective detectors use harmonics 1 and 2 or 3 and 13 and the existing 10⁻¹⁰ threshold. We used the two pure-signal differences before summation for the composite code. Each implementation evolves deviations from the known unforced checker. No separate trajectory enters the phase decision.

## Prediction from the first update

In the five-state code, and in the composite code with nonzero second operand, both launches have zero counter mean. Since b(0) = 0 and b′(0) = 1 for both laws, the complete first frames coincide in exact arithmetic. The last two acceleration terms have zero counter mean. Consequently the change of the second-tick neutral field is exactly

    ΔPu₂ = τγ T[(b′(S₁)−1) M₁].

To forecast a Fourier coefficient we projected the expression in brackets on the **linear-coupling** first frame and multiplied by τγ(1−λ/C), with λ the axial eigenvalue. The largest absolute discrepancy in the charged baseline cases was below 3.5 × 10⁻¹⁴. This checks the projection identity with a common spatial solver. At the largest tested amplitudes the absolute discrepancy stayed below 2.0 × 10⁻¹².

For launch amplitude e, S₁ and M₁ start at order e². The saturation contrast therefore starts no earlier than e⁶. At that degree the five-state counter averages are axially constant. For the composite code the neutral first-frame profile contains only multiples of eight and the second-degree terms in M₁ add the axial sums and differences 4±5. Neither can generate bins 3 or 13 at degree six. The predicted leading exponent in the observed contrast is at least seven. In a direct evaluation of the correction using expm1, the local log₂ amplitude ratios on doubling e from .25 to .5 were 7.0031 and 7.0029 for the two five-state bins and 7.0000 and 7.0001 in the nine-state case. All ratios through e = 8 lay between 6.999 and 7.038. The smallest corrections are below the accuracy of subtracting two full simulations. These ratios use the analytic difference expression.

With second operand zero in the composite code the second write is neutral. Saturation can now affect the first charged frame and the prediction above does not apply. For p = 9 at e = 12 the two real harmonic amplitudes went from approximately +7.35 and +5.84 to −2796 and −2758, in units of 10⁻¹⁰. The phase combination has two odd weights so simultaneous reversal preserves the decoded zero.

## Arithmetic and finite-time stability

* Both laws passed all 437 baseline active cases on the second tick with zero false activations in 91 baseline omissions. These include p = 5 at e = 10, N = 24 and reversed-twist N = 12, and p = 9 and 15 at e = 12, N = 80 with both twists for p = 9. Across all acquisition groups there were no false activations in 151 omissions per law.
* At p = 5, N = 24 and e = 54 or 100, both laws gave 21/25 or 13/25 respectively. Raising e to 200 gave 17/25 in the linear coupling and 25/25 under saturation. This nonmonotonic behavior precludes a general threshold claim. At p = 9 and e = 200 the five selected charged probes went from 5/5 to 4/5. At e = 2 all eight selected nine-state probes were silent in both laws.
* For the two codes we tracked peak absolute deviation on the (1,1) launch, plus (1,0) for p = 9, with four amplitudes per setting. The linear coupling exceeded 10¹² on ticks 36 for p = 5 at e = 200 and 79 and 35 for p = 9 at e = 100 and 200 with (1,1). Those runs stopped at this cutoff. Under saturation the peak stayed below 517 through tick 128 in all twelve settings. These are finite records. The interaction bound |E| ≤ γ C ‖w‖² follows from the bounded b and the norm of L. It neither supplies an energy bound on the logarithmic system nor proves numerical stability for arbitrary launches.

## A counterexample to positive total source

After summing over all sites, the added acceleration is γ Σ b′(S) w ⋅ Lw. With a constant weight this is a nonnegative difference energy. A varying positive weight can change its sign. Set the neutral field to 20 except at the origin, where it is −20. Add a unit counter cosine at the origin and ten times the same cosine at its fifth W neighbor. The values of S there are 0 and 20−40/C. Averaging over counters gives the sum

    γ/2 [6(1+κ) − 10 + b′(20−40/C) (600(1+κ) − 10)].

Direct summation agrees with this expression to 10⁻¹⁴ in absolute units. The result is +.3562994 with linear coupling and −.00130385 with saturation. This counterexample concerns the total additional source on a prescribed field. The [positive bond prescription](../../round114/edges/protocol.md) tests a separate local density.

## Replay

Run `sh replay.sh`, or `sh replay.sh --fresh` to run the C++17 trajectories. Python uses the standard library. In profiles.bin the acquisition order is given by acquire.py. Each short case stores two sequences of four axial profiles, linear then saturated. The first three are the observed deviation, and the last is (b′−1)M on the first frame before applying T. For stability runs the records are the peak deviation at each step with trailing zeros after termination. Results, derivative checks and protocols have separate checksums. These are deterministic comparisons using a shared simulation law and detector.
