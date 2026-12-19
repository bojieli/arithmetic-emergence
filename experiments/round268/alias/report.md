# A finite contribution from charged cell harmonics survives refinement

The singular inverse metric of R263 does couple to the R250 charged stress. **Its divergent factors cancel in exchange between two smooth charged vertices. A finite term survives and changes the frame test.** For a concrete elastic deflection the corrected exchange changes by 23.0% under a transverse boost in the refinement limit. Keeping only the smooth Fourier component misses the effect. A finite, positive average of the entire vertex suppresses the shifted contributions, preserves conservation and restores the smooth limit in this test.

The calculation concerns one transfer channel of the added linear tensor. It does not include crossed channels, a nonlinear completion, or backreaction. The contraction uses the R268/scatter convention with no division by individual external energies.

## Why smooth charged envelopes have extra transfers

Write h=.2ε, H=4h, κ=.20890894205034952, k=κε², J=1+κ−k. The static X harmonics of an X-periodic magnetic eigenvector u, normalized by Σₐ|uₐ|²=1, have amplitudes

    aⱼ = 5^(−1/2) Σₐ uₐ exp(−2πija/5).

This normalizes the physical cell to mean squared amplitude one. For a pair of positive-energy modes with momenta p,p′ in radians per site, write the transfer as (ω,δ)=p−p′ including its signed block time phase. Their harmonics j,l generate X transfers δₓ+2πm/5 with m=j−l mod 5. The coefficients sum to

    Fₘ = Σⱼ aⱼ(p) aⱼ₋ₘ(p′)* = Σₐ uₐ(p) uₐ(p′)* exp(−2πima/5).

As smooth momenta approach zero in lattice units the shifted Fₘ approach density Fourier coefficients of the limiting cell. In the lowest r=1 band |F₁|²=.54998835 and |F₂|²=.17752026. Thus the shifted terms have substantial weight even at infinite resolution. An eigenvector phase cancels against the conjugate leg in the examples below.

## Exact folding identity and the metric

For m=−2,…,2 use δₘ=δ+(2πm/5)eₓ. With d₀=2sin(ω/2)/H, dᵢ=2sin(δₘᵢ/2)/h, define

    λₘ=4 Σᵢ [k sin²(δₘᵢ/2)+J sin²(5δₘᵢ/2)],
    Gᵢ=[f(λₘ)/8][k+J(1+2cos δₘᵢ+2cos 2δₘᵢ)²],
    g=diag(−1,Gₓ,Gᵧ,G_z),    sₘ=Σ Gᵢdᵢ²−d₀².

Here f(λ)=.02(a−2−u)[2a−(a+2)u+u²], a=2+η+1/η, u=λ/25, η=1+[log(84.79318771573914)−4]/125. Use the R250 charged kernel S evaluated at the smooth pair before applying any new correction. Then the physical folded stress satisfies exactly

    Lₘ=diag(1,ℓₘ,1,1),    ℓₘ=sin(δₓ/2)/sin[(δₓ+2πm/5)/2],
    Tₘ=Fₘ Lₘ S Lₘ,    ℓ₀=1.

The formula applies on the smooth patch where no shifted denominator vanishes. The magnetic eigenvalue is periodic under independent shifts by 2π/5 in X. The R250 charged features depend on this eigenvalue and on the fifth powers in X. Every numerator of every pathwise divided difference remains unchanged, including mixed endpoints. Each spatial X index introduces one inverse staggered transfer factor. A change of representative by 2π changes the sign of each X half-offset component. Including that sign when collecting the 25 ordered pairs gives the formula above. At δₓ=0 a shifted X numerator vanishes. The smooth derivative is defined by continuity.

For the optional second improvement, add Fₘ times the following spatial block evaluated **at the shifted transfer**, with all time entries zero,

    Bᵢⱼ = [δᵢⱼ Gᵢ Σₙ Gₙdₙ² − GᵢGⱼdᵢdⱼ]/4.

This satisfies dᵢ Bᵢⱼ=0 after summation. Folding a precomputed smooth correction by Lₘ would give a different interaction.

For fixed smooth incoming and outgoing physical momenta define D=f(0)/.32, c²=D(1+κ), Q=cδ/h and Δ=ω/H. As ε→0,

    sₘ → |Q|² + μₘ² − Δ²,        μₘ² = 4Dκ sin²(πm/5).

The time term here uses the limiting Δ. For m≠0, Gₓ is of order ε² and ℓₘ is of order ε. Dividing the X indices by √Gₓ in the canonical tensor gives a finite factor. The correction is also finite in canonical units, becoming a transverse spatial projector times (|Q|²+μₘ²)/4. In raw covariant coordinates the trace-reversed solution can still have a component of order ε⁻². For the nontrivial deflection below at rest, m=1, the uncorrected |aₓₓ| ε² tends to about 13.74 and the corrected value to .5384. A second smooth vertex supplies the compensating powers. This cancellation does not protect arbitrary imposed sources.

The estimates refer to off-pole exchange. For a fixed same-band charged mass M²=Dκg, g the transverse short gap of that band at zero momentum, a difference of future on-shell momenta has Δ²≤|Q|². A sum has Δ²−|Q|²≥4M²>max μₘ² since g≥1.03355. Neither case hits a shifted continuum pole. Different bands and other backgrounds require separate checks.

## A transverse frame test with an analytic limit

Use momenta in frequency units, multiplying physical wave numbers by c. Set the incoming momenta to (+Q/2,P,+U) and (−Q/2,P,−U). Reverse only their X components for the outgoing pair. Put

    w=U²,     P=β√[(M²+w+Q²/4)/(1−β²)].

Every pair is exactly elastic on the lattice by X and Z reflection. The sequence approaches a transverse boost of speed βc. U=.25 gives a deflection between different momentum pairs. The U=0 control interchanges identical momenta. The exchange in each specified channel is

    Aₘ = [2 Tₘ:V₋ₘ − tr(Tₘ) tr(V₋ₘ)] / sₘ,

with both index contractions using g⁻¹ and opposite transfers at the two vertices.

For these static transfers the uncorrected smooth canonical stress has temporal entry E₀=M²+P²+w, mixed entries E(0,P,±U) and spatial block (0,P,±U)⊗(0,P,±U), with E²=E₀+Q²/4. This follows by taking the continuum limit of the divided difference term. The improvement already in R250 subtracts Q²/4 from the temporal square and vanishes in its spatial block at zero frequency transfer. The X row vanishes by conservation. Each shifted block therefore retains that same canonical tensor times Fₘ, while the proposed second correction adds (Q²+μₘ²)/4 to the Y and Z entries. The correction contracted against itself has zero trace-subtracted numerator. The cross terms add E₀(Q²+μₘ²). Direct contraction gives

    N=M⁴+8M²w+8w²+Q²(2w+M²),
    Aₘ(corrected)=|Fₘ|² [N+μₘ² E₀]/(Q²+μₘ²),
    Aₘ(original)=Aₘ(corrected)−|Fₘ|² E₀.

For m=0 the corrected result N/Q² is independent of β. For m≠0 the residual term is positive and increases with P². With Q=.4, U=.25, r=1, lowest band, the corrected smooth result is 1.50236830 in both frames. The full corrected sum rises from 2.46345957 at rest to 3.02997129 at β=.8. The **22.9966% increase survives refinement**. At ε=1/512 the direct results are 2.46345835 and 3.02996998. The U=0 control gives a 47.7353% increase.

This is preparation dependent. A relative translation of the cell density by a sites multiplies each product of form factors by exp(2πima/5) up to the sign convention. For the deflection at rest one and two sites change the corrected limit to 1.60396604 and .92022493. Equal incoherent averaging over all five relative translations cancels the shifted terms. These are copy-phase controls on the limiting density. They are distinct from a coherent preparation that may produce additional interference.

## Dilute transfer and a filter control

At P=U=0, the corrected shifted sum stays finite as Q→0 while the smooth term diverges as M⁴/Q². Their ratio is O(Q²). For r=1 in the lowest band this ratio falls from .88020 at Q=.4 to .00043031 at Q=.00625. Refinement at fixed nonzero Q leaves the shifted terms in place. The limit Q→0 is taken through nonzero transfers. The periodic mean constraint still excludes the exact uniform source.

The optional spatial average multiplies every component at each vertex by

    W(x)=[1+2cos x+2cos(2x)]²/25.

Its X convolution coefficients are (1,2,3,4,5,4,3,2,1)/25. They are positive, sum to one, and the average commutes with the staggered divergence. Thus it preserves positivity of the energy density and the total energy. Because W(δₓ+2πm/5)=W(δₓ)ℓₘ², each shifted term acquires O(ε⁴) in the two-vertex exchange at fixed smooth momenta. The smooth term changes by O(ε²). The filtered deflection at ε=1/512 gives 1.50236753 and 1.50236827 in the two frames. This modifies the interaction. The test uses X harmonics, with no claim of uniqueness or of suppression of arbitrary high-frequency sources.

## Replay and scope

Run `sh replay.sh` with Python 3 and system LAPACK. The included core.py and eig.py are read-only copies in content of R250/stress. checks.txt compares literal folding to the predicted identity for 800 tensor comparisons covering both temporal signs. Maximum raw and canonical Frobenius discrepancies were below 3.05×10⁻¹² and 2.63×10⁻¹². Literal and compressed elastic amplitudes agreed within 3.75×10⁻¹⁰. frames.txt and limits.txt cover ten charged bands, two deflections, three frame speeds and four resolutions. convergence.txt normalizes errors by each smooth corrected limit. At ε=1/512 the largest corrected all-image discrepancy from its own predicted limit was 2.54×10⁻⁵ in these units, while the largest filtered discrepancy from the smooth limit was 2.92×10⁻⁶. A provisional error estimate .2ε² was too optimistic, already failing at ε=1/8. The replay records measured errors instead of imposing that estimate. Floating hashes may depend on LAPACK. The single-channel calculation does not establish invariance or its failure for a completed scattering theory.
