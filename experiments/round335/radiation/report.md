# What cannot be repaired by changing energy weights?

The trace test in R331 held a direct two-tensor matter coupling fixed. Its large residual diagnoses an inconsistent combination of interactions. A stronger constraint arises when two moving scalar waves emit a very long tensor wave. Even after a consistent trace change, the leading divergence cannot vanish for one explicit family of moving collisions at five grid spacings. A finite-range correction reduces this defect to fourth order for smooth waves. At fixed emitted momentum the overall error still decreases at second order.

## Observable and conventions

Use the neutral mixed spatial rule, raw four-tick denominator F and canonical tensor indices from R331. The cubic coupling V includes the normalized spatial double curl and trace subtraction. Scalar momenta p,k are incoming and q,u outgoing. A third wave R=p+k−q−u is a prescribed massless tensor mode on the same dispersion relation. All external waves satisfy their free equations. The signal is the projection of the second-order source onto two orthonormal spatial transverse traceless polarizations at the emitted pole. This is a classical perturbative numerator with common normalization omitted. It is neither a cross section nor a simulation of a detector. At finite spacing longitudinal conservation is approximate, so projections depend on the specified convention.

emit.py solves the last energy constraint by bisection in 32 seeded configurations. For the fixed-momentum test |R_spatial|=.21 the largest energy error was 6.94 × 10⁻¹⁶ and smallest absolute internal denominator .00162. The source combines both recoil paths on each scalar line, both contact terms and the supplied tensor self-interaction. The divergence score uses the norm of the divergence divided by the product of transfer norm and sum of norms of those five contributions evaluated in the corrected convention.

## What the earlier trace experiment did and did not select

For an internal leg with denominator F, write its outgoing and incoming vertices X,Y, with the latter contracted into the exchanged field. Undoing the trace subtraction replaces them by X+FU and Y+Fb, where U is a filtered metric divided by four and b a similarly filtered trace. The change in recoil is

    (X+FU)(Y+Fb)/F − XY/F = Xb + UY + FUb.

The right side is regular. It is exactly canceled by transforming the direct contact as well. The independent real-space calculation in ../congruence derives the contact by transforming the free and linear operators and verifies the necessary source and readout changes. The radiation test computes each term for both paths of both scalar species.

Keeping the contact fixed changed the emitted two-component vector by a median 4.953% of the corrected vector norm in the continuum. Relative errors can be large near a radiation zero. The median divergence score was .0920 versus 1.57 × 10⁻¹⁶. Transforming both interactions restored the full tensor to within 4.69 × 10⁻¹⁶ of the common diagram scale across all six resolutions including continuum. No uniqueness of the off-shell vertex follows.

## Radiation predicted by elastic exchange

Set R=t r+o(t) and let t approach zero at fixed incident momenta. For noncollinear external lines with nonzero exchange denominator, the singular terms are the four external recoil poles. Let A be the amplitude for elastic scalar exchange, σ be +1 for outgoing and −1 for incoming. In the common physical coordinates the tensor numerator obeys

    lim t M = A Σᵢ σᵢ V(pᵢ,pᵢ)/(∂F(pᵢ)·r).

This follows by expanding F(pᵢ±R). A change of the on-shell external momentum along the family contributes zero to its own F. The contact, trace ambiguity and tensor self-interaction are regular for these kinematics. soft.py evaluates the predictor with elastic input alone and numerical derivatives. For 32 opposite incoming pairs, the median relative error in the scaled two-polarization vector at n=4 fell from .08776 to .001382 as t fell from .04 to .000625. The coarse lattice and continuum predictions themselves differ by a median .02598. Agreement with this leading radiation formula does not imply exact conservation.

## A finite-spacing obstruction

Let D map the physical transfer to the linearized canonical staggered transfer at zero. Here D=diag(1,c₀/c,c₀/c,c₀/c) with c₀²=gᵢ(0). Put jᵢ=D⁻ᵀ∇F(pᵢ). The R331 diagonal vertex is jᵢjᵢᵀ/4 because all explicit transfer corrections vanish there. With a scalar weight wᵢ on each diagonal vertex,

    lim dᵀ M = (A/4) Σᵢ σᵢ wᵢ jᵢᵀ,      d=t D r+o(t).

Thus exact transversality requires a linear dependence if the elastic amplitude is nonzero. Any bounded contact or bounded internal contribution has divergence tending to zero. The argument assumes isolated simple external poles, the stated rank-one diagonal coupling up to scalar weights and an unchanged transfer derivative. Extra singular channels or a different dispersion law could evade it.

Choose spatial lattice phases p=x(1,2,4), k=x(4,3,1), q=x(2,4,1), u=x(3,1,4). Each outgoing phase triple is a cyclic permutation of its incoming partner. Energy matches by symmetry and both spatial sums are x(5,5,5). Use tan(x/2)=1/(25n). Up to a common invertible row scaling, the columns are

    (√(1−z²), −z′(λ)∇λ).

refined.py evaluates the determinant by all 24 signed products. The sine and cosine multiples use rational rotation with outward rounding after each operation on a 10⁻⁵⁰ mesh. The intervals for M and κ enclose the model constants. At n=4 the determinant lies between −8.321 × 10⁻⁵ and −8.320 × 10⁻⁵. At n=64 it lies between −2.391 × 10⁻¹⁴ and −2.388 × 10⁻¹⁴. All five intervals exclude zero. rank.py also tests fixed lattice angle. The determinant proves independence, not an invariant measure of the defect size. Exchange is evaluated numerically, about .306 to .310. The interval proof is conditional on nonzero exchange. These are infinite-lattice symbols. Exact momenta need not occur on any particular finite torus.

In moving.py three noncollinear radiation directions approach the same elastic collision. The unscaled divergence norm tends to .001577 at n=4 and .000006343 at n=64. Naive cancellation in the divided differences gave relative vector error as high as 4.73 at t=10⁻⁷. Stabilizing denominators alone failed. stable.py also computes differences of the spatial dispersion by analytic trigonometric differences and a product recurrence. The maximum relative vector error then fell to 1.28 × 10⁻⁵ at that t. The rank calculation is independent of this stabilization.

## Approximate remedy and limit

The temporal component of j is proportional to sin θ where θ is the free phase per sample. The conserved phase is additive for these collisions, with no phase wrapping. Multiply each leg of the cubic coupling by

    P(x)=1+x/6+19x²/360,     x=1−z.

This is the quadratic Taylor approximation of √(θ/sin θ). The diagonal weight P² restores additive temporal behavior through fourth order in the phase. At smooth momenta the mixed spatial stencil gives ω²=cₙ²|p|²+O(n⁻⁴) in fixed units with an isotropic n-dependent speed. Differentiating the free shell shows that θ/sin θ times the spatial gradient is proportional to the gradient of ω². Its leading linear part cancels by momentum conservation. The remaining leading defect is therefore O(n⁻⁴). The free kinetic symbol stays fixed. Applying the filter to the whole action as a change of variables would also alter the propagator and would not implement this proposal.

weights.py tests 48 new unequal-energy collisions. The metric is the norm of Σσ w j/4 with elastic strength factored out. At n=64 the median was 5.964 × 10⁻⁶ unmodified, 4.017 × 10⁻¹⁰ filtered, 4.017 × 10⁻¹⁰ with exact nonpolynomial weighting and 1.193 × 10⁻⁵ with the linear sign reversed. All 48 improved at each refinement. verify.py restores elastic strength and extrapolates the full divergence from t=10⁻⁵ and 10⁻⁶ on the cyclic family. All 15 comparisons agreed within 3.33 × 10⁻⁶ relative vector error.

finite.py repeats the original 32 opposite-pair tests at t=.21 with the filter, holding contact and tensor interactions fixed. Using a common unfiltered normalization, the median n=64 residual changed from 3.384 × 10⁻⁶ to 1.361 × 10⁻⁶. Only 30 of 32 improved at n=4. The rate stays second order. These two experiments use different geometries and observables, so a comparison of rates alone does not isolate frequency as the cause.

## Replay and next discrimination

Run sh replay.sh. The three hashed notes document successive hypotheses without independent timestamps. scores.txt prints the balance and equivalence checks, median divergence and relative vector differences, soft forecasts, worst cancellation errors, median defects and control comparisons. n=0 means continuum. All medians describe seeded cases with no statistical inference to physical populations.

The next experiment should vary emitted momentum and refinement independently on the same moving collisions, subtract the analytically predicted leading divergence and resolve the remaining term by its dependence on direction. A regular local contact contributes linearly in R at first order. A directional residual incompatible with that linear form would restrict which corrections can work. No tensor interaction has been derived from arithmetic here.
