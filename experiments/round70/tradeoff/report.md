# Exact localization and a stable oscillating medium

**The same sign that permits exact localized replication forces long waves to grow.** This holds for a positive, finite-norm product profile replicating every real input on an infinite lattice with a fixed finite choice of couplings. The replication condition itself forces the logarithm. The stability statement concerns the continuous-time uniform oscillation and a spatial spectrum approaching zero. Sampling, finite lattices and restricted inputs need separate care.

## What replication requires

Write the real equation as δ²_t u = A u + F(u). The time operator may be the centered update or a second derivative. Append a commuting axis with

    B g(i) = Σ_j w_ij [g(j) − g(i)].

Assume a connected infinite undirected graph, bounded degree D and a finite list of positive weights. Assume F continuous with F(0) = 0. Require a single g > 0 with Σ g² finite, such that U(i) = g(i)u evolves by the same F and spatial operator A+B for every input and both initial slices. Then pointwise, for any s ≠ 0,

    F(g_i s)/(g_i s) − F(s)/s = −B g(i)/g_i.                (1)

Conversely this condition suffices. The right side is bounded above by the maximum weighted degree. All statements concern this exact, unrestricted embedding, which is stronger than transmitting a selected packet or a finite selection of symbols.

## A single profile forces the logarithm

Define f(x) = F(exp x)/exp x and h_i = log g_i. Each translation by h_i adds a constant to f independently of x. The generated additive subgroup H of the real line has the same property. Its increment map h ↦ f(h) − f(0) is additive and continuous on H. If H is dense it extends continuously by f to the real line, so equals c h. If H is discrete the map also equals c h on H since H is cyclic. These are the only possibilities because a subgroup with arbitrarily small positive elements approximates every real number. Equation (1) now reads

    B g(i)/g_i + c log g_i = 0.                              (2)

Only finitely many vertices can have g_i above any positive threshold. Therefore log g_i is unbounded below. A negative c contradicts the upper bound on the right side of (1). For c = 0, g is harmonic and attains its positive maximum. Propagating equality to all neighbors makes it constant, incompatible with finite norm. Hence c > 0.

**Why an infinite lattice excludes discrete H.** Suppose h_i = −d n_i with d > 0 and n_i integer, bounded below and unbounded above. Equation (2) gives

    Σ_j w_ij exp[d(n_i − n_j)] = Σ_j w_ij + c d n_i.           (3)

For neighbors with larger exponent label m = max(n_i,n_j), apply (3) at the larger label. Positivity gives |n_i − n_j| ≤ C log(2+max(m,0)) for a fixed C, by bounding that one term by the entire sum and using the smallest edge weight. Thus for n_i ≤ N every neighbor has n_j ≤ 2N for sufficiently large N. Otherwise the edge difference would exceed half the larger label. All the neighbor differences there are O(log N).

The degree and weight list are bounded, so at most O((log N)^D) distinct lists of weights and integer differences occur below N. Each list determines a single n_i by (3). Yet a path from any fixed vertex to one above N must visit at least order N/log N distinct labels at or below N, since each new record increases by O(log N), including the first step past N. This contradicts the list count. The argument needs neither monotonicity nor translation invariance of g.

Thus H is dense and f(x) = b₊ + c x on the whole line. Negative inputs obey the same increment equation with the same slope and possibly a different intercept b₋. For the odd force used here the two intercepts coincide. Equivalently,

    F(s) = s [b + α log s²],     α = c/2 > 0.

The linear term shifts the amplitude scale. A force with a finite limiting F(s)/s at zero, including a fixed numerical log floor, cannot satisfy the exact embedding. This is a necessity result. Existence of a profile for a particular focusing graph is a separate question studied in [round69/extension](../../round69/extension/report.md).

## What this implies for stability

For b = −1, the homogeneous oscillator has potential V(s) = s²(1 + α − α log s²)/2. Write T(E) for the period and J for the integral of squared speed over one period. For a regular zero-crossing orbit with positive turning-point derivative V′(A), the [Floquet derivation](../../round69/collective/report.md) gives

    tr M_T = 2 + λ J dT/dE + O(λ²)
    dT/dA = (4α/A) ∫₀¹ (1−x²) [2(V(A)−V(Ax))/A²]^(−3/2) dx.

The same derivation applies for any common intercept b, with the corresponding potential. The sign of dT/dE is the sign of α. With the required focusing sign every λ in (0,2α) is unstable by the mixed-boundary argument in round69. This includes arbitrarily long waves on the infinite W axis. With the defocusing sign the small positive λ branch is stable. For α = −0.1 use crossing oscillations A > exp(−4.5), since lower energies may be confined to one well. The defocusing sign fails (2) already in the tail. On a finite connected graph the maximum and minimum of a positive profile in (2) would respectively have to be ≤ 1 and ≥ 1 for c < 0.

Independent quarter-period integration at A = 0.1, 1, 10 gives full-trace slopes approximately 0.909, 1.925, 6.489 for the focusing sign and −7.195, −2.033, −0.944 for defocusing. At λ = 0.001 the half-period traces at A = 1 are −2.000479 and −1.999489, respectively. A stable small-λ branch alone establishes neither stability at all wavelengths nor a gravity law. For actual discrete sampling, (1) remains exact. The continuum Floquet conclusion is separate. Round69 gives a sampled instability band for a specific between-tick symmetry class and cutoff-sensitive results for sampled zeros.

For a numerical profile on a 300-site ring with stride 1 and 5 weights .25 and 1, the peak is 1.65580 and the antipodal tail is 4.89 × 10⁻¹⁷. The largest absolute residual of (1) at s = 1 is 5.42 × 10⁻¹⁴ for α = .1. Reversing the sign on this profile gives 15.02. With the original sign and numerical floor 10⁻¹⁰⁰ on s², the residual at s = 10⁻⁶⁰ is 7.51 in force per amplitude. The absolute force error there is tiny. Near-perfect practical replication on finite data is compatible with failure of the exact all-input identity.

## A finite graph can evade the theorem

This scope test changes both the force and the appended graph. Set d = log(2)/3, ω = 2π/d, ε = .01, α = .1. Take two sites with g = (exp d, exp(−2d)) joined by one edge of weight 4αd. Use F = −V′ with

    V(s) = s² [1+α−2α log|s| + ε sin(ω log|s|)]/2.

Define F(0) = 0 by continuity. The extra terms in F(s)/s are periodic in log|s| with period d. They cancel exactly in (1). The remaining increments 2αd and −4αd cancel the two spatial terms, since the site ratio is two. A check at 601 log amplitudes has maximum residual 8.89 × 10⁻¹⁵ or smaller.

The sign can be verified without a scan at A = 1. As observed in the independent audit, set R = 2[V(A) − V(Ax)]/[A²(1−x²)]. Then ∂R/∂log A at A = 1 equals −2α + εω[1−x² cos(ω log x)]/(1−x²), at least −2α + εω > 0. Also V′(u)/u ≥ 1 − ε(1+ω/2) > 0 on 0 < u ≤ 1. The period is the integral of 4/√R in θ with x = sin θ, hence dT/dE < 0 there. This proves the long-wave stability sign directly.

Scanning 32 evenly spaced log amplitudes over a period and selecting the smallest dT/dlog A gives A = 1.224054 with dT/dlog A ≈ −2.97570. Independent variational integration gives trace slope −8.9572 and half-period trace −1.997760 at λ = 0.001. This finite example has a stable long-wave branch on a retained continuous axis. It shows why one cannot extend the uniqueness claim to a single finite commensurate profile. It does not realize a decaying profile on an infinite added axis or establish stability to every perturbation.

## Replay

Run `shasum -a 256 -c preregister.sha256` and `python3 run.py` here. The standard-library code includes the reflected Newton solver from round69/extension and the time transformation from round69/collective. Results include period derivatives by symmetric finite differences in log amplitude, full trace slopes by symmetric differences at λ = ±.001, and for the modified force a 512 to 4096 step convergence check reducing the zero-mode half-trace error from 5.85 × 10⁻⁶ to 1.43 × 10⁻⁹. The amplitude search is exploratory. The graph proof is independent of that search.
