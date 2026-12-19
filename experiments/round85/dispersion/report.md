# A positive-link bound on the remaining phase-speed error

## Claim

Keeping the spacing, local nonlinearity, two-slice time rule, tuned period-eight alternating background and quadratic spatial coefficient C=1.01 of [round 83](../../round83/isotropic/report.md), **no positive finite-range translation-invariant symmetric spatial stencil on the visible lattice makes the acoustic phase speed independent of wave number through second order in every direction**. Here a stencil means a fixed weighted sum of neighboring differences in the counter-independent scalar sector. The claim concerns a single scalar band and positive spatial couplings with this time update. An altered time rule, additional fields or signed weights require separate tests.

A sharper result is possible with links that change parity, cubic spatial symmetry and fourth-order isotropy. We minimize the unavoidable leading phase error exactly, construct the optimizing spatial rule and test it in the nonlinear simulation.

## Which term must cancel?

Let λ be an eigenvalue of the positive spatial Laplacian and Ω the phase advance per tick of a small perturbation. With the notation of [the plane-wave experiment](../../round84/angular/report.md) the transfer trace is

    2 cos(4Ω) = (x²−1)(y²−1)−2xy+1,
    x = x₀−h²λ,    y = y₀−h²λ.

At the exact additive pole the right side is 2 for λ=0 and x₀y₀=x₀+y₀=S. Expanding both sides at λ=0 yields

    Ω² = h²D λ + h⁴E λ² + O(λ³),
    D = S(S−2)/8,
    E = 4D²/3 − [2(S−2)+S²]/16.

For a spatial wave vector k n, with |n|=1 and k>0, set λ=Ck²−B(n)k⁴+O(k⁶). The resulting phase speed is

    v(k,n)/√(DC) = 1 − [B(n)−Bcrit] k²/(2C) + O(k⁴),
    Bcrit = h²EC²/D ≈ 0.003290171829.

The equality required for a vanished leading error is B(n)=Bcrit for every n. The calculation uses the exactly tuned orbit. The finite binary64 approximations in the simulator are checked only over finite wavelengths and times.

### Certifying the temporal coefficient

Let r be the ratio of low to high positive carrier amplitudes in the four-tick half-cycle. The background recurrence with equal consecutive peak amplitudes A gives

    1−r = h²(16−0.2 log A),
    2+r−1/r = −0.2h² log r.

Hence h²=5(2+r−1/r)/(−log r), x₀−1=r+15.2h² and y₀−1=1/r−2+15.2h². The pole condition is (x₀−1)(y₀−1)=1. The rational certificate in bound.py encloses −log r using the first 24 terms of twice the positive atanh series for z=(1−r)/(1+r). Its remaining tail is at most 2z⁴⁹/[49(1−z²)]. Evaluating the pole equation at r=0.4152118408701197 and 0.4152118408701200 gives opposite signs. Continuity supplies a root. On the bracket, interval propagation gives 0.00329017 < Bcrit < 0.00329018 at any such root. This identifies the local tuned branch without assuming uniqueness of all periodic states.

## Bounds from positive weights

Use directed displacements d in units of physical distance with weights w(d)=w(−d)≥0. The Fourier symbol is the sum of w(d)[1−cos(k n·d)]. Thus

    C = ½ Σ w(d)(n·d)²,
    B(n) = (1/24) Σ w(d)(n·d)⁴.

On a coordinate axis each nonzero component has magnitude at least 0.2. Consequently B(axis) ≥ 0.04 C/12 = 0.00336666… > Bcrit. This suffices even if some spatial links preserve parity.

When all links change parity, keeping the checker eigenvalue 15 implies a total weight W=7.5. Cauchy's inequality gives B(n)≥C²/(6W)=C²/45 for every n. For fourth-order isotropy, the average of (n·d)⁴ over directions equals |d|⁴/5. Applying Cauchy again, using Σw(d)|d|²=6C, gives B≥3C²/(10W)=0.040804. The discrete lattice strengthens this further.

## Exact discrete optimum

Write m=d/0.2, R=Σmᵢ² and H=5Σmᵢ⁴−3R². Normalize weights by W so that expectation refers to a random directed step. Cubic symmetry makes second moments isotropic. Fourth-order isotropy is equivalent to E[H]=0, since the sign and permutation symmetries leave only the fourth moment of one component and the mixed product of two squared components. The constraints and objective become

    E[R]=101/5,    E[H]=0,    B = W E[R²]/(625·120).

For every integer displacement with odd coordinate sum,

    249R² ≥ −92925 + 9650 R + 2H.

For R≥23 this follows from H≤2R² and positivity of 245R²−9650R+92925, which is increasing there. For R<23 every coordinate has absolute value at most four. The finite enumeration in bound.py checks all ordered nonnegative representatives. Equality holds only on the orbits of (3,3,1), (4,1,0) and (4,2,1).

Taking expectations gives E[R²] ≥ 102005/249. To attain equality assign those three orbits the respective fractions 293/1245, 41/498 and 1699/2490 of the total directed weight and divide each fraction equally among its signed coordinate permutations. These fractions satisfy both constraints exactly. The certified minimum B is 0.0409658634538… and the minimum coefficient of k² in the relative phase deficit is 0.0186513324875… . The construction optimizes this one long-wave quantity. It uses substantially more links than the original model.

## Compatibility with the transformation algebra

The optimizer can lift to the original five-counter graph. For each displacement take all orders of its nonzero axis powers of X, Y and W, sharing the weight equally. Reverse words occur with equal weights. All these choices give the same displacement to counter-independent fields. The ordering can matter for counter-dependent fields.

The original transformations remain available as compositions. For distinct original generators P and Q, both L=P⁴Q and M=P⁴Q⁻¹ occur among the links from (4,1,0). Then M⁻¹L=Q². Using N=Q⁴P gives (L⁻¹M)²N=P in five new steps, independent of commutativity. Thus these alternative microscopic rules can contain the same generators and their commutator while propagating waves at different speeds. The argument concerns reachability. It does not supply a wave decoder or the same operation costs.

## Numerical test and precision control

The [protocol](protocol.md) used a nonlinear phase and parity reduction, with orbit-averaged neighbors in the simulation and an independent cosine product average in the linear forecast. All 15 launch speeds agreed with the predicted speeds within 5.02 × 10⁻¹⁰. At wavelengths 64 and 128 the six measured relative deficits divided by k² were 0.0186503–0.0186514. At wavelength 64 the absolute axial speed error decreased from about 0.0003804 in round 84's q* rule to 0.0001807. Both converge toward the same limiting slope.

The longest wave exposed a numerical limit. The direct calculation gave directional spread 9.36 × 10⁻¹⁰ at wavelength 128 versus a predicted 8.06 × 10⁻¹¹. A separate diagnostic evolved the carrier U and perturbation δ separately, evaluating the nonlinear difference without subtracting two nearly equal field values,

    F(U+δ)−F(U) = δ(0.2 log|U|−1) + 0.2(U+δ) log(1+δ/U).

With log1p in binary64 the spread was 8.04 × 10⁻¹¹ at the original amplitude and 8.06 × 10⁻¹¹ at one tenth amplitude. This check followed the direct simulations and is reported separately. The finite speed results are checks of the derivation. The lower bound itself follows from the symbolic expansion and inequalities.

## Replay

Run sh replay.sh to rebuild both C++17 simulations, verify the rational certificate and compare outputs with their recorded hashes. Running python3 split.py alone recomputes all analyses from the archived waves.txt and split.txt. The exploratory search.py identifies a candidate linear-programming support by finite search. Only the dual inequality in bound.py establishes global optimality.
