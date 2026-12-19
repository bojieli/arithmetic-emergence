# R725 · A shared isotropic stiffness from three-dimensional spatial disorder

**Independent primitive random walks on lines of bonds give the same isotropic effective coefficient for all 125 labels, with no global tour.** For the speed list in [R718](../../round718/mixing/report.md), the measured speed at side 32 is .88941 with a sampling standard error of .00013. The corresponding one-dimensional speed was .71277.

Two separate symmetries of the probability law explain the result. Spatial cubic symmetry gives isotropy, and right translation invariance of the offset process gives equality across labels. The arithmetic graph allows these symmetries but does not choose that law. A second example has the same stiffness distribution on every axis and label and remains statistically isotropic, yet two isotropic coefficients provably differ.

## Added medium

Use the 125 H₅ labels g of R718, unit inertia and unchanged onsite orig potential. At each positive geometric bond (x,i) the gradient cost for label g is

    ½ b(pᵢ(x)g) |[X_g(x+h eᵢ)−X_g(x)]/h|².

The medium is sampled once and held fixed. pᵢ is a group offset on the bond. Independently for every line of bonds in each of the three directions, sample a stationary two-sided Markov chain with uniform marginal. Moving forward one bond along that line multiplies the offset on the left by one of X, X⁻¹, Y, Y⁻¹, chosen independently and uniformly. X and Y are the noncommuting primitive generators of H₅. Each bond assigns exactly the same list of 125 stiffnesses by permutation. The list is 25 copies of each squared speed .45², .65², .9², 1.1² and 1.45², permuted once with seed 718. Any fixed positive list works in the symmetry argument.

The bond fields are correlated along lines. At a junction the three outgoing offsets are independent. No single site frame or flat group connection is postulated. A path switching axes need not see consecutive primitive offsets. The gradient couples the **same** matter label on adjacent sites, so there is no noncommuting holonomy constraint on the low modes. The law of the bonds is an extra microscopic input and does not follow from the unmodified potential or from equal-time vacuum degeneracy.

## Effective coefficient and symmetry

Use the stationary gradient cell formula on the unit grid. Tᵢ shifts the environment by one site, Dᵢ=Tᵢ−1, and aᵢ=b(pᵢg). The coefficient K_g is defined by

    ξᵀ K_g ξ = inf_f E Σᵢ aᵢ(ξᵢ+Dᵢ f)².

One may take bounded local functions f and close their gradients in mean square. The factors a are bounded above and below, so this is a positive quadratic form by orthogonal projection in the weighted norm. The scalar harmonic and arithmetic means bound the form for unit ξ by Cauchy–Schwarz and the trial f=0. Here the bounds are .50803849 and .9495. This is a static long-wavelength coefficient. With unit inertia it determines the principal squared speed. The order-one onsite interaction does not enter the cell problem because the displacement correction is of order h. The test does not resolve the highest microscopic group velocity, nonlinear evolution or propagation over arbitrary long times.

1. The medium is stationary. It is mixing under distant grid translations. For local events at increasingly separated sites, affected lines are either independent or their sampled segments become separated on a common line. Along a line the finite primitive walk is irreducible and aperiodic by the two- and five-step returns, and its correlations decay. In particular spatial averages of bounded local tests converge in mean square to deterministic expectations.
2. Right multiplication of every offset by a fixed g preserves the **joint** law. It commutes with the left increments and preserves the uniform start. Thus K_g is independent of g. This part is exact for any list of positive b, including a list with no internal symmetry.
3. The line laws are identical on all three axes. Reversing an axis preserves the distribution of the corresponding sequence of unoriented bonds since the walk is reversible. Interchanging axes and reflecting any one therefore preserve the law, which makes K_g diagonal with three equal entries. Only a discrete spatial symmetry is assumed. Continuous isotropy of this rank-two effective tensor follows. A single realization has no exact cubic symmetry in general.

The large-volume coefficient is therefore κI for every label. The resulting smooth linearized spectrum about amplitude one would be eig(M)+κ|k|², with M the same internal Hessian as R718. The random field does not adjust itself in response to a speed mismatch.

### Why periodic tests estimate the stationary cell formula

For a cube cut from an infinite realization, wrap the gradients periodically. There is one seam per axis, and offset increments across it are not constrained. A bounded local potential used on the periodized samples gives the stationary trial energy in the large-volume limit since the fraction crossing a seam vanishes. This yields the upper bound. For the lower bound, complete a square with any periodic divergence-free flux J,

    ξᵀ K_cube ξ ≥ 2ξ·mean J − mean Σᵢ Jᵢ²/aᵢ.

Constant fields plus lattice curls of bounded local functions can be evaluated periodically and have the same negligible seam issue. They are dense in stationary square-integrable divergence-free fluxes. To see this, the unitary shifts commute, and in their simultaneous spectral representation the gradient symbol is dᵢ=e^{ikᵢ}−1. At nonzero k the orthogonal complement to d is the range of |d|²I−dd*. This finite-difference operator has divergence zero exactly. Applying it to J/(|d|²+ε) recovers any such flux in the limit ε→0 away from k=0, and bounded local input functions are dense in L². The missing invariant component is constant by ergodicity. The flux a(ξ+Df) at the stationary gradient minimizer in the closure is divergence-free, so the dual bound is sharp. Taking fixed local approximations before increasing volume gives convergence in probability. This also explains why periodization can bias the finite result substantially even with a small solver residual.

## Numerical method and uncertainty

For each label solve the three periodic divergence equations by conjugate gradients on the zero-mean subspace. With corrected bond gradients Gⱼ=eⱼ+Dχⱼ, compute Kᵢⱼ as average of Gᵢ·a Gⱼ and compare with the i component of average flux a Gⱼ. Across 2360 label-cube solves the maximum per-site RMS divergence was 1.00×10⁻⁸. The maximum absolute disagreement of the two tensor estimates was 4.60×10⁻¹⁰. A diagonal energy error bound is the squared RMS residual divided by 4 min(b) sin²(π/n), below 1.4×10⁻¹⁴ at side n≤32 in exact arithmetic. This bound omits floating-point error.

Sample labels (j,0,0) for j=0…4 on the same cube. Compute mean trace divided by three over those labels and then take its square root per cube. Report the average and one standard error over independent seeds. The off-diagonal column is the RMS of xy, xz and yz stiffness entries. Directional spread is the mean range of the three principal speeds per individual tensor. Label spread is the mean range of the five trace speeds in a cube.

| Side | Independent cubes | Speed ± SE | Off-diagonal RMS | Directional spread | Label spread |
|---:|---:|---:|---:|---:|---:|
| 6 | 24 | .89087 ± .00130 | .00823 | .04154 | .03672 |
| 10 | 24 | .88892 ± .00061 | .00384 | .02272 | .02128 |
| 16 | 112 | .88944 ± .00014 | .00189 | .01119 | .00946 |
| 24 | 40 | .88969 ± .00015 | .00101 | .00630 | .00492 |
| 32 | 12 | .88941 ± .00013 | .00064 | .00428 | .00440 |

Two side-10 cubes were also solved across all 125 labels. Trace speeds spanned .87061–.90693 and .86537–.91785. Their pooled trace speeds were .88944 and .88955. Finite cubes have real sample-dependent differences. For instance the mean paired stiffness gap between labels 0 and 50 at side 24 is +.00227 ± .00083, and at side 32 it is −.00077 ± .00175. The symmetry proof fixes the limit regardless of these fluctuations. The same seeds are reused across sizes and across controls, so standard errors are per row. No independence across labels or sizes is assumed. The larger sample panel followed review of the first small pilot. SE excludes finite-volume and boundary bias. A defensible speed estimate from this range of volumes is about .8895.

## Breaking the two symmetries separately

### Constant lines along x

Freeze each x line to one independent uniform random offset, with ordinary walks on y and z. This is still stationary and ergodic under the whole group of spatial translations, though no longer mixing along x. The independent lines transverse to x give self-averaging. The law remains right invariant. Every bond has the same marginal distribution. For imposed x gradient the constant trial field has divergence-free flux, so Kxx=E b=.9495 exactly in the limit. Along y the flux fluctuates and the constant trial cannot minimize, giving strict decrease. At side 32, x gave .9496 ± .0062 and the transverse average .7900 ± .0012. This control relaxes the primitive-step condition on x. It illustrates a shared anisotropic tensor.

### Isotropic but label-dependent even with primitive steps

Now use b(p)=1+1{x(p)∈{0,1}}. Modify the left-primitive transition probabilities on every line as follows. Each X or X⁻¹ edge crossing the cut {0,1} to its complement has probability .002 in either direction. Other X edges retain .25. Divide the remaining probability equally between Y and Y⁻¹. These edges do not change x, so the transition matrix is symmetric and doubly stochastic, still irreducible and aperiodic. The chain is reversible and uniform. Every spatial axis and every label sees stiffness 2 with probability .4 and 1 otherwise. The medium remains cubic and ergodic, but right multiplication by (2,0,0) changes its transition law.

**A strict analytical separation.** Both isotropic coefficients have the same arithmetic upper bound m=1.4. Consider unit gradient on axis 1. Write a=a₁, z=a−m, V=E z²=.24, F=a−T₁⁻¹a and R=E F². Minimizing over gradients gives a loss m−κ. Since all aᵢ≥1, replacing the quadratic cost of the corrector by its unit-weight value bounds this loss above by the norm squared of the gradient projection of z e₁. In spectral form it is bounded by

    ∫ λ₁/(λ₁+λ₂+λ₃) dμ_z,      λᵢ=4 sin²(kᵢ/2).

Different parallel lines are independent, so μ_z is a product of the axial spectral measure and two uniform transverse frequencies. Integrating just k₂ after dropping λ₃ gives √[λ₁/(λ₁+4)]. One can tighten this by convexity,

    1/(λ₁+λ₂+λ₃) ≤ [1/(λ₁+2λ₂)+1/(λ₁+2λ₃)]/2.

The transverse integral after this bound is √[λ₁/(λ₁+8)]. Since ∫λ₁ dμ_z=R, Cauchy–Schwarz gives m−κ≤√(VR/8). For label 0, R=.0016, so **κ₀≥1.39307179**.

For label 50, meaning (2,0,0), use the local trial potential tF. Its cost is m−2tR+t²H where H=E Σᵢ aᵢ(DᵢF)². Let P be the transition matrix, and v the vector of stiffnesses b(pg) indexed by p. By reversibility, the previous and next line samples are independent given the current state and have identical conditional law. The transverse lines are independent and contribute 4mR. Hence

    H=mean_p v [2(P(v²)−(Pv)²)+4(Pv−v)²] + 4mR.

Here R=.1008 and H=.9418848. Optimizing t gives **κ₅₀≤1.4−R²/H=1.38921244**. The intervals are disjoint. These inequalities concern the infinite stationary law and use no fitted coefficients.

| Side | Gate κ₀−κ₅₀ ± SE | Ungated binary control ± SE |
|---:|---:|---:|
| 10 | +.03457 ± .01159 | +.00317 ± .00616 |
| 16 | +.01529 ± .00273 | +.00127 ± .00157 |
| 24 | +.01642 ± .00337 | +.00071 ± .00130 |
| 32 | +.02091 ± .00442 | −.00003 ± .00151 |

These are paired differences of trace stiffness on the same realization. The gate has long correlation length, so a precise asymptotic value is not inferred from the small cubes. In particular the original eight side-24 cubes alone gave +.00800 ± .00962. The analytic separation is stronger evidence than any one panel.

## Reproduction

Run `sh replay.sh` from this directory with the R408 clocks Python environment and clang++ on macOS. The scripts reuse [R718's label and speed definitions](../../round718/mixing/cell.py). Raw tensors (`data.txt`), summary (`summary.txt`), analytic controls (`bounds.txt`) and the [protocol](protocol.md) are included. All computations used local CPU. There is no simulated annealing or nonlinear convergence experiment in this round.

A complete replay reproduced data.txt and summary.txt byte for byte.
