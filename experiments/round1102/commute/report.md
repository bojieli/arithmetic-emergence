# R1102 | A commuting graph with massive waves and a common limiting speed

**The same pair of commuting generators works in both places.** The spatial walk can use addition on Z₂₅ × Z₅ and the internal quartic can use the two corresponding neighbor directions. This gives the conditional limiting speed 0.712768189824 of [R1099](../../round1099/commute/report.md) and a massive carrier of rest frequency 0.415626937777. A separate smooth-data test on the full microscopic field converged to the predicted nonlinear continuum equation. The comparison covers one spatial axis and a fixed finite time.

## Which properties follow from the construction?

Write g=(a,b) with a modulo 25 and b modulo 5. Both permutations X and Y are translations, respectively by (1,0) and (0,1). The internal Laplacian M is (4I−X−X⁻¹−Y−Y⁻¹)/8. The full local force on a field U is U M(U²)/2, with componentwise products. Spatial bonds join the same label at adjacent sites and have stiffness S(g+p) for the offset p emitted by the previous-visit walk. The force has no walker dynamics. The field evolves after the bond sequence has been prepared and fixed.

At a uniform unit vacuum the force derivative is M. Its Fourier characters have eigenvalues

    m²(k,l) = [2−cos(2πk/25)−cos(2πl/5)]/4.

There is exactly one neutral character. The (0,±1) and (±5,0) characters give a four-dimensional real eigenspace of mass .415626937777. The lowest nonzero mass is .088623979361, from (±1,0). The reported carrier frequency assumes the unit vacuum. A uniform vacuum of magnitude A changes the gaps by a factor |A|. This connected graph has no unique isolated massive species.

For smooth prepared data, H = 1/mean(1/S) = .508038492425. Each label sees the same resistance distribution on complete blocks because translation permutes labels. Bounded partial resistance discrepancies let us use one bounded gradient corrector per label and axis. The continuum equation on a smooth existence interval is

    U_tt = H ΔU − U M(U²)/2.

The linearized dispersion is ω²=m²+H|k_spatial|². A massive mode has group speed below √H at finite momentum. The common limiting speed is a property of the spatial term. It does not require all wave packets to travel at the same speed. At finite spacing the translated stiffness varies with label, so individual internal characters generally mix. The exact mode formula applies to the homogenized linearization.

## Audit of the assumptions

1. Independent checks (`audit.log`) diagonalized the 125 × 125 matrix and reproduced the spatial walk with explicit permutations. Both checkpoint classes gave only the predicted 500, 1000 and 1500-step returns, balanced visits and common suffix lengths 296 and 236 across the first 50,000 steps. All corresponding R1099 cuts fit those suffixes. The [finite induction](../../round1099/commute/gen.py) handles arbitrary length. The one negative tally used there is valid because 4j−1 has the parity of j−1 after appending two set bits.
2. A common low-frequency coefficient alone would leave faster microscopic modes open. The all-frequency conclusion relies on R1099's product certificate (`../../round1099/commute/cert0.log`), the [R965 rounding assumptions](../../round965/audit/report.md), and [R949's separable-axis estimate](../../round949/oblique/report.md). I inspected that chain and checked the partition. I did not repeat the interval certification. The transfer estimates concern one spatial label at a time. Changing the internal graph preserves the scaled bounded perturbation argument since M remains positive semidefinite and bounded. The [R956 difference bound](../../round956/nonlinear/report.md) applies on fixed time windows with h times the maximum field magnitude tending to zero. The copied axial words, zero initial tallies and frozen coefficients are essential to this particular argument. Oblique propagation was not simulated here.
3. The smooth-data lower test can use a neutral continuum pulse because M annihilates constant label vectors. Its microscopic approximation requires label-dependent corrections. Equal fields alone do not stay equal when the spatial gradients are nonzero. The [R962 corrector argument](../../round962/rotor/report.md) controls this error using an auxiliary edge field and a bounded local force derivative. The limiting cone permits exponentially small tails at fixed spacing. It makes no claim that spatial bonds self-organize or that all material clocks realize a common proper time.

## Independent nonlinear comparison

The [protocol](protocol.md) uses a periodic line of length 8, spacing h=8/N and time step h/2 until t=1. Each period is cut from a true walk between checkpoints with the same deficit state and then repeated. The five starting indices are 900, 1400, 2400, 4400 and 8400. Each period contains N/125 visits to each offset. The periodic extension is a numerical convenience. It need not be a full infinite legal walk.

The [real-space solver](kernel.cpp) evolves all 125 labels with the microscopic stiffness, without projection. For initial continuum displacement and velocity we add hχ times their spatial derivative, where χ has zero mean and forward difference H/S(g+p)−1. Its maximum magnitude stays below 17.45. The [independent continuum solver](solve.py) uses Fourier spatial differentiation and Runge–Kutta time integration. The first launch has no variation in a at continuum scale, so this reference reduces to five fields. The microscopic solution retains all channels. A [supplemental test](mixed.py) adds a displacement .14 cos(2πa/25+kx) and velocity .13 cos(2πa/5−2kx), with k=2π/8, requiring all 125 continuum fields. Doubling the reference resolution from 64 sites and 256 time steps changed the sampled reference values by less than 1.1 × 10⁻¹² RMS in each test.

| Cells N | Field RMS error | Velocity RMS error | Joint RMS error | Joint RMS with both internal directions excited |
|---:|---:|---:|---:|---:|
| 500 | .022461 | .026981 | .024824 | .026516 |
| 1000 | .009655 | .011713 | .010733 | .011249 |
| 2000 | .005432 | .006530 | .006006 | .006355 |
| 4000 | .002330 | .003580 | .003020 | .003153 |
| 8000 | .001129 | .001883 | .001552 | .001609 |

RMS averages over spatial sites and labels, with equal component weights on displacement and velocity in simulation units for the joint column. Primary data (`scores.csv`) and mixed data (`mixed.csv`) give the unrounded errors. Halving the final time step changed the primary joint error to .001554. At 8000 cells the linearized target gave .02876 error and the nonlinear arithmetic-mean stiffness target gave .07919. The neutral displacement RMS in the nonlinear reference reached .05774 from zero. Thus the nonlinear coupling was active. The approximately first-order error decrease agrees with the prepared-data estimate.

This provides a consistency check for the continuum dynamics underlying [R1101](../../round1101/memory/protocol.md). It cannot transfer long-time memory results to a particular finite microscopic grid. The time horizon here is one unit, and the comparison uses smooth spatial data without radial geometry. Even the formal fixed-time estimate can have very large constants over 40,000 units.

Run `./replay.sh` here with the project Python environment and a C++17 compiler. The run uses CPU only.
