# R331. A local charged stress and the cost of a common energy normalization

A finite-range symmetric conserved stress exists on the five-counter graph for the free four-tick field, including interband interference. Its point density can be a positive sum of squares. **Its integrated energy cannot have the unweighted four-tick normalization on every band at every momentum.** A polynomial filter can make the normalization exact at the usual low-energy centers and uniformly accurate elsewhere. The obstruction comes from analytic continuation of interband Ward identities. No real band crossing is required.

## Setting

Use R316's sixth spatial stencil at n≥1. Time units below are one four-tick sample and space units one short hop. Restoring scale amounts to multiplying the current components below by H or h before taking their outer product. The raw staggered derivative is 2sin(Kμ/2) with K the dimensionless phase transfer. The result concerns finite Laurent stencils valid in arbitrary periodic volumes, or on the infinite lattice. Position-dependent cell indices and the finite counter are allowed. Interpolation on a single fixed torus with box-dependent range is outside this claim.

In counter sectors r=1,2 the short XY adjacency A has X shift and Y phase with commutation factor exp(±2πir/5). Its eigenvalues t satisfy

    P(t)=t⁵−10t³+(15−10cos(2πr/5))t=f(p)=2cos(5pₓ)+2cos(5pᵧ).

R251/gap gives five real simple roots for every physical p. Opposite charges use conjugate sectors. At short weight k=κ/n² let λ=λ_c(p)−kt with λ_c=k(6−2cos p_w)+J Σ tᵢ Fᵢ in the notation of R316. The fifth steps are central. Set Z(p)=z(λ_c I−kA) with z(λ) the polynomial four-tick half trace. A charged mode satisfies x₊+x₋=2Z x and cos ω=z(λ). At finite n all charged frequencies satisfy 0<|ω|<π. The unweighted raw invariant per unit wave is 1−z²=sin²ω up to a common constant. This is already weaker than demanding the nonpolynomial exact Floquet generator on microscopic data.

## Necessity of a change in spectral weight

Take waves with phase exp(i(p·x+ωt)), and pair the first conjugated leg with a second wave. At zero spatial transfer and distinct frequencies the Ward condition forces every T⁰ν matrix element to vanish. This includes every different band and the opposite signs on the same band. At infinitesimal transfer within one branch, conservation and symmetry give

    T⁰ⁱ = −∂ᵢω T⁰⁰,    Tⁱʲ = ∂ᵢω ∂ⱼω T⁰⁰.

Thus for T⁰⁰=w sin²ω the diagonal T⁰ⁱ is w sin ω ∂ᵢ z. The factor w=1 is the proposed unweighted normalization.

A bounded-range temporal stencil on free data can be reduced to the two Cauchy fields X=x and Y=(x₊−x₋)/(2i), with coefficients polynomial in Z. For a frequency eigenmode they are v and sin ω v. Consequently the X,Y and Y,X blocks of the integrated T⁰ⁱ have no interband components. Within a band the four tests on both signs require each mixed block to have eigenvalue w ∂ᵢz/2 when the two temporal signs have the same energy. This follows by adding and subtracting the four evaluations of the bilinear expression in ±sin ω on its two legs. In particular a finite matrix of Laurent polynomials must have these eigenvalues.

At a critical t* of P the branch derivative gives

    ∂ₓz=z′(λ)[ ∂ₓλ_c − k ∂ₓf / P′(t) ].

All four simple critical roots satisfy |P(t*)|>4. Set pᵧ=π/10 and vary pₓ by 2cos(5pₓ)=P(t) while continuing t to t*. A real interval of this curve intersects the physical band. Avoid the isolated values P(t)=±2 by a complex detour. At t* the angle is finite and ∂ₓf≠0. Choose p_w generically so z′(λ*)≠0, possible since λ_c depends nontrivially on p_w and z′ has only finitely many zeros. Analytic continuation applies directly to the characteristic equation of the supposed mixed block. A finite Laurent matrix has bounded eigenvalues near the limiting point. For w=1 the required eigenvalue diverges, a contradiction. Allowing finite samples of the original microscopic two-component state gives rational reconstruction through the four-tick off-diagonal entry, whose zeros can also be avoided by the same generic choice. The obstruction therefore already applies before the extra R250 time normalization.

This argument excludes any analytic spectral weight nonzero at such a crossing. It establishes no particular minimal exponent. In pole.py all 32 combinations of charges, critical roots and n=1,4,16,64 had nonzero residues at p_w=.13. Reducing |t−t*| from 10⁻⁸ to 10⁻¹⁰ increased the singular term by about 100 and decreased its P′²-weighted version by about 100. The poles are in complex momentum, with no instability of the real spectrum implied.

## A finite conserved vertex

Use eigenlabels t at p and u at q. Define B=[P(t)−P(u)]/(t−u) by polynomial division, including its diagonal. Write Dᵢg for a staggered difference quotient so Σ K̂ᵢ Dᵢg=g(q)−g(p), K̂ᵢ=2sin((qᵢ−pᵢ)/2). Use the average of two reversed coordinate paths. These quotients are finite trigonometric polynomials with conventional half-site offsets. Then

    B (λ_q−λ_p) = B (λ_c(q)−λ_c(p)) − k(f(q)−f(p)).
    j₀ = B sin((ω_q+ω_p)/2),
    jᵢ = z[λ_p,λ_q] (B Dᵢ λ_c − k Dᵢ f).

Here z[a,b] is the ordinary polynomial divided difference. The cosine difference identity gives K̂·j=0 including opposite temporal signs. Multiply jμ jν by the physical overlap of the two cell vectors at each output harmonic. For X transfer qₓ−pₓ+2πm/5 use the shifted representative of q, multiplying component a of its eigenvector by exp(−2πima/5). All these overlap factors are automatic under multiplication of the physical fields.

No spectral inverse is needed. A monomial tᵃuᵇ means applying Aᵃ on the first leg and Aᵇ on the second, then multiplying at the same site. Functions of individual spatial phases can act on each resulting ordinary physical Fourier harmonic. Simultaneous magnetic X phase shifts leave the kernel unchanged. Time half phases combine in the tensor to match component staggering. At equal momentum the integrated weight is w=P′(t)².

In pairs.py, 16,000 cases cover both charges, every ordered band pair, both temporal signs on each leg and five X harmonics. The largest |overlap·K̂·j|/max(1,‖j‖) was 6.01×10⁻¹⁵ or less. Dropping the short magnetic term gave .0581. Integrated energy errors divided by w stayed below 7.3×10⁻¹⁵ and numerical velocity errors below 1.9×10⁻⁹. The outer product alone makes no pointwise positivity guarantee.

## Positive point density without spectral projection

Use an auxiliary five-dimensional matrix symbol

    R(t,p)=B(t,A(p))=P′(t)Π_t(p).

The left formula is polynomial. The right one only explains the on-shell norm and is used to evaluate the tests. Each auxiliary entry acts on an ordinary harmonic of the input after the requisite powers of the physical A. For a simultaneous shift of the X representative all auxiliary matrices undergo the same constant unitary conjugation. Sum over their entries with the Frobenius inner product.

Let Dᵢ,Eⱼ be polynomial matrices satisfying Σ Dᵢ†Dᵢ=L and Σ Eⱼ†Eⱼ=C−L for L=λ_c I−kA and C=12(1+κ). Short features are √k(U−I) and √k(U+I) for each unitary U. For fifth steps use the R316 square decomposition and, writing T=4sin²(yᵢ/2), Zⱼ=sin² yⱼ,

    4−T Fᵢ = (4−T)[1−a T²/4−l T³/4]
              + T Σⱼ≠ᵢ [(b−e/2)Zⱼ+d Zⱼ²+(e/2)Zⱼ cos² yₖ].

Here k in the cosine denotes the other transverse index. The bracket is 1−4a−16l plus (a/4)(16−T²)+(l/4)(64−T³), each a sum of squares by factoring 4−T. Expand 1−z²=λ Σ W_j (C−λ)^j. All eight coefficients W_j are positive by multiplication of the positive coefficients of (1−z)/λ and 1+z in C−λ, implemented in pairs.py.

Use the following matrix entries as features, with ξ=C−λ.

* Applied to Y take R.
* Applied to X take √W₂ₐ ξᵃ Dᵢ R and √W₂ₐ₊₁ ξᵃ Dᵢ R Eⱼ† for all indicated indices.

Average the feature kernels with their coefficientwise pointwise conjugates in real momentum variables, implemented by taking real and imaginary parts as separate polynomial features. This makes the auxiliary Gram real. The physical cell overlap remains complex. Half the summed squared moduli of the outputs is the desired nonnegative density. Its integrated Y and X Gram coefficients are P′² and (1−z²)P′², respectively. This follows from the rank-one projector identity and the two square decompositions. The construction concerns a pointwise density on the ordinary spatial lattice after summing over counter sectors.

To extend it to a conserved tensor, the original j₀² has coefficients B²/2 on Y,Y and (1−z_p z_q)B²/2 on X,X. There is no mixed term. The changes of both coefficients, as full physical cell matrices, vanish to second order at q=p. Indeed for different bands both auxiliary Gram and old coefficient vanish there and multiply a vanishing physical overlap. For equal bands both scalar differences are real, symmetric under exchange and zero along the entire diagonal. Their first derivatives therefore vanish. The smooth cell eigenvectors can be chosen locally for this argument. The actual coefficient matrices are polynomial since all powers of eigenlabels are physical hopping powers.

Every polynomial change with these zero and first jets admits ΔT⁰⁰=Σ K̂ᵢ K̂ⱼ Hᵢⱼ with H symmetric and staggered Laurent polynomial. Expand by inclusion-exclusion over coordinates of q replaced by p. One-coordinate pieces are divisible by (exp(iqᵢ)−exp(ipᵢ))². Pieces involving two or more coordinates are divisible by one such factor in each active coordinate. Extract any two of them. Half phases give the correct stagger. Complete by

    ΔT⁰ⁱ = −K̂₀ Σ K̂ⱼ Hᵢⱼ,     ΔTⁱʲ = K̂₀² Hᵢⱼ.

This is transverse identically. Hermitian averaging and lattice-symmetry averaging preserve the density if desired. Importantly, the decomposition holds the two Cauchy input fields fixed while shifting the symbol. Dividing a single projected mode by its momentum transfer could introduce nonlocality.

In positive.py the normalized Gram discrepancies at equal momentum are at roundoff. Along the sampled perturbation the same-band discrepancy scales quadratically and the interband discrepancy cubically. In improve.py, on 200 additional pairs, the largest absolute density reconstruction error was 1.82×10⁻¹² and divergence 5.92×10⁻¹² for corrections up to 5873. The axial second quotients in support.py had Fourier tails past order 89 below 1.22×10⁻¹¹ when scaled by max(1,peak). This sampled diagnostic complements the polynomial proof. An initial relative-only diagnostic divided a theoretically zero axial Y quotient by its own noise floor, so the final version uses this absolute floor. The code evaluates polynomial symbols via five-dimensional eigensystems. It does not deploy a real-space time integrator.

## Equal weighting to prescribed accuracy

The unadjusted density can be very nonuniform across modes. The sampled P′² values ranged from about 49 to 18,150. Let c₁,c₂ be the distinct positive absolute critical values of P. For positive even d_j set

    g_j(f)=[T_{d_j}(c_j/4)−T_{d_j}(f/4)]/[T_{d_j}(c_j/4)−1],
    Q(t)=g₁(P(t)) g₂(P(t))/P′(t).

Here T denotes the Chebyshev polynomial. Each critical root is canceled exactly, so Q is a polynomial of degree 5(d₁+d₂)−4. Apply Q(A) to both legs before using the stress. The new weight is g₁² g₂². It equals one exactly at f=±4. For |f|≤4 each g_j lies between one and 1+2/[T_{d_j}(c_j/4)−1]. Thus 86 and 146 additional short hops per leg for r=1,2 suffice for relative errors below .001. For errors below 10⁻⁶ the corresponding sufficient degrees are 146 and 266. These are bounds from an explicit family, not optimality results. normalize.py checks them on 10,001 f values using the factored spectral expression. High-degree monomial coefficient evaluation would be ill-conditioned. This test does not benchmark that implementation.

For fixed smooth momenta f approaches 4 as n increases. A fixed filter therefore achieves the same limiting normalization on all smooth charged bands. The finite rule still has a different invariant at generic momentum. This result addresses integrated normalization and conservation. It leaves open the detailed tensor exchange, recoil, nonlinear closure and whether a microscopic dynamics would select this stress.

Run ./replay.sh with Python and R250's LAPACK dependency. The two protocol files record the initial and positive-density tests. The equalization filter, axial Fourier tails and point-density reconstruction were exploratory follow-ups. In point.py eight five-band mixtures at five sites each gave positive values and agreement within 4.33×10⁻¹⁵ of peak density between the ordinary Fourier Gram and the cell alias reconstruction. Hashes refer to the original machine's floating-point text.
