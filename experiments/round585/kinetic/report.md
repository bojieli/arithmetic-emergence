# R585 — A common speed and a common inertia are separately testable

**One sign vacuum, one drive and readout pattern, two momenta.** In the fixed quadratic continuum theory a matched impulse and readout along a single-residue-flipped vacuum having just one squared-frequency pole at each of two momenta forces both scalar inertia and scalar directional stiffness. One momentum may be zero. Equivalently test vanishing spectral variance using the first three response moments. The probe couples to the original X coordinates. No comparison across individual central characters or assumed sign covariance of the transport is required.

Frequencies alone need care. The [R577](../../round577/selection/report.md) acoustic test forces a common cone even with matrix inertia, yet it leaves the inertia undetermined. There are non-scalar inertias for which *all* frequencies about the uniform and single-flip vacua agree at *every* momentum. The counterexample below preserves homogeneous transport and the primitive graph symmetries.

## Framework

Use fixed real symmetric positive inertia A and directional stiffness B=B(n), both invariant under left translations of H₅×Z₅. Write N=625, M=L/8 the primitive connected graph operator, s=1−2eᵢ, S=diag(s), v=s/√N and t=|k|². The original force X M(X²)/2 gives the linearized restoring matrix

    H(t)=SMS+tB,      H(t)u=ω²Au.

Here all entries of X are measured in the same original field units. No mixed time-space term, derivative-dependent inertia or higher-order spatial dispersion is included. Both matrices act on fields at one macroscopic point. At the level of the folded lattice they describe the continuum limit. The coefficient A is the same across vacua. An arbitrary change of field basis could whiten A but would also change the orig interaction and the physical drive.

### Acoustic branch

Write ℓ(t) for the lowest generalized eigenvalue. The ratio ℓ(t)/t is the minimum of

    [uᵀBu + uᵀSMSu/t]/(uᵀAu).

For 0<t₁<t₂ equality of the two ratios forces a minimizer at t₁ to lie in ker SMS and also minimize at t₂. Thus Bs=c²As. Its left translates are all single flips, spanning the cell since 11ᵀ−2I is invertible. Consequently B=c²A. Conversely this condition gives ℓ(t)=c²t. Equivalently the coefficient of t² in ℓ vanishes, by applying the isolated-eigenvalue expansion of R577 to the pencil whitened by A^(−1/2). In three dimensions repeat the directional tests on a spanning set of six quadratic forms to obtain one ellipsoid. The value of c and isotropy need separate input.

Any A>0 with B=c²A passes this test. The kinetic energy per field direction is still free to vary, including across central characters.

## Response criterion

At fixed t apply a small external force along v and read out the projection on v. The susceptibility in squared frequency z is

    χₜ(z) = vᵀ[H(t)−zA]⁻¹v = Σⱼ wⱼ/(λⱼ−z).

Here λⱼ are the distinct eigenvalues of K=A^(−1/2)H(t)A^(−1/2), and wⱼ=‖PⱼA^(−1/2)v‖²≥0 with Pⱼ the spectral projectors. Let mᵣ=Σ wⱼ λⱼʳ. The projected velocity after a unit impulse is Σ wⱼ cos(√λⱼ τ), so m₀,−m₁,m₂ are its initial value and second and fourth derivatives. A single pole is equivalent to

    m₀ m₂−m₁²=0,     or     H(t)A⁻¹v = λv.

This detects the support of one nonnegative spectral measure. Degeneracies elsewhere do not matter. At two distinct t, subtraction gives BA⁻¹v proportional to v and SMS A⁻¹v proportional to v. The second proportionality constant vanishes on taking the scalar product with v. Connectedness gives A⁻¹v proportional to v. Translating the single flip now forces A=aI, then B=bI. The converse is immediate. The measured m₀=1/a calibrates a in the chosen drive and field units. Without such calibration only a common scalar normalization follows.

For the rest test t=0, **the second time derivative alone suffices**. Its negative is m₁=(A⁻¹v)ᵀSMS(A⁻¹v), which vanishes precisely when A=aI. The initial velocity after an impulse then stays entirely in the zero mode. In the uniform vacuum this same matched response is pure zero frequency for *every* homogeneous A. Thus requiring no additional oscillations when changing to one flip suffices. This rest test plus the acoustic equality also determines both A and B. If initial derivatives are impractical, at t=0 compare xχ₀(−x) for any two different x>0. Each positive λ contributes a strictly increasing term w x/(λ+x), so equality has the same implication. These are Laplace transforms of the projected velocity. Equality at a single positive elapsed time can be spoiled by revivals.

The experiment uses a patterned force across the cell. It is local in macroscopic space at the level of the kinetic law, though isolating a specified momentum requires spatial preparation or Fourier analysis. A truly single-residue alternative compares the kinetic work per squared velocity for a constrained impulse along eᵢ with the free impulse response there. The product Aᵢᵢ(A⁻¹)ᵢᵢ is at least one by Cauchy–Schwarz. Equality forces eᵢ to be an eigenvector, then homogeneity forces scalar A. This tests one clamp and one release, assuming all other velocities can be constrained.

### Sensitivity and limitations of single numbers

The rest zero-pole weight is 1/(vᵀAv). The total spectral weight is vᵀA⁻¹v. Their difference is the nonnegative weight in gapped modes. Saturation in one flip is another equivalent scalar-inertia test. By contrast equality of only the direct inertia or only the free susceptibility between uniform and flip is insufficient. For W the right W hop, set

    T=.2(W+Wᵀ−W²−(Wᵀ)²).

A=I+T with B=A gives direct inertia one on both probes, but flip free susceptibility 1.00128. A=(I+T)⁻¹ with B=A reverses those results. Both pass the acoustic test exactly.

For D=A⁻¹ and D1=d1 put E=D−dI. Then E v is orthogonal to 1, and ‖Ev‖²=4 Tr(E²)/N². If μ₁ and μ₊ are the first positive and largest eigenvalues of M, the rest response obeys

    μ₁(1−2/N)² 4 Tr(E²)/N² ≤ m₁ ≤ μ₊ 4 Tr(E²)/N².

Indeed the projection of Ev perpendicular to v retains at least (1−2/N)² of its squared norm. A single flip can dilute the response by a factor of order 1/N. An empirical null with finite precision bounds an average squared deviation, and should be reported with its sensitivity.

## Why one nonzero momentum can fail

Let A=I+.05M, D=A⁻¹, D1=d1, L=M[(2Dᵢᵢ−d)I−D] and J=11ᵀ/N. Define

    P₀=−L+2Lᵢᵢ I,
    P=P₀−N/(N−2) (`P₀1`)ᵢ J,
    B=(2I−P)A.

These are homogeneous functions of M. Expanding s=1−2eᵢ gives SMS Ds=2SL eᵢ=P s. Thus H(1)Ds=2s and the matched response has only one pole at t=1. Yet D is non-scalar and B is not proportional to A. The computed generalized squared speeds range from 1.999855 to 2.036732. Positivity also follows from ‖M‖≤1.5, d=1, ‖D−I‖≤.075, whence ‖L‖≤.3375 and ‖P‖≤(3+2N/(N−2))‖L‖<2. The normalized variance m₂/m₀−(m₁/m₀)² was within 6×10⁻¹⁵ of zero at t=1 but 3.29×10⁻⁶ at rest. Two momenta remove this cancellation.

## Frequencies without response weights

For any sign s the product of the nonzero squared frequencies at rest equals

    pdet(M) (sᵀAs/N) / det A.

This follows by expanding det(SMS+εA) to first order in ε before and after whitening. Thus ratios to the uniform vacuum recover the normalized quadratic form sᵀAs/(1ᵀA1). Equality on uniform, single and double flips forces off-diagonals to vanish by the four-mask difference 8Aᵢⱼ/(1ᵀA1). Homogeneity leaves one single flip and 312 inverse-pair representatives of double flips. The construction below shows why dropping all double flips while retaining the entire frequency lists can still fail.

### Explicit all-momentum isospectral example

Take B=A. Every generalized squared frequency shifts by t. We construct an A such that uniform and single-flip *rest* spectra agree. Let μⱼ denote the distinct eigenvalues of M, pⱼ their multiplicities divided by N, μ₀=0, p₀=1/N and m=Mᵢᵢ=.75. Let A act by aⱼ>0 on each M eigenspace, choosing a₀=1. Define λⱼ=μⱼ/aⱼ. For distinct λ the rank-two determinant calculation in R577 applies with resolvent (zA−M)⁻¹. Its site residues are pⱼ/aⱼ by transitivity. The double poles cancel because A and M are diagonal on the same blocks. The simple poles vanish exactly when

    μⱼ−m = Σ_{l≠j} (p_l/a_l) (μⱼ−μ_l)²/(λⱼ−λ_l).

At j=0 this holds identically. On positive levels put xⱼ=1/λⱼ, aⱼ=μⱼ xⱼ. Choose the ordering of increasing x by decreasing μ with the two largest μ exchanged. The equations on these variables are the critical-point conditions of

    Σⱼ [pⱼp₀ μⱼ xⱼ − pⱼ(1−m/μⱼ) log xⱼ]
      − Σ_{j<l} Wⱼₗ log(x_l−xⱼ),
    Wⱼₗ=pⱼp_l (μⱼ−μ_l)²/(μⱼ μ_l).

To see existence and uniqueness put y=log x. The potential becomes a sum of strictly convex positive exponential terms, a linear term −Σ Lⱼ yⱼ with Lⱼ=pⱼ(1−m/μⱼ)+Σ_{l<j}Wⱼₗ, and nonnegative convex barriers −Wⱼₗ log(1−exp(yⱼ−y_l)). Every initial sum of L is positive. In fact for a prefix with total p=P, U=Σ p μ, V=Σ p/μ, the sum is P(1−P)−(m−U)V. For an initial set of the largest μ, V≤P/min μ in that set and m−U<(1−P) min μ since the complement contains zero. The first singleton after swapping also has μ>m. Summation by parts now makes the linear term a positive penalty on consecutive gaps minus the total sum times the largest y. The exponential controls large positive y, the total linear term controls overall shifts to negative infinity, and collisions have infinite cost. There is a unique minimum. The level exchange excludes scalar A.

For the top swap, Newton solution gave inertia eigenvalues .990121 to 1.022998. Across t=0,.01,.03,.5,2 the largest uniform versus flip spectral difference was below 10⁻¹⁴. A double flip changed the rest spectrum by .001422. The gapped weight for the matched single flip was 6.255×10⁻⁸, and the normalized projected velocity dropped by 3.71×10⁻⁸ at time one. This distinguishes exact frequency equivalence from equivalence of response weights. The pdet comparison recovered A₀₁=9.008×10⁻⁶ within 2×10⁻¹¹ in the normalization a₀=1. This example is an existence result in the unrestricted homogeneous continuum class. It is not a short-range microscopic selection law.

## Scope and replay

The drive and readout must address the same calibrated X coordinate. A velocity preparation constrained to remain along v is not the free response to an impulse along v. If the inertia or stiffness depends on the chosen vacuum, the translation argument can fail. At finite lattice spacing, momentum-dependent corrections must be controlled. No evidence here derives the absence of gapped response from arithmetic alone or establishes practical access to those sign vacua.

Run sh replay.sh for the full 625-dimensional [checks](check.py) and results (`results.txt`). All tests are CPU linear algebra. The original graph and interaction are unchanged. The varied inputs are homogeneous continuum kinetic and gradient matrices.
