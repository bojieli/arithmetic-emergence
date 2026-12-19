# R934 · Does a common long-wave speed imply a common signal front?

**The deterministic R925 constructions can share a long-wave curvature without having a sharp support cone on the lattice.** At every positive spacing the continuous-time linearized equations have arbitrarily early tails at every finite distance. They do satisfy an exponential energy bound with speed 1.45. For the separable palindrome construction the bound improves under refinement to .772733, compared to its common long-wave speed .712768. These are upper bounds on propagation of appreciable energy. They leave the sharpest ballistic speed open.

At frequencies comparable with the inverse mesh spacing, the neutral plane-wave spectral variance stays strictly positive under every refinement with the production primitive bonds. A single nondispersive law cannot hold uniformly across scales. At the much smaller wave numbers of [R844](../../round844/speed/report.md), the production medium's linear dispersion correction to the moving W packet speed is small. It closes 6.86% of the simple group's discrepancy from the measured velocity at kick .48.

[Protocol](protocol.md). All calculations use the actual 125-label right-hop internal Hessian M, static diagonal permutation bonds, unit kinetic coefficient and vacuum amplitude one. Long-wave speed means √λ in ω²=μ+λ k²+o(k²) with μ an internal mass eigenvalue. Group velocity is dω/dk. For a massive mode it vanishes at k=0. The front of a perturbation and the energy carried by a packet are separate observables.

## No finite support speed at positive h

Let ü=−L u on the infinite periodic spatial lattice. The positive operator L is the spatial weighted Laplacian divided by h² plus M. Start with a velocity impulse at label a, site 0, zero displacement. The velocity response at site j in the same label is the matrix element of cos(t√L). With r=‖j‖₁ its Taylor series starts with

    t^(2r)/(2r)! × Σ_shortest paths Π_edges b_edge,a / h²ʳ .

All lower powers vanish because each factor of L moves at most one step. All shortest terms have the same sign since off-diagonal entries are negative. The leading coefficient is strictly positive. At fixed spacing L is bounded, so the series is entire. For any given distance there is a response at arbitrarily small positive times. This is a support statement for the continuous-time lattice. Finite time-stepping stencils and amplitude thresholds can create finite observed arrival times. The argument does not commute with taking h→0 first.

For a uniform chain with speed c₀ the exact response r steps away is the Bessel function J₂ᵣ(2c₀t/h), from Fourier expansion. At r=256 and arrival speed 1.1c₀ it is 2.74×10⁻⁸. At 1.5c₀ it is 1.10×10⁻⁵⁰. Examples (`moments.txt`). Thus support does not by itself identify an operational velocity.

## An exponential cone

Use the first-order energy variables consisting of site velocity, oriented spatial differences weighted by √b/h and internal differences weighted by 1/√8 on each undirected graph edge. The generator is skew-adjoint. Assign site coordinate ψ in a unit spatial direction ξ and put each edge at its endpoints' midpoint. Conjugate this generator by exp(βψ) with β>0. For each site-edge entry the Hermitian part has magnitude equal to the coupling times |sinh(βΔψ)|. The internal part vanishes. The norm is bounded by

    (2 c_max/h) √[Σ_i sinh²(βh ξ_i/2)] ≤ (2 c_max/h) sinh(βh/2),

where c_max=1.45. Indeed the rectangular spatial block adds two endpoint contributions to each edge and each site belongs to two edges per axis. The last inequality follows by convexity or the positive series for sinh². The same block is the derivative of the Bloch generator at β=0 up to a phase and i, so all directional group slopes are bounded by c_max as well. Equivalently use the weighted commutator estimate in the zero-weight limit. Frequencies are differentiated in the midpoint gauge.

For initial energy variables supported in ψ≤0, the L² norm fraction in ψ≥R is at most

    exp[−βR + (2 c_max t/h) sinh(βh/2)].

The energy fraction is bounded by its square. This argument extends to the infinite lattice by first truncating the weight. At R>c_max t choose β=2 arcosh(R/(c_max t))/h. The exponent becomes −(2R/h)(y−tanh y), with y=arcosh(R/(c_max t)). For fixed physical excess distance the tail is exponentially suppressed in refinement. This is a bound for arbitrary polarization and frequency, including the genuinely transverse ternary substitution of [R925](../../round925/mixing/report.md).

### Tighter bound for the separable construction

The long palindrome variants have coefficients b_j,a varying only along the same coordinate as their spatial bond. In one dimension use a label-specific coordinate increment

    ψ_{j+1,a}−ψ_{j,a}=h C_a/√b_j,a,     C_a=1/mean_j(1/√b_j,a).

For a multi-axis separable product sum the corresponding coordinates with coefficients ξ_i. The coordinate change per period is unchanged. In one axis center all periodic coordinate errors in [−B,B]. In d directions replace B by at most √d B. Use C=max C_a and b_min=.45². Every spatial weighted entry is now bounded by β C |ξ_i| sinh(x)/(2x) with x=β h C/(2√b_min). On an internal edge, midpoint error is at most B. The internal block norm is at most sinh(β B), from four degree incidences and edge weight 1/√8. A convenient conservative bound on the norm fraction across physical distance R is therefore

    exp{ −β [R−2B−t (C sinh(x)/x + 2 sinh(β B)/β)] }.

The extra factor two on the internal term is slack. Coordinate endpoints can add at most 2B in total. The same estimate applies to axial group slopes at β→0 since a bounded periodic change of phase is a unitary gauge on the Bloch problem.

The local occupancy of each palindrome converges to uniform. For any fixed macroscopic interval decompose into complete level-m descendant words plus at most two partial words. Each descendant word differs in occupation from uniform by at most L⁻ᵐ for substitution length L. At fixed m the partial fraction tends to zero. Sending m to infinity gives uniform convergence of relative coordinate primitives by their bounded slopes. Hence B→0 and C→1/mean(1/√b)=.772732919. Taking β large with both βB and βh small bounds the limiting exponential cone by this value. The uniform homogenized speed is √(1/mean(1/b))=.712768190. The estimates allow either a sharp ballistic speed equal to this last value or an additional faster sector below the upper bound. No faster sector is established.

Axial results (`tail.txt`) use the exact R925 two-seed palindrome at P=2.5.

| Sites | Coordinate speed C | B | Effective speed in exponent, β=1 |
|---:|---:|---:|---:|
|502|.774174|.036952|.848097|
|1,002|.773454|.029115|.831693|
|126,002|.772739|.000278|.773295|
|502,002|.772735|.000094|.772923|

This refinement argument uses one-dimensional separability. In the transverse ternary construction the preferred increments need not integrate to any scalar coordinate.

## A dispersion obstruction at all refinements

Consider a spatial plane wave with axial phase θ per lattice step, uniform internal polarization. Use one periodic Bloch fiber with gauge phase on every positive x step, so the test vector is constant and normalized. Let Z=h²ω² denote the spectral variable of h²L in this state. At a given site and label set b₊,b₋ to the two x coefficients. The pointwise ratio of h²L acting on the test vector to that vector is

    (1−cos θ)(b₊+b₋) − i sin θ (b₊−b₋).

The graph term is zero. Each marginal has mean A=.9495 and variance σ²=.4504935 by the per-bond histogram. Let D=mean (b₊−b₋)². For every signed primitive step on the actual list, .9384668≤D≤1.0071322 to displayed precision. With d=4sin²(θ/2),

    E Z=A d,     Var Z=(4σ²−D) d²/4 + D sin²θ.

The variance is the squared norm of the operator residual. It is a measure of the observed spectral distribution including all bands. At θ=π/2 the exact SD is 2σ≈1.34238, independent of D. Numerical checks (`moments.txt`) report the weaker 1.31655 bound from separate extrema. At θ=π the SD is at least 1.78307. These bounds are independent of period and survive h→0 at fixed θ. Since the scaled spectrum is bounded they exclude concentration onto a single microscopic frequency in that limit. The homogeneous nearest-neighbor lattice with no contrast would have zero variance for this state.

As an independent trace check, across all polarizations and spatial bands in a 3D cell of side ≥3, the second moment of the scaled spatial operator divided by the squared first is at least 1+mean b²/(6A²)=1.24995. Its diagonal is the sum of six incident stiffnesses, with mean 6A. The off-diagonal squares contribute 6 mean b². The homogeneous lattice gives 7/6. The full operator differs in scaled units by h²M, which tends to zero in norm. R925 sides 6,18,54 give 1.42719,1.40105,1.38262 for the spatial ratio. Thus even replacing all bands by one homogeneous lattice dispersion with an arbitrary common coefficient cannot give a uniformly accurate high-frequency model.

Fixed θ corresponds to physical wave number of order 1/h. The calculation does not contradict a common low-energy continuum law. At fixed k a small fraction of weight on very high frequencies can dominate moments of the unscaled operator. A bare plane wave also lacks a cell corrector. Neither moment test proves an extra fast signal.

## Full Bloch packets

[acoustic.py](acoustic.py) uses the spatial difference including phase exp(ihk) and the full right-hop M. It minimizes the Rayleigh quotient iteratively from the constant acoustic state using preconditioned residuals and the preceding correction. [massive.py](massive.py) extends the solve to 25 simultaneous states, initialized in the first three internal mass sectors. No high-band elimination is used. For a normalized computed polarization v the axial slope follows from differentiating the operator,

    dω/dk = Σ b_j Im(v_j* exp(ihk) v_{j+1}) / (hω).

This is a branch derivative at simple eigenvalues. In degenerate sectors use projected velocity eigenvectors or invariant symmetry sectors. The reported values describe the selected Ritz states. Small residuals and initialization are numerical evidence, not a rigorous index count. Derivative checks (`checks.txt`) on both chain geometries and the cube agree with centered frequency differences to 8×10⁻⁸ or better. Full acoustic table (`acoustic.txt`).

| Material and P=2.5 | k=.01 group | k=.48 phase | k=.48 group | k=1.25 group | k=.48 constant-state power |
|---|---:|---:|---:|---:|---:|
|R844 production tour, 125 layers|.713625|.713452|.713080|.662827|.99939|
|R925 Hamiltonian palindrome, 502 layers|.712878|.712854|.712803|.710182|.99992|
|R925 ternary cube, side 6|.834443|.793241|.716103|.216748|.93701|

The cube is a very early substitution stage. Its strong dispersion cannot be extrapolated to deep refinement. The chains are axial calculations. They represent the axial subspace of the separable extension. The respective full matrix dimensions are 15,625, 62,750 and 27,000.

At the first folded zone edge k=π/P the tour retains opposing slopes ±.654527. A 25-layer shift is a central internal relabeling by group index 3, which leaves M invariant. The computed traveling state and its time-reversed partner at the same edge are orthogonal with residuals below 2×10⁻⁸. They lie in distinct translation sectors in the periodic gauge. Hence a blanket statement that every folded zone boundary forces zero group speed fails. The palindrome and cube returned standing modes with slopes below 1.2×10⁻⁶. Translation sectors (`symmetry.txt`), edge checks (`edge.txt`), shift relation (`more.txt`).

## Relevance to the moving W clock

Select the 14 states with largest projection onto the spatially uniform internal W block of μ=.1727457514. Weight by the projected launch covariance from [R815](../../round815/disorder/report.md), normalized within those states. For comparison use the simple law ω₀=√(μ+c₀²k²), v₀=c₀²k/ω₀ with independently measured acoustic c₀. This comparison uses a vacuum mass, distinct from the .407 carrier of the prepared nonlinear profile. The weights measure polarization overlap. They do not constitute an evolving extended object or its kinetic center.

| R844 k | Simple group v₀ | Weighted linear group | Measured centroid | Measured minus linear |
|---:|---:|---:|---:|---:|
|.10|.120761|.120684|.121400|+.000716|
|.25|.281485|.281246|.281989|+.000743|
|.40|.404007|.403501|.399944|−.003557|
|.48|.453861|.453149|.443477|−.009672|

Comparison (`impact.txt`), full W projection (`massive.txt`). For the production tour at k=.48 the selected states contain .999305 of the projected weight. The weighted frequency correction is −.0001291, or −.02066 radians over 160 time units. The corrected group speed shifts by −.000712, closing 6.86% of the discrepancy to the R845 trajectory (`../../round845/speed/latest.log`). At .40 the fraction is 12.46%. At .10 and .25 the correction moves away from the measured speed. These comparisons are retrospective and isolate one linear source of discrepancy. Launch structure, nonlinearity, spreading and the centroid definition remain relevant.

In contrast the side-six ternary cube retains only .7821 projected weight at k=.48. The selected frequencies give a within-sector squared return amplitude |Σ w_i exp(i160ω_i)|²=.0094 compared with .999955 on the production tour and .999774 on the palindrome. This is coherent phase loss in a finite linear projection. It is not an energy-loss measurement.

Run `sh replay.sh` with the R408 local Python environment. No remote runs or trajectory changes were used.
