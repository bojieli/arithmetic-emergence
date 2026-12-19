# R514 — Does conformal clock timing select three spatial dimensions?

**Only after stating extra assumptions.** Requiring special conformal covariance of the canonical wave equation fixes a relation between spatial dimension d and homogeneous potential degree q. A local positive sextic on exactly the same arithmetic graph, with unchanged linear spectrum and independent sign flips, passes the clock test in two spatial dimensions. The original choice of a *single* analytic sign-even feature squaring its differences along each edge does single out d=3 if exact special conformal covariance is separately required. Neither result explains why a dynamical universe would choose one dimension.

## The derivative measured by R501

Use a canonical scalar multiplet in d spatial dimensions, D=d+1, □=∂ₜ²−Δ and □F+g(F)=0 with g=∇V of degree q−1. The infinitesimal transformation with parameter η has derivative

    δF = α t F + K F,       K = (t²+r²)∂ₜ/2 + tr ∂ᵣ.

The commutator [□,K]=2t□+(1−d)∂ₜ, and g′(F)F=(q−1)g(F). Therefore

    (□ + g′) δF = (2α+1−d) ∂ₜF + [α(q−2)−2] t g(F).

For this to vanish on arbitrary solutions with nonzero interacting force requires both coefficients zero, hence

    α=(d−1)/2,       q=2+4/(d−1),       d=1+4/(q−2).

At d=1 no finite power satisfies these conditions for a nonzero force. Shift representations and derivative interactions are outside this calculation. The calculation uses no assumption of stationarity. At the center every complex linear phase projection c(F) with nonzero modulus has derivative δφ=t²φ′/2 since a real amplitude multiplier leaves its phase unchanged. This is stronger as a full-field identity than a phase fit. A special solution can satisfy one readout without the operator identity holding.

On the finite conformal orbit define b=η/2 and D₀=(1−bt)²−b²r². The transformed field is D₀^(−α) F((t−b(t²−r²))/D₀,r/D₀), where D₀>0. On the center its time is t/(1−bt). A unit exterior vacuum transforms to (1−bt)^(−2α) at the center and is spatially varying at second order. This cannot establish a finite-amplitude result for a spatially homogeneous roll. R500 and R501 already make the preparation caveat explicit.

### Which H would an observer measure?

The fractional amplitude slope of the rolling exterior is Hρ=αη at first order. Every mass gap obeys m(ρ)=m(1)ρ^((q−2)/2) since the Hessian scales as ρ^(q−2). Therefore the fractional gap drift Hm=(q−2)Hρ/2 equals η at a matched point. The central phase response per Hm is always t²φ′/2. Per Hρ the ratio to that expression is 1/α=2/(d−1). These coincide only in three dimensions. Unit response **per independently measured canonical amplitude drift**, plus the full conformal relation, fixes d=3. A clock calibrated by another mass gap cannot make this distinction. The additional amplitude calibration is essential. Here the slope conversion uses the analytic homogeneous Hessian, not a new operational measurement of an exterior clock.

## What arithmetic fixes

R372 chose F(Q)=Q+Q²/2 so with X=1+Q the graph contribution is a sum over edges of (Xᵢ²−Xⱼ²)². If retaining this specific law, q=4 and conformal covariance indeed requires d=3. The modulus alone does not enforce this feature.

There are two ways to obtain a more explicit **conditional uniqueness** result.

1. Keep the single real feature edge law [f(a)−f(b)]², independent sign flips and analyticity at the origin, but do not specify f. If the potential is homogeneous, setting just one vertex to x forces [f(x)−f(0)]² proportional to |x|^q, since all incident edges contribute the same square. Sign invariance of the full potential requires f(x)=f(−x) by varying the common value at neighboring vertices. A nonconstant analytic f thus has f(x)−f(0) proportional to an even power xⁿ, up to constant sign. Then q=2n is a multiple of four. For integer d≥2 the conformal relation gives 2<q≤6, leaving only q=4,d=3. This uses a single feature and independent signs, which are considerably stronger than modular equivariance.
2. Even without the feature constraint, a nonzero analytic homogeneous potential bounded below on all real fields has even integer degree when q>2. An odd-degree polynomial changes sign on opposite rays. Hence either q=4,d=3 or q=6,d=2. If also requiring a static unscreened monopole of nonzero strength with finite far-field energy, its gradient decays as r^(1−d), and the far integral ∫r^(1−d)dr needs d>2. This again leaves only d=3. This criterion invokes the same exterior condition as R412 but does not use the charge-protected weak-binding branch. Screening invalidates the exterior step and its explicit mass also breaks the conformal identity, as anticipated by R449.

Counterexamples remove each closure condition. With Q₂=mean X² define Vq=Q₂^((q−4)/2) V₄. This preserves independent sign flips and the modular translations. All q have the same Hessian at X=1 since V₄ and its gradient vanish there. At q=10/3 and 3 this is nonpolynomial. The fields tested stay around a nonzero background. A q=6 example even preserves strict graph locality and signs, multiplying each (a²−b²)² by (a²+b²)/2. Another q=6 example replaces each difference of squares by a difference of cubes and scales the squared result by 4/9. This keeps the single-feature architecture while sacrificing independent signs. Both are analytic and positive. Even a sign-even single feature can evade the first theorem without analyticity, for example f(x)=|x|³. Near X=1 this coincides with the cubic feature.

The shared vacuum Hessian follows immediately from the quadratic edge expansion. I also checked with an independent direct edge-polynomial calculation at p=5. Discrete coefficient extraction for random x-vectors found nonzero (1,1,−2) and (1,2,2) cubic vertices about X=1 in orig and all three sextic variants. These forbid continuous reweighting of the two counter pairs. The forbidden quadratic (1,2) coefficient was below 7×10⁻¹⁷. The largest discrepancy of a random directional Hessian from the shared graph form was 5.2×10⁻¹⁶. The higher nonlinear interactions do differ. Only the q=4 entries implement orig exactly.

## Independent time-domain measurements

Use a regular radial wave in the 25-component x,z block, y,w independent, vacuum 1. Choose carrier k=1 or 2, and lowest x eigenvector u of unit RMS in that counter. Measure time and radius in the carrier's inverse gap. Launch

    F(0) = 1 + .025 u cos(2πkz/5) exp(−r²/128)
    P(0) = .025 u sin(2πkz/5) exp(−r²/128).

These are finite-time wave clocks, with no claim of bound or long-term persistence. Evolve the real-cell force and tangent at all radii using fourth-order differences, the regular d∂ᵣ² limit at the origin, and leapfrog. The edge at 80 is beyond the central observation cone t≤32. Initial tangent data are r²P/2 and αF+r∂ᵣF+r²(ΔF−g)/2. Read the center by projecting on u exp(−2πikz/5), retaining both its modulus and phase. Minimum modulus in the main suite exceeds .009. Measure ℓ² discrepancy over 4≤t≤32 in increments of .5 (the auxiliary dt=.04 traces sample every .52 through 31.72) relative to the predicted signal norm for the central phase and entire central multiplet separately. This differs from R501's four interval scores, so numerical error magnitudes across rounds cannot be directly compared.

| d | q | max field ppm | max phase ppm, dt=.01 | max phase ppm, dt=.005 | response per Hρ versus per Hm |
|---|---|---:|---:|---:|---:|
| 2 | 6 | 2.89 | 22.06 | 5.48 | 2 |
| 3 | 4 orig | 1.54 | 25.86 | 6.43 | 1 |
| 4 | 10/3 | 1.00 | 26.78 | 6.65 | 2/3 |
| 5 | 3 | .73 | 27.44 | 6.80 | 1/2 |
| 2 | 6 edge weight | 3.93 | 22.17 | 5.51 | 2 |
| 2 | 6 cube feature | 3.93 | 22.17 | 5.51 | 2 |

Maxima are across both carriers, dr=.2. Field errors use the finer dt. Separate grids with dr=.8,.4,.2 and dt=.04,.02,.01,.005 are in the tables. Finite launch differences at ±10⁻⁶ and dr=.4,dt=.02 reproduce the phase tangent within .164 ppm of the predicted ℓ² norm across the full panel. The last column normalizes by gap and amplitude analytically.

**Cross-controls.** With α=(d−1)/2, a quartic in d=2,4,5 gives relative phase errors 48.42%, 47.16%, 93.25% and full-field errors 19.33%, 6.21%, 8.93%. Holding the launch fixed exactly as R501 instead, α=1 for all quartic tests, yields phase errors of 1.079%, .310%, .355% and field errors 1.78%, .908%, 1.62%. The fixed-launch phase discrepancy at d=4 changes from .308% to .310% when dt halves. A one-percent phase gate would have accepted these d=4,5 cases. An approximate phase match alone is a weak dimension test. The quartic d=3 and sextic d=2 cases satisfy both launch conventions since α=(d−1)/2=2/(q−2).

## Implication for the project

The experiment supplies a way to test consistency between an independently inferred nonlinear degree, the dimension inferred from propagation, and clock response. It does not generate dimension from an unspecified algebra. A useful discriminant is to measure how the *same* gap depends on a separately controlled background amplitude, or to probe the higher vertices that separate the edge laws. The d=2 sextic clocks here are finite-time observations. They do not overcome the infinite-energy unscreened static exterior in d=2. The p=5 arithmetic, the dynamical criteria for persistent matter, and the requirement of conformal time response constrain different features of the construction.

## Replay

Use sh replay.sh on a CPU host with g++, Python, NumPy. The run used cloudml3:/public-tools/r514 with four concurrent single-threaded jobs. All .npz center histories and raw .txt summaries are here. The arrays contain t, real and imaginary carrier projection, modulus, phase tangent, predicted phase tangent, RMS vector error, and RMS vector prediction, plus separate arrays for the centered finite-difference phase estimates. The local verify.py recomputes both errors for all 264 traces. The fixed run uses α=2/(q−2). Clock files contain the projected gain along the predicted phase curve, while ratio errors use the full discrepancy. The raw jacerr column is an absolute centered numerical derivative check at the final field perturbation, not a normalized solver tolerance. Raw sweep ordering may change across runs.
