# R886 · When refinement at a fixed physical period recovers a common speed

**All axial branch speeds converge to the neutral speed exactly when each offset approaches uniform frequency on every fixed physical subinterval.** This result uses the actual H₅ stiffness list, fixed vacuum amplitude and a uniform gap above the internal spectrum. An unbiased primitive walk meets the condition. So does a walk with a fixed directional preference. Perfectly balanced totals can fail if visits remain clustered in space.

At period 2.5, with 8,000 layers, the median worst discrepancy for unbiased paths lies between .3750% and .3800%. All 64 samples have every branch within 1%. A repeated 125-step balanced tour at the same refinement has a worst discrepancy of .67 ppm. A different sequence with exactly the same total visit counts retains at least .1577% lag in the limit.

[Protocol](protocol.md). [R718](../../round718/mixing/report.md) and [R815](../../round815/disorder/report.md) establish the balanced and random results with fine-layer homogenization taken first. Here the physical period stays fixed while length and coupling vary together. [R881](../../round881/cone/report.md) proves a strict obstruction at every finite spacing. This experiment tests when that obstruction vanishes in the limit.

## Fixed-period criterion

Use L positive axial bonds with h=P/L, P=2.5, ρ=1 and t=h². Each bond has stiffness bⱼg=b(pⱼ g) with pⱼ an H₅ offset. Neighboring offsets differ by primitive left multiplication. Fields stay on the same label across a spatial bond. Internal mass M is the four-hop right Laplacian divided by eight. Define the speed as √λ where ω²=μ+λ k²+o(k²), at each finite L first. Assume

    γ_L = 4 min(b) sin²(π/L) / t > μ_max

with margin bounded away from zero. Here γ_L≥1.27883 for L≥125 and μ_max=.90451. This ensures positive constrained corrector Hessians. No statement about fronts, large k, nonlinear clocks or transverse propagation follows.

Let a_g be the harmonic stiffness on the line for label g, A its mean across labels and K the finite-spacing neutral curvature. Let z be the spatially centered periodic primitive with D zⱼg = a_g/bⱼg − 1. Define the graph penalty of this unpenalized corrector as E=t mean_{j,g} zⱼg (M zⱼ)_g. From the neutral trial and the top-block trial in R881,

    A ≤ K ≤ A + E,
    tr(C_top)/dim ≤ A − (2μ_max−1) E.

Consequently universal convergence forces E→0. Every curvature is bounded above since the zero correction is admissible. The internal graph gap implies that h z approaches a label-independent function in mean square. In fact this function must vanish. At every j, Σ_g (D zⱼg)/a_g = Σ_g 1/bⱼg − Σ_g 1/a_g = 0 by the constant bond histogram. Centering then gives Σ_g zⱼg/a_g=0. The weights are positive and uniformly bounded. This makes h z tend to zero in mean square. Its linear interpolant has uniformly bounded physical slope, so the convergence is uniform.

Conversely if h z→0 uniformly, the true mass blocks converge to the compressions of diag(a_g). For v in the μ block use uⱼg=v_g zⱼg. Its graph perturbation is O(‖h z‖²), and its residual is t(M−μI)u. The inverse constrained Hessian has norm ≤1/[t(γ_L−μ)]. Thus re-equilibration also changes the cost by O(‖h z‖²) uniformly in unit v.

If all speeds converge together, R881's exact two-block injectivity bound now forces a_g−A→0 for every g. The fixed mean compliance then forces A→c*²=.5080384924, where c*=.71276819. For every subinterval spanning a fixed positive fraction of the period the mean slope correction tends to zero by the endpoint difference of h z. Its mean compliance vector therefore approaches the constant 1/c*². By [R816](../../round816/selection/report.md)'s integer invertibility certificate for R_pg=1/b(pg), offset frequencies on that interval approach 1/125 each.

In the other direction, uniform frequencies on every fixed subinterval imply a_g→c*² globally and h z endpoint differences tending to zero on every fixed interval. The same bounded-slope argument and centering yield uniform h z→0. The compression estimate completes sufficiency. This proof needs neither a stochastic rule nor independence of successive layers. The conclusion is specific to this graph, compliance table and hierarchy of scales.

## A balanced path that fails

Take the R718 Hamiltonian tour of length 125. For length 125m, when visiting each distinct left X orbit for the first time, insert m−1 circuits of X⁵. Resume the original tour at that point. There are 25 such orbits. Every offset then appears exactly m times, all seams are primitive, and A=c*² identically. The circuits occupy macroscopic blocks. Within each limiting block the average correction slope is the mean of c*²/b(pg)−1 over just five offsets.

[cluster.py](cluster.py) integrates the squared graph norm of the centered primitive of these 25 slopes on equal intervals. The result includes the within-interval linear variation. This gives E→.00114971162. To bound the limiting discrepancy, write H=DᵀbD and J for the sitewise internal M on spatially centered correctors. Completing squares gives

    K−A = t ⟨J¹ᐟ² z, (I+t J¹ᐟ² H⁻¹ J¹ᐟ²)⁻¹ J¹ᐟ² z⟩ ≥ E/(1+μ_max/γ_L).

Together with the top-block inequality this bounds the limiting slowest lag below by .15773% and the neutral speed excess above c* from below by .06625%. These are asymptotic lower bounds. Direct neutral solves (`check.txt`) give excess .09482%, .09805% and .09977% at 250, 2,000 and 8,000 layers. At 8,000 the measured α alone implies a lag of at least .16132% via R881. Integrated limits (`cluster.txt`).

## Random paths and the actual finite cells

Use independent draws at each length and sample, drawing the start from the stationary law and conditioning the rest on return at step L given that start. This closing operation ensures a primitive seam. The implementation uses backward transition probabilities, replacing powers by a converged value only within 2×10⁻¹⁴ relative tolerance. All three chains are irreducible and aperiodic finite chains.

- **Unbiased** uses equal probabilities on X, X⁻¹, Y, Y⁻¹.
- **Drift** uses .55, .05, .20, .20. Its transition matrix remains doubly stochastic because each generator acts by a permutation.
- **Slab** gives undirected edges wholly inside the x=0 internal coordinate slab weight 10 and other edges weight 1. Each step chooses a neighbor in proportion to weight. Stationary occupation is proportional to weighted degree. This adds an explicit location preference.

For a bounded centered compliance observable f solve (I−Q)w=f on mean-zero functions of the transition matrix Q. Summing f along a path gives bounded endpoints plus a martingale with bounded increments. The expected squared maximum partial sum is O(L), and fixed-fraction deviations have exponential tails. Conditioning on closure multiplies these bounds by at most a constant since the return probability tends to the positive stationary weight of the starting state. This proves local frequency convergence almost surely over refinement and ‖h z‖²=O_p(1/L). Individual label deviations around the stationary-compliance limit are O_p(1/√L). For uniform stationarity the first-order term in A cancels since the label-mean compliance is fixed, leaving O_p(1/L) neutral speed bias. A repeated fixed tour gives bounded z and exactly balanced a_g, hence O(1/L²) for both errors. Slab converges to the compressions computed from its nonuniform stationary law, with worst gap 1.12426% and neutral bias .02349%.

### Enclosing all 125 speeds

[flow.py](flow.py) uses the trial v_g zⱼg in every mass block, then bounds its missing relaxation energy. For a projected orthonormal basis V form

    B = Vᵀ [diag(a) + t (mean_j zⱼ zⱼᵀ) ⊙ (M−μI)] V.

Here ⊙ is entrywise multiplication. Write w_g for the centered primitive of z_g and n_g=mean_j wⱼg². The corrector Hessian exceeds min(b)(1−μ/γ_L) DᵀD on the constrained space. Taking the inverse on the residual, commuting the internal factor through the spatial primitive, gives

    B − t² max(μ,μ_max−μ)² Vᵀ diag(n) V / [min(b)(1−μ/γ_L)] ⪯ C_μ ⪯ B.

Eigenvalue order and division by the neutral interval give lower and upper bounds on the largest absolute fractional speed departure from the same sample's neutral speed. The repeated tour uses the smaller true repeating cell at the same h, which tightens the estimates. [check.py](check.py) separately solves all 125 curvatures at lengths 125 and 250 for each of five layouts using the full length, and the neutral problem at every length for one path per random rule and the clustered control. No enclosure failed. The two tour computations at 250 use different cell sizes and agree within bounds. These are analytic enclosures evaluated with floating-point arithmetic.

| L | Unbiased median worst gap | Drift median worst gap | Slab median worst gap | Unbiased within 1% out of 64 |
|---:|---:|---:|---:|---:|
|125|2.842–3.376%|2.535–2.929%|3.461–4.355%|0|
|250|2.061–2.378%|1.779–1.947%|2.764–3.379%|0|
|500|1.471–1.557%|1.317–1.398%|2.241–2.467%|0|
|1,000|1.035–1.083%|.895–.931%|1.846–2.006%|15–25|
|2,000|.724–.748%|.649–.666%|1.574–1.609%|62–63|
|4,000|.525–.534%|.479–.487%|1.471–1.492%|64|
|8,000|.375–.380%|.333–.339%|1.328–1.337%|64|

The intervals reflect enclosure width. Sampling adds uncertainty. RMS of the worst discrepancy across unbiased draws is .755–.779% at 2,000 and .383–.389% at 8,000. The median bound on the individual-speed change from the uncoupled calculation is .0650% and .0159% at those lengths. This helps explain why the separated-limit calculation of R815 predicted similar counts. At fixed h, increasing length indefinitely would destroy the gap condition.

| Layout | Log slope for worst gap | Log slope for neutral bias |
|---|---:|---:|
| Unbiased | −.502 [−.535,−.467] | −.994 [−1.174,−.798] |
| Drift | −.495 [−.523,−.467] | −1.007 [−1.189,−.823] |
| Repeated tour | −2.001 [−2.010,−1.991] | −1.991 [−2.000,−1.982] |

Score details (`score.txt`). Fit the log of the median at lengths 500 through 8,000 against log length. Use 2,000 bootstrap resamples independently at each length. Display the median slope from geometric midpoints and outer 2.5% and 97.5% quantiles after assigning each endpoint in the direction most favorable to the corresponding extreme slope. The tour is deterministic and its range comes solely from the enclosure. The slab has a nonzero limit, so its transient log slope has no interpretation as convergence to zero. All sample bounds (`cases.csv`), stationary predictions (`flow.txt`).

An unbiased primitive walk therefore supplies a conditional route to a common axial speed despite strict finite-spacing splitting. It assumes a static positive diagonal material, unit inertia, primitive moves, a probability law and enough internal rearrangement per physical length. The arithmetic alone has yet to produce that ensemble or a refinement rule. No time evolution of offsets, common three-dimensional metric or nonlinear attraction was demonstrated.

Replay with `sh replay.sh` in this directory using the existing R408 environment.
