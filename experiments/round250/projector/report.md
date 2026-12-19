# An arithmetic projector preserves the binding correction and the gapless response at the cost of universality

At order five, one interaction energy can give the two massive branches the revised short-bond coupling and the gapless branch the full coupling. In a single five-counter evolution, both moving massive probes and a gapless probe showed the intended responses. At inverse spacing 64 the stationary binding calculation using those measured responses gave .99994 and 1.00001 times the relativistic prediction while the gapless response retained the full-law value to .003%. **This works by explicitly assigning different interactions to different representations.** It does not yield universal free fall.

## The arithmetic choice

Let Z=XYX⁻¹Y⁻¹ shift the counter by one slot and U=2I−Z−Z⁻¹. Since Z⁵=I,

    P = I−U+U²/5 = (I+Z+Z²+Z³+Z⁴)/5.

On a character exp(2πirz/5) this operator has eigenvalue one for r=0 and zero for r=±1,±2. Thus P²=P and P commutes with all spatial transports. The update can evaluate P by composing existing translations, without a table of particle identities. The decision to use this projector and the choice of the two bond energies are new hypotheses. In a basis of counter harmonics this is precisely a sector-dependent interaction.

## One action fixes both emission and response

Write n=Pq, c=(I−P)q, K=K₀/d² and H=1+K₀−K. With L=K L₁+H L₅ the original positive spatial Laplacian, define T=I−L/C, C=12(1+K₀), S=Tn, b(S)=S/√(1+S²). Use the same free motion and neutral stabilizing term as before. The interaction energy is

    V = −γ/2 Σ_{undirected links ij} (bᵢ+bⱼ)
          [ wᶠᵢⱼ (ΔS)² + wˢᵢⱼ ⟨(Δc)²⟩ ].

For step lengths 1,4,5, the full weights wᶠ are K,0,H and the short weights wˢ are .8K,.2K,0. Differences include counter transport. Brackets denote the counter mean. Differentiating with respect to the field gives the interaction accelerations

    F_c(i) = γ Σⱼ wˢᵢⱼ (bᵢ+bⱼ) Δc,
    F_n = γ T [ Σⱼ wᶠᵢⱼ (bᵢ+bⱼ) ΔS
            + b′ᵢ/2 Σⱼ (wᶠᵢⱼ (ΔS)² + wˢᵢⱼ ⟨(Δc)²⟩) ].

Each harmonic's charged energy therefore sources the same neutral field through short links. Both massive branches respond to the neutral field through those same short links. The neutral wave sources itself through full links and responds through full links, including the two filters. Orthogonality removes the cross term between distinct nonconjugate harmonics from the counter mean. There is no independent charge assigned separately to emission and reception. This does not require the different sectors to have equal scalar charge per unit energy.

## Can they fall identically?

For a weak slowly varying neutral background M the physical low-band squared frequencies at fixed momentum have the leading form

    Ωᵣ² = c²p² + mᵣ² − 2 a M mᵣ²,     r=1,2,
    Ω₀² = (1−2 a M)c²p²,

where a is the common weak-field coefficient including the checker normalization. At M=0 the normalized response −∂_M log Ω/a is mᵣ²/Ωᵣ²=1−v²/c² for either massive branch and 1 for the gapless branch. In a transverse gradient, Hamilton's equations give the same factor multiplying a c²∇M in the initial transverse acceleration. This uses zero initial transverse momentum, a background gradient perpendicular to the launch momentum and the geometric-optics approximation.

The two massive branches therefore agree at matched low-band velocities to leading order. A gapless ray travels at c, whereas a massive packet at any finite momentum travels below c. There is no finite-momentum equal-speed comparison of all three in that limit. Taking a sequence of fast massive packets toward c sends the massive response to zero. The gapless response remains one. At .90c the massive factor is .19. The direct tests below measure the homogeneous interaction derivative and do not measure a trajectory in a generated gradient. Equal-velocity coincidences at finite lattice spacing, if present away from this regime, would require their own tests.

## Simultaneous direct experiment

At each d=8,32,64 the W circle has 600d sites. All five real counter values and five transverse X sites are explicit. Y has no ordinary spatial variation but still performs the counter translation. Each launch superposes the two charged harmonics at rest, those same two harmonics with W windings 17 and 19, and a gapless wave of winding 3. Each uses its vacuum positive-frequency predecessor. A weak signed neutral bias and the signed probe combination are initialized on both slices. The nonlinear equation then evolves for four updates with γ=.001. All five mode projections are extracted from this same evolution. protocol.md specifies amplitudes and controls.

For an isolated charged mode with free spatial eigenvalue l, a uniform scalar bias changes it to first order through the expectation of the short operator E=K(.8L₁+.2L₄). For a neutral mode the derivative uses l(1−l/C)². These coefficients multiply the same four-update transfer derivative. At rest E=l in both charged harmonics, since the fourth step reverses the first within a five-site cell and the fifth step is the identity. Moving charged probes do not have that equality.

All 15 projected-law finite-difference slopes agreed with the separate modal calculation to .00174% relative or better. Its gapless response divided by the full-law control was .99999975, .99997626 and 1.00002770. Under the all-short control the gapless slope is so small that the raw finite differences failed the .1% accuracy target at all three resolutions. We retained those failures. A separate direct differentiation of the real five-counter recurrence, described in tangent.md, reproduced all 45 modal derivatives within 9.81×10⁻¹² relative. That calculation gives the all-short gapless fractions .00043315, .00002701 and .00000675.

## Binding is a second, conditional calculation

Insert the measured response α=−∂Ω/∂B and the free group speed and curvatures at the observed momentum into the R129 fixed-action traveling-envelope calculation. For axial speed v let Γ=(1−v²/c²)⁻¹ᐟ². At fixed action the envelope radius scale R is proportional to D_perp/(Γα²). The field scale is D_perp/(αR²). The dimensionless scalar fifth-power coefficient scales as α⁸ when the free dispersion and speed are fixed. Solve for the stationary eigenvalue μ with the altered coefficient and form ν=−μ D_perp/R². The criterion is |Γν(v)/ν(0)−1|<.01.

At d=64 the actual group speeds were .90333c and .89753c. The direct finite-difference vertices give normalized binding rates 1.0000071 and .9999378. The mixed-derivative vertices give .9999874 and .9999605. At d=32 the largest discrepancy from unity across both methods is .0158%. Both projected-law results pass the binding and gapless criteria. The full-law control fails the binding criterion. The all-short control fails the gapless criterion. All calculated field peaks were below .070.

The binding shift is calculated for weak stationary envelopes at quarter action. A moving localized object was not evolved in the simultaneous direct trial. It used a homogeneous weak bias, extended waves, one axial direction and a four-tick phase measurement. The calculation does not show stable matter, attraction between generated packets, a common spacetime metric or a field equation of gravity.

## A range cost when the counter grows

For general counter order m, suppose a central operator has real character weights f₀=1 and 0≤f_s≤δ for every nonzero character. If every massive character is required to meet the same dilute binding tolerance at .90c, the R246 expression gives

    δ = (1.01^(1/4)−1)·19/81 ≈ .00058423342.

This is a conditional spectral specification. We have not established identical massive spectra or binding equations for arbitrary counter orders. Let R be the largest cyclic shift distance appearing in the operator and N=⌊m/2⌋. If R<N put h=N−R and θ_s=2πs/m. Define

    F_h(θ) = |Σ_{j=0}^{h−1} exp(ijθ)|²/h,
    K_s = cos(Nθ_s) F_h(θ_s).

The shifts in K lie within h−1 of ±N, outside the support of f. Therefore Σ_s f_s K_s=0. Also K₀=h, Σ_s K_s=0 and Σ_s |K_s|≤Σ_s F_h(θ_s)=m. Its negative values have absolute sum at most m/2. They must cancel h with weights at most δ. Thus

    R ≥ ⌊m/2⌋ − ⌊δm/2⌋.

For m≤3423 the full cyclic radius is necessary. At m=3424 the bound of 1711 is attained by choosing f₀=1, f_s=2/m at odd s and zero on other even s. The inverse Fourier coefficients are 1/m everywhere with an extra 1/m at zero and a subtraction of 1/m at the antipode. Exact neutral averaging always attains full radius. Using the fixed order-five polynomial at other orders can produce negative weights. Squaring its spectrum preserves positivity, but its largest charged weight reaches .040 at order six and .9951 at order 127.

This theorem counts central counter-shift distance. Implementing a central shift through a rectangular commutator can cost a different number of elementary operations. The bound says nothing directly about physical spatial range, circuit depth or the existence of unrestricted integer arithmetic.

## Replay

The directory is self-contained. Run `sh replay.sh` with Python 3 to check stored observations, binding scores and range witnesses. Use `SOLVE=1 sh replay.sh` to rerun the C++17 Newton reduction. Use `FINITE=1 sh replay.sh` with NumPy and a C++17 compiler to regenerate the real-counter finite observations and tangent derivatives as well. Floating-point cancellation in the tiny all-short neutral signal can vary across machines.
