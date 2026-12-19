# R1183 · When fast reciprocal exchange must split wave speeds

**At equal nonzero strain, a conserved sum of linearly responsive stiffnesses obstructs a common relaxed speed.** The result assumes an interior stable equilibrium for the fast variables, diagonal quadratic strain energy at fixed fast state and equal unit inertias. A response that changes at least one contrast softens that direction. The mean direction does not soften. Changing the exchange rate cannot remove this static effect.

There are precise exceptions. A stationary stiffness derivative can null the response. If the mean can also move, the susceptibilities in all directions can match. A compensating microscopic strain energy can cancel the softening. Below, one such cancellation uses only internal edges and leaves a constant slow stiffness for arbitrary strains. The coefficient is tuned and the baseline stiffness is supplied explicitly.

## Static theorem

Take one physical bond, strain g∈ℝᵐ with m≥2 labels, and fast coordinates z on a fixed leaf of all constraints. Let E(g,z) be twice continuously differentiable. Assume an interior stationary point z₀ at g₀=s1, with positive-definite fast Hessian H. Work in local unconstrained coordinates on the leaf. Write

    A=E_gg,     C=E_gz,     H=E_zz.

The stationary branch z*(g) has derivative −H⁻¹Cᵀ. Differentiating the equilibrium stress E_g(g,z*(g)) gives

    K = A − S,      S = C H⁻¹ Cᵀ.

The squared principal speeds of the reduced one-dimensional strain equation with unit inertias are the eigenvalues of K. This identifies a frozen principal coefficient, not an exact high-frequency signal speed of a finite-rate lattice. It also gives an energy test for static stability. In a chain the slow Hessian is U″+GᵀKG. With positive fast kinetic energy and no gyroscopic terms, the full static Hessian on the fixed leaf has the same negative index as this Schur complement. A negative local K alone need not destabilize a short chain with a large positive site mass.

The softening S is positive semidefinite, ker S=ker Cᵀ and rank S=rank C. Therefore if A=aI, equality of all relaxed speeds requires S=σI for some σ≥0 and a−σ positive. For 0<rank C<m this is impossible. Quantitatively the spread of squared principal coefficients is

    λmax(K)−λmin(K) = ‖C H^(−1/2)‖² ≥ ‖C‖²/λmax(H),

with spectral norms. This includes arbitrarily many fast oscillators when their accessible responses span only a proper subspace. The result applies on the subspace of physically independent slow fields. If the mean mode has been removed, it cannot serve as a comparison channel.

### Conserved sum strengthens the obstruction

Suppose E=V(z)+Σᵢ bᵢ(z)gᵢ²/2, where b is the vector of instantaneous stiffnesses. At g=s1,

    A=diag(b),    C=s Db,    H=V″+(s²/2)Σᵢ bᵢ″.

If the sum of stiffnesses is stationary to first order on the leaf, then Cᵀ1=0 and K1=b. Thus even with unequal frozen coefficients, K=c²I would require every bᵢ=c² and S=0. At s≠0 this forces Db=0 on the leaf. This version does not assume equality of the frozen coefficients in advance. For b=b₀+Lz with 1ᵀL=0 and L≠0, and a positive-definite V″, equality fails for **every** nonzero s on the interior branch.

For a linear response one can see why increasing the rate cannot help. At equal strain, the loading of the fast variables is proportional to Lᵀ1=0, so the equilibrium is independent of s along this line. The susceptibility of a perturbation off that line is s² L(V″)⁻¹Lᵀ. Making the curvature large can make the difference small. A large frequency factor multiplying Hamilton's equations at fixed energy does not change this curvature.

### Shared nonlinear response function

Conserving the sum of the **coordinates** qᵢ need not conserve the sum of nonlinear stiffnesses b(qᵢ). Nevertheless at a common operating point qᵢ=q₀ with the same differentiable b on every label, the first variation of that sum still vanishes. Let q=q₀1+Tz with TᵀT=I, Tᵀ1=0. If V is stationary there on the leaf,

    K=b(q₀)I−s² b′(q₀)² T [V″+(s²/2)b″(q₀) I]⁻¹ Tᵀ.

When all contrasts are accessible, the mean eigenvalue is b(q₀). The other coefficients are b(q₀)−s² b′(q₀)²/[νⱼ+s² b″(q₀)/2] for fast potential curvatures νⱼ. With partial access, uncoupled contrasts also retain b(q₀). In either case a nonzero derivative gives splitting, provided the loaded denominator is positive. A positive second derivative can bound the softening as strain grows. Instability at large strain is not inevitable. For example b(q)=B+q+q² at q₀=0 and V″=I gives a shift s²/(1+s²), always below one. Choosing B>1 keeps every relaxed coefficient positive. Conversely b=B exp(q), despite being strictly positive, gives a shift tending to 2B at fixed ν. Neither example changes the obstruction to exact equality.

A single shared scalar stiffness b(z) multiplying ‖g‖² is another meaning of common response. Here C=s1∇bᵀ has rank one. The **mean** relaxes and the contrasts remain at the frozen coefficient. Equal frozen stiffness on every label therefore gives no general protection.

## Exact exceptions and scope

* At s=0, or when Db vanishes on the leaf, the mixed derivative vanishes for quadratic strain energy. Flat response at one point does not guarantee equality at other points.
* With scalar A and no protected direction, full row rank permits S=σI if the rows of C H^(−1/2) are orthogonal with equal norms. For instance E=‖z‖²/2+Σ(B+zᵢ)gᵢ²/2 with unconstrained z gives K=(B−3s²/2)I at equal strain. It generally splits again at unequal strain, and a negative common eigenvalue is unstable.
* With additional strain terms, equality is exactly A=c²I+S. With positive inertia matrix W independent of the eliminated coordinates, replace c²I by c²W. In particular a deliberately matched inertia or an additional strain term changes the hypothesis. With only a protected mean and diagonal A, changing the diagonal entries cannot compensate a nonzero S, by the K1 argument above.
* If H has a kernel the differentiable minimizer assumption requires range Cᵀ contained in range H. Otherwise the full Hessian is indefinite, since a zero-curvature fast direction with a nonzero mixed term gives a quadratic form of either sign. With a differentiable stationary branch and the range condition, use H† and the same conclusion on the active subspace. Strict convexity alone does not imply H>0. A scalar energy z⁴/4+gz has a unique minimizer but reduced energy −3|g|^(4/3)/4, with no finite Hessian at zero.
* Static minimization describes equilibrated or adiabatic response. For a harmonic positive fast kinetic matrix scaled as Ω⁻²W_f, the linear response at fixed frequency ω replaces H by H−ω²W_f/Ω². It tends to the static result away from resonances as Ω increases. Large, persistently excited nonlinear fast motions can have action-dependent averaged forces. The static theorem alone makes no claim for those ensembles, gyroscopic dynamics, a continuum front or arbitrary spatial interactions.

## Exact cancellation and a graph-local realization

The [R1179 model](../../round1179/limit/report.md) has fixed mean B, a contrast coordinate z with quadratic potential, and stiffness B+z. Its eliminated strain energy is B‖g‖²/2−‖P(g²)‖²/8, where P removes the label mean. Adding +‖P(g²)‖²/8 at the microscopic level restores exactly B‖g‖²/2. This correction involves a label average. There is also a construction acting only on internal edges if the fast coordinates are changed.

Take any internal incidence D and M=DᵀD. On each physical bond introduce one independent canonical pair z,p per internal edge. With r(g)=D(g²)/2 choose

    E = B‖g‖²/2 + ‖z+r(g)‖²/2 + ‖p‖²/2,
    ż=Ωp,    ṗ=−Ω(z+r),    stress=g ⊙ [B1+Dᵀ(z+r)].

Each edge uses just its two labels. The slow kinetic energy and original on-site potential are unchanged. At zero strain B1+Dᵀz is the instantaneous diagonal stiffness, with conserved label sum mB. If the graph is connected any contrast is attainable in this linear stiffness, since range Dᵀ is the contrast space. Edge oscillations have a common prescribed frequency Ω. The energy is nonnegative for B>0, although arbitrary large fast launches need not give positive instantaneous tangent stiffness.

At z=−r the strain Hessian before relaxation is BI+diag(g)M diag(g). Its second term is exactly C H⁻¹ Cᵀ. The resulting stress is Bg at **every** g. The counterterm is explicit in the square and changes the frozen Hessian. Thus a local construction can evade the quadratic-strain theorem without requiring a dense mean projector. Edge coordinates, the positive constant B, the energy form and the frequency scale are new inputs.

For this construction even unprepared bounded fast data give the same slow dynamics on a fixed grid through fixed finite T. Set y=z+r. Then ẏ=Ωp+ṙ, ṗ=−Ωy. With fixed ends or periodic boundaries and nonnegative original site potential, conservation bounds v,g,y,p uniformly for bounded initial energy. Integrating v bounds X for finite T, so v̇,ṙ,r̈ are bounded at fixed grid. The slow acceleration differs from the target force at the current X by −Gᵀdiag(g)Dᵀy. Replacing y by −ṗ/Ω and integrating by parts gives a uniform O(Ω⁻¹) bound on the integrated remainder. Gronwall yields the same rate for the slow trajectory. No cutoff assumption is necessary for this square model. As in R1179 the constant need not remain bounded under spatial refinement.

More generally, let κ multiply ‖r‖²/2 with the z·r coupling fixed. Exact elimination leaves (κ−1)‖r‖²/2 beyond the B term. At equal strain K=BI+(κ−1)s² M. Thus a detuning of either sign splits any connected nontrivial graph at nonzero strain. This is an explicit way to falsify robust cancellation.

## Numerical checks

The [protocol](protocol.md) was frozen before the runs. The [static check](static.py) solves stationarity afresh for each centered strain increment and differentiates the resulting stress. It does not insert an analytic eliminated energy in the finite difference. At five labels, B=.95, the ranges of directly checked coefficients are shown below. The maximum spectral norm error against the analytical Hessian over increments 10⁻⁵ and 5×10⁻⁶ was 3.64×10⁻¹⁰ or less.

| Case | s=.5 | s=1.1 |
|---|---:|---:|
| Fixed mean, locally linear | .70 to .95 | −.26 to .95 |
| Fixed mean, exponential | .748324 to .95 | .256541 to .95 |
| Fixed mean, stationary derivative | .95 | .95 |
| Unequal curvatures .4, .8, 1.2, 2 | .325 to .95 | −2.075 to .95 |
| All coordinates free | .575 | −.865 |
| One shared coordinate | .575 to .825 | −.865 to .345 |
| Fixed mean with compensating energy | .95 | .95 |

The exponential at s=5 gave −.802427 to .95. The common scalar test uses z/√5 as the shared stiffness increment. Negative values in the table are negative Hessian eigenvalues. All frozen diagonal coefficients in the uncompensated examples are positive at the tested operating points.

The [dynamic test](edge.py) uses the R1179 nonuniform five-label launch, four interior positions, h=.4, T=3, five-cycle D scaled by 1/√8 and independent edge data of norm .18 per bond in both z and p. Compare maxima over 4097 time samples and all components. With κ=1 the errors against the constant-B system decrease with powers 1.018 for displacement and 1.000 for velocity. With κ=0 the errors against its **own** softened limit decrease with powers 1.015 and 1.002.

| Ω | κ=1 velocity error vs B | κ=0 velocity error vs B | κ=0 velocity error vs softened limit |
|---:|---:|---:|---:|
| 32 | .008754 | .033026 | .008865 |
| 128 | .002186 | .029635 | .002196 |
| 512 | .000547 | .028735 | .000550 |

Tightening the last integration tolerance changed these trajectory error statistics by less than 7×10⁻⁹ relative. At the original tolerance maximum absolute energy drift was below 9.5×10⁻⁹. The κ=0 control deliberately omits the stabilizing quartic term and is tested only through this finite interval. Run `sh replay.sh` with NumPy and SciPy. See the static output (`static.log`), dynamic output (`edge.log`) and combined replay (`replay.log`).
