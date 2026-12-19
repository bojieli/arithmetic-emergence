# R1043 · Scalar response on the actual long arithmetic cuts

**The long-wave axial speed rises above the transverse speed by about 0.827% on the coarse cuts and 0.371% on the finer cuts.** Its logarithmic sensitivity to the scalar amplitude is about .0086 and .0047 respectively. This sensitivity is reciprocal in direction and vanishes quadratically under further refinement, uniformly in the length of the arithmetic cut. These values concern a periodic continuation and wavelengths much longer than the simulation box.

## Measurements

Take the unmodified bond rows in each simulation's full axial box and identify its ends for the calculation only. At uniform vacuum amplitude ρ=1, the comparison speed is c=.712768189823743, the independently homogenized limit and also the imposed transverse speed. Δ is 10⁶(v/c−1). The last column bounds α using the measured stiffness and the endpoint inequality in [R780](../../round780/bound/report.md).

| Cut | Clock index | Bonds | h | v axial | Δ ppm | α axial | Pointwise cap |
|---|---:|---:|---:|---:|---:|---:|---:|
| R969 A (`969.log`) | 32500 | 61109 | .04 | .718665482 | 8273.79 | .00860551 | .016032 |
| R990 B (`990.log`) | 65000 | 61109 | .04 | .718663151 | 8270.52 | .00860454 | .016026 |
| R1014 A (`1014.log`) | 224500 | 122209 | .02 | .715415513 | 3714.14 | .00472763 | .007324 |
| R985 B (`985.log`) | 65000 | 122209 | .02 | .715413660 | 3711.54 | .00472645 | .007319 |

The A and B speed differences are just 3.27 and 2.60 ppm of c. Reversing a propagation direction gives zero odd effect in this acoustic coefficient. It cannot explain the observed sign reversal of P's directional clock rate between R969 and R990 by itself.

The earlier [R1003](../../round1003/screen/report.md) calculation already obtained .718650126 on the longer T=960 box used by R1006. Its stored graph penalty divided by stiffness gives α=.008592874. I checked both against a fresh solve. [R777](../../round777/null/report.md), R780, [R781](../../round781/limit/report.md) and [R881](../../round881/cone/report.md) developed the general formula, tensor bounds and a primitive lower bound. The results here add the four production cuts, a precision check and a uniform refinement argument.

## What the coefficient means

Let D be the forward periodic difference, b the axial bond array, M the right-hop graph Laplacian divided by eight, and t=(hρ)². Use averages over bonds and 125 labels. The acoustic speed v and response α obey

    K(t) = min_x ⟨ b(1+Dx)² + t x Mx ⟩,       v = √K,
    α = d log v / d log ρ = t K′/K = t ⟨x Mx⟩ / K.

The graph cost in the screened launch is exactly the numerator of the local sensitivity. That connects the R1003 scalar source coefficient to the uniform-background acoustic experiment. It does not identify the response to arbitrary incident waveforms.

For angle θ from the axis, the low-frequency wave-normal coefficient is V²=K cos²θ + c² sin²θ. Its sensitivity is αK cos²θ/V². The speed along a prescribed ray direction is U=(cos²θ/K+sin²θ/c²)⁻¹ᐟ² with sensitivity αU² cos²θ/K. At 45° on R969 these are .715723 and .715699 with sensitivities .004338 and .004267. Both are exactly c with zero sensitivity transversely. In a scale-separated slowly varying background, a 0.1% scalar depression would decrease the R969 axial speed by about 8.6 ppm at first order. The imposed transverse geometry cannot furnish a shared isotropic gravitational cone.

## Uniform scaling even when the period grows

For each cut length N≥2 let δᵢg=c²/bᵢg−1 and ε_g be its spatial mean. [R962](../../round962/rotor/report.md) gives an interval discrepancy constant C independent of the starting index and length for each label. The argument uses the complementary stack pairs and a fixed finite graph inverse. The row permutation property gives mean_g ε_g=0. Thus the zero-penalty limit A and infinite-penalty limit B satisfy

    A = c² mean_g 1/(1+ε_g),
    A−c² = c² mean_g ε_g²/(1+ε_g) = O(N⁻²),      B=.9495,

since |ε_g|≤C/N and 1+ε_g≥c²/max b. The cancellation matters. There is no first-order O(1/N) correction from the unmatched cut ends in A. For the four production cells the speed shift of √A alone is below .005 ppm.

At t=0 the optimizing derivative is Dx₀=(δ−ε)/(1+ε). Its sum on a prefix is bounded by 2C max b/c². Subtracting the spatial mean gives a uniformly bounded x₀. Evaluating at x₀ and using concavity yields

    0 ≤ tK′(t) ≤ K(t)−A ≤ t ⟨x₀ Mx₀⟩ ≤ const · t.

There is a uniform lower bound too. The source g=−D* b is pointwise orthogonal to the constant label vector. On all N−1 interior transitions the mean squared jump of b is at least F=.9384668 by enumeration of the 250 positive primitive steps. The seam only adds a nonnegative contribution. On the space with each label's spatial mean fixed to zero, eliminate the label-common part of x by minimizing its cost. The resulting Schur complement on label differences is positive and bounded above by L I, L=4 max b+t‖M‖. The solution's difference part therefore has squared norm at least ‖g‖²/L². This is the neutral part of the R881 argument and needs no spectral gap between massive branches and spatial excitations. Hence

    α ≥ t μ_first (1−1/N) F / (L² B).

Together these give **α=Θ((hρ)²)** uniformly in N as hρ→0, and v−c=O(N⁻²+(hρ)²). For a fixed positive physical period with N proportional to 1/h and ρ fixed positive, v−c is also Θ(h²). No uniform coefficient of the h² term is asserted.

The two production spacings are far from a constant quadratic prefactor. Holding the 61109-bond R969 word fixed, α/(hρ)² goes from 5.38 at .04 to 11.82 at .02, 21.74 at .01, 30.80 at .005 and 38.59 at .0003125. Its fixed-cut limit from x₀ is 39.75. Scaling and graph checks (`lower.log`).

## Limits and numerical checks

At fixed N,h,ρ>0 the acoustic calculation takes the wave number to zero first. The physical period Nh is about 2444 in all four production geometries. A pulse of time width 120 is far shorter than this period. Treating these coefficients as measured travel speeds of such pulses, or as the fastest all-band speeds, would exchange limits. The R881 massive-sector variational bound additionally needs positivity after subtracting a mass eigenvalue. A common-label sinusoidal trial has stiffness at most .9495·4 sin²(π/N), far below t μ_first in these cells. That positivity fails. The distinct all-frequency refinement result of R962 uses bounded primitives plus a high-frequency block argument on the actual walk. The vanishing acoustic sensitivity here is consistent with the limiting speed there. It supplies no conclusion about massive particle deflection or redshift from internal mass scaling.

[solver.cpp](solver.cpp) uses the R1006 preconditioned conjugate-gradient equations. It inverts the constant-stiffness preconditioner by a cyclic tridiagonal solve and direct integration for the common mode. With P=.65 D*D+.35t Q and Q the label-difference projection, the exact operator dominates .3115 P. For dual residual norm d=√⟨r,P⁻¹r⟩, the stiffness excess of a trial field is bounded by d²/.3115 in exact arithmetic. The error in the square root of its graph penalty is at most d/√.3115. Recomputed d is below 1.1×10⁻¹¹. Double precision, including fast arithmetic optimizations, limits these diagnostics. The independent relative spacing perturbation ±.001 on R969 gives .0086055072 versus .0086055099 by graph energy. Checks (`cross.log`).

Run `sh round1043/cone/replay.sh` at the project root. The numeric columns after each cell header are round, hρ, iteration count, speed, α, pointwise cap, Δ, graph penalty, RMS residual and preconditioned dual residual. The cell header gives round, length, A, B, √A excess ppm, graph gap, minimum b and zero-penalty corrector graph cost. No new cell arrays are cached on disk.
