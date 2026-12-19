# Scalar stress has transverse tensor fluctuations without a free tensor pole

A bilinear of scalar waves can carry both transverse traceless polarizations. A propagating massless tensor with overlap onto this stress would require a spectral line of nonvanishing weight at fixed nonzero momentum on the light cone. For regular free scalar fluctuations we find a continuum of pair frequencies. The continuum creation weight in a light-cone window of width Δ is proportional to Δ³. On the discrete graph high bands folded by the four-tick clock give a much stronger signal, approximately proportional to Δ in the best resolved cases. An exact trigonometric argument excludes a spectral atom at every interior target phase for the linearized graph at fixed positive short weight.

The calculation concerns a translation-invariant free ensemble with ordinary momentum densities and no coherent condensate. It does not address a resummed interaction, a bound composite, a background with broken spatial symmetry, or the separately added tensor in [R130](../../round130/constraint/report.md).

## What counts as a pole?

Fix the spatial momentum before taking volume to infinity. In a positive spectral measure a stable state contributes a term Z(k)δ(ω−ωₖ). Its integrated weight in any shrinking window containing the line stays at least Z(k). Each finite box also has exact spectral lines from individual scalar pairs. For a properly normalized local bilinear an ordered pair carries a factor 1/volume. A bright frequency bin or a line in a single finite box is therefore insufficient evidence for a new particle.

We compute a free Gaussian two-wave spectral measure, equivalently the kinematic factors in the connected bilinear contraction. Use one ordered-pair normalization throughout. Occupation factors, the constant Wick multiplicity and an overall choice of stress units do not affect the existence of an atom when the factors are regular. The difference channel requires populated modes. It is absent from ordinary positive-frequency vacuum creation.

## Continuum threshold calculation

Set the propagation speed to one and take k along z. The transverse stress vertices of a scalar pair can be chosen as pₓ²−pᵧ² and 2pₓpᵧ. Their squared sum is p⊥⁴. An overall normalization of the polarization basis is conventional. In a periodic cube of side L the weight of a positive-frequency pair is

    p⊥⁴ / (4 E₁ E₂ L³),       E₁=√(p²+m₁²),   E₂=√((k−p)²+m₂²).

Any exactly collinear massless pair at ω=|k| contributes zero. In the infinite-volume creation measure let s=ω²−|k|² and

    p*²=[s−(m₁+m₂)²][s−(m₁−m₂)²]/(4s).

On the open two-body shell one may boost along k into the center-of-momentum frame. The transverse momentum and the two-body measure including the energy delta function are invariant under that boost. The radial Jacobian gives p*⁵/(4√s) after including the vertex, and the angular integral of sin⁴θ is 32π/15. With the (2π)⁻³ momentum measure this yields

    ρ₊(ω,k)=p*⁵/(15π²√s)         above threshold,
    ρ₊(ω,k)=0                     below threshold.

For two massless waves this is s²/(480π²). For nonzero |k| the integrated weight immediately above the light cone is |k|²Δ³/(360π²)+O(Δ⁴). For two positive masses the onset is at √(|k|²+(m₁+m₂)²), and the integrated weight immediately above it scales as Δ^(7/2). The first two equal-mass twist thresholds at |k|=1 are 1.36517 and 1.46793. Their gap parameters are the R117 limiting values m²=D times .21591825714 or .28870505736, D≈1.00000927.

For difference frequencies take E₂ at momentum p+k and impose |p|≤2. At |k|=1, the angular integral leaves

    ρ₋(ω)=1/(16π²) ∫ [E₁²−m₁²−z²]² dE₁,
    z=ωE₁+(ω²−1+m₁²−m₂²)/2,

where the bracket must be nonnegative and m₁≤E₁≤√(4+m₁²). At equal zero masses the bracket vanishes linearly as ω tends to one from below, so the integrated weight is again O(Δ³). Equal positive masses have no crossing at finite momentum. A difference of unequal masses can reach the cone with nonzero transverse momentum, giving O(Δ) in the tested example. That example is a kinematic control. Specific symmetries can suppress its matrix element.

### Volume test

[continuum.cpp](continuum.cpp) uses |k|=1, L=2πn and width Δ=1/n. It counts both polarizations, omits zero-energy uniform modes and compares with direct integration of the formulas above. In continuum.txt (`continuum.txt`) channels 0,1,2 are massless and the two massive creation thresholds. Channel 3 is massless difference, and channel 4 is a difference with m₁ the first gap and m₂²=m₁² plus the second gap squared.

* From n=128 to 256, massless creation weight fell from 1.314×10⁻¹⁰ to 1.687×10⁻¹¹. All 255 exactly collinear nonuniform creation pairs at n=256 had zero weight.
* At n=256 the two massive threshold weights were 3.004×10⁻¹² and 3.079×10⁻¹². The massless difference weight was 8.544×10⁻⁹ and the mixed-mass example gave 1.468×10⁻⁶.
* At this finest scale all five sums were within 1.1% of their integrals. An explicit added unit atom retains unit weight in addition to the continuum. This last column checks the observable's definition, without simulating an independent tensor.

## Why the finite graph does not hide a discrete branch

Consider the affine vacuum linearization with five counters, short weight K=κ₀ε²>0, fifth weight H=1+κ₀−K>0 and h=.2. For any fixed transverse momentum and internal band the axial dependence is additive,

    λ(z)=a+2K(1−cos z)+2H(1−cos 5z).

The four-tick temporal phase α lies in [0,π] with

    cos α=P(λ)=1+[(xy)²−(x+y)²]/2,
    x=1+η−.04λ,    y=1+1/η−.04λ.

Here η is the R119 critical checker ratio. The constant a can differ for the two waves. For external axial momentum κ, set A(z)=P(λ₁(z)), B(z)=P(λ₂(κ−z)). Difference processes are covered by reversing one momentum, since the axial symbol is even. If any signed pair of phases equals θ modulo 2π then

    F(z)=A²+B²−2 cos θ AB−sin²θ=0.

This necessary equation also includes both folded edges. A and B are trigonometric polynomials of degree 20. Before shifting by κ their highest two nonzero positive harmonics are at 20 and 16 with coefficients u=.04⁴ H⁴/2 and v=4Ku/H, independent of transverse eigenvalue. The next-highest terms of P with only three powers of λ cannot reach harmonic 16. Consequently

    F₄₀=2u² exp(−20iκ)[cos(20κ)−cos θ],
    F₃₆=4uv exp(−18iκ)[cos(18κ)−cos θ cos(2κ)].

If both vanish, cos θ=cos(20κ) and sin(20κ)sin(2κ)=0. The latter implies cos(20κ)=±1, impossible for 0<θ<π. Thus F is a nonzero degree-at-most-40 trigonometric polynomial. It has at most 80 axial roots for each transverse momentum and band pair. This works for arbitrary transverse external momentum and includes bands with different internal gaps. At the specific κ=π/10 even the first coefficient suffices.

At fixed ε the exact resonance count is at most a constant times L² on an L³ box with finitely many bands. For bounded spectral weights, the exact per-volume contribution is therefore O(1/L) or smaller. For shrinking windows, the continuum momentum level set has measure zero by the same axial-root argument and integration over transverse momentum. Grid sums in any sequence of shrinking windows are bounded above by the limiting weight in a fixed wider window, which tends to zero as that width shrinks. This argument assumes bounded Riemann-integrable weights or uniform control of integrable singularities. The neutral TT vertex used here suppresses the zero-frequency endpoint at fixed nonzero axial transfer, and charged bands have a positive gap at fixed ε. This argument does not supply uniform estimates for singular simultaneous limits ε→0.

[check.py](check.py) verified both signed identities and the two Fourier coefficients independently by a 128-sample transform on 240 random tests. The largest absolute discrepancy was below 3.4×10⁻¹⁵. The proof uses the exact coefficients, not an inference from small floating-point residuals.

## Exact graph frequencies and representative weights

[lattice.cpp](lattice.cpp) enumerates the Brillouin zone up to cubic reflections and transverse exchange at κ=π/10. For each ε=1 and 1/4 separately, κ/(.2ε) is fixed while L grows through 20,40,80,160,320. The two targets are the neutral wave phase at κ and its tangent cone .8√[D(K+25H)]κ. The symmetric phase half-width is 2π/L. These are distinct finite-spacing tests. The continuum test above instead holds the speed-normalized |k| at one.

The neutral transverse factors use j(q)=K sin q+5H sin(5q), the derivative of half the spatial eigenvalue, as in the transverse part of the R130 divided-difference stress. At fixed stroboscopic phase choose free-mode variance 1/(2Ω), Ω=α/.8. For the charged sectors we use the common fifth-step contribution j(q)=5H sin(5q). It acts as the identity on the transverse band index at opposite transverse momenta. The squared tensor vertices are (jₓ²−jᵧ²)² and 4jₓ²jᵧ². These are transparent stress probes. Their absolute sizes are not a derived canonical normalization for a tensor coupled to all charged Floquet bands.

For each of the first two counter characters, the five transverse eigenvalues use the roots t of

    t⁵−10t³+[15−10cos(2πr/5)]t−2cos(5qₓ)−2cos(5qᵧ)=0.

Their short transverse stiffness is K(4−t), with the common fifth-step contribution added. Full-zone enumeration divides by five for repeated transverse cells. We use one representative per conjugate character pair. Off-diagonal transitions are counted separately with a unit test weight to avoid relying on a zero matrix element of the chosen probe. The lattice archive (`lattice.txt`) labels targets 0 and 1 for exact wave and tangent cone, and channels 0,1,2,3 for unfolded sum, folded sum, absolute difference and unit-weight interband transitions. The closest-weighted entry π is a sentinel when no weighted sample occurs in the window.

Volume summaries (`summary.txt`) show the distinction between amplitude and a pole. At ε=1 on the exact neutral target the neutral folded-sum weights were .958, .466 and .232 for L=80,160,320. At ε=1/4 they were 2.813, 1.184 and .636. The corresponding charged diagonal total at ε=1 was .924 at L=160 and .463 at L=320. The total normalized kinematic counts including interband controls fell from .286 to .143 at ε=1 and from .314 to .158 at ε=1/4 over the last doubling. Smaller boxes need not be monotone. At these targets the folded sum dominates. Treating a bright four-tick spectral bin as an isolated propagating tensor would misidentify a pair continuum.

## Scope

A scalar plane wave has no independent helicity-two polarization. Along a cubic axis a rotation by 90 degrees leaves a scalar invariant and reverses both traceless transverse components. For an invariant background a linear vertex from a single neutral scalar in this channel must vanish. The alternating checker is also invariant under this rotation about a lattice site. Counter averaging eliminates a single nonzero counter harmonic in a neutral readout. The bilinear is where such stress fluctuations first become possible. The finite graph has a discrete rotation group, so the two projections alone do not demonstrate continuous helicity symmetry.

The no-atom result covers regular free two-wave observables of the affine linearization. A coherent occupied mode can generate sharp driven lines. Interactions can change the spectrum or bind a new state. Neither possibility is excluded by the present calculation. A nonperturbative candidate would need a persistent residue, an independent dispersion and polarization test, and evidence of a reciprocal force law.

Run `sh replay.sh` with Python 3 and a C++17 compiler here. The [initial protocol](protocol.md) and output hashes are included.
