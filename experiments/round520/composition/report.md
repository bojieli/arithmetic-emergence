# R520 — Does arithmetic select the squared amplitude?

**No.** The actual Heisenberg transformations, locality, exact word composition, and even a scalar increment that adds along every path leave infinitely many choices. Five distinct laws reproduce the two-input product phase in all tested cases. A different observation, the numerical dependence of the mean source on input amplitude, *can* determine the square within a specified class. This conclusion uses no timing or conformal argument.

## What composes?

In article §§2–5 the reversible hops act by right multiplication on (x,y,z,w) in Heis(ℤ₅)×ℤ₅. A rectangle of sides a,b translates z by ab. Left translations commute with the hops. On any field vector X, a permutation P of its labels obeys f(PX)=P f(X) for every pointwise scalar feature. This remains true for every word and inverse, with any modulus. It applies also to a mere change of local counter names if the connecting permutations are transformed accordingly. A hop need not be a graph automorphism. Only the left translations and the other true graph symmetries are used as symmetries of the fixed energy.

If a signed edge increment obeys D(a,b)+D(b,c)=D(a,c) for arbitrary amplitudes and intermediates, take c=0. Then D(a,b)=f(a)−f(b) with f(a)=D(a,0). Conversely every f works. This extra premise enforces a single feature without fixing its form. Requiring the *nonnegative energy* itself to add under arbitrary concatenation would give zero on every reversed pair, excluding orig too. Requiring a positive homogeneous amplitude multiplier to compose under multiplication gives all continuous powers g(x)=x^s for x>0 by taking logarithms. Every positive even integer power has an analytic sign-even extension. Multiplication of labels in the project does not even require such an amplitude multiplier.

One additional axiom that would fix the square is additivity of a continuous scalar feature under orthogonal combination, f(√(a²+b²))=f(a)+f(b) after shifting f(0) to zero. The continuous additive function f(√s) on s≥0 is linear. This requires an independent assumption about combining orthogonal amplitudes and applying that result to the nonlinear feature. Ordinary addition of energy in independent quadratic oscillators does not imply it.

## Explicit counterexamples

Use the smooth internal graph, canonical kinetic energy and common spatial gradients. In the full 625 cell take M=(6I−adjacency)/8 and V=Σedges W divided by the cell size, counting edges once. Write u(a)=(a²−1)/2, v=u(b), and D=u(a)−v. This normalization makes f₂(X)=u(X)=Q+Q²/2 at X=1+Q exactly the R372 choice. For single features take W=[f(a)−f(b)]²/16. With a unit uniform background all these laws have the same Hessian M in the cell-average convention.

| Law | Feature or edge energy | Single additive increment | Gap multiplier at positive background ρ |
|---|---|---|---|
| orig | f₂=u | yes | ρ |
| f₄ | (a⁴−1)/4 | yes | ρ³ |
| f* | u+u³/8 | yes | ρ(1+3u(ρ)²/8) |
| sextic | D²(a²+b²)/32 | no | ρ² |
| eighth | (D²+D⁴)/16 | no | ρ |

The sextic and eighth laws cannot be squares of a single additive real increment. Their positive square-root distances for a=2,b=1,c=0 violate the triangle inequality by .025791 and .302239, respectively. These are internal graph examples. Signed seven-term stencil coefficients on the full spatial lattice do not guarantee positivity of arbitrary pairwise nonlinear changes. The single-feature form fᵀM f/2 does inherit positivity for any positive semidefinite primitive operator, including the R365 seven-node form. The G term is unchanged.

Each listed interaction preserves all graph permutations, the central counter shift and independent sign reversals in the internal potential. The sign symmetry concerns the cell potential and global-in-space sign choices per component, not spatially varying gauge flips through the gradient term. The positive-edge examples vanish exactly at common absolute amplitude on this connected graph. Their transverse Hessians at a signed background with ρ>0 are positive multiples of M conjugated by the sign matrix. The common-amplitude ray remains flat. The cell calculation verifies 15,625 rectangle outputs, 625 left translations, Hessian nullity one, minimum transverse eigenvalue .12919400136 at ρ=1 and trace of M²=410.15625. The alternatives have no hidden continuous linear internal rotation. Indeed preservation of the zero set carries the finite set of signed unit vacuum directions to itself, so a continuous orthogonal subgroup fixes them pointwise. These directions span the cell. R514 verifies the nontrivial sum-five vertex for the sextic. For one-feature models with f′(1)=1 the quadratic force in a displacement is the orig quadratic force times f″(1), equal to 1,3,1 here, and the eighth control leaves this order unchanged.

A positive uniform equilibrium is not an isolated stable vacuum under any pure difference rule. A spatially constant equal-component velocity can drift arbitrarily far with no restoring force. If strict finite-cell stability is demanded, adding Σ(Xᵢ²−1)⁴ with a common positive coefficient isolates the sign vacua and supplies a strict energy minimum while leaving M and the leading quadratic force unchanged. This changes the law and breaks the flat ray. It illustrates why even strict equilibrium stability plus the arithmetic does not select the feature. The drift objection applies to orig equally. This is a vacuum argument, not a test of localized-object stability.

## Test 1 — actual two-input arithmetic

Replayed the phase idea of article §5 in the 125-field w-independent block. The north increment is qx, with q=1,2. Prepare at rest

    X = 1 + .06 cos(2πax/5+φ) + .2 cos[2π(z+by)/5].

Scan 40 phases. Evolve to t=3.2 by leapfrog, measuring the global mean. Transformation (x,z)→(x+k,z+by), qk=b mod 5, is a left translation. It shifts the b=0 phase scan by −2πak/5 in the chosen convention. Compare the first complex scan harmonic to the b=0 reference for all 16 nonzero pairs per twist. Use tolerance π/5 and minimum harmonic magnitude 1e−12.

| Law | Correct products per step size | Minimum harmonic across both step sizes | Maximum phase error in radians |
|---|---:|---:|---:|
| orig | 32/32 | 5.78e−7 | 3.88e−11 |
| f₄ | 32/32 | 1.49e−5 | 2.23e−12 |
| f* | 32/32 | 2.31e−5 | 1.11e−12 |
| sextic | 32/32 | 7.16e−5 | 7.38e−13 |
| eighth | 32/32 | 6.29e−5 | 5.91e−13 |
| orig with north weight 1+.7cos(2πx/5) | 0/32 | 2.45e−6 | 2.84 |

The control breaks left translation while keeping the twist. The tests at dt=.04 and .02 are related by the same symmetry. The absolute signal can be sensitive to dt, particularly the smallest orig harmonic. The experiment tests the phase relation and whether a signal exists. The arithmetic cannot predict the magnitude without further physical information.

## Test 2 — strongest frequency versus exact response

Replayed the seven-step R390/source arithmetic panel with n=5…31, reduced order ≥4, phases .127 and .731, six amplitudes from 1 down to 1/32. For each of 856 inputs per amplitude, the prepared waveform is X=1+A cos(2πrz/n+φ). The counter-averaged negative acceleration is mean_z[f′(X) M f(X)]. Measure the strongest nonconstant spatial Fourier bin, including reflection equivalence. Also divide the spatial mean by R390's exact orig prediction.

| Law | Correct frequency per amplitude | Source ratio at A=1 | Source ratio at A=1/32 |
|---|---:|---:|---:|
| orig | 856/856 | 1 within 8e−15 | 1 within 1e−14 |
| f₄ | 856/856 | 5.318–10.628 | 3.002–3.006 |
| f* | 856/856 | 1.531–2.517 | 1.000434–1.000926 |

The formula at weak amplitude has relative coefficient f′(1)f″(1). Thus even the leading numerical coefficient leaves f* viable. It also has the same first derivative of the gap multiplier at 1 as orig. The eighth edge law keeps the *entire* gap curve by adding only a fourth-order edge deviation at every uniform vacuum. Inside a strictly single-feature class the entire gap curve would be sufficient, since |f′(ρ)|=ρ for all positive ρ and continuity fix one sign throughout. Integrating gives the square up to a constant and overall sign.

### A uniqueness argument using the exact cosine law

Assume a single even real polynomial f of highest degree n≥2 with leading coefficient c. The p=5 unit-twist cosine suffices. Average over all columns and labels. The y hop samples independent uniform counter pairs under this average, and other contributions vanish. All seven displacements are units modulo 5 and their weights sum to one. Thus the source is

    S(A)=cov_z[f′(1+A t), f(1+A t)]/4,   t=cos(2πz/5).

The coefficient of A^(2n−2) in the even part is exactly

    c² [ n² var(t^(n−1)) + n(n−1) cov(t^(n−2),t^n) ] / 4.

The lower terms of f cannot reach it since evenness excludes degree n−1. The variance is strictly positive. The covariance is nonnegative because both powers are nondecreasing functions of |t|. Consequently S_even(A)=A²/8 on any open interval forces n=2, then fixes the normalization up to sign and translation. exact.py verifies the top coefficients rationally through n=20 and gives the f* first correction 45A⁴/512. With a known upper degree n_max, measurements at n_max−1 distinct nonzero values of A² suffice in exact arithmetic because the even residual polynomial also vanishes at zero.

This uses the exact response law, which R390 calculated from orig. Treating that calculated formula as a premise of arithmetic would be circular. A finite panel without a degree bound cannot fix arbitrary polynomials. For any finite list of tested amplitudes at individual vertices, form P(s)=∏(s−sᵢ)² over the sampled squared field values including 1. Adding εP(X²) to u leaves f and f′ unchanged at these points. For sufficiently small positive ε the feature is still increasing on X>0 since P′ is bounded below on s≥0. Higher root multiplicities preserve higher measured derivatives. This counterexample applies to a finite number of sampled force evaluations, including discrete simulation trajectories if all their input values are included. It does not cover unrestricted continuous-time measurements.

## Two source measurements that go further

**Single feature without a polynomial prior.** Put all vertices at X=0 except one set to a≥0. Let S(a) be total negative acceleration divided by the degree of that vertex. An even differentiable feature has f′(0)=0. Then

    S(a)=f′(a)[f(a)−f(0)]/8,
    f(a)−f(0)=4√(∫₀ᵃ S(t) dt)

for a monotonically increasing feature. This intervention requires access to the degenerate zero configuration. Eight-point Gauss quadrature is exact for the tested polynomials. Reconstruction from the scalar response at each requested amplitude and prediction of a new mixed-sign 625-component mean force gives absolute errors ≤1.1e−17 for the three features. Treating the sextic and eighth edge laws as single features instead gives .00212 and .02453 errors against .04301 and .06740. This experiment varies the single-site probe continuously as needed. It does not extrapolate from a few calibration points.

**Unknown interaction degree and support.** For any differentiable potential with independent sign symmetry and known kinetic term, write T(X)=Σᵢ∂ᵢV(X) in the unaveraged convention. For the sign flip Lⱼ of component j, the force transforms by Lⱼ. Consequently ∂ⱼV(X)=[T(X)−T(LⱼX)]/2. One aggregate detector and 626 resets reconstruct all 625 components for a chosen X. The maximum error was 1.14e−13. Under a negative control adding (a−b)⁴/16 per edge, the entire T(X) remains identical to orig by shift invariance of the added term, but sign symmetry is broken. The reconstructed gradient then misses by up to 140 in the same random trial. These are strong interventions. A total source measurement alone is insufficient unless the signs are independently justified.

## Takeaway and replay

The composition argument constrains labels. A single-feature architecture is a further restriction and still permits arbitrary monotone even reparameterizations of the internal amplitude. R514's conditional theorem adds conformal covariance. R520 offers an independent route through amplitude-dependent measurements, with explicit assumptions and failure controls.

Run sh replay.sh with NumPy and Python 3. The local phase.py run can use four CPU threads. graph.py, exact.py, recover.py and source.py ran locally, phase.py on cloudml3. Raw results and the 15,408 source rows are archived. verify.py checks the product and frequency criteria.
