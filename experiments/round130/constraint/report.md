# A two-polarization tensor passes local tests and fails a global source test

This experiment **adds** a symmetric spacetime tensor to the visible, counter-neutral quotient. No tensor or spin-two excitation has been derived from the original scalar dynamics. The new linear operator propagates two physical polarizations at every ordinary nonzero null momentum. Its pole has positive residue on conserved stress. A periodic, flat background nevertheless forbids a net source energy or momentum. Several compatible local Fourier stresses cannot be assembled into an arbitrary isolated positive source on that background.

## 1. Deriving the trace coefficient

Take signature (−,+,+,+), suppress an overall coupling, and consider a symmetric covariant field h with gauge variation δh_{μν}=p_μξ_ν+p_νξ_μ. Indices below are raised with the background metric. Write h for its trace when no indices are present, d^ν=p_μ h^{μν} and s=p_μp^μ. The parity-even, Lorentz-invariant, symmetric two-derivative operator built only from p and the metric has possible terms

    s h^{μν},    p^μ d^ν+p^ν d^μ,    p^μ p^ν h,    g^{μν} p·d,    g^{μν}s h.

An action requires the third and fourth coefficients to agree. Gauge invariance requires p_μ E^{μν}=0 identically. With the first coefficient set to one, the other four are −1,+1,+1,−1. Indeed divergence gives three independent structures s d^ν, p^ν p·d and s p^ν h. The three coefficient sums must vanish. This uses the stated symmetry and derivative assumptions. Gauge invariance by itself does not select every possible lattice action.

Define the trace reversal and de Donder constraint

    H^{μν}=h^{μν}−½g^{μν}h,       C^ν=p_μH^{μν}.

Then δC^ν=s ξ^ν and E^{μν}=s H^{μν}−p^μ C^ν−p^ν C^μ+g^{μν}p·C. A coupling to h_{μν}T^{μν} requires conserved stress p_μ T^{μν}=0. In de Donder gauge sH=T. The trace reversal must be inverted to compute exchange with another physical source. In spacetime dimension D>2,

    h^{μν}=[T^{μν}−g^{μν}T/(D−2)]/s.

The factor 1/2 in the constraint is dimension independent. The propagator subtraction is 1/(D−2). They coincide in four dimensions.

## 2. Which residue is positive?

Choose the overall kinetic sign to give a positive transverse graviton norm and a positive static attractive interaction for like positive rest sources. In a canonical frame the pole numerator for a complex source is

    R=T*_{μν}T^{μν}−|T|²/2.

At a nonzero null covector proportional to (−1,0,0,1), conservation gives T^{0ν}=T^{3ν}. All components with a longitudinal or temporal index cancel in the contraction. Thus

    R=½|T¹¹−T²²|²+2|T¹²|² ≥ 0.

Two independent polarizations carry positive weight. Four directions in the six-dimensional conserved source space have zero residue. The unconstrained ten-dimensional form is indefinite. For instance a pure T⁰¹ gives −2|T⁰¹|². For a static rest source, T⁰⁰ alone gives +½|T⁰⁰|² at nonzero spatial transfer. Null-shell positivity says nothing about the sign of every off-shell contraction.

[residue.py](residue.py) evaluated the real form in all ten components and on six independent conserved amplitudes in random null directions, with the metric converted to canonical coordinates. Across 360 directions for each coefficient the inertia (`residue.txt`) was six positive and four negative for unrestricted components. With conservation, the correct subtraction yielded two positive, zero negative and four null. Subtraction 1/3 yielded three positive and three null. Subtraction 2/3 left two positive, one negative and three null. More generally the residual transverse trace coefficient is 1/2 minus the chosen subtraction. The transverse projector check agreed within 1.6×10⁻¹⁵.

## 3. A finite graph realization with stated costs

On the neutral quotient the counter shift drops out, so the three visible translations commute. A derivative on a half-offset grid takes one ordinary forward or backward difference between the appropriate staggered positions. Place a tensor component with indices μν at offset (e_μ+e_ν)/2, and a vector component with index ν at e_ν/2. Including those offsets in the Fourier phases gives the real covector after stripping the common i,

    p₀=−2sin(ωh/2)/h,    pᵢ=2sin(θᵢ/2),    h=.2.

Use the R117 unit and fifth weights K=κ₀ε², H₅=1+κ₀−K with κ₀=.20890894205. Take a spatially frequency-dependent raising operator

    g^{μν}=diag(−1,F₁,F₂,F₃),
    Fᵢ=K+H₅(1+2cos θᵢ+2cos 2θᵢ)².

It is a finite convolution and reproduces the bare spatial symbol exactly,

    λ=Σ Fᵢpᵢ²=Σ [4K sin²(θᵢ/2)+4H₅ sin²(5θᵢ/2)],
    s=λ−p₀².

This is an engineered extension of the two-derivative structure. In ordinary graph distances it uses higher spatial differences. The gauge operator from covariant h to contravariant E is local because only the raised metric appears. Recovering h from the trace-reversed H or contracting contravariant sources requires reciprocal Fᵢ and generally a spatially nonlocal inverse. In a nonsingular Fourier sector, canonical coordinates have p̂ᵢ=√Fᵢ pᵢ and T̂^{μν}=T^{μν}/√(F_μF_ν) with F₀=1. They give the preceding positivity identity. The momentum-dependent normalization is not a single spacetime coordinate transformation. This construction uses the bare wave stencil, without the checker carrier's temporal Floquet factor. It does not prove a common matter and tensor light cone or a compatible stress law for the nonlinear twisted system.

For K>0 the only zero of λ is the visible constant. The null branch has real ω because h²λ≤.581<4. The temporal positive-frequency pole weight has the same sign everywhere on the principal nonzero branch because sin(ωh)>0 there. At each nonzero null momentum C has rank four, and the four gauge variations preserve C on shell. The polarization count is 10−4−4=2. At p=0 neither map has this rank and there is no ordinary propagating polarization count.

[scan.py](scan.py) enumerates every momentum on the 10³ and 20³ tori, reusing coordinate reflections and permutations. It directly forms the ten-dimensional gauge operator, the constraint and the gauge map. Rank checks (`ranks.txt`) gave 999 and 7999 two-polarization sectors at both ε=1 and 1/32. A mismatched divergence using collocated centered differences failed the off-shell identity. The correct raw off-shell identity held to 8×10⁻¹³, and canonical on-shell gauge and divergence errors were below 4×10⁻¹⁶. Pure central first differences would instead give eight zeros on an even three-torus because each component also vanishes at the Nyquist frequency.

### Alias singularities

As ε tends to zero, every fifth-root direction θᵢ=2πj/5 with j nonzero has Fᵢ→0. On a 20³ torus the raised metric becomes singular at 8000−16³=3904 momenta at ε=0. Among those, 3060 have one singular direction and nonzero raised momentum, 720 have two and nonzero raised momentum, and 124 have vanishing raised momentum. The raw kernel dimensions after subtracting gauge rank are respectively 3, 6 and 6. These counts include zero-action components. They cannot be read as positive propagating polarizations. The two-dimensional active metric even gives a vanishing Einstein operator.

An alternative at exactly K=0 uses a direct fifth-step derivative √H₅ 2sin(5θᵢ/2) in a canonical metric. This separate law has 5³=125 exact zero momenta and the ordinary two polarizations at the remaining 7875. It is singularly related to the former one. Variables and sources cannot be identified by an invertible redefinition at those aliases.

A follow-up alias check (`aliases.txt`) illustrates the cost even before the limit. Set θ=(2π/5,2π/5,0), and choose a spatial stress T=t⊗t with t=(1,−1,0)/√2 and zero time components. This stress is conserved on the null shell. Its numerator is 1/(2K²), reaching 1.20×10⁷ at ε=1/32 for fixed raw stress. An actual microscopic source might suppress such components. Positivity alone gives no uniform upper bound.

## 4. Constraint propagation

The de Donder wave equation advances every H component on its own temporal subgrid by

    H_{n+1}=(2−h²λ)Hₙ−H_{n−1}+h²Tₙ.

Components H⁰ⁱ occupy half steps, and H⁰⁰ and Hⁱʲ occupy integer steps. Let C be the staggered divergence including the factor i for spatial differences. The scalar recurrence commutes with these differences, so

    δ²C/h²+λC=div T.

Zero constraints stay zero only with consistent initial data and exactly compatible stress. For a source-free interval the discrete constraint energy Σν[|ΔC^ν/h|²+λ Re(Cₙ^{ν*}Cₙ₋₁^ν)] is conserved. It is positive for 0<h²λ<4 and does not damp errors. At λ=0 a constant constraint velocity gives linear growth.

[propagate.py](propagate.py) uses a compact temporal pulse of a symmetric spatial tensor W. Its components are Tⁱʲ=δ²Wⁱʲ/h², T⁰ʲ=−i pᵢ Δ₊Wⁱʲ/h and T⁰⁰=−pᵢpⱼWⁱʲ, with summation over spatial indices. Their staggered divergence vanishes. 512-step tests (`propagation.txt`) include generic, checker, pure alias, mixed and constant spatial momenta. The maximum compatible constraint was 1.06×10⁻¹¹ or smaller. The maximum absolute recurrence discrepancy over all cases was below 5.6×10⁻¹¹. Raising T⁰⁰ by one part per thousand yielded a maximum constraint of .0600. Initial constraint errors of order .001 persisted. After the compact pulse the maximum absolute constraint-energy drift with the perturbed source was below 3.1×10⁻¹⁴.

## 5. The periodic mean fails even for conserved stress

**The spatial average of E⁰ν vanishes identically for every time history.** Set the spatial momentum to zero. For p₀≠0 this follows directly from the Bianchi identity, and the polynomial operator then vanishes in these rows also at p₀=0. Thus every time slice must have vanishing total source energy and momentum in this flat periodic linearization. A positive localized energy distribution with no compensation fails the test. Conservation permits a constant total energy and is insufficient to impose its vanishing.

A uniform T⁰⁰=1 with all other uniform components zero obeys conservation. From zero initial data the reduced wave equation nevertheless gives H⁰⁰ₙ=h²n(n+1)/2, and C⁰ₙ₊₁/₂=h(n+1). At the measurement labeled n=512 this reaches 102.6. There is no choice of initial data that makes this constraint vanish for all steps. Simply projecting away that source component changes the model. Possible new settings include nonperiodic boundaries, a compensating sector or a nonflat dynamical background.

The independent R130 stress samples (`../stress/sources.json`) supply 15 symmetric tensors with actual transfer momenta at three scales. The nine nonzero conserved transfers are away from the tensor pole. Direct inversion of the trace reversal and application of the full operator agree with those sources within 1.5×10⁻¹⁴, and the de Donder constraints are below 4.5×10⁻¹⁶. The three forced nonconserved transfers have operator errors .71 to .93. All three diagonal transfers are conserved at zero momentum with nonzero time rows. Their inversion is undefined and they violate the mean requirement. The stress checks (`stress.txt`) therefore validate only compatible Fourier components.

## Reproduction

Run `sh replay.sh` here with Python 3 and the stress archive in place. The [protocol](protocol.md) and hashes are included. All numbers use linear equations on the visible quotient. A positive conserved pole does not establish a nonlinear gauge symmetry, universal coupling to every form of energy, or the existence of this tensor in the original scalar model.
