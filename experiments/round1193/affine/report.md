# The finite-rate exterior speed survives the full internal restoring force

For the compensated edge system linearized about an exact label-uniform affine equilibrium, the sharp exponential exterior speed on bounded physical times is the [homogeneous principal speed](../../round1192/exterior/report.md). This includes a spatially varying internal site Hessian. It applies at fixed r=Ωh>0 in any of the tested dimensions. The initial perturbations may depend on h, with initial energy supported in a common bounded physical region. The affine equilibrium is a background on the infinite lattice. Its own total energy need not be finite. We study the energy of the linear perturbation.

## Statement and variables

Take the positive [edge square](../../round1183/response/report.md) with B>0, lattice spacing h and physical time t=hτ. At physical position hj put Xⱼ=(a+h s·j)1 and let each internal edge oscillator be at equilibrium. Its displacement vanishes since the two squared strains are equal. All background forces vanish. The site potential X²·M(X²)/8 has Hessian (a+h s·j)² M there, since M1=0. Use the kinetic and strain variables W of R1192 and augment them by

    zⱼ=h(a+h s·j) M^(1/2) uⱼ = Λⱼ uⱼ,

where u is the field displacement. The perturbation energy in lattice units is ‖(W,z)‖²/2. The additional evolution in lattice time is z′=Λpᵤ and pᵤ′ receives −Λz. This skew multiplication operator generates a unitary group on the enlarged space by pointwise rotation. Adding the bounded skew principal generator preserves unitarity. These statements also cover sites where Λ vanishes.

Let V be the supremum of the principal group speeds. For fixed T and any ε>0 there are positive constants C and κ, uniform in 0<h≤1, such that the energy norm fraction outside distance (V+ε)t+δ from the initial energy support is at most C exp(−κδ/h) for 0≤t≤T and δ≥0. The constants may depend on the common support region, slope and T. Every speed less than V fails for some fixed positive t and δ. This does not assert sharp exponential decay exactly at V.

## Upper bound

Let the initial support lie in a ball of physical radius R₀. First truncate the multiplier Λ to zero beyond a fixed ball of radius R₁>R₀+(V+ε)T+1. The truncated perturbation is a multiplication operator of norm at most C₁h. It commutes with every real exponential weight. For any direction n, the principal propagator conjugated by exp(η n·j) has norm bounded by C₂ exp[η(V+ε/4)τ] for sufficiently small fixed η, uniformly in n by R1192. Duhamel iteration adds a factor at most exp(C₁C₂ hτ) on the truncated system. On the physical observation interval this costs only a constant. The same estimates hold on the added zero block.

Applying the weighted estimate to impulses at any site gives kernel decay C_T exp[−η(|j−k|−(V+ε/4)τ)]. Translation invariance of the perturbed system is unnecessary. Summing the kernel outside distances D≥(V+ε/2)τ+ℓ gives a norm bound C_T exp(−ηℓ/2), after reserving a small fixed fraction of the exponent for spatial summability as in R1192. On the omitted region the truncated solution at any τ≤T/h consequently has exponentially small norm even after multiplication by C h(1+h|j|). For example decompose into shells of width one lattice spacing starting at radius R₁/h. At shell index m the excess distance is at least 1/h+m up to a constant rounding error, and the multiplier grows at most as C h(1+R₁+hm). Summing gives C_T h exp(−κ₁/h). By exact unitarity of the untruncated evolution its difference from the truncated solution has norm at most C_T exp(−κ₁/h) for normalized data.

This establishes the asserted bound for bounded δ. For completeness, arbitrarily large δ also obey it. In the interaction picture of the full on-site skew generator the remaining finite-range generator has a uniform norm bound even after a fixed exponential tilt, because the on-site rotations commute with the tilt. The tilted propagator norm is at most exp(C₃τ). The same kernel summation therefore gives exponential decay beyond a fixed larger speed. Use that estimate for δ larger than twice that larger speed times T, and decrease κ to cover the intervening bounded range.

## Lower bound

Choose a regular principal packet from R1192 at speed above a putative smaller bound, with Fourier support away from zero frequency. Use the corresponding principal displacement u₀, including its complex conjugate to obtain real data. The initial Fourier amplitudes can be smooth on a compact regular patch. Two wave-vector derivatives of the evolved amplitudes show

    ‖u₀(τ)‖ ≤ C,     ‖ |j|² u₀(τ)‖ ≤ C(1+τ)².

Lift the principal solution to the extra coordinate z₀=Λu₀. Its only residual in the full equations is Λ²u₀ in velocity. This has norm at most C h²[1+h²(1+τ)²] for fixed a and s. Over τ≤T/h the integrated defect is O_T(h), and unitarity controls its effect in energy norm. Choose the patch narrow enough that a positive energy fraction lies beyond the candidate slower cone with fixed positive physical slack at t=T>0. Finally truncate the initial displacement and velocity to a sufficiently large fixed lattice radius. Smooth Fourier data have rapidly decreasing spatial tails, and the additional energy variable costs at most C(1+|j|) times the initial displacement for h≤1. The initial truncation error can be made uniformly small, and remains so by unitarity. Its physical support radius shrinks to zero. This proves sharpness.

The theorem allows highly oscillatory perturbations. Restricting the initial data to a fixed smooth physical profile could hide these branches. No conclusion about nonlinear propagation or perturbations of spatially varying strain follows.

## Packet test

The [experiment](protocol.md) uses the one-dimensional upper mode at r=.1, s=.5 and a=1, with 8192 cells. Its field and edge velocities, spatial gradient, completed edge square and full site term evolve together under the skew generator. The [code](full.py) applies a Chebyshev expansion of its exponential using a row norm spectral bound and independently increases the polynomial degree. The principal reference is exact in discrete Fourier modes. The initial cutoff was sharp in wave number and left visible spatial tails around 4 × 10⁻⁸ near the boundary. Both the first calculation (`cutoff.log`) and the smooth cutoff repeat (`full.log`) are archived. In the repeat the sampled tail beyond 3800 cells was below 7 × 10⁻¹⁷ at final time. The periodic box has a seam in the affine coefficient. This numerical check supports the infinite-volume argument and does not replace it.

| h | Joint error at t=2 | Error divided by h | Energy beyond cT+.04 |
|---|---:|---:|---:|
| 1/64 | .09627 | 6.161 | 78.28% |
| 1/128 | .04801 | 6.145 | 98.58% |
| 1/256 | .02399 | 6.141 | 99.85% |
| 1/512 | .01199 | 6.140 | 99.81% |
| 1/1024 | .00600 | 6.140 | 99.82% |

Error is the norm of the state difference relative to the initial full energy norm. All full relative energy drifts were below 2 × 10⁻¹⁴. Increasing the polynomial order changed the state by less than 10⁻¹⁹ in relative norm. The finest final energy centroid divided by elapsed time was 1.05688 versus c=.97468. The independent variable in this comparison is h. The exchange frequency increases as .1/h.
