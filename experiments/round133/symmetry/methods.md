# Intervals, strain compatibility and a pole test

## What is being inferred

The [main report](report.md) asks if the metric required by the [R130 linear gauge law](../../round130/constraint/report.md) could be a local re-description of the original variables. A pole means a singularity of the linear response at a particular frequency and momentum. Its residue is the coefficient multiplying the inverse of the vanishing wave operator. A pole with two independent transverse traceless amplitudes has rank two on that source space. Finding a tensor-shaped observable does not by itself give this rank, its normalization or its coupling to energy density.

The calculation assumes a symmetric, counter-independent reference, visible translation symmetry for the linearization, a finite-range measurement and no new inputs unless explicitly introduced. It distinguishes a geometric embedding test, an inverse change of variables for independent metric measurements and a choice of time evolution for those measurements. Only the first of these supplies the geometry from coordinates alone. Even those embedding coordinates are deliberately granted for this test.

## Actual edges and the counter

Use visible indices (t,x,y,w) and a counter z modulo m. A positive Y edge adds qx to z. A positive X or W edge leaves z unchanged. Fifth edges are the fifth powers of these transformations, and the time edge advances t. Write P for the counter mean and n for the four visible indices. A shift of z is a permutation at fixed visible position. Thus applying P to a neighboring sample gives the ordinary translation of its mean even when the individual shifts do not commute. On the full graph a loop +X,+Y,−X,−Y increments z by q. The corresponding visible loop closes.

For a concrete displacement let a=(.2,1,1,1), with basis vectors eᵢ, and take ambient signature (−,+,+,+). A reference separation d changes to d+α[u(end)−u(start)]. Its squared interval changes to first order by

    E(d) = 2 dᵢ [uᵢ(end)−uᵢ(start)],

where the displacement index is lowered with the ambient metric and dᵢ in this expression denotes its coordinate length with orientation, without lowering a second time. Repeated i are summed in this formula. Separations across a periodic seam use the local unwrapped direction. They do not use the Euclidean difference of two stored wrapped coordinates. The code evaluates the exact centered difference at α=±1/8, canceling the quadratic correction.

Let Eᵢ(n) measure the primitive interval along +i. Let E⁺ᵢⱼ(n) measure the squared chord from n to n+eᵢ+eⱼ, and E⁻ᵢⱼ(n) the one from n+eⱼ to n+eᵢ. All three symbols below refer to the counter averages. For pure displacements

    Eᵢ(n) = 2aᵢ [uᵢ(n+eᵢ)−uᵢ(n)],
    E⁺ᵢⱼ(n) = 2(aᵢuᵢ+aⱼuⱼ)(n+eᵢ+eⱼ) − 2(aᵢuᵢ+aⱼuⱼ)(n),
    E⁺ᵢⱼ(n)+E⁻ᵢⱼ(n) = Eᵢ(n)+Eᵢ(n+eⱼ)+Eⱼ(n)+Eⱼ(n+eᵢ).

Here u denotes the mean displacement. Both orders of the positive chord give this same mean. The fifth interval change on an actual path equals five times the sum of the five unit interval changes by telescoping, even before projection. Thus it supplies no independent linear measurement for embedded coordinates.

## Two staggered assignments

In the oriented convention set

    hᵢᵢ(n) = Eᵢ(n)/aᵢ²,
    hᵢⱼ(n+(eᵢ+eⱼ)/2) = [E⁺ᵢⱼ(n)−Eᵢ(n)−Eⱼ(n)]/(2aᵢaⱼ),  i≠j.

Define ξᵢ(n−eᵢ/2)=uᵢ(n), and Dᵢ by the difference of values on the two faces at distance ±eᵢ/2 divided by aᵢ. Direct substitution gives hᵢⱼ=Dᵢξⱼ+Dⱼξᵢ. This convention places the primitive interval at its initial site. Its choice of diagonal is oriented. Given ten independent inputs, the inverse uses Eᵢ=aᵢ² hᵢᵢ and E⁺ᵢⱼ=Eᵢ+Eⱼ+2aᵢaⱼhᵢⱼ at the displayed positions. This is an exact invertible basis, with no inversion of a derivative.

A reflection-symmetric assignment uses both diagonals,

    hᵢᵢ(n) = [Eᵢ(n)+Eᵢ(n−eᵢ)]/(2aᵢ²),
    hᵢⱼ(n+(eᵢ+eⱼ)/2) = [E⁺ᵢⱼ(n)−E⁻ᵢⱼ(n)]/(4aᵢaⱼ).

For coordinate changes this gives the same gauge form with ξᵢ(n+eᵢ/2)=[uᵢ(n)+uᵢ(n+eᵢ)]/2. For independent intervals the diagonal transfer multiplies the edge-centered input by cos(θᵢ/2), which vanishes at θᵢ=π. At momentum (π,π,π) and physical temporal frequency below its Nyquist value, only seven of the ten metric components are reached in this centered assignment. The raw oriented mapping avoids the zeros by a choice of location. The two mappings should not be conflated at short wavelength.

A transverse chord measures an angle as well as two lengths. If the only allowed observation were the total path length or cost of the two-step walk, it would be fixed by its constituent edges. Treating a chord as independently deformable adds a variable. Four primitive plus six mixed intervals are minimal for a local invertible linear basis of all ten metric components before quotienting by gauge. This is a dimension count for this representation. It is not a general lower bound on all ways of encoding two waves.

## Compatibility and the embedding control

A curvature diagnostic using the same staggered differences is

    Cᵢⱼₖₗ = DᵢDₖhⱼₗ + DⱼDₗhᵢₖ − DⱼDₖhᵢₗ − DᵢDₗhⱼₖ.

It is twice a linearized curvature component up to sign. The common face shifts are essential. Commuting the visible derivatives cancels this expression on h=Dξ+(Dξ)ᵀ. At a nonzero Fourier covector the converse holds. Rotate the coordinate basis algebraically to align the covector with one axis. Vanishing C sets all components with both indices perpendicular to that axis to zero. The remaining row and column are precisely the pure shifts. This proof uses a basis change to solve the rank problem, without any assumption of continuous rotational symmetry on the lattice. In three spatial dimensions C has rank three. In spacetime it has rank six. The uniform mode has zero curvature for every constant h and is not covered by the converse.

[edges.cpp](edges.cpp) tests periods 4×10×10×8 and 4×25×25×8 with m=5 or 25, q=0,±1, an independent random displacement at each counter or a counter-uniform oblique wave. The 25-site directions are used as periodic coordinate cells, which can be doubled for a checker background. These are geometry tests independent of the temporal oscillator. The code checked all 3,096,000 elementary X,Y loops including neutral and repeated controls, verified transformations under quarter turns and reflections on both short and fifth edges, and computed every independent-pair curvature entry. The fifth interval identity erred by at most 6.00 × 10⁻¹⁴. The largest deviation from the predicted gauge form was 1.60 × 10⁻¹⁴. The maximum curvature residual was 3.06 × 10⁻¹³ oriented and 1.99 × 10⁻¹³ centered.

Adding hXY=hYX=sin(2πw/8) independently of the compatible displacement gives the expected maximum curvature diagnostic 4 sin²(π/8)=.58578644. A further control assigns an extra positive ambient height α sin(2πx/X)sin(2πy/Y). The squared chord acquires the squared height difference, even under α→−α. The peak curvature diagnostic at α=.2 was .00954915, exactly four times the value at .1 to numerical precision. This demonstrates a quadratic induced observable with an added embedding direction. It is not a new linear propagating pole. The linear diagnostic is not a nonlinear coordinate-invariant curvature estimator.

## Axial symmetry and the original scalar

At momentum along W the arithmetic graph admits the maps

    R(x,y,z)=(−y,x,z−qxy),    S(x,y,z)=(−x,y,−z).

R takes X to Y and Y to inverse X. S reverses X and preserves Y as an oriented generator. The counter terms make these exact symmetries on the compatible cells. The two operations generate the symmetry group of a square. The affine checker respects them. A linearized output invariant under counter translations can only use the counter mean of an input at this background. The shear of z then disappears in its transformation law.

Under R and S the difference hXX−hYY has signs (−,+). The cross shear hXY has signs (−,−). These are different one-dimensional representations conventionally named B₁ and B₂. Unoriented axial length variables X,Y exchange under R and are separately even under S. W is invariant. A second set on fifth edges supplies another copy, giving no B₂. The two transverse diagonals exchange under both operations and their difference has exactly the missing B₂ character. A link vector or an independently marked orientation could change the input representation and is additional data.

[little.py](little.py) computes the characters of eight group elements and their inner products with the irreducible characters. The six spatial strains contain two scalars, one transverse vector pair and the two shear patterns. Quotienting spatial coordinate shifts leaves a scalar plus the two shears. The ten spacetime fields contain four scalars, two transverse vector pairs and the two shears. Quotienting all coordinate shifts leaves two scalars, one transverse vector pair and the two shears. These counts concern a nonzero axial momentum before field equations impose constraints. They are independent of the later choice of dynamics.

A local linear measurement of the original neutral scalar has trivial character at this momentum, so it cannot produce either shear on the symmetric background. A separate obstruction holds at any simple low scalar pole. If a linear response near the pole has residue R of rank one, a finite stencil on source and output changes it to A R B with analytic A,B. Its rank cannot increase. At nonzero short weight, on a connected graph the only zero spatial eigenvector is the constant mode. For a counter-invariant observer there is one acoustic band near the origin even when there are disconnected copies. Time shifts and a second slice do not supply additional independent amplitudes at one fixed positive frequency. This argument presupposes the free linearization and excludes singular temporal filters. The [separate spectral experiment](../polar/protocol.md) tests a different issue involving bilinears.

## Spatial-only alternatives

For visible momenta θ use pᵢ=2 sin(θᵢ/2), p₀=−2 sin(ωh/2)/h, h=.2. Take spatial metric coefficients

    K=κ₀ ε²,    H=1+κ₀−K,    κ₀=.20890894205034987,
    Fᵢ=K+H[1+2cos θᵢ+2cos(2θᵢ)]².

Write F for the diagonal spatial matrix, p for the spatial covector in this subsection, σ=pᵀFp and s=σ−p₀². The shell s=0 corresponds to the neutral bare wave with first and fifth links. This is the R130 candidate tensor shell. Using it for geometry is a hypothesis. No identity with the complete alternating-carrier spectrum is assumed.

For F positive, a convenient basis for diagnostics uses k=F¹ᐟ²p and Hₛ=F¹ᐟ²hF¹ᐟ². This rescaling need not be a finite-range operation. The actual symbols below are polynomial in F and the staggered derivatives. Put

    P = σ F − (Fp)(Fp)ᵀ,
    O₃(h) = s P h P,
    O₂(h) = s [P h P − ½ P tr(P h)].

Pp=0 makes spatial coordinate shifts gauge. O₂ additionally kills h=cof(F) χ, a polynomial version of trace gauge. After the canonical basis change P becomes σ times the transverse projector I−kkᵀ/σ. O₃ on the transverse spatial strains thus has three equal nonzero kinetic coefficients off shell. It propagates the transverse trace and the two shear modes. O₂ removes the trace. Six independent strain waves with no gauge restriction would instead propagate both scalar combinations, the vector pair and the two shears.

The inverse of O₂ on the transverse traceless sector has residue 1/σ² for coupling directly to the strain in the same units. Over the numerical grid this ratio ranged from .004752 to 1.2581 × 10⁷. The graph's speed law and the number of polarizations agree by design. A static energy-only source with no spatial stress has no coupling in this spatial-only construction.

A general locality limitation underlies this example. Suppose a finite-range spatial-strain operator A(p₀,p) is invariant under arbitrary time-dependent shifts h=pξᵀ+ξpᵀ, and there are no temporal fields transforming with ξ. For fixed p₀ put p=t n, divide A(p₀,t n)(pξᵀ+ξpᵀ)=0 by t, then take t→0. The resulting A(p₀,0) kills nξᵀ+ξnᵀ for every n,ξ. Those patterns span the six spatial strains. Thus A(p₀,0)=0 for every p₀. Analyticity of a fixed finite stencil implies that the kinetic coefficient tends to zero in the long-wavelength limit. For a regular simple TT wave operator with direct strain coupling this prevents a finite nonzero constant kinetic normalization there. This argument concerns a common stencil on arbitrarily large boxes. It does not establish a fourth-power suppression for all laws. It does not cover nonlocal projectors, restricted time gauges, derivative observations or compensating temporal fields.

## A derivative coupling control

Define Bᵢⱼ=Σₗ εᵢₗⱼpₗ, the antisymmetric spatial cross product matrix. A gauge-invariant observation under spatial shifts is

    C(h)=cof(F) B h Bᵀ cof(F).

It is a double curl with a finite-range coefficient. In the canonical basis the map is (det F) B(k) Hₛ B(k)ᵀ. On either transverse traceless polarization it is −(det F)σ times that polarization. The separate control replaces O₂ by (det F)² O₂ and couples the input and output through C. For already transverse traceless forcing the two factors exactly cancel the altered kinetic weight. The response is then 1/s. The test recovered the relative residue to 6.67 × 10⁻¹⁶.

This illustrates the importance of specifying what is being measured. C does not kill the conformal gauge direction. Contracting the canonical transverse trace source with C applied to cof(F) gives 2(det F)²σ. All 33 checks gave a normalized value of two to within 1.34 × 10⁻¹⁵. Coupling this observable to a generic traceful spatial stress would violate the extra gauge symmetry. The energy-only source remains absent and all these spatial operators vanish at spatially uniform momentum. This control is a new law of independent strains, not an observable generated by the original scalar.

## Full interval extension and constraints

Take the contravariant g=diag(−1,F) and spacetime p=(p₀,p₁,p₂,p₃). For a covariant symmetric h let z=ghg, t=tr(gh), v=gp, d=zp, s=pᵀgp. The [R130 operator](../../round130/constraint/report.md) is

    E(h) = s z − v dᵀ − d vᵀ + t vvᵀ + g(pᵀd−s t).

Gauge shifts give E=0 and the divergence pᵀE vanishes identically. This law is imposed on the independent interval variables through the invertible oriented transform. In Fourier form the mixed coefficient of the transform acquires exp[−i(θᵢ+θⱼ)/2] from the face center. The primitive variation from a displacement u is 2aᵢ[exp(iθᵢ)−1]uᵢ, and the positive mixed interval is 2(aᵢuᵢ+aⱼuⱼ)[exp(i(θᵢ+θⱼ))−1]. The corresponding gauge vector has components i exp(iθᵢ/2)uᵢ in the real p convention.

[intervals.py](intervals.py) builds the ten columns of this operator in the physical interval coordinates. It checks complex phases, reconstruction of all original inputs and annihilation of embedded variations. The largest inverse and gauge-map errors were 2.49 × 10⁻¹⁶ and 2.81 × 10⁻¹⁵. The largest force residual on an embedded variation was 7.20 × 10⁻¹³. To avoid ill-conditioned near-alias units the final floating ranks use the explicit inverse and the canonical basis change. Direct congruence of the action by the interval transform has the same rank because both maps are invertible in the tested cases.

At a nonzero momentum E has rank six off the pole. At the pole the rank falls to four. Its six-dimensional kernel then contains the four pure shifts and two traceless transverse polarizations. The coefficient of p₀² has rank six and annihilates the four temporal columns. On the space of spatial initial positions and velocities the four time-row constraints are independent. At a single frequency their rank is three because pᵀE=0 already gives one relation among the four rows viewed as equations for Fourier amplitudes. An initial check expecting four at a single frequency was corrected by separating those two rank questions. These nondynamical lapse and shift components are independent variables of the extension even though they add no freely propagating modes.

For an energy-only source with unit T⁰⁰ at zero frequency and nonzero spatial momentum, the canonical solution has h=diag(1,1,1,1)/(2σ) in the chosen units. Substitution into E gave the prescribed source within 2.23 × 10⁻¹⁶. This is a static, nonuniform test. A homogeneous positive source remains incompatible with the specified periodic flat linear background.

[ranks.py](ranks.py) tests ε=1,1/4,1/32 at 11 momentum triples θ=2πj/20 with

    j = (1,0,0), (0,0,4), (0,0,10), (1,2,3), (4,1,7), (4,4,4),
        (3,8,10), (10,10,10), (2,6,9), (4,8,0), (6,7,9).

All 33 tests used both p₀=−√σ and p₀=−.7√σ. The largest physical gauge and divergence residuals were below 4.82 × 10⁻¹³ and 3.49 × 10⁻¹³. The canonical TT response check had error below 1.41 × 10⁻¹⁵. The extra ε=0 controls explicitly retained zero F values, avoiding inverse powers or frame rescaling. At j=(4,0,0), for example, the nonzero covector at p₀=0 has zero raised vector, E has rank zero and the regular pole count fails. At exactly zero spacetime momentum E and the gauge map both vanish. No two-mode assertion is made in these singular cases.

## Replay

Run sh replay.sh with Python 3, a C++17 compiler and shasum. No external numerical packages or saved arrays are needed. The script verifies the [primary](protocol.md) and [derivative](derivative.md) plans, reconstructs four JSON outputs and checks their hashes. Floating-point results can vary across systems. Local hashes check consistency without an independent timestamp.
