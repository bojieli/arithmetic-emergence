# R942 · Fastest axial Bloch packets in the scaled chains

**The balanced production tour passes the all-band test.** With its 125-layer word fixed and physical period tending to zero, the fastest absolute group slope tends to .712768190, the shared long-wave speed. The fixed 502-layer palindrome retains a faster sector by .1512% relative to its limiting neutral speed. Growing the substitution instead of shrinking a fixed word narrows the possible speed excess to 1.34 parts per million for the Hamiltonian word and .34 ppm for the rotor. These conclusions about upper bounds use a floating-point check of explicit polynomial inequalities, with analytical bounds between frequency samples. A formal interval proof would require enclosing arithmetic error as well.

This tests the continuous-time axial linearization in [R934](../../round934/front/report.md), including all 125 internal fields, all layer bands, and the whole Bloch zone. It applies to the axial subspace in the separable geometry. The transverse ternary cube and arbitrary oblique waves in a multidimensional medium remain outside the calculation. [Protocol](protocol.md).

| Scaling | Limiting neutral slope | Limit or bracket for fastest absolute slope |
|---|---:|---:|
| 125 production tour, shrinking P | .712768190 | .712768190 |
| 502 two-seed Hamiltonian, shrinking P | .712770000 | .713847405 |
| 1002 two-seed rotor, shrinking P | .712768645 | .713308262 |
| Hamiltonian descendants, fixed P=2.5 | .712768190 | .712768190 to .712769141 |
| Rotor descendants, fixed P=2.5 | .712768190 | .712768190 to .712768429 |

For brackets the lower bound applies to liminf and the upper to limsup. The neutral slope is always attainable in the small-wave-number limit. The fastest slope sup is taken over the zone before refinement. Fixed-word unequal limits concern different orders of wavelength and mesh limits. A single fixed low-energy probe need not see the fastest sector.

## Flux and energy bound

Write Ω=hω and r=1/b on each edge, b from the actual table. First set the scaled internal Hessian h²M to zero. For one label set p_j=b_j(u_{j+1}−u_j)/Ω. At positive frequency the transfer equations read

    p_j = p_{j−1} − Ω u_j
    u_{j+1} = u_j + Ω r_j p_j.

They preserve J=Im(conj(u_j) p_j). On a word of n sites the kinetic and elastic sum is

    E = Σ (|u_j|² + r_j |p_j|²) = z* G z,
    z = (u_0, p_{−1}),   G = Rᵀ R,

where R maps z to the ordered observations u_j, √r_j p_j. The area of the real and imaginary parts of z is |J|. The sum of their squared lengths under G is at least twice their transformed area. Thus

    E ≥ 2 √D |J|,   D = det G,   D(0) = n Σ r_j.

This holds on any segment without requiring a Bloch endpoint. For a full scalar Bloch cell equipartition gives E=2Σ|u_j|² and differentiating the Bloch eigenvalue gives v=n J/Σ|u_j|². Hence |v|≤n/√D. At crossings use one-sided derivatives, or diagonalize the current on the degenerate space. If D(Ω)≥D(0) for all Ω in the spectrum, the harmonic speed 1/√mean(r) bounds **every band**. Acoustic slopes approach it at zero. A scalar periodic cell allows arbitrary cyclic cuts. A prescribed subword in a larger construction requires the actual cut.

## Covering all frequencies

[prepare.py](prepare.py) forms 125 columns per word, choosing a cyclic cut only for the 125 tour. Unshifted subwords have 251 or 501 edges, consisting of a translated forward traversal, identity relative to parent, and retracing. The two-seed words have 502 or 1002 edges. [bound.cpp](bound.cpp) checks D≥D(0) across Ω∈[0,3]. The limiting spectral bound 2 max √b is 2.90. The code adds squares in reverse order and transports the 2×2 Gram matrix by unimodular shears. The determinant increment from adding a diagonal square is the opposite diagonal times its weight. Once a suffix suffices, its bound carries to the whole segment since preceding transfers preserve area. This avoids overflow in gaps.

Here is the between-node argument. Each transfer event has the form I+Ω J₂ e eᵀ, where J₂ has upper-right entry 1 and lower-left −1, and e is either (1,0) or (0,√r). With R evaluated at Ω, the exact observation at Ω+δ is

    R_new = R + δ K R_new,   K_ij = R_i J₂ R_jᵀ for i>j, zero otherwise.

This follows by transporting each extra kick forward with the base dynamics, which preserve J₂. Cauchy–Binet gives ‖K‖_F²=D. Multiply R on the right by G^(−1/2) so the two base columns are orthonormal. The coefficient of δ^m in each new column has norm at most D^(m/2). Their exterior product therefore has coefficient norm at most (m+1)D^(m/2), with unit norm at zero. Its norm is √(D_new/D).

* In particular |d(1/√D)/dΩ|≤2 everywhere. The first test uses this Lipschitz bound.
* Project the exterior product on its base value. Its linear coefficient is D′/(2D), obtained by differentiating the recurrence. For a=|δ|√D<1, the remaining tail is bounded by a²(3−2a)/(1−a)². This second test resolves almost flat parts of the bound. Bisect if both tests fail.
* At zero, D is even by the transfer symmetry. Compute its quadratic and quartic coefficients d₂,d₄ directly. The order-m coefficient of D/D₀ has magnitude at most binomial(m+3,3) D₀^(m/2) by squaring the exterior product. For Ω√D₀≤.009, the remainder from degree six is below 100 D₀⁴ Ω⁶ in D. The chosen initial endpoint makes the quartic and remainder each at most one third of d₂Ω².

All 625 checks passed (`bound.txt`), using about seven million adaptive nodes. These inequalities apply in exact arithmetic. The recurrence uses doubles with conservative numerical margins in the two interval tests, without directed rounding. Direct scalar diagonalizations (`sample.txt`) give a cross-check on the first ten columns and three phases. At phase π/2 the maximum slopes among bands six and higher are .57819 and .70553 in the tour and 502 palindrome. Folded bands can travel appreciably even as the microscopic dispersion stays broad.

## Restoring the graph

Normalize mean ‖u‖²=1. Include the internal contribution (h/Ω)² u* M u in E. Its period mean together with mean elastic energy is one. The exact slope is the period mean of the total current. In the first transfer equation add (h²/Ω) M u_j. The added term has RMS at most h√‖M‖ by the energy identity. Hence at any bounded Ω this perturbation vanishes on each fixed-size block in period-averaged RMS. More explicitly, initialize the unperturbed evolution with the same incoming state on each block. For fixed block size its transfer products are uniformly bounded on [0,3], and summing squared state errors over all blocks costs O_block(h²) in the mean. Errors in average energy and current then vanish by Cauchy–Schwarz. The constants may be enormous, so this is asymptotic only. Label-specific cyclic cuts in the fixed-cell test are allowed because each label is quasiperiodic with the same phase.

For a fixed word, summing these bounds over labels gives limsup |v|≤max_g c_g where c_g=1/√mean_j r_{jg}. For a matching lower bound fix a small nonzero cell phase and let h→0. The finite scaled matrix converges in norm to the direct sum of scalar chains. The largest of the 125 small acoustic frequencies tends to the largest scalar acoustic frequency. Its value at zero phase tends to zero. The sup slope dominates the secant slope of this ordered eigenfrequency, even across crossings. Sending the phase to zero gives max_g c_g. This argument avoids assuming convergence of eigenvectors at degeneracies.

The neutral small-k slope instead tends to √mean_g c_g². This follows from the static series corrector, whose graph penalty vanishes as P². Full graph corrector (`scaled.txt`) at P=2.5, .625 and .078125 gives .71362536, .71282806 and .71276913 on the tour. The palindrome gives .71287818, .71277714 and .71277011. Finite-spacing slopes already exceed the common limiting value, so an upper bound by that value at every h would be false.

## Growing word at fixed physical period

Along subsequences Ω→0, use fixed depth-m subwords of length L^m, L=251 or 501. Their occupations are uniform apart from weight L^(−m) on the parent. At Ω→0 the block bound therefore tends uniformly to the common speed as m→∞. This order of limits does not require small accumulated phase across the full cell. Attainment follows from the neutral static corrector and vanishing physical primitive displacement as in R934.

Along subsequences Ω→Ω₀>0 the current of each label changes by (h²/Ω) Im(conj(u_{jg})(Mu_j)_g) per step. Summing absolute changes over all labels and P/h steps costs O(P h/Ω), which tends to zero. Consequently for each label a single current can be used throughout the period in the block bound. Parent offsets become uniform, and right translation by a fixed label permutes them. Each label therefore sees the same average of √D across complete L-blocks. The speed cap becomes

    1 / mean_parent √[(1−1/L) mean r + r_parent/L].

This gives (`prepare.txt`) the two brackets above. The residual gap is the concavity loss from averaging square roots. It is not evidence of a distinct fast mode.

As a sensitivity test, [long.py](long.py) composes transfer matrices and Grams for two substitution levels. Across 241 sampled Ω from zero to .0006 the largest cap after parent averaging exceeds c by only 1.52×10⁻¹¹ and 9.6×10⁻¹³ respectively. These samples (`long.txt`) do not close the all-frequency gap. Exact equality in this scaling remains unresolved.

## What the test establishes about a front

A narrow packet in a smooth Bloch branch carries energy at its group speed. For a fixed periodic lattice these slopes constrain the stationary phases of propagating packets. The result excludes a persistent faster axial sector in the balanced tour subject to the numerical polynomial checks. It does not give a uniform exponential bound on arbitrary disturbances in a joint large-distance, growing-cell limit. At every fixed spacing the continuous-time lattice still has arbitrarily early tails by the shortest-path expansion of R934. The earlier .772733 exponential estimate and the new narrower packet brackets answer different questions. No causal law for nonlinear field histories or physical mechanism selecting the stiffness word follows.

Run `sh replay.sh` locally with the R408 Python environment and clang++. No GPU or remote records are required.
