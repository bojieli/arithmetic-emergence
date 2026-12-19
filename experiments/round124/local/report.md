# A local restoring scale is possible, with two limitations

A quartic interaction with no input for box size produces an inverse screening length proportional to 1/N for a family of extended waves with fixed total squared amplitude. The coefficient depends on the excitation. A sextic interaction produces a weaker restoring scale and admits a nonzero asymptotic inverse-square flux in the radial continuum reduction. Both support exact bounded charged waves. Both leave those waves vulnerable to long spatial modulations.

## A vacuum restriction and a local alternative

A translation-invariant, finite-range rule on a fixed periodic vacuum has the same homogeneous linearization on every compatible cover larger than its stencil. The uniform sector only sums the coefficients of each translated copy. Consequently a positive **vacuum** mass proportional to 1/N cannot arise from this rule while that local state stays unchanged. A winding, changing density, altered boundary condition or new state can evade the premise. Local positivity or symmetry alone does not determine the coefficient.

Keep the exact critical [R119](../../round119/affinestability/report.md) five-counter graph at ε=1, h=.2 and γ=.001. Let P average the counter, T=I−L/C, S=TPd, w=(I−P)d for deviation d. The positive Laplacian L has unit-step weight K=.20890894205 and fifth-step weight one. C=12(1+K), D=K+25. Replace the prescribed [R122](../../round122/infrared/report.md) mass with

    ΔV=β Σᵢ Sᵢ^(p+1)/(p+1),       Δacceleration=−β TP(S^p),
    p=3 or 5,   β>0.

This analytic, even, positive correction leaves the checker and the free linearization unchanged. It adds no field. Its curvature in S is βp S^(p−1). Near a uniform state the induced scale depends on the field amplitude. For the normalized critical temporal mode g and b(S)=S/√(1+S²), the exact Wronskian balance becomes

    Wₙ=gₙ⟨dₙ₊₁⟩−gₙ₊₁⟨dₙ⟩,
    Wₙ−Wₙ₋₁=h²gₙ⟨γ b′(Sₙ) M(wₙ+Sₙ)−β Sₙ^p⟩.

M is half the weighted sum of squared incident differences. The brackets here denote a spatial mean. A positive mean can now balance a positive source. The interaction is an explicit model change.

## Source strength selects the scale

Use the exact [R122 rotating-wave reduction](../../round122/infrared/report.md), independent of y and the axial coordinate, periodic in x modulo five. Write

    dₙ(x,z)=mₙ(x)+A Re(qₙ(x) exp(2πiz/5)),
    mₙ₊₄=mₙ,   qₙ₊₄=exp(iθ)qₙ,   q₀(0)=1.

The counter average removes the term at twice the phase, so the equations close. Let q* be the normalized free solution at the lowest first-counter eigenvalue λ₀=.21591825714. Brackets below average over the four-tick and five-column cell. Define A=aN^(−3/2) to compare the same total squared-amplitude scale in different boxes. This is an experimental normalization. The local update uses neither a nor N.

With s=N^(−3/p), seek m=s b₀g+s^p u, u orthogonal to g. The differences of S are O(s^p) and the quadratic charged source is O(A²)=O(s^p). Divide the neutral residual by s^p and the charged one by A. At s=0 the homogeneous projection gives

    β b₀^p ⟨g^(p+1)⟩ = γ a² λ₀ ⟨g |q*|²⟩/2.
    μ² = pβ (s b₀)^(p−1) ⟨g^(p+1)⟩ / ⟨g²⟩.

The positive root has nonzero derivative for a≠0. On the complement of g the periodic neutral operator is invertible. The vacuum charged phase is simple in the five-column problem, with nonzero phase derivative and normalization fixing its complex scale as in R122. The limiting Jacobian is block triangular in the order charge, b₀, u. All divided equations extend smoothly since only A² remains. The implicit-function theorem gives exact bounded solutions at sufficiently small s. The second formula is the leading projected curvature, before allowing the charge amplitude to relax.

Thus m scales as a^(2/p) N^(−3/p) and μ as a^((p−1)/p) N^(−3(p−1)/(2p)). Among these analytic even leading powers, only the quartic gives μ proportional to N⁻¹. At fixed amplitude per site there is no such scaling. At zero charge this branch ends at a massless vacuum.

90 nonlinear solves (`rotating.txt`) varied N from 10 to 160, a over 7.5,15,22.5 and β over .25,1,4. Full residuals including the omitted gauge equation were below 4.81×10⁻¹⁵. Peak tube bounds were below .860. Means differed from the leading prediction by at most .622%. At a=15 and β=1, quartic μN/√D=.06701, far below the value 1.94577 that cancels the periodic Coulomb offset in R122. For sextic the ratio fell from .03933 to .02259. The new state law does not select that earlier coefficient.

## Localized launch and perturbations

Full updates (`full.txt`) apply only the new restoring term to the original compact +.4,−.4 displacement at a single site on equal consecutive slices. At β=1 every regulated run remained in the affine tube through 30000 ticks. For N=10 and 20, the largest mean magnitudes were .01016 and .00505 with quartic, .06908 and .04542 with sextic. The massless N=10 run exited at tick 13817. Massless N=20 reached .560 in the same window. Changing the initial mean by ±.25g, halving the charge, or adding .001 cos(2πj/N) in the axial direction on N=10 left every regulated run within the guard. The balance discrepancy was below 7×10⁻¹⁴. These finite records do not establish confinement or stability.

## A long-wave instability despite a positive restoring term

The co-rotating real perturbation problem uses five neutral columns and two real first-counter quadratures per column on two successive slices. Use the orthonormal counter basis 1, √2 cos(2πz/5), −√2 sin(2πz/5). For axial wave number k let

    dₖ=4K sin²(k/2)+4 sin²(5k/2).

In each first variation the Laplacian on a perturbed quantity gains dₖ. The unperturbed wave has no axial gradient. The [30-dimensional transfer](tangent.py) differentiates both terms of the interaction, advances four ticks and rotates back by θ. At a=15, β=1, all nonzero axial harmonics of the original boxes at N=10,20,40,80,160 had log spectral radius below 1.1×10⁻¹⁴ per cycle in this sector. The next phase after the two phase-related multipliers at k=0 agreed with 4hμ to within .265%. This test includes charge backreaction.

Repeating exactly the same wave on a longer axial cover keeps the local state unchanged and admits much smaller k. Results (`tangent.txt`) show growth for all ten waves. The N=10 quartic example on an axial length of 18860 gives 2.403×10⁻⁶ per four ticks. Sextic at axial length 11110 gives 6.708×10⁻⁶. These are linearized exponents. The calculations use translation symmetry to evaluate the allowed modes without evolving a large box.

### Why the instability must occur on sufficiently large cubic boxes

Let H(dₖ) be the real symmetric four-tick Hessian δ²/h²−aₙ plus the spatial potential Hessian, where aₙ is the affine on-site slope. Impose the same rotation as the base solution at the ends. At zero wave amplitude and k=0 its soft space has three real directions, the neutral g and the real amplitude and phase of q*. The rest remains separated from zero. For the actual small-amplitude wave take the normalized charged directions q and iq instead. At k=0 both are exact zeros of the charged diagonal block because the charged equation is linear for a prescribed m. Only the phase is a zero of the full operator. The coupling to the phase vanishes also at nonzero k. The local phase rotation leaves the projected density unchanged to first order, since the base wave has no axial differences. The charged diagonal shift with dₖ is real scalar multiplication by dₖ(1−2γb(S)) at each site.

Eliminating the separated directions by a Schur complement, the amplitude and neutral entries have leading form

    [ dₖ+μ²       −BA  ]
    [ −BA          dₖ  ],
    B²=2γ²λ₀² ⟨g |q*|²⟩² / (⟨g²⟩ ⟨|q*|²⟩).

The off-diagonal element follows by differentiating the uniform coupling −γb(S)⟨w,Lw⟩. Projection onto the normalized charged quadrature supplies the factor √2. Numerically B²=2.81355×10⁻⁸. The phase stiffness is dₖ[1+o(1)]. For the first cubic harmonic dₖ=O(N⁻²) and μ²=O(N⁻²) for both powers. The neutral diagonal corrections from b″M are O(‖m‖ A²), and terms from background gradients are O(A²). Couplings of soft to separated directions are O(A+dₖ+μ²), so eliminating them costs O(N⁻³) in each entry. The phase mixes into the separated directions only at order dₖ. Eliminating the positive phase therefore preserves the leading mixed coefficient −BA+o(A) and leaves both diagonals O(N⁻²). Their product is O(N⁻⁴). The square of the mixed term is asymptotic to B²a²N⁻³. The soft matrix consequently has one negative eigenvalue for all sufficiently large N.

For completeness, the sign of det(I−M₄) for the co-rotating transfer is the sign of (−1)^15 det H. One can eliminate the interior slices in the two-step recurrence with unit leading coefficient. The endpoint equations are exactly (I−M₄) on the initial pair, up to an invertible rotation of determinant one. Equivalently, adding a parameter tI to H gives the same roots with the same multiplicities by these row eliminations. The leading transfer term over four steps is (−h²t)^4 times the inverse rotation on the advancing block, giving the stated sign. The separated Hessian has 45 negative directions, three higher temporal modes for each of the 15 real spatial quadratures. The other separated modes have positive stiffness at vacuum. These counts persist by continuity. With one extra negative direction, det(I−M₄)<0. Since det(xI−M₄) is positive for large positive x, a real multiplier exceeds one.

This proof concerns an extended coherent branch and its invariant perturbation sector. It also applies to the R122 rotating branch with externally imposed μ² proportional to N⁻². It excludes a general argument for stability based on regulating the mean alone.

### Scale check

The predicted edge is dₖ(dₖ+μ²)=B²A². A [follow-up](follow.md) located the sign change of det(I−M₄) by bisection on products computed in binary64, with elimination in 40-digit decimal arithmetic. Edge measurements (`onset.txt`) agreed within .037% for quartic and 1.98% for sextic. All cases had negative determinant at half the estimated edge and positive at twice the edge. Eigenvalue reciprocal errors stayed below 4×10⁻¹⁴. Decimal elimination cannot restore digits lost in forming the transfer.

Putting dₖ≈4π²D/N² and a=15 into the leading formula yields a crossover near N=1.56×10¹¹ for the first harmonic. This number is an extrapolation. The asymptotic proof of eventual instability does not depend on observing that size. The repeated-cover test holds local intensity fixed and changes total intensity. The cubic proof keeps total intensity on the same scale.

## Static tails in three dimensions

In the weak, smooth, static radial exterior reduction write Δφ=κφ^p with positive κ, boundary φ(1)=1 and decay at infinity. This retains the leading potential term and gradient energy. It is a continuum diagnostic. Derivative interactions of the original rule can change subleading terms and the core matching. The outward dimensionless flux F=−r²φ′ obeys F′=−κr²φ^p. For a positive decaying exterior it is nonnegative and decreasing. A nonzero limit would imply φ∼F∞/r. For p=3 this consumes an infinite logarithmic amount of flux and is impossible. For p=5 the explicit solution is

    φ(r)=c / √(r²−1+c²),       c²=6/(3+√(9+12κ)).

The limiting flux equals c>0. The radial test (`radial.txt`) uses t=log r, y=rφ, solves y″−y′=κ exp((3−p)t)y^p with y(0)=1, y′(T)=0 and measures F=y−y′. With κ=1 and step .01, F at t=60 is .09580 for quartic and .889549 for sextic, against the exact sextic limit .889544. Doubling T from 80 to 160 changed those fluxes by less than 10⁻¹². Halving the step from .02 reduced the sextic error about fourfold. Weak fields can mask the quartic loss over very large intervals. These radial checks give no full lattice tail theorem.

## Reproduction

Run `sh replay.sh` here. Python 3, a C++17 compiler and LAPACK with the dgeev_ interface are required. The [initial protocol](protocol.md), [tangent plan](tangent.md) and [edge follow-up](follow.md) were saved separately. The scripts reuse R119 and R122 source without changing it. Hash checks test same-platform repeatability and can vary by math library.
